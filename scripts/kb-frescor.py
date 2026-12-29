#!/usr/bin/env python3
"""kb-frescor.py — antes de publicar uma base, confere se o que ainda pode mudar foi checado há poucos dias.

Ferramenta do mantenedor do SDD Open; não é instalada no projeto do aluno. Lê só arquivos da base, sem rede.

Uso:
  kb-frescor.py <base> --dias N [--hoje AAAA-MM-DD]
      Lê a tabela da seção "O que ainda pode mudar" do index.md (Assunto | Conferido em | Quem conferiu | Fonte
      consultada | Resultado) e reprova o registro com campo vazio, data impossível, futura ou com mais de N dias, sem
      nome e sobrenome de pessoa, sem endereço da fonte, com resultado fora da forma ("sem mudança…" ou "mudou: o quê"),
      sem a entrada `lint` da mesma data no log.md com o assunto, ou sem uma linha, em entrada `lint` dessa data em
      diante, com o assunto e a pessoa. Reprova também a ficha com `reconferir_em` vencido, ausente ou ilegível.
      Exit 0 = pode publicar · 1 = reprovado, uma linha por problema · 64 = uso.

O script prova que o registro está completo, não que a pessoa abriu a fonte. Python >= 3.9, só a biblioteca padrão.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

EXIT_OK, EXIT_REPROVADO, EXIT_USO = 0, 1, 64
SECAO = "O que ainda pode mudar"
COLUNAS = ("assunto", "quando", "quem", "fonte", "resultado")
VAZIOS = ("", "-", "–", "—", "pendente")
RE_MARCADOR = re.compile(r"\b(pendente|confirmar|definir|preencher|conferir|conferid[oa]s?|conferência|equipe|"
                         r"ninguém|não|sem)\b", re.I)
RE_NOME = re.compile(r"[^\W\d_][\w'’.-]*(\s+[^\W\d_][\w'’.-]*)+")  # ao menos duas palavras: nome e sobrenome
RE_DATA = re.compile(r"\d{4}-\d{2}-\d{2}")
RE_IA = re.compile(r"\b(ia|ai|agente|claude|codex|chatgpt|gpt|gemini|copilot|llm)\b", re.I)
RE_URL = re.compile(r"https://[^\s/|)]+\.[^\s|)]+")
RE_RESULTADO = re.compile(r"sem mudança(?![\w])|mudou:\s*\S", re.I)
RE_ENTRADA = re.compile(r"(?m)^## \[(\d{4}-\d{2}-\d{2})\][ \t]*(\w+)")
RE_RECONFERIR = re.compile(r"(?m)^reconferir_em:[ \t]*(.*?)[ \t]*$")


def data_real(texto: str) -> dt.date | None:
    if not RE_DATA.fullmatch(texto):
        return None
    try:
        return dt.date.fromisoformat(texto)
    except ValueError:
        return None


def e_pessoa(quem: str) -> bool:
    """Se o texto pode ser o nome e o sobrenome de uma pessoa: nem marcador de pendência, nem agente de IA."""
    return bool(RE_NOME.fullmatch(quem)) and not RE_MARCADOR.search(quem) and not RE_IA.search(quem)


def registros(index: str) -> tuple[list[dict[str, str]], list[str]]:
    """As linhas da tabela da seção e os problemas de forma dela."""
    m = re.search(rf"(?ms)^## {re.escape(SECAO)}[ \t]*$(.*?)(?=^## |\Z)", index)
    if not m:
        return [], [f'index.md: falta a seção "{SECAO}"']
    linhas = [ln.strip() for ln in m.group(1).splitlines() if ln.lstrip().startswith("|")][2:]  # sem título e traços
    regs, problemas = [], []
    for ln in linhas:
        celulas = [c.strip() for c in ln.strip("|").split("|")]
        if len(celulas) != len(COLUNAS):
            problemas.append(f"index.md: a linha {ln!r} não tem as {len(COLUNAS)} colunas da tabela")
        else:
            regs.append(dict(zip(COLUNAS, celulas)))
    if not linhas:
        problemas.append(f'index.md: nenhum assunto na tabela de "{SECAO}"')
    return regs, problemas


def cita(texto: str, nome: str) -> bool:
    """Se o texto traz o nome inteiro: "Ana Silva" não é citada em "Mariana Silva"."""
    return re.search(rf"(?<!\w){re.escape(nome)}(?!\w)", texto, re.I) is not None


def conferencias_no_log(log: str, assunto: str, de: str, ate: str) -> list[tuple[str, str]]:
    """(data, linha) de cada linha que cita o assunto, nas entradas `lint` do log entre as duas datas."""
    partes = RE_ENTRADA.split(log)
    return [(data, ln) for data, operacao, corpo in zip(partes[1::3], partes[2::3], partes[3::3])
            if operacao == "lint" and de <= data <= ate for ln in corpo.splitlines() if cita(ln, assunto)]


def ler(arq: Path) -> tuple[str, list[str]]:
    """O texto do arquivo e o problema de leitura, se houver."""
    try:
        return arq.read_text(encoding="utf-8"), []
    except UnicodeDecodeError:
        return "", [f"{arq.name}: ilegível, não está em UTF-8"]


def conferir_registro(reg: dict[str, str], log: str, dias: int, hoje: dt.date) -> list[str]:
    nome, problemas = reg["assunto"], []
    quando = data_real(reg["quando"])
    if quando is None:
        problemas.append(f"{nome}: data {reg['quando']!r} não é uma data real AAAA-MM-DD")
    else:
        idade = (hoje - quando).days
        if idade < 0:
            problemas.append(f"{nome}: data futura ({quando})")
        if idade > dias:
            problemas.append(f"{nome}: conferido há {idade} dias; o limite é {dias}")
        # o log só cresce: a pessoa pode confirmar num dia posterior, em entrada nova, sem mexer na da conferência
        linhas = conferencias_no_log(log, nome, reg["quando"], max(hoje, quando).isoformat())
        if not any(data == reg["quando"] for data, _ in linhas):
            problemas.append(f"{nome}: a conferência de {quando} não está no log.md")
        elif e_pessoa(reg["quem"]) and not any(cita(ln, reg["quem"]) for _, ln in linhas):
            problemas.append(f"{nome}: o log.md não diz que {reg['quem']} conferiu, de {quando} em diante")
    if not e_pessoa(reg["quem"]):
        problemas.append(f"{nome}: falta a pessoa que conferiu (está {reg['quem']!r})")
    if not RE_URL.search(reg["fonte"]):
        problemas.append(f"{nome}: falta o endereço https:// da fonte consultada")
    if not RE_RESULTADO.match(reg["resultado"]):
        problemas.append(f'{nome}: resultado {reg["resultado"]!r}: comece por "sem mudança" ou "mudou: <o quê>"')
    return problemas


def conferir_fichas(base: Path, hoje: dt.date) -> list[str]:
    problemas = []
    for arq in sorted((base / "fontes" / "fichas").glob("*.md")):
        try:
            m = RE_RECONFERIR.search(arq.read_text(encoding="utf-8"))
        except UnicodeDecodeError:
            problemas.append(f"{arq.stem}: ficha ilegível, não está em UTF-8")
            continue
        valor = m.group(1) if m else ""
        if not valor:
            problemas.append(f"{arq.stem}: falta o valor de reconferir_em (use null quando não há data)")
            continue
        if valor == "null":
            continue
        ate = data_real(valor)
        if ate is None:
            problemas.append(f"{arq.stem}: reconferir_em ilegível ({valor!r})")
        elif ate < hoje:
            problemas.append(f"{arq.stem}: reconferir_em venceu em {ate}")
    return problemas


def conferir(base: Path, dias: int, hoje: dt.date) -> list[str]:
    """Lista do que falta, uma frase por problema, sempre com o assunto; vazia quando a base pode ser publicada."""
    index, ilegivel = ler(base / "index.md")
    regs, problemas = ([], ilegivel) if ilegivel else registros(index)
    arq_log = base / "log.md"
    log, ilegivel = ler(arq_log) if arq_log.is_file() else ("", [])
    problemas += ilegivel
    nomes = [r["assunto"].lower() for r in regs]
    vistos: set[str] = set()
    for reg in regs:
        chave = reg["assunto"].lower()
        if chave in VAZIOS:
            problemas.append("index.md: há uma linha sem o nome do assunto")
        elif chave not in vistos:
            problemas += conferir_registro(reg, log, dias, hoje)
            if nomes.count(chave) > 1:
                problemas.append(f"{reg['assunto']}: aparece em mais de uma linha da tabela")
        vistos.add(chave)
    return problemas + conferir_fichas(base, hoje)


class Parser(argparse.ArgumentParser):
    def error(self, message: str):  # noqa: D102 — o exit de uso do projeto é 64, não 2
        raise ValueError(message)


def main(argv: list[str]) -> int:
    p = Parser(prog="kb-frescor.py", description="Conferência do que ainda pode mudar, antes de publicar uma base.")
    p.add_argument("base", type=Path)
    p.add_argument("--dias", type=int, required=True)
    p.add_argument("--hoje", default=dt.date.today().isoformat())
    try:
        a = p.parse_args(argv)
        hoje = data_real(a.hoje)
        if hoje is None:
            raise ValueError(f"--hoje {a.hoje!r} não é uma data real AAAA-MM-DD")
        if a.dias < 0:
            raise ValueError("--dias não pode ser negativo")
        if not (a.base / "index.md").is_file():
            raise ValueError(f"{a.base} não é uma base: falta o index.md")
    except ValueError as e:
        print(f"🛑 {e}\nRESULTADO: ERRO DE USO\n→ kb-frescor.py <base> --dias N [--hoje AAAA-MM-DD]")
        return EXIT_USO
    problemas = conferir(a.base, a.dias, hoje)
    for texto in problemas:
        print(f"🛑 {texto}")
    if problemas:
        print("RESULTADO: REPROVADO\n→ confira cada assunto na fonte, atualize a tabela e o log.md e rode de novo.")
        return EXIT_REPROVADO
    print(f"✅ o que ainda pode mudar em {a.base.name} foi conferido há {a.dias} dias ou menos\nRESULTADO: VERDE\n→ siga.")
    return EXIT_OK


if __name__ == "__main__":
    for _canal in (sys.stdout, sys.stderr):
        if hasattr(_canal, "reconfigure"):
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.exit(main(sys.argv[1:]))
