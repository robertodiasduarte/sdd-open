#!/usr/bin/env bash
# sdd-fluxo.sh — decisores mecânicos do fluxo encadeado do SDD Open. Contrato de uso em
# sdd/templates/fragments/FLUXO_ENCADEADO.md.
#
# Por que existe: "este DESIGN precisa de revisão?", "o loop de review convergiu?" e "a fase seguinte
# pode começar sem perguntar?" eram decididos por leitura de prosa. Aqui viram exit code.
#
# USO-INICIO
#   sdd-fluxo.sh review-design <DESIGN.md>
#       0 EXIGIDO (≥ 3 arquivos novos no File Manifest, ou superfície de segurança: termo fixo,
#         glob de review.security_globs ou de layers.sql) · 1 DISPENSAVEL · 64 manifest ilegível
#         (quem chama RODA a revisão — default seguro — e registra o motivo)
#   sdd-fluxo.sh loop --review <dir> --ledger <arquivo> --rodada N[a]|D<n> [--teto 3]   (D<n>: revisão do DESIGN)
#                     [--avaliacao <AVALIACAO.md> --ciclo-avaliador K] [--recibo "nome AAAA-MM-DD"]
#                     [--log <arquivo>] [--design <DESIGN.md>]
#       --design (só com --rodada D<n>, --ledger e a pasta EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>): em PRONTO, acrescenta
#         ao ledger `concluída: rodada=D<n> design_sha256=<hash> EXTERNAL_REVIEW_<…>` (o ledger ausente é criado)
#       0 PRONTO · 10 CONTINUAR · 20 BLOQUEADO (D4 teto, D4 ciclos, D5 impasse de evidência)
#       30 AGUARDANDO_RECIBO · 64 entrada ausente ou ilegível — nunca PRONTO por omissão
#   sdd-fluxo.sh despachar <papel> <FEATURE> <brief.md>
#       40 AGUARDANDO_HUMANO: brief em sdd/reports/briefs/BRIEF_<papel>_<FEATURE>.md e a parada ⏸️ · 64
#       (com papeis.<papel> preenchido, a parada diz o modelo da sessão nova; slot inválido sai 64 antes de gravar)
#   sdd-fluxo.sh modelo <papel>
#       0 e o valor de papeis.<papel> do sdd/config.yaml (linha vazia = o modelo da sessão) · 64 papel fora da lista
#       (curador, avaliador, revisao_design, cartografo, executor; revisor-design e executor-drive também) ou valor
#       inválido (começa por letra ou número; depois letras, números e . _ : / -; até 80 caracteres)
#   sdd-fluxo.sh seguir <fase> <DEFINE.md> <próxima> [--parar] [--drive]
#       0 SEGUIR (linha de transição) · 1 PARAR (o motivo) · 64 uso ou flow.autonomous inválido
#       --drive: a chamada é de uma execução do sdd-drive: não lê flow.autonomous; `release` continua parando (D1)
#   sdd-fluxo.sh revisao-design <DEFINE.md> [--ledger <release.yaml>]
#       sem --ledger: 0 e a linha `revisao_design: …` para o ledger da release (sem DESIGN · dispensável — <motivo> ·
#         concluída rodada=D<n> design_sha256=<hash> · advisor-ledger) · 2 revisão exigida e não registrada
#       com --ledger: 0 a linha do ledger vale (igual à de agora, ou `dispensada — <motivo>`) · 2 não vale · 64 uso
#   sdd-fluxo.sh estado
#       0 encadeamento ligado · 1 desligado · 64 flow.autonomous inválido
#   sdd-fluxo.sh --self-test
#       um cenário por exit sobre sdd/fixtures/fluxo/ e o do `| tee`; 0 quando todos batem
# USO-FIM
#
# Ledger do loop: 1 linha por achado, lida por CÉLULA — `| R1 | HIGH | APLICADA | rodada=2 | arquivo:linha |`.
# Toda saída que não é sucesso termina em `RESULTADO: <PALAVRA>` + `→ <o que fazer>`.
# ⚠️ bash 3.2 (o /bin/bash do macOS: nada além do que ele tem) · o núcleo de dados é Python 3.9 stdlib.

set -u
# F16: o Python que roda vira python3 (no Windows, python ou py -3). Só builtins (o PATH pode não ter dirname); sem
# a biblioteca (projeto sincronizado antes dela, ou script copiado sozinho), vale a guarda de antes.
_sdd_0="${0//\\//}"   # caminho do Windows (C:\…\x.sh) vira C:/…/x.sh
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_bin=.; else _sdd_bin="${_sdd_0%/*}"; fi
if [ -f "${_sdd_bin}/lib/python.sh" ]; then . "${_sdd_bin}/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }; sdd_python_exigir() { :; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi   # F16W2: sem a biblioteca, ao menos o UTF-8

BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"   # F16W2: sem dirname; no Windows, C:/… (o Python nativo lê)
export SDD_FLUXO_BIN="$BIN"
# F16W: o Python chama o mesmo bash que roda este script. No Windows, "bash" pelo nome cai no System32 (o bash.exe do
# WSL) antes do PATH, porque o CreateProcess procura lá primeiro.
export SDD_FLUXO_BASH="${BASH:-bash}"

uso() {
  [ -n "${1:-}" ] && echo "🛑 sdd-fluxo: ${1}" >&2
  sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//' >&2
  printf 'RESULTADO: ERRO DE USO\n→ rode com um dos verbos acima.\n' >&2
  exit 64
}

precisa_python() { # [$@ do loop]: com --log, o log também diz o 64 (nunca fica um log antigo no lugar)
  sdd_python_pronto && return 0
  msg='🛑 sdd-fluxo: python3 não encontrado no PATH.'
  seta='→ instale o Python 3 (3.9 ou mais novo) e rode de novo.'
  echo "$msg" >&2
  printf 'RESULTADO: ERRO DE USO\n%s\n' "$seta" >&2
  log=""; tudo="$*"
  while [ $# -gt 0 ]; do [ "$1" = "--log" ] && [ $# -ge 2 ] && log="$2"; shift; done
  if [ -n "$log" ]; then
    mkdir -p "$(dirname "$log")" 2>/dev/null
    printf '$ sdd-fluxo.sh loop %s\n%s\nRESULTADO: ERRO DE USO\n%s\n[exit=64]\n' "$tudo" "$msg" "$seta" > "$log" 2>/dev/null
  fi
  exit 64
}

raiz() { git rev-parse --show-toplevel 2>/dev/null || pwd; }

# Lista explícita, sem faixa: no bash 3.2 com locale UTF-8, [A-Za-z] segue a ordenação do locale e aceita
# letra acentuada (avaliação, INTEGRAÇÃO).
LETRAS='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-'
nome_ok() { case "$1" in ''|*[!"$LETRAS"]*) return 1 ;; esac; return 0; }

# ── despachar (bash puro) ────────────────────────────────────────────────────────────────────────
cmd_despachar() {
  [ $# -eq 3 ] || uso "despachar exige <papel> <FEATURE> <brief>"
  papel="$1"; feat="$2"; brief="$3"
  nome_ok "$papel" || uso "papel inválido: '$papel' (letras, números, - e _)"
  nome_ok "$feat" || uso "FEATURE inválida: '$feat' (letras, números, - e _)"
  if [ ! -r "$brief" ] || [ ! -s "$brief" ] || [ -d "$brief" ]; then
    echo "🛑 sdd-fluxo: brief ausente, vazio ou ilegível: $brief" >&2
    printf 'RESULTADO: ERRO DE USO\n→ grave o brief num arquivo e rode de novo; nada foi gravado em sdd/reports/briefs/.\n' >&2
    exit 64
  fi
  # F23B2: o modelo do papel (papeis.<papel>), validado antes de gravar qualquer coisa
  mod=""
  case "$papel" in
    avaliador|curador|cartografo|revisor-design|executor-drive)
      mod="$(nucleo modelo "$papel")" || exit 64 ;;
  esac
  R="$(raiz)"
  rel="sdd/reports/briefs/BRIEF_${papel}_${feat}.md"
  mkdir -p "$R/sdd/reports/briefs" || exit 64
  if [ ! "$brief" -ef "$R/$rel" ]; then
    cp "$brief" "$R/$rel" || exit 64
  fi
  cmp -s "$brief" "$R/$rel" || { echo "🛑 sdd-fluxo: a cópia do brief não confere: $rel" >&2; exit 64; }
  # texto por papel: o que o agente fresco lê, o bloco que volta e o que ainda não aconteceu
  le='o DEFINE'; antes=''; nao_feito='nada foi publicado e o relatório não foi gravado.'
  case "$papel" in
    avaliador)          retorno='o bloco inteiro da resposta, de `<<<AVALIACAO` até `>>>` (com a linha `VEREDITO: …`)' ;;
    cartografo)         le='o código do domínio'
                        retorno='o bloco que começa com `<<<CONTEXTO` até `>>>`'
                        nao_feito='nada foi gravado em sdd/contexto/.' ;;
    revisor-governanca) retorno='o bloco que começa com `<<<GOVERNANCA` até `>>>`'
                        nao_feito='o relatório de governança não foi gravado; o DEFINE está marcado como pendente (o build não passa até a revisão voltar).' ;;
    executor-drive)     le='a próxima tarefa de sdd/reports/progress/PROGRESS_'"$feat"'.md'
                        retorno='o bloco que começa com `<<<RODADA` até `>>>`'
                        nao_feito='a tarefa ainda não foi feita e nada foi publicado.' ;;
    curador)            le='a colheita do playbook'
                        antes='A publicação já terminou e não depende deste passo; '
                        retorno='o bloco que começa com `<<<CURADORIA` até `>>>`'
                        nao_feito='a curadoria do playbook ainda não foi aplicada; nada foi despublicado.' ;;
    *)                  retorno='o bloco final da resposta (o que começa com <<<)' ;;
  esac
  printf '⏸️ sdd-open: esta etapa precisa de uma sessão nova do agente (papel: %s).\n\n' "$papel"
  printf '**Por que parei:** %sa conferência precisa de alguém que não viu esta conversa, e este agente não abre essa sessão sozinho.\n' "$antes"
  printf '**Onde:** numa janela nova do seu agente, na pasta %s.\n' "$R"
  printf '**Passos:**\n'
  printf '1. Abra uma sessão nova do agente nesta pasta → você vê o agente pronto, sem histórico.\n'
  printf '2. Cole o conteúdo de %s → o agente começa a ler %s.\n' "$rel" "$le"
  printf '3. Quando ele terminar, copie %s e cole aqui → é o que eu preciso para continuar.\n' "$retorno"
  [ -n "$mod" ] && printf '**Modelo:** abra a sessão nova com o modelo %s (papeis do sdd/config.yaml).\n' "$mod"
  printf '**O que não foi feito:** %s\n' "$nao_feito"
  printf '**Brief:** %s\n' "$rel"
  printf '**Sessão nova:** abra o agente nesta pasta e cole o conteúdo do brief.\n\n'
  printf 'Quando terminar, me peça de novo, eu continuo daqui.\n'
  printf 'RESULTADO: AGUARDANDO_HUMANO\n→ quando a pessoa colar o retorno, continue do passo que parou.\n'
  exit 40
}

# ── núcleo de dados (Python 3.9 stdlib): review-design, loop, seguir, estado ─────────────────────
nucleo() {
  python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # F16W2: saída em UTF-8 e "\n" também no Windows (cp1252 e "\r\n" no pipe do Git Bash)
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import fnmatch, os, re, shlex, subprocess, sys

BIN = os.environ["SDD_FLUXO_BIN"]
BASH = os.environ.get("SDD_FLUXO_BASH") or "bash"
verbo, args = sys.argv[1], sys.argv[2:]


def ler(caminho):
    try:
        with open(caminho, encoding="utf-8") as h:
            return h.read()
    except (OSError, UnicodeDecodeError):
        return None


def raiz_de(pasta):
    try:
        r = subprocess.run(["git", "-C", pasta, "rev-parse", "--show-toplevel"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    except OSError:
        pass
    return os.getcwd()


def slot(caminho, bloco, chave):
    """Valor de bloco.chave num YAML de 1 nível; None se o arquivo ou a chave não existem."""
    texto = ler(caminho)
    if texto is None:
        return None
    dentro = False
    for ln in texto.splitlines():
        if ln and not ln[0].isspace() and not ln.startswith("#"):
            dentro = ln.split("#", 1)[0].strip() == bloco + ":"
            continue
        m = re.match(r"^\s+" + re.escape(chave) + r":\s*(.*)$", ln) if dentro else None
        if m:
            return m.group(1).split(" #", 1)[0].strip().strip('"').strip("'")
    return None


def erro_uso(msg, seta="rode `sdd-fluxo.sh` sem argumentos para ver o uso."):
    print("🛑 sdd-fluxo: " + msg, file=sys.stderr)
    print("RESULTADO: ERRO DE USO\n→ " + seta, file=sys.stderr)
    sys.exit(64)


# ── estado ───────────────────────────────────────────────────────────────────────────────────────
def estado(raiz):
    """(rc, linha): 0 ligado · 1 desligado · 64 valor inválido."""
    v = slot(os.path.join(raiz, "sdd/config.yaml"), "flow", "autonomous")
    if v == "true":
        return 0, "encadeamento: ligado"
    if v in (None, "", "false"):
        return 1, "encadeamento: desligado"
    return 64, ('⚠️ sdd-open: flow.autonomous = "%s" em sdd/config.yaml não é true nem false — '
                "encadeamento desligado.\n→ troque por true (liga) ou false (desliga)" % v)


def cmd_estado():
    if args:
        erro_uso("estado não recebe argumentos")
    rc, linha = estado(raiz_de(os.getcwd()))
    print(linha)
    if rc == 64:
        print("RESULTADO: SLOT INVÁLIDO")
    sys.exit(rc)


# ── review-design ────────────────────────────────────────────────────────────────────────────────
# >>> termos-seguranca (a MESMA função está no adversarial-review.sh e no sdd-fluxo.sh; um teste compara os 2 trechos)
TERMOS_SEGURANCA = frozenset((
    "auth", "authn", "authz", "oauth", "authentication", "authorization", "authorize", "login", "token", "tokens",
    "senha", "senhas", "password", "passwords", "jwt", "grant",
    "autenticacao", "autenticação", "autorizacao", "autorização", "seguranca", "segurança", "security", "secret",
    "secrets", "segredo", "segredos", "credencial", "credenciais", "credential", "credentials", "permissao", "permissão",
    "permissoes", "permissões", "permission", "permissions", "cripto", "crypto", "authenticate", "authenticated"))
FRASES_SEGURANCA = ("rota pública", "rota publica")


def termo_de_seguranca(texto):
    """O 1º termo de segurança do texto, por palavra inteira e sem caixa, ou None ('author' não é 'auth'). O texto
    vai a NFC antes (um caminho acentuado em NFD casa o termo acentuado), e camelCase, PascalCase e letra colada em
    número viram palavras separadas (AuthProvider, resetPassword, auth0), como o nome de arquivo de React e Next."""
    import unicodedata
    texto = re.sub(r"(?<=[a-zà-ÿ0-9])(?=[A-ZÀ-Þ])|(?<=[A-Za-zÀ-ÿ])(?=[0-9])", " ", unicodedata.normalize("NFC", texto))
    baixo = texto.lower()
    for f in FRASES_SEGURANCA:
        if f in baixo:
            return f
    for p in re.split(r"[^0-9a-zà-ÿ]+", baixo):
        if p in TERMOS_SEGURANCA:
            return p
    return None
# <<< termos-seguranca


def review_design(design):
    """(rc, linhas): 0 EXIGIDO · 1 DISPENSAVEL · 64 manifest ilegível."""
    texto = ler(design)

    def ilegivel(msg):
        return 64, ["🛑 sdd-fluxo: " + msg, "RESULTADO: MANIFEST ILEGÍVEL",
                    "→ rode a revisão do DESIGN mesmo assim (default seguro) e registre o motivo no Advisor Ledger."]

    if texto is None:
        return ilegivel("DESIGN ausente ou ilegível: " + design)
    # um File Manifest de exemplo dentro de bloco cercado ou de comentário não é o manifest do DESIGN (F88 s2: a sem_cerca)
    texto = sem_cerca(texto)
    m = re.search(r"^##[ \t]+(?:\d+(?:\.\d+)*\.?[ \t]+)?File Manifest\b[^\n]*\n(.*?)(?=^## |\Z)",
                  texto, re.M | re.S | re.I)
    if not m:
        return ilegivel("DESIGN sem ## File Manifest: " + design)
    linhas = [ln for ln in m.group(1).split("\n") if re.match(r"^\|\s*\d+\s*\|", ln)]
    if not linhas:
        return ilegivel("## File Manifest sem linhas numeradas (| 1 | arquivo | Ação | …): " + design)

    def acao(ln):
        cel = ln.split("|")
        a = re.sub(r"[*`_]", "", cel[3] if len(cel) > 3 else "").lower()
        return re.match(r"^\s*(?:create|criar|novo|nova|new)\b", a) is not None

    novos = sum(1 for ln in linhas if acao(ln))
    raiz = raiz_de(os.path.dirname(os.path.abspath(design)))
    cfg = os.path.join(raiz, "sdd/config.yaml")
    globs = [g.strip() for g in (slot(cfg, "review", "security_globs") or "").split(",") if g.strip()]
    sql = (slot(cfg, "layers", "sql") or "").strip()
    if sql:
        globs.append(sql)

    seg, porque = 0, []
    for ln in linhas:
        cel = ln.split("|")
        caminhos = re.findall(r"`([^`]+)`", cel[2] if len(cel) > 2 else "")
        t = termo_de_seguranca(ln)
        g = next((g for g in globs for c in caminhos if fnmatch.fnmatch(c, g)), None)
        if t or g:
            seg += 1
            p = "termo " + t if t else "glob " + g
            if p not in porque:
                porque.append(p)
    sinais = []
    if novos >= 3:
        sinais.append("%d arquivo(s) novo(s) (limiar 3)" % novos)
    if seg:
        sinais.append("%d linha(s) do manifest em superfície de segurança (%s)" % (seg, ", ".join(porque[:5])))
    if sinais:
        return 0, ["EXIGIDO: " + " · ".join(sinais)]
    return 1, ["DISPENSAVEL: %d arquivo(s) novo(s), sem superfície de segurança no manifest" % novos]


def cmd_review_design():
    if len(args) != 1:
        erro_uso("review-design exige <DESIGN.md>")
    rc, linhas = review_design(args[0])
    print("\n".join(linhas))
    sys.exit(rc)


# ── conclusão da revisão do DESIGN (F88) ─────────────────────────────────────────────────────────
import hashlib

PASTA_REVIEW = r"EXTERNAL_REVIEW_\d{8}-\d{6}(?:-\d+)?"
CONCLUIDA_RE = re.compile(r"^\s*concluída:\s*rodada=(D\d+)\s+design_sha256=([0-9a-f]{64})\s+(" + PASTA_REVIEW
                          + r")\s*$")


def sha_design(caminho):
    """SHA-256 dos bytes do DESIGN com \\r\\n trocado por \\n (o checkout do Windows dá o mesmo hash); None se ilegível."""
    try:
        with open(caminho, "rb") as h:
            return hashlib.sha256(h.read().replace(b"\r\n", b"\n")).hexdigest()
    except OSError:
        return None


def chave_design(caminho, raiz):
    """A chave do DESIGN no META da revisão (design_sha256): o caminho relativo à raiz, com "/". A MESMA fórmula está no
    adversarial-review.sh, que grava o campo; um teste compara as duas (F88 s2)."""
    return os.path.relpath(os.path.realpath(caminho), os.path.realpath(raiz)).replace(os.sep, "/")


ABRE_CERCA = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def sem_cerca(texto):
    """O texto com cada linha de bloco cercado ou de comentário `<!-- -->` trocada por linha vazia (o número de linhas
    não muda). Como no Markdown, a cerca fecha só com o mesmo caractere, no mínimo do mesmo comprimento e sem texto
    depois, e ```x``` numa linha só (código em linha) não abre; sem fechamento, vai até o fim. É a mesma leitura do
    `linhas_uteis` do ledger-revisao-lint.sh (INV-002): ali uma marca de texto dentro de cerca ou comentário não vale.
    Revisão do código da F88, R2: a regex antiga fechava uma cerca de 4 crases num exemplo interno de 3. Raio de
    impacto da release: o comentário e o código em linha ficavam de fora, e a conclusão dentro de um comentário valia."""
    saida, cerca, comentario = [], None, False
    for ln in (texto or "").split("\n"):
        if comentario:
            saida.append("")
            comentario = "-->" not in ln
            continue
        if cerca is not None:
            saida.append("")
            if re.match(r"^ {0,3}%s%s*[ \t]*$" % (re.escape(cerca), re.escape(cerca[0])), ln):
                cerca = None
            continue
        m = ABRE_CERCA.match(ln)
        if m and not (m.group(1)[0] == "`" and "`" in ln[m.end():]):
            cerca = m.group(1)
            saida.append("")
        elif ln.lstrip().startswith("<!--"):
            comentario = "-->" not in ln
            saida.append("")
        else:
            saida.append(ln)
    return "\n".join(saida)


def highs_abertos(texto, rodada):
    """Ids dos achados HIGH da rodada cujo veredito não é REBATIDA_EVIDENCIA nem REBATIDA_ESCOPO."""
    saida = []
    for ln in sem_cerca(texto).split("\n"):
        if not re.match(r"^\s*\|", ln):
            continue
        c = [x.strip() for x in re.split(r"(?<!\\)\|", ln)][1:]
        if len(c) < 4 or c[3] != "rodada=" + rodada or c[1] != "HIGH":
            continue
        if c[2] not in ("REBATIDA_EVIDENCIA", "REBATIDA_ESCOPO"):
            saida.append(c[0])
    return saida


def caminho_ledger_revisao(raiz, feat):
    return os.path.join(raiz, "sdd/reviews/LEDGER_REVISAO_%s.md" % feat)


def revisao_do_design(raiz, feat, design):
    """A última conclusão do ledger da revisão (fora de bloco cercado e de comentário), ou None:
    {"rodada", "sha", "pasta", "atual", "abertos", "ledger"}."""
    caminho = caminho_ledger_revisao(raiz, feat)
    texto = ler(caminho)
    if texto is None:
        return None
    ultima = None
    for ln in sem_cerca(texto).split("\n"):
        m = CONCLUIDA_RE.match(ln)
        if m:
            ultima = m
    if ultima is None:
        return None
    return {"rodada": ultima.group(1), "sha": ultima.group(2), "pasta": ultima.group(3), "atual": sha_design(design),
            "abertos": highs_abertos(texto, ultima.group(1)), "ledger": caminho}


def advisor_ledger_aceito(design):
    """(True, "") quando o `## Advisor Ledger` do DESIGN é o que o seguir aceita; senão (False, motivo)."""
    linhas = ledger(ler(design))
    if not linhas:
        return False, "revisão do DESIGN exigida e não registrada no Advisor Ledger"
    if any(sev is None for _, sev, _ in linhas):
        return False, "Advisor Ledger sem coluna de severidade (Severidade ou Severity): não dá para conferir HIGH aberto"
    abertos = [n for n, sev, ver in linhas if re.search(r"\bHIGH\b", re.sub(r"[*`_]", "", sev or "").upper())
               and not re.match(r"^\W*(APLICADA|REBATIDA_|APPLIED|REBUTTED)", ver, re.I)]
    if abertos:
        return False, "HIGH aberto no Advisor Ledger: " + ", ".join(abertos)
    return True, ""


def proxima_rodada(rodada):
    return "D%d" % (int(rodada[1:]) + 1)


# ── loop ─────────────────────────────────────────────────────────────────────────────────────────
import json


class _Tee:
    def __init__(self, real, buf):
        self.real, self.buf = real, buf

    def write(self, s):
        self.buf.append(s)
        return self.real.write(s)

    def flush(self):
        self.real.flush()


def cmd_loop():
    """Com --log, grava `$ comando`, toda a saída e `[exit=N]` em TODA saída, inclusive 64: um log antigo
    nunca fica no lugar com um exit que esta chamada não deu."""
    log = None
    if "--log" in args:
        k = args.index("--log")
        log = args[k + 1] if k + 1 < len(args) and not args[k + 1].startswith("--") else None
    if not log:
        _loop()
        return
    resto, j = [], 0
    while j < len(args):
        if args[j] == "--log":
            j += 2
            continue
        resto.append(args[j])
        j += 1
    buf, so, se = [], sys.stdout, sys.stderr
    sys.stdout, sys.stderr = _Tee(so, buf), _Tee(se, buf)
    rc = 0
    try:
        _loop()
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else (0 if e.code is None else 64)
    except Exception as e:  # erro interno também é 64, com o log regravado
        print("🛑 sdd-fluxo: erro interno no loop: %s: %s" % (type(e).__name__, e), file=sys.stderr)
        print("RESULTADO: ENTRADA ILEGÍVEL\n→ confira os argumentos e as entradas; nada foi decidido.", file=sys.stderr)
        rc = 64
    finally:
        sys.stdout, sys.stderr = so, se
    try:
        pasta = os.path.dirname(log)
        if pasta:
            os.makedirs(pasta, exist_ok=True)
        with open(log, "w", encoding="utf-8") as h:
            h.write("$ sdd-fluxo.sh loop " + " ".join(shlex.quote(x) for x in resto) + "\n")
            h.write("".join(buf))
            h.write("[exit=%d]\n" % rc)
    except OSError as e:
        print("🛑 sdd-fluxo: não consegui gravar o --log: %s" % e, file=sys.stderr)
        print("RESULTADO: ERRO DE USO\n→ passe em --log um arquivo que dá para gravar; sem o log, a decisão não vale.",
              file=sys.stderr)
        rc = 64
    sys.exit(rc)


def recibo_valido(recibo):
    """`nome AAAA-MM-DD`: um nome e uma data que existe no calendário."""
    import datetime
    m = re.match(r"^(.*\S)\s+(\d{4}-\d{2}-\d{2})$", recibo.strip())
    if not m or not re.search(r"[^\d\s-]", m.group(1)):
        return False
    try:
        datetime.date(*(int(x) for x in m.group(2).split("-")))
    except ValueError:
        return False
    return True


def _loop():
    op = {"--review": "", "--ledger": "", "--rodada": "", "--teto": "3", "--avaliacao": "",
          "--ciclo-avaliador": "0", "--recibo": "", "--log": "", "--design": ""}
    i = 0
    while i < len(args):
        a = args[i]
        if a not in op:
            erro_uso("argumento inesperado: " + a)
        if i + 1 >= len(args):
            erro_uso(a + " exige um valor")
        op[a] = args[i + 1]
        i += 2
    review, ledger, rodada = op["--review"], op["--ledger"], op["--rodada"]
    teto, aval, ciclo, recibo = op["--teto"], op["--avaliacao"], op["--ciclo-avaliador"], op["--recibo"]
    if not review or not rodada:
        erro_uso("loop exige --review <dir> e --rodada N")
    if not re.match(r"^(?:[0-9]+[a-z]?|D[0-9]+)\Z", rodada) or not re.match(r"^[0-9]+\Z", teto) \
            or not re.match(r"^[0-9]+\Z", ciclo):
        erro_uso("--rodada é inteiro com sufixo de lote opcional (5 ou 5a), ou D<n> na revisão do DESIGN (D1); "
                 "--teto/--ciclo-avaliador são inteiros")
    teto, ciclo = int(teto), int(ciclo)
    design_arg = op["--design"]
    if design_arg:
        if not rodada.startswith("D") or not ledger:
            erro_uso("--design só vale na revisão do DESIGN, com --rodada D<n> e --ledger <arquivo>",
                     "rode: sdd-fluxo.sh loop --review <pasta> --ledger <LEDGER_REVISAO_F.md> --rodada D1 "
                     "--design <DESIGN_F.md>")
        if not re.match(r"^" + PASTA_REVIEW + r"\Z", os.path.basename(os.path.normpath(review))):
            erro_uso("--design exige a pasta da revisão no molde EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>: " + review,
                     "passe a pasta que o adversarial-review.sh imprimiu.")

    def sai64(msg):
        print("🛑 sdd-fluxo: " + msg, file=sys.stderr)
        print("RESULTADO: ENTRADA ILEGÍVEL\n→ sem essa entrada não há como declarar PRONTO; refaça a revisão "
              "ou conserte o arquivo.", file=sys.stderr)
        sys.exit(64)

    meta_txt = ler(os.path.join(review, "META.txt"))
    if meta_txt is None:
        sai64(os.path.join(review, "META.txt") + " ausente — sem review não há como declarar PRONTO")
    led_txt = ""
    if ledger:
        led_txt = ler(ledger)
        if led_txt is None and design_arg and not os.path.exists(ledger):
            led_txt = ""   # com --design, o ledger ausente é o ledger vazio (a conclusão o cria)
        if led_txt is None:
            sai64("ledger ilegível: " + ledger)
    sha_concl = None
    if design_arg:
        sha_concl = sha_design(design_arg) if ler(design_arg) is not None else None
        if sha_concl is None:
            sai64("DESIGN ilegível: " + design_arg)
    aval_txt = None
    if aval:
        aval_txt = ler(aval)
        if aval_txt is None:
            sai64("avaliação ilegível: " + aval)

    def jsonl(caminho, tipo):
        t = ler(caminho)
        if t is None:
            sai64(caminho + " ausente — sem vereditos legíveis não há como declarar PRONTO")
        saida = []
        for n, ln in enumerate(t.split("\n"), 1):
            if not ln.strip():
                continue
            try:
                j = json.loads(ln)
            except ValueError:
                j = None
            ok = isinstance(j, dict) and isinstance(j.get("achado"), str) and j["achado"] != ""
            if ok and tipo == "revisor":
                ok = j.get("severidade") in ("HIGH", "MED", "LOW")
            if ok and tipo == "auditor":
                ok = j.get("veredito") in ("AGREE", "DISAGREE_EVIDENCE", "DISAGREE_CONCERN", "NOVO")
                if ok and j.get("veredito") == "NOVO":
                    ok = j.get("severidade") in ("HIGH", "MED", "LOW")
            if not ok:
                sai64("%s:%d linha inválida para %s — %s" % (caminho, n, tipo, ln))
            saida.append(j)
        return saida

    meta = {}
    for ln in meta_txt.split("\n"):
        m = re.match(r"^(\S+)\s*:\s*(.*?)\s*$", ln)
        if m:
            meta[m.group(1)] = m.group(2)
    motivos, continuar_review, continuar_aval, aguarda_recibo = [], False, False, False

    # 1. review inválida (papel falhou) — refazer, conta como rodada
    rev_ec, aud_ec = meta.get("reviewer_exit", ""), meta.get("auditor_exit", "")
    if rev_ec != "0" or aud_ec != "0":
        motivos.append("review inválida (reviewer_exit=%s auditor_exit=%s) — refazer" % (rev_ec, aud_ec))
        continuar_review = True

    # 1b. 2º revisor acionado e sem resultado (F10): cadeia incompleta. Credencial, CLI ausente ou nenhuma
    #     engine disponível ⇒ refazer não adianta: BLOQUEADO (D3), salvo a linha própria
    #     `revisor2: dispensado rodada=N — <motivo>` no ledger. Outra falha ⇒ refazer. META sem as chaves
    #     da F10 (revisor2_engine ausente) ⇒ nada muda em relação à F9.
    r2_eng = meta.get("revisor2_engine", "-")
    r2_ok = False
    r2_estrutural = False
    if r2_eng not in ("-", ""):
        if "revisor2_exit" not in meta:
            sai64("META com revisor2_engine=%s e sem revisor2_exit — a cadeia não registrou o 2º revisor" % r2_eng)
        r2_ec = meta["revisor2_exit"]
        # a dispensa vale só como linha própria, da rodada, com motivo de 3+ caracteres (como --conferir e --ledger)
        r2_disp = any(re.match(r"^\s*revisor2:\s*dispensado\s+rodada=" + re.escape(rodada)
                               + r"\s*(?:—|–|-{1,2})\s*\S.{2,}$", ln.rstrip())
                      for ln in led_txt.split("\n"))
        if r2_ec == "0":
            r2_ok = True
        elif r2_disp:
            motivos.append("2º revisor dispensado no ledger (rodada %s)" % rodada)
        elif r2_ec in ("65", "66") or r2_eng == "indisponível":
            r2_estrutural = True
            motivos.append("D3: 2º revisor acionado e indisponível (%s, exit %s) — restaurar a engine ou dispensar "
                           "o 2º revisor nesta rodada no ledger" % (r2_eng, r2_ec))
        else:
            continuar_review = True
            motivos.append("2º revisor acionado e falhou (%s, exit %s) — refazer a review" % (r2_eng, r2_ec))

    # 1c. review rasa não conta como review (F10)
    conv = meta.get("convergencia_1o_passe", "")
    if conv.startswith("n/a (revisor1 raso") or conv.startswith("n/a (2º revisor raso") or \
            (meta.get("revisor1_raso") == "sim" and r2_eng in ("-", "")):
        continuar_review = True
        motivos.append("review rasa (%s) — não conta como review, refazer" % (conv or "revisor1_raso: sim"))

    # 2. graves: HIGH do(s) revisor(es) (última linha por id) + NOVO HIGH do auditor (depois do dedup)
    grave, aud, todos = {}, {}, {}
    if not continuar_review:
        ult, ordem, origem = {}, [], {}
        arquivos = ["reviewer.verdicts.jsonl"] + (["reviewer2.verdicts.jsonl"] if r2_ok else [])
        for arq in arquivos:
            vistos = set()
            for v in jsonl(os.path.join(review, arq), "revisor"):
                if v["achado"] in origem and origem[v["achado"]] != arq:
                    sai64("id %s aparece em %s e em %s — sem o rótulo @engine o ledger é ambíguo"
                          % (v["achado"], origem[v["achado"]], arq))
                origem[v["achado"]] = arq
                if v["achado"] not in ult:
                    ordem.append(v["achado"])
                ult[v["achado"]] = v
        for id_ in ordem:
            todos[id_] = ult[id_]["severidade"]
            if ult[id_]["severidade"] == "HIGH":
                grave[id_] = True
        aud_sev = {}
        for v in jsonl(os.path.join(review, "auditor.verdicts.jsonl"), "auditor"):
            aud[v["achado"]] = v.get("veredito", "")
            aud_sev[v["achado"]] = v.get("severidade", "")
        for id_ in aud:
            if aud[id_] == "NOVO":
                todos.setdefault(id_, aud_sev[id_])
                if aud_sev[id_] == "HIGH":
                    grave[id_] = True

    def base_unica(id_):
        b = id_.split("@", 1)[0]
        if b == id_:
            return None
        return b if sum(1 for x in todos if x.split("@", 1)[0] == b) == 1 else None

    def veredito_aud(id_):
        if id_ in aud:
            return aud[id_]
        b = base_unica(id_)
        return aud.get(b) if b is not None else None

    # 3. ledger da RODADA, por célula: | achado | SEV | VEREDITO | rodada=N | evidência |
    led = {}
    for ln in led_txt.split("\n"):
        if not re.match(r"^\s*\|", ln):
            continue
        c = [x.strip() for x in re.split(r"(?<!\\)\|", ln)][1:]
        if len(c) < 4 or c[3] != "rodada=" + rodada:
            continue
        if c[2] not in ("APLICADA", "REBATIDA_EVIDENCIA", "REBATIDA_ESCOPO") or c[1] != "HIGH":
            continue
        for id_ in grave:
            b = base_unica(id_)
            if c[0] == id_ or (b is not None and c[0] == b):
                led[id_] = c[2]

    # refutação do auditor sem veredito no ledger da rodada: desempate REFUTADO (igualdade exata) fecha;
    # PROCEDE mantém o grave aberto; sem desempate decisivo = impasse de evidência (D5)
    impasse, refutados = [], []
    alvo, decisao = meta.get("desempate_alvo", "-"), meta.get("desempate_decisao", "-")
    for id_ in sorted(grave):
        if veredito_aud(id_) == "DISAGREE_EVIDENCE" and id_ not in led:
            if id_ == alvo and decisao == "DECISAO:REFUTADO":
                refutados.append(id_)
            elif id_ == alvo and decisao == "DECISAO:PROCEDE":
                continue
            else:
                impasse.append(id_)
    for id_ in impasse + refutados:
        del grave[id_]
    if refutados:
        motivos.append("refutado(s) com evidência (auditor + desempate): " + " ".join(refutados))
    abertos, aplicadas, rebatidas = [], [], []
    for id_ in sorted(grave):
        s = led.get(id_, "")
        (aplicadas if s == "APLICADA" else rebatidas if s.startswith("REBATIDA_") else abertos).append(id_)
    if abertos:
        continuar_review = True
        motivos.append("grave(s) sem veredito no ledger: " + " ".join(abertos))
    if aplicadas:
        continuar_review = True
        motivos.append("grave(s) corrigido(s) — código mudou, exige nova review: " + " ".join(aplicadas))
    if rebatidas:
        motivos.append("grave(s) rebatido(s) no ledger: " + " ".join(rebatidas))

    # 4. avaliador: só a linha inteira `VEREDITO: X`; 0 ou 2 valores distintos = ambíguo
    if aval_txt is not None:
        vals = set(re.findall(r"^\s*VEREDITO:\s*(PASS_PENDENTE_RECIBO|NEEDS_WORK|PASS)\s*$", aval_txt, re.M))
        if len(vals) != 1:
            sai64("avaliação ilegível ou ambígua em %s (esperado 1 linha VEREDITO: X)" % aval)
        vered = vals.pop()
        if vered == "NEEDS_WORK":
            continuar_aval = True
            motivos.append("avaliador: NEEDS_WORK (ciclo %d)" % ciclo)
        elif vered == "PASS_PENDENTE_RECIBO":
            if recibo_valido(recibo):
                motivos.append("avaliador: recibo humano — " + recibo)
            else:
                aguarda_recibo = True
                motivos.append("avaliador: PASS_PENDENTE_RECIBO — aguardando o recibo humano do roteiro (não é decisão)")

    # F88 s2: o DESIGN mudou depois que o revisor o leu e a rodada não aplicou nada: a mudança não foi revisada
    if design_arg and rodada.startswith("D"):
        campo = meta.get("design_sha256", "")   # "<caminho>=<hash> …"; ausente na revisão do código e no META antigo
        hashes = dict(x.rsplit("=", 1) for x in campo.split() if "=" in x)   # último "=": o caminho pode ter "="
        d_abs = os.path.realpath(design_arg)
        meta_sha = hashes.get(chave_design(d_abs, raiz_de(os.path.dirname(d_abs))), "ausente") \
            if campo not in ("", "-") else "-"
        aplicada_na_rodada = any(
            len(c) >= 4 and c[3] == "rodada=" + rodada and c[2] == "APLICADA"
            for c in ([x.strip() for x in re.split(r"(?<!\\)\|", ln)][1:]
                      for ln in led_txt.split("\n") if re.match(r"^\s*\|", ln)))   # como os graves acima (INV-002)
        if meta_sha not in ("", "-") and meta_sha != sha_concl and not aplicada_na_rodada:
            continuar_review = True
            if meta_sha == "ausente":   # F88 s3: a chave falta; não é um hash diferente
                motivos.append("o META da revisão não tem a chave deste DESIGN (%s): a revisão leu outro arquivo, e a "
                               "rodada %s não tem achado APLICADA: rode a rodada %s"
                               % (chave_design(d_abs, raiz_de(os.path.dirname(d_abs))), rodada, proxima_rodada(rodada)))
            else:
                motivos.append("o DESIGN mudou depois da revisão (design_sha256 do META ≠ o atual) e a rodada %s não "
                               "tem achado APLICADA: rode a rodada %s" % (rodada, proxima_rodada(rodada)))

    est, rc = "PRONTO", 0
    if aguarda_recibo:
        est, rc = "AGUARDANDO_RECIBO", 30
    if impasse:
        motivos.append("D5 impasse de evidência: grave(s) refutado(s) pelo auditor sem veredito no ledger: "
                       + " ".join(impasse))
    if continuar_review or continuar_aval:
        est, rc = "CONTINUAR", 10
    rodada_n = int(re.sub(r"^D|[a-z]$", "", rodada))   # D<n>: a revisão do DESIGN conta o teto pelo número
    if continuar_review and rodada_n >= teto:
        est, rc = "BLOQUEADO", 20
        motivos.append("D4 teto: %d rodadas de review atingido" % teto)
    if continuar_aval and ciclo >= 2:
        est, rc = "BLOQUEADO", 20
        motivos.append("D4 ciclos: 2 ciclos NEEDS_WORK do avaliador")
    if impasse or r2_estrutural:
        est, rc = "BLOQUEADO", 20
    seta = {
        "PRONTO": "siga para o avaliador ou para a release.",
        "CONTINUAR": "corrija, rode o Verify Gate e a revisão de novo com --rodada %s."
                     % (proxima_rodada(rodada) if rodada.startswith("D") else str(rodada_n + 1)),
        "BLOQUEADO": "pare e faça a pergunta D4 ou D5 de sdd/templates/fragments/FLUXO_ENCADEADO.md.",
        "AGUARDANDO_RECIBO": "percorra o roteiro do avaliador e rode de novo com --recibo \"nome AAAA-MM-DD\".",
    }[est]
    saida = ["ESTADO: " + est, "rodada: %s de %d" % (rodada, teto), "graves_abertos: %d" % len(abertos),
             "aplicadas: %d" % len(aplicadas), "rebatidas: %d" % len(rebatidas)]
    saida += ["motivo: " + m for m in motivos]
    if est == "PRONTO" and rodada.startswith("D") and not design_arg:
        saida.append("aviso: sem --design a conclusão não foi gravada no ledger: o seguir design só a lê gravada pelo "
                     "loop --design (ou com o Advisor Ledger do DESIGN limpo); rode de novo com --design <DESIGN>")
    if est == "PRONTO" and design_arg:
        linha = "concluída: rodada=%s design_sha256=%s %s" % (rodada, sha_concl,
                                                             os.path.basename(os.path.normpath(review)))
        try:
            existe = os.path.exists(ledger)
            atual = open(ledger, "rb").read() if existe else b""
            visivel = sem_cerca(atual.decode("utf-8", "replace").replace("\r\n", "\n") + "\nfim")
            if not visivel.endswith("\nfim"):   # a linha gravada no fim cairia dentro da cerca: o seguir não a veria
                sai64("o ledger %s termina num bloco cercado sem fechamento (ou num comentário <!-- sem fechar): "
                      "feche-o e rode o loop de novo" % ledger)
            if linha not in visivel.split("\n"):
                feat_l = re.sub(r"^LEDGER_REVISAO_|\.md$", "", os.path.basename(ledger))
                novo = b"" if existe else ("# Ledger da revisão — %s\n\n" % feat_l).encode("utf-8")
                if atual and not atual.endswith(b"\n"):
                    novo = b"\n"
                pasta_l = os.path.dirname(ledger)
                if pasta_l:
                    os.makedirs(pasta_l, exist_ok=True)
                with open(ledger, "ab") as h:
                    h.write(novo + (linha + "\n").encode("utf-8"))
        except OSError as e:
            sai64("não consegui gravar a conclusão no ledger %s: %s" % (ledger, e))
        saida.append("conclusão: " + linha)
    saida += ["RESULTADO: " + est, "→ " + seta]
    texto = "\n".join(saida) + "\n"
    sys.stdout.write(texto)
    sys.exit(rc)


# ── seguir ───────────────────────────────────────────────────────────────────────────────────────
DOC = {"define": ("DEFINE", "o", "pronto"), "governanca": ("GOVERNANÇA", "a", "pronta"),
       "ux-review": ("UX REVIEW", "a", "pronta"), "design": ("DESIGN", "o", "pronto"),
       "build": ("BUILD", "o", "pronto"), "release": ("RELEASE", "a", "pronta")}
PARES = {"define": ("governanca", "ux-review", "design"), "governanca": ("ux-review", "design"),
         "ux-review": ("design",), "design": ("build",), "build": ()}


def status_de(caminho):
    """Valor de `| **Status** | … |` do Metadata; "" sem a linha; None se o arquivo não existe."""
    t = ler(caminho)
    if t is None:
        return None
    m = re.search(r"^\|\s*\*{0,2}Status\*{0,2}\s*\|\s*([^|\n]*?)\s*\|", t, re.M)
    return m.group(1).strip() if m else ""


def ledger(texto):
    """[(nº, severidade, veredito)] das linhas de dados da tabela de `## Advisor Ledger`."""
    texto = sem_cerca(texto or "")   # F88 s2: a mesma leitura de cerca e de comentário do resto do arquivo
    m = re.search(r"^## Advisor Ledger[^\n]*\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    if not m:
        return []
    cab, saida = None, []
    for ln in m.group(1).split("\n"):
        if not ln.strip().startswith("|"):
            continue
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if cab is None:
            cab = [x.lower() for x in c]
            continue
        if all(re.match(r"^:?-+:?$", x) for x in c if x):
            continue
        if not any(c):
            continue
        sev = next((c[k] for k, h in enumerate(cab) if h.startswith(("sev", "severidade", "severity")) and k < len(c)), None)
        ver = next((c[k] for k, h in enumerate(cab) if h.startswith(("veredito", "verdict")) and k < len(c)), "")
        saida.append((c[0], sev, ver))
    return saida


def cmd_seguir():
    parar = "--parar" in args
    drive = "--drive" in args
    pos = [a for a in args if a not in ("--parar", "--drive")]
    if len(pos) != 3 or any(a.startswith("--") for a in pos):
        erro_uso("seguir exige <fase> <DEFINE.md> <próxima> [--parar] [--drive]",
                 "trate o encadeamento como desligado e mostre o Próximo passo.")
    fase, define, prox = pos
    if fase not in PARES or (prox != "release" and prox not in PARES[fase]):
        erro_uso("par de fases inválido: %s → %s (válidos: define→governanca|ux-review|design, "
                 "governanca→ux-review|design, ux-review→design, design→build, qualquer→release)" % (fase, prox),
                 "trate o encadeamento como desligado e mostre o Próximo passo.")
    if ler(define) is None:
        erro_uso("DEFINE ausente ou ilegível: " + define,
                 "trate o encadeamento como desligado e mostre o Próximo passo.")
    raiz = raiz_de(os.path.dirname(os.path.abspath(define)))
    feat = re.sub(r"^DEFINE_|\.md$", "", os.path.basename(define))
    alvo = define
    if prox == "build":
        alvo = os.path.join(os.path.dirname(define), "DESIGN_%s.md" % feat).replace(os.sep, "/")   # F16W2: com "/"

    def para(motivo, revisao=False):
        print("PARAR: " + motivo)
        if drive and revisao:
            print("DRIVE_ACAO: REVISAO_DESIGN")
        print("RESULTADO: PARAR")
        print("→ Próximo passo: /sdd-%s %s" % (prox, alvo))
        sys.exit(1)

    rc, linha = (0, "") if drive else estado(raiz)
    if rc == 64:
        print(linha)
        print("RESULTADO: SLOT INVÁLIDO")
        sys.exit(64)
    if parar:
        para("pedido de parar nesta chamada (--parar)")
    if rc == 1:
        para("encadeamento desligado")
    if prox == "release":
        para("publicar não se desfaz — é decisão sua (D1)")
    design = os.path.join(os.path.dirname(define), "DESIGN_%s.md" % feat)
    artefato = {"define": define, "governanca": define, "design": design,
                "ux-review": os.path.join(raiz, "sdd/reviews/UX_REVIEW_%s.md" % feat)}[fase]
    st = status_de(artefato)
    fem = DOC[fase][1] == "a"
    if st is None:
        para("%s não %s: %s" % (DOC[fase][0], "encontrada" if fem else "encontrado", artefato))
    if not st.startswith("Ready for"):
        para("%s não está %s (Status: %s)" % (DOC[fase][0], DOC[fase][2], st or "ausente"))
    git = subprocess.run(["git", "-C", raiz, "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if git.returncode != 0:
        para("a pasta não é um repositório git, e o verify-gate.sh precisa de um (rode git init)")
    r = subprocess.run([BASH, os.path.join(BIN, "verify-gate.sh"), "--print", os.path.abspath(define)],
                       cwd=raiz, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        para("o Verify Gate do DEFINE não está válido (verify-gate.sh --print saiu %d)" % r.returncode)
    vazios = [c for c in ("kind", "cmd") if re.search(r"^" + c + r":\s*(<vazio>)?\s*$", r.stdout, re.M)]
    if vazios:
        para("Verify Gate sem kind ou cmd")
    dentro = False
    for ln in ler(define).splitlines():
        if re.match(r"^\s*```", ln):
            dentro = not dentro
            continue
        if not dentro and "[NEEDS CLARIFICATION:" in ln:
            para("o DEFINE tem marcador de clarificação aberto")
    revisoes = os.path.join(BIN, "revisoes-define.py")   # F87 e F103 s3: achado sem decisão não passa
    tem_linha = re.search(r"(?m)^\s*\|[\s*]*Revisão (NBC|RTC|IRPF)", ler(define))
    if os.path.isfile(revisoes):
        # o script de versão anterior ignora a linha da IRPF e diria "fechadas"
        if re.search(r"(?m)^\s*\|[\s*]*Revisão IRPF", ler(define)) and "IRPF" not in (ler(revisoes) or ""):
            para("sdd/bin/revisoes-define.py é de uma versão anterior e não conhece a revisão IRPF: atualize sdd/bin/")
        r = subprocess.run([sys.executable, "-B", revisoes, os.path.abspath(define), "--raiz", raiz],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode == 5 or (r.returncode != 0 and tem_linha):
            abertas = [ln[1:].strip() for ln in r.stdout.splitlines() if ln.startswith("🛑")]
            para("; ".join(abertas) or "sdd/bin/revisoes-define.py saiu %d: atualize sdd/bin/" % r.returncode)
        elif r.returncode != 0:   # DEFINE de versão anterior, sem as linhas: como no verify-gate.sh, só avisa
            print("⚠️  revisões NBC, RTC e IRPF não conferidas (sdd/bin/revisoes-define.py saiu %d); o DEFINE não tem as linhas"
                  % r.returncode, file=sys.stderr)
    elif tem_linha:
        para("o DEFINE tem linha de revisão NBC, RTC ou IRPF e falta sdd/bin/revisoes-define.py: atualize sdd/bin/")
    if fase == "design":
        # F88 s2: o caminho vai com "/" (a mensagem do lint sai igual no Windows) e o motivo traz as linhas 🛑 do lint
        r = subprocess.run([sys.executable, "-B", os.path.join(BIN, "design-lint.py"), design.replace("\\", "/")],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            faltas = [ln.strip() for ln in (r.stdout + "\n" + r.stderr).split("\n") if ln.strip().startswith("🛑")]
            mais = "; e mais %d" % (len(faltas) - 10) if len(faltas) > 10 else ""
            para("o DESIGN não passa no design-lint (saiu %d): %s%s" % (
                r.returncode, "; ".join(faltas[:10]) or "sem linha 🛑 na saída", mais))
        if review_design(design)[0] in (0, 64):
            # F88: a conclusão do ledger da revisão decide quando existe; sem ela, o Advisor Ledger (transição).
            conc = revisao_do_design(raiz, feat, design)
            if conc is not None:
                conc_sha, atual = conc["sha"], conc["atual"]
                if conc_sha != atual:
                    para("a revisão concluída na rodada %s é de outra versão do DESIGN: rode a rodada %s"
                         % (conc["rodada"], proxima_rodada(conc["rodada"])), True)
                if conc["abertos"]:
                    para("HIGH aplicada ou sem veredito na rodada %s exige nova rodada: %s"
                         % (conc["rodada"], ", ".join(conc["abertos"])), True)
            else:
                ok, motivo = advisor_ledger_aceito(design)
                if not ok:
                    if not ledger(ler(design)):
                        # sempre com barra normal: no Windows o relpath devolve `sdd\\reviews\\…` (CI da release)
                        motivo += " (nem concluída em %s)" % os.path.relpath(
                            caminho_ledger_revisao(raiz, feat), raiz).replace("\\", "/")
                    para(motivo, True)
    de, para_doc = DOC[fase], DOC[prox]
    print("✅ %s %s → seguindo para %s %s (%s)"
          % (de[0], de[2], para_doc[1], para_doc[0], "execução do sdd-drive" if drive else "encadeamento ligado em sdd/config.yaml"))
    print("→ /sdd-%s %s" % (prox, alvo))
    sys.exit(0)


# ── revisao-design (F88, DEC-1) ──────────────────────────────────────────────────────────────────
def valor_revisao_design(define):
    """(rc, valor, aviso, motivo): rc 0 com o valor da linha `revisao_design:`; rc 2 com o motivo."""
    raiz = raiz_de(os.path.dirname(os.path.abspath(define)))
    feat = re.sub(r"^DEFINE_|\.md$", "", os.path.basename(define))
    design = os.path.join(os.path.dirname(define), "DESIGN_%s.md" % feat)
    if not os.path.isfile(design):
        return 0, "sem DESIGN", "", ""
    rc, linhas = review_design(design)
    if rc == 1:
        return 0, "dispensável — " + re.sub(r"^DISPENSAVEL:\s*", "", linhas[0]), "", ""
    conc = revisao_do_design(raiz, feat, design)
    if conc is not None:
        if conc["abertos"]:
            return 2, "", "", ("HIGH aplicada ou sem veredito na rodada %s exige nova rodada: %s"
                               % (conc["rodada"], ", ".join(conc["abertos"])))
        aviso = "" if conc["sha"] == conc["atual"] else \
            "⚠️ o DESIGN mudou depois da revisão (rodada %s)" % conc["rodada"]
        return 0, "concluída rodada=%s design_sha256=%s" % (conc["rodada"], conc["sha"]), aviso, ""
    ok, motivo = advisor_ledger_aceito(design)
    if ok:
        return 0, "advisor-ledger", "", ""
    return 2, "", "", motivo.replace("revisão do DESIGN exigida e não registrada no Advisor Ledger",
                                     "revisão do DESIGN exigida e não registrada")


def cmd_revisao_design():
    pos, rel = [], None
    i = 0
    while i < len(args):
        if args[i] == "--ledger":
            if i + 1 >= len(args):
                erro_uso("--ledger exige o arquivo do ledger da release")
            rel = args[i + 1]
            i += 2
            continue
        pos.append(args[i])
        i += 1
    if len(pos) != 1 or pos[0].startswith("--"):
        erro_uso("revisao-design exige <DEFINE.md> [--ledger <release.yaml>]")
    define = pos[0]
    if ler(define) is None:
        erro_uso("DEFINE ausente ou ilegível: " + define)
    rc, valor, aviso, motivo = valor_revisao_design(define)
    conserto = ("rode a revisão do DESIGN (adversarial-review.sh e sdd-fluxo.sh loop --rodada D<n> --design) ou "
                "escreva no ledger da release `revisao_design: dispensada — <motivo>`.")
    if rel is None:
        if rc != 0:
            print("🛑 sdd-fluxo: " + motivo)
            print("RESULTADO: REVISÃO DO DESIGN AUSENTE\n→ " + conserto)
            sys.exit(2)
        print("revisao_design: " + valor)
        if aviso:
            print(aviso)
        print("→ copie a linha `revisao_design:` para o ledger da release.")
        sys.exit(0)
    texto = ler(rel)
    if texto is None:
        print("🛑 sdd-fluxo: ledger da release ilegível: " + rel, file=sys.stderr)
        print("RESULTADO: ENTRADA ILEGÍVEL\n→ confira o caminho do ledger da release.", file=sys.stderr)
        sys.exit(64)
    m = None
    for ln in texto.splitlines():
        m = re.match(r"^revisao_design:\s*(.*?)\s*$", ln) or m   # só na raiz: recuada, é texto de outro campo
    if m is None:
        print("🛑 sdd-fluxo: o ledger da release não tem a linha revisao_design:")
        print("RESULTADO: REVISÃO DO DESIGN AUSENTE\n→ rode `sdd-fluxo.sh revisao-design %s` e copie a linha; ou %s"
              % (define, conserto))
        sys.exit(2)
    lido = m.group(1).strip().strip('"').strip("'")
    disp = re.match(r"^dispensada\s*(?:—|–|-{1,2})\s*(.*)$", lido)
    if disp:
        motivo = disp.group(1)
        if len(motivo.strip()) >= 3:
            print("✅ revisao_design: dispensada — " + motivo.strip())
            sys.exit(0)
        print("🛑 sdd-fluxo: revisao_design: dispensada sem motivo (3 caracteres ou mais)")
        print("RESULTADO: REVISÃO DO DESIGN AUSENTE\n→ escreva o motivo depois do travessão.")
        sys.exit(2)
    if rc == 0 and lido == valor:
        print("✅ revisao_design: " + valor)
        if aviso:
            print(aviso)
        sys.exit(0)
    print("🛑 sdd-fluxo: revisao_design do ledger da release não confere: '%s'" % lido)
    print("   agora: " + (("revisao_design: " + valor) if rc == 0 else motivo))
    print("RESULTADO: REVISÃO DO DESIGN AUSENTE\n→ " + (("copie a linha de agora para o ledger da release.")
                                                      if rc == 0 else conserto))
    sys.exit(2)


# ── modelo (F23B2) ───────────────────────────────────────────────────────────────────────────────
PAPEIS = {"curador": "curador", "avaliador": "avaliador", "revisao_design": "revisao_design",
          "revisor-design": "revisao_design", "cartografo": "cartografo",
          "executor": "executor", "executor-drive": "executor"}
# R7 da revisão D1: começa por letra ou número, para o valor nunca virar opção (--x) na linha de comando do agente
MODELO_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/-]{0,79}\Z")


def cmd_modelo():
    if len(args) != 1 or args[0] not in PAPEIS:
        erro_uso("modelo exige um papel: " + ", ".join(sorted(PAPEIS)))
    chave = PAPEIS[args[0]]
    v = slot(os.path.join(raiz_de(os.getcwd()), "sdd/config.yaml"), "papeis", chave)
    if v and not MODELO_RE.match(v):
        erro_uso("papeis.%s inválido (começa por letra ou número; depois letras, números e . _ : / -; até 80 "
                 "caracteres)" % chave, "corrija papeis.%s em sdd/config.yaml; nada foi despachado." % chave)
    print(v or "")
    sys.exit(0)


{"review-design": cmd_review_design, "loop": cmd_loop, "seguir": cmd_seguir, "estado": cmd_estado,
 "modelo": cmd_modelo, "revisao-design": cmd_revisao_design}[verbo]()
PY
}

# ── --self-test ──────────────────────────────────────────────────────────────────────────────────
FALHAS=0
cenario() { # cenario <nome> <exit esperado> <texto esperado> -- comando…
  nome="$1"; want="$2"; texto="$3"; shift 4
  out="$("$@" 2>&1)"; got=$?
  if [ "$got" = "$want" ] && printf '%s' "$out" | grep -qF -- "$texto"; then
    echo "  ✅ ${nome} → exit ${got}"
  else
    echo "  🛑 ${nome} → exit ${got} (esperado ${want}, com: ${texto})"
    printf '%s\n' "$out" | sed 's/^/      /'
    FALHAS=$((FALHAS + 1))
  fi
}

cmd_self_test() {
  FX="$BIN/../fixtures/fluxo"
  DF="$BIN/../fixtures"
  [ -d "$FX" ] || { echo "🛑 sdd-fluxo: fixtures ausentes: $FX" >&2; exit 64; }
  T="$(mktemp -d 2>/dev/null || mktemp -d -t sddfluxo)" || exit 64
  trap 'rm -rf "${T:?}"' EXIT
  S="$BIN/sdd-fluxo.sh"
  echo "sdd-fluxo --self-test"
  cenario "review-design EXIGIDO (3 novos)" 0 "EXIGIDO: 3 arquivo(s) novo(s)" -- bash "$S" review-design "$FX/DESIGN_novos.md"
  cenario "review-design EXIGIDO (segurança)" 0 "superfície de segurança" -- bash "$S" review-design "$FX/DESIGN_seguranca.md"
  cenario "review-design DISPENSAVEL" 1 "DISPENSAVEL: 2 arquivo(s) novo(s)" -- bash "$S" review-design "$FX/DESIGN_dispensavel.md"
  cenario "review-design manifest ilegível" 64 "RESULTADO: MANIFEST ILEGÍVEL" -- bash "$S" review-design "$FX/DESIGN_sem_manifest.md"
  cenario "loop PRONTO" 0 "ESTADO: PRONTO" -- bash "$S" loop --review "$FX/review-ok" --ledger "$FX/ledger-rebatida.md" --rodada 1 --avaliacao "$FX/AVALIACAO_pass.md" --ciclo-avaliador 1
  cenario "loop CONTINUAR (aplicada)" 10 "exige nova review" -- bash "$S" loop --review "$FX/review-ok" --ledger "$FX/ledger-aplicada.md" --rodada 1
  cenario "loop CONTINUAR (review inválida)" 10 "review inválida" -- bash "$S" loop --review "$FX/review-invalida" --rodada 1
  cenario "loop BLOQUEADO (D4 teto)" 20 "D4 teto" -- bash "$S" loop --review "$FX/review-ok" --rodada 3
  cenario "loop BLOQUEADO (D5 impasse)" 20 "D5 impasse" -- bash "$S" loop --review "$FX/review-impasse" --rodada 1
  cenario "loop AGUARDANDO_RECIBO" 30 "ESTADO: AGUARDANDO_RECIBO" -- bash "$S" loop --review "$FX/review-ok" --ledger "$FX/ledger-rebatida.md" --rodada 1 --avaliacao "$FX/AVALIACAO_recibo.md"
  cenario "loop avaliação ambígua" 64 "ambígua" -- bash "$S" loop --review "$FX/review-ok" --ledger "$FX/ledger-rebatida.md" --rodada 1 --avaliacao "$FX/AVALIACAO_ambigua.md"
  cenario "loop sem META" 64 "META.txt ausente" -- bash "$S" loop --review "$T" --rodada 1

  # `| tee` perde o exit: o pipeline sai 0 com o loop BLOQUEADO (20), e o log gravado assim é acusado
  mkdir -p "$T/ev-tee" "$T/ev-log"
  out="$(bash "$S" loop --review "$FX/review-impasse" --rodada 1 | tee "$T/tee.out")"; rc_pipe=$?
  printf '%s\n' "\$ bash sdd/bin/sdd-fluxo.sh loop --review review-impasse --rodada 1 | tee loop.out" "$out" "[exit=$rc_pipe]" > "$T/ev-tee/LOOP-rodada-1.log"
  cenario "| tee: exit do pipeline (0) ≠ exit do loop (20)" 0 "ESTADO: BLOQUEADO" -- grep -F "ESTADO: BLOQUEADO" "$T/tee.out"
  [ "$rc_pipe" = "0" ] || { echo "  🛑 | tee devolveu $rc_pipe, esperado 0"; FALHAS=$((FALHAS + 1)); }
  cenario "| tee: log acusado pelo gate-shell-evidencia" 2 "tee" -- bash "$BIN/gate-shell-evidencia.sh" "$T/ev-tee"
  bash "$S" loop --review "$FX/review-impasse" --rodada 1 --log "$T/ev-log/LOOP-rodada-1.log" >/dev/null 2>&1
  cenario "--log: exit real gravado" 0 "[exit=20]" -- grep -F "[exit=20]" "$T/ev-log/LOOP-rodada-1.log"
  cenario "--log: aceito pelo gate-shell-evidencia" 0 "" -- bash "$BIN/gate-shell-evidencia.sh" "$T/ev-log"

  # despachar e seguir/estado num repositório temporário (o verify-gate --print precisa de git)
  R="$T/repo"; mkdir -p "$R/sdd/features" && (cd "$R" && git init -q) || exit 64
  cp "$FX/DEFINE_pronto.md" "$R/sdd/features/DEFINE_X.md"
  cp "$FX/DEFINE_rascunho.md" "$R/sdd/features/DEFINE_R.md"
  cp "$FX/DEFINE_sem_kind.md" "$R/sdd/features/DEFINE_K.md"
  cp "$FX/DEFINE_pronto.md" "$R/sdd/features/DEFINE_M.md"
  printf '\n## Clarifications\n\n- %s o mês fecha no dia 1 ou no último dia útil?]\n' '[NEEDS CLARIFICATION:' >> "$R/sdd/features/DEFINE_M.md"
  cp "$FX/DESIGN_pronto.md" "$R/sdd/features/DESIGN_X.md"
  cp "$FX/DEFINE_pronto.md" "$R/sdd/features/DEFINE_V.md"
  cp "$FX/DESIGN_ledger_vazio.md" "$R/sdd/features/DESIGN_V.md"
  c() { sh -c 'cd "$1" && shift && bash "$@"' _ "$R" "$S" "$@"; }
  cenario "despachar AGUARDANDO_HUMANO" 40 "RESULTADO: AGUARDANDO_HUMANO" -- c despachar avaliador X "$FX/brief-avaliador.md"
  if cmp -s "$FX/brief-avaliador.md" "$R/sdd/reports/briefs/BRIEF_avaliador_X.md"; then echo "  ✅ despachar: brief gravado idêntico"
  else echo "  🛑 despachar: brief não gravado ou diferente"; FALHAS=$((FALHAS + 1)); fi
  cenario "despachar com o brief já no destino" 40 "AGUARDANDO_HUMANO" -- c despachar avaliador X sdd/reports/briefs/BRIEF_avaliador_X.md
  cenario "despachar sem brief" 64 "brief ausente" -- c despachar avaliador X nao-existe.md
  out_m="$(c modelo avaliador 2>&1)"; rc_m=$?
  out_d="$(c despachar avaliador X "$FX/brief-avaliador.md" 2>&1)"
  if [ "$rc_m" = 0 ] && [ -z "$out_m" ] && ! printf '%s' "$out_d" | grep -qF "**Modelo:**"; then
    echo "  ✅ modelo vazio (sem config) → exit 0, linha vazia e parada sem linha de modelo"
  else echo "  🛑 modelo vazio (sem config) → exit ${rc_m}: [${out_m}]"; FALHAS=$((FALHAS + 1)); fi
  cenario "modelo papel desconhecido" 64 "modelo exige um papel" -- c modelo juiz
  printf 'papeis:\n  avaliador: modelo-barato-1\n  curador: "-x"\n' > "$R/sdd/config.yaml"
  cenario "modelo preenchido" 0 "modelo-barato-1" -- c modelo avaliador
  cenario "despachar diz o modelo" 40 "**Modelo:** abra a sessão nova com o modelo modelo-barato-1" -- c despachar avaliador X "$FX/brief-avaliador.md"
  cenario "modelo inválido (começa por -)" 64 "papeis.curador inválido" -- c modelo curador
  cenario "despachar com modelo inválido" 64 "papeis.curador inválido" -- c despachar curador X "$FX/brief-avaliador.md"
  rm -f "$R/sdd/config.yaml"
  cenario "estado desligado (sem config)" 1 "encadeamento: desligado" -- c estado
  cenario "seguir PARAR (desligado)" 1 "PARAR: encadeamento desligado" -- c seguir define sdd/features/DEFINE_X.md design
  cp "$FX/config-autonomo.yaml" "$R/sdd/config.yaml"
  cenario "estado ligado" 0 "encadeamento: ligado" -- c estado
  cenario "seguir SEGUIR (define)" 0 "✅ DEFINE pronto → seguindo para o DESIGN" -- c seguir define sdd/features/DEFINE_X.md design
  cenario "seguir SEGUIR (design, revisão registrada)" 0 "✅ DESIGN pronto → seguindo para o BUILD" -- c seguir design sdd/features/DEFINE_X.md build
  cenario "seguir PARAR (DEFINE em rascunho)" 1 "não está pronto (Status: Draft)" -- c seguir define sdd/features/DEFINE_R.md design
  cenario "seguir PARAR (gate sem kind)" 1 "Verify Gate sem kind ou cmd" -- c seguir define sdd/features/DEFINE_K.md design
  cenario "seguir PARAR (marcador)" 1 "marcador de clarificação" -- c seguir define sdd/features/DEFINE_M.md design
  cenario "seguir PARAR (revisão do DESIGN não registrada)" 1 "não registrada no Advisor Ledger" -- c seguir design sdd/features/DEFINE_V.md build
  cenario "seguir PARAR (release é D1)" 1 "(D1)" -- c seguir build sdd/features/DEFINE_X.md release
  cenario "seguir par inválido" 64 "par de fases inválido" -- c seguir build sdd/features/DEFINE_X.md design
  printf 'flow:\n  autonomous: sim\n' > "$R/sdd/config.yaml"
  cenario "estado inválido" 64 'flow.autonomous = "sim"' -- c estado
  cenario "seguir slot inválido" 64 "troque por true" -- c seguir define sdd/features/DEFINE_X.md design

  if [ "$FALHAS" -eq 0 ]; then
    printf 'RESULTADO: VERDE\n→ todos os cenários bateram.\n'
    exit 0
  fi
  printf 'RESULTADO: VERMELHO\n→ %s cenário(s) acima não bateram; o contrato do sdd-fluxo.sh mudou.\n' "$FALHAS"
  exit 1
}

case "${1:-}" in
  review-design|seguir|estado|modelo|revisao-design) precisa_python; v="$1"; shift; nucleo "$v" "$@" ;;
  loop)        shift; precisa_python "$@"; nucleo loop "$@" ;;
  despachar)   precisa_python; shift; cmd_despachar "$@" ;;
  --self-test) precisa_python; cmd_self_test ;;
  *)           uso ;;
esac
