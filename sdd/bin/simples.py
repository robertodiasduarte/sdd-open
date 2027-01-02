"""simples.py — o texto em palavras simples que o cartão de retomada mostra: a regra e os lugares dele, num lugar só (F78 s2).

Uso: python3 sdd/bin/simples.py define <DEFINE.md>
  Confere a frase "> **Em palavras simples:** …" da citação do topo do DEFINE: preenchida e até 160 caracteres.
  0 certa, ou DEFINE sem o campo (um de antes da F78 s2: só ⚠️) · 2 REPROVOU (vazia, com o texto do molde ou longa; diz a
  linha) · 64 ERRO DE USO

Importado, da própria pasta, pelo cartao.sh, pelo design-lint.py e pelo roadmap-gravar.sh: quem corta e quem confere usam o
mesmo teto, e um texto aprovado nunca sai cortado. A máquina confere presença e tamanho; se o texto é claro, só uma pessoa
diz. Só Python 3.9 stdlib, sem rede, sem git e sem escrever nada.
Desenho: DESIGN_CARTAO_RETOMADA_s2 (Decisions 1, 5 e 6).
"""
from __future__ import annotations

import re
import sys

TETO = 160   # caracteres de cada texto do projeto no cartão: cabe na tela
SECAO = "Tarefas em palavras simples"
COLUNAS = ("#", "O que muda", "Pronto quando")
# As formas do rótulo na citação do topo (INV-005). Lidas: "> **Em palavras simples:** x", "> **Em palavras simples**: x",
# com espaço antes dos dois-pontos, sem espaço depois do ">", com até 3 espaços antes dele e em qualquer caixa. Não são o
# campo: sem negrito, fora da citação, sem dois-pontos ou com outras palavras no rótulo.
ROTULO = re.compile(r"^ {0,3}>\s*\*\*Em palavras simples(?:\s*:\s*\*\*|\s*\*\*\s*:)[ \t]*(.*)$", re.I)
CITACAO = re.compile(r"^ {0,3}>(.*)$")
OUTRO_BLOCO = re.compile(r"^ {0,3}(#|\||[-*+]\s|[0-9]+[.)]\s|(-\s*){3,}$)")   # sem ">", só texto corrido continua a citação
OUTRO_ROTULO = re.compile(r"^\*\*[^*]+(?::\s*\*\*|\*\*\s*:)")   # "**Nome:** …" ou "**Nome**: …"; só negrito é texto
VAZIO = re.compile(r"^[\s`*_–—-]*$")
MOLDE = re.compile(r"\{[^{}]*\}")   # em qualquer ponto: "Entregar {o que muda}." é molde pela metade
CERCA = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def junta(texto: str) -> str:
    return " ".join((texto or "").split())


def tem_conteudo(texto: str) -> bool:
    """Há texto de verdade (nem vazio, nem o do molde)? Longo também conta: o cartão o corta."""
    t = junta(texto)
    return not VAZIO.match(t) and not MOLDE.search(t)


def recusa(texto: str) -> str | None:
    """O motivo de o texto não servir ("está vazio", …), ou None."""
    t = junta(texto)
    if VAZIO.match(t):
        return "está vazio"
    if MOLDE.search(t):
        return "ainda tem o texto do molde"
    if len(t) > TETO:
        return "tem %d caracteres, acima do teto de %d" % (len(t), TETO)
    return None


def sem_cerca(texto: str) -> list[str]:
    """As linhas do texto, com as de bloco cercado e de comentário trocadas por vazias (a numeração não muda)."""
    saida, cerca, comentario = [], None, False
    for l in (texto or "").replace("\r\n", "\n").split("\n"):
        if comentario:
            comentario, l = "-->" not in l, ""
        elif cerca:
            if re.match(r"^ {0,3}%s%s*[ \t]*$" % (re.escape(cerca), re.escape(cerca[0])), l):
                cerca = None
            l = ""
        else:
            m = CERCA.match(l)
            if m and not (m.group(1)[0] == "`" and "`" in l[m.end():]):
                cerca, l = m.group(1), ""
            elif l.lstrip().startswith("<!--"):
                comentario, l = "-->" not in l, ""
        saida.append(l)
    return saida


def paragrafo(corpo: str) -> str:
    """O 1º parágrafo com conteúdo, numa linha; o texto do molde ({…}) não conta."""
    for p in re.split(r"\n[ \t]*\n", corpo.replace("\r\n", "\n")):
        p = " ".join(re.sub(r"^[ \t]*>[ \t]?", "", l) for l in p.splitlines()).strip()
        if p and not p.startswith("{") and p.strip("-"):
            return p
    return ""


def corpo_da_secao(texto: str, titulo: str) -> str:
    """O corpo da seção (## ou ###) cujo título começa por `titulo`, sem comentários."""
    texto = re.sub(r"<!--.*?-->", "", texto.replace("\r\n", "\n"), flags=re.S)
    m = re.search(r"(?m)^##+[ \t]+%s[^\n]*\n(.*?)(?=^#|\Z)" % re.escape(titulo), texto, re.S)
    return m.group(1) if m else ""


def frase_do_define(texto: str) -> tuple[int, str] | None:
    """(nº da linha, frase) do campo "Em palavras simples" da citação antes da 1ª seção, ou None sem o campo. A frase vai
    até a linha ">" vazia, um novo rótulo em negrito ou o fim da citação."""
    linhas = sem_cerca(texto)
    for i, l in enumerate(linhas):
        if l.startswith("## "):
            return None
        m = ROTULO.match(l)
        if not m:
            continue
        partes = [m.group(1)]
        for s in linhas[i + 1:]:
            m = CITACAO.match(s)
            resto = (m.group(1) if m else "" if OUTRO_BLOCO.match(s) else s).strip()
            if not resto or OUTRO_ROTULO.match(resto):
                break
            partes.append(resto)
        return i + 1, junta(" ".join(partes))
    return None


def tarefas(texto: str) -> tuple[dict[int, tuple[str, str]], list[str]] | None:
    """({#: (o que muda, pronto quando)}, erros de forma) da seção "## Tarefas em palavras simples" do DESIGN, ou None sem a
    seção."""
    linhas = sem_cerca(texto)
    inicio = next((i for i, l in enumerate(linhas) if l.strip() == "## " + SECAO), None)
    if inicio is None:
        return None
    achadas, erros, cab = {}, [], None
    for l in linhas[inicio + 1:]:
        if l.startswith("## "):
            break
        if not l.lstrip().startswith("|"):
            if cab:
                break   # só a 1ª tabela
            continue
        c = [x.strip().replace("\\|", "|") for x in re.split(r"(?<!\\)\|", re.sub(r"^\||(?<!\\)\|$", "", l.strip()))]
        if cab is None:
            if [x.strip("*` ") for x in c[:3]] != list(COLUNAS):
                break
            cab = c
            continue
        if all(re.match(r"^:?-+:?$", x) for x in c):
            continue
        numero = c[0].strip("*` ")
        if not numero.isdecimal():
            erros.append("linha com # que não é número: '%s'" % junta(l)[:60])
        elif int(numero) in achadas:
            erros.append("o # %s aparece mais de uma vez" % numero)
        else:
            achadas[int(numero)] = (c[1] if len(c) > 1 else "", c[2] if len(c) > 2 else "")
    if not achadas and not erros:
        erros.append("sem linha de tabela com as colunas %s" % ", ".join(COLUNAS))
    return achadas, erros


def conferir_tarefas(texto: str, numeros: set[int]) -> list[str] | None:
    """Os erros da seção contra os # do File Manifest; [] certa, None sem a seção."""
    lido = tarefas(texto)
    if lido is None:
        return None
    achadas, erros = lido
    if achadas:
        faltam, sobram = sorted(numeros - set(achadas)), sorted(set(achadas) - numeros)
        if faltam:
            erros.append("falta a tarefa %s do File Manifest" % ", ".join(map(str, faltam)))
        if sobram:
            erros.append("a tarefa %s não existe no File Manifest" % ", ".join(map(str, sobram)))
    for n, textos in sorted(achadas.items()):
        for coluna, t in zip(COLUNAS[1:], textos):
            motivo = recusa(t)
            if motivo:
                erros.append("tarefa %d, \"%s\" %s" % (n, coluna, motivo))
    return erros


def main(argv: list[str]) -> int:
    def fim(codigo: int, palavra: str, causa: str, seta: str | None = None) -> int:
        sys.stdout.flush()
        canal = sys.stdout if codigo == 0 else sys.stderr
        print(causa, file=canal)
        print("RESULTADO: " + palavra, file=canal)
        if seta:
            print("→ " + seta, file=canal)
        return codigo

    if len(argv) == 2 and argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    if len(argv) != 3 or argv[1] != "define":
        return fim(64, "ERRO DE USO", "🛑 simples: o uso é simples.py define <DEFINE.md>", "-h mostra a ajuda.")
    try:
        with open(argv[2], encoding="utf-8-sig") as h:
            texto = h.read()
    except (OSError, UnicodeDecodeError) as e:
        return fim(64, "ERRO DE USO", "🛑 simples: não consegui ler %s (%s)" % (argv[2], e.__class__.__name__),
                   "confira o caminho e salve o arquivo em UTF-8.")
    achada = frase_do_define(texto)
    if achada is None:
        return fim(0, "OK", "⚠️ %s: sem a frase \"Em palavras simples\" no topo; o cartão de retomada mostra o texto "
                            "técnico; não reprova" % argv[2])
    motivo = recusa(achada[1])
    if motivo:
        return fim(2, "REPROVOU", "🛑 %s, linha %d: a frase \"Em palavras simples\" %s" % (argv[2], achada[0], motivo),
                   "diga numa frase de até %d caracteres o que muda para a pessoa, sem nome de arquivo nem termo do método."
                   % TETO)
    return fim(0, "OK", "✅ %s: frase em palavras simples conferida" % argv[2])


if __name__ == "__main__":
    # LM-015: UTF-8 e "\n" também no Windows
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv))
