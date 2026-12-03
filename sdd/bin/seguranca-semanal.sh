#!/usr/bin/env bash
# seguranca-semanal.sh — a rodada semanal do app publicado (F36S6): roda o seguranca-app.sh, decide por regra fixa se o
# app piorou em relação ao último relatório publicado e, se piorou, escreve o título e o corpo de uma issue curta e sem
# nomes. O modelo de Action (sdd/templates/workflows/seguranca-semanal.yml) chama isto toda semana; `instalar` o copia.
#
# Por que existe: a conferência do app só rodava na publicação; um projeto parado nunca era conferido de novo. A decisão
# fica aqui, e não no YAML, para ser testada no computador; o agente não decide a nota nem o "piorou?".
#
# USO-INICIO
#   seguranca-semanal.sh rodada --dir DIR [--raiz DIR] [--catalogo ARQ] [--abertas ARQ] [--execucao URL] [--publico]
#       roda sdd/bin/seguranca-app.sh com o relatório em DIR/APP_PUBLICADO.md (DIR fora de sdd/reports) e lê só as
#       linhas de máquina dele (resultado, nota, conferencia, comparacao). Piorou = nota menor que a do relatório
#       anterior (A+ > A > B > C > D > F) ou pelo menos um achado novo; sem anterior, pelo menos um achado; chave
#       exposta, sempre. Com aviso, grava DIR/TITULO.txt e DIR/ISSUE.md, só com texto fixo, notas e números (nunca
#       nome de tabela, rota, URL ou valor lido), e a marca <!-- sdd-seguranca-semanal:<16 hex> -->.
#       --abertas: o JSON de `gh issue list --json number,author,body`; uma issue aberta pela conta da Action com a
#       mesma marca cala o aviso (de outra conta, não conta). --publico: o relatório diz que é visível a todos.
#       A saída do seguranca-app.sh (onde podem sair nomes de tabela) nunca é repassada.
#       0 SEM AVISO (também DESLIGADA e INCONCLUSIVO) · 10 AVISO (abra a issue) · 64 ERRO (config ou relatório)
#   seguranca-semanal.sh instalar [--raiz DIR]
#       copia o modelo para .github/workflows/seguranca-semanal.yml; nunca sobrescreve nem segue atalho.
#       0 INSTALADO · 10 NADA A FAZER (o arquivo já existe) · 64 ERRO DE USO (sem git, sem o modelo)
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib · rede só a do seguranca-app.sh.

set -u
_sdd_0="${0//\\//}"   # caminho do Windows (C:\…\x.sh) vira C:/…/x.sh
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_bin=.; else _sdd_bin="${_sdd_0%/*}"; fi
if [ -f "${_sdd_bin}/lib/python.sh" ]; then . "${_sdd_bin}/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }; sdd_python_exigir() { :; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi

case "${1:-}" in
  -h|--help)
    sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'
    exit 0 ;;
esac

if ! sdd_python_pronto; then
  echo "🛑 seguranca-semanal: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo; nada foi pedido ao app.\n' >&2
  exit 64
fi

SDD_SEMANAL_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_SEMANAL_BASH="${BASH}"
export SDD_SEMANAL_BIN SDD_SEMANAL_BASH

# -I: nem a pasta atual nem PYTHON* entram no caminho de módulos (F36S3)
exec python3 -I -B - "$@" <<'PY'
import sys as _sdd_sys  # F16W2: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import hashlib, json, os, re, shutil, subprocess, sys

VERSAO = "1.0.0"
BIN = os.environ.get("SDD_SEMANAL_BIN") or "."
BASH = os.environ.get("SDD_SEMANAL_BASH") or "bash"
APP = os.environ.get("SDD_SEGURANCA_APP") or os.path.join(BIN, "seguranca-app.sh")   # os testes trocam o script
MODELO = os.path.join(BIN, os.pardir, "templates", "workflows", "seguranca-semanal.yml")
DESTINO_WF = os.path.join(".github", "workflows", "seguranca-semanal.yml")
ESCADA = {"A+": 6, "A": 5, "B": 4, "C": 3, "D": 2, "F": 1}
AUTORES = {"app/github-actions", "github-actions[bot]"}
MAX_ABERTAS = 1024 * 1024
ID = r"A\d\d-[a-z0-9-]+"
LISTA = r"(?:-|%s(?:,%s)*)" % (ID, ID)
RE_RESULTADO = re.compile(r"(?m)^resultado: (SEM ACHADO|ACHADOS|CHAVE EXPOSTA|INCONCLUSIVO|ERRO DE USO|DESLIGADA)$")
RE_NOTA = re.compile(r"(?m)^nota: (A\+|A|B|C|D|F)(?: \(parcial\))? · ")
RE_CONF = re.compile(r"(?m)^conferencia: v1 · achados=(%s) · limpeza=" % LISTA)
RE_COMP = re.compile(r"(?m)^comparacao: v1 · anterior=(-|erro|\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) · nota-anterior=(-|A\+|A|B|C|D|F)"
                     r" · novos=(%s) · novos-gravidade=alta:(\d{1,3}),media:(\d{1,3}),baixa:(\d{1,3})$" % LISTA)
RE_EXECUCAO = re.compile(r"^https://github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}/actions/runs/[0-9]{1,20}$")
LINHA_PUBLICO = "Este relatório é visível a qualquer pessoa: o repositório é público."


def fim(rc, palavra, seta):
    print("RESULTADO: %s" % palavra)
    print("→ %s" % seta)
    sys.exit(rc)


def uso(msg):
    print("🛑 seguranca-semanal: %s" % msg, file=sys.stderr)
    print("RESULTADO: ERRO", file=sys.stderr)
    print("→ rode com --help para ver o uso; nada foi pedido ao app.", file=sys.stderr)
    sys.exit(64)


def limpo(texto, n=300):
    return re.sub(r"[\x00-\x1f\x7f]", " ", texto or "")[:n]


# ── opções ─────────────────────────────────────────────────────────────────
args = sys.argv[1:]
if not args or args[0] not in ("rodada", "instalar"):
    uso("diga o modo: rodada ou instalar")
modo, args = args[0], args[1:]
COM_VALOR = {"--dir", "--raiz", "--catalogo", "--abertas", "--execucao"}
op = {"--publico": False}
i = 0
while i < len(args):
    a = args[i]
    if a in COM_VALOR:
        if i + 1 >= len(args) or args[i + 1] == "":
            uso("%s precisa de um valor" % a)
        op[a] = args[i + 1]
        i += 2
    elif a == "--publico":
        op[a] = True
        i += 1
    else:
        uso("opção desconhecida: %s" % limpo(a, 80))
if modo == "instalar" and set(op) - {"--raiz", "--publico"} or (modo == "instalar" and op["--publico"]):
    uso("instalar aceita só --raiz")
RAIZ = os.path.abspath(op.get("--raiz") or os.getcwd())
if not os.path.isdir(RAIZ):
    uso("a pasta do projeto não existe: %s" % limpo(RAIZ, 200))


def dentro(caminho, pasta):
    try:
        return os.path.commonpath([os.path.realpath(caminho), os.path.realpath(pasta)]) == os.path.realpath(pasta)
    except ValueError:            # outro disco no Windows
        return False


# ── instalar ───────────────────────────────────────────────────────────────
def instalar():
    try:
        topo = subprocess.run(["git", "-C", RAIZ, "rev-parse", "--show-toplevel"], capture_output=True,
                              encoding="utf-8", errors="replace")
    except OSError:
        uso("git não encontrado")
    if topo.returncode != 0 or os.path.realpath(topo.stdout.strip()) != os.path.realpath(RAIZ):
        uso("a pasta não é a raiz de um projeto git: %s" % limpo(RAIZ, 200))
    if not os.path.isfile(MODELO):
        uso("o modelo não está no pacote: sdd/templates/workflows/seguranca-semanal.yml")
    g, w = os.path.join(RAIZ, ".github"), os.path.join(RAIZ, ".github", "workflows")
    dest = os.path.join(RAIZ, DESTINO_WF)
    for c in (g, w, dest):
        if os.path.islink(c):
            fim(10, "NADA A FAZER", "%s é um atalho: não mexi em nada." % os.path.relpath(c, RAIZ).replace(os.sep, "/"))
    if os.path.lexists(dest):
        fim(10, "NADA A FAZER", "%s já existe: não mexi nele (para trocar pelo modelo novo, apague-o e rode de novo)."
            % DESTINO_WF.replace(os.sep, "/"))
    for c in (g, w):
        if os.path.lexists(c) and not os.path.isdir(c):
            uso("%s existe e não é pasta" % os.path.relpath(c, RAIZ).replace(os.sep, "/"))
    os.makedirs(w, exist_ok=True)
    with open(MODELO, "rb") as f:
        dados = f.read()
    fd = os.open(dest, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)    # O_EXCL: nunca sobrescreve
    with os.fdopen(fd, "wb") as f:
        f.write(dados)
    print("✅ criado: %s" % DESTINO_WF.replace(os.sep, "/"))
    fim(0, "INSTALADO", "faça o commit do arquivo e confira security.app_url no sdd/config.yaml; a rodada é toda "
        "segunda, ou pelo botão \"Run workflow\" da aba Actions.")


if modo == "instalar":
    instalar()

# ── rodada ─────────────────────────────────────────────────────────────────
if not op.get("--dir"):
    uso("rodada precisa de --dir (a pasta do relatório da rodada, fora de sdd/reports)")
DIR = os.path.abspath(op["--dir"])
if dentro(DIR, os.path.join(RAIZ, "sdd", "reports")):
    uso("--dir não pode ficar dentro de sdd/reports: o relatório da rodada viraria a base da próxima comparação")
if os.path.islink(DIR) or (os.path.lexists(DIR) and not os.path.isdir(DIR)):
    uso("--dir precisa ser uma pasta (não um atalho)")
os.makedirs(DIR, exist_ok=True)
REL = os.path.join(DIR, "APP_PUBLICADO.md")
TITULO, ISSUE = os.path.join(DIR, "TITULO.txt"), os.path.join(DIR, "ISSUE.md")
for velho in (REL, TITULO, ISSUE):
    if os.path.islink(velho) or os.path.isfile(velho):
        os.remove(velho)
execucao = op.get("--execucao") or ""
EXECUCAO = execucao if RE_EXECUCAO.match(execucao) else ""

if not os.path.isfile(APP):
    print("🛑 sdd/bin/seguranca-app.sh não está neste projeto.")
    fim(64, "ERRO", "atualize o SDD Open do projeto; nada foi pedido ao app.")
cmd = [BASH, APP, "--raiz", RAIZ, "--saida", REL]
if op.get("--catalogo"):
    cmd += ["--catalogo", op["--catalogo"]]
try:
    # a saída é capturada e descartada: o terminal do seguranca-app.sh traz nomes de tabela (AT-004)
    proc = subprocess.run(cmd, cwd=RAIZ, capture_output=True, encoding="utf-8", errors="replace", timeout=900)
    rc_app = proc.returncode
except (OSError, subprocess.TimeoutExpired) as e:
    print("🛑 a conferência não terminou (%s)." % type(e).__name__)
    fim(64, "ERRO", "rode bash sdd/bin/seguranca-app.sh à mão para ver o motivo.")

try:
    with open(REL, encoding="utf-8", errors="replace") as f:
        texto = f.read(512 * 1024)
except OSError:
    texto = ""
m = RE_RESULTADO.search(texto)
if not m:
    print("🛑 a conferência saiu %d sem gravar um relatório legível." % rc_app)
    fim(64, "ERRO", "rode bash sdd/bin/seguranca-app.sh à mão para ver o motivo.")
resultado = m.group(1)
if op["--publico"]:          # AT-006: em toda rodada que gravou relatório, inclusive desligada e inconclusiva
    with open(REL, "a", encoding="utf-8", newline="\n") as f:
        f.write("\n%s\n" % LINHA_PUBLICO)
if resultado == "DESLIGADA":
    print("ℹ️ rodada desligada: security.app_url está vazio no sdd/config.yaml; nada foi pedido ao app.")
    fim(0, "DESLIGADA", "para ligar, preencha security.app_url no sdd/config.yaml e faça o commit.")
if resultado == "INCONCLUSIVO":
    print("⚠️ inconclusivo: o app não respondeu; sem aviso nesta semana (o relatório anexado diz o motivo).")
    fim(0, "INCONCLUSIVO", "se o app caiu, quem avisa é o seu host; a próxima rodada é na semana que vem.")
if resultado == "ERRO DE USO" or rc_app not in (0, 1, 2):
    mot = re.search(r"(?m)^motivo: (.*)$", texto)
    print("🛑 a conferência parou: %s" % limpo(mot.group(1) if mot else "saída %d" % rc_app))
    fim(64, "ERRO", "corrija o sdd/config.yaml (ou o catálogo) e rode de novo.")

mn, mc, mp = RE_NOTA.search(texto), RE_CONF.search(texto), RE_COMP.search(texto)
if not (mn and mc and mp):
    print("🛑 o relatório não tem as linhas de máquina (nota, conferencia, comparacao): seguranca-app.sh antigo?")
    fim(64, "ERRO", "atualize o SDD Open do projeto (seguranca-app.sh 1.4.0 ou mais novo).")
nota, achados = mn.group(1), mc.group(1)
anterior, nota_ant, novos = mp.group(1), mp.group(2), mp.group(3)
g_alta, g_media, g_baixa = (int(x) for x in mp.group(4, 5, 6))
n_novos = 0 if novos == "-" else len(novos.split(","))

# a regra fixa (Decision 2 do DESIGN)
tipo = None
if resultado == "CHAVE EXPOSTA":
    tipo = "incidente"
elif anterior in ("-", "erro"):
    tipo = "primeira" if achados != "-" else None
elif nota_ant != "-" and ESCADA[nota] < ESCADA[nota_ant]:
    tipo = "piorou"
elif n_novos:
    tipo = "novos"

print("nota: %s · na última publicação: %s · problemas novos: %d" % (
    nota, nota_ant if anterior not in ("-", "erro") else "sem relatório para comparar", n_novos))
if not tipo:
    fim(0, "SEM AVISO", "o app não piorou desde a última publicação; o relatório fica anexado à execução.")

marca = hashlib.sha256(("v1|%s|%s|%s" % (resultado, nota, achados)).encode("utf-8")).hexdigest()[:16]
LINHA_MARCA = "<!-- sdd-seguranca-semanal:%s -->" % marca


def issue_aberta():
    arq = op.get("--abertas")
    if not arq:
        return None
    try:
        if os.path.islink(arq) or os.path.getsize(arq) > MAX_ABERTAS:
            raise ValueError("grande demais ou atalho")
        with open(arq, encoding="utf-8") as f:
            lista = json.load(f)
        if not isinstance(lista, list):
            raise ValueError("não é uma lista")
    except (OSError, ValueError) as e:
        print("⚠️ a lista de issues abertas não foi lida (%s): sigo como se não houvesse nenhuma." % type(e).__name__)
        return None
    for it in lista:
        if not isinstance(it, dict):
            continue
        autor = (it.get("author") or {}).get("login") if isinstance(it.get("author"), dict) else None
        if autor not in AUTORES:
            continue                           # S17: issue de outra conta nunca cala o aviso
        corpo = it.get("body") if isinstance(it.get("body"), str) else ""
        if LINHA_MARCA in corpo.splitlines():
            n = it.get("number")
            return n if isinstance(n, int) and not isinstance(n, bool) else "?"
    return None


aberta = issue_aberta()
if aberta is not None:
    print("ℹ️ já existe a issue #%s aberta para este mesmo estado do app: não abro outra." % aberta)
    fim(0, "SEM AVISO", "feche a issue #%s depois de consertar e publicar." % aberta)


def titulo():
    if tipo == "incidente":
        return "Segurança do app: chave secreta exposta no site (nota %s)" % nota
    if tipo == "primeira":
        return "Segurança do app: a primeira rodada semanal achou problema (nota %s)" % nota
    if tipo == "piorou":
        return "Segurança do app: a nota caiu de %s para %s" % (nota_ant, nota)
    return "Segurança do app: %d problema(s) novo(s) desde a última publicação (nota %s)" % (n_novos, nota)


def corpo_issue():
    corpo = ["A conferência semanal do app publicado achou o app pior do que na última publicação.", ""]
    if tipo == "incidente":
        corpo = ["🛑 A conferência semanal achou uma **chave secreta** no código que o site entrega a qualquer visitante. "
                 "Ela já vazou: troque a chave antes de qualquer outra coisa (peça ao agente: `/sdd-seguranca incidente`).", ""]
    elif tipo == "primeira":
        corpo = ["A primeira conferência semanal do app publicado achou problema. Ainda não há relatório publicado para "
                 "comparar, então tudo o que ela achou conta como novo.", ""]
    corpo += ["| | |", "|---|---|",
              "| Nota na última publicação | %s |" % (nota_ant if anterior not in ("-", "erro") else "sem relatório"),
              "| Nota agora | %s |" % nota]
    corpo.append("| Problemas novos | %d (gravidade alta: %d · média: %d · baixa: %d) |" % (   # AT-004, também 0
        n_novos, g_alta, g_media, g_baixa))
    corpo += ["", "**O que fazer**", ""]
    if EXECUCAO:
        corpo.append("1. Abra o relatório anexado a esta execução (seção Artifacts): %s" % EXECUCAO)
    else:
        corpo.append("1. Abra o relatório anexado à última execução da aba Actions (seção Artifacts).")
    corpo += ["2. Peça ao agente: `/sdd-seguranca app` e siga o \"o que fazer\" de cada achado.",
              "3. Depois de consertar e publicar, feche esta issue.", "",
              "Esta issue diz só a nota e quantos problemas: os detalhes ficam no relatório, que só tem a contagem do "
              "que foi lido do banco.", "", LINHA_MARCA]
    return "\n".join(corpo)


with open(TITULO, "w", encoding="utf-8", newline="\n") as f:
    f.write(titulo() + "\n")
with open(ISSUE, "w", encoding="utf-8", newline="\n") as f:
    f.write(corpo_issue() + "\n")
print("aviso: %s" % titulo())
fim(10, "AVISO", "abra a issue com o título de %s e o corpo de %s." % (
    os.path.basename(TITULO), os.path.basename(ISSUE)))
PY
