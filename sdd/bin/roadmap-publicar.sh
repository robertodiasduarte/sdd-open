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
#       Lê roadmap.publicar_cmd do sdd/config.yaml (vazio ou ausente: o git config --local sdd.quadro-publicar-cmd);
#       sem os dois, sem fila ou fila sem frentes ⇒ 11, sem rodar nada.
#       F42: com roadmap.publicar_token (ou git config --local sdd.quadro-token) = <nome>, lê o token guardado pelo
#       quadro-token.sh em ${XDG_CONFIG_HOME:-~/.config}/sdd/quadro/<nome> e o entrega só ao comando, na variável
#       SDD_QUADRO_TOKEN; arquivo ausente, vazio, atalho ou com permissão aberta (fora do Windows) ⇒ 20, sem rodar. Senão roda o comando por bash -c na raiz do repositório, com o JSON do quadro no stdin e teto de
#       60 s (SDD_ROADMAP_PUBLICAR_TETO muda o teto, em segundos). A saída do comando não é mostrada (um token que
#       apareça nela não vaza para o terminal nem para o relatório).
#       0 OK (o comando saiu 0) · 11 PULADO · 20 NAO PUBLICADO (o comando saiu ≠ 0, não existe, passou do teto, aspas
#       sem fechar no slot, token não guardado ou aberto, ou a fila não pôde ser lida: uma linha de aviso, com a causa
#       e o conserto) · 64 ERRO DE USO
#       F41 s3: roadmap.publicar_custo (ou git config --local sdd.quadro-publicar-custo) = sim acrescenta a cada
#       frente a chave custo (custo-feature.sh --quadro sobre o CUSTO_FRENTE_<ID>.md do commit da fila; null sem ele);
#       vazio ⇒ envia os bytes do roadmap.sh e imprime a linha "ℹ️  custo:"; nao ⇒ os mesmos bytes, sem a linha.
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
import json, os, re, signal, stat, subprocess, sys, tempfile

SLOT = "roadmap.publicar_cmd"
BASH = os.environ.get("SDD_ROADMAP_BASH") or "bash"
LER = os.path.join(os.environ.get("SDD_ROADMAP_BIN", "."), "roadmap.sh")
CUSTO = os.path.join(os.environ.get("SDD_ROADMAP_BIN", "."), "custo-feature.sh")
FRENTE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,39}\Z")


def fim(codigo, palavra, seta=None):
    print("RESULTADO: " + palavra)
    if seta:
        print("→ " + seta)
    sys.exit(codigo)


def uso(motivo, seta):
    print("🛑 roadmap-publicar: " + motivo)
    fim(64, "ERRO DE USO", seta)


ONDE = ["sdd/config.yaml (%s)" % SLOT]   # onde o comando foi achado: muda para o git config (F42, Decision 3)


def nao_publicou(motivo, seta=None):
    # G16: uma linha só, com o motivo; nunca o texto do comando nem a saída dele. F42: a seta diz o conserto da causa.
    print("⚠️  AVISO · %s não publicou: %s; a fila e o fluxo seguem." % (SLOT, motivo))
    fim(20, "NAO PUBLICADO", seta or "confira o comando em %s; nada mais foi afetado." % ONDE[0])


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


def ler_slot(slot=SLOT):
    """O mesmo leitor do slot.sh: seção de 1º nível, chave com 2 espaços, aspas duplas ou simples, comentário #.
    Devolve (estado, valor): VALOR, AUSENTE ou ASPAS."""
    secao, chave = slot.split(".", 1)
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


def do_git(chave):
    """F42, Decision 3: o slot do git config do repositório (o mesmo em todas as worktrees; nunca o global)."""
    g = subprocess.run(["git", "config", "--local", "--get", chave], cwd=RAIZ, stdout=subprocess.PIPE,
                       stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    return g.stdout.strip() if g.returncode == 0 else ""


def slot_ou_git(slot, chave):
    estado, valor = ler_slot(slot)
    if estado in ("ASPAS", "BLOCO") or valor:
        return estado, valor, "sdd/config.yaml (%s)" % slot
    valor = do_git(chave)
    return ("VALOR" if valor else "AUSENTE"), valor, "git config %s" % chave


# revisão N2 (rodada 5): o publicador nunca mostra o nome do slot, que pode ser o próprio token posto ali por engano
GUARDAR = ("rode num terminal seu: bash sdd/bin/quadro-token.sh guardar <apelido>, com o apelido que está em "
           "publicar_token (ou no git config sdd.quadro-token)")
MAXIMO = 4096   # revisão R1@codex (rodada 5): um token maior que isso é recusado, nunca cortado


def ler_token(nome):
    """F42, Decision 2: o token que o quadro-token.sh gravou; nunca impresso."""
    if not re.match(r"^[a-z0-9][a-z0-9-]{0,39}$", nome):
        # revisão R1@claude (rodada 4): o valor não é mostrado, porque pode ser o próprio token posto no lugar do nome
        nao_publicou("o nome do token em publicar_token (ou no git config sdd.quadro-token) não é válido: use a-z, 0-9 "
                     "e hífen; o valor não foi mostrado",
                     "ponha ali o apelido do token (não o token) e %s" % GUARDAR)
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.environ.get("HOME") or os.path.expanduser("~"),
                                                             ".config")
    pasta = os.path.join(base, "sdd", "quadro")
    caminho = os.path.join(pasta, nome)
    for d in (os.path.join(base, "sdd"), pasta):   # revisão N1: um atalho na pasta levaria a leitura a outro arquivo
        if os.path.islink(d):
            nao_publicou("a pasta do token (%s) é um atalho para outra pasta" % d, "apague o atalho e %s" % GUARDAR)
    for d in (os.path.join(base, "sdd"), pasta):   # revisão N3 e R1@codex (rodada 4): pasta aberta deixa trocar o caminho
        if os.name != "nt" and os.path.isdir(d) and os.stat(d).st_mode & 0o077:
            nao_publicou("a pasta do token (%s) pode ser lida ou alterada por outros usuários" % d, "rode: chmod 700 %s" % d)
    if os.path.islink(caminho):
        nao_publicou("o arquivo do token é um atalho para outro arquivo", "apague o atalho e %s" % GUARDAR)
    # revisão R2@codex (rodada 4): abre sem seguir atalho e sem esperar (um FIFO travaria), e confere o que abriu
    try:
        fd = os.open(caminho, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    except OSError:
        nao_publicou("o token do quadro não está guardado neste computador", GUARDAR)
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            nao_publicou("o caminho do token não é um arquivo comum", "apague-o e %s" % GUARDAR)
        if os.name != "nt" and st.st_mode & 0o077:
            nao_publicou("o arquivo do token pode ser lido por outros usuários",
                         "rode: chmod 600 %s, com o apelido que está em publicar_token" % os.path.join(pasta, "<apelido>"))
        with os.fdopen(fd, "rb") as f:
            fd = None
            bruto = f.read(MAXIMO + 1)
    except OSError:
        nao_publicou("o token do quadro não está guardado neste computador", GUARDAR)
    finally:
        if fd is not None:
            os.close(fd)
    if len(bruto) > MAXIMO:
        nao_publicou("o arquivo do token é grande demais para ser um token (mais de %d bytes)" % MAXIMO, GUARDAR)
    valor = bruto.decode("utf-8", "replace").rstrip("\r\n")
    if not valor:
        nao_publicou("o token do quadro não está guardado neste computador", GUARDAR)
    # revisão R3@codex (rodada 4): byte NUL ou caractere de fora quebraria o Popen; o valor nunca é mostrado
    if not re.fullmatch(r"[A-Za-z0-9._~+/=-]+", valor):
        nao_publicou("o token do quadro tem espaço, quebra de linha ou outro caractere que um token não tem", GUARDAR)
    return valor


estado, cmd, ONDE[0] = slot_ou_git(SLOT, "sdd.quadro-publicar-cmd")
if estado == "ASPAS":
    nao_publicou("o valor do slot (sdd/config.yaml, linha %s) abre aspas e não fecha, ou tem texto depois delas" % cmd)
if estado == "BLOCO":
    nao_publicou("o slot (sdd/config.yaml, linha %s) usa um bloco de várias linhas (> ou |); escreva o comando numa "
                 "linha só, entre aspas, ou aponte para um script" % cmd)
if not cmd:
    fim(11, "PULADO")
e_tok, nome_tok, _ = slot_ou_git("roadmap.publicar_token", "sdd.quadro-token")
if e_tok in ("ASPAS", "BLOCO"):
    nao_publicou("o valor do slot roadmap.publicar_token (sdd/config.yaml, linha %s) não pôde ser lido" % nome_tok,
                 "escreva o nome do token numa linha só, entre aspas.")

r = subprocess.run([BASH, LER, "quadro", "--json", "--raiz", RAIZ], cwd=RAIZ, stdout=subprocess.PIPE,
                   stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
if r.returncode in (10, 11):
    fim(11, "PULADO")   # sem fila, ou fila ainda sem frentes: nada a publicar (revisão D1, N2)
if r.returncode == 2:
    nao_publicou("a fila não pôde ser lida (roadmap.sh saiu 2): ela tem erro, ou o SDD Open desta pasta é mais velho "
                 "que ela", "rode bash sdd/bin/roadmap.sh lint; se ele acusar chave desconhecida, atualize o SDD Open "
                 "desta pasta (bin/sdd-open.sh upgrade).")
if r.returncode != 0:
    nao_publicou("a fila não pôde ser lida (roadmap.sh saiu %d; rode bash sdd/bin/roadmap.sh lint)" % r.returncode)
try:
    DOC = json.loads(r.stdout.decode("utf-8"))
    n_frentes = len(DOC["frentes"])
except (ValueError, KeyError, TypeError, UnicodeDecodeError):
    nao_publicou("o roadmap.sh não devolveu um JSON válido")


# F41 s3 (Decision 5): o custo das frentes só vai com roadmap.publicar_custo: sim; desligado, os bytes do roadmap.sh
def custo_da(frente, commit):
    """O objeto custo de uma frente, do CUSTO_FRENTE_<ID>.md do commit da fila (bytes, LM-064), pelo
    custo-feature.sh --quadro; sem arquivo, ou fora do molde: None (nunca zero)."""
    fid = frente.get("id") if isinstance(frente, dict) else None
    if not isinstance(fid, str) or not FRENTE_RE.match(fid):
        return None
    rel = "sdd/reports/CUSTO_FRENTE_%s.md" % fid
    if isinstance(commit, str) and re.match(r"^[0-9a-f]{7,64}\Z", commit):
        g = subprocess.run(["git", "show", "%s:%s" % (commit, rel)], cwd=RAIZ, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
        if g.returncode != 0:
            return None
        bruto = g.stdout
    else:
        try:
            with open(os.path.join(RAIZ, rel), "rb") as h:
                bruto = h.read()
        except OSError:
            return None
    fd, tmp = tempfile.mkstemp(suffix=".md")
    try:
        with os.fdopen(fd, "wb") as h:
            h.write(bruto)
        q = subprocess.run([BASH, CUSTO, "--quadro", tmp], cwd=RAIZ, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    except OSError:
        return None
    finally:
        try:
            os.unlink(tmp)
        except OSError:
            pass
    if q.returncode != 0:
        return None
    try:
        obj = json.loads(q.stdout.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return None
    return obj if isinstance(obj, dict) else None


custo_estado, custo_valor, _ = slot_ou_git("roadmap.publicar_custo", "sdd.quadro-publicar-custo")
custo_estado = custo_valor.strip().lower() if custo_estado == "VALOR" else ("" if custo_estado == "AUSENTE" else "?")
ENVIO = r.stdout
if custo_estado != "sim":
    if custo_estado == "":
        print("ℹ️  custo: o quadro foi sem o custo das frentes. Quem vê o quadro veria quanto o projeto gastou; para "
              "mandar, ponha publicar_custo: sim na seção roadmap do sdd/config.yaml (ou git config "
              "sdd.quadro-publicar-custo sim); para não ver este aviso, publicar_custo: nao.")
    elif custo_estado not in ("nao", "não"):
        # o valor não é mostrado: o slot é de uma palavra, e qualquer outra coisa pode ser texto posto ali por engano
        print("⚠️  AVISO · roadmap.publicar_custo: valor não reconhecido (use sim ou nao); o quadro foi sem custo.")
else:
    commit = (DOC.get("fila") or {}).get("commit") if isinstance(DOC.get("fila"), dict) else None
    for k, f in enumerate(DOC["frentes"]):
        if isinstance(f, dict):
            DOC["frentes"][k]["custo"] = custo_da(f, commit)
    ENVIO = (json.dumps(DOC, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

try:
    teto = int(os.environ.get("SDD_ROADMAP_PUBLICAR_TETO") or "60")
    if teto < 1:
        raise ValueError
except ValueError:
    uso("SDD_ROADMAP_PUBLICAR_TETO tem de ser um inteiro >= 1", "tire a variável ou passe um número de segundos.")

env = dict(os.environ)
if nome_tok:
    token = ler_token(nome_tok)
    env["SDD_QUADRO_TOKEN"] = token   # só no ambiente do comando; nunca impresso (F42, Decision 2)
    del token
try:
    proc = subprocess.Popen([BASH, "-c", cmd], cwd=RAIZ, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL, start_new_session=True, env=env)
except OSError:
    nao_publicou("o bash não pôde ser iniciado")
try:
    try:
        proc.communicate(ENVIO, timeout=teto)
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
if rc == 22:
    nao_publicou("o comando saiu 22 (com curl -f, a plataforma recusou o envio: token errado, vencido ou de outro "
                 "projeto)", "guarde o token de novo (bash sdd/bin/quadro-token.sh guardar <nome>, num terminal seu) "
                 "ou confira o comando em %s." % ONDE[0])
nao_publicou("o comando saiu %d" % rc)
PY
