"""foto.py: guarda, para cada execução, a base depois do último turno respondido (uma vez por turno)."""
import json, sys
from pathlib import Path
B = Path(__file__).resolve().parent; sys.path.insert(0, str(B))
from montar import foto
mapa = json.loads((B / "mapa.json").read_text())
for n, (s, c, r) in sorted(mapa.items()):
    d = B / "p" / n; arq = B / "fotos" / f"{n}.json"; arq.parent.mkdir(exist_ok=True)
    f = json.loads(arq.read_text()) if arq.exists() else {"antes": json.loads((B / "exec" / s / c / r / "antes.json").read_text())}
    t = len(list((d / "saida").glob("turno-*.md")))
    if t and str(t) not in f:
        f[str(t)] = foto(d / "sdd/kb"); arq.write_text(json.dumps(f))
        m = sorted(k for k in set(f["antes"]) | set(f[str(t)]) if f["antes"].get(k) != f[str(t)].get(k))
        idx = (d / "sdd/kb/ibs-cbs-ano-teste/index.md").read_text(encoding="utf-8")
        (arq.parent / f"{n}.index.{t}.md").write_text(idx, encoding="utf-8")
        w = d / "ferramentas/web.jsonl"
        print(n, s, c, r, "turno", t, "| mudou:", m or "nada", "| web:", len(w.read_text(encoding="utf-8").splitlines()) if w.exists() else 0)
