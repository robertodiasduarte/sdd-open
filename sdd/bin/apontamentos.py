"""apontamentos.py — o molde dos apontamentos de uma frente (sdd/apontamentos/<ID>.md), num lugar só (F62 s4).

Lido pelo gravador (roadmap-gravar.sh apontamento) e pelo leitor (roadmap.sh investigacoes e ficha --prompt), que o
importam da própria pasta: dois leitores do mesmo molde descolariam. Só Python 3.9 stdlib, sem rede, sem git e sem
escrever nada; quem sabe da branch padrão é quem chama.

Linha: "- <caminho do alvo> · <frase>", uma por alvo, na ordem em que entraram. O alvo é o caminho, no repositório, de uma
investigação (sdd/investigacoes/<ID2>.md ou sdd/investigacoes/<ID2>/<nome>.md) ou de um anexo (sdd/anexos/<ID2>/<arquivo>)
de outra frente. Gravar de novo o mesmo alvo troca a frase no lugar; retirar tira a linha (o git guarda o que havia).
Desenho: DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s4 (Decisions 1, 2 e 4).
"""
from __future__ import annotations

import re

PASTA = "sdd/apontamentos"
INVESTIGACOES = "sdd/investigacoes"
COMENTARIO = "<!-- Gravado só pelo gravador (roadmap-gravar.sh apontamento); uma linha por alvo. -->"
NOME = r"[a-z0-9-]{1,60}"
ALVO = re.compile(r"^sdd/(?:investigacoes/([A-Za-z0-9_]+)(?:/(" + NOME + r"))?\.md"
                  r"|anexos/([A-Za-z0-9_]+)/" + NOME + r"\.(?:md|txt|csv|json|yaml|yml))$")
EXTRA = re.compile(r"^sdd/investigacoes/([A-Za-z0-9_]+)/(" + NOME + r")\.md$")
LINHA = re.compile(r"^- (\S+) · (\S.*)$")
CONFERIDO = re.compile(r"^\**\s*Conferido em\s*:?\s*\**\s*:?\s*([0-9]{4}-[0-9]{2}-[0-9]{2})\b")
TETO_TEXTO = 300
MARCA = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


class Apontamento:
    """Uma linha lida: o caminho do alvo, a frase, o nº da linha e a linha como está no arquivo."""

    def __init__(self, alvo: str, texto: str, linha: int, bruta: str) -> None:
        self.alvo, self.texto, self.linha, self.bruta = alvo, texto, linha, bruta


def frente_do_alvo(caminho: str) -> str | None:
    """O <ID2> da frente dona do alvo, ou None quando o caminho não é uma das 3 formas."""
    m = ALVO.match(caminho)
    return (m.group(1) or m.group(3)) if m else None


def e_investigacao(caminho: str) -> bool:
    return caminho.startswith(INVESTIGACOES + "/")


def montar(alvo: str, texto: str) -> str:
    return "- %s · %s" % (alvo, texto)


def data_conferida(texto: str) -> str | None:
    """A data do "Conferido em: AAAA-MM-DD" do cabeçalho (antes do 1º título "## "), ou None. Fora de cerca de código."""
    aberta = None   # revisão do código, rodada 2, R3: a cerca fecha só com o mesmo caractere, igual ou maior, sem texto
    for l in texto.splitlines():
        s = l.strip()
        m = MARCA.match(l)
        if aberta is None and m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            aberta = m.group(1)
            continue
        if aberta is not None:
            if m and m.group(1)[0] == aberta[0] and len(m.group(1)) >= len(aberta) and not m.group(2).strip():
                aberta = None
            continue
        if s.startswith("## "):
            return None
        m = CONFERIDO.match(s)
        if m:
            return m.group(1)
    return None


def _linhas(texto: str) -> tuple[list[str], str]:
    """(as linhas, cada uma com o próprio fim de linha; o fim de linha de uma linha nova, o que o arquivo mais usa).
    A linha que não muda volta byte a byte, como no fatias.py."""
    ls = re.findall(r"[^\n]*\n|[^\n]+$", texto)
    crlf = texto.count("\r\n")
    return ls, "\r\n" if crlf > texto.count("\n") - crlf else "\n"


def _juntar(ls: list[str], eol: str) -> str:
    return "".join(l if l.endswith("\n") or i == len(ls) - 1 else l + eol for i, l in enumerate(ls))


def ler(texto: str) -> tuple[list[Apontamento], list[tuple[int, str]]]:
    """(apontamentos na ordem do arquivo, erros [(linha, motivo)]). O título, comentário de uma linha e linha em branco
    passam; qualquer outra linha fora do molde é erro, como o alvo fora das 3 formas e o alvo repetido."""
    lidos: list[Apontamento] = []
    erros: list[tuple[int, str]] = []
    vistos: dict[str, int] = {}
    for i, l in enumerate(_linhas(texto)[0], 1):
        l = l.rstrip()
        if not l.strip() or l.startswith("# ") or (l.startswith("<!--") and l.endswith("-->")):
            continue
        m = LINHA.match(l)
        if not m or frente_do_alvo(m.group(1)) is None:
            erros.append((i, "fora do molde (- <caminho do alvo> · <frase>)"))
            continue
        alvo = m.group(1)
        if recusa_texto(m.group(2).strip()):   # revisão do código, rodada 2, R2: o teto vale também na leitura
            erros.append((i, "a frase passa do teto de %d caracteres" % TETO_TEXTO))
            continue
        if alvo in vistos:
            erros.append((i, "o alvo %s repete o da linha %d" % (alvo, vistos[alvo])))
            continue
        vistos[alvo] = i
        lidos.append(Apontamento(alvo, m.group(2).strip(), i, l))
    return lidos, erros


def recusa_texto(texto: str) -> str | None:
    if not texto:
        return "a frase do apontamento está vazia"
    if len(texto) > TETO_TEXTO:
        return "a frase do apontamento tem %d caracteres, acima do teto de %d" % (len(texto), TETO_TEXTO)
    return None


def _indice(ls: list[str], alvo: str) -> int | None:
    for i, l in enumerate(ls):
        m = LINHA.match(l.rstrip())
        if m and m.group(1) == alvo:
            return i
    return None


def gravar(antigo: str | None, fid: str, alvo: str, texto: str) -> str:
    """O arquivo com a linha do alvo: trocada no lugar, se já está; senão, depois do último apontamento. Sem o arquivo,
    nasce com o cabeçalho. As outras linhas ficam como estão."""
    linha = montar(alvo, texto)
    if antigo is None:
        return "# Apontamentos da frente %s\n\n%s\n\n%s\n" % (fid, COMENTARIO, linha)
    ls, eol = _linhas(antigo)
    i = _indice(ls, alvo)
    if i is not None:
        ls[i] = linha + ls[i][len(ls[i].rstrip("\r\n")):]
        return _juntar(ls, eol)
    ultimos = [j for j, l in enumerate(ls) if LINHA.match(l.rstrip())]
    if ultimos:
        ls.insert(ultimos[-1] + 1, linha + eol)
    else:
        while ls and not ls[-1].strip():
            ls.pop()
        ls += [eol, linha + eol] if ls else [linha + eol]
    return _juntar(ls, eol)


def retirar(antigo: str, alvo: str) -> str | None:
    """O arquivo sem a linha do alvo, ou None quando ela não está. O arquivo que fica só com o cabeçalho continua."""
    ls, eol = _linhas(antigo)
    i = _indice(ls, alvo)
    if i is None:
        return None
    del ls[i]
    return _juntar(ls, eol)
