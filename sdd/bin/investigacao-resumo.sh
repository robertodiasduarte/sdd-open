#!/usr/bin/env bash
# investigacao-resumo.sh — monta, de uma investigação, um resumo só com os itens ou as seções escolhidas, para levar a
# outro repositório (F62 s4). Lê o arquivo do disco (sdd/investigacoes/<ID>.md, uma extra, ou um INVESTIGACAO_<F>.md de
# qualquer repositório) e grava o resumo num arquivo novo fora de qualquer repositório git: a pessoa o lê inteiro antes
# de anexá-lo no destino (roadmap-gravar.sh anexo, com o OK de sempre). Nunca envia nada.
# Doc: docs/fronts-queue.md. Desenho: DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s4 (Decision 6).
#
# USO-INICIO
#   investigacao-resumo.sh <investigação> --listar
#                                       os códigos I-nn (linhas de tabela "| I-nn |") e as seções numeradas (títulos
#                                       "## " a "###### ", fora de cerca de código), para escolher
#   investigacao-resumo.sh <investigação> [--itens I-01,I-03] [--secoes 2,5] --para <arquivo> [--aceito-nao-conferido]
#                                       grava em <arquivo> (que ainda não existe, numa pasta fora de repositório git):
#                                       um cabeçalho (a frente, quando o caminho a diz; a data do "Conferido em:"; a
#                                       versão do código do "Commit:"; ou "não informada"; nunca o nome do repositório
#                                       nem o do arquivo), as linhas dos itens escolhidos com o cabeçalho da tabela
#                                       deles, e o texto das seções escolhidas, na ordem do documento
#       O texto montado passa pelo docs-varredura.sh (ao lado) antes de gravar: achado (segredo, e-mail de pessoa,
#       CPF/CNPJ válido, certificado, chave privada) recusa sem mostrar o trecho; a dispensa "docs-varredura:" não vale.
#       Sem o gitleaks (NÃO CONFERIDO), recusa; --aceito-nao-conferido (só com o OK da pessoa) grava assim mesmo, com as
#       outras regras da varredura valendo. Avisos só na tela: a varredura não reconhece número interno, nome de
#       cliente nem caminho privado (leia o arquivo inteiro antes de usar); um item escolhido cita outro que ficou de
#       fora; o texto escolhido traz o nome do repositório de origem (o nome não é mostrado).
#       0 OK (listado ou gravado) · 2 REPROVOU (item ou seção que não existe, repetida no documento ou pedida duas
#       vezes, --para que já existe, sem a pasta ou dentro de um repositório git, arquivo que não é UTF-8, achado da
#       varredura ou não conferido) · 64 ERRO DE USO (opção, escolha fora do molde, sem escolha, sem --para)
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib · sem rede; o git só para saber se a pasta é um
# repositório.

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
  echo "🛑 investigacao-resumo: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

SDD_RESUMO_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_RESUMO_BASH="${BASH}"   # LM-029: o docs-varredura roda com o mesmo bash, nunca o do WSL
export SDD_RESUMO_BIN SDD_RESUMO_BASH

exec python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # LM-015: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import importlib.util, os, re, shutil, subprocess, sys, tempfile

PALAVRA = {0: "OK", 2: "REPROVOU", 64: "ERRO DE USO"}
ITEM = re.compile(r"^\|\s*(I-[0-9]+)\s*\|")
REF_ITEM = re.compile(r"\bI-[0-9]+\b")
TITULO = re.compile(r"^ {0,3}(#{2,6})\s+(\S.*?)\s*#*\s*$")   # revisão D1, N1: até 3 espaços antes do #
CONFERIDO = re.compile(r"Conferido em\s*:?\s*\**\s*:?\s*([0-9]{4}-[0-9]{2}-[0-9]{2})\b")
COMMIT = re.compile(r"Commit\s*:?\s*\**\s*:?\s*`?([0-9a-f]{7,40})\b")
FRENTE = re.compile(r"(?:^|/)sdd/investigacoes/([A-Za-z0-9_]+)(?:/[a-z0-9-]{1,60})?\.md$")
AVISO_LEIA = ("⚠️  a varredura não reconhece número interno, nome de cliente nem caminho privado: leia o arquivo inteiro "
              "antes de usar.")


def fim(codigo, seta=None):
    if seta:
        print("→ " + seta)
    print("RESULTADO: " + PALAVRA[codigo])
    sys.exit(codigo)


def recusa(motivo, seta):
    print("🛑 investigacao-resumo: " + motivo)
    fim(2, seta)


def uso(motivo, seta):
    print("🛑 investigacao-resumo: " + motivo)
    fim(64, seta)


# --- argumentos ---------------------------------------------------------------------------------------------------
args = sys.argv[1:]
POS, OPC = [], {}
while args:
    a = args.pop(0)
    if a in ("--listar", "--aceito-nao-conferido"):
        OPC[a] = True
    elif a in ("--itens", "--secoes", "--para"):
        if not args or args[0].startswith("--"):
            uso("%s sem valor" % a, "passe o valor logo depois da opção.")
        if a in OPC:
            uso("%s repetida" % a, "passe cada opção uma vez.")
        OPC[a] = args.pop(0)
    elif a.startswith("--"):
        uso("opção desconhecida: %s" % a, "veja as opções com -h.")
    else:
        POS.append(a)
if len(POS) != 1:
    uso("passe o arquivo da investigação (um só)", "ex.: investigacao-resumo.sh sdd/investigacoes/F62.md --listar.")
ESCOLHE = "--itens" in OPC or "--secoes" in OPC
if "--listar" in OPC and (ESCOLHE or "--para" in OPC):
    uso("--listar não se junta a --itens, --secoes nem --para", "liste primeiro; depois escolha numa chamada própria.")
if "--listar" not in OPC and not ESCOLHE:
    uso("escolha o que entra: --itens I-01,I-03 e/ou --secoes 2,5 (ou --listar para ver o que há)", "veja o uso com -h.")
if ESCOLHE and "--para" not in OPC:
    uso("o resumo pede --para <arquivo>", "passe um arquivo novo fora de repositório, ex.: --para ~/Desktop/resumo.md.")


def lista(opc, molde, como):
    vals = [v.strip() for v in OPC.get(opc, "").split(",")] if opc in OPC else []
    if opc in OPC and (not vals or any(not re.match(molde, v) for v in vals)):
        uso("%s fora do molde: %s" % (opc, OPC[opc]), "ex.: %s." % como)
    repetidos = sorted({v for v in vals if vals.count(v) > 1})
    if repetidos:
        recusa("%s pede %s mais de uma vez; nada foi gravado" % (opc, ", ".join(repetidos)), "passe cada um uma vez.")
    return vals


ITENS = lista("--itens", r"^I-[0-9]+$", "--itens I-01,I-03")
SECOES = [int(v) for v in lista("--secoes", r"^[1-9][0-9]*$", "--secoes 2,5")]

ARQ = POS[0]
try:
    with open(ARQ, "rb") as h:
        dados = h.read()
except OSError:
    uso("não consegui ler %s" % ARQ, "confira o caminho da investigação.")
try:
    TEXTO = dados.decode("utf-8").replace("\r\n", "\n")
except UnicodeDecodeError:
    recusa("a investigação não está em UTF-8; nada foi gravado", "salve o arquivo em UTF-8 e rode de novo.")
LINHAS = TEXTO.split("\n")

# --- leitura: itens e seções fora de cerca --------------------------------------------------------------------------
# revisão do código, rodada 1, R2: a cerca fecha só com o mesmo caractere, de comprimento igual ou maior e sem texto
MARCA = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
CERCA = []
aberta = None
for l in LINHAS:
    m = MARCA.match(l)
    if aberta is None:
        if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            aberta = m.group(1)
            CERCA.append(True)
            continue
        CERCA.append(False)
        continue
    if m and m.group(1)[0] == aberta[0] and len(m.group(1)) >= len(aberta) and not m.group(2).strip():
        aberta = None
    CERCA.append(True)
POS_ITEM = {}      # código: [índices]
TITULOS = []       # [(índice, nível, título)]
LIMITES = []       # [(índice, nível)] de todo título, também o "# " (revisão do código, rodada 4, R1: ele fecha a seção)
for i, l in enumerate(LINHAS):
    if CERCA[i]:
        continue
    m = ITEM.match(l.strip())
    if m:
        POS_ITEM.setdefault(m.group(1), []).append(i)
    t = TITULO.match(l)
    if t:
        TITULOS.append((i, len(t.group(1)), t.group(2)))
    u = re.match(r"^ {0,3}(#{1,6})(\s|$)", l)
    if u:
        LIMITES.append((i, len(u.group(1))))

if "--listar" in OPC:
    print("Itens: %s" % (", ".join(sorted(POS_ITEM, key=lambda c: int(c[2:]))) or "nenhum (escolha por seção)"))
    print("Seções:")
    for n, (i, nivel, titulo) in enumerate(TITULOS, 1):
        print("  %d. %s%s" % (n, "  " * (nivel - 2), titulo))
    if not TITULOS:
        print("  nenhuma")
    fim(0, "escolha com --itens I-01,I-03 e/ou --secoes 2,5 e passe --para <arquivo fora de repositório>.")

for c in ITENS:
    if c not in POS_ITEM:
        recusa("o item %s não está na investigação; nada foi gravado" % c, "veja os itens com --listar.")
    if len(POS_ITEM[c]) > 1:
        recusa("o item %s aparece %d vezes na investigação; nada foi gravado" % (c, len(POS_ITEM[c])),
               "escolha pela seção (--secoes) ou corrija a investigação na origem.")
for n in SECOES:
    if n > len(TITULOS):
        recusa("a seção %d não existe (a investigação tem %d); nada foi gravado" % (n, len(TITULOS)),
               "veja as seções com --listar.")

# --- o destino ------------------------------------------------------------------------------------------------------
PARA = os.path.abspath(os.path.expanduser(OPC["--para"]))
PASTA = os.path.dirname(PARA)
if os.path.lexists(PARA):
    recusa("%s já existe; nada foi gravado" % PARA, "passe um arquivo novo em --para (o resumo nunca sobrescreve).")
if not os.path.isdir(PASTA):
    recusa("a pasta %s não existe; nada foi gravado" % PASTA, "crie a pasta ou passe outra em --para.")
try:
    # revisão do código, rodada 3, R2: --git-dir também reconhece o repositório bare (sem árvore de trabalho)
    _git = subprocess.run(["git", "-C", PASTA, "rev-parse", "--git-dir"], stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    dentro_git = _git.returncode == 0
except OSError:
    dentro_git = False
# revisão do código, rodada 1, R1: o git falhar (safe.directory, sem git) não prova que a pasta está fora; um .git numa
# pasta acima também conta
_d = os.path.realpath(PASTA)
while not dentro_git:
    if os.path.lexists(os.path.join(_d, ".git")) or all(
            os.path.exists(os.path.join(_d, n)) for n in ("HEAD", "objects", "refs")):   # .git, ou um bare
        dentro_git = True
    _cima = os.path.dirname(_d)
    if _cima == _d:
        break
    _d = _cima
if dentro_git:
    recusa("a pasta de --para fica dentro de um repositório git; nada foi gravado",
           "grave o resumo fora de repositório (ex.: --para ~/Desktop/resumo.md), leia-o inteiro e só então anexe-o "
           "no destino com roadmap-gravar.sh anexo.")


# --- montar ---------------------------------------------------------------------------------------------------------
def cabecalho_da_tabela(i):
    """As 2 primeiras linhas da tabela que contém a linha i (o cabeçalho e o separador), ou None."""
    j = i
    while j > 0 and LINHAS[j - 1].lstrip().startswith("|") and not CERCA[j - 1]:
        j -= 1
    if j + 1 < i and re.match(r"^\s*\|[\s:|-]+\|\s*$", LINHAS[j + 1]):
        return (LINHAS[j], LINHAS[j + 1])
    return None


TOPO = []
for _i, l in enumerate(LINHAS):
    if CERCA[_i]:
        continue   # revisão do código, rodada 3, R1: exemplo dentro de cerca não é a data nem a versão
    if TITULO.match(l):
        break
    TOPO.append(l)
# revisão do código, rodada 6, R2: o campo é a linha que começa com "Conferido em" (o "Commit" da mesma linha, ou a
# linha que começa com "Commit"); a citação no meio do texto não conta, como no leitor (apontamentos.py)
m_data = m_commit = None
for l in TOPO:
    s = re.sub(r"^\**\s*", "", l.strip())
    if m_data is None and CONFERIDO.match(s):
        m_data, m_commit = CONFERIDO.match(s), COMMIT.search(s)
for l in TOPO if m_commit is None else []:
    s = re.sub(r"^\**\s*", "", l.strip())
    if COMMIT.match(s):
        m_commit = COMMIT.match(s)
        break
m_frente = FRENTE.search(os.path.abspath(ARQ).replace(os.sep, "/"))
# revisão do código, rodada 2, R1: as seções escolhidas viram intervalos unidos (seção e subseção saem uma vez); o item
# que já está num intervalo não se repete; os pedaços saem na ordem do documento
INTERVALOS = []
for n in sorted(SECOES):
    i, nivel, _ = TITULOS[n - 1]
    fim_sec = next((j for (j, nv) in LIMITES if j > i and nv <= nivel), len(LINHAS))
    INTERVALOS.append([i, fim_sec])
INTERVALOS.sort()
UNIDOS = []
for a, b in INTERVALOS:
    if UNIDOS and a <= UNIDOS[-1][1]:
        UNIDOS[-1][1] = max(UNIDOS[-1][1], b)
    else:
        UNIDOS.append([a, b])
LEVADAS = set()   # índices das linhas que o resumo leva (itens e seções)
for a, b in UNIDOS:
    LEVADAS.update(range(a, b))
PEDACOS = [(a, "secao", b) for a, b in UNIDOS]
PEDACOS += [(POS_ITEM[c][0], "item", None) for c in ITENS if POS_ITEM[c][0] not in LEVADAS]
PEDACOS.sort()
corpo = []
ultimo_cab = None
for inicio, tipo, fim_sec in PEDACOS:
    if tipo == "secao":
        trecho = LINHAS[inicio:fim_sec]
        while trecho and not trecho[-1].strip():
            trecho.pop()
        if corpo:
            corpo.append("")
        corpo += trecho
        ultimo_cab = None
        continue
    cab = cabecalho_da_tabela(inicio)
    if cab is not None and cab != ultimo_cab:
        if corpo:
            corpo.append("")
        corpo += list(cab)
        ultimo_cab = cab
    corpo.append(LINHAS[inicio])
    LEVADAS.add(inicio)
ESCOLHIDO = "\n".join(corpo)
if "docs-varredura:" in ESCOLHIDO.lower():
    recusa("o texto escolhido traz a dispensa \"docs-varredura:\", que não vale no resumo; nada foi gravado",
           "deixe de fora o item ou a seção com a dispensa (o dado que ela protege não deve sair do repositório).")
RESUMO = "\n".join([
    "# Resumo de investigação",
    "",
    "Origem: investigação da frente %s" % m_frente.group(1) if m_frente else "Origem: investigação de outro repositório",
    "Conferida em: %s" % (m_data.group(1) if m_data else "não informada"),
    "Versão do código: %s" % (m_commit.group(1) if m_commit else "não informada"),
    "",
    "> Só os itens escolhidos. As provas citam arquivos do repositório de origem, que quem lê pode não alcançar.",
    "",
    ESCOLHIDO,
]) + "\n"


# --- varredura (o mesmo contrato do varrer() do roadmap-gravar.sh) -------------------------------------------------
def achados(linhas):
    for l in linhas:
        if l.startswith("🔴") or l.startswith("   …"):
            print(l.replace("resumo.md", "o resumo"))
    recusa("a varredura achou no resumo dado que não pode sair; nada foi gravado",
           "deixe de fora o item ou a seção com o dado (o trecho não é mostrado de propósito) e rode de novo.")


def varrer(texto):
    sh = os.path.join(os.environ.get("SDD_RESUMO_BIN", ""), "docs-varredura.sh")
    sem = ("o docs-varredura não está ao lado do script: nada pode ser conferido no resumo; nada foi gravado",
           "copie sdd/bin/docs-varredura.sh e docs-varredura.py do SDD Open para o lado do script (o init do sdd-open "
           "completa o que falta em sdd/bin/) e rode de novo.")
    if not os.path.isfile(sh):
        recusa(*sem)
    d = tempfile.mkdtemp(prefix="sdd-resumo-varredura-")
    try:
        bruto = texto.encode("utf-8")
        with open(os.path.join(d, "resumo.md"), "wb") as h:
            h.write(bruto)
        try:
            p = subprocess.run([os.environ.get("SDD_RESUMO_BASH") or "bash", sh, "--pasta", d], stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
        except OSError:
            recusa(*sem)
        saida = p.stdout.replace(d + os.sep, "").replace(d + "/", "").replace(d, "a pasta temporária")
        if p.returncode == 0:
            return
        if p.returncode == 1:
            achados(saida.splitlines())
        if p.returncode != 2:
            uso("a varredura saiu %d ao conferir o resumo: %s" % (p.returncode, (saida.strip().splitlines() or ["?"])[0]),
                "rode bash sdd/bin/docs-varredura.sh -h e confira o Python e o gitleaks; nada foi gravado.")
        if "--aceito-nao-conferido" not in OPC:
            recusa("a varredura não conferiu o resumo: sem o gitleaks, o segredo não é procurado; nada foi gravado",
                   "instale o gitleaks (brew install gitleaks) e rode de novo; ou, com o OK da pessoa, passe "
                   "--aceito-nao-conferido (as outras regras da varredura continuam valendo).")
        caminho = os.path.join(os.environ.get("SDD_RESUMO_BIN", ""), "docs-varredura.py")
        try:
            spec = importlib.util.spec_from_file_location("docs_varredura", caminho)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            regras = mod.regras_do_arquivo
        except Exception:
            recusa(*sem)
        lista_ = regras("resumo.md", bruto, False)
        if lista_:
            achados(["🔴 %s · %s" % ("%s:%d" % (r, n) if n else r, regra) for r, n, regra in lista_])
        print("⚠️  a busca de segredo (gitleaks) não rodou no resumo; as outras regras da varredura passaram.")
    finally:
        shutil.rmtree(d, ignore_errors=True)


varrer(RESUMO)

# --- avisos (só na tela) --------------------------------------------------------------------------------------------
print(AVISO_LEIA)
# revisão do código, rodada 1, R3: vale o que o resumo leva, pelos itens e pelas seções
LEVADOS = {c for c, idx in POS_ITEM.items() if any(i in LEVADAS for i in idx)}
for i in sorted(i for c in LEVADOS for i in POS_ITEM[c] if i in LEVADAS):
    dono = ITEM.match(LINHAS[i].strip()).group(1)
    for citado in sorted(set(REF_ITEM.findall(LINHAS[i])) - {dono} - LEVADOS, key=lambda c: int(c[2:])):
        print("⚠️  %s cita %s, que ficou de fora" % (dono, citado))
nomes = set()
try:
    # revisão do código, rodada 7, R1: o repositório é o do arquivo de verdade (o link simbólico resolvido)
    _top = subprocess.run(["git", "-C", os.path.dirname(os.path.realpath(ARQ)), "rev-parse", "--show-toplevel"],
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL,
                          encoding="utf-8", errors="replace")
    if _top.returncode == 0 and _top.stdout.strip():
        nomes.add(os.path.basename(_top.stdout.strip()))
        _url = subprocess.run(["git", "-C", _top.stdout.strip(), "remote", "get-url", "origin"], stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
        if _url.returncode == 0 and _url.stdout.strip():
            nomes.add(re.sub(r"\.git$", "", _url.stdout.strip().rstrip("/").replace(":", "/").split("/")[-1]))
except OSError:
    pass
# revisão do código, rodada 4, R2: todo nome conta, como palavra inteira (o curto, como "rh", não some nem casa dentro
# de outra palavra)
vezes = sum(len(re.findall(r"(?<![0-9a-z])" + re.escape(n.lower()) + r"(?![0-9a-z])", ESCOLHIDO.lower()))
            for n in nomes if n)
if vezes:
    print("⚠️  o texto escolhido cita o nome do repositório de origem (%d vez(es))" % vezes)

with open(PARA, "x", encoding="utf-8", newline="\n") as h:
    h.write(RESUMO)
print("GRAVADO: %s" % PARA)
fim(0, "leia o arquivo inteiro antes de usar; no destino, anexe-o com roadmap-gravar.sh anexo <ID> --de <arquivo> "
       "(com o OK de sempre).")
PY
