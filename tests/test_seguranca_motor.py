"""F43 — motor de nota de segurança (sdd/bin/seguranca-motor.sh e seguranca-motor.py).

Um caso por slug do DEFINE_F43_MOTOR_SEGURANCA (test_atNNN_<slug>; o gate conta pelo nome, e caso pulado não passa).
O laboratório (tests/fixtures/seguranca_lab.py) gera os repositórios com as falhas plantadas e as ferramentas falsas;
a camada 2 usa o Postgres de verdade deste computador (initdb e pg_ctl). As chaves são montadas na hora (LM-054).

Rodar: python3 -B -m unittest -v tests.test_seguranca_motor
O caso incidente_rdd_achado roda o gitleaks de verdade sobre o histórico do checkout em SDD_MOTOR_AMOSTRA_RDD.
"""
from __future__ import annotations

import http.server
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.parse
from pathlib import Path

_AQUI = os.path.dirname(os.path.abspath(__file__))
for _p in (_AQUI, os.path.join(_AQUI, "fixtures")):   # roda também como `-m unittest tests.test_seguranca_motor`
    if _p not in sys.path:
        sys.path.insert(0, _p)

from apoio import BASH, RAIZ, SEM_PATH_SEM_FERRAMENTA, path_restrito  # noqa: E402
import seguranca_lab as lab  # noqa: E402

SCRIPT = RAIZ / "sdd/bin/seguranca-motor.sh"
NUCLEO = RAIZ / "sdd/bin/seguranca-motor.py"
APOIO_MOTOR = RAIZ / "sdd/bin/seguranca-motor"
HOSTS_PROIBIDOS = ("rdd10" + ".com.br", "supa" + "base.co")   # montados aqui: nenhum domínio literal no repositório
CHAVES_FECHADAS = {"segredo_no_historico", "segredo_em_codigo_cliente", "env_versionado", "env_fora_gitignore",
                   "dependencia_vulneravel", "tabela_sem_rls", "politica_aberta", "grant_escrita_anon",
                   "definer_sem_search_path"}
CAMPOS = {"contrato", "versao_regua", "versao_motor", "repositorio", "commit", "ref", "app_url", "gerado_em",
          "contexto", "nota", "sem_nota_motivo", "teto", "cobertura", "contagem", "achados",
          "excecoes_desconsideradas", "evidencias"}


def _carregar_motor():
    spec = importlib.util.spec_from_file_location("seguranca_motor", str(NUCLEO))
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


MOTOR = _carregar_motor()
PGBIN = MOTOR.achar_pgbin()
SEM_POSTGRES = "Postgres (initdb e pg_ctl) não encontrado neste computador: a camada 2 não tem onde montar o banco"
_TMP = None
_CACHE = {}


def tmp() -> Path:
    global _TMP
    if _TMP is None:
        _TMP = Path(tempfile.mkdtemp(prefix="sdd-motor-")).resolve()
    return _TMP


def tearDownModule():
    if _TMP is not None:
        shutil.rmtree(str(_TMP), ignore_errors=True)


def novo(nome: str) -> Path:
    n = 0
    while (tmp() / ("%s-%d" % (nome, n))).exists():
        n += 1
    return tmp() / ("%s-%d" % (nome, n))


def ambiente(ferramentas=("gitleaks", "osv-scanner"), pgbin="real", extra=None) -> dict:
    """Ambiente isolado (HOME falso, git sem configuração global) com só as ferramentas pedidas no PATH."""
    falsas = tmp() / "falsas"
    if not falsas.exists():
        lab.criar_ferramentas_falsas(falsas)
    pasta = novo("path")
    path = path_restrito(pasta, ["git", "bash", "sh", "sed"],
                         extra={n: falsas / n for n in ferramentas if (falsas / n).exists()},
                         ausentes=[n for n in ("gitleaks", "osv-scanner") if n not in ferramentas])
    home = novo("home")
    home.mkdir()
    vazio = home / "gitconfig-vazio"
    vazio.write_text("", encoding="utf-8")
    base = {k: v for k, v in os.environ.items()
            if not k.startswith(("SDD_", "GITHUB_", "PG", "FALSO_", "GITLEAKS_", "PYTHON"))}
    env = dict(base, PATH=path, HOME=str(home), GIT_CONFIG_GLOBAL=str(vazio), GIT_CONFIG_NOSYSTEM="1",
               GIT_TERMINAL_PROMPT="0", NO_COLOR="1", FALSO_LOG=str(home / "falsas.log"))
    if pgbin == "real":
        env["SDD_MOTOR_PGBIN"] = PGBIN or str(novo("sem-postgres"))
    elif pgbin is not None:
        env["SDD_MOTOR_PGBIN"] = str(pgbin)
    env.update(extra or {})
    return env


class Rodada:
    def __init__(self, repo: Path, env: dict, args: list, rc: int, out: str, err: str, saida: Path, segundos: float):
        self.repo, self.env, self.args, self.rc, self.out, self.err = repo, env, args, rc, out, err
        self.saida, self.segundos = saida, segundos

    def arquivo(self, nome: str) -> str:
        return (self.saida / nome).read_text(encoding="utf-8")

    @property
    def resumo(self) -> dict:
        return json.loads(self.arquivo("resumo.json"))

    @property
    def relatorio(self) -> str:
        return self.arquivo("RELATORIO.md")

    def evidencia(self, n: str) -> dict:
        return json.loads(self.arquivo("evidencia-camada-%s.json" % n))

    def achado(self, chave: str, severidade: str = None):
        for a in self.resumo["achados"]:
            if a["chave"] == chave and (severidade is None or a["severidade"] == severidade):
                return a
        return None

    def chamadas(self, ferramenta: str) -> list:
        log = Path(self.env["FALSO_LOG"])
        if not log.exists():
            return []
        return [json.loads(l)[1:] for l in log.read_text(encoding="utf-8").splitlines()
                if json.loads(l)[0] == ferramenta]


def rodar(repo: Path, env: dict, *args, saida: Path = None, limite: int = 600) -> Rodada:
    args = list(args) + (["--saida", str(saida)] if saida else [])
    inicio = time.monotonic()
    r = subprocess.run([BASH, str(SCRIPT)] + args, cwd=str(repo), env=env, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, timeout=limite)
    return Rodada(repo, env, args, r.returncode, r.stdout.decode("utf-8", "replace"),
                  r.stderr.decode("utf-8", "replace"), saida or repo / "sdd/reports/seguranca",
                  time.monotonic() - inicio)


def compartilhada(nome: str) -> Rodada:
    """As rodadas que vários casos leem: feitas uma vez, na primeira vez que um caso precisa."""
    if nome in _CACHE:
        return _CACHE[nome]
    if nome == "falho":
        r = rodar(lab.criar_falho(novo("falho")), ambiente())
    elif nome == "corrigido":
        r = rodar(lab.criar_corrigido(novo("corrigido")), ambiente())
    elif nome.startswith("excecoes"):
        _, com, contexto = nome.split("-", 2)
        repo, _n = lab.criar_excecoes(novo("excecoes"), com_excecoes=(com == "com"))
        r = rodar(repo, ambiente(), "--contexto", contexto, saida=novo("saida"))
    else:
        raise KeyError(nome)
    _CACHE[nome] = r
    return r


def precisa_postgres(caso: unittest.TestCase) -> None:
    if not PGBIN:
        caso.skipTest(SEM_POSTGRES)


def validar_contrato(caso: unittest.TestCase, r: dict) -> None:
    """A Decision 3 do DESIGN, conferida campo a campo, sem usar o código do motor."""
    caso.assertEqual(set(r), CAMPOS)
    caso.assertEqual(r["contrato"], "rdd.seguranca.resumo/1")
    caso.assertRegex(r["versao_regua"], r"^r[0-9]{1,3}$")
    caso.assertRegex(r["versao_motor"], r"^\d+\.\d+\.\d+$")
    caso.assertLessEqual(len(r["versao_motor"]), 20)
    caso.assertRegex(r["repositorio"], r"^[A-Za-z0-9_.-]{1,39}/[A-Za-z0-9_.-]{1,100}$")
    caso.assertRegex(r["commit"], r"^[0-9a-f]{40}$")
    caso.assertTrue(r["ref"].startswith("refs/") and len(r["ref"]) <= 255, r["ref"])
    caso.assertTrue(r["app_url"] is None or (r["app_url"].startswith("https://") and len(r["app_url"]) <= 300))
    caso.assertRegex(r["gerado_em"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    caso.assertIn(r["contexto"], ("local", "actions-oidc"))
    for campo in ("nota", "teto"):
        v = r[campo]
        if v is None and campo == "nota":
            continue
        caso.assertIsInstance(v, float)
        caso.assertTrue(0 <= v <= 10)
        caso.assertRegex(json.dumps(v), r"^\d{1,2}\.\d$")
    caso.assertIn(r["sem_nota_motivo"], (None, "nada_testado"))
    caso.assertEqual(set(r["cobertura"]), {"1", "2"})
    for c in r["cobertura"].values():
        caso.assertEqual(set(c), {"estado", "motivo"})
        caso.assertIn(c["estado"], ("concluida", "parcial", "nao_testada", "nao_se_aplica"))
        caso.assertTrue(c["motivo"] is None or re.match(r"^[a-z_]{1,40}$", c["motivo"]))
    caso.assertEqual(set(r["contagem"]), {"critico", "alto", "medio", "baixo"})
    caso.assertTrue(all(isinstance(v, int) and v >= 0 for v in r["contagem"].values()))
    caso.assertLessEqual(len(r["achados"]), 50)
    ordem = ["critico", "alto", "medio", "baixo"]
    for a in r["achados"]:
        caso.assertEqual(set(a), {"chave", "camada", "severidade", "contagem"})
        caso.assertIn(a["chave"], CHAVES_FECHADAS)
        caso.assertIn(a["camada"], ("1", "2"))
        caso.assertIn(a["severidade"], ordem)
        caso.assertTrue(isinstance(a["contagem"], int) and a["contagem"] >= 1)
    chaves = [(a["camada"], ordem.index(a["severidade"]), a["chave"]) for a in r["achados"]]
    caso.assertEqual(chaves, sorted(chaves))
    caso.assertTrue(isinstance(r["excecoes_desconsideradas"], int) and r["excecoes_desconsideradas"] >= 0)
    caso.assertEqual(set(r["evidencias"]), {"1", "2"})
    for v in r["evidencias"].values():
        caso.assertTrue(v is None or re.match(r"^[0-9a-f]{64}$", v), v)


class Proxy:
    """Proxy HTTP local que só anota o host de cada pedido (CONNECT ou URL absoluta) e recusa."""

    def __init__(self):
        self.hosts = []
        dono = self

        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _anota(self):
                if self.command == "CONNECT":
                    dono.hosts.append(self.path.rsplit(":", 1)[0].lower())
                else:
                    dono.hosts.append((urllib.parse.urlsplit(self.path).hostname or self.headers.get("Host", "")).lower())
                self.send_response(403)
                self.send_header("Content-Length", "0")
                self.end_headers()

            do_CONNECT = do_GET = do_POST = do_HEAD = do_PUT = _anota

        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = "http://127.0.0.1:%d" % self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def fecha(self):
        self.srv.shutdown()
        self.srv.server_close()


def cobertura(e1: str, e2: str) -> dict:
    return {"1": {"estado": e1, "motivo": None}, "2": {"estado": e2, "motivo": None}}


def achado(severidade: str, contagem: int = 1, chave: str = "tabela_sem_rls") -> dict:
    return {"chave": chave, "camada": "2", "severidade": severidade, "contagem": contagem}


@unittest.skipIf(*SEM_PATH_SEM_FERRAMENTA)
class Motor(unittest.TestCase):
    maxDiff = None

    # ── AT-001 ─────────────────────────────────────────────────────────────────────────────────────────────────────
    def test_at001_grava_relatorio_e_resumo(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        padrao = r.repo / "sdd" / "reports" / "seguranca"
        self.assertTrue((padrao / "RELATORIO.md").is_file(), r.out)
        self.assertTrue((padrao / "resumo.json").is_file())
        self.assertEqual(r.relatorio.splitlines()[0], "# Rodada de estudo (na sua máquina) — não é a rodada oficial")
        self.assertEqual(r.out.splitlines()[0], "Rodada de estudo (na sua máquina) — não é a rodada oficial")
        self.assertIn("Ela mede o que foi testado; não garante que o app esteja livre de falhas.", r.out)
        self.assertIn("Ela mede o que foi testado; não garante que o app esteja livre de falhas.", r.relatorio)
        self.assertNotRegex(r.out + r.relatorio, r"(?i)\bseguro\b")
        self.assertIn("## Cobertura", r.relatorio)
        self.assertLess(r.relatorio.index("## Cobertura"), r.relatorio.index("## O que corrigir primeiro"))
        self.assertLess(r.relatorio.index("## O que corrigir primeiro"), r.relatorio.index("## Todos os achados"))
        linhas = r.out.strip().splitlines()
        self.assertTrue(linhas[-2].startswith("RESULTADO: ") and linhas[-1].startswith("→ "), r.out)
        self.assertEqual(r.resumo["contexto"], "local")

    def test_at001_contrato_campos_exatos(self):
        precisa_postgres(self)
        for nome in ("falho", "corrigido", "excecoes-com-actions-oidc"):
            with self.subTest(rodada=nome):
                r = compartilhada(nome)
                validar_contrato(self, r.resumo)
                bruto = r.arquivo("resumo.json")
                self.assertEqual(bruto, json.dumps(json.loads(bruto), sort_keys=True, ensure_ascii=False, indent=2)
                                 + "\n")
                self.assertEqual(r.resumo["versao_regua"], "r1")
                self.assertEqual(r.resumo["versao_motor"], "1.0.0")
                self.assertEqual(r.resumo["commit"], subprocess.run(
                    ["git", "-C", str(r.repo), "rev-parse", "HEAD"], stdout=subprocess.PIPE).stdout.decode().strip())
                self.assertEqual(r.resumo["ref"], "refs/heads/main")
                for n in ("1", "2"):
                    if r.resumo["evidencias"][n]:
                        texto = r.arquivo("evidencia-camada-%s.json" % n)
                        self.assertEqual(MOTOR.sha256(json.loads(texto)), r.resumo["evidencias"][n])
        self.assertEqual(compartilhada("excecoes-com-actions-oidc").resumo["contexto"], "actions-oidc")

    def test_at001_app_url_do_slot(self):
        precisa_postgres(self)
        self.assertEqual(compartilhada("falho").resumo["app_url"], "https://app.example.com")
        self.assertIsNone(compartilhada("corrigido").resumo["app_url"])
        repo = lab.criar_falho(novo("falho-http"), app_url="http://app.example.com")
        shutil.rmtree(str(repo / "supabase"))
        self.assertIsNone(rodar(repo, ambiente()).resumo["app_url"])

    def test_at001_exit_0_sem_grave(self):
        precisa_postgres(self)
        r = compartilhada("corrigido")
        self.assertEqual(r.rc, 0, r.out + r.err)
        self.assertIn("RESULTADO: SEM ACHADO GRAVE", r.out)
        self.assertEqual(r.resumo["contagem"]["critico"] + r.resumo["contagem"]["alto"], 0)

    def test_at001_exit_1_com_critico(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        self.assertEqual(r.rc, 1, r.out + r.err)
        self.assertIn("RESULTADO: ACHADOS GRAVES", r.out)
        self.assertGreater(r.resumo["contagem"]["critico"], 0)

    def test_at001_exit_3_sem_camada(self):
        repo = lab.criar_corrigido(novo("sem-ferramentas"))
        r = rodar(repo, ambiente(ferramentas=(), pgbin=novo("sem-postgres")))
        self.assertEqual(r.rc, 3, r.out + r.err)
        self.assertIn("RESULTADO: INCONCLUSIVO", r.out)
        self.assertIn("nenhuma camada pôde rodar", r.out)
        self.assertIsNone(r.resumo["nota"])
        self.assertEqual(r.resumo["sem_nota_motivo"], "nada_testado")
        self.assertEqual(r.resumo["cobertura"]["1"], {"estado": "nao_testada", "motivo": "gitleaks_ausente"})
        self.assertEqual(r.resumo["cobertura"]["2"], {"estado": "nao_testada", "motivo": "postgres_ausente"})
        self.assertIn("brew install gitleaks", r.out)
        self.assertIn("brew install postgresql@17", r.out)

    def test_at001_exit_64_uso(self):
        repo = lab.criar_corrigido(novo("uso"))
        sem_git = novo("sem-git")
        sem_git.mkdir()
        casos = ((["--contexto", "producao"], repo), (["--nada"], repo), (["--saida"], repo),
                 (["--raiz", str(novo("nao-existe"))], repo), ([], sem_git))
        for args, cwd in casos:
            with self.subTest(args=args):
                r = rodar(cwd, ambiente(), *args)
                self.assertEqual(r.rc, 64, r.out + r.err)
                self.assertIn("RESULTADO: ERRO DE USO", r.out)
                self.assertRegex(r.out, r"(?m)^→ \S")
        self.assertFalse((repo / "sdd" / "reports").exists())
        self.assertEqual(list(sem_git.iterdir()), [])
        vazio = novo("sem-commit")
        vazio.mkdir()
        subprocess.run(["git", "init", "-q", str(vazio)], check=True)
        r = rodar(vazio, ambiente())
        self.assertEqual(r.rc, 64)
        self.assertIn("primeiro commit", r.out)

    def test_at001_zero_rede_rdd(self):
        precisa_postgres(self)
        proxy = Proxy()
        try:
            proxies = {k: proxy.url for k in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY",
                                              "all_proxy")}
            env = ambiente(extra=dict(proxies, NO_PROXY="", no_proxy=""))
            r = rodar(lab.criar_falho(novo("rede")), env)
        finally:
            proxy.fecha()
        self.assertEqual(r.rc, 1, r.out + r.err)
        self.assertEqual(r.resumo["cobertura"]["2"]["estado"], "concluida")
        rdd = [h for h in proxy.hosts if any(h == p or h.endswith("." + p) for p in HOSTS_PROIBIDOS)]
        self.assertEqual(rdd, [], proxy.hosts)
        # 2ª barreira: nenhum endereço literal de domínio proibido no código e na configuração do motor
        arquivos = [SCRIPT, NUCLEO] + sorted(APOIO_MOTOR.iterdir())
        for arq in arquivos:
            texto = arq.read_text(encoding="utf-8").lower()
            for host in re.findall(r"https?://([a-z0-9.-]+)", texto):
                self.assertFalse(any(host == p or host.endswith("." + p) for p in HOSTS_PROIBIDOS), (arq, host))
            for p in HOSTS_PROIBIDOS:
                self.assertNotIn(p, texto, arq)

    # ── AT-002 ─────────────────────────────────────────────────────────────────────────────────────────────────────
    def test_at002_gitleaks_ausente_nao_testada(self):
        repo = lab.criar_com_migrations(novo("limpo"), {})
        r = rodar(repo, ambiente(ferramentas=("osv-scanner",)))
        self.assertEqual(r.resumo["cobertura"]["1"], {"estado": "nao_testada", "motivo": "gitleaks_ausente"})
        self.assertIn("o gitleaks não está instalado", r.out)
        self.assertIn("brew install gitleaks", r.relatorio)
        self.assertIn("winget install Gitleaks.Gitleaks", r.relatorio)
        self.assertIsNone(r.resumo["nota"])
        self.assertNotIn("✅ testado — Camada 1", r.out)

    def test_at002_osv_ausente_parcial(self):
        repo = lab.criar_com_migrations(novo("limpo"), {})
        r = rodar(repo, ambiente(ferramentas=("gitleaks",)))
        self.assertEqual(r.resumo["cobertura"]["1"], {"estado": "parcial", "motivo": "osv_ausente"})
        self.assertEqual(r.resumo["teto"], 6.5)
        self.assertEqual(r.resumo["nota"], 6.5)
        self.assertIn("o osv-scanner não está instalado", r.out)
        self.assertIn("A nota não passa de 6,5", r.out)

    def test_at002_banco_falha_nao_testada(self):
        repo = lab.criar_corrigido(novo("banco-falha"))
        r = rodar(repo, ambiente(pgbin=lab.postgres_falso(novo("pg-falso"))))
        self.assertEqual(r.resumo["cobertura"]["2"], {"estado": "nao_testada", "motivo": "banco_nao_montou"})
        self.assertIsNone(r.resumo["evidencias"]["2"])
        self.assertEqual(r.resumo["teto"], 7.5)
        self.assertIn("A nota não passa de 7,5", r.out)
        self.assertIn("initdb --version", r.relatorio)

    def test_at002_tempo_estourado_parcial(self):
        precisa_postgres(self)
        repo = lab.criar_com_migrations(novo("lento"), {
            "001_tabela.sql": "create table public.t (id int primary key);\n"
                              "alter table public.t enable row level security;\n"
                              "revoke insert, update, delete on public.t from anon;\n",
            "002_lenta.sql": "select pg_sleep(25);\n",
            "003_depois.sql": "create table public.nunca (id int);\n"})
        r = rodar(repo, ambiente(extra={"SDD_MOTOR_TETO_BANCO_S": "8"}))
        self.assertEqual(r.resumo["cobertura"]["2"], {"estado": "parcial", "motivo": "tempo_estourado"})
        self.assertLess(r.segundos, 25, "o teto não cortou a migration lenta")
        ev = r.evidencia("2")
        self.assertEqual(ev["migrations"]["aplicadas"], 1)
        self.assertNotIn("public.nunca", json.dumps(ev))
        self.assertIn("montar o banco passou de", r.out)
        # o teto só baixa: um valor acima do padrão não o aumenta
        self.assertEqual(MOTOR.teto("BANCO", 180), 180)

    def test_at002_nunca_concluida_sem_rodar(self):
        repo = lab.criar_corrigido(novo("falhas"))
        sem_pg = novo("sem-postgres")
        casos = (
            ({"FALSO_GITLEAKS": "falha"}, "1", "nao_testada", "gitleaks_falhou"),
            ({"FALSO_GITLEAKS": "lento", "SDD_MOTOR_TETO_GITLEAKS_S": "2"}, "1", "nao_testada",
             "gitleaks_tempo_estourado"),
            ({"FALSO_OSV": "falha"}, "1", "parcial", "osv_falhou"),
            ({"FALSO_OSV": "lento", "SDD_MOTOR_TETO_OSV_S": "2"}, "1", "parcial", "osv_tempo_estourado"),
            ({}, "2", "nao_testada", "postgres_ausente"),
        )
        for extra, camada, estado, motivo in casos:
            with self.subTest(motivo=motivo):
                r = rodar(repo, ambiente(pgbin=sem_pg, extra=extra), saida=novo("saida"))
                self.assertEqual(r.resumo["cobertura"][camada], {"estado": estado, "motivo": motivo})
                self.assertNotEqual(r.resumo["cobertura"][camada]["estado"], "concluida")
                self.assertLess(r.resumo["teto"], 10.0)
                self.assertTrue(r.resumo["nota"] is None or r.resumo["nota"] <= r.resumo["teto"])
                self.assertIn(MOTOR.MOTIVOS[motivo][0], r.relatorio)

    # ── AT-003 ─────────────────────────────────────────────────────────────────────────────────────────────────────
    def test_at003_segredo_no_historico_removido(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        a = r.achado("segredo_no_historico")
        self.assertEqual((a["camada"], a["severidade"]), ("1", "critico"))
        self.assertFalse((r.repo / "scripts" / "deploy.sh").exists())
        removidos = {g["RuleID"] for g in r.evidencia("1")["gitleaks"] if g["File"] == "scripts/deploy.sh"}
        self.assertEqual(removidos, {"stripe-access-token", "aws-access-token"})
        self.assertIn("`scripts/deploy.sh:2` (o arquivo já saiu do código, mas o commit continua no histórico)",
                      r.relatorio)

    def test_at003_next_public_secret(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        a = r.achado("segredo_em_codigo_cliente")
        self.assertEqual((a["camada"], a["severidade"]), ("1", "critico"))
        oc = r.evidencia("1")["regras_proprias"]["segredo_em_codigo_cliente"]
        env_local = [(o["linha"], o["tipo"]) for o in oc if o["arquivo"] == ".env.local"]
        self.assertEqual(env_local, [
            (1, "variável pública NEXT_PUBLIC_SUPABASE_SERVICE" + "_ROLE_KEY com nome de segredo"),
            (2, "variável pública VITE_OPENAI_KEY com valor de chave secreta")])

    def test_at003_chave_em_arquivo_cliente(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        oc = r.evidencia("1")["regras_proprias"]["segredo_em_codigo_cliente"]
        self.assertIn({"arquivo": "src/lib/supabase.ts", "linha": 2,
                       "tipo": "chave secreta do Supabase em arquivo do navegador"}, oc)
        self.assertIn("`src/lib/supabase.ts:2` — chave secreta do Supabase em arquivo do navegador", r.relatorio)
        self.assertEqual(r.achado("segredo_em_codigo_cliente")["contagem"], 3)

    def test_at003_env_versionado(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        self.assertEqual(r.achado("env_versionado"), {"chave": "env_versionado", "camada": "1", "severidade": "alto",
                                                       "contagem": 1})
        self.assertEqual(r.evidencia("1")["regras_proprias"]["env_versionado"], [".env"])
        self.assertIsNone(compartilhada("corrigido").achado("env_versionado"))

    def test_at003_env_fora_gitignore(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        self.assertEqual(r.achado("env_fora_gitignore"), {"chave": "env_fora_gitignore", "camada": "1",
                                                           "severidade": "alto", "contagem": 1})
        self.assertEqual(r.evidencia("1")["regras_proprias"]["env_fora_gitignore"], [".env.local"])
        c = compartilhada("corrigido")
        self.assertTrue((c.repo / ".env.local").is_file())
        self.assertIsNone(c.achado("env_fora_gitignore"))

    def test_at003_dependencia_vulneravel(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        self.assertEqual(r.achado("dependencia_vulneravel"), {"chave": "dependencia_vulneravel", "camada": "1",
                                                               "severidade": "alto", "contagem": 1})
        self.assertIn("lodash@4.17.20", r.relatorio)
        self.assertIn("corrigida em 4.17.21", r.relatorio)
        self.assertIsNone(compartilhada("corrigido").achado("dependencia_vulneravel"))

    def test_at003_valor_nunca_gravado(self):
        precisa_postgres(self)
        r = compartilhada("falho")
        # o gitleaks falso devolveu os segredos (com o campo Secret preenchido): o motor os recebeu e os descartou
        self.assertEqual(len(r.evidencia("1")["gitleaks"]), 3)
        for g in r.evidencia("1")["gitleaks"]:
            self.assertFalse({"Secret", "Match", "Email", "Author", "Message"} & set(g), g)
        gravado = lab.ler_arquivos(r.saida) + r.out + r.err
        for formato, valor in lab.chaves("a").items():
            with self.subTest(formato=formato):
                self.assertNotIn(valor, gravado)
                self.assertNotIn(valor[-12:], gravado)

    def test_at003_incidente_rdd_achado(self):
        amostra = os.environ.get("SDD_MOTOR_AMOSTRA_RDD")
        if not amostra:
            self.skipTest("SDD_MOTOR_AMOSTRA_RDD vazia: sem checkout de amostra para o gitleaks de verdade")
        real = shutil.which("gitleaks")
        self.assertIsNotNone(real, "o gitleaks de verdade não está no PATH")
        pasta = novo("path-real")
        env = ambiente(ferramentas=(), pgbin=novo("sem-postgres"))
        env["PATH"] = path_restrito(pasta, ["git", "bash", "sh", "sed"], extra={"gitleaks": Path(real)})
        r = rodar(Path(amostra), env, "--contexto", "actions-oidc", "--raiz", amostra, saida=novo("saida-amostra"),
                  limite=900)
        self.assertEqual(r.resumo["cobertura"]["1"]["motivo"] in (None, "osv_ausente"), True, r.out)
        a = r.achado("segredo_no_historico", "critico")
        self.assertIsNotNone(a, r.out)
        self.assertGreaterEqual(a["contagem"], 1)
        self.assertEqual(r.rc, 1)

    # ── AT-004 ─────────────────────────────────────────────────────────────────────────────────────────────────────
    def catalogo(self, nome: str) -> list:
        r = compartilhada(nome)
        self.assertEqual(r.resumo["cobertura"]["2"], {"estado": "concluida", "motivo": None}, r.out)
        return r.evidencia("2")["catalogo"]

    def test_at004_tabela_sem_rls(self):
        precisa_postgres(self)
        cat = self.catalogo("falho")
        self.assertEqual([o for c, o in cat if c == "tabela_sem_rls"], ["public.clientes"])
        self.assertEqual(compartilhada("falho").achado("tabela_sem_rls")["severidade"], "critico")
        self.assertEqual([o for c, o in self.catalogo("corrigido") if c == "tabela_sem_rls"], [])

    def test_at004_politica_true_anon(self):
        precisa_postgres(self)
        cat = self.catalogo("falho")
        self.assertEqual([o for c, o in cat if c == "politica_aberta"], ["public.pedidos (le tudo)"])
        self.assertEqual(compartilhada("falho").achado("politica_aberta")["severidade"], "critico")

    def test_at004_grant_escrita_anon(self):
        precisa_postgres(self)
        cat = self.catalogo("falho")
        self.assertEqual([o for c, o in cat if c == "grant_escrita_anon"], ["public.clientes", "public.pedidos"])
        self.assertEqual(compartilhada("falho").achado("grant_escrita_anon")["severidade"], "alto")
        self.assertEqual(self.catalogo("corrigido"), [])

    def test_at004_definer_sem_search_path(self):
        precisa_postgres(self)
        cat = self.catalogo("falho")
        self.assertEqual([o for c, o in cat if c == "definer_sem_search_path"], ["public.saldo()"])
        self.assertEqual(compartilhada("falho").achado("definer_sem_search_path")["severidade"], "alto")
        self.assertIn("security definer set search_path", lab.MIGRATIONS_CORRIGIDO["02_saldo.sql"])

    def test_at004_politica_desfeita_zero_achado(self):
        precisa_postgres(self)
        self.assertIn("using (true)", lab.MIGRATIONS_FALHO["03_notas.sql"])
        cat = self.catalogo("falho")
        self.assertEqual([o for _c, o in cat if "notas" in o], [])

    def test_at004_le_catalogo_nao_texto(self):
        precisa_postgres(self)
        texto = "".join(lab.MIGRATIONS_FALHO.values())
        self.assertEqual(texto.count("using (true)"), 2)
        cat = self.catalogo("falho")
        self.assertEqual(len([1 for c, _o in cat if c == "politica_aberta"]), 1)
        # recibos nasceu sem a regra por linha e com escrita do visitante; a migration seguinte fechou as duas
        self.assertEqual([o for _c, o in cat if "recibos" in o], [])
        sql = (APOIO_MOTOR / "catalogo.sql").read_text(encoding="utf-8")
        tabelas = set(re.findall(r"\b(?:from|join)\s+([a-z_]+\.[a-z_]+)", sql))
        self.assertTrue(tabelas <= {"pg_catalog.pg_class", "pg_catalog.pg_namespace", "pg_catalog.pg_policies",
                                    "pg_catalog.pg_proc", "pg_catalog.unnest"}, tabelas)

    def test_at004_migration_sem_superusuario(self):
        precisa_postgres(self)
        marcas = novo("marcas")
        marcas.mkdir()
        programa, meta = marcas / "copy-to-program", marcas / "meta-comando-psql"
        repo = lab.criar_com_migrations(novo("superusuario"), {
            "001_tabela.sql": "create table public.t (id int primary key);\n"
                              "alter table public.t enable row level security;\n"
                              "revoke insert, update, delete on public.t from anon;\n",
            "002_programa.sql": "copy (select 1) to program 'touch %s';\n" % programa,
            "003_psql.sql": "\\! touch %s\nselect 1;\n" % meta})
        r = rodar(repo, ambiente())
        self.assertFalse(programa.exists(), "COPY TO PROGRAM executou comando no computador")
        self.assertFalse(meta.exists(), "meta-comando do psql executou comando no computador")
        self.assertEqual(r.resumo["cobertura"]["2"], {"estado": "parcial", "motivo": "migration_falhou"})
        falharam = {f["migration"]: f["classe"] for f in r.evidencia("2")["migrations"]["falharam"]}
        self.assertEqual(set(falharam), {"002_programa.sql", "003_psql.sql"})
        self.assertIn("superusuário", falharam["002_programa.sql"])
        self.assertIn("`002_programa.sql`", r.relatorio)

    # ── AT-005 ─────────────────────────────────────────────────────────────────────────────────────────────────────
    def test_at005_sem_achado_dez(self):
        self.assertEqual(MOTOR.calcular_nota([], cobertura("concluida", "concluida")),
                         {"nota": 10.0, "teto": 10.0, "sem_nota_motivo": None})
        precisa_postgres(self)
        r = compartilhada("corrigido")
        self.assertEqual(r.resumo["achados"], [])
        self.assertEqual(r.resumo["cobertura"], cobertura("concluida", "concluida"))
        self.assertEqual(r.resumo["nota"], 10.0)
        self.assertIn("Nota 10,0 de 10", r.out)

    def test_at005_critico_ate_dois(self):
        cob = cobertura("concluida", "concluida")
        self.assertEqual(MOTOR.calcular_nota([achado("critico")], cob)["nota"], 2.0)
        for extra in ([], [achado("baixo", 1, "definer_sem_search_path")], [achado("critico", 5)]):
            with self.subTest(extra=extra):
                self.assertLessEqual(MOTOR.calcular_nota([achado("critico")] + extra, cob)["nota"], 2.0)
        self.assertEqual(MOTOR.calcular_nota([achado("critico")], cobertura("concluida", "parcial"))["nota"], 2.0)

    def test_at005_alto_ate_cinco(self):
        cob = cobertura("concluida", "concluida")
        self.assertEqual(MOTOR.calcular_nota([achado("alto")], cob)["nota"], 5.0)
        self.assertEqual(MOTOR.calcular_nota([achado("alto"), achado("medio", 1, "politica_aberta")], cob)["nota"], 5.0)
        self.assertEqual(MOTOR.calcular_nota([achado("alto", 3)], cob)["nota"], 5.0)
        self.assertEqual(MOTOR.calcular_nota([achado("alto", 4)], cob)["nota"], 5.0)
        self.assertEqual(MOTOR.calcular_nota([achado("medio")], cob)["nota"], 9.5)

    def test_at005_teto_nao_testada(self):
        for estado in ("nao_testada", "nao_se_aplica"):
            with self.subTest(estado=estado):
                self.assertEqual(MOTOR.calcular_nota([], cobertura("concluida", estado)),
                                 {"nota": 7.5, "teto": 7.5, "sem_nota_motivo": None})
                self.assertEqual(MOTOR.calcular_nota([], cobertura(estado, "concluida"))["nota"], 7.5)

    def test_at005_teto_parcial(self):
        self.assertEqual(MOTOR.calcular_nota([], cobertura("parcial", "concluida")),
                         {"nota": 9.0, "teto": 9.0, "sem_nota_motivo": None})
        self.assertEqual(MOTOR.calcular_nota([], cobertura("parcial", "parcial"))["nota"], 8.0)
        self.assertEqual(MOTOR.calcular_nota([], cobertura("parcial", "nao_testada"))["nota"], 6.5)

    def test_at005_sem_nota_nada_testado(self):
        for e1, e2 in (("nao_testada", "nao_testada"), ("nao_testada", "nao_se_aplica"),
                       ("nao_se_aplica", "nao_se_aplica")):
            with self.subTest(estados=(e1, e2)):
                n = MOTOR.calcular_nota([achado("alto")], cobertura(e1, e2))
                self.assertIsNone(n["nota"])
                self.assertEqual(n["sem_nota_motivo"], "nada_testado")
                self.assertEqual(n["teto"], 5.0)

    def test_at005_arredonda_uma_casa(self):
        cob = cobertura("concluida", "concluida")
        self.assertEqual(MOTOR.calcular_nota([achado("medio"), achado("baixo", 1, "politica_aberta")], cob)["nota"],
                         9.4)
        self.assertEqual(MOTOR.calcular_nota([achado("baixo", 9)], cob)["nota"], 9.7)
        vistos = set()
        for m in range(4):
            for b in range(4):
                for e1 in ("concluida", "parcial", "nao_testada"):
                    lista = ([achado("medio", m)] if m else []) + ([achado("baixo", b, "politica_aberta")] if b else [])
                    n = MOTOR.calcular_nota(lista, cobertura(e1, "concluida"))["nota"]
                    vistos.add(n)
                    self.assertRegex(json.dumps(n), r"^\d{1,2}\.\d$")
                    self.assertEqual(n, round(n, 1))
        self.assertGreater(len(vistos), 10)

    def test_at005_mesmo_commit_mesmo_resumo(self):
        precisa_postgres(self)
        primeira = compartilhada("falho")
        antes = primeira.arquivo("resumo.json")
        segunda = rodar(primeira.repo, primeira.env)
        depois = segunda.arquivo("resumo.json")
        tira = lambda t: re.sub(r'"gerado_em": "[^"]+"', '"gerado_em": "-"', t)
        self.assertEqual(tira(antes), tira(depois))
        self.assertTrue((segunda.saida / "RELATORIO.anterior.md").is_file())
        self.assertIn("Nota antes · agora: 0,0 → 0,0", segunda.out)
        _CACHE["falho"] = segunda

    # ── AT-011 ─────────────────────────────────────────────────────────────────────────────────────────────────────
    def gitleaks_achou(self, r: Rodada) -> set:
        return {(g["File"], g["RuleID"]) for g in r.evidencia("1")["gitleaks"]}

    def test_at011_gitleaksignore_ignorado(self):
        r = compartilhada("excecoes-com-actions-oidc")
        self.assertTrue((r.repo / ".gitleaksignore").is_file())
        self.assertIn(("config/chaves.txt", "stripe-access-token"), self.gitleaks_achou(r))
        chamada = r.chamadas("gitleaks")[0]
        self.assertEqual(chamada[chamada.index("--config") + 1], str(APOIO_MOTOR / "gitleaks.toml"))
        ignorar = chamada[chamada.index("--gitleaks-ignore-path") + 1]
        self.assertNotEqual(Path(ignorar).resolve().parent, r.repo.resolve())

    def test_at011_allowlist_toml_ignorada(self):
        r = compartilhada("excecoes-com-actions-oidc")
        self.assertTrue((r.repo / ".gitleaks.toml").is_file())
        self.assertIn(("segredos/aws.txt", "aws-access-token"), self.gitleaks_achou(r))

    def test_at011_osv_toml_ignorado(self):
        r = compartilhada("excecoes-com-actions-oidc")
        self.assertTrue((r.repo / "osv-scanner.toml").is_file())
        self.assertEqual(r.achado("dependencia_vulneravel")["severidade"], "alto")
        chamada = r.chamadas("osv-scanner")[0]
        self.assertEqual(chamada[chamada.index("--config") + 1], str(APOIO_MOTOR / "osv-scanner.toml"))

    def test_at011_comentario_allow_ignorado(self):
        r = compartilhada("excecoes-com-actions-oidc")
        self.assertIn("gitleaks:allow", (r.repo / "scripts" / "carga.sh").read_text(encoding="utf-8"))
        self.assertIn(("scripts/carga.sh", "supabase-secret-key"), self.gitleaks_achou(r))

    def test_at011_conta_excecoes(self):
        r = compartilhada("excecoes-com-actions-oidc")
        self.assertEqual(r.resumo["excecoes_desconsideradas"], 4)
        self.assertIn("4 exceção(ões) do seu repositório", r.relatorio)
        self.assertIn("não valem na rodada oficial: quem é avaliado não escolhe o que a avaliação ignora", r.relatorio)
        self.assertEqual(compartilhada("excecoes-sem-actions-oidc").resumo["excecoes_desconsideradas"], 0)

    def test_at011_mesma_nota_sem_excecoes(self):
        com = compartilhada("excecoes-com-actions-oidc").resumo
        sem = compartilhada("excecoes-sem-actions-oidc").resumo
        for campo in ("nota", "teto", "achados", "contagem", "cobertura"):
            self.assertEqual(com[campo], sem[campo], campo)
        self.assertEqual(com["achados"][0], {"chave": "segredo_no_historico", "camada": "1", "severidade": "critico",
                                             "contagem": 3})

    def test_at011_local_respeita_excecoes(self):
        r = compartilhada("excecoes-com-local")
        self.assertIsNone(r.achado("segredo_no_historico"))
        self.assertIsNone(r.achado("dependencia_vulneravel"))
        self.assertEqual(r.resumo["excecoes_desconsideradas"], 0)
        self.assertIn("valem nesta rodada de estudo; a rodada oficial vai ignorá-las", r.relatorio)
        self.assertIn("valem nesta rodada de estudo; a rodada oficial vai ignorá-las", r.out)
        self.assertEqual(r.resumo["nota"], 7.5)


@unittest.skipIf(*SEM_PATH_SEM_FERRAMENTA)
class RevisaoF43(unittest.TestCase):
    """Achados graves da revisão externa do F43 (04/12): cada caso falhou no código anterior."""

    def test_at001_saida_com_atalho_no_arquivo_nao_escreve_fora(self):
        repo = lab.criar_corrigido(novo("atalho-arquivo"))
        fora = novo("alvo-fora")
        fora.mkdir()
        alvo = fora / "nao-mexer.txt"
        alvo.write_text("original\n", encoding="utf-8")
        pasta = repo / "sdd/reports/seguranca"
        pasta.mkdir(parents=True)
        for nome in ("RELATORIO.md", "RELATORIO.anterior.md", "resumo.json", "RELATORIO.md.tmp", "resumo.json.tmp",
                     "evidencia-camada-1.json.tmp", "RELATORIO.anterior.md.tmp"):
            os.symlink(str(alvo), str(pasta / nome))
        lab._commit(repo, "atalhos versionados na pasta de saída")
        r = rodar(repo, ambiente(ferramentas=(), pgbin=novo("sem-pg-atalho")))
        self.assertEqual(alvo.read_text(encoding="utf-8"), "original\n", r.out + r.err)
        self.assertFalse((pasta / "RELATORIO.md").is_symlink())
        self.assertIn("contrato", (pasta / "resumo.json").read_text(encoding="utf-8"))

    def test_at001_saida_com_atalho_na_pasta_recusa(self):
        repo = lab.criar_corrigido(novo("atalho-pasta"))
        fora = novo("pasta-fora")
        fora.mkdir()
        (repo / "sdd/reports").mkdir(parents=True)
        os.symlink(str(fora), str(repo / "sdd/reports/seguranca"))
        lab._commit(repo, "pasta de saída é atalho")
        r = rodar(repo, ambiente(ferramentas=(), pgbin=novo("sem-pg-atalho-pasta")))
        self.assertEqual(r.rc, 64, r.out + r.err)
        self.assertIn("atalho", r.out)
        self.assertEqual(list(fora.iterdir()), [])

    def test_at003_arquivo_cliente_acima_de_1mib_e_lido(self):
        repo = lab.criar_corrigido(novo("cliente-grande"))
        k = lab.chaves("b")
        lab._escreve(repo, {"src/bundle.js": ("// " + "x" * 120 + "\n") * 12000
                            + "const k = '%s'\n" % k["supabase"]})
        lab._commit(repo, "bundle grande")
        r = rodar(repo, ambiente(ferramentas=(), pgbin=novo("sem-pg-grande")))
        self.assertIsNotNone(r.achado("segredo_em_codigo_cliente"), r.out + r.err)
        self.assertIn("src/bundle.js", r.relatorio)

    def test_at002_arquivo_cliente_acima_do_teto_deixa_parcial(self):
        repo = lab.criar_corrigido(novo("cliente-enorme"))
        with open(str(repo / "src" / "enorme.js"), "w", encoding="utf-8") as f:
            f.write(("// " + "y" * 1000 + "\n") * (17 * 1024))
        lab._commit(repo, "bundle enorme")
        r = rodar(repo, ambiente(ferramentas=("gitleaks", "osv-scanner"), pgbin=novo("sem-pg-enorme")))
        self.assertEqual(r.resumo["cobertura"]["1"], {"estado": "parcial", "motivo": "arquivo_grande"}, r.out + r.err)
        self.assertIn("src/enorme.js", r.relatorio)

    def test_at001_exit_3_sem_camada_mesmo_com_grave(self):
        repo = lab.criar_corrigido(novo("sem-camada-com-grave"))
        lab._escreve(repo, {"src/chave.ts": "export const k = '%s'\n" % lab.chaves("b")["supabase"]})
        lab._commit(repo, "chave no navegador")
        r = rodar(repo, ambiente(ferramentas=(), pgbin=novo("sem-pg-grave")))
        self.assertIsNone(r.resumo["nota"])
        self.assertEqual(r.rc, 3, r.out + r.err)
        self.assertIn("RESULTADO: INCONCLUSIVO", r.out)

    def test_at011_gitleaksignore_da_raiz_nao_vale_no_oidc(self):
        r = compartilhada("excecoes-com-actions-oidc")
        self.assertIn(("config/chaves.txt", "stripe-access-token"), Motor.gitleaks_achou(None, r))
        alvo = r.chamadas("gitleaks")[0][-1]
        self.assertNotEqual(Path(alvo).resolve(), r.repo.resolve())


if __name__ == "__main__":
    unittest.main()
