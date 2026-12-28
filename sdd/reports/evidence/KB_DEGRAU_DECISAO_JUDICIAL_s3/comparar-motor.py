#!/usr/bin/env python3
"""AT-012: roda os revisores de uma tag e os de agora, lado a lado, com as sementes publicadas, e compara byte a byte.

Uso: comparar-motor.py <tag>   (na raiz do repositório)
Cobre instalar, funil, novidades, semente e decidir (trazer, recusar, adiar) de regra sem apoio, sem conflito e sem ato.
Duas coisas ficam de fora da comparação: o número da versão da skill (vira `X`) e o texto de explicação do molde do
registro sdd/*_SEMENTE.md (tudo menos a tabela de decisões e os blocos de texto que saiu), que o AT-013 muda. Exit: 0 igual · 1 diferente · 64 uso.
"""
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SKILLS = {
    "nbc": ("sdd-nbc-review", "nbc_review.py", "sdd/NBC_ESCOPO.md",
            {"Porte": "pequena", "Setor": "nenhum", "Ano": "2026"}),
    "rtc": ("sdd-rtc-review", "rtc_review.py", "sdd/RTC_ESCOPO.md",
            {"Período": "de 2027-01-01 até 2027-12-31", "Regimes": "regular", "Documentos": "nfe"}),
}
QUEM = ["--quem", "Contadora Exemplo", "--quando", "2027-02-03T14:05Z"]


def da_tag(tag, destino):
    dados = subprocess.run(["git", "archive", tag, ".agents/skills/sdd-nbc-review", ".agents/skills/sdd-rtc-review",
                            ".agents/skills/sdd-kb"], check=True, stdout=subprocess.PIPE).stdout
    with tarfile.open(fileobj=io.BytesIO(dados)) as t:
        t.extractall(str(destino))


def sem_versao(dados, versao):
    return dados.replace(versao.encode(), b"X")


def conteudo(f, versao):
    dados = sem_versao(f.read_bytes(), versao)
    if f.name.endswith("_SEMENTE.md"):
        decisoes, _, saiu = dados.partition(b"## Decis\xc3\xb5es")[2].partition(b"## Texto que saiu")
        return decisoes + saiu[saiu.find(b"\n### "):] if b"\n### " in saiu else decisoes
    return dados


def arvore(raiz, versao):
    return {str(f.relative_to(raiz)).replace(os.sep, "/"): hashlib.sha256(conteudo(f, versao)).hexdigest()
            for f in sorted(raiz.rglob("*")) if f.is_file()}


def alvos(semente):
    """As 4 primeiras regras sem apoio, conflito, substituída nem ficha: uma para cada decisão e uma editada."""
    out = []
    for rel in sorted(semente["arquivos"]):
        t = semente["arquivos"][rel]
        if re.fullmatch(r"[^/]+/rules/[^/]+\.md", rel) and re.search(r"(?m)^conflito_com: \[\]\s*$", t) \
                and not re.search(r"(?m)^(apoio|substitui):", t):
            out.append(rel)
    return out[:4]


def roteiro(skills, qual, pasta):
    """Os comandos de um lado: a saída de cada um e a árvore do projeto depois dele."""
    nome, script, escopo, campos = SKILLS[qual]
    s = skills / ".agents" / "skills" / nome
    versao = re.search(r'version: "([^"]+)"', (s / "SKILL.md").read_text(encoding="utf-8")).group(1)
    p = pasta / "projeto"
    p.mkdir(parents=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
    passos = []

    def roda(rotulo, *args):
        r = subprocess.run([sys.executable, "-B", str(s / "scripts" / script)] + [str(a) for a in args], env=env,
                           cwd=str(pasta), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        saida = r.stdout.replace(str(p).encode(), b"<projeto>").replace(str(pasta).encode(), b"<pasta>")
        passos.append((rotulo, r.returncode, sem_versao(saida, versao), arvore(p, versao)))
        return r.returncode

    semente = json.loads(next((s / "semente").glob("*-kb.json")).read_text(encoding="utf-8"))
    roda("instalar", "instalar", p)
    roda("instalar de novo", "instalar", p)
    molde = "# Escopo\n\n" + "".join(f"- **{k}:** {v}\n" for k, v in campos.items())
    (p / escopo).write_text(molde, encoding="utf-8")
    roda("funil", "funil", p)
    roda("novidades sem novidade", "novidades", p)
    regras = alvos(semente)
    assert len(regras) == 4, regras
    for i, rel in enumerate(regras):   # 2 regras faltam na base do aluno, 1 difere e 1 perde também a linha da fonte
        f = p / "sdd" / "kb" / rel
        if i in (0, 1):
            f.unlink()
        else:
            f.write_bytes(f.read_bytes() + b"\nAnotado pelo aluno.\n")
    base = regras[0].split("/")[0]
    fonte = re.search(r"(?m)^  id: (\S+)", semente["arquivos"][regras[0]]).group(1)
    cat = p / "sdd" / "kb" / base / "fontes" / "CATALOGO.md"
    cat.write_bytes(b"".join(l for l in cat.read_bytes().splitlines(True) if not l.startswith(f"| {fonte} |".encode())))
    ids = [r.split("/")[-1][:-3] for r in regras]
    roda("instalar com novidade", "instalar", p)
    roda("novidades", "novidades", p)
    roda("trazer regra que falta", "decidir", p, ids[0], "trazer", *QUEM)
    roda("recusar", "decidir", p, ids[1], "recusar", *QUEM, "--motivo", "não uso")
    roda("trazer regra editada", "decidir", p, ids[2], "trazer", *QUEM)
    roda("adiar", "decidir", p, ids[3], "adiar", *QUEM)
    roda("novidades no fim", "novidades", p)
    copia = pasta / "semente.json"
    shutil.copy(str(next((s / "semente").glob("*-kb.json"))), str(copia))
    roda("semente", "semente", skills, "--saida", copia)
    passos.append(("arquivo da semente", 0, sem_versao(copia.read_bytes(), versao), {}))
    return passos


def main():
    if len(sys.argv) != 2:
        print("uso: comparar-motor.py <tag>")
        return 64
    tmp = Path(tempfile.mkdtemp(prefix="comparar-motor-")).resolve()
    try:
        antes, agora = tmp / "antes", tmp / "agora"
        antes.mkdir()
        da_tag(sys.argv[1], antes)
        shutil.copytree(".agents/skills", str(agora / ".agents" / "skills"))
        for lado in (antes, agora):   # a mesma base mãe dos dois lados: o que se compara é o motor
            shutil.copytree("sdd/kb", str(lado / "sdd" / "kb"))
        with ThreadPoolExecutor(4) as ex:
            fut = {(lado, q): ex.submit(roteiro, raiz, q, tmp / f"p-{lado}-{q}")
                   for lado, raiz in (("antes", antes), ("agora", agora)) for q in SKILLS}
            res = {k: f.result() for k, f in fut.items()}
    finally:
        shutil.rmtree(str(tmp), ignore_errors=True)
    ruins = 0
    for q in SKILLS:
        for a, b in zip(res[("antes", q)], res[("agora", q)]):
            dif = [k for k in sorted(set(a[3]) | set(b[3])) if a[3].get(k) != b[3].get(k)]
            ok = a[:3] == b[:3] and not dif
            ruins += not ok
            print(f"{'✅' if ok else '❌'} {q} · {a[0]}: exit {a[1]}/{b[1]} · saída {'igual' if a[2] == b[2] else 'DIFERENTE'}"
                  f" · {len(b[3])} arquivo(s), {len(dif)} diferente(s)")
            if not ok:
                print("   " + "; ".join(dif[:5]))
                for x, y in zip(a[2].decode("utf-8", "replace").splitlines(), b[2].decode("utf-8", "replace").splitlines()):
                    if x != y:
                        print(f"   antes: {x[:200]}\n   agora: {y[:200]}")
                        break
    print(f"RESULTADO: {'DIFERENTE' if ruins else 'IGUAL'} — {ruins} passo(s) diferente(s) de {sys.argv[1]}")
    return 1 if ruins else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
