"""F51 (ASSINATURA_SKILLS): atestado de origem nas Releases, conferência no upgrade e o texto do aluno.

Uma classe por AT do DEFINE. Os ATs dos workflows (001 a 003) leem o YAML com um leitor de passos da biblioteca padrão
e cada regra tem um mutante que precisa reprovar. Os ATs do upgrade (004 a 006) rodam o sdd-open.sh de verdade, com um
`gh` de mentira no PATH e uma Release de mentira servida por HTTP local. O AT-007 usa a rede e o `gh` real contra o
repositório público de teste `robertodiasduarte/teste-f51-assinatura`: sem rede ou sem `gh`, ele FALHA (nunca é pulado
calado). O AT-009 roda o gerador das notas sobre um SHA256SUMS.txt de fixture.
"""
from __future__ import annotations

import functools
import hashlib
import http.server
import io
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
import threading
import unittest
import urllib.request
import zipfile
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox
from test_f22_versao import copia_pacote

WF_OPEN = RAIZ / ".github/workflows/release.yml"
WF_STARTER = RAIZ / "scripts/starter/raiz/.github/workflows/release.yml"
WF_STARTER_AUTO = RAIZ / "scripts/starter/raiz/.github/workflows/auto-release.yml"
NOTAS = RAIZ / "scripts/starter/raiz/scripts/notas-assinatura.py"
README_STARTER = RAIZ / "scripts/starter/raiz/README.md"
README_PT = RAIZ / "README.pt-BR.md"
README_EN = RAIZ / "README.md"
ATTEST = "actions/attest-build-provenance@4d101475d8b20a2381f78447822ac1eab6504dd8"
SIGNER = "robertodiasduarte/sdd-open/.github/workflows/release.yml"


# ── leitor mínimo de workflow (só o que os ATs precisam; sem PyYAML) ─────────────────────────────────────────────────
def _indent(linha: str) -> int:
    return len(linha) - len(linha.lstrip(" "))


def job(texto: str, nome: str) -> str:
    """O bloco do job `nome` (a linha `  nome:` debaixo de `jobs:` até o próximo job)."""
    linhas = texto.splitlines()
    try:
        ini = next(i for i, l in enumerate(linhas) if re.fullmatch(r"  %s:\s*" % re.escape(nome), l))
    except StopIteration:
        return ""
    fim = next((j for j in range(ini + 1, len(linhas))
                if linhas[j].strip() and _indent(linhas[j]) <= 2 and not linhas[j].lstrip().startswith("#")), len(linhas))
    return "\n".join(linhas[ini:fim])


def passos(bloco: str) -> list[str]:
    """Os passos (itens de `steps:`) do bloco de um job, em ordem, cada um com o seu texto."""
    linhas = bloco.splitlines()
    try:
        s = next(i for i, l in enumerate(linhas) if l.strip() == "steps:")
    except StopIteration:
        return []
    itens: list[list[str]] = []
    ind = None
    for l in linhas[s + 1:]:
        if not l.strip() or l.lstrip().startswith("#"):
            if itens:
                itens[-1].append(l)
            continue
        if ind is None and l.lstrip().startswith("- "):
            ind = _indent(l)
        if ind is not None and _indent(l) < ind:
            break
        if ind is not None and _indent(l) == ind and l.lstrip().startswith("- "):
            itens.append([l])
        elif itens:
            itens[-1].append(l)
    return ["\n".join(i) for i in itens]


def permissoes(bloco: str) -> str:
    m = re.search(r"^    permissions:\n((?:      .*\n?)+)", bloco + "\n", re.M)
    return m.group(1) if m else ""


def _sem_comentario(t: str) -> str:
    return "\n".join(l.split(" #")[0] if not l.lstrip().startswith("#") else "" for l in t.splitlines())


def erros_publicacao(texto: str, job_nome: str, publica: str) -> list[str]:
    """Regras dos AT-001/AT-002/AT-003 sobre um workflow; devolve a lista de violações (vazia = passa).
    `publica` é o trecho que identifica o passo que cria a Release."""
    err = []
    b = job(texto, job_nome)
    if not b:
        return ["job %s ausente" % job_nome]
    p = permissoes(b)
    for k in ("contents: write", "id-token: write", "attestations: write"):
        if k not in _sem_comentario(p):
            err.append("permissão ausente: %s" % k)
    ps = passos(b)
    i_att = next((i for i, x in enumerate(ps) if ATTEST in x), None)
    i_pub = next((i for i, x in enumerate(ps) if publica in x), None)
    if i_att is None:
        return err + ["passo do atestado ausente"]
    if i_pub is None:
        return err + ["passo de publicar ausente"]
    if not re.search(r"^\s*subject-checksums:\s*dist/SHA256SUMS\.txt\s*$", ps[i_att], re.M):
        err.append("atestado não é sobre dist/SHA256SUMS.txt")
    if i_att > i_pub:
        err.append("atestado depois da Release")
    if not any("bundle-path" in x and "dist/atestado.sigstore.json" in x for x in ps[i_att + 1:i_pub + 1]):
        err.append("o atestado não é copiado para dist/atestado.sigstore.json antes da Release")
    if "atestado.sigstore.json" not in ps[i_pub]:
        err.append("a Release não publica atestado.sigstore.json")
    # AT-003: nada deixa a Release sair com o atestado falhando
    if re.search(r"^\s*continue-on-error:", ps[i_att], re.M):
        err.append("continue-on-error no atestado")
    if re.search(r"^    continue-on-error:", b, re.M):
        err.append("continue-on-error no job")
    for x in ps[i_att + 1:i_pub + 1]:
        if re.search(r"^\s*if:.*\b(always|failure)\(\)", x, re.M) or re.search(r"^\s*continue-on-error:", x, re.M):
            err.append("passo depois do atestado roda mesmo com falha")
    return err


WORKFLOWS = (
    ("sdd-open", WF_OPEN, "release", "gh release create"),
    ("starter release", WF_STARTER, "release", "softprops/action-gh-release@"),
    ("starter auto-release", WF_STARTER_AUTO, "release", "softprops/action-gh-release@"),
)

MUTANTES = (
    ("atestado depois", lambda t, pub: _mover_atestado_para_o_fim(t)),
    ("sem id-token", lambda t, pub: t.replace("id-token: write", "id-token: read")),
    ("sem attestations", lambda t, pub: t.replace("attestations: write", "attestations: read")),
    ("continue-on-error", lambda t, pub: t.replace("subject-checksums: dist/SHA256SUMS.txt",
                                                   "subject-checksums: dist/SHA256SUMS.txt\n        continue-on-error: true")),
    ("sem o arquivo na Release", lambda t, pub: _tirar_do_passo(t, pub, "atestado.sigstore.json")),
    ("if always", lambda t, pub: _if_always_no_publicar(t, pub)),
    ("outro sujeito", lambda t, pub: t.replace("subject-checksums: dist/SHA256SUMS.txt", "subject-path: dist/*")),
)


def _mover_atestado_para_o_fim(t: str) -> str:
    b = job(t, "release")
    ps = passos(b)
    att = next(x for x in ps if ATTEST in x)
    novo_b = b.replace(att + "\n", "") + "\n" + att
    return t.replace(b, novo_b)


def _tirar_do_passo(t: str, pub: str, termo: str) -> str:
    b = job(t, "release")
    p = next(x for x in passos(b) if pub in x)
    p2 = "\n".join(l for l in p.splitlines() if termo not in l) if "\n" in p else p
    p2 = p2.replace(" dist/atestado.sigstore.json", "").replace(" \"dist/atestado.sigstore.json\"", "")
    return t.replace(p, p2)


def _if_always_no_publicar(t: str, pub: str) -> str:
    b = job(t, "release")
    p = next(x for x in passos(b) if pub in x)
    prim = p.splitlines()[0]
    ind = " " * (_indent(prim) + 2)
    return t.replace(p, prim + "\n" + ind + "if: always()\n" + "\n".join(p.splitlines()[1:]))


class AT001_ReleaseDoSddOpen(unittest.TestCase):
    def test_atestado_antes_da_release_com_permissoes_e_arquivo(self):
        self.assertEqual(erros_publicacao(WF_OPEN.read_text(encoding="utf-8"), "release", "gh release create"), [])

    def test_so_o_job_release_pede_id_token(self):
        t = WF_OPEN.read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"^\s*id-token: write", _sem_comentario(t), re.M)), 1)

    def test_notas_geradas_vao_antes_das_automaticas(self):
        b = job(WF_OPEN.read_text(encoding="utf-8"), "release")
        pub = next(x for x in passos(b) if "gh release create" in x)
        self.assertIn("--notes-file", pub)
        self.assertIn("--generate-notes", pub)
        self.assertIn("notas-assinatura.py", b)
        self.assertIn("--tar", b)


class AT002_ReleaseDoStarter(unittest.TestCase):
    def test_release_e_auto_release(self):
        for nome, wf, j, pub in WORKFLOWS[1:]:
            with self.subTest(nome):
                t = wf.read_text(encoding="utf-8")
                self.assertEqual(erros_publicacao(t, j, pub), [])
                b = job(t, j)
                p = next(x for x in passos(b) if pub in x)
                self.assertRegex(p, r"body_path:\s*dist/NOTAS\.md")
                self.assertRegex(p, r"generate_release_notes:\s*true")
                self.assertIn("notas-assinatura.py", b)

    def test_testes_do_auto_release_continuam_so_leitura(self):
        t = WF_STARTER_AUTO.read_text(encoding="utf-8")
        self.assertNotIn("id-token", permissoes(job(t, "testes")))


class AT003_FalhaNoAtestadoNaoPublica(unittest.TestCase):
    def test_cada_mutante_reprova_nos_3_workflows(self):
        for nome, wf, j, pub in WORKFLOWS:
            t = wf.read_text(encoding="utf-8")
            self.assertEqual(erros_publicacao(t, j, pub), [], nome)
            for mnome, mut in MUTANTES:
                with self.subTest(workflow=nome, mutante=mnome):
                    m = mut(t, pub)
                    self.assertNotEqual(m, t, "o mutante não mudou nada")
                    self.assertNotEqual(erros_publicacao(m, j, pub), [])


# ── upgrade: Release de mentira por HTTP e gh de mentira ─────────────────────────────────────────────────────────────
GH_FALSO = r"""#!/bin/bash
printf '%s\n' "$*" >> "${FAKE_GH_LOG:-/dev/null}"
if [ "$1 $2" = "attestation verify" ] && [ "$3" = "--help" ]; then
  [ -n "${FAKE_GH_SEM_BUNDLE:-}" ] || echo "      --bundle string             Path to bundle on disk"
  [ -n "${FAKE_GH_SEM_SIGNER:-}" ] || echo "      --signer-workflow string    Workflow that signed attestation"
  echo "      --repo string               Repository name"
  exit 0
fi
if [ "$1 $2" = "attestation verify" ]; then
  # confere que o arquivo e o atestado existem, como o gh real
  [ -f "$3" ] || exit 1
  exit "${FAKE_GH_RC:-0}"
fi
exit 1
"""


class _Silencioso(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def tar_do_pacote(pasta: Path, versao: str, destino: Path) -> None:
    with tarfile.open(str(destino), "w:gz") as tf:
        tf.add(str(pasta), arcname="sdd-open-%s" % versao)


class BaseUpgrade(Sandbox):
    VERSAO = "v9.8.7"

    @classmethod
    def setUpClass(cls):
        cls._base = Path(tempfile.mkdtemp(prefix="sdd-open-f51-")).resolve()
        cls.novo = copia_pacote(cls._base / "novo", cls.VERSAO)
        cls.antigo = copia_pacote(cls._base / "sdd-open-v9.8.6", None)
        muda = cls.antigo / "sdd/bin/report-lint.py"
        muda.write_text(muda.read_text(encoding="utf-8") + "# versão antiga\n", encoding="utf-8")
        cls.rel = cls._base / "rel"
        (cls.rel / cls.VERSAO).mkdir(parents=True)
        tar_do_pacote(cls.novo, cls.VERSAO, cls.rel / cls.VERSAO / ("sdd-open-%s.tar.gz" % cls.VERSAO))
        (cls.rel / cls.VERSAO / "atestado.sigstore.json").write_text("{}\n", encoding="utf-8")
        handler = functools.partial(_Silencioso, directory=str(cls.rel))
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.url = "http://127.0.0.1:%d" % cls.srv.server_address[1]
        cls.bin = cls._base / "bin"
        cls.bin.mkdir()
        gh = cls.bin / "gh"
        gh.write_text(GH_FALSO, encoding="utf-8")
        gh.chmod(0o755)

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        shutil.rmtree(str(cls._base), ignore_errors=True)

    def setUp(self):
        super().setUp()
        self.log = self.tmp / "gh.log"
        self.env = dict(self.env, SDD_OPEN_DL_BASE=self.url, PATH=str(self.bin) + os.pathsep + self.env["PATH"],
                        FAKE_GH_LOG=str(self.log), NO_PROXY="127.0.0.1", no_proxy="127.0.0.1")
        for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "all_proxy"):
            self.env.pop(k, None)
        self.p = self.repo("projeto")
        self.git(self.p, "commit", "-q", "--allow-empty", "-m", "raiz")
        rc, out = self.cli("init", "--yes", "--vendors", "claude", pkg=self.antigo)
        self.assertEqual(rc, 0, out)
        self.commit(self.p, "instala v9.8.6")
        if self.log.exists():   # F55: o init também chama o gh; cada teste confere só as chamadas do upgrade
            self.log.unlink()

    def cli(self, *args: str, pkg: Path | None = None, env: dict | None = None):
        rc, out, err = self.roda([BASH, (pkg or self.novo) / "bin/sdd-open.sh", *args], self.p, env=env)
        return rc, out + err

    def registro(self) -> str:
        return (self.p / "sdd/open-instalado.txt").read_text(encoding="utf-8")

    def foto(self) -> dict[str, str]:
        out = {}
        for raiz, pastas, arquivos in os.walk(self.p):
            pastas[:] = sorted(d for d in pastas if d != ".git")
            for n in arquivos:
                f = Path(raiz) / n
                out[f.relative_to(self.p).as_posix()] = hashlib.sha256(f.read_bytes()).hexdigest()
        return out


class AT004_Conferida(BaseUpgrade):
    def test_conferida_segue_e_grava_no_registro(self):
        rc, out = self.cli("upgrade", "--yes")
        self.assertEqual(rc, 0, out)
        self.assertIn("✅ assinatura: o pacote v9.8.7 é o publicado", out)
        self.assertIn("assinatura: conferida", self.registro())
        self.assertIn("RESULTADO: ATUALIZADO", out)
        chamada = [l for l in self.log.read_text(encoding="utf-8").splitlines() if "--help" not in l]
        self.assertEqual(len(chamada), 1, chamada)
        for pedaco in ("attestation verify", "--repo robertodiasduarte/sdd-open", "--bundle",
                       "--signer-workflow " + SIGNER, "sdd-open-v9.8.7.tar.gz"):
            self.assertIn(pedaco, chamada[0])

    def test_dry_run_mostra_e_nao_grava(self):
        antes = self.foto()
        rc, out = self.cli("upgrade", "--dry-run")
        self.assertEqual(rc, 0, out)
        self.assertIn("✅ assinatura:", out)
        self.assertEqual(self.foto(), antes)


class AT005_Reprovada(BaseUpgrade):
    def test_assinatura_reprovada_para_sem_escrever(self):
        antes = self.foto()
        rc, out = self.cli("upgrade", "--yes", env=dict(self.env, FAKE_GH_RC="1"))
        self.assertEqual(rc, 2, out)
        self.assertIn("🛑 assinatura:", out)
        self.assertIn("não confere com a assinatura", out)
        self.assertIn("Nada foi escrito no projeto", out)
        self.assertEqual(self.foto(), antes)

    def test_pasta_diferente_do_publicado_para_sem_escrever(self):
        outro = copia_pacote(self.tmp / "editado", self.VERSAO)
        f = outro / ".agents/skills/sdd-define/SKILL.md"
        f.write_text(f.read_text(encoding="utf-8") + "\ninstrução plantada\n", encoding="utf-8")
        antes = self.foto()
        rc, out = self.cli("upgrade", "--yes", pkg=outro)
        self.assertEqual(rc, 2, out)
        self.assertIn("diferem do pacote publicado", out)
        self.assertIn(".agents/skills/sdd-define/SKILL.md", out)
        self.assertEqual(self.foto(), antes)


def _path_sem_gh(destino: Path, path: str) -> str:
    """Uma pasta com atalhos para todo comando do PATH, menos o gh (no CI o gh mora em /usr/bin).

    Como o PATH: vale o 1º de cada nome. A comparação ignora maiúsculas (o Windows não distingue `License.txt` de
    `LICENSE.txt`), e o gh sai com qualquer extensão (`gh.exe` no Windows)."""
    destino.mkdir()
    vistos = set()
    for d in path.split(os.pathsep):
        if not d or not os.path.isdir(d):
            continue
        for n in os.listdir(d):
            chave = n.lower()
            if chave in vistos or os.path.splitext(chave)[0] == "gh":
                continue
            f = os.path.join(d, n)
            if os.path.isfile(f) and os.access(f, os.X_OK):
                vistos.add(chave)
                os.symlink(f, str(destino / n))
    return str(destino)


class AT006_NaoConferida(BaseUpgrade):
    def segue(self, env: dict, motivo: str, pkg: Path | None = None):
        rc, out = self.cli("upgrade", "--yes", pkg=pkg, env=env)
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"⚠️\s+assinatura: não conferida")
        self.assertIn("o upgrade segue", out)
        self.assertIn("assinatura: não conferida (%s)" % motivo, self.registro())
        self.assertIn("RESULTADO: ATUALIZADO", out)
        return out

    def test_sem_gh(self):
        env = dict(self.env, PATH=_path_sem_gh(self.tmp / "semgh", self.env["PATH"].split(os.pathsep, 1)[1]))
        out = self.segue(env, "sem gh")
        self.assertIn("brew install gh", out)

    def test_gh_sem_bundle(self):
        self.segue(dict(self.env, FAKE_GH_SEM_BUNDLE="1"), "gh antigo")

    def test_gh_sem_signer_workflow(self):
        out = self.segue(dict(self.env, FAKE_GH_SEM_SIGNER="1"), "gh antigo")
        self.assertIn("brew upgrade gh", out)

    def test_sem_rede(self):
        self.segue(dict(self.env, SDD_OPEN_DL_BASE="http://127.0.0.1:9"), "sem rede")

    def test_versao_sem_release(self):
        pkg = copia_pacote(self.tmp / "clone", "v9.8.7-3-gabc1234")
        self.segue(self.env, "versão sem Release", pkg=pkg)
        self.assertFalse(self.log.exists() and "attestation verify" in self.log.read_text(encoding="utf-8").replace("--help", ""))

    def test_sem_atestado_na_release(self):
        pkg = copia_pacote(self.tmp / "sem-atestado", "v9.8.8")
        d = self.rel / "v9.8.8"
        d.mkdir(exist_ok=True)
        tar_do_pacote(pkg, "v9.8.8", d / "sdd-open-v9.8.8.tar.gz")
        try:
            self.segue(self.env, "versão sem Release", pkg=pkg)
        finally:
            shutil.rmtree(str(d), ignore_errors=True)


# ── AT-007: o comando do README de verdade, contra a Release do repositório de teste ────────────────────────────────
TESTE_REPO = "robertodiasduarte/teste-f51-assinatura"
TESTE_TAG = "v0.0.1"


def comando_do_readme() -> list[str]:
    t = README_STARTER.read_text(encoding="utf-8")
    m = re.search(r"^\s*(gh attestation verify sdd-define\.zip --repo robertodiasduarte/sdd-starter "
                  r"--bundle atestado\.sigstore\.json)\s*$", t, re.M)
    if not m:
        raise AssertionError("o README do Starter não tem o comando de conferência na forma aprovada")
    return m.group(1).split()


class AT007_ComandoDoReadmeDeVerdade(Sandbox):
    def baixa(self, url: str, destino: Path) -> None:
        with urllib.request.urlopen(url, timeout=60) as r:
            destino.write_bytes(r.read())

    def test_original_passa_e_os_falsos_alarmes_reprovam(self):
        self.assertTrue(shutil.which("gh"), "AT-007 precisa do gh (e de rede): sem ele, falha — nunca é pulado")
        cmd = comando_do_readme()
        d = self.tmp / "baixados"
        d.mkdir()
        base = "https://github.com/%s/releases/download/%s/" % (TESTE_REPO, TESTE_TAG)
        self.baixa(base + "skill-a.zip", d / "skill-a.zip")
        self.baixa(base + "atestado.sigstore.json", d / "atestado.sigstore.json")
        self.baixa("https://github.com/%s/archive/refs/tags/%s.zip" % (TESTE_REPO, TESTE_TAG), d / "source.zip")
        alt = d / "alterado.zip"
        b = bytearray((d / "skill-a.zip").read_bytes())
        b[50] ^= 0x01
        alt.write_bytes(bytes(b))
        recompactado = d / "recompactado.zip"
        with zipfile.ZipFile(str(d / "skill-a.zip")) as z, zipfile.ZipFile(str(recompactado), "w") as w:
            for i in z.infolist():
                w.writestr(i.filename, z.read(i.filename))
        cfg = self.tmp / "gh-sem-login"
        cfg.mkdir()
        env = {k: v for k, v in self.env.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
        env["GH_CONFIG_DIR"] = str(cfg)

        def roda(arquivo: str) -> int:
            c = [x if x != "sdd-define.zip" else arquivo for x in cmd]
            c = [x if x != "robertodiasduarte/sdd-starter" else TESTE_REPO for x in c]
            return subprocess.run(c, cwd=str(d), env=env, capture_output=True, timeout=120).returncode

        self.assertEqual(roda("skill-a.zip"), 0, "o zip original, sem login, com o comando do README")
        for f in ("alterado.zip", "recompactado.zip", "source.zip"):
            with self.subTest(f):
                self.assertNotEqual(roda(f), 0)


# ── AT-008: o texto do aluno nos 3 READMEs ──────────────────────────────────────────────────────────────────────────
def secao(texto: str, titulo_re: str) -> str:
    m = re.search(r"^## %s.*?$(.*?)(?=^## |\Z)" % titulo_re, texto, re.M | re.S)
    return m.group(0) if m else ""


PECAS_PT = ("**O que é.**", "**Por que importa.**", "**Como conferir.**")
PECAS_EN = ("**What it is.**", "**Why it matters.**", "**How to check.**")
COMUNS = ("brew install gh", "winget install --id GitHub.cli -e", "cd ~/Downloads", "cd $HOME\\Downloads",
          "atestado.sigstore.json", "✓ Verification succeeded!", "shasum -a 256 -c SHA256SUMS.txt", "Source code")


class AT008_TextoDoAluno(unittest.TestCase):
    CASOS = (
        (README_STARTER, r"🔏 Conferir a assinatura", PECAS_PT, "sdd-define.zip", "robertodiasduarte/sdd-starter",
         ("qualquer outra resposta", "Safari", "compactou de novo", "não prova quem publicou",
          "não prova que a skill é segura")),
        (README_PT, r"🔏 Conferir a assinatura", PECAS_PT, "sdd-open-v", "robertodiasduarte/sdd-open",
         ("qualquer outra resposta", "virou uma pasta", "compactou de novo", "não prova quem publicou",
          "não prova que a skill é segura", "sdd-open.sh upgrade")),
        (README_EN, r"🔏 Checking the signature", PECAS_EN, "sdd-open-v", "robertodiasduarte/sdd-open",
         ("any other answer", "turned into a folder", "compressed it again", "does not prove who published",
          "does not prove that the skill is safe", "sdd-open.sh upgrade")),
    )

    def test_pecas_em_ordem_nos_3(self):
        for arq, titulo, pecas, arquivo, repo, extras in self.CASOS:
            with self.subTest(arq.name):
                s = secao(arq.read_text(encoding="utf-8"), titulo)
                self.assertTrue(s, "seção ausente")
                pos = [s.find(p) for p in pecas]
                self.assertNotIn(-1, pos, pecas)
                self.assertEqual(pos, sorted(pos), "as 3 partes fora de ordem")
                for p in COMUNS:
                    self.assertIn(p, s)
                for p in extras:  # frase pode abrir com maiúscula
                    self.assertIn(p.lower(), s.lower())
                self.assertRegex(s, r"gh attestation verify %s\S* --repo %s --bundle atestado\.sigstore\.json"
                                 % (re.escape(arquivo), re.escape(repo)))

    def test_nenhuma_promessa_de_seguranca(self):
        for arq, titulo, *_ in self.CASOS:
            s = secao(arq.read_text(encoding="utf-8"), titulo)
            for frase in re.split(r"(?<=[.!?])\s+", s):
                with self.subTest(arq=arq.name, frase=frase[:60]):
                    if re.search(r"\bsegur[ao]s?\b|\bsafe\b|garant|guarante", frase, re.I):
                        self.assertRegex(frase, r"\bnão\b|\bnot\b", "frase que promete segurança")

    def test_starter_sem_a_secao_antiga(self):
        self.assertNotIn("## Verificar o que você baixou", README_STARTER.read_text(encoding="utf-8"))


# ── AT-009: o gerador das notas ─────────────────────────────────────────────────────────────────────────────────────
SUMS = ("a" * 64 + "  sdd-define.zip\n" + "b" * 64 + "  sdd-build.zip\n" + "c" * 64 + "  sdd-release.zip\n")


class AT009_Notas(unittest.TestCase):
    def roda(self, *args: str, sums: str = SUMS) -> tuple[int, str]:
        d = Path(tempfile.mkdtemp(prefix="sdd-f51-notas-"))
        try:
            (d / "SHA256SUMS.txt").write_text(sums, encoding="utf-8")
            r = subprocess.run(["python3", str(NOTAS), *args, str(d / "SHA256SUMS.txt")], capture_output=True,
                               encoding="utf-8", timeout=30)
            return r.returncode, r.stdout + r.stderr
        finally:
            shutil.rmtree(str(d), ignore_errors=True)

    def test_um_comando_por_arquivo_em_ordem(self):
        rc, out = self.roda("--repo", "robertodiasduarte/sdd-starter", "--readme", "https://x/readme#a")
        self.assertEqual(rc, 0, out)
        cmds = re.findall(r"^gh attestation verify (\S+) --repo robertodiasduarte/sdd-starter "
                          r"--bundle atestado\.sigstore\.json$", out, re.M)
        self.assertEqual(cmds, ["sdd-define.zip", "sdd-build.zip", "sdd-release.zip"])
        for p in ("✓ Verification succeeded!", "Qualquer outra: não use", "Falsos alarmes:", "Source code",
                  "recompactado", "https://x/readme#a", "atestado.sigstore.json"):
            self.assertIn(p, out)
        self.assertEqual(out.count("Falsos alarmes:"), 1)

    def test_tar_troca_o_alarme_do_navegador(self):
        rc, out = self.roda("--repo", "robertodiasduarte/sdd-open", "--readme", "https://x", "--tar",
                            sums="d" * 64 + "  sdd-open-v2.46.0.tar.gz\n")
        self.assertEqual(rc, 0, out)
        self.assertIn("gh attestation verify sdd-open-v2.46.0.tar.gz --repo robertodiasduarte/sdd-open", out)
        self.assertIn("confira o `.tar.gz`, não a pasta", out)
        self.assertNotIn("Baixar arquivo vinculado", out)

    def test_lista_vazia_ou_linha_estranha_reprova(self):
        self.assertNotEqual(self.roda("--repo", "a/b", "--readme", "u", sums="")[0], 0)
        self.assertNotEqual(self.roda("--repo", "a/b", "--readme", "u", sums="isto não é um hash\n")[0], 0)


if __name__ == "__main__":
    unittest.main()
