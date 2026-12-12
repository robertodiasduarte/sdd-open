#!/usr/bin/env bash
# carteira.sh — a conta da frente: em quanto tempo ela se paga (já descontado o custo de manter), o ponto de
# equilíbrio, o custo por unidade e um de 4 vereditos, a partir do arquivo da conta (sdd/contas/<ID>.md). Confere esse
# arquivo antes da gravação e lista as frentes "não fazer" e "sem conta". Doc: docs/fronts-queue.md ("A conta da
# frente"). Desenho: DESIGN_CARTEIRA_DE_FRENTES (Decisions 1 a 5) e DESIGN_CARTEIRA_DE_FRENTES_s2 (a tese).
#
# Por que existe: os números do veredito saem de um lugar só, testável, em frações exatas, e nunca da conta de cabeça
# do agente. O gravador da fila (roadmap-gravar.sh) chama o conferir; os testes rodam a conta contra
# tests/fixtures/carteira/casos.json.
#
# USO-INICIO
#   carteira.sh conta --de <arquivo> [--json]   o resultado da conta (texto do aluno; --json: um documento JSON no
#                                               stdout). Não grava nada. 0 · 2 conta inválida · 64 uso
#   carteira.sh conferir <arquivo> [--tese <arquivo>]
#                                               confere o arquivo da conta (molde sdd/templates/CONTA_FRENTE_TEMPLATE.md):
#                                               chaves, números, o veredito gravado igual ao calculado, o motivo de
#                                               quem contraria o veredito; com tese_trecho, o trecho tem de estar na
#                                               tese do --tese. 0 válida · 2 reprovou · 64 uso
#   carteira.sh conferir-tese <arquivo>         confere a tese (molde sdd/templates/TESE_TEMPLATE.md). 0 · 2 · 64
#   carteira.sh tese [--raiz <pasta>]           a tese do projeto (sdd/TESE.md) lida da ref da fila (roadmap.sh ref):
#                                               os aplicativos e as respostas "nao sei". 0 gravada · 2 fora do molde ·
#                                               10 sem a tese · 11 sem sdd/ROADMAP.md na padrão · 64 uso
#   carteira.sh lista [--raiz <pasta>]          a situação da tese, as frentes "não fazer" com as horas poupadas e o
#                                               total, e as "sem conta" com o que falta (lê a fila, a tese e as contas da
#                                               branch padrão). 0 · 11 sem sdd/ROADMAP.md na padrão · 64 uso
#   Regras da conta: vezes por mês (V); minutos (M) ou reais (R) por vez, ou multa (valor × vezes num ano ÷ 12, V = 1);
#   valor da hora (H); manter em reais (CR) e em horas (CH); implantação (I: a informada, ou formiga 8, girafa 24,
#   elefante 60 h). Ganho = V×M÷60 ou V×R÷H; manter = CR÷H + CH; payback = I ÷ (ganho − manter). Líquido ≤ 0 ou
#   payback > 36 meses ⇒ não fazer; elefante (ou I > 40 h) ⇒ fatiar; payback ≤ 12 ⇒ fazer agora; senão estacionar.
#   A conta é em frações exatas; os vereditos comparam a fração antes de arredondar.
#   Tese (fatia 2): a conta que cita um trecho da tese (tese_trecho e tese_porque) tem teto em estacionar: fazer
#   agora e fatiar viram estacionar; o resto fica. O trecho vale com ao menos 3 palavras, contido, palavra por palavra
#   (espaços em sequência à parte), numa resposta (problema, muda, marca) que não seja "nao sei".
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib (fractions) · sem rede; o lista só lê o git.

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
  echo "🛑 carteira: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

SDD_CARTEIRA_BIN="$(cd "${_sdd_bin}" && { pwd -W 2>/dev/null || pwd; })"
SDD_CARTEIRA_BASH="${BASH}"   # LM-029: o roadmap.sh roda com o mesmo bash
GIT_OPTIONAL_LOCKS=0
export SDD_CARTEIRA_BIN SDD_CARTEIRA_BASH GIT_OPTIONAL_LOCKS

exec python3 -B - "$@" <<'PY'
import sys as _sdd_sys  # LM-015: saída em UTF-8 e "\n" também no Windows
for _sdd_c in (_sdd_sys.stdout, _sdd_sys.stderr):
    try:
        _sdd_c.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass
import json, math, os, re, subprocess, sys
from fractions import Fraction as Q

FORMULA = "1"
PADRAO_ESFORCO = {"formiga": Q(8), "girafa": Q(24), "elefante": Q(60)}
TETO_ELEFANTE = Q(40)        # horas: acima disso a implantação informada é elefante (5 dias × 8 h)
FAZER_AGORA_ATE = Q(12)      # meses
NAO_FAZER_ACIMA = Q(36)      # meses
MESES_EQUILIBRIO = Q(12)     # o ponto de equilíbrio é para se pagar em 12 meses
TETO_TEXTO = 300
VEREDITOS = ("fazer agora", "fatiar", "estacionar", "nao fazer", "sem conta", "obrigatoria")
OBRIGATORIAS = ("lei", "seguranca", "defeito")
NUMEROS = ("vezes_mes", "minutos_vez", "reais_vez", "multa_valor", "multa_vezes_ano", "valor_hora", "manter_reais",
           "manter_horas", "implantacao_horas")
POSITIVOS = ("vezes_mes", "minutos_vez", "reais_vez", "multa_valor", "multa_vezes_ano", "valor_hora",
             "implantacao_horas")
TEXTOS = ("quem_faz", "descricao", "motivo", "tese_trecho", "tese_porque")
CHAVES = ("formula", "data", "tipo", "obrigatoria", "descricao", "quem_faz", "vezes_mes", "minutos_vez", "reais_vez",
          "multa_valor", "multa_vezes_ano", "valor_hora", "manter_reais", "manter_horas", "esforco",
          "implantacao_horas", "veredito", "escolha", "motivo", "tese_trecho", "tese_porque")
TESE_ARQ = "sdd/TESE.md"     # fatia 2: a tese do projeto, na branch padrão; o quadro nunca a lê
TESE_CHAVES = ("problema", "muda", "marca")
TESE_TODAS = TESE_CHAVES + ("data",)
TETO_TESE = ("fazer agora", "fatiar")   # a conta que contradiz a tese não passa de estacionar (Roberto, 12/12)
TESE_MIN_PALAVRAS = 3
TETO_NOME = 80
CONTROLE = re.compile(r"[\x00-\x08\x0a-\x1f\x7f]")   # S17: \r, \n e os outros abaixo de 0x20 (a tabulação passa)
LINHA = re.compile(r"^-\s+([A-Za-z_]+):[ \t]*(.*)$")
NUMERO = re.compile(r"^\d+(\.\d+)?$")
NAO_SEI = "nao sei"
FALTA_VOLUME = "quantas vezes por mês e quanto tempo (ou quanto em reais)"
FALTA_HORA = "o valor da hora"
FALTA_MANTER = "quanto custa por mês para manter"
PALAVRA = {0: "OK", 2: "REPROVOU", 10: "NADA A FAZER", 11: "PULADO", 64: "ERRO DE USO"}
SIMBOLO = {"fazer agora": "✅ Fazer agora", "fatiar": "✂️ Fatiar", "estacionar": "⏸️ Estacionar",
           "nao fazer": "⛔ Não fazer", "sem conta": "➖ Sem conta", "obrigatoria": "Obrigatória"}


def fim(codigo, seta=None, saida=None):
    if seta:
        print("→ " + seta, file=saida or sys.stdout)
    print("RESULTADO: " + PALAVRA[codigo], file=saida or sys.stdout)
    sys.exit(codigo)


def uso(motivo, seta):
    print("🛑 carteira: " + motivo)
    fim(64, seta)


class Invalida(Exception):
    """Erro da conta: (motivo, conserto)."""


# --- leitura do arquivo da conta ---------------------------------------------------------------------------------
def ler_linhas(texto):
    """{chave: valor} do arquivo; levanta Invalida no primeiro erro de forma."""
    if texto.startswith("\ufeff"):
        texto = texto[1:]
    texto = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), texto, flags=re.S)
    campos = {}
    for n, l in enumerate(texto.replace("\r\n", "\n").split("\n"), 1):
        t = l.strip()
        if not t or t.startswith("#"):
            continue
        m = LINHA.match(t)
        if not m:
            raise Invalida("linha %d fora do molde: \"%s\"" % (n, t[:60]),
                           "cada linha é \"- chave: valor\" (molde sdd/templates/CONTA_FRENTE_TEMPLATE.md).")
        k, v = m.group(1), m.group(2).strip()
        if k not in CHAVES:
            raise Invalida("chave desconhecida na linha %d: %s" % (n, k),
                           "as chaves são %s." % ", ".join(CHAVES))
        if k in campos:
            raise Invalida("chave repetida na linha %d: %s" % (n, k), "deixe uma linha só para cada chave.")
        campos[k] = v
    return campos


def num(chave, v):
    v = v.strip().lower().replace(",", ".")
    if v == NAO_SEI:
        return None
    if not NUMERO.match(v):
        raise Invalida("%s fora do molde: \"%s\"" % (chave, v[:30]),
                       "responda 'nao sei' ou um número, com vírgula ou ponto decimal e sem separador de milhar "
                       "(ex.: 1600 ou 0,5).")
    q = Q(v)   # Fraction lê "0.1" exato, sem passar por float (G09)
    if chave in POSITIVOS and q <= 0:
        raise Invalida("%s igual a zero" % chave, "responda 'nao sei' ou um número maior que zero.")
    return q


def entradas(campos):
    """Confere as chaves de entrada do tipo e devolve a conta em números (None = 'nao sei' ou ausente)."""
    for k in TEXTOS:
        if k in campos and len(campos[k]) > TETO_TEXTO:
            raise Invalida("%s passa de %d caracteres" % (k, TETO_TEXTO), "resuma em uma frase.")
    tipo = campos.get("tipo")
    if tipo not in ("conta", "obrigatoria"):
        raise Invalida("tipo fora do molde: \"%s\"" % (tipo or ""), "use tipo: conta ou tipo: obrigatoria.")
    if tipo == "obrigatoria":
        if campos.get("obrigatoria") not in OBRIGATORIAS:
            raise Invalida("obrigatória sem o motivo da obrigação", "use obrigatoria: lei, seguranca ou defeito.")
        if not campos.get("descricao", "").strip():
            raise Invalida("Obrigatória sem a descrição", "diga a lei, o risco ou o defeito numa frase.")
        sobra = [k for k in campos if k in NUMEROS or k in ("quem_faz", "esforco", "tese_trecho", "tese_porque")]
        if sobra:
            raise Invalida("obrigatória com as perguntas da conta (%s)" % ", ".join(sobra),
                           "a obrigatória entra sem conta: deixe só tipo, obrigatoria e descricao.")
        return {"tipo": "obrigatoria"}
    c = {"tipo": "conta"}
    if not campos.get("quem_faz", "").strip():
        raise Invalida("falta quem_faz", "diga o cargo de quem faz hoje e como (não o nome da pessoa).")
    if campos.get("esforco") not in PADRAO_ESFORCO:
        raise Invalida("esforco fora do molde: \"%s\"" % campos.get("esforco", ""),
                       "use esforco: formiga, girafa ou elefante.")
    c["esforco"] = campos["esforco"]
    trecho, porque = campos.get("tese_trecho", "").strip(), campos.get("tese_porque", "").strip()
    if bool(trecho) != bool(porque) or ("tese_trecho" in campos) != ("tese_porque" in campos):
        raise Invalida("a conta cita a tese pela metade (tese_trecho e tese_porque andam juntos)",
                       "escreva as duas linhas, o trecho copiado da tese e o porquê numa frase, ou tire as duas.")
    if trecho:
        c["tese_trecho"], c["tese_porque"] = trecho, porque
    for k in NUMEROS:
        c[k] = num(k, campos[k]) if k in campos else None
    multa = "multa_valor" in campos or "multa_vezes_ano" in campos
    fontes = [k for k in ("minutos_vez", "reais_vez") if k in campos] + (["multa"] if multa else [])
    if len(fontes) != 1:
        raise Invalida("a 2ª pergunta precisa de uma resposta só: minutos_vez, reais_vez ou a multa "
                       "(achei %s)" % (", ".join(fontes) or "nenhuma"),
                       "responda em minutos por vez, em reais por vez, ou com multa_valor e multa_vezes_ano.")
    if multa and not ("multa_valor" in campos and "multa_vezes_ano" in campos):
        raise Invalida("a multa pede multa_valor e multa_vezes_ano", "diga o valor da multa e quantas vezes num ano.")
    exigidas = ["valor_hora", "manter_reais", "manter_horas"] + ([] if multa else ["vezes_mes"])
    faltam = [k for k in exigidas if k not in campos]
    if faltam:
        raise Invalida("faltam as chaves %s" % ", ".join(faltam), "responda cada pergunta, nem que seja 'nao sei'.")
    return c


def meio_para_cima(x, casas=0):
    m = Q(10) ** casas
    return Q(math.floor(x * m + Q(1, 2))) / m


def teto(x):
    return -((-x.numerator) // x.denominator)


def fr(x):
    return None if x is None else str(x)


def br(x, casas):
    """Número com vírgula decimal e `casas` casas, meio para cima."""
    r = meio_para_cima(x, casas)
    neg = r < 0
    inteiro, resto = divmod(abs(r) * (10 ** casas), 10 ** casas)
    s = str(int(inteiro)) + ("," + str(int(resto)).zfill(casas) if casas else "")
    return ("-" if neg else "") + s


def br_curto(x, casas):
    s = br(x, casas)
    return s.rstrip("0").rstrip(",") if "," in s else s


def horas(x):
    return br_curto(x, 1)


def prazo(meses):
    if meses < 2:
        n, um, varios = meio_para_cima(meses * 52 / 12), "semana", "semanas"
    elif meses <= 24:
        n, um, varios = meio_para_cima(meses), "mês", "meses"
    else:
        n, um, varios = meio_para_cima(meses / 12), "ano", "anos"
    if n == 0:
        return "menos de 1 semana"
    return "cerca de %d %s" % (n, um if n == 1 else varios)


def sem_conta(falta, base):
    return dict(base, veredito="sem conta", falta=falta)


def calcular(c):
    """A conta da fatia 1 e, depois dela, o teto da tese (DESIGN_CARTEIRA_DE_FRENTES_s2, Pattern 1)."""
    r = conta_base(c)
    r["veredito_sem_tese"] = r["veredito"]
    r["tese"] = None
    if c.get("tese_trecho"):
        r["tese"] = {"trecho": c["tese_trecho"], "porque": c["tese_porque"]}
        if r["veredito"] in TETO_TESE:
            r["veredito"] = "estacionar"
    return r


def conta_base(c):
    """A conta (Pattern 1 do DESIGN da fatia 1). Só roda sobre entradas já conferidas (zeros recusados)."""
    base = {"formula": int(FORMULA), "veredito": None, "nunca": False, "melhor_caso": False, "falta": None,
            "ganho_horas_mes": None, "manter_horas_mes": None, "liquido_horas_mes": None, "implantacao_horas": None,
            "implantacao_informada": False, "payback_meses": None, "prazo": None, "equilibrio_vezes_mes": None,
            "vezes_mes": None, "custo_unidade": None, "poupa_horas": None}
    if c["tipo"] == "obrigatoria":
        return dict(base, veredito="obrigatoria")
    I = c.get("implantacao_horas")   # revisão D2: "is None", nunca "or" (0 já foi recusado)
    informada = I is not None
    if I is None:
        I = PADRAO_ESFORCO[c["esforco"]]
    base.update(implantacao_horas=fr(I), implantacao_informada=informada, poupa_horas=int(meio_para_cima(I)))
    H = c.get("valor_hora")
    multa = c.get("multa_valor") is not None or c.get("multa_vezes_ano") is not None
    if multa and (c.get("multa_valor") is None or c.get("multa_vezes_ano") is None):
        return sem_conta(FALTA_VOLUME, base)                  # revisão 1, R2: "não sei" numa das duas
    if multa:
        V, por_vez_r = Q(1), c["multa_valor"] * c["multa_vezes_ano"] / 12
    else:
        V, por_vez_r = c.get("vezes_mes"), c.get("reais_vez")
    M = c.get("minutos_vez")
    if V is None or (M is None and por_vez_r is None):
        return sem_conta(FALTA_VOLUME, base)
    CR, CH = c.get("manter_reais"), c.get("manter_horas")
    precisa_h = por_vez_r is not None or (CR or 0) > 0
    if precisa_h and H is None:
        return sem_conta(FALTA_HORA, base)
    g1 = M / 60 if M is not None else por_vez_r / H          # ganho por vez, em horas
    melhor = CR is None or CH is None
    if melhor:
        manter = Q(0)
    elif CR:
        manter = CR / H + CH
    else:
        manter = CH
    ganho = V * g1
    liq = ganho - manter
    base.update(ganho_horas_mes=fr(ganho), manter_horas_mes=None if melhor else fr(manter),
                liquido_horas_mes=fr(liq), melhor_caso=melhor, vezes_mes=None if multa else fr(V))
    if not multa:
        base["equilibrio_vezes_mes"] = teto((I / MESES_EQUILIBRIO + manter) / g1)
    if M is not None:
        if H is not None:
            solucao = None if melhor else (CR + CH * H) / V
            base["custo_unidade"] = {"em": "reais", "hoje": br(M * H / 60, 2),
                                     "solucao": None if solucao is None else br(solucao, 2)}
        else:
            solucao = None if melhor else manter * 60 / V
            base["custo_unidade"] = {"em": "minutos", "hoje": br_curto(M, 2),
                                     "solucao": None if solucao is None else br_curto(solucao, 2)}
    if liq <= 0:
        return dict(base, veredito="nao fazer", nunca=True)
    p = I / liq
    base.update(payback_meses=fr(p), prazo=prazo(p))
    elefante = c["esforco"] == "elefante" or I > TETO_ELEFANTE
    v = "nao fazer" if p > NAO_FAZER_ACIMA else "fatiar" if elefante else \
        "fazer agora" if p <= FAZER_AGORA_ATE else "estacionar"
    if melhor and v in ("fazer agora", "fatiar"):
        return dict(base, veredito="sem conta", falta=FALTA_MANTER)   # melhor caso: só os vereditos ruins valem
    return dict(base, veredito=v)


def texto(r, c):
    """O bloco do resultado (UX review U-02) e, com a tese, o alerta (UX review da fatia 2, U-03)."""
    linhas = texto_base(r, c)
    t = r.get("tese")
    if not t:
        return linhas
    if r["veredito"] != r["veredito_sem_tese"]:
        linhas[0] += " (pela tese; sem ela, %s)" % SIMBOLO[r["veredito_sem_tese"]]
    linhas.insert(1, "⚠️ Contradiz a tese: \"%s\" — %s." % (t["trecho"], t["porque"].rstrip(".")))
    decisao = "A decisão é sua: seguir com a frente pede o motivo em uma frase."
    if linhas[-1].startswith("A conta é de ordem de grandeza"):
        linhas.insert(len(linhas) - 1, decisao)
    else:
        linhas.append(decisao)
    return linhas


def texto_base(r, c):
    """O bloco do resultado da fatia 1 (UX review U-02), na ordem fixa."""
    v = r["veredito"]
    if v == "obrigatoria":
        return ["**Obrigatória:** entra sem conta, com o apetite em horas como teto."]
    if v == "sem conta" and not r["melhor_caso"]:
        return ["**➖ Sem conta:** faltou %s. A frente entra na fila assim mesmo; na revisão semanal eu pergunto de "
                "novo." % r["falta"]]
    I = Q(r["implantacao_horas"])
    linhas = []
    if v == "sem conta":
        linhas.append("**➖ Sem veredito ainda:** no melhor caso, sem o custo de manter, ela se paga em %s. Com o "
                      "custo de manter, posso dizer se vale." % r["prazo"])
    elif r["nunca"]:
        linhas.append("**⛔ Não fazer:** o custo de manter (%s horas por mês) é maior ou igual ao que ela devolve "
                      "(%s horas). Ela nunca se paga." % (horas(Q(r["manter_horas_mes"])), horas(Q(r["ganho_horas_mes"]))))
    else:
        nota = " (no melhor caso, sem o custo de manter)" if r["melhor_caso"] else ""
        linhas.append("**%s.**%s" % (SIMBOLO[v], nota))
        linhas.append("Se paga em %s (o payback: o tempo para recuperar as %s horas da implantação)%s." %
                      (r["prazo"], horas(I), "" if r["melhor_caso"] else ", já descontado o custo de manter"))
    if r["equilibrio_vezes_mes"] is not None and v != "sem conta":
        verbo = "Só se pagaria" if r["nunca"] else "Só se paga"
        linhas.append("%s em 12 meses com pelo menos %d vezes por mês (o ponto de equilíbrio); hoje são %s." %
                      (verbo, r["equilibrio_vezes_mes"], br_curto(Q(r["vezes_mes"]), 2)))
    cu = r["custo_unidade"]
    if cu and cu["solucao"] is not None and v != "sem conta":
        if cu["em"] == "reais":
            linhas.append("Custo de cada vez: hoje R$ %s; com a solução, R$ %s." % (cu["hoje"], cu["solucao"]))
        else:
            linhas.append("Tempo de cada vez: hoje %s minutos; com a solução, %s minutos." % (cu["hoje"], cu["solucao"]))
    if v == "fatiar":
        linhas.append("Qual é o menor pedaço que já devolve alguma coisa? Posso refazer a conta só dele.")
    linhas.append("A conta é de ordem de grandeza: serve para separar 5 semanas de 30 anos, não 5 de 6 meses.")
    return linhas


def ler_arquivo(caminho):
    try:
        with open(caminho, "rb") as h:
            dados = h.read()
    except OSError:
        uso("não consegui ler %s" % caminho, "confira o caminho do arquivo da conta.")
    try:
        return dados.decode("utf-8")
    except UnicodeDecodeError:
        print("🛑 carteira: %s não está em UTF-8." % caminho)
        fim(2, "salve o arquivo da conta em UTF-8 e rode de novo.")


def reprovar(e, saida=None):
    motivo, conserto = e.args
    print("🛑 %s." % motivo.rstrip("."), file=saida or sys.stdout)
    fim(2, conserto, saida)


# --- a tese do projeto (fatia 2, Decisions 1 a 3) -------------------------------------------------------------------
def ler_tese(texto):
    """O leitor único de sdd/TESE.md: [(nome, {problema, muda, marca, data})], ou Invalida na 1ª regra quebrada."""
    if texto.startswith("\ufeff"):
        texto = texto[1:]
    texto = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), texto, flags=re.S)
    molde = ("cada aplicativo é uma seção \"## <nome>\" com as linhas - problema:, - muda:, - marca: e - data: "
             "(molde sdd/templates/TESE_TEMPLATE.md).")
    secoes, nomes = [], set()
    for n, bruta in enumerate(texto.replace("\r\n", "\n").split("\n"), 1):
        if CONTROLE.search(bruta.replace("\t", " ")):
            raise Invalida("a tese tem caractere de controle na linha %d" % n,
                           "cada resposta cabe numa linha só, sem quebra de linha: reescreva a linha %d." % n)
        l = bruta.strip()
        if not l or (l.startswith("# ") or l == "#"):
            continue
        if l.startswith("## ") or l == "##":
            nome = l[2:].strip()
            if not nome or len(nome) > TETO_NOME:
                raise Invalida("nome de aplicativo vazio ou longo na linha %d" % n,
                               "dê ao aplicativo um nome curto, até %d caracteres." % TETO_NOME)
            if nome.casefold() in nomes:
                raise Invalida("o aplicativo \"%s\" aparece duas vezes na tese" % nome,
                               "deixe uma seção só para cada aplicativo.")
            nomes.add(nome.casefold())
            secoes.append((nome, {}))
            continue
        m = LINHA.match(l)
        if not m or not secoes:
            raise Invalida("linha %d da tese fora do molde: \"%s\"" % (n, l[:60]), molde)
        k, v = m.group(1), m.group(2).strip()
        if k not in TESE_TODAS:
            raise Invalida("chave desconhecida na linha %d da tese: %s" % (n, k),
                           "as chaves da tese são %s." % ", ".join(TESE_TODAS))
        if k in secoes[-1][1]:
            raise Invalida("chave repetida na linha %d da tese: %s" % (n, k), "deixe uma linha só para cada resposta.")
        secoes[-1][1][k] = v
    if not secoes:
        raise Invalida("a tese não tem nenhum aplicativo", molde)
    for nome, s in secoes:
        faltam = [k for k in TESE_TODAS if not s.get(k)]
        if faltam:
            raise Invalida("falta %s em %s, na tese" % (", ".join(faltam), nome),
                           "responda cada pergunta, nem que seja 'nao sei'.")
        for k in TESE_CHAVES:
            if len(s[k]) > TETO_TEXTO:
                raise Invalida("%s passa de %d caracteres em %s, na tese" % (k, TETO_TEXTO, nome), "resuma em uma frase.")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", s["data"]):
            raise Invalida("data fora do molde em %s, na tese: \"%s\"" % (nome, s["data"][:20]), "use - data: AAAA-MM-DD.")
    return secoes


def norm(s):
    return " ".join(s.split())


def nao_sei(s):
    return norm(s).casefold() == NAO_SEI


def faltas_da_tese(secoes):
    return ["%s em %s" % (k, nome) for nome, s in secoes for k in TESE_CHAVES if nao_sei(s[k])]


def conferir_trecho(trecho, secoes):
    """Pattern 2: o trecho vale com ao menos 3 palavras, contido numa resposta que não é "nao sei"."""
    t = norm(trecho)
    if len(t.split()) < TESE_MIN_PALAVRAS or nao_sei(t):
        raise Invalida("o trecho citado tem menos de %d palavras (\"%s\")" % (TESE_MIN_PALAVRAS, t[:60]),
                       "cite a frase da tese que a frente contraria, com ao menos %d palavras." % TESE_MIN_PALAVRAS)
    if not any(t in norm(s[k]) for _, s in secoes for k in TESE_CHAVES if not nao_sei(s[k])):
        raise Invalida("O trecho citado não está na tese (\"%s\")" % t[:60],
                       "copie a frase da tese palavra por palavra (bash sdd/bin/carteira.sh tese mostra a tese) ou "
                       "tire o alerta (tese_trecho e tese_porque).")


def conferir(campos, secoes=None):
    """As regras do arquivo gravado (Decision 2): o resultado calculado, ou Invalida. Com tese_trecho, o trecho
    conferido contra as seções da tese (fatia 2, Decision 3); sem a tese, recusa. secoes pode ser uma função: a
    tese só é lida quando a conta a cita, e uma tese fora do molde não barra a conta que não a cita."""
    if campos.get("formula") != FORMULA:
        raise Invalida("formula fora do molde: \"%s\"" % campos.get("formula", ""),
                       "a versão da fórmula desta conta é: - formula: %s" % FORMULA)
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", campos.get("data", "")):
        raise Invalida("data fora do molde: \"%s\"" % campos.get("data", ""), "use - data: AAAA-MM-DD.")
    r = calcular(entradas(campos))
    gravado, escolha = campos.get("veredito"), campos.get("escolha")
    if gravado not in VEREDITOS:
        raise Invalida("veredito fora do molde: \"%s\"" % (gravado or ""),
                       "copie o veredito que o carteira.sh conta devolveu (%s)." % r["veredito"])
    if gravado != r["veredito"]:
        raise Invalida("o veredito gravado (%s) difere do calculado (%s)" % (gravado, r["veredito"]),
                       "grave - veredito: %s; para seguir outro caminho, use escolha e motivo." % r["veredito"])
    if escolha not in VEREDITOS or (escolha == "obrigatoria") != (r["veredito"] == "obrigatoria"):
        raise Invalida("escolha fora do molde: \"%s\"" % (escolha or ""),
                       "use fazer agora, fatiar, estacionar ou nao fazer (obrigatoria só na frente obrigatória).")
    motivo = campos.get("motivo", "").strip()
    if escolha != gravado and not motivo:
        raise Invalida("A escolha difere do veredito e não tem motivo", "escreva o motivo em uma frase.")
    if escolha == "nao fazer" and not motivo:
        raise Invalida("\"Não fazer\" sem motivo", "escreva o motivo em uma frase; ele sai no quadro.")
    if r.get("tese"):
        if secoes is None:
            raise Invalida("A conta cita a tese, mas não há tese gravada",
                           "grave a tese junto (incluir … --tese <arquivo>) ou tire tese_trecho e tese_porque.")
        conferir_trecho(r["tese"]["trecho"], secoes() if callable(secoes) else secoes)
    return r


def roadmap(raiz, *args):
    leitor = os.path.join(os.environ.get("SDD_CARTEIRA_BIN", ""), "roadmap.sh")
    bash = os.environ.get("SDD_CARTEIRA_BASH") or "bash"
    return subprocess.run([bash, leitor] + list(args) + ["--raiz", raiz], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")


def ref_da_fila(raiz):
    """Decision 5: a ref da fila pelo roadmap.sh ref (também com a fila vazia); None sem a fila."""
    p = roadmap(raiz, "ref")
    if p.returncode == 11:
        return None
    m = re.search(r"^REF: (.+)$", p.stdout, flags=re.M)
    if p.returncode != 0 or not m:
        uso("o roadmap.sh ref saiu %d: %s" % (p.returncode, ((p.stdout + p.stderr).strip().splitlines() or ["?"])[0]),
            "confira o sdd/bin/roadmap.sh ao lado deste script (ele precisa do comando ref).")
    return m.group(1).strip()


def tese_da_ref(raiz, ref):
    """(None, None) sem sdd/TESE.md na ref; (secoes, None) válida; (None, Invalida) fora do molde."""
    rc = subprocess.run(["git", "-C", raiz, "show", "%s:%s" % (ref, TESE_ARQ)], stdout=subprocess.PIPE,
                        stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    if rc.returncode != 0:
        return None, None
    try:
        return ler_tese(rc.stdout.decode("utf-8")), None
    except UnicodeDecodeError:
        return None, Invalida("a tese (%s) não está em UTF-8" % TESE_ARQ, "salve a tese em UTF-8 e grave de novo.")
    except Invalida as e:
        return None, e


PERGUNTAS_TESE = ("Que problema este aplicativo resolve, e para quem?",
                  "O que muda para a equipe ou para o cliente quando ele estiver funcionando?",
                  "Como o escritório quer ser conhecido?")
FALTA_TESE = "\n".join(["📝 Falta a tese do projeto (3 perguntas sobre o aplicativo, uma vez só):"]
                       + ["   %d. %s" % (i, q) for i, q in enumerate(PERGUNTAS_TESE, 1)])


def linha_da_tese(raiz, ref):
    secoes, erro = tese_da_ref(raiz, ref)
    if erro is not None:
        return "⚠️ A tese do projeto está fora do molde: %s." % erro.args[0].rstrip(".")
    if secoes is None:
        return FALTA_TESE
    faltas = faltas_da_tese(secoes)
    return "📝 Tese do projeto: falta %s." % "; ".join(faltas) if faltas else "Tese do projeto: gravada."


def tese(raiz):
    ref = ref_da_fila(raiz)
    if ref is None:
        print("a fila não existe na branch padrão: a tese nasce na primeira inclusão de uma frente.")
        fim(11, "crie a fila pela skill sdd-roadmap.")
    secoes, erro = tese_da_ref(raiz, ref)
    if erro is not None:
        print("(%s na %s)" % (TESE_ARQ, ref))
        reprovar(erro)
    if secoes is None:
        print(FALTA_TESE)
        fim(10, "a sdd-roadmap faz as 3 perguntas na próxima inclusão (\"depois\" não bloqueia); para gravar agora: "
                "roadmap-gravar.sh tese --de <arquivo>.")
    print("Tese do projeto (%s na %s):" % (TESE_ARQ, ref))
    for nome, s in secoes:
        print("")
        print("## " + nome)
        for k in TESE_TODAS:
            print("- %s: %s" % (k, s[k]))
    faltas = faltas_da_tese(secoes)
    if faltas:
        print("")
        print("📝 falta %s." % "; ".join(faltas))
    fim(0)


def lista(raiz):
    p = roadmap(raiz, "quadro", "--json")
    if p.returncode == 11:
        print("a fila não existe na branch padrão: não há frentes para listar.")
        fim(11, "crie a fila pela skill sdd-roadmap.")
    if p.returncode == 10:
        frentes = []
    elif p.returncode != 0:
        uso("o roadmap.sh saiu %d: %s" % (p.returncode, (p.stderr.strip().splitlines() or ["?"])[0]),
            "rode bash sdd/bin/roadmap.sh lint e corrija a fila.")
    else:
        frentes = json.loads(p.stdout)["frentes"]
    ref = ref_da_fila(raiz)
    if ref:
        print(linha_da_tese(raiz, ref))
        print("")
    fora, total = [], 0
    for f in frentes:
        d = f.get("decisao") or {}
        if d.get("tipo") == "descartada" and d.get("motivo", "").startswith("não fazer:"):
            m = re.search(r"; poupa (\d+) h$", d["motivo"])
            h = int(m.group(1)) if m else 0
            total += h
            motivo = re.sub(r"; poupa \d+ h$", "", d["motivo"][len("não fazer:"):]).strip()
            fora.append("- %s %s — %s; poupa %d horas" % (f["id"], f["nome"], motivo, h))
    if fora:
        print("Não fazer: %d %s fora da fila, cerca de %d horas poupadas." %
              (len(fora), "frente" if len(fora) == 1 else "frentes", total))
        for l in fora:
            print(l)
    else:
        print("Nenhuma frente fora da fila ainda.")
    sem = []
    for f in frentes:
        if f.get("decisao") or not ref:
            continue
        rc = subprocess.run(["git", "-C", raiz, "show", "%s:sdd/contas/%s.md" % (ref, f["id"])],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
        if rc.returncode != 0:
            continue
        try:
            r = calcular(entradas(ler_linhas(rc.stdout.decode("utf-8", errors="replace"))))
        except Invalida:
            continue
        if r["veredito"] == "sem conta":
            sem.append("- %s %s — falta %s" % (f["id"], f["nome"], r["falta"]))
    print("")
    if sem:
        print("Sem conta (%d): na revisão semanal, alguma ganhou os números?" % len(sem))
        for l in sem:
            print(l)
    else:
        print("Nenhuma frente sem conta.")
    fim(0)


# --- argumentos ----------------------------------------------------------------------------------------------------
args = sys.argv[1:]
JSON = "--json" in args
args = [a for a in args if a != "--json"]
if not args or args[0] not in ("conta", "conferir", "conferir-tese", "tese", "lista"):
    uso("comando desconhecido: %s" % (args[0] if args else "(nenhum)"),
        "use conta, conferir, conferir-tese, tese ou lista (-h mostra o uso).")
CMD, resto = args[0], args[1:]
if JSON and CMD != "conta":
    uso("--json só vale com conta", "rode conta --de <arquivo> --json.")
if CMD == "conta":
    if len(resto) != 2 or resto[0] != "--de":
        uso("conta pede --de <arquivo>", "ex.: bash sdd/bin/carteira.sh conta --de /tmp/conta.md")
    saida = sys.stderr if JSON else sys.stdout
    try:
        campos = ler_linhas(ler_arquivo(resto[1]))
        c = entradas(campos)
        r = calcular(c)
    except Invalida as e:
        reprovar(e, saida)
    r["texto"] = texto(r, c)
    if JSON:
        sys.stdout.write(json.dumps(r, ensure_ascii=False, indent=2) + "\n")
        fim(0, saida=sys.stderr)
    print("\n".join(r["texto"]))
    sys.exit(0)
if CMD == "conferir":
    if len(resto) not in (1, 3) or (len(resto) == 3 and resto[1] != "--tese"):
        uso("conferir pede o caminho do arquivo da conta e, se ela cita a tese, --tese <arquivo>",
            "ex.: bash sdd/bin/carteira.sh conferir /tmp/conta.md --tese /tmp/tese.md")
    try:
        secoes = (lambda: ler_tese(ler_arquivo(resto[2]))) if len(resto) == 3 else None
        r = conferir(ler_linhas(ler_arquivo(resto[0])), secoes)
    except Invalida as e:
        reprovar(e)
    print("conta válida: %s (veredito %s)." % (resto[0], r["veredito"]))
    fim(0)
if CMD == "conferir-tese":
    if len(resto) != 1:
        uso("conferir-tese pede o caminho do arquivo da tese", "ex.: bash sdd/bin/carteira.sh conferir-tese /tmp/tese.md")
    try:
        secoes = ler_tese(ler_arquivo(resto[0]))
    except Invalida as e:
        reprovar(e)
    print("tese válida: %s (%s)." % (resto[0], ", ".join(n for n, _ in secoes)))
    fim(0)
raiz = os.getcwd()
if resto[:1] == ["--raiz"] and len(resto) == 2:
    raiz = resto[1]
elif resto:
    uso("opção desconhecida: %s" % resto[0], "%s aceita só --raiz <pasta>." % CMD)
if subprocess.run(["git", "-C", raiz, "rev-parse", "--show-toplevel"], stdout=subprocess.DEVNULL,
                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL).returncode != 0:
    uso("fora de um repositório git", "rode dentro da pasta do projeto.")
if CMD == "tese":
    tese(raiz)
lista(raiz)
PY
