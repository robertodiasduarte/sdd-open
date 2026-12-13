#!/usr/bin/env python3
"""seguranca-plataforma-ficha.py — a linha "Nota da plataforma" da ficha, sem rede e sem token.

Por que existe: a nota de segurança da Vercel e da Cloudflare (skill sdd-seguranca-plataforma) só é medida a pedido.
Na publicação, a sdd-release copia estas linhas para `## Falta` da ficha, para lembrar quando a medida falta ou venceu.
Lê só arquivos do projeto: o relatório da skill e os sinais de plataforma. Nunca bloqueia a publicação.

USO
  python3 sdd/bin/seguranca-plataforma-ficha.py [--raiz PASTA] [--hoje AAAA-MM-DD]

  Sinais: pasta .vercel/, vercel.json e qualquer wrangler.* na raiz; ou um relatório da skill em
  seguranca-plataforma/relatorio.json (Vercel) e seguranca-plataforma/relatorio-cloudflare.json (Cloudflare).
  Saída padrão: uma linha por plataforma com sinal ou relatório, pronta para `## Falta`; sem nenhum, nada.
  A linha RESULTADO vai para a saída de erro, para a saída padrão ser só o que entra na ficha.
  0 sempre que a chamada é certa (LIDO ou NADA A MEDIR) · 64 ERRO DE USO

Python 3.9 stdlib.
"""
import datetime
import json
import os
import sys
from pathlib import Path

COMANDO = "/sdd-seguranca-plataforma"
PASTA = "seguranca-plataforma"
RELATORIOS = (("Vercel", "relatorio.json"), ("Cloudflare", "relatorio-cloudflare.json"))


def uso(msg: str) -> None:
    print(f"🛑 {msg}", file=sys.stderr)
    print("→ uso: python3 sdd/bin/seguranca-plataforma-ficha.py [--raiz PASTA] [--hoje AAAA-MM-DD]", file=sys.stderr)
    print("RESULTADO: ERRO DE USO", file=sys.stderr)
    sys.exit(64)


def data_iso(valor):
    if not isinstance(valor, str) or len(valor) != 10:
        return None
    try:
        return datetime.date.fromisoformat(valor)
    except ValueError:
        return None


def br(d: datetime.date) -> str:
    return d.strftime("%d/%m/%Y")


def argumentos(args):
    op = {"--raiz": ".", "--hoje": None}
    i = 0
    while i < len(args):
        a = args[i]
        if a in ("-h", "--help"):
            print(__doc__.split("USO", 1)[1].split("Python 3.9", 1)[0].strip())
            sys.exit(0)
        if a not in op:
            uso(f"opção desconhecida: {a}")
        if i + 1 >= len(args) or not args[i + 1]:
            uso(f"{a} precisa de um valor")
        op[a] = args[i + 1]
        i += 2
    raiz = Path(op["--raiz"])
    if not raiz.is_dir():
        uso(f"--raiz não é uma pasta: {op['--raiz']}")
    if op["--hoje"] is None:
        hoje = datetime.date.today()
    else:
        hoje = data_iso(op["--hoje"])
        if hoje is None:
            uso(f"--hoje precisa ser uma data real no formato AAAA-MM-DD: {op['--hoje']}")
    return raiz, hoje


def ler_relatorio(caminho: Path, plataforma: str):
    """None = não existe; "ilegivel" = existe mas não é um relatório desta skill; dict = relatório válido."""
    pasta = caminho.parent
    if not os.path.lexists(caminho):   # sem arquivo, nada a ler, mesmo que a pasta seja um atalho
        return None
    if os.path.islink(pasta):   # a pasta do relatório é um atalho: pode ser o relatório de outro projeto
        return "ilegivel"
    if caminho.is_symlink() or not caminho.is_file():
        return "ilegivel"
    try:
        dados = json.loads(caminho.read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, ValueError, RecursionError):
        return "ilegivel"
    if not isinstance(dados, dict) or not isinstance(dados.get("itens"), list):
        return "ilegivel"
    nota = dados.get("nota")
    if isinstance(nota, bool) or not isinstance(nota, (int, float)) or not 0 <= nota <= 10:
        return "ilegivel"
    data, refazer = data_iso(dados.get("data")), data_iso(dados.get("refazer_ate"))
    if data is None or refazer is None:
        return "ilegivel"
    if plataforma == "Cloudflare" and dados.get("plataforma") != "cloudflare":
        return "ilegivel"
    if plataforma == "Vercel" and dados.get("plataforma") not in (None, "vercel"):
        return "ilegivel"
    return {"nota": float(nota), "data": data, "refazer_ate": refazer}


def sinais(raiz: Path):
    vercel = (raiz / ".vercel").is_dir() or (raiz / "vercel.json").is_file()
    try:
        cloudflare = any(p.name.startswith("wrangler.") for p in raiz.iterdir() if p.is_file())
    except OSError:
        cloudflare = False
    return {"Vercel": vercel, "Cloudflare": cloudflare}


def linha(plataforma: str, rel, arquivo: str, hoje: datetime.date) -> str:
    inicio = f"- 🛡️ Nota da plataforma ({plataforma}):"
    if rel is None:
        return f"{inicio} nunca medida — {COMANDO}"
    if rel == "ilegivel":
        return f"{inicio} relatório ilegível ({PASTA}/{arquivo}) — rode {COMANDO} de novo"
    nota = f"{rel['nota']:.1f}".replace(".", ",")
    if rel["refazer_ate"] < hoje:
        return (f"{inicio} vencida — medida em {br(rel['data'])}, venceu em {br(rel['refazer_ate'])} — {COMANDO}")
    return f"{inicio} {nota} em {br(rel['data'])}, refaça até {br(rel['refazer_ate'])} — {COMANDO}"


def main(args) -> int:
    raiz, hoje = argumentos(args)
    tem = sinais(raiz)
    linhas = []
    for plataforma, arquivo in RELATORIOS:
        rel = ler_relatorio(raiz / PASTA / arquivo, plataforma)
        if rel is None and not tem[plataforma]:
            continue
        linhas.append(linha(plataforma, rel, arquivo, hoje))
    for l in linhas:
        print(l)
    print(f"RESULTADO: {'LIDO' if linhas else 'NADA A MEDIR'}", file=sys.stderr)
    print("→ copie as linhas para ## Falta da ficha" if linhas else "→ nada a lembrar: o projeto não mostra sinal de Vercel nem de Cloudflare",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n; saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
