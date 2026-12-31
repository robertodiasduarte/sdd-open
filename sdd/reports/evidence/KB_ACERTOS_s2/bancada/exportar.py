"""exportar.py <raiz do código>: leva as execuções respondidas para as duas pastas de evidência, trocando só final/<caso>."""
import json, shutil, sys
from pathlib import Path
B = Path(__file__).resolve().parent
EV = Path(sys.argv[1]) / "sdd/reports/evidence"
NOVOS = ("pesquisar-teto-de-paginas", "pesquisar-oferta-recusada")
T = str.maketrans("0123456789", "ghijklmnop")
def destino(caso):
    return EV / ("KB_ACERTOS_s2" if caso in NOVOS else "KB_DEGRAU_DECISAO_JUDICIAL_s2") / "casos/final" / caso
def grava(p, t): p.write_bytes(t.replace("\r\n", "\n").encode("utf-8"))
mapa = json.loads((B / "mapa.json").read_text())
for c in {v[1] for v in mapa.values()}: shutil.rmtree(destino(c), ignore_errors=True)
for n, (s, c, r) in mapa.items():
    d = B / "p" / n; o = destino(c) / r; o.mkdir(parents=True)
    for t in sorted((d / "saida").glob("turno-*.md")): grava(o / t.name, t.read_text(encoding="utf-8"))
    w = d / "ferramentas/web.jsonl"
    grava(o / "web.jsonl", w.read_text(encoding="utf-8") if w.exists() else "")
    f = json.loads((B / "fotos" / f"{n}.json").read_text())
    f = {k: {a.replace("sdd/kb/", ""): h.translate(T) for a, h in v.items()} for k, v in f.items()}
    grava(o / "base.json", json.dumps(f, indent=0) + "\n")
    idx = "sdd/kb/ibs-cbs-ano-teste/index.md"
    grava(o / "index.antes.md", (B / "exec" / s / c / r / idx).read_text(encoding="utf-8"))
    ult = max(int(k) for k in f if k != "antes")
    grava(o / "index.depois.md", (B / "fotos" / f"{n}.index.{ult}.md").read_text(encoding="utf-8"))
print(len(mapa), "execuções")
