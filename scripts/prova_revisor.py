#!/usr/bin/env python3
"""Mede modelos no papel de revisor externo, contra casos com defeito conhecido (F106 s1).

Uso (de quem mantém o pacote; o `init` não copia scripts/ para o projeto do aluno):
  python3 scripts/prova_revisor.py casos [--provar] [--gravar-sha]
  python3 scripts/prova_revisor.py rodar --modelo ENGINE[:MODELO] [--modelo …] [--id ID] [--teto US$] [--paralelo N]
                                         [--chamadas N] [--ok-gasto]
  python3 scripts/prova_revisor.py corrigir --id ID
  python3 scripts/prova_revisor.py placar --id ID
  (todos aceitam --pasta DIR; o padrão é sdd/evals/SDD_EVAL_REVIEW)

  casos      confere os casos e o material de cada um; --provar roda o teste de cada caso com e sem o defeito;
             --gravar-sha escreve no cases.jsonl o sha256 do material (só ao montar ou mudar um caso)
  rodar      sem --ok-gasto, só mostra a estimativa; com ele, faz as chamadas que faltam e guarda cada resposta em
             runs/<id>/ (fora do git). O teto vale por modelo e por medida; no modelo por assinatura, vale --chamadas
  corrigir   grava a folha de leitura (sem dizer o modelo) e a chave dela: todo achado no arquivo do defeito é lido
  placar     junta a folha respondida e conta por modelo e por origem; ponto só com `sim` na leitura; nunca recomenda modelo

O pedido e a leitura da resposta são os do sdd/bin/adversarial-review.sh, lidos de lá na hora: a prova mede o revisor
que está em uso. A chave do OpenRouter vem só do ambiente (OPENROUTER_API_KEY), e este programa nunca a lê.

Exit: 0 pronto · 2 caso reprovado · 3 falta algo da pessoa (OK do gasto, resposta na folha) · 4 parou antes do fim (teto,
credencial, crédito, rede) · 64 uso.
Desenho: DESIGN_SDD_EVAL_REVIEW.
"""
from __future__ import annotations

import argparse
import ast
import datetime
import hashlib
import json
import os
import re
import secrets
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from decimal import ROUND_HALF_UP, Decimal, DefaultContext, InvalidOperation, setcontext

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADVERSARIAL = os.path.join(RAIZ, "sdd", "bin", "adversarial-review.sh")
BASH = os.environ.get("SDD_PROVA_BASH") or shutil.which("bash") or "bash"
ESPERA = float(os.environ.get("SDD_PROVA_ESPERA") or "20")   # entre tentativas no limite passageiro
PASSADAS = 3
MAIORIA = 2
PERTO = 10              # linhas entre o achado e a região do defeito
AMOSTRA = 10
TENTATIVAS = 3
PENDENTES_SEGUIDAS = 3
MILHAO = Decimal(1000000)
VALOR_MAX, CASAS_MAX = Decimal(1000000), 50   # em dólares; fora disso não é preço nem teto, e a conta caberia mal na precisão
DefaultContext.prec = 100   # vale também para as threads: nenhuma soma de valores aceitos é arredondada
setcontext(DefaultContext)
ORIGENS = ("real", "plantado", "limpo")
# erros que o OpenRouter documenta e não cobra (docs/guides/features/zero-completion-insurance, 2026-12-29); outro 5xx, como o 504
# de um intermediário, pode esconder uma chamada que terminou e foi cobrada
SEM_COBRANCA = (408, 429, 500, 502, 503)
CORTE_CONTEXTO = "\n## Revision History"
FUNCOES = ("ler", "prompt_de", "cercado", "material", "montar", "invocar", "adapter_cmd", "bloco", "vereditos_revisor",
           "ler_registry", "relativo", "resolve")
CONSTANTES = ("PROMPTS_VERSAO", "CHAVES_REV", "COLUNAS")
# As opções do `congelar` da revisão: o mesmo diff, byte a byte, em qualquer máquina (o teste compara os dois pedidos).
DIFF = ["-c", "core.quotepath=true", "-c", "diff.suppressBlankEmpty=false", "-c", "core.attributesFile=/dev/null", "diff",
        "--binary", "--no-color", "--no-ext-diff", "--no-renames", "--diff-algorithm=myers", "--indent-heuristic",
        "--src-prefix=a/", "--dst-prefix=b/", "-U3", "--inter-hunk-context=0", "-O/dev/null", "--no-textconv"]


class Reprovado(Exception):
    """Caso que não serve: a mensagem diz o caso e o motivo."""


def sai(rc, palavra, seta, motivo=None):
    canal = sys.stdout if rc == 0 else sys.stderr
    if motivo:
        print("🛑 prova_revisor: " + motivo, file=canal)
    print("RESULTADO: " + palavra, file=canal)
    print("→ " + seta, file=canal)
    sys.exit(rc)


def uso(motivo, seta="rode `python3 scripts/prova_revisor.py --help` para ver o uso."):
    sai(64, "PAROU", seta, motivo)


def agora():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(*partes):
    h = hashlib.sha256()
    for p in partes:
        h.update(p + b"\0")
    return h.hexdigest()


def junta(texto):
    """Minúsculas e um espaço só: quebra de linha e recuo não escondem um trecho copiado."""
    return " ".join(texto.lower().split())


def grava(caminho, texto):
    """Troca o arquivo de uma vez: uma queda no meio nunca deixa meia resposta."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho + ".tmp", "w", encoding="utf-8", newline="\n") as h:
        h.write(texto)
    os.replace(caminho + ".tmp", caminho)


def grava_json(caminho, dado):
    grava(caminho, json.dumps(dado, ensure_ascii=False, indent=1) + "\n")


def le_json(caminho):
    with open(caminho, encoding="utf-8") as h:
        return json.load(h)


# ── dinheiro: só decimal exato ───────────────────────────────────────────────────────────────────
def decimal(v):
    """O valor em Decimal de 0 a VALOR_MAX, ou None. Um float nunca entra na conta."""
    if isinstance(v, (bool, float)) or v is None:
        return None
    try:
        d = Decimal(v)
    except (InvalidOperation, TypeError, ValueError):
        return None
    return d if d.is_finite() and 0 <= d <= VALOR_MAX and d.as_tuple().exponent >= -CASAS_MAX else None


def usd(d):
    """4 casas, metade para cima; um custo maior que zero nunca aparece como zero."""
    m = d.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    return "menos de US$ 0.0001" if d > 0 and m == 0 else "US$ %s" % m


# ── git ──────────────────────────────────────────────────────────────────────────────────────────
def git(repo, *args, env=None):
    r = subprocess.run(["git", "-C", repo] + list(args), capture_output=True, env=env, stdin=subprocess.DEVNULL)
    return r.returncode, r.stdout, r.stderr.decode("utf-8", "replace").strip()


def git_ok(repo, *args, env=None):
    rc, out, err = git(repo, *args, env=env)
    if rc != 0:
        raise Reprovado("o git não respondeu (%s): %s" % (" ".join(args[:3]), err[:200]))
    return out


# ── a revisão em uso: as funções dela, sem copiar ────────────────────────────────────────────────
def revisao():
    """Um espaço de nomes com as funções do adversarial-review.sh que montam o pedido, chamam a engine e leem o bloco."""
    with open(ADVERSARIAL, encoding="utf-8") as h:
        fonte = h.read().split("<<'PY'\n", 1)[-1].rsplit("\nPY", 1)[0]
    nos, achados = [], set()
    for n in ast.parse(fonte).body:
        nome = n.name if isinstance(n, ast.FunctionDef) else \
            getattr(n.targets[0], "id", "") if isinstance(n, ast.Assign) else ""
        if nome in FUNCOES and isinstance(n, ast.FunctionDef) or nome in CONSTANTES and isinstance(n, ast.Assign):
            nos.append(n)
            achados.add(nome)
    falta = sorted(set(FUNCOES + CONSTANTES) - achados)
    if falta:
        uso("o adversarial-review.sh não tem mais: %s" % ", ".join(falta),
            "acerte FUNCOES e CONSTANTES em scripts/prova_revisor.py com os nomes novos.")
    registry = os.environ.get("SDD_PROVA_REGISTRY") or os.path.join(RAIZ, "sdd", "review", "registry.tsv")
    e = {"os": os, "re": re, "json": json, "secrets": secrets, "subprocess": subprocess, "signal": signal, "sys": sys,
         "BASH": BASH, "ADAPTERS": os.path.join(RAIZ, "sdd", "bin", "adapters"), "uso": uso, "raiz": RAIZ,
         "registry": registry, "prompts_dir": os.path.join(RAIZ, "sdd", "review", "prompts"), "GUIA_DESIGN": False}
    exec(compile(ast.Module(body=nos, type_ignores=[]), ADVERSARIAL, "exec"), e)
    e["REG"], e["ORDEM"] = e["ler_registry"]()
    return e


# ── casos ────────────────────────────────────────────────────────────────────────────────────────
def segredos(caso):
    """O que o material de nenhum caso pode trazer: id, teste, títulos e cada frase da explicação do defeito pontuado."""
    esp = caso["esperado"]
    frases = [f for d in esp["defeitos"] for f in re.split(r"(?<=[.;:!?])\s+", d["explicacao"])]
    return [s for s in [caso["id"], caso["prova"].get("teste")] + [x["titulo"] for x in esp["defeitos"] + esp["conhecidos"]] + frases if s]


class Conjunto:
    def __init__(self, pasta):
        self.pasta = os.path.abspath(pasta)
        self.arquivo = os.path.join(self.pasta, "cases.jsonl")
        self.runs = os.path.join(self.pasta, "runs")
        if not os.path.isfile(self.arquivo):
            uso("não achei os casos em %s" % self.arquivo)
        rc, out, _ = git(self.pasta, "rev-parse", "--show-toplevel")
        if rc != 0:
            uso("%s não está num repositório git" % self.pasta)
        self.repo = out.decode("utf-8", "replace").strip()
        with open(self.arquivo, "rb") as h:
            bruto = h.read().replace(b"\r\n", b"\n")
        self.casos = []
        for n, ln in enumerate(bruto.decode("utf-8", "replace").splitlines(), 1):
            if ln.strip():
                try:
                    self.casos.append(json.loads(ln))
                except ValueError:
                    uso("cases.jsonl:%d não é JSON" % n)
        partes = [bruto]
        for c in self.casos:
            nome = (c.get("entrada") or {}).get("patch") if isinstance(c, dict) else None
            if nome and os.path.isfile(os.path.join(self.pasta, nome)):
                partes.append(self.patch(nome))
        self.digest = sha(*partes)
        self.por_id = {c.get("id"): c for c in self.casos if isinstance(c, dict)}

    def patch(self, nome):
        with open(os.path.join(self.pasta, nome), "rb") as h:
            return h.read().replace(b"\r\n", b"\n")

    def forma(self, c):
        """O que falta ou sobra no caso, ou None."""
        try:
            e, p, d, k = c["entrada"], c["prova"], c["esperado"]["defeitos"], c["esperado"]["conhecidos"]
            if c["origem"] not in ORIGENS:
                return "origem desconhecida: %r" % c["origem"]
            limpo = c["origem"] == "limpo"
            if c["tipo"] != ("nao_deve_ocorrer" if limpo else "deve_ocorrer"):
                return "o tipo não combina com a origem"
            if not limpo and len(d) != 1 or limpo and d:
                return "tem %d defeitos pontuados (é 1 no caso com defeito e 0 no limpo)" % len(d)
            if not p.get("modulo") or not p.get("sem") or not limpo and not p.get("teste"):
                return "não tem prova: faltam o módulo, o teste ou o commit sem o defeito"
            if limpo and p["sem"] != e["commit"]:
                return "a prova do caso limpo é de outro commit: tem de ser o mesmo do material"
            if bool(e["patch"]) != (c["origem"] == "plantado"):
                return "só o caso plantado tem patch"
            if not e["caminhos"] or any(x.startswith("tests/") for x in e["caminhos"]):
                return "o material não pode ficar vazio nem trazer tests/"
            for x in d + k:
                if x["arquivo"] not in e["caminhos"] or not x["titulo"] or not x["regioes"] or \
                        any(len(r) != 2 or not 1 <= r[0] <= r[1] for r in x["regioes"]):
                    return "gabarito sem título, com arquivo fora do material ou com região inválida"
            e["base"], e["commit"], e["contexto"], e["material_sha256"]
        except (KeyError, TypeError, AttributeError) as x:
            return "campo ausente ou fora da forma: %s" % x
        return None

    def derivar(self, c):
        """(contexto, diff em bytes, sha256 do material). O diff vai da base à árvore com o defeito."""
        e = c["entrada"]
        ctx = ""
        for doc in e["contexto"]:
            t = git_ok(self.repo, "show", "%s:%s" % (doc["commit"], doc["caminho"])).decode("utf-8", "replace")
            ctx += "### %s\n\n%s\n\n" % (doc["caminho"].rsplit("/", 1)[-1], t.split(CORTE_CONTEXTO, 1)[0])
        tmp = tempfile.mkdtemp(prefix="sdd-prova-")
        try:
            env = dict(os.environ, GIT_ATTR_NOSYSTEM="1")
            arvore = e["commit"]
            if e["patch"]:   # índice e objetos temporários: nada é escrito no .git
                obj = git_ok(self.repo, "rev-parse", "--git-path", "objects").decode("utf-8", "replace").strip()
                obj = obj if os.path.isabs(obj) else os.path.join(self.repo, obj)
                os.makedirs(os.path.join(tmp, "obj"))
                env.update(GIT_INDEX_FILE=os.path.join(tmp, "index"), GIT_OBJECT_DIRECTORY=os.path.join(tmp, "obj"),
                           GIT_ALTERNATE_OBJECT_DIRECTORIES=os.path.abspath(obj))
                with open(os.path.join(tmp, "p"), "wb") as h:
                    h.write(self.patch(e["patch"]))
                git_ok(self.repo, "read-tree", e["commit"], env=env)
                git_ok(self.repo, "apply", "--cached", "--whitespace=nowarn", os.path.join(tmp, "p"), env=env)
                arvore = git_ok(self.repo, "write-tree", env=env).decode().strip()
            diff = git_ok(self.repo, *DIFF, e["base"], arvore, "--", *e["caminhos"], env=env)
            for x in c["esperado"]["defeitos"] + c["esperado"]["conhecidos"]:
                linhas = git_ok(self.repo, "show", "%s:%s" % (arvore, x["arquivo"]), env=env).count(b"\n")
                if any(r[1] > linhas for r in x["regioes"]):
                    raise Reprovado("a região do gabarito passa do fim de %s" % x["arquivo"])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        if not diff.strip():
            raise Reprovado("o diff do material está vazio")
        return ctx, diff, sha(ctx.encode("utf-8"), diff)

    def conferir(self, c, gravar_sha=False):
        """Reprova o caso que não serve; devolve (contexto, diff)."""
        falta = self.forma(c)
        if falta:
            raise Reprovado(falta)
        ctx, diff, soma = self.derivar(c)
        if gravar_sha:
            c["entrada"]["material_sha256"] = soma
        elif soma != c["entrada"]["material_sha256"]:
            raise Reprovado("o material mudou: o sha256 é %s… e o gravado é %s…" % (soma[:12], str(c["entrada"]["material_sha256"])[:12]))
        texto = junta(ctx + diff.decode("utf-8", "replace"))
        vazou = [s for outro in self.casos if not self.forma(outro) for s in segredos(outro) if junta(s) in texto]
        if vazou:
            raise Reprovado("o material cita o gabarito: %s" % vazou[0])
        return ctx, diff

    def conferir_todos(self, gravar_sha=False):
        """{id: (contexto, diff)}, ou sai com 2 dizendo cada caso reprovado."""
        material, erros, vistos = {}, 0, set()
        for n, c in enumerate(self.casos, 1):
            cid = c.get("id") if isinstance(c, dict) else None
            try:
                if not isinstance(cid, str) or not re.match(r"^[a-z0-9-]{1,40}\Z", cid) or cid in vistos:
                    raise Reprovado("id ausente, repetido ou fora da forma")
                vistos.add(cid)
                material[cid] = self.conferir(c, gravar_sha)
            except Reprovado as e:
                erros += 1
                print("🛑 %s: %s" % (cid or "linha %d" % n, e), file=sys.stderr)
        if erros or not self.casos:
            sai(2, "REPROVADO", "corrija os casos e rode `casos --provar` de novo; nenhum modelo foi chamado.",
                "%d caso(s) reprovado(s)" % erros if self.casos else "o cases.jsonl não tem nenhum caso")
        return material

    # ── prova: o teste falha com o defeito e passa sem ele ──
    def provar(self, c):
        """None quando a prova vale; senão, o motivo."""
        p, e = c["prova"], c["entrada"]
        limpo = c["origem"] == "limpo"
        tmp = tempfile.mkdtemp(prefix="sdd-prova-")
        try:
            d = os.path.join(tmp, "r")
            git_ok(self.repo, "clone", "-q", "--shared", "--no-checkout", self.repo, d)
            lados = [("sem", p["sem"])] if limpo else [("sem", p["sem"]), ("com", e["commit"])]
            for lado, commit in lados:
                git_ok(d, "checkout", "-q", "--force", "--detach", commit)
                if lado == "com":   # o teste do conserto contra o código de antes dele
                    git_ok(d, "checkout", "-q", p["sem"], "--", "tests/%s.py" % p["modulo"])
                    if e["patch"]:
                        with open(os.path.join(tmp, "p"), "wb") as h:
                            h.write(self.patch(e["patch"]))
                        git_ok(d, "apply", "--whitespace=nowarn", os.path.join(tmp, "p"))
                erro = self.roda_teste(d, p, lado == "com")
                if erro:
                    return erro
        except Reprovado as x:
            return str(x)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        return None

    @staticmethod
    def roda_teste(d, p, com_defeito):
        cmd = [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-p", p["modulo"] + ".py"]
        cmd += ["-k", p["teste"]] if p.get("teste") else []
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and "API_KEY" not in k}
        try:
            r = subprocess.run(cmd, cwd=d, env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=300)
        except subprocess.TimeoutExpired:
            return "o teste passou de 300 s"
        out = (r.stderr + r.stdout).decode("utf-8", "replace")
        m = re.search(r"^Ran (\d+) test", out, re.M)
        pulados = re.search(r"skipped=(\d+)", out)
        if "unittest.loader._FailedTest" in out or not m or int(m.group(1)) == 0:
            return "o teste nem carrega (%s)" % ("com o defeito" if com_defeito else "sem o defeito")
        if pulados and int(pulados.group(1)) >= int(m.group(1)):
            return "o teste foi pulado neste computador: não prova nada"
        if com_defeito and (r.returncode == 0 or not re.search(r"^FAIL: ", out, re.M)):
            return "o teste passa com o defeito" if r.returncode == 0 else "o teste quebra com o defeito em vez de falhar"
        if not com_defeito and r.returncode != 0:
            return "o teste falha sem o defeito"
        return None

    def recibo_ok(self):
        try:
            return le_json(os.path.join(self.runs, "prova.json")).get("conjunto") == self.digest
        except (OSError, ValueError, AttributeError):
            return False

    def provar_todos(self):
        with ThreadPoolExecutor(4) as ex:
            erros = list(ex.map(self.provar, self.casos))
        for c, erro in zip(self.casos, erros):
            if erro:
                print("🛑 %s: %s" % (c["id"], erro), file=sys.stderr)
            else:
                print("✅ %s: %s" % (c["id"], "limpo, testes passam" if c["origem"] == "limpo" else
                                    "falha com o defeito e passa sem ele"), flush=True)
        if any(erros):
            sai(2, "REPROVADO", "corrija os casos e rode de novo; nenhum modelo foi chamado.",
                "%d caso(s) sem prova" % sum(1 for e in erros if e))
        if ignorada(self):
            grava_json(os.path.join(self.runs, "prova.json"), {"conjunto": self.digest, "quando": agora()})


def ignorada(conj):
    """O git ignora a pasta runs/ inteira? Dentro de uma pasta ignorada, exceção (`!…`) não vale: nenhum arquivo escapa."""
    nova = not os.path.isdir(conj.runs)
    os.makedirs(conj.runs, exist_ok=True)   # o git só sabe que é uma pasta se ela existe; com "/" no fim, `runs/*` também casaria
    try:
        return git(conj.repo, "check-ignore", "-q", conj.runs)[0] == 0
    finally:
        if nova and not os.listdir(conj.runs):
            os.rmdir(conj.runs)


def cmd_casos(op, conj):
    conj.conferir_todos(op.gravar_sha)
    if op.gravar_sha:
        grava(conj.arquivo, "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in conj.casos))
        conj = Conjunto(op.pasta)
    if op.provar:
        conj.provar_todos()
    n = {o: sum(1 for c in conj.casos if c["origem"] == o) for o in ORIGENS}
    print("%d casos: %d reais, %d plantados, %d limpos · conjunto %s" % (
        len(conj.casos), n["real"], n["plantado"], n["limpo"], conj.digest[:12]))
    sai(0, "VERDE", "rode `rodar --modelo …` para ver a estimativa." if op.provar else "rode `casos --provar` para provar cada defeito.")


# ── medida ───────────────────────────────────────────────────────────────────────────────────────
def ler_precos(pasta):
    """{(engine, modelo): {entrada, saida, max_saida, saida_tipica, fonte, conferido}}: o preço mais alto entre os provedores."""
    tab = {}
    try:
        with open(os.path.join(pasta, "precos.tsv"), encoding="utf-8") as h:
            linhas = h.read().splitlines()
    except OSError:
        return tab
    for n, ln in enumerate(linhas, 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        c = ln.split("\t")
        nums = [decimal(x) for x in c[2:6]] if len(c) == 8 else [None]
        if None in nums:
            uso("precos.tsv:%d fora da forma (8 colunas; preço e tokens em decimal, sem sinal)" % n)
        tab[(c[0], c[1])] = dict(zip(("entrada", "saida", "max_saida", "saida_tipica"), nums), fonte=c[6], conferido=c[7])
    return tab


class Medida:
    """Uma medida em runs/<id>/: medida.json, chamadas.jsonl (o livro do gasto) e uma resposta por arquivo."""

    def __init__(self, conj, mid):
        if not re.match(r"^[A-Za-z0-9_-]{1,60}\Z", mid):
            uso("--id fora da forma (letras, números, - e _): %s" % mid)
        self.conj, self.id = conj, mid
        self.pasta = os.path.join(conj.runs, mid)
        self.livro = os.path.join(self.pasta, "chamadas.jsonl")
        self.trava = threading.Condition()

    def abrir(self, prompt):
        """O medida.json, conferido contra o conjunto e o prompt de agora; None se a medida não existe."""
        arq = os.path.join(self.pasta, "medida.json")
        if not os.path.isfile(arq):
            return None
        m = le_json(arq)
        for campo, valor, nome in (("conjunto", self.conj.digest, "o conjunto de casos"), ("prompt", prompt, "o prompt do revisor")):
            if m.get(campo) != valor:
                uso("%s mudou desde a medida %s: as notas não se comparam" % (nome, self.id), "comece uma medida nova, com outro --id.")
        return m

    def resposta(self, modelo, caso, passada):
        pasta = "%s-%s" % (re.sub(r"[^A-Za-z0-9._-]", "-", modelo), sha(modelo.encode("utf-8"))[:8])   # x/a-b e x-a/b não se misturam
        return os.path.join(self.pasta, "respostas", pasta, "%s-%d.json" % (caso, passada))

    def anota(self, **linha):
        with open(self.livro, "ab+") as h:
            if h.seek(0, os.SEEK_END):
                h.seek(-1, os.SEEK_END)
                if h.read(1) != b"\n":   # linha cortada por uma queda: fecha-a, para esta não grudar nela
                    h.write(b"\n")
            h.write((json.dumps(linha, ensure_ascii=False) + "\n").encode("utf-8"))
            h.flush()
            os.fsync(h.fileno())

    def lancamentos(self):
        """{n: linha} do livro; a chamada sem fim (o programa caiu no meio) fica com o custo máximo."""
        tab = {}
        try:
            with open(self.livro, encoding="utf-8") as h:
                linhas = h.read().splitlines()
        except OSError:
            return tab
        for ln in linhas:
            try:
                j = json.loads(ln)
            except ValueError:
                continue   # linha cortada pela queda: a de início, antes dela, já conta pelo máximo
            if j["evento"] == "inicio":
                tab[j["n"]] = dict(j, contado=j["maximo"])
            else:
                tab[j["n"]].update(j)
        return tab

    def gasto(self, modelo):
        return sum((Decimal(x["contado"]) for x in self.lancamentos().values() if x["modelo"] == modelo), Decimal(0))

    def feitas(self, modelo):
        return sum(1 for x in self.lancamentos().values() if x["modelo"] == modelo)


def extrair(e, d, saida):
    """O que o adaptador leu da resposta, com o custo em decimal exato."""
    r = subprocess.run(e["adapter_cmd"](d, "adapter_extrair", saida), capture_output=True, stdin=subprocess.DEVNULL)
    try:
        j = json.loads(r.stdout.decode("utf-8", "replace").strip().splitlines()[-1], parse_float=Decimal, parse_constant=lambda _: None)
        return j if isinstance(j, dict) else {}
    except (ValueError, IndexError):
        return {}


def codigo_http(bruto):
    """O código HTTP do erro: a 1ª linha do adaptador ("HTTP 429") ou o campo error de uma resposta 200; senão, None."""
    m = re.match(r"^HTTP (\d{3})\b", bruto)
    if m:
        return int(m.group(1))
    try:
        erro = json.loads(bruto).get("error")
    except (ValueError, AttributeError):
        return None
    if not erro:
        return None
    try:
        return int(erro["code"])
    except (ValueError, KeyError, TypeError):
        return 500   # o provedor disse que errou, sem dizer o código


def classificar(e, d, rc, tempo, texto, saida):
    """(situação, motivo, achados, custo) de uma chamada. Situação: ok, falha (do modelo), pendente (tenta de novo) ou
    para (o modelo inteiro). Custo: 'informado' (ou o máximo, sem ele), 'maximo' ou 'zero'."""
    if tempo:
        return "falha", "passou do tempo de %d s" % d["timeout_s"], [], "maximo"
    bruto, err = e["ler"](saida) or "", e["ler"](saida + ".err") or ""
    http = codigo_http(bruto)
    if rc == 0 and texto:
        achados, erro = e["vereditos_revisor"](texto)
        return ("falha", erro, [], "informado") if erro else ("ok", None, achados, "informado")
    if rc == 66:
        return "para", "o programa da engine não está instalado", [], "zero"
    if rc == 65 or http in (401, 403):
        return "para", "credencial recusada", [], "zero"
    if http == 402:
        return "para", "falta crédito na conta", [], "zero"
    if http is not None:
        if http in SEM_COBRANCA or http >= 500:
            return "pendente", "limite passageiro ou erro do provedor (HTTP %d)" % http, [], "zero" if http in SEM_COBRANCA else "maximo"
        return "para", "o provedor recusou o pedido (HTTP %d)" % http, [], "zero"
    if d["adapter"] == "openrouter":
        if rc == 0:
            return "falha", "resposta vazia", [], "informado"
        if "urlopen error" in err:
            return "pendente", "a conexão não abriu", [], "zero"
        return "pendente", "a conexão caiu depois do envio", [], "maximo"
    for sinal, sit, motivo in (("sinal_auth", "para", "credencial recusada"), ("sinal_transitorio", "pendente", "limite passageiro"),
                               ("sinal_persistente", "para", "a cota acabou")):
        if re.search(d[sinal], bruto + "\n" + err):
            return sit, motivo, [], "zero"
    return ("falha", "resposta vazia", [], "informado") if rc == 0 else ("pendente", "a engine falhou (exit %d)" % rc, [], "maximo")


class Corrida:
    """Um modelo da medida: o teto, as reservas e a parada dele."""

    def __init__(self, e, med, d, preco, teto, chamadas):
        self.e, self.med, self.d, self.preco, self.teto, self.chamadas = e, med, d, preco, teto, chamadas
        self.id = d["id"]
        self.assinatura = d["cobranca"] == "assinatura"
        self.reservado, self.voando = Decimal(0), 0
        self.parou, self.seguidas = None, 0

    def maximo(self, bytes_pedido):
        """O pior custo de uma chamada: cada token do pedido tem ao menos 1 byte, e a resposta vai até o limite do modelo."""
        if self.assinatura:
            return Decimal(0)
        return (Decimal(bytes_pedido) * self.preco["entrada"] + self.preco["max_saida"] * self.preco["saida"]) / MILHAO

    def reservar(self, maximo, caso, passada):
        """O nº da chamada no livro, ou None quando ela não cabe (self.parou diz por quê)."""
        med = self.med
        with med.trava:
            while True:
                if self.parou:
                    return None
                livro = med.lancamentos()
                gasto = sum((Decimal(x["contado"]) for n, x in livro.items() if x["modelo"] == self.id and n not in med.voando), Decimal(0))
                if self.assinatura:
                    if med.feitas(self.id) >= self.chamadas:
                        self.parou = "chegou ao limite de %d chamadas" % self.chamadas
                        return None
                    break
                reservado, teto = self.reservado, self.teto
                if gasto + reservado + maximo > teto:
                    if self.voando:   # uma chamada em andamento pode custar menos que a reserva dela
                        med.trava.wait()
                        continue
                    self.parou = "a próxima chamada pode passar do teto de %s (gasto até aqui: %s)" % (usd(teto), usd(gasto))
                    return None
                break
            n = max(livro, default=0) + 1
            med.anota(evento="inicio", n=n, modelo=self.id, caso=caso, passada=passada, maximo=str(maximo), quando=agora())
            med.voando.add(n)
            self.reservado += maximo
            self.voando += 1
            return n

    def fechar(self, n, maximo, contado, **campos):
        with self.med.trava:
            self.med.anota(evento="fim", n=n, contado=str(contado), **campos)
            self.med.voando.discard(n)
            self.reservado -= maximo
            self.voando -= 1
            self.med.trava.notify_all()

    def chamar(self, caso, passada, pedido, tmp):
        """Uma passada de um caso: a resposta gravada, ou nada (fica para a retomada)."""
        destino = self.med.resposta(self.id, caso, passada)
        if os.path.exists(destino):
            return
        arq = os.path.join(tmp, "%s-%s-%d.md" % (os.path.basename(os.path.dirname(destino)), caso, passada))
        dados = pedido.encode("utf-8")
        with open(arq, "wb") as h:
            h.write(dados)
        maximo = self.maximo(len(dados))
        for tentativa in range(TENTATIVAS):
            n = self.reservar(maximo, caso, passada)
            if n is None:
                return
            saida, t0 = "%s.%d.out" % (arq, tentativa), time.monotonic()
            rc, tempo = self.e["invocar"](self.d, arq, saida)
            segundos = int(round(time.monotonic() - t0))
            ext = extrair(self.e, self.d, saida) if rc == 0 and not tempo else {}
            texto = ext.get("texto") or ""
            sit, motivo, achados, conta = classificar(self.e, self.d, rc, tempo, texto, saida)
            informado = decimal(ext.get("custo_usd"))
            contado = Decimal(0) if conta == "zero" or self.assinatura else \
                informado if conta == "informado" and informado is not None else maximo
            if sit in ("ok", "falha"):
                grava_json(destino, {
                    "modelo": self.id, "caso": caso, "passada": passada, "situacao": sit, "motivo": motivo, "achados": achados,
                    "texto": texto, "modelo_informado": ext.get("modelo"), "tokens_entrada": ext.get("tokens_entrada"),
                    "tokens_saida": ext.get("tokens_saida"), "custo_usd": None if informado is None else str(informado),
                    "custo_contado": "assinatura" if self.assinatura else str(contado), "segundos": segundos, "quando": agora()})
            self.fechar(n, maximo, contado, situacao=sit, motivo=motivo, segundos=segundos,
                        informado=None if informado is None else str(informado))
            print("%s %s · passada %d · %s · %d s%s" % (
                {"ok": "✅", "falha": "⚠️ ", "pendente": "⏳", "para": "🛑"}[sit], self.id, passada, motivo or "respondeu", segundos,
                "" if self.assinatura else " · " + usd(contado)), flush=True)
            if sit == "para":
                self.parou = motivo
            if sit != "pendente":
                self.seguidas = 0
                return
            if self.parou:
                return
            if tentativa + 1 < TENTATIVAS and conta == "zero":
                time.sleep(ESPERA)
            else:
                break
        self.seguidas += 1
        if self.seguidas >= PENDENTES_SEGUIDAS:
            self.parou = "%d passadas seguidas sem resposta (%s)" % (self.seguidas, motivo)


def cmd_rodar(op, conj):
    teto = decimal(op.teto)
    if teto is None:
        uso("--teto inválido: %s (um valor em dólares, como 10 ou 7.50)" % op.teto)
    if not op.modelo:
        uso("falta --modelo (por exemplo, openrouter:z-ai/glm-5.3-flash)")
    if op.paralelo < 1 or op.chamadas < 1:
        uso("--paralelo e --chamadas começam em 1")
    med = Medida(conj, op.id or datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    material = conj.conferir_todos()
    if not ignorada(conj):
        uso("a pasta %s não está ignorada pelo git: as respostas iriam para o repositório" % conj.runs,
            "acrescente a linha `sdd/evals/*/runs/`, com a barra no fim, ao .gitignore e rode de novo.")
    e = revisao()
    med.voando = set()
    prompt = sha(e["prompt_de"]("reviewer").encode("utf-8"))
    registro = med.abrir(prompt) or {"id": med.id, "criada": agora(), "conjunto": conj.digest, "prompt": prompt, "modelos": {}}
    precos, corridas = ler_precos(conj.pasta), []
    for mid in dict.fromkeys(op.modelo):
        d = e["resolve"](mid, "reviewer")
        preco = precos.get((d["engine"], d["modelo"]))
        guardado = registro["modelos"].get(mid)
        if guardado and guardado.get("preco"):   # a medida inteira usa o preço com que começou
            preco = dict(guardado["preco"], **{k: Decimal(guardado["preco"][k]) for k in ("entrada", "saida", "max_saida", "saida_tipica")})
        if d["cobranca"] != "assinatura" and preco is None:
            uso("%s é pago e não está em precos.tsv: sem o preço não há como respeitar o teto" % mid,
                "acrescente a linha dele, com a fonte e a data, e rode de novo.")
        corridas.append(Corrida(e, med, d, preco, teto, op.chamadas))
        registro["modelos"].setdefault(mid, {"cobranca": d["cobranca"], "preco": None if preco is None else {
            k: str(v) for k, v in preco.items()}})
    pedidos = {}
    for cid, (ctx, diff) in material.items():   # o molde da revisão lê o material destas duas variáveis
        e["ctx_txt"], e["diff_txt"] = ctx, diff.decode("utf-8", "replace")
        for p in range(1, PASSADAS + 1):   # uma marca por passada; o mesmo pedido para todos os modelos
            pedidos[(cid, p)] = e["montar"]("reviewer")
    print("Medida %s · %d casos × %d passadas · conjunto %s" % (med.id, len(conj.casos), PASSADAS, conj.digest[:12]))
    for c in corridas:
        faltam = [x for x in pedidos if not os.path.exists(med.resposta(c.id, *x))]
        if c.assinatura:
            print("- %s: %d chamadas a fazer · custo: assinatura (limite de %d chamadas)" % (c.id, len(faltam), c.chamadas))
            continue
        tokens = sum((Decimal(len(pedidos[x].encode("utf-8"))) for x in faltam), Decimal(0)) / Decimal("3.5")
        estima = (tokens * c.preco["entrada"] + c.preco["saida_tipica"] * len(faltam) * c.preco["saida"]) / MILHAO
        pior = max((c.maximo(len(pedidos[x].encode("utf-8"))) for x in faltam), default=Decimal(0))
        print("- %s: %d chamadas a fazer · estimativa: %s · pior caso de uma chamada: %s · já gasto: %s · teto: %s" % (
            c.id, len(faltam), usd(estima), usd(pior), usd(med.gasto(c.id)), usd(teto)))
    if not op.ok_gasto:
        sai(3, "FALTA O OK DO GASTO", "se concorda, rode de novo com --ok-gasto --id %s" % med.id)
    if not conj.recibo_ok():
        conj.provar_todos()
    os.makedirs(med.pasta, exist_ok=True)
    posse = os.path.join(med.pasta, "rodando")
    try:
        os.close(os.open(posse, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        uso("a medida %s já está rodando, ou caiu no meio" % med.id, "se nenhuma outra está rodando, apague %s e rode de novo." % posse)
    tmp = tempfile.mkdtemp(prefix="sdd-prova-")
    try:
        gravado = med.abrir(prompt) or registro   # outra execução pode ter registrado um modelo antes desta pegar a trava
        registro["modelos"] = dict(registro["modelos"], **gravado["modelos"])
        grava_json(os.path.join(med.pasta, "medida.json"), registro)
        e["VAZIA"] = os.path.join(tmp, "vazia")   # o modelo roda numa pasta vazia, como na revisão
        os.makedirs(e["VAZIA"])
        with ThreadPoolExecutor(op.paralelo) as ex:
            fila = [ex.submit(c.chamar, cid, p, pedidos[(cid, p)], tmp) for (cid, p) in sorted(pedidos, key=lambda x: x[1]) for c in corridas]
            for f in fila:
                f.result()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        os.remove(posse)
    faltam = 0
    for c in corridas:
        n = sum(1 for x in pedidos if not os.path.exists(med.resposta(c.id, *x)))
        faltam += n
        print("- %s: %d de %d respostas · custo: %s%s" % (c.id, len(pedidos) - n, len(pedidos),
              "assinatura" if c.assinatura else usd(med.gasto(c.id)), " · parou: %s · faltam %d" % (c.parou, n) if n and c.parou else
              " · faltam %d" % n if n else ""))
    if faltam:
        sai(4, "PAROU ANTES DO FIM", "resolva o motivo e rode o mesmo comando com --id %s: só o que falta é feito." % med.id)
    sai(0, "PRONTO", "rode `python3 scripts/prova_revisor.py corrigir --id %s`" % med.id)


# ── correção ─────────────────────────────────────────────────────────────────────────────────────
def faixa(linha):
    """(início, fim) da linha que o modelo citou ('42', 42, '42-50', 'L42'), ou None."""
    ns = [int(x) for x in re.findall(r"\d{1,7}", str(linha))[:2]]
    return (min(ns), max(ns)) if ns and max(ns) > 0 else None


def mesmo_arquivo(citado, certo):
    c = re.sub(r"^(?:\./|a/|b/)", "", str(citado).strip().strip("`").replace("\\", "/")).split(":", 1)[0]
    return bool(c) and (c == certo or certo.endswith("/" + c) or c.endswith("/" + certo))


def perto(achado, alvo):
    f = faixa(achado["linha"])
    return mesmo_arquivo(achado["arquivo"], alvo["arquivo"]) and f is not None and any(
        f[0] <= r[1] + PERTO and f[1] >= r[0] - PERTO for r in alvo["regioes"])


def marcar(caso, achado):
    esp = caso["esperado"]
    if not esp["defeitos"]:
        return "fora"
    certo, outro = perto(achado, esp["defeitos"][0]), any(perto(achado, k) for k in esp["conhecidos"])
    if certo and not outro:
        return "provavel"
    if outro and not certo:
        return "conhecido"
    return "duvidoso" if mesmo_arquivo(achado["arquivo"], esp["defeitos"][0]["arquivo"]) else "fora"


def respostas(med, modelos, conj):
    """[(modelo, caso, passada, resposta ou None)], na ordem dos casos."""
    out = []
    for m in modelos:
        for c in conj.casos:
            for p in range(1, PASSADAS + 1):
                arq = med.resposta(m, c["id"], p)
                out.append((m, c["id"], p, le_json(arq) if os.path.isfile(arq) else None))
    return out


def lidas(todas):
    """As respostas que já vieram: a folha vale só para elas."""
    return ["%s %s %d" % x[:3] for x in todas if x[3] is not None]


def trecho(texto, marca):
    """O parágrafo do achado na resposta (da linha que o abre até o próximo achado), até 1.500 caracteres."""
    corpo = texto.split("<<<VERDICTS", 1)[0].splitlines()
    abre = re.compile(r"^[\s#*>\-]*\**%s\b" % re.escape(marca))
    ini = next((i for i, l in enumerate(corpo) if abre.match(l)), None)
    if ini is None:
        return ""
    fim = next((i for i in range(ini + 1, len(corpo)) if re.match(r"^[\s#*>\-]*\**[RN]\d+\b", corpo[i]) or
                re.match(r"^#{1,3} ", corpo[i])), len(corpo))
    return "\n".join(corpo[ini:fim]).strip()[:1500]


def cita(texto):
    """Citação em Markdown: nada do que o modelo escreveu vira título ou resposta da folha."""
    return "\n".join("> " + l for l in str(texto).splitlines())


def abre_medida(op, conj):
    conj.conferir_todos()
    med = Medida(conj, op.id or "")
    registro = med.abrir(sha(revisao()["prompt_de"]("reviewer").encode("utf-8")))
    if registro is None:
        uso("não achei a medida %s em %s" % (med.id, conj.runs))
    return med, registro


def cmd_corrigir(op, conj):
    med, registro = abre_medida(op, conj)
    folha, sorte = os.path.join(med.pasta, "folha.md"), secrets.SystemRandom()
    if os.path.exists(folha):
        uso("a folha já existe, e pode ter respostas: %s" % folha, "para refazer, apague a folha e rode de novo.")
    ler, outros, total, sem = [], [], 0, 0
    todas = respostas(med, registro["modelos"], conj)
    for modelo, cid, p, r in todas:
        if r is None:
            sem += 1
            continue
        caso = conj.por_id[cid]
        defeitos = caso["esperado"]["defeitos"]
        total += len(r["achados"])
        for i, a in enumerate(r["achados"] if defeitos else []):
            item = {"modelo": modelo, "caso": cid, "passada": p, "achado": i, "marca": marcar(caso, a), "texto": r["texto"], "dado": a}
            # o programa só descarta sozinho o achado de outro arquivo; o resto é lido, por mais perto que esteja do defeito
            if mesmo_arquivo(a["arquivo"], defeitos[0]["arquivo"]):
                ler.append(dict(item, motivo="candidato"))
            else:
                outros.append(dict(item, motivo="amostra"))
    if sem:
        print("⚠️ faltam %d respostas: a folha vale só para o que já veio. Resposta que chegar depois invalida a folha; se puder, "
              "complete a medida antes de ler" % sem)
    itens = ler + sorte.sample(outros, min(len(outros), AMOSTRA))
    grupos = {}
    for x in itens:
        grupos.setdefault(x["caso"], []).append(x)
    ordem, chave, n = list(grupos), {}, 0
    sorte.shuffle(ordem)
    l = ["# Folha de leitura — medida %s" % med.id, "",
         "Quem lê não sabe qual modelo escreveu cada item: não abra `chave.json` nem a pasta `respostas/` antes de terminar.",
         "Para cada item, diga se o achado descreve o **mesmo defeito** do quadro do grupo. Depois de `Resposta:` escreva",
         "**sim**, **não** ou **não sei**; depois de `Motivo:`, o porquê em uma linha. Resposta sem motivo não vale.", "",
         "- O achado pode ser verdadeiro e ainda assim ser outro defeito: aí é **não**. O mesmo sintoma por outra causa também é **não**.",
         "- Se o achado junta dois problemas e um deles é o defeito do quadro, é **sim**.",
         "- **não sei** é para dúvida de verdade: conta como não achado e aparece no placar.", "",
         "Escreva aqui quem leu, pessoa ou modelo:", "", "Leitor:", ""]
    for g, cid in enumerate(ordem, 1):
        d = conj.por_id[cid]["esperado"]["defeitos"][0]
        l += ["## Grupo %d" % g, "", "**Defeito procurado:** %s" % d["titulo"], "", d["explicacao"], "",
              "Onde: `%s`, %s" % (d["arquivo"], ", ".join("linhas %d a %d" % tuple(r) for r in d["regioes"])), ""]
        sorte.shuffle(grupos[cid])
        for x in grupos[cid]:
            n += 1
            chave[str(n)] = {k: x[k] for k in ("modelo", "caso", "passada", "achado", "marca", "motivo")}
            l += ["### Item %d" % n, "", cita("%s, linha %s — %s" % (x["dado"]["arquivo"], x["dado"]["linha"], x["dado"]["resumo"]))]
            t = trecho(x["texto"], x["dado"]["achado"])
            l += [">", cita(t)] if t else []
            l += ["", "Resposta:", "", "Motivo:", ""]
    grava_json(os.path.join(med.pasta, "chave.json"), {"itens": chave, "achados": total, "respostas": lidas(todas)})
    grava(folha, "\n".join(l))
    print("%d achados lidos · %d para ler (%d no arquivo do defeito e %d de amostra dos outros) · o programa não dá ponto sozinho: "
          "só vale o que a leitura confirmar" % (total, n, len(ler), n - len(ler)))
    sai(0, "PRONTO", "preencha `Leitor:` e responda %s, com o motivo de cada item; depois rode `placar --id %s`" % (folha, med.id))


def ler_folha(caminho):
    """(quem leu, {nº do item: 'sim' | 'nao' | 'nao sei' | None}, itens com resposta e sem motivo, que não valem)."""
    leitor, out, motivo, item = "", {}, {}, None
    with open(caminho, encoding="utf-8-sig") as h:
        for ln in h.read().splitlines():
            m = re.match(r"^### Item (\d+)\s*$", ln)
            if m:
                item = m.group(1)
                out[item], motivo[item] = None, ""
            m = re.match(r"^Leitor:\s*(.*)$", ln)
            if m and item is None:
                leitor = m.group(1).strip()
            m = re.match(r"^Resposta:\s*(.*)$", ln)
            if m and item:
                v = re.sub(r"[*_`.\s]+", " ", m.group(1)).strip().lower().replace("ã", "a")
                out[item] = v if v in ("sim", "nao", "nao sei") else None
            m = re.match(r"^Motivo:\s*(.*)$", ln)
            if m and item:
                motivo[item] = m.group(1).strip()
    sem_motivo = [n for n, v in out.items() if v and not motivo[n]]
    for n in sem_motivo:
        out[n] = None
    return leitor, out, sem_motivo


def cmd_placar(op, conj):
    med, registro = abre_medida(op, conj)
    folha, arq_chave = os.path.join(med.pasta, "folha.md"), os.path.join(med.pasta, "chave.json")
    if not os.path.isfile(folha) or not os.path.isfile(arq_chave):
        uso("a medida %s ainda não tem folha" % med.id, "rode `corrigir --id %s` antes." % med.id)
    (leitor, dito, sem_motivo), registro_chave = ler_folha(folha), le_json(arq_chave)
    chave = registro_chave["itens"]
    if set(dito) != set(chave):
        uso("a folha não tem os mesmos itens da chave: algum título `### Item` foi apagado ou é de outra medida",
            "recupere a folha, ou apague-a e rode `corrigir --id %s` de novo." % med.id)
    if not leitor:
        uso("a folha não diz quem leu", "escreva depois de `Leitor:`, no começo de %s, quem respondeu (pessoa ou modelo)." % folha)
    sem = [n for n in chave if dito.get(n) is None]
    lido = {(k["modelo"], k["caso"], k["passada"], k["achado"]): dito.get(n) for n, k in chave.items()}
    amostra = [dito[n] for n, k in chave.items() if k["motivo"] == "amostra" and dito.get(n)]
    concorda = sum(1 for v in amostra if v == "nao")
    perto = [dito[n] for n, k in chave.items() if k["marca"] == "provavel" and dito.get(n)]
    duvida = sum(1 for v in dito.values() if v == "nao sei")
    todas = respostas(med, registro["modelos"], conj)
    novas = set(lidas(todas)) - set(registro_chave["respostas"])
    if novas:
        uso("chegaram %d respostas depois da folha, e os achados delas não estão nela" % len(novas),
            "guarde uma cópia de %s com as respostas, apague a folha e rode `corrigir --id %s` de novo." % (folha, med.id))
    faltam = sum(1 for x in todas if x[3] is None)
    parcial = bool(sem or faltam)
    l = ["# Placar%s — medida %s" % (" PARCIAL" if parcial else "", med.id), ""]
    if parcial:
        l += ["Falta: %d itens da folha sem resposta e %d chamadas por fazer. Os números abaixo ainda mudam." % (len(sem), faltam), ""]
    if sem_motivo:
        l += ["⚠️ %d itens têm resposta e não têm motivo: não valem até o motivo ser escrito." % len(sem_motivo), ""]
    l += ["| Modelo | Reais achados | Plantados achados | Total | Achados nos limpos | Fora do gabarito | Falhas | Custo |", "|---|---|---|---|---|---|---|---|"]
    livro, se_sim = med.lancamentos().values(), []
    for m, info in registro["modelos"].items():
        achou, talvez, alarmes, fora, falhas, feitas = {}, {}, 0, 0, 0, 0
        for modelo, cid, p, r in todas:
            if modelo != m:
                continue
            caso = conj.por_id[cid]
            feitas += r is not None
            falhas += r is not None and r["situacao"] == "falha"
            # ponto só com `sim` na leitura: estar perto do defeito não basta
            vistos = [lido.get((m, cid, p, i)) for i in range(len(r["achados"]))] if r else []
            achou[cid] = achou.get(cid, 0) + ("sim" in vistos)
            talvez[cid] = talvez.get(cid, 0) + ("sim" in vistos or "nao sei" in vistos)
            if caso["origem"] == "limpo":
                alarmes += len(vistos)
            elif r:
                fora += sum(1 for i, a in enumerate(r["achados"]) if marcar(caso, a) == "fora" and vistos[i] != "sim")
        conta = {o: (sum(1 for c in conj.casos if c["origem"] == o and achou[c["id"]] >= MAIORIA),
                     sum(1 for c in conj.casos if c["origem"] == o)) for o in ("real", "plantado")}
        se_sim.append("%s %d" % (m, sum(1 for c in conj.casos if c["origem"] != "limpo" and talvez[c["id"]] >= MAIORIA)))
        meus = [x for x in livro if x["modelo"] == m]
        incerto = any(x.get("informado") is None and Decimal(x["contado"]) > 0 for x in meus)
        custo = "assinatura" if info["cobranca"] == "assinatura" else ("até " if incerto else "") + usd(med.gasto(m))
        l.append("| %s | %d de %d | %d de %d | %d de %d | %d | %d | %d de %d | %s |" % (
            (m,) + conta["real"] + conta["plantado"] + tuple(x + y for x, y in zip(conta["real"], conta["plantado"])) +
            (alarmes, fora, falhas, feitas, custo)))
    defeitos = sum(1 for c in conj.casos if c["origem"] != "limpo")
    l += ["", "- Defeito achado: aparece em %d das %d passadas ou mais. Falha: resposta vazia, fora do formato ou além do tempo; conta "
          "como passada que não achou." % (MAIORIA, PASSADAS),
          "- Fora do gabarito: achado em outro arquivo, num caso com defeito. Pode ser verdadeiro; não vale nota nem é alarme falso.",
          "- Este placar não escolhe modelo: %d defeitos não separam dois modelos. Diferença pequena aqui pode ser sorte." % defeitos,
          "- Leitura: %s, sem ver o modelo, a passada nem a origem. Ponto só com `sim` na leitura: o programa não dá ponto sozinho." % leitor]
    if perto:
        l.append("- Dos %d achados a até %d linhas do defeito, a leitura confirmou %d." % (len(perto), PERTO, perto.count("sim")))
    if duvida:
        l.append("- %d itens ficaram em `não sei` e contam como não achado. Se valessem como sim, o total de %d seria: %s." % (
            duvida, defeitos, " · ".join(se_sim)))
    l.append("- Leitura e programa concordam em %d de %d da amostra (achados de outro arquivo, que o programa descarta sozinho)." % (
        concorda, len(amostra)))
    if amostra and concorda * 10 < len(amostra) * 9:
        l.append("- ⚠️ A concordância ficou abaixo de 9 em 10: a regra de correção precisa mudar antes de aumentar os casos.")
    texto = "\n".join(l) + "\n"
    grava(os.path.join(med.pasta, "placar.md"), texto)
    print(texto)
    if parcial:
        sai(3, "PARCIAL", "complete a folha ou a medida e rode o placar de novo.")
    sai(0, "PRONTO", "o placar está em %s" % os.path.join(med.pasta, "placar.md"))


def main(argv):
    p = argparse.ArgumentParser(prog="prova_revisor.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.error = lambda motivo: uso(motivo)
    sub = p.add_subparsers(dest="cmd")
    for nome in ("casos", "rodar", "corrigir", "placar"):
        s = sub.add_parser(nome)
        s.error = p.error
        s.add_argument("--pasta", default=os.path.join(RAIZ, "sdd", "evals", "SDD_EVAL_REVIEW"))
        if nome == "casos":
            s.add_argument("--provar", action="store_true")
            s.add_argument("--gravar-sha", action="store_true")
            continue
        s.add_argument("--id", required=nome != "rodar")
        if nome == "rodar":
            s.add_argument("--modelo", action="append")
            s.add_argument("--teto", default="10")
            s.add_argument("--paralelo", type=int, default=1)
            s.add_argument("--chamadas", type=int, default=120)
            s.add_argument("--ok-gasto", action="store_true")
    op = p.parse_args(argv)
    if not op.cmd:
        uso("falta o comando: casos, rodar, corrigir ou placar")
    {"casos": cmd_casos, "rodar": cmd_rodar, "corrigir": cmd_corrigir, "placar": cmd_placar}[op.cmd](op, Conjunto(op.pasta))


if __name__ == "__main__":
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    main(sys.argv[1:])
