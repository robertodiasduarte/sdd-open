#!/usr/bin/env bash
# roadmap-gravar.sh — o único jeito de mudar a fila de frentes (sdd/ROADMAP.md): um commit de uma linha sobre a
# branch padrão do remoto, recém-buscada, sem tocar em nenhuma pasta de trabalho. Valida o texto novo com o leitor
# estrito (roadmap.sh lint --so-fila) e só envia com --push, que a skill sdd-roadmap passa depois do OK da pessoa.
# Doc: docs/fronts-queue.md. Desenho: DESIGN_F33S2_ROADMAP_LIGACAO (Decisions 1 a 4).
#
# Por que existe: a fila só vale se houver uma cópia, a da branch padrão (D3 da F33). Editada à mão numa worktree,
# ela some no merge ou briga com a de outra frente; aqui ela muda num commit próprio, empurrado sem --force.
#
# USO-INICIO
#   roadmap-gravar.sh criar --de <arquivo>                              cria a fila (só quando ela não existe)
#   roadmap-gravar.sh incluir --nome <nome> --features <A,B> [--depois-de <IDs>] [--branch <b>]
#                     [--proxima <texto>] [--por-que <texto>] [--apetite <valor>] [--antes-de <ID>]
#                     [--prioridade alta|média|baixa] [--esforco formiga|girafa|elefante] [--ficha <arquivo>]
#                     [--investigacao <arquivo>]
#                                                                       frente nova (sem posição: no fim), com o código
#                                                                       F<n> dado aqui (o próximo número; F59); com
#                                                                       --ficha, a fila e sdd/frentes/F<n>.md no mesmo
#                                                                       commit; com --investigacao, sdd/investigacoes/
#                                                                       F<n>.md junto. Na ficha e na investigação,
#                                                                       {{CODIGO}} vira o código; a saída diz
#                                                                       CODIGO: F<n> (sem --push, CODIGO PROVISÓRIO)
#                     [--conta <arquivo>]                               com --conta, sdd/contas/F<n>.md junto (F53); a
#                                                                       escolha "nao fazer" grava na frente a decisao
#                                                                       "descartada <data>, não fazer: <motivo>; poupa <N> h"
#                     [--tese <arquivo>]                                com --tese, sdd/TESE.md junto (F53 s2: a tese nasce
#                                                                       na 1ª inclusão; recusado se ela já existe)
#   roadmap-gravar.sh tese --de <arquivo>                               grava ou troca a tese do projeto (só ela), depois
#                                                                       do OK do aluno; o agente nunca a reescreve sozinho
#       A tese (molde sdd/templates/TESE_TEMPLATE.md) passa por carteira.sh conferir-tese; a conta que cita a tese
#       (tese_trecho) é conferida contra a tese que estará na padrão depois do envio (a do --tese, ou a da padrão).
#   roadmap-gravar.sh ficha <ID> --de <arquivo>                         grava ou troca a ficha da frente (só ela;
#                                                                       {{CODIGO}} vira o <ID>)
#   roadmap-gravar.sh conta <ID> --de <arquivo>                         grava ou troca a conta da frente (F53; com
#                                                                       "nao fazer" e a frente sem decisão, a decisão junto)
#       A conta (molde sdd/templates/CONTA_FRENTE_TEMPLATE.md) passa por carteira.sh conferir; linha com caractere de
#       controle é recusada. --nome, --por-que, --proxima e --motivo com "R$" e número são recusados: saem no quadro.
#   roadmap-gravar.sh investigacao <ID> --de <arquivo> [--nome <nome>] grava ou troca a investigação inicial (só ela):
#                                                                       texto em UTF-8, não vazio, até 100 KB. Com
#                                                                       --nome, uma investigação extra (F62 s4):
#                                                                       sdd/investigacoes/<ID>/<nome>.md, o nome só
#                                                                       [a-z0-9-] (até 60); a principal não muda
#   roadmap-gravar.sh apontamento <ID> --para <caminho> --texto <frase> aponta, da frente <ID>, uma investigação ou um
#   roadmap-gravar.sh apontamento <ID> --para <caminho> --retirar       anexo de outra frente (F62 s4), em
#                                                                       sdd/apontamentos/<ID>.md, num commit só com ele:
#                                                                       "- <caminho> · <frase>", uma linha por alvo. O
#                                                                       caminho: sdd/investigacoes/<ID2>.md,
#                                                                       sdd/investigacoes/<ID2>/<nome>.md ou
#                                                                       sdd/anexos/<ID2>/<arquivo>, existindo na padrão.
#                                                                       O mesmo alvo de novo troca a frase no lugar;
#                                                                       --retirar tira a linha. Frase numa linha, até 300
#                                                                       caracteres, pela varredura, sem a dispensa. Lê:
#                                                                       roadmap.sh investigacoes <ID>
#       Retirar não é eliminar: o texto continua no histórico do git (o pedido de eliminação: docs/fronts-queue.md).
#       Sem --push, a investigação extra e o apontamento mostram o aviso: a varredura não reconhece nome de cliente
#       nem outro dado pessoal em texto livre; leia o texto antes do --push.
#   roadmap-gravar.sh anexo <ID> --de <arquivo> [--nome <nome>]         grava ou troca um documento de apoio da frente
#                                                                       (F62): sdd/anexos/<ID>/<nome>.<ext>, um commit só
#                                                                       com ele; <nome> do --nome ou do arquivo, só
#                                                                       [a-z0-9-] (até 60); <ext> md, txt, csv, json, yaml
#                                                                       ou yml; texto em UTF-8, não vazio, até 100 KB
#       Anexo e investigação passam pelo docs-varredura.sh (ao lado) antes do envio: achado (segredo, e-mail de
#       pessoa, CPF/CNPJ válido, certificado, chave privada, compactado) recusa sem mostrar o trecho. Sem o gitleaks
#       (NÃO CONFERIDO), recusa; --aceito-nao-conferido (só com o OK da pessoa) grava assim mesmo, com as outras regras
#       da varredura valendo. Sem o docs-varredura ao lado, recusa sempre.
#   roadmap-gravar.sh decisao <ID> --texto <texto> [--decidida] [--por <quem>] [--substitui DEC-<n>] [--data AAAA-MM-DD]
#   roadmap-gravar.sh decisao <ID> --confirma DEC-<n> --por <quem> [--data AAAA-MM-DD]
#                                                                       acrescenta uma decisão datada da frente (F62 s2) a
#                                                                       sdd/decisoes/<ID>.md, só por acréscimo, num commit
#                                                                       só com ele: "- DEC-<n> · <data> · <estado> · <texto>",
#                                                                       o código dado aqui. Sem --decidida, "proposta" (com
#                                                                       "por <quem>" se veio --por); --decidida exige --por.
#                                                                       --substitui: a linha nova diz qual deixa de valer;
#                                                                       --confirma: a proposta vira decidida, com o texto
#                                                                       dela copiado. Texto numa linha, até 500 caracteres;
#                                                                       --por até 60, sem "·"; data padrão hoje, nunca no
#                                                                       futuro. Texto e --por passam pela varredura, sem a
#                                                                       dispensa "docs-varredura: aceito". Lê: roadmap.sh
#                                                                       decisoes <ID>. Não confundir com a chave decisao:
#                                                                       da fila (encerrar e descartar).
#   roadmap-gravar.sh fatia <ID> --nome <nome> --entrega <texto> --simples <texto> [--depois-de s<j>] [--antes-de s<j>]
#   roadmap-gravar.sh fatia <ID> s<m> [--nome <n>] [--entrega <t>] [--simples <t>] [--depois-de s<j>|""]
#                            [--antes-de s<j> | --fim]
#   roadmap-gravar.sh fatia <ID> s<m> --descartar --motivo <texto> [--data AAAA-MM-DD]
#                                                                       a fatia planejada da frente (F62 s3), em
#                                                                       sdd/fatias/<ID>.md, num commit só com ele:
#                                                                       "- s<m> · <nome> · <o que entrega>[ · em
#                                                                       palavras simples: <texto>][ · depois de s<j>]
#                                                                       [ · descartada <data>: <motivo>]", na ordem
#                                                                       planejada. --simples (F78 s2): o que muda para a
#                                                                       pessoa, até 160 caracteres, sem "·"; é o que o
#                                                                       cartao.sh mostra; a fatia de antes, sem ele, só
#                                                                       recebe um aviso. Incluir: o código s<m> é dado aqui (1 +
#                                                                       o maior do arquivo, dos ledgers e dos documentos
#                                                                       das features da frente). Editar: só a linha
#                                                                       s<m> muda (e a posição, com --antes-de ou --fim).
#                                                                       Descartar: a linha fica, com a data e o motivo; a
#                                                                       publicada não se descarta. Nome até 80, sem "·";
#                                                                       o que entrega até 300; motivo até 200; todos
#                                                                       passam pela varredura, sem a dispensa. O estado
#                                                                       (planejada, em construção, publicada) não se
#                                                                       escreve: lê-se em roadmap.sh fatias <ID>.
#       Versão do gravador (F62 s3), em todo verbo, com e sem --push: o gravador e os vizinhos que ele roda (roadmap.sh,
#       decisoes.py, fatias.py, simples.py, apontamentos.py, carteira.sh, docs-varredura.sh e .py) são comparados com o sdd/bin/<nome> da origin/<padrão>. Igual a uma
#       versão antiga do histórico dela ⇒ 2 (atualize a pasta: git pull, ou git merge origin/<padrão> numa frente);
#       diferente e fora do histórico ⇒ aviso e grava; ausente na padrão ⇒ nada.
#   roadmap-gravar.sh feature <ID> <FEATURE>                           acrescenta uma feature à frente
#   roadmap-gravar.sh mover <ID> (--antes-de <ID> | --topo | --fim)     muda a posição
#   roadmap-gravar.sh editar <ID> [--nome|--branch|--depois-de|--proxima|--por-que|--apetite|--prioridade|--esforco <valor>]
#                                                                       valor "" apaga a chave
#       --apetite: "20 h", "até 2026-12-15" ou "20 h até 2026-12-15" (o roadmap.sh confere o molde)
#       --prioridade é etiqueta (não reordena); --esforco: formiga até 1 dia, girafa 2 a 5 dias, elefante mais de
#       1 semana. A ficha (molde sdd/templates/FICHA_FRENTE_TEMPLATE.md) passa por roadmap.sh ficha --checar antes
#   roadmap-gravar.sh encerrar|descartar <ID> --motivo <texto> [--data AAAA-MM-DD]   decisão (a data: hoje)
#       --push: envia o commit para origin/<padrão>. Sem ele, mostra a mudança e não envia nada.
#       --raiz <pasta>: o projeto (padrão: a pasta atual).
#       Busca origin/<project.default_branch> (main sem o slot); push recusado ⇒ busca e refaz uma vez; nunca força.
#       0 OK (enviado, ou mostrado sem --push) · 2 REPROVOU (gravador velho, a fila ou a ficha ficaria inválida, frente que não
#       existe, id repetido, decisão dupla, ficha ou investigação que já existe no incluir, investigação ou anexo vazio, grande, binário, com achado da
#       varredura ou não conferido) · 10 NADA A FAZER (nada muda) · 11 PULADO (sem sdd/ROADMAP.md na padrão; use criar)
#       20 BLOQUEADO (busca falhou, ou push recusado duas vezes) · 64 ERRO DE USO (verbo, opção, sem origin, sem
#       identidade do git, criar com a fila já existente)
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib · rede só no fetch e no push do git.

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
  echo "🛑 roadmap-gravar: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

SDD_ROADMAP_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_ROADMAP_BASH="${BASH}"   # LM-029: o roadmap.sh roda com o mesmo bash, nunca o do WSL
export SDD_ROADMAP_BIN SDD_ROADMAP_BASH

exec python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # LM-015: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import datetime, difflib, importlib.util, json, os, re, shutil, subprocess, sys, tempfile, unicodedata

FILA = "sdd/ROADMAP.md"
ID = re.compile(r"^[A-Za-z0-9_]+$")
NOME = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_./-]*$")
CHAVE = re.compile(r"^-\s+([^:]+):\s*(.*)$")
CABECALHO = re.compile(r"^##\s+(\S+)")
ORDEM = ("features", "depois de", "branch", "proxima", "por que", "apetite", "prioridade", "esforco", "decisao")
SINONIMO = {"esforço": "esforco"}
FICHAS = "sdd/frentes"
INVESTIGACOES = "sdd/investigacoes"   # F40: a investigação inicial, permanente
TETO_INVESTIGACAO = 100 * 1024     # bytes: texto de pesquisa (F62: o mesmo teto do anexo)
ANEXOS = "sdd/anexos"              # F62: os documentos de apoio da frente (<ID>/<nome>.<ext>); o quadro nunca os lê
EXT_ANEXO = ("md", "txt", "csv", "json", "yaml", "yml")
CODIGO = re.compile(r"^F([1-9][0-9]*)$")   # F59: o código da frente, dado pelo gravador no incluir
MARCADOR = "{{CODIGO}}"                    # F59: na ficha e na investigação, vira o código da frente
CONTAS = "sdd/contas"              # F53: a conta da frente, uma por frente (<ID>.md); o quadro nunca a lê
RS_NUM = re.compile(r"R\$\s*\d[\d.,]*")   # F53: valor em reais (Decision 5)
CONTROLE = re.compile(r"[\x00-\x08\x0a-\x1f\x7f]")   # S17: \r, \n e os outros abaixo de 0x20 (a tabulação passa)
PUBLICAS = {"--nome": "nome", "--por-que": "por que", "--proxima": "próxima", "--motivo": "motivo"}
PALAVRA = {0: "OK", 2: "REPROVOU", 10: "NADA A FAZER", 11: "PULADO", 20: "BLOQUEADO", 64: "ERRO DE USO"}


def fim(codigo, seta=None):
    if seta:
        print("→ " + seta)
    print("RESULTADO: " + PALAVRA[codigo])
    sys.exit(codigo)


def recusa(motivo, seta):
    print("🛑 roadmap-gravar: " + motivo)
    fim(2, seta)


def uso(motivo, seta):
    print("🛑 roadmap-gravar: " + motivo)
    fim(64, seta)


def git(*args, entrada=None, env=None):
    p = subprocess.run(["git", "-c", "color.ui=never", "-c", "core.quotePath=false"] + list(args), cwd=RAIZ,
                       input=entrada, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       stdin=None if entrada is not None else subprocess.DEVNULL,
                       encoding="utf-8", errors="replace", env=env)
    return p.returncode, p.stdout, p.stderr


def git_ok(*args, entrada=None, env=None):
    rc, out, err = git(*args, entrada=entrada, env=env)
    if rc != 0:
        uso("git %s falhou: %s" % (args[0], (err.strip().splitlines() or ["sem mensagem"])[0]),
            "confira o repositório e rode de novo; nada foi enviado.")
    return out


def primeira(err):
    """A linha que explica a recusa: "! [rejected] …", "! [remote rejected] …" ou o último "error:"/"fatal:"; a 1ª
    linha do git costuma ser só "To <url>" (revisão D2, item 10)."""
    linhas = [l.strip() for l in err.strip().splitlines() if l.strip()]
    for l in linhas:
        if l.startswith("!"):
            return l
    for l in reversed(linhas):
        if l.startswith(("error:", "fatal:", "remote:")):
            return l
    return linhas[-1] if linhas else "sem mensagem do git"


def git_bytes(*args, entrada=None, env=None):
    """I/O em bytes: o modo texto troca \r\n por \n na leitura e escreve \r\n no Windows (revisão D2, item 2)."""
    p = subprocess.run(["git", "-c", "color.ui=never", "-c", "core.quotePath=false"] + list(args), cwd=RAIZ,
                       input=entrada, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       stdin=None if entrada is not None else subprocess.DEVNULL, env=env)
    return p.returncode, p.stdout, p.stderr.decode("utf-8", errors="replace")


# --- argumentos ---------------------------------------------------------------------------------------------------
VERBOS = ("criar", "incluir", "feature", "mover", "editar", "encerrar", "descartar", "ficha", "investigacao", "conta",
          "tese", "anexo", "decisao", "fatia", "apontamento")
COM_VALOR = ("--de", "--nome", "--features", "--depois-de", "--branch", "--proxima", "--por-que", "--apetite",
             "--antes-de", "--motivo", "--data", "--raiz", "--prioridade", "--esforco", "--ficha", "--investigacao",
             "--conta", "--tese", "--texto", "--por", "--substitui", "--confirma", "--entrega", "--simples", "--para")
args = sys.argv[1:]
if not args or args[0] not in VERBOS:
    uso("verbo desconhecido: %s" % (args[0] if args else "(nenhum)"),
        "use criar, incluir, feature, mover, editar, encerrar, descartar, ficha, investigacao, conta, tese, anexo, decisao, "
        "fatia ou apontamento (-h "
        "mostra o uso).")
VERBO = args[0]
POS, OPC, PUSH = [], {}, False
resto = args[1:]
while resto:
    a = resto.pop(0)
    if a == "--push":
        PUSH = True
    elif a in ("--topo", "--fim", "--aceito-nao-conferido", "--decidida", "--descartar", "--retirar"):
        OPC[a] = True
    elif a in COM_VALOR:
        if not resto or (resto[0].startswith("--") and resto[0] != "--"):
            uso("%s sem valor" % a, "passe o valor logo depois da opção (um valor não começa por --).")
        if a in OPC:
            uso("%s repetida" % a, "passe cada opção uma vez.")
        OPC[a] = resto.pop(0)
    elif a.startswith("--"):
        uso("opção desconhecida: %s" % a, "veja as opções com -h.")
    else:
        POS.append(a)
for k, v in OPC.items():
    if isinstance(v, str) and CONTROLE.search(v):
        uso("o valor de %s tem quebra de linha ou caractere de controle" % k, "cada chave da fila cabe numa linha só.")
for k, campo in PUBLICAS.items():
    if VERBO in ("anexo", "fatia", "investigacao"):
        break   # F62: o --nome do anexo e o da investigação extra (s4) viram nome de arquivo e o da fatia fica em
        # sdd/fatias/; nenhum sai no quadro
    m = RS_NUM.search(OPC.get(k) or "")
    if m:
        recusa('O quadro publicado não mostra valores em reais (%s: "%s"); nada foi enviado' % (campo, m.group(0)),
               'escreva em horas ("20 horas por mês") ou tire o valor.')

RAIZ = OPC.pop("--raiz", os.getcwd())
if not os.path.isdir(RAIZ):
    uso("a pasta %s não existe" % RAIZ, "passe em --raiz a pasta do projeto.")
rc, top, _ = git("rev-parse", "--show-toplevel")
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
if not NOME.match(PADRAO) or ".." in PADRAO:
    uso("project.default_branch fora do molde: %s" % PADRAO, "corrija o slot em sdd/config.yaml.")
if git("remote", "get-url", "origin")[0] != 0:
    uso("o projeto não tem o remoto origin", "a fila só muda por push na %s do remoto; configure o origin "
        "(git remote add origin <url>) e rode de novo." % PADRAO)

# os argumentos de cada verbo, conferidos antes de ir à rede
def exige(n, como):
    if len(POS) != n:
        uso("%s pede %s" % (VERBO, como), "veja o uso com -h.")


PERMITIDAS = {
    "criar": ("--de",), "incluir": ("--nome", "--features", "--depois-de", "--branch", "--proxima", "--por-que",
                                    "--apetite", "--antes-de", "--prioridade", "--esforco", "--ficha",
                                    "--investigacao", "--conta", "--tese", "--aceito-nao-conferido"),
    "feature": (), "mover": ("--antes-de", "--topo", "--fim"),
    "editar": ("--nome", "--branch", "--depois-de", "--proxima", "--por-que", "--apetite", "--prioridade", "--esforco"),
    "ficha": ("--de",), "investigacao": ("--de", "--nome", "--aceito-nao-conferido"), "conta": ("--de",), "tese": ("--de",),
    "anexo": ("--de", "--nome", "--aceito-nao-conferido"),
    "decisao": ("--texto", "--decidida", "--por", "--substitui", "--confirma", "--data", "--aceito-nao-conferido"),
    "fatia": ("--nome", "--entrega", "--simples", "--depois-de", "--antes-de", "--fim", "--descartar", "--motivo", "--data",
              "--aceito-nao-conferido"),
    "apontamento": ("--para", "--texto", "--retirar", "--aceito-nao-conferido"),
    "encerrar": ("--motivo", "--data"), "descartar": ("--motivo", "--data"),
}
for k in OPC:
    if k not in PERMITIDAS[VERBO]:
        uso("%s não vale para %s" % (k, VERBO), "veja o uso com -h.")
if VERBO == "criar":
    exige(0, "--de <arquivo> e nenhum outro argumento")
    if "--de" not in OPC:
        uso("criar pede --de <arquivo>", "escreva o rascunho num arquivo e passe o caminho.")
    try:
        RASCUNHO = open(OPC["--de"], encoding="utf-8", errors="replace").read()
    except OSError:
        uso("não consegui ler %s" % OPC["--de"], "confira o caminho do --de.")
elif VERBO == "ficha":
    exige(1, "o <ID> da frente e --de <arquivo>")
    if "--de" not in OPC:
        uso("ficha pede --de <arquivo>", "escreva a ficha num arquivo (molde sdd/templates/FICHA_FRENTE_TEMPLATE.md).")
elif VERBO == "conta":
    exige(1, "o <ID> da frente e --de <arquivo>")
    if "--de" not in OPC:
        uso("conta pede --de <arquivo>", "escreva a conta num arquivo (molde sdd/templates/CONTA_FRENTE_TEMPLATE.md).")
elif VERBO == "tese":
    exige(0, "--de <arquivo> e nenhum outro argumento (a tese é do projeto, não de uma frente)")
    if "--de" not in OPC:
        uso("tese pede --de <arquivo>", "escreva a tese num arquivo (molde sdd/templates/TESE_TEMPLATE.md).")
elif VERBO == "investigacao":
    exige(1, "o <ID> da frente e --de <arquivo>")
    if "--de" not in OPC:
        uso("investigacao pede --de <arquivo>", "escreva a investigação inicial num arquivo de texto (markdown).")
    if "--nome" in OPC and not ID.match(POS[0]):
        uso("o ID da frente fora do molde: %s" % POS[0], "passe o código da frente, ex.: F62.")
elif VERBO == "apontamento":
    exige(1, "o <ID> da frente, --para <caminho> e --texto <frase> (ou --retirar)")
    if not ID.match(POS[0]):
        uso("o ID da frente fora do molde: %s" % POS[0], "passe o código da frente, ex.: F62.")
    if "--para" not in OPC:
        uso("apontamento pede --para <caminho>",
            "passe o caminho da investigação ou do anexo da outra frente, ex.: --para sdd/investigacoes/F51.md.")
    if ("--texto" in OPC) == ("--retirar" in OPC):
        uso("apontamento pede --texto <frase> ou --retirar (um dos dois)",
            "para apontar: --texto \"o que ler lá e por quê\"; para tirar a linha: --retirar.")
elif VERBO == "anexo":
    exige(1, "o <ID> da frente e --de <arquivo>")
    if "--de" not in OPC:
        uso("anexo pede --de <arquivo>", "escreva o documento de apoio num arquivo de texto (markdown, csv, json…).")
    if not ID.match(POS[0]):
        uso("o ID da frente fora do molde: %s" % POS[0], "passe o código da frente, ex.: F62.")
elif VERBO == "decisao":
    exige(1, "o <ID> da frente e --texto <texto> (ou --confirma DEC-<n> --por <quem>)")
    if not ID.match(POS[0]):
        uso("o ID da frente fora do molde: %s" % POS[0], "passe o código da frente, ex.: F62.")
    if "--confirma" in OPC:
        if any(k in OPC for k in ("--texto", "--substitui", "--decidida")):
            uso("--confirma não se junta a --texto, --substitui nem --decidida",
                "para confirmar uma proposta: decisao <ID> --confirma DEC-<n> --por <quem> (o texto vem da proposta).")
    elif "--texto" not in OPC:
        uso("decisao pede --texto <texto> (ou --confirma DEC-<n> --por <quem>)",
            "escreva a decisão numa frase: decisao <ID> --texto \"…\".")
elif VERBO == "fatia":
    # F62 s3 (Decision 4): <ID> sozinho inclui; <ID> s<m> edita, ou descarta com --descartar
    if len(POS) not in (1, 2):
        uso("fatia pede o <ID> da frente (incluir) ou o <ID> e o código s<m> da fatia (editar, descartar)",
            "veja o uso com -h.")
    if not ID.match(POS[0]):
        uso("o ID da frente fora do molde: %s" % POS[0], "passe o código da frente, ex.: F62.")
    for _k in ("--antes-de", "--depois-de"):
        _v = OPC.get(_k)
        if _v is not None and not re.match(r"^s[1-9][0-9]*$", _v.strip()) and not (_k == "--depois-de" and
                                                                                   len(POS) == 2 and not _v.strip()):
            uso("%s fora do molde: %s" % (_k, _v), "passe o código de uma fatia, ex.: %s s2." % _k)
    if len(POS) == 1:
        if not ("--nome" in OPC and "--entrega" in OPC and "--simples" in OPC):
            uso("incluir uma fatia pede --nome, --entrega e --simples (o que muda para a pessoa, em palavras simples)",
                "ex.: fatia F62 --nome \"fatia planejada\" --entrega \"o verbo fatia e a lista no estado\" --simples "
                "\"Cada etapa do trabalho fica anotada, e nada se perde.\".")
        _fora = [k for k in ("--fim", "--descartar", "--motivo", "--data") if k in OPC]
        if _fora:
            uso("%s não vale para incluir uma fatia" % _fora[0],
                "para editar ou descartar, passe o código da fatia: fatia <ID> s<m> ….")
    else:
        if not re.match(r"^s[1-9][0-9]*$", POS[1]):
            uso("o código da fatia fora do molde: %s" % POS[1], "passe o código s<m>, ex.: fatia F62 s3 ….")
        if "--descartar" in OPC:
            _fora = [k for k in ("--nome", "--entrega", "--simples", "--depois-de", "--antes-de", "--fim") if k in OPC]
            if _fora:
                uso("%s não se junta a --descartar" % _fora[0], "descarte numa chamada e edite noutra.")
            if not (OPC.get("--motivo") or "").strip():
                recusa("descartar uma fatia pede --motivo; nada foi enviado",
                       "diga em poucas palavras por que a fatia saiu do plano: a linha fica, com o motivo.")
        else:
            _fora = [k for k in ("--motivo", "--data") if k in OPC]
            if _fora:
                uso("%s só vale com --descartar" % _fora[0], "para descartar: fatia <ID> s<m> --descartar --motivo ….")
            if not any(k in OPC for k in ("--nome", "--entrega", "--simples", "--depois-de", "--antes-de", "--fim")):
                uso("editar uma fatia pede ao menos uma de --nome, --entrega, --simples, --depois-de, --antes-de ou --fim",
                    "ex.: fatia F62 s4 --entrega \"…\".")
            if "--antes-de" in OPC and "--fim" in OPC:
                uso("--antes-de e --fim juntos", "passe uma posição só.")
elif VERBO == "feature":
    exige(2, "<ID> <FEATURE>")
    POS[1] = POS[1].strip()
    if not POS[1] or "," in POS[1]:
        uso("feature pede uma feature só, sem vírgula", "rode o verbo uma vez para cada feature.")
elif VERBO == "incluir":
    # F59 (D3): um alocador só; o número escolhido fora daqui colide com o de outra pasta e muda no reenvio
    if POS:
        uso("incluir não recebe o ID da frente (recebeu: %s)" % " ".join(POS),
            "tire o ID: o gravador dá o código da frente (F<n>, o próximo número), e a saída o mostra em CODIGO:.")
else:
    exige(1, "o <ID> da frente")
if VERBO == "incluir" and not ("--nome" in OPC and "--features" in OPC):
    uso("incluir pede --nome e --features", "ex.: incluir --nome \"Relatório\" --features RELATORIO")
if VERBO == "mover" and sum(1 for k in ("--antes-de", "--topo", "--fim") if k in OPC) != 1:
    uso("mover pede uma posição: --antes-de <ID>, --topo ou --fim", "passe uma das três.")
if VERBO == "editar" and not OPC:
    uso("editar pede ao menos uma chave", "ex.: editar F33 --branch feat/f33-roadmap")
if VERBO in ("encerrar", "descartar", "decisao") or (VERBO == "fatia" and "--descartar" in OPC):
    if VERBO in ("encerrar", "descartar") and not OPC.get("--motivo", "").strip():
        uso("%s pede --motivo" % VERBO, "diga em poucas palavras por que a frente %s." %
            ("acabou" if VERBO == "encerrar" else "saiu"))
    DATA = OPC["--data"] if "--data" in OPC else datetime.date.today().isoformat()   # "" é data fora do molde
    try:
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", DATA):
            raise ValueError
        datetime.date.fromisoformat(DATA)
    except ValueError:
        uso("data fora do molde: %s" % DATA, "use AAAA-MM-DD.")
    if VERBO in ("decisao", "fatia") and DATA > datetime.date.today().isoformat():
        recusa("a data %s está no futuro; nada foi enviado" % DATA,
               "a %s é datada do dia em que foi tomada: passe uma data até hoje, ou tire o --data."
               % ("decisão" if VERBO == "decisao" else "decisão de descartar"))


# F62 s2: a decisão datada (sdd/decisoes/<ID>.md); o molde mora em decisoes.py, ao lado, também lido pelo roadmap.sh
DEC = None
if VERBO == "decisao":
    _dec_py = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "decisoes.py")
    if not os.path.isfile(_dec_py):
        uso("falta o decisoes.py ao lado do gravador",
            "copie sdd/bin/decisoes.py do SDD Open para o lado do gravador (o init do sdd-open completa o que falta "
            "em sdd/bin/) e rode de novo; nada foi enviado.")
    _spec = importlib.util.spec_from_file_location("sdd_decisoes", _dec_py)
    DEC = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(DEC)
    QUEM = OPC.get("--por")
    if QUEM is not None:
        QUEM = QUEM.strip()
        if not QUEM or len(QUEM) > DEC.TETO_QUEM or "·" in QUEM:
            recusa("--por precisa de um nome de até %d caracteres, sem \"·\"; nada foi enviado" % DEC.TETO_QUEM,
                   "passe o primeiro nome ou o papel de quem decidiu ou propôs, ex.: --por Roberto.")
    if ("--decidida" in OPC or "--confirma" in OPC) and QUEM is None:
        recusa("decidida pede quem decidiu; nada foi enviado",
               "passe --por <quem> com o nome que a pessoa deu nesta conversa; sem a resposta dela, grave como "
               "proposta (sem --decidida).")
    TEXTO_DEC = OPC.get("--texto")
    if TEXTO_DEC is not None:
        TEXTO_DEC = TEXTO_DEC.strip()
        if not TEXTO_DEC:
            recusa("o texto da decisão está vazio; nada foi enviado", "escreva a decisão numa frase em --texto.")
        if len(TEXTO_DEC) > DEC.TETO_TEXTO:
            recusa("o texto da decisão tem %d caracteres, acima do teto de %d; nada foi enviado"
                   % (len(TEXTO_DEC), DEC.TETO_TEXTO),
                   "resuma a decisão numa frase; o detalhe vai para um anexo (roadmap-gravar.sh anexo).")
        if DEC.FIM_PROIBIDO.search(TEXTO_DEC):
            recusa("o texto termina em \"substitui DEC-<n>\", que o leitor tomaria pela substituição; nada foi enviado",
                   "para substituir uma decisão, use --substitui DEC-<n>; ou reescreva o fim do texto.")
    for _v in (TEXTO_DEC, QUEM):
        if _v is not None and "docs-varredura:" in _v.lower():
            # G14 (governança da s2): a dispensa viajaria com o dado numa linha que nunca se apaga
            recusa("a decisão traz a dispensa \"docs-varredura:\", que não vale aqui; nada foi enviado",
                   "tire a dispensa e o dado que ela protegia: um CPF/CNPJ de exemplo vai num anexo, não numa decisão.")
    ALVO_DEC = None
    for _k in ("--substitui", "--confirma"):
        if _k in OPC:
            _m = DEC.CODIGO.match(OPC[_k].strip())
            if not _m:
                uso("%s fora do molde: %s" % (_k, OPC[_k]), "passe o código da decisão, ex.: %s DEC-2." % _k)
            ALVO_DEC = int(_m.group(1))

# F78 s2: a regra do texto em palavras simples (o que o cartão mostra) mora em simples.py, ao lado, também lida pelo cartao.sh
SIM = None
if VERBO == "fatia" or "--ficha" in OPC or VERBO == "ficha":
    _sim_py = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "simples.py")
    if not os.path.isfile(_sim_py):
        uso("falta o simples.py ao lado do gravador",
            "copie sdd/bin/simples.py do SDD Open para o lado do gravador (o init do sdd-open completa o que falta "
            "em sdd/bin/) e rode de novo; nada foi enviado.")
    _spec = importlib.util.spec_from_file_location("sdd_simples", _sim_py)
    SIM = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(SIM)


def recusa_simples(texto):
    """F78 s2: o motivo de o texto simples da fatia não servir, ou None."""
    motivo = SIM.recusa(texto)
    if motivo:
        return "o texto em palavras simples (--simples) " + motivo
    return "o texto em palavras simples (--simples) tem \"·\", que separa os campos da linha" if "·" in texto else None


# F62 s3: a fatia planejada (sdd/fatias/<ID>.md); o molde mora em fatias.py, ao lado, também lido pelo roadmap.sh
FAT = None
FAT_M = None   # o código s<m> pedido no editar e no descartar (no incluir, o gravador dá o código)
if VERBO == "fatia":
    _fat_py = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "fatias.py")
    if not os.path.isfile(_fat_py):
        uso("falta o fatias.py ao lado do gravador",
            "copie sdd/bin/fatias.py do SDD Open para o lado do gravador (o init do sdd-open completa o que falta "
            "em sdd/bin/) e rode de novo; nada foi enviado.")
    _spec = importlib.util.spec_from_file_location("sdd_fatias", _fat_py)
    FAT = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(FAT)
    if len(POS) == 2:
        FAT_M = int(POS[1][1:])
    for _k, _juiz in (("--nome", FAT.recusa_nome), ("--entrega", FAT.recusa_entrega), ("--simples", recusa_simples),
                       ("--motivo", FAT.recusa_motivo)):
        if _k in OPC:
            OPC[_k] = SIM.junta(OPC[_k]) if _k == "--simples" else OPC[_k].strip()
            _motivo = _juiz(OPC[_k])
            if _motivo:
                recusa("%s; nada foi enviado" % _motivo,
                       "o nome é um título curto, o \"o que entrega\" uma frase, e o texto simples diz em até %d caracteres o que muda "
                       "para a pessoa; o detalhe vai para um anexo (roadmap-gravar.sh anexo)." % SIM.TETO)
            if "docs-varredura:" in OPC[_k].lower():
                # G14 (como na decisão da s2): a dispensa viajaria com o dado numa linha pública
                recusa("a fatia traz a dispensa \"docs-varredura:\", que não vale aqui; nada foi enviado",
                       "tire a dispensa e o dado que ela protegia: um CPF/CNPJ de exemplo vai num anexo.")




def ler_ficha_arquivo(caminho, o_que="a ficha"):
    try:
        with open(caminho, "rb") as h:
            dados = h.read()
    except OSError:
        uso("não consegui ler %s (%s)" % (caminho, o_que), "confira o caminho do arquivo.")
    try:
        return dados.decode("utf-8")
    except UnicodeDecodeError:
        uso("%s %s não está em UTF-8" % (o_que, caminho), "salve o arquivo em UTF-8 e rode de novo.")


def normalizar(texto):
    texto = texto.replace("\r\n", "\n")
    return texto if texto.endswith("\n") else texto + "\n"


# F62 s4: o apontamento (sdd/apontamentos/<ID>.md); o molde mora em apontamentos.py, ao lado, também lido pelo roadmap.sh
APO = None
APO_ALVO = APO_TEXTO = None
if VERBO == "apontamento":
    _apo_py = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "apontamentos.py")
    if not os.path.isfile(_apo_py):
        uso("falta o apontamentos.py ao lado do gravador",
            "copie sdd/bin/apontamentos.py do SDD Open para o lado do gravador (o init do sdd-open completa o que falta "
            "em sdd/bin/) e rode de novo; nada foi enviado.")
    _spec = importlib.util.spec_from_file_location("sdd_apontamentos", _apo_py)
    APO = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(APO)
    APO_ALVO = OPC["--para"].strip()
    _dono = APO.frente_do_alvo(APO_ALVO)
    if _dono is None:
        uso("o alvo fora do molde: %s" % APO_ALVO,
            "passe sdd/investigacoes/<ID>.md, sdd/investigacoes/<ID>/<nome>.md ou sdd/anexos/<ID>/<arquivo> de outra "
            "frente (bash sdd/bin/roadmap.sh investigacoes <ID> mostra as investigações dela).")
    if _dono == POS[0]:
        recusa("o alvo %s é da própria frente %s; nada foi enviado" % (APO_ALVO, POS[0]),
               "a investigação e os anexos da frente já aparecem no Prompt de início dela; aponte só para outra frente.")
    if "--texto" in OPC:
        APO_TEXTO = OPC["--texto"].strip()
        _motivo = APO.recusa_texto(APO_TEXTO)
        if _motivo:
            recusa("%s; nada foi enviado" % _motivo,
                   "diga numa frase o que ler lá e por quê; o detalhe fica no próprio alvo.")
        if "docs-varredura:" in APO_TEXTO.lower():
            # G14 (como na decisão e na fatia): a dispensa viajaria com o dado numa linha pública
            recusa("o apontamento traz a dispensa \"docs-varredura:\", que não vale aqui; nada foi enviado",
                   "tire a dispensa e o dado que ela protegia: um CPF/CNPJ de exemplo vai num anexo.")

# F38: a ficha da frente (sdd/frentes/<ID>.md) vai no mesmo commit da linha da fila
FICHA_NOVA = None
if VERBO == "ficha":
    FICHA_NOVA = ler_ficha_arquivo(OPC["--de"])
elif VERBO == "incluir" and "--ficha" in OPC:
    FICHA_NOVA = ler_ficha_arquivo(OPC["--ficha"])
if FICHA_NOVA is not None:
    FICHA_NOVA = normalizar(FICHA_NOVA)
    if VERBO == "incluir":
        titulo = next((l for l in FICHA_NOVA.splitlines() if l.startswith("# ") or l == "#"), None)
        if titulo is not None and MARCADOR not in titulo:
            recusa('o título da ficha traz um código escrito à mão ("%s"); nada foi enviado' % titulo[:60],
                   "escreva %s no título (# %s <nome>): o gravador põe ali o código que der à frente." % (MARCADOR, MARCADOR))

# F40: a investigação inicial (sdd/investigacoes/<ID>.md) vai no mesmo commit, como a ficha
INVEST_NOVA = None
if VERBO == "investigacao":
    INVEST_NOVA = ler_ficha_arquivo(OPC["--de"], "a investigação")
elif VERBO == "incluir" and "--investigacao" in OPC:
    INVEST_NOVA = ler_ficha_arquivo(OPC["--investigacao"], "a investigação")
if INVEST_NOVA is not None:
    INVEST_NOVA = normalizar(INVEST_NOVA)
NOME_EXTRA = None   # F62 s4: com --nome, a investigação extra sdd/investigacoes/<ID>/<nome>.md

# F62: o documento de apoio (sdd/anexos/<ID>/<nome>.<ext>); o nome sai do --nome ou do arquivo
def nome_anexo(nome, caminho):
    """(nome, extensão) do anexo: o nome reduzido a [a-z0-9-] (sem acento, até 60) e a extensão da lista de texto."""
    raiz_nome, ext = os.path.splitext(os.path.basename(caminho))
    ext = ext[1:].lower() or "md"
    if ext not in EXT_ANEXO:
        recusa("a extensão .%s não é de texto que o anexo aceite; nada foi enviado" % ext,
               "salve o documento como %s e rode de novo." % ", ".join("." + e for e in EXT_ANEXO))
    base = nome if nome is not None else raiz_nome
    base = "".join(c for c in unicodedata.normalize("NFKD", base) if not unicodedata.combining(c)).lower()
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")[:60].strip("-")
    if not base:
        recusa("o nome do anexo ficou vazio (valem letras sem acento, números e hífen); nada foi enviado",
               "passe um nome em --nome, ex.: --nome pesquisa-web.")
    if re.fullmatch(r"con|prn|aux|nul|com[0-9]|lpt[0-9]", base):
        # revisão do código, R1: no Windows esses nomes são dispositivos, com qualquer extensão
        recusa("o nome %s é reservado no Windows e o anexo não abriria lá; nada foi enviado" % base,
               "passe outro nome em --nome, ex.: --nome %s-notas." % base)
    return base, ext


if VERBO == "investigacao" and "--nome" in OPC:
    NOME_EXTRA = nome_anexo(OPC["--nome"], "extra.md")[0]   # a extensão é sempre .md

ANEXO_NOVA = ARQ_ANEXO = None
if VERBO == "anexo":
    ARQ_ANEXO = "%s.%s" % nome_anexo(OPC.get("--nome"), OPC["--de"])
    ANEXO_NOVA = normalizar(ler_ficha_arquivo(OPC["--de"], "o anexo"))

# F53: a conta da frente (sdd/contas/<ID>.md) vai no mesmo commit; "nao fazer" grava a decisão na frente
CONTA_NOVA = None
NAO_FAZER = None   # a decisão "não fazer: <motivo>; poupa <N> h", quando a escolha da conta é nao fazer
if VERBO == "conta":
    CONTA_NOVA = ler_ficha_arquivo(OPC["--de"], "a conta")
elif VERBO == "incluir" and "--conta" in OPC:
    CONTA_NOVA = ler_ficha_arquivo(OPC["--conta"], "a conta")
if CONTA_NOVA is not None:
    CONTA_NOVA = normalizar(CONTA_NOVA)

# F53 s2: a tese do projeto (sdd/TESE.md) vai no mesmo commit da inclusão, ou sozinha pelo verbo tese
TESE = "sdd/TESE.md"
TESE_NOVA = None
if VERBO == "tese":
    TESE_NOVA = ler_ficha_arquivo(OPC["--de"], "a tese")
elif VERBO == "incluir" and "--tese" in OPC:
    TESE_NOVA = ler_ficha_arquivo(OPC["--tese"], "a tese")
if TESE_NOVA is not None:
    TESE_NOVA = normalizar(TESE_NOVA)
if "--prioridade" in OPC and OPC["--prioridade"].strip().lower() == "media":
    OPC["--prioridade"] = "média"   # a fila guarda com acento; o leitor aceita os dois


# --- o texto da fila em cabeça e blocos (Decision 4) ---------------------------------------------------------------
class Fila:
    def __init__(self, texto):
        self.bom = texto.startswith("\ufeff")
        if self.bom:
            texto = texto[1:]
        self.eol = "\r\n" if "\r\n" in texto else "\n"
        linhas = [l.rstrip("\r") for l in texto.split("\n")]
        if linhas and linhas[-1] == "":
            linhas.pop()
        self.cabeca, self.blocos = [], []
        for l in linhas:
            m = CABECALHO.match(l)
            if m:
                self.blocos.append([m.group(1), [l]])
            elif self.blocos:
                self.blocos[-1][1].append(l)
            else:
                self.cabeca.append(l)

    def texto(self):
        """As linhas como estão; só garante uma linha vazia entre um trecho e o bloco seguinte, e nenhuma vazia no fim
        do arquivo (o bloco movido para o fim não arrasta a vazia dele). O fim de linha é o do arquivo."""
        trechos = [list(self.cabeca)] + [list(ls) for _, ls in self.blocos]
        saida = []
        for i, ls in enumerate(trechos):
            if i == len(trechos) - 1:
                while ls and not ls[-1].strip():
                    ls.pop()
            elif ls and ls[-1].strip():
                ls.append("")
            saida.extend(ls)
        t = self.eol.join(saida) + self.eol
        return ("\ufeff" if self.bom else "") + t

    def ids(self):
        return [b[0] for b in self.blocos]

    def bloco(self, fid):
        for b in self.blocos:
            if b[0] == fid:
                return b
        recusa("a frente %s não está na fila" % fid, "confira o id com bash sdd/bin/roadmap.sh estado.")

    @staticmethod
    def achar(ls, chave):
        for i, l in enumerate(ls):
            m = CHAVE.match(l)
            if m and SINONIMO.get(m.group(1).strip(), m.group(1).strip()) == chave:
                return i, m.group(2).strip()
        return None, None

    def ler(self, fid, chave):
        return self.achar(self.bloco(fid)[1], chave)[1]

    def por_chave(self, fid, chave, valor):
        ls = self.bloco(fid)[1]
        i, atual = self.achar(ls, chave)
        if i is not None:
            if valor == "":
                del ls[i]
            else:
                ls[i] = "- %s: %s" % (chave, valor)
            return
        if valor == "":
            return
        ultimo = 0
        for j, l in enumerate(ls):
            if CHAVE.match(l):
                ultimo = j
        ls.insert(ultimo + 1, "- %s: %s" % (chave, valor))


def lista(v):
    return ", ".join(x.strip() for x in v.split(",") if x.strip())


def aplicar(texto):
    """Devolve o texto novo, ou sai 2 / 10 / 64 / 11. texto None = sem fila na padrão."""
    if VERBO == "criar":
        if texto is not None:
            uso("a fila já existe na %s" % PADRAO, "use os outros verbos (incluir, mover, editar…) para mudá-la.")
        return RASCUNHO
    if texto is None:
        print("sem %s na origin/%s: não há fila para mudar." % (FILA, PADRAO))
        fim(11, "crie a fila com: bash sdd/bin/roadmap-gravar.sh criar --de <rascunho> (a skill sdd-roadmap conduz).")
    if VERBO == "tese":
        return texto   # F53 s2: a fila não muda; a tese vai no commit
    f = Fila(texto)
    fid = FID
    if VERBO == "incluir":
        if not OPC["--nome"].strip():
            recusa("nome vazio", "toda frente tem nome; passe um em --nome.")
        if fid in f.ids():
            recusa("a frente %s já está na fila" % fid, "escolha outro id, ou use editar para mudar a que existe.")
        ls = ["## %s %s" % (fid, OPC["--nome"].strip())]
        valores = {"features": lista(OPC["--features"]), "depois de": lista(OPC.get("--depois-de", "")),
                   "branch": OPC.get("--branch", "").strip(), "proxima": OPC.get("--proxima", "").strip(),
                   "por que": OPC.get("--por-que", "").strip(), "apetite": OPC.get("--apetite", "").strip(),
                   "prioridade": OPC.get("--prioridade", "").strip(), "esforco": OPC.get("--esforco", "").strip()}
        if NAO_FAZER:
            valores["decisao"] = NAO_FAZER
        ls += ["- %s: %s" % (k, valores[k]) for k in ORDEM if valores.get(k)]
        pos = len(f.blocos)
        if "--antes-de" in OPC:
            f.bloco(OPC["--antes-de"])
            pos = f.ids().index(OPC["--antes-de"])
        f.blocos.insert(pos, [fid, ls])
        return f.texto()
    f.bloco(fid)
    if VERBO in ("ficha", "investigacao", "anexo", "decisao", "fatia", "apontamento"):
        return texto   # a fila não muda; o documento vai no commit (FICHA_NOVA, INVEST_NOVA ou ANEXO_NOVA)
    if VERBO == "conta":
        if NAO_FAZER and f.ler(fid, "decisao") is None:
            f.por_chave(fid, "decisao", NAO_FAZER)   # o "sem conta" que ganhou os números e deu não fazer
            return f.texto()
        return texto
    if VERBO == "feature":
        atual = [x.strip() for x in (f.ler(fid, "features") or "").split(",") if x.strip()]
        if POS[1] in atual:
            print("a feature %s já está na frente %s." % (POS[1], fid))
            fim(10)
        f.por_chave(fid, "features", ", ".join(atual + [POS[1]]))
        return f.texto()
    if VERBO == "mover":
        ids = f.ids()
        i = ids.index(fid)
        bloco = f.blocos.pop(i)
        if "--topo" in OPC:
            j = 0
        elif "--fim" in OPC:
            j = len(f.blocos)
        else:
            alvo = OPC["--antes-de"]
            if alvo == fid:
                recusa("mover %s antes dela mesma" % fid, "passe outra frente em --antes-de.")
            f.bloco(alvo)
            j = f.ids().index(alvo)
        f.blocos.insert(j, bloco)
        if f.ids() == ids:
            print("a frente %s já está nessa posição." % fid)
            fim(10)
        return f.texto()
    if VERBO == "editar":
        antes = f.texto()
        cab = f.bloco(fid)[1]
        if "--nome" in OPC:
            if not OPC["--nome"].strip():
                recusa("nome vazio", "toda frente tem nome; passe um.")
            cab[0] = "## %s %s" % (fid, OPC["--nome"].strip())
        mapa = {"--branch": "branch", "--depois-de": "depois de", "--proxima": "proxima", "--por-que": "por que",
                "--apetite": "apetite", "--prioridade": "prioridade", "--esforco": "esforco"}
        for opc, chave in mapa.items():
            if opc in OPC:
                v = OPC[opc].strip()
                f.por_chave(fid, chave, lista(v) if chave == "depois de" else v)
        if f.texto() == antes:
            print("nada muda na frente %s." % fid)
            fim(10)
        return f.texto()
    # encerrar | descartar
    if f.ler(fid, "decisao") is not None:
        recusa("a frente %s já tem decisao: %s" % (fid, f.ler(fid, "decisao")),
               "uma decisão por frente; para trocá-la, apague a atual com a pessoa e grave de novo.")
    tipo = "encerrada" if VERBO == "encerrar" else "descartada"
    f.por_chave(fid, "decisao", "%s %s, %s" % (tipo, DATA, OPC["--motivo"].strip()))
    return f.texto()


def validar(novo):
    """O leitor estrito é o juiz (Decision 4): qualquer erro dele ⇒ 2, com as linhas dele."""
    d = tempfile.mkdtemp(prefix="sdd-roadmap-")
    try:
        caminho = os.path.join(d, "ROADMAP.md")
        with open(caminho, "w", encoding="utf-8", newline="") as h:
            h.write(novo)
        leitor = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "roadmap.sh")
        bash = os.environ.get("SDD_ROADMAP_BASH") or "bash"
        try:
            p = subprocess.run([bash, leitor, "lint", "--so-fila", "--fila", caminho, "--raiz", RAIZ],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                               encoding="utf-8", errors="replace")
        except OSError:
            uso("não consegui rodar o leitor %s" % leitor, "confira se sdd/bin/roadmap.sh existe ao lado deste script.")
        rc_valida = p.returncode
        if rc_valida != 0 and rc_valida != 2:
            uso("o leitor saiu %d ao validar: %s" % (rc_valida, (p.stdout.strip().splitlines() or ["?"])[0]),
                "confira o sdd/bin/roadmap.sh ao lado deste script.")
        if rc_valida != 0:
            for l in p.stdout.splitlines():
                if l.startswith("RESULTADO:") or l.startswith("→ rode"):
                    continue
                print(l.replace(caminho, FILA))
            recusa("a fila ficaria inválida; nada foi enviado", "corrija o pedido (os erros acima dizem a linha).")
    finally:
        for n in os.listdir(d):
            os.remove(os.path.join(d, n))
        os.rmdir(d)


def validar_ficha(texto):
    """F38: a ficha passa pelo leitor (roadmap.sh ficha --checar), o mesmo que a lê para o quadro."""
    d = tempfile.mkdtemp(prefix="sdd-roadmap-ficha-")
    try:
        caminho = os.path.join(d, "%s.md" % FID)
        with open(caminho, "w", encoding="utf-8", newline="") as h:
            h.write(texto)
        leitor = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "roadmap.sh")
        bash = os.environ.get("SDD_ROADMAP_BASH") or "bash"
        try:
            p = subprocess.run([bash, leitor, "ficha", "--checar", caminho], stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
        except OSError:
            uso("não consegui rodar o leitor %s" % leitor, "confira se sdd/bin/roadmap.sh existe ao lado deste script.")
        if p.returncode not in (0, 2):
            uso("o leitor saiu %d ao conferir a ficha: %s" % (p.returncode, (p.stdout.strip().splitlines() or ["?"])[0]),
                "confira o sdd/bin/roadmap.sh ao lado deste script (ele precisa conhecer a ficha: v2.38 ou mais nova).")
        if p.returncode == 2:
            for l in p.stdout.splitlines():
                if l.startswith("RESULTADO:") or l.startswith("→ corrija"):
                    continue
                print(l.replace(caminho, "a ficha"))
            recusa("a ficha está fora do molde; nada foi enviado",
                   "corrija a ficha (molde sdd/templates/FICHA_FRENTE_TEMPLATE.md) e rode de novo.")
    finally:
        for n in os.listdir(d):
            os.remove(os.path.join(d, n))
        os.rmdir(d)


def conferir_objetivo(texto):
    """F78 s2: o 1º parágrafo do Objetivo é o "Para quê" do cartão. Frente nova com ele vazio, do molde ou longo é
    recusada; a ficha de uma frente que já existe só recebe o aviso."""
    corpo = re.split(r"\n[ \t]*\n", SIM.corpo_da_secao(texto, "Objetivo").strip())[0]
    motivo = SIM.recusa(corpo)
    if motivo is None:
        return
    frase = "o 1º parágrafo do Objetivo %s" % motivo
    if VERBO != "incluir":
        print("⚠️ %s; o cartão de retomada mostra só até %d caracteres dele" % (frase, SIM.TETO))
        return
    recusa("%s; nada foi enviado" % frase,
           "comece o Objetivo com uma frase de até %d caracteres, em palavras simples, dizendo o que muda para a pessoa; o "
           "detalhe vai do 2º parágrafo em diante." % SIM.TETO)


def montar_commit(base, arquivos, msg):
    """arquivos: {caminho: texto}; todos no mesmo commit, por índice temporário (nenhuma pasta de trabalho muda)."""
    d = tempfile.mkdtemp(prefix="sdd-roadmap-indice-")
    try:
        env = dict(os.environ, GIT_INDEX_FILE=os.path.join(d, "index"))
        git_ok("read-tree", base, env=env)
        for caminho, texto in sorted(arquivos.items()):
            rc, blob, err = git_bytes("hash-object", "-w", "--stdin", entrada=texto.encode("utf-8"))
            if rc != 0:
                uso("git hash-object falhou: %s" % primeira(err), "confira o repositório e rode de novo; nada foi enviado.")
            git_ok("update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob.decode("ascii").strip(), caminho),
                   env=env)
        arvore = git_ok("write-tree", env=env).strip()
    finally:
        for n in os.listdir(d):
            os.remove(os.path.join(d, n))
        os.rmdir(d)
    # useConfigOnly: sem user.name/user.email (no config ou no ambiente), o git inventaria um autor com o nome da
    # máquina e o commit iria para a padrão assim (revisão D2, item 1)
    rc, out, err = git("-c", "user.useConfigOnly=true", "commit-tree", arvore, "-p", base, "-m", msg)
    if rc != 0:
        uso("o git não sabe quem você é (%s)" % primeira(err),
            'rode git config user.name "Seu Nome" e git config user.email "seu e-mail" e tente de novo; '
            "nada foi enviado.")
    return out.strip()


REMOTA = "refs/remotes/origin/" + PADRAO
REDE = dict(os.environ, GIT_TERMINAL_PROMPT="0")


def buscar():
    rc, _, err = git("fetch", "-q", "origin", "+refs/heads/%s:%s" % (PADRAO, REMOTA), env=REDE)
    if rc != 0 and "couldn't find remote ref" in err:
        uso("a branch %s não existe no origin" % PADRAO,
            "confira project.default_branch em sdd/config.yaml, ou envie a %s ao remoto antes de criar a fila." % PADRAO)
    if rc != 0:
        print("🛑 roadmap-gravar: não consegui buscar a %s do origin: %s" % (PADRAO, primeira(err)))
        fim(20, "confira a rede e o acesso ao remoto (git fetch origin) e rode de novo; nada foi enviado.")
    base = git_ok("rev-parse", "--verify", REMOTA + "^{commit}").strip()
    rc, texto, _ = git_bytes("show", base + ":" + FILA)
    if rc != 0:
        return base, None
    try:
        return base, texto.decode("utf-8")
    except UnicodeDecodeError:
        # regravar com "replace" estragaria em silêncio linhas que ninguém pediu para mudar (revisão do código, item 3)
        recusa("a fila na origin/%s não está em UTF-8" % PADRAO,
               "salve o sdd/ROADMAP.md em UTF-8 (com a pessoa, na branch padrão) e rode de novo; nada foi enviado.")


FID = MSG = CAMINHO_FICHA = CAMINHO_INVEST = FICHA_DA_VEZ = INVEST_DA_VEZ = CAMINHO_CONTA = CONTA_DA_VEZ = None
CAMINHO_ANEXO = CAMINHO_DEC = CAMINHO_FAT = CAMINHO_APO = None


def preparar(fid):
    """F59: o estado que depende do código da frente. No incluir, refeito a cada tentativa (o código pode mudar no
    reenvio); nos outros verbos, uma vez, com o <ID> dado. O marcador vira o código antes de validar e de gravar."""
    global FID, MSG, CAMINHO_FICHA, CAMINHO_INVEST, FICHA_DA_VEZ, INVEST_DA_VEZ, CAMINHO_CONTA, CONTA_DA_VEZ
    global CAMINHO_ANEXO, CAMINHO_DEC, CAMINHO_FAT, CAMINHO_APO
    FID = fid
    MSG = {"criar": "roadmap: criar a fila", "tese": "roadmap: tese"}.get(VERBO) or "roadmap: %s %s" % (VERBO, fid)
    CAMINHO_FICHA = "%s/%s.md" % (FICHAS, fid) if fid else None
    CAMINHO_INVEST = "%s/%s.md" % (INVESTIGACOES, fid) if fid else None
    FICHA_DA_VEZ = FICHA_NOVA.replace(MARCADOR, fid) if FICHA_NOVA is not None else None
    INVEST_DA_VEZ = INVEST_NOVA.replace(MARCADOR, fid) if INVEST_NOVA is not None else None
    CAMINHO_CONTA = "%s/%s.md" % (CONTAS, fid) if fid else None   # F53
    CONTA_DA_VEZ = CONTA_NOVA.replace(MARCADOR, fid) if CONTA_NOVA is not None else None
    if VERBO == "anexo":   # F62: o anexo vai como veio (o {{CODIGO}} não é trocado)
        CAMINHO_ANEXO = "%s/%s/%s" % (ANEXOS, fid, ARQ_ANEXO)
        MSG = "roadmap: anexo %s %s" % (fid, ARQ_ANEXO)
    if VERBO == "decisao":   # F62 s2: a mensagem leva o código da decisão, que só sai com o arquivo da padrão
        CAMINHO_DEC = "%s/%s.md" % (DEC.PASTA, fid)
    if VERBO == "fatia":     # F62 s3: a mensagem leva o código da fatia, que no incluir só sai com o arquivo da padrão
        CAMINHO_FAT = "%s/%s.md" % (FAT.PASTA, fid)
    if NOME_EXTRA is not None:   # F62 s4: a investigação extra
        CAMINHO_INVEST = "%s/%s/%s.md" % (INVESTIGACOES, fid, NOME_EXTRA)
        MSG = "roadmap: investigacao %s %s" % (fid, NOME_EXTRA)
    if VERBO == "apontamento":   # F62 s4
        CAMINHO_APO = "%s/%s.md" % (APO.PASTA, fid)
        MSG = "roadmap: apontamento %s %s%s" % (fid, "retirar " if APO_TEXTO is None else "", APO_ALVO)


def proximo_codigo(base, texto):
    """F59 (Decision 1): 1 + o maior n entre os IDs F<n> da fila e as fichas e investigações F<n>.md da padrão
    buscada; sem nenhum, F1. Zero à esquerda e ID em texto não contam."""
    nums = [int(m.group(1)) for m in (CODIGO.match(i) for i in (Fila(texto).ids() if texto is not None else [])) if m]
    for nome in git_ok("ls-tree", "--name-only", base, "--", FICHAS + "/", INVESTIGACOES + "/").splitlines():
        m = CODIGO.match(os.path.basename(nome)[:-3]) if nome.endswith(".md") else None
        if m:
            nums.append(int(m.group(1)))
    return "F%d" % (max(nums or [0]) + 1)


def doc_em(base, caminho):
    """O texto do documento da frente em <base>, ou None."""
    if not caminho:
        return None
    rc, dados, _ = git_bytes("show", base + ":" + caminho)
    return dados.decode("utf-8", errors="replace") if rc == 0 else None


def ficha_em(base):
    return doc_em(base, CAMINHO_FICHA)


def validar_investigacao(texto, o_que="a investigação", escreva="escreva a investigação inicial"):
    """F40: conferência mínima — texto, não vazio, até TETO_INVESTIGACAO bytes (o conteúdo nunca sai no quadro).
    F62: o mesmo juiz do anexo (o_que="o anexo")."""
    if not texto.strip():
        recusa("%s está vazi%s; nada foi enviado" % (o_que, o_que[0]), "%s e rode de novo." % escreva)
    if "\x00" in texto:
        recusa("%s não é texto (tem byte nulo); nada foi enviado" % o_que,
               "grave %s como texto (markdown); anexo binário não entra." % o_que)
    tam = len(texto.encode("utf-8"))
    if tam > TETO_INVESTIGACAO:
        recusa("%s tem %d bytes, acima do teto de %d; nada foi enviado" % (o_que, tam, TETO_INVESTIGACAO),
               "resuma %s (o detalhe bruto fica fora do repositório) e rode de novo." % o_que)


def achados_da_varredura(linhas, rel, rotulo):
    """F62: repassa as linhas 🔴 da varredura com o rótulo no lugar do arquivo temporário, e recusa (o trecho nunca)."""
    for l in linhas:
        if l.startswith("🔴") or l.startswith("   …"):
            print(l.replace(rel, rotulo))
    recusa("a varredura achou em %s dado que não pode ficar no repositório; nada foi enviado" % rotulo,
           "tire o dado (o trecho não é mostrado de propósito) e rode de novo; um CPF/CNPJ de exemplo pode ser "
           "dispensado com \"docs-varredura: aceito — <motivo>\" na linha dele ou na de cima.")


def regras_proprias():
    """F62 (G16): as regras do docs-varredura.py que não dependem do gitleaks, ou None sem o arquivo."""
    caminho = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "docs-varredura.py")
    if not os.path.isfile(caminho):
        return None
    try:
        spec = importlib.util.spec_from_file_location("docs_varredura", caminho)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.regras_do_arquivo
    except Exception:   # versão antiga ou arquivo estragado: nada pode ser conferido
        return None


def varrer(texto, rel, rotulo):
    """F62 (Decision 3): o texto a gravar passa pelo docs-varredura.sh --pasta antes do envio, sozinho numa pasta
    temporária. 0 segue; 1 recusa; 2 (sem o gitleaks) recusa, salvo --aceito-nao-conferido, quando as regras próprias
    da varredura ainda valem; sem o docs-varredura ao lado, recusa sempre."""
    sh = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "docs-varredura.sh")
    sem = ("o docs-varredura não está ao lado do gravador: nada pode ser conferido em %s; nada foi enviado" % rotulo,
           "copie sdd/bin/docs-varredura.sh e docs-varredura.py do SDD Open para o lado do gravador (o init do "
           "sdd-open completa o que falta em sdd/bin/) e rode de novo.")
    if not os.path.isfile(sh):
        recusa(*sem)
    d = tempfile.mkdtemp(prefix="sdd-roadmap-varredura-")
    try:
        dados = texto.encode("utf-8")
        with open(os.path.join(d, rel), "wb") as h:
            h.write(dados)
        try:
            p = subprocess.run([os.environ.get("SDD_ROADMAP_BASH") or "bash", sh, "--pasta", d], stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
        except OSError:
            recusa(*sem)
        saida = p.stdout.replace(d + os.sep, "").replace(d + "/", "").replace(d, "a pasta temporária")
        if p.returncode == 0:
            return
        if p.returncode == 1:
            achados_da_varredura(saida.splitlines(), rel, rotulo)
        if p.returncode != 2:
            uso("a varredura saiu %d ao conferir %s: %s" % (p.returncode, rotulo, (saida.strip().splitlines() or ["?"])[0]),
                "rode bash sdd/bin/docs-varredura.sh -h e confira o Python e o gitleaks; nada foi enviado.")
        if "--aceito-nao-conferido" not in OPC:
            recusa("a varredura não conferiu %s: sem o gitleaks, o segredo não é procurado; nada foi enviado" % rotulo,
                   "instale o gitleaks (brew install gitleaks) e rode de novo; ou, com o OK da pessoa, passe "
                   "--aceito-nao-conferido (as outras regras da varredura continuam valendo).")
        regras = regras_proprias()
        if regras is None:
            recusa(*sem)
        lista = regras(rel, dados, False)
        if lista:
            achados_da_varredura(["🔴 %s · %s" % ("%s:%d" % (r, n) if n else r, regra) for r, n, regra in lista],
                                 rel, rotulo)
        print("⚠️  a busca de segredo (gitleaks) não rodou em %s; as outras regras da varredura passaram." % rotulo)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def rodar_carteira(*args, junto=True):
    """O carteira.sh ao lado deste script; junto=False deixa o stderr à parte (o stdout do --json é só o documento)."""
    leitor = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "carteira.sh")
    bash = os.environ.get("SDD_ROADMAP_BASH") or "bash"
    try:
        return subprocess.run([bash, leitor] + list(args), stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT if junto else subprocess.PIPE,
                              stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    except OSError:
        uso("não consegui rodar %s" % leitor, "confira se sdd/bin/carteira.sh existe ao lado deste script.")


def validar_tese(texto):
    """F53 s2 (Decision 1): a tese passa pelo carteira.sh conferir-tese, o leitor único da tese (S17 incluído)."""
    d = tempfile.mkdtemp(prefix="sdd-roadmap-tese-")
    try:
        caminho = os.path.join(d, "tese.md")
        with open(caminho, "w", encoding="utf-8", newline="") as h:
            h.write(texto)
        p = rodar_carteira("conferir-tese", caminho)
        if p.returncode not in (0, 2):
            uso("o carteira.sh saiu %d ao conferir a tese: %s" % (p.returncode, (p.stdout.strip().splitlines() or ["?"])[0]),
                "confira o sdd/bin/carteira.sh ao lado deste script (ele precisa do conferir-tese: v2.51 ou mais nova).")
        if p.returncode == 2:
            for l in p.stdout.splitlines():
                if not l.startswith("RESULTADO:"):
                    print(l.replace(caminho, "a tese"))
            recusa("a tese está fora do molde; nada foi enviado",
                   "corrija a tese (molde sdd/templates/TESE_TEMPLATE.md) e rode de novo.")
    finally:
        for n in os.listdir(d):
            os.remove(os.path.join(d, n))
        os.rmdir(d)


def validar_conta(texto, tese=None):
    """F53: a conta passa pela recusa de caractere de controle (S17) e pelo carteira.sh conferir, o mesmo juiz da conta.
    F53 s2: com a tese que estará na padrão depois do envio, o conferir recebe --tese (o trecho citado tem de estar
    nela). Devolve a decisão "descartada <data>, não fazer: …; poupa N h" quando a escolha é nao fazer, senão None."""
    for n, linha in enumerate(texto.split("\n"), 1):
        if CONTROLE.search(linha.replace("\t", " ")):
            recusa("a conta tem caractere de controle na linha %d; nada foi enviado" % n,
                   "cada valor da conta cabe numa linha só, sem quebra de linha nem caractere de controle: "
                   "reescreva a linha %d." % n)
    d = tempfile.mkdtemp(prefix="sdd-roadmap-conta-")
    try:
        caminho = os.path.join(d, "conta.md")
        with open(caminho, "w", encoding="utf-8", newline="") as h:
            h.write(texto)
        extra = []
        if tese is not None:
            extra = ["--tese", os.path.join(d, "tese.md")]
            with open(extra[1], "w", encoding="utf-8", newline="") as h:
                h.write(tese)
        p = rodar_carteira("conferir", caminho, *extra)
        if p.returncode not in (0, 2):
            uso("o carteira.sh saiu %d ao conferir a conta: %s" % (p.returncode, (p.stdout.strip().splitlines() or ["?"])[0]),
                "confira o sdd/bin/carteira.sh ao lado deste script.")
        if p.returncode == 2:
            for l in p.stdout.splitlines():
                if not l.startswith("RESULTADO:"):
                    print(l.replace(caminho, "a conta"))
            recusa("a conta está fora do molde; nada foi enviado",
                   "corrija a conta (molde sdd/templates/CONTA_FRENTE_TEMPLATE.md) e rode de novo.")
        # revisão 1, R1: lê como o carteira.sh lê (sem BOM, sem comentário, linha com recuo)
        limpo = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), texto.lstrip("\ufeff"),
                       flags=re.S)                             # rodada 2, R1: a quebra do comentário fica
        campos = {}                                            # rodada 3, R2: linha a linha, strip() como o carteira.sh
        for l in limpo.replace("\r\n", "\n").split("\n"):
            m = re.match(r"^-\s+(escolha|motivo|data):[ \t]*(.*)$", l.strip())
            if m:
                campos[m.group(1)] = m.group(2).strip()
        if campos.get("escolha") != "nao fazer":
            return None
        motivo = campos.get("motivo", "")
        m = RS_NUM.search(motivo)
        if m:
            recusa('O quadro publicado não mostra valores em reais (motivo do não fazer: "%s"); nada foi enviado'
                   % m.group(0), 'escreva em horas ("20 horas por mês") ou tire o valor.')
        p = rodar_carteira("conta", "--de", caminho, "--json", junto=False)
        poupa = json.loads(p.stdout)["poupa_horas"] if p.returncode == 0 else None
        return "descartada %s, não fazer: %s; poupa %d h" % (campos["data"], motivo, poupa or 0)
    finally:
        for n in os.listdir(d):
            os.remove(os.path.join(d, n))
        os.rmdir(d)


def bloco_de(texto, fid):
    """As linhas com conteúdo do bloco da frente (a vazia do fim não conta)."""
    if texto is None:
        return None
    for b in Fila(texto).blocos:
        if b[0] == fid:
            return [l for l in b[1] if l.strip()]
    return None


def montar_decisao(atual):
    """F62 s2: (linha nova, código, arquivo novo) sobre o arquivo da padrão desta tentativa; recusa alvo que não vale
    e arquivo fora do molde (o gravador nunca acrescenta a um arquivo que o leitor reprova)."""
    lidas, erros = DEC.ler(atual or "")
    if erros:
        for n, motivo in erros[:5]:
            print("🔴 %s:%d · %s" % (CAMINHO_DEC, n, motivo))
        recusa("o arquivo %s na origin/%s está fora do molde; nada foi enviado" % (CAMINHO_DEC, PADRAO),
               "corrija o arquivo com a pessoa, na branch padrão (as linhas acima dizem onde), e rode de novo.")
    estado = DEC.vale(lidas)
    texto, est, quem, alvo = TEXTO_DEC, ("decidida" if "--decidida" in OPC else "proposta"), QUEM, ALVO_DEC
    if ALVO_DEC is not None:
        if ALVO_DEC not in estado:
            recusa("a decisão DEC-%d não existe em %s; nada foi enviado" % (ALVO_DEC, CAMINHO_DEC),
                   "veja as decisões com: bash sdd/bin/roadmap.sh decisoes %s." % FID)
        if estado[ALVO_DEC] is not None:
            recusa("a decisão DEC-%d já não vale (substituída por DEC-%d); nada foi enviado"
                   % (ALVO_DEC, estado[ALVO_DEC]),
                   "aponte a que vale hoje (bash sdd/bin/roadmap.sh decisoes %s)." % FID)
    if "--confirma" in OPC:
        proposta = next(d for d in lidas if d.n == ALVO_DEC)
        if proposta.estado != "proposta":
            recusa("a DEC-%d já está decidida; nada foi enviado" % ALVO_DEC,
                   "--confirma vale para uma proposta; para mudar uma decisão, use --texto … --substitui DEC-%d."
                   % ALVO_DEC)
        if "docs-varredura:" in proposta.texto.lower():
            # revisão do código, rodada 1, R1: uma proposta editada à mão não traz a dispensa para a linha decidida
            recusa("a DEC-%d traz a dispensa \"docs-varredura:\", que não vale numa decisão; nada foi enviado" % ALVO_DEC,
                   "grave a decisão com o texto sem a dispensa: decisao %s --texto … --decidida --por <quem> "
                   "--substitui DEC-%d." % (FID, ALVO_DEC))
        texto, est = proposta.texto, "decidida"
    n = DEC.proximo(lidas)
    linha = DEC.nova_linha(n, DATA, est, quem, texto, alvo)
    if any(estado[d.n] is None and sem_codigo(d.bruta) == sem_codigo(linha) for d in lidas):
        print("a decisão já está assim em %s na origin/%s." % (CAMINHO_DEC, PADRAO))
        fim(10)
    return linha, n, DEC.juntar(atual, linha, FID)


def sem_codigo(linha):
    return re.sub(r"^- DEC-[0-9]+ · ", "", linha)


# --- F62 s3: a fatia planejada -------------------------------------------------------------------------------------
RE_FASE_DOC = re.compile(r"^(?:ESCOPO|BRAINSTORM|DEFINE|DESIGN|BUILD_REPORT)_(.+)\.md$")
RE_LEDGER_NOME = re.compile(r"^(s[1-9][0-9]*)_")


def features_da_fatia(texto):
    """As features da linha features: da frente (Decision 3), ou recusa."""
    feats = [x.strip() for x in (Fila(texto).ler(FID, "features") or "").split(",") if x.strip()]
    if not feats:
        recusa("a frente %s não tem feature na fila; nada foi enviado" % FID,
               "a fatia é de uma feature: acrescente-a com roadmap-gravar.sh feature %s <FEATURE>." % FID)
    return feats


def fatias_da_padrao(base, feats):
    """(publicadas, ocupados): os s<m> com ledger de alguma feature da frente na padrão, e todos os s<m> que já têm
    ledger ou documento de fase (o documento sem sufixo é a s1)."""
    publicadas = set()
    for nome in git_ok("ls-tree", "-r", "--name-only", base, "--",
                       *["sdd/releases/%s/" % f for f in feats]).splitlines():
        arq = os.path.basename(nome)
        if not arq.endswith(".yaml") or arq.startswith("CURATOR"):
            continue
        rc, dados, _ = git_bytes("show", "%s:%s" % (base, nome))
        m = re.search(r"^slice_id:\s*[\"']?(s[1-9][0-9]*)[\"']?\s*(?:#.*)?$",
                      dados.decode("utf-8", errors="replace"), re.M) if rc == 0 else None
        m = m or RE_LEDGER_NOME.match(arq)
        if m:
            publicadas.add(int(m.group(1)[1:]))
    ocupados = set(publicadas)
    for nome in git_ok("ls-tree", "-r", "--name-only", base, "--", "sdd/features", "sdd/archive",
                       "sdd/reports").splitlines():
        m = RE_FASE_DOC.match(os.path.basename(nome))
        if not m:
            continue
        for feat in feats:
            if m.group(1) == feat:
                ocupados.add(1)
            elif m.group(1).startswith(feat + "_s") and re.match(r"^[1-9][0-9]*$", m.group(1)[len(feat) + 2:]):
                ocupados.add(int(m.group(1)[len(feat) + 2:]))
    return publicadas, ocupados


def codigo_opc(k):
    v = (OPC.get(k) or "").strip()
    return int(v[1:]) if v else None


def montar_fatia(atual, base, texto):
    """F62 s3: (linha nova, código, arquivo novo) sobre o arquivo da padrão desta tentativa; recusa o que o DEFINE
    recusa e o arquivo fora do molde (o gravador nunca regrava um arquivo que o leitor reprova)."""
    lidas, erros = FAT.ler(atual or "")
    if erros:
        for n, motivo in erros[:5]:
            print("🔴 %s:%d · %s" % (CAMINHO_FAT, n, motivo))
        recusa("o arquivo %s na origin/%s está fora do molde; nada foi enviado" % (CAMINHO_FAT, PADRAO),
               "corrija o arquivo com a pessoa, na branch padrão (as linhas acima dizem onde), e rode de novo.")
    publicadas, ocupados = fatias_da_padrao(base, features_da_fatia(texto))
    no_arquivo = {f.m: f for f in lidas}
    existem = set(no_arquivo) | publicadas
    dep, antes = codigo_opc("--depois-de"), codigo_opc("--antes-de")
    ver = "veja as fatias com: bash sdd/bin/roadmap.sh fatias %s." % FID
    if antes is not None and antes not in no_arquivo:
        recusa("a fatia s%d não está em %s; nada foi enviado" % (antes, CAMINHO_FAT),
               "--antes-de aponta uma fatia do arquivo; %s" % ver)
    if FAT_M is None:   # incluir
        m = FAT.proximo(ocupados | set(no_arquivo))
        if dep is not None and dep not in existem:
            recusa("a fatia s%d não existe; nada foi enviado" % dep, "--depois-de aponta uma fatia que existe; " + ver)
        linha = FAT.montar(m, OPC["--nome"], OPC["--entrega"], dep, None, OPC["--simples"])
        novo = FAT.incluir(atual, FID, linha, antes)
    else:
        m = FAT_M
        if m not in no_arquivo:
            recusa("a fatia s%d não está em %s; nada foi enviado" % (m, CAMINHO_FAT),
                   "só uma fatia do arquivo se edita ou descarta; " + ver)
        f = no_arquivo[m]
        if f.descarte is not None:
            recusa("a fatia s%d já está descartada; nada foi enviado" % m,
                   "a linha fica como está; para voltar ao plano, inclua uma fatia nova.")
        if "--descartar" in OPC:
            if m in publicadas:
                recusa("a fatia s%d já foi publicada e não se descarta; nada foi enviado" % m,
                       "a publicação é fato (o ledger); planeje o que muda numa fatia nova.")
            linha = FAT.montar(m, f.nome, f.entrega, f.depende, (DATA, OPC["--motivo"]), f.simples)
        else:
            if "--depois-de" in OPC:
                if dep is not None and (dep == m or dep not in existem):
                    recusa("a fatia s%d não pode depender de s%d; nada foi enviado" % (m, dep),
                           "--depois-de aponta outra fatia que existe; " + ver)
            else:
                dep = f.depende
            simples = OPC.get("--simples", f.simples)
            if simples is None:
                print("⚠️ a fatia s%d está sem o texto em palavras simples, e o cartão de retomada mostra o técnico; para pôr: "
                      "fatia %s s%d --simples \"…\"" % (m, FID, m))
            linha = FAT.montar(m, OPC.get("--nome", f.nome), OPC.get("--entrega", f.entrega), dep, None, simples)
        novo = FAT.trocar(atual, m, linha)
        if antes is not None:
            if antes == m:
                recusa("mover s%d antes dela mesma; nada foi enviado" % m, "passe outra fatia em --antes-de.")
            novo = FAT.mover(novo, m, antes)
        elif "--fim" in OPC:
            novo = FAT.mover(novo, m, None)
        if novo == atual:
            print("nada muda na fatia s%d de %s." % (m, FID))
            fim(10)
    erros_novos = FAT.ler(novo)[1]
    if erros_novos:
        for n, motivo in erros_novos[:5]:
            print("🔴 %s:%d · %s" % (CAMINHO_FAT, n, motivo))
        recusa("a mudança deixaria %s fora do molde; nada foi enviado" % CAMINHO_FAT,
               "a dependência fecharia um ciclo: aponte outra fatia em --depois-de.")
    return linha, m, novo


def fatia_ja_aplicada(atual):
    """O editar ou o descartar pedido já está no arquivo da padrão: a linha s<m> é a que montamos e, com --antes-de ou
    --fim, ela está nessa posição. Outras linhas podem ter mudado (revisão do código, rodada 1, R3)."""
    lidas = FAT.ler(atual or "")[0]
    codigos = [f.m for f in lidas]
    alvo = next((f for f in lidas if f.m == FAT_M), None)
    if alvo is None or alvo.bruta != FAT_LINHA:
        return False
    antes = codigo_opc("--antes-de")
    i = codigos.index(FAT_M)
    if antes is not None:
        return i + 1 < len(codigos) and codigos[i + 1] == antes
    if "--fim" in OPC:
        return i == len(codigos) - 1
    return True


# --- F62 s3: a conferência da versão do gravador (Decision 6) -------------------------------------------------------
VIZINHOS = ("roadmap-gravar.sh", "roadmap.sh", "decisoes.py", "fatias.py", "simples.py", "apontamentos.py", "carteira.sh",
            "docs-varredura.sh", "docs-varredura.py")


def historico_de(base, rel):
    """{blob que a padrão já teve em <rel> e trocou: data do commit que o trocou}, de um git log só."""
    # revisão do código, rodada 1, R1: --full-history -m também mostra a troca feita na resolução de um merge
    rc, saida, _ = git("log", "--format=%x00%cs", "--raw", "--no-abbrev", "--no-renames", "--full-history", "-m", base,
                       "--", rel)
    antigos, data = {}, None
    for l in (saida.splitlines() if rc == 0 else []):
        if l.startswith("\x00"):
            data = l[1:].strip()
        elif l.startswith(":"):
            campos = l.split("\t", 1)[0].split()
            if len(campos) >= 4 and data:
                antigos.setdefault(campos[2], data)   # do mais novo ao mais velho: vale a 1ª troca vista
    return antigos


def conferir_versao(base):
    """Recusa (2) quando o gravador ou um vizinho que ele roda é igual a uma versão antiga do sdd/bin/<nome> da padrão;
    avisa e segue quando é diferente e fora do histórico; segue calado quando igual ou ausente na padrão."""
    pasta = os.environ.get("SDD_ROADMAP_BIN", "")
    for n in VIZINHOS:
        local = os.path.join(pasta, n)
        if not os.path.isfile(local):
            continue
        rel = "sdd/bin/" + n
        rc, atual, _ = git("rev-parse", "--verify", "-q", "%s:%s" % (base, rel))
        if rc != 0:
            continue
        rc, meu, _ = git("hash-object", "--path=" + rel, local)
        meu, atual = meu.strip(), atual.strip()
        if rc != 0 or meu == atual:
            continue
        quando = historico_de(base, rel).get(meu)
        if quando:
            print("🛑 roadmap-gravar: o %s desta pasta é uma versão antiga do da origin/%s (trocada em %s); nada foi "
                  "enviado." % (rel, PADRAO, quando))
            fim(2, "atualize esta pasta com a branch padrão (git pull na %s; numa frente, git merge origin/%s) e rode de "
                   "novo; se o arquivo antigo está aí de propósito (ex.: reinstalado do pacote), envie-o antes para a "
                   "origin/%s." % (PADRAO, PADRAO, PADRAO))
        print("⚠️  o %s desta pasta difere do da origin/%s e não é uma versão dela: gravando com o desta pasta."
              % (rel, PADRAO))


DEC_VARRIDAS = set()
APO_VARRIDAS = set()
primeiro = None   # (texto, novo, ficha_atual, invest_atual, código, commit, conta_atual, tese_atual, anexo_atual)
INVEST_VARRIDAS = set()


def varrer_invest():
    """F62 (revisão do código, rodada 2, R1): a investigação é conferida como vai ao commit, com o {{CODIGO}} já
    trocado; no incluir, o código pode mudar entre as tentativas, e cada texto novo é conferido de novo."""
    if INVEST_DA_VEZ is not None and INVEST_DA_VEZ not in INVEST_VARRIDAS:
        varrer(INVEST_DA_VEZ, "%s.md" % FID, "a investigação")
        INVEST_VARRIDAS.add(INVEST_DA_VEZ)


if INVEST_NOVA is not None:
    validar_investigacao(INVEST_NOVA)
if ANEXO_NOVA is not None:
    validar_investigacao(ANEXO_NOVA, "o anexo", "escreva o documento de apoio")
    varrer(ANEXO_NOVA, ARQ_ANEXO, "o anexo")
if TESE_NOVA is not None:
    validar_tese(TESE_NOVA)
if VERBO != "incluir":
    preparar(POS[0] if POS else None)
    if FICHA_DA_VEZ is not None:
        validar_ficha(FICHA_DA_VEZ)
        conferir_objetivo(FICHA_DA_VEZ)
    varrer_invest()
FAT_VARRIDAS = set()
FAT_LINHA = None
for tentativa in (1, 2):
    base, texto = buscar()
    if tentativa == 1:
        conferir_versao(base)   # F62 s3 (Decision 6): em todo verbo, com e sem --push
    if primeiro is not None and VERBO == "incluir" and base == primeiro[5]:
        # F59 (revisão do DESIGN, N1): o 1º push entrou e só a resposta se perdeu; a prova é a ponta da padrão ser o
        # próprio commit enviado (conteúdo igual vindo de outra sessão não é o nosso envio)
        print("CODIGO: %s" % primeiro[4])
        print("ENVIADO: a fila da origin/%s já tem esta mudança (o 1º envio tinha entrado)." % PADRAO)
        fim(0, "nas outras pastas, git fetch origin para ver a fila nova.")
    if VERBO == "incluir":
        # F59 (Decision 4): o código sai da padrão desta tentativa; outra sessão pode ter incluído uma frente no meio
        fid = proximo_codigo(base, texto)
        if primeiro is not None and fid != primeiro[4]:
            print("⚠️  o código mudou: %s → %s (outra sessão incluiu uma frente)" % (primeiro[4], fid))
        preparar(fid)
        if FICHA_DA_VEZ is not None:
            validar_ficha(FICHA_DA_VEZ)
            conferir_objetivo(FICHA_DA_VEZ)
        varrer_invest()
    ficha_atual = ficha_em(base) if FICHA_NOVA is not None else None
    invest_atual = doc_em(base, CAMINHO_INVEST) if INVEST_NOVA is not None else None
    conta_atual = doc_em(base, CAMINHO_CONTA) if CONTA_NOVA is not None else None
    anexo_atual = doc_em(base, CAMINHO_ANEXO) if ANEXO_NOVA is not None else None   # F62
    tese_atual = doc_em(base, TESE)   # F53 s2: a tese desta tentativa (o trecho da conta é conferido contra ela)
    if CONTA_NOVA is not None:
        # F53 s2 (Decision 4): por tentativa, com a tese que estará na padrão depois do envio
        NAO_FAZER = validar_conta(CONTA_NOVA, TESE_NOVA if TESE_NOVA is not None else tese_atual)
    if primeiro is not None and VERBO == "anexo" and anexo_atual == ANEXO_NOVA:
        # F62 (revisão do código, R2): o anexo não mexe na fila; o pedido está na padrão mesmo que outra sessão tenha
        # mudado outra frente no meio
        print("ENVIADO: a fila da origin/%s já tem esta mudança (o 1º envio tinha entrado)." % PADRAO)
        fim(0, "nas outras pastas, git fetch origin para ver a fila nova.")
    dec_atual = doc_em(base, CAMINHO_DEC) if VERBO == "decisao" else None   # F62 s2
    if primeiro is not None and VERBO == "decisao" and dec_atual != primeiro[8]:
        # F62 s2 (Decision 5): acrescentar não apaga a linha da outra sessão; se a pedida já está lá, o envio entrou
        # revisão do código, rodada 6, R1: só uma linha que ainda vale é "o 1º envio"; a igual já substituída não conta
        _lidas = DEC.ler(dec_atual or "")[0]
        _estado = DEC.vale(_lidas)
        if any(_estado[d.n] is None and sem_codigo(d.bruta) == sem_codigo(DEC_LINHA) for d in _lidas):
            print("ENVIADO: a origin/%s já tem esta decisão (o 1º envio tinha entrado)." % PADRAO)
            fim(0, "nas outras pastas, git fetch origin para ver a decisão nova.")
    fat_atual = doc_em(base, CAMINHO_FAT) if VERBO == "fatia" else None   # F62 s3
    if primeiro is not None and VERBO == "fatia":
        # F62 s3 (Decision 5): a ponta da padrão é o nosso commit, ou o arquivo já é o que pedimos ⇒ o 1º envio entrou;
        # no editar e no descartar, a linha s<m> mudada por outra sessão ⇒ para, sem apagar a mudança dela
        _lidas = {f.m: f for f in FAT.ler(fat_atual or "")[0]}
        _antes = {f.m: f for f in FAT.ler(primeiro[8] or "")[0]}
        if base == primeiro[5] or (FAT_M is not None and fatia_ja_aplicada(fat_atual)):
            print("ENVIADO: a origin/%s já tem esta mudança da fatia (o 1º envio tinha entrado)." % PADRAO)
            fim(0, "nas outras pastas, git fetch origin para ver as fatias novas.")
        if FAT_M is not None and (_lidas.get(FAT_M) and _lidas[FAT_M].bruta) != (_antes.get(FAT_M) and _antes[FAT_M].bruta):
            print("🛑 roadmap-gravar: a fatia s%d de %s mudou na origin/%s enquanto esta gravação era enviada; nada foi "
                  "enviado." % (FAT_M, FID, PADRAO))
            fim(20, "rode bash sdd/bin/roadmap.sh fatias %s, veja a fatia nova e peça a mudança de novo se ela ainda vale."
                % FID)
    apo_atual = doc_em(base, CAMINHO_APO) if VERBO == "apontamento" else None   # F62 s4
    if primeiro is not None and VERBO == "apontamento":
        # F62 s4 (Decision 2): a ponta da padrão é o nosso commit, ou o arquivo já tem o pedido ⇒ o 1º envio entrou; a
        # linha do mesmo alvo mudada por outra sessão ⇒ para; a linha de outro alvo não importa (fica como está)
        _lidos_agora, _erros_agora = APO.ler(apo_atual or "")
        _agora = {a.alvo: a for a in _lidos_agora}
        _antes = {a.alvo: a for a in APO.ler(primeiro[8] or "")[0]}
        # revisão do código, rodada 6, R1: com linha fora do molde, o alvo ausente da leitura não prova que saiu
        _pedido = not _erros_agora and ((APO_ALVO not in _agora) if APO_TEXTO is None else (
            APO_ALVO in _agora and _agora[APO_ALVO].texto == APO_TEXTO))
        if base == primeiro[5] or _pedido:
            print("ENVIADO: a origin/%s já tem este apontamento (o 1º envio tinha entrado)." % PADRAO)
            fim(0, "nas outras pastas, git fetch origin para ver o apontamento.")
        if (_agora.get(APO_ALVO) and _agora[APO_ALVO].bruta) != (_antes.get(APO_ALVO) and _antes[APO_ALVO].bruta):
            print("🛑 roadmap-gravar: o apontamento de %s para %s mudou na origin/%s enquanto esta gravação era enviada; "
                  "nada foi enviado." % (FID, APO_ALVO, PADRAO))
            fim(20, "rode bash sdd/bin/roadmap.sh investigacoes %s, veja o apontamento novo e peça a mudança de novo se "
                    "ela ainda vale." % FID)
    if primeiro is not None and VERBO not in ("incluir", "decisao", "fatia", "apontamento"):
        if (texto is not None and texto == primeiro[1] and (FICHA_NOVA is None or ficha_atual == FICHA_DA_VEZ)
                and (INVEST_NOVA is None or invest_atual == INVEST_DA_VEZ)
                and (CONTA_NOVA is None or conta_atual == CONTA_DA_VEZ)
                and (TESE_NOVA is None or tese_atual == TESE_NOVA)
                and (ANEXO_NOVA is None or anexo_atual == ANEXO_NOVA)):
            # o 1º push entrou e só a resposta se perdeu, ou outra sessão gravou o mesmo: o resultado é o pedido
            # (revisão D2, item 4b)
            print("ENVIADO: a fila da origin/%s já tem esta mudança (o 1º envio tinha entrado)." % PADRAO)
            fim(0, "nas outras pastas, git fetch origin para ver a fila nova.")
        # editar, feature, encerrar e descartar: o bloco da frente mudou ⇒ para; uma frente incluída ou movida por outra
        # sessão não importa a eles. mover: qualquer mudança de ordem ⇒ para, porque reaplicar a posição apagaria a
        # ordem da outra sessão (revisão do código, item 1; rodada 3, N1). incluir: o código é recalculado acima e o
        # leitor confere o --antes-de.
        mudou = []
        if VERBO not in ("criar", "mover") and bloco_de(texto, FID) != bloco_de(primeiro[0], FID):
            mudou = [FID]
        if VERBO == "mover" and texto is not None and Fila(texto).ids() != Fila(primeiro[0]).ids():
            mudou = [FID]
        if FICHA_NOVA is not None and ficha_atual != primeiro[2]:
            mudou = [FID]   # F38: outra sessão gravou a ficha desta frente; regravar apagaria a dela
        if INVEST_NOVA is not None and invest_atual != primeiro[3]:
            mudou = [FID]   # F40: idem para a investigação inicial
        if CONTA_NOVA is not None and conta_atual != primeiro[6]:
            mudou = [FID]   # F53: idem para a conta
        if ANEXO_NOVA is not None and anexo_atual != primeiro[8]:
            mudou = [FID]   # F62: idem para o anexo
        if TESE_NOVA is not None and tese_atual != primeiro[7]:
            mudou = ["a tese"]   # F53 s2: outra sessão gravou a tese; regravar apagaria a dela
        if mudou:
            # outra sessão mexeu na mesma frente: reaplicar apagaria a mudança dela sem avisar (revisão D2, item 4a)
            print("🛑 roadmap-gravar: %s mudou na origin/%s enquanto esta gravação era enviada; nada foi enviado."
                  % (mudou[0] if mudou[0] == "a tese" else "a frente " + mudou[0], PADRAO))
            fim(20, "rode bash sdd/bin/roadmap.sh estado, veja a fila nova e peça a mudança de novo se ela ainda vale.")
    novo = aplicar(texto)
    validar(novo)
    arquivos = {FILA: novo}
    if VERBO == "decisao":
        codigo_antes = primeiro[4] if primeiro is not None else None
        DEC_LINHA, DEC_N, dec_novo = montar_decisao(dec_atual)
        if codigo_antes is not None and codigo_antes != "DEC-%d" % DEC_N:
            print("⚠️  o código mudou: %s → DEC-%d (outra sessão gravou uma decisão)" % (codigo_antes, DEC_N))
        if DEC_LINHA not in DEC_VARRIDAS:
            varrer(DEC_LINHA + "\n", "decisao.md", "a decisão")
            DEC_VARRIDAS.add(DEC_LINHA)
        MSG = "roadmap: decisao %s DEC-%d" % (FID, DEC_N)
        arquivos[CAMINHO_DEC] = dec_novo
    if VERBO == "fatia":
        codigo_antes = primeiro[4] if primeiro is not None else None
        FAT_LINHA, FAT_N, fat_novo = montar_fatia(fat_atual, base, texto)
        if codigo_antes is not None and codigo_antes != "s%d" % FAT_N:
            print("⚠️  o código mudou: %s → s%d (outra sessão gravou uma fatia)" % (codigo_antes, FAT_N))
        if FAT_LINHA not in FAT_VARRIDAS:
            varrer(FAT_LINHA + "\n", "fatia.md", "a fatia")
            FAT_VARRIDAS.add(FAT_LINHA)
        MSG = "roadmap: fatia %s s%d" % (FID, FAT_N)
        arquivos[CAMINHO_FAT] = fat_novo
    if VERBO == "apontamento":
        _erros = APO.ler(apo_atual)[1] if apo_atual is not None else []
        if _erros:
            recusa("o %s da origin/%s tem %d linha(s) fora do molde (a 1ª: linha %d, %s); nada foi enviado"
                   % (CAMINHO_APO, PADRAO, len(_erros), _erros[0][0], _erros[0][1]),
                   "conserte o arquivo com a pessoa (uma linha por alvo: - <caminho> · <frase>) e rode de novo.")
        if APO_TEXTO is None:
            apo_novo = APO.retirar(apo_atual, APO_ALVO) if apo_atual is not None else None
            if apo_novo is None:
                recusa("a frente %s não aponta para %s; nada foi enviado" % (FID, APO_ALVO),
                       "confira os apontamentos com bash sdd/bin/roadmap.sh investigacoes %s." % FID)
        else:
            if git("cat-file", "-e", "%s:%s" % (base, APO_ALVO))[0] != 0:
                recusa("o alvo %s não existe na origin/%s; nada foi enviado" % (APO_ALVO, PADRAO),
                       "confira o caminho (bash sdd/bin/roadmap.sh investigacoes %s mostra as investigações da outra "
                       "frente)." % APO.frente_do_alvo(APO_ALVO))
            apo_novo = APO.gravar(apo_atual, FID, APO_ALVO, APO_TEXTO)
            if apo_novo == apo_atual:
                print("o apontamento de %s para %s já está assim na origin/%s." % (FID, APO_ALVO, PADRAO))
                fim(10)
            if APO_TEXTO not in APO_VARRIDAS:
                varrer(APO.montar(APO_ALVO, APO_TEXTO) + "\n", "apontamento.md", "o apontamento")
                APO_VARRIDAS.add(APO_TEXTO)
        arquivos[CAMINHO_APO] = apo_novo
    if FICHA_NOVA is not None:
        if VERBO == "incluir" and ficha_atual is not None:
            recusa("já existe a ficha %s na origin/%s" % (CAMINHO_FICHA, PADRAO),
                   "inclua sem --ficha e troque a ficha com: roadmap-gravar.sh ficha %s --de <arquivo>." % FID)
        if VERBO == "ficha" and ficha_atual == FICHA_DA_VEZ:
            print("a ficha de %s já está assim na origin/%s." % (FID, PADRAO))
            fim(10)
        arquivos[CAMINHO_FICHA] = FICHA_DA_VEZ
    if INVEST_NOVA is not None:
        if VERBO == "incluir" and invest_atual is not None:
            recusa("já existe a investigação %s na origin/%s" % (CAMINHO_INVEST, PADRAO),
                   "inclua sem --investigacao e troque com: roadmap-gravar.sh investigacao %s --de <arquivo>." % FID)
        if VERBO == "investigacao" and invest_atual == INVEST_DA_VEZ:
            print("a investigação %s já está assim na origin/%s." % (CAMINHO_INVEST, PADRAO))
            fim(10)
        arquivos[CAMINHO_INVEST] = INVEST_DA_VEZ
    if CONTA_NOVA is not None:
        if VERBO == "incluir" and conta_atual is not None:
            recusa("já existe a conta %s na origin/%s" % (CAMINHO_CONTA, PADRAO),
                   "inclua sem --conta e troque a conta com: roadmap-gravar.sh conta %s --de <arquivo>." % FID)
        if VERBO == "conta" and conta_atual == CONTA_DA_VEZ and novo == texto:
            print("a conta de %s já está assim na origin/%s." % (FID, PADRAO))
            fim(10)
        arquivos[CAMINHO_CONTA] = CONTA_DA_VEZ
    if TESE_NOVA is not None:
        if VERBO == "incluir" and tese_atual is not None:
            recusa("já existe a tese %s na origin/%s" % (TESE, PADRAO),
                   "inclua sem --tese; para trocar a tese, com o OK do aluno: roadmap-gravar.sh tese --de <arquivo>.")
        if VERBO == "tese" and tese_atual == TESE_NOVA:
            print("a tese já está assim na origin/%s." % PADRAO)
            fim(10)
        arquivos[TESE] = TESE_NOVA
    if ANEXO_NOVA is not None:
        if anexo_atual == ANEXO_NOVA:
            print("o anexo %s já está assim na origin/%s." % (CAMINHO_ANEXO, PADRAO))
            fim(10)
        arquivos[CAMINHO_ANEXO] = ANEXO_NOVA
    if VERBO in ("ficha", "investigacao", "tese", "anexo", "decisao", "fatia", "apontamento") or (
            VERBO == "conta" and novo == texto):
        del arquivos[FILA]   # a fila não muda: o commit leva só o documento
    commit = montar_commit(base, arquivos, MSG)
    if primeiro is None:
        primeiro = (texto, novo, ficha_atual, invest_atual, FID, commit, conta_atual, tese_atual, anexo_atual)
        if VERBO == "decisao":   # F62 s2: o código e o arquivo desta tentativa, para o reenvio
            primeiro = (texto, novo, None, None, "DEC-%d" % DEC_N, commit, None, None, dec_atual)
        if VERBO == "fatia":     # F62 s3: o código e o arquivo desta tentativa, para o reenvio
            primeiro = (texto, novo, None, None, "s%d" % FAT_N, commit, None, None, fat_atual)
        if VERBO == "apontamento":   # F62 s4: o arquivo desta tentativa, para o reenvio
            primeiro = (texto, novo, None, None, FID, commit, None, None, apo_atual)
    if not PUSH:
        for l in difflib.unified_diff((texto or "").splitlines(), novo.splitlines(), "a/" + FILA, "b/" + FILA,
                                      lineterm=""):
            print(l)
        if FICHA_NOVA is not None:
            for l in difflib.unified_diff((ficha_atual or "").splitlines(), FICHA_DA_VEZ.splitlines(),
                                          "a/" + CAMINHO_FICHA, "b/" + CAMINHO_FICHA, lineterm=""):
                print(l)
        if INVEST_NOVA is not None:
            for l in difflib.unified_diff((invest_atual or "").splitlines(), INVEST_DA_VEZ.splitlines(),
                                          "a/" + CAMINHO_INVEST, "b/" + CAMINHO_INVEST, lineterm=""):
                print(l)
        if CONTA_NOVA is not None:
            for l in difflib.unified_diff((conta_atual or "").splitlines(), CONTA_DA_VEZ.splitlines(),
                                          "a/" + CAMINHO_CONTA, "b/" + CAMINHO_CONTA, lineterm=""):
                print(l)
        if ANEXO_NOVA is not None:
            for l in difflib.unified_diff((anexo_atual or "").splitlines(), ANEXO_NOVA.splitlines(),
                                          "a/" + CAMINHO_ANEXO, "b/" + CAMINHO_ANEXO, lineterm=""):
                print(l)
        if VERBO == "decisao":
            for l in difflib.unified_diff((dec_atual or "").splitlines(), dec_novo.splitlines(),
                                          "a/" + CAMINHO_DEC, "b/" + CAMINHO_DEC, lineterm=""):
                print(l)
        if VERBO == "fatia":
            for l in difflib.unified_diff((fat_atual or "").splitlines(), fat_novo.splitlines(),
                                          "a/" + CAMINHO_FAT, "b/" + CAMINHO_FAT, lineterm=""):
                print(l)
        if VERBO == "apontamento":
            for l in difflib.unified_diff((apo_atual or "").splitlines(), apo_novo.splitlines(),
                                          "a/" + CAMINHO_APO, "b/" + CAMINHO_APO, lineterm=""):
                print(l)
        if TESE_NOVA is not None:
            for l in difflib.unified_diff((tese_atual or "").splitlines(), TESE_NOVA.splitlines(),
                                          "a/" + TESE, "b/" + TESE, lineterm=""):
                print(l)
        print("")
        if VERBO == "apontamento" or NOME_EXTRA is not None:
            # G14 (governança da s4): a varredura não pega tudo, e a padrão pública guarda o histórico
            print("⚠️  a varredura não reconhece nome de cliente nem outro dado pessoal em texto livre; leia o texto antes "
                  "do --push: a padrão é pública e guarda o histórico (retirar não apaga).")
        if VERBO == "incluir":
            print("CODIGO PROVISÓRIO: %s (pode mudar no envio, se outra sessão incluir uma frente antes)" % FID)
        print("não enviado: a fila nova está pronta sobre a origin/%s (%s)." % (PADRAO, base[:7]))
        fim(0, "para gravar, rode o mesmo comando com --push (a skill sdd-roadmap pede o OK antes).")
    rc, _, err = git("push", "-q", "origin", "%s:refs/heads/%s" % (commit, PADRAO), env=REDE)
    if rc == 0:
        if git("rev-parse", REMOTA)[1].strip() != commit:
            git("update-ref", REMOTA, commit, base)
        if VERBO == "incluir":
            print("CODIGO: %s" % FID)
        print("ENVIADO: %s na origin/%s (%s)" % (commit[:7], PADRAO, MSG))
        if NAO_FAZER and novo != texto:
            print("Fora da fila: você poupou cerca de %s horas." % re.search(r"poupa (\d+) h$", NAO_FAZER).group(1))
        fim(0, "nas outras pastas, git fetch origin para ver a fila nova.")
    print("⚠️  push recusado (tentativa %d de 2): %s" % (tentativa, primeira(err)))
print("🛑 roadmap-gravar: o push foi recusado duas vezes; nada foi enviado.")
fim(20, "rode bash sdd/bin/roadmap.sh estado para ver a fila atual e tente de novo; nunca force o push da fila.")
PY
