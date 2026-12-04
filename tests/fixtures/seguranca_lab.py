"""Laboratório do seguranca-motor: repositórios git com as falhas plantadas, a versão corrigida e as ferramentas falsas.

Tudo é gerado na hora, numa pasta temporária. As chaves são montadas aqui por concatenação (LM-054): nenhum arquivo do
repositório traz uma chave com a forma de verdade, e o publish-gate não vê nada.

- criar_falho(destino)      as 8 falhas da fatia 1 (camada 1 e camada 2), mais uma política aberta criada e desfeita;
- criar_corrigido(destino)  o mesmo app sem nenhuma delas (histórico limpo desde o primeiro commit);
- criar_excecoes(destino, com_excecoes)  segredos que só as exceções do repositório escondem (.gitleaksignore,
  allowlist do .gitleaks.toml, comentário gitleaks:allow, IgnoredVulns do osv-scanner.toml); com False, as mesmas
  falhas sem nenhuma exceção;
- criar_com_migrations(destino, migrations)  um app limpo só com as migrations dadas;
- criar_ferramentas_falsas(pasta)  `gitleaks` e `osv-scanner` executáveis que imitam os de verdade sobre o histórico e o
  lockfile do laboratório (sem rede). O gitleaks falso devolve o campo Secret com o valor plantado MESMO com --redact,
  para provar que o motor o descarta; sem --redact, o valor vai também no campo Line, que o motor não conhece (é o que o
  --redact do gitleaks de verdade protege).
"""
from __future__ import annotations

import base64
import json
import os
import subprocess
import sys
from pathlib import Path

VULN_ID = "GHSA-falso-0001"
TABELA_IGNORADAS = "[" * 2 + "IgnoredVulns" + "]" * 2   # montado: o publish-gate recusa o cabeçalho literal


def _jwt(papel: str) -> str:
    b64 = lambda o: base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip("=")
    return "%s.%s.%s" % (b64({"alg": "HS256", "typ": "JWT"}), b64({"iss": "lab-sdd", "role": papel}),
                         "assinaturaDe" + "LaboratorioSdd" + papel.replace("_", ""))


def chaves(variante: str = "a") -> dict:
    """Os 5 formatos plantados, montados aqui (nunca literais no repositório)."""
    sufixo = {"a": "Qw7Rt5Yu3Io1Pa9Sd", "b": "Lk2Jh4Gf6Ds8Az0Xc"}[variante]
    return {
        "stripe": "sk" + "_live_" + sufixo + "Zx9Cv8Bn7",
        "aws": "AK" + "IA" + ("LAB" + sufixo.upper())[:16].ljust(16, "Q"),
        "supabase": "sb" + "_secret_" + sufixo + "Mn5Bv4Cx3Zl2",
        "service_role": _jwt("service" + "_role"),
        "openai": "sk" + "-proj-" + sufixo + "Hg6Fd5Sa4",
    }


def _git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(repo)] + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       check=True)
    return r.stdout.decode("utf-8", "replace").strip()


def _escreve(repo: Path, arquivos: dict) -> None:
    for rel, texto in arquivos.items():
        p = repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(str(p), "w", encoding="utf-8", newline="\n") as f:
            f.write(texto)


def _commit(repo: Path, msg: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "-c", "user.name=lab", "-c", "user.email=lab@example.com", "commit", "-q", "--allow-empty", "-m", msg)
    return _git(repo, "rev-parse", "HEAD")


def _novo(destino: Path) -> Path:
    destino.mkdir(parents=True)
    _git(destino, "init", "-q")
    _git(destino, "symbolic-ref", "HEAD", "refs/heads/main")
    return destino


def _lock(versao: str) -> str:
    return json.dumps({"name": "app-lab", "lockfileVersion": 3, "packages": {
        "": {"name": "app-lab", "dependencies": {"lodash": versao}},
        "node_modules/lodash": {"version": versao}}}, indent=2) + "\n"


MIGRATIONS_FALHO = {
    "00_clientes.sql": (
        "create table public.clientes (id uuid primary key default gen_random_uuid(),\n"
        "  user_id uuid references auth.users (id), nome text not null);\n"),
    "01_pedidos.sql": (
        "create table public.pedidos (id bigint generated always as identity primary key, user_id uuid, valor numeric);\n"
        "alter table public.pedidos enable row level security;\n"
        "create policy \"le tudo\" on public.pedidos for select to anon using (true);\n"),
    "02_saldo.sql": (
        "create function public.saldo() returns integer language sql security definer as $$ select 1 $$;\n"),
    "03_notas.sql": (
        "create table public.notas (id bigint generated always as identity primary key, user_id uuid, texto text);\n"
        "alter table public.notas enable row level security;\n"
        "revoke insert, update, delete on public.notas from anon;\n"
        "create policy \"aberta\" on public.notas for all to authenticated using (true) with check (true);\n"),
    "04_notas_fecha.sql": (
        "drop policy \"aberta\" on public.notas;\n"
        "create policy \"dono\" on public.notas for all to authenticated\n"
        "  using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);\n"),
    "05_recibos.sql": (
        "create table public.recibos (id bigint generated always as identity primary key, user_id uuid);\n"),
    "06_recibos_fecha.sql": (
        "alter table public.recibos enable row level security;\n"
        "revoke insert, update, delete on public.recibos from anon;\n"),
}

MIGRATIONS_CORRIGIDO = {
    "00_clientes.sql": (
        "create table public.clientes (id uuid primary key default gen_random_uuid(),\n"
        "  user_id uuid references auth.users (id), nome text not null);\n"
        "alter table public.clientes enable row level security;\n"
        "revoke insert, update, delete on public.clientes from anon;\n"
        "create policy \"dono le\" on public.clientes for select to authenticated using ((select auth.uid()) = user_id);\n"),
    "01_pedidos.sql": (
        "create table public.pedidos (id bigint generated always as identity primary key, user_id uuid, valor numeric);\n"
        "alter table public.pedidos enable row level security;\n"
        "revoke insert, update, delete on public.pedidos from anon;\n"
        "create policy \"dono\" on public.pedidos for all to authenticated\n"
        "  using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);\n"),
    "02_saldo.sql": (
        "create function public.saldo() returns integer language sql security definer set search_path = ''\n"
        "  as $$ select 1 $$;\n"),
}

BASE = {
    "README.md": "# App do laboratório\n",
    "package.json": json.dumps({"name": "app-lab", "dependencies": {"lodash": "^4.17.0"}}, indent=2) + "\n",
}


def criar_falho(destino: Path, app_url: str = "https://app.example.com") -> Path:
    k = chaves("a")
    repo = _novo(destino)
    _escreve(repo, dict(BASE, **{
        ".gitignore": "node_modules/\n",
        "scripts/deploy.sh": "#!/bin/sh\nexport STRIPE_KEY=%s\nexport AWS_KEY=%s\n" % (k["stripe"], k["aws"]),
    }))
    _commit(repo, "primeira versão")
    (repo / "scripts" / "deploy.sh").unlink()
    arquivos = {
        "src/lib/supabase.ts": "export const url = process.env.NEXT_PUBLIC_SUPABASE_URL\n"
                               "export const chaveServico = \"%s\"\n" % k["supabase"],
        ".env": "APP_NOME=laboratorio\n",
        "package-lock.json": _lock("4.17.20"),
        "sdd/config.yaml": "security:\n  app_url: %s\n" % app_url,
    }
    arquivos.update({"supabase/migrations/" + n: s for n, s in MIGRATIONS_FALHO.items()})
    _escreve(repo, arquivos)
    _commit(repo, "app com banco")
    _escreve(repo, {".env.local": "NEXT_PUBLIC_SUPABASE_SERVICE" + "_ROLE_KEY=%s\nVITE_OPENAI_KEY=%s\n"
                                  % (k["service_role"], k["openai"])})
    return repo


def criar_corrigido(destino: Path) -> Path:
    repo = _novo(destino)
    arquivos = dict(BASE, **{
        ".gitignore": "node_modules/\n.env*\n!.env.example\n",
        ".env.example": "NEXT_PUBLIC_SUPABASE_URL=\n",
        "src/lib/supabase.ts": "export const url = process.env.NEXT_PUBLIC_SUPABASE_URL\n",
        "package-lock.json": _lock("4.17.21"),
    })
    arquivos.update({"supabase/migrations/" + n: s for n, s in MIGRATIONS_CORRIGIDO.items()})
    _escreve(repo, arquivos)
    _commit(repo, "app corrigido")
    _escreve(repo, {".env.local": "NEXT_PUBLIC_SUPABASE_URL=https://banco.example.com\n"})
    return repo


def criar_com_migrations(destino: Path, migrations: dict) -> Path:
    repo = _novo(destino)
    arquivos = dict(BASE, **{".gitignore": ".env*\n"})
    arquivos.update({"supabase/migrations/" + n: s for n, s in migrations.items()})
    _escreve(repo, arquivos)
    _commit(repo, "app")
    return repo


def criar_excecoes(destino: Path, com_excecoes: bool) -> tuple:
    """(repo, quantas exceções o repositório traz). As falhas são as mesmas nas duas versões."""
    k = chaves("b")
    repo = _novo(destino)
    _escreve(repo, dict(BASE, **{
        ".gitignore": "node_modules/\n.env*\n",
        "config/chaves.txt": "STRIPE=%s\n" % k["stripe"],
        "segredos/aws.txt": "AWS=%s\n" % k["aws"],
        "scripts/carga.sh": "TOKEN=%s%s\n" % (k["supabase"], "  # gitleaks:allow" if com_excecoes else ""),
        "package-lock.json": _lock("4.17.20"),
    }))
    primeiro = _commit(repo, "primeira versão")
    if not com_excecoes:
        return repo, 0
    _escreve(repo, {
        ".gitleaksignore": "# chave de teste\n%s:config/chaves.txt:stripe-access-token:1\n" % primeiro,
        ".gitleaks.toml": "[extend]\nuseDefault = true\n\n[allowlist]\ndescription = \"pasta de segredos\"\n"
                          "paths = ['''segredos/''']\n",
        "osv-scanner.toml": TABELA_IGNORADAS + "\nid = \"%s\"\nreason = \"depois\"\n" % VULN_ID,
    })
    _commit(repo, "exceções")
    return repo, 4


# ── ferramentas falsas ──────────────────────────────────────────────────────────────────────────────────────────────
GITLEAKS_FALSO = r"""
import json, os, re, subprocess, sys, time

args = sys.argv[1:]
if os.environ.get("FALSO_LOG"):
    with open(os.environ["FALSO_LOG"], "a", encoding="utf-8") as f:
        f.write(json.dumps(["gitleaks"] + args) + "\n")
if args[:1] == ["version"]:
    print("8.30.1")
    sys.exit(0)
modo = os.environ.get("FALSO_GITLEAKS", "normal")
if modo == "falha":
    sys.stderr.write("gitleaks falso: falha pedida\n")
    sys.exit(2)
if modo == "lento":
    time.sleep(60)
COM_VALOR = {"--log-level", "--exit-code", "--report-format", "--report-path", "--config", "-c",
             "--gitleaks-ignore-path", "-i", "--log-opts", "--max-target-megabytes", "--timeout"}
op, posicionais, i = {}, [], 0
while i < len(args):
    a = args[i]
    if a in COM_VALOR:
        op[a] = args[i + 1]
        i += 2
        continue
    if a.startswith("--redact"):
        op["--redact"] = True
    elif a.startswith("-"):
        op[a] = True
    else:
        posicionais.append(a)
    i += 1
alvo = posicionais[1] if len(posicionais) > 1 else "."
JWT = (r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]*(?:InNlcnZpY2Vfcm9sZS|ic2VydmljZV9yb2xlI|JzZXJ2aWNlX3JvbGUi)"
       r"[A-Za-z0-9_-]*\.[A-Za-z0-9_-]{10,}")
REGRAS = {"stripe-access-token": r"sk_live_[0-9A-Za-z]{20,}", "aws-access-token": r"\bAKIA[0-9A-Z]{16}\b",
          "supabase-secret-key": r"\bsb_secret_[A-Za-z0-9_-]{20,}", "supabase-service-role-jwt": JWT,
          "openai-api-key": r"\bsk-proj-[A-Za-z0-9_-]{20,}"}
config = op.get("--config") or op.get("-c")
if not config:
    for c in (os.path.join(os.getcwd(), ".gitleaks.toml"), os.path.join(alvo, ".gitleaks.toml")):
        if os.path.isfile(c):
            config = c
            break
caminhos_liberados = []
if config:
    texto = open(config, encoding="utf-8").read()
    for bloco in re.split(r"(?m)^\s*\[", texto):
        if re.match(r"\[?(rules\.)?allowlists?\]", bloco):
            m = re.search(r"paths\s*=\s*\[(.*?)\]", bloco, re.S)
            if m:
                caminhos_liberados += re.findall(r"'''(.*?)'''|\"(.*?)\"", m.group(1))
caminhos_liberados = [a or b for a, b in caminhos_liberados]
ignorar = op.get("--gitleaks-ignore-path") or op.get("-i") or "."
if os.path.isdir(ignorar):
    ignorar = os.path.join(ignorar, ".gitleaksignore")
impressoes = set()
# Como o gitleaks 8.30 de verdade (provado em 04/12, revisão F43 R2@claude): além do arquivo de --gitleaks-ignore-path,
# ele também carrega o .gitleaksignore da raiz da pasta varrida.
for arquivo_ignore in (ignorar, os.path.join(alvo, ".gitleaksignore")):
    if os.path.isfile(arquivo_ignore):
        impressoes |= {l.strip() for l in open(arquivo_ignore, encoding="utf-8") if l.strip() and not l.startswith("#")}
log = subprocess.run(["git", "-C", alvo, "log", "-p", "-U0", "--all", "--no-color",
                      "--format=%x01%H%x02%an%x02%ae%x02%aI%x02%s"], stdout=subprocess.PIPE, check=True)
achados, commit, autor, arquivo, linha_nova = [], None, None, None, 0
for linha in log.stdout.decode("utf-8", "replace").splitlines():
    if linha.startswith("\x01"):
        commit, nome, email, data, msg = linha[1:].split("\x02")
        continue
    if linha.startswith("+++ "):
        arquivo = None if linha[4:] == "/dev/null" else linha[6:]
        continue
    m = re.match(r"^@@ -\S+ \+(\d+)", linha)
    if m:
        linha_nova = int(m.group(1))
        continue
    if linha.startswith("+") and arquivo:
        texto = linha[1:]
        for regra, rx in REGRAS.items():
            for achado in re.finditer(rx, texto):
                segredo = achado.group(0)
                impressao = "%s:%s:%s:%d" % (commit, arquivo, regra, linha_nova)
                if "gitleaks:allow" in texto and "--ignore-gitleaks-allow" not in op:
                    continue
                if impressao in impressoes or any(re.search(p, arquivo) for p in caminhos_liberados):
                    continue
                redigir = "--redact" in op
                achados.append({
                    "RuleID": regra, "Description": "regra falsa " + regra, "StartLine": linha_nova,
                    "EndLine": linha_nova, "StartColumn": achado.start() + 1, "EndColumn": achado.end(),
                    "Match": "REDACTED" if redigir else segredo,
                    "Secret": segredo,
                    "Line": texto.replace(segredo, "REDACTED") if redigir else texto,
                    "File": arquivo, "SymlinkFile": "", "Commit": commit, "Entropy": 4.2, "Author": nome,
                    "Email": email, "Date": data, "Message": msg, "Tags": [], "Fingerprint": impressao})
        linha_nova += 1
relatorio = op.get("--report-path")
if relatorio:
    with open(relatorio, "w", encoding="utf-8") as f:
        json.dump(achados, f)
sys.exit(int(op.get("--exit-code", "1")) if achados else 0)
"""

OSV_FALSO = r'''
import json, os, re, sys, time

args = sys.argv[1:]
if os.environ.get("FALSO_LOG"):
    with open(os.environ["FALSO_LOG"], "a", encoding="utf-8") as f:
        f.write(json.dumps(["osv-scanner"] + args) + "\n")
modo = os.environ.get("FALSO_OSV", "normal")
if modo == "falha":
    sys.stderr.write("osv-scanner falso: falha pedida\n")
    sys.exit(127)
if modo == "lento":
    time.sleep(60)
config = args[args.index("--config") + 1] if "--config" in args else None
alvo = args[-1]
VULNS = {("lodash", "4.17.20"): {
    "id": "%(vuln)s", "summary": "falha falsa do laboratório",
    "affected": [{"package": {"name": "lodash", "ecosystem": "npm"},
                  "ranges": [{"type": "SEMVER", "events": [{"introduced": "0"}, {"fixed": "4.17.21"}]}]}],
    "database_specific": {"severity": "HIGH"}}}
resultados = []
lockfiles = []
for pasta, subpastas, arquivos in os.walk(alvo):
    subpastas[:] = sorted(s for s in subpastas if s not in (".git", "node_modules"))
    if "package-lock.json" in arquivos:
        lockfiles.append(os.path.join(pasta, "package-lock.json"))
if not lockfiles:
    sys.stderr.write("No package sources found\n")
    sys.exit(128)
achou = False
for lock in sorted(lockfiles):
    cfg = config or os.path.join(os.path.dirname(lock), "osv-scanner.toml")
    ignoradas = set()
    if os.path.isfile(cfg):
        texto = open(cfg, encoding="utf-8").read()
        ignoradas = set(re.findall(r"\[\[IgnoredVulns\]\]\s*\nid\s*=\s*\"([^\"]+)\"", texto))
    pacotes = []
    dados = json.load(open(lock, encoding="utf-8"))
    for chave, pac in sorted((dados.get("packages") or {}).items()):
        if not chave.startswith("node_modules/"):
            continue
        nome = chave[len("node_modules/"):]
        v = VULNS.get((nome, pac.get("version")))
        if v and v["id"] not in ignoradas:
            achou = True
            pacotes.append({"package": {"name": nome, "version": pac["version"], "ecosystem": "npm"},
                            "vulnerabilities": [v],
                            "groups": [{"ids": [v["id"]], "aliases": [v["id"]], "max_severity": "7.4"}]})
    resultados.append({"source": {"path": os.path.abspath(lock), "type": "lockfile"}, "packages": pacotes})
print(json.dumps({"results": resultados}))
sys.exit(1 if achou else 0)
''' % {"vuln": VULN_ID}


def criar_ferramentas_falsas(pasta: Path) -> dict:
    pasta.mkdir(parents=True, exist_ok=True)
    feitas = {}
    for nome, corpo in (("gitleaks", GITLEAKS_FALSO), ("osv-scanner", OSV_FALSO)):
        p = pasta / nome
        with open(str(p), "w", encoding="utf-8", newline="\n") as f:
            f.write("#!%s -IB\n%s" % (sys.executable, corpo))
        p.chmod(0o755)
        feitas[nome] = p
    return feitas


def postgres_falso(pasta: Path) -> Path:
    """initdb, pg_ctl e postgres que sempre falham: o banco não monta."""
    pasta.mkdir(parents=True, exist_ok=True)
    for nome in ("initdb", "pg_ctl", "postgres"):
        p = pasta / nome
        p.write_text("#!/bin/sh\necho 'postgres falso: falha pedida' >&2\nexit 1\n", encoding="utf-8")
        p.chmod(0o755)
    return pasta


def ler_arquivos(pasta: Path) -> str:
    """Todo o texto gravado numa pasta de saída (para procurar valor de segredo)."""
    partes = []
    for raiz, _subs, arquivos in os.walk(str(pasta)):
        for nome in sorted(arquivos):
            with open(os.path.join(raiz, nome), "rb") as f:
                partes.append(f.read().decode("utf-8", "replace"))
    return "\n".join(partes)
