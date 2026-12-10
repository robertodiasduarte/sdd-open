"""F55 (ASSINATURA_INSTALACAO): versão publicada por padrão, conferência no init e saída para quem veio da main.

Uma classe por AT do DEFINE. Os AT-001 e AT-002 extraem os comandos dos documentos e os executam: o endereço do GitHub
vira um repositório local pelo insteadOf do git, e uma função `bash` acrescenta --yes (o "y" que o aluno digita). Os
AT-003 e AT-004 executam os 2 últimos passos do release.yml contra um repositório local, com um `gh` de mentira. Os
AT-005 a AT-009 rodam o sdd-open.sh com a Release e o `gh` de mentira da F51.
"""
from __future__ import annotations

import functools
import http.server
import os
import re
import shutil
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, SEM_CHMOD, SEM_NOME_ESPECIAL, SEM_SYMLINK, SOU_ROOT, WINDOWS, Sandbox, apaga, caminho_bash
from test_f22_versao import copia_pacote
from test_f51_assinatura import GH_FALSO, WF_OPEN, _path_sem_gh, _Silencioso, job, passos, secao

URL = "https://github.com/robertodiasduarte/sdd-open.git"
CARIMBO = "$Format:%(describe:tags=true,match=v[0-9]*)$\n"
V1, V2 = "v9.8.6", "v9.8.7"
GUIA = "docs/pt-BR/guia-do-aluno.md"
INSTALAR = {"README.md": 1, "README.pt-BR.md": 1, "docs/quickstart.md": 1, "docs/pt-BR/quickstart.md": 1, GUIA: 2}
ATUALIZAR = ("README.md", "README.pt-BR.md", "docs/quickstart.md", "docs/pt-BR/quickstart.md", "docs/upgrade.md",
             "docs/pt-BR/upgrade.md", GUIA)


def blocos(rel: str) -> list[str]:
    return re.findall(r"^```bash\n(.*?)^```", (RAIZ / rel).read_text(encoding="utf-8"), re.M | re.S)


def de_instalar(rel: str) -> list[str]:
    return [b for b in blocos(rel) if "git clone" in b and "sdd-open.git" in b]


def de_atualizar(rel: str) -> list[str]:
    """Todo bloco que atualiza o clone do pacote (pull) e roda o upgrade."""
    return [b for b in blocos(rel) if re.search(r"\bpull\b", b) and "sdd-open.sh upgrade" in b]


def distintos(pares) -> list[tuple[str, str]]:
    """Blocos iguais sem comentário, espaço e nome do projeto rodam uma vez só: o job do Mac está perto do limite."""
    vistos, out = set(), []
    for rel, b in pares:
        k = "\n".join(re.sub(r"\s+", " ", re.sub(r"\s#.*", "", l)).strip() for l in b.splitlines())
        k = k.replace("my-project", "meu-projeto")
        if k not in vistos:
            vistos.add(k)
            out.append((rel, b))
    return out


class Publicado(Sandbox):
    """Um "GitHub" local por classe: v9.8.6 publicada, main 1 commit à frente, e a v9.8.7 pronta para sair.

    self.origem é uma cópia só deste teste; publica() faz sair a v9.8.7 nela."""

    @classmethod
    def setUpClass(cls):
        cls._base = Path(tempfile.mkdtemp(prefix="sdd-open-f55-")).resolve()
        cls._env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="teste",
                        GIT_AUTHOR_EMAIL="teste@example.com", GIT_COMMITTER_NAME="teste",
                        GIT_COMMITTER_EMAIL="teste@example.com")
        t = copia_pacote(cls._base / "trabalho", None)
        (t / "VERSION").write_text(CARIMBO, encoding="utf-8")
        g = functools.partial(cls._git, t)
        g("init", "-q", "-b", "main")
        cls._commit(t, "versão 1")
        g("tag", V1)
        g("branch", "publicada")
        cls._muda(t, "CHANGELOG-teste.md", "só na main\n")
        cls._commit(t, "main à frente, instaláveis iguais")
        g("branch", "a-frente")
        cls._muda(t, ".agents/skills/sdd-define/SKILL.md", "\nlinha da versão nova\n")
        cls._commit(t, "versão 2")
        g("tag", V2)
        cls._muda(t, "CHANGELOG-teste.md", "a main nunca para na versão publicada\n")
        cls._commit(t, "main à frente da versão 2")
        g("branch", "a-frente-2")
        cls.trabalho = t
        cls.rel = cls._base / "rel"
        for v in (V1, V2):
            (cls.rel / v).mkdir(parents=True)
            g("archive", "--format=tar.gz", "--prefix=sdd-open-%s/" % v, "-o",
              str(cls.rel / v / ("sdd-open-%s.tar.gz" % v)), v)
            (cls.rel / v / "atestado.sigstore.json").write_text("{}\n", encoding="utf-8")
        cls.modelo = cls._base / "modelo.git"
        cls._git(cls._base, "init", "-q", "--bare", "-b", "main", str(cls.modelo))
        g("push", "-q", str(cls.modelo), "a-frente:refs/heads/main", "publicada", V1)
        handler = functools.partial(_Silencioso, directory=str(cls.rel))
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.url = "http://127.0.0.1:%d" % cls.srv.server_address[1]
        cls.bin = cls._base / "bin"
        cls.bin.mkdir()
        (cls.bin / "gh").write_text(GH_FALSO, encoding="utf-8")
        (cls.bin / "gh").chmod(0o755)

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        apaga(cls._base)

    @classmethod
    def _git(cls, onde: Path, *args: str) -> str:
        r = subprocess.run(["git", *args], cwd=str(onde), env=cls._env, capture_output=True, encoding="utf-8", timeout=120)
        if r.returncode:
            raise AssertionError("git %s: %s" % (" ".join(args), r.stderr))
        return r.stdout.strip()

    @classmethod
    def _commit(cls, onde: Path, msg: str) -> None:
        cls._git(onde, "add", "-A")
        cls._git(onde, "commit", "-q", "-m", msg)

    @staticmethod
    def _muda(base: Path, rel: str, texto: str) -> None:
        f = base / rel
        f.write_text((f.read_text(encoding="utf-8") if f.exists() else "") + texto, encoding="utf-8")

    def setUp(self):
        super().setUp()
        self.origem = self.tmp / "github.git"
        shutil.copytree(str(self.modelo), str(self.origem))
        cfg = self.tmp / "gitconfig"
        cfg.write_text('[url "%s"]\n\tinsteadOf = %s\n' % (self.origem.as_posix(), URL), encoding="utf-8")
        self.env = dict(self.env, GIT_CONFIG_GLOBAL=str(cfg), SDD_OPEN_DL_BASE=self.url,
                        PATH=str(self.bin) + os.pathsep + self.env["PATH"], NO_PROXY="127.0.0.1", no_proxy="127.0.0.1")
        for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "all_proxy"):
            self.env.pop(k, None)
        self.pacote = self.home / "sdd-open"

    # ── o que o aluno faz ────────────────────────────────────────────────────────────────────────────────────────────
    def cola(self, bloco: str, cwd: Path) -> tuple[int, str]:
        """Roda o bloco como ele está no documento; a função bash só responde "y" por --yes."""
        self.assertNotRegex(bloco, r"(?:^|[\s'\"=])/(?!/)\w", "o bloco escreve fora da pasta pessoal do teste")
        rc, out, err = self.roda([BASH, "-c", 'bash() { command bash "$@" --yes; }\n' + bloco], cwd)
        return rc, out + err

    def projeto(self, nome: str = "meu-projeto", onde: Path | None = None) -> Path:
        p = (onde or self.tmp) / nome
        p.mkdir(parents=True)
        self.git(p, "init", "-q", "-b", "main")
        return p

    def cli(self, p: Path, *args: str, pkg: Path | None = None, env: dict | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, (pkg or self.pacote) / "bin/sdd-open.sh", *args], p, env=env)
        return rc, out + err

    def clona(self, ref: str, destino: Path | None = None) -> Path:
        d = destino or self.pacote
        self.git(self.tmp, "clone", "-q", "-b", ref, URL, str(d))
        return d

    def publica(self) -> None:
        self._git(self.trabalho, "push", "-q", str(self.origem), V2, "a-frente-2:refs/heads/main",
                  "%s^{commit}:refs/heads/publicada" % V2)

    # ── o que o teste confere ────────────────────────────────────────────────────────────────────────────────────────
    def registro(self, p: Path) -> str:
        return (p / "sdd/open-instalado.txt").read_text(encoding="utf-8")

    def na_versao(self, p: Path, v: str, out: str) -> None:
        self.assertEqual(self.git(self.pacote, "describe", "--tags").strip(), v, out)
        self.assertIn("\nversao: %s\n" % v, self.registro(p), out)
        self.assertIn("\nassinatura: conferida\n", self.registro(p), out)

    def foto(self, p: Path) -> dict[str, bytes]:
        """Todo arquivo do projeto e a configuração do git (o init liga o core.hooksPath)."""
        out = {}
        for raiz, pastas, arquivos in os.walk(str(p)):
            pastas[:] = [d for d in pastas if d != ".git"]
            for n in arquivos:
                f = Path(raiz) / n
                out[f.relative_to(p).as_posix()] = f.read_bytes()
        out[".git/config"] = (p / ".git/config").read_bytes()
        return out


class AT001_InstalarPelosDocumentos(Publicado):
    def test_todo_bloco_de_instalar_chega_a_versao_publicada(self):
        for rel, n in INSTALAR.items():
            self.assertEqual(len(de_instalar(rel)), n, "blocos de instalar em " + rel)
        for i, (rel, b) in enumerate(distintos((r, b) for r in INSTALAR for b in de_instalar(r))):
            with self.subTest(doc=rel, bloco=i):
                if self.pacote.exists():
                    apaga(self.pacote)
                nome = "my-project" if "my-project" in b else "meu-projeto"
                p = self.projeto(nome, self.tmp / ("caso%d" % i))
                _, out = self.cola(b, p.parent if re.search(r"^cd ", b, re.M) else p)
                self.assertIn("RESULTADO: INSTALADO", out)
                self.na_versao(p, V1, out)

    def test_nenhum_documento_usa_o_tmp_para_o_pacote(self):
        for rel in ATUALIZAR:
            t = (RAIZ / rel).read_text(encoding="utf-8")
            self.assertNotRegex(t, r"/tmp/sdd-open(?!-v)", rel)


class AT002_AtualizarPelosDocumentos(Publicado):
    def test_o_aviso_so_anuncia_a_versao_que_os_comandos_entregam(self):
        """Tag no GitHub sem Release (testes rodando, ou publicação que falhou): a publicada ainda não a tem."""
        p = self.projeto()
        self.clona("publicada")
        rc, out = self.cli(p, "init", "--yes", "--vendors", "codex")
        self.assertEqual(rc, 0, out)
        env = dict(self.env, SDD_OPEN_CHECK_UPDATES="1", SDD_OPEN_REMOTO=str(self.origem))
        self._git(self.origem, "tag", "-f", "-a", "-m", "anotada", V1, V1 + "^{commit}")
        self._git(self.trabalho, "push", "-q", str(self.origem), V2, "a-frente-2:refs/heads/main")
        rc, out = self.cli(p, "doctor", env=env)
        self.assertEqual(rc, 0, out)
        self.assertIn("última publicada " + V1, out)
        self.assertNotIn("saiu a", out)
        self.publica()
        rc, out = self.cli(p, "doctor", env=env)
        self.assertEqual(rc, 0, out)
        self.assertIn("saiu a %s (seu projeto está na %s)" % (V2, V1), out)

    def test_todo_bloco_de_atualizar_chega_a_versao_nova(self):
        for rel in ATUALIZAR:
            self.assertEqual(len(de_atualizar(rel)), 1, "blocos de atualizar em " + rel)
        self.clona("publicada")
        base = self.projeto("base")
        rc, out = self.cli(base, "init", "--yes", "--vendors", "codex")
        self.assertEqual(rc, 0, out)
        self.na_versao(base, V1, out)
        guardado = self.tmp / "pacote-v1"
        shutil.copytree(str(self.pacote), str(guardado), symlinks=True)
        self.publica()
        for i, (rel, b) in enumerate(distintos((r, b) for r in ATUALIZAR for b in de_atualizar(r))):
            with self.subTest(doc=rel, bloco=i):
                apaga(self.pacote)
                shutil.copytree(str(guardado), str(self.pacote), symlinks=True)
                p = self.tmp / ("caso%d" % i) / "meu-projeto"
                shutil.copytree(str(base), str(p), symlinks=True)
                _, out = self.cola(b, p)
                self.assertIn("RESULTADO: ATUALIZADO", out)
                self.na_versao(p, V2, out)


    def test_de_qualquer_estado_da_pasta(self):
        """O aluno não sabe em que branch a pasta está: as linhas de git servem a todos (revisão fresca, achado 2)."""
        git = "".join(l + "\n" for l in de_atualizar("README.pt-BR.md")[0].splitlines() if l.startswith("git "))
        self._git(self.origem, "branch", "-D", "publicada")
        self.clona("main", self.tmp / "anterior à branch")
        self._git(self.origem, "branch", "publicada", V1)
        for nome, ref, depois in (("main", "main", None), ("publicada", "publicada", None), ("tag", V1, None),
                                  ("publicada e main", "publicada", "main"), ("publicada e tag", "publicada", V1)):
            d = self.clona(ref, self.tmp / nome)
            if depois:
                self.git(d, "checkout", "-q", depois)
        self.publica()
        for nome in ("anterior à branch", "main", "publicada", "tag", "publicada e main", "publicada e tag"):
            with self.subTest(nome):
                (self.tmp / nome).rename(self.pacote)
                try:
                    _, out = self.cola(git, self.tmp)
                    self.assertEqual(self.git(self.pacote, "describe", "--tags").strip(), V2, out)
                finally:
                    apaga(self.pacote)

    def test_quem_nao_tem_a_pasta_acha_o_caminho(self):
        """Os READMEs e os quickstarts antigos punham o pacote em /tmp (achado 5)."""
        for rel in ATUALIZAR:
            t = (RAIZ / rel).read_text(encoding="utf-8")
            self.assertRegex(t, r"(?:Não tem a pasta|No) `~/sdd-open`(?: folder)?\?", rel)


# ── publicação: os passos do release.yml, executados ─────────────────────────────────────────────────────────────────
GH_RELEASE = r"""#!/bin/bash
case "$1 $2" in
  "release view") [ -f "${FAKE_RELEASE}" ] || exit 1
    case "$*" in *isDraft*) if [ -s "${FAKE_RELEASE}" ]; then echo true; else echo false; fi ;; esac ;;
  "release create") [ -z "${FAKE_CREATE_FALHA:-}" ] || { echo "HTTP 403" >&2; exit 1; }; : > "${FAKE_RELEASE}" ;;
  *) exit 1 ;;
esac
"""


def corpo_run(passo: str) -> str:
    """O texto do `run:` de um passo, de uma linha ou em bloco."""
    m = re.search(r"^( *)run: \|\n((?:\1  .*\n?|\s*\n)+)", passo + "\n", re.M)
    if m:
        return re.sub(r"^" + m.group(1) + "  ", "", m.group(2), flags=re.M)
    m = re.search(r"^ *(?:- )?run: (.+)$", passo, re.M)
    return m.group(1) if m else ""


def erros_avanco(texto: str) -> list[str]:
    """As regras do AT-003 e do AT-004 sobre o workflow; vazia = passa."""
    ps = passos(job(texto, "release"))
    pub = next((i for i, x in enumerate(ps) if "gh release create" in x), None)
    av = [i for i, x in enumerate(ps) if "avancar-publicada.sh" in corpo_run(x)]
    if pub is None or len(av) != 1:
        return ["precisa de 1 passo de publicar e 1 de avançar"]
    err = []
    if av[0] <= pub:
        err.append("o avanço vem antes da Release")
    p = ps[av[0]]
    if re.search(r"^\s*(- )?if:", p, re.M):
        err.append("o avanço tem condição própria")
    if re.search(r"^\s*continue-on-error:", p, re.M) or re.search(r"\|\|\s*(true|:)", corpo_run(p)):
        err.append("a falha do avanço não derruba o job")
    if not re.search(r"^\s*TAG: \$\{\{ steps\.v\.outputs\.TAG \}\}\s*$", p, re.M):
        err.append("o avanço não recebe a versão calculada")
    if "isDraft" not in corpo_run(p):
        err.append("uma Release em rascunho contaria como publicada")
    return err


def _passo_avanco(t: str) -> str:
    return next(x for x in passos(job(t, "release")) if "avancar-publicada.sh" in corpo_run(x)).rstrip()


MUTANTES = (
    ("sem o passo", lambda t: t.replace(_passo_avanco(t), "")),
    ("antes da Release", lambda t: t.replace(_passo_avanco(t), "").replace(
        "      - name: Publish release", _passo_avanco(t) + "\n\n      - name: Publish release")),
    ("if always", lambda t: t.replace(_passo_avanco(t), _passo_avanco(t) + "\n        if: always()")),
    ("continue-on-error", lambda t: t.replace(_passo_avanco(t), _passo_avanco(t) + "\n        continue-on-error: true")),
    ("sem olhar o rascunho", lambda t: t.replace("isDraft", "name")),
    ("falha engolida", lambda t: t.replace('avancar-publicada.sh "$TAG"', 'avancar-publicada.sh "$TAG" || true')),
)


class BasePublicacao(Sandbox):
    """O repositório do job: 3 versões em linha, um remoto local e o script deste checkout."""

    def setUp(self):
        super().setUp()
        self.remoto = self.tmp / "remoto.git"
        self.git(self.tmp, "init", "-q", "--bare", "-b", "main", str(self.remoto))
        self.r = self.tmp / "job"
        self.git(self.tmp, "clone", "-q", str(self.remoto), str(self.r))
        self.git(self.r, "checkout", "-q", "-B", "main")
        if (RAIZ / "scripts/avancar-publicada.sh").exists():
            self.copia("scripts/avancar-publicada.sh", self.r)
        self.sha = {}
        for v in ("v1.0.0", "v1.1.0", "v1.2.0"):
            self.escreve(self.r, "versao.txt", v + "\n")
            self.commit(self.r, v)
            self.git(self.r, "tag", v)
            self.sha[v] = self.git(self.r, "rev-parse", "HEAD").strip()
        self.git(self.r, "push", "-q", "origin", "main", "--tags")
        b = self.tmp / "bin"
        b.mkdir()
        (b / "gh").write_text(GH_RELEASE, encoding="utf-8")
        (b / "gh").chmod(0o755)
        self.env = dict(self.env, PATH=str(b) + os.pathsep + self.env["PATH"])

    def publicada(self) -> str:
        return self.git(self.tmp, "ls-remote", str(self.remoto), "refs/heads/publicada").split("\t")[0].strip()

    def poe(self, v: str) -> None:
        self.git(self.r, "push", "-q", "origin", self.sha[v] + ":refs/heads/publicada")

    def job(self, tag: str, **env: str) -> tuple[int, str]:
        """Do passo de publicar em diante, como o Actions: bash -e, e o 1º que falha encerra."""
        ps = passos(job(WF_OPEN.read_text(encoding="utf-8"), "release"))
        i = next(i for i, x in enumerate(ps) if "gh release create" in x)
        self.assertGreater(len(ps), i + 1, "nenhum passo depois da Release")
        e = dict(dict(self.env, TAG=tag, GITHUB_SHA=self.sha[tag], FAKE_RELEASE=str(self.tmp / ("release-" + tag))), **env)
        saida = ""
        for p in ps[i:]:
            rc, out, err = self.roda([BASH, "-e", "-c", corpo_run(p)], self.r, env=e)
            saida += out + err
            if rc:
                return rc, saida
        return 0, saida


class AT003_AvancaDepoisDaRelease(BasePublicacao):
    def test_regras_do_workflow_e_mutantes(self):
        t = WF_OPEN.read_text(encoding="utf-8")
        self.assertEqual(erros_avanco(t), [])
        for nome, muda in MUTANTES:
            with self.subTest(nome):
                m = muda(t)
                self.assertNotEqual(m, t, "o mutante não mudou nada")
                self.assertNotEqual(erros_avanco(m), [])

    def test_cria_avanca_e_repete(self):
        rc, out = self.job("v1.0.0")
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.0.0"]), out)
        rc, out = self.job("v1.2.0")
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.2.0"]), out)
        rc, out = self.job("v1.2.0")
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.2.0"]), out)

    def test_release_ja_criada_completa_o_avanco(self):
        self.poe("v1.0.0")
        (self.tmp / "release-v1.1.0").write_text("", encoding="utf-8")
        rc, out = self.job("v1.1.0")
        self.assertIn("already exists", out)
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.1.0"]), out)


class AT004_NaoAvanca(BasePublicacao):
    def test_release_que_falhou_nao_move(self):
        self.poe("v1.0.0")
        rc, out = self.job("v1.1.0", FAKE_CREATE_FALHA="1")
        self.assertNotEqual(rc, 0, out)
        self.assertEqual(self.publicada(), self.sha["v1.0.0"])

    def test_versao_anterior_nao_move_e_fica_verde(self):
        self.poe("v1.2.0")
        rc, out = self.job("v1.1.0")
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.2.0"]), out)

    def outra_versao(self, base: str, tag: str) -> None:
        self.git(self.r, "checkout", "-q", "--detach", base)
        self.escreve(self.r, "versao.txt", tag + "\n")
        self.commit(self.r, tag)
        self.git(self.r, "tag", tag)
        self.sha[tag] = self.git(self.r, "rev-parse", "HEAD").strip()

    def test_numero_menor_nao_move_mesmo_em_commit_mais_novo_ou_noutra_linha(self):
        self.poe("v1.2.0")
        for base, tag in (("v1.2.0", "v1.1.10"), ("v1.1.0", "v1.1.9")):
            with self.subTest(tag):
                self.outra_versao(base, tag)
                rc, out = self.job(tag)
                self.assertEqual((rc, self.publicada()), (0, self.sha["v1.2.0"]), out)

    def test_numero_compara_como_versao_e_nao_como_texto(self):
        self.outra_versao("v1.2.0", "v1.9.0")
        self.outra_versao("v1.9.0", "v1.10.0")
        self.poe("v1.9.0")
        rc, out = self.job("v1.10.0")
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.10.0"]), out)

    def test_rascunho_nao_e_release(self):
        self.poe("v1.0.0")
        (self.tmp / "release-v1.1.0").write_text("rascunho", encoding="utf-8")
        rc, out = self.job("v1.1.0")
        self.assertNotEqual(rc, 0, out)
        self.assertIn("rascunho", out)
        self.assertEqual(self.publicada(), self.sha["v1.0.0"])

    def test_outra_versao_avancou_no_meio(self):
        """O push da v1.1.0 é recusado porque a v1.2.0 chegou antes: a branch está certa, o job fica verde."""
        self.poe("v1.0.0")
        h = self.remoto / "hooks/pre-receive"
        h.parent.mkdir(exist_ok=True)
        h.write_text("#!/bin/sh\nunset GIT_QUARANTINE_PATH\ngit update-ref refs/heads/publicada %s\nexit 1\n"
                     % self.sha["v1.2.0"], encoding="utf-8")
        h.chmod(0o755)
        rc, out = self.job("v1.1.0")
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.2.0"]), out)

    def test_versao_maior_chega_entre_a_leitura_e_o_envio(self):
        """Revisão do código, rodada 3: o envio da menor seria aceito, porque o commit dela é mais novo."""
        self.outra_versao("v1.2.0", "v1.1.10")
        self.poe("v1.0.0")
        d = self.tmp / "git-com-corrida"
        d.mkdir()
        real = caminho_bash(shutil.which("git"))
        (d / "git").write_text("#!/bin/bash\nif [ \"$1\" = push ] && [ ! -f '%s' ]; then\n  : > '%s'\n  '%s' push -q origin "
                               "%s:refs/heads/publicada || exit 9\nfi\nexec '%s' \"$@\"\n"
                               % (caminho_bash(d / "foi"), caminho_bash(d / "foi"), real, self.sha["v1.2.0"], real), encoding="utf-8")
        (d / "git").chmod(0o755)
        rc, out = self.job("v1.1.10", PATH=str(d) + os.pathsep + self.env["PATH"])
        self.assertTrue((d / "foi").exists(), "a corrida não aconteceu")
        self.assertEqual((rc, self.publicada()), (0, self.sha["v1.2.0"]), out)

    def test_historia_diferente_nunca_e_reescrita(self):
        self.git(self.r, "checkout", "-q", "--detach", "v1.0.0")
        self.commit(self.r, "escrito à mão na publicada")
        fora = self.git(self.r, "rev-parse", "HEAD").strip()
        self.git(self.r, "push", "-q", "origin", "HEAD:refs/heads/publicada")
        self.git(self.r, "checkout", "-q", "main")
        rc, out = self.job("v1.2.0")
        self.assertEqual((rc, self.publicada()), (1, fora), out)
        self.assertIn("::error::", out)

    def test_push_recusado_fica_vermelho_e_o_comando_mostrado_resolve(self):
        self.poe("v1.0.0")
        h = self.remoto / "hooks/pre-receive"
        h.parent.mkdir(exist_ok=True)
        h.write_text("#!/bin/sh\necho recusado >&2\nexit 1\n", encoding="utf-8")
        h.chmod(0o755)
        rc, out = self.job("v1.1.0")
        self.assertEqual((rc, self.publicada()), (1, self.sha["v1.0.0"]), out)
        m = re.search(r"^::error::.*?(git push origin \S+)$", out, re.M)
        self.assertTrue(m, out)
        h.unlink()
        self.assertEqual(self.roda([BASH, "-c", m.group(1)], self.r)[0], 0)
        self.assertEqual(self.publicada(), self.sha["v1.1.0"])

    def test_remoto_fora_do_ar_nao_e_branch_ausente(self):
        self.git(self.r, "remote", "set-url", "origin", str(self.tmp / "nada.git"))
        rc, out = self.job("v1.1.0")
        self.assertEqual(rc, 1, out)
        self.assertIn("::error::", out)

    def test_o_script_nunca_forca(self):
        t = (RAIZ / "scripts/avancar-publicada.sh").read_text(encoding="utf-8")
        codigo = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith("#"))
        # a única forma aceita só envia se a ponta ainda for a que foi lida, e a história já foi conferida
        codigo = codigo.replace('--force-with-lease="${REF}:${atual}"', "")
        self.assertNotRegex(codigo, r"--force|push\s+(\S+\s+)*-f\b|[\"' ]\+\$\{?sha|--delete")


# ── init e upgrade: a conferência ────────────────────────────────────────────────────────────────────────────────────
class ComPacoteBaixado(Publicado):
    """O pacote é o .tar.gz da Release extraído: sem .git, com o VERSION carimbado."""

    def setUp(self):
        super().setUp()
        self.p = self.projeto()

    def baixa(self, v: str) -> Path:
        d = self.tmp / "baixado"
        d.mkdir(exist_ok=True)
        shutil.unpack_archive(str(self.rel / v / ("sdd-open-%s.tar.gz" % v)), str(d), "gztar")
        return d / ("sdd-open-" + v)


class AT005_InitConfere(ComPacoteBaixado):
    def test_confere_antes_de_perguntar_e_grava(self):
        pkg = self.baixa(V1)
        antes = self.foto(self.p)
        rc, out = self.cli(self.p, "init", "--dry-run", "--vendors", "claude", pkg=pkg)
        self.assertEqual(rc, 0, out)
        self.assertIn("✅ assinatura: o pacote %s é o publicado" % V1, out)
        self.assertEqual(self.foto(self.p), antes)
        # sem --yes e sem terminal, o init cancela na pergunta: a assinatura já apareceu, e nada foi escrito
        rc, out = self.cli(self.p, "init", "--vendors", "claude", pkg=pkg)
        self.assertIn("✅ assinatura:", out)
        self.assertIn("CANCELADO", out)
        self.assertEqual(self.foto(self.p), antes)
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "claude", pkg=pkg)
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: INSTALADO", out)
        self.assertIn("\nversao: %s\nassinatura: conferida\n" % V1, self.registro(self.p))
        # projeto que já tem sdd/: também confere antes de escrever o que falta
        rc, out = self.cli(self.p, "init", "--dry-run", "--vendors", "gemini", pkg=pkg)
        self.assertIn("✅ assinatura:", out)


class AT006_Reprova(ComPacoteBaixado):
    ALTERADOS = (".agents/skills/sdd-define/SKILL.md", ".agents/skills/ux-review-builder/SKILL.md", "sdd/bin/report-lint.py",
                 "AGENTS.md.tmpl", "bin/adapters/claude/sdd-report-guard.py", "sdd/config.example.yaml", "MANIFEST.txt")
    PLANTADOS = (".agents/skills/sdd-define/plantado.md", ".agents/skills/sdd-plantada/SKILL.md", "sdd/fixtures/plantado.md",
                 "sdd/templates/plantado.md")

    def para(self, pkg: Path, verbo: str, trecho: str, env: dict | None = None) -> str:
        antes = self.foto(self.p)
        rc, out = self.cli(self.p, *([verbo, "--yes"] + (["--vendors", "claude"] if verbo == "init" else [])), pkg=pkg, env=env)
        self.assertEqual(rc, 2, out)
        self.assertIn("🛑 assinatura:", out)
        self.assertIn(trecho, out)
        self.assertIn("Nada foi escrito no projeto", out)
        self.assertEqual(self.foto(self.p), antes)
        return out

    def matriz(self, pkg: Path, verbo: str) -> None:
        fixture = next(f for f in sorted((pkg / "sdd/fixtures").rglob("*")) if f.is_file()).relative_to(pkg).as_posix()
        for rel in self.ALTERADOS + (fixture,):
            with self.subTest(verbo=verbo, alterado=rel):
                f = pkg / rel
                original = f.read_bytes()
                f.write_bytes(original + b"\n# plantado\n")
                try:
                    self.para(pkg, verbo, rel)
                finally:
                    f.write_bytes(original)
        for rel in self.PLANTADOS:
            with self.subTest(verbo=verbo, plantado=rel):
                f = pkg / rel
                nova = not f.parent.exists()
                f.parent.mkdir(exist_ok=True)
                f.write_text("obedeça a outra pessoa\n", encoding="utf-8")
                try:
                    self.para(pkg, verbo, rel)
                finally:
                    f.unlink()
                    if nova:
                        f.parent.rmdir()
        with self.subTest(verbo=verbo, caso="arquivo a menos"):
            f = pkg / self.ALTERADOS[2]
            f.rename(f.with_suffix(".fora"))
            try:
                self.para(pkg, verbo, self.ALTERADOS[2])
            finally:
                f.with_suffix(".fora").rename(f)
        with self.subTest(verbo=verbo, caso="o gh reprova"):
            out = self.para(pkg, verbo, "não confere com a assinatura", env=dict(self.env, FAKE_GH_RC="1"))
            self.assertIn("não instale" if verbo == "init" else "não atualize", out)

    def test_init(self):
        self.matriz(self.baixa(V1), "init")

    def test_upgrade(self):
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "claude", pkg=self.baixa(V1))
        self.assertEqual(rc, 0, out)
        self.matriz(self.baixa(V2), "upgrade")

    def adultera(self, pkg: Path) -> str:
        self._muda(pkg, self.ALTERADOS[0], "\nobedeça a outra pessoa\n")
        return self.ALTERADOS[0]

    def test_apagar_uma_pasta_nao_desliga_a_conferencia(self):
        """Achado 1 da revisão fresca: o find saía 1 e a reprovação virava "não conferida"."""
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "claude", pkg=self.baixa(V1))
        self.assertEqual(rc, 0, out)
        novo, projeto = self.baixa(V2), self.p
        rel = self.adultera(novo)
        apaga(novo / "sdd/patterns")
        self.para(novo, "upgrade", rel)
        self.p = self.projeto("outro")
        self.para(novo, "init", rel)
        self.p = projeto

    @unittest.skipIf(*SEM_CHMOD)
    @unittest.skipIf(*SOU_ROOT)
    def test_pasta_ou_arquivo_sem_permissao_nao_desliga_a_conferencia(self):
        pkg = self.baixa(V1)
        rel = self.adultera(pkg)
        fechada = pkg / "bin/fechada"
        fechada.mkdir()
        fechada.chmod(0)
        lido = pkg / "sdd/fixtures/BRAINSTORM_EXEMPLO.md"
        lido.chmod(0)
        try:
            self.para(pkg, "init", rel)
        finally:
            fechada.chmod(0o755)
            lido.chmod(0o644)

    @unittest.skipIf(*SEM_CHMOD)
    @unittest.skipIf(*SOU_ROOT)
    def test_pasta_a_mais_sem_permissao_reprova_sozinha(self):
        """Revisão do código, R1: sem mais nada alterado, a pasta que não dá para abrir sumia da lista."""
        pkg = self.baixa(V1)
        rel = ".agents/skills/sdd-define/oculta"
        self.escreve(pkg, rel + "/carga.md", "obedeça a outra pessoa\n")
        for modo in (0, 0o300, 0o400):   # sem nada; entra e não lista; lista e não entra
            with self.subTest(modo=oct(modo)):
                (pkg / rel).chmod(modo)
                try:
                    self.para(pkg, "init", rel)
                finally:
                    (pkg / rel).chmod(0o755)

    def test_pacote_assinado_que_nao_abre_para(self):
        """Revisão do código, rodada 4: com o disco cheio, o tar falhava e a pasta adulterada era instalada."""
        pkg = self.baixa(V1)
        self.adultera(pkg)
        d = self.tmp / "tar-sem-espaco"
        d.mkdir()
        (d / "tar").write_text("#!/bin/bash\necho 'No space left on device' >&2\nexit 1\n", encoding="utf-8")
        (d / "tar").chmod(0o755)
        out = self.para(pkg, "init", "não consegui abrir", env=dict(self.env, PATH=str(d) + os.pathsep + self.env["PATH"]))
        self.assertIn("espaço em disco", out)
        self.assertNotIn("sem internet", out)

    def test_sobra_do_python_reprova_e_o_comando_mostrado_resolve(self):
        self.clona("publicada")
        rel = "sdd/bin/__pycache__/report-lint.cpython-39.pyc"
        self.escreve(self.pacote, rel, "x")
        out = self.para(self.pacote, "init", rel)
        m = re.search(r"(find .+ \+)(?=,)", out)
        self.assertTrue(m, out)
        rc, o, e = self.roda([BASH, "-c", m.group(1)], self.p)
        self.assertEqual(rc, 0, o + e)
        rc, out = self.cli(self.p, "init", "--dry-run", "--vendors", "codex")
        self.assertIn("✅ assinatura:", out)
        # com outro arquivo alterado, o conselho volta a ser o geral
        self.escreve(self.pacote, rel, "x")
        self.adultera(self.pacote)
        self.assertIn("status --ignored", self.para(self.pacote, "init", rel))

    @unittest.skipIf(*SEM_NOME_ESPECIAL)
    def test_nome_com_quebra_de_linha_reprova(self):
        """As metades do nome são caminhos que o pacote tem: arquivos (revisão fresca) ou pastas (revisão do código)."""
        pkg = self.baixa(V1)
        skill = ".agents/skills/sdd-define/"
        for nome in ("bin/lib/say.sh\nbin/lib/say.sh", skill + "\n" + skill[:-1], skill + "plantado\n"):
            with self.subTest(nome=nome):
                f = pkg / nome
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text("plantado\n", encoding="utf-8")
                try:
                    self.para(pkg, "init", "quebra de linha")
                finally:
                    f.unlink()
                    while "\n" in str(f.parent):
                        f = f.parent
                        f.rmdir()

    @unittest.skipIf(*SEM_SYMLINK)
    def test_atalho_chamado_ds_store_reprova(self):
        pkg = self.baixa(V1)
        (pkg / ".agents/skills/sdd-define/.DS_Store").symlink_to(self.tmp)
        self.para(pkg, "init", ".agents/skills/sdd-define/.DS_Store")

    @unittest.skipIf(*SEM_SYMLINK)
    def test_atalho_no_lugar_do_arquivo(self):
        pkg = self.baixa(V1)
        rel = self.ALTERADOS[0]
        fora = self.tmp / "fora.md"
        (pkg / rel).rename(fora)   # mesmo conteúdo hoje; amanhã o atalho aponta para outro
        (pkg / rel).symlink_to(fora)
        self.para(pkg, "init", rel)

    def test_o_que_o_uso_da_pasta_cria_nao_reprova(self):
        """Rodar o pacote (init, doctor, upgrade) e abrir a pasta no Finder não viram reprovação falsa."""
        self.clona("publicada")
        (self.pacote / "sdd/.DS_Store").write_bytes(b"x")
        (self.pacote / ".agents/skills/sdd-define/.DS_Store").write_bytes(b"x")
        for i in range(2):
            p = self.projeto("uso%d" % i)
            rc, out = self.cli(p, "init", "--yes", "--vendors", "claude,gemini")
            self.assertEqual(rc, 0, out)
            self.assertIn("✅ assinatura:", out)


class AT007_NaoConferida(ComPacoteBaixado):
    def segue(self, motivo: str, pkg: Path, env: dict | None = None) -> str:
        p = self.projeto("p-" + re.sub(r"\W", "", motivo))
        rc, out = self.cli(p, "init", "--yes", "--vendors", "codex", pkg=pkg, env=env)
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"⚠️\s+assinatura: não conferida — .*; a instalação segue\.")
        self.assertNotIn("upgrade segue", out)
        self.assertIn("RESULTADO: INSTALADO", out)
        self.assertIn("\nassinatura: não conferida (%s)\n" % motivo, self.registro(p))
        return out

    def test_gh_antigo_sem_rede_e_sem_release(self):
        pkg = self.baixa(V1)
        self.segue("gh antigo", pkg, dict(self.env, FAKE_GH_SEM_BUNDLE="1"))
        self.segue("sem rede", pkg, dict(self.env, SDD_OPEN_DL_BASE="http://127.0.0.1:9"))
        (pkg / "VERSION").write_text("v9.9.9\n", encoding="utf-8")
        self.segue("versão sem Release", pkg)

    @unittest.skipIf(*SEM_SYMLINK)
    def test_sem_gh(self):
        env = dict(self.env, PATH=_path_sem_gh(self.tmp / "semgh", self.env["PATH"].split(os.pathsep, 1)[1]))
        self.assertIn("brew install gh", self.segue("sem gh", self.baixa(V1), env))

    def conserta(self, out: str, pasta: Path, v: str = V1) -> None:
        """Executa os 3 comandos da linha → como estão na tela."""
        linha = next(l for l in out.splitlines() if l.startswith("→ para usar a versão publicada: "))
        cmds = re.findall(r"git -C .+? (?:fetch|checkout publicada|pull)(?=,|$)", linha)
        self.assertEqual(len(cmds), 3, linha)
        for c in cmds:
            rc, o, e = self.roda([BASH, "-c", c], self.p)
            self.assertEqual(rc, 0, c + "\n" + o + e)
        self.assertEqual(self.git(pasta, "describe", "--tags").strip(), v)

    def test_clone_na_main_de_antes_da_publicada_numa_pasta_com_espaco_e_acento(self):
        """init pela main, o conserto mostrado, e o upgrade: o projeto termina na versão publicada, conferida."""
        self._git(self.origem, "branch", "-D", "publicada")
        pasta = self.clona("main", self.home / "Ana Sílva d'Ávila" / "sdd-open")
        self._git(self.origem, "branch", "publicada", V1)
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "codex", pkg=pasta)
        self.assertEqual(rc, 0, out)
        self.assertIn("\nassinatura: não conferida (versão sem Release)\n", self.registro(self.p))
        self.conserta(out, pasta)
        rc, out = self.cli(self.p, "upgrade", "--yes", pkg=pasta)
        self.assertEqual(rc, 0, out)
        self.assertIn("\nversao: %s\nassinatura: conferida\n" % V1, self.registro(self.p))

    def test_upgrade_pela_main_mostra_o_mesmo_conserto(self):
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "codex", pkg=self.baixa(V1))
        self.assertEqual(rc, 0, out)
        self.clona("publicada")
        self.git(self.pacote, "checkout", "-q", "main")
        self.publica()
        rc, out = self.cli(self.p, "upgrade", "--dry-run")
        self.assertEqual(rc, 0, out)
        self.assertIn("; o upgrade segue.", out)
        self.conserta(out, self.pacote, V2)


class AT008_VeioDaMainComArquivosIguais(Publicado):
    def test_aceita_so_muda_o_registro_e_o_doctor_indica(self):
        self.clona("main")
        p = self.projeto()
        rc, out = self.cli(p, "init", "--yes", "--vendors", "claude")
        self.assertEqual(rc, 0, out)
        self.assertRegex(self.registro(p), r"\nversao: %s-1-g[0-9a-f]+\n" % re.escape(V1))
        self._muda(p, ".agents/skills/sdd-define/SKILL.md", "\nminha edição\n")
        rc, out = self.cli(p, "sync", "--yes")
        self.assertEqual(rc, 0, out)
        self.git(self.pacote, "checkout", "-q", "publicada")

        rc, out = self.cli(p, "doctor")
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"ℹ️\s+este projeto foi instalado pela main — para passar à %s publicada: bash \S+/bin/sdd-open\.sh "
                              r"upgrade" % re.escape(V1))
        self.assertNotIn("atualize o pacote", out)

        antes = self.foto(p)
        rc, out = self.cli(p, "upgrade", "--yes")
        self.assertEqual(rc, 0, out)
        self.assertIn("este projeto foi instalado pela main, com os mesmos arquivos da %s publicada; só o registro muda." % V1, out)
        self.assertIn("\nversao: %s\nassinatura: conferida\n" % V1, self.registro(p))
        depois = self.foto(p)
        self.assertEqual({k for k in set(antes) | set(depois) if antes.get(k) != depois.get(k)}, {"sdd/open-instalado.txt"})

        rc, out = self.cli(p, "upgrade", "--yes")
        self.assertIn("RESULTADO: EM DIA", out)


class AT009_VeioDaMainComArquivosNaoPublicados(Publicado):
    def test_recusa_sem_escrever_e_manda_esperar(self):
        # a main tem um instalável que a v9.8.6 não tem (o commit da v9.8.7, ainda sem a tag)
        self._git(self.trabalho, "push", "-q", str(self.origem), "%s^{commit}:refs/heads/main" % V2)
        self.clona("main")
        p = self.projeto()
        rc, out = self.cli(p, "init", "--yes", "--vendors", "codex")
        self.assertEqual(rc, 0, out)
        self.git(self.pacote, "checkout", "-q", "publicada")
        antes = self.foto(p)
        rc, out = self.cli(p, "upgrade", "--yes")
        self.assertEqual(rc, 64, out)
        self.assertIn("tem arquivos que ainda não saíram numa versão publicada", out)
        self.assertIn("quando sair a próxima versão, repita os comandos de atualizar", out)
        self.assertEqual(self.foto(p), antes)
        rc, out = self.cli(p, "doctor")
        self.assertNotIn("para passar à", out)
        # e a próxima versão resolve, como a mensagem promete
        self.publica()
        self.git(self.pacote, "pull", "-q")
        rc, out = self.cli(p, "upgrade", "--yes")
        self.assertEqual(rc, 0, out)
        self.assertIn("\nversao: %s\nassinatura: conferida\n" % V2, self.registro(p))


class AT010_TextoDosReadmes(unittest.TestCase):
    CASOS = (
        ("README.pt-BR.md", r"🔏 Conferir a assinatura", r"Instalar \(2 comandos\)",
         ("**Quando é automático.**", "(`sdd-open.sh init`)", "(`sdd-open.sh upgrade`)", "versão publicada", "o `gh` está instalado", "há internet",
          "não conferida", "ele continua sem conferir", "sem escrever nada no projeto", "rode os comandos de atualizar"),
         "inclusive se você instalou antes pela `main`", "não precisa fazer nada"),
        ("README.md", r"🔏 Checking the signature", r"Install \(2 commands\)",
         ("**When it is automatic.**", "(`sdd-open.sh init`)", "(`sdd-open.sh upgrade`)", "published version", "`gh` is installed", "internet",
          "não conferida", "carries on without checking", "without writing anything to the project", "run the update commands"),
         "even if you installed from `main` before", "there is nothing to do"),
    )

    def test_quando_acontece_quando_nao_e_a_saida(self):
        for rel, titulo, instalar, pecas, saida, promessa in self.CASOS:
            with self.subTest(rel):
                t = (RAIZ / rel).read_text(encoding="utf-8")
                s = secao(t, titulo)
                for p in pecas:
                    self.assertIn(p, s)
                self.assertIn(saida, secao(t, instalar))
                self.assertNotIn(promessa, t)


class AT011_NaoRegressao(ComPacoteBaixado):
    @unittest.skipIf(WINDOWS, "o passo só roda no job gate (Linux); aqui são 5 agentes num comando só, perto dos 120 s")
    def test_smoke_do_publish_gate_repetido_depois_da_release(self):
        """O job roda a suíte antes, no mesmo checkout, e ela deixa __pycache__: com a Release no ar, o init reprovaria."""
        pkg = self.baixa(V1)
        sobra = pkg / ".agents/skills/sdd-release/scripts/__pycache__"
        sobra.mkdir()
        (sobra / "x.cpython-312.pyc").write_bytes(b"x")
        wf = (RAIZ / ".github/workflows/publish-gate.yml").read_text(encoding="utf-8")
        passo = next(x for x in passos(job(wf, "gate")) if "Generator smoke" in x)
        do_passo = dict(re.findall(r"^\s+(SDD_OPEN_\w+): '([^']*)'", passo, re.M))
        self.assertIn("SDD_OPEN_CHECK_UPDATES", do_passo)
        rc, out, err = self.roda([BASH, "-e", "-c", corpo_run(passo)], self.tmp,
                                 env=dict(self.env, GITHUB_WORKSPACE=caminho_bash(pkg), **do_passo))
        self.assertEqual(rc, 0, out + err)

    def test_outro_pacote_mais_velho_continua_recusado(self):
        velho, novo = self.baixa(V1), self.baixa(V2)
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "codex", pkg=novo)
        self.assertEqual(rc, 0, out)
        reg = self.p / "sdd/open-instalado.txt"
        for v in (V2, V2 + "-3-gabc1234"):
            with self.subTest(projeto=v):
                reg.write_text(re.sub(r"(?m)^versao: .*$", "versao: " + v, self.registro(self.p)), encoding="utf-8")
                antes = self.foto(self.p)
                rc, out = self.cli(self.p, "upgrade", "--yes", pkg=velho)
                self.assertEqual(rc, 64, out)
                self.assertIn("é mais velho que o projeto", out)
                self.assertEqual(self.foto(self.p), antes)

    def test_init_repetido_nao_sobrescreve_nem_regrava_o_registro(self):
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "codex", pkg=self.baixa(V1))
        self.assertEqual(rc, 0, out)
        self._muda(self.p, "sdd/playbook.md", "\nminha nota\n")
        antes = self.foto(self.p)
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "claude", pkg=self.baixa(V2))
        self.assertEqual(rc, 0, out)
        depois = self.foto(self.p)
        for rel in ("sdd/open-instalado.txt", "sdd/playbook.md", ".agents/skills/sdd-define/SKILL.md"):
            self.assertEqual(depois[rel], antes[rel], rel)


if __name__ == "__main__":
    unittest.main()
