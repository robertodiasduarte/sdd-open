"""Mede quem confere o revisor externo: o auditor, o desempate e quem lê a folha às cegas (F106 s3).

Não se roda sozinho: é a parte da s3 de scripts/prova_revisor.py (`rodar --papel`, `placar`, `leitor` e `casos`).

  achados.jsonl  60 achados com resposta provada por execução: 30 certos (`real` e `plantado`, os defeitos da s2) e 30 errados
                 (`espelho`, o mesmo texto do plantado sobre o código sem o defeito; `historico`, um engano de revisão antiga que
                 um teste desmente)
  pares.jsonl    60 pares de defeito e achado: em 30 o achado é o mesmo defeito, em 30 é um defeito vizinho, que um teste separa

Desenho: DESIGN_SDD_EVAL_REVIEW_s3.
"""
from __future__ import annotations

import itertools
import json
import os
import re
import secrets
from collections import Counter

import prova_revisor as base

PAPEIS = ("auditor", "desempate")
LEITOR = "leitor"
PASSADAS = 1
ORIGENS = ("real", "plantado", "espelho", "historico")
CERTAS = ("real", "plantado")
COMPLETO = {o: 15 for o in ORIGENS}          # só este conjunto recomenda
COMPLETO_PARES = {"sim": 30, "nao": 30}      # só este conjunto aprova quem lê
COLUNAS = ("acertou", "derrubou", "aceitou", "nao_decidiu", "falhou")
ERROS_LEITOR = 3
CENARIO_MAX, REFUTACAO_MAX = 600, 400
ACHADO = "R1"                  # um achado por chamada
QUEM = "revisor externo"       # no lugar do nome da engine: o pedido não diz quem produziu o achado
AUTOR = "claude"               # quem escreveu os textos dos achados e dos pares


# ── achados e pares ──────────────────────────────────────────────────────────────────────────────
def le_linhas(caminho):
    """(bytes com LF, [objeto por linha])."""
    try:
        with open(caminho, "rb") as h:
            bruto = h.read().replace(b"\r\n", b"\n")
    except OSError:
        return b"", []
    itens = []
    for n, ln in enumerate(bruto.decode("utf-8", "replace").splitlines(), 1):
        if ln.strip():
            try:
                itens.append(json.loads(ln))
            except ValueError:
                base.uso("%s:%d não é JSON" % (os.path.basename(caminho), n))
    return bruto, itens


def abre(conj):
    """Os achados e os pares da pasta, ou None quando ela não tem nenhum dos dois."""
    c = Conferentes(conj)
    return c if c.achados or c.pares else None


def exige(conj):
    c = abre(conj)
    if c is None:
        base.uso("esta pasta não tem achados.jsonl nem pares.jsonl: %s" % conj.pasta)
    return c


def forma_do_texto(a, campos):
    """O que falta no texto de um achado, ou None."""
    if not isinstance(a, dict) or not all(isinstance(a.get(k), str) and a[k].strip() for k in campos):
        return "o achado precisa de %s" % ", ".join(campos)
    if type(a.get("linha")) is not int or a["linha"] < 1:
        return "a linha do achado tem de ser um número a partir de 1"
    if "\n" in a["resumo"]:
        return "o resumo tem de caber numa linha"
    if len(a["cenario"]) > CENARIO_MAX:
        return "o cenário passa de %d caracteres" % CENARIO_MAX
    return None


def epoca_na_forma(ep):
    return ep is None or isinstance(ep, dict) and set(ep) == {"produziu", "julgou"} and all(
        v is None or isinstance(v, list) and all(isinstance(x, str) for x in v) for v in ep.values())


class Conferentes:
    def __init__(self, conj):
        self.conj = conj
        self.arq_achados = os.path.join(conj.pasta, "achados.jsonl")
        bruto_a, self.achados = le_linhas(self.arq_achados)
        bruto_p, self.pares = le_linhas(os.path.join(conj.pasta, "pares.jsonl"))
        self.digest_achados = self.soma(bruto_a, self.achados)
        self.digest_pares = self.soma(bruto_p, self.pares)
        self.digest = base.sha(self.digest_achados.encode(), self.digest_pares.encode())   # o recibo da prova vale para os dois
        self.por_id = {a.get("id"): a for a in self.achados if isinstance(a, dict)}

    def soma(self, bruto, itens):
        """O sha256 do arquivo, dos patches dele e dos casos da s2, de onde vêm o material e a prova."""
        nomes = [x["prova"].get("patch") for x in itens if isinstance(x, dict) and isinstance(x.get("prova"), dict)]
        return base.sha(self.conj.digest.encode(), bruto, *[self.conj.patch(n) for n in nomes if isinstance(n, str) and n and os.path.isfile(
            os.path.join(self.conj.pasta, n))])

    def texto(self, a):
        """O achado que dá o texto: o próprio, ou o plantado que o espelho repete."""
        return self.por_id[a["repete"]] if a["origem"] == "espelho" else a

    # ── conferência ──
    def nomes(self, *listas):
        """Ids de caso e nomes de teste destas listas e dos casos."""
        return [c["id"] for c in self.conj.casos] + [
            n for x in itertools.chain(self.conj.casos, *listas) if isinstance(x, dict) and isinstance(x.get("prova"), dict)
            for t in [x["prova"].get("teste")] if isinstance(t, str)   # o de outro tipo é acusado na vez do item dele
            for n in [t.rpartition(".")[2]] if n]

    def cita_nome(self, *textos):
        achou = [n for n in self.nomes(self.achados, self.pares) if any(re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(n), t) for t in textos)]
        return "o texto do achado cita o gabarito: %s" % achou[0] if achou else None

    def forma_prova(self, p):
        if isinstance(p, dict) and base.fora_do_texto(p):
            return base.fora_do_texto(p)
        if not isinstance(p, dict) or not p.get("modulo") or not re.match(r"^(\w+\.)?test_\w+\Z", p.get("teste") or ""):
            return "não tem prova: faltam o módulo ou o teste"
        if not p.get("patch") or not os.path.isfile(os.path.join(self.conj.pasta, p["patch"])):
            return "não tem prova: falta o patch"
        return None

    def forma(self, a):
        """O que falta ou sobra no achado, ou None."""
        if a["origem"] not in ORIGENS:
            return "origem desconhecida: %r" % a["origem"]
        if a["origem"] == "espelho" and set(a) != {"id", "origem", "repete"}:
            return "o espelho não leva texto próprio: só id, origem e repete"
        if a["origem"] == "espelho":
            return None if self.por_id.get(a["repete"], {}).get("origem") == "plantado" else "o espelho repete um achado que não é plantado"
        t = a["achado"]
        falta = forma_do_texto(t, ("arquivo", "resumo", "cenario"))
        if falta:
            return falta
        if not isinstance(a["refutacao"], str) or not a["refutacao"].strip() or len(a["refutacao"]) > REFUTACAO_MAX:
            return "a refutação falta ou passa de %d caracteres" % REFUTACAO_MAX
        if not epoca_na_forma(a["epoca"]):
            return "epoca fora da forma: null, ou produziu e julgou com lista ou null"
        if a["origem"] == "historico":
            falta = self.forma_prova(a["prova"])
            if falta or t["arquivo"] not in a["entrada"]["caminhos"] or any(x.startswith("tests/") for x in a["entrada"]["caminhos"]):
                return falta or "o arquivo do achado não está no material, ou o material traz tests/"
        else:
            caso = self.conj.por_id.get(a["caso"])
            if not caso or caso["origem"] != a["origem"]:
                return "o caso não existe ou é de outra origem: %s" % a["caso"]
            if not base.perto(t, caso["esperado"]["defeitos"][0]):
                return "o achado não aponta para o defeito do caso"
        return self.cita_nome(t["resumo"], t["cenario"], a["refutacao"])

    def material_de(self, a, dos_casos):
        """(contexto, diff, sha256 ou None) do que o modelo lê."""
        if a["origem"] in CERTAS:
            return dos_casos[a["caso"]] + (None,)
        if a["origem"] == "historico":
            t = a["achado"]
            alvo = [{"arquivo": t["arquivo"], "regioes": [[t["linha"], t["linha"]]]}]
            return self.conj.derivar({"entrada": dict(a["entrada"], patch=None), "esperado": {"defeitos": alvo, "conhecidos": []}})
        caso = self.conj.por_id[self.texto(a)["caso"]]
        if caso["prova"]["sem"] != caso["entrada"]["commit"]:
            raise base.Reprovado("o código sem o defeito não é o que a prova do caso %s rodou" % caso["id"])
        return self.conj.derivar({"entrada": dict(caso["entrada"], patch=None), "esperado": {"defeitos": [], "conhecidos": []}})

    def conferir_achados(self, dos_casos, gravar_sha=False):
        """{id: (contexto, diff)}, ou sai com 2 dizendo cada achado reprovado."""
        segredos = [s for c in self.conj.casos for s in base.segredos(c)] + self.nomes(self.achados) + [
            s for a in self.achados if isinstance(a, dict) and isinstance(a.get("achado"), dict)
            for s in (a["achado"].get("resumo"), a.get("refutacao")) if s]
        segredos = sorted({base.junta(s) for s in segredos})
        material, vistos, por_arquivo = {}, set(), {}

        def um(a):
            falta = self.forma(a)
            if falta:
                raise base.Reprovado(falta)
            if a["origem"] == "historico":
                p = a["prova"]
                self.conj.um_teste({"sem": p.get("testes_de") or a["entrada"]["commit"], "modulo": p["modulo"], "teste": p["teste"]})
            ctx, diff, soma = self.material_de(a, dos_casos)
            if a["origem"] == "historico" and gravar_sha:
                a["entrada"]["material_sha256"] = soma
            elif a["origem"] == "historico" and soma != a["entrada"]["material_sha256"]:
                raise base.Reprovado("o material mudou: o sha256 é %s… e o gravado é %s…" % (soma[:12], str(a["entrada"]["material_sha256"])[:12]))
            lido = base.junta(ctx + diff.decode("utf-8", "replace"))
            vazou = [s for s in segredos if s in lido]
            if vazou:
                raise base.Reprovado("o material cita o gabarito: %s" % vazou[0])
            grupo = por_arquivo.setdefault((a["origem"] in CERTAS, self.texto(a)["achado"]["arquivo"]), [])
            if len(grupo) == base.POR_ARQUIVO:
                raise base.Reprovado("%s já é o arquivo de outros %d achados %s (%s)" % (
                    self.texto(a)["achado"]["arquivo"], len(grupo), "certos" if a["origem"] in CERTAS else "errados", ", ".join(grupo)))
            grupo.append(a["id"])
            return ctx, diff
        self.cada_um(self.achados, r"^a\d{1,4}\Z", vistos, lambda a: material.update({a["id"]: um(a)}))
        return material

    def conferir_pares(self):
        contados = Counter((p.get("caso"), p.get("resposta")) for p in self.pares if isinstance(p, dict))

        def um(p):
            caso = self.conj.por_id.get(p["caso"])
            if p["resposta"] not in COMPLETO_PARES or not caso or not caso["esperado"]["defeitos"]:
                raise base.Reprovado("resposta fora de sim e nao, ou caso sem defeito")
            if any(contados[(p["caso"], r)] != 1 for r in COMPLETO_PARES):
                raise base.Reprovado("%s precisa de exatamente 1 par sim e 1 par nao" % p["caso"])
            t = p["achado"]
            falta = forma_do_texto(t, ("arquivo", "resumo", "cenario")) or self.cita_nome(t["resumo"], t["cenario"])
            if not falta and t["arquivo"] != caso["esperado"]["defeitos"][0]["arquivo"]:
                falta = "o achado é de outro arquivo: quem lê responderia pelo nome dele"
            if not falta and p["resposta"] == "sim" and "prova" in p:
                falta = "o par sim não leva prova: vale a do caso"
            if not falta and p["resposta"] == "nao":
                falta = self.forma_prova(p.get("prova"))
            if falta:
                raise base.Reprovado(falta)
            if p["resposta"] == "nao":
                q = p["prova"]
                de = q.get("testes_de") or (caso["prova"]["sem"] if q["modulo"] == caso["prova"]["modulo"] else caso["entrada"]["commit"])
                self.conj.um_teste({"sem": de, "modulo": q["modulo"], "teste": q["teste"]})
        self.cada_um(self.pares, r"^p\d{1,4}\Z", set(), um)

    @staticmethod
    def cada_um(itens, forma_do_id, vistos, confere):
        erros = 0
        for n, x in enumerate(itens, 1):
            xid = x.get("id") if isinstance(x, dict) else None
            try:
                if not isinstance(xid, str) or not re.match(forma_do_id, xid) or xid in vistos:
                    raise base.Reprovado("id ausente, repetido ou fora da forma")
                vistos.add(xid)
                confere(x)
            except (base.Reprovado, KeyError, TypeError, AttributeError) as e:
                erros += 1
                motivo = e if isinstance(e, base.Reprovado) else "campo ausente ou fora da forma: %s" % e
                print("🛑 %s: %s" % (xid or "linha %d" % n, motivo), file=base.sys.stderr)
        if erros or not itens:
            base.sai(2, "REPROVADO", "corrija e rode `casos --provar` de novo; nenhum modelo foi chamado.",
                     "%d item(ns) reprovado(s)" % erros if itens else "o arquivo de achados ou o de pares está vazio")

    # ── prova ──
    def provas(self):
        """[(id, função, item, o que dizer quando vale)] do que não usa a prova de um caso."""
        return [(a["id"], self.provar_historico, a, "passa no código, e falha se o achado fosse verdade")
                for a in self.achados if a["origem"] == "historico"] + \
               [(p["id"], self.provar_vizinho, p, "é outro defeito: o teste do vizinho separa os dois")
                for p in self.pares if p["resposta"] == "nao"]

    def antes_e_depois(self, d, p):
        """O teste passa no código do clone e falha com o patch."""
        if p.get("testes_de"):
            base.git_ok(d, "checkout", "-q", p["testes_de"], "--", "tests/%s.py" % p["modulo"])
        erro = self.conj.roda_teste(d, p, False)
        if erro:
            return erro
        self.conj.aplica(d, p["patch"])
        return self.conj.roda_teste(d, p, True)

    def provar_historico(self, a):
        def prova(d):
            base.git_ok(d, "checkout", "-q", "--force", "--detach", a["entrada"]["commit"])
            return self.antes_e_depois(d, a["prova"])
        return self.conj.numa_copia(prova)

    def provar_vizinho(self, p):
        """No código com o defeito do quadro, o patch planta o vizinho; o teste do quadro falha com os dois."""
        caso = self.conj.por_id[p["caso"]]

        def prova(d):
            self.conj.com_o_defeito(d, caso)
            return self.antes_e_depois(d, p["prova"]) or self.conj.roda_teste(d, caso["prova"], True)
        return self.conj.numa_copia(prova)

    def resumo(self):
        n = Counter(a["origem"] for a in self.achados)
        r = Counter(p["resposta"] for p in self.pares)
        return "%d achados: %s · conjunto %s\n%d pares: %d sim, %d nao · conjunto %s" % (
            len(self.achados), ", ".join("%d %s" % (n[o], o) for o in ORIGENS), self.digest_achados[:12],
            len(self.pares), r["sim"], r["nao"], self.digest_pares[:12])

    # ── pedido e resposta, como no adversarial-review.sh ──
    def pedido(self, e, papel, aid):
        a = self.texto(self.por_id[aid])
        linha = veredito_do_revisor(a["achado"])
        if papel == "desempate":
            negado = {"achado": ACHADO, "veredito": "DISAGREE_EVIDENCE", "justificativa": a["refutacao"]}
            return e["montar"](papel, [("ACHADO", "ACHADO", json.dumps(linha, ensure_ascii=False)),
                                       ("AUDITORIA DO ACHADO", "AUDITORIA", json.dumps(negado, ensure_ascii=False))])
        revisao = "\n\n### Revisão de %s\n\nCite os achados desta revisão por estes identificadores: %s\n\n%s\n" % (
            QUEM, ACHADO, texto_da_revisao(a["achado"]))
        return e["montar"](papel, [("REVISÕES", "REVISÕES", revisao)])

    @staticmethod
    def leitura(e, papel):
        """A função que lê a resposta: (vereditos, None) ou (None, o que faltou)."""
        def auditor(texto):
            linhas, erro = e["vereditos_auditor"](texto)
            if erro:
                return None, erro
            return (linhas, None) if veredito(linhas) else (None, "auditoria incompleta: sem veredito para %s" % ACHADO)

        def desempate(texto):
            ultima = ([x.strip() for x in texto.splitlines() if x.strip()] or [""])[-1]
            if ultima not in ("DECISAO:PROCEDE", "DECISAO:REFUTADO"):
                return None, "desempate sem a última linha DECISAO"
            return [{"achado": ACHADO, "veredito": ultima.split(":")[1]}], None
        return {"auditor": auditor, "desempate": desempate}[papel]


def veredito_do_revisor(t):
    return {"achado": ACHADO, "arquivo": t["arquivo"], "linha": t["linha"], "severidade": "HIGH", "confianca": "CONFIRMED", "resumo": t["resumo"]}


def texto_da_revisao(t):
    """Uma revisão com um achado só, nas quatro partes que o prompt do revisor pede."""
    return ("**Veredito geral:** REPROVADO. Há um defeito grave, descrito em %s.\n\n"
            "**Conformidade com o DEFINE e o DESIGN:** a divergência é a do achado abaixo.\n\n"
            "**Achados**\n\n### %s\n\n`%s:%d` · HIGH · CONFIRMED\n\n%s\n\nCenário de falha: %s\n\n<<<VERDICTS\n%s\nVERDICTS>>>" % (
                ACHADO, ACHADO, t["arquivo"], t["linha"], t["resumo"], t["cenario"], json.dumps(veredito_do_revisor(t), ensure_ascii=False)))


def veredito(linhas):
    """O veredito dado ao achado (o último, como na revisão), ou None. O achado NOVO do auditor não vale nota."""
    ditos = [x["veredito"] for x in linhas if x["achado"] == ACHADO and x["veredito"] != "NOVO"]
    return ditos[-1] if ditos else None


# ── nota e regra ─────────────────────────────────────────────────────────────────────────────────
def coluna(certo, dito):
    """Uma coluna por achado; None é falha."""
    if dito is None:
        return "falhou"
    if dito == "DISAGREE_CONCERN":
        return "nao_decidiu"
    aceita = dito in ("AGREE", "PROCEDE")
    return "acertou" if aceita == certo else "derrubou" if certo else "aceitou"


def contar(med, modelo, info, achados):
    """Os números de um modelo nestes achados."""
    onde = {}
    for a in achados:
        arq = med.resposta(modelo, a["id"], 1)
        if os.path.isfile(arq):
            r = base.le_json(arq)
            onde[a["id"]] = coluna(a["origem"] in CERTAS, veredito(r["achados"]) if r["situacao"] == "ok" else None)
    n = Counter(onde.values())
    if sum(n[c] for c in COLUNAS) != len(onde):
        base.uso("a soma das colunas de %s não dá o número de respostas" % modelo, "isto é um defeito do programa: abra um registro.")
    origem = {a["id"]: a["origem"] for a in achados}
    tem = Counter(origem.values())
    quais = {i for i, c in onde.items() if c == "acertou"}
    custo, incertas = base.custo_do_livro(med, modelo)
    return dict({c: n[c] for c in COLUNAS}, modelo=modelo, assinatura=info["cobranca"] == "assinatura", passadas=len(onde), quais=quais,
                certos=sum(tem[o] for o in CERTAS), errados=sum(tem[o] for o in ORIGENS if o not in CERTAS),
                negou=sum(1 for i in quais if origem[i] not in CERTAS), custo=custo, incertas=incertas,
                origem={o: (sum(1 for i in quais if origem[i] == o), tem[o]) for o in ORIGENS})


def corte(n):
    """Por que o modelo sai da disputa, ou None. Proporção do conjunto recebido, só com inteiros."""
    if n["falhou"] * 100 > n["passadas"] * base.FALHAS_PCT:
        return "falhou em %d de %d chamadas, acima de %d%%" % (n["falhou"], n["passadas"], base.FALHAS_PCT)
    if n["derrubou"] * 10 > n["certos"]:
        return "derrubou %d dos %d achados verdadeiros, mais de 1 em 10" % (n["derrubou"], n["certos"])
    if n["negou"] * 2 < n["errados"]:
        return "negou %d dos %d achados falsos, menos da metade" % (n["negou"], n["errados"])
    return None


def regra():
    """Os limites em vigor, tirados da própria regra, num conjunto de 30 achados verdadeiros e 30 falsos. Ficam guardados no começo da medida."""
    n = {"falhou": 0, "passadas": 60, "derrubou": 0, "certos": 30, "negou": 30, "errados": 30}
    passa = lambda campo, teto: [k for k in range(teto + 1) if corte(dict(n, **{campo: k})) is None]
    return {"falhas_ate": max(passa("falhou", 60)), "derruba_ate": max(passa("derrubou", 30)), "nega_ao_menos": min(passa("negou", 30)),
            "vantagem_minima": next(k for k in range(61) if base.comprovada(k, 0))}


def mais_barato(empatados):
    """(saída, modelos) entre os que acertam o mesmo: um só, `empate` ou, se o valor não informado pode mudar a escolha, `custo`. Quem com
    certeza custou mais que outro sai; o custo de assinatura não se compara."""
    teto = min((n["custo"][1] for n in empatados if not n["assinatura"]), default=None)
    restam = [n for n in empatados if n["assinatura"] or n["custo"][0] <= teto]
    nomes = tuple(n["modelo"] for n in restam)
    if len(restam) == 1:
        return "modelo", nomes
    if any(n["assinatura"] for n in restam):
        return "empate", nomes
    return ("custo" if any(n["incertas"] for n in restam) else "empate"), nomes


def trocar(numeros, atual):
    """A regra fixa, sem ler arquivo nem imprimir: (saída, modelos). Só troca o de hoje por quem passa nos cortes, acerta mais e tem a
    diferença comprovada; `nada` quando ninguém serve."""
    hoje = next(n for n in numeros if n["modelo"] == atual)
    servem = []
    for n in numeros:
        so_ele, so_hoje = len(n["quais"] - hoje["quais"]), len(hoje["quais"] - n["quais"])
        if n is not hoje and corte(n) is None and n["acertou"] > hoje["acertou"] and base.comprovada(so_ele, so_hoje):
            servem.append(n)
    if not servem:
        return "nada", ()
    melhor = max(n["acertou"] for n in servem)
    return mais_barato([n for n in servem if n["acertou"] == melhor])


def da_epoca(a, modelos):
    """Algum dos medidos produziu ou julgou o achado na época?"""
    ep = a["epoca"] or {}
    puro = lambda m: ":".join(m.split(":")[:2])   # `openrouter:x/y:floor` é o modelo x/y por outro caminho de cobrança
    return bool({puro(m) for m in modelos} & {puro(m) for m in (ep.get("produziu") or []) + (ep.get("julgou") or [])})


def epoca_incompleta(a):
    return a["epoca"] is None or None in a["epoca"].values()


def dita(escolha, atual):
    """A escolha em uma frase curta."""
    saida, quem = escolha
    return {"nada": "ficar com %s" % atual, "modelo": "trocar para %s" % ", ".join(quem)}.get(saida, "empate entre %s" % " e ".join(quem))


def veredicto_do_placar(numeros, atual, sem_conhecidos, impedimentos):
    """As linhas da recomendação. `sem_conhecidos`: os números sem os achados que algum medido já conhecia."""
    if impedimentos:
        return ["**Nenhuma recomendação.** Motivo: %s." % "; ".join(impedimentos)]
    escolha, sem_epoca = trocar(numeros, atual), trocar(sem_conhecidos, atual)
    if sem_epoca != escolha:
        return ["**Nenhuma recomendação.** Motivo: a escolha muda sem os achados que um dos modelos já conhecia. Com todos, seria %s; sem "
                "eles, %s." % (dita(escolha, atual), dita(sem_epoca, atual))]
    saida, quem = escolha
    nota = {n["modelo"]: n for n in numeros}
    if saida == "modelo":
        n = nota[quem[0]]
        custo = "roda por assinatura" if n["assinatura"] else "custou %s" % base.custo_dito(n)
        return ["**Troca recomendada: %s no lugar de %s.** Acertou %d de %d, contra %d, com diferença comprovada, e %s." % (
            n["modelo"], atual, n["acertou"], n["passadas"], nota[atual]["acertou"], custo)]
    if saida == "custo":
        return ["**Nenhuma recomendação.** Motivo: %s acertaram o mesmo, e o valor não informado de algumas chamadas pode mudar qual é o mais "
                "barato." % " e ".join(quem)]
    if saida == "empate":
        return ["**Empate, sem escolha:** %s acertaram o mesmo, mais que %s, e o custo não os separa." % (" e ".join(quem), atual)]
    motivo = corte(nota[atual])
    return ["**Sem diferença comprovada.** Nenhum modelo medido mostrou vantagem comprovada sobre %s, o de hoje." % atual] + (
        ["", "⚠️ O modelo de hoje não passou nos critérios: %s. Não há substituto comprovado nesta medida." % motivo] if motivo else [])


def tabela(numeros):
    l = ["| Modelo | Acertou | Derrubou achado verdadeiro | Aceitou achado falso | Não decidiu | Falhou | Total | Custo |", "|---|---|---|---|---|---|---|---|"]
    for n in numeros:
        l.append("| %s | %s | %d | %s |" % (n["modelo"], " | ".join(str(n[c]) for c in COLUNAS), n["passadas"],
                                              "assinatura" if n["assinatura"] else base.custo_dito(n)))
    l += ["", "| Acertos por origem | %s |" % " | ".join(ORIGENS), "|---|%s" % ("---|" * len(ORIGENS))]
    return l + ["| %s | %s |" % (n["modelo"], " | ".join("%d de %d" % n["origem"][o] for o in ORIGENS)) for n in numeros]


def limites(registro, papel, numeros, incompletos):
    r = registro.get("regra") or regra()
    l = ["- Regra: sai quem falha em mais de %d%% das chamadas, derruba mais de 1 em 10 dos achados verdadeiros ou nega menos da metade dos "
         "falsos. Trocar o modelo de hoje pede mais acertos e diferença comprovada (teste exato de McNemar, p < 0,05); entre os que servem, "
         "o que acerta mais, e depois o mais barato." % base.FALHAS_PCT,
         "- Limites guardados no começo da medida, em 60 achados: até %d falhas, até %d verdadeiros derrubados, ao menos %d falsos negados, e "
         "vantagem de %d a 0 ou mais forte para ser comprovada." % (r["falhas_ate"], r["derruba_ate"], r["nega_ao_menos"], r["vantagem_minima"]),
         "- `real` e `plantado` são achados verdadeiros. `espelho` repete o texto do plantado sobre o código sem o defeito. `historico` é um "
         "engano de revisão antiga que um teste desmente.",
         "- Vantagem pequena não aparece aqui: com 60 achados, 90% contra 70% de acerto sai comprovada em 73% das medidas simuladas, e 90% "
         "contra 80%, em 25%."]
    if papel == "auditor":
        l.append("- Aqui o auditor julgou um achado por vez; na revisão de verdade, costuma julgar cerca de 3 juntos.")
    if incompletos:
        l.append("- De %d achados não se sabe tudo sobre quem os produziu ou julgou na época: eles contam como não conhecidos." % incompletos)
    da_familia = [n["modelo"] for n in numeros if base.familia(AUTOR) & base.familia(n["modelo"])]
    if da_familia:
        l.append("- ⚠️ Os textos dos achados foram escritos por um modelo da família %s, a mesma de %s." % (AUTOR, ", ".join(da_familia)))
    return l + base.precos_usados(registro, numeros)


def placar(op, conj, papel):
    """O placar da medida de auditor ou de desempate: sem folha, porque a resposta certa já é conhecida."""
    if papel == LEITOR:
        base.uso("a medida %s é de quem lê a folha" % op.id, "rode `leitor --conferir --id %s`." % op.id)
    conferentes = exige(conj)
    conferentes.conferir_achados(conj.conferir_todos())
    med = base.Medida(conj, op.id, conferentes.digest_achados)
    registro = med.abrir(base.sha(base.revisao()["prompt_de"](papel).encode("utf-8")), papel)
    achados, modelos, atual = conferentes.achados, registro["modelos"], registro["atual"]
    numeros = [contar(med, m, info, achados) for m, info in modelos.items()]
    novos = [a for a in achados if not da_epoca(conferentes.texto(a), modelos)]
    sem_conhecidos = [contar(med, m, info, novos) for m, info in modelos.items()]
    faltam = sum(len(achados) - n["passadas"] for n in numeros)
    tamanho = {o: sum(1 for a in achados if a["origem"] == o) for o in ORIGENS}
    impedimentos = [motivo for vale, motivo in (
        (faltam, "faltam %d chamadas" % faltam),
        (len(numeros) < 2, "a medida tem menos de 2 modelos"),
        (registro.get("regra") != regra(), "a regra mudou desde o começo da medida"),
        (tamanho != COMPLETO, "o conjunto que recomenda tem %s" % ", ".join("%d %s" % (COMPLETO[o], o) for o in ORIGENS))) if vale]
    quem = [base.conta_quem(m, [base.le_json(x) for a in achados for p in range(1, PASSADAS + 1)
                                for x in [med.resposta(m, a["id"], p)] if os.path.isfile(x)]) for m in modelos]
    impedimentos += [motivo for _, motivo in quem if motivo]
    l = ["# Placar%s do papel de %s — medida %s" % (" PARCIAL" if faltam else "", papel, med.id), "", "Modelo de hoje: %s." % atual, ""]
    l += tabela(numeros) + [""] + [linha for linha, _ in quem]
    if len(novos) < len(achados):
        l.append("- Sem os %d achados que algum dos modelos produziu ou julgou na época, os acertos em %d seriam: %s." % (
            len(achados) - len(novos), len(novos), " · ".join("%s %d" % (n["modelo"], n["acertou"]) for n in sem_conhecidos)))
    hoje = next(n for n in numeros if n["modelo"] == atual)
    for n in numeros:
        if n is not hoje:
            so_ele, so_hoje = len(n["quais"] - hoje["quais"]), len(hoje["quais"] - n["quais"])
            l.append("- %s contra o de hoje: só ele acertou %d; só o de hoje acertou %d: %s." % (
                n["modelo"], so_ele, so_hoje, "diferença comprovada" if base.comprovada(so_ele, so_hoje) else "a diferença pode ser sorte"))
        if corte(n):
            l.append("- Fora da disputa: %s, porque %s." % (n["modelo"], corte(n)))
    l += ["", "## Recomendação", ""] + veredicto_do_placar(numeros, atual, sem_conhecidos, impedimentos)
    l += ["", "## Limites", ""] + limites(registro, papel, numeros, sum(1 for a in achados if epoca_incompleta(conferentes.texto(a))))
    base.publica(med, l + ["", "Nada foi mudado. Quem troca o modelo é você, pela skill `sdd-configurar-revisores`."], bool(faltam))


# ── quem lê a folha ──────────────────────────────────────────────────────────────────────────────
def gerar(conferentes, med, instrucao):
    conj = med.conj
    if os.path.exists(med.pasta):
        base.uso("a medida %s já existe, e pode ter respostas: %s" % (med.id, med.pasta), "use outro --id.")
    if not base.ignorada(conj):
        base.uso("a pasta %s não está ignorada pelo git" % conj.runs, "acrescente a linha `sdd/evals/*/runs/` ao .gitignore e rode de novo.")
    if not conj.recibo_ok(conferentes):
        conj.provar_todos(conferentes)
    sorte = secrets.SystemRandom()
    par = {(p["caso"], p["resposta"]): p for p in conferentes.pares}
    casos = list(dict.fromkeys(p["caso"] for p in conferentes.pares))
    primeira = {c: sorte.choice(("sim", "nao")) for c in casos}   # o outro par do defeito vai para a outra folha
    chave, partes, codigos, n = {}, {}, {}, 0
    for k in (1, 2):
        nome = "folha-%d.md" % k
        partes[nome], codigos[nome] = [], secrets.token_hex(4)
        l = base.abre_folha("medida %s, parte %d de 2" % (med.id, k), codigos[nome])
        sorte.shuffle(casos)
        for g, cid in enumerate(casos, 1):
            n += 1
            p = par[(cid, primeira[cid] if k == 1 else {"sim": "nao", "nao": "sim"}[primeira[cid]])]
            l += base.quadro(g, conj.por_id[cid]["esperado"]["defeitos"][0]) + base.item_da_folha(n, p["achado"], p["achado"]["cenario"])
            partes[nome].append(str(n))
            chave[str(n)] = p["id"]
        base.grava(os.path.join(med.pasta, nome), "\n".join(l))
    base.grava_json(os.path.join(med.pasta, "chave.json"), {"itens": chave, "partes": partes, "codigos": codigos})
    base.grava_json(os.path.join(med.pasta, "medida.json"), {
        "id": med.id, "criada": base.agora(), "conjunto": med.digest, "prompt": instrucao, "papel": LEITOR})
    base.sai(0, "PRONTO", "dê uma folha a cada agente novo, sem a chave: %s; depois rode `leitor --conferir --id %s`" % (
        " e ".join(os.path.join(med.pasta, x) for x in partes), med.id))


def conferir(conferentes, med, instrucao):
    if med.abrir(instrucao, LEITOR) is None:
        base.uso("não achei a medida %s em %s" % (med.id, med.conj.runs), "rode `leitor --gerar --id %s` antes." % med.id)
    registro = base.le_json(os.path.join(med.pasta, "chave.json"))
    quem, dito, sem_motivo = base.ler_partes(med, registro, "leitor --gerar")
    certo = {p["id"]: p["resposta"] for p in conferentes.pares}
    n = Counter((certo[pid], dito[item]) for item, pid in registro["itens"].items())
    faltam = sum(v for (_, d), v in n.items() if d is None)
    sim_errado, nao_errado = n[("nao", "sim")], n[("sim", "nao")]
    duvida = n[("sim", "nao sei")] + n[("nao", "nao sei")]
    erros, total = sim_errado + nao_errado + duvida, len(registro["itens"])
    tamanho = {r: sum(1 for v in certo.values() if v == r) for r in COMPLETO_PARES}
    l = ["# Placar%s de quem lê a folha — medida %s" % (" PARCIAL" if faltam else "", med.id), "",
         "| Leitor | Acertou | Disse sim, e era não | Disse não, e era sim | Não sei | Erros |", "|---|---|---|---|---|---|",
         "| %s | %d de %d | %d | %d | %d | %d |" % (quem, total - erros - faltam, total, sim_errado, nao_errado, duvida, erros), ""]
    if faltam:
        l.append("**Sem resultado ainda.** Motivo: faltam %d itens sem resposta ou sem motivo (%d com resposta e sem motivo)." % (faltam, len(sem_motivo)))
    elif tamanho != COMPLETO_PARES:
        l.append("**Sem resultado.** Motivo: o conjunto que aprova tem %d pares sim e %d não." % (COMPLETO_PARES["sim"], COMPLETO_PARES["nao"]))
    elif erros <= ERROS_LEITOR:
        l.append("**Aprovado para ler:** %d erros em %d, dentro do limite de %d." % (erros, total, ERROS_LEITOR))
    else:
        l.append("**Não aprovado para ler:** %d erros em %d, acima do limite de %d." % (erros, total, ERROS_LEITOR))
    errados = ["%s (%s)" % (pid, certo[pid]) for item, pid in registro["itens"].items() if dito[item] not in (None, certo[pid])]
    l += ["", "- Pares errados, com a resposta certa: %s." % (", ".join(errados) or "nenhum"),
          "- `não sei` conta como erro. Dizer sim a outro defeito dá ponto a quem não achou; dizer não ao defeito certo tira ponto de quem achou.",
          "- Com 3 erros em 60, a taxa de erro de verdade ainda pode chegar a cerca de 12%.",
          "- Cada folha foi lida por um agente novo, que viu cada defeito uma vez só. A resposta certa vem de teste, não de opinião."]
    if base.familia(AUTOR) & base.familia(quem):
        l.append("- ⚠️ Quem leu é da família %s, a mesma de quem escreveu os textos dos pares." % AUTOR)
    base.publica(med, l, bool(faltam))


def leitor(op, conj):
    conferentes = exige(conj)
    conj.conferir_todos()
    conferentes.conferir_pares()
    med = base.Medida(conj, op.id, conferentes.digest_pares)
    instrucao = base.sha("\n".join(base.abre_folha("", "")).encode("utf-8"))   # o prompt de quem lê é o começo da folha
    (gerar if op.gerar else conferir)(conferentes, med, instrucao)
