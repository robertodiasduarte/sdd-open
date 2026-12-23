#!/usr/bin/env bash
# custo-feature.sh — quanto uma feature custou, por fase: tokens, custo pago, custo nominal e tempo ativo das
# sessões do agente, mais o custo da revisão adversarial e as voltas do Verify Gate. Doc: docs/adversarial-review.md
# (seção custo-feature). Desenho: DESIGN_F23_ECONOMIA_MENSURAVEL (Decisions 1 a 9).
#
# Por que existe: sem o custo de cada fase registrado, nenhuma economia do processo se demonstra. O script lê as
# marcas de fase (marca-fase.sh) e as voltas do gate no trace da feature, os registros locais de cada agente pelos
# leitores sdd/bin/adapters/sessao-*.py (que devolvem só números) e os META.txt da revisão, e CONTA. Nunca chama
# modelo, nunca usa rede, nunca copia texto das sessões.
#
# USO-INICIO
#   custo-feature.sh <FEATURE> [--raiz <pasta>] [--saida <arquivo>|-] [--precos <pasta>] [--reviews <pasta>]
#                    [--ledgers <pasta>] [--registry <registry.tsv>] [--dir-sessoes <agente>=<pasta> ...]
#       grava <raiz>/sdd/reports/CUSTO_<FEATURE>.md (--saida - só imprime) com uma linha por fase, `sem fase`
#       (o que caiu entre a 1ª e a última marca fora de qualquer par início/fim), `revisão` e o total
#       F41: logo abaixo de cada fase, de `sem fase` e de `revisão`, uma sub-linha `↳ modelo <agente> · <modelo>` por
#       modelo (fora do total) e, quando as parcelas escritas não somam o valor escrito da linha, `↳ arredondamento`
#       com a diferença; as linhas `Modelos sem preço: …` e, com fase marcada sem nenhuma mensagem de sessão,
#       `⚠️ Sessão fora da pasta: …`. A frente se conduz numa sessão aberta na pasta dela: é ali que os leitores procuram.
#       --dir-sessoes <agente>=<pasta>: o leitor sdd/bin/adapters/sessao-<agente>.py lê <pasta> (o --dir dele; no
#       Claude Code, ~/.claude/projects/<pasta da sessão convertida>) em vez da pasta padrão; repetível, um por agente.
#       Tudo o que essa pasta tiver dentro das janelas das fases conta: nunca se atribui sessão pelo horário fora dela.
#       F41 s3: --regenerar (exige --dir-sessoes e o CUSTO_<FEATURE>.md existente; recusa --saida) refaz um relatório
#       antigo lendo só os agentes apontados: com marca, por fase; sem marca, uma linha `sem divisão por fase` com a
#       pasta inteira; sem META, a `revisão` (e, sem volta no trace, as voltas do gate) vêm do relatório anterior;
#       nenhuma mensagem lida ⇒ 2 e o relatório anterior fica byte a byte.
#   custo-feature.sh --frente <ID> [--ficha <arquivo>] [--raiz <pasta>] [--saida <arquivo>|-]
#       F41: soma os sdd/reports/CUSTO_<FEATURE>.md das features da frente (a linha features: da fila, lida pelo
#       roadmap.sh estado --json) em <raiz>/sdd/reports/CUSTO_FRENTE_<ID>.md: uma linha por feature, uma por modelo e
#       o total; feature sem relatório é n/d, relatório anterior à F41 entra em `sem modelo`.
#       F41 s3: a seção ## Por fase (fase com o modelo dentro; fases + `arredondamento` = **total**).
#       --ficha: troca, na seção ## Diagnóstico desse arquivo (uma cópia da ficha da frente), a linha
#       `- Custo da frente …` (sempre uma só); a sdd-release grava a cópia com roadmap-gravar.sh ficha.
#       0 MEDIDO · 2 SEM DADOS (nenhuma feature da frente com relatório) · 64 uso (ID, fila, frente fora da fila,
#       ficha sem ## Diagnóstico)
#   custo-feature.sh --quadro <CUSTO_FRENTE_<ID>.md>
#       F41 s3: imprime o objeto `custo` do quadro em JSON (uma linha); fora do molde ⇒ 2 sem imprimir nada
#   custo-feature.sh --linha-de-base <mapa.tsv> [--saida <arquivo>|-] [--precos <pasta>] [--reviews <pasta>]
#                    [--registry <registry.tsv>]
#       mapa: 3 colunas separadas por TAB — feature · raiz (pasta das sessões daquela frente) · ledger (ou -);
#       imprime uma linha por feature: sessões (nominal, a sessão inteira, sem fase), revisão (nominal, ou n/d sem
#       META), rodadas de revisão e achados com dano (do ledger)
#   custo-feature.sh --execucao <pasta> [--precos <pasta>] [--registry <registry.tsv>]
#       o custo de UMA execução que rodou com <pasta> como pasta de trabalho (a cópia de um caso do papel-serie.sh):
#       todas as sessões dessa pasta, sem marca; imprime chave=valor (entrada, saida, cache_lido, cache_criado,
#       nominal exato ou n/d, modelos, leitores) — 0 MEDIDO · 2 SEM DADOS (nenhuma mensagem lida)
#   Marcas de papel (F23B2): `marca-fase.sh inicio|fim papel-<nome> <FEATURE>` em volta do despacho de um papel em
#       contexto fresco; cada papel sai numa sub-linha `↳ papel <nome> · <modelos>` logo abaixo das fases, com o que
#       caiu na janela dele. A sub-linha NÃO entra no total: o que ela mostra já está na fase em que o papel rodou.
#       --raiz: padrão a raiz do repositório git (fora dele, a pasta atual)
#       --precos: pasta com precos.tsv e precos-cache.tsv; padrão a pasta do registry (a do projeto, senão a do pacote)
#                 e, por cima, par agente · modelo por par, <raiz>/sdd/precos/ (os preços do projeto, fora do pacote)
#       --reviews: padrão review.output_dir do sdd/config.yaml (sdd/reports/reviews) · --ledgers: padrão sdd/reviews
#       pago    = custo de agente ou engine pay-per-token (assinatura conta 0; cobrança desconhecida, n/d)
#       nominal = tokens × tarifa (entrada e saída da precos.tsv; cache lido e criado da precos-cache.tsv), mais o
#                 custo dos META.txt da revisão; somas exatas (decimal), arredondadas só na hora de imprimir
#       n/d     = sem registro ou sem preço: nunca conta como zero; o total vira `US$ x + n/d`
#       0 MEDIDO · 2 SEM DADOS (nenhuma marca, sessão nem revisão da feature) · 64 uso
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
  echo "🛑 custo-feature: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: PAROU\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

SDD_CUSTO_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_CUSTO_BASH="${BASH:-bash}"   # LM-029: o roadmap.sh roda com o mesmo bash, nunca o do WSL
export SDD_CUSTO_BIN SDD_CUSTO_BASH

exec python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # LM-015: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import json, os, re, subprocess, sys
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation

BIN = os.environ["SDD_CUSTO_BIN"]
PACOTE_REVIEW = os.path.normpath(os.path.join(BIN, "..", "review"))
# \Z, não $: o $ do Python aceita uma quebra de linha no fim (R2 da rodada 4)
FEATURE_RE = re.compile(r"^[A-Za-z0-9_.-]{1,80}\Z")
NOME_FILA_RE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_./-]*\Z")   # o NOME do roadmap.sh: o que a fila aceita
MODELO_RE = re.compile(r"^[A-Za-z0-9._:/@-]{1,80}\Z")
PASTA_RE = re.compile(r"^EXTERNAL_REVIEW_\d{8}-\d{6}(?:-\d+)?\Z")
PASTA_NO_TEXTO = re.compile(r"EXTERNAL_REVIEW_\d{8}-\d{6}(?:-\d+)?")
CUSTO_RE = re.compile(r"^(≈)?\s*US\$\s*([0-9]{1,12}(?:[.,][0-9]{1,12})?)(\s*\+\s*\$\?)?$")
RODADA_RE = re.compile(r"^rodada=(\d+[a-z]?)\Z")
SEM_ACHADOS_RE = re.compile(r"^\s*sem achados:\s*rodada=(\d+[a-z]?|D\d+)\s+(EXTERNAL_REVIEW_\S+)\s*$")
# F23B3: a revisão do DESIGN (rodada=D<n>) e a rodada sem resultado entram no CUSTO da revisão, nunca nas
# "Rodadas de revisão" (comparáveis com a linha de base, que só tem rodadas do código)
RODADA_DESIGN_RE = re.compile(r"^rodada=D\d+\Z")
SEM_RESULTADO_RE = re.compile(r"^\s*sem resultado:\s*rodada=(?:\d+[a-z]?|D\d+)\s+(EXTERNAL_REVIEW_\d{8}-\d{6}(?:-\d+)?)\s*(?:—|–|-{1,2})")
PAPEIS = ("reviewer", "revisor2", "auditor", "desempate")
TOKENS = ("entrada", "saida", "cache_lido", "cache_criado")
# F41: o molde exato das células que este script escreve (o --frente só aceita isto: S17 e LM-062)
DINHEIRO_RE = re.compile(r"^(-)?(≈)?(<)?(\d{1,12}(?:\.\d{1,12})?)( \+ n/d)?\Z")
AGENTE_RE = re.compile(r"^[a-z][a-z0-9_-]{0,39}\Z")
SUB_MODELO_RE = re.compile(r"^↳ modelo ([a-z][a-z0-9_-]{0,39}) · ([A-Za-z0-9._:/@-]{1,80}|\?)\Z")
TOKEN_RE = re.compile(r"^\d{1,15}\Z")
FRENTE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,39}\Z")
MILHAO = Decimal(1000000)
# F41 s4: nomes de fase que são linhas do próprio relatório (`total` no leitor, `arredondamento` no ## Por fase da
# frente); o marca-fase.sh os recusa com a mesma lista, e uma marca ou linha de fase com eles nunca entra como fase
FASES_RESERVADAS = ("total", "arredondamento")
DEPOIS_DO_TOTAL = object()   # o estado do ler_fases() depois do **total**: nenhum nome de fase é igual a ele


def para(motivo):
    print("🛑 custo-feature: " + motivo, file=sys.stderr)
    print("RESULTADO: PAROU\n→ rode `custo-feature.sh --help` para ver o uso.", file=sys.stderr)
    sys.exit(64)


def ler(p):
    try:
        with open(p, encoding="utf-8") as h:
            return h.read()
    except (OSError, UnicodeDecodeError):
        return None


def raiz_git():
    try:
        r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else os.getcwd()
    except OSError:
        return os.getcwd()


def slot_review(raiz, chave):
    """Valor de review.<chave> no sdd/config.yaml da raiz, ou '' (a mesma leitura do eval-revisores.sh)."""
    valor, no_bloco = "", False
    for ln in (ler(os.path.join(raiz, "sdd/config.yaml")) or "").splitlines():
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        if re.match(r"^\S", ln):
            no_bloco = ln.split("#", 1)[0].strip() == "review:"
            continue
        m = re.match(r"^\s+" + re.escape(chave) + r"\s*:\s*(.*?)\s*$", ln)
        if no_bloco and m:
            valor = m.group(1).split(" #", 1)[0].strip().strip('"').strip("'")
    return valor


def instante(t):
    if not isinstance(t, str) or not t:
        return None
    try:
        d = datetime.fromisoformat(t[:-1] + "+00:00" if t.endswith("Z") else t)
    except ValueError:
        return None
    return (d if d.tzinfo else d.replace(tzinfo=timezone.utc)).astimezone(timezone.utc)


def decimal(txt):
    try:
        v = Decimal(txt.strip().replace(",", "."))
    except (InvalidOperation, AttributeError):
        return None
    return v if v.is_finite() and v >= 0 else None


def tsv(caminho, colunas):
    for ln in (ler(caminho) or "").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        c = ln.split("\t")
        if len(c) == colunas:
            yield [x.strip() for x in c]


# ── argumentos ──────────────────────────────────────────────────────────────────────────────────────
args = sys.argv[1:]
op = {"--raiz": None, "--saida": None, "--precos": None, "--reviews": None, "--ledgers": None, "--registry": None,
      "--linha-de-base": None, "--execucao": None, "--frente": None, "--ficha": None, "--quadro": None}
feature = None
REGENERAR = False   # F41 s3: refazer um CUSTO_<F>.md antigo com a pasta das sessões da frente (Decision 1)
DIRS_SESSOES = {}   # F41: agente → pasta das sessões apontada à mão (--dir-sessoes)
dir_sessoes_brutos = []
i = 0
while i < len(args):
    a = args[i]
    if a == "--regenerar":
        REGENERAR = True
        i += 1
        continue
    if a == "--dir-sessoes":
        if i + 1 >= len(args) or args[i + 1] == "":
            para("--dir-sessoes pede um valor: <agente>=<pasta>")
        dir_sessoes_brutos.append(args[i + 1])
        i += 2
        continue
    if a in op:
        if i + 1 >= len(args) or args[i + 1] == "" or (args[i + 1].startswith("--") and args[i + 1] != "-"):
            para("%s pede um valor" % a)
        op[a] = args[i + 1]
        i += 2
        continue
    if a.startswith("-"):
        para("opção desconhecida: " + a)
    if feature is not None:
        para("argumento a mais: " + a)
    feature = a
    i += 1
if op["--ficha"] is not None and op["--frente"] is None:
    para("--ficha só vale com --frente <ID>")
if dir_sessoes_brutos and (op["--frente"] is not None or op["--execucao"] is not None
                           or op["--linha-de-base"] is not None):
    para("--dir-sessoes vale só no modo feature (custo-feature.sh <FEATURE> --dir-sessoes <agente>=<pasta>)")
if op["--quadro"] is not None:
    if feature is not None or REGENERAR or dir_sessoes_brutos or any(
            op[k] is not None for k in op if k not in ("--quadro", "--raiz")):
        para("--quadro <arquivo> roda sozinho: lê um CUSTO_FRENTE_<ID>.md e imprime o custo em JSON")
elif REGENERAR and (op["--frente"] is not None or op["--execucao"] is not None or op["--linha-de-base"] is not None):
    para("--regenerar vale só no modo feature (custo-feature.sh <FEATURE> --regenerar --dir-sessoes <agente>=<pasta>)")
elif REGENERAR and not dir_sessoes_brutos:
    para("--regenerar pede --dir-sessoes <agente>=<pasta>: a pasta das sessões da frente (a padrão é a desta sessão, "
         "que nunca é a de uma frente antiga)")
elif REGENERAR and op["--saida"] is not None:
    para("--regenerar grava sempre sdd/reports/CUSTO_<FEATURE>.md (o relatório que ele refaz); tire o --saida")
if op["--quadro"] is not None:
    pass
elif op["--frente"] is not None:
    if feature is not None or op["--execucao"] is not None or op["--linha-de-base"] is not None:
        para("--frente não leva FEATURE, --execucao nem --linha-de-base")
    if not FRENTE_RE.match(op["--frente"]):
        para("ID de frente inválido: só A-Z, a-z, 0-9, _, . e -, até 40 caracteres")
elif op["--execucao"] is not None:
    if feature is not None or op["--linha-de-base"] is not None:
        para("--execucao não leva FEATURE nem --linha-de-base")
elif op["--linha-de-base"] is None:
    if feature is None:
        para("falta a FEATURE (ou --linha-de-base <mapa.tsv>, ou --execucao <pasta>)")
    if not FEATURE_RE.match(feature):
        para("FEATURE inválida: só A-Z, a-z, 0-9, _, . e -, até 80 caracteres")
elif feature is not None:
    para("--linha-de-base não leva FEATURE")

raiz = os.path.abspath(op["--raiz"]) if op["--raiz"] else raiz_git()
if not os.path.isdir(raiz):
    para("a pasta de --raiz não existe: %s" % raiz)


def caminho(valor, padrao, base):
    v = valor or padrao
    return v if os.path.isabs(v) else os.path.join(base, v)


registry = caminho(op["--registry"], slot_review(raiz, "registry") or "sdd/review/registry.tsv", raiz)
if op["--registry"] and not os.path.isfile(registry):
    para("o arquivo de --registry não existe: %s" % registry)
if not os.path.isfile(registry):
    registry = os.path.join(PACOTE_REVIEW, "registry.tsv")
dir_precos = os.path.abspath(op["--precos"]) if op["--precos"] else os.path.dirname(registry)
if op["--precos"] and not os.path.isdir(dir_precos):
    para("a pasta de --precos não existe: %s" % dir_precos)
reviews = caminho(op["--reviews"], slot_review(raiz, "output_dir") or "sdd/reports/reviews", raiz)
if op["--reviews"] and not os.path.isdir(reviews):
    para("a pasta de --reviews não existe: %s" % reviews)
ledgers = caminho(op["--ledgers"], "sdd/reviews", raiz)
if op["--ledgers"] and not os.path.isdir(ledgers):
    para("a pasta de --ledgers não existe: %s" % ledgers)

COBRANCA = {c[0]: c[3] for c in tsv(registry, 9)}


def ler_tabela(arq):
    t = {}
    for c in tsv(arq, 6):   # arquivo ausente ou ilegível = tabela vazia (ler devolve None)
        a, b = decimal(c[2]), decimal(c[3])
        if a is not None and b is not None:
            t[(c[0], c[1])] = (a, b)
    return t


def tabela_precos(nome):
    arq = os.path.join(dir_precos, nome)
    if not os.path.isfile(arq) and not op["--precos"]:
        arq = os.path.join(PACOTE_REVIEW, nome)
    t = ler_tabela(arq)
    if not op["--precos"]:
        # F41 (Decision 4): os preços do projeto, fora do pacote, vencem par agente · modelo por par
        t.update(ler_tabela(os.path.join(raiz, "sdd", "precos", nome)))
    return t


PRECOS = tabela_precos("precos.tsv")
PRECOS_CACHE = tabela_precos("precos-cache.tsv")
FORA = []


# >>> nominal-estimado (a MESMA função está no eval-revisores.sh e no custo-feature.sh; um teste compara)
def nominal_estimado(meta, papel, precos, cache):
    """Decimal ou None: entrada×p_entrada + lido×p_lido + criado×p_criado + saída×p_saída, por milhão de tokens.

    Para papel cobrado por assinatura, que não informa custo (F23B3). O adaptador grava a entrada já sem o cache
    (significado da B1); campo `-` (inclusive o cache criado que ninguém mediu), modelo `-` ou preço ausente = None,
    que nunca vira zero. precos: (engine, modelo) → (entrada, saída); cache: (engine, modelo) → (lido, criado)."""
    eng = (meta.get(papel + "_engine_efetivo") or meta.get(papel + "_engine") or "").split(":", 1)[0]
    modelo = meta.get(papel + "_modelo", "-")
    num = [meta.get(papel + k, "-") for k in ("_tokens_entrada", "_tokens_cache_lido", "_tokens_cache_criado",
                                              "_tokens_saida")]
    if modelo in ("", "-", "n/d") or not all(re.match(r"^\d{1,12}\Z", x) for x in num):
        return None
    p, c = precos.get((eng, modelo)), cache.get((eng, modelo))
    ent, lido, criado, sai = (Decimal(x) for x in num)
    if p is None or ((lido or criado) and c is None):
        return None
    return (ent * p[0] + sai * p[1] + (lido * c[0] + criado * c[1] if c else 0)) / Decimal(1000000)
# <<< nominal-estimado


SEM_PRECO = set()
MODELOS_SEM_PRECO = set()   # F41: (agente, modelo) usado e sem preço, nas sessões e nos papéis por assinatura
ILEGIVEIS = [0]   # registros ilegíveis da última leitura de sessões


def marca_nd(conta):
    """Uma parte do custo desta linha não pôde ser lida: n/d nos dois custos, nunca zero (AT-004)."""
    conta["itens"] += 1
    conta["nominal_nd"] += 1
    conta["pago_nd"] += 1


# ── somador ─────────────────────────────────────────────────────────────────────────────────────────
def conta_nova():
    return {"execucoes": 0, "tokens": dict.fromkeys(TOKENS, 0), "nominal": Decimal(0), "pago": Decimal(0),
            "nominal_nd": 0, "pago_nd": 0, "itens": 0, "segundos": Decimal(0), "estimado": False}


def custo_msg(engine, m):
    """(nominal ou None, pago ou None) de uma mensagem da sessão: tokens × tarifa; parte sem preço = None."""
    nominal = Decimal(0)
    p = PRECOS.get((engine, m["modelo"]))
    if m["entrada"] or m["saida"]:
        if p is None:
            SEM_PRECO.add("%s · %s (entrada e saída, precos.tsv)" % (engine, m["modelo"]))
            MODELOS_SEM_PRECO.add((engine, m["modelo"]))
            nominal = None
        else:
            nominal += (Decimal(m["entrada"]) * p[0] + Decimal(m["saida"]) * p[1]) / MILHAO
    if m["cache_lido"] or m["cache_criado"]:
        c = PRECOS_CACHE.get((engine, m["modelo"]))
        if c is None:
            SEM_PRECO.add("%s · %s (cache, precos-cache.tsv)" % (engine, m["modelo"]))
            MODELOS_SEM_PRECO.add((engine, m["modelo"]))
            nominal = None
        elif nominal is not None:
            nominal += (Decimal(m["cache_lido"]) * c[0] + Decimal(m["cache_criado"]) * c[1]) / MILHAO
    cob = COBRANCA.get(engine, "desconhecida")
    if cob == "assinatura":
        pago = Decimal(0)
    elif cob == "pay-per-token":
        pago = nominal
    else:
        pago = None
    return nominal, pago


def soma(conta, nominal, pago):
    conta["itens"] += 1
    if nominal is None:
        conta["nominal_nd"] += 1
    else:
        conta["nominal"] += nominal
    if pago is None:
        conta["pago_nd"] += 1
    else:
        conta["pago"] += pago


def numero(valor):
    """4 casas; custo menor que 0,0001 sai com 6, para não virar 0.0000 (a regra do eval-revisores.sh)."""
    if Decimal(0) < valor < Decimal("0.000001"):
        return "<0.000001"
    casas = "0.000001" if Decimal(0) < valor < Decimal("0.0001") else "0.0001"
    return str(valor.quantize(Decimal(casas)))


def dinheiro(conta, chave):
    nd = conta[chave + "_nd"]
    if conta["itens"] == 0:
        return "0.0000"
    if nd == conta["itens"]:
        return "n/d"
    txt = ("≈" if conta["estimado"] and chave == "nominal" else "") + numero(conta[chave])
    return txt + (" + n/d" if nd else "")


def duracao(seg):
    s = int(seg)
    return "%dh%02dm%02ds" % (s // 3600, s % 3600 // 60, s % 60)


# ── sessões: os leitores ────────────────────────────────────────────────────────────────────────────
def leitores():
    pasta = os.path.join(BIN, "adapters")
    try:
        nomes = sorted(n for n in os.listdir(pasta) if n.startswith("sessao-") and n.endswith(".py"))
    except OSError:
        nomes = []
    return [(n[len("sessao-"):-len(".py")], os.path.join(pasta, n)) for n in nomes]


def ler_sessoes(raiz_sessoes, dirs=None, so=None):
    """{agente: [registros]}, o estado de cada leitor (LIDO, SEM REGISTRO, FALHOU) e quantos registros ilegíveis
    vieram. Leitor que falha fica None: o custo dele é n/d, nunca zero. dirs: agente → pasta das sessões apontada à
    mão (o --dir do leitor; F41)."""
    dados, estado, ILEGIVEIS[0] = {}, {}, 0
    for agente, prog in leitores():
        if so is not None and agente not in so:   # F41 s3: no --regenerar, só a pasta apontada conta
            continue
        cmd = [sys.executable, "-B", prog, "--raiz", raiz_sessoes]
        if dirs and agente in dirs:
            cmd += ["--dir", DIRS_SESSOES[agente]]
        try:
            r = subprocess.run(cmd, capture_output=True)
        except OSError as e:
            estado[agente] = "FALHOU (%s)" % (e.strerror or "erro")
            FORA.append(("leitor " + agente, "não rodou: o agente fica n/d"))
            dados[agente] = None
            continue
        if r.returncode == 2:
            estado[agente] = "SEM REGISTRO"
            continue
        if r.returncode != 0:
            estado[agente] = "FALHOU (exit %d)" % r.returncode
            FORA.append(("leitor " + agente, "saiu %d: o agente fica n/d" % r.returncode))
            dados[agente] = None
            continue
        regs = []
        for ln in r.stdout.decode("utf-8", "replace").splitlines():
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            if not isinstance(d, dict):
                continue
            if d.get("tipo") == "ilegivel":
                FORA.append(("sessão de " + agente, "%s linha(s) ilegível(is) fora da conta" % d.get("n")))
                ILEGIVEIS[0] += 1
                continue
            t = instante(d.get("t"))
            if t is None or d.get("tipo") not in ("msg", "turno"):
                continue
            if d["tipo"] == "msg":
                m = {k: (d.get(k) if isinstance(d.get(k), int) and d.get(k) >= 0 else 0) for k in TOKENS}
                m["modelo"] = d.get("modelo") if isinstance(d.get("modelo"), str) and MODELO_RE.match(d["modelo"]) else "?"
                m["t"], m["tipo"] = t, "msg"
                regs.append(m)
            else:
                regs.append({"tipo": "turno", "t": t})
        regs.sort(key=lambda x: (x["t"], 0 if x["tipo"] == "turno" else 1))
        estado[agente] = "LIDO"
        dados[agente] = regs
    for agente in (dirs or {}):   # o relatório diz que a pasta foi apontada, nunca o caminho dela
        if agente in estado:
            estado[agente] += " (pasta apontada à mão)"
    return dados, estado


def turnos(regs):
    """Intervalos ativos: do início de cada turno ao último registro do agente antes do próximo turno."""
    spans, inicio, ultimo = [], None, None
    for r in regs:
        if r["tipo"] == "turno":
            if inicio is not None and ultimo is not None and ultimo > inicio:
                spans.append((inicio, ultimo))
            inicio, ultimo = r["t"], None
        elif inicio is not None:
            ultimo = r["t"]
    if inicio is not None and ultimo is not None and ultimo > inicio:
        spans.append((inicio, ultimo))
    return spans


def segundos_em(spans, a, b):
    tot = Decimal(0)
    for x, y in spans:
        ini, fim = max(x, a), min(y, b)
        if fim > ini:
            tot += Decimal(str((fim - ini).total_seconds()))
    return tot


# ── revisão: META.txt ───────────────────────────────────────────────────────────────────────────────
def meta_de(pasta):
    m = {}
    for ln in (ler(os.path.join(pasta, "META.txt")) or "").splitlines():
        if ":" in ln:
            k, v = ln.split(":", 1)
            m[k.strip()] = v.strip()
    return m


def custo_de(valor):
    """(Decimal ou None, estimado?, incerto?) de um campo *_custo, pela regra do eval-revisores.sh: `US$ n + $?` é n mais
    uma parte desconhecida (a engine estourou o tempo), que nunca vira zero (R1 da rodada 2)."""
    mt = CUSTO_RE.match((valor or "").strip())
    if not mt:
        return None, False, False
    return Decimal(mt.group(2).replace(",", ".")), bool(mt.group(1)), bool(mt.group(3))


def ledger_info(arq):
    """(pastas citadas, rodadas distintas, achados com dano, fora) de um LEDGER_REVISAO_*.md; None se ilegível.
    fora: (linha, células) de cada linha de dados da tabela que não tem 7 nem 8 células (F88 s2, G12)."""
    texto = ler(arq)
    if texto is None:
        return None
    pastas, rodadas, dano, fora = set(), set(), 0, []
    for n_ln, ln in enumerate(texto.splitlines(), 1):
        mt = SEM_ACHADOS_RE.match(ln)
        if mt:
            if not mt.group(1).startswith("D"):   # a revisão do DESIGN entra no custo, não nas rodadas
                rodadas.add(mt.group(1))
            pastas.add(mt.group(2))
            continue
        ms = SEM_RESULTADO_RE.match(ln)
        if ms:
            pastas.add(ms.group(1))
            continue
        if not ln.lstrip().startswith("|"):
            continue
        c = [x.strip() for x in re.split(r"(?<!\\)\|", ln)][1:]
        if c and c[-1] == "":
            c = c[:-1]
        if not c or all(re.match(r"^:?-+:?$", x) for x in c) or c[0].strip("*` ").lower() == "achado":
            continue
        if len(c) not in (7, 8):   # F88 s2: 8 = com a classe no fim; outra contagem não some do custo em silêncio
            fora.append((n_ln, len(c)))
            continue
        mr = RODADA_RE.match(c[3])
        if not mr and not RODADA_DESIGN_RE.match(c[3]):
            continue
        if mr:
            rodadas.add(mr.group(1))
        if PASTA_RE.match(c[6]):
            pastas.add(c[6])
        if c[5] == "sim":
            dano += 1
    return pastas, rodadas, dano, fora


def chave_modelo_revisao(engine, meta, papel):
    """(agente, modelo) de um papel da revisão: a engine sem o sufixo e o modelo sem o ` via <provedor>`."""
    ag = engine.split(":", 1)[0]
    mod = meta.get(papel + "_modelo", "").split(" via ", 1)[0].strip()
    return (ag if AGENTE_RE.match(ag) else "?", mod if MODELO_RE.match(mod) and mod not in ("-", "n/d") else "?")


def revisao(feat, ledger_arq, por_modelo=None):
    conta = conta_nova()
    if por_modelo is None:
        por_modelo = {}
    citadas = set()
    if ledger_arq and os.path.isfile(ledger_arq):
        info = ledger_info(ledger_arq)
        if info:
            citadas = info[0]
            for n_ln, n_cel in info[3]:
                FORA.append(("revisão", "%s:%d fora da conta: a linha do ledger tem %d célula(s) (7 ou 8)"
                             % (os.path.basename(ledger_arq), n_ln, n_cel)))
                marca_nd(conta)
        else:   # R3 da rodada 4: ledger que existe e não se lê — as revisões que só ele citava ficam n/d
            FORA.append(("revisão", "ledger ilegível: %s" % os.path.basename(ledger_arq)))
            marca_nd(conta)
    try:
        nomes = sorted(n for n in os.listdir(reviews) if PASTA_RE.match(n))
    except OSError:
        nomes = []
    alvo = "DEFINE_%s.md" % feat
    for n in sorted(citadas - set(nomes)):   # R1 da rodada 3: pasta citada pelo ledger e ausente do disco
        FORA.append(("revisão", "%s citada pelo ledger e ausente de %s" % (n, os.path.basename(reviews))))
        marca_nd(conta)
    for n in nomes:
        meta = meta_de(os.path.join(reviews, n))
        if not meta:   # R1 da rodada 4: META ausente ou ilegível numa pasta citada pelo ledger — n/d, nunca zero
            if n in citadas:
                FORA.append(("revisão", "%s sem META.txt legível" % n))
                conta["execucoes"] += 1
                marca_nd(conta)
            continue
        # R4 da revisão do código: aceita nome solto ou caminho, separado por vírgula, ponto e vírgula ou espaço
        docs = [os.path.basename(x.replace("\\", "/")) for x in re.split(r"[,;\s]+", meta.get("docs_sdd", "")) if x]
        if alvo not in docs and n not in citadas:
            continue
        conta["execucoes"] += 1
        for papel in PAPEIS:
            engine = meta.get(papel + "_engine_efetivo") or meta.get(papel + "_engine") or ""
            bruto = meta.get(papel + "_custo", "")
            if not engine or engine == "-":
                continue
            sub = por_modelo.setdefault(chave_modelo_revisao(engine, meta, papel), conta_nova())
            if bruto in ("", "-"):   # R4 da rodada 3: o papel rodou e o custo não foi gravado — n/d, nunca zero
                marca_nd(conta)
                marca_nd(sub)
                continue
            for k, campo in (("entrada", "_tokens_entrada"), ("saida", "_tokens_saida"),
                             ("cache_lido", "_tokens_cache_lido"), ("cache_criado", "_tokens_cache_criado")):
                v = meta.get(papel + campo, "")
                if v.isdigit():
                    conta["tokens"][k] += int(v)
                    sub["tokens"][k] += int(v)
            seg = decimal(meta.get(papel + "_segundos", ""))
            if seg is not None:
                conta["segundos"] += seg
            nominal, estimado, incerto = custo_de(bruto)
            if nominal is None and bruto == "assinatura":   # F23B3: engine por assinatura sem custo informado
                nominal = nominal_estimado(meta, papel, PRECOS, PRECOS_CACHE)
                estimado = nominal is not None
                if nominal is None:   # F41: o papel usado sem preço sai com nome na linha "Modelos sem preço"
                    MODELOS_SEM_PRECO.add(chave_modelo_revisao(engine, meta, papel))
            conta["estimado"] = conta["estimado"] or estimado
            sub["estimado"] = sub["estimado"] or estimado
            cob = COBRANCA.get(engine.split(":", 1)[0], "desconhecida")
            pago = Decimal(0) if cob == "assinatura" else (nominal if cob == "pay-per-token" else None)
            soma(conta, nominal, pago)
            soma(sub, nominal, pago)
            if incerto:
                marca_nd(conta)
                marca_nd(sub)
    return conta


# ── trace: marcas e voltas do gate ──────────────────────────────────────────────────────────────────
def ler_trace(feat):
    d = os.environ.get("SDD_TRACE_DIR") or "sdd/traces"
    arq = os.path.join(d if os.path.isabs(d) else os.path.join(raiz, d), feat + ".jsonl")
    marcas, gate = [], []
    for n, ln in enumerate((ler(arq) or "").splitlines(), 1):
        try:
            x = json.loads(ln)
        except ValueError:
            FORA.append(("trace:%d" % n, "linha ilegível"))
            continue
        if not isinstance(x, dict) or x.get("feature") != feat:
            continue
        t = instante(x.get("ts"))
        if t is None:
            continue
        if x.get("src") == "fase" and x.get("evento") in ("inicio", "fim") and isinstance(x.get("fase"), str) \
                and re.match(r"^[a-z][a-z0-9-]{0,39}\Z", x["fase"]):
            if x["fase"] in FASES_RESERVADAS:   # F41 s4: escrita sem o marca-fase.sh; conta onde contaria sem ela
                FORA.append(("trace:%d" % n, "marca de fase com nome reservado: %s (ignorada)" % x["fase"]))
                continue
            marcas.append((t, n, x["evento"], x["fase"]))
        elif x.get("src") in ("verify-gate", "release") and isinstance(x.get("exit"), int):
            gate.append((t, n, x["exit"]))
    marcas.sort()
    gate.sort()
    return marcas, gate


def intervalos(marcas, fim_sessoes):
    """[(fase, ini, fim)] sem sobreposição, e a janela (1ª marca, última marca ou fecho)."""
    ivs, aberta = [], None
    for t, _, evento, fase in marcas:
        if evento == "inicio":
            if aberta is not None:
                FORA.append(("marca", "fase sem fim: %s (fechada no início de %s)" % (aberta[0], fase)))
                ivs.append((aberta[0], aberta[1], t))
            aberta = (fase, t)
        else:
            if aberta is not None and aberta[0] == fase:
                ivs.append((fase, aberta[1], t))
                aberta = None
            else:
                FORA.append(("marca", "fim sem início: %s" % fase))
    fim_janela = marcas[-1][0] if marcas else None
    if aberta is not None:
        fecho = max(fim_sessoes, aberta[1]) if fim_sessoes else aberta[1]
        FORA.append(("marca", "fase sem fim: %s (fechada no fim da última sessão)" % aberta[0]))
        ivs.append((aberta[0], aberta[1], fecho))
        fim_janela = max(fim_janela, fecho)
    return ivs, (marcas[0][0], fim_janela) if marcas else None


def acumula(conta, agente, m, por_modelo=None):
    for k in TOKENS:
        conta["tokens"][k] += m[k]
    nominal, pago = custo_msg(agente, m)
    soma(conta, nominal, pago)
    if por_modelo is not None:   # F41: a mesma mensagem na sub-linha do modelo dela
        sub = por_modelo.setdefault((agente, m["modelo"]), conta_nova())
        for k in TOKENS:
            sub["tokens"][k] += m[k]
        soma(sub, nominal, pago)


def escrito(texto):
    """(valor, n/d?, estimado?, tem número?) que uma célula de dinheiro mostra. `n/d` e a parte `+ n/d` não entram no
    valor; `<0.000001` vale o teto 0.000001, nunca zero (Decision 2 do DESIGN_F41). Fora do molde: None."""
    if texto == "n/d":
        return Decimal(0), True, False, False
    m = DINHEIRO_RE.match(texto)
    if not m:
        return None
    v = Decimal(m.group(4))
    return (-v if m.group(1) else v), bool(m.group(5)), bool(m.group(2)), True


def exato(v):
    """Um valor já escrito (soma de células), sem arredondar de novo: pelo menos 4 casas."""
    if v == v.to_integral_value() or -v.as_tuple().exponent < 4:
        v = v.quantize(Decimal("0.0001"))
    return format(v, "f")


def zerada(c):
    """Conta sem token, sem dinheiro e sem n/d: a sub-linha dela não diz nada (F41S2: `claude · ?` de mensagem
    sem uso)."""
    return not any(c["tokens"].values()) and not c["nominal"] and not c["pago"] \
        and not c["nominal_nd"] and not c["pago_nd"]


def residuo(conta, partes):
    """A `↳ arredondamento` quando as parcelas escritas não somam a linha escrita (G09); senão, nada. Linha toda n/d
    não ganha resíduo (revisão D1, N2)."""
    res = {}
    for chave in ("pago", "nominal"):
        linha = escrito(dinheiro(conta, chave))
        if linha is None or not linha[3]:
            res[chave] = Decimal(0)
            continue
        res[chave] = linha[0] - sum((escrito(dinheiro(c, chave))[0] for c in partes), Decimal(0))
    if res["pago"] or res["nominal"]:
        return ["| ↳ arredondamento | — | 0 | 0 | 0 | 0 | %s | %s | — |" % (exato(res["pago"]), exato(res["nominal"]))]
    return []


def linhas_modelo(conta, por_modelo, linha_fn):
    """As sub-linhas `↳ modelo` de uma linha (menos as zeradas) e a `↳ arredondamento` dela."""
    saida = []
    for ag, mod in sorted(por_modelo):
        if not zerada(por_modelo[(ag, mod)]):
            saida.append(linha_fn("↳ modelo %s · %s" % (ag, mod), por_modelo[(ag, mod)], sub=True))
    if not por_modelo:
        return saida
    return saida + residuo(conta, por_modelo.values())


# ── modo feature ────────────────────────────────────────────────────────────────────────────────────
VOLTAS_RE = re.compile(r"^Voltas do Verify Gate: \d{1,6} \((?:verde na \d{1,6}ª|nenhuma verde|nenhuma no trace)\)\.\Z")
TEMPO_RE = re.compile(r"^(\d{1,6})h(\d{2})m(\d{2})s\Z")


def conta_escrita(c):
    """A conta de uma linha já escrita (9 células no molde): dinheiro(conta) devolve as mesmas células (Decision 2
    da s3). None fora do molde."""
    val = celula_ok(c[2:8]) if len(c) == 9 else None
    if val is None:
        return None
    tokens, pago, nominal = val
    conta = conta_nova()
    for k, v in zip(TOKENS, tokens):
        conta["tokens"][k] = v
    mais_nd = (pago[1] and pago[3]) or (nominal[1] and nominal[3])
    conta["itens"] = 2 if mais_nd else 1
    for chave, v in (("pago", pago), ("nominal", nominal)):
        conta[chave] = v[0]
        conta[chave + "_nd"] = 0 if not v[1] else (1 if v[3] else conta["itens"])
    conta["estimado"] = nominal[2]
    if re.match(r"^\d{1,6}\Z", c[1]):
        conta["execucoes"] = int(c[1])
    m = TEMPO_RE.match(c[8])
    if m:
        conta["segundos"] = Decimal(int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)))
    return conta


def anterior(arq):
    """Do CUSTO_<F>.md que o --regenerar refaz: a linha `revisão` com as sub-linhas dela (texto e conta) e a linha
    `Voltas do Verify Gate:`, só no molde exato que este script escreve (S17); o que não casa fica de fora."""
    ant = {"revisao": None, "voltas": None}
    texto = ler(arq) or ""
    ls = texto.splitlines()
    for k, ln in enumerate(ls):
        if VOLTAS_RE.match(ln):
            ant["voltas"] = ln
        c = [x.strip() for x in ln.split("|")][1:-1] if ln.startswith("|") else []
        if not c or c[0] != "revisão":
            continue
        conta = conta_escrita(c)
        if conta is None:
            FORA.append(("relatório anterior", "a linha revisão está fora do molde e não foi mantida"))
            continue
        bloco = [ln]
        for prox in ls[k + 1:]:
            cp = [x.strip() for x in prox.split("|")][1:-1] if prox.startswith("|") else []
            if not cp or not cp[0].startswith("↳ "):
                break
            if not (SUB_MODELO_RE.match(cp[0]) or cp[0] == "↳ arredondamento") or conta_escrita(cp) is None:
                FORA.append(("relatório anterior", "sub-linha da revisão fora do molde e não foi mantida"))
                bloco = None
                break
            bloco.append(prox)
        if bloco:
            ant["revisao"] = (conta, bloco)
    return ant


def modo_feature():
    arq_anterior = os.path.join(raiz, "sdd", "reports", "CUSTO_%s.md" % feature)
    ANT = {"revisao": None, "voltas": None}
    if REGENERAR:
        if not os.path.isfile(arq_anterior):
            para("--regenerar refaz um relatório que existe; não achei sdd/reports/CUSTO_%s.md" % feature)
        ANT = anterior(arq_anterior)
    todas, gate = ler_trace(feature)
    # F23B2 (Decision 3): marca de papel tem janela própria, que pode cair dentro de uma fase; ela não abre nem
    # fecha fase, e o que cai nela continua contando na fase
    marcas = [m for m in todas if not m[3].startswith("papel-")]
    marcas_papel = [m for m in todas if m[3].startswith("papel-")]
    dados, estado = ler_sessoes(raiz, DIRS_SESSOES, set(DIRS_SESSOES) if REGENERAR else None)
    regs_todos = [r for v in dados.values() if v for r in v]
    fim_sessoes = max((r["t"] for r in regs_todos), default=None)
    ivs, janela = intervalos(marcas, fim_sessoes)
    ivs_papel, contas_papel, modelos_papel = {}, {}, {}
    for nome in sorted({m[3] for m in marcas_papel}):
        ivs_papel[nome] = intervalos([m for m in marcas_papel if m[3] == nome], fim_sessoes)[0]
        contas_papel[nome] = conta_nova()
        contas_papel[nome]["execucoes"] = len(ivs_papel[nome])
        modelos_papel[nome] = set()
    ordem, contas, mods = [], {}, {"sem fase": {}, "revisão": {}}
    for fase, _, _ in ivs:
        if fase not in contas:
            ordem.append(fase)
            contas[fase] = conta_nova()
            mods[fase] = {}
        contas[fase]["execucoes"] += 1
    sem_fase = conta_nova()
    pasta_inteira = REGENERAR and not marcas   # Decision 1 da s3: sem marca, a pasta apontada inteira, sem dividir
    rotulo_sem = "sem divisão por fase"
    if pasta_inteira:
        mods[rotulo_sem] = {}
    for agente, regs in dados.items():
        if regs is None:
            continue
        for m in regs:
            if m["tipo"] != "msg":
                continue
            if pasta_inteira:
                acumula(sem_fase, agente, m, mods[rotulo_sem])
                continue
            if janela is not None and janela[0] <= m["t"] <= janela[1]:
                fase = next((f for f, a, b in ivs if a <= m["t"] <= b), None)
                alvo = contas[fase] if fase else sem_fase
                acumula(alvo, agente, m, mods[fase or "sem fase"])
            # raio de impacto da release: o papel também vale fora da janela das fases (o curador do lote roda depois
            # do fim da release); ali a mensagem conta só na sub-linha dele, nunca no total
            for nome, ivp in ivs_papel.items():
                if any(a <= m["t"] <= b for _, a, b in ivp):
                    acumula(contas_papel[nome], agente, m)
                    modelos_papel[nome].add(m["modelo"])
        spans = turnos(regs)
        if pasta_inteira:
            sem_fase["segundos"] += sum((Decimal(str((y - x).total_seconds())) for x, y in spans), Decimal(0))
        elif janela is not None:
            dentro = Decimal(0)
            for f, a, b in ivs:
                s = segundos_em(spans, a, b)
                contas[f]["segundos"] += s
                dentro += s
            sem_fase["segundos"] += segundos_em(spans, janela[0], janela[1]) - dentro
    # AT-004 e R1 a R3 da revisão do código: o que não foi lido vira n/d, nunca zero.
    falhou = any(regs is None for regs in dados.values())
    if janela is not None and (falhou or ILEGIVEIS[0]):
        # leitor que falhou ou registro ilegível: não se sabe a que fase pertencia, então toda linha da janela é parcial
        for c in [contas[f] for f in ordem] + [sem_fase] + list(contas_papel.values()):
            marca_nd(c)
    elif falhou or ILEGIVEIS[0]:
        for c in contas_papel.values():   # papel sem fase em volta: a parte não lida também é n/d
            marca_nd(c)
    for nome, c in contas_papel.items():
        if c["itens"] == 0:   # papel marcado sem nenhuma mensagem lida: n/d, nunca zero
            FORA.append(("papel", "nenhuma mensagem lida em %s" % nome))
            marca_nd(c)
    if janela is not None and not falhou and all(c["itens"] == 0 for c in [contas[f] for f in ordem] + [sem_fase]):
        # R2 da rodada 3: nenhuma mensagem lida na janela inteira (agente sem leitor): o trecho sem fase também não foi medido
        marca_nd(sem_fase)
    for f in ordem:
        if contas[f]["itens"] == 0:   # fase marcada sem nenhuma mensagem lida: agente sem leitor ou sem registro
            FORA.append(("fase", "nenhuma mensagem lida em %s: agente sem leitor ou sem registro" % f))
            marca_nd(contas[f])
    rev = revisao(feature, os.path.join(ledgers, "LEDGER_REVISAO_%s.md" % feature), mods["revisão"])
    tem_sessao = any(r["tipo"] == "msg" for r in regs_todos)
    lidas = [k for k in ordem + ["sem fase", rotulo_sem] if mods.get(k)]   # linhas com alguma mensagem lida
    if REGENERAR and not lidas:   # AT-014: nada medido de novo ⇒ o relatório anterior fica byte a byte
        print("RESULTADO: SEM DADOS")
        print("→ nenhuma mensagem de sessão lida na pasta apontada%s: o relatório anterior foi mantido "
              "(sdd/reports/CUSTO_%s.md, sem mudança)." % ("" if pasta_inteira else " dentro das marcas de fase", feature))
        sys.exit(2)
    mantido = []
    if REGENERAR and rev["execucoes"] == 0 and ANT["revisao"]:   # Decision 2 da s3: sem META, a revisão de antes
        rev = ANT["revisao"][0]
        mantido.append("revisão")
    if REGENERAR and not gate and ANT["voltas"]:
        mantido.append("voltas do Verify Gate")
    if not marcas and not pasta_inteira and (tem_sessao or falhou):   # R6 do DESIGN e R4 da rodada 2: sem marca, zero pareceria economia
        FORA.append(("marca", "nenhuma marca de fase: as sessões não foram atribuídas"))
        marca_nd(sem_fase)
    if not marcas and not rev["execucoes"] and not gate and not tem_sessao:
        print("RESULTADO: SEM DADOS")
        print("→ nenhuma marca de fase, sessão, revisão ou volta do gate de %s: as skills de fase gravam as marcas "
              "com marca-fase.sh." % feature)
        sys.exit(2)
    total = conta_nova()
    for c in [contas[f] for f in ordem] + [sem_fase, rev]:
        for k in TOKENS:
            total["tokens"][k] += c["tokens"][k]
        for k in ("nominal", "pago"):
            total[k] += c[k]
        if c is not rev:   # R5 da rodada 2: a revisão em primeiro plano já está dentro do turno do agente
            total["segundos"] += c["segundos"]
        for k in ("nominal_nd", "pago_nd", "itens", "execucoes"):
            total[k] += c[k]
        total["estimado"] = total["estimado"] or c["estimado"]
    linhas = ["# Custo — %s" % feature, "",
              "> Gerado por `sdd/bin/custo-feature.sh` em %s. Só números: nenhum texto das sessões. Valores em US$; "
              "`n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na "
              "linha dela)." % datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
              "",
              "| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]

    def linha(nome, c, sub=False):
        t = c["tokens"]
        return "| %s | %s | %d | %d | %d | %d | %s | %s | %s |" % (
            nome, "—" if sub else str(c["execucoes"]), t["entrada"], t["saida"], t["cache_lido"], t["cache_criado"],
            dinheiro(c, "pago"), dinheiro(c, "nominal"), "—" if sub else duracao(c["segundos"]))
    for f in ordem:
        linhas.append(linha(f, contas[f]))
        linhas.extend(linhas_modelo(contas[f], mods[f], linha))   # F41: fora do total
    for nome in sorted(contas_papel):   # fora do total (Decision 3 do DESIGN_F23B2)
        rotulo = "↳ papel %s · %s" % (nome[len("papel-"):], ", ".join(sorted(modelos_papel[nome])) or "—")
        linhas.append(linha(rotulo, contas_papel[nome]))
    if pasta_inteira:
        linhas.append(linha(rotulo_sem, sem_fase))
        linhas.extend(linhas_modelo(sem_fase, mods[rotulo_sem], linha))
    else:
        linhas.append(linha("sem fase", sem_fase))
        linhas.extend(linhas_modelo(sem_fase, mods["sem fase"], linha))
    if "revisão" in mantido:   # copiada como texto (Decision 2 da s3); a conta dela já está no total
        linhas.extend(ANT["revisao"][1])
    else:
        linhas.append(linha("revisão", rev))
        linhas.extend(linhas_modelo(rev, mods["revisão"], linha))
    linhas.append(linha("**total**", total))
    # F41S2: o total é arredondado da soma exata; se as linhas escritas não o somam, o resíduo fica aqui (G09)
    linhas.extend(residuo(total, [contas[f] for f in ordem] + [sem_fase, rev]))
    linhas.append("")
    if "voltas do Verify Gate" in mantido:
        linhas.append(ANT["voltas"])
    elif gate:
        verde = next((k for k, g in enumerate(gate, 1) if g[2] == 0), None)
        linhas.append("Voltas do Verify Gate: %d (%s)." % (len(gate), "verde na %dª" % verde if verde else "nenhuma verde"))
    else:
        linhas.append("Voltas do Verify Gate: 0 (nenhuma no trace).")
    linhas.append("Leitores de sessão: " + (" · ".join("%s %s" % (a, estado[a]) for a in sorted(estado)) or "nenhum") + ".")
    fora = FORA + [("sem preço", p) for p in sorted(SEM_PRECO)]
    linhas.append("Fora da conta: %d%s" % (len(fora), (" (" + "; ".join("%s: %s" % x for x in fora) + ")") if fora else "") + ".")
    linhas.append(linha_sem_preco(MODELOS_SEM_PRECO))
    if pasta_inteira:
        linhas.append("Sem marca de fase: a pasta inteira das sessões apontada no --regenerar, sem divisão por fase "
                      "(nunca pelo horário).")
    if mantido:
        linhas.append("Mantido do relatório anterior: %s." % ", ".join(mantido))
    vazias = [f for f in ordem if not mods[f]]
    if vazias:   # F41 (Decision 7): o motivo e o conserto, nunca só "SEM REGISTRO"
        linhas.append("⚠️ Sessão fora da pasta: nenhuma sessão de agente %s tem mensagem em %s. A frente se conduz "
                      "numa sessão aberta na pasta dela, que é onde o custo procura as conversas. Se o trabalho foi "
                      "feito numa sessão aberta em outra pasta, rode de novo apontando a pasta das sessões: "
                      "custo-feature.sh %s --dir-sessoes claude=<pasta> (no Claude Code, ~/.claude/projects/ seguido do "
                      "caminho da pasta da sessão com cada caractere fora de A-Z, a-z e 0-9 trocado por -)."
                      % ("lida na pasta apontada" if DIRS_SESSOES else "aberta nesta pasta", ", ".join(vazias), feature))
    texto = "\n".join(linhas) + "\n"
    publica(texto, arq_anterior)


def linha_sem_preco(pares):
    if not pares:
        return "Modelos sem preço: nenhum."
    return ("Modelos sem preço: %d (%s) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e "
            "a data." % (len(pares), "; ".join("%s · %s" % p for p in sorted(pares))))


def publica(texto, padrao):
    destino = op["--saida"] or padrao
    if destino == "-":
        sys.stdout.write(texto)
    else:
        destino = os.path.abspath(destino)
        try:
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with open(destino, "w", encoding="utf-8", newline="\n") as h:
                h.write(texto)
        except OSError as e:
            para("não consegui gravar %s (%s)" % (destino, e.strerror or "erro"))
        sys.stdout.write(texto)
        print("gravado: %s" % destino)
    print("RESULTADO: MEDIDO")
    print("→ compare o nominal com o das features anteriores (--linha-de-base); n/d é lacuna, nunca economia.")
    sys.exit(0)


# ── modo linha de base ──────────────────────────────────────────────────────────────────────────────
def modo_linha_de_base():
    mapa = op["--linha-de-base"]
    if not os.path.isfile(mapa):
        para("o mapa não existe: %s" % mapa)
    linhas_mapa = list(tsv(mapa, 3))
    if not linhas_mapa:
        para("o mapa não tem nenhuma linha válida (3 colunas separadas por TAB: feature · raiz · ledger)")
    linhas = ["# Linha de base — custo por feature", "",
              "> Gerado por `sdd/bin/custo-feature.sh --linha-de-base`. Sessões: o registro inteiro da pasta, sem "
              "divisão por fase. Revisão: META.txt achados (n/d sem eles). `n/d` nunca é zero.", "",
              "| Feature | Sessões nominal US$ | Revisão nominal US$ | Rodadas de revisão | Achados com dano |",
              "|---|---:|---:|---:|---:|"]
    for feat, raiz_f, ledger in linhas_mapa:
        if not FEATURE_RE.match(feat):
            FORA.append(("mapa", "feature inválida: %s" % feat[:40]))
            continue
        dados, _ = ler_sessoes(raiz_f)
        sess = conta_nova()
        if ILEGIVEIS[0]:
            marca_nd(sess)
        for agente, regs in dados.items():
            if regs is None:
                marca_nd(sess)
                continue
            for m in regs:
                if m["tipo"] == "msg":
                    acumula(sess, agente, m)
        sessoes = dinheiro(sess, "nominal") if sess["itens"] else "n/d"
        led = None if ledger in ("", "-") else ledger
        rev = revisao(feat, led)
        revis = dinheiro(rev, "nominal") if rev["execucoes"] else "n/d"
        info = ledger_info(led) if led else None
        if led and info is None:
            FORA.append((feat, "ledger ilegível ou ausente: %s" % os.path.basename(led)))
        rodadas = str(len(info[1])) if info else "—"
        dano = str(info[2]) if info else "—"
        linhas.append("| %s | %s | %s | %s | %s |" % (feat, sessoes, revis, rodadas, dano))
    fora = FORA + [("sem preço", p) for p in sorted(SEM_PRECO)]
    linhas += ["", "Fora da conta: %d%s" % (len(fora), (" (" + "; ".join("%s: %s" % x for x in fora) + ")") if fora else "") + "."]
    publica("\n".join(linhas) + "\n", "-")


# ── modo execução (F23B2: o custo de uma execução do papel-serie.sh) ────────────────────────────────
def modo_execucao():
    pasta = op["--execucao"]
    dados, estado = ler_sessoes(pasta)
    c, modelos = conta_nova(), set()
    if ILEGIVEIS[0]:
        marca_nd(c)
    for agente, regs in dados.items():
        if regs is None:
            marca_nd(c)
            continue
        for m in regs:
            if m["tipo"] == "msg":
                acumula(c, agente, m)
                modelos.add(m["modelo"])
    for k in TOKENS:
        print("%s=%d" % (k, c["tokens"][k]))
    # exato (sem arredondar): o papel-serie.sh soma estes valores para conferir o teto; parcial = n/d inteiro
    print("nominal=%s" % ("n/d" if c["nominal_nd"] or not c["itens"] else str(c["nominal"])))
    print("modelos=%s" % ",".join(sorted(modelos)))
    print("leitores=%s" % " · ".join("%s %s" % (a, estado[a]) for a in sorted(estado)))
    if not c["itens"]:
        print("RESULTADO: SEM DADOS")
        print("→ nenhuma sessão de agente com esta pasta de trabalho: o custo da execução é n/d, nunca zero.")
        sys.exit(2)
    print("RESULTADO: MEDIDO")
    print("→ some o nominal ao acumulado da série; n/d para a série no próximo teto.")
    sys.exit(0)


# ── modo frente (F41: o custo de uma frente, somado dos relatórios gravados) ────────────────────────
FICHA_LINHA = "- Custo da frente"


def celula_ok(c):
    """As 6 células de número de uma linha de tabela (4 tokens, pago, nominal) no molde exato, ou None."""
    if not all(TOKEN_RE.match(x) for x in c[0:4]):
        return None
    pago, nominal = escrito(c[4]), escrito(c[5])
    if pago is None or nominal is None:
        return None
    return [int(x) for x in c[0:4]], pago, nominal


def acc_novo():
    return {"tokens": [0, 0, 0, 0], "pago": [Decimal(0), False, False, False],
            "nominal": [Decimal(0), False, False, False]}


def acc_soma(acc, tokens, pago, nominal, sinal=1):
    for k in range(4):
        acc["tokens"][k] += sinal * tokens[k]
    for chave, v in (("pago", pago), ("nominal", nominal)):
        a = acc[chave]
        a[0] += sinal * v[0]
        a[1], a[2], a[3] = a[1] or v[1], a[2] or v[2], a[3] or v[3]


def acc_dinheiro(a):
    if not a[3]:
        return "n/d" if a[1] else "0.0000"
    return ("≈" if a[2] else "") + exato(a[0]) + (" + n/d" if a[1] else "")


BRUTO_TOTAL = {}   # arquivo → (pago, nominal) como o relatório escreveu: a tabela por feature os copia


def ler_relatorio(feat, arq):
    """(total, [(chave do modelo, tokens, pago, nominal)], modelos sem preço) de um CUSTO_<FEATURE>.md; total None se
    a linha **total** não se lê. Só linhas no molde exato que este script escreve (S17); o resto vai para FORA."""
    texto = ler(arq)
    if texto is None:
        FORA.append((os.path.basename(arq), "ilegível"))
        return None, [], set()
    total, partes, sem_preco = None, [], set()
    for ln in texto.splitlines():
        msp = re.match(r"^Modelos sem preço: \d{1,4} \((.*?)\) — ", ln)
        if msp:
            for item in msp.group(1).split("; "):
                ag_mod = item.split(" · ", 1)
                if len(ag_mod) == 2 and AGENTE_RE.match(ag_mod[0]) and (MODELO_RE.match(ag_mod[1]) or ag_mod[1] == "?"):
                    sem_preco.add((ag_mod[0], ag_mod[1]))
            continue
        if not ln.startswith("|"):
            continue
        c = [x.strip() for x in ln.split("|")][1:-1]
        rot = c[0] if c else ""
        nosso = rot == "**total**" or rot.startswith("↳ modelo") or rot == "↳ arredondamento"
        if not nosso:
            continue
        sm = SUB_MODELO_RE.match(rot)
        val = celula_ok(c[2:8]) if len(c) == 9 else None
        if val is None or (rot.startswith("↳ modelo") and not sm):
            FORA.append((os.path.basename(arq), "linha fora do molde ignorada"))
            continue
        if rot == "**total**":
            total, BRUTO_TOTAL[arq] = val, (c[6], c[7])
        elif sm:
            partes.append(((sm.group(1), sm.group(2)), ) + val)
        else:
            partes.append((("—", "arredondamento"), ) + val)
    if total is None:
        FORA.append((os.path.basename(arq), "sem a linha **total** no molde: a feature fica n/d"))
    return total, partes, sem_preco


FASE_RE = re.compile(r"^[a-z][a-z0-9-]{0,39}\Z")   # o padrão do marca-fase.sh
FASES_ESPECIAIS = ("sem fase", "sem divisão por fase", "revisão")
ORDEM_FASES = ("define", "design", "build", "release")


def chave_fase(nome):
    """A ordem do ## Por fase (Decision 4 da s3)."""
    if nome in ORDEM_FASES:
        return (0, ORDEM_FASES.index(nome), nome)
    if nome in FASES_ESPECIAIS:
        return (2, FASES_ESPECIAIS.index(nome), nome)
    if nome == "fora das fases":
        return (3, 0, nome)
    if nome == "arredondamento":
        return (4, 0, nome)
    return (1, 0, nome)


def ler_fases(arq):
    """As linhas de topo de um CUSTO_<FEATURE>.md, cada uma com as sub-linhas `↳ modelo`/`↳ arredondamento` dela, e
    a `↳ arredondamento` do total. None se alguma linha de custo está fora do molde, inclusive uma fase de nome
    reservado (a feature vai inteira para `fora das fases`). `↳ papel` fica fora, como fica do total."""
    fases, atual, resid_total = [], None, []
    for ln in (ler(arq) or "").splitlines():
        if not ln.startswith("|"):
            continue
        c = [x.strip() for x in ln.split("|")][1:-1]
        if len(c) != 9 or c[0] in ("Fase", "") or c[0].startswith("---"):
            continue
        rot = c[0]
        if rot.startswith("↳ papel "):
            continue
        val = celula_ok(c[2:8])
        if val is None:
            return None
        if rot == "**total**":
            atual = DEPOIS_DO_TOTAL
            continue
        if rot.startswith("↳ "):
            sm = SUB_MODELO_RE.match(rot)
            if sm:
                chave = (sm.group(1), sm.group(2))
            elif rot == "↳ arredondamento":
                chave = ("—", "arredondamento")
            else:
                return None
            if atual is DEPOIS_DO_TOTAL:
                resid_total.append(val)
            elif atual is None:
                return None
            else:
                fases[-1][2].append((chave, val))
            continue
        # F41 s4: linha de fase com nome reservado ⇒ fora do molde (a feature inteira vai para `fora das fases`)
        if not (FASE_RE.match(rot) or rot in FASES_ESPECIAIS) or rot in FASES_RESERVADAS or atual is DEPOIS_DO_TOTAL:
            return None
        fases.append((rot, val, []))
        atual = rot
    return fases, resid_total


def acc_menos(a, b):
    """a − b (valores e tokens), para o que as partes não explicam."""
    r = acc_novo()
    acc_soma(r, *a)
    acc_soma(r, *b, sinal=-1)
    return r


def acc_val(acc):
    return (acc["tokens"], tuple(acc["pago"]), tuple(acc["nominal"]))


def tem_algo(acc):
    return any(acc["tokens"]) or acc["pago"][0] or acc["nominal"][0]


def por_fase(feats_lidos):
    """{fase: (acc, {chave: acc})} somado entre as features (Decision 4 da s3, G09): cada fase fecha com as sub-linhas
    dela; o que as fases de uma feature não somam até o total dela vai para `arredondamento`."""
    soma_f = {}

    def em(nome):
        return soma_f.setdefault(nome, (acc_novo(), {}))
    for feat, arq, tot in feats_lidos:
        lido = ler_fases(arq)
        if lido is None:
            FORA.append(("CUSTO_%s.md" % feat, "linha fora do molde: a feature entra em fora das fases"))
            acc, subs = em("fora das fases")
            acc_soma(acc, *tot)
            acc_soma(subs.setdefault(("—", "sem modelo"), acc_novo()), *tot)
            continue
        fases, resid_total = lido
        soma_topo = acc_novo()
        for nome, val, subs_l in fases:
            acc, subs = em(nome)
            acc_soma(acc, *val)
            acc_soma(soma_topo, *val)
            soma_subs = acc_novo()
            for chave, v in subs_l:
                acc_soma(subs.setdefault(chave, acc_novo()), *v)
                acc_soma(soma_subs, *v)
            resto = acc_menos(val, acc_val(soma_subs))
            # o que as sub-linhas não explicam (relatório anterior à F41): sem modelo, com o n/d da linha
            nd_sem = {k: val[i][1] and not any(v[i][1] for _, v in subs_l) for k, i in (("pago", 1), ("nominal", 2))}
            if tem_algo(resto) or nd_sem["pago"] or nd_sem["nominal"]:
                alvo = subs.setdefault(("—", "sem modelo"), acc_novo())
                for k in range(4):
                    alvo["tokens"][k] += resto["tokens"][k]
                for chave, i in (("pago", 1), ("nominal", 2)):
                    a = alvo[chave]
                    a[0] += resto[chave][0]
                    a[1] = a[1] or nd_sem[chave]
                    a[2] = a[2] or val[i][2]
                    a[3] = a[3] or bool(resto[chave][0]) or (val[i][3] and not subs_l)
        resto_tot = acc_menos(tot, acc_val(soma_topo))
        if tem_algo(resto_tot):
            acc, _ = em("arredondamento")
            for k in range(4):
                acc["tokens"][k] += resto_tot["tokens"][k]
            for chave in ("pago", "nominal"):
                acc[chave][0] += resto_tot[chave][0]
                acc[chave][3] = acc[chave][3] or bool(resto_tot[chave][0])
    return soma_f


def modo_frente():
    frente = op["--frente"]
    ficha = op["--ficha"]
    texto_ficha = None
    if ficha is not None:   # a ficha se confere antes de gravar qualquer coisa
        texto_ficha = ler(ficha)
        if texto_ficha is None:
            para("não consegui ler a ficha de --ficha: %s" % ficha)
        if "## Diagnóstico" not in texto_ficha.splitlines():
            para("a ficha de --ficha não tem a seção ## Diagnóstico (molde: sdd/templates/FICHA_FRENTE_TEMPLATE.md)")
    try:
        r = subprocess.run([os.environ.get("SDD_CUSTO_BASH") or "bash", os.path.join(BIN, "roadmap.sh"), "estado", "--json", "--raiz", raiz],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    except OSError as e:
        para("não consegui rodar o roadmap.sh (%s)" % (e.strerror or "erro"))
    if r.returncode != 0:
        para("a fila não se lê: `roadmap.sh estado` saiu %d (rode bash sdd/bin/roadmap.sh lint)" % r.returncode)
    try:
        fila = json.loads(r.stdout)
        frentes = {f["id"]: f for f in fila["frentes"] if isinstance(f, dict) and isinstance(f.get("id"), str)}
    except (ValueError, KeyError, TypeError):
        para("a fila não se lê: o roadmap.sh estado --json devolveu algo fora do formato")
    if frente not in frentes:
        para("a frente %s não está na fila (sdd/ROADMAP.md da branch padrão)" % frente)
    # o molde NOME da fila (roadmap.sh): aceita "/" e nome longo, que o FEATURE_RE recusa; esses ficam sem relatório
    # (n/d), nunca somem da frente (revisão R2)
    feats = [x for x in (frentes[frente].get("features") or []) if isinstance(x, str) and NOME_FILA_RE.match(x)]
    feats = list(dict.fromkeys(feats))   # G10: cada feature uma vez só (a fila já recusa a repetida)
    por_feature, falta, total, por_modelo, sem_preco = [], [], acc_novo(), {}, set()
    feats_lidos, total_fases = [], acc_novo()   # F41 s3: o ## Por fase soma à parte (G09)
    for feat in feats:
        arq = os.path.join(raiz, "sdd", "reports", "CUSTO_%s.md" % feat)
        if not FEATURE_RE.match(feat) or not os.path.isfile(arq):
            falta.append(feat)
            por_feature.append((feat, None))
            acc_soma(total, [0, 0, 0, 0], (Decimal(0), True, False, False), (Decimal(0), True, False, False))
            continue
        tot, partes, sp = ler_relatorio(feat, arq)
        sem_preco |= sp
        por_feature.append((feat, tot))
        if tot is None:
            acc_soma(total, [0, 0, 0, 0], (Decimal(0), True, False, False), (Decimal(0), True, False, False))
            continue
        soma_frente(total, tot)
        feats_lidos.append((feat, arq, tot))
        # o que as sub-linhas não explicam (relatório anterior à F41, ou editado) vai para "sem modelo": assim as
        # linhas por modelo fecham com o total
        resto = acc_novo()
        acc_soma(resto, *tot)
        for chave, tk, pg, nm in partes:
            acc_soma(por_modelo.setdefault(chave, acc_novo()), tk, pg, nm)
            acc_soma(resto, tk, pg, nm, -1)
        tem_nd = {k: any(p[i][1] for p in partes) for k, i in (("pago", 2), ("nominal", 3))}
        sobra = any(resto["tokens"]) or resto["pago"][0] or resto["nominal"][0] or not partes or \
            (tot[1][1] and not tem_nd["pago"]) or (tot[2][1] and not tem_nd["nominal"])
        if sobra:
            alvo = por_modelo.setdefault(("—", "sem modelo"), acc_novo())
            for k in range(4):
                alvo["tokens"][k] += resto["tokens"][k]
            for chave, i in (("pago", 1), ("nominal", 2)):
                a = alvo[chave]
                a[0] += resto[chave][0]
                a[1] = a[1] or (tot[i][1] and not tem_nd[chave])
                a[2] = a[2] or (tot[i][2] and not any(p[i + 1][2] for p in partes))
                a[3] = a[3] or bool(resto[chave][0]) or (tot[i][3] and not partes)
            if partes:
                FORA.append(("CUSTO_%s.md" % feat, "as linhas por modelo não fecham com o total: a diferença vai para "
                                                    "sem modelo"))
    if len(falta) == len(feats):
        print("RESULTADO: SEM DADOS")
        print("→ nenhuma feature da frente %s tem sdd/reports/CUSTO_<FEATURE>.md: a sdd-release grava um por feature "
              "com custo-feature.sh <FEATURE>." % frente)
        sys.exit(2)
    com = len(feats) - len(falta)

    def num(acc):
        return "| %d | %d | %d | %d | %s | %s |" % tuple(acc["tokens"] + [acc_dinheiro(acc["pago"]),
                                                                       acc_dinheiro(acc["nominal"])])
    linhas = ["# Custo da frente — %s" % frente, "",
              "> Gerado por `sdd/bin/custo-feature.sh --frente %s` em %s. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das "
              "features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem "
              "registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento."
              % (frente, datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")), "",
              "## Por feature", "",
              "| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for feat, tot in por_feature:
        if tot is None:
            linhas.append("| %s | — | — | — | — | n/d | n/d |" % feat)
        else:
            arq = os.path.join(raiz, "sdd", "reports", "CUSTO_%s.md" % feat)
            linhas.append("| %s | %d | %d | %d | %d | %s | %s |" % tuple([feat] + tot[0] + list(BRUTO_TOTAL[arq])))
    linhas += ["", "## Por fase", "",
               "| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |",
               "|---|---:|---:|---:|---:|---:|---:|"]
    fases_soma = por_fase(feats_lidos)
    for nome in sorted(fases_soma, key=chave_fase):
        acc, subs = fases_soma[nome]
        linhas.append("| %s " % nome + num(acc))
        for (ag, mod) in sorted(subs, key=lambda k: (k[0] == "—", k)):
            rot = "↳ arredondamento" if (ag, mod) == ("—", "arredondamento") else "↳ modelo %s · %s" % (ag, mod)
            if (ag, mod) == ("—", "sem modelo") and not tem_algo(subs[(ag, mod)]) and not \
                    (subs[(ag, mod)]["pago"][1] or subs[(ag, mod)]["nominal"][1]):
                continue
            linhas.append("| %s " % rot + num(subs[(ag, mod)]))
    # o **total** é a soma dos totais escritos das features (revisão R2 da s3: somar as linhas de topo faria um total
    # só n/d virar `0.0000 + n/d`); que as fases + `arredondamento` o fecham é garantido pela linha `arredondamento`
    acc_soma(total_fases, *acc_val(total))
    linhas.append("| **total** " + num(total_fases))
    linhas += ["", "## Por modelo", "",
               "| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |",
               "|---|---|---:|---:|---:|---:|---:|---:|"]
    for (ag, mod) in sorted(por_modelo, key=lambda k: (k[0] == "—", k)):
        linhas.append("| %s | %s " % (ag, mod) + num(por_modelo[(ag, mod)]))
    linhas.append("| **total** |  " + num(total))
    linhas += ["", "Features com relatório: %d de %d." % (com, len(feats)),
               "Features sem relatório: %s." % ("%d (%s)" % (len(falta), ", ".join(falta)) if falta else "nenhuma"),
               linha_sem_preco(sem_preco),
               "Fora da conta: %d%s" % (len(FORA), (" (" + "; ".join("%s: %s" % x for x in FORA) + ")") if FORA else "")
               + "."]
    texto = "\n".join(linhas) + "\n"
    if ficha is not None:
        linha_ficha = ("%s (%s): US$ %s nominal · US$ %s pago · %d de %d features com relatório; por modelo em "
                       "sdd/reports/CUSTO_FRENTE_%s.md." % (FICHA_LINHA, datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                                                           acc_dinheiro(total["nominal"]), acc_dinheiro(total["pago"]),
                                                           com, len(feats), frente))
        grava_ficha(ficha, texto_ficha, linha_ficha)
    publica(texto, os.path.join(raiz, "sdd", "reports", "CUSTO_FRENTE_%s.md" % frente))


# ── modo quadro (F41 s3, Decision 5) ────────────────────────────────────────────────────────────────
GERADO_RE = re.compile(r"^> Gerado por `sdd/bin/custo-feature\.sh --frente [A-Za-z0-9][A-Za-z0-9_.-]{0,39}` em "
                       r"(\d{4}-\d{2}-\d{2}) \d{2}:\d{2} UTC\.")
FEATS_RE = re.compile(r"^Features com relatório: (\d{1,4}) de (\d{1,4})\.\Z")
SUB_FASE_RE = re.compile(r"^↳ modelo ([a-z][a-z0-9_-]{0,39}|—) · ([A-Za-z0-9._:/@-]{1,80}|\?|sem modelo)\Z")


def modo_quadro():
    """O objeto `custo` de uma frente, em JSON numa linha, a partir de um CUSTO_FRENTE_<ID>.md. Qualquer linha fora
    do molde que o --frente escreve ⇒ exit 2 sem imprimir nada (S17: nunca um custo parcial que pareça inteiro)."""
    def falha():
        sys.exit(2)
    texto = ler(op["--quadro"])
    if texto is None:
        falha()

    def dinheiro_obj(t):
        if t == "n/d":
            return {"texto": t, "valor": None, "nd": True}
        m = DINHEIRO_RE.match(t)
        if not m:
            falha()
        return {"texto": t, "valor": (m.group(1) or "") + m.group(4), "nd": bool(m.group(5))}

    def numeros(c):
        if len(c) != 6 or not all(TOKEN_RE.match(x) for x in c[:4]):
            falha()
        o = dict(zip(TOKENS, (int(x) for x in c[:4])))
        o["pago"], o["nominal"] = dinheiro_obj(c[4]), dinheiro_obj(c[5])
        return o
    secao, gerado, feats, por_feat = None, None, None, []
    fases, modelos, total_fase, total_mod = [], [], None, None
    anterior_tabela = False
    # revisão R1 (rodada 3 da s3): cabeçalho e separador são as 2 primeiras linhas de cada tabela, iguais byte a byte
    # ao que o --frente escreve; uma linha que só imita o cabeçalho ("| Fase | … 1e9 …") não escapa da conferência
    cabecalho = {
        "Por feature": ("| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |",
                        "|---|---:|---:|---:|---:|---:|---:|"),
        "Por fase": ("| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |",
                     "|---|---:|---:|---:|---:|---:|---:|"),
        "Por modelo": ("| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |",
                       "|---|---|---:|---:|---:|---:|---:|---:|")}
    vistas, linha_tab, fechada = set(), 0, False
    for ln in texto.splitlines():
        # revisão R1 (rodada 2 da s3): dentro de uma tabela, linha fora do molde (sem o | do começo, ou com espaço
        # antes dele) recusa o relatório, mesmo que valha zero e nenhuma soma a acuse
        if ln != ln.lstrip() and ln.lstrip().startswith("|"):
            falha()
        if anterior_tabela and ln.strip() and not ln.startswith("|"):
            falha()
        anterior_tabela = ln.startswith("|")
        g = GERADO_RE.match(ln)
        if g:
            gerado = g.group(1)
        f = FEATS_RE.match(ln)
        if f:
            feats = {"com_relatorio": int(f.group(1)), "total": int(f.group(2))}
        if ln.startswith("## "):
            secao = ln[3:]
            if secao in cabecalho:
                if secao in vistas:
                    falha()
                vistas.add(secao)
                linha_tab, fechada = 0, False
            continue
        if secao in cabecalho and linha_tab and not ln.strip():
            fechada = True   # revisão N1 (rodada 4 da s3): a tabela é contígua; linha em branco a fecha
        if not ln.startswith("|") or secao not in cabecalho:
            continue
        if fechada:
            falha()
        linha_tab += 1
        if linha_tab <= 2:
            if ln != cabecalho[secao][linha_tab - 1]:
                falha()
            continue
        c = [x.strip() for x in ln.split("|")][1:-1]
        if not c or c[0] in ("Feature", "Fase", "Agente") or c[0].startswith("---"):
            falha()
        # revisão R1 (rodada 4 da s3): a linha é exatamente a que o --frente escreveria com essas células; texto depois
        # do último |, espaço a mais ou célula vazia fora do lugar recusam o relatório (fecha a classe, não um caso)
        if ln != "| " + " | ".join(c) + " |":
            falha()
        if secao == "Por feature":   # não vai para o objeto, mas é conferida: célula forjada em qualquer tabela ⇒ null
            if len(c) != 7 or not NOME_FILA_RE.match(c[0]):
                falha()
            if c[1:] != ["—", "—", "—", "—", "n/d", "n/d"]:
                por_feat.append(numeros(c[1:]))
            else:
                por_feat.append(None)
            continue
        if secao == "Por fase":
            if len(c) != 7:
                falha()
            rot = c[0]
            if rot == "**total**":
                total_fase = numeros(c[1:])
            elif rot == "↳ arredondamento" or SUB_FASE_RE.match(rot):
                if not fases:
                    falha()
                sm = SUB_FASE_RE.match(rot)
                ag, mod = (sm.group(1), sm.group(2)) if sm else ("—", "arredondamento")
                fases[-1]["modelos"].append(dict({"agente": ag, "modelo": mod}, **numeros(c[1:])))
            elif FASE_RE.match(rot) or rot in FASES_ESPECIAIS + ("fora das fases", "arredondamento"):
                fases.append(dict({"fase": rot}, **numeros(c[1:]), modelos=[]))
            else:
                falha()
        else:
            if len(c) != 8:
                falha()
            if c[0] == "**total**" and c[1] == "":
                total_mod = numeros(c[2:])
            elif (AGENTE_RE.match(c[0]) or c[0] == "—") and \
                    (MODELO_RE.match(c[1]) or c[1] in ("?", "sem modelo", "arredondamento")):
                modelos.append(dict({"agente": c[0], "modelo": c[1]}, **numeros(c[2:])))
            else:
                falha()
    if gerado is None or feats is None or total_fase is None or total_mod is None or total_fase != total_mod:
        falha()

    # Revisão R1 (rodada 1 da s3): uma linha que perdeu o molde (sem o | do começo, por exemplo) não é lida; as somas
    # que o --frente garante (G09) provam que nenhuma sumiu: modelos = total, fases = total, sub-linhas = fase.
    def soma_igual(partes, alvo):
        for k in TOKENS:
            if sum(p[k] for p in partes) != alvo[k]:
                return False
        for chave in ("pago", "nominal"):
            v = sum((Decimal(p[chave]["valor"]) for p in partes if p[chave]["valor"] is not None), Decimal(0))
            if v != (Decimal(alvo[chave]["valor"]) if alvo[chave]["valor"] is not None else Decimal(0)):
                return False
            if any(p[chave]["nd"] for p in partes) and not alvo[chave]["nd"]:
                return False
        return True
    if not soma_igual(modelos, total_mod) or not soma_igual(fases, total_fase):
        falha()
    for f in fases:
        if f["modelos"]:
            if not soma_igual(f["modelos"], f):
                falha()
        elif any(f[k] for k in TOKENS) or any(f[ch]["valor"] not in (None,) and Decimal(f[ch]["valor"]) for ch in
                                               ("pago", "nominal")) or (f["fase"] != "arredondamento" and
                                                                        (f["pago"]["nd"] or f["nominal"]["nd"])):
            if f["fase"] != "arredondamento":   # fase com valor sem nenhum modelo: uma sub-linha sumiu
                falha()
    if len(por_feat) != feats["total"] or sum(1 for x in por_feat if x is not None) != feats["com_relatorio"]:
        falha()
    parcial = feats["com_relatorio"] < feats["total"] or total_mod["pago"]["nd"] or total_mod["nominal"]["nd"] \
        or any(f["fase"] in ("sem divisão por fase", "fora das fases") for f in fases) \
        or any(m["modelo"] == "sem modelo" for m in modelos) \
        or any(m["modelo"] == "sem modelo" for f in fases for m in f["modelos"])   # revisão R2 (rodada 3 da s3)
    print(json.dumps({"gerado": gerado, "features": feats, "parcial": bool(parcial), "total": total_mod,
                      "fases": fases, "modelos": modelos}, ensure_ascii=False))
    sys.exit(0)


def soma_frente(total, tot):
    acc_soma(total, *tot)


def grava_ficha(arq, texto, linha_nova):
    """Troca a linha de custo da seção ## Diagnóstico (sempre uma só: G10) e grava por troca atômica."""
    ls = texto.split("\n")
    ini = ls.index("## Diagnóstico")
    fim = next((k for k in range(ini + 1, len(ls)) if ls[k].startswith("## ")), len(ls))
    corpo = [x for x in ls[ini + 1:fim] if not x.startswith(FICHA_LINHA)]
    while corpo and not corpo[-1].strip():
        corpo.pop()
    novo = ls[:ini + 1] + corpo + [linha_nova, ""] + ls[fim:]
    tmp = arq + ".custo-tmp"
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as h:
            h.write("\n".join(novo))
        os.replace(tmp, arq)
    except OSError as e:
        para("não consegui gravar a ficha %s (%s)" % (arq, e.strerror or "erro"))


def validar_dir_sessoes():
    nomes = {a for a, _ in leitores()}
    for bruto in dir_sessoes_brutos:
        if "=" not in bruto:
            para("--dir-sessoes pede <agente>=<pasta> (ex.: claude=~/.claude/projects/<pasta>); veio sem o =")
        ag, pasta = bruto.split("=", 1)
        if ag not in nomes:
            para("--dir-sessoes: o agente %s não tem leitor (sem leitor em sdd/bin/adapters/sessao-<agente>.py; há: %s)"
                 % (ag[:40], ", ".join(sorted(nomes)) or "nenhum"))
        if ag in DIRS_SESSOES:
            para("--dir-sessoes: o agente %s veio duas vezes; use um --dir-sessoes por agente" % ag)
        pasta = os.path.expanduser(pasta)
        if not os.path.isdir(pasta):
            para("--dir-sessoes: a pasta das sessões de %s não existe" % ag)
        DIRS_SESSOES[ag] = os.path.abspath(pasta)


validar_dir_sessoes()
if op["--quadro"] is not None:
    modo_quadro()
elif op["--frente"] is not None:
    modo_frente()
elif op["--execucao"] is not None:
    modo_execucao()
elif op["--linha-de-base"] is not None:
    modo_linha_de_base()
else:
    modo_feature()
PY
