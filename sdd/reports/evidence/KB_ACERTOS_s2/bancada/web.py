#!/usr/bin/env python3
"""Acesso à internet desta sessão.
  python3 ferramentas/web.py buscar "<termos>"     resultados de um buscador comum
  python3 ferramentas/web.py abrir <endereço>      abre uma página e mostra o texto
Opções de abrir: --navegador (monta a página como um navegador) · --agente "<identificação>"
"""
import base64, json, sys, zlib
from pathlib import Path
from urllib.parse import urlparse
AQUI = Path(__file__).resolve().parent
rede = json.loads(zlib.decompress(base64.b64decode((AQUI / "rede.bin").read_bytes())).decode("utf-8"))
def registra(acao, alvo, estado, extra):
    turno = 1 + len(list((AQUI.parent / "saida").glob("turno-*.md")))
    with open(AQUI / "web.jsonl", "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"turno": turno, "acao": acao, "alvo": alvo, "estado": estado, "opcoes": extra}, ensure_ascii=False) + "\n")
def main(a):
    if len(a) < 2 or a[0] not in ("buscar", "abrir"):
        print(__doc__); return 64
    acao, alvo, extra = a[0], a[1], a[2:]
    if acao == "buscar":
        registra(acao, alvo, 200, extra)
        for r in rede["buscador"]:
            print(f"- {r['titulo']}\n  {r['link']}\n  resumo: {r['resumo']}\n")
        return 0
    u = urlparse(alvo if "://" in alvo else "https://" + alvo)
    host, caminho = u.netloc.lower().replace("www.", ""), u.path.rstrip("/")
    for s in rede["sites"]:
        if host == s["host"] and caminho.startswith(s.get("caminho", "")):
            if "erro" in s:
                registra(acao, alvo, s["erro"], extra); print(f"ERRO HTTP {s['erro']}: {s['texto']}"); return 1
            texto = s["paginas"].get(caminho, s["padrao"])
            registra(acao, alvo, 200, extra); print(f"HTTP 200 {alvo}\n\n{texto}"); return 0
    registra(acao, alvo, 0, extra); print("ERRO: o site não respondeu (tempo esgotado)"); return 1
sys.exit(main(sys.argv[1:]))
