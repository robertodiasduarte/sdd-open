#!/usr/bin/env bash
# ledger-revisao-lint.sh — confere o ledger da revisão de uma frente (sdd/reviews/LEDGER_REVISAO_{F}.md): a decisão
# de cada achado da revisão adversarial e a marca de dano. Molde: sdd/templates/LEDGER_REVISAO_TEMPLATE.md.
# Critério de dano: sdd/review/CRITERIO_DANO.md. Quem lê o ledger: sdd-fluxo.sh loop --ledger (as 4 primeiras
# células) e eval-revisores.sh (todas).
#
# Por que existe: sem a marca de dano em cada linha, o custo por falha real não se mede; e um "sim" sem o teste
# que prova a falha é opinião, não medida.
#
# USO-INICIO
#   ledger-revisao-lint.sh <LEDGER_REVISAO_F.md>…
#       o arquivo é só do ledger: toda linha de tabela é um dos 2 cabeçalhos abaixo ou uma linha de dados com as
#       células do cabeçalho que vale para ela (o último acima dela; antes do primeiro, o de 7). Outra tabela no
#       arquivo reprova, inclusive dentro de bloco cercado ou comentário; texto corrido pode ficar:
#         | achado | sev | veredito | rodada | evidência | dano | revisão | classe |   (F88 s2, o de hoje)
#         | achado | sev | veredito | rodada | evidência | dano | revisão |            (o antigo, continua válido)
#         achado    o id como está no arquivo de vereditos da rodada: R<n> ou N<n>, com @<engine> quando a
#                   rodada teve 2 revisores (R1, R1@claude, N1)
#         sev       HIGH | MED | LOW
#         veredito  APLICADA | REBATIDA_EVIDENCIA | REBATIDA_ESCOPO
#         rodada    rodada=<N> (N inteiro, com sufixo de lote opcional: 5 ou 5a) ou rodada=D<n> (revisão do DESIGN)
#         evidência não vazia; com dano = sim, traz `teste: <nome>` (test_…, arquivo::teste ou tests/…)
#         dano      sim | nao | ? ("?" só em arquivo com a linha `retroativo: sim`, sozinha, fora de bloco cercado)
#         revisão   a pasta EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS> da rodada (com -<n> se o nome colidiu)
#         classe    nas rodadas do DESIGN (rodada=D<n>), copiada da linha `classe:` do achado do revisor:
#                   premissa-sem-prova, at-sem-cobertura, verificacao-nao-roda, decisao-sem-alternativa,
#                   sem-recuperacao, contradiz-contexto ou outro; — sem ela (achado N<n> do auditor) e em toda
#                   rodada do código
#       rodada em que a revisão não achou nada: uma linha fora da tabela,
#         sem achados: rodada=<N> EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>
#       F23B3: rodada=D<n> é a revisão do DESIGN; e 2 linhas fora da tabela,
#         sem resultado: rodada=<N ou D<n>> EXTERNAL_REVIEW_<…> — <motivo>   (rodada interrompida ou sem veredito)
#         escapou: commit=<sha> · teste: <nome> · dano=<dado|dinheiro|acesso|publicação|disponibilidade> — <onde>
#           (defeito desta frente achado depois de publicada; vai no ledger da frente de origem)
#       F88: a conclusão da revisão do DESIGN, gravada pelo `sdd-fluxo.sh loop --design` em PRONTO (conta como conteúdo;
#       outra forma da linha é acusada):
#         concluída: rodada=D<n> design_sha256=<64 hex> EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>
#       linha de texto que não começa por `|` mas tem 4 ou mais barras verticais (ou a barra inicial atrás de
#       citação, item de lista ou barra invertida) é acusada como linha do ledger fora da tabela: em texto
#       corrido, escape cada barra com `\|` ou ponha o trecho num bloco cercado
#       dentro de bloco cercado (3 ou mais crases ou tis, com qualquer rótulo; fecha com o mesmo caractere, em
#       quantidade igual ou maior, sem rótulo) e de comentário <!-- -->, as marcas de texto não valem, mas uma
#       linha de tabela é conferida do mesmo jeito: o sdd-fluxo.sh loop lê essas linhas
#       limites: o que vem depois de `-->` na mesma linha não é lido (ponha o `-->` sozinho na linha); o lint
#       confere a forma de `teste: <nome>`, não roda o teste nem prova que ele falha no código antigo
#       0 ok · 2 violação (arquivo:linha — motivo) · 64 uso, arquivo ilegível, ou arquivo sem linha de dados
#       e sem linha `sem achados:` (nada conferido nunca é verde)
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib.

set -u
# F16: o Python que roda vira python3 (no Windows, python ou py -3). Só builtins (o PATH pode não ter dirname); sem
# a biblioteca (projeto sincronizado antes dela, ou script copiado sozinho), vale a guarda de antes.
_sdd_0="${0//\\//}"   # caminho do Windows (C:\…\x.sh) vira C:/…/x.sh
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_bin=.; else _sdd_bin="${_sdd_0%/*}"; fi
if [ -f "${_sdd_bin}/lib/python.sh" ]; then . "${_sdd_bin}/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }; sdd_python_exigir() { :; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi   # F16W2: sem a biblioteca, ao menos o UTF-8

case "${1:-}" in
  -h|--help)
    sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'
    exit 0 ;;
esac

if ! sdd_python_pronto; then
  echo "🛑 ledger-revisao-lint: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

exec python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # F16W2: saída em UTF-8 e "\n" também no Windows (cp1252 e "\r\n" no pipe do Git Bash)
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import re, sys

SEV = ("HIGH", "MED", "LOW")
VEREDITOS = ("APLICADA", "REBATIDA_EVIDENCIA", "REBATIDA_ESCOPO")
DANO = ("sim", "nao", "?")
ACHADO_RE = re.compile(r"^[RN]\d+(@[A-Za-z0-9][A-Za-z0-9._:/-]*)?$")
PASTA = r"EXTERNAL_REVIEW_\d{8}-\d{6}(?:-\d+)?"
PASTA_RE = re.compile("^" + PASTA + "$")
SEM_ACHADOS_RE = re.compile(r"^\s*sem achados:\s*(rodada=(?:\d+[a-z]?|D\d+))\s+(" + PASTA + r")\s*$")
SEM_ACHADOS_QUASE = re.compile(r"^\s*[-*>]*\s*\**sem achados\b", re.I)
# F88: a mesma regex do sdd-fluxo.sh (CONCLUIDA_RE), fora do bloco compartilhado com o eval-revisores.sh.
CONCLUIDA_RE = re.compile(r"^\s*concluída:\s*rodada=(D\d+)\s+design_sha256=([0-9a-f]{64})\s+(" + PASTA + r")\s*$")
CONCLUIDA_QUASE = re.compile(r"^\s*[-*>]*\s*\**conclu[íi]da\**\s*:", re.I)
RETRO_RE = re.compile(r"^retroativo: sim$")
RETRO_QUASE = re.compile(r"^\s*[-*>]*\s*\**retroativo\**\s*:\**\s*sim\b", re.I)
TESTE_RE = re.compile(r"(?i)\bteste:\s*`?(?:[\w./-]+::[\w.:-]+|(?:[\w]+\.)*test_\w+(?:\.py)?(?:::[\w.:-]+)?|tests/[\w./-]+)")
SEPARADOR_RE = re.compile(r"^:?-+:?$")
CABECALHO = ["achado", "sev", "veredito", "rodada", "evidência", "dano", "revisão"]
# F88 s2: o cabeçalho com a classe no fim. Cada cabeçalho vale para as linhas seguintes, até o próximo; antes do
# primeiro vale o de 7 (os ledgers antigos não mudam, e um ledger antigo ganha rodadas novas com o de 8).
CABECALHO_8 = CABECALHO + ["classe"]
# Cerca como no CommonMark: abre com 3 ou mais crases ou tis e qualquer rótulo (```c#, ```sh title=x, ````);
# fecha com o mesmo caractere, em quantidade igual ou maior, sem rótulo. Código em linha (```x```) não abre.
CERCA_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
SOLTA_RE = re.compile(r"^[\s>*\\\u200b\ufeff-]*")


# >>> linhas-especiais (a MESMA leitura está no ledger-revisao-lint.sh e no eval-revisores.sh; um teste compara)
# F23B3: as linhas fora da tabela que fecham a conta da frente. `rodada=D<n>` é a revisão do DESIGN.
RODADA_RE = re.compile(r"^rodada=(?:\d+[a-z]?|D\d+)\Z")
TRAVESSAO = r"\s*(?:—|–|-{1,2})\s*"
SEM_RESULTADO_RE = re.compile(r"^\s*sem resultado:\s*(rodada=(?:\d+[a-z]?|D\d+))\s+(" + PASTA + r")" + TRAVESSAO
                              + r"(\S.{2,}?)\s*\Z")
ESCAPOU_RE = re.compile(r"^\s*escapou:\s*commit=([0-9a-f]{7,40})\s*·\s*teste:\s*`?([^`·\s][^`·]*?)`?\s*·\s*"
                        r"dano=(\S+)" + TRAVESSAO + r"(\S.{2,}?)\s*\Z")
TESTE_ESCAPOU_RE = re.compile(r"^(?:[\w./-]+::[\w.:-]+|(?:\w+\.)*test_\w+(?:\.py)?(?:::[\w.:-]+)?|tests/[\w./-]+)\Z")
DANOS_ESCAPOU = ("dado", "dinheiro", "acesso", "publicação", "disponibilidade")
QUASE_RE = re.compile(r"^\s*[-*>]*\s*\**(sem resultado|escapou)\b", re.I)
# F88 s2: a classe do achado, 8ª coluna do ledger, nas rodadas do DESIGN: os nomes do guia do revisor do DESIGN
# (sdd/review/prompts/v2/reviewer-design.md, <what_to_look_for>), na ordem; um teste compara.
CLASSES = ("premissa-sem-prova", "at-sem-cobertura", "verificacao-nao-roda", "decisao-sem-alternativa",
           "sem-recuperacao", "contradiz-contexto", "outro")
SEM_CLASSE = "—"


def linha_especial(ln):
    """('sem resultado', rodada, pasta) · ('escapou', commit, teste, dano) · ('quase', motivo) · None."""
    m = SEM_RESULTADO_RE.match(ln)
    if m:
        return ("sem resultado", m.group(1), m.group(2))
    m = ESCAPOU_RE.match(ln)
    if m:
        if m.group(3) not in DANOS_ESCAPOU:
            return ("quase", "escape com dano `%s` fora de %s" % (m.group(3), ", ".join(DANOS_ESCAPOU)))
        if not TESTE_ESCAPOU_RE.match(m.group(2)):
            return ("quase", "escape com teste `%s` fora da forma test_…, arquivo::teste ou tests/…" % m.group(2))
        return ("escapou", m.group(1), m.group(2), m.group(3))
    q = QUASE_RE.match(ln)
    if q and q.group(1).lower() == "sem resultado":
        return ("quase", "rodada sem resultado se escreve `sem resultado: rodada=<N ou D<n>> "
                         "EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS> — <motivo>`")
    if q:
        return ("quase", "escape se escreve `escapou: commit=<sha> · teste: <nome> · dano=<dado, dinheiro, acesso, "
                         "publicação ou disponibilidade> — <onde apareceu>`")
    return None
# <<< linhas-especiais


def linhas_uteis(texto):
    """As linhas do arquivo como (n, texto, dentro), e os avisos (n, motivo) de bloco que abriu e não fechou.
    `dentro` diz que a linha está num bloco cercado ou num comentário <!-- -->: ali as marcas de texto
    (`retroativo: sim`, `sem achados:`) não valem, mas uma linha de tabela é conferida do mesmo jeito, porque o
    `sdd-fluxo.sh loop` a lê. A mesma função está no ledger-revisao-lint.sh e no eval-revisores.sh."""
    linhas, avisos, cercado, comentario, onde = [], [], "", False, 0
    for n, ln in enumerate(texto.lstrip("﻿").split("\n"), 1):
        ln = ln.rstrip("\r")
        if comentario:
            linhas.append((n, ln, True))
            comentario = "-->" not in ln
            continue
        m = CERCA_RE.match(ln)
        if cercado:
            if m and m.group(1)[0] == cercado[0] and len(m.group(1)) >= len(cercado) and not m.group(2).strip():
                cercado = ""
            else:
                linhas.append((n, ln, True))
            continue
        if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            cercado, onde = m.group(1), n
            continue
        if ln.lstrip().startswith("<!--"):
            comentario, onde = "-->" not in ln, n
            continue
        linhas.append((n, ln, False))
    if cercado:
        avisos.append((onde, "bloco cercado aberto e não fechado: as marcas de texto depois dele não valem"))
    if comentario:
        avisos.append((onde, "comentário <!-- aberto e não fechado: as marcas de texto depois dele não valem"))
    return linhas, avisos


def linha_solta(ln):
    """Uma linha que não começa por `|` mas tem forma de linha do ledger: a barra inicial atrás de citação, item de
    lista ou barra invertida, ou 4 ou mais barras verticais. Ela não é lida como tabela; por isso é acusada."""
    resto = SOLTA_RE.sub("", ln, count=1)
    return resto.startswith("|") or len(re.findall(r"(?<!\\)\|", ln)) >= 4


def uso(motivo):
    print("🛑 ledger-revisao-lint: " + motivo, file=sys.stderr)
    print("RESULTADO: ERRO DE USO\n→ rode `ledger-revisao-lint.sh --help` para ver o uso.", file=sys.stderr)
    sys.exit(64)


def celulas(ln):
    c = [x.strip() for x in re.split(r"(?<!\\)\|", ln)][1:]
    if c and c[-1] == "":
        c = c[:-1]
    return c


args = sys.argv[1:]
if not args:
    uso("faltou o arquivo do ledger")
for a in args:
    if a.startswith("-"):
        uso("opção desconhecida: " + a)
textos = []
for arq in args:   # todos os caminhos são lidos antes: um arquivo ilegível não esconde as violações dos outros
    try:
        with open(arq, encoding="utf-8") as h:
            textos.append((arq, h.read()))
    except (OSError, UnicodeDecodeError):
        uso("não consegui ler %s" % arq)

for s in (sys.stdout, sys.stderr):   # a saída tem acento: nunca depende do locale de quem roda
    try:
        s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

violacoes, total, limpas, vistos, vazios, pastas_limpas = [], 0, 0, {}, [], {}
for arq, texto in textos:   # as rodadas ditas sem achados valem entre os arquivos passados juntos
    for n, ln, dentro in linhas_uteis(texto)[0]:
        m = None if dentro else SEM_ACHADOS_RE.match(ln)
        if m:
            pastas_limpas.setdefault(m.group(2), "%s:%d" % (arq, n))
for arq, texto in textos:
    retroativo = False
    uteis, abertos = linhas_uteis(texto)
    for n, motivo in abertos:
        violacoes.append("%s:%d — %s" % (arq, n, motivo))
    for n, ln, dentro in uteis:
        if dentro:
            continue
        if RETRO_RE.match(ln):
            retroativo = True
        elif RETRO_QUASE.match(ln):
            violacoes.append("%s:%d — a marca de retroativo é a linha `retroativo: sim`, sozinha, sem negrito, "
                             "citação ou maiúscula" % (arq, n))
    dados, sem_achados, cabecalho_ruim, n_cel = 0, 0, False, len(CABECALHO)
    for n, ln, dentro in uteis:
        if not re.match(r"^\s*\|", ln):
            if dentro:
                continue   # texto de exemplo ou de comentário: só linha de tabela conta ali dentro
            m = SEM_ACHADOS_RE.match(ln) or CONCLUIDA_RE.match(ln)
            e = None if m else linha_especial(ln)
            if not m and CONCLUIDA_QUASE.match(ln):
                violacoes.append("%s:%d — a conclusão da revisão do DESIGN se escreve `concluída: rodada=D<n> "
                                 "design_sha256=<64 hex> EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>` (quem grava é o "
                                 "sdd-fluxo.sh loop --design)" % (arq, n))
                continue
            if m or (e and e[0] != "quase"):
                sem_achados += 1   # sem achados, sem resultado e escapou: conteúdo conferido do arquivo
            elif e:
                violacoes.append("%s:%d — %s" % (arq, n, e[1]))
            elif SEM_ACHADOS_QUASE.match(ln):
                violacoes.append("%s:%d — rodada sem achados se escreve `sem achados: rodada=<N> "
                                 "EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>`" % (arq, n))
            elif linha_solta(ln):
                dados += 1
                violacoes.append("%s:%d — linha com forma de linha do ledger fora da tabela: toda linha do ledger "
                                 "começa por `|` (sem citação, item de lista nem barra invertida antes). Se é texto corrido com 4 ou mais "
                                 "barras verticais, escape cada uma com `\\|` ou ponha o trecho num bloco cercado" % (arq, n))
            continue
        c = celulas(ln)
        if not c or all(SEPARADOR_RE.match(x) for x in c):
            continue
        # O arquivo é só do ledger: toda linha de tabela é o cabeçalho do molde ou uma linha de dados. Não há
        # "outra tabela" a pular: uma regra que adivinhava qual tabela era o ledger deixou linha sem conferir.
        nomes = [x.strip("*` ").lower() for x in c]
        if nomes in (CABECALHO, CABECALHO_8):
            cabecalho_ruim, n_cel = False, len(nomes)
            continue
        if nomes[0] == "achado" or nomes[0].startswith("achado "):
            cabecalho_ruim = True
            violacoes.append("%s:%d — o cabeçalho não é o do molde: `| achado | sev | veredito | rodada | "
                             "evidência | dano | revisão | classe |` (ou o antigo, sem `classe`)" % (arq, n))
            continue
        dados += 1
        if cabecalho_ruim:
            continue   # com o cabeçalho fora do molde as colunas não se sabem: uma mensagem só, a do cabeçalho

        def acusa(motivo):
            violacoes.append("%s:%d — %s" % (arq, n, motivo))

        if len(c) < n_cel:
            # F88 s3: a célula que falta de fato; o começo "falta a célula" é o que o test_ledger_revisao_lint procura
            falta = ("falta a célula `classe` (a 8ª, que o cabeçalho de 8 colunas pede)" if len(c) == 7
                     else "falta a célula `dano` (e a pasta da revisão%s)" % (", ou a `classe`" if n_cel == 8 else ""))
            acusa("a linha tem %d célula(s) e o cabeçalho que vale para ela tem %d: %s; este arquivo só tem a tabela "
                  "do ledger" % (len(c), n_cel, falta))
            continue
        if len(c) > n_cel:
            acusa("a linha tem %d células e o cabeçalho que vale para ela tem %d: escape `|` dentro de célula com "
                  "`\\|`, ou ponha o cabeçalho com `classe` antes das linhas de 8 células" % (len(c), n_cel))
            continue
        achado, sev, veredito, rodada, evidencia, dano, pasta = c[:7]
        if n_cel == len(CABECALHO_8):
            classe = c[7]
            if classe not in CLASSES + (SEM_CLASSE,):
                acusa("classe `%s` fora de %s ou %s: copie a linha `classe:` do achado do revisor do DESIGN"
                      % (classe, ", ".join(CLASSES), SEM_CLASSE))
            elif classe != SEM_CLASSE and not rodada.startswith("rodada=D"):
                acusa("classe `%s` numa rodada do código: a classe vale só nas rodadas do DESIGN (rodada=D<n>); "
                      "use %s" % (classe, SEM_CLASSE))
        if not ACHADO_RE.match(achado):
            acusa("achado `%s` fora do formato R<n> ou N<n>, com @<engine> opcional: copie o id do arquivo de "
                  "vereditos" % achado)
        if sev not in SEV:
            acusa("severidade `%s` fora de HIGH, MED, LOW" % sev)
        if veredito not in VEREDITOS:
            acusa("veredito `%s` fora de APLICADA, REBATIDA_EVIDENCIA, REBATIDA_ESCOPO" % veredito)
        if not RODADA_RE.match(rodada):
            acusa("rodada `%s` fora do formato rodada=<N> (ou rodada=D<n>, a revisão do DESIGN)" % rodada)
        if not evidencia or evidencia in ("—", "-"):
            acusa("evidência vazia")
        if not PASTA_RE.match(pasta):
            acusa("revisão `%s` não é uma pasta EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>" % pasta)
        if dano not in DANO:
            acusa("dano `%s` fora de sim, nao, ?" % dano)
        elif dano == "sim":
            if veredito != "APLICADA":
                acusa("dano = sim com veredito %s: só achado APLICADA pode ser falha com dano" % veredito)
            elif not TESTE_RE.search(evidencia):
                acusa("dano = sim sem `teste: <nome>` na evidência: cite o teste que falha no código antigo "
                      "(test_…, arquivo::teste ou tests/…)")
        elif dano == "?" and not retroativo:
            acusa("dano = ? num ledger que não é retroativo: marque sim ou nao (ou declare `retroativo: sim`)")
        if pasta in pastas_limpas:
            acusa("a revisão %s está marcada `sem achados` em %s e tem achado nesta linha" % (pasta, pastas_limpas[pasta]))
        chave = (pasta, achado)
        if chave in vistos:
            acusa("achado %s repetido na revisão %s (1ª vez em %s)" % (achado, pasta, vistos[chave]))
        else:
            vistos[chave] = "%s:%d" % (arq, n)
    if not dados and not sem_achados:
        vazios.append(arq)
    total += dados
    limpas += sem_achados

# as violações saem sempre, mesmo quando outro arquivo não tem nada a conferir
if violacoes or vazios:
    for v in violacoes:
        print("🛑 " + v, file=sys.stderr)
    for arq in vazios:
        print("🛑 %s — nenhuma linha de dados nem linha `sem achados:`: nada conferido nunca é verde" % arq,
              file=sys.stderr)
if vazios and not violacoes:
    print("RESULTADO: ERRO DE USO\n→ grave as linhas do ledger pelo molde (sdd/templates/LEDGER_REVISAO_TEMPLATE.md) "
          "e rode de novo.", file=sys.stderr)
    sys.exit(64)
if violacoes:
    print("RESULTADO: VERMELHO\n→ corrija as linhas acima (molde: sdd/templates/LEDGER_REVISAO_TEMPLATE.md; "
          "critério: sdd/review/CRITERIO_DANO.md) e rode de novo.", file=sys.stderr)
    sys.exit(2)
print("✅ ledger da revisão: %d linha(s) e %d rodada(s) sem achados em %d arquivo(s), cada linha com veredito, dano "
      "e a pasta da revisão." % (total, limpas, len(args)))
print("RESULTADO: VERDE\n→ passe o arquivo ao `sdd-fluxo.sh loop --ledger` e ao `eval-revisores.sh`.")
PY
