#!/usr/bin/env python3
"""revisoes-define.py — confere se as revisões NBC, RTC e IRPF de um DEFINE fecharam: nenhum achado sem a decisão da pessoa.
Só biblioteca padrão, sem rede, Python >= 3.9. Não grava nada.

Uso:
    python3 sdd/bin/revisoes-define.py <DEFINE.md> [--raiz <raiz do projeto>]
      sem --raiz, sobe da pasta do DEFINE até achar sdd/

Quem chama: verify-gate.sh (também com --checar) e sdd-fluxo.sh seguir. Lê as linhas `Revisão NBC`, `Revisão RTC` e
`Revisão IRPF` da tabela do ## Technical Context (fora de cerca) e, em sdd/reviews/<TEMA>_REVIEW_<F>.md, só as decisões: as regras
citadas são conferidas pela skill da revisão, que pode estar instalada fora do projeto.

Valor final da linha: `<TEMA>_REVIEW_<F>.md · …` · `N.A. — <motivo>` · `dispensada — <motivo>`, com `<nome>, <data>` na
3ª célula. Achado sem decisão completa para sempre, mesmo com a linha N.A. ou dispensada.

Exit: 0 fechadas, ou DEFINE sem as linhas (só avisa) · 5 revisão aberta, com o motivo · 64 uso ou DEFINE ilegível.
"""
from __future__ import annotations

import os
import re
import sys
from datetime import date, datetime

TEMAS = (("NBC", "/sdd-nbc-review"), ("RTC", "/sdd-rtc-review"), ("IRPF", "/sdd-irpf-review"))
RE_LINHA = re.compile(r"\**Revisão (" + "|".join(tema for tema, _ in TEMAS) + r")\**")
RESULTADOS = ("REVISADO", "NAO_SE_APLICA", "FORA_DA_JURISDICAO")
VAZIO = ("", "—", "–", "-", "--", "…", "...", "{…}", "n/a", "N/A", "n.a.", "N.A.")
FORCAS = ("Confira antes de aceitar", "Corrigir")
RE_QUANDO = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?Z")
RE_CERCA = re.compile(r"\s*(```|~~~)")
RE_TITULO_ESCONDIDO = re.compile(r"(?: {1,3}|\s*>\s*)(?:\s*>\s*)*#{1,6}\s+A\d+\b")
RE_DECISAO = re.compile(r"\s*(?:[-*]\s*)?\*\*Decisão:\*\*(.*)$")
RE_TITULO = re.compile(r"###\s+(A\d+)\s+·\s+(?:AT-\d+|novo)\s+·\s+(.+?)\s*$")
RE_LEITURA = re.compile(r"[ \t]*-[ \t]*\*\*Leitura [A-Z] — [^:*]+:\*\*")
RE_DATA = re.compile(r"(\d{4})-(\d{2})-(\d{2})|(\d{2})/(\d{2})/(\d{4})")


def sair(codigo: int, resultado: str, linhas=()) -> None:
    for l in linhas:
        print(l)
    print("RESULTADO: " + resultado)
    sys.exit(codigo)


def uso(msg: str) -> None:
    sair(64, "ERRO DE USO", ["🛑 " + msg, "→ rode: python3 sdd/bin/revisoes-define.py <DEFINE.md> [--raiz <raiz>]"])


def ler(caminho: str) -> str:
    with open(caminho, encoding="utf-8") as f:   # sem newline=: o CRLF do Windows vira \n
        return f.read()


def vazio(v: str) -> bool:
    """Marcador de vazio, ou o texto do molde que ninguém trocou (<motivo>, {nome})."""
    v = (v or "").strip()
    return v in VAZIO or bool(re.fullmatch(r"<[^>]*>|\{[^}]*\}", v))


def linhas_do_contexto(texto: str) -> dict:
    """{'NBC': (valor, nota)} das linhas Revisão <TEMA> da tabela do Technical Context, fora de cerca (vale a 1ª)."""
    out, cerca, secao = {}, False, False
    for l in texto.splitlines():
        if RE_CERCA.match(l):
            cerca = not cerca
        elif cerca:
            continue
        elif re.match(r"##\s", l):
            secao = bool(re.match(r"##\s+Technical Context\b", l))
        elif secao and l.lstrip().startswith("|"):
            celulas = [c.strip() for c in l.strip()[1:].split("|")] + ["", ""]
            m = RE_LINHA.fullmatch(celulas[0])
            if m:
                out.setdefault(m.group(1), (celulas[1], celulas[2]))
    return out


def ler_decisao(texto: str) -> dict:
    pedacos = re.split(r"\s+·\s+\*\*(Quem|Quando|Motivo|Leitura escolhida):\*\*", texto)
    campos = {"Decisão": pedacos[0]}
    for k in range(1, len(pedacos) - 1, 2):
        campos[pedacos[k]] = pedacos[k + 1]
    limpo = lambda c: campos.get(c, "").strip().strip("*").strip()
    return {"decisao": limpo("Decisão").lower(), "quem": limpo("Quem"), "quando": limpo("Quando"),
            "motivo": limpo("Motivo"), "leitura": limpo("Leitura escolhida")}


def marcar_cercas(texto: str) -> list:
    """[(linha, está dentro de cerca)]; a própria linha da cerca conta como dentro."""
    out, cerca = [], False
    for l in texto.splitlines():
        if RE_CERCA.match(l):
            cerca = not cerca
            out.append((l, True))
        else:
            out.append((l, cerca))
    return out


def ler_relatorio(texto: str, tema: str) -> tuple:
    """(achados, problemas de forma). Relatório vazio, cortado ou com título torto nunca vale como zero achados."""
    achados, prob, secao, atual, cerca = [], [], None, None, False
    fora = "\n".join(l for l, dentro in marcar_cercas(texto) if not dentro)   # exemplo cercado não vale
    m = re.search(r"(?m)^\*\*Resultado:\*\*[ \t]*(\S*)", fora)
    resultado = m.group(1) if m else None
    if resultado not in RESULTADOS:
        prob.append("sem a linha **Resultado:** com um valor aceito")
    tem_secao = tem_vereditos = False
    for l in texto.splitlines():
        if RE_CERCA.match(l):
            cerca = not cerca
            continue
        if cerca:
            continue
        if RE_TITULO_ESCONDIDO.match(l):   # recuado ou em citação: no Markdown é título, e o achado sumiria
            prob.append("título de achado fora da forma (recuado ou em citação): " + l.strip()[:80])
            atual = None
            continue
        if re.match(r"#{1,2}\s+A\d+\b", l):   # título de achado com # a menos não vira seção nem some
            prob.append("título de achado fora da forma: " + l.strip()[:80])
            atual = None
            continue
        if re.match(r"#\s", l):   # título de 1º nível (# Anexo) também fecha a seção e o achado
            secao, atual = None, None
            continue
        if re.match(r"##\s", l):
            secao, atual = l[2:].strip(), None
            tem_secao = tem_secao or secao == "Achados"
            tem_vereditos = tem_vereditos or secao == "Vereditos por AT"
            continue
        titulo = re.match(r"#{3,6}\s+(.*)", l)
        if titulo:
            atual = None
            if secao != "Achados" and not re.match(r"A\d+\b", titulo.group(1)):
                continue
            m = RE_TITULO.match(l) if secao == "Achados" else None
            campos = re.split(r"\s+·\s+", m.group(2), maxsplit=2) if m else []   # veredito · [tipo ·] força
            sem_tipo = len(campos) > 1 and campos[1].startswith(FORCAS)
            if not m or (tema != "NBC" if sem_tipo else len(campos) != 3):
                prob.append("título de achado fora da forma: " + l.strip()[:80])
                continue
            atual = {"id": m.group(1), "tipo": None if sem_tipo else campos[1], "leituras": False, "decisao": None}
            achados.append(atual)
            continue
        d = RE_DECISAO.match(l)
        if d:
            if atual is None or atual["decisao"] is not None:
                prob.append("linha **Decisão:** que não pertence a um achado")
            else:
                atual["decisao"] = ler_decisao(d.group(1))
        elif atual is not None and RE_LEITURA.match(l):
            atual["leituras"] = True
    if not tem_secao:
        prob.append("sem a seção ## Achados")
    if resultado == "REVISADO" and not tem_vereditos:   # a última seção: sem ela, o relatório foi cortado
        prob.append("REVISADO sem a seção ## Vereditos por AT")
    return achados, prob


def quando_valido(v: str) -> bool:
    """Data e hora em UTC que existem: a forma sozinha aceitaria 2026-13-40T25:70Z."""
    if not RE_QUANDO.fullmatch(v):
        return False
    try:
        datetime.strptime(v[:-1], "%Y-%m-%dT%H:%M:%S" if len(v) == 20 else "%Y-%m-%dT%H:%M")
    except ValueError:
        return False
    return True


def falta_na_decisao(a: dict, antigo: bool) -> str | None:
    dec = a["decisao"]
    if dec is None or dec["decisao"] not in ("aplicar", "recusar", "adiar"):
        return "sem decisão"
    if vazio(dec["quem"]):
        return "sem quem decidiu"
    if not quando_valido(dec["quando"]):
        return "sem data e hora em UTC"
    if vazio(dec["motivo"]) and (dec["decisao"] == "recusar" or (dec["decisao"] == "adiar" and not antigo)):
        return "sem motivo"
    if dec["decisao"] == "aplicar" and a["leituras"] and vazio(dec["leitura"]):
        return "sem a leitura escolhida"
    return None


def abertos_do_relatorio(caminho: str, tema: str) -> list:
    """O que falta no relatório, em frases; lista vazia = todo achado decidido."""
    nome = os.path.basename(caminho)
    try:
        texto = ler(caminho)
    except (OSError, UnicodeDecodeError):
        return [f"o relatório {nome} não se lê"]
    achados, prob = ler_relatorio(texto, tema)
    if prob:
        return [f"o relatório {nome} está fora da forma: {'; '.join(prob)}"]
    # o relatório NBC anterior aos 3 tipos podia adiar sem motivo
    antigo = tema == "NBC" and not any(a["tipo"] for a in achados)
    faltas = [(a["id"], falta_na_decisao(a, antigo)) for a in achados]
    faltas = [f"{i} {f}" for i, f in faltas if f]
    return [f"{nome}: {len(faltas)} achado(s) — {', '.join(faltas)}"] if faltas else []


def falta_na_dispensa(motivo: str, nota: str) -> str | None:
    if vazio(motivo):
        return "dispensa sem motivo"
    m = RE_DATA.search(nota)
    nome = (nota[:m.start()] if m else re.sub(r"<data>|\{data\}", "", nota)).strip().rstrip(",·—-").strip()
    if vazio(nome):
        return "dispensa sem nome"
    try:
        a, mes, d = (m.group(1), m.group(2), m.group(3)) if m.group(1) else (m.group(6), m.group(5), m.group(4))
        date(int(a), int(mes), int(d))
    except (AttributeError, ValueError):
        return "dispensa sem data válida"
    return None


def falta_na_linha(valor: str, nota: str, esperado: str, existe: bool) -> str | None:
    m = re.match(r"(N\.A\.|dispensada)(?:\s*(?:—|-)\s*(.*))?$", valor)
    if m and m.group(1) == "N.A.":
        return "N.A. sem motivo" if vazio(m.group(2) or "") else None
    if m:
        return falta_na_dispensa(m.group(2) or "", nota)
    citado = re.match(r"`?(?:sdd/reviews/)?([^\s`/]+\.md)`?(?:\s|$)", valor)
    if not citado:
        return f"a linha diz '{valor or '(vazio)'}': a revisão não terminou"
    if citado.group(1) != esperado:
        return f"a linha cita {citado.group(1)}, e o relatório deste DEFINE é {esperado}"
    return None if existe else f"o relatório {esperado} não existe em sdd/reviews/"


def achar_raiz(define: str) -> str:
    p = os.path.dirname(os.path.abspath(define))
    while not os.path.isdir(os.path.join(p, "sdd")):
        pai = os.path.dirname(p)
        if pai == p:
            return os.path.dirname(os.path.abspath(define))
        p = pai
    return p


def main(argv: list) -> None:
    args, raiz = list(argv), None
    if "--raiz" in args:
        i = args.index("--raiz")
        if i + 1 >= len(args):
            uso("--raiz sem valor")
        raiz = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1 or args[0].startswith("-"):
        uso("informe um DEFINE")
    define = args[0]
    try:
        texto = ler(define)
    except (OSError, UnicodeDecodeError) as e:
        uso(f"não consegui ler o DEFINE: {e}")
    raiz = raiz or achar_raiz(define)
    feature = re.sub(r"^DEFINE_|\.md$", "", os.path.basename(define))
    contexto = linhas_do_contexto(texto)
    abertas, avisos = [], []
    for tema, comando in TEMAS:
        esperado = f"{tema}_REVIEW_{feature}.md"
        # na frente já arquivada, o relatório pode ter ido para a pasta do DEFINE
        candidatos = [os.path.join(raiz, "sdd", "reviews", esperado), os.path.join(os.path.dirname(define) or ".", esperado)]
        caminho = next((c for c in candidatos if os.path.exists(c)), None)
        abertos = abertos_do_relatorio(caminho, tema) if caminho else []
        if tema not in contexto:
            avisos.append(f"⚠️  revisão {tema}: o DEFINE não tem a linha; o gate segue. Peça {comando} {define}, ou dispense no "
                          f"## Technical Context: | **Revisão {tema}** | dispensada — <motivo> | <nome>, <data> |")
            avisos += [f"   atenção, há revisão {tema} sem fechar: {x}" for x in abertos]
            continue
        valor, nota = contexto[tema]
        falta = falta_na_linha(valor, nota, esperado, caminho is not None)
        motivos = abertos + ([falta] if falta else [])
        if motivos:
            abertas.append((tema, comando, motivos))
    for a in avisos:
        print(a)
    if not abertas:
        sair(0, "REVISÕES FECHADAS" if contexto else "DEFINE SEM AS LINHAS DE REVISÃO")
    linhas = []
    for tema, comando, motivos in abertas:
        linhas.append(f"🛑 revisão {tema} aberta — " + "; ".join(motivos))
    comandos = " ou ".join(c for _, c, _ in abertas)
    linhas += [
        f"   1. Decida cada achado (aplicar, recusar ou adiar) com {comandos}; se a revisão não rodou, peça numa sessão nova:",
        f"      \"rode só o passo 14 do sdd-define sobre {define}\".",
        "   2. Ou dispense a revisão, na tabela do ## Technical Context: dispensada — <motivo> | <nome>, <data>.",
        "      A dispensa não vale com relatório que tem achado sem decisão: decida-os, ou apague antes o relatório descartado.",
    ]
    sair(5, "REVISÃO ABERTA", linhas)


if __name__ == "__main__":
    # no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n: saída em UTF-8 e \n, sempre
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    main(sys.argv[1:])
