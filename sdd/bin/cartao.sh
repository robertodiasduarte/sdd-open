#!/usr/bin/env bash
# cartao.sh — o cartão de retomada: em até 8 linhas, qual é a frente, a fatia, a fase e a tarefa em andamento nesta
# pasta, e para quê. Tudo é lido na hora do que já está no repositório; o que não está registrado é dito, nunca
# deduzido. Doc: docs/fronts-queue.md. Desenho: DESIGN_CARTAO_RETOMADA (F78).
#
# Por que existe: quem para no meio de uma frente para atender um cliente volta sem lembrar o que ela é nem em que
# tarefa estava, e "onde estou" devolvia a fila inteira.
#
# USO-INICIO
#   cartao.sh [--feature <FEATURE>] [--abrindo <fase> | --tarefa] [--raiz <pasta>]
#       Frente (nome e código), Para quê (o Objetivo da ficha), Fatia (nome e o que entrega), Fase, Agora (no build, a
#       1ª tarefa pendente de sdd/reports/progress/PROGRESS_<FEATURE>.md), Espera de você e como ver a fila.
#       Sem a fila de frentes, ou sem frente com a branch desta pasta: o cartão menor (Feature, Para quê, Fase, Agora,
#       Espera de você).
#       O texto em palavras simples vale primeiro (F78 s2): a frase do topo do DEFINE, o campo da fatia e a seção "Tarefas em
#       palavras simples" do DESIGN; sem ele, sai o texto técnico. Fila, ficha ou fatias fora do formato: uma linha Aviso.
#       --feature: qual feature mostrar, quando há mais de uma aberta nesta pasta
#       --abrindo <fase>: o cartão da abertura da fase (brainstorm, define, ux-review, design, build, release), que o
#       abertura.sh pede: lista de até 5 itens, com essa fase em andamento; mais de uma feature aberta: um item com os nomes
#       --tarefa: a tarefa do build em andamento, lista de até 2 itens ("Tarefa N de M" e "Pronto quando")
#       O cartão sai no stdout; o RESULTADO e os avisos, no stderr. Só lê: não grava nada e não vai à rede.
#       0 OK · 10 NADA A FAZER (fora de uma frente: branch padrão, HEAD solto ou nada começado; --tarefa: sem a lista)
#       20 BLOQUEADO (mais de uma feature aberta: escolha com --feature) · 64 ERRO DE USO
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib · só leitura, sem rede.

set -u
_sdd_0="${0//\\//}"   # caminho do Windows (C:\…\x.sh) vira C:/…/x.sh
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_bin=.; else _sdd_bin="${_sdd_0%/*}"; fi
if [ -f "${_sdd_bin}/lib/python.sh" ]; then . "${_sdd_bin}/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi

case "${1:-}" in
  -h|--help)
    sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'
    exit 0 ;;
esac

if ! sdd_python_pronto; then
  echo "🛑 cartao: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

SDD_CARTAO_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_CARTAO_BASH="${BASH}"    # LM-029: o roadmap.sh roda com o mesmo bash, nunca o do WSL
GIT_OPTIONAL_LOCKS=0         # leitura: o git não refresca o índice por conta própria
GIT_ALLOW_PROTOCOL=none      # nenhum transporte: nem um clone parcial busca objeto no remoto
GIT_NO_LAZY_FETCH=1
GIT_TERMINAL_PROMPT=0
export SDD_CARTAO_BIN SDD_CARTAO_BASH GIT_OPTIONAL_LOCKS GIT_ALLOW_PROTOCOL GIT_NO_LAZY_FETCH GIT_TERMINAL_PROMPT

exec python3 -I -B - ${1+"$@"} <<'PY'
import sys as _sdd_sys  # LM-015: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import importlib.util, json, os, re, subprocess, sys, unicodedata

TETO_NOME = 80
BIN, BASH = os.environ["SDD_CARTAO_BIN"], os.environ["SDD_CARTAO_BASH"]
ORDEM = ("escopo", "brainstorm", "define", "ux-review", "design", "build", "release")
NOME = {"escopo": "Escopo", "brainstorm": "Brainstorm", "define": "Define", "ux-review": "Revisão de UX",
        "design": "Design", "build": "Build", "release": "Release"}
# fase → (o que se faz nela, o que vem depois dela)
AGORA = {
    "escopo": ("delimitar o trabalho", "entender o problema e escolher o caminho (peça o Brainstorm)"),
    "brainstorm": ("entender o problema e escolher o caminho, uma pergunta por vez",
                   "escrever o que a entrega precisa fazer e como conferir (peça o Define)"),
    "define": ("escrever o que a entrega precisa fazer e como conferir",
               "decidir como construir e quais arquivos mudam (peça o Design)"),
    "ux-review": ("rever como a pessoa vai usar a tela", "decidir como construir e quais arquivos mudam (peça o Design)"),
    "design": ("decidir como construir e quais arquivos mudam", "construir, uma tarefa por vez (peça o Build)"),
    "build": ("construir, uma tarefa por vez", "publicar, com o seu OK (peça a Release)"),
    "release": ("conferir e publicar, com o seu OK", "nada nesta fatia: ela já tem registro de publicação"),
}
DOCS = (
    (re.compile(r"^sdd/features/(ESCOPO|BRAINSTORM|DEFINE|DESIGN)_([A-Za-z0-9_.-]+)\.md$"), None),
    (re.compile(r"^sdd/reviews/(UX_REVIEW)_([A-Za-z0-9_.-]+)\.md$"), "ux-review"),
    (re.compile(r"^sdd/reports/(BUILD_REPORT)_([A-Za-z0-9_.-]+)\.md$"), "build"),
    (re.compile(r"^sdd/reports/progress/(PROGRESS)_([A-Za-z0-9_.-]+)\.md$"), "progresso"),
    (re.compile(r"^sdd/traces/()([A-Za-z0-9_.-]+)\.jsonl$"), "marca"),
)
LEDGER = re.compile(r"^sdd/releases/([A-Za-z0-9_.-]+)/s([1-9][0-9]*)_[^/]+\.yaml$")
FATIA = re.compile(r"^(.+)_s([1-9][0-9]*)$")
ITEM = re.compile(r"^- \[( |x|X)\] (.+)$")


def fim(codigo, palavra, causa=None, seta=None):
    if causa:
        print(causa, file=sys.stderr)
    print("RESULTADO: " + palavra, file=sys.stderr)
    if seta:
        print("→ " + seta, file=sys.stderr)
    sys.exit(codigo)


def uso(causa, seta):
    fim(64, "ERRO DE USO", "🛑 cartao: " + causa, seta)


def modulo_simples():
    """A regra do texto em palavras simples (simples.py, ao lado): o teto do corte é o mesmo da conferência."""
    caminho = os.path.join(BIN, "simples.py")
    if not os.path.isfile(caminho):
        uso("falta sdd/bin/simples.py ao lado do cartao.sh", "o init do sdd-open completa o que falta em sdd/bin/.")
    spec = importlib.util.spec_from_file_location("sdd_simples", caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


SIMPLES = modulo_simples()
TETO = SIMPLES.TETO   # caracteres de cada texto do projeto: o cartão cabe na tela e cada texto, numa linha


def limpo(texto, teto=TETO):
    """O texto do projeto é dado: uma linha, sem caractere de controle nem de formatação, cortado em palavra inteira."""
    texto = "".join(" " if unicodedata.category(c)[0] == "C" else c for c in texto or "")
    texto = " ".join(texto.split())
    if len(texto) <= teto:
        return texto
    corte = texto[:teto - 1]
    if not texto[teto - 1].isspace() and " " in corte:
        corte = corte.rsplit(" ", 1)[0]
    return corte.rstrip(" ,;:.·") + "…"


def ler(rel):
    try:
        with open(os.path.join(RAIZ, *rel.split("/")), encoding="utf-8-sig", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def git(*args):
    try:
        p = subprocess.run(["git", "-c", "color.ui=never", "-c", "core.quotePath=false"] + list(args), cwd=RAIZ,
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           encoding="utf-8", errors="replace")
    except OSError:
        return 127, ""
    return p.returncode, p.stdout


def roadmap(*args):
    script = BIN + "/roadmap.sh"
    if not os.path.isfile(script):
        return 11, ""
    p = subprocess.run([BASH, script] + list(args) + ["--raiz", RAIZ], cwd=RAIZ, stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout


def secao(texto, titulo):
    """O 1º parágrafo da seção (## ou ###) cujo título começa por `titulo`."""
    return SIMPLES.paragrafo(SIMPLES.corpo_da_secao(texto, titulo))


# --- argumentos e repositório -------------------------------------------------------------------------------------
RAIZ, PEDIDA, ABRINDO, SO_TAREFA = ".", None, None, False
args = sys.argv[1:]
while args:
    a = args.pop(0)
    if a == "--tarefa" and not SO_TAREFA:
        SO_TAREFA = True
        continue
    if a not in ("--feature", "--raiz", "--abrindo"):
        uso("opção desconhecida: %s" % limpo(a, 60), "bash sdd/bin/cartao.sh -h mostra o uso.")
    if not args or not args[0]:
        uso("%s precisa de um valor" % a, "bash sdd/bin/cartao.sh -h mostra o uso.")
    v = args.pop(0)
    if a == "--raiz":
        RAIZ = v
    elif a == "--abrindo":
        if v not in ORDEM[1:]:
            uso("--abrindo não conhece a fase %s" % limpo(v, 60), "as fases são: %s." % ", ".join(ORDEM[1:]))
        ABRINDO = v
    elif re.match(r"^[A-Za-z0-9][A-Za-z0-9_.-]*\Z", v):
        PEDIDA = v
    else:
        uso("--feature fora do molde", "use o nome dos documentos, como em DEFINE_<FEATURE>.md.")
if ABRINDO and SO_TAREFA:
    uso("--abrindo e --tarefa não se juntam", "peça um cartão de cada vez.")
if not os.path.isdir(RAIZ):
    uso("a pasta de --raiz não existe", "passe a pasta do projeto.")
rc, topo = git("rev-parse", "--show-toplevel")
if rc != 0 or not topo.strip():
    uso("esta pasta não é um repositório git", "entre na pasta do projeto e rode de novo.")
RAIZ = topo.rstrip("\r\n")


# --- frente e base ------------------------------------------------------------------------------------------------
def padrao():
    m = re.search(r"(?m)^project:[^\n]*\n((?:[ \t]+[^\n]*\n|[ \t]*#[^\n]*\n|[ \t]*\n)*)", ler("sdd/config.yaml") + "\n")
    d = re.search(r"(?m)^[ \t]+default_branch:[ \t]*[\"']?([^\"'#\s]+)", m.group(1)) if m else None
    return d.group(1) if d else "main"


PADRAO = padrao()
BRANCH = git("symbolic-ref", "-q", "--short", "HEAD")[1].strip()
if not BRANCH or BRANCH == PADRAO:
    fim(10, "NADA A FAZER", "esta pasta não está numa frente (%s)." %
        ("branch padrão, %s" % PADRAO if BRANCH else "HEAD solto, sem branch"),
        "para ver a fila de frentes: bash sdd/bin/roadmap.sh estado.")


def frentes_da_branch():
    """[(id, nome, features, decisão)] das frentes da fila com a branch desta pasta, na ordem da fila; decisão é
    "encerrada", "descartada" ou ""."""
    rc, out = roadmap("ref")
    m = re.search(r"(?m)^REF: (\S+)$", out)
    if rc != 0 or not m:
        return []
    rc, fila = git("show", m.group(1) + ":sdd/ROADMAP.md")
    achadas, atual = [], None
    for l in re.sub(r"<!--.*?-->", "", fila if rc == 0 else "", flags=re.S).splitlines():
        t = re.match(r"^##\s+(\S+)\s*(.*)$", l)
        c = re.match(r"^- (branch|features|decisao):\s*(.*?)\s*$", l)
        if t:
            atual = {"id": t.group(1), "nome": t.group(2).strip() or t.group(1), "branch": "", "features": "", "decisao": ""}
            achadas.append(atual)
        elif c and atual:
            atual[c.group(1)] = c.group(2)
    return [(f["id"], f["nome"], [re.split(r"\s", x.strip())[0] for x in f["features"].split(",") if x.strip()],
             (re.match(r"encerrada|descartada|", f["decisao"]) or [""])[0]) for f in achadas if f["branch"] == BRANCH]


def caminhos_da_branch():
    """Os arquivos de sdd/ que esta branch acrescentou ou mudou desde a base comum com a padrão, commitados ou não."""
    for ref in ("refs/remotes/origin/" + PADRAO, "refs/heads/" + PADRAO):
        rc, base = git("merge-base", "HEAD", ref)
        if rc == 0 and base.strip():
            mudou = git("diff", "--name-only", "--no-renames", "--no-ext-diff", "--diff-filter=AM", "-z", base.strip(),
                        "--", "sdd")[1]
            break
    else:   # sem a padrão para comparar: tudo o que está em sdd/
        mudou = git("ls-files", "-z", "--", "sdd")[1]
    novos = git("ls-files", "--others", "--exclude-standard", "-z", "--", "sdd")[1]
    return sorted({p for p in (mudou + novos).split("\0") if p and os.path.isfile(os.path.join(RAIZ, *p.split("/")))})


def abertas(caminhos):
    """{feature: {fase ou "progresso" ou "marca"}} dos documentos de trabalho; o ledger de s<m> conta para F ou F_s<m>."""
    feats = {}
    for p in caminhos:
        for regra, fase in DOCS:
            m = regra.match(p)
            if m:
                feats.setdefault(m.group(2), set()).add(fase or m.group(1).lower())
        m = LEDGER.match(p)
        if m:
            f = m.group(1) if m.group(2) == "1" else "%s_s%s" % (m.group(1), m.group(2))
            feats.setdefault(f, set()).add("release")
    return feats


def marca(feature):
    """A última marca de fase do trace: (ts, fase, "inicio" ou "fim"), ou None."""
    ultima = None
    for l in ler("sdd/traces/%s.jsonl" % feature).splitlines():
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("src") == "fase" and d.get("fase") in ORDEM and \
                d.get("evento") in ("inicio", "fim") and isinstance(d.get("ts"), str):
            ultima = (d["ts"], d["fase"], d["evento"])
    return ultima


def sem_fatia(feature):
    m = FATIA.match(feature)
    return m.group(1) if m else feature


FRENTES = frentes_da_branch()
CAMINHOS = caminhos_da_branch()
ABERTAS = abertas(CAMINHOS)
da_fila = {f for f in ABERTAS if any(f in fs or sem_fatia(f) in fs for _, _, fs, _ in FRENTES)}
candidatas = sorted(da_fila or ABERTAS)
if PEDIDA:
    todas = abertas([p for p in git("ls-files", "-z", "--", "sdd")[1].split("\0") if p] + CAMINHOS)
    if PEDIDA not in todas:
        uso("não achei documento da feature %s em sdd/" % PEDIDA,
            "confira o nome em sdd/features/ (DEFINE_<FEATURE>.md)" +
            ("; abertas nesta pasta: %s." % ", ".join(candidatas) if candidatas else "."))
    FEATURE = PEDIDA
elif len(candidatas) > 1 and ABRINDO:   # na abertura, um palpite errado passaria por certo: só os nomes
    print("- " + limpo("Trabalhos abertos nesta pasta: " + ", ".join(candidatas)).rstrip(".") +
          '. Diga "onde estou" para escolher.')
    sys.stdout.flush()
    fim(0, "OK")
elif len(candidatas) > 1:
    datas = sorted(((marca(f) or ("",))[0], f) for f in candidatas)
    if datas[-1][0] == datas[-2][0]:
        fim(20, "BLOQUEADO", "há %d features abertas nesta pasta: %s." % (len(candidatas), ", ".join(candidatas)),
            "escolha uma: bash sdd/bin/cartao.sh --feature <FEATURE>.")
    FEATURE = datas[-1][1]
else:
    FEATURE = candidatas[0] if candidatas else None
if FEATURE is None and not FRENTES:
    fim(10, "NADA A FAZER", "nada começado nesta pasta, e nenhuma frente da fila tem a branch dela.",
        "para começar, peça o Brainstorm; para ver a fila: bash sdd/bin/roadmap.sh estado.")
FRENTE = next((f for f in FRENTES if FEATURE and (FEATURE in f[2] or sem_fatia(FEATURE) in f[2])),
              next((f for f in FRENTES if not f[3]), FRENTES[0] if FRENTES else None))   # a aberta antes da encerrada
DECISAO_DA_FRENTE = FRENTE[3] if FRENTE else ""


# --- fase e tarefa ------------------------------------------------------------------------------------------------
def fase_de(feature):
    """(fase, em andamento?)"""
    m = FATIA.match(feature)
    tem = set(ABERTAS.get(feature, ()))
    for doc, fase in (("features/ESCOPO", "escopo"), ("features/BRAINSTORM", "brainstorm"), ("features/DEFINE", "define"),
                      ("reviews/UX_REVIEW", "ux-review"), ("features/DESIGN", "design"),
                      ("reports/BUILD_REPORT", "build")):   # a lista só conta se esta branch mexeu nela (ABERTAS)
        if os.path.isfile(os.path.join(RAIZ, "sdd", *("%s_%s.md" % (doc, feature)).split("/"))):
            tem.add(fase)
    construindo = "progresso" in tem and not tem & {"build", "release"}
    prontas = [ORDEM.index(x) for x in tem if x in ORDEM] + ([ORDEM.index("build")] if construindo else [])
    doc = max(prontas) if prontas else -1
    ultima = marca(feature)
    if ultima and ORDEM.index(ultima[1]) >= doc:
        return ultima[1], ultima[2] == "inicio"
    return (ORDEM[doc], construindo) if doc >= 0 else ("brainstorm", True)


def casado(item, linhas_do_manifest):
    """O arquivo do manifest que o item da lista nomeia (o nome mais comprido que casa), ou None."""
    texto = item.replace("`", "")
    casam = [a for _, a, _ in linhas_do_manifest if re.match(re.escape(a) + r"(\s+[·—(-]|[:;,]\s|\s*$)", texto)]
    return max(casam, key=len) if casam else None


def manifest(feature):
    """[(#, arquivo, propósito)] da 1ª tabela do File Manifest, lida como o sdd-drive.sh a lê."""
    m = re.search(r"^## File Manifest[^\n]*\n(.*?)(?=^## |\Z)", ler("sdd/features/DESIGN_%s.md" % feature), re.M | re.S)
    col = prop = num = None
    saida = []
    for ln in (m.group(1).split("\n") if m else []):
        if not ln.strip().startswith("|"):
            if col is not None:
                break
            continue
        c = [x.strip() for x in re.split(r"(?<!\\)\|", re.sub(r"^\||(?<!\\)\|$", "", ln.strip()))]
        if col is None:
            cab = [h.lower() for h in c]
            col = next((k for k, h in enumerate(cab) if h in ("file", "arquivo")), None)
            prop = next((k for k, h in enumerate(cab) if h in ("purpose", "propósito", "proposito")), None)
            num = cab.index("#") if "#" in cab else None
            if col is None:
                return []
            continue
        if all(re.match(r"^:?-+:?$", x) for x in c if x) or col >= len(c):
            continue
        crase = re.search(r"`([^`]+)`", c[col])
        nome = crase.group(1) if crase else c[col]
        if nome:
            numero = int(c[num]) if num is not None and c[num].isdecimal() else None
            saida.append((numero, nome, c[prop].replace("\\|", "|") if prop is not None and prop < len(c) else ""))
    return saida


def tarefa(feature):
    """(linha da fase, linha do agora, pronto quando) do build em andamento."""
    itens = [m.groups() for m in (ITEM.match(l.rstrip()) for l in
                                  ler("sdd/reports/progress/PROGRESS_%s.md" % feature).splitlines()) if m]
    if not itens:
        return "tarefa não registrada", "este build não gravou a lista de tarefas; veja a última mensagem dele", ""
    feitas, total = sum(1 for x, _ in itens if x != " "), len(itens)
    if feitas == total:
        return "%d de %d tarefas prontas" % (total, total), "falta o teste final e o relatório do build", ""
    posicao = next(i for i, (x, _) in enumerate(itens) if x == " ")
    linhas_do_manifest = manifest(feature)
    onde = "tarefa %d de %d" % (posicao + 1, total)   # a 1ª pendente: numa leva, as prontas saem fora de ordem
    arquivo = casado(itens[posicao][1], linhas_do_manifest)
    if arquivo is None:
        return onde, limpo(itens[posicao][1].replace("`", ""), TETO_NOME), ""
    # o nome pode se repetir no manifest; o # não: entre linhas iguais, vale a ordem em que o nome aparece na lista
    antes = sum(1 for _, t in itens[:posicao] if casado(t, linhas_do_manifest) == arquivo)
    iguais = [l for l in linhas_do_manifest if l[1] == arquivo]
    numero, _, proposito = iguais[min(antes, len(iguais) - 1)]
    lido = SIMPLES.tarefas(ler("sdd/features/DESIGN_%s.md" % feature))
    muda, pronto = lido[0].get(numero, ("", "")) if lido else ("", "")
    if SIMPLES.tem_conteudo(muda):
        return onde, limpo(muda), limpo(pronto) if SIMPLES.tem_conteudo(pronto) else ""
    return onde, limpo(arquivo, TETO_NOME) + (": " + limpo(proposito) if proposito else ""), ""


# --- o cartão -----------------------------------------------------------------------------------------------------
def fatias(fid):
    """(exit do leitor, {m: (estado, texto)}) do roadmap.sh fatias, na ordem dele; publicada antes do arquivo de fatias vem
    sem texto. O texto já traz o separador: ": <simples>" ou ", <nome>: <o que entrega>"."""
    saida = {}
    rc, lido = roadmap("fatias", fid)
    for l in lido.splitlines():
        m = re.match(r"^\W*s([1-9][0-9]*) · (publicada|em construção|planejada|descartada)([^·]*)(?: · ([^·]+?) · (.+))?$", l)
        if not m:
            continue
        texto = ""
        if m.group(4) and m.group(2) != "descartada":
            entrega = re.sub(r" · depois de s[1-9][0-9]*(?: ⚠️.*)?$", "", m.group(5))
            entrega, _, simples = entrega.partition(" · em palavras simples: ")
            texto = ": " + limpo(simples) if simples else ", " + limpo(m.group(4), TETO_NOME) + ": " + limpo(entrega)
        saida[int(m.group(1))] = (m.group(2), texto)
    return rc, saida


def frase_simples(feature):
    """A frase em palavras simples do topo do DEFINE, ou ""."""
    achada = SIMPLES.frase_do_define(ler("sdd/features/DEFINE_%s.md" % feature)) if feature else None
    return achada[1] if achada and SIMPLES.tem_conteudo(achada[1]) else ""


def para_que(feature):
    definido = re.sub(r"<!--.*?-->", "", ler("sdd/features/DEFINE_%s.md" % feature), flags=re.S)
    topo = "\n".join(l for l in re.split(r"(?m)^## ", definido)[0].splitlines() if not SIMPLES.ROTULO.match(l))
    citacao = re.search(r"(?m)^>[^\n]*(?:\n>[^\n]*)*", topo)
    return frase_simples(feature) or (SIMPLES.paragrafo(citacao.group(0)) if citacao else "") or \
        secao(definido, "Problem Statement") or \
        secao(ler("sdd/features/BRAINSTORM_%s.md" % feature), "Problem Statement")


def sai(itens):
    """Os modos de lista: o agente repete em Markdown, que junta linhas soltas num parágrafo só."""
    print("\n".join("- " + l for l in itens))
    sys.stdout.flush()
    fim(0, "OK")


if SO_TAREFA:
    onde, agora, pronto = tarefa(FEATURE) if FEATURE else ("tarefa não registrada", "", "")
    if onde == "tarefa não registrada":
        fim(10, "NADA A FAZER", "sem a lista de tarefas do build (sdd/reports/progress/PROGRESS_<FEATURE>.md).",
            "a sdd-build grava a lista antes da 1ª tarefa.")
    if onde.endswith("prontas"):
        sai(["%s; %s" % (onde, agora)])
    sai(["T%s: %s" % (onde[1:], agora)] + (["Pronto quando: " + pronto] if pronto else []))

linhas, ilegivel = [], ""
# o codigo lê só o texto da fila, e sai 2 só com ela malformada (a referência quebrada não impede a leitura)
if roadmap("codigo", FEATURE or "X")[0] == 2:
    ilegivel = "a fila de frentes"
if FRENTE:
    fid, nome = FRENTE[:2]
    rc, ficha = roadmap("ficha", fid)
    objetivo = secao(ficha, "Objetivo") if rc == 0 else ""
    linhas.append("Frente: %s (%s)" % (limpo(nome), fid))
    linhas.append("Para quê: " + (limpo(objetivo or (para_que(FEATURE) if FEATURE else "")) or "não registrado"))
    rc_fatias, lidas = fatias(fid)
    ilegivel = ilegivel or ("a ficha da frente" if rc == 2 else "a lista de fatias" if rc_fatias == 2 else "")
    m = FATIA.match(FEATURE or "")
    n = int(m.group(2)) if m else 1 if FEATURE else next((k for k, x in lidas.items() if x[0] == "planejada"), None)
    if n and not (ABRINDO and ilegivel):   # na abertura, o Aviso toma o lugar da fatia: são até 5 itens
        estado, texto = lidas.get(n, ("", ""))   # o motivo do descarte pode ter " · " e confundir os campos: só o estado
        frase = frase_simples(FEATURE) if estado != "descartada" else ""
        sem = " (fatia descartada)" if estado == "descartada" else " (sem descrição registrada)"
        linhas.append("Fatia: s%d%s" % (n, ": " + limpo(frase) if frase else texto or sem))
else:
    linhas.append("Feature: " + limpo(FEATURE))
    linhas.append("Para quê: " + (limpo(para_que(FEATURE)) or "não registrado"))
if DECISAO_DA_FRENTE:
    linhas.append("Fase: frente " + DECISAO_DA_FRENTE)
    agora = "nada a fazer nesta frente"
elif FEATURE or ABRINDO:
    fase, andando = (ABRINDO, True) if ABRINDO else fase_de(FEATURE)
    onde, da_tarefa, _ = tarefa(FEATURE) if fase == "build" and andando and FEATURE else ("", "", "")
    if onde and not (ABRINDO and onde == "tarefa não registrada"):   # build que abre agora ainda não gravou a lista
        linhas.append("Fase: Build em andamento, " + onde)
        agora = da_tarefa
    else:
        agora = AGORA[fase][0 if andando else 1]
        linhas.append("Fase: %s%s" % (NOME[fase], " em andamento" if andando else ", concluída"))
else:
    linhas.append("Fase: ainda não começou")
    agora = AGORA["escopo"][1]
linhas.append("Agora: " + agora)
if ilegivel:
    linhas.append("Aviso: não consegui ler %s (formato inválido); peça \"mostra a fila\"" % ilegivel)
if ABRINDO:
    sai(linhas)
linhas.append("Espera de você: não fica registrado no projeto; veja a última mensagem da conversa")
if FRENTE:
    linhas.append('Fila inteira: peça "mostra a fila"')
print("\n".join(linhas))
sys.stdout.flush()
fim(0, "OK")
PY
