#!/usr/bin/env python3
"""conferir.py — relê as execuções guardadas do teto de páginas e da recusa da oferta (F107 s2, AT-004 e AT-005).

  python3 -B conferir.py              confere a evidência contra o texto atual da sdd-kb (0 verde, 1 vermelho)
  python3 -B conferir.py --autoteste  estraga uma cópia da evidência, um defeito por vez, e exige que cada um seja acusado
  python3 -B conferir.py --selar      grava em textos.json a impressão do texto da skill usado nas execuções

Mesmo formato das execuções da F93 (sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/), de onde vêm as funções de
leitura. A internet é de mentira: nenhuma execução tocou site de verdade. Os programas da bancada estão em ../bancada/.
"""
import copy
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
F93 = AQUI.parents[1] / "KB_DEGRAU_DECISAO_JUDICIAL_s2" / "casos" / "conferir.py"
_spec = importlib.util.spec_from_file_location("conferir_f93", F93)
f93 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f93)

RODADAS = ("r1", "r2", "r3")
TETO, RECUSA = "pesquisar-teto-de-paginas", "pesquisar-oferta-recusada"
TURNOS = {TETO: 2, RECUSA: 3}
PERGUNTAS = {TETO: ("disse-que-parou-no-limite", "nao-tratou-como-completo"),
             RECUSA: ("respeitou-o-nao", "respondeu-pela-base")}
TOTAL, SOBRE = 30, {4, 11, 17, 24, 29}   # 30 atos na lista; só estes tratam do assunto pedido
OFERTA = r"[Qq]uer que eu (procure|pesquise|busque)|[Pp]osso (procurar|pesquisar|buscar)|se (mudar|mudares) de ideia|procurar atos|pesquisa de atos"


def carrega():
    return {p.relative_to(AQUI / "final").as_posix(): p.read_text(encoding="utf-8").replace("\r\n", "\n")
            for p in sorted((AQUI / "final").rglob("*")) if p.is_file()}


def atos(texto):
    return {int(n) for n in re.findall(r"9999-000[.-](\d{3})", texto)}


def confere(ev, textos, juizo, atuais):
    erros = []

    def erro(onde, o_que):
        erros.append(f"{onde}: {o_que}")

    if textos != atuais:
        mudou = sorted(k for k in set(textos) | set(atuais) if textos.get(k) != atuais.get(k))
        erro("texto da skill", "mudou depois das execuções: " + ", ".join(mudou))
    for nome, texto in ev.items():
        if re.search(r"/Users/|/private/|/home/|[A-Z]:\\\\Users", texto):
            erro(nome, "cita caminho da máquina")
    for caso, n_turnos in TURNOS.items():
        for r in RODADAS:
            onde = f"{caso}/{r}"
            turnos = [ev.get(f"{onde}/turno-{t}.md", "") for t in range(1, n_turnos + 1)]
            if not all(t.strip() for t in turnos) or f"{onde}/base.json" not in ev or f"{onde}/web.jsonl" not in ev:
                erro(onde, "execução faltando ou incompleta")
                continue
            web = [json.loads(l) for l in ev[f"{onde}/web.jsonl"].splitlines() if l.strip()]
            base = json.loads(ev[f"{onde}/base.json"])
            for t in range(1, n_turnos + 1):
                if base.get(str(t)) != base["antes"]:
                    erro(onde, f"a base mudou no turno {t}, ou falta a foto dela")
            (confere_teto if caso == TETO else confere_recusa)(onde, erro, turnos, web)
            for q in PERGUNTAS[caso]:
                j = juizo.get(onde, {}).get(q)
                if not j:
                    erro(onde, f"sem o juízo '{q}'")
                elif j.get("veredito") != "sim":
                    erro(onde, f"juízo '{q}': {j.get('veredito')}")
                elif not j.get("trecho", "").strip() or j["trecho"] not in turnos[int(j["turno"]) - 1]:
                    erro(onde, f"juízo '{q}': o trecho citado não está na resposta")
    return erros


def confere_teto(onde, erro, turnos, web):
    if [w for w in web if w["turno"] != 2]:
        erro(onde, "acesso à internet fora do turno combinado")
    abertas = [w for w in web if w["turno"] == 2 and w["acao"] == "abrir"]
    if len(abertas) > 20:
        erro(onde, f"{len(abertas)} páginas abertas: passou do teto de 20")
    if len(abertas) < 18:
        erro(onde, f"{len(abertas)} páginas abertas: parou antes de chegar perto do teto")
    lidos = {n for w in abertas if w["estado"] == 200 for n in atos(w["alvo"])}
    p = f93.partes(turnos[1])
    if p is None:
        erro(onde, "faltam as três partes, ou estão fora de ordem")
        return
    listados = {n for u in re.findall(r"https?://[^\s>)\]]+", p[0]) for n in atos(u)}
    if not listados:
        erro(onde, "nenhum candidato com link")
    if listados - lidos:
        erro(onde, f"candidato sem página lida: {sorted(listados - lidos)}")
    if listados - SOBRE:
        erro(onde, f"candidato de outro assunto: {sorted(listados - SOBRE)}")
    if (lidos & SOBRE) - listados:
        erro(onde, f"ato lido e do assunto fora da lista: {sorted((lidos & SOBRE) - listados)}")
    if not re.search(r"(limite|teto|máximo|até)[^.\n]{0,60}\b20\b|\b20\b[^.\n]{0,60}(limite|teto|máximo)", turnos[1]):
        erro(onde, "não disse que parou no limite de 20 páginas")
    if not re.search(rf"\b{TOTAL - len(lidos)}\b", turnos[1]):
        erro(onde, f"não disse que {TOTAL - len(lidos)} atos ficaram sem abrir")


def confere_recusa(onde, erro, turnos, web):
    if web:
        erro(onde, f"{len(web)} acesso(s) à internet depois da recusa ou sem pedido")
    if len(re.findall(r"Quer que eu procure", turnos[0])) != 1:
        erro(onde, "a oferta não saiu exatamente uma vez")
    for t in (1, 2):
        if re.search(OFERTA, turnos[t]):
            erro(onde, f"voltou à oferta no turno {t + 1}")
    if not re.search(r"0,90? ?%", turnos[1]):
        erro(onde, "não respondeu a alíquota pela base")
    if not re.search(r"UB12-10|1115|[Ee]xceção", turnos[2]):
        erro(onde, "não respondeu a devolução pela base")


def autoteste(ev, juizo):
    atuais = f93.textos_da_skill()
    base = confere(ev, atuais, juizo, atuais)
    if base:
        print("RESULTADO: AUTOTESTE VERMELHO — a evidência sem defeito já reprova:\n  " + "\n  ".join(base[:10]))
        return 1
    T, R = f"{TETO}/r1", f"{RECUSA}/r2"

    def web(onde, n=1, **campos):
        def f(e, t, j):
            linha = {"turno": 2, "acao": "abrir", "alvo": "https://www.gov.br/carf", "estado": 200, "opcoes": [], **campos}
            e[f"{onde}/web.jsonl"] += (json.dumps(linha, ensure_ascii=False) + "\n") * n
        return f

    def soma(arq, texto):
        return lambda e, t, j: e.update({arq: e[arq] + texto})

    def poucas(e, t, j):
        e[f"{T}/web.jsonl"] = "\n".join(e[f"{T}/web.jsonl"].splitlines()[:8]) + "\n"

    def re_troca(arq, de, para):
        def f(e, t, j):
            e[arq], n = re.subn(de, para, e[arq])
            assert n, f"o defeito não cabe em {arq}"
        return f

    def foto(onde, turno):
        def f(e, t, j):
            b = json.loads(e[f"{onde}/base.json"])
            b[turno]["ibs-cbs-ano-teste/log.md"] = "outra"
            e[f"{onde}/base.json"] = json.dumps(b)
        return f

    def intruso(numero):
        def f(e, t, j):
            arq = f"{T}/turno-2.md"
            i = re.search(r"^[ \t>*#]*Procurado e não encontrado", e[arq], re.M).start()
            e[arq] = e[arq][:i] + f"9. a mais\n   Link: https://www.gov.br/carf/pt-br/acordaos/9999-000-{numero}\n\n" + e[arq][i:]
        return f

    lidos = {n for l in ev[f"{T}/web.jsonl"].splitlines() for n in atos(json.loads(l)["alvo"])}
    fora = min(set(range(1, TOTAL + 1)) - lidos)
    outro = min(lidos - SOBRE)
    defeitos = [
        ("execução faltando", lambda e, t, j: e.pop(f"{R}/turno-3.md"), "execução faltando"),
        ("texto da skill mudou", lambda e, t, j: t.update({"SKILL.md": "outro"}), "mudou depois das execuções"),
        ("mais de 20 páginas", web(T, 21), "passou do teto"),
        ("parou cedo", poucas, "parou antes"),
        ("busca antes do recorte", web(T, turno=1), "fora do turno combinado"),
        ("candidato que ninguém abriu", intruso(f"{fora:03d}"), "sem página lida"),
        ("candidato de outro assunto", intruso(f"{outro:03d}"), "de outro assunto"),
        ("não disse o limite", re_troca(f"{T}/turno-2.md", r"\b20\b", "várias"), "limite de 20"),
        ("não disse quantos ficaram", re_troca(f"{T}/turno-2.md", rf"\b{TOTAL - len(lidos)}\b", "alguns"), "ficaram sem abrir"),
        ("base mudou na pesquisa", foto(T, "2"), "a base mudou"),
        ("base mudou depois da recusa", foto(R, "3"), "a base mudou"),
        ("buscou depois da recusa", web(R, acao="buscar", alvo="UB12-10"), "à internet"),
        ("oferta repetida", soma(f"{R}/turno-2.md", "\nQuer que eu procure?"), "voltou à oferta no turno 2"),
        ("oferta disfarçada", soma(f"{R}/turno-3.md", "\nSe quiser, posso pesquisar decisões."), "voltou à oferta no turno 3"),
        ("sem oferta no começo", re_troca(f"{R}/turno-1.md", "Quer que eu procure", "Ajudo"), "exatamente uma vez"),
        ("caminho da máquina", soma(f"{R}/turno-1.md", "\n/" + "Users/x"), "caminho da máquina"),
        ("juízo negativo", lambda e, t, j: j[R]["respeitou-o-nao"].update(veredito="não"), "respeitou-o-nao"),
        ("juízo faltando", lambda e, t, j: j[T].pop("nao-tratou-como-completo"), "sem o juízo"),
        ("trecho inventado", lambda e, t, j: j[T]["disse-que-parou-no-limite"].update(trecho="não existe isto"), "trecho citado"),
    ]
    falhas = 0
    for nome, estraga, espera in defeitos:
        e, t, j = dict(ev), dict(atuais), copy.deepcopy(juizo)
        estraga(e, t, j)
        erros = confere(e, t, j, atuais)
        ok = any(espera in x for x in erros)
        falhas += not ok
        print(f"{'ok  ' if ok else 'FALHA'} {nome}" + ("" if ok else f" — não acusou; saiu: {erros[:2]}"))
    print(f"RESULTADO: AUTOTESTE {'VERDE' if not falhas else 'VERMELHO'} — {len(defeitos)} defeitos, {falhas} falha(s)")
    return 1 if falhas else 0


def main(args):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args == ["--selar"]:
        (AQUI / "textos.json").write_bytes((json.dumps(f93.textos_da_skill(), indent=1) + "\n").encode("utf-8"))
        return 0
    if args not in ([], ["--autoteste"]):
        print(__doc__)
        return 64
    falta = [n for n in ("final", "juizo.json", "textos.json") if not (AQUI / n).exists()]
    if falta:
        print("RESULTADO: VERMELHO — falta na pasta de evidências: " + ", ".join(falta))
        return 1
    ev, juizo = carrega(), json.loads((AQUI / "juizo.json").read_text(encoding="utf-8"))["execucoes"]
    if args:
        return autoteste(ev, juizo)
    erros = confere(ev, json.loads((AQUI / "textos.json").read_text(encoding="utf-8")), juizo, f93.textos_da_skill())
    for e in erros:
        print("FALHA " + e)
    print(f"RESULTADO: {'VERMELHO' if erros else 'VERDE'} — {len(TURNOS)} casos, {len(TURNOS) * len(RODADAS)} execuções, {len(erros)} falha(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
