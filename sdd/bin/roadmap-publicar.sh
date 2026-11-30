#!/usr/bin/env bash
# roadmap-publicar.sh — entrega o quadro de frentes (o JSON de `roadmap.sh quadro --json`) ao comando que o próprio
# projeto pôs no slot roadmap.publicar_cmd do sdd/config.yaml, por exemplo para mostrá-lo numa plataforma. O SDD Open
# não conhece plataforma nenhuma: sem o slot, nada acontece. Doc: docs/fronts-queue.md. Desenho:
# DESIGN_F33S3_ROADMAP_QUADRO (Decision 4).
#
# Por que existe: o roadmap.sh promete só leitura e nenhuma rede; o comando do projeto pode ir à rede, então roda aqui,
# num script que nunca para quem o chama (sdd-new-session, sdd-release, sdd-handoff).
#
# USO-INICIO
#   roadmap-publicar.sh [--raiz <pasta>]
#       Lê roadmap.publicar_cmd do sdd/config.yaml; vazio, ausente, sem config, sem fila ou fila sem frentes ⇒ 11, sem
#       rodar nada. Senão roda o comando por bash -c na raiz do repositório, com o JSON do quadro no stdin e teto de
#       60 s (SDD_ROADMAP_PUBLICAR_TETO muda o teto, em segundos). A saída do comando não é mostrada (um token que
#       apareça nela não vaza para o terminal nem para o relatório).
#       0 OK (o comando saiu 0) · 11 PULADO · 20 NAO PUBLICADO (o comando saiu ≠ 0, não existe, passou do teto, aspas
#       sem fechar no slot, ou a fila não pôde ser lida: uma linha de aviso) · 64 ERRO DE USO
#   Para ver o que o comando recebe: bash sdd/bin/roadmap.sh quadro --json
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib · a rede é só a do comando do projeto.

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
  echo "🛑 roadmap-publicar: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

SDD_ROADMAP_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_ROADMAP_BASH="${BASH}"   # LM-029: o roadmap.sh e o comando rodam com o mesmo bash, nunca o do WSL
export SDD_ROADMAP_BIN SDD_ROADMAP_BASH

exec python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # LM-015: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import json, os, re, signal, subprocess, sys

SLOT = "roadmap.publicar_cmd"
BASH = os.environ.get("SDD_ROADMAP_BASH") or "bash"
LER = os.path.join(os.environ.get("SDD_ROADMAP_BIN", "."), "roadmap.sh")


def fim(codigo, palavra, seta=None):
    print("RESULTADO: " + palavra)
    if seta:
        print("→ " + seta)
    sys.exit(codigo)


def uso(motivo, seta):
    print("🛑 roadmap-publicar: " + motivo)
    fim(64, "ERRO DE USO", seta)


def nao_publicou(motivo):
    # G16: uma linha só, com o motivo; nunca o texto do comando nem a saída dele
    print("⚠️  AVISO · %s não publicou: %s; a fila e o fluxo seguem." % (SLOT, motivo))
    fim(20, "NAO PUBLICADO", "confira o comando em sdd/config.yaml (%s); nada mais foi afetado." % SLOT)


args = sys.argv[1:]
raiz = os.getcwd()
while args:
    if args[0] == "--raiz" and len(args) > 1:
        raiz, args = args[1], args[2:]
    else:
        uso("opção desconhecida: %s" % args[0], "a única opção é --raiz <pasta>.")
if not os.path.isdir(raiz):
    uso("a pasta %s não existe" % raiz, "passe em --raiz a pasta do projeto.")
p = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=raiz, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                   stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
if p.returncode != 0:
    uso("fora de um repositório git", "rode dentro da pasta do projeto.")
RAIZ = p.stdout.strip()


def ler_slot():
    """O mesmo leitor do slot.sh: seção de 1º nível, chave com 2 espaços, aspas duplas ou simples, comentário #.
    Devolve (estado, valor): VALOR, AUSENTE ou ASPAS."""
    secao, chave = SLOT.split(".", 1)
    try:
        linhas = open(os.path.join(RAIZ, "sdd", "config.yaml"), encoding="utf-8", errors="replace").read().splitlines()
    except OSError:
        return "AUSENTE", ""
    dentro = False
    for n, l in enumerate(linhas, 1):
        if not l.strip() or l.lstrip().startswith("#"):
            continue
        if re.match(r"^\S", l):
            dentro = l.split("#", 1)[0].strip() == secao + ":"
            continue
        m = re.match(r"^\s+" + re.escape(chave) + r":(.*)$", l) if dentro else None
        if not m:
            continue
        v = m.group(1).strip()
        if v[:1] == '"':
            out, i = [], 1
            while i < len(v) and v[i] != '"':
                if v[i] == "\\" and i + 1 < len(v):
                    i += 1
                out.append(v[i]); i += 1
            if i >= len(v) or not re.match(r"^(\s+#.*)?\s*$", v[i + 1:]):
                return "ASPAS", str(n)
            v = "".join(out)
        elif v[:1] == "'":
            f = re.match(r"'((?:[^']|'')*)'", v)
            if not f or not re.match(r"^(\s+#.*)?\s*$", v[f.end():]):
                return "ASPAS", str(n)
            v = f.group(1).replace("''", "'")
        else:
            v = re.split(r"\s#", v, maxsplit=1)[0].strip()
            if v[:1] in (">", "|"):
                return "BLOCO", str(n)   # bloco de várias linhas do YAML: o slot é de uma linha só (revisão, item 6)
        return "VALOR", v.strip()
    return "AUSENTE", ""


estado, cmd = ler_slot()
if estado == "ASPAS":
    nao_publicou("o valor do slot (sdd/config.yaml, linha %s) abre aspas e não fecha, ou tem texto depois delas" % cmd)
if estado == "BLOCO":
    nao_publicou("o slot (sdd/config.yaml, linha %s) usa um bloco de várias linhas (> ou |); escreva o comando numa "
                 "linha só, entre aspas, ou aponte para um script" % cmd)
if not cmd:
    fim(11, "PULADO")

r = subprocess.run([BASH, LER, "quadro", "--json", "--raiz", RAIZ], cwd=RAIZ, stdout=subprocess.PIPE,
                   stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
if r.returncode in (10, 11):
    fim(11, "PULADO")   # sem fila, ou fila ainda sem frentes: nada a publicar (revisão D1, N2)
if r.returncode != 0:
    nao_publicou("a fila não pôde ser lida (roadmap.sh saiu %d; rode bash sdd/bin/roadmap.sh lint)" % r.returncode)
try:
    n_frentes = len(json.loads(r.stdout.decode("utf-8"))["frentes"])
except (ValueError, KeyError, TypeError, UnicodeDecodeError):
    nao_publicou("o roadmap.sh não devolveu um JSON válido")

try:
    teto = int(os.environ.get("SDD_ROADMAP_PUBLICAR_TETO") or "60")
    if teto < 1:
        raise ValueError
except ValueError:
    uso("SDD_ROADMAP_PUBLICAR_TETO tem de ser um inteiro >= 1", "tire a variável ou passe um número de segundos.")

try:
    proc = subprocess.Popen([BASH, "-c", cmd], cwd=RAIZ, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL, start_new_session=True)
except OSError:
    nao_publicou("o bash não pôde ser iniciado")
try:
    try:
        proc.communicate(r.stdout, timeout=teto)
    except BrokenPipeError:
        proc.wait(timeout=teto)   # o comando não leu o stdin inteiro: vale o exit dele
    rc = proc.returncode
except subprocess.TimeoutExpired:
    try:
        os.killpg(proc.pid, signal.SIGKILL)   # o bash e o que ele abriu (curl, sleep…)
    except (AttributeError, OSError):
        proc.kill()                           # sem grupo de processos (Windows): só o bash
    proc.wait()
    nao_publicou("o comando passou de %d s e foi interrompido" % teto)

if rc == 0:
    print("publicado: o quadro (%d %s) foi entregue ao %s." % (n_frentes, "frente" if n_frentes == 1 else "frentes", SLOT))
    fim(0, "OK")
if rc == 127:
    nao_publicou("o comando não foi encontrado (saiu 127)")
if rc < 0 or rc > 128:
    nao_publicou("o comando morreu por um sinal (saiu %d)" % rc)
nao_publicou("o comando saiu %d" % rc)
PY
