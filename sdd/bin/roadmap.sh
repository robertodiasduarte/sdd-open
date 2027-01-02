#!/usr/bin/env bash
# roadmap.sh — a ordem das frentes do projeto, por comando: o que fazer agora, o que está aberto e esquecido, e se a
# fila escrita ainda bate com o repositório. Lê a fila sdd/ROADMAP.md da branch padrão (só a ordem e o que uma pessoa
# decide) e deriva todo o resto, na hora, dos documentos, dos ledgers, das worktrees e das branches. Doc:
# docs/fronts-queue.md. Desenho: DESIGN_F33_ROADMAP (Decisions 1 a 8).
#
# Por que existe: uma lista de frentes escrita à mão descola do repositório (status velho, frente sem linha, data
# errada). A fila não guarda status; o status vem do disco, e o script nunca grava nada nem vai à rede.
#
# USO-INICIO
#   roadmap.sh estado  [--raiz <pasta>]   a fila na ordem, com fase, fatias publicadas, onde está e último movimento
#   roadmap.sh proximo [--raiz <pasta>]   uma frente só: a primeira não encerrada com as dependências encerradas
#                                         (descartada não libera quem depende dela; com uma aberta abaixo de uma que
#                                         não começou, a aberta)
#   roadmap.sh quadro  [--raiz <pasta>]   as mesmas frentes do estado em colunas: Não iniciado · Próximo ·
#                                         Em andamento · Publicado (descartadas fora das colunas)
#   roadmap.sh lint    [--raiz <pasta>]   erros de escrita na fila (reprova) e descolamento do disco (avisa)
#   roadmap.sh ficha <ID> [--prompt] [--raiz <pasta>]   a ficha da frente (sdd/frentes/<ID>.md) lida da branch padrão;
#                                         --prompt: só o "Prompt de início" (vazio: 10; sem ficha: 11), e
#                                         depois as investigações e os apontamentos da frente, se houver (F62 s4),
#                                         a linha dos anexos da frente (sdd/anexos/<ID>/), se houver (F62),
#                                         e as decisões que valem (sdd/decisoes/<ID>.md): decididas, depois propostas
#   roadmap.sh investigacoes <ID> [--raiz <pasta>]   F62 s4: as investigações da frente (sdd/investigacoes/<ID>.md e
#                                         sdd/investigacoes/<ID>/<nome>.md), cada uma com "conferida em AAAA-MM-DD"
#                                         (cabeçalho Conferido em:) ou "gravada em AAAA-MM-DD" (último commit), e os
#                                         apontamentos (sdd/apontamentos/<ID>.md): "<caminho> · <data> · <frase>", ⚠️
#                                         quando o alvo não existe mais. 0 OK · 11 nenhuma investigação nem apontamento
#                                         · 2 arquivo de apontamentos fora do molde · 64 sem sdd/bin/apontamentos.py
#   roadmap.sh decisoes <ID> [--raiz <pasta>]   F62 s2: todas as decisões datadas da frente, da branch padrão, cada
#                                         uma com "vale" ou "substituída por DEC-<m>"; sem o arquivo: 11
#   roadmap.sh decisoes --checar <arquivo>   confere o molde das decisões (sdd/bin/decisoes.py); 0 válido · 2 reprovou
#   roadmap.sh decisoes --na-ficha [<ID>] [--raiz <pasta>]   F73: o texto de "## Decisões" das fichas da branch padrão
#                                         (de cada frente da fila, ou só da <ID>), um item por marcador ou parágrafo:
#                                         "<ID> · <k> · <texto>", e por frente com item "<ID>: <n> decisão(ões) no
#                                         registro sdd/decisoes/<ID>.md". Só lê. 0 com item · 10 sem item · 11 sem
#                                         fila ou <ID> sem ficha · 2 fila malformada · 64 <ID> fora do molde ou
#                                         junto de --checar
#   roadmap.sh fatias <ID> [--raiz <pasta>]   F62 s3: as fatias da frente, da branch padrão: as publicadas que só têm
#                                         ledger, depois as linhas de sdd/fatias/<ID>.md, cada uma com o estado derivado
#                                         (publicada <rótulo>, em construção, planejada, descartada <data>: <motivo>);
#                                         dependência que não existe: ⚠️. 0 OK · 10 nenhuma fatia · 2 arquivo fora do
#                                         molde ou frente fora da fila. Com o arquivo, o estado acrescenta à linha
#                                         fatias: as não publicadas, o proximo diz "s<m> <nome>" da 1ª planejada no
#                                         lugar de "decidir a próxima fatia" e o ficha --prompt termina com a lista
#   roadmap.sh fatias --checar <arquivo>   confere o molde das fatias (sdd/bin/fatias.py); 0 válido · 2 reprovou
#   roadmap.sh ficha --checar <arquivo>   confere uma ficha: as 7 seções, nesta ordem (molde:
#                                         sdd/templates/FICHA_FRENTE_TEMPLATE.md); 0 válida · 2 reprovou
#   roadmap.sh codigo <FEATURE> [--raiz <pasta>]   F59 s2: "CODIGO: F<n>.<k>", k a posição (a partir de 1) da feature
#                                         na linha features da frente F<n>; <FEATURE>_s<m> (DEFINE de fatia) dá
#                                         "CODIGO: F<n>.<k>/s<m>" (o nome inteiro vale primeiro). Fora da fila, ou
#                                         frente com ID em texto: 10, sem linha CODIGO:. Não lê o disco.
#   roadmap.sh ref [--raiz <pasta>]       F53 s2: "REF: <nome>", a ref de onde a fila é lida (origin/<padrão> ou
#                                         <padrão>), também com a fila vazia; sem a fila: 11. O carteira.sh lê a tese
#                                         (sdd/TESE.md) desta mesma ref.
#       --json (só no estado e no quadro): o stdout é só um documento JSON ("formato": 1, o mesmo nos dois, sem caminho
#       nem comando); avisos e RESULTADO vão ao stderr; fora do exit 0, o stdout fica vazio. Da ficha, só saem
#       objetivo, benefícios e principais funções (até 600 caracteres cada); o resto da ficha nunca sai.
#       F40: cada frente traz também "cadastro" (data do commit que pôs a frente na fila), "conclusao" (só encerrada:
#       a data da decisão, ou a do ledger shipado mais recente) e "investigacao" ({"data": …} quando existe
#       sdd/investigacoes/<ID>.md na padrão; nunca o caminho nem o conteúdo); sem o dado, null
#       --so-fila (só no lint): confere só o texto da fila e o corte, sem olhar o disco (o roadmap-gravar.sh valida assim)
#       --fila <arquivo>: ensaio — lê a fila deste arquivo em vez da branch padrão (o disco continua o de verdade)
#       A fila é sdd/ROADMAP.md lido de origin/<project.default_branch> (main sem o slot), ou da branch local de
#       mesmo nome sem o remoto. Sem a fila lá, nada a fazer: os três saem 11, sem aviso.
#       0 OK · 2 REPROVOU (fila malformada; no lint, também referência quebrada ou fila alterada fora da padrão)
#       10 NADA A FAZER · 11 PULADO (sem sdd/ROADMAP.md na padrão) · 20 BLOQUEADO (proximo: "depois de" que não
#       existe, ou corte que não resolve) · 64 ERRO DE USO (comando, fora de git, padrão que não existe, git falhou)
#   Molde da fila: sdd/templates/ROADMAP_TEMPLATE.md
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib · só leitura, sem rede.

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
  echo "🛑 roadmap: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

SDD_ROADMAP_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_ROADMAP_BASH="${BASH}"   # LM-029: o trilha.sh roda com o mesmo bash, nunca o do WSL
GIT_OPTIONAL_LOCKS=0         # leitura: o git não refresca o índice por conta própria
export SDD_ROADMAP_BIN SDD_ROADMAP_BASH GIT_OPTIONAL_LOCKS

exec python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # LM-015: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import datetime, importlib.util, json, os, re, subprocess, sys, unicodedata

FILA = "sdd/ROADMAP.md"
CHAVES = ("features", "depois de", "branch", "proxima", "por que", "apetite", "prioridade", "esforco", "decisao")
SINONIMO = {"esforço": "esforco"}   # F38: a chave com cedilha é a mesma; o gravador escreve sem
PRIORIDADE = {"alta": "alta", "média": "media", "media": "media", "baixa": "baixa"}   # escrito → código do JSON
ROTULO_PRIORIDADE = {"alta": "alta", "media": "média", "baixa": "baixa"}
ESFORCO = {"formiga": "até 1 dia", "girafa": "2 a 5 dias", "elefante": "mais de 1 semana"}
FICHAS = "sdd/frentes"
INVESTIGACOES = "sdd/investigacoes"   # F40: a investigação inicial da frente, permanente (<ID>.md)
SECOES = ("Objetivo", "Benefícios", "Principais funções", "Diagnóstico", "Decisões", "Perguntas abertas",
          "Prompt de início")
PUBLICAS = (("Objetivo", "objetivo"), ("Benefícios", "beneficios"), ("Principais funções", "funcoes"))
TETO_RESUMO = 600
RS_NUM = re.compile(r"R\$\s*\d[\d.,]*")   # F53: valor em reais; o quadro publicado nunca o mostra (Decision 5)
APETITE = re.compile(r"^(?:([1-9][0-9]{0,3}) h)?(?:(?:^| )at[ée] ([0-9]{4}-[0-9]{2}-[0-9]{2}))?$")
NOVA = "se a linha veio de uma versão mais nova do SDD Open, atualize o pacote nesta pasta (bin/sdd-open.sh upgrade)."
NOME = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_./-]*$")
ID = re.compile(r"^[A-Za-z0-9_]+$")
DECISAO = re.compile(r"^(encerrada|descartada) (\d{4}-\d{2}-\d{2}), (\S.*)$")
FASES = ["Escopo", "Brainstorm", "Define", "Design", "Build", "Release"]
PREFIXO = {"ESCOPO": "Escopo", "BRAINSTORM": "Brainstorm", "DEFINE": "Define", "DESIGN": "Design",
           "BUILD_REPORT": "Build"}
RE_DOC = re.compile(r"^sdd/features/(ESCOPO|BRAINSTORM|DEFINE|DESIGN)_(.+)\.md$")
RE_ARQ = re.compile(r"^sdd/archive/([^/]+)/(ESCOPO|BRAINSTORM|DEFINE|DESIGN|BUILD_REPORT)_(.+)\.md$")
RE_REL = re.compile(r"^sdd/reports/BUILD_REPORT_(.+)\.md$")
RE_LED = re.compile(r"^sdd/releases/([^/]+)/([^/]+)\.yaml$")
RE_LED_NOME = re.compile(r"^(.+)_(v?\d+(?:\.\d+)+|\d{4}-\d{2}-\d{2})$")
PASTAS = ["sdd/features", "sdd/archive", "sdd/reports", "sdd/releases"]
CODIGO = re.compile(r"^F[1-9][0-9]*$")                    # F59: o código da frente
FATIA_DOC = re.compile(r"^(.+)_s([1-9][0-9]*)$")           # F59 s2: X_s2 é a fatia 2 da feature X (padrão da F41)
FATIA_LED = re.compile(r"^s[1-9][0-9]*$")
GRAVADO = re.compile(r"^(F[1-9][0-9]*\.[1-9][0-9]*)(?:/s[1-9][0-9]*)?$")
RE_DEF = re.compile(r"^sdd/(?:features|archive/[^/]+)/DEFINE_(.+)\.md$")
LINHA_CODIGO = re.compile(r"^\|\s*\*\*Código\*\*\s*\|\s*([^|]*?)\s*\|", re.M)


def fim(codigo, palavra, seta=None):
    if seta:
        print("→ " + seta)
    print("RESULTADO: " + palavra)
    sys.exit(codigo)


def uso(motivo, seta):
    print("🛑 roadmap: " + motivo)
    fim(64, "ERRO DE USO", seta)


def git(*args, cwd=None, entrada=None):
    p = subprocess.run(["git", "-c", "color.ui=never", "-c", "core.quotePath=false"] + list(args),
                       cwd=cwd or RAIZ, input=entrada, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       stdin=None if entrada is not None else subprocess.DEVNULL,
                       encoding="utf-8", errors="replace")
    return p.returncode, p.stdout, p.stderr


def git_ok(*args, cwd=None, entrada=None):
    rc, out, err = git(*args, cwd=cwd, entrada=entrada)
    if rc != 0:
        uso("git %s falhou: %s" % (args[0], (err.strip().splitlines() or ["sem mensagem"])[0]),
            "confira o repositório e rode de novo; nenhum estado foi inventado.")
    return out


def plural(n, um, varios):
    return "%d %s" % (n, um if n == 1 else varios)


def ler_ficha(texto):
    """F38: (secoes, erros). secoes = {título: corpo aparado}; erros = [(linha, motivo, conserto)]. As 7 seções são
    fixas, nesta ordem; antes da 1ª só cabem o título (# …), citação (>) e comentário."""
    if texto.startswith("\ufeff"):
        texto = texto[1:]
    # comentário HTML (do molde) não é conteúdo: some, guardando as quebras de linha para a contagem das linhas
    texto = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), texto, flags=re.S)
    secoes, erros, atual, corpo = {}, [], None, []
    molde = "o molde é sdd/templates/FICHA_FRENTE_TEMPLATE.md"

    def fecha():
        if atual is not None:
            secoes[atual] = "\n".join(corpo).strip()

    for n, cru in enumerate(texto.splitlines(), 1):
        l = cru.rstrip("\r")
        m = re.match(r"^##\s+(.+?)\s*$", l)
        if m:
            titulo = unicodedata.normalize("NFC", m.group(1))
            if titulo not in SECOES:
                erros.append((n, 'seção desconhecida: "%s"' % titulo[:60],
                              "as seções são %s; %s." % (", ".join(SECOES), molde)))
                continue
            if titulo in secoes or titulo == atual:
                erros.append((n, 'seção "%s" repetida' % titulo, "deixe uma seção só com esse título."))
                continue
            fecha()
            esperada = len(secoes)
            if SECOES.index(titulo) != esperada:
                erros.append((n, 'seção "%s" fora de ordem' % titulo,
                              "a ordem é %s; %s." % (", ".join(SECOES), molde)))
            atual, corpo = titulo, []
            continue
        if atual is None:
            t = l.strip()
            if t and not (t.startswith("# ") or t == "#" or t.startswith(">") or t.startswith("<!--")):
                erros.append((n, "texto antes da primeira seção", "comece pelo título (# …) e pela seção ## Objetivo."))
            continue
        corpo.append(l)
    fecha()
    for t in SECOES:
        if t not in secoes:
            erros.append((0, 'falta a seção "%s"' % t, 'escreva "## %s" (pode ficar vazia); %s.' % (t, molde)))
    return secoes, erros


def resumo_publico(secoes):
    """Só as 3 seções públicas, aparadas e com teto; seção vazia vira None. As outras 4 nunca são lidas aqui."""
    saida = {}
    for titulo, chave in PUBLICAS:
        v = (secoes.get(titulo) or "").strip()
        if len(v) > TETO_RESUMO:
            v = v[:TETO_RESUMO - 1].rstrip() + "…"
        saida[chave] = v or None
    return saida


def mascarar(s):
    """F53: troca cada "R$ <número>" por "R$ …" no texto que o JSON publica (fichas e filas antigas)."""
    return RS_NUM.sub("R$ …", s) if isinstance(s, str) else s


def reais_publicos(secoes):
    """F53: erros de ficha para cada seção pública com valor em reais."""
    erros = []
    for titulo, _ in PUBLICAS:
        m = RS_NUM.search(secoes.get(titulo) or "")
        if m:
            erros.append((0, 'O quadro publicado não mostra valores em reais (%s: "%s")' % (titulo, m.group(0)),
                          'escreva em horas ("20 horas por mês") ou tire o valor.'))
    return erros


def imprimir_erros_ficha(origem, erros):
    for n, motivo, conserto in erros:
        print("🛑 ERRO · %s%s: %s." % (origem, (", linha %d" % n) if n else "", motivo.rstrip(".")))
        print("    → " + conserto)


# --- argumentos e repositório -----------------------------------------------------------------------------------
args = sys.argv[1:]
SAIDA = None      # --json: o stdout de verdade; o resto do script escreve no stderr (Decision 2 da S3)
if "--json" in args:   # antes de qualquer mensagem, também a de comando desconhecido (revisão do código, item 4)
    SAIDA, sys.stdout = sys.stdout, sys.stderr
    args = [a for a in args if a != "--json"]
if not args or args[0] not in ("estado", "quadro", "proximo", "lint", "ficha", "codigo", "ref", "decisoes", "fatias",
                               "investigacoes"):
    uso("comando desconhecido: %s" % (args[0] if args else "(nenhum)"),
        "use estado, quadro, proximo, lint, ficha, codigo, ref, decisoes, fatias ou investigacoes (-h mostra o uso).")
CMD = args[0]
RAIZ = os.getcwd()
ENSAIO = None
SO_FILA = False
FICHA_ID = CHECAR = ALVO = None
SO_PROMPT = False
NA_FICHA = False   # F73: decisoes --na-ficha
resto = args[1:]
if SAIDA and CMD not in ("estado", "quadro"):
    uso("--json só vale com estado e quadro", "rode estado --json ou quadro --json.")
while resto:
    if resto[0] == "--raiz" and len(resto) > 1:
        RAIZ = resto[1]; resto = resto[2:]
    elif resto[0] == "--fila" and len(resto) > 1:
        ENSAIO = os.path.abspath(resto[1]); resto = resto[2:]
    elif resto[0] == "--so-fila" and CMD == "lint":
        SO_FILA = True; resto = resto[1:]
    elif resto[0] == "--checar" and CMD in ("ficha", "decisoes", "fatias") and len(resto) > 1:
        CHECAR = resto[1]; resto = resto[2:]
    elif resto[0] == "--prompt" and CMD == "ficha":
        SO_PROMPT = True; resto = resto[1:]
    elif resto[0] == "--na-ficha" and CMD == "decisoes":
        NA_FICHA = True; resto = resto[1:]
    elif CMD in ("ficha", "decisoes", "fatias", "investigacoes") and FICHA_ID is None and not resto[0].startswith("-"):
        FICHA_ID = resto[0]; resto = resto[1:]
    elif CMD == "codigo" and ALVO is None and not resto[0].startswith("-"):
        ALVO = resto[0]; resto = resto[1:]
    else:
        uso("opção desconhecida: %s" % resto[0],
            "as opções são --raiz <pasta>, --fila <arquivo>, --json (estado e quadro), no lint --so-fila e, na "
            "ficha, <ID>, --prompt e --checar <arquivo>; em decisoes, <ID>, --checar <arquivo> e --na-ficha [<ID>].")
def modulo_decisoes():
    """F62 s2: o molde das decisões, de sdd/bin/decisoes.py ao lado deste script (o gravador lê o mesmo); None sem ele."""
    caminho = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "decisoes.py")
    if not os.path.isfile(caminho):
        return None
    spec = importlib.util.spec_from_file_location("sdd_decisoes", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def modulo_fatias():
    """F62 s3: o molde das fatias, de sdd/bin/fatias.py ao lado deste script (o gravador lê o mesmo); None sem ele."""
    caminho = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "fatias.py")
    if not os.path.isfile(caminho):
        return None
    spec = importlib.util.spec_from_file_location("sdd_fatias", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def modulo_apontamentos():
    """F62 s4: o molde dos apontamentos, de sdd/bin/apontamentos.py ao lado deste script (o gravador lê o mesmo); None
    sem ele."""
    caminho = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "apontamentos.py")
    if not os.path.isfile(caminho):
        return None
    spec = importlib.util.spec_from_file_location("sdd_apontamentos", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def data_investigacao(apo, caminho):
    """F62 s4 (Decision 4): "conferida em …" pelo cabeçalho, "gravada em …" pelo último commit da ref, ou "sem data"."""
    rc, texto, _ = git("show", "%s:%s" % (REF, caminho))
    data = apo.data_conferida(texto) if rc == 0 else None
    if data:
        return "conferida em " + data
    rc, quando, _ = git("log", "-1", "--format=%cd", "--date=short", REF, "--", caminho)
    return "gravada em " + quando.strip() if rc == 0 and quando.strip() else "sem data"


def bloco_investigacoes(fid):
    """F62 s4 (Decision 5): (linhas, nº de linhas fora do molde, arquivo dos apontamentos existe) das investigações e
    dos apontamentos da frente, lidos da REF. Sem nada: ([], 0)."""
    apo = modulo_apontamentos()
    linhas = []
    invs = []
    if git("cat-file", "-e", "%s:sdd/investigacoes/%s.md" % (REF, fid))[0] == 0:
        invs.append("sdd/investigacoes/%s.md" % fid)
    rc, nomes, _ = git("ls-tree", REF, "--", "sdd/investigacoes/%s/" % fid)
    # revisão do código, rodada 6, R3: a ordem é a do caminho (o ls-tree traz o modo e o hash antes dele)
    for n in sorted(nomes.splitlines() if rc == 0 else [], key=lambda n: n.split("\t", 1)[-1]):
        if "\t" in n and n.split()[1] == "blob":
            caminho = n.split("\t", 1)[1]
            if apo is None or apo.EXTRA.match(caminho):
                invs.append(caminho)
    rc, texto_apo, _ = git("show", "%s:%s/%s.md" % (REF, "sdd/apontamentos", fid))
    if apo is None:
        if invs or rc == 0:
            linhas.append("⚠️ não consegui ler as investigações e os apontamentos da frente: falta sdd/bin/apontamentos.py "
                          "ao lado do roadmap.sh")
        return linhas, 0
    if invs:
        linhas.append("Investigações da frente:")
        linhas += ["- %s · %s" % (c, data_investigacao(apo, c)) for c in invs]
    erros = []
    if rc == 0:
        lidos, erros = apo.ler(texto_apo)
        if lidos:
            linhas.append("Apontamentos da frente (%s/%s.md):" % (apo.PASTA, fid))
        for a in lidos:
            existe = git("cat-file", "-e", "%s:%s" % (REF, a.alvo))[0] == 0
            partes = [a.alvo]
            if existe and apo.e_investigacao(a.alvo):
                partes.append(data_investigacao(apo, a.alvo))
            partes.append(a.texto)
            linhas.append("- " + " · ".join(partes) + ("" if existe else " ⚠️ o arquivo não existe mais"))
        if erros:
            linhas.append("⚠️ %s/%s.md tem %d linha(s) fora do molde" % (apo.PASTA, fid, len(erros)))
    return linhas, len(erros)


FATIAS_PEDIDO = None   # F62 s3 (Decision 7d): o texto de sdd/fatias/<ID>.md quando o ficha --prompt também o mostra


def linha_fatia(x, estado, existem=None):
    """Uma fatia como o leitor a mostra: s<m> · <estado> · <nome> · <entrega>[ · em palavras simples: …][ · depois de s<j>]
    [ ⚠️ …]."""
    linha = "s%d · %s · %s · %s" % (x.m, estado, x.nome, x.entrega)
    if getattr(x, "simples", None):   # F78 s2; um fatias.py de antes não tem o campo
        linha += " · em palavras simples: " + x.simples
    if x.depende is not None:
        linha += " · depois de s%d" % x.depende
        if existem is not None and x.depende not in existem:
            linha += " ⚠️ depende de s%d, que não existe" % x.depende
    return linha


def imprimir_fatias_prompt(fid, texto, estados=None, so_ledger=(), existem=None):
    """F62 s3: o bloco das fatias no ficha --prompt: as publicadas que só têm ledger (so_ledger, linhas prontas) e as
    não descartadas do arquivo; sem a derivação, o que o arquivo diz."""
    fat = modulo_fatias()
    if fat is None:
        print("")
        print("⚠️ não consegui ler as fatias da frente: falta sdd/bin/fatias.py ao lado do roadmap.sh")
        return
    lidas, erros = fat.ler(texto)
    vivas = [x for x in lidas if x.descarte is None]
    if lidas or so_ledger:
        print("")
        print("Fatias da frente (%s/%s.md):" % (fat.PASTA, fid))
        for l in so_ledger:   # revisão do código, rodada 2, R1
            print(l)
        for x in vivas:
            print(linha_fatia(x, (estados or {}).get(x.m) or "planejada", existem))   # revisão, rodada 4, R2
        if not vivas and not so_ledger:   # revisão, rodada 6, R1
            print("(nenhuma em aberto; as descartadas ficam no arquivo)")
    if erros:
        print("⚠️ %s/%s.md tem %d linha(s) fora do molde: rode roadmap.sh fatias %s" % (fat.PASTA, fid, len(erros), fid))


def imprimir_decisoes(texto_dec, fid):
    """F62 s2 (Decision 6): o bloco das decisões que valem no ficha --prompt; nada quando nenhuma vale."""
    dec = modulo_decisoes()
    if dec is None:
        print("")
        print("⚠️ não consegui ler as decisões da frente: falta sdd/bin/decisoes.py ao lado do roadmap.sh")
        return
    lidas, erros = dec.ler(texto_dec)
    estado = dec.vale(lidas)
    decididas = [d for d in lidas if estado[d.n] is None and d.estado == "decidida"]
    propostas = [d for d in lidas if estado[d.n] is None and d.estado == "proposta"]
    if decididas or propostas:
        print("")
        print("Decisões da frente (%s/%s.md):" % (dec.PASTA, fid))
        for d in decididas:
            print(d.sem_substitui())
        if propostas:
            print("Propostas, a confirmar com a pessoa:")
            for d in propostas:
                print(d.sem_substitui())
    if erros:
        print("⚠️ %s/%s.md tem %d linha(s) fora do molde: rode roadmap.sh decisoes %s" % (dec.PASTA, fid, len(erros), fid))


if CMD == "decisoes" and NA_FICHA:   # F73 (Decision 3): o leitor roda depois da fila lida, mais abaixo
    if CHECAR is not None:
        uso("--na-ficha não se junta a --checar", "rode decisoes --na-ficha [<ID>] ou decisoes --checar <arquivo>.")
    if FICHA_ID is not None and not ID.match(FICHA_ID):
        uso("id de frente fora do molde: %s" % FICHA_ID, "use só letras, números e _ no id (ex.: F33).")
if CMD == "decisoes" and CHECAR is not None:
    if FICHA_ID:
        uso("--checar não se junta a <ID>", "rode decisoes --checar <arquivo> sozinho.")
    dec = modulo_decisoes()
    if dec is None:
        uso("falta sdd/bin/decisoes.py ao lado do roadmap.sh", "o init do sdd-open completa o que falta em sdd/bin/.")
    try:
        with open(CHECAR, "rb") as h:
            texto_dec = h.read().decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        uso("não consegui ler %s em UTF-8 (%s)" % (CHECAR, e.__class__.__name__), "confira o caminho e salve em UTF-8.")
    _, erros_dec = dec.ler(texto_dec)
    if erros_dec:
        for n, motivo in erros_dec:
            print("🔴 %s:%d · %s" % (CHECAR, n, motivo))
        fim(2, "REPROVOU", "corrija as linhas acima (o molde: - DEC-<n> · AAAA-MM-DD · <estado> · <texto>).")
    print("decisões válidas: %s." % CHECAR)
    fim(0, "OK")
if CMD == "fatias" and CHECAR is not None:
    if FICHA_ID:
        uso("--checar não se junta a <ID>", "rode fatias --checar <arquivo> sozinho.")
    fat = modulo_fatias()
    if fat is None:
        uso("falta sdd/bin/fatias.py ao lado do roadmap.sh", "o init do sdd-open completa o que falta em sdd/bin/.")
    try:
        with open(CHECAR, "rb") as h:
            texto_fat = h.read().decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        uso("não consegui ler %s em UTF-8 (%s)" % (CHECAR, e.__class__.__name__), "confira o caminho e salve em UTF-8.")
    _, erros_fat = fat.ler(texto_fat)
    if erros_fat:
        for n, motivo in erros_fat:
            print("🔴 %s:%d · %s" % (CHECAR, n, motivo))
        fim(2, "REPROVOU", "corrija as linhas acima (o molde: - s<m> · <nome> · <o que entrega>[ · depois de s<j>]).")
    print("fatias válidas: %s." % CHECAR)
    fim(0, "OK")
if CMD == "fatias" and (not FICHA_ID or not ID.match(FICHA_ID)):
    uso("fatias pede o <ID> de uma frente (ex.: F62) ou --checar <arquivo>", "veja o uso com -h.")
if CMD == "investigacoes" and (not FICHA_ID or not ID.match(FICHA_ID)):
    uso("investigacoes pede o <ID> de uma frente (ex.: F62)", "veja o uso com -h.")
if CMD == "decisoes" and not NA_FICHA and (not FICHA_ID or not ID.match(FICHA_ID)):
    uso("decisoes pede o <ID> de uma frente (ex.: F62) ou --checar <arquivo>", "veja o uso com -h.")
if CMD == "ficha" and CHECAR is not None:
    if FICHA_ID or SO_PROMPT:
        uso("--checar não se junta a <ID> nem a --prompt", "rode ficha --checar <arquivo> sozinho.")
    try:
        with open(CHECAR, "rb") as h:
            texto_ficha = h.read().decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        uso("não consegui ler %s em UTF-8 (%s)" % (CHECAR, e.__class__.__name__), "confira o caminho e salve em UTF-8.")
    secoes_ficha, erros_ficha = ler_ficha(texto_ficha)
    erros_ficha += reais_publicos(secoes_ficha)
    if erros_ficha:
        imprimir_erros_ficha(CHECAR, erros_ficha)
        fim(2, "REPROVOU", "corrija a ficha (as linhas acima dizem onde) e rode de novo.")
    print("ficha válida: %s (as 7 seções, na ordem)." % CHECAR)
    fim(0, "OK")
if CMD == "codigo" and (not ALVO or not NOME.match(ALVO)):
    uso("codigo pede o nome de uma feature (ex.: LOJA_CARRINHO ou LOJA_CARRINHO_s2)", "veja o uso com -h.")
if CMD == "ficha" and (not FICHA_ID or not ID.match(FICHA_ID)):
    uso("ficha pede o <ID> de uma frente (ex.: F33) ou --checar <arquivo>", "veja o uso com -h.")
if not os.path.isdir(RAIZ):
    uso("a pasta %s não existe" % RAIZ, "passe em --raiz a pasta do projeto.")
rc, top, _ = git("rev-parse", "--show-toplevel", cwd=RAIZ)
if rc != 0:
    uso("fora de um repositório git", "rode dentro da pasta do projeto.")
RAIZ = top.strip()


def ler_padrao():
    try:
        linhas = open(os.path.join(RAIZ, "sdd", "config.yaml"), encoding="utf-8", errors="replace").read().splitlines()
    except OSError:
        return "main"
    dentro = False
    for l in linhas:
        if not l.strip() or l.lstrip().startswith("#"):
            continue
        if re.match(r"^\S", l):
            dentro = l.split("#", 1)[0].strip() == "project:"
            continue
        m = re.match(r"^\s+default_branch:\s*(.*)$", l) if dentro else None
        if m:
            v = re.split(r"\s#", m.group(1), maxsplit=1)[0].strip().strip("\"'")
            return v or "main"
    return "main"


PADRAO = ler_padrao()
if not NOME.match(PADRAO):
    uso("project.default_branch fora do molde: %s" % PADRAO, "corrija o slot em sdd/config.yaml.")
if git("rev-parse", "--verify", "-q", "refs/remotes/origin/" + PADRAO + "^{commit}")[0] == 0:
    REF, REF_NOME = "refs/remotes/origin/" + PADRAO, "origin/" + PADRAO
elif git("rev-parse", "--verify", "-q", "refs/heads/" + PADRAO + "^{commit}")[0] == 0:
    REF, REF_NOME = "refs/heads/" + PADRAO, PADRAO
else:
    uso("a branch padrão %s não existe (nem origin/%s)" % (PADRAO, PADRAO),
        "confira project.default_branch em sdd/config.yaml ou crie a branch.")

if CMD == "investigacoes":   # F62 s4 (Decision 5): só lê, da mesma ref da fila
    if modulo_apontamentos() is None:
        uso("falta sdd/bin/apontamentos.py ao lado do roadmap.sh", "o init do sdd-open completa o que falta em sdd/bin/.")
    linhas_inv, fora_inv = bloco_investigacoes(FICHA_ID)
    if not linhas_inv:
        print("a frente %s não tem investigação nem apontamento em %s." % (FICHA_ID, REF_NOME))
        fim(11, "PULADO", "para gravar: bash sdd/bin/roadmap-gravar.sh investigacao %s --de <arquivo> [--nome <nome>], ou "
            "apontamento %s --para <caminho> --texto \"…\" (a skill sdd-roadmap conduz)." % (FICHA_ID, FICHA_ID))
    for l in linhas_inv:
        print(l)
    if fora_inv:
        rc, texto_apo, _ = git("show", "%s:sdd/apontamentos/%s.md" % (REF, FICHA_ID))
        for n, motivo in modulo_apontamentos().ler(texto_apo)[1]:
            print("🔴 sdd/apontamentos/%s.md:%d · %s" % (FICHA_ID, n, motivo))
        fim(2, "REPROVOU", "as linhas fora do molde não são lidas; corrija o arquivo com a pessoa, na branch padrão.")
    fim(0, "OK")

if CMD == "decisoes" and not NA_FICHA:
    dec = modulo_decisoes()
    if dec is None:
        uso("falta sdd/bin/decisoes.py ao lado do roadmap.sh", "o init do sdd-open completa o que falta em sdd/bin/.")
    rc, texto_dec, _ = git("show", "%s:%s/%s.md" % (REF, dec.PASTA, FICHA_ID))
    if rc != 0:
        print("a frente %s não tem decisões datadas em %s (%s/%s.md)." % (FICHA_ID, REF_NOME, dec.PASTA, FICHA_ID))
        fim(11, "PULADO", "para gravar uma: bash sdd/bin/roadmap-gravar.sh decisao %s --texto \"…\" (a skill sdd-roadmap "
            "conduz)." % FICHA_ID)
    lidas, erros_dec = dec.ler(texto_dec)
    estado = dec.vale(lidas)
    for d in lidas:
        print("%s  → %s" % (d.bruta, "vale" if estado[d.n] is None else "substituída por DEC-%d" % estado[d.n]))
    if erros_dec:
        for n, motivo in erros_dec:
            print("🔴 %s/%s.md:%d · %s" % (dec.PASTA, FICHA_ID, n, motivo))
        fim(2, "REPROVOU", "as linhas fora do molde não são lidas; corrija o arquivo com a pessoa, na branch padrão.")
    fim(0, "OK")

if CMD == "ficha":
    rc, texto_ficha, _ = git("show", REF + ":" + FICHAS + "/" + FICHA_ID + ".md")
    if rc != 0:
        print("a frente %s não tem ficha em %s (%s/%s.md)." % (FICHA_ID, REF_NOME, FICHAS, FICHA_ID))
        fim(11, "PULADO", "para criar: bash sdd/bin/roadmap-gravar.sh ficha %s --de <arquivo> (a skill sdd-roadmap conduz)."
            % FICHA_ID)
    secoes_ficha, erros_ficha = ler_ficha(texto_ficha)
    if not SO_PROMPT:
        sys.stdout.write(texto_ficha if texto_ficha.endswith("\n") else texto_ficha + "\n")
        if erros_ficha:
            imprimir_erros_ficha("%s/%s.md" % (FICHAS, FICHA_ID), erros_ficha)
            fim(2, "REPROVOU", "corrija a ficha pelo gravador (roadmap-gravar.sh ficha %s --de <arquivo>)." % FICHA_ID)
        fim(0, "OK")
    if erros_ficha:
        imprimir_erros_ficha("%s/%s.md" % (FICHAS, FICHA_ID), erros_ficha)
        fim(2, "REPROVOU", "corrija a ficha pelo gravador (roadmap-gravar.sh ficha %s --de <arquivo>)." % FICHA_ID)
    prompt = secoes_ficha.get("Prompt de início", "")
    if not prompt:
        print("a ficha de %s está com o Prompt de início vazio." % FICHA_ID)
        fim(10, "NADA A FAZER", "preencha a seção pela skill sdd-roadmap, se quiser um prompt pronto para a frente.")
    print(prompt)
    linhas_inv = bloco_investigacoes(FICHA_ID)[0]   # F62 s4 (Decision 5): depois do prompt, antes dos anexos
    if linhas_inv:
        print("")
        for l in linhas_inv:
            print(l)
    # F62: os anexos da frente (sdd/anexos/<ID>/), lidos da mesma ref, numa linha depois do prompt
    # (revisão do código, rodada 2, R2: só os arquivos diretos; uma subpasta não é anexo)
    rc, nomes, _ = git("ls-tree", REF, "--", "sdd/anexos/%s/" % FICHA_ID)
    anexos = sorted(os.path.basename(n.split("\t", 1)[1]) for n in nomes.splitlines()
                    if "\t" in n and n.split()[1] == "blob") if rc == 0 else []
    if anexos:
        print("")
        print("Anexos da frente (sdd/anexos/%s/): %s" % (FICHA_ID, ", ".join(anexos)))
    rc, texto_dec, _ = git("show", "%s:sdd/decisoes/%s.md" % (REF, FICHA_ID))   # F62 s2
    if rc == 0:
        imprimir_decisoes(texto_dec, FICHA_ID)
    rc, texto_fat, _ = git("show", "%s:sdd/fatias/%s.md" % (REF, FICHA_ID))   # F62 s3 (Decision 7d)
    if rc != 0:
        sys.exit(0)
    FATIAS_PEDIDO = texto_fat   # segue para a fila e a derivação (só desta frente); o bloco sai depois


def sem_derivar():
    """F62 s3: sem a fila, ou com ela fora do molde, o ficha --prompt mostra as fatias como o arquivo diz e sai 0."""
    if FATIAS_PEDIDO is not None:
        imprimir_fatias_prompt(FICHA_ID, FATIAS_PEDIDO)
        sys.exit(0)



if ENSAIO:
    try:
        rc, TEXTO = 0, open(ENSAIO, encoding="utf-8", errors="replace").read()
    except OSError:
        uso("não consegui ler a fila de ensaio %s" % ENSAIO, "confira o caminho do --fila.")
else:
    rc, TEXTO, _ = git("show", REF + ":" + FILA)
if rc != 0:
    sem_derivar()
    print("sem %s em %s: o roadmap não está em uso neste projeto." % (FILA, REF_NOME))
    print("RESULTADO: PULADO")
    sys.exit(11)
if CMD == "ref":   # F53 s2 (Decision 5): a ref da fila num lugar só, também com a fila vazia
    print("REF: %s" % REF_NOME)
    fim(0, "OK")


# --- leitor estrito da fila (Decision 3) --------------------------------------------------------------------------
class Frente:
    def __init__(self, fid, nome, linha):
        self.id, self.nome, self.linha = fid, nome, linha
        self.features, self.depois = [], []     # depois: [(id, linha)]
        self.branch = self.proxima = self.porque = self.decisao = self.apetite = None   # apetite: (horas, data)
        self.prioridade = self.esforco = None   # F38: códigos do JSON (alta|media|baixa, formiga|girafa|elefante)
        self.vistas = {}


ERROS = []        # (linha, motivo, conserto)
REFERENCIAS = []  # erros de referência: também bloqueiam o proximo


def erro(n, motivo, conserto, referencia=False):
    (REFERENCIAS if referencia else ERROS).append((n, motivo, conserto))


def ler_fila(texto):
    formato, corte, frentes, atual = None, None, [], None
    if texto.startswith("\ufeff"):
        texto = texto[1:]   # BOM de editor do Windows: não faz parte da fila
    for n, cru in enumerate(texto.splitlines(), 1):
        s = cru.rstrip("\r")
        t = s.strip()
        if not t:
            continue
        if t.startswith("<!--") and t.endswith("-->"):
            continue
        if atual is None and formato is None and (t == "#" or t.startswith("# ") or t.startswith(">")):
            continue
        if atual is None and t.startswith(">"):
            continue
        m = re.match(r"^formato:\s*(.*)$", t)
        if formato is None:
            if not m:
                erro(n, 'falta "formato: 1" antes da primeira frente', 'escreva "formato: 1" na primeira linha depois do título.')
                formato = "?"
            else:
                formato = m.group(1).strip()
                if formato != "1":
                    erro(n, 'formato "%s" desconhecido' % formato, 'use "formato: 1", o único que esta versão lê; ' + NOVA)
                continue
        elif m:
            erro(n, '"formato:" repetido', "deixe uma linha de formato só, no topo.")
            continue
        m = re.match(r"^corte:\s*(.*)$", t)
        if m and atual is None:
            if corte:
                erro(n, '"corte:" repetido', "deixe uma linha de corte só.")
            corte = (m.group(1).strip(), n)
            if not corte[0]:
                erro(n, '"corte:" sem valor', "escreva uma tag (v2.30.0) ou uma data (AAAA-MM-DD), ou apague a linha.")
            continue
        m = re.match(r"^##\s+(\S+)\s*(.*)$", s)
        if m:
            fid, nome = m.group(1), m.group(2).strip()
            if not ID.match(fid):
                erro(n, 'id de frente fora do molde: "%s"' % fid, "use só letras, números e _ no id (ex.: F33).")
            elif any(f.id == fid for f in frentes):
                erro(n, 'frente %s repetida' % fid, "cada frente aparece uma vez; junte as duas linhas.")
            atual = Frente(fid, nome or fid, n)
            frentes.append(atual)
            continue
        m = re.match(r"^-\s+([^:]+):\s*(.*)$", s)
        if m and atual is not None:
            chave, valor = m.group(1), m.group(2).strip()
            chave = SINONIMO.get(unicodedata.normalize("NFC", chave), chave)
            if not s.startswith("- ") or chave != chave.strip():
                erro(n, 'linha de chave fora do formato: "%s"' % t[:60],
                     'escreva "- <chave>: <valor>": hífen, um espaço, a chave em minúsculas e os dois-pontos colados.')
                continue
            if chave not in CHAVES:
                erro(n, 'chave "%s" desconhecida' % chave,
                     "as chaves são features, depois de, branch, proxima, por que, apetite, prioridade, esforco e "
                     "decisao; o estado não se "
                     "escreve, o roadmap.sh estado o mostra; " + NOVA)
                continue
            if chave in atual.vistas:
                erro(n, 'chave "%s" repetida na frente %s' % (chave, atual.id), "deixe uma linha só por chave.")
                continue
            atual.vistas[chave] = n
            if not valor:
                erro(n, 'chave "%s" sem valor' % chave, "preencha o valor ou apague a linha.")
                continue
            if chave == "features":
                for x in [i.strip() for i in valor.split(",") if i.strip()]:
                    if NOME.match(x):
                        atual.features.append((x, n))
                    else:
                        erro(n, 'nome de feature fora do molde: "%s"' % x,
                             "use só letras, números, _, ., / e -, separando as features por vírgula.")
            elif chave == "depois de":
                for x in [i.strip() for i in valor.split(",") if i.strip()]:
                    if ID.match(x):
                        atual.depois.append((x, n))
                    else:
                        erro(n, 'id fora do molde em "depois de": "%s"' % x, "use o id de uma frente da fila (ex.: F33).")
            elif chave == "branch":
                if NOME.match(valor) and ".." not in valor:
                    atual.branch = valor
                else:
                    erro(n, 'nome de branch fora do molde: "%s"' % valor,
                         "use o nome da branch como o git mostra, sem espaço e sem começar por -.")
            elif chave == "decisao":
                d = DECISAO.match(valor)
                ok = False
                if d:
                    try:
                        datetime.date.fromisoformat(d.group(2)); ok = True
                    except ValueError:
                        pass
                if ok:
                    atual.decisao = valor
                else:
                    erro(n, 'decisao fora do molde: "%s"' % valor,
                         'escreva "decisao: encerrada AAAA-MM-DD, motivo" ou "decisao: descartada AAAA-MM-DD, motivo"; '
                         "em espera é posição na fila, não decisão.")
            elif chave == "apetite":
                a = APETITE.match(unicodedata.normalize("NFC", valor))   # "até" com o acento separado também vale
                ok = bool(a and (a.group(1) or a.group(2)) and (not a.group(1) or int(a.group(1)) >= 1))
                if ok and a.group(2):
                    try:
                        datetime.date.fromisoformat(a.group(2))
                    except ValueError:
                        ok = False
                if ok:
                    atual.apetite = (int(a.group(1)) if a.group(1) else None, a.group(2))
                else:
                    erro(n, 'apetite fora do molde: "%s"' % valor,
                         'escreva "apetite: 20 h", "apetite: até 2026-12-15" ou os dois ("apetite: 20 h até 2026-12-15"); '
                         "horas de 1 a 9999, data que existe.")
            elif chave == "prioridade":
                v = PRIORIDADE.get(unicodedata.normalize("NFC", valor).lower())
                if v:
                    atual.prioridade = v
                else:
                    erro(n, 'prioridade fora da lista: "%s"' % valor,
                         'escreva "prioridade: alta", "prioridade: média" ou "prioridade: baixa"; a prioridade é '
                         "etiqueta e não muda a ordem.")
            elif chave == "esforco":
                v = unicodedata.normalize("NFC", valor).lower()
                if v in ESFORCO:
                    atual.esforco = v
                else:
                    erro(n, 'esforço fora da lista: "%s"' % valor,
                         'escreva "esforco: formiga" (até 1 dia), "esforco: girafa" (2 a 5 dias) ou '
                         '"esforco: elefante" (mais de 1 semana).')
            elif chave == "proxima":
                atual.proxima = valor
            elif chave == "por que":
                atual.porque = valor
            continue
        erro(n, 'linha fora do formato: "%s"' % t[:60],
             'use "## <ID> <nome>" para abrir uma frente e "- <chave>: <valor>" dentro dela.')
    if formato is None:
        erro(1, 'falta "formato: 1"', 'escreva "formato: 1" no topo da fila.')
    dono = {}
    for f in frentes:
        if not f.features:
            erro(f.linha, 'a frente %s não tem "features:"' % f.id,
                 'liste as features da frente: "- features: F33_ROADMAP" (uma ao menos).')
        for x, n in f.features:
            if x in dono and dono[x] != f.id:
                erro(n, "a feature %s já está na frente %s" % (x, dono[x]), "uma feature pertence a uma frente só.")
            elif x in dono:
                erro(n, "a feature %s aparece duas vezes na frente %s" % (x, f.id), "deixe uma vez só.")
            dono.setdefault(x, f.id)
    ids = {f.id for f in frentes}
    for f in frentes:
        for dep, n in f.depois:
            if dep not in ids:
                erro(n, '"depois de: %s" aponta para uma frente que não está na fila.' % dep,
                     "corrija para uma frente existente ou apague a linha.", referencia=True)
    deps = {f.id: [d for d, _ in f.depois if d in ids] for f in frentes}
    linha_dep = {(f.id, d): n for f in frentes for d, n in f.depois}
    for f in frentes:
        caminho, vistos, pilha = None, set(), [(f.id, [f.id])]
        while pilha and caminho is None:
            no, rota = pilha.pop()
            for d in deps.get(no, []):
                if d == f.id:
                    caminho = rota + [d]
                    break
                if d not in vistos:
                    vistos.add(d)
                    pilha.append((d, rota + [d]))
        if caminho:
            erro(linha_dep[(f.id, caminho[1])], 'dependência circular: %s' % " → ".join(caminho),
                 'tire um dos "depois de": uma fila em círculo nunca anda.', referencia=True)
    return corte, frentes


CORTE, FRENTES = ler_fila(TEXTO)


def imprimir_erros(lista):
    for n, motivo, conserto in lista:
        if motivo.endswith("."):
            print("🛑 ERRO · %s, linha %d: %s" % (FILA, n, motivo))
        else:
            print("🛑 ERRO · %s, linha %d: %s." % (FILA, n, motivo))
        print("    → " + conserto)


if ERROS:
    sem_derivar()
    imprimir_erros(ERROS + REFERENCIAS)
    print("")
    print(plural(len(ERROS) + len(REFERENCIAS), "erro", "erros"))
    fim(2, "REPROVOU", None if CMD == "lint" else "rode bash sdd/bin/roadmap.sh lint e corrija a fila na branch %s." % PADRAO)


# --- código da feature e da fatia (F59 s2, Decision 1) --------------------------------------------------------------
def posicao(x):
    """(frente, k) da feature x na fila, k a partir de 1; None fora da fila."""
    for f in FRENTES:
        for k, (y, _) in enumerate(f.features, 1):
            if y == x:
                return f, k
    return None


def codigo_da_feature(x):
    p = posicao(x)
    return "%s.%d" % (p[0].id, p[1]) if p and CODIGO.match(p[0].id) else None


def alvo_do_nome(nome):
    """(feature, fatia): o nome inteiro primeiro (A-002); senão, sem o sufixo _s<m>."""
    if posicao(nome):
        return nome, None
    m = FATIA_DOC.match(nome)
    if m and posicao(m.group(1)):
        return m.group(1), "s" + m.group(2)
    return None, None


if CMD == "codigo":
    feat, fatia = alvo_do_nome(ALVO)
    if feat is None:
        print("a feature %s não está na fila (%s)." % (ALVO, REF_NOME))
        fim(10, "NADA A FAZER", "sem código: grave o DEFINE e o ledger sem ele (a skill sdd-roadmap põe a feature "
            "numa frente).")
    cod = codigo_da_feature(feat)
    if cod is None:
        print("a frente %s tem ID em texto: a feature %s não tem código." % (posicao(feat)[0].id, feat))
        fim(10, "NADA A FAZER", "o código existe nas frentes F<n>; grave o DEFINE e o ledger sem ele.")
    print("CODIGO: %s%s" % (cod, "/" + fatia if fatia else ""))
    fim(0, "OK")


# --- decisões que estão no texto das fichas (F73, Decision 3) ---------------------------------------------------------
def itens_de_decisoes(texto_ficha):
    """Os itens de "## Decisões": cada marcador (- , * , 1. ) começa um item e as linhas seguintes do mesmo parágrafo
    se juntam a ele; parágrafo sem marcador é um item. Fora: comentário HTML, marcador que só tinha comentário. CRLF é
    LF; a seção acaba no próximo "## " fora de comentário e de cerca de código (a cerca fecha só com o mesmo caractere,
    pelo menos tantos quanto abriram e nada mais na linha); dentro da cerca, "<!--" é texto do bloco."""
    if texto_ficha.startswith("\ufeff"):
        texto_ficha = texto_ficha[1:]
    linhas, dentro, cerca, comentario = [], False, None, False
    for l in texto_ficha.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if cerca is None:   # comentário HTML só fora de cerca: dentro dela, "<!--" é texto do bloco
            if comentario:
                if "-->" not in l:
                    continue
                l, comentario = l.split("-->", 1)[1], False
            l = re.sub(r"<!--.*?-->", "", l)
            if "<!--" in l:
                l, comentario = l.split("<!--", 1)[0], True
                if not l.strip():
                    continue
        m = re.match(r" {0,3}(`{3,}|~{3,})", l)
        if m and cerca is None:
            cerca = m.group(1)
        elif (m and cerca and m.group(1)[0] == cerca[0] and len(m.group(1)) >= len(cerca)
              and not l.strip(cerca[0] + " \t")):
            cerca = None
        elif cerca is None and re.match(r"## ", l):
            dentro = unicodedata.normalize("NFC", l.rstrip()) == "## Decisões"
            continue
        if dentro:
            linhas.append(l)
    limpo = "\n".join(linhas)
    itens, atual = [], None
    for linha in limpo.split("\n"):
        s = linha.strip()
        m = re.match(r"(?:[-*]|\d+\.)(?:\s+(.*)|$)", s)
        if not s or (m and not (m.group(1) or "").strip()):
            atual = None
            continue
        if m or atual is None:
            atual = [m.group(1) if m else s]
            itens.append(atual)
        else:
            atual.append(s)
    return [re.sub(r"\s+", " ", " ".join(i)).strip() for i in itens]


if CMD == "decisoes" and NA_FICHA:
    dec = modulo_decisoes()
    if dec is None:
        uso("falta sdd/bin/decisoes.py ao lado do roadmap.sh", "o init do sdd-open completa o que falta em sdd/bin/.")
    if FICHA_ID is not None:
        rc, texto_ficha, _ = git("show", "%s:%s/%s.md" % (REF, FICHAS, FICHA_ID))
        if rc != 0:
            print("a frente %s não tem ficha em %s (%s/%s.md)." % (FICHA_ID, REF_NOME, FICHAS, FICHA_ID))
            fim(11, "PULADO", "sem ficha, não há texto de decisões a passar para o registro.")
        textos = [(FICHA_ID, texto_ficha)]
    else:
        textos = []
        for f in FRENTES:
            rc, texto_ficha, _ = git("show", "%s:%s/%s.md" % (REF, FICHAS, f.id))
            if rc == 0:
                textos.append((f.id, texto_ficha))
    total = 0
    for fid, texto_ficha in textos:
        itens = itens_de_decisoes(texto_ficha)
        if not itens:
            continue
        for k, texto in enumerate(itens, 1):
            print("%s · %d · %s" % (fid, k, texto))
        total += len(itens)
        rc, texto_dec, _ = git("show", "%s:%s/%s.md" % (REF, dec.PASTA, fid))
        n = len(dec.ler(texto_dec)[0]) if rc == 0 else 0
        print("%s: %d decisão(ões) no registro %s/%s.md" % (fid, n, dec.PASTA, fid))
    if not total:
        print("nenhuma decisão no texto de \"## Decisões\" das fichas em %s." % REF_NOME)
        fim(10, "NADA A FAZER", "o registro datado (sdd/decisoes/<ID>.md) é o lugar das decisões novas.")
    fim(0, "OK", "para passar uma ao registro, com o OK da pessoa: bash sdd/bin/roadmap-gravar.sh decisao <ID> --texto "
        "\"…\" (a skill sdd-roadmap conduz, uma por vez).")


# --- leitura do disco (Decisions 4 a 7) ---------------------------------------------------------------------------
def info_commit(ref):
    out = git_ok("log", "-1", "--format=%ct%x09%cd", "--date=format:%d/%m", ref)
    ts, d = out.strip().split("\t")
    return int(ts), d


def dia_iso(ref):
    return git_ok("log", "-1", "--format=%ci", ref).strip()[:10]   # %ci existe no git 2.20; o placeholder curto de data só no 2.25


def resolver_corte():
    if not CORTE or not CORTE[0]:
        return None, None
    valor = CORTE[0]
    sha = ""
    if re.match(r"^\d{4}-\d{2}-\d{2}$", valor):
        try:
            datetime.date.fromisoformat(valor)
            for l in git_ok("log", "--format=%H%x09%ci", REF).splitlines():   # %ci: a data no fuso do commit
                h, dia_c = l.split("\t")
                dia_c = dia_c[:10]
                if dia_c <= valor:
                    sha = h
                    break
        except ValueError:
            sha = ""
    else:
        rc, out, _ = git("rev-parse", "--verify", "-q", "refs/tags/" + valor + "^{commit}")
        sha = out.strip() if rc == 0 else ""
        if sha and git("merge-base", "--is-ancestor", sha, REF)[0] != 0:
            sha = ""
    if not sha:
        erro(CORTE[1], 'corte "%s" não resolve num commit da %s' % (valor, PADRAO),
             "use uma tag da %s ou uma data (AAAA-MM-DD) a partir do 1º commit." % PADRAO, referencia=True)
        return None, None
    return sha, set(git_ok("rev-list", sha).split())


CORTE_SHA, ANTES = resolver_corte()
if SO_FILA:
    if REFERENCIAS:
        imprimir_erros(REFERENCIAS)
        print("")
        print(plural(len(REFERENCIAS), "erro", "erros"))
        fim(2, "REPROVOU")
    print("fila válida: %s, nada do disco conferido (--so-fila)." % plural(len(FRENTES), "frente", "frentes"))
    fim(0, "OK")


class Feat:
    def __init__(self):
        self.fases = {}      # fase -> caminho
        self.ledgers = {}    # caminho -> dict


def feature_do_caminho(p):
    m = RE_DOC.match(p)
    if m:
        return m.group(2), PREFIXO[m.group(1)]
    m = RE_ARQ.match(p)
    if m and m.group(3) == m.group(1):
        return m.group(1), PREFIXO[m.group(2)]
    m = RE_REL.match(p)
    if m:
        return m.group(1), "Build"
    m = RE_LED.match(p)
    if m and not m.group(2).startswith("CURATOR"):
        return m.group(1), "Release"
    return None, None


def arvore(ref):
    feats = {}
    for p in git_ok("ls-tree", "-r", "--name-only", ref, "--", *PASTAS).splitlines():
        f, fase = feature_do_caminho(p)
        if not f:
            continue
        x = feats.setdefault(f, Feat())
        if fase == "Release":
            x.ledgers[p] = None
        elif fase not in x.fases or p.startswith("sdd/features/") or p.startswith("sdd/reports/"):
            x.fases[fase] = p
    return feats


def ler_ledgers(ref, feats, quais):
    pedidos = [(f, p) for f in quais if f in feats for p in feats[f].ledgers]
    if not pedidos:
        return
    entrada = "".join("%s:%s\n" % (ref, p) for _, p in pedidos).encode("utf-8")
    r = subprocess.run(["git", "cat-file", "--batch"], cwd=RAIZ, input=entrada, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if r.returncode != 0:
        uso("git cat-file falhou ao ler os ledgers", "confira o repositório e rode de novo.")
    out, i = r.stdout, 0
    for f, p in pedidos:
        fim_cab = out.index(b"\n", i)
        cab = out[i:fim_cab].split()
        i = fim_cab + 1
        campos = {}
        if len(cab) == 3 and cab[1] == b"blob":
            tam = int(cab[2])
            corpo = out[i:i + tam].decode("utf-8", errors="replace")
            i += tam + 1
            for l in corpo.splitlines():
                m = re.match(r"^(estado|slice_id|versao|data|feature_codigo):\s*(.*?)\s*(#.*)?$", l)
                if m:
                    campos[m.group(1)] = m.group(2).strip("\"'")
        nome = os.path.basename(p)[:-5]
        mn = RE_LED_NOME.match(nome)
        campos.setdefault("slice_id", mn.group(1) if mn else nome)
        rotulo = campos.get("versao") or (mn.group(2) if mn else "")
        if rotulo and re.match(r"^\d+(\.\d+)+$", rotulo):
            rotulo = "v" + rotulo
        if not rotulo or rotulo == "v":
            rotulo = campos.get("data", "")
        campos["rotulo"] = rotulo
        numeros = tuple(int(x) for x in re.findall(r"\d+", campos.get("versao") or (mn.group(2) if mn else "")))
        data = campos.get("data") or (mn.group(2) if mn and re.match(r"^\d{4}-\d{2}-\d{2}$", mn.group(2)) else "")
        campos["chave"] = (data, numeros, nome)   # data de dentro, senão a do nome (revisão rodada 2, R1)
        campos["caminho"] = p
        feats[f].ledgers[p] = campos


PRINCIPAL = arvore(REF)
LEDGERS_DA_PADRAO = {p for x in PRINCIPAL.values() for p in x.ledgers}   # F59 s2: o lint confere só os da padrão

# branches (Decision 7)
merged = set(git_ok("for-each-ref", "--format=%(refname)", "--merged=" + REF, "refs/heads", "refs/remotes/origin").split())
BRANCHES = {}   # nome curto (sem origin/) -> dict
for l in git_ok("for-each-ref", "--format=%(refname)%09%(objectname)%09%(committerdate:unix)%09"
                "%(committerdate:format:%d/%m)%09%(committerdate:short)", "refs/heads", "refs/remotes/origin").splitlines():
    ref, sha, ts, d, iso = l.split("\t")
    if ref.endswith("/HEAD") or ref == REF or ref == "refs/heads/" + PADRAO:
        continue
    if ref.startswith("refs/heads/"):
        curto, mostra = ref[len("refs/heads/"):], ref[len("refs/heads/"):]
    else:
        curto = ref[len("refs/remotes/origin/"):]
        mostra = "origin/" + curto
        if curto in BRANCHES:
            b = BRANCHES[curto]
            if ref not in merged and not b["aberta"]:   # a local já está na padrão, a remota não: vale a aberta
                b.update({"ref": ref, "sha": sha, "ts": int(ts or 0), "dia": d, "iso": iso, "mostra": mostra,
                          "aberta": True})
            continue
    if curto == PADRAO:
        continue
    BRANCHES[curto] = {"ref": ref, "sha": sha, "ts": int(ts or 0), "dia": d, "iso": iso, "mostra": mostra,
                       "aberta": ref not in merged, "wt": None}
WORKTREES = []
bloco = {}
for l in git_ok("worktree", "list", "--porcelain").splitlines() + [""]:
    if not l.strip():
        if bloco:
            WORKTREES.append(bloco)
        bloco = {}
        continue
    k, _, v = l.partition(" ")
    bloco[k] = v
WT = []
for w in WORKTREES:
    if "prunable" in w or "bare" in w:
        continue
    b = w.get("branch", "")
    b = b[len("refs/heads/"):] if b.startswith("refs/heads/") else ""
    if b == PADRAO:
        continue
    w["curto"] = b
    if b and b in BRANCHES:
        BRANCHES[b]["wt"] = w["worktree"]
    WT.append(w)


def aberta_no_disco(f):
    if not f.branch:
        return None
    b = BRANCHES.get(f.branch)
    if not b:
        return None
    if b["wt"]:
        return "worktree", b
    if b["aberta"]:
        return "branch", b
    return None


# feature por frente: árvore da branch aberta (M3) unida à da padrão
ARV_BRANCH = {}


def feats_da_frente(f):
    disco = aberta_no_disco(f)
    base = {x: PRINCIPAL[x] for x, _ in f.features if x in PRINCIPAL}
    if disco:
        ref = disco[1]["ref"]
        if ref not in ARV_BRANCH:
            ARV_BRANCH[ref] = arvore(ref)
            ler_ledgers(ref, ARV_BRANCH[ref], [x for x, _ in f.features])
        for x, _ in f.features:
            if x in ARV_BRANCH[ref]:
                y = ARV_BRANCH[ref][x]
                z = base.setdefault(x, Feat())
                if z is not y:
                    for fase, p in y.fases.items():
                        z.fases.setdefault(fase, p)
                    for p, c in y.ledgers.items():
                        if c is not None:
                            z.ledgers.setdefault(p, c)
                        else:
                            z.ledgers.setdefault(p, None)
    return base


if CMD in ("ficha", "fatias") and FICHA_ID not in {f.id for f in FRENTES}:   # F62 s3
    sem_derivar()
    print("a frente %s não está na fila (%s em %s)." % (FICHA_ID, FILA, REF_NOME))
    fim(2, "REPROVOU", "veja as frentes com: bash sdd/bin/roadmap.sh estado.")
if CMD in ("ficha", "fatias"):
    FRENTES_DERIVADAS = [f for f in FRENTES if f.id == FICHA_ID]   # Decision 7d: só a frente pedida
else:
    FRENTES_DERIVADAS = FRENTES
ler_ledgers(REF, PRINCIPAL, [x for f in FRENTES_DERIVADAS for x, _ in f.features])


def ultimo(feat):
    vals = [c for c in feat.ledgers.values() if c]
    return max(vals, key=lambda c: c["chave"]) if vals else None


DER = {}
CAMINHO_FATIA = {}   # frente -> documento da fase atual, lido da branch da fatia aberta


def fatia_aberta(f, disco, ledgers, ults, atual):
    """Decision 5 da S3: a branch aberta, com commits fora da padrão e nascida depois do último ledger da frente (ele já
    está na base comum), é a fatia nova: a fase é a do documento de fase mais avançado que a branch acrescentou ou mudou
    desde a base, entre as features da frente; sem nenhum, nenhuma fase (a ação é o Brainstorm). Só vale com a frente
    por acabar (algum último ledger que não é shipado) e com a branch sem mexer em ledger da frente."""
    if not disco or not disco[1]["aberta"] or not ledgers or atual[1] != "Release":
        return atual   # com feature sem ledger em curso, o cálculo de hoje já acha a fase (revisão do DESIGN, item 2)
    if all(u and u.get("estado") == "shipado" for u in ults.values()):
        return atual   # tudo shipado: a branch que sobrou é para fechar, não uma fatia nova (S1, revisão C3)
    mb = git("merge-base", disco[1]["sha"], REF)[1].strip()
    if not mb or git("cat-file", "-e", mb + ":" + ledgers[-1]["caminho"])[0] != 0:
        return atual
    nomes = [x for x, _ in f.features]
    mais = {}
    for l in git_ok("diff", "--name-status", "--no-renames", mb, disco[1]["sha"], "--", *PASTAS).splitlines():
        st, _, p = l.partition("\t")
        x, fz = feature_do_caminho(p.strip())
        if x in nomes and fz == "Release":
            return atual   # a branch mexe num ledger da frente: é a que publica, não uma fatia nova (revisão D1, N1)
        if st[:1] not in ("A", "M") or p.startswith("sdd/archive/"):
            continue       # apagado ou arquivado não é documento da fatia nova (revisão do código, item 1)
        if x in nomes and (x not in mais or FASES.index(fz) > FASES.index(mais[x][0])):
            mais[x] = (fz, p.strip())
    if not mais and any(u and u.get("estado") == "pausa" for u in ults.values()):
        return atual   # fatia em pausa e nada escrito ainda: vale a próxima da fila (revisão do DESIGN, item 5)
    corrente, fase = None, None
    for x in nomes:   # empate: a listada por último na fila
        if x in mais and (fase is None or FASES.index(mais[x][0]) >= FASES.index(fase)):
            corrente, fase = x, mais[x][0]
    if corrente:
        CAMINHO_FATIA[f.id] = mais[corrente][1]   # o documento da branch, não o da padrão (revisão do DESIGN, item 1)
    return corrente, fase


def derivar(f):
    feats = feats_da_frente(f)
    disco = aberta_no_disco(f)
    ults = {x: ultimo(feats[x]) for x, _ in f.features if x in feats}
    tem_algo = any(feats[x].fases or feats[x].ledgers for x in feats)
    pausa = any(u and u.get("estado") != "shipado" and u.get("estado") != "parcial" for u in ults.values())
    todos_ship = bool(f.features) and all(ults.get(x) and ults[x].get("estado") == "shipado" for x, _ in f.features)
    encerrada = bool(f.decisao or todos_ship) and not disco and not pausa
    comecada = tem_algo or bool(disco)
    estado = "encerrada" if encerrada else ("aberta" if comecada else "sem começar")
    # feature corrente (Decision 5): a mais avançada sem ledger; senão a de ledger mais recente
    corrente, fase = None, None
    for x, _ in f.features:
        if x not in feats or feats[x].ledgers or not feats[x].fases:
            continue
        fx = max(feats[x].fases, key=FASES.index)
        if fase is None or FASES.index(fx) >= FASES.index(fase):
            corrente, fase = x, fx
    pendente = [x for x, _ in f.features if x not in feats or not (feats[x].fases or feats[x].ledgers)]
    if corrente is None and pendente and tem_algo:
        corrente, fase = pendente[-1], None   # feature listada sem nada no disco: a frente não acabou
    elif corrente is None:
        melhor = None
        for x, _ in f.features:
            u = ults.get(x)
            if u and (melhor is None or u["chave"] >= melhor[1]["chave"]):
                melhor = (x, u)
        if melhor:
            corrente, fase = melhor[0], "Release"
    ledgers = sorted([c for x in feats for c in feats[x].ledgers.values() if c], key=lambda c: c["chave"])
    caminhos = [p for x in feats for p in list(feats[x].fases.values()) + list(feats[x].ledgers.keys())]
    corrente, fase = fatia_aberta(f, disco, ledgers, ults, (corrente, fase))
    ts, d, iso = 0, None, None
    if caminhos:
        out = git_ok("log", "-1", "--format=%ct%x09%cd%x09%ci", "--date=format:%d/%m", REF, "--",
                     *sorted(set(caminhos))).strip()
        if out:
            t, dd, iso = out.split("\t")
            ts, d, iso = int(t), dd, iso[:10]
    if disco and disco[1]["ts"] >= ts:
        ts, d, iso = disco[1]["ts"], disco[1]["dia"], disco[1]["iso"]
    DER[f.id] = {"estado": estado, "fase": fase, "corrente": corrente, "feats": feats, "ults": ults,
                 "ledgers": ledgers, "disco": disco, "dia": d, "iso": iso, "comecada": comecada}


for f in FRENTES_DERIVADAS:
    derivar(f)
POR_ID = {f.id: f for f in FRENTES}


# --- fatias planejadas (F62 s3, Decision 7) ---------------------------------------------------------------------
_FAT_NA_REF = None


def fatias_lidas(fid):
    """(fatias, erros) de sdd/fatias/<fid>.md na ref, ou None sem o arquivo (ou sem o módulo). O quadro e o --json
    nunca chamam (Decision 7e)."""
    global _FAT_NA_REF
    if _FAT_NA_REF is None:
        _FAT_NA_REF = {os.path.basename(n)[:-3] for n in git_ok("ls-tree", "--name-only", REF, "--",
                                                               "sdd/fatias/").splitlines() if n.endswith(".md")}
    fat = modulo_fatias()
    if fid not in _FAT_NA_REF or fat is None:
        return None
    rc, texto, _ = git("show", "%s:sdd/fatias/%s.md" % (REF, fid))
    return fat.ler(texto) if rc == 0 else None


def publicadas_da_frente(f):
    """{m: ledger} das fatias publicadas por qualquer feature da frente, o ledger mais recente de cada (o que saiu
    por uma feature anterior continua publicado)."""
    d = DER[f.id]
    pub = {}
    for feat in (x for x, _ in f.features if x in d["feats"]):
        for c in d["feats"][feat].ledgers.values():
            m = re.match(r"^s([1-9][0-9]*)$", (c or {}).get("slice_id", ""))
            if m and (int(m.group(1)) not in pub or c["chave"] >= pub[int(m.group(1))]["chave"]):
                pub[int(m.group(1))] = c
    return pub


def estado_das_fatias(f, lidas):
    """{m: estado} de cada linha do arquivo: descartada > publicada > em construção (documento de fase da fatia na
    padrão ou na branch aberta da frente; o sem sufixo é a s1) > planejada."""
    d = DER[f.id]
    pub = publicadas_da_frente(f)
    arvores = [PRINCIPAL] + ([ARV_BRANCH.get(d["disco"][1]["ref"], {})] if d["disco"] else [])
    est = {}
    for x in lidas:
        docs = [feat if x.m == 1 else "%s_s%d" % (feat, x.m) for feat, _ in f.features]
        if x.descarte:
            est[x.m] = "descartada %s: %s" % x.descarte
        elif x.m in pub:
            c = pub[x.m]
            est[x.m] = "publicada %s%s" % (c["rotulo"], "" if c.get("estado") == "shipado" else
                                           " (%s)" % (c.get("estado") or "sem estado"))
        elif any(n in a and a[n].fases for a in arvores for n in docs):
            est[x.m] = "em construção"
        else:
            est[x.m] = "planejada"
    return est


def so_ledger_da_frente(f, lidas):
    """As linhas "s<m> · publicada <rótulo>[ (estado)]" das publicadas que não estão no arquivo, em ordem."""
    pub = publicadas_da_frente(f)
    no_arquivo = {x.m for x in lidas}
    return ["s%d · publicada %s%s" % (m, pub[m]["rotulo"], "" if pub[m].get("estado") == "shipado" else
                                      " (%s)" % (pub[m].get("estado") or "sem estado"))
            for m in sorted(pub) if m not in no_arquivo]


def primeira_planejada(f):
    lidas = fatias_lidas(f.id)
    if not lidas:
        return None
    est = estado_das_fatias(f, lidas[0])
    return next((x for x in lidas[0] if est[x.m] == "planejada"), None)


if CMD == "ficha":   # só chega aqui com FATIAS_PEDIDO (Decision 7d)
    f = POR_ID[FICHA_ID]
    lidas, _ = modulo_fatias().ler(FATIAS_PEDIDO) if modulo_fatias() else ([], [])
    imprimir_fatias_prompt(FICHA_ID, FATIAS_PEDIDO, estado_das_fatias(f, lidas), so_ledger_da_frente(f, lidas),
                           {x.m for x in lidas} | set(publicadas_da_frente(f)))
    sys.exit(0)

if CMD == "fatias":
    f = POR_ID[FICHA_ID]
    if modulo_fatias() is None:
        uso("falta sdd/bin/fatias.py ao lado do roadmap.sh", "o init do sdd-open completa o que falta em sdd/bin/.")
    lidas, erros_fat = fatias_lidas(FICHA_ID) or ([], [])
    pub = publicadas_da_frente(f)
    so_ledger = so_ledger_da_frente(f, lidas)
    if not lidas and not so_ledger and not erros_fat:
        print("a frente %s não tem fatias (nem ledger de fatia, nem sdd/fatias/%s.md em %s)." % (FICHA_ID, FICHA_ID,
                                                                                               REF_NOME))
        fim(10, "NADA A FAZER", "para planejar uma: bash sdd/bin/roadmap-gravar.sh fatia %s --nome \"…\" --entrega "
            "\"…\" --simples \"…\" (a skill sdd-roadmap conduz)." % FICHA_ID)
    for l in so_ledger:
        print(l)
    est = estado_das_fatias(f, lidas)
    existem = {x.m for x in lidas} | set(pub)
    for x in lidas:
        print(linha_fatia(x, est[x.m], existem))
    if erros_fat:
        for n, motivo in erros_fat:
            print("🔴 sdd/fatias/%s.md:%d · %s" % (FICHA_ID, n, motivo))
        fim(2, "REPROVOU", "as linhas fora do molde não são lidas; corrija o arquivo com a pessoa, na branch padrão.")
    fim(0, "OK")


def fichas_da_padrao():
    """F38: {id: resumo público} das frentes com ficha válida em <REF>:sdd/frentes/<ID>.md, e a lista das ruins
    (para o lint). Lida da padrão, como a fila; nunca entra na derivação do estado (não é documento de fase)."""
    nomes = git_ok("ls-tree", "-r", "--name-only", REF, "--", FICHAS + "/").splitlines()
    boas, ruins, soltas = {}, [], []
    for nome in sorted(nomes):
        m = re.match(r"^" + re.escape(FICHAS) + r"/([A-Za-z0-9_]+)\.md$", nome)
        if not m or m.group(1) not in POR_ID:
            soltas.append(nome)
            continue
        rc, texto, _ = git("show", REF + ":" + nome)
        secoes, erros = ler_ficha(texto) if rc == 0 else ({}, [(0, "ilegível", "")])
        if erros:
            ruins.append((nome, erros))
            continue
        boas[m.group(1)] = resumo_publico(secoes)
    return boas, ruins, soltas


FICHA, FICHAS_RUINS, FICHAS_SOLTAS = fichas_da_padrao()

ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def data_valida(texto):
    """F40: 'AAAA-MM-DD' de uma data que existe, senão None (o JSON nunca leva data fora do molde)."""
    if not texto or not ISO.match(texto):
        return None
    try:
        datetime.date.fromisoformat(texto)
    except ValueError:
        return None
    return texto


def primeiro_commit(*args):
    """F40: a data (commit date, AAAA-MM-DD) do commit mais antigo da padrão que casa com os filtros, ou None."""
    out = git_ok("log", "--reverse", "--format=%ci", REF, *args).splitlines()   # %ci: a data no fuso do commit (o placeholder curto só existe no git 2.25)
    return data_valida(out[0].strip()[:10]) if out else None


PRIMEIRO_DA_FRENTE = {}


def primeiro_da_frente(fid):
    """F59: (sha, data) do primeiro commit da padrão em que a fila ganhou o título "## <ID> ", ou (None, None).
    Com cache: o cadastro do JSON (F40) e o aviso de código fora do molde (lint) leem o mesmo commit."""
    if fid not in PRIMEIRO_DA_FRENTE:
        out = git_ok("log", "--reverse", "--format=%H %ci", REF, "-G", "^## " + fid + "( |$)", "--", FILA).splitlines()
        PRIMEIRO_DA_FRENTE[fid] = (out[0].split(" ", 1)[0], data_valida(out[0].split(" ", 1)[1].strip()[:10])) \
            if out else (None, None)
    return PRIMEIRO_DA_FRENTE[fid]


def cadastro(fid):
    """F40: o primeiro commit da padrão em que a fila ganhou o título "## <ID> " (renomear a frente não muda a data)."""
    return primeiro_da_frente(fid)[1]


def investigacoes_da_padrao():
    """F40: {id: data} das investigações iniciais em <REF>:sdd/investigacoes/<ID>.md, e as soltas (para o lint).
    Só a data sai no JSON: nunca o caminho nem o conteúdo (K2 da F33S3); o caminho é a convenção documentada."""
    nomes = git_ok("ls-tree", "-r", "--name-only", REF, "--", INVESTIGACOES + "/").splitlines()
    datas, soltas = {}, []
    for nome in sorted(nomes):
        m = re.match(r"^" + re.escape(INVESTIGACOES) + r"/([A-Za-z0-9_]+)\.md$", nome)
        x = re.match(r"^" + re.escape(INVESTIGACOES) + r"/([A-Za-z0-9_]+)/[a-z0-9-]{1,60}\.md$", nome)
        if x and x.group(1) in POR_ID:
            continue   # F62 s4: a investigação extra de uma frente da fila (o JSON fica só com a data da principal)
        if not m or m.group(1) not in POR_ID:
            soltas.append(nome)
            continue
        datas[m.group(1)] = primeiro_commit("--diff-filter=A", "--", nome)
    return datas, soltas


INVESTIGACAO, INVESTIGACOES_SOLTAS = investigacoes_da_padrao()


def conclusao(f, d):
    """F40: só na frente encerrada — a data da decisão; sem decisão, a do ledger shipado mais recente."""
    if d["estado"] != "encerrada":
        return None
    dec = DECISAO.match(f.decisao) if f.decisao else None
    if dec:
        return data_valida(dec.group(2))
    datas = [c["chave"][0] for c in d["ledgers"] if c.get("estado") == "shipado" and data_valida(c["chave"][0])]
    return max(datas) if datas else None


def descartada(f):
    return bool(f.decisao) and f.decisao.startswith("descartada")


def satisfeita(dep):
    """Dependência satisfeita: encerrada e não descartada (K5: descartar não é entregar)."""
    return dep in DER and DER[dep]["estado"] == "encerrada" and not descartada(POR_ID[dep])


def candidatas():
    # a descartada com a worktree ainda aberta continua "aberta", mas não é trabalho a fazer (revisão D2, item 3)
    return [f for f in FRENTES if DER[f.id]["estado"] != "encerrada" and not descartada(f)
            and all(satisfeita(dep) for dep, _ in f.depois)]


def proxima_frente():
    """A única regra da próxima (P7): a primeira candidata (não encerrada, dependências satisfeitas); se ela não
    começou e há candidata aberta abaixo, a aberta (K6). Devolve (frente, nota)."""
    c = candidatas()
    if not c:
        return None, None
    if DER[c[0].id]["estado"] == "sem começar":
        for f in c[1:]:
            if DER[f.id]["estado"] == "aberta":
                return f, "há frente aberta abaixo de %s: retome-a, ou desça %s na fila." % (c[0].id, c[0].id)
    return c[0], None


def presas_por_descarte():
    """(frente, dependência, linha) de cada frente não encerrada que depende de uma descartada (K5)."""
    out = []
    for f in FRENTES:
        if DER[f.id]["estado"] == "encerrada":
            continue
        for dep, n in f.depois:
            if dep in POR_ID and descartada(POR_ID[dep]):   # aberta ou não: descartada não libera (revisão, item 2)
                out.append((f, dep, n))
    return out


def espera(f):
    return [dep + (" (descartada)" if dep in POR_ID and descartada(POR_ID[dep]) else "")
            for dep, _ in f.depois if not satisfeita(dep)]


def onde(f):
    disco = DER[f.id]["disco"]
    if not disco:
        return None
    return "%s %s" % (disco[0], disco[1]["mostra"])


def proxima_acao(f):
    d = DER[f.id]
    fase, x = d["fase"], d["corrente"]
    caminho = d["feats"][x].fases.get(fase) if x and fase and fase != "Release" else None
    caminho = CAMINHO_FATIA.get(f.id, caminho)
    if fase is None:
        return "Brainstorm", "/sdd-brainstorm"
    if fase == "Escopo":
        return "Brainstorm", "/sdd-brainstorm " + caminho
    seguinte = {"Brainstorm": ("Define", "/sdd-define"), "Define": ("Design", "/sdd-design"),
                "Design": ("Build", "/sdd-build")}
    if fase in seguinte:
        acao, cmd = seguinte[fase]
        return acao, cmd + " " + caminho
    if fase == "Build":
        return "Release", "/sdd-release"
    if any(u and u.get("estado") != "shipado" for u in d["ults"].values()):
        x = None if f.proxima or SAIDA or CMD not in ("estado", "proximo") else primeira_planejada(f)   # F62 s3
        return (f.proxima or ("s%d %s" % (x.m, x.nome) if x else "decidir a próxima fatia")), "/sdd-new-session"
    disco = d["disco"]
    if disco:
        if disco[0] == "worktree":
            return "fechar a worktree %s" % disco[1]["mostra"], "git worktree remove %s" % disco[1]["wt"]
        if disco[1]["mostra"].startswith("origin/"):
            return "apagar a branch remota %s" % disco[1]["mostra"], "git push origin --delete %s" % f.branch
        return ("apagar a branch %s (ela tem commits fora da %s: confira antes)" % (disco[1]["mostra"], PADRAO),
                "git branch -D %s" % disco[1]["mostra"])
    return "decidir: nova fatia ou encerrar a frente", "bash sdd/bin/roadmap.sh estado"


def dia_curto(iso):
    return "%s/%s" % (iso[8:10], iso[5:7])


def texto_apetite(f):
    if not f.apetite:
        return None
    h, d = f.apetite
    return "apetite " + " ".join(x for x in (("%d h" % h) if h else None, ("até " + dia_curto(d)) if d else None) if x)


def partes(f):
    """O que o estado e o quadro dizem de uma frente, na mesma ordem."""
    d = DER[f.id]
    ps = [d["estado"]]
    if d["estado"] != "sem começar" and d["fase"]:
        ps.append("fase " + d["fase"])
    if onde(f):
        ps.append(onde(f))
    if d["estado"] != "encerrada" and espera(f):
        ps.append("espera " + ", ".join(espera(f)))
    if texto_apetite(f):
        ps.append(texto_apetite(f))
    if f.prioridade:
        ps.append("prioridade " + ROTULO_PRIORIDADE[f.prioridade])
    if f.esforco:
        ps.append("esforço %s (%s)" % (f.esforco, ESFORCO[f.esforco]))
    if f.decisao:
        ps.append("decisão: " + f.decisao)
    if d["dia"] and d["estado"] != "sem começar":
        ps.append("último movimento " + d["dia"])
    return ps


def coluna(f, p):
    """K1, K8 (Decision 1 da S3): uma coluna por frente, do mesmo cálculo do estado e do proximo."""
    if descartada(f):
        return "descartada"
    e = DER[f.id]["estado"]
    if e == "encerrada":
        return "publicado"
    if e == "aberta":
        return "em_andamento"
    return "proximo" if f is p else "depois"


def cabecalho(rotulo):
    sha = git_ok("rev-parse", "--short=7", REF).strip()
    cab = "%s · fila lida da %s (%s, %s)" % (rotulo, REF_NOME, sha, info_commit(REF)[1])
    if ENSAIO:
        cab = "%s · ensaio: fila lida de %s · disco da %s (%s, %s)" % (rotulo, ENSAIO, REF_NOME, sha, info_commit(REF)[1])
    if CORTE and CORTE[0]:
        if CORTE_SHA:
            cab += " · corte %s (%s, %s)" % (CORTE[0], git_ok("rev-parse", "--short=7", CORTE_SHA).strip(),
                                              info_commit(CORTE_SHA)[1])
        else:
            cab += " · corte %s (não resolve)" % CORTE[0]
    fh = os.path.join(git_ok("rev-parse", "--git-common-dir").strip(), "FETCH_HEAD")
    fh = fh if os.path.isabs(fh) else os.path.join(RAIZ, fh)
    if REF_NOME.startswith("origin/") and os.path.exists(fh):
        dias = int((datetime.datetime.now().timestamp() - os.path.getmtime(fh)) // 86400)
        cab += " · última busca há %s" % plural(dias, "dia", "dias")
    return cab


def resumo_texto():
    ab = [f.id for f in FRENTES if DER[f.id]["estado"] == "aberta"]
    sc = [f.id for f in FRENTES if DER[f.id]["estado"] == "sem começar"]
    en = [f.id for f in FRENTES if DER[f.id]["estado"] == "encerrada"]
    txt = plural(len(ab), "frente aberta", "frentes abertas") + (" (%s)" % ", ".join(ab) if ab else "")
    txt += " · %d na fila sem começar" % len(sc) + (" (%s)" % ", ".join(sc) if sc else "")
    txt += " · " + plural(len(en), "encerrada", "encerradas")
    return txt


def codigo_da_fatia(c):
    """F59 s2 (Decision 2): F<n>.<k>/s<m> da fatia de um ledger; None sem código ou com slice_id fora de s<m>."""
    m = RE_LED.match(c["caminho"])
    cod = codigo_da_feature(m.group(1)) if m else None
    return "%s/%s" % (cod, c["slice_id"]) if cod and FATIA_LED.match(c["slice_id"]) else None


def documento(cmd, p, nota):
    """K2 (Decision 2 da S3): o mesmo documento para estado e quadro; nada de caminho, comando, máquina ou pessoa."""
    frentes = []
    for i, f in enumerate(FRENTES, 1):
        d = DER[f.id]
        dec = DECISAO.match(f.decisao) if f.decisao else None
        ficha = FICHA.get(f.id)
        frentes.append({
            "id": f.id, "nome": mascarar(f.nome), "posicao": i,
            "estado": {"sem começar": "sem_comecar"}.get(d["estado"], d["estado"]),
            "coluna": coluna(f, p),
            "fase": d["fase"].lower() if d["fase"] else None,
            "features": [x for x, _ in f.features],
            "codigos": {x: codigo_da_feature(x) for x, _ in f.features} if CODIGO.match(f.id) else None,
            "depois_de": [x for x, _ in f.depois],
            "espera": [{"id": x, "descartada": bool(x in POR_ID and descartada(POR_ID[x]))}
                       for x, _ in f.depois if not satisfeita(x)] if d["estado"] != "encerrada" else [],
            "branch": f.branch,
            "onde": {"tipo": d["disco"][0], "remota": d["disco"][1]["mostra"].startswith("origin/")} if d["disco"] else None,
            "ultimo_movimento": d["iso"] if d["estado"] != "sem começar" else None,
            "fatias": [{"slice": c["slice_id"], "rotulo": c["rotulo"], "estado": c.get("estado") or None,
                        "codigo": codigo_da_fatia(c)} for c in d["ledgers"]],
            "proxima": mascarar(f.proxima), "por_que": mascarar(f.porque),
            "decisao": {"tipo": dec.group(1), "data": dec.group(2), "motivo": mascarar(dec.group(3))} if dec else None,
            "apetite": {"horas": f.apetite[0], "ate": f.apetite[1]} if f.apetite else None,
            "prioridade": f.prioridade, "esforco": f.esforco,
            "ficha": {k: mascarar(v) for k, v in ficha.items()} if ficha else ficha,
            "cadastro": cadastro(f.id), "conclusao": conclusao(f, d),
            "investigacao": {"data": INVESTIGACAO[f.id]} if INVESTIGACAO.get(f.id) else None,
        })
    conta = lambda e: sum(1 for f in FRENTES if DER[f.id]["estado"] == e)
    return {
        "formato": 1, "comando": cmd,
        "fila": {"ref": REF_NOME, "commit": git_ok("rev-parse", REF).strip(), "data": dia_iso(REF), "ensaio": bool(ENSAIO)},
        "corte": {"valor": CORTE[0], "commit": CORTE_SHA} if CORTE and CORTE[0] else None,
        "proximo": {"id": p.id, "acao": proxima_acao(p)[0], "nota": nota} if p else None,
        "referencias_quebradas": len(REFERENCIAS),
        "resumo": {"abertas": conta("aberta"), "sem_comecar": conta("sem começar"), "encerradas": conta("encerrada")},
        "frentes": frentes,
    }


# --- comandos -----------------------------------------------------------------------------------------------------
if CMD in ("estado", "quadro") and FRENTES and SAIDA:
    p, nota = (None, None) if REFERENCIAS else proxima_frente()
    SAIDA.write(json.dumps(documento(CMD, p, nota), ensure_ascii=False, indent=2) + "\n")
    SAIDA.flush()
    fim(0, "OK")

if CMD == "quadro":
    if not FRENTES:
        print("a fila não tem frentes.")
        fim(10, "NADA A FAZER", "acrescente a primeira frente pela skill sdd-roadmap (bash sdd/bin/roadmap-gravar.sh incluir).")
    print(cabecalho("Quadro"))
    print("")
    p, nota = (None, None) if REFERENCIAS else proxima_frente()
    if REFERENCIAS:
        print("⚠️  a fila aponta para o que não existe: nenhuma frente é a próxima (rode roadmap.sh lint).")
        print("")
    for chave, titulo in (("depois", "NÃO INICIADO"), ("proximo", "PRÓXIMO"), ("em_andamento", "EM ANDAMENTO"),
                          ("publicado", "PUBLICADO")):
        fs = [f for f in FRENTES if coluna(f, p) == chave]
        print("%s (%d)" % (titulo, len(fs)))
        for f in fs:
            print("%s%s %s · %s" % ("▶ " if f is p else "  ", f.id, f.nome, " · ".join(partes(f)[1:] or [partes(f)[0]])))
        if not fs:
            print("  —")
    desc = [f for f in FRENTES if coluna(f, p) == "descartada"]
    if desc:
        print("Descartadas: " + ", ".join("%s (%s%s)" % (
            f.id, DECISAO.match(f.decisao).group(2),
            ", %s %s ainda aberta: feche-a" % (DER[f.id]["disco"][0], DER[f.id]["disco"][1]["mostra"])
            if DER[f.id]["disco"] else "") for f in desc))
    print("")
    if nota:
        print("▶ " + nota)
        print("")
    print(resumo_texto())
    fim(0, "OK")

if CMD == "estado":
    if not FRENTES:
        print("a fila não tem frentes.")
        fim(10, "NADA A FAZER", "acrescente a primeira frente pela skill sdd-roadmap (bash sdd/bin/roadmap-gravar.sh incluir).")
    print(cabecalho("Roadmap"))
    print("")
    p, nota = (None, None) if REFERENCIAS else proxima_frente()
    if REFERENCIAS:
        print("⚠️  a fila aponta para o que não existe: nenhuma frente é a próxima (rode roadmap.sh lint).")
        print("")
    for i, f in enumerate(FRENTES, 1):
        d = DER[f.id]
        print("%s%d. %s %s — %s" % ("▶ " if f is p else "  ", i, f.id, f.nome, " · ".join(partes(f))))
        lidas = fatias_lidas(f.id)   # F62 s3: as do arquivo que não são publicadas nem descartadas
        est = estado_das_fatias(f, lidas[0]) if lidas else {}
        vivas = ["s%d %s (%s)" % (x.m, est[x.m], x.nome) for x in (lidas[0] if lidas else [])
                 if est[x.m] in ("em construção", "planejada")]
        if d["ledgers"] or vivas:
            print("       fatias: " + " · ".join(
                ["%s %s%s" % (c["slice_id"], c["rotulo"], "" if c.get("estado") == "shipado" else
                              " (%s)" % (c.get("estado") or "sem estado")) for c in d["ledgers"]] + vivas))
        if f.proxima and d["estado"] != "encerrada":
            print("       próxima: " + f.proxima)
    print("")
    if nota:
        print("▶ " + nota)
        print("")
    print(resumo_texto())
    fim(0, "OK")

if CMD == "proximo":
    if REFERENCIAS:
        for n, motivo, conserto in REFERENCIAS:
            print("🛑 BLOQUEADO · %s, linha %d: %s" % (FILA, n, motivo.rstrip(".") + "."))
            print("    → " + conserto)
        fim(20, "BLOQUEADO", "nenhuma frente é a próxima enquanto a fila apontar para o que não existe.")
    f, nota = proxima_frente()
    if f is None and presas_por_descarte():
        for g, dep, n in presas_por_descarte():
            print("🛑 BLOQUEADO · %s, linha %d: %s depende de %s, que foi descartada." % (FILA, n, g.id, dep))
            print('    → tire o "depois de: %s" de %s, ou descarte %s também.' % (dep, g.id, g.id))
        fim(20, "BLOQUEADO", "nenhuma frente é a próxima: as que sobram dependem de uma frente descartada.")
    if f is None:
        print("nenhuma frente a fazer: as da fila estão encerradas ou esperando outra.")
        fim(10, "NADA A FAZER", "acrescente uma frente na fila, ou rode bash sdd/bin/roadmap.sh estado.")
    acao, cmd = proxima_acao(f)
    linha = "PROXIMO: %s %s · próxima ação: %s" % (f.id, f.nome, acao)
    disco = DER[f.id]["disco"]
    if disco:
        linha += " · na %s %s" % (disco[0], disco[1]["mostra"])
    print(linha)
    if nota:
        print(nota)
    print("→ " + cmd)
    print("RESULTADO: OK")
    sys.exit(0)

# lint
FORA = []
for curto, b in sorted(BRANCHES.items()):
    if not b["aberta"]:
        continue
    mb = git("merge-base", b["sha"], REF)[1].strip()
    if mb and git_ok("diff", "--name-only", mb, b["sha"], "--", FILA).strip():
        FORA.append(b["mostra"])
atual = git("symbolic-ref", "-q", "--short", "HEAD")[1].strip()
if atual and atual != PADRAO:
    mb = git("merge-base", "HEAD", REF)[1].strip()
    if mb and git_ok("diff", "--name-only", mb, "--", FILA).strip() and atual not in FORA:
        FORA.append("%s (a pasta atual)" % atual)
ALTERADA = ["%s alterada fora da branch padrão: na branch %s" % (FILA, x) for x in FORA]
if REFERENCIAS or ALTERADA:
    imprimir_erros(REFERENCIAS)
    for a in ALTERADA:
        print("🛑 ERRO · " + a + ".")
        print("    → desfaça a mudança nessa branch; a fila só muda na %s." % PADRAO)
    print("")
    print(plural(len(REFERENCIAS) + len(ALTERADA), "erro", "erros"))
    fim(2, "REPROVOU")

AVISOS = []
cont = {"main": 0, "corte": 0, "conserto": 0}
branches_da_fila = {f.branch for f in FRENTES if f.branch}
DOC_FASE = re.compile(r"^sdd/features/(ESCOPO|BRAINSTORM|DEFINE|DESIGN)_")


def conserto_pequeno(pasta):
    mb = git("merge-base", "HEAD", REF, cwd=pasta)[1].strip()
    if not mb:
        return False
    rc_diff, diff, _ = git("diff", "--name-only", mb, cwd=pasta)
    rc_novos, novos, _ = git("ls-files", "--others", "--exclude-standard", "--", "sdd/features", cwd=pasta)
    if rc_diff != 0 or rc_novos != 0:
        return False   # sem a lista do que mudou, não dá para dizer que é conserto pequeno (vale o aviso)
    mudados = diff.splitlines() + novos.splitlines()
    if any(DOC_FASE.match(p) for p in mudados):
        return False
    trilha = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "trilha.sh")
    bash = os.environ.get("SDD_ROADMAP_BASH") or "bash"
    try:
        p = subprocess.run([bash, trilha, "ROADMAPSONDA", "--base", REF_NOME], cwd=pasta, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    except OSError:
        return False   # sem trilha.sh ou sem bash: não é conserto pequeno (vale o aviso; revisão rodada 2, R2)
    return p.returncode == 0


com_wt = set()
for w in WT:
    b = w["curto"]
    pasta = w["worktree"]
    if b:
        com_wt.add(b)
        if b in branches_da_fila:
            continue
        info = BRANCHES.get(b)
        if info and not info["aberta"]:
            cont["main"] += 1
            continue
        if conserto_pequeno(pasta):
            cont["conserto"] += 1
            continue
        AVISOS.append(("worktree sem linha na fila: %s (pasta %s), último movimento %s, com trabalho fora da %s"
                       % (b, os.path.basename(pasta.rstrip("/")), info["dia"] if info else "?", PADRAO),
                       "inclua na fila ou feche a worktree."))
    else:
        head = w.get("HEAD", "")
        if head and git("merge-base", "--is-ancestor", head, REF)[0] != 0:
            AVISOS.append(("worktree destacada (sem branch) com trabalho fora da %s: pasta %s"
                           % (PADRAO, os.path.basename(pasta.rstrip("/"))),
                           "crie uma branch nela e inclua na fila, ou feche a worktree."))
corte_ts = info_commit(CORTE_SHA)[0] if CORTE_SHA else None
for curto, b in sorted(BRANCHES.items()):
    if curto in com_wt or curto in branches_da_fila:
        continue
    if not b["aberta"]:
        cont["main"] += 1
        continue
    if corte_ts is not None and b["ts"] <= corte_ts:
        cont["corte"] += 1
        continue
    AVISOS.append(("branch sem linha na fila: %s, último movimento %s" % (b["mostra"], b["dia"]),
                   "inclua na fila, ou apague a branch se ela não serve mais."))

listadas = {x for f in FRENTES for x, _ in f.features}
primeiro = {}
if PRINCIPAL:
    atual_sha = None
    for l in git_ok("log", "--no-renames", "--diff-filter=A", "--name-only", "--format=@%H", REF, "--", *PASTAS).splitlines():
        if l.startswith("@"):
            atual_sha = l[1:]
            continue
        x, _ = feature_do_caminho(l.strip())
        if x:
            primeiro[x] = atual_sha   # o log vem do mais novo para o mais velho: fica o mais antigo
pre_corte = 0
for x in sorted(PRINCIPAL):
    if ANTES is not None and primeiro.get(x) in ANTES:
        pre_corte += 1
        continue
    if x not in listadas:
        AVISOS.append(("feature sem frente na fila: %s" % x,
                       "ponha a feature numa frente (features:), ou ajuste o corte se ela é passado."))

for g, dep, n in presas_por_descarte():
    AVISOS.append(("%s depende de %s, que foi descartada (linha %d)" % (g.id, dep, n),
                   'tire o "depois de: %s" de %s, ou descarte %s também.' % (dep, g.id, g.id)))
for f in FRENTES:
    d = DER[f.id]
    if d["comecada"]:
        for dep in [x for x, _ in f.depois if not satisfeita(x) and not (x in POR_ID and descartada(POR_ID[x]))]:
            if dep in DER:
                AVISOS.append(("%s começou antes de %s estar encerrada" % (f.id, dep),
                               "termine %s primeiro, ou tire o \"depois de\" se a dependência não é real." % dep))
    if f.decisao and d["disco"]:
        AVISOS.append(("%s %s: decisao %s com a %s %s aberta" % (f.id, f.nome, f.decisao.split(" ")[0],
                                                                  d["disco"][0], d["disco"][1]["mostra"]),
                       "feche a worktree e apague a branch, ou tire a decisao."))
    for x, u in d["ults"].items():
        if f.decisao and u and u.get("estado") == "pausa":
            AVISOS.append(("%s %s: decisao %s com o ledger de %s em pausa" % (f.id, f.nome, f.decisao.split(" ")[0], x),
                           "a frente fica aberta (vale o estado mais baixo): publique a fatia (shipado ou parcial) "
                           "ou tire a decisao."))
    for x, u in d["ults"].items():
        if u and not u.get("estado"):
            AVISOS.append(("ledger sem estado: feature %s" % x, "o ledger da release precisa de estado: shipado, parcial ou pausa."))

ativas = [f for f in FRENTES if DER[f.id]["estado"] != "encerrada" and not descartada(f)]
for i, f in enumerate(ativas):
    if f.prioridade != "alta":
        continue
    baixas = [g.id for g in ativas[:i] if g.prioridade == "baixa"]
    if baixas:
        AVISOS.append(("%s (prioridade alta) está abaixo de %s (prioridade baixa)" % (f.id, ", ".join(baixas)),
                       "a prioridade é etiqueta e não reordena: mova a frente (roadmap-gravar.sh mover %s --antes-de "
                       "%s) ou mude a prioridade." % (f.id, baixas[0])))
# F59: frente nova recebe o código do gravador (F<n>); ID em texto cadastrado depois da 1ª F<n> veio de pacote velho ou
# de edição à mão. A ordem é a dos commits da fila (a data empata no mesmo dia); sem cadastro (ensaio), sem aviso.
ORDEM_FILA = {sha: i for i, sha in enumerate(git_ok("rev-list", "--reverse", REF, "--", FILA).split())}
numeradas = [(ORDEM_FILA[s], f.id) for f in FRENTES if CODIGO.match(f.id)
             for s in [primeiro_da_frente(f.id)[0]] if s in ORDEM_FILA]
if numeradas:
    primeira_numerada, primeira_id = min(numeradas)
    for f in FRENTES:
        fsha = primeiro_da_frente(f.id)[0] if not CODIGO.match(f.id) else None
        if fsha in ORDEM_FILA and ORDEM_FILA[fsha] > primeira_numerada:
            AVISOS.append(("frente %s com código fora do molde F<n>, cadastrada depois da %s" % (f.id, primeira_id),
                           "frente nova recebe o código do gravador (roadmap-gravar.sh incluir, sem ID); a pasta com "
                           "pacote velho grava ID escrito: atualize o pacote nela (bin/sdd-open.sh upgrade)."))
for f in FRENTES:
    if re.match(r"^F0[0-9]+$", f.id):
        AVISOS.append(("frente %s com zero à esquerda" % f.id,
                       "o código não tem zeros à esquerda (F59, não F059); o nome continua valendo."))
# F59 s2 (Decision 3): o código gravado num DEFINE (linha Código) ou ledger (feature_codigo) da padrão que descolou da
# posição na fila. Só a parte F<n>.<k> (a fatia vem do nome do documento); sem a linha ou o campo, nada.
def codigos_gravados():
    defs = []
    for nome in git_ok("ls-tree", "-r", "--name-only", REF, "--", "sdd/features", "sdd/archive").splitlines():
        m = RE_DEF.match(nome)
        feat = alvo_do_nome(m.group(1))[0] if m else None
        if feat and codigo_da_feature(feat):
            defs.append((nome, feat))
    out = []
    if defs:
        entrada = "".join("%s:%s\n" % (REF, p) for p, _ in defs).encode("utf-8")
        r = subprocess.run(["git", "cat-file", "--batch"], cwd=RAIZ, input=entrada, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE)
        bruto, i = (r.stdout if r.returncode == 0 else b""), 0
        for p, feat in defs:
            if i >= len(bruto):
                break
            fim_cab = bruto.index(b"\n", i)
            cab = bruto[i:fim_cab].split()
            i = fim_cab + 1
            if len(cab) != 3 or cab[1] != b"blob":
                continue
            tam = int(cab[2])
            m = LINHA_CODIGO.search(bruto[i:i + tam].decode("utf-8", errors="replace"))
            i += tam + 1
            if m:
                out.append((p, feat, m.group(1)))
    for x in sorted(PRINCIPAL):
        if codigo_da_feature(x):
            for p, c in sorted(PRINCIPAL[x].ledgers.items()):
                if c and c.get("feature_codigo") and p in LEDGERS_DA_PADRAO:
                    out.append((p, x, c["feature_codigo"]))
    return out


for p, feat, gravado in codigos_gravados():
    g = GRAVADO.match(gravado)
    cod = codigo_da_feature(feat)
    if g and g.group(1) != cod:
        AVISOS.append(("código gravado diferente da posição: %s diz %s, a fila dá %s (feature %s)" % (p, gravado, cod, feat),
                       "a posição da feature mudou na fila (edição à mão) ou o código foi escrito errado; no DEFINE, "
                       "corrija a linha Código pela saída do roadmap.sh codigo; o ledger não se edita: devolva a "
                       "feature à posição antiga ou deixe o aviso como registro."))
for nome, erros in FICHAS_RUINS:
    AVISOS.append(("ficha fora do molde: %s (%s)" % (nome, erros[0][1]),
                   "regrave a ficha pelo gravador (roadmap-gravar.sh ficha <ID> --de <arquivo>); até lá ela não "
                   "aparece no quadro."))
for nome in FICHAS_SOLTAS:
    AVISOS.append(("ficha sem frente na fila: %s" % nome,
                   "o nome da ficha é o id de uma frente (%s/<ID>.md); inclua a frente ou apague a ficha." % FICHAS))
for nome in INVESTIGACOES_SOLTAS:
    AVISOS.append(("investigação sem frente na fila: %s" % nome,
                   "o nome da investigação é o id de uma frente (%s/<ID>.md); inclua a frente ou apague o arquivo."
                   % INVESTIGACOES))

for motivo, conserto in AVISOS:
    print("⚠️  AVISO · " + motivo)
    print("    → " + conserto)
if AVISOS:
    print("")
print("Ignorados: %d já na %s · %s · %s · %s" % (
    cont["main"], PADRAO, plural(cont["corte"], "anterior ao corte", "anteriores ao corte"),
    plural(cont["conserto"], "conserto pequeno", "consertos pequenos"),
    plural(pre_corte, "feature anterior ao corte", "features anteriores ao corte")))
print("%s, 0 erros" % plural(len(AVISOS), "aviso", "avisos"))
fim(0, "OK")
PY
