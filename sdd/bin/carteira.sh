#!/usr/bin/env bash
# carteira.sh — a conta da frente: em quanto tempo ela se paga (já descontado o custo de manter), o ponto de
# equilíbrio, o custo por unidade e um de 4 vereditos, a partir do arquivo da conta (sdd/contas/<ID>.md). Confere esse
# arquivo antes da gravação e lista as frentes "não fazer" e "sem conta". Doc: docs/fronts-queue.md ("A conta da
# frente"). Desenho: DESIGN_CARTEIRA_DE_FRENTES (Decisions 1 a 5).
#
# Por que existe: os números do veredito saem de um lugar só, testável, em frações exatas, e nunca da conta de cabeça
# do agente. O gravador da fila (roadmap-gravar.sh) chama o conferir; os testes rodam a conta contra
# tests/fixtures/carteira/casos.json.
#
# USO-INICIO
#   carteira.sh conta --de <arquivo> [--json]   o resultado da conta (texto do aluno; --json: um documento JSON no
#                                               stdout). Não grava nada. 0 · 2 conta inválida · 64 uso
#   carteira.sh conferir <arquivo>              confere o arquivo da conta (molde sdd/templates/CONTA_FRENTE_TEMPLATE.md):
#                                               chaves, números, o veredito gravado igual ao calculado, o motivo de
#                                               quem contraria o veredito. 0 válida · 2 reprovou · 64 uso
#   carteira.sh lista [--raiz <pasta>]          as frentes "não fazer" com as horas poupadas e o total, e as "sem conta"
#                                               com o que falta (lê a fila e as contas da branch padrão).
#                                               0 · 11 sem sdd/ROADMAP.md na padrão · 64 uso
#   Regras da conta: vezes por mês (V); minutos (M) ou reais (R) por vez, ou multa (valor × vezes num ano ÷ 12, V = 1);
#   valor da hora (H); manter em reais (CR) e em horas (CH); implantação (I: a informada, ou formiga 8, girafa 24,
#   elefante 60 h). Ganho = V×M÷60 ou V×R÷H; manter = CR÷H + CH; payback = I ÷ (ganho − manter). Líquido ≤ 0 ou
#   payback > 36 meses ⇒ não fazer; elefante (ou I > 40 h) ⇒ fatiar; payback ≤ 12 ⇒ fazer agora; senão estacionar.
#   A conta é em frações exatas; os vereditos comparam a fração antes de arredondar.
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
TEXTOS = ("quem_faz", "descricao", "motivo")
CHAVES = ("formula", "data", "tipo", "obrigatoria", "descricao", "quem_faz", "vezes_mes", "minutos_vez", "reais_vez",
          "multa_valor", "multa_vezes_ano", "valor_hora", "manter_reais", "manter_horas", "esforco",
          "implantacao_horas", "veredito", "escolha", "motivo")
LINHA = re.compile(r"^-\s+([A-Za-z_]+):[ \t]*(.*)$")
NUMERO = re.compile(r"^\d+(\.\d+)?$")
NAO_SEI = "nao sei"
FALTA_VOLUME = "quantas vezes por mês e quanto tempo (ou quanto em reais)"
FALTA_HORA = "o valor da hora"
FALTA_MANTER = "quanto custa por mês para manter"
PALAVRA = {0: "OK", 2: "REPROVOU", 11: "PULADO", 64: "ERRO DE USO"}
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
        sobra = [k for k in campos if k in NUMEROS or k in ("quem_faz", "esforco")]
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
    """A conta (Pattern 1 do DESIGN). Só roda sobre entradas já conferidas (zeros recusados)."""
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
    """O bloco do resultado (UX review U-02), na ordem fixa."""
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


def conferir(campos):
    """As regras do arquivo gravado (Decision 2): o resultado calculado, ou Invalida."""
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
    return r


def lista(raiz):
    leitor = os.path.join(os.environ.get("SDD_CARTEIRA_BIN", ""), "roadmap.sh")
    bash = os.environ.get("SDD_CARTEIRA_BASH") or "bash"
    p = subprocess.run([bash, leitor, "quadro", "--json", "--raiz", raiz], stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    if p.returncode == 11:
        print("a fila não existe na branch padrão: não há frentes para listar.")
        fim(11, "crie a fila pela skill sdd-roadmap.")
    if p.returncode == 10:
        frentes, ref = [], None
    elif p.returncode != 0:
        uso("o roadmap.sh saiu %d: %s" % (p.returncode, (p.stderr.strip().splitlines() or ["?"])[0]),
            "rode bash sdd/bin/roadmap.sh lint e corrija a fila.")
    else:
        doc = json.loads(p.stdout)
        frentes, ref = doc["frentes"], doc["fila"]["ref"]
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
if not args or args[0] not in ("conta", "conferir", "lista"):
    uso("comando desconhecido: %s" % (args[0] if args else "(nenhum)"), "use conta, conferir ou lista (-h mostra o uso).")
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
    if len(resto) != 1:
        uso("conferir pede o caminho do arquivo da conta", "ex.: bash sdd/bin/carteira.sh conferir /tmp/conta.md")
    try:
        r = conferir(ler_linhas(ler_arquivo(resto[0])))
    except Invalida as e:
        reprovar(e)
    print("conta válida: %s (veredito %s)." % (resto[0], r["veredito"]))
    fim(0)
raiz = os.getcwd()
if resto[:1] == ["--raiz"] and len(resto) == 2:
    raiz = resto[1]
elif resto:
    uso("opção desconhecida: %s" % resto[0], "lista aceita só --raiz <pasta>.")
if subprocess.run(["git", "-C", raiz, "rev-parse", "--show-toplevel"], stdout=subprocess.DEVNULL,
                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL).returncode != 0:
    uso("fora de um repositório git", "rode dentro da pasta do projeto.")
lista(raiz)
PY
