"""fatias.py — o molde das fatias planejadas de uma frente (sdd/fatias/<ID>.md), num lugar só (F62 s3).

Lido pelo gravador (roadmap-gravar.sh fatia) e pelo leitor (roadmap.sh fatias, estado e ficha --prompt), que o
importam da própria pasta: dois leitores do mesmo molde descolariam. Só Python 3.9 stdlib, sem rede, sem git e sem
escrever nada; quem sabe dos ledgers e dos documentos é quem chama.

Linha: "- s<m> · <nome> · <o que entrega>[ · em palavras simples: <texto>][ · depois de s<j>][ · descartada AAAA-MM-DD:
<motivo>]". A ordem das linhas é a ordem planejada. O texto em palavras simples (F78 s2) é o que o cartão de retomada mostra;
a linha de antes, sem ele, continua válida, e um leitor antigo o lê como parte do que entrega. Quem confere o tamanho dele é
o simples.py, no gravador. O estado (planejada, em construção, publicada) não se escreve: o leitor o deriva do disco; só
"descartada" é escrita, e a linha nunca sai do arquivo.
Desenho: DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s3 (Decisions 1 a 4).
"""
from __future__ import annotations

import re

PASTA = "sdd/fatias"
COMENTARIO = "<!-- Gravado só pelo gravador (roadmap-gravar.sh fatia); a ordem das linhas é a ordem planejada. -->"
LINHA = re.compile(r"^- s([1-9][0-9]*) · ([^·\n]*[^·\s]) · (\S.*)$")
DESCARTE = re.compile(r"^(.*?\S) · descartada ([0-9]{4}-[0-9]{2}-[0-9]{2}): (\S.*)$")
DEPENDE = re.compile(r"^(.*\S) · depois de s([1-9][0-9]*)$")
# As formas do campo (INV-005): o gravador escreve " · em palavras simples: <texto>"; à mão, valem também outra caixa e
# mais espaços depois dos dois-pontos. Vazio, com "·" no texto ou sem os dois-pontos não é o campo: fica no que entrega.
SIMPLES = re.compile(r"^(.*?\S) · em palavras simples:\s*([^·\s][^·]*)$", re.I)
FIM_PROIBIDO = re.compile(r"·\s*(depois\s+de\s+s[0-9]+\s*$|descartada\b|em\s+palavras\s+simples\s*:)", re.I)
CODIGO = re.compile(r"^s([1-9][0-9]*)$")
TETO_NOME = 80
TETO_ENTREGA = 300
TETO_MOTIVO = 200


class Fatia:
    """Uma linha lida: código (int), nome, entrega, depende (int ou None), descarte ((data, motivo) ou None), simples (o
    texto em palavras simples, ou None)."""

    def __init__(self, m: int, nome: str, entrega: str, depende: int | None, descarte: tuple[str, str] | None,
                 linha: int, bruta: str, simples: str | None = None) -> None:
        self.m, self.nome, self.entrega, self.depende, self.descarte = m, nome, entrega, depende, descarte
        self.linha, self.bruta, self.simples = linha, bruta, simples


def montar(m: int, nome: str, entrega: str, depende: int | None = None,
           descarte: tuple[str, str] | None = None, simples: str | None = None) -> str:
    linha = "- s%d · %s · %s" % (m, nome, entrega)
    if simples is not None:
        linha += " · em palavras simples: %s" % simples
    if depende is not None:
        linha += " · depois de s%d" % depende
    if descarte is not None:
        linha += " · descartada %s: %s" % descarte
    return linha


def _linhas(texto: str) -> tuple[list[str], str]:
    """(as linhas, cada uma com o próprio fim de linha; o fim de linha de uma linha nova, o que o arquivo mais usa).
    A linha que não muda volta byte a byte, também num arquivo com CRLF e LF misturados (revisão do código, rodada 3)."""
    ls = re.findall(r"[^\n]*\n|[^\n]+$", texto)
    crlf = texto.count("\r\n")
    return ls, "\r\n" if crlf > texto.count("\n") - crlf else "\n"


def _fim(l: str) -> str:
    return l[len(l.rstrip("\r\n")):]


def _ciclo(fatias: list[Fatia]) -> dict[int, int]:
    """{código: nº da linha} das fatias que estão num ciclo de dependência entre linhas do arquivo."""
    dep = {f.m: f.depende for f in fatias}
    linha = {f.m: f.linha for f in fatias}
    presos: dict[int, int] = {}
    for f in fatias:
        visto, atual = [], f.m
        while atual is not None and atual in dep and atual not in visto:
            visto.append(atual)
            atual = dep[atual]
        if atual is not None and atual in visto and atual == f.m:
            presos[f.m] = linha[f.m]
    return presos


def ler(texto: str) -> tuple[list[Fatia], list[tuple[int, str]]]:
    """(fatias na ordem do arquivo, erros [(linha, motivo)]). O título, comentário de uma linha e linha em branco
    passam; qualquer outra linha fora do molde é erro. Confere: código repetido, dependência da própria linha e ciclo
    entre linhas do arquivo. A dependência de um código que não está no arquivo não é erro aqui (pode ser uma fatia
    publicada, que o arquivo não vê): quem chama confere."""
    fatias: list[Fatia] = []
    erros: list[tuple[int, str]] = []
    vistos: dict[int, int] = {}
    for i, l in enumerate(_linhas(texto)[0], 1):
        l = l.rstrip()
        if not l.strip() or l.startswith("# ") or (l.startswith("<!--") and l.endswith("-->")):
            continue
        m = LINHA.match(l)
        if not m:
            erros.append((i, "fora do molde (- s<m> · <nome> · <o que entrega>)"))
            continue
        n, nome, resto = int(m.group(1)), m.group(2).strip(), m.group(3)
        descarte = depende = None
        d = DESCARTE.match(resto)
        if d:
            resto, descarte = d.group(1), (d.group(2), d.group(3).strip())
        p = DEPENDE.match(resto)
        if p:
            resto, depende = p.group(1), int(p.group(2))
        s = SIMPLES.match(resto)
        simples = s.group(2).strip() if s else None
        if s:
            resto = s.group(1)
        if n in vistos:
            erros.append((i, "o código s%d repete o da linha %d" % (n, vistos[n])))
            continue
        if depende == n:
            erros.append((i, "s%d depende dela mesma" % n))
            continue
        vistos[n] = i
        fatias.append(Fatia(n, nome, resto.strip(), depende, descarte, i, l, simples))
    for n, i in sorted(_ciclo(fatias).items(), key=lambda x: x[1]):
        erros.append((i, "s%d está num ciclo de dependência" % n))
    return fatias, erros


def proximo(ocupados: set[int]) -> int:
    return max(ocupados or {0}) + 1


def recusa_nome(nome: str) -> str | None:
    if not nome:
        return "o nome da fatia está vazio"
    if len(nome) > TETO_NOME:
        return "o nome da fatia tem %d caracteres, acima do teto de %d" % (len(nome), TETO_NOME)
    if "·" in nome:
        return "o nome da fatia tem \"·\", que separa os campos da linha"
    return None


def recusa_entrega(entrega: str) -> str | None:
    if not entrega:
        return "o \"o que entrega\" está vazio"
    if len(entrega) > TETO_ENTREGA:
        return "o \"o que entrega\" tem %d caracteres, acima do teto de %d" % (len(entrega), TETO_ENTREGA)
    if FIM_PROIBIDO.search(entrega):
        return ("o \"o que entrega\" tem \"· depois de s<j>\", \"· em palavras simples:\" ou \"· descartada\", que o leitor "
                "tomaria por outro campo da linha")
    return None


def recusa_motivo(motivo: str) -> str | None:
    if not motivo:
        return "o motivo do descarte está vazio"
    if len(motivo) > TETO_MOTIVO:
        return "o motivo tem %d caracteres, acima do teto de %d" % (len(motivo), TETO_MOTIVO)
    return None


def _juntar(ls: list[str], eol: str) -> str:
    """Só a linha que deixou de ser a última ganha o fim de linha que faltava; a última fica como está (revisão do
    código, rodada 4, R1)."""
    return "".join(l if l.endswith("\n") or i == len(ls) - 1 else l + eol for i, l in enumerate(ls))


def _indices(ls: list[str]) -> dict[int, int]:
    """{código: índice na lista de linhas} das linhas de fatia (as fora do molde não entram)."""
    idx = {}
    for i, l in enumerate(ls):
        m = LINHA.match(l.rstrip())
        if m and int(m.group(1)) not in idx:
            idx[int(m.group(1))] = i
    return idx


def incluir(antigo: str | None, fid: str, linha: str, antes_de: int | None = None) -> str:
    """O arquivo depois de incluir a linha: no fim das fatias, ou antes da linha s<antes_de>. Sem o arquivo, nasce com
    o cabeçalho. As outras linhas ficam como estão."""
    if antigo is None:
        return "# Fatias da frente %s\n\n%s\n\n%s\n" % (fid, COMENTARIO, linha)
    ls, eol = _linhas(antigo)
    idx = _indices(ls)
    linha += eol
    if antes_de is not None:
        ls.insert(idx[antes_de], linha)
    elif idx:
        ls.insert(max(idx.values()) + 1, linha)
    else:
        while ls and not ls[-1].strip():
            ls.pop()
        ls += ["", linha] if ls else [linha]
    return _juntar(ls, eol)


def trocar(antigo: str, m: int, linha: str) -> str:
    """O arquivo com a linha s<m> trocada no lugar; as outras ficam como estão."""
    ls, eol = _linhas(antigo)
    i = _indices(ls)[m]
    ls[i] = linha + _fim(ls[i])
    return _juntar(ls, eol)


def mover(antigo: str, m: int, antes_de: int | None) -> str:
    """O arquivo com a linha s<m> logo antes da s<antes_de>, ou depois da última fatia (antes_de None)."""
    ls, eol = _linhas(antigo)
    linha = ls.pop(_indices(ls)[m])
    idx = _indices(ls)
    ls.insert(idx[antes_de] if antes_de is not None else max(idx.values() or [len(ls) - 1]) + 1, linha)
    return _juntar(ls, eol)
