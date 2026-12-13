"""F63 — a skill sdd-seguranca-plataforma no SDD Open (DEFINE_SEGURANCA_PLATAFORMA, AT-001 a AT-010).

As provas de comportamento da skill são em Node (tests/seguranca_plataforma/*.test.mjs, `node --test`); esta ponte roda
todas de uma vez, lê o TAP e confere, por AT, quantas passaram (ESPERADO). Sem Node ≥ 20 elas são puladas com a conta
do que foi pulado (AT-009). Higiene das fixtures, linha da ficha, aviso do checar e textos rodam sempre, em Python.
"""
import ipaddress
import os
import re
import shutil
import subprocess
import time
import unittest
from pathlib import Path

from apoio import BASH, PYTHON, RAIZ, WINDOWS, Sandbox, path_restrito

SKILL = RAIZ / ".agents/skills/sdd-seguranca-plataforma"
PROVAS = RAIZ / "tests/seguranca_plataforma"
FICHA = RAIZ / "sdd/bin/seguranca-plataforma-ficha.py"
CHECAR = RAIZ / ".agents/skills/sdd-checar-ambiente/scripts/checar.sh"
CLI = RAIZ / "bin/sdd-open.sh"
COMANDO = "/sdd-seguranca-plataforma"

# provas em Node que passam, por AT (o nome de cada prova começa com o AT). Mudou a conta? Mude aqui, de propósito.
ESPERADO = {"AT-002": 3, "AT-003": 3, "AT-004": 100, "AT-005": 94}
DURACAO = [0.0]


def ler(rel) -> str:
    return (RAIZ / rel).read_text(encoding="utf-8")


def _node():
    exe = shutil.which("node")
    if not exe:
        return None, "Node ausente"
    try:
        v = subprocess.run([exe, "--version"], capture_output=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=30).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return None, "Node não respondeu"
    m = re.match(r"v(\d+)\.(\d+)\.", v)
    if not m or int(m.group(1)) < 20:   # o 18 saiu de suporte; parseArgs e --test-reporter já vêm em qualquer 20
        return None, "Node %s abaixo de 20" % (v or "?")
    return exe, None


def motivo_pular(motivo: str) -> str:
    return "%s: %d provas em Node da sdd-seguranca-plataforma puladas" % (motivo, sum(ESPERADO.values()))


_TAP = None


def tap():
    global _TAP
    if _TAP is None:
        exe, motivo = _node()
        if not exe:
            raise unittest.SkipTest(motivo_pular(motivo))
        inicio = time.monotonic()
        arquivos = sorted(str(p) for p in PROVAS.glob("*.test.mjs"))
        try:
            r = subprocess.run([exe, "--test", "--test-reporter=tap", *arquivos], cwd=str(RAIZ), capture_output=True,
                               encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=120)
        except subprocess.TimeoutExpired:
            _TAP = (124, "node --test passou de 120 s: as provas não terminaram")
        else:
            _TAP = (r.returncode, r.stdout + r.stderr)
        DURACAO[0] = time.monotonic() - inicio
    return _TAP


class ProvasNode(unittest.TestCase):
    AT = ""

    def confere(self):
        rc, saida = tap()
        falhas = re.findall(r"^\s*not ok \d+ - (%s\b.*)$" % self.AT, saida, re.M)
        self.assertEqual(falhas, [], saida[-4000:])
        oks = re.findall(r"^\s*ok \d+ - (%s\b.*)$" % self.AT, saida, re.M)
        self.assertEqual(len(oks), ESPERADO[self.AT], "%s: %d provas passaram, esperadas %d\n%s"
                         % (self.AT, len(oks), ESPERADO[self.AT], "\n".join(oks)))
        self.assertEqual(rc, 0, saida[-4000:])


# ── AT-001 ─────────────────────────────────────────────────────────────────────
class AT001Estrutura(Sandbox):
    def test_at001_arquivos_da_skill(self):
        for rel in ("SKILL.md", "references/catalogo-vercel.json", "references/catalogo-cloudflare.json",
                    "references/como-conduzir.md", "references/token-cloudflare.md", "references/como-falar.md",
                    "scripts/diagnostico.mjs"):
            with self.subTest(rel=rel):
                self.assertTrue((SKILL / rel).is_file())
        self.assertFalse((SKILL / "agents/openai.yaml").exists())
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        cab = texto.split("\n---\n", 1)[0]
        self.assertIn("name: sdd-seguranca-plataforma", cab)
        self.assertRegex(cab, r'version: "\d+\.\d+\.\d+"')
        self.assertRegex(cab, r"compatibility: .*Node ≥ 20")

    def test_at001_skill_lint_conversa(self):
        rc, out, err = self.roda([PYTHON, "-B", RAIZ / "sdd/bin/skill-lint.py", "--conversa", SKILL / "SKILL.md"], RAIZ)
        self.assertEqual(rc, 0, out + err)

    def test_at001_manifest_tem_todos_os_arquivos(self):
        manifest = set(ler("MANIFEST.txt").splitlines())
        rels = [p.relative_to(RAIZ).as_posix() for base in (SKILL, PROVAS) for p in sorted(base.rglob("*")) if p.is_file()]
        rels += ["tests/test_f63_seguranca_plataforma.py"]
        self.assertGreater(len(rels), 60)
        self.assertEqual([r for r in rels if r not in manifest], [])

    def test_at001_readmes_guia_e_agents(self):
        self.assertIn("## The 27 skills", ler("README.md"))
        self.assertIn("## As 27 skills", ler("README.pt-BR.md"))
        for rel in ("README.md", "README.pt-BR.md", "AGENTS.md.tmpl"):
            with self.subTest(rel=rel):
                self.assertIn("`sdd-seguranca-plataforma`", ler(rel))
        self.assertIn("\n#### sdd-seguranca-plataforma\n", ler("docs/pt-BR/guia-do-aluno.md"))

    def test_at001_instalada_por_init_e_sync_check_em_dia(self):
        p = self.repo("projeto")
        self.escreve(p, "README.md", "x\n")
        self.commit(p, "base")
        rc, out, err = self.roda([BASH, CLI, "init", "--yes", "--vendors", "claude,codex"], p)
        self.assertEqual(rc, 0, out + err)
        for base in (".agents/skills", ".claude/skills"):
            self.assertTrue((p / base / "sdd-seguranca-plataforma/scripts/diagnostico.mjs").is_file(), base)
        rc, out, err = self.roda([BASH, CLI, "sync", "--check"], p)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("RESULTADO: EM DIA", out + err)


# ── AT-002 a AT-005: comportamento, em Node ────────────────────────────────────
class AT002GabaritoVercel(ProvasNode):
    AT = "AT-002"

    def test_at002_provas_node(self):
        self.confere()


class AT003GabaritoCloudflare(ProvasNode):
    AT = "AT-003"

    def test_at003_provas_node(self):
        self.confere()


class AT004ComportamentosPortados(ProvasNode):
    AT = "AT-004"

    def test_at004_provas_node(self):
        self.confere()


class AT005TokenESegredo(ProvasNode):
    AT = "AT-005"

    def test_at005_provas_node(self):
        self.confere()

    def test_at005_token_nunca_por_argumento(self):
        # o diagnóstico lê o token só de SEGURANCA_CF_TOKEN; nenhuma opção de linha de comando o recebe
        codigo = "\n".join(p.read_text(encoding="utf-8") for p in sorted((SKILL / "scripts").rglob("*.mjs")))
        self.assertIn("SEGURANCA_CF_TOKEN", codigo)
        self.assertNotRegex(codigo, r"['\"]--token['\"]")


# ── AT-006: higiene das fixtures e dos testes ──────────────────────────────────
TLDS = ("com", "net", "org", "br", "io", "app", "dev", "co", "me", "ai", "cloud", "site", "tech", "info", "biz", "xyz")
HOSTS_PUBLICOS = ("cloudflare.com", "letsencrypt.org", "vercel.com", "github.com", "nodejs.org")
NOMES_FICTICIOS = ("time-exemplo", "app-interno", "portal-cliente", "site-publico", "escritorio-modelo")
FAIXAS_DOC = [ipaddress.ip_network(r) for r in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "2001:db8::/32")]
ID_FICTICIO = re.compile(r"^([a-f])\1{27}[0-9a-f]{4}$")
# o que não é TLD de host (sufixo de arquivo ou de identificador com pontos)
NAO_TLD = {"mjs", "js", "json", "md", "py", "sh", "txt", "exe", "cmd", "php", "host", "yaml", "yml", "toml", "test", "path", "uri", "request", "api",
           "account", "user", "zone", "value", "name", "status", "result", "length", "headers", "action", "type", "id",
           "env", "token", "tokens", "dados", "estado", "nome", "nota", "itens", "plan", "settings", "rules", "lib",
           "relatorio", "catalogo", "versao", "dns", "app", "log", "set", "get", "map", "has", "add", "push", "join", "src", "country"}


# Fora do código (fixtures JSON), sufixo nenhum é isento: md, sh, id, name, zone também são TLDs de verdade. Só os campos
# das expressões da Cloudflare e o prefixo das permissões passam.
CAMPOS_DE_EXPRESSAO = ("http.", "ip.", "cf.", "ssl.", "raw.", "com.cloudflare.")


def ip_permitido(ip) -> bool:
    """Só faixas de documentação, loopback e o endereço não especificado; IPv4 de documentação mapeado em IPv6 também."""
    if any(ip in r for r in FAIXAS_DOC) or ip.is_loopback or ip.is_unspecified:
        return True
    mapeado = getattr(ip, "ipv4_mapped", None)
    return mapeado is not None and any(mapeado in r for r in FAIXAS_DOC)


def achados_de_higiene(nome: str, texto: str) -> list:
    """Cada achado diz o arquivo e a regra; o trecho achado também (ele está no repositório público mesmo)."""
    achados = []
    # no código, host só conta dentro de texto entre aspas (relatorio.app é acesso a propriedade, não host)
    alvo_host = texto if not nome.endswith(".mjs") else "\n".join(
        m.group(2) for m in re.finditer(r"([\"'`])((?:\\.|(?!\1)[^\\\n])*)\1", texto))
    alvo_host = re.sub(r"\$\{[^}]*\}", " ", alvo_host)   # interpolação de template é código, não texto
    for m in re.finditer(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)+\b(?![@\w-]|\.\w)", alvo_host, re.I):   # e-mail fica com a regra de e-mail; ponto final não esconde o host
        h = m.group(0).lower()
        partes = h.split(".")
        codigo = nome.endswith((".mjs", ".py"))
        if not re.fullmatch(r"[a-z]{2,24}", partes[-1]) or h.startswith(CAMPOS_DE_EXPRESSAO) or (
                codigo and partes[-1] in NAO_TLD and partes[-1] not in TLDS):
            continue   # identificador com pontos (com.cloudflare.api.account, http.request.uri.path, lib.mjs)
        if partes[-1] == "example" or re.search(r"(^|\.)example\.(com|org|net)$", h):
            continue
        if any(h == s or h.endswith("." + s) for s in HOSTS_PUBLICOS):
            continue
        if h.endswith(".vercel.app") and any(n in h for n in NOMES_FICTICIOS):
            continue
        achados.append("%s: host fora de .example: %s" % (nome, h))
    for m in re.finditer(r"(?<![\w.])\d{1,3}(?:\.\d{1,3}){3}(?![\w]|\.\d)", texto):
        try:
            ip = ipaddress.ip_address(m.group(0))
        except ValueError:
            continue
        if not ip_permitido(ip):
            achados.append("%s: IPv4 fora das faixas de documentação: %s" % (nome, ip))
    for m in re.finditer(r"(?<![\w:])[0-9a-f:]*:[0-9a-f:]*(?:\d{1,3}(?:\.\d{1,3}){3})?(?![\w:]|\.\d)", texto, re.I):   # com ::ffff:IPv4
        try:
            ip = ipaddress.ip_address(m.group(0))
        except ValueError:
            continue
        if ip.version == 6 and not ip_permitido(ip):
            achados.append("%s: IPv6 fora de 2001:db8::/32: %s" % (nome, ip))
    for m in re.finditer(r"[a-z0-9._%+-]+@([a-z0-9.-]+\.[a-z]{2,})", texto, re.I):
        if not re.fullmatch(r"example\.(com|org|net)", m.group(1).lower()):
            achados.append("%s: e-mail fora de example.*: %s" % (nome, m.group(0)))
    for m in re.finditer(r"\b(?:team|prj)_[A-Za-z0-9]{8,}\b", texto):
        if "EXEMPLO" not in m.group(0):
            achados.append("%s: id de time ou projeto fora do formato fictício: %s" % (nome, m.group(0)))
    for m in re.finditer(r"(?<![A-Za-z0-9])[A-Za-z0-9]{20,}(?![A-Za-z0-9])", texto):
        s = m.group(0)
        if re.search(r"\d", s) and re.search(r"[A-Za-z]", s) and not ID_FICTICIO.match(s.lower()):
            achados.append("%s: string com formato de token: %s…" % (nome, s[:6]))
    if re.search(r"\d{11,}", texto):
        achados.append("%s: sequência de 11 ou mais dígitos" % nome)
    return achados


class AT006Higiene(unittest.TestCase):
    def test_at006_fixtures_e_testes_so_com_dado_ficticio(self):
        achados = []
        arquivos = [p for p in sorted(PROVAS.rglob("*")) if p.is_file()]
        self.assertGreater(len(arquivos), 40)
        for p in arquivos:
            achados += achados_de_higiene(p.relative_to(RAIZ).as_posix(), p.read_text(encoding="utf-8"))
        self.assertEqual(achados, [])

    def test_at006_a_regra_pega_cada_tipo_de_vazamento(self):
        casos = {"host": "loja-verdadeira.com.br", "host2": "painel.minha-loja.store", "ipv4": "8.8.4.4",
                 "ipv4_privado": "10.0.0.1", "ipv6": "2606:4700::1111", "token20": "Ab1" * 6 + "Zz",
                 "email": "fulano" + "@" + "empresa.com.br", "time": "team_" + "Ab3" * 8,
                 "token": "x" + "9aZ" * 10, "digitos": "123456" + "7890123",
                 "host_com": "com.cliente-real.com.br", "host_ponto": "Veja loja-verdadeira.com.br.", "ipv4_ponto": "em 8.8.4.4.", "ipv6_mapeado": "::ffff:8.8.4.4", "tld_md": "painel.loja-real.md", "tld_name": "fulano.name"}
        for tipo, trecho in casos.items():
            with self.subTest(tipo=tipo):
                self.assertNotEqual(achados_de_higiene("caso.json", '{"v": "%s"}' % trecho), [])
        limpo = ('{"h": "www.escritorio-modelo.example", "ip": "203.0.113.7", "ip6": "2001:db8::1", '
                 '"e": "pessoa@example.com", "t": "team_EXEMPLO0001", "z": "' + "a" * 28 + '0001", '
                 '"r": "com.cloudflare.api.account.zone", "ns": "ana.ns.cloudflare.com", "lo": "::1", "m": "::ffff:c000:221"}')
        self.assertEqual(achados_de_higiene("limpo.json", limpo), [])

    def test_at006_isca_de_token_nunca_literal(self):
        # a isca dos testes é montada por partes; nenhum arquivo traz o valor inteiro
        isca = "".join(["isca", "TOKEN", "inventado", "0000"])   # o mesmo de apoio-cloudflare.mjs
        self.assertIn("['isca', 'TOKEN', 'inventado', '0000'].join('')", (PROVAS / "apoio-cloudflare.mjs").read_text(encoding="utf-8"))
        for p in sorted(PROVAS.rglob("*")):
            if p.is_file():
                self.assertNotIn(isca.lower(), p.read_text(encoding="utf-8").lower(), p.name)

    @unittest.skipUnless(os.environ.get("PUBLISH_GATE_EXTRA_PATTERNS"), "lista privada: PUBLISH_GATE_EXTRA_PATTERNS não "
                         "definida (só existe na máquina de quem publica; a regra pública acima roda sempre)")
    def test_at006_lista_privada_nao_casa_em_nada_rastreado(self):
        lista = Path(os.environ["PUBLISH_GATE_EXTRA_PATTERNS"])
        self.assertTrue(lista.is_file(), "PUBLISH_GATE_EXTRA_PATTERNS não aponta para um arquivo")
        casou = []
        # num checkout, os arquivos rastreados; num pacote extraído (sem .git), todos os arquivos da pasta
        no_git = subprocess.run(["git", "rev-parse", "--is-inside-work-tree"], cwd=str(RAIZ), capture_output=True,
                                encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL).returncode == 0
        for n, rx in enumerate(lista.read_text(encoding="utf-8").splitlines(), 1):
            if not rx.strip() or rx.startswith("#"):
                continue
            cmd = (["git", "grep", "-I", "-i", "-E", "-l", "-e", rx] if no_git
                   else ["grep", "-r", "-I", "-i", "-E", "-l", "--exclude-dir=.git", "-e", rx, "."])
            r = subprocess.run(cmd, cwd=str(RAIZ), capture_output=True, encoding="utf-8", errors="replace",
                               stdin=subprocess.DEVNULL)
            self.assertIn(r.returncode, (0, 1), "padrão da linha %d inválido" % n)
            # o padrão nunca é impresso: ele é o próprio dado privado
            casou += ["linha %d da lista privada casa em %s" % (n, f) for f in r.stdout.split()]
        self.assertEqual(casou, [])


# ── AT-007 e AT-008: a linha da ficha ──────────────────────────────────────────
class Ficha(Sandbox):
    def ficha(self, proj: Path, *args: str):
        rc, out, err = self.roda([PYTHON, "-B", FICHA, "--raiz", proj, *args], self.tmp)
        return rc, out, err

    def projeto(self, *sinais: str) -> Path:
        p = self.tmp / "proj"
        p.mkdir(exist_ok=True)
        for s in sinais:
            if s.endswith("/"):
                (p / s).mkdir(parents=True, exist_ok=True)
            else:
                self.escreve(p, s, "{}\n")
        return p

    def relatorio(self, p: Path, arquivo: str, texto: str) -> None:
        self.escreve(p, "seguranca-plataforma/" + arquivo, texto)


class AT007LinhaDaFicha(Ficha):
    REL = '{"itens": [], "nota": 6.4, "data": "2026-12-12", "refazer_ate": "2027-03-12"}'

    def test_at007_nota_em_dia_e_nunca_medida(self):
        p = self.projeto(".vercel/", "wrangler.toml")
        self.relatorio(p, "relatorio.json", self.REL)
        rc, out, err = self.ficha(p, "--hoje", "2026-12-13")
        self.assertEqual(rc, 0, err)
        self.assertEqual(out.splitlines(), [
            "- 🛡️ Nota da plataforma (Vercel): 6,4 em 12/12/2026, refaça até 12/03/2027 — " + COMANDO,
            "- 🛡️ Nota da plataforma (Cloudflare): nunca medida — " + COMANDO])
        self.assertIn("RESULTADO: LIDO", err)

    def test_at007_vencida(self):
        p = self.projeto("vercel.json")
        self.relatorio(p, "relatorio.json", self.REL)
        rc, out, _ = self.ficha(p, "--hoje", "2027-03-13")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), "- 🛡️ Nota da plataforma (Vercel): vencida — medida em 12/12/2026, venceu em "
                                      "12/03/2027 — " + COMANDO)
        rc, out, _ = self.ficha(p, "--hoje", "2027-03-12")   # no dia de refazer ainda vale
        self.assertIn("6,4 em 12/12/2026", out)

    def test_at007_relatorio_sem_sinal_tambem_conta(self):
        p = self.projeto()
        self.relatorio(p, "relatorio-cloudflare.json", self.REL[:-1] + ', "plataforma": "cloudflare"}')
        rc, out, _ = self.ficha(p, "--hoje", "2026-12-13")
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip(), "- 🛡️ Nota da plataforma (Cloudflare): 6,4 em 12/12/2026, refaça até "
                                      "12/03/2027 — " + COMANDO)

    def test_at007_sem_sinal_nada(self):
        p = self.projeto("package.json")
        rc, out, err = self.ficha(p)
        self.assertEqual((rc, out), (0, ""))
        self.assertIn("RESULTADO: NADA A MEDIR", err)

    def test_at007_sem_rede(self):
        # o script não importa nada de rede
        texto = FICHA.read_text(encoding="utf-8")
        for modulo in ("socket", "urllib", "http", "ssl", "subprocess"):
            self.assertNotRegex(texto, r"^\s*(import|from)\s+%s\b" % modulo)

    def test_at007_release_e_referencia_citam_o_script(self):
        self.assertIn("seguranca-plataforma-ficha.py", ler(".agents/skills/sdd-release/SKILL.md"))
        ref = ler(".agents/skills/sdd-release/references/seguranca.md")
        self.assertIn("### Nota da plataforma", ref)
        self.assertIn("python3 sdd/bin/seguranca-plataforma-ficha.py", ref)


class AT008Ilegivel(Ficha):
    def ilegivel(self, conteudo, arquivo="relatorio.json"):
        p = self.projeto(".vercel/", "wrangler.jsonc")
        destino = p / "seguranca-plataforma" / arquivo
        destino.parent.mkdir(parents=True, exist_ok=True)
        if conteudo is None:
            destino.mkdir()
        else:
            destino.write_bytes(conteudo)
        rc, out, err = self.ficha(p, "--hoje", "2026-12-13")
        self.assertEqual(rc, 0, err)
        self.assertIn("relatório ilegível (seguranca-plataforma/%s) — rode %s de novo" % (arquivo, COMANDO), out)
        self.assertNotIn("Traceback", err)

    def test_at008_formatos_que_nao_sao_desta_skill(self):
        base = {"itens": "[]", "nota": "6.4", "data": '"2026-12-12"', "refazer_ate": '"2027-03-12"'}
        casos = [b"{", b"\xff\xfe nao utf-8", b"[]", b'"texto"', b"{}"]
        for campo in base:
            sem = {k: v for k, v in base.items() if k != campo}
            casos.append(("{%s}" % ", ".join('"%s": %s' % kv for kv in sem.items())).encode())
        for campo, ruim in (("itens", '"x"'), ("nota", '"6,4"'), ("nota", "true"), ("nota", "11"),
                            ("data", '"2026-02-30"'), ("refazer_ate", '"12/03/2027"')):
            d = dict(base, **{campo: ruim})
            casos.append(("{%s}" % ", ".join('"%s": %s' % kv for kv in d.items())).encode())
        for i, c in enumerate(casos):
            with self.subTest(caso=i):
                self.ilegivel(c)
                shutil.rmtree(str(self.tmp / "proj"))

    def test_at008_pasta_no_lugar_do_arquivo(self):
        self.ilegivel(None)

    def test_at008_json_fundo_demais(self):
        self.ilegivel(b"[" * 100000 + b"]" * 100000)

    @unittest.skipIf(WINDOWS, "link simbólico: no Windows exige o modo de desenvolvedor")
    def test_at008_pasta_do_relatorio_e_um_atalho(self):
        outro = self.tmp / "outro-projeto" / "seguranca-plataforma"
        outro.mkdir(parents=True)
        (outro / "relatorio.json").write_text(
            '{"itens": [], "nota": 9.9, "data": "2026-12-12", "refazer_ate": "2027-03-12"}', encoding="utf-8")
        p = self.projeto(".vercel/")
        os.symlink(str(outro), str(p / "seguranca-plataforma"))
        rc, out, err = self.ficha(p, "--hoje", "2026-12-13")
        self.assertEqual(rc, 0, err)
        self.assertIn("relatório ilegível (seguranca-plataforma/relatorio.json)", out)
        self.assertNotIn("9,9", out)

    def test_at008_atalho_nao_inventa_linha_da_plataforma_sem_sinal(self):
        outro = self.tmp / "outro-projeto" / "seguranca-plataforma"
        outro.mkdir(parents=True)
        (outro / "relatorio.json").write_text('{"itens": []}', encoding="utf-8")
        p = self.projeto(".vercel/")
        os.symlink(str(outro), str(p / "seguranca-plataforma"))
        rc, out, err = self.ficha(p, "--hoje", "2026-12-13")
        self.assertEqual(rc, 0, err)
        self.assertNotIn("Cloudflare", out)   # sem sinal e sem arquivo: nenhuma linha da Cloudflare

    def test_at008_cloudflare_sem_a_plataforma(self):
        self.ilegivel(b'{"itens": [], "nota": 5, "data": "2026-12-12", "refazer_ate": "2027-03-12"}',
                      "relatorio-cloudflare.json")

    def test_at008_chamada_errada_sai_64(self):
        p = self.projeto()
        for args in (("--hoje", "2026-02-30"), ("--hoje",), ("--nada",), ("--raiz", str(self.tmp / "nao-existe"))):
            with self.subTest(args=args):
                rc, out, err = self.roda([PYTHON, "-B", FICHA, *args], p)
                self.assertEqual(rc, 64, out + err)
                self.assertIn("RESULTADO: ERRO DE USO", err)


# ── AT-009: sem Node ───────────────────────────────────────────────────────────
class AT009SemNode(Sandbox):
    def test_at009_ponte_pula_com_a_conta(self):
        global _TAP
        guardado, _TAP = _TAP, None
        original = shutil.which
        try:
            shutil.which = lambda nome, *a, **k: None if nome == "node" else original(nome, *a, **k)
            with self.assertRaises(unittest.SkipTest) as ctx:
                tap()
        finally:
            shutil.which = original
            _TAP = guardado
        self.assertEqual(str(ctx.exception), motivo_pular("Node ausente"))
        self.assertIn("%d provas em Node" % sum(ESPERADO.values()), str(ctx.exception))

    @unittest.skipIf(WINDOWS, "node falso por script sh: no Windows o PATH restrito usa as pastas de verdade")
    def test_at009_node_antigo_tambem_pula(self):
        global _TAP
        falso = self.tmp / "falso"
        falso.mkdir()
        (falso / "node").write_text("#!/bin/sh\necho v16.20.0\n", encoding="utf-8")
        (falso / "node").chmod(0o755)
        guardado, _TAP = _TAP, None
        original = shutil.which
        try:
            shutil.which = lambda nome, *a, **k: str(falso / "node") if nome == "node" else original(nome, *a, **k)
            with self.assertRaises(unittest.SkipTest) as ctx:
                tap()
        finally:
            shutil.which = original
            _TAP = guardado
        self.assertIn("Node v16.20.0 abaixo de 20", str(ctx.exception))


@unittest.skipIf(WINDOWS, "PATH sem node: no Windows o PATH restrito usa as pastas de verdade")
class AT009Checar(Sandbox):
    AVISO = "Node ≥ 20 é necessário para a sdd-seguranca-plataforma"

    def setUp(self):
        super().setUp()
        self.proj = self.repo("meu-app")
        self.escreve(self.proj, "README.md", "x\n")
        self.commit(self.proj)
        self.env.update({"SDD_CHECAR_GH": str(self.tmp / "sem-gh"), "SDD_CHECAR_EDITOR_PATH": str(self.tmp / "sem-editor"),
                         "SDD_APPS_DIRS": str(self.tmp / "sem-editor"), "SDD_HOME": str(self.tmp / "sddhome")})

    def checar(self, node: str = "") -> str:
        ferramentas = ("git", "bash", "sh", "awk", "sed", "grep", "tr", "cat", "head", "tail", "wc", "sort", "uniq", "cut",
                       "date", "mktemp", "rm", "mkdir", "ls", "dirname", "basename", "find", "printf", "uname", "env")
        extra = {}
        if node:
            falso = self.tmp / "node-falso"
            falso.write_text("#!/bin/sh\necho %s\n" % node, encoding="utf-8")
            falso.chmod(0o755)
            extra = {"node": falso}
        env = dict(self.env, PATH=path_restrito(self.tmp / ("bin-" + (node or "sem")), ferramentas, extra=extra,
                                                ausentes=() if node else ("node",)))
        rc, out, err = self.roda([BASH, CHECAR], self.proj, env)
        for linha in (out + err).splitlines():   # o aviso nunca vira 🔴
            if self.AVISO in linha:
                self.assertNotIn("🔴", linha)
        return out + err

    def test_at009_sem_a_skill_nao_avisa(self):
        self.assertNotIn(self.AVISO, self.checar())

    def test_at009_com_a_skill_e_sem_node_avisa(self):
        (self.proj / ".agents/skills/sdd-seguranca-plataforma").mkdir(parents=True)
        out = self.checar()
        self.assertIn(self.AVISO, out)
        self.assertIn("instale o Node LTS (nodejs.org) e abra o terminal de novo", out)

    def test_at009_node_antigo_avisa_e_node_novo_nao(self):
        (self.proj / ".agents/skills/sdd-seguranca-plataforma").mkdir(parents=True)
        self.assertIn(self.AVISO, self.checar("16"))
        self.assertIn(self.AVISO, self.checar("18"))   # o 18 saiu de suporte; a skill pede 20
        self.assertNotIn(self.AVISO, self.checar("22"))


# ── AT-010 ─────────────────────────────────────────────────────────────────────
class AT010Textos(Sandbox):
    def test_at010_sdd_seguranca_aponta(self):
        self.assertRegex(ler(".agents/skills/sdd-seguranca/SKILL.md"),
                         r"Vercel ou da Cloudflare .*⇒ skill `sdd-seguranca-plataforma`")

    def test_at010_ac08_com_a_ressalva_do_plano(self):
        import json
        vercel = json.loads((SKILL / "references/catalogo-vercel.json").read_text(encoding="utf-8"))
        cloud = json.loads((SKILL / "references/catalogo-cloudflare.json").read_text(encoding="utf-8"))
        frase = "Em repositório privado, secret scanning e push protection dependem do plano do GitHub"
        self.assertIn(frase, json.dumps(vercel, ensure_ascii=False))
        self.assertIn(frase, json.dumps(cloud, ensure_ascii=False))

    def test_at010_auditor_de_skill_sai_0_ou_1(self):
        rc, out, err = self.roda([PYTHON, "-I", RAIZ / "sdd/bin/seguranca-skill.py", "--sem-registro", SKILL], self.tmp)
        self.assertIn(rc, (0, 1), out + err)


if __name__ == "__main__":
    unittest.main()
