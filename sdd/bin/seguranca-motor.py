#!/usr/bin/env python3
"""seguranca-motor.py — a nota de segurança do app (0 a 10), medida no próprio projeto (SDD Open).

Duas camadas, uma régua em código e dois arquivos de saída:

    Camada 1  histórico inteiro do git (gitleaks), dependências com falha conhecida (osv-scanner) e regras próprias de
              código que vai ao navegador (NEXT_PUBLIC_* / VITE_* com segredo, chave secreta em arquivo do navegador,
              .env no repositório ou fora do .gitignore).
    Camada 2  o banco MONTADO a partir de supabase/migrations num Postgres temporário (nunca o texto das migrations):
              tabela sem regra por linha, política aberta, escrita liberada ao visitante sem login, função com o poder
              do dono sem caminho de busca fixo. As migrations rodam por um papel sem superusuário.

Uso:
    python3 -I -B sdd/bin/seguranca-motor.py [--contexto local|actions-oidc] [--saida DIR] [--raiz DIR]
    --ajuda   mostra este uso

Saídas (em --saida, padrão sdd/reports/seguranca da raiz): RELATORIO.md (o detalhe, para quem constrói; o anterior fica
em RELATORIO.anterior.md), resumo.json (contrato rdd.seguranca.resumo/1, sem texto livre) e a evidência sanitizada de
cada camada (evidencia-camada-N.json, cujo SHA-256 vai no resumo). Nenhum arquivo traz o valor de um segredo.

    0  sem achado crítico nem alto · 1 com crítico ou alto · 3 nenhuma camada testada · 64 erro de uso

Rede: o motor não faz pedido nenhum; só o osv-scanner consulta a base pública de falhas conhecidas.
Só biblioteca padrão do Python 3.9.
"""
from __future__ import annotations

import datetime
import glob
import hashlib
import json
import os
import re
import shutil
import signal
import socket
import struct
import subprocess
import sys
import tempfile
import time

MOTOR_VERSAO = "1.0.0"
REGUA_VERSAO = "r1"
CONTRATO = "rdd.seguranca.resumo/1"
CONTEXTOS = ("local", "actions-oidc")
SAIDA_PADRAO = os.path.join("sdd", "reports", "seguranca")
AQUI = os.path.dirname(os.path.abspath(__file__))
APOIO = os.path.join(AQUI, "seguranca-motor")
GITLEAKS_TOML = os.path.join(APOIO, "gitleaks.toml")
OSV_TOML = os.path.join(APOIO, "osv-scanner.toml")
STUB_SQL = os.path.join(APOIO, "supabase-stub.sql")
CATALOGO_SQL = os.path.join(APOIO, "catalogo.sql")

# ── régua r1, em décimos inteiros (nenhum ponto flutuante na conta) ────────────────────────────────────────────────
PESO_DECIMOS = {"critico": 30, "alto": 15, "medio": 5, "baixo": 1}
LIMITE_CONTAGEM = 3
DESCONTO_TETO = {"concluida": 0, "parcial": 10, "nao_testada": 25, "nao_se_aplica": 25}
CAP_CRITICO, CAP_ALTO, NOTA_MAXIMA = 20, 50, 100
CAMADAS_ESSENCIAIS = ("1", "2")


def calcular_nota(achados, cobertura):
    base = NOTA_MAXIMA - sum(PESO_DECIMOS[a["severidade"]] * min(a["contagem"], LIMITE_CONTAGEM) for a in achados)
    teto = NOTA_MAXIMA - sum(DESCONTO_TETO[cobertura[c]["estado"]] for c in CAMADAS_ESSENCIAIS)
    sevs = {a["severidade"] for a in achados}
    cap = CAP_CRITICO if "critico" in sevs else CAP_ALTO if "alto" in sevs else NOTA_MAXIMA
    if all(cobertura[c]["estado"] in ("nao_testada", "nao_se_aplica") for c in CAMADAS_ESSENCIAIS):
        return {"nota": None, "teto": max(0, teto) / 10, "sem_nota_motivo": "nada_testado"}
    return {"nota": max(0, min(base, teto, cap)) / 10, "teto": max(0, teto) / 10, "sem_nota_motivo": None}


# ── tempos (segundos). SDD_MOTOR_TETO_<NOME>_S só BAIXA um teto (para teste); nunca o aumenta ────────────────────────
TETO_GITLEAKS_S = 300
TETO_OSV_S = 120
TETO_BANCO_S = 180
TETO_INSTRUCAO_S = 30
TETO_SUBIR_BANCO_S = 60


def teto(nome, padrao):
    valor = os.environ.get("SDD_MOTOR_TETO_%s_S" % nome, "")
    return int(valor) if valor.isdigit() and 0 < int(valor) < padrao else padrao


# ── catálogo de achados: chave → camada, severidade e o texto para quem constrói ─────────────────────────────────────
SEVERIDADES = ("critico", "alto", "medio", "baixo")
SEVERIDADE_PALAVRA = {"critico": "🔴 crítico", "alto": "🟠 alto", "medio": "🟡 médio", "baixo": "⚪ baixo"}
ACHADOS = {
    "segredo_no_historico": (
        "1", "critico", "Chave secreta no histórico do git",
        "quem tem uma cópia do repositório tem a chave, mesmo depois de ela sair do código.",
        "troque a chave no painel do serviço (a antiga continua valendo para quem copiou o histórico); limpar o "
        "histórico, se quiser, vem depois da troca."),
    "segredo_em_codigo_cliente": (
        "1", "critico", "Chave secreta em código que vai ao navegador",
        "todo visitante do app recebe essa chave no navegador e pode usá-la no lugar do escritório.",
        "tire a chave do código do navegador e use-a só no servidor (função de backend); troque a chave no painel do "
        "serviço, porque quem abriu o app já pode tê-la."),
    "env_versionado": (
        "1", "alto", "Arquivo .env no repositório",
        "as senhas e chaves do arquivo vão junto com cada cópia do repositório.",
        "tire o arquivo do git sem apagá-lo (`git rm --cached <arquivo>`), ponha `.env*` no `.gitignore` e troque as "
        "chaves que estavam nele."),
    "env_fora_gitignore": (
        "1", "alto", "Arquivo .env fora do .gitignore",
        "um `git add .` distraído põe as chaves do arquivo no histórico.",
        "acrescente `.env*` ao `.gitignore` (e `!.env.example`, se o projeto usa um exemplo)."),
    "dependencia_vulneravel": (
        "1", "alto", "Dependência com falha conhecida",
        "a falha já é pública, com a receita de como explorá-la.",
        "atualize o pacote para a versão corrigida (ex.: `npm install <pacote>@<versão>`) e rode os testes."),
    "tabela_sem_rls": (
        "2", "critico", "Tabela sem regra por linha (RLS)",
        "quem tem a chave pública do app lê e altera todas as linhas, de todos os clientes.",
        "numa migration nova, ligue a regra por linha (`alter table <tabela> enable row level security;`) e crie as "
        "políticas de quem pode ler e gravar."),
    "politica_aberta": (
        "2", "critico", "Política aberta (`true`) para visitante ou para qualquer login",
        "a política libera a tabela inteira para quem ela cita, sem olhar de quem é a linha.",
        "numa migration nova, troque `using (true)` por uma condição do dono da linha, como "
        "`using ((select auth.uid()) = user_id)`."),
    "grant_escrita_anon": (
        "2", "alto", "Visitante sem login com permissão de escrita",
        "se a regra por linha falhar ou for desligada, o visitante sem login grava e apaga direto.",
        "numa migration nova, tire a escrita do visitante: `revoke insert, update, delete on <tabela> from anon;`."),
    "definer_sem_search_path": (
        "2", "alto", "Função com o poder do dono sem caminho de busca fixo",
        "a função roda com o poder de quem a criou; sem caminho fixo, alguém pode trocar o que ela chama.",
        "numa migration nova, fixe o caminho: `alter function <função> set search_path = '';` (ou `public, pg_temp`)."),
}
CAMADA_NOME = {"1": "Histórico do git, dependências e código do navegador", "2": "Banco montado das migrations"}
ESTADO_PALAVRA = {"concluida": "✅ testado", "parcial": "⚠️ parcial", "nao_testada": "⛔ não testado",
                  "nao_se_aplica": "➖ não se aplica"}
MOTIVOS = {
    "gitleaks_ausente": ("o gitleaks não está instalado",
                         "macOS: `brew install gitleaks` · Linux: baixe em github.com/gitleaks/gitleaks/releases · "
                         "Windows: `winget install Gitleaks.Gitleaks`; depois rode de novo"),
    "gitleaks_falhou": ("o gitleaks saiu com erro",
                        "confira com `gitleaks version` (precisa da 8.19 ou mais nova) e rode de novo"),
    "gitleaks_tempo_estourado": ("o gitleaks passou de %d s lendo o histórico" % TETO_GITLEAKS_S,
                                 "rode de novo com a máquina menos ocupada; se repetir, rode `gitleaks git --redact .` "
                                 "sozinho para ver quanto demora"),
    "osv_ausente": ("o osv-scanner não está instalado (as dependências não foram conferidas)",
                    "macOS: `brew install osv-scanner` · Linux e Windows: baixe em "
                    "github.com/google/osv-scanner/releases; depois rode de novo"),
    "osv_falhou": ("o osv-scanner saiu com erro (as dependências não foram conferidas)",
                   "confira com `osv-scanner --version` e a conexão com a internet, e rode de novo"),
    "osv_tempo_estourado": ("o osv-scanner passou de %d s (as dependências não foram conferidas)" % TETO_OSV_S,
                            "confira a conexão com a internet e rode de novo"),
    "sem_migrations": ("o projeto não tem `supabase/migrations`", "nada a fazer, se o app não usa banco"),
    "postgres_ausente": ("o Postgres não foi encontrado neste computador",
                         "macOS: `brew install postgresql@17` · Linux: `sudo apt install postgresql` · "
                         "Windows: `winget install PostgreSQL.PostgreSQL.17`; depois rode de novo"),
    "banco_nao_montou": ("o Postgres temporário não subiu, ou nenhuma migration aplicou",
                         "confira com `initdb --version`; o Postgres não roda como root (use um usuário comum)"),
    "migration_falhou": ("alguma migration não aplicou no Postgres temporário",
                         "costuma ser extensão que o Postgres local não tem (pg_cron, vector…) ou comando que pede "
                         "superusuário; o resto do banco foi lido assim mesmo"),
    "tempo_estourado": ("montar o banco passou de %d s" % TETO_BANCO_S,
                        "o que aplicou foi lido; rode de novo com a máquina menos ocupada"),
    "catalogo_ilegivel": ("o catálogo do banco montado não pôde ser lido", "rode de novo; se repetir, abra uma issue"),
    "arquivo_grande": ("algum arquivo do navegador passa de 16 MiB e não foi lido (a lista está no relatório)",
                       "tire do git o que é gerado no build (pasta de saída do bundle) ou divida o arquivo"),
}
FRASE_LIMITE = "Ela mede o que foi testado; não garante que o app esteja livre de falhas."
CONTEXTO_LINHA = {"local": "Rodada de estudo (na sua máquina) — não é a rodada oficial",
                  "actions-oidc": "Rodada oficial (GitHub Actions)"}
CAMPOS_RESUMO = ("achados", "app_url", "cobertura", "commit", "contagem", "contexto", "contrato", "evidencias",
                 "excecoes_desconsideradas", "gerado_em", "nota", "ref", "repositorio", "sem_nota_motivo", "teto",
                 "versao_motor", "versao_regua")
LIMITE_ACHADOS = 50
LIMITE_ONDE = 10
LIMITE_ARQUIVO = 1024 * 1024
# Código do navegador (bundle minificado passa fácil de 1 MiB): lido até 16 MiB; acima disso a camada 1 vira parcial
# com o arquivo listado, nunca descartado em silêncio (revisão F43 R2@codex).
LIMITE_ARQUIVO_CLIENTE = 16 * 1024 * 1024
POSIX = os.name != "nt"

# ── regras próprias da camada 1 (código de cliente) ─────────────────────────────────────────────────────────────────
JWT_SERVICE_ROLE = (r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]*"
                    r"(?:InNlcnZpY2Vfcm9sZS|ic2VydmljZV9yb2xlI|JzZXJ2aWNlX3JvbGUi)[A-Za-z0-9_-]*\.[A-Za-z0-9_-]{10,}")
VALOR_SECRETO = (
    ("chave secreta do Stripe", re.compile(r"\b[rs]k_live_[0-9A-Za-z]{16,}")),
    ("chave secreta do Supabase", re.compile(r"\bsb_secret_[A-Za-z0-9_-]{20,}")),
    ("chave service_role do Supabase", re.compile(JWT_SERVICE_ROLE)),
    ("chave privada", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("chave de API de modelo de IA", re.compile(r"\bsk-(?:proj-|ant-[a-z0-9]+-)?[A-Za-z0-9_-]{20,}")),
    ("chave de acesso da AWS", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("token do GitHub", re.compile(r"\b(?:ghp|gho|ghs|ghu)_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{40,}")),
)
VARIAVEL_PUBLICA = re.compile(r"\b((?:NEXT_PUBLIC|VITE)_[A-Z0-9_]+)")
NOME_SECRETO = re.compile(r"SECRET|SERVICE_ROLE|SERVICE_KEY|PRIVATE|PASSWORD|PASSWD|SENHA")
EXT_CLIENTE = (".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro", ".html", ".htm")
CAMINHO_SERVIDOR = re.compile(r"(^|/)(supabase/functions|server|servidor|api|scripts|tests?|__tests__|e2e|\.github|"
                              r"node_modules|sdd)(/|$)")
ARQUIVO_SERVIDOR = re.compile(r"\.server\.|^middleware\.|\.config\.(js|ts|mjs|cjs)$|\.(test|spec)\.")
ENV_NOME = re.compile(r"^\.env(\..+)?$")
ENV_EXEMPLO = re.compile(r"\.(example|sample|template|dist|defaults|schema|vault)$", re.I)
PASTAS_PULADAS = {".git", "node_modules", ".venv", "venv", "vendor", "dist", "build", ".next", "target",
                  "__pycache__", ".turbo", ".cache"}
CAMPOS_DESCARTADOS_GITLEAKS = ("Secret", "Match", "Email", "Author", "Message")


# ── execução de comandos ─────────────────────────────────────────────────────────────────────────────────────────────
def rodar(cmd, cwd=None, env=None, limite=None):
    """(rc, stdout, stderr, estourou). No estouro, mata o grupo inteiro (o gitleaks abre `git log` filho)."""
    try:
        p = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, start_new_session=POSIX)
    except OSError as erro:
        return 127, "", str(erro), False
    try:
        out, err = p.communicate(timeout=limite)
        estourou = False
    except subprocess.TimeoutExpired:
        if POSIX:
            try:
                os.killpg(p.pid, signal.SIGKILL)
            except OSError:
                p.kill()
        else:
            p.kill()
        out, err = p.communicate()
        estourou = True
    return p.returncode, out.decode("utf-8", "replace"), err.decode("utf-8", "replace"), estourou


def git(raiz, *args):
    rc, out, _err, _ = rodar(["git", "-C", raiz] + list(args), limite=120)
    return rc, out


def ambiente_ferramenta(sem=()):
    env = dict(os.environ)
    for nome in sem:
        env.pop(nome, None)
    return env


# ── opções e metadados ───────────────────────────────────────────────────────────────────────────────────────────────
class ErroDeUso(Exception):
    def __init__(self, causa, conserto):
        super().__init__(causa)
        self.causa, self.conserto = causa, conserto


def ler_opcoes(argv):
    op = {"contexto": "local", "saida": None, "raiz": None, "ajuda": False}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--ajuda", "-h", "--help"):
            op["ajuda"] = True
            i += 1
            continue
        nome, igual, valor = a.partition("=")
        if nome not in ("--contexto", "--saida", "--raiz"):
            raise ErroDeUso("opção desconhecida: %s" % a, "rode com --ajuda para ver as opções")
        if not igual:
            if i + 1 >= len(argv):
                raise ErroDeUso("%s precisa de um valor" % nome, "rode com --ajuda para ver as opções")
            valor = argv[i + 1]
            i += 1
        op[nome[2:]] = valor
        i += 1
    if op["contexto"] not in CONTEXTOS:
        raise ErroDeUso("contexto desconhecido: %s" % op["contexto"], "use --contexto local (padrão) ou actions-oidc")
    return op


def ler_slot(raiz, mapa, chave):
    """Mapa de 1 nível do sdd/config.yaml (a mesma leitura do seguranca-app.sh)."""
    try:
        with open(os.path.join(raiz, "sdd", "config.yaml"), encoding="utf-8", errors="replace") as f:
            linhas = f.read().splitlines()
    except OSError:
        return ""
    dentro = False
    for linha in linhas:
        if re.match(r"^\S", linha):
            dentro = linha.split("#", 1)[0].strip() == mapa + ":"
            continue
        m = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", linha) if dentro else None
        if m and m.group(1) == chave:
            v = m.group(2).strip()
            if v[:1] in "\"'":
                return v[1:].split(v[0], 1)[0].strip()
            return v.split("#", 1)[0].strip()
    return ""


REPOSITORIO_RE = re.compile(r"^[A-Za-z0-9_.-]{1,39}/[A-Za-z0-9_.-]{1,100}$")


def nome_repositorio(raiz):
    gh = os.environ.get("GITHUB_REPOSITORY", "")
    if REPOSITORIO_RE.match(gh):
        return gh
    rc, url = git(raiz, "config", "--get", "remote.origin.url")
    m = re.search(r"[:/]([A-Za-z0-9_.-]{1,39})/([A-Za-z0-9_.-]{1,100}?)(?:\.git)?/?$", url.strip()) if rc == 0 else None
    if m and REPOSITORIO_RE.match("%s/%s" % m.groups()):
        return "%s/%s" % m.groups()
    pasta = re.sub(r"[^A-Za-z0-9_.-]", "-", os.path.basename(os.path.abspath(raiz)))[:100] or "projeto"
    return "local/" + pasta


def metadados(raiz):
    rc, commit = git(raiz, "rev-parse", "--verify", "-q", "HEAD^{commit}")
    commit = commit.strip()
    if rc != 0 or not re.match(r"^[0-9a-f]{40}$", commit):
        raise ErroDeUso("o repositório ainda não tem commit (ou o HEAD não é um commit de 40 caracteres)",
                        "faça o primeiro commit (`git add -A && git commit -m inicio`) e rode de novo")
    ref = os.environ.get("GITHUB_REF", "")
    if not (ref.startswith("refs/") and len(ref) <= 255):
        rc, ref = git(raiz, "symbolic-ref", "-q", "HEAD")
        ref = ref.strip() if rc == 0 and ref.strip().startswith("refs/") else "refs/detached"
    app_url = ler_slot(raiz, "security", "app_url")
    if not (app_url.startswith("https://") and len(app_url) <= 300 and not re.search(r"\s", app_url)):
        app_url = None
    _rc, n = git(raiz, "rev-list", "--count", "--all")
    return {"commit": commit, "ref": ref[:255], "repositorio": nome_repositorio(raiz), "app_url": app_url,
            "commits": int(n.strip()) if n.strip().isdigit() else 0}


# ── exceções do repositório (contadas sempre; valem só na rodada local) ─────────────────────────────────────────────
def ler_texto(caminho, limite=LIMITE_ARQUIVO):
    try:
        if os.path.islink(caminho) or not os.path.isfile(caminho) or os.path.getsize(caminho) > limite:
            return None
        with open(caminho, "rb") as f:
            dados = f.read()
    except OSError:
        return None
    if b"\0" in dados[:8192]:
        return None
    return dados.decode("utf-8", "replace")


def arquivos_rastreados(raiz):
    rc, out, _err, _ = rodar(["git", "-C", raiz, "ls-files", "-z"], limite=120)
    return sorted(p for p in out.split("\0") if p) if rc == 0 else []


def contar_excecoes(raiz, rastreados):
    contagem = {".gitleaksignore": 0, "allowlist do gitleaks": 0, "IgnoredVulns do osv-scanner": 0,
                "gitleaks:allow": 0}
    texto = ler_texto(os.path.join(raiz, ".gitleaksignore")) or ""
    contagem[".gitleaksignore"] = sum(1 for l in texto.splitlines() if l.strip() and not l.strip().startswith("#"))
    for nome in (".gitleaks.toml", "gitleaks.toml"):
        texto = ler_texto(os.path.join(raiz, nome)) or ""
        contagem["allowlist do gitleaks"] += len(re.findall(r"(?m)^\s*\[\[?(?:rules\.)?allowlists?\]\]?\s*$", texto))
    osv = {p for p in rastreados if os.path.basename(p) == "osv-scanner.toml"}
    if os.path.isfile(os.path.join(raiz, "osv-scanner.toml")):
        osv.add("osv-scanner.toml")
    for rel in sorted(osv):
        texto = ler_texto(os.path.join(raiz, rel)) or ""
        contagem["IgnoredVulns do osv-scanner"] += len(re.findall(r"(?m)^\s*\[\[IgnoredVulns\]\]\s*$", texto))
    rc, out, _err, _ = rodar(["git", "-C", raiz, "grep", "-I", "-c", "-F", "gitleaks:allow"], limite=120)
    if rc == 0:
        contagem["gitleaks:allow"] = sum(int(l.rsplit(":", 1)[1]) for l in out.splitlines()
                                         if l.rsplit(":", 1)[-1].isdigit())
    return contagem


# ── camada 1 ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def sanitizar_gitleaks(achado):
    """Descarta o valor do segredo (Secret, Match) e o que identifica pessoas antes de qualquer escrita."""
    return {k: v for k, v in achado.items() if k not in CAMPOS_DESCARTADOS_GITLEAKS}


def rodar_gitleaks(raiz, contexto, trabalho):
    exe = shutil.which("gitleaks")
    if not exe:
        return "gitleaks_ausente", None
    relatorio = os.path.join(trabalho, "gitleaks.json")
    cmd = [exe, "git", "--no-banner", "--log-level", "error", "--exit-code", "0", "--report-format", "json",
           "--report-path", relatorio]
    alvo = raiz
    if contexto == "actions-oidc":
        vazio = os.path.join(trabalho, "gitleaksignore-vazio")
        open(vazio, "w").close()
        cmd += ["--config", GITLEAKS_TOML, "--gitleaks-ignore-path", vazio, "--ignore-gitleaks-allow"]
        # O gitleaks também carrega o .gitleaksignore da raiz varrida (provado no 8.30.1, revisão F43 R2@claude): na
        # rodada oficial ele lê um espelho sem árvore de trabalho, com todas as refs, onde esse arquivo não existe.
        alvo = os.path.join(trabalho, "espelho.git")
        rc_clone, _o, _e, _t = rodar(["git", "clone", "--quiet", "--mirror", "--no-hardlinks", raiz, alvo],
                                     limite=teto("GITLEAKS", TETO_GITLEAKS_S))
        if rc_clone != 0:
            return "gitleaks_falhou", None
    else:
        proprio = next((os.path.join(raiz, n) for n in (".gitleaks.toml", "gitleaks.toml")
                        if os.path.isfile(os.path.join(raiz, n))), GITLEAKS_TOML)
        cmd += ["--config", proprio, "--gitleaks-ignore-path", raiz]
    cmd += ["--redact", alvo]
    rc, _out, _err, estourou = rodar(cmd, cwd=raiz, limite=teto("GITLEAKS", TETO_GITLEAKS_S),
                                     env=ambiente_ferramenta(sem=("GITLEAKS_CONFIG", "GITLEAKS_CONFIG_TOML")))
    if estourou:
        return "gitleaks_tempo_estourado", None
    try:
        with open(relatorio, encoding="utf-8") as f:
            achados = json.load(f)
    except (OSError, ValueError):
        return "gitleaks_falhou", None
    if rc != 0 or not isinstance(achados, list):
        return "gitleaks_falhou", None
    limpos = [sanitizar_gitleaks(a) for a in achados if isinstance(a, dict)]
    return None, sorted(limpos, key=lambda a: json.dumps(a, sort_keys=True))


def severidade_osv(vuln, grupos):
    maior = 0.0
    for g in grupos:
        if vuln.get("id") in (g.get("ids") or []):
            try:
                maior = max(maior, float(g.get("max_severity") or 0))
            except ValueError:
                pass
    palavra = str((vuln.get("database_specific") or {}).get("severity", "")).upper()
    return maior >= 7.0 or palavra in ("HIGH", "CRITICAL")


def versao_corrigida(vuln):
    for afetado in vuln.get("affected") or []:
        for faixa in afetado.get("ranges") or []:
            for evento in faixa.get("events") or []:
                if evento.get("fixed"):
                    return str(evento["fixed"])
    return None


def rodar_osv(raiz, contexto):
    exe = shutil.which("osv-scanner")
    if not exe:
        return "osv_ausente", None
    cmd = [exe, "scan", "source", "--recursive", "--format", "json"]
    if contexto == "actions-oidc":
        cmd += ["--config", OSV_TOML]
    cmd += [raiz]
    rc, out, _err, estourou = rodar(cmd, cwd=raiz, limite=teto("OSV", TETO_OSV_S))
    if estourou:
        return "osv_tempo_estourado", None
    if rc == 128:                      # nenhum arquivo de dependências no projeto: nada a conferir
        return None, []
    if rc not in (0, 1):
        return "osv_falhou", None
    try:
        dados = json.loads(out or "{}")
    except ValueError:
        return "osv_falhou", None
    pacotes = []
    for resultado in dados.get("results") or []:
        origem = os.path.relpath(str((resultado.get("source") or {}).get("path", "")), raiz)
        for item in resultado.get("packages") or []:
            pac = item.get("package") or {}
            vulns = item.get("vulnerabilities") or []
            if not vulns:
                continue
            grave = any(severidade_osv(v, item.get("groups") or []) and versao_corrigida(v) for v in vulns)
            correcao = next((versao_corrigida(v) for v in vulns if versao_corrigida(v)), None)
            pacotes.append({"pacote": str(pac.get("name", "")), "versao": str(pac.get("version", "")),
                            "ecossistema": str(pac.get("ecosystem", "")), "arquivo": origem.replace(os.sep, "/"),
                            "falhas": sorted(str(v.get("id", "")) for v in vulns), "grave_com_correcao": grave,
                            "corrigida_em": correcao})
    return None, sorted(pacotes, key=lambda p: (p["arquivo"], p["pacote"], p["versao"]))


def eh_arquivo_env(rel):
    nome = os.path.basename(rel)
    return bool(ENV_NOME.match(nome)) and not ENV_EXEMPLO.search(nome)


def arquivos_env_no_disco(raiz, saida):
    achados = []
    saida_abs = os.path.abspath(saida)
    for pasta, subpastas, arquivos in os.walk(raiz):
        subpastas[:] = sorted(s for s in subpastas if s not in PASTAS_PULADAS
                              and os.path.abspath(os.path.join(pasta, s)) != saida_abs)
        for nome in arquivos:
            if eh_arquivo_env(nome):
                achados.append(os.path.relpath(os.path.join(pasta, nome), raiz).replace(os.sep, "/"))
    return sorted(achados)


def eh_codigo_cliente(rel):
    return (rel.lower().endswith(EXT_CLIENTE) and not CAMINHO_SERVIDOR.search(rel)
            and not ARQUIVO_SERVIDOR.search(os.path.basename(rel)))


def procurar_no_texto(rel, texto, cliente):
    """(arquivo, linha, tipo) de cada linha com segredo que vai ao navegador; nunca o valor."""
    ocorrencias = []
    for n, linha in enumerate(texto.splitlines(), 1):
        tipo = None
        for nome in VARIAVEL_PUBLICA.findall(linha):
            sufixo = nome.split("_", 2)[-1] if nome.startswith("NEXT_PUBLIC_") else nome[len("VITE_"):]
            if NOME_SECRETO.search(sufixo):
                tipo = "variável pública %s com nome de segredo" % nome
            elif any(rx.search(linha) for _t, rx in VALOR_SECRETO):
                tipo = "variável pública %s com valor de chave secreta" % nome
            if tipo:
                break
        if not tipo and cliente:
            tipo = next(("%s em arquivo do navegador" % t for t, rx in VALOR_SECRETO if rx.search(linha)), None)
        if tipo:
            ocorrencias.append({"arquivo": rel, "linha": n, "tipo": tipo})
    return ocorrencias


def regras_proprias(raiz, saida, rastreados):
    rastreados_set = set(rastreados)
    env_disco = arquivos_env_no_disco(raiz, saida)
    env_versionados = sorted(p for p in rastreados if eh_arquivo_env(p))
    soltos = [p for p in env_disco if p not in rastreados_set]
    ignorados = set()
    if soltos:
        p = subprocess.run(["git", "-C", raiz, "check-ignore", "--stdin"], input="\n".join(soltos).encode("utf-8"),
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=120)
        ignorados = set(p.stdout.decode("utf-8", "replace").splitlines())
    fora = sorted(p for p in soltos if p not in ignorados)
    cliente, grandes = [], []
    for rel in sorted(set(env_versionados) | set(env_disco) | {p for p in rastreados if eh_codigo_cliente(p)}):
        caminho = os.path.join(raiz, rel)
        texto = ler_texto(caminho, LIMITE_ARQUIVO_CLIENTE)
        if texto is not None:
            cliente += procurar_no_texto(rel, texto, eh_codigo_cliente(rel))
        elif os.path.isfile(caminho) and not os.path.islink(caminho) and os.path.getsize(caminho) > LIMITE_ARQUIVO_CLIENTE:
            grandes.append(rel)
    return {"env_versionado": env_versionados, "env_fora_gitignore": fora, "segredo_em_codigo_cliente": cliente,
            "arquivos_grandes": grandes}


def camada_1(raiz, contexto, saida, rastreados):
    inicio = time.monotonic()
    trabalho = tempfile.mkdtemp(prefix="sdd-motor-c1-")
    try:
        motivo_gl, gitleaks = rodar_gitleaks(raiz, contexto, trabalho)
    finally:
        shutil.rmtree(trabalho, ignore_errors=True)
    motivo_osv, osv = rodar_osv(raiz, contexto)
    proprias = regras_proprias(raiz, saida, rastreados)
    if motivo_gl:
        estado, motivo = "nao_testada", motivo_gl
    elif motivo_osv:
        estado, motivo = "parcial", motivo_osv
    else:
        estado, motivo = "concluida", None
    if proprias["arquivos_grandes"] and estado == "concluida":
        estado, motivo = "parcial", "arquivo_grande"
    achados = []
    if gitleaks:
        onde = []
        for a in gitleaks:
            arquivo, commit = str(a.get("File", "")), str(a.get("Commit", ""))
            rc, _ = git(raiz, "cat-file", "-e", "HEAD:%s" % arquivo) if arquivo else (1, "")
            situacao = ("o arquivo ainda está no código" if rc == 0
                        else "o arquivo já saiu do código, mas o commit continua no histórico")
            onde.append("%s no commit %s, `%s:%s` (%s)" % (a.get("RuleID", "segredo"), commit[:7], arquivo,
                                                          a.get("StartLine", "?"), situacao))
        achados.append({"chave": "segredo_no_historico", "severidade": "critico", "contagem": len(gitleaks),
                        "onde": onde})
    if proprias["segredo_em_codigo_cliente"]:
        oc = proprias["segredo_em_codigo_cliente"]
        achados.append({"chave": "segredo_em_codigo_cliente", "severidade": "critico", "contagem": len(oc),
                        "onde": ["`%s:%d` — %s" % (o["arquivo"], o["linha"], o["tipo"]) for o in oc]})
    for chave in ("env_versionado", "env_fora_gitignore"):
        if proprias[chave]:
            achados.append({"chave": chave, "severidade": "alto", "contagem": len(proprias[chave]),
                            "onde": ["`%s`" % p for p in proprias[chave]]})
    if osv:
        for grave, severidade in ((True, "alto"), (False, "medio")):
            lista = [p for p in osv if p["grave_com_correcao"] == grave]
            if lista:
                achados.append({"chave": "dependencia_vulneravel", "severidade": severidade, "contagem": len(lista),
                                "onde": ["%s@%s (`%s`): %s%s" % (p["pacote"], p["versao"], p["arquivo"],
                                                                  ", ".join(p["falhas"][:3]),
                                                                  "; corrigida em %s" % p["corrigida_em"]
                                                                  if p["corrigida_em"] else "; sem versão corrigida")
                                         for p in lista]})
    evidencia = {"camada": "1", "estado": estado, "motivo": motivo, "gitleaks": gitleaks, "osv": osv,
                 "regras_proprias": proprias}
    return {"estado": estado, "motivo": motivo, "achados": achados, "evidencia": evidencia,
            "segundos": time.monotonic() - inicio, "detalhe": None}


# ── camada 2: Postgres temporário, protocolo do Postgres direto (sem psql) ──────────────────────────────────────────
# As migrations NÃO passam pelo psql: ele interpreta meta-comandos vindos do arquivo (`\!` executa comando de shell no
# computador de quem roda). Aqui cada migration vai inteira numa só mensagem de consulta (uma transação implícita),
# pelo socket Unix do Postgres temporário, como o papel migrador.
ADMIN = "sdd_motor_admin"
PORTA = 5432


class ErroBanco(Exception):
    """Erro devolvido pelo Postgres (só o código SQLSTATE e a classe; a mensagem não vai a arquivo nenhum)."""


class Conexao:
    def __init__(self, pasta_socket, usuario, opcoes, limite):
        self.s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.s.settimeout(limite)
        self.s.connect(os.path.join(pasta_socket, ".s.PGSQL.%d" % PORTA))
        params = b"user\0" + usuario.encode() + b"\0database\0postgres\0client_encoding\0UTF8\0"
        params += b"application_name\0seguranca-motor\0"
        if opcoes:
            params += b"options\0" + opcoes.encode() + b"\0"
        corpo = struct.pack("!I", 196608) + params + b"\0"
        self.s.sendall(struct.pack("!I", len(corpo) + 4) + corpo)
        while True:
            tipo, dados = self._ler()
            if tipo == b"R" and struct.unpack("!I", dados[:4])[0] != 0:
                raise ErroBanco("autenticacao")
            if tipo == b"E":
                raise ErroBanco(self._codigo(dados))
            if tipo == b"Z":
                return

    def _exato(self, n):
        partes = b""
        while len(partes) < n:
            bloco = self.s.recv(n - len(partes))
            if not bloco:
                raise ErroBanco("conexao_fechada")
            partes += bloco
        return partes

    def _ler(self):
        tipo = self._exato(1)
        (n,) = struct.unpack("!I", self._exato(4))
        return tipo, self._exato(n - 4)

    @staticmethod
    def _codigo(dados):
        for campo in dados.split(b"\0"):
            if campo[:1] == b"C":
                return campo[1:].decode("ascii", "replace")
        return "?"

    def consulta(self, sql, limite=None):
        """Linhas (listas de texto) e o SQLSTATE do erro (None se aplicou). Estouro de tempo: socket.timeout."""
        if limite is not None:
            self.s.settimeout(limite)
        msg = sql.encode("utf-8") + b"\0"
        self.s.sendall(b"Q" + struct.pack("!I", len(msg) + 4) + msg)
        linhas, erro = [], None
        while True:
            tipo, dados = self._ler()
            if tipo == b"D":
                (n,) = struct.unpack("!H", dados[:2])
                pos, linha = 2, []
                for _ in range(n):
                    (tam,) = struct.unpack("!i", dados[pos:pos + 4])
                    pos += 4
                    linha.append(None if tam < 0 else dados[pos:pos + tam].decode("utf-8", "replace"))
                    pos += max(tam, 0)
                linhas.append(linha)
            elif tipo == b"E":
                erro = self._codigo(dados)
            elif tipo == b"G":         # COPY FROM STDIN dentro da migration: recusado
                motivo = b"seguranca-motor: COPY FROM STDIN fora do alcance\0"
                self.s.sendall(b"f" + struct.pack("!I", len(motivo) + 4) + motivo)
            elif tipo == b"Z":
                return linhas, erro

    def fechar(self):
        try:
            self.s.sendall(b"X" + struct.pack("!I", 4))
        except OSError:
            pass
        self.s.close()


def versao_da_pasta(pasta):
    m = re.findall(r"\d+", pasta)
    return [int(x) for x in m[-2:]] if m else [0]


def achar_pgbin(env=None):
    """Pasta com initdb e pg_ctl: SDD_MOTOR_PGBIN (só ela, se definida), o PATH e os lugares de costume."""
    env = os.environ if env is None else env

    def completa(pasta):
        return pasta and all(os.path.isfile(os.path.join(pasta, n)) or os.path.isfile(os.path.join(pasta, n + ".exe"))
                             for n in ("initdb", "pg_ctl", "postgres"))
    if "SDD_MOTOR_PGBIN" in env:
        pasta = env["SDD_MOTOR_PGBIN"]
        return pasta if completa(pasta) else None
    no_path = shutil.which("pg_ctl", path=env.get("PATH"))
    if no_path and completa(os.path.dirname(no_path)):
        return os.path.dirname(no_path)
    candidatas = []
    for padrao in ("/usr/lib/postgresql/*/bin", "/opt/homebrew/opt/postgresql@*/bin", "/usr/local/opt/postgresql@*/bin",
                   "/Applications/Postgres.app/Contents/Versions/*/bin", "C:/Program Files/PostgreSQL/*/bin"):
        candidatas += [p for p in glob.glob(padrao) if completa(p)]
    candidatas.sort(key=versao_da_pasta, reverse=True)
    return candidatas[0] if candidatas else None


def ambiente_postgres():
    """Sem PG* de quem roda (host, porta, senha); LC_ALL fixo: sem ele, o Postgres do macOS cai na partida."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("PG")}
    env["LC_ALL"] = "C"
    return env


def classe_do_erro(codigo):
    if codigo in ("0A000", "58P01") or codigo.startswith("58"):
        return "recurso que o Postgres local não tem (extensão ou arquivo)"
    if codigo == "42501":
        return "comando que pede superusuário ou privilégio que o motor não dá"
    if codigo == "57014":
        return "instrução passou de %d s" % TETO_INSTRUCAO_S
    if codigo.startswith("42"):
        return "erro de SQL (sintaxe, objeto inexistente ou meta-comando do psql)"
    return "erro do banco (código %s)" % codigo


def subir_postgres(pgbin, pasta):
    dados = os.path.join(pasta, "dados")
    sock = pasta if len(pasta) < 80 else tempfile.mkdtemp(prefix="sddm", dir="/tmp")
    env = ambiente_postgres()
    exe = lambda n: os.path.join(pgbin, n)
    rc, _o, _e, _ = rodar([exe("initdb"), "-D", dados, "-U", ADMIN, "--auth=trust", "-E", "UTF8", "--locale=C",
                           "--no-sync"], env=env, limite=TETO_SUBIR_BANCO_S)
    if rc != 0:
        return None, sock
    with open(os.path.join(dados, "postgresql.conf"), "a", encoding="utf-8") as f:
        f.write("\nlisten_addresses = ''\nunix_socket_directories = '%s'\nport = %d\nfsync = off\n"
                "full_page_writes = off\nsynchronous_commit = off\nmax_connections = 20\n" % (sock, PORTA))
    rc, _o, _e, _ = rodar([exe("pg_ctl"), "-D", dados, "-l", os.path.join(pasta, "postgres.log"), "-w", "-t",
                           str(TETO_SUBIR_BANCO_S), "start"], env=env, limite=TETO_SUBIR_BANCO_S + 10)
    return (dados if rc == 0 else None), sock


def parar_postgres(pgbin, dados):
    if dados:
        rodar([os.path.join(pgbin, "pg_ctl"), "-D", dados, "-m", "immediate", "-w", "stop"], env=ambiente_postgres(),
              limite=60)


def aplicar_migrations(sock, migrations, inicio, limite_total):
    aplicadas, falharam, estourou = 0, [], False
    opcoes = "-c statement_timeout=%ds -c lock_timeout=10s" % TETO_INSTRUCAO_S
    for caminho in migrations:
        resta = limite_total - (time.monotonic() - inicio)
        if resta <= 0:
            estourou = True
            break
        nome = os.path.basename(caminho)
        try:
            with open(caminho, "rb") as f:
                sql = f.read().decode("utf-8", "replace")
        except OSError:
            falharam.append({"migration": nome, "classe": "arquivo ilegível"})
            continue
        if "\0" in sql:
            falharam.append({"migration": nome, "classe": "arquivo com byte nulo"})
            continue
        try:
            con = Conexao(sock, "migrador", opcoes, resta)
            try:
                _linhas, erro = con.consulta(sql, resta)
            finally:
                con.fechar()
        except socket.timeout:
            estourou = True
            break
        except (OSError, ErroBanco):
            erro = "conexao"
        if erro:
            falharam.append({"migration": nome, "classe": classe_do_erro(erro)})
        else:
            aplicadas += 1
    return aplicadas, falharam, estourou


def encerrar_sessoes_do_migrador(sock):
    try:
        con = Conexao(sock, ADMIN, "-c search_path=pg_catalog", 15)
        try:
            con.consulta("select pg_catalog.pg_terminate_backend(pid) from pg_catalog.pg_stat_activity "
                         "where usename = 'migrador'")
        finally:
            con.fechar()
    except (OSError, ErroBanco):
        pass


def ler_sql(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def camada_2(raiz):
    inicio = time.monotonic()
    pasta_mig = os.path.join(raiz, "supabase", "migrations")
    migrations = sorted(glob.glob(os.path.join(pasta_mig, "*.sql")))
    base = {"achados": [], "evidencia": None, "detalhe": {"migrations": len(migrations)}}
    if not migrations:
        return dict(base, estado="nao_se_aplica", motivo="sem_migrations", segundos=0.0)
    pgbin = achar_pgbin()
    if not pgbin:
        return dict(base, estado="nao_testada", motivo="postgres_ausente", segundos=0.0)
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        return dict(base, estado="nao_testada", motivo="banco_nao_montou", segundos=0.0)
    pasta = tempfile.mkdtemp(prefix="sddm")
    dados = sock = None
    try:
        dados, sock = subir_postgres(pgbin, pasta)
        if not dados:
            return dict(base, estado="nao_testada", motivo="banco_nao_montou", segundos=time.monotonic() - inicio)
        try:
            con = Conexao(sock, ADMIN, "-c search_path=pg_catalog", TETO_SUBIR_BANCO_S)
            try:
                _l, erro = con.consulta(ler_sql(STUB_SQL))
            finally:
                con.fechar()
        except (OSError, ErroBanco):
            erro = "conexao"
        if erro:
            return dict(base, estado="nao_testada", motivo="banco_nao_montou", segundos=time.monotonic() - inicio)
        aplicadas, falharam, estourou = aplicar_migrations(sock, migrations, inicio, teto("BANCO", TETO_BANCO_S))
        if estourou:
            encerrar_sessoes_do_migrador(sock)
        try:
            con = Conexao(sock, "migrador", "-c search_path=pg_catalog -c statement_timeout=%ds" % TETO_INSTRUCAO_S,
                          TETO_INSTRUCAO_S + 5)
            try:
                linhas, erro = con.consulta(ler_sql(CATALOGO_SQL))
            finally:
                con.fechar()
        except (OSError, ErroBanco):
            linhas, erro = [], "conexao"
    finally:
        parar_postgres(pgbin, dados)
        shutil.rmtree(pasta, ignore_errors=True)
        if sock and sock != pasta:
            shutil.rmtree(sock, ignore_errors=True)
    segundos = time.monotonic() - inicio
    detalhe = {"migrations": len(migrations), "aplicadas": aplicadas, "falharam": falharam}
    if erro:
        return dict(base, estado="nao_testada", motivo="catalogo_ilegivel", segundos=segundos, detalhe=detalhe)
    if aplicadas == 0:
        estado, motivo = "nao_testada", "banco_nao_montou"
    elif estourou:
        estado, motivo = "parcial", "tempo_estourado"
    elif falharam:
        estado, motivo = "parcial", "migration_falhou"
    else:
        estado, motivo = "concluida", None
    catalogo = sorted([str(l[0]), str(l[1])] for l in linhas if len(l) == 2 and l[0] in ACHADOS)
    achados = []
    for chave in sorted({c for c, _o in catalogo}):
        objetos = [o for c, o in catalogo if c == chave]
        achados.append({"chave": chave, "severidade": ACHADOS[chave][1], "contagem": len(objetos),
                        "onde": ["`%s`" % o for o in objetos]})
    evidencia = {"camada": "2", "estado": estado, "motivo": motivo, "catalogo": catalogo,
                 "migrations": {"total": len(migrations), "aplicadas": aplicadas,
                                "falharam": sorted(falharam, key=lambda f: f["migration"])}}
    return {"estado": estado, "motivo": motivo, "achados": achados, "evidencia": evidencia, "segundos": segundos,
            "detalhe": detalhe}


# ── resumo (contrato rdd.seguranca.resumo/1) ────────────────────────────────────────────────────────────────────────
def canonico(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def sha256(obj):
    return hashlib.sha256(canonico(obj).encode("utf-8")).hexdigest()


def ordenar_achados(achados):
    return sorted(achados, key=lambda a: (a["camada"], SEVERIDADES.index(a["severidade"]), a["chave"]))


def montar_resumo(meta, contexto, camadas, excecoes, gerado_em):
    achados = ordenar_achados([{"chave": a["chave"], "camada": n, "severidade": a["severidade"],
                                "contagem": a["contagem"]} for n in ("1", "2") for a in camadas[n]["achados"]])
    cobertura = {n: {"estado": camadas[n]["estado"], "motivo": camadas[n]["motivo"]} for n in ("1", "2")}
    nota = calcular_nota(achados, cobertura)
    contagem = {s: sum(a["contagem"] for a in achados if a["severidade"] == s) for s in SEVERIDADES}
    return {
        "contrato": CONTRATO, "versao_regua": REGUA_VERSAO, "versao_motor": MOTOR_VERSAO,
        "repositorio": meta["repositorio"], "commit": meta["commit"], "ref": meta["ref"], "app_url": meta["app_url"],
        "gerado_em": gerado_em, "contexto": contexto, "nota": nota["nota"], "sem_nota_motivo": nota["sem_nota_motivo"],
        "teto": nota["teto"], "cobertura": cobertura, "contagem": contagem, "achados": achados[:LIMITE_ACHADOS],
        "excecoes_desconsideradas": sum(excecoes.values()) if contexto == "actions-oidc" else 0,
        "evidencias": {n: (sha256(camadas[n]["evidencia"]) if camadas[n]["evidencia"] is not None else None)
                       for n in ("1", "2")},
    }


def conferir_contrato(r):
    """O motor confere o próprio resumo antes de gravar: campo a mais ou fora do formato é defeito do motor."""
    assert tuple(sorted(r)) == CAMPOS_RESUMO, sorted(r)
    assert r["contrato"] == CONTRATO and re.match(r"^r[0-9]{1,3}$", r["versao_regua"])
    assert re.match(r"^\d+\.\d+\.\d+$", r["versao_motor"]) and len(r["versao_motor"]) <= 20
    assert REPOSITORIO_RE.match(r["repositorio"]) and re.match(r"^[0-9a-f]{40}$", r["commit"])
    assert r["ref"].startswith("refs/") and len(r["ref"]) <= 255
    assert r["app_url"] is None or (r["app_url"].startswith("https://") and len(r["app_url"]) <= 300)
    assert re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", r["gerado_em"]) and r["contexto"] in CONTEXTOS
    for campo in ("nota", "teto"):
        v = r[campo]
        assert (v is None and campo == "nota") or (isinstance(v, float) and 0 <= v <= 10 and round(v, 1) == v)
    assert r["sem_nota_motivo"] in (None, "nada_testado")
    assert set(r["cobertura"]) == {"1", "2"} and set(r["evidencias"]) == {"1", "2"}
    for c in r["cobertura"].values():
        assert set(c) == {"estado", "motivo"} and c["estado"] in DESCONTO_TETO
        assert c["motivo"] is None or re.match(r"^[a-z_]{1,40}$", c["motivo"])
    assert set(r["contagem"]) == set(SEVERIDADES) and all(isinstance(v, int) and v >= 0 for v in r["contagem"].values())
    assert len(r["achados"]) <= LIMITE_ACHADOS
    for a in r["achados"]:
        assert set(a) == {"chave", "camada", "severidade", "contagem"} and a["chave"] in ACHADOS
        assert a["camada"] in ("1", "2") and a["severidade"] in SEVERIDADES and a["contagem"] >= 1
    assert isinstance(r["excecoes_desconsideradas"], int) and r["excecoes_desconsideradas"] >= 0
    assert all(v is None or re.match(r"^[0-9a-f]{64}$", v) for v in r["evidencias"].values())


# ── o que corrigir primeiro: a ordem que mais sobe a nota, pela mesma régua ─────────────────────────────────────────
def corrigir_primeiro(achados, cobertura, quantos=3):
    restantes, ordem = list(achados), []
    while restantes and len(ordem) < quantos:
        def depois(a):
            nota = calcular_nota([b for b in restantes if b is not a], cobertura)["nota"]
            return -1 if nota is None else int(round(nota * 10))
        melhor = sorted(restantes, key=lambda a: (-depois(a), SEVERIDADES.index(a["severidade"]), -a["contagem"],
                                                  a["chave"]))[0]
        restantes.remove(melhor)
        ordem.append((melhor, calcular_nota(restantes, cobertura)["nota"]))
    return ordem


# ── texto: terminal e RELATORIO.md ──────────────────────────────────────────────────────────────────────────────────
def num(v):
    return "sem nota" if v is None else ("%.1f" % v).replace(".", ",")


def frase_nota(resumo, data):
    if resumo["nota"] is None:
        return ("Sem nota na conferência de %s (commit %s): nenhuma camada pôde ser testada. %s"
                % (data, resumo["commit"][:7], FRASE_LIMITE))
    return ("Nota %s de 10 na conferência de %s (commit %s). %s"
            % (num(resumo["nota"]), data, resumo["commit"][:7], FRASE_LIMITE))


def frase_teto(resumo):
    if resumo["teto"] >= 10:
        return None
    faltam = [n for n in ("1", "2") if resumo["cobertura"][n]["estado"] != "concluida"]
    if len(faltam) == 1:
        quem = "a camada %s (%s) não for testada" % (faltam[0], CAMADA_NOME[faltam[0]].lower())
    else:
        quem = "as camadas 1 e 2 não forem testadas"
    return "A nota não passa de %s enquanto %s por inteiro." % (num(resumo["teto"]), quem)


def linha_cobertura(n, camada):
    estado = ESTADO_PALAVRA[camada["estado"]]
    if not camada["motivo"]:
        return "%s — Camada %s (%s)" % (estado, n, CAMADA_NOME[n].lower())
    causa, conserto = MOTIVOS.get(camada["motivo"], (camada["motivo"], "rode de novo"))
    return "%s — Camada %s (%s): %s → %s" % (estado, n, CAMADA_NOME[n].lower(), causa, conserto)


def lista_onde(onde):
    mostra = onde[:LIMITE_ONDE]
    return mostra + (["e mais %d" % (len(onde) - LIMITE_ONDE)] if len(onde) > LIMITE_ONDE else [])


def texto_excecoes(contexto, excecoes):
    total = sum(excecoes.values())
    if not total:
        return None
    quais = ", ".join("%d em %s" % (v, k) for k, v in sorted(excecoes.items()) if v)
    if contexto == "actions-oidc":
        return ("%d exceção(ões) do seu repositório (%s) não valem na rodada oficial: quem é avaliado não escolhe o "
                "que a avaliação ignora." % (total, quais))
    return ("%d exceção(ões) do seu repositório (%s) valem nesta rodada de estudo; a rodada oficial vai ignorá-las."
            % (total, quais))


def montar_relatorio(resumo, camadas, excecoes, anterior, data):
    contexto = resumo["contexto"]
    l = ["# %s" % CONTEXTO_LINHA[contexto], "", frase_nota(resumo, data), ""]
    if anterior is not None:
        l += ["Nota antes · agora: %s → %s" % (num(anterior), num(resumo["nota"])), ""]
    t = frase_teto(resumo)
    if t:
        l += [t, ""]
    l += ["## Cobertura", "", "| Camada | O que confere | Estado | Por quê e como resolver |", "|---|---|---|---|"]
    for n in ("1", "2"):
        c = resumo["cobertura"][n]
        causa, conserto = MOTIVOS.get(c["motivo"], ("—", "—")) if c["motivo"] else ("—", "—")
        porque = "—" if not c["motivo"] else "%s → %s" % (causa, conserto)
        l.append("| %s | %s | %s | %s |" % (n, CAMADA_NOME[n], ESTADO_PALAVRA[c["estado"]], porque.replace("|", "/")))
    grandes = ((camadas["1"]["evidencia"] or {}).get("regras_proprias") or {}).get("arquivos_grandes") or []
    if grandes:
        l += ["", "Arquivos do navegador que não foram lidos por passar de 16 MiB (%d):" % len(grandes)]
        l += ["- `%s`" % g for g in grandes[:LIMITE_ONDE]]
        if len(grandes) > LIMITE_ONDE:
            l.append("- e mais %d" % (len(grandes) - LIMITE_ONDE))
    falharam = (camadas["2"]["detalhe"] or {}).get("falharam") or []
    if falharam:
        l += ["", "Migrations que não aplicaram (%d de %d):" % (len(falharam), camadas["2"]["detalhe"]["migrations"])]
        l += ["- `%s` — %s" % (f["migration"], f["classe"]) for f in falharam[:LIMITE_ONDE]]
        if len(falharam) > LIMITE_ONDE:
            l.append("- e mais %d" % (len(falharam) - LIMITE_ONDE))
    cont = resumo["contagem"]
    l += ["", "Contagem: %d crítico · %d alto · %d médio · %d baixo" % (cont["critico"], cont["alto"], cont["medio"],
                                                                         cont["baixo"]), ""]
    prioridade = corrigir_primeiro(resumo["achados"], resumo["cobertura"])
    if prioridade:
        l += ["## O que corrigir primeiro", ""]
        for i, (a, depois) in enumerate(prioridade, 1):
            titulo, conserto = ACHADOS[a["chave"]][2], ACHADOS[a["chave"]][4]
            l.append("%d. **%s** (%s, %d) — %s Corrigindo %s, a nota iria a %s." % (
                i, titulo, SEVERIDADE_PALAVRA[a["severidade"]], a["contagem"], conserto[0].upper() + conserto[1:],
                "este" if i == 1 else "este e os de cima", num(depois)))
        l.append("")
    if resumo["achados"]:
        l += ["## Todos os achados", ""]
        for n in ("1", "2"):
            dela = camadas[n]["achados"]
            if not dela:
                continue
            l += ["### Camada %s — %s" % (n, CAMADA_NOME[n]), ""]
            for a in sorted(dela, key=lambda x: (SEVERIDADES.index(x["severidade"]), x["chave"])):
                _c, _s, titulo, porque, conserto = ACHADOS[a["chave"]]
                l.append("- **%s** — %s (%d)" % (titulo, SEVERIDADE_PALAVRA[a["severidade"]], a["contagem"]))
                l.append("  - Onde: " + "; ".join(lista_onde(a["onde"])))
                l.append("  - Por que importa: " + porque)
                l.append("  - Como corrigir: " + conserto)
            l.append("")
    else:
        l += ["Nenhum achado nas camadas testadas.", ""]
    ex = texto_excecoes(contexto, excecoes)
    l += ["## Exceções", "", ex or "Nenhuma exceção (.gitleaksignore, allowlist, IgnoredVulns, gitleaks:allow) no "
                                    "repositório.", ""]
    l += ["## Versões", "", "Régua %s · motor %s · contrato %s · commit %s · gerado em %s." % (
        resumo["versao_regua"], resumo["versao_motor"], resumo["contrato"], resumo["commit"], resumo["gerado_em"]), "",
          "Tempo: camada 1 em %s s · camada 2 em %s s." % tuple(("%.1f" % camadas[c]["segundos"]).replace(".", ",")
                                                         for c in CAMADAS_ESSENCIAIS), ""]
    return "\n".join(l)


def gravar(caminho, texto):
    """Grava por arquivo temporário de nome aleatório (O_EXCL: nunca abre um atalho que o repositório auditado
    versionou) e troca pelo rename, que substitui a entrada do destino, mesmo que ela seja um atalho, sem segui-lo
    (revisão F43 R1@codex/R1@claude)."""
    pasta, nome = os.path.split(caminho)
    fd, temporario = tempfile.mkstemp(prefix="." + nome + ".", suffix=".tmp", dir=pasta)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto)
        os.replace(temporario, caminho)
    except BaseException:
        if os.path.lexists(temporario):
            os.remove(temporario)
        raise


def atalho_no_caminho(raiz, saida):
    """O primeiro atalho (symlink) entre a raiz do repositório e a pasta de saída, ou None. Só vale para saída dentro
    da raiz: lá o repositório auditado controla o que existe."""
    rel = os.path.relpath(saida, raiz)
    if rel == os.pardir or rel.startswith(os.pardir + os.sep):
        return None
    atual = raiz
    for parte in rel.split(os.sep):
        atual = os.path.join(atual, parte)
        if os.path.islink(atual):
            return atual
    return None


def nota_anterior(saida):
    try:
        with open(os.path.join(saida, "resumo.json"), encoding="utf-8") as f:
            r = json.load(f)
        return r.get("nota") if isinstance(r, dict) and "nota" in r else None, True
    except (OSError, ValueError):
        return None, False


# ── principal ────────────────────────────────────────────────────────────────────────────────────────────────────────
def uso(causa, conserto):
    print("🛑 seguranca-motor: %s" % causa)
    print("RESULTADO: ERRO DE USO")
    print("→ %s" % conserto)
    return 64


def main(argv):
    try:
        op = ler_opcoes(argv)
    except ErroDeUso as e:
        return uso(e.causa, e.conserto)
    if op["ajuda"]:
        print(__doc__.strip())
        return 0
    if not shutil.which("git"):
        return uso("o git não foi encontrado no PATH", "instale o git e rode de novo")
    inicio_raiz = op["raiz"] or os.getcwd()
    if not os.path.isdir(inicio_raiz):
        return uso("a pasta de --raiz não existe: %s" % inicio_raiz, "passe a pasta do projeto em --raiz")
    rc, topo = git(inicio_raiz, "rev-parse", "--show-toplevel")
    if rc != 0 or not topo.strip():
        return uso("%s não está dentro de um repositório git" % os.path.abspath(inicio_raiz),
                   "rode na pasta do projeto (ou passe --raiz <pasta do projeto>)")
    raiz = os.path.abspath(topo.strip())
    try:
        meta = metadados(raiz)
    except ErroDeUso as e:
        return uso(e.causa, e.conserto)
    contexto = op["contexto"]
    saida = os.path.abspath(op["saida"]) if op["saida"] else os.path.join(raiz, SAIDA_PADRAO)
    atalho = atalho_no_caminho(raiz, saida)
    if atalho:
        return uso("a pasta de saída passa por um atalho (symlink) versionado no repositório: %s"
                   % os.path.relpath(atalho, raiz),
                   "apague o atalho do repositório (git rm) ou passe outra pasta em --saida")
    try:
        os.makedirs(saida, exist_ok=True)
    except OSError as erro:
        return uso("não consegui criar a pasta de saída %s (%s)" % (saida, erro.strerror),
                   "passe outra pasta em --saida")

    print(CONTEXTO_LINHA[contexto])
    rastreados = arquivos_rastreados(raiz)
    excecoes = contar_excecoes(raiz, rastreados)
    print("▶ Camada 1: lendo o histórico do git (%d commit(s)), as dependências e o código do navegador…"
          % meta["commits"])
    sys.stdout.flush()
    c1 = camada_1(raiz, contexto, saida, rastreados)
    n_mig = len(glob.glob(os.path.join(raiz, "supabase", "migrations", "*.sql")))
    print("▶ Camada 2: montando o banco a partir de %d migration(s)…" % n_mig)
    sys.stdout.flush()
    c2 = camada_2(raiz)
    camadas = {"1": c1, "2": c2}
    gerado_em = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    resumo = montar_resumo(meta, contexto, camadas, excecoes, gerado_em)
    try:
        conferir_contrato(resumo)
    except AssertionError:
        print("🛑 seguranca-motor: o resumo saiu fora do contrato %s (defeito do motor); nada foi gravado" % CONTRATO)
        print("RESULTADO: ERRO")
        print("→ abra uma issue no SDD Open com a saída deste comando (ela não traz nenhum segredo)")
        return 64

    anterior, tinha = nota_anterior(saida)
    relatorio = os.path.join(saida, "RELATORIO.md")
    if os.path.isfile(relatorio) and not os.path.islink(relatorio):
        texto_anterior = ler_texto(relatorio, LIMITE_ARQUIVO_CLIENTE)
        if texto_anterior is not None:
            gravar(os.path.join(saida, "RELATORIO.anterior.md"), texto_anterior)
    data = gerado_em[8:10] + "/" + gerado_em[5:7]
    for n in ("1", "2"):
        destino = os.path.join(saida, "evidencia-camada-%s.json" % n)
        if camadas[n]["evidencia"] is not None:
            gravar(destino, canonico(camadas[n]["evidencia"]) + "\n")
        elif os.path.isfile(destino):
            os.remove(destino)
    gravar(relatorio, montar_relatorio(resumo, camadas, excecoes, anterior if tinha else None, data))
    gravar(os.path.join(saida, "resumo.json"), json.dumps(resumo, sort_keys=True, ensure_ascii=False, indent=2) + "\n")

    print(frase_nota(resumo, data))
    if tinha:
        print("Nota antes · agora: %s → %s" % (num(anterior), num(resumo["nota"])))
    t = frase_teto(resumo)
    if t:
        print(t)
    print("Cobertura:")
    for n in ("1", "2"):
        print("  " + linha_cobertura(n, resumo["cobertura"][n]))
    cont = resumo["contagem"]
    print("Contagem: %d crítico · %d alto · %d médio · %d baixo" % (cont["critico"], cont["alto"], cont["medio"],
                                                                     cont["baixo"]))
    prioridade = corrigir_primeiro(resumo["achados"], resumo["cobertura"])
    if prioridade:
        print("O que corrigir primeiro:")
        for i, (a, depois) in enumerate(prioridade, 1):
            print("  %d. %s — %s (%d) → corrigindo %s, a nota iria a %s" % (
                i, SEVERIDADE_PALAVRA[a["severidade"]], ACHADOS[a["chave"]][2], a["contagem"],
                "este" if i == 1 else "este e os de cima", num(depois)))
    ex = texto_excecoes(contexto, excecoes)
    if ex:
        print("ℹ️  " + ex)
    print("Relatório completo: %s" % (os.path.relpath(relatorio, raiz) if relatorio.startswith(raiz + os.sep)
                                       else relatorio))
    graves = cont["critico"] + cont["alto"]
    if resumo["nota"] is None:
        print("RESULTADO: INCONCLUSIVO")
        print("→ nenhuma camada pôde rodar: resolva o que a Cobertura diz em cada uma e rode de novo"
              + (" (já há %d achado(s) grave(s) listado(s) acima)" % graves if graves else ""))
        return 3
    if graves:
        print("RESULTADO: ACHADOS GRAVES")
        print("→ corrija o item 1 de \"O que corrigir primeiro\" (o RELATORIO.md diz onde e como) e rode de novo: "
              "bash sdd/bin/seguranca-motor.sh")
        return 1
    print("RESULTADO: SEM ACHADO GRAVE")
    print("→ leia o RELATORIO.md: a nota mede só o que foi testado; o que ficou parcial ou de fora está na Cobertura")
    return 0


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n; saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
