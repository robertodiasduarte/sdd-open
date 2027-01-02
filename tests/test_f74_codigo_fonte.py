"""F74 (AT-001 a AT-009): o aviso de assinatura no código-fonte do SDD Open.

Os dois lados rodam de verdade: um clone deste repositório (com os scripts desta árvore por cima) e as pastas que só
imitam o código-fonte. No clone e na worktree sai a linha neutra; em todo o resto, o ⚠️ da F55, letra por letra. Sem o
histórico do git aqui (cópia de git archive, clone raso), os testes que clonam pulam; no CI, falham.
"""
from __future__ import annotations

import os
import shutil
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, SEM_SYMLINK, Sandbox

ORIGEM = "4669ca4290890ca1a21ccfde1659179b9ffedab2"
# de onde vem o histórico: esta árvore, ou, numa cópia sem .git (a sabotagem roda numa), o clone que a variável aponta
HISTORICO = os.environ.get("SDD_F74_HISTORICO") or str(RAIZ)
LIB = "sdd/bin/lib/codigo-fonte.sh"
NEUTRA = "ℹ️ Código-fonte do SDD Open: a assinatura RDD não se aplica aqui, só no projeto que instala o pacote."
AVISO = ("⚠️ Assinatura RDD não conferida neste projeto. Para conferir agora: "
         "bash <a pasta onde você baixou o SDD Open>/bin/sdd-open.sh verificar")
# o que esta frente muda: vai por cima do clone (que tem só o que já foi commitado)
DESTA_ARVORE = (LIB, "sdd/bin/assinatura-frase.sh", "sdd/bin/abertura.sh", "bin/sdd-open.sh", "MANIFEST.txt")


def foto(pasta: Path) -> dict:
    return {str(p.relative_to(pasta)): p.read_bytes() for p in sorted(pasta.rglob("*"))
            if p.is_file() and ".git" not in p.relative_to(pasta).parts}


class _Base(Sandbox):
    def abre(self, pasta: Path, *args: str, env: dict | None = None) -> list[str]:
        rc, out, err = self.roda([BASH, "sdd/bin/abertura.sh", *args], pasta, env=env)
        self.assertEqual((rc, err), (0, ""))
        return [ln for ln in out.split("\n") if ln]

    def avisa(self, pasta: Path, env: dict | None = None) -> None:
        for args in ((), ("--inicio",)):
            self.assertEqual(self.abre(pasta, *args, env=env), [AVISO])

    def verificar(self, pasta: Path) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, "bin/sdd-open.sh", "verificar"], pasta)
        return rc, out + err


class _Fonte(_Base):
    def setUp(self):
        super().setUp()
        rc, _, _ = self.roda(["git", "-C", HISTORICO, "merge-base", "--is-ancestor", ORIGEM, "HEAD"], self.tmp)
        if rc != 0:
            motivo = "sem o histórico do SDD Open aqui (cópia de git archive ou clone raso)"
            if os.environ.get("GITHUB_ACTIONS") == "true":
                self.fail("no CI o checkout tem o histórico inteiro (fetch-depth: 0): " + motivo)
            self.skipTest(motivo)
        self.fonte = self.tmp / "fonte"
        self.git(self.tmp, "clone", "-q", "--no-tags", "--no-checkout", HISTORICO, str(self.fonte))
        # fora de branch: a desta pasta pode ser a de uma frente da fila, e a abertura mostraria o cartão dela (F78 s2)
        sha = self.roda(["git", "-C", str(self.fonte), "rev-parse", "HEAD"], self.tmp)[1].strip()
        self.git(self.fonte, "update-ref", "--no-deref", "HEAD", sha)
        # só as pastas que os scripts leem: a árvore inteira (documentos das frentes) custaria segundos por teste
        self.git(self.fonte, "checkout", "-q", "HEAD", "--", "VERSION", "MANIFEST.txt", ".gitattributes", "bin",
                 "scripts", "sdd/bin", ".agents/skills/sdd-define")
        self.por_cima(self.fonte)

    def por_cima(self, destino: Path) -> None:
        for rel in DESTA_ARVORE:
            if (RAIZ / rel).is_file():
                self.copia(rel, destino)

    def copia_sem_git(self, destino: Path) -> Path:
        shutil.copytree(str(self.fonte), str(destino), ignore=shutil.ignore_patterns(".git"), dirs_exist_ok=True)
        return destino

    def outro_repo(self, nome: str = "projeto") -> Path:
        """A pasta inteira do clone, sem o .git, commitada noutro repositório."""
        p = self.copia_sem_git(self.repo(nome))
        self.git(p, "add", "VERSION", "MANIFEST.txt")
        self.git(p, "commit", "-q", "-m", "meu projeto")
        return p


class CodigoFonte(_Fonte):
    def confere(self, pasta: Path) -> None:
        for args in ((), ("--inicio",)):
            linhas = self.abre(pasta, *args)
            self.assertEqual(linhas, [NEUTRA])
            for proibido in ("⚠️", "🔏", "conferida"):
                self.assertNotIn(proibido, linhas[0])

    def test_at001_clone_com_e_sem_remoto(self):
        antes = foto(self.fonte)
        self.confere(self.fonte)
        self.git(self.fonte, "remote", "remove", "origin")
        self.confere(self.fonte)
        self.assertEqual(foto(self.fonte), antes, "a abertura não escreve")

    def test_at002_worktree(self):
        w = self.tmp / "frente"
        self.git(self.fonte, "worktree", "add", "-q", "-b", "frente", str(w))
        self.por_cima(w)
        self.confere(w)

    def test_at007_verificar_no_codigo_fonte(self):
        antes = foto(self.fonte)
        rc, out = self.verificar(self.fonte)
        self.assertEqual(rc, 20, out)
        self.assertIn("RESULTADO: NÃO SE APLICA\n→ ", out)
        for proibido in ("upgrade", "doctor", "NÃO CONFERIDO", "⚠️"):
            self.assertNotIn(proibido, out)
        self.assertEqual(foto(self.fonte), antes, "o verificar não escreve")

    def test_at008_copia_divergente_da_skill_ainda_avisa(self):
        linhas = self.abre(self.fonte, "--skill", "sdd-define", "--versao", "0.0.1")
        self.assertEqual(linhas[0], NEUTRA)
        self.assertEqual(len(linhas), 2)
        self.assertTrue(linhas[1].startswith("⚠️ A sdd-define que o agente carregou é a v0.0.1, mas a deste projeto é a v"))


class SoParteDosSinais(_Fonte):
    def test_at004_pacote_do_git_archive(self):
        tar = self.tmp / "p.tar"
        self.git(self.fonte, "archive", "--prefix=pacote/", "-o", str(tar), "HEAD")
        rc, out, err = self.roda(["tar", "-xf", tar.name], self.tmp)
        self.assertEqual(rc, 0, out + err)
        p = self.tmp / "pacote"
        self.por_cima(p)
        self.avisa(p)
        self.git(p, "init", "-q")
        self.avisa(p)
        rc, out = self.verificar(p)
        self.assertEqual(rc, 20)
        self.assertIn("RESULTADO: NÃO CONFERIDO", out)

    def test_at004_copia_da_pasta_inteira(self):
        self.avisa(self.copia_sem_git(self.tmp / "solta"))
        p = self.outro_repo()
        self.avisa(p)
        # os objetos do SDD Open no repositório, sem serem o histórico dele
        self.git(p, "fetch", "-q", str(self.fonte), "HEAD:refs/heads/sdd-open")
        self.git(p, "cat-file", "-e", ORIGEM)
        self.avisa(p)
        self.git(p, "remote", "add", "origin", "https://github.com/robertodiasduarte/sdd-open.git")
        self.avisa(p)

    def test_at004_falta_um_arquivo_ou_o_version_expandido(self):
        for rel in ("MANIFEST.txt", "VERSION", "bin/sdd-open.sh", "scripts/publish-gate.sh"):
            with self.subTest(falta=rel):
                alvo = self.fonte / rel
                guardado = alvo.read_bytes()
                alvo.unlink()
                self.avisa(self.fonte)
                alvo.write_bytes(guardado)
        for texto in ("v2.58.0\n", "", "x $Format:%H$\n"):
            with self.subTest(version=texto):
                (self.fonte / "VERSION").write_text(texto, encoding="utf-8")
                self.avisa(self.fonte)

    def test_at004_clone_raso(self):
        raso = self.tmp / "raso"
        self.git(self.tmp, "clone", "-q", "--depth", "1", self.fonte.as_uri(), str(raso))
        self.por_cima(raso)
        self.avisa(raso)

    def test_at004_subpasta_do_clone(self):
        self.avisa(self.copia_sem_git(self.fonte / "dentro"))

    def test_at005_sinal_de_instalacao_vence(self):
        for rel, texto in (("sdd/open-instalado.txt", "lixo\n"), ("sdd/open-instalado.txt", ""),
                           ("sdd/open-instalado.txt", "versao: v2.58.0\n"), ("sdd/config.yaml", "vendors: claude\n")):
            with self.subTest(sinal=rel, texto=texto):
                p = self.escreve(self.fonte, rel, texto)
                env = dict(self.env, SDD_OPEN_CHECK_UPDATES="0")
                self.avisa(self.fonte, env=env)
                p.unlink()
        self.assertEqual(self.abre(self.fonte), [NEUTRA], "sem o sinal, volta a ser código-fonte")

    @unittest.skipIf(*SEM_SYMLINK)
    def test_at005_atalho_quebrado_tambem_e_sinal(self):
        for rel in ("sdd/open-instalado.txt", "sdd/config.yaml"):
            with self.subTest(sinal=rel):
                a = self.fonte / rel
                os.symlink(str(self.tmp / "nao-existe"), str(a))
                self.avisa(self.fonte)
                a.unlink()

    def test_at004_clone_raso_e_parcial_nao_vai_a_rede(self):
        # falta o 1º commit e o git sabe de onde buscar: sem a guarda, o merge-base faria um fetch sozinho
        self.git(self.fonte, "config", "uploadpack.allowFilter", "true")
        self.git(self.fonte, "config", "uploadpack.allowAnySHA1InWant", "true")
        p = self.tmp / "raso-parcial"
        self.git(self.tmp, "clone", "-q", "--no-tags", "--no-checkout", "--depth", "1", "--filter=blob:none",
                 self.fonte.as_uri(), str(p))
        self.git(p, "checkout", "-q", "HEAD", "--", "VERSION", "MANIFEST.txt", ".gitattributes", "bin", "scripts", "sdd/bin",
                 ".agents/skills/sdd-define")
        self.por_cima(p)
        objetos = p / ".git/objects"
        antes = sorted(str(f.relative_to(objetos)) for f in objetos.rglob("*"))
        self.avisa(p)
        self.assertEqual(self.verificar(p)[0], 20)
        self.assertEqual(sorted(str(f.relative_to(objetos)) for f in objetos.rglob("*")), antes, "foi à rede buscar objetos")
        self.roda(["git", "merge-base", "--is-ancestor", ORIGEM, "HEAD"], p)
        self.assertNotEqual(sorted(str(f.relative_to(objetos)) for f in objetos.rglob("*")), antes, "o caso não provaria nada")

    def test_at006_ambiente_do_git_apontando_para_o_clone(self):
        p = self.outro_repo()
        self.avisa(p, env=dict(self.env, GIT_DIR=str(self.fonte / ".git")))
        self.avisa(p, env=dict(self.env, GIT_DIR=str(self.fonte / ".git"), GIT_WORK_TREE=str(p)))

    def test_at006_git_replace_que_finge_o_historico(self):
        p = self.outro_repo()
        self.git(p, "fetch", "-q", str(self.fonte), "HEAD:refs/heads/sdd-open")
        self.git(p, "replace", "--graft", "HEAD", ORIGEM)
        self.git(p, "merge-base", "--is-ancestor", ORIGEM, "HEAD")   # o git, sem a guarda, acreditaria
        self.avisa(p)

    def test_at006_arquivo_de_enxertos_que_finge_o_historico(self):
        p = self.outro_repo()
        self.git(p, "fetch", "-q", str(self.fonte), "HEAD:refs/heads/sdd-open")
        (p / ".git/info").mkdir(exist_ok=True)
        (p / ".git/info/grafts").write_text("%s %s\n" % (self.git(p, "rev-parse", "HEAD").strip(), ORIGEM), encoding="utf-8")
        self.git(p, "merge-base", "--is-ancestor", ORIGEM, "HEAD")   # o git, sem a guarda, acreditaria
        self.avisa(p)

    def test_at006_sem_a_biblioteca(self):
        (self.fonte / LIB).unlink(missing_ok=True)
        self.avisa(self.fonte)
        rc, out = self.verificar(self.fonte)
        self.assertEqual(rc, 20)
        self.assertIn("RESULTADO: NÃO CONFERIDO", out)


class ProjetoInstalado(_Base):
    def test_at003_os_tres_estados_continuam_com_o_aviso(self):
        p = self.repo("projeto")
        rc, out, err = self.roda([BASH, RAIZ / "bin/sdd-open.sh", "init", "--yes", "--vendors", "codex"], p)
        self.assertEqual(rc, 0, out + err)
        reg = p / "sdd/open-instalado.txt"
        env = dict(self.env, SDD_OPEN_CHECK_UPDATES="0")
        for texto in ("lixo\n", "versao: v2.58.0\nassinatura: conferida, confie\n", None):
            with self.subTest(registro=texto):
                if texto is None:
                    reg.unlink()
                else:
                    reg.write_text(texto, encoding="utf-8")
                self.avisa(p, env=env)
        (p / "sdd/config.yaml").unlink()
        self.avisa(p, env=env)
        rc, out, err = self.roda([BASH, RAIZ / "bin/sdd-open.sh", "verificar"], p)
        self.assertEqual(rc, 20)
        self.assertIn("RESULTADO: NÃO CONFERIDO\n→ rode o doctor: ele diz como fazer o 1º upgrade, e rode o verificar "
                      "de novo", out + err)
        reg.write_text("versao: v2.58.0\nassinatura: não conferida (sem gh)\ngravado: instalação 2026-12-01\n",
                       encoding="utf-8")
        self.assertEqual(self.abre(p, env=env), [AVISO.replace("neste projeto", "na instalação (v2.58.0, 01/12/2026)")])


class Documentos(Sandbox):
    def test_at009_o_init_instala_a_biblioteca(self):
        p = self.repo("projeto")
        rc, out, err = self.roda([BASH, RAIZ / "bin/sdd-open.sh", "init", "--yes", "--vendors", "codex"], p)
        self.assertEqual(rc, 0, out + err)
        self.assertTrue((p / LIB).is_file())

    def test_at009_manifest_e_documentos(self):
        def le(rel: str) -> str:
            return (RAIZ / rel).read_text(encoding="utf-8")
        m = le("MANIFEST.txt").splitlines()
        self.assertIn(LIB, m)
        self.assertIn("tests/test_f74_codigo_fonte.py", m)
        for rel in ("docs/upgrade.md", "docs/pt-BR/upgrade.md"):
            self.assertIn(NEUTRA, le(rel), rel)
            self.assertIn("NÃO SE APLICA", le(rel), rel)
        self.assertIn("`NÃO SE APLICA`", le("docs/cli-conventions.md"))


if __name__ == "__main__":
    unittest.main()
