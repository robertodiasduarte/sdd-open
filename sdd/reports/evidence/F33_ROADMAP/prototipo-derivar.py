#!/usr/bin/env python3
"""Protótipo só-leitura: deriva o estado das features de um repo SDD a partir de origin/main + worktrees."""
# PROTÓTIPO DESCARTÁVEL da F33 (2026-11-29), usado só para medir a seção 2.2 do ESCOPO_F33_ROADMAP.md.
# Não é o roadmap.sh: não tem teste, e casa worktree com feature pelo nome (errou 2 de 2 no Open).
# Uso: python3 prototipo-derivar.py <repositório> <ref> [quantas linhas mostrar]
import re, subprocess, sys, collections, datetime
repo, ref = sys.argv[1], sys.argv[2]
def git(*a):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True).stdout
files = git("ls-tree", "-r", "--name-only", ref, "sdd/").splitlines()
F = collections.defaultdict(lambda: {"docs": set(), "ledgers": [], "ficha": False, "arquivada": False, "prompt": False})
for p in files:
    m = re.match(r"sdd/features/(BRAINSTORM|DEFINE|DESIGN)_(.+)\.md$", p)
    if m: F[m.group(2)]["docs"].add(m.group(1)); continue
    m = re.match(r"sdd/reports/BUILD_REPORT_(.+)\.md$", p)
    if m: F[m.group(1)]["docs"].add("BUILD"); continue
    m = re.match(r"sdd/archive/([^/]+)/(BRAINSTORM|DEFINE|DESIGN|BUILD_REPORT)_", p)
    if m: F[m.group(1)]["arquivada"] = True; F[m.group(1)]["docs"].add(m.group(2).replace("_REPORT", "")); continue
    m = re.match(r"sdd/handoffs/HANDOFF_(.+)\.md$", p)
    if m: F[m.group(1)]["ficha"] = True; continue
    m = re.match(r"sdd/handoffs/SESSION_PROMPT_(.+)\.md$", p)
    if m: F[m.group(1)]["prompt"] = True; continue
    m = re.match(r"sdd/releases/([^/]+)/(.+)\.ya?ml$", p)
    if m: F[m.group(1)]["ledgers"].append(p)
for f, d in F.items():
    est = []
    for p in sorted(d["ledgers"]):
        t = git("show", f"{ref}:{p}")
        e = re.search(r"^estado:\s*(\S+)", t, re.M); dt = re.search(r"^data:\s*(\S+)", t, re.M)
        est.append((dt.group(1) if dt else "", e.group(1) if e else "?"))
    d["ultimo"] = max(est)[1] if est else None
    d["n"] = len(est)
wts = [l.split() for l in git("worktree", "list").splitlines()[1:]]
ORD = ["BRAINSTORM", "DEFINE", "DESIGN", "BUILD"]
def fase(d):
    return next((x for x in reversed(ORD) if x in d["docs"]), "-")
cls = collections.Counter(); abertas = []
for f, d in sorted(F.items()):
    if d["ultimo"] == "shipado": c = "publicada"
    elif d["ultimo"] in ("parcial", "pausa"): c = "parcial/pausa (tem mais por vir)"
    elif d["docs"]: c = "com documento e SEM ledger"
    elif d["ficha"] or d["prompt"]: c = "só ficha/prompt"
    else: c = "outro"
    cls[c] += 1
    if c != "publicada": abertas.append((c, f, fase(d), d["n"], "ficha" if d["ficha"] else "SEM ficha", "prompt" if d["prompt"] else ""))
print(f"features distintas: {len(F)} · worktrees abertas: {len(wts)}")
for c, n in cls.most_common(): print(f"  {n:4d}  {c}")
print("\nnão publicadas (amostra):")
for a in abertas[: int(sys.argv[3]) if len(sys.argv) > 3 else 40]: print("  ", " · ".join(str(x) for x in a))
ids = set(F)
orf = [w for w in wts if not any(i.lower().replace("_", "-") in w[-1].lower().replace("_", "-") or w[-1].strip("[]").split("/")[-1].replace("-", "_").upper() in i for i in ids)]
print(f"\nworktrees cuja branch não casa com nenhuma feature de {ref}: {len(orf)} de {len(wts)}")
for w in orf[:12]: print("  ", w[0].split("/")[-1], w[-1])
