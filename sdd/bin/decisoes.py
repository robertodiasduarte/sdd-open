"""decisoes.py — o molde das decisões datadas de uma frente (sdd/decisoes/<ID>.md), num lugar só (F62 s2).

Lido pelo gravador (roadmap-gravar.sh decisao) e pelo leitor (roadmap.sh decisoes e ficha --prompt), que o importam
da própria pasta: dois leitores do mesmo molde descolariam. Só Python 3.9 stdlib, sem rede e sem escrever nada.

Linha: "- DEC-<n> · AAAA-MM-DD · <estado> · <texto>[ · substitui DEC-<m>]", com <estado> = "decidida por <quem>",
"proposta por <quem>" ou "proposta". O arquivo só cresce: uma decisão vale enquanto nenhuma linha a substitui.
Desenho: DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2 (Decisions 2, 3 e 6).
"""
from __future__ import annotations

import re

PASTA = "sdd/decisoes"
COMENTARIO = "<!-- Gravado só pelo gravador (roadmap-gravar.sh decisao); só por acréscimo: nunca edite uma linha. -->"
LINHA = re.compile(r"^- DEC-([1-9][0-9]*) · ([0-9]{4}-[0-9]{2}-[0-9]{2}) · "
                   r"(decidida por [^·\s][^·\n]*?|proposta por [^·\s][^·\n]*?|proposta) · (.+)$")
SUBST = re.compile(r"^(.*\S) · substitui DEC-([1-9][0-9]*)$")
FIM_PROIBIDO = re.compile(r"·\s*substitui\s+DEC-[0-9]+\s*$", re.I)
CODIGO = re.compile(r"^DEC-([1-9][0-9]*)$")
TETO_TEXTO = 500
TETO_QUEM = 60


class Decisao:
    """Uma linha lida: código (int), data, estado ("decidida" ou "proposta"), quem (ou None), texto, substitui."""

    def __init__(self, n: int, data: str, estado: str, quem: str | None, texto: str, substitui: int | None,
                 linha: int, bruta: str) -> None:
        self.n, self.data, self.estado, self.quem = n, data, estado, quem
        self.texto, self.substitui, self.linha, self.bruta = texto, substitui, linha, bruta

    def sem_substitui(self) -> str:
        """A linha como está no arquivo, sem o " · substitui DEC-<m>" do fim (é o que o Prompt de início mostra)."""
        return "- DEC-%d · %s · %s · %s" % (self.n, self.data, rotulo(self.estado, self.quem), self.texto)


def rotulo(estado: str, quem: str | None) -> str:
    return "%s por %s" % (estado, quem) if quem else estado


def ler(texto: str) -> tuple[list[Decisao], list[tuple[int, str]]]:
    """(decisões na ordem do arquivo, erros [(linha, motivo)]). O título, comentário de uma linha e linha em branco
    passam; qualquer outra linha fora do molde é erro."""
    decisoes: list[Decisao] = []
    erros: list[tuple[int, str]] = []
    vistos: dict[int, int] = {}
    substituidos: dict[int, int] = {}
    for i, bruta in enumerate(texto.replace("\r\n", "\n").split("\n"), 1):
        l = bruta.rstrip()
        if not l.strip() or l.startswith("# ") or (l.startswith("<!--") and l.endswith("-->")):
            continue
        m = LINHA.match(l)
        if not m:
            erros.append((i, "fora do molde (- DEC-<n> · AAAA-MM-DD · <estado> · <texto>)"))
            continue
        n, data, estado_txt, resto = int(m.group(1)), m.group(2), m.group(3).strip(), m.group(4)
        estado, _, quem = estado_txt.partition(" por ")
        if estado == "decidida" and not quem.strip():
            erros.append((i, "decidida sem quem decidiu"))
            continue
        alvo = None
        s = SUBST.match(resto)
        if s:
            resto, alvo = s.group(1), int(s.group(2))
        if n in vistos:
            erros.append((i, "o código DEC-%d repete o da linha %d" % (n, vistos[n])))
            continue
        if alvo is not None:
            if alvo not in vistos:
                erros.append((i, "substitui DEC-%d, que não existe antes desta linha" % alvo))
                continue
            if alvo in substituidos:
                erros.append((i, "DEC-%d já foi substituída na linha %d" % (alvo, substituidos[alvo])))
                continue
            substituidos[alvo] = i
        vistos[n] = i
        decisoes.append(Decisao(n, data, estado, quem.strip() or None, resto, alvo, i, l))
    return decisoes, erros


def vale(decisoes: list[Decisao]) -> dict[int, int | None]:
    """{código: None se vale, ou o código da linha que o substitui}."""
    estado: dict[int, int | None] = {d.n: None for d in decisoes}
    for d in decisoes:
        if d.substitui is not None:
            estado[d.substitui] = d.n
    return estado


def proximo(decisoes: list[Decisao]) -> int:
    return max([d.n for d in decisoes] or [0]) + 1


def nova_linha(n: int, data: str, estado: str, quem: str | None, texto: str, substitui: int | None) -> str:
    linha = "- DEC-%d · %s · %s · %s" % (n, data, rotulo(estado, quem), texto)
    return linha + (" · substitui DEC-%d" % substitui if substitui is not None else "")


def juntar(antigo: str | None, linha: str, fid: str) -> str:
    """O arquivo novo: o antigo byte a byte (com a quebra final garantida) mais a linha; sem o antigo, o cabeçalho."""
    if antigo is None:
        antigo = "# Decisões da frente %s\n\n%s\n\n" % (fid, COMENTARIO)
    elif antigo and not antigo.endswith("\n"):
        antigo += "\n"
    return antigo + linha + "\n"
