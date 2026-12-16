#!/usr/bin/env bash
# seguranca-app.sh — confere o app publicado como qualquer visitante o vê (GET, HEAD e OPTIONS), só nos domínios do
# slot, e grava a prova com a nossa nota (A+ a F, pelo valor) ao lado da nota "por presença" de um verificador público.
#
# Por que existe: um verificador público de cabeçalhos aprova a presença (nota A com HSTS max-age=0 e uma CSP que não
# limita script). Aqui cada regra julga o valor, o texto didático vem do catálogo da sdd-seguranca (fichas e a seção
# ## Sondas) e a release roda isto depois do deploy, sem OK novo, porque só lê.
#
# USO-INICIO
#   seguranca-app.sh [--raiz DIR] [--catalogo ARQ] [--url URL] [--feature F] [--saida ARQ] [--commit SHA] [--nomes]
#       confere a URL do slot security.app_url (ou --url, que precisa estar nos domínios permitidos: o de app_url e os
#       de security.app_dominios). Só GET, HEAD e OPTIONS, no máximo 30 requisições, sem cookie, redirecionamento
#       seguido só dentro da lista. Grava o relatório em --saida (padrão, com --feature:
#       sdd/reports/evidence/<F>/APP_PUBLICADO.md); toda rodada regrava o relatório, inclusive a 3 e a 64 de slot vazio.
#       Supabase achado na página (endereço e chave pública): o banco, se estiver na lista, é conferido com a chave
#       pública, só GET e HEAD, no máximo 10 dos 30 pedidos, sem chamar função. Os nomes de tabela, função e bucket
#       saem no terminal; no relatório, só a contagem, salvo com --nomes.
#       0 SEM ACHADO · 1 ACHADOS · 2 CHAVE EXPOSTA (S11 num JS servido: modo incidente) · 3 INCONCLUSIVO (a página não
#       respondeu) · 64 ERRO DE USO (slot vazio, URL fora da lista, catálogo ilegível, sonda sem regra)
#   seguranca-app.sh --ficha --define DEFINE [--feature F | --saida ARQ] [--commit SHA]
#       sem rede: a linha da ficha, a partir do relatório desta feature e dos gatilhos do DEFINE. Sai 0, ou 64.
#   seguranca-app.sh --fichas      as fichas que este leitor viu (id, gravidade, gatilhos), para o teste dos dois leitores
#   Slots (sdd/config.yaml): security.app_url (vazio = desligada) · security.app_dominios (vírgulas; host ou host:porta).
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib.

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
  echo "🛑 seguranca-app: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: PAROU\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo; nada foi pedido ao app.\n' >&2
  exit 64
fi

# -I: nem a pasta atual nem PYTHON* entram no caminho de módulos; um json.py plantado no projeto não roda (F36S3)
exec python3 -I -B - "$@" <<'PY'
import sys as _sdd_sys  # F16W2: saída em UTF-8 e "\n" também no Windows (cp1252 e "\r\n" no pipe do Git Bash)
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import sys
import base64, datetime, html.parser, http.client, json, os, re, ssl, subprocess, unicodedata, urllib.parse

VERSAO = "1.4.1"
CAMPOS = ["stack", "fase", "gravidade", "bloqueia", "agents", "gatilho", "padrao", "arquivos",
          "frase", "evitar", "at", "confira", "ref"]
CATALOGO_REL = ".agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md"
METODOS = ("GET", "HEAD", "OPTIONS")
TETO = 30
TETO_BANCO = 10              # dos 30, os pedidos ao banco (S2)
REPETE_BUCKET = 3            # respostas seguidas de "Object not found" para dizer que um bucket é público
ESPERA_S = 10
MAX_CORPO = 512 * 1024
MAX_REDIRECIONAMENTOS = 5
MAX_VALOR = 200
MAX_MAPAS = 3
HSTS_MIN = 15552000          # 180 dias
ORIGEM_FALSA = "https://sonda-sdd.invalid"
ROTA_INEXISTENTE = "/sdd-seguranca-app-rota-inexistente"
TIPOS = ("achado", "limpeza", "informativo")
GRAV = {"alta": 0, "media": 1, "baixa": 2}
SEIS = ("strict-transport-security", "content-security-policy", "x-frame-options", "x-content-type-options",
        "referrer-policy", "permissions-policy")


def fim(rc, palavra, seta, para=sys.stdout):
    print("RESULTADO: %s" % palavra, file=para)
    print("→ %s" % seta, file=para)
    sys.exit(rc)


COM_NOTA = ("SEM ACHADO", "ACHADOS", "CHAVE EXPOSTA")
GUARDA = "APP_PUBLICADO.anterior.md"


def guarda_anterior(destino):
    """Uma rodada sem nota (inconclusiva, erro, desligada) não apaga a referência da comparação (F36S5, revisão D1)."""
    try:
        if os.path.islink(destino) or not os.path.isfile(destino) or os.path.getsize(destino) > 256 * 1024:
            return
        with open(destino, encoding="utf-8", errors="replace") as f:
            texto = f.read()
        if not re.search(r"(?m)^resultado: (%s)$" % "|".join(COM_NOTA), texto):
            return
        copia = os.path.join(os.path.dirname(os.path.abspath(destino)), GUARDA)
        if os.path.islink(copia):
            return
        with open(copia, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto)
    except OSError:
        pass


def registra_erro(msg):
    """Toda rodada regrava o relatório (revisão do código, R4/R2): um 64 não deixa a ficha copiar uma nota antiga."""
    g = globals()
    o = g.get("op")
    if not o or o.get("modo") or not (o.get("--feature") or o.get("--saida")):
        return
    if "--ficha" in sys.argv or "--fichas" in sys.argv:
        return            # modo de leitura: o relatório da rodada não é dele (rodada 4, R5@claude)
    if not o.get("--saida") and not re.match(r"^[A-Za-z0-9_-]+$", o["--feature"]):
        return            # nome de feature inválido nunca vira caminho
    raiz = g.get("RAIZ") or os.path.abspath(o.get("--raiz") or os.getcwd())   # erro antes da RAIZ (rodada 3, R1@claude)
    if not os.path.isdir(raiz):
        return            # não cria a pasta que a mensagem diz não existir (rodada 4, R4@claude)
    destino = o.get("--saida") or os.path.join(raiz, "sdd", "reports", "evidence", o["--feature"], "APP_PUBLICADO.md")
    motivo = re.sub(r"[\x00-\x1f\x7f]", " ", msg).replace("|", "\\|")[:300]
    # a linha data/commit deixa o --ficha da mesma publicação dizer o motivo, não "outro commit" (F36S3, AT-008)
    commit = re.sub(r"[^0-9A-Za-z]", "", o.get("--commit") or "")[:12]
    if not commit and g.get("git"):
        rc, out = g["git"](raiz, "rev-parse", "--short", "HEAD")
        commit = out if rc == 0 and re.fullmatch(r"[0-9a-f]{4,40}", out or "") else ""
    data = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        os.makedirs(os.path.dirname(os.path.abspath(destino)), exist_ok=True)
        guarda_anterior(destino)
        with open(destino, "w", encoding="utf-8", newline="\n") as f:
            f.write("# Conferência do app publicado\n\nresultado: ERRO DE USO\ndata: %s · commit: %s · seguranca-app %s\n"
                    "motivo: %s\n" % (data, commit or "-", VERSAO, motivo))
    except OSError:
        pass


def uso(msg, seta="rode com --help para ver o uso; nada foi pedido ao app.", registrar=True):
    if registrar:
        registra_erro(msg)
    print("🛑 seguranca-app: %s" % msg, file=sys.stderr)
    fim(64, "ERRO DE USO", seta, sys.stderr)


# ── argumentos ─────────────────────────────────────────────────────────────
op = {"modo": None, "--raiz": None, "--catalogo": None, "--url": None, "--feature": None, "--saida": None,
      "--commit": None, "--define": None, "--nomes": False}
args = sys.argv[1:]
i = 0
while i < len(args):
    a = args[i]
    if a in ("--ficha", "--fichas"):
        if op["modo"]:
            uso("dois modos na mesma chamada: %s e %s" % (op["modo"], a))
        op["modo"] = a
        i += 1
    elif a == "--nomes":
        op["--nomes"] = True
        i += 1
    elif a in op:
        if i + 1 >= len(args) or not args[i + 1]:
            uso("%s precisa de um valor" % a)
        op[a] = args[i + 1]
        i += 2
    else:
        uso("opção desconhecida: %s" % a)
if op["modo"] == "--ficha" and not op["--define"]:
    uso("--ficha precisa de --define <DEFINE da frente>")
if op["--feature"] and not re.match(r"^[A-Za-z0-9_-]+$", op["--feature"]):
    uso("--feature só com letras, números, _ e -: %s" % op["--feature"])


def git(raiz, *a):
    try:
        r = subprocess.run(["git", "-C", raiz, *a], capture_output=True)
    except OSError:
        return 127, ""
    return r.returncode, r.stdout.decode("utf-8", "replace").strip()


if op["--raiz"]:
    RAIZ = os.path.abspath(op["--raiz"])
    if not os.path.isdir(RAIZ):
        uso("a pasta de --raiz não existe: %s" % op["--raiz"])
else:
    rc, out = git(os.getcwd(), "rev-parse", "--show-toplevel")
    RAIZ = out if rc == 0 and out else os.getcwd()


# ── sdd/config.yaml: mapa de 1 nível (a mesma leitura da varredura) ────────
def ler_mapa(root, mapa):
    try:
        linhas = open(os.path.join(root, "sdd", "config.yaml"), encoding="utf-8", errors="replace").read().splitlines()
    except OSError:
        return {}
    dentro, valores = False, {}
    for linha in linhas:
        if re.match(r"^\S", linha):
            dentro = linha.split("#", 1)[0].strip() == mapa + ":"
            continue
        m = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", linha) if dentro else None
        if m and m.group(1) not in valores:
            v = m.group(2).strip()
            if v[:1] in "\"'":
                v = v[1:].split(v[0], 1)[0].strip()
            else:
                v = v.split("#", 1)[0].strip()
            valores[m.group(1)] = v
    return valores


SEC = ler_mapa(RAIZ, "security")


# ── catálogo: fichas (a mesma gramática da varredura) e ## Sondas ──────────
class CatalogoIlegivel(Exception):
    """Só no --ficha: o modo de leitura segue sem o catálogo e diz o que não leu (F36S3, AT-007)."""


def ilegivel(caminho, n, motivo):
    if op["modo"] == "--ficha":
        raise CatalogoIlegivel("catálogo ilegível")
    uso("catálogo ilegível: %s:%d — %s" % (caminho, n, motivo),
        "o catálogo vem do pacote: rode o upgrade do pacote (o doctor aponta a skill velha).")


def ler_catalogo(caminho):
    try:
        linhas = open(caminho, encoding="utf-8").read().splitlines()
    except (OSError, UnicodeDecodeError):
        if op["modo"] == "--ficha":
            raise CatalogoIlegivel("catálogo ausente")
        uso("catálogo ausente ou ilegível: %s" % caminho,
            "instale a skill sdd-seguranca (o init do pacote copia) ou passe --catalogo <arquivo>.")
    fichas, sondas, atual, secao = {}, [], None, None
    limites, passos = [], {}         # F36S5: o que nunca é olhado e os passos à mão, por ficha

    def fecha(f):
        if f is None:
            return
        if len(f["c"]) != len(CAMPOS):
            ilegivel(caminho, f["n"], "%s tem %d de %d campos" % (f["id"], len(f["c"]), len(CAMPOS)))
        fichas[f["id"]] = f

    for n, ln in enumerate(linhas, 1):
        if ln.startswith("## "):
            fecha(atual)
            atual = None
            secao = ln.strip()[3:]
            continue
        if secao == "Itens":
            if not ln.strip():
                continue
            m = re.match(r"^### (S\d\d) — (\S.*)$", ln)
            if m:
                fecha(atual)
                atual = {"id": m.group(1), "falha": m.group(2).strip(), "n": n, "c": {}}
                continue
            m = re.match(r"^- ([a-z]+): (\S.*)$", ln)
            if m and atual is not None:
                esperado = CAMPOS[len(atual["c"])] if len(atual["c"]) < len(CAMPOS) else None
                if m.group(1) != esperado:
                    ilegivel(caminho, n, "campo `%s` fora da ordem em %s" % (m.group(1), atual["id"]))
                atual["c"][m.group(1)] = m.group(2).strip()
                continue
            ilegivel(caminho, n, "linha fora da gramática da ficha")
        elif secao == "Sondas" and ln.startswith("| ") and not ln.startswith("| sonda ") and not ln.startswith("|---"):
            cel = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip())[1:-1]]
            if len(cel) != 7:
                ilegivel(caminho, n, "linha de ## Sondas com %d células (são 7)" % len(cel))
            for i, nome in ((5, "o que é"), (6, "por que importa")):    # o texto para leigo (F36S5, AT-002)
                if cel[i] in ("", "—", "-"):
                    ilegivel(caminho, n, "a sonda %s está sem o texto \"%s\"" % (cel[0], nome))
            sondas.append({"id": cel[0], "ficha": cel[1], "tipo": cel[2], "reprova": cel[3], "enganoso": cel[4],
                           "oque": cel[5], "importa": cel[6], "n": n})
        elif secao == "Limites da conferência" and ln.startswith("- "):
            limites.append(ln[2:].strip())
        elif secao == "Passos à mão" and ln.startswith("| ") and not ln.startswith("| ficha ") \
                and not ln.startswith("|---"):
            cel = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip())[1:-1]]
            if len(cel) != 3 or not re.fullmatch(r"S\d\d", cel[0]) or not cel[1] or not cel[2]:
                ilegivel(caminho, n, "linha de ## Passos à mão fora do formato (ficha, passo, o que você deve ver)")
            passos[cel[0]] = {"passo": cel[1], "ver": cel[2]}
    fecha(atual)
    if not fichas:
        ilegivel(caminho, len(linhas) or 1, "nenhuma ficha em `## Itens`")
    for f in fichas.values():
        f["gatilhos"] = [g.strip() for g in f["c"]["gatilho"].split(",") if g.strip()]
    for s in sondas:
        if s["ficha"] not in fichas:
            ilegivel(caminho, s["n"], "a sonda %s cita %s, que não existe" % (s["id"], s["ficha"]))
        if s["tipo"] not in TIPOS:
            ilegivel(caminho, s["n"], "a sonda %s tem tipo `%s` (vale %s)" % (s["id"], s["tipo"], ", ".join(TIPOS)))
    if sondas and not limites:
        ilegivel(caminho, len(linhas) or 1, "falta a seção ## Limites da conferência (o que a conferência nunca olha)")
    for sid in sorted({"S07", "S08"} | {s["ficha"] for s in sondas}):
        if sid not in passos:
            ilegivel(caminho, len(linhas) or 1, "falta o passo de %s em ## Passos à mão" % sid)
    return fichas, sondas, limites, passos


CATALOGO = op["--catalogo"] or os.path.join(RAIZ, CATALOGO_REL)
CATALOGO_FALTA = ""
try:
    FICHAS, SONDAS_LISTA, LIMITES, PASSOS = ler_catalogo(CATALOGO)
except CatalogoIlegivel as e:      # só no --ficha; nos outros modos ler_catalogo já saiu 64
    FICHAS, SONDAS_LISTA, LIMITES, PASSOS, CATALOGO_FALTA = {}, [], [], {}, str(e)
SONDAS = {s["id"]: s for s in SONDAS_LISTA}
# As regras que este script sabe julgar; o catálogo e o script andam juntos (sonda sem regra, ou regra sem linha, para).
REGRAS = {"A13-hsts", "A13-csp", "A13-moldura", "A13-nosniff", "A13-referrer", "A13-permissions", "A13-xss-obsoleto",
          "A13-coop", "A13-coep", "A13-corp", "A14-reflexo", "A14-estrela", "A15-rastro", "A15-map", "A15-versao",
          "A11-js", "A23-env", "A23-git", "A24-cookie",
          "A01-tabela", "A03-funcao", "A04-bucket", "A08-cadastro", "A08-aberto"}
if op["modo"] != "--ficha" and set(SONDAS) != REGRAS:      # o --ficha não julga sonda nenhuma
    sem_regra, sem_linha = sorted(set(SONDAS) - REGRAS), sorted(REGRAS - set(SONDAS))
    uso("o catálogo e o script não batem: %s" % "; ".join(
        x for x in ("sonda sem regra: " + ", ".join(sem_regra) if sem_regra else "",
                    "regra sem linha em ## Sondas: " + ", ".join(sem_linha) if sem_linha else "") if x),
        "atualize o catálogo e o script juntos (o upgrade do pacote traz os dois).")

if op["modo"] == "--fichas":
    for sid in sorted(FICHAS):
        f = FICHAS[sid]
        print("%s %s %s" % (sid, f["c"]["gravidade"], ",".join(f["gatilhos"])))
    sys.exit(0)


# ── saída única: mascarar → limpar → cortar → código com cerca ─────────────
# endereço absoluto ou relativo (rodada 3, R1); a vírgula fica na query (rodada 2, R2)
URL_COM_QUERY = re.compile(r"(\S)\?[^\s;'\"]*")   # qualquer query, de endereço absoluto, relativo ou solto (rodada 4)


def mascarar(valor):
    return "…" + valor[-4:]


def so_nome_cookie(valor):
    nome = valor.split("=", 1)[0].strip()
    flags = [p.strip().split("=", 1)[0].lower() for p in valor.split(";")[1:]]
    marcas = [x for x in ("secure", "httponly", "samesite") if x in flags]
    return "%s (%s)" % (nome, ", ".join(marcas) if marcas else "sem travas")


def sem_query(url):
    return url.split("#", 1)[0].split("?", 1)[0]


def corpo_de(valor):
    return valor.decode("utf-8", "replace") if isinstance(valor, bytes) else str(valor)


def limpar_md(texto):
    texto = re.sub(r"[\x00-\x1f\x7f\u2028\u2029]", " ", texto)
    return texto.replace("|", "\\|")


def em_codigo(texto):
    maior = max([len(m) for m in re.findall(r"`+", texto)] or [0])
    cerca = "`" * (maior + 1)
    return "%s %s %s" % (cerca, texto, cerca)


def escrever_valor(tipo, valor):
    if tipo == "chave":
        return em_codigo(mascarar(valor))
    if tipo == "cookie":
        valor = so_nome_cookie(valor)
    elif tipo == "arquivo":
        resumo = "%d bytes" % len(corpo_de(valor))
        return em_codigo(resumo)
    elif tipo == "url":
        valor = sem_query(valor)
    texto = URL_COM_QUERY.sub(r"\1", str(valor))
    s11 = expressao_s11()
    texto = s11.sub(lambda m: mascarar(m.group(0)), texto) if s11 else texto   # chave no caminho (rodada 2, R1)
    for forma in (JWT, SB):     # chave do Supabase em qualquer valor (revisão S2, R1@codex e N1)
        texto = forma.sub(lambda m: mascarar(m.group(0)), texto)
    texto = limpar_md(texto)
    return em_codigo(texto[:MAX_VALOR])


# ── relatório ──────────────────────────────────────────────────────────────
def caminho_relatorio():
    if op["--saida"]:
        return op["--saida"]
    if op["--feature"]:
        return os.path.join(RAIZ, "sdd", "reports", "evidence", op["--feature"], "APP_PUBLICADO.md")
    return None


def agora():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def commit_publicado():
    if op["--commit"]:
        return op["--commit"][:12]
    rc, out = git(RAIZ, "rev-parse", "--short", "HEAD")
    return out if rc == 0 and out else "-"


def grava(linhas):
    destino = caminho_relatorio()
    if not destino:
        return None
    os.makedirs(os.path.dirname(os.path.abspath(destino)), exist_ok=True)
    if not any(ln == "resultado: %s" % r for ln in linhas for r in COM_NOTA):
        guarda_anterior(destino)
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas).rstrip("\n") + "\n")
    return destino


def cabecalho(resultado, extra=None):
    titulo = "# Conferência do app publicado" + (" — %s" % op["--feature"] if op["--feature"] else "")
    linhas = [titulo, "", "resultado: %s" % resultado,
              "data: %s · commit: %s · seguranca-app %s" % (agora(), commit_publicado(), VERSAO)]
    return linhas + (extra or [])


# ── --ficha: a linha pronta para a ficha, sem rede ─────────────────────────
def nome_gatilho(g):
    """`Rota pública`, `**Banco**` e `rota_publica` viram o nome do catálogo (F36S3, AT-009): caixa, acento e espaço."""
    g = unicodedata.normalize("NFKD", g).encode("ascii", "ignore").decode("ascii").strip(" `*_").lower()
    return re.sub(r"[\s_]+", "-", g)


def gatilhos_do_define(caminho):
    """(gatilhos, ressalva): a ressalva diz o que não foi lido; vazia quando a linha de gatilhos existe."""
    try:
        texto = open(caminho, encoding="utf-8").read()
    except (OSError, UnicodeDecodeError):
        return [], " (DEFINE ilegível: os gatilhos da frente não foram lidos)"   # o fecho segue (F36S3, AT-007)
    secao = re.search(r"(?ms)^### Segurança\s*$(.*?)(?=^#{1,3} |\Z)", texto)   # só a sessão da skill (rodada 3, R5)
    m = re.search(r"(?m)^- \[x\] \(segurança\) gatilhos:\s*(.+?)\s*$", secao.group(1) if secao else "")
    if m:
        # o agente pode escrever os nomes entre crases ou em negrito, como no passo 1 da skill (raio de impacto da release)
        return [nome_gatilho(g) for g in m.group(1).split(",") if nome_gatilho(g)], ""
    m = re.search(r"(?m)^\|\s*\*\*Segurança\*\*\s*\|([^|\n]*)\|", texto)
    if m and m.group(1).strip().startswith("N.A."):
        return [], ""         # o modo Define não achou gatilho: registrado como nenhum
    sids = re.findall(r"\bS\d\d\b", m.group(1) if m else "")
    if sids and CATALOGO_FALTA:
        return [], " (o DEFINE não registra os gatilhos, e sem o catálogo eles não foram deduzidos das fichas)"
    vistos = []
    for sid in sids:
        if sid in FICHAS:
            vistos += FICHAS[sid]["gatilhos"]
    return vistos, " (o DEFINE não registra os gatilhos)"


def linha_ficha():
    destino = caminho_relatorio()
    try:
        rel = open(destino, encoding="utf-8").read() if destino else ""
    except (OSError, UnicodeDecodeError):
        rel = ""
    if not rel:
        return "- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md)."
    campo = lambda nome: (re.search(r"(?m)^%s: (.*)$" % nome, rel) or [None, ""])[1].strip()
    feito = re.search(r"(?m)^data: .* · commit: (\S+) · ", rel)
    if op["--commit"] and not (feito and op["--commit"].startswith(feito.group(1)[:7]) or
                               feito and feito.group(1).startswith(op["--commit"][:7])):
        return "- ℹ️ Conferência do app publicado não rodou nesta publicação (o relatório é de outro commit)."
    resultado, nota = campo("resultado"), campo("nota").split(" · ", 1)[0]
    if resultado == "DESLIGADA":
        return "- ℹ️ Conferência do app publicado desligada: preencha security.app_url em sdd/config.yaml."
    if resultado == "ERRO DE USO":
        return "- ℹ️ Conferência do app publicado não rodou: %s." % (campo("motivo") or "erro de uso")
    if resultado == "INCONCLUSIVO":
        return "- ℹ️ Conferência do app publicado inconclusiva: %s." % (campo("motivo") or "a página não respondeu")
    snn = sorted(set(re.findall(r"(?m)^### (S\d\d) · ", rel)))
    if resultado == "CHAVE EXPOSTA":
        return ("- 🛑 App publicado: chave secreta servida a qualquer visitante: troque-a antes de tudo (modo incidente "
                "da sdd-seguranca) → APP_PUBLICADO.md")
    gat, ressalva = gatilhos_do_define(op["--define"])
    com_gatilho = bool(set(gat) & {"rota-publica", "login", "banco", "upload"})   # banco e upload: S2
    if not snn and "parcial" in nota:
        return "- ℹ️ App publicado: nota %s, nenhum achado no que foi conferido (APP_PUBLICADO.md)%s" % (nota, ressalva)
    if not snn and not com_gatilho:
        return "- ℹ️ Site: nota %s, nenhum aviso, não vêm desta frente (APP_PUBLICADO.md)%s" % (nota, ressalva)
    if not snn:
        return "- ✅ App publicado: nota %s, nenhum achado (APP_PUBLICADO.md)%s" % (nota, ressalva)
    if com_gatilho:
        return "- 🔒 App publicado: nota %s · %d achado(s): %s → APP_PUBLICADO.md%s" % (
            nota, len(re.findall(r"(?m)^### S\d\d · ", rel)), ", ".join(snn), ressalva)
    return "- ℹ️ Site: nota %s, %d aviso(s), não vêm desta frente (APP_PUBLICADO.md)%s" % (
        nota, len(re.findall(r"(?m)^### S\d\d · ", rel)), ressalva)


if op["modo"] == "--ficha":
    print(linha_ficha())
    sys.exit(0)


# ── domínios permitidos ────────────────────────────────────────────────────
def chave_host(netloc, esquema):
    netloc = netloc.lower().rsplit("@", 1)[-1]
    if ":" in netloc and not netloc.endswith("]"):
        host, porta = netloc.rsplit(":", 1)
    else:
        host, porta = netloc, ""
    return host, porta or ("443" if esquema == "https" else "80")


APP_URL = (SEC.get("app_url") or "").strip()
if not APP_URL:
    grava(cabecalho("DESLIGADA", ["motivo: security.app_url vazio em sdd/config.yaml"]))
    uso("security.app_url está vazio em sdd/config.yaml: a conferência do app publicado está desligada",
        "preencha security.app_url (e, se o app carrega JS de outro domínio seu, security.app_dominios); nada foi pedido.",
        registrar=False)
try:
    _app = urllib.parse.urlsplit(APP_URL)
    _ = _app.port
except ValueError:
    uso("security.app_url não é um endereço válido (porta ou IPv6): %s" % sem_query(APP_URL))
if _app.scheme not in ("http", "https") or not _app.netloc:
    uso("security.app_url não é um endereço http(s): %s" % sem_query(APP_URL))
PERMITIDOS = [chave_host(_app.netloc, _app.scheme)]
if _app.port is None:          # http → https no mesmo host não é "fora da lista"
    PERMITIDOS += [(_app.hostname.lower(), "443"), (_app.hostname.lower(), "80")]
for d in (SEC.get("app_dominios") or "").split(","):
    d = d.strip().lower()
    if not d:
        continue
    if "/" in d:
        uso("security.app_dominios leva só host ou host:porta, separados por vírgula: %s" % d)
    if ":" in d:
        PERMITIDOS.append(tuple(d.rsplit(":", 1)))
    else:
        PERMITIDOS += [(d, "443"), (d, "80")]


def dominio_permitido(host):
    return host in PERMITIDOS


def alvo(url):
    try:
        p = urllib.parse.urlsplit(url)
        _ = p.port                 # porta inválida levanta ValueError aqui, não no meio da conferência
    except ValueError:
        return None
    return chave_host(p.netloc, p.scheme) if p.scheme in ("http", "https") and p.netloc else None


def juntar(base, rel):
    try:
        return urllib.parse.urljoin(base, rel)
    except ValueError:
        return ""


URL = op["--url"] or APP_URL
if alvo(URL) is None or not dominio_permitido(alvo(URL)):
    uso("a URL está fora dos domínios permitidos (security.app_url e security.app_dominios): %s" % sem_query(URL),
        "confira o endereço ou acrescente o domínio a security.app_dominios; nada foi pedido.")


# ── cliente HTTP passivo ───────────────────────────────────────────────────
ESTADO = {"n": 0, "sem_orcamento": 0, "fora": [], "banco": 0, "recusados": 0, "banco_teto": 0, "reserva": 0,
          "cortados": []}   # corpo maior que MAX_CORPO: julgado só pelo começo (F36S3, AT-002)


class Resposta:
    def __init__(self, url, status, cabecalhos, corpo):
        self.url, self.status, self.corpo = url, status, corpo
        self.cab = cabecalhos

    def um(self, nome):
        for k, v in self.cab:
            if k.lower() == nome:
                return v
        return None

    def todos(self, nome):
        return [v for k, v in self.cab if k.lower() == nome]

    def texto(self):
        return corpo_de(self.corpo)


def pedir(metodo, url, extra=None, rotulo=None):
    if metodo not in METODOS:
        raise RuntimeError("método fora do conjunto")
    host = alvo(url)
    if host is None:
        return None
    if not dominio_permitido(host):
        return None          # nunca sai da lista
    if ESTADO["n"] >= TETO:
        ESTADO["sem_orcamento"] += 1
        return None
    ESTADO["n"] += 1
    p = urllib.parse.urlsplit(url)
    caminho = urllib.parse.quote(p.path or "/", safe="/%:@!$&'()*+,;=-._~") + ("?" + p.query if p.query else "")
    if p.scheme == "https":
        con = http.client.HTTPSConnection(p.hostname, p.port, timeout=ESPERA_S, context=ssl.create_default_context())
    else:
        con = http.client.HTTPConnection(p.hostname, p.port, timeout=ESPERA_S)
    try:
        cab = {"User-Agent": "sdd-seguranca-app/%s" % VERSAO, "Accept": "*/*"}
        cab.update(extra or {})
        con.request(metodo, caminho, headers=cab)
        r = con.getresponse()
        corpo = r.read(MAX_CORPO + 1) if metodo != "HEAD" else b""
        if len(corpo) > MAX_CORPO:     # um byte a mais diz que havia mais: a leitura foi parcial (F36S3, AT-002)
            corpo = corpo[:MAX_CORPO]
            nome = rotulo or sem_query(url)    # o caminho do banco traz o nome da tabela: sai só o rótulo (S3, R1@claude)
            if nome not in ESTADO["cortados"]:
                ESTADO["cortados"].append(nome)
        return Resposta(url, r.status, list(r.getheaders()), corpo)
    finally:
        con.close()


def seguir(url):
    """GET com redirecionamento à mão, só dentro da lista. Devolve a última resposta (ou None) e o erro."""
    atual = url
    for _ in range(MAX_REDIRECIONAMENTOS + 1):
        try:
            r = pedir("GET", atual)
        except (OSError, http.client.HTTPException, ValueError) as e:
            return None, "%s" % type(e).__name__
        if r is None:
            return None, "sem orçamento"
        loc = r.um("location")
        if r.status in (301, 302, 303, 307, 308) and loc:
            prox = juntar(atual, loc)
            if alvo(prox) is None or not dominio_permitido(alvo(prox)):
                ESTADO["fora"].append(prox)
                return r, None
            atual = prox
            continue
        return r, None
    return None, "redirecionamentos demais (mais de %d)" % MAX_REDIRECIONAMENTOS   # o 3xx não é a página (rodada 2, R4)


# ── sondas ─────────────────────────────────────────────────────────────────
ACHADOS = []          # (sonda, valor lido já escrito com escrever_valor)
CAB_PAGINA = {}       # os cabeçalhos da página, para a nota por presença
NAO_CONFERIDO = []
CHAVE = []


def marca(sid, lido):
    if sid not in SONDAS:
        uso("o script tem a regra %s, mas o catálogo não tem a linha dela em ## Sondas" % sid,
            "atualize o catálogo e o script juntos (o upgrade do pacote traz os dois).")
    ACHADOS.append((sid, lido))


NONCE_OU_HASH = re.compile(r"^'(nonce-[a-z0-9+/=_-]{8,}|sha(256|384|512)-[a-z0-9+/=_-]{20,})'$")   # já em minúsculas


def diretivas(csp):
    d = {}
    for parte in (csp or "").split(";"):
        partes = parte.strip().split()
        if partes:
            d.setdefault(partes[0].lower(), [x.lower() for x in partes[1:]])
    return d


# nome=valor com o valor token ou quoted-string inteiro, em toda diretiva, não só no max-age (revisão S3, R1@codex)
# uma diretiva lida a partir de uma posição, até o `;` seguinte ou o fim: o `;` dentro de aspas não corta (S3, R2)
DIRETIVA = re.compile(r"\s*([A-Za-z0-9!#$%&'*+.^_`|~-]+)\s*(?:=\s*([A-Za-z0-9!#$%&'*+.^_`|~-]+|\"(?:[^\"\\]|\\.)*\"))?\s*(?:;|\Z)")
REFERRER = ("no-referrer", "no-referrer-when-downgrade", "same-origin", "origin", "strict-origin",
            "origin-when-cross-origin", "strict-origin-when-cross-origin", "unsafe-url")


def idade_hsts(valor):
    """O max-age de um HSTS bem formado (RFC 6797, 6.1), ou None: diretiva repetida, max-age ausente ou com algo além
    de dígitos (com ou sem aspas fechadas) faz o navegador ignorar o cabeçalho inteiro (F36S3, AT-004)."""
    vistas, idade, s, pos = set(), None, valor or "", 0
    while pos < len(s):
        if s[pos] in " \t;":                       # diretiva vazia entre dois `;`
            pos += 1
            continue
        m = DIRETIVA.match(s, pos)
        if not m or m.group(1).lower() in vistas:
            return None
        pos = m.end()
        vistas.add(m.group(1).lower())
        if m.group(1).lower() == "includesubdomains" and m.group(2) is not None:
            return None                            # diretiva sem valor na RFC 6797, 6.1.2 (revisão S3, rodada 3, R1@codex)
        if m.group(1).lower() == "max-age":       # a diretiva, não x-max-age (rodada 3, R2)
            n = re.fullmatch(r'(\d+)|"(\d+)"', m.group(2) or "")
            if not n:
                return None
            digitos = (n.group(1) or n.group(2)).lstrip("0") or "0"
            # int() de mais de 4300 dígitos levanta ValueError no Python 3.11+ (rodada 4, R2@codex)
            idade = int(digitos) if len(digitos) <= 18 else 10 ** 18
    return idade


def julgar_cabecalhos(r):
    hsts = r.um("strict-transport-security")
    idade = idade_hsts(hsts)
    if idade is None or idade < HSTS_MIN:
        marca("A13-hsts", escrever_valor("texto", "Strict-Transport-Security: %s" % (hsts or "(ausente)")))
    csp = r.um("content-security-policy")
    d = diretivas(csp)
    script = d.get("script-src", d.get("default-src"))
    # script-src-elem e script-src-attr, quando existem, valem no lugar do script-src para <script> e para onclick=:
    # um script-src restrito não fecha o 'unsafe-inline' deles (F36S3, AT-003)
    inseguro = any(lista is not None and "'unsafe-inline'" in lista and not any(NONCE_OU_HASH.match(x) for x in lista)
                   for lista in (script, d.get("script-src-elem"), d.get("script-src-attr")))   # nonce vazio (rodada 4, R2)
    if not csp or script is None or inseguro:
        marca("A13-csp", escrever_valor("texto", "Content-Security-Policy: %s" % (csp or "(ausente)")))
    xfo = (r.um("x-frame-options") or "").strip().upper()
    if xfo not in ("DENY", "SAMEORIGIN") and "frame-ancestors" not in d:
        marca("A13-moldura", escrever_valor("texto", "X-Frame-Options: %s" % (xfo or "(ausente)")))
    nos = (r.um("x-content-type-options") or "").strip().lower()
    if nos != "nosniff":
        marca("A13-nosniff", escrever_valor("texto", "X-Content-Type-Options: %s" % (nos or "(ausente)")))
    ref = ", ".join(v.strip() for v in r.todos("referrer-policy")).strip()
    # vale o último valor conhecido; o navegador ignora o desconhecido, e sem nenhum conhecido é como ausente (F36S3, AT-005);
    # o valor é comparado como veio: `NO-REFERRER` não é um valor conhecido (revisão S3, rodada 3, R2@codex)
    politicas = [x.strip() for x in ref.split(",") if x.strip() in REFERRER]
    if not politicas or politicas[-1] in ("unsafe-url", "no-referrer-when-downgrade"):
        marca("A13-referrer", escrever_valor("texto", "Referrer-Policy: %s" % (ref or "(ausente)")))
    if not (r.um("permissions-policy") or "").strip():
        marca("A13-permissions", escrever_valor("texto", "Permissions-Policy: (ausente)"))
    if r.um("x-xss-protection") is not None:
        marca("A13-xss-obsoleto", escrever_valor("texto", "X-XSS-Protection: %s" % r.um("x-xss-protection")))
    for sid, nome in (("A13-coop", "cross-origin-opener-policy"), ("A13-coep", "cross-origin-embedder-policy"),
                      ("A13-corp", "cross-origin-resource-policy")):
        if r.um(nome) is None:
            marca(sid, escrever_valor("texto", "%s: (ausente)" % nome))
    if (r.um("access-control-allow-origin") or "").strip() == "*":
        marca("A14-estrela", escrever_valor("texto", "Access-Control-Allow-Origin: *"))
    for nome in ("server", "x-powered-by"):
        v = r.um(nome)
        if v and re.search(r"\d+\.\d+", v):
            marca("A15-versao", escrever_valor("texto", "%s: %s" % (nome, v)))
    for c in r.todos("set-cookie"):
        flags = [p.strip().split("=", 1)[0].lower() for p in c.split(";")[1:]]
        if "secure" not in flags or "httponly" not in flags:
            marca("A24-cookie", escrever_valor("cookie", c))


RASTRO = re.compile(r"Traceback \(most recent call last\)|\bat [\w$.<>]+ \([^)\n]*:\d+:\d+\)|Exception in thread|"
                    r"Stack trace:|SQLSTATE|syntax error at or near|\bORA-\d{5}\b|mysql_fetch|PG::|psycopg2", re.I)
# caminho do servidor só conta em resposta de erro: um app de página única cita node_modules/ no index.html (rodada 2, R5)
CAMINHO = re.compile(r"/usr/src/app/|/var/www/|/home/[\w.-]+/|[A-Za-z]:\\Users\\|node_modules/", re.I)


class Scripts(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.src = []

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            for k, v in attrs:
                if k == "src" and v:
                    self.src.append(v)


def expressao_s11():
    m = re.match(r"^re:`(.+)`$", FICHAS["S11"]["c"]["padrao"]) if "S11" in FICHAS else None
    return re.compile(m.group(1)) if m else None


def procurar_chave(texto, onde):
    s11 = expressao_s11()
    for m in (s11.finditer(texto) if s11 else []):
        CHAVE.append(m.group(0))
        tipo = "chave de serviço do banco " if papel(m.group(0)) == "servico" else ""
        marca("A11-js", "%s%s em %s" % (tipo, escrever_valor("chave", m.group(0)), escrever_valor("url", onde)))
        return


# ── S2: o banco visto de fora, com a chave pública que a página entrega ────
TEXTOS = []           # o texto da página e de cada JS lido
BANCO = {"base": None, "host": None, "chave": None, "fora": None, "achado": False, "outros": []}
BANCO_NC = []         # sondas do banco não conferidas, com o motivo
BANCO_INFO = []       # linhas da seção ## Banco (sem nome nenhum)
TELA = {}             # (sonda, texto do relatório) → texto do terminal, com os nomes
NOME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,62}$")   # só identificador vira pedido (S05, AT-023)
JWT = re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}")
SB = re.compile(r"\bsb_(?:publishable|secret)_[A-Za-z0-9_-]{10,}")
ENDERECO = (re.compile(r"createClient\(\s*[\"'`](https?://[^\"'`\s]+)[\"'`]"),
            re.compile(r"SUPABASE_URL[\"']?\s*[:=]\s*[\"'`](https?://[^\"'`\s]+)[\"'`]"),
            re.compile(r"https://[a-z0-9]{10,40}\.supabase\.(?:co|in)\b"))
SONDA_BANCO = ("A08-cadastro", "A03-funcao", "A04-bucket", "A01-tabela")
CADASTRO = re.compile(r"cadastr|sign[\s_-]?up|regist|criar[\s-]+conta|create[\s-]+account", re.I)


def papel(chave):
    if chave.startswith("sb_publishable_"):
        return "publica"
    if chave.startswith("sb_secret_"):
        return "servico"
    try:
        carga = json.loads(base64.urlsafe_b64decode(chave.split(".")[1] + "=="))
    except (ValueError, IndexError):
        return None
    if not isinstance(carga, dict):
        return None
    role = carga.get("role")
    if not isinstance(role, str):        # lista ou objeto no role não derruba a leitura (revisão S2 r2, R1@codex)
        return None
    return {"anon": "publica", "service_role": "servico"}.get(role)


def olhar_banco(texto, onde):
    """Endereço e chaves no texto já lido (nenhum pedido). A chave de serviço é incidente e nunca é usada."""
    publicas = []               # (posição, chave)
    s11 = expressao_s11()      # onde o S11 já achou a chave (ele casa só o começo do JWT): não vira 2º achado (r2, R2@claude)
    ja = {m.start() + m.group(0).find("eyJ") for m in (s11.finditer(texto) if s11 else [])
          if "eyJ" in m.group(0) and m.group(0) in CHAVE}    # só o que o S11 registrou (r4, R1@claude)
    for m in list(JWT.finditer(texto)) + list(SB.finditer(texto)):
        chave = m.group(0)
        tipo = papel(chave)
        if tipo == "servico" and chave not in CHAVE and m.start() not in ja:
            CHAVE.append(chave)
            marca("A11-js", "chave de serviço do banco %s em %s" % (escrever_valor("chave", chave), escrever_valor("url", onde)))
        elif tipo == "publica":
            publicas.append((m.start(), chave))
            if not BANCO["chave"]:
                BANCO["chave"] = chave
    # um marco por chamada: no *.supabase.co, createClient( e o endereço dentro dele casam duas formas (rodada 4, R1@codex)
    marcos = sorted({x.span() for f in ENDERECO for x in f.finditer(texto)})
    for forma in ENDERECO:
        for m in forma.finditer(texto):
            url = m.group(1) if forma.groups else m.group(0)
            a = alvo(url)
            if a is None:
                continue
            p = urllib.parse.urlsplit(url)
            if BANCO["base"]:
                if p.netloc != BANCO["host"] and p.netloc not in BANCO["outros"]:
                    BANCO["outros"].append(p.netloc)   # os outros vão para não conferido (Decision 1; r2, R3@codex)
                continue
            if dominio_permitido(a):        # vale o primeiro dentro da lista, mesmo depois de um de fora (revisão S2, R3@codex)
                BANCO["base"], BANCO["host"] = "%s://%s" % (p.scheme, p.netloc), p.netloc
                if publicas:                # a chave do próprio cliente (r2, r3 e r4, R2@codex)
                    prox = min([i for i, f in marcos if i >= m.end()] or [len(texto)])
                    ante = max([f for i, f in marcos if f <= m.start()] or [-1])
                    dentro = [c for pos, c in sorted(publicas) if m.start() < pos < prox]
                    antes = [c for pos, c in sorted(publicas) if ante < pos < m.start()]
                    if dentro or antes:
                        BANCO["chave"] = dentro[0] if dentro else antes[-1]
                if BANCO["fora"]:
                    BANCO["outros"].append(BANCO["fora"])
            elif not BANCO["fora"]:
                BANCO["fora"] = p.netloc
    BANCO["achado"] = bool(BANCO["chave"] and (BANCO["base"] or BANCO["fora"]))


def olhar_seguro(texto, onde):
    """A descoberta do banco nunca troca um incidente já achado por inconclusivo (r4, R1@codex)."""
    try:
        olhar_banco(texto, onde)
    except Exception as e:
        BANCO["erro"] = type(e).__name__


def pedir_banco(metodo, caminho, extra=None):
    """O único caminho até o banco: só GET e HEAD, nunca /rpc/, sem seguir 3xx (LM-057), no máximo TETO_BANCO."""
    if metodo not in ("GET", "HEAD"):
        raise RuntimeError("método fora do conjunto do banco")
    if "/rpc/" in caminho:
        raise RuntimeError("o script nunca chama função do banco")
    if ESTADO["banco"] >= TETO_BANCO:
        ESTADO["banco_teto"] += 1
        return None
    ESTADO["banco"] += 1
    cab = {"apikey": BANCO["chave"], "Authorization": "Bearer " + BANCO["chave"], "Accept": "application/json"}
    cab.update(extra or {})
    try:
        return pedir(metodo, BANCO["base"] + caminho, cab, rotulo="uma resposta do banco")
    except (OSError, http.client.HTTPException, ValueError):
        return None


def json_de(r):
    if r is None or r.status != 200:
        return None
    try:
        return json.loads(r.texto())
    except ValueError:
        return None


def validos(nomes):
    vistos = []
    for nome in nomes:
        if not NOME.fullmatch(nome):     # match + $ aceitaria "nome\n" (revisão S2, R4@codex)
            ESTADO["recusados"] += 1
            continue
        if nome not in vistos:
            vistos.append(nome)
    return vistos


def sonda_bucket(b):
    """'publico', 'privado' ou None (não conferido). O código "not_found" vem nos dois casos; só a mensagem distingue."""
    for _ in range(REPETE_BUCKET):
        r = pedir_banco("GET", "/storage/v1/object/public/%s/sdd-seguranca-app-sonda" % b)
        if r is None:
            return None
        texto = r.texto()
        if r.status == 200:
            return "publico"
        if r.status not in (400, 404):          # 3xx ou 5xx, mesmo com a mensagem do storage (r4, R4@codex)
            return None
        if "Bucket not found" in texto:
            return "privado"
        if "Object not found" not in texto:
            return None
    return "publico"


def marca_banco(sid, nomes, coisa):
    arquivo = escrever_valor("texto", "%d %s" % (len(nomes), coisa))
    tela = "%d %s: %s" % (len(nomes), coisa, ", ".join(nomes))   # nomes já validados; inteira no terminal (r2, R4@claude)
    for forma in (JWT, SB):     # um nome com forma de chave sai mascarado também no terminal (r3, R1@codex)
        tela = forma.sub(lambda m: mascarar(m.group(0)), tela)
    # com --nomes, a lista inteira e escapada: os nomes são identificadores e o teto do banco limita a conta (r3, R2@claude)
    lido = em_codigo(limpar_md(tela)) if op["--nomes"] else arquivo
    marca(sid, lido)
    TELA[(sid, lido)] = tela


def conferir_banco():
    js = "\n".join(TEXTOS)
    # 1. configuração de login
    conf = json_de(pedir_banco("GET", "/auth/v1/settings"))
    if not isinstance(conf, dict):
        BANCO_NC.append(("A08-cadastro", "a configuração de login não respondeu"))
    elif conf.get("disable_signup") is not False:
        pass                                     # cadastro fechado (ou não informado como aberto)
    elif isinstance(conf.get("external"), dict) and conf["external"].get("email") is False:
        pass                                     # sem login por e-mail, não há cadastro por e-mail (r2, R6@claude)
    elif conf.get("mailer_autoconfirm") is True:
        marca("A08-cadastro", escrever_valor("texto", "cadastro aberto, sem convite e sem confirmação de e-mail"))
    elif conf.get("mailer_autoconfirm") is False:
        marca("A08-aberto", escrever_valor("texto", "cadastro aberto, com confirmação de e-mail"))
    else:                                        # sem o campo, nada se afirma sobre a confirmação (r2, R4@codex)
        marca("A08-aberto", escrever_valor("texto", "cadastro aberto; a configuração não diz se o e-mail é confirmado"))
        BANCO_NC.append(("A08-cadastro", "a configuração de login não diz se o e-mail é confirmado"))
    # 2. a lista que o banco publica na raiz
    raiz = json_de(pedir_banco("GET", "/rest/v1/"))
    caminhos = raiz.get("paths") if isinstance(raiz, dict) else None
    tabelas, funcoes = [], []
    if isinstance(caminhos, dict):
        for k in caminhos:
            if k.startswith("/rpc/"):
                funcoes.append(k[len("/rpc/"):])
            elif k.startswith("/") and len(k) > 1:
                tabelas.append(k[1:])
        BANCO_INFO.append("lista da raiz: aberta")
    else:
        BANCO_NC.append(("A03-funcao", "a lista da raiz está fechada: cobertura parcial (tabelas e buckets pelo JS)"))
        BANCO_INFO.append("lista da raiz: fechada (cobertura parcial)")
    funcoes = validos(funcoes)
    if funcoes:
        marca_banco("A03-funcao", funcoes, "função(ões) que a chave pública executa")
    # nomes do JS
    buckets = re.findall(r"\.storage\s*\.from\(\s*[\"'`]([^\"'`]{1,100})[\"'`]", js) + \
        re.findall(r"/storage/v1/object/public/([^/\"'`?#\s]{1,100})/", js)
    buckets = validos(buckets)
    # tabela é o .from( que não vem de .storage: pelo contexto da chamada, não pelo nome (revisão D1, R4)
    do_js = [m.group(1) for m in re.finditer(r"\.from\(\s*[\"'`]([^\"'`]{1,100})[\"'`]\s*\)", js)
             if not re.search(r"storage\s*$", js[max(0, m.start() - 20):m.start()])]
    tabelas = validos(tabelas + do_js)
    # 3. buckets: um arquivo que não existe distingue público ("Object not found") de privado ("Bucket not found")
    # o storage às vezes responde "Object not found" a um bucket privado (medido no Supabase local: 9 de 60);
    # "Bucket not found" é prova de privado, e público só com REPETE_BUCKET respostas seguidas de "Object not found"
    publicos, conferidos = [], 0
    for b in buckets:
        veredito = sonda_bucket(b)
        if veredito is None:
            continue                # 3xx, 5xx, corpo estranho ou sem orçamento: não conferido (revisão S2, R2@codex)
        conferidos += 1
        if veredito == "publico":
            publicos.append(b)
    if publicos:
        marca_banco("A04-bucket", publicos, "bucket(s) público(s)")
    # 4. tabelas: HEAD com contagem; o corpo nunca vem
    abertas, vazias, lidas = [], 0, 0
    for t in tabelas:
        r = pedir_banco("HEAD", "/rest/v1/%s?select=*" % t, {"Prefer": "count=exact"})
        m = re.search(r"/(\d+)\s*$", r.um("content-range") or "") if r is not None else None
        if r is not None and r.status in (200, 206) and m:
            lidas += 1
            if int(m.group(1)) > 0:
                abertas.append(t)
            else:
                vazias += 1
        elif r is not None and r.status in (401, 403, 404):
            lidas += 1              # recusada: protegida (revisão S2, R2@codex: sem contagem não é "vazia")
            vazias += 1
    if abertas:
        marca_banco("A01-tabela", abertas, "tabela(s) legível(is) com a chave pública")
    if len(tabelas) - lidas:     # tabela e bucket, cada um na sua sonda (r2, R5@claude)
        BANCO_NC.append(("A01-tabela", "%d tabela(s) sem resposta reconhecível ou sem orçamento" % (len(tabelas) - lidas)))
    if len(buckets) - conferidos:
        BANCO_NC.append(("A04-bucket", "%d bucket(s) sem resposta reconhecível ou sem orçamento" % (len(buckets) - conferidos)))
    BANCO_INFO.append("tabelas conferidas: %d (vazias ou protegidas: %d) · buckets conferidos: %d" % (lidas, vazias, conferidos))
    if ESTADO["recusados"]:
        BANCO_INFO.append("nomes recusados (fora de letra, número e _): %d" % ESTADO["recusados"])


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self._href = [], None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            if self._href and CADASTRO.search(self._href):
                self.links.append(self._href)

    def handle_data(self, data):
        if self._href and CADASTRO.search(data) and self._href not in self.links:
            self.links.append(self._href)

    def handle_endtag(self, tag):
        if tag == "a":
            self._href = None


def cadastro_web(pagina):
    """Sem Supabase: um GET no link de cadastro que a página aponta (dentro da lista); só informativo."""
    leitor = Links()
    try:
        leitor.feed(pagina.texto())
    except Exception:
        return
    if ESTADO["n"] >= TETO:      # sem orçamento, não pede: a S1 sem Supabase fica como era (r2, R3@claude)
        return
    for href in leitor.links[:1]:
        u = juntar(pagina.url, href)
        if alvo(u) is None or not dominio_permitido(alvo(u)):
            continue
        antes = (len(ESTADO["fora"]), ESTADO["sem_orcamento"], len(ESTADO["cortados"]))
        r, _ = seguir(u)
        # só informativo: um redirecionamento para fora, o teto ou o corte de 512 KiB aqui não deixam a S1 parcial
        # (r3, R1@claude; rodada 4, R1@claude)
        del ESTADO["fora"][antes[0]:]
        ESTADO["sem_orcamento"] = antes[1]
        del ESTADO["cortados"][antes[2]:]
        if r is not None and r.status == 200 and re.search(r"<input[^>]+type\s*=\s*[\"']?password", r.texto(), re.I):
            marca("A08-aberto", "a página aponta um formulário de cadastro com senha: %s" % escrever_valor("url", u))


def banco(pagina):
    if BANCO.get("erro"):
        for sid in SONDA_BANCO:
            BANCO_NC.append((sid, "erro interno na descoberta do banco (%s)" % BANCO["erro"]))
    if not BANCO["achado"]:
        BANCO_INFO.append("Supabase não achado na página (endereço e chave pública)")
        cadastro_web(pagina)
        return
    if BANCO["fora"] and not BANCO["base"]:
        host = escrever_valor("texto", BANCO["fora"])
        BANCO_INFO.append("banco %s fora dos domínios permitidos: nada foi pedido a ele" % host)
        for sid in SONDA_BANCO:
            BANCO_NC.append((sid, "o banco está fora da lista; acrescente %s a security.app_dominios" % host))
        return
    BANCO_INFO.insert(0, "banco: %s · chave pública %s" % (escrever_valor("texto", BANCO["host"]),
                                                          escrever_valor("chave", BANCO["chave"])))
    if BANCO["outros"]:          # vale o primeiro dentro da lista; os outros ficam como não conferidos (Decision 1)
        BANCO_NC.append(("A01-tabela", "outro(s) banco(s) na página, não conferido(s): %s"
                         % escrever_valor("texto", ", ".join(BANCO["outros"]))))
    try:
        conferir_banco()
    except Exception as e:       # o bloco do banco nunca derruba a conferência da S1
        for sid in SONDA_BANCO:   # todas as sondas do banco, não só a de tabela (revisão S2, R5@claude)
            BANCO_NC.append((sid, "erro interno no bloco do banco (%s)" % type(e).__name__))
    BANCO_INFO.append("pedidos ao banco: %d de %d" % (ESTADO["banco"], TETO_BANCO))


def conferir(url):
    pagina, erro = seguir(url)
    if pagina is None:
        return "a página não respondeu (%s)" % (erro or "sem resposta")
    if pagina.status >= 400:
        return "a página respondeu %d: o que ela serve não é o app (rodada 4, R1@claude)" % pagina.status
    if pagina.status in (301, 302, 303, 307, 308) and ESTADO["fora"]:
        # o 3xx não é a página: julgá-lo inventaria achados (revisão do código, R1@claude)
        return "a página redireciona para fora dos domínios permitidos, não lido: %s" % escrever_valor("url", ESTADO["fora"][-1])
    CAB_PAGINA.update({k.lower(): v for k, v in pagina.cab})
    julgar_cabecalhos(pagina)
    base = pagina.url
    procurar_chave(pagina.texto(), base)
    TEXTOS.append(pagina.texto())
    olhar_seguro(pagina.texto(), base)
    try:
        r = pedir("GET", juntar(base, ROTA_INEXISTENTE))
        # só resposta de erro: um app de página única devolve o index.html com 200 (revisão do código, R5@claude)
        if r is not None and (RASTRO.search(r.texto()) or (r.status >= 400 and CAMINHO.search(r.texto()))):
            marca("A15-rastro", escrever_valor("texto", "rota inexistente %d: rastro de pilha, SQL ou caminho" % r.status))
    except (OSError, http.client.HTTPException, ValueError):
        NAO_CONFERIDO.append("A15-rastro")
    for sid, caminho, forma in (("A23-env", "/.env", re.compile(r"(?m)^\s*[A-Z_][A-Z0-9_]*\s*=")),
                                ("A23-git", "/.git/HEAD", re.compile(r"^(ref: refs/|[0-9a-f]{40})"))):
        try:
            r, erro_s = seguir(juntar(base, caminho))   # o destino de um redirecionamento na lista também conta (r4, R3)
            if r is None and erro_s != "sem orçamento":    # sem resposta não é "sem achado" (F36S3, AT-006)
                NAO_CONFERIDO.append(sid)
            if r is not None and r.status == 200 and not r.texto().lstrip().startswith("<") and forma.search(r.texto()):
                marca(sid, "%s respondeu 200 com %s" % (caminho, escrever_valor("arquivo", r.corpo)))
        except (OSError, http.client.HTTPException, ValueError):
            NAO_CONFERIDO.append(sid)
    # o reflexo pode vir só no OPTIONS (pré-voo) ou só no GET (revisão do código, R3@codex)
    for metodo, extra in (("OPTIONS", {"Origin": ORIGEM_FALSA, "Access-Control-Request-Method": "GET"}),
                          ("GET", {"Origin": ORIGEM_FALSA})):
        try:
            r = pedir(metodo, base, extra)
        except (OSError, http.client.HTTPException, ValueError):
            NAO_CONFERIDO.append("A14-reflexo")
            continue
        if r is not None and (r.um("access-control-allow-origin") or "").strip() == ORIGEM_FALSA and \
                (r.um("access-control-allow-credentials") or "").strip().lower() == "true":
            marca("A14-reflexo", escrever_valor("texto", "Origin falso refletido com credenciais (%s)" % metodo))
            break
    leitor = Scripts()
    try:
        leitor.feed(pagina.texto())
    except Exception:          # HTML quebrado não para a conferência
        pass
    js = [u for u in (juntar(base, s) for s in leitor.src) if u]
    dentro = [u for u in js if alvo(u) is not None and dominio_permitido(alvo(u))]
    ESTADO["fora"] += [u for u in js if u not in dentro]
    for u in dentro[:MAX_MAPAS]:          # o .map dos primeiros JS, não só do 1º (rodada 2, R4)
        try:
            r, erro_s = seguir(sem_query(u) + ".map")
            if r is None and erro_s != "sem orçamento":    # F36S3, AT-006; o endereço diz qual .map (S3, R1@codex)
                NAO_CONFERIDO.append("A15-map %s" % escrever_valor("url", sem_query(u) + ".map"))
            if r is not None and r.status == 200 and re.search(r'"mappings"\s*:', r.texto()):
                marca("A15-map", "%s responde 200" % escrever_valor("url", sem_query(u) + ".map"))
                break
        except (OSError, http.client.HTTPException, ValueError):
            NAO_CONFERIDO.append("A15-map")
    for u in dentro:
        if BANCO["base"] and BANCO["chave"] and ESTADO["n"] >= TETO - TETO_BANCO:
            ESTADO["reserva"] += 1            # com o banco achado (endereço e chave), sobra orçamento para ele (S2; R3@claude)
            continue
        # redirecionamento seguido dentro da lista: a chave pode estar no destino (revisão do código, R1@codex)
        r, erro_js = seguir(u)
        if (r is None and erro_js != "sem orçamento") or (r is not None and r.status != 200):
            NAO_CONFERIDO.append("A11-js")    # JS que não veio (erro ou 3xx sem fim) não foi lido (r4, R3@codex)
        if r is not None and r.status == 200:
            procurar_chave(r.texto(), r.url)
            TEXTOS.append(r.texto())
            olhar_seguro(r.texto(), r.url)
    banco(pagina)
    return None


def presenca(r_cab):
    n = sum(1 for nome in SEIS if nome in r_cab)
    return {6: "A", 5: "B", 4: "C", 3: "D"}.get(n, "F")


def nota(achados):
    """(letra, motivo): a escada de sempre; o motivo diz o degrau que casou e as sondas que contaram (F36S5, AT-004)."""
    por = {"alta": [], "media": [], "baixa": []}
    for s, _ in achados:
        if SONDAS[s]["tipo"] == "achado":
            por[FICHAS[SONDAS[s]["ficha"]]["c"]["gravidade"]].append(s)
    altos, medios, baixos = (sorted(set(por[g])) for g in ("alta", "media", "baixa"))
    na, nm, nb = len(por["alta"]), len(por["media"]), len(por["baixa"])
    lista = lambda ids: ", ".join(ids)
    if CHAVE:
        return "F", "chave secreta servida a qualquer visitante (A11-js)"
    if na >= 2:
        return "F", "%d achados de gravidade alta: %s" % (na, lista(altos))
    if na == 1:
        return "D", "1 achado de gravidade alta: %s" % lista(altos)
    if nm >= 4:
        return "D", "%d achados de gravidade média: %s" % (nm, lista(medios))
    if nm in (2, 3):
        return "C", "%d achados de gravidade média: %s" % (nm, lista(medios))
    if nm == 1 and nb >= 1:
        return "C", "1 achado de gravidade média e %d de gravidade baixa: %s" % (nb, lista(medios + baixos))
    if nb >= 3:
        return "C", "%d achados de gravidade baixa: %s" % (nb, lista(baixos))
    if nm == 1:
        return "B", "1 achado de gravidade média: %s" % lista(medios)
    if nb in (1, 2):
        return "B", "%d achado(s) de gravidade baixa: %s" % (nb, lista(baixos))
    limpa = sorted({s for s, _ in achados if SONDAS[s]["tipo"] == "limpeza"})
    if limpa:
        return "A", "nenhum achado, só limpeza: %s" % lista(limpa)
    return "A+", "nenhum achado nem limpeza"


# ── rodada anterior (F36S5): o relatório de outra rodada é dado não confiável ─
ID_SONDA = re.compile(r"^A\d\d-[a-z0-9-]+$")
MAX_ANTERIORES = 200
MAX_ANTERIOR = 256 * 1024


def sem_conferir():
    """As sondas que esta rodada não conferiu por inteiro; "*" = qualquer uma (faltou orçamento)."""
    if ESTADO["sem_orcamento"]:
        return "*"
    nc = {x.split(" ", 1)[0] for x in NAO_CONFERIDO} | {sid for sid, _ in BANCO_NC}
    if ESTADO["reserva"] or ESTADO["fora"] or ESTADO["cortados"]:
        nc |= {"A11-js", "A15-map"}
    if ESTADO["banco_teto"]:
        nc |= {"A01-tabela", "A03-funcao", "A04-bucket", "A08-cadastro"}
    return {s for s in nc if s in SONDAS}


def ids_lista(texto):
    if texto.strip() == "*":
        return "*"
    return {x for x in (p.strip() for p in texto.split(",")) if ID_SONDA.match(x) and x in SONDAS}


def sem_atalho(arq):
    """Nenhum atalho (symlink) no caminho, do arquivo até a raiz do projeto (R2@codex, rodada 1)."""
    a, raiz = os.path.abspath(arq), os.path.abspath(RAIZ)
    try:
        dentro = os.path.commonpath([a, raiz]) == raiz
    except ValueError:            # outro disco no Windows
        dentro = False
    if not dentro:                # fora do projeto, o caminho acima não é conferível: nunca vale (rodada 2, R1@codex)
        return False
    while a != raiz:
        if os.path.islink(a):
            return False
        a = os.path.dirname(a)
    return True


def chave_url(u):
    """O endereço para achar a rodada anterior: esquema e host sem diferença de maiúsculas, o caminho exato (/App e
    /app são páginas diferentes) — F39, AT-005. O que vem antes do esquema (a marca de código) vai junto."""
    m = re.match(r"([^A-Za-z]*[A-Za-z][A-Za-z0-9+.-]*://)([^/?#\s`@]*@)?([^/?#\s`]*)(.*)", u, re.S)
    if not m:
        return u
    return m.group(1).lower() + (m.group(2) or "") + m.group(3).lower() + m.group(4)   # usuário e senha como estão


def ler_anterior(arq, url_escrita):
    """Um relatório anterior aceito, ou None. Só sai dele: data, commit e ids de sonda conhecida (S17, S12)."""
    try:
        if not sem_atalho(arq) or not os.path.isfile(arq):
            return None
        if os.path.getsize(arq) > MAX_ANTERIOR:
            return None
        texto = open(arq, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    linhas = texto.splitlines()
    campo = lambda nome: next((ln[len(nome) + 2:] for ln in linhas if ln.startswith(nome + ": ")), None)
    if campo("resultado") not in COM_NOTA:
        return None
    m = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) · commit: ([0-9A-Za-z]{1,12}|-) · seguranca-app [0-9.]{1,12}",
                     campo("data") or "")
    u = campo("url") or ""
    if not m or chave_url(u.split(" · requisições:", 1)[0]) != chave_url(url_escrita):   # N1 da revisão D1; F39
        return None
    limite = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    if m.group(1) > limite:
        return None       # data no futuro nunca vira "a anterior" para sempre (R2 da revisão D1)
    ant = {"data": m.group(1), "commit": m.group(2), "arquivo": arq}
    n = re.match(r"^(A\+|A|B|C|D|F)(?: \(parcial\))? · ", campo("nota") or "")   # F36S6: a nota anterior, por expressão
    ant["nota"] = n.group(1) if n else None
    c = re.fullmatch(r"v1 · achados=([^·]*) · limpeza=([^·]*) · sem-conferir=([^·]*)", campo("conferencia") or "")
    if c:
        ant["achados"], ant["limpeza"], ant["nc"] = ids_lista(c.group(1)), ids_lista(c.group(2)), ids_lista(c.group(3))
        if "*" in (ant["achados"], ant["limpeza"]):
            return None
        ant["antigo"] = False
    else:          # relatório de antes da 1.3.0: só os títulos dos achados; o não conferido é desconhecido
        ant["achados"] = {m2.group(1) for m2 in (re.match(r"^### S\d\d · (A\d\d-[a-z0-9-]+) — ", ln) for ln in linhas)
                          if m2 and m2.group(1) in SONDAS}
        ant["limpeza"], ant["nc"], ant["antigo"] = set(), "*", True
    return ant


def anterior(url_escrita, destino):
    pasta = os.path.join(RAIZ, "sdd", "reports", "evidence")
    try:
        nomes = os.listdir(pasta) if os.path.isdir(pasta) and not os.path.islink(pasta) else []
    except OSError:
        nomes = []
    proprios = [destino, os.path.join(os.path.dirname(os.path.abspath(destino)), GUARDA)] if destino else []
    outros = []
    for n in nomes:
        for nome in ("APP_PUBLICADO.md", GUARDA):
            arq = os.path.join(pasta, n, nome)
            try:
                outros.append((os.stat(arq).st_mtime, arq))
            except OSError:
                pass
    vistos = {os.path.abspath(a) for a in proprios}
    # os desta rodada primeiro, depois os mais novos pelo relógio do arquivo: o teto não corta o recente (R3, D1)
    arquivos = proprios + [a for _, a in sorted(outros, reverse=True) if os.path.abspath(a) not in vistos]
    melhor = None
    for arq in arquivos[:MAX_ANTERIORES]:
        ant = ler_anterior(arq, url_escrita)
        if ant and (melhor is None or ant["data"] > melhor["data"]):
            melhor = ant
    return melhor


def comparar(ant, achados_ids, limpeza_ids, nc_atual):
    """[(categoria, sid)]: novo · resolvido · continua · sem comparação (AT-005, AT-006)."""
    antes, agora = ant["achados"] | ant["limpeza"], achados_ids | limpeza_ids
    if ant["antigo"]:
        agora = set(achados_ids)      # o formato antigo só tem os títulos dos achados (R4 da revisão D1)
    nc_antes = ant["nc"]
    linhas = []
    for sid in sorted(antes | agora, key=lambda s: (SONDAS[s]["ficha"], s)):
        if sid in antes and sid in agora:
            cat = "continua"
        elif sid in agora:
            cat = "sem comparação" if (not ant["antigo"] and (nc_antes == "*" or sid in nc_antes)) else "novo"
        else:
            cat = "resolvido"
            if sid in nc_atual or nc_atual == "*":
                cat = "sem comparação"
        linhas.append((cat, sid))
    return linhas


def linha_comparacao(ant, compara, erro):
    """A linha de máquina da comparação (F36S6, AT-009): a rodada semanal lê só ela, nunca a prosa."""
    if erro or not ant:       # sem anterior (ou sem comparação), todo achado conta como novo
        novos = sorted(s for s in ACHADOS_IDS)
    else:
        novos = sorted(s for c, s in compara if c == "novo" and SONDAS[s]["tipo"] == "achado")
    g = {"alta": 0, "media": 0, "baixa": 0}
    for s in novos:
        g[FICHAS[SONDAS[s]["ficha"]]["c"]["gravidade"]] += 1
    data = "erro" if erro else (ant["data"] if ant else "-")
    nota_ant = (ant.get("nota") or "-") if ant and not erro else "-"
    return "comparacao: v1 · anterior=%s · nota-anterior=%s · novos=%s · novos-gravidade=alta:%d,media:%d,baixa:%d" % (
        data, nota_ant, ",".join(novos) or "-", g["alta"], g["media"], g["baixa"])


def texto_catalogo(texto):
    return limpar_md(texto).strip()


# ── rodada ─────────────────────────────────────────────────────────────────
try:
    erro = conferir(URL)
except Exception as e:        # nenhuma exceção sai como 1 (ACHADOS): a rodada fica inconclusiva e registrada
    erro = "erro interno do script (%s)" % type(e).__name__
if erro:
    destino = grava(cabecalho("INCONCLUSIVO", ["motivo: %s" % erro,
                                               "url: %s" % escrever_valor("url", URL),
                                               "requisições: %d de %d" % (ESTADO["n"], TETO)]))
    print("⚠️ %s: conferência inconclusiva, sem nota." % erro)
    if destino:
        print("relatório: %s" % os.path.relpath(destino, RAIZ))
    fim(3, "INCONCLUSIVO", "confira se o app está no ar (o smoke diz); a ficha registra a conferência como inconclusiva.")

achados = [a for a in ACHADOS if SONDAS[a[0]]["tipo"] == "achado"]
limpeza = [a for a in ACHADOS if SONDAS[a[0]]["tipo"] == "limpeza"]
info = [a for a in ACHADOS if SONDAS[a[0]]["tipo"] == "informativo"]
NOTA, MOTIVO = nota(ACHADOS)
PRESENCA = presenca(CAB_PAGINA)
parcial = " (parcial)" if NAO_CONFERIDO or ESTADO["sem_orcamento"] or ESTADO["reserva"] or ESTADO["banco_teto"] \
    or ESTADO["fora"] or BANCO_NC or ESTADO["cortados"] else ""   # JS não lido (rodada 3, R4); corpo cortado (F36S3)
resultado = "CHAVE EXPOSTA" if CHAVE else ("ACHADOS" if achados else "SEM ACHADO")
ordem = sorted(achados, key=lambda a: (GRAV[FICHAS[SONDAS[a[0]]["ficha"]]["c"]["gravidade"]], SONDAS[a[0]]["ficha"], a[0]))
URL_ESCRITA = escrever_valor("url", URL)
NC_ATUAL = sem_conferir()
ACHADOS_IDS = {s for s, _ in achados}
LIMPEZA_IDS = {s for s, _ in limpeza}
lista_ids = lambda ids: ",".join(sorted(ids)) or "-"
por_que = MOTIVO + (" · vale só para o que foi conferido (rodada parcial: veja o verde enganoso)" if parcial else "")
try:
    ANTERIOR = anterior(URL_ESCRITA, caminho_relatorio())
    COMPARA = comparar(ANTERIOR, ACHADOS_IDS, LIMPEZA_IDS, NC_ATUAL) if ANTERIOR else None
    ERRO_COMPARA = None
except Exception as e:        # a comparação nunca muda a nota nem a saída
    ANTERIOR, COMPARA, ERRO_COMPARA = None, None, type(e).__name__

L = cabecalho(resultado, [
    "url: %s · requisições: %d de %d" % (URL_ESCRITA, ESTADO["n"], TETO),
    "nota: %s%s · por presença (o que um verificador público de cabeçalhos daria): %s" % (NOTA, parcial, PRESENCA),
    "por que esta nota: %s — %s" % (NOTA, por_que),
    "conferencia: v1 · achados=%s · limpeza=%s · sem-conferir=%s" % (
        lista_ids(ACHADOS_IDS), lista_ids(LIMPEZA_IDS), NC_ATUAL if NC_ATUAL == "*" else lista_ids(NC_ATUAL)),
    linha_comparacao(ANTERIOR, COMPARA, ERRO_COMPARA),
    "", "A nossa nota julga o **valor** de cada cabeçalho; a nota por presença só conta se os 6 cabeçalhos existem.",
    "Escada (a primeira que casa vale): F chave no JS ou 2+ altos · D 1 alto ou 4+ médios · C 2–3 médios, 1 médio + "
    "baixos, ou 3+ baixos · B 1 médio ou 1–2 baixos · A só limpeza · A+ nada. Informativos não mudam a nota.", ""])

# Verde enganoso (F36S5, AT-003): o que a nota não diz, antes de qualquer achado
L += ["## Verde enganoso", "", "Uma nota boa vale só para o que foi conferido. Leia isto antes de comemorar.", "",
      "### Não conferido nesta rodada", ""]
nc = ["- %s: a sonda não teve resposta" % s for s in dict.fromkeys(NAO_CONFERIDO)]   # uma vez por sonda
nc += ["- %s: %s" % (sid, motivo) for sid, motivo in BANCO_NC]
if ESTADO["sem_orcamento"]:
    nc.append("- %d pedido(s) não feitos: teto de %d requisições atingido" % (ESTADO["sem_orcamento"], TETO))
if ESTADO["reserva"]:
    nc.append("- %d JS não lido(s): os últimos %d pedidos ficam para o banco" % (ESTADO["reserva"], TETO_BANCO))
if ESTADO["banco_teto"]:
    nc.append("- %d pedido(s) ao banco não feitos: teto de %d do banco atingido" % (ESTADO["banco_teto"], TETO_BANCO))
nc += ["- fora dos domínios permitidos, não lido: %s" % escrever_valor("url", u) for u in ESTADO["fora"]]
nc += ["- maior que %d KiB, lido só o começo: %s" % (MAX_CORPO // 1024, escrever_valor("url", u)) for u in ESTADO["cortados"]]
L += nc or ["- Nada ficou sem conferir: todas as sondas tiveram resposta."]
L += ["", "### O que esta conferência nunca olha", ""] + ["- %s" % texto_catalogo(x) for x in LIMITES]
enganosos = [(sid, SONDAS[sid]["enganoso"]) for sid, _ in ordem if SONDAS[sid]["enganoso"] not in ("", "—")]
if enganosos:
    L += ["", "### Um verificador por presença aprovaria", ""]
    L += ["- %s: %s; aqui é achado." % (sid, e) for sid, e in enganosos]

# Comparação com a rodada anterior (F36S5, AT-005 a AT-007)
L += ["", "## Comparação com a rodada anterior", ""]
if ERRO_COMPARA:
    L += ["Comparação não feita (erro interno: %s); a nota e o resultado não mudam." % ERRO_COMPARA]
    RESUMO_COMPARA = "comparação não feita (erro interno)"
elif not ANTERIOR:
    L += ["Primeira rodada para este endereço: nada para comparar."]
    RESUMO_COMPARA = "primeira rodada para este endereço: nada para comparar"
else:
    L += ["Rodada anterior: %s · commit %s." % (ANTERIOR["data"], ANTERIOR["commit"]), ""]
    if ANTERIOR["antigo"]:
        L += ["- A rodada anterior é de uma versão que não registrava o que ficou sem conferir; um \"novo\" pode ser "
              "só algo que ela não conferiu.", ""]
    L += ["- **%s** · %s · %s — %s" % (cat, SONDAS[sid]["ficha"], sid, FICHAS[SONDAS[sid]["ficha"]]["falha"])
          for cat, sid in COMPARA] or ["- Nada mudou: nenhum achado nem limpeza nas duas rodadas."]
    conta = lambda c: sum(1 for cat, _ in COMPARA if cat == c)
    RESUMO_COMPARA = "desde a rodada anterior (%s): %d novo(s) · %d resolvido(s) · %d continua · %d sem comparação" % (
        ANTERIOR["data"], conta("novo"), conta("resolvido"), conta("continua"), conta("sem comparação"))
    L += ["", RESUMO_COMPARA[0].upper() + RESUMO_COMPARA[1:] + "."]

L += ["", "## Banco", ""] + ["- %s" % x for x in BANCO_INFO] + [""]
L.append("## Achados (%d)" % len(ordem))
L.append("")
if not ordem:
    L += ["Nenhum.", ""]
for sid, lido in ordem:      # 4 linhas, todas do catálogo (F36S5, AT-001)
    s, f = SONDAS[sid], FICHAS[SONDAS[sid]["ficha"]]
    L += ["### %s · %s — %s (gravidade %s)" % (s["ficha"], sid, f["falha"], f["c"]["gravidade"]),
          "- **O que é:** %s Neste app: %s." % (texto_catalogo(s["oque"]), lido),
          "- **Por que importa:** %s" % texto_catalogo(s["importa"]),
          "- **Como confirmar:** %s" % f["c"]["confira"],
          "- **O que fazer:** %s" % f["c"]["evitar"], ""]
L += ["## Avisos de limpeza (%d)" % len(limpeza), ""]
L += ["- %s (%s): %s" % (sid, SONDAS[sid]["ficha"], lido) for sid, lido in limpeza] or ["Nenhum."]
L += ["", "## Informativos (%d)" % len(info), ""]
L += ["- %s (%s): %s" % (sid, SONDAS[sid]["ficha"], lido) for sid, lido in info] or ["Nenhum."]

# O que sobra à mão (F36S5, AT-008): S07 e S08 sempre, mais a ficha de cada sonda sem conferir
fichas_mao = ["S07", "S08"]
extras = {SONDAS[s]["ficha"] for s in SONDAS} if NC_ATUAL == "*" else {SONDAS[s]["ficha"] for s in NC_ATUAL}
fichas_mao += sorted(extras - set(fichas_mao))
L += ["", "## O que sobra à mão", "",
      "A conferência automática não faz isto; faça um passo por vez, na ordem.", ""]
for i, sid in enumerate(fichas_mao, 1):
    falha = FICHAS[sid]["falha"] if sid in FICHAS else sid
    L.append("%d. **%s — %s:** %s Você deve ver: %s" % (
        i, sid, falha, texto_catalogo(PASSOS[sid]["passo"]), texto_catalogo(PASSOS[sid]["ver"])))
L.append("")
destino = grava(L)

for sid, lido in ordem:
    print("⚠️ %s %s %s — %s" % (SONDAS[sid]["ficha"], sid, FICHAS[SONDAS[sid]["ficha"]]["c"]["gravidade"],
                               TELA.get((sid, lido), lido)))
print("nota: %s%s · por presença: %s · requisições: %d de %d" % (NOTA, parcial, PRESENCA, ESTADO["n"], TETO))
print("por que: %s" % por_que)
print(RESUMO_COMPARA)
if destino:
    print("relatório: %s" % os.path.relpath(destino, RAIZ))
if CHAVE:
    print("🛑 chave secreta servida a qualquer visitante (%s): ela já vazou." % escrever_valor("chave", CHAVE[0]))
    fim(2, "CHAVE EXPOSTA", "troque a chave antes de qualquer outra coisa: modo incidente da sdd-seguranca (references/INCIDENTE.md).")
if ordem:
    fim(1, "ACHADOS", "cada achado tem o como confirmar e o que fazer no relatório; a ficha recebe a linha de --ficha.")
fim(0, "SEM ACHADO", "nada a corrigir no que um visitante vê; o que a nota não cobre e o que sobra à mão estão no relatório.")
PY
