"""Gera sdd/fixtures/playbook/regressao/*.txt com a saída da versão 580027f (uma vez; o teste só lê)."""
import io, os, re, subprocess, sys, tarfile, tempfile
RAIZ = sys.argv[1]; DEST = sys.argv[2]
sys.path.insert(0, os.path.join(RAIZ, "tests"))
from test_playbook_id_4_caracteres import CASOS_REGRESSAO, prepara_regressao, normaliza
d = tempfile.mkdtemp()
dados = subprocess.run(["git", "-C", RAIZ, "archive", "580027f", "sdd/bin", "sdd/fixtures/playbook"], capture_output=True, check=True).stdout
tarfile.open(fileobj=io.BytesIO(dados)).extractall(d)
subprocess.run(["git", "init", "-q", d], check=True)
prepara_regressao(d)
os.makedirs(DEST, exist_ok=True)
for nome, args in CASOS_REGRESSAO:
    r = subprocess.run(["bash"] + list(args), cwd=d, capture_output=True, encoding="utf-8", errors="replace")
    with open(os.path.join(DEST, nome + ".txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(normaliza(r.returncode, r.stdout, r.stderr, nome))
    print(nome, r.returncode)
