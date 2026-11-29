"""F33, fatia S2: a fila de frentes ligada ao fluxo.

sdd/bin/roadmap-gravar.sh (o gravador), K5 e K6 no sdd/bin/roadmap.sh, a skill sdd-roadmap e as ligações nas 4 skills.
Cada teste de CLI monta um bare local (o "origin", sem rede) e clones dele, com datas fixas. AT-001 a AT-009 do
DEFINE_F33S2_ROADMAP_LIGACAO; o AT-010 é o Verify Gate.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox
import test_checar
import test_gerar_starter

GRAVAR = str(RAIZ / "sdd" / "bin" / "roadmap-gravar.sh")
LER = str(RAIZ / "sdd" / "bin" / "roadmap.sh")
SKILLS = RAIZ / ".agents" / "skills"

FILA = """# Roadmap

> Posição = ordem.

formato: 1

## F1 Um
- features: F1_UM
- por que: primeiro

## F2 Dois
- depois de: F1
- features: F2_DOIS
"""


def ler(p: Path) -> str:
    return p.read_text(encoding="utf-8")


class Base(Sandbox):
    """Bare `origem.git` com a main e a fila; clone `a` com a origin apontada para ele."""

    def setUp(self):
        super().setUp()
        self.quando("2026-11-01T09:00:00")
        semente = self.repo("semente")
        self.git(semente, "checkout", "-q", "-b", "main")
        self.escreve(semente, "README.md", "projeto\n")
        self.commit(semente, "inicio")
        self.semente = semente
        self.bare = self.tmp / "origem.git"
        self.git(self.tmp, "init", "-q", "--bare", str(self.bare))
        self.git(semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.bare, "symbolic-ref", "HEAD", "refs/heads/main")
        self.a = self.clone("a")

    def quando(self, iso: str) -> None:
        self.env["GIT_AUTHOR_DATE"] = self.env["GIT_COMMITTER_DATE"] = iso + " -0300"

    def clone(self, nome: str) -> Path:
        self.git(self.tmp, "clone", "-q", str(self.bare), str(self.tmp / nome))
        return self.tmp / nome

    def com_fila(self, texto: str = FILA) -> None:
        self.escreve(self.semente, "sdd/ROADMAP.md", texto)
        self.commit(self.semente, "fila")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")

    def no_bare(self, rel: str = "sdd/ROADMAP.md") -> str | None:
        rc, out, _ = self.roda(["git", "show", "refs/heads/main:" + rel], self.bare)
        return out if rc == 0 else None

    def grava(self, *args: str, cwd: Path | None = None, env: dict | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, GRAVAR, *args], cwd or self.a, env)
        return rc, out + err

    def le(self, *args: str, cwd: Path | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, LER, *args], cwd or self.a)
        return rc, out + err

    def foto(self, pasta: Path) -> dict:
        arq = {}
        for raiz, dirs, nomes in os.walk(pasta):
            dirs[:] = [d for d in dirs if d != ".git"]
            for n in nomes:
                p = Path(raiz) / n
                arq[str(p.relative_to(pasta))] = p.read_bytes()
        return {
            "arquivos": arq,
            "status": self.git(pasta, "status", "--porcelain", "--untracked-files=all"),
            "head": self.git(pasta, "rev-parse", "HEAD"),
            "branches": self.git(pasta, "for-each-ref", "refs/heads"),
            "worktrees": self.git(pasta, "worktree", "list", "--porcelain"),
        }

    def outra_sessao(self, texto: str) -> str:
        """A outra sessão (clone b) grava `texto` entre a busca e o push deste gravador: o hook do remoto põe o commit
        dela na main e recusa o 1º push, como o git faria com um push que deixou de ser avanço."""
        b = self.clone("b")
        self.escreve(b, "sdd/ROADMAP.md", texto)
        self.commit(b, "roadmap: outra sessão")
        self.git(b, "push", "-q", "origin", "HEAD:refs/heads/outra")
        outra = self.git(b, "rev-parse", "HEAD").strip()
        cont = self.tmp / "recusas"
        cont.write_text("0", encoding="utf-8")
        h = self.bare / "hooks" / "pre-receive"
        h.write_text("#!/bin/sh\nif [ \"$(cat '%s')\" = 0 ]; then echo 1 > '%s'; "
                     "env -u GIT_QUARANTINE_PATH git update-ref refs/heads/main %s; exit 1; fi\nexit 0\n"
                     % (cont.as_posix(), cont.as_posix(), outra), encoding="utf-8")
        h.chmod(0o755)
        return outra

    def hook_recusa(self, vezes: int) -> None:
        """pre-receive que recusa as `vezes` primeiras tentativas de push (contador num arquivo)."""
        cont = self.tmp / "recusas"
        cont.write_text("0", encoding="utf-8")
        h = self.bare / "hooks" / "pre-receive"
        h.write_text("#!/bin/sh\nn=$(cat '%s')\nif [ \"$n\" -lt %d ]; then echo $((n+1)) > '%s'; "
                     "echo 'recusado pelo teste' >&2; exit 1; fi\nexit 0\n" % (cont.as_posix(), vezes, cont.as_posix()),
                     encoding="utf-8")
        h.chmod(0o755)


# ======================================================================================================================
class AT001_Recusa(Base):
    def setUp(self):
        super().setUp()
        self.com_fila()
        self.antes = self.no_bare()

    def _recusa(self, *args: str) -> str:
        rc, out = self.grava(*args, "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("RESULTADO: REPROVOU", out)
        self.assertEqual(self.no_bare(), self.antes, "a fila mudou no remoto")
        return out

    def test_mudancas_invalidas_saem_2_sem_push(self):
        casos = [
            ("incluir", "F3", "--nome", "Tres", "--features", "F3_TRES", "--depois-de", "F9"),   # depois de inexistente
            ("incluir", "F1", "--nome", "De novo", "--features", "F1_B"),                        # id repetido
            ("feature", "F9", "F9_X"),                                                             # frente inexistente
            ("feature", "F2", "F1_UM"),                                                            # feature em 2 frentes
            ("editar", "F1", "--depois-de", "F2"),                                                 # ciclo
            ("editar", "F1", "--branch", "-ruim"),                                                 # branch fora do molde
        ]
        ok = 0   # um caso que falha dentro do subTest não para o teste: o print conta só os que passaram
        for c in casos:
            with self.subTest(caso=c):
                self._recusa(*c)
                ok += 1
        print("AT-001 mudanças inválidas (PASS %d · FAIL %d)" % (ok, len(casos) - ok))

    def test_decisao_dupla_sai_2(self):
        rc, out = self.grava("encerrar", "F1", "--motivo", "feita", "--push")
        self.assertEqual(rc, 0, out)
        self.antes = self.no_bare()
        out = self._recusa("descartar", "F1", "--motivo", "outra")
        self.assertIn("decisao", out)
        print("AT-001 decisão dupla (PASS 1 · FAIL 0)")


# ======================================================================================================================
class AT002_SoAFila(Base):
    def test_nenhuma_pasta_muda_e_sem_push_nada_e_enviado(self):
        self.com_fila()
        wt = self.tmp / "wt-main"
        self.git(self.a, "worktree", "add", "-q", "-b", "feat/x", str(wt), "origin/main")
        self.escreve(self.a, "sujo.txt", "não commitado\n")
        self.escreve(wt, "sdd/ROADMAP.md", "editado à mão\n")
        fotos = {p: self.foto(p) for p in (self.a, wt)}
        rc, out = self.grava("incluir", "F3", "--nome", "Tres", "--features", "F3_TRES")
        self.assertEqual(rc, 0, out)
        self.assertIn("não enviado", out)
        self.assertIn("+## F3 Tres", out)
        self.assertEqual(self.no_bare(), FILA, "sem --push o remoto mudou")
        for p, f in fotos.items():
            self.assertEqual(self.foto(p), f, "a pasta %s mudou" % p.name)
        print("AT-002 sem --push (PASS 3 · FAIL 0)")

    def test_com_push_o_commit_tem_a_padrao_por_pai_e_so_a_fila(self):
        self.com_fila()
        base = self.git(self.bare, "rev-parse", "refs/heads/main").strip()
        foto = self.foto(self.a)
        rc, out = self.grava("incluir", "F3", "--nome", "Tres", "--features", "F3_TRES", "--push")
        self.assertEqual(rc, 0, out)
        novo = self.git(self.bare, "rev-parse", "refs/heads/main").strip()
        self.assertEqual(self.git(self.bare, "rev-parse", novo + "^").strip(), base)
        self.assertEqual(self.git(self.bare, "diff", "--name-only", base, novo).split(), ["sdd/ROADMAP.md"])
        self.assertEqual(len(self.git(self.bare, "log", "-1", "--format=%B", novo).strip().splitlines()), 1)
        self.assertIn("## F3 Tres", self.no_bare())
        self.assertEqual(self.foto(self.a), foto)
        self.assertEqual(self.git(self.a, "rev-parse", "refs/remotes/origin/main").strip(), novo)
        print("AT-002 com --push (PASS 5 · FAIL 0)")


# ======================================================================================================================
class AT003_PushRecusado(Base):
    def test_uma_recusa_refaz_e_grava(self):
        self.com_fila()
        self.hook_recusa(1)
        env = dict(self.env, GIT_TRACE=str(self.tmp / "trace.log"))
        rc, out = self.grava("mover", "F2", "--topo", "--push", env=env)
        self.assertEqual(rc, 0, out)
        self.assertTrue(self.no_bare().index("## F2") < self.no_bare().index("## F1"))
        trace = (self.tmp / "trace.log").read_text(encoding="utf-8", errors="replace")
        pushes = [l for l in trace.splitlines() if re.search(r"trace: built-in: git push ", l)]
        self.assertEqual(len(pushes), 2, "\n".join(pushes))
        self.assertFalse([l for l in pushes if re.search(r"--force|\s-f\b|\s\+|:\+", l)], "push forçado")
        print("AT-003 uma recusa (PASS 3 · FAIL 0)")

    def test_duas_recusas_saem_20(self):
        self.com_fila()
        self.hook_recusa(5)
        rc, out = self.grava("mover", "F2", "--topo", "--push")
        self.assertEqual(rc, 20, out)
        self.assertIn("RESULTADO: BLOQUEADO", out)
        self.assertEqual(self.no_bare(), FILA)
        print("AT-003 duas recusas (PASS 3 · FAIL 0)")

    def test_duas_gravacoes_concorrentes_ficam_as_duas(self):
        self.com_fila()
        outra = self.outra_sessao(FILA + "\n## F3 Tres\n- features: F3_TRES\n")
        rc, out = self.grava("incluir", "F4", "--nome", "Quatro", "--features", "F4_QUATRO", "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("tentativa 1 de 2", out)
        self.assertIn("pre-receive hook declined", out)   # a linha que explica, não "To <url>"
        fila = self.no_bare()
        self.assertIn("## F3 Tres", fila)
        self.assertIn("## F4 Quatro", fila)
        self.assertEqual(self.git(self.bare, "rev-parse", "refs/heads/main^").strip(), outra)
        print("AT-003 concorrência (PASS 6 · FAIL 0)")

    def test_mover_concorrente_nao_apaga_a_ordem_da_outra_sessao(self):
        tres = FILA + "\n## F3 Tres\n- features: F3_TRES\n"
        self.com_fila(tres)
        outra = self.outra_sessao(tres.replace("## F3 Tres\n- features: F3_TRES\n", "").rstrip("\n").replace(
            "## F1 Um", "## F3 Tres\n- features: F3_TRES\n\n## F1 Um", 1) + "\n")
        rc, out = self.grava("mover", "F1", "--fim", "--push")
        self.assertEqual(rc, 20, out)
        self.assertEqual(self.git(self.bare, "rev-parse", "refs/heads/main").strip(), outra)
        print("AT-003 mover concorrente (PASS 2 · FAIL 0)")

    def test_editar_com_frente_incluida_por_outra_sessao_grava_as_duas(self):
        self.com_fila()
        self.outra_sessao("formato: 1\n\n## F0 Zero\n- features: F0_ZERO\n\n" + FILA.split("formato: 1\n\n", 1)[1])
        rc, out = self.grava("editar", "F1", "--proxima", "s2", "--push")
        self.assertEqual(rc, 0, out)
        fila = self.no_bare()
        self.assertIn("## F0 Zero", fila)
        self.assertIn("- proxima: s2", fila)
        print("AT-003 editar com outra frente nova (PASS 3 · FAIL 0)")

    def test_envio_que_ja_tinha_entrado_sai_0(self):
        self.com_fila()
        self.outra_sessao(FILA.replace("- por que: primeiro\n", "- por que: primeiro\n- proxima: s2\n"))
        rc, out = self.grava("editar", "F1", "--proxima", "s2", "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("já tem esta mudança", out)
        print("AT-003 já gravado (PASS 2 · FAIL 0)")

    def test_mesma_frente_mudada_por_outra_sessao_sai_20(self):
        self.com_fila()
        outra = self.outra_sessao(FILA.replace("- por que: primeiro\n", "- por que: primeiro\n- proxima: s9\n"))
        rc, out = self.grava("editar", "F1", "--proxima", "s2", "--push")
        self.assertEqual(rc, 20, out)
        self.assertEqual(self.git(self.bare, "rev-parse", "refs/heads/main").strip(), outra)
        print("AT-003 mesma frente (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT004_Verbos(Base):
    def setUp(self):
        super().setUp()
        self.com_fila()

    def _ok(self, *args: str) -> str:
        rc, out = self.grava(*args, "--push")
        self.assertEqual(rc, 0, out)
        return self.no_bare()

    def test_incluir_no_fim_e_antes_de(self):
        fila = self._ok("incluir", "F3", "--nome", "Tres", "--features", "F3_TRES,F3B_X", "--branch", "feat/f3",
                        "--por-que", "pedido")
        self.assertTrue(fila.endswith("\n## F3 Tres\n- features: F3_TRES, F3B_X\n- branch: feat/f3\n- por que: pedido\n"),
                        fila)
        fila = self._ok("incluir", "F0", "--nome", "Zero", "--features", "F0_Z", "--antes-de", "F1")
        self.assertTrue(fila.index("## F0 Zero") < fila.index("## F1 Um"))
        print("AT-004 incluir (PASS 2 · FAIL 0)")

    def test_feature_mover_editar(self):
        fila = self._ok("feature", "F1", "F1B_MAIS")
        self.assertIn("- features: F1_UM, F1B_MAIS\n", fila)
        fila = self._ok("mover", "F1", "--fim")
        self.assertTrue(fila.index("## F2 Dois") < fila.index("## F1 Um"))
        fila = self._ok("editar", "F1", "--branch", "feat/um", "--proxima", "s2", "--nome", "Um de novo")
        self.assertIn("## F1 Um de novo\n", fila)
        self.assertIn("- branch: feat/um\n", fila)
        self.assertIn("- proxima: s2\n", fila)
        fila = self._ok("editar", "F1", "--por-que", "")
        self.assertNotIn("- por que: primeiro", fila)
        self.assertIn("> Posição = ordem.", fila)   # a cabeça da pessoa fica
        print("AT-004 feature, mover, editar (PASS 6 · FAIL 0)")

    def test_encerrar_e_descartar(self):
        fila = self._ok("descartar", "F2", "--motivo", "não precisa", "--data", "2026-11-29")
        self.assertIn("- decisao: descartada 2026-11-29, não precisa\n", fila)
        fila = self._ok("encerrar", "F1", "--motivo", "feita")
        self.assertRegex(fila, r"- decisao: encerrada \d{4}-\d{2}-\d{2}, feita\n")
        print("AT-004 encerrar e descartar (PASS 2 · FAIL 0)")

    def test_nada_muda_sai_10(self):
        ok = 0
        for args in (("feature", "F1", "F1_UM"), ("mover", "F1", "--topo"), ("editar", "F1", "--por-que", "primeiro")):
            with self.subTest(args=args):
                rc, out = self.grava(*args, "--push")
                self.assertEqual(rc, 10, out)
                self.assertIn("RESULTADO: NADA A FAZER", out)
                ok += 1
        print("AT-004 nada muda (PASS %d · FAIL %d)" % (ok, 3 - ok))


class AT004_Bordas(Base):
    def test_fila_crlf_continua_crlf_e_so_a_linha_tocada_muda(self):
        crlf = FILA.replace("\n", "\r\n")
        self.escreve(self.semente, "sdd/ROADMAP.md", "")
        (self.semente / "sdd/ROADMAP.md").write_bytes(crlf.encode("utf-8"))
        self.git(self.semente, "-c", "core.autocrlf=false", "add", "-A")
        self.git(self.semente, "commit", "-q", "-m", "fila crlf")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        rc, out = self.grava("editar", "F1", "--por-que", "outro", "--push")
        self.assertEqual(rc, 0, out)
        rc, bruto, _ = self.roda(["git", "cat-file", "blob", "refs/heads/main:sdd/ROADMAP.md"], self.bare)
        esperado = crlf.replace("- por que: primeiro", "- por que: outro")
        r = subprocess.run(["git", "cat-file", "blob", "refs/heads/main:sdd/ROADMAP.md"], cwd=self.bare,
                           capture_output=True, env=self.env)
        self.assertEqual(r.stdout, esperado.encode("utf-8"))
        rc, out = self.grava("editar", "F1", "--por-que", "outro", "--push")
        self.assertEqual(rc, 10, out)
        print("AT-004 CRLF (PASS 2 · FAIL 0)")

    def test_sem_identidade_sai_64_sem_inventar_autor(self):
        self.com_fila()
        env = {k: v for k, v in self.env.items() if not k.startswith(("GIT_AUTHOR_", "GIT_COMMITTER_"))}
        env["EMAIL"] = ""
        rc, out = self.grava("mover", "F2", "--topo", "--push", env=env)
        self.assertEqual(rc, 64, out)
        self.assertIn("user.email", out)
        self.assertEqual(self.no_bare(), FILA)
        print("AT-004 sem identidade (PASS 3 · FAIL 0)")


class AT004_Validacao(Base):
    def setUp(self):
        super().setUp()
        self.com_fila()

    def test_valores_invalidos(self):
        ok = 0
        casos = [(("incluir", "F3", "--nome", " ", "--features", "F3_X"), 2),
                 (("feature", "F1", "F1_A,Z"), 64),
                 (("editar", "F1", "--nome", "--push"), 64)]
        for args, esperado in casos:
            with self.subTest(args=args):
                rc, out = self.grava(*args, "--push")
                self.assertEqual(rc, esperado, out)
                self.assertEqual(self.no_bare(), FILA)
                ok += 1
        print("AT-004 valores inválidos (PASS %d · FAIL %d)" % (ok, len(casos) - ok))

    def test_fila_fora_de_utf8_sai_2_sem_estragar(self):
        bruto = FILA.replace("primeiro", "n\u00e3o sei").encode("latin-1")
        (self.semente / "sdd/ROADMAP.md").write_bytes(bruto)
        self.commit(self.semente, "fila latin-1")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        rc, out = self.grava("mover", "F2", "--topo", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("UTF-8", out)
        r = subprocess.run(["git", "cat-file", "blob", "refs/heads/main:sdd/ROADMAP.md"], cwd=self.bare,
                           capture_output=True, env=self.env)
        self.assertEqual(r.stdout, bruto)
        print("AT-004 fora de UTF-8 (PASS 3 · FAIL 0)")

    def test_feature_repetida_na_mesma_frente_o_leitor_reprova(self):
        rascunho = self.tmp / "dup.md"
        rascunho.write_text("formato: 1\n\n## F1 Um\n- features: F1_UM, F1_UM\n", encoding="utf-8")
        rc, out = self.le("lint", "--so-fila", "--fila", str(rascunho))
        self.assertEqual(rc, 2, out)
        self.assertIn("aparece duas vezes", out)
        print("AT-004 feature repetida (PASS 2 · FAIL 0)")


class AT004_SemFila(Base):
    def test_sem_fila_verbos_saem_11_e_criar_grava(self):
        rc, out = self.grava("mover", "F1", "--topo", "--push")
        self.assertEqual(rc, 11, out)
        self.assertIn("RESULTADO: PULADO", out)
        rascunho = self.tmp / "rascunho.md"
        rascunho.write_text(FILA, encoding="utf-8")
        rc, out = self.grava("criar", "--de", str(rascunho), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.no_bare(), FILA)
        rc, out = self.grava("criar", "--de", str(rascunho), "--push")
        self.assertEqual(rc, 64, out)
        print("AT-004 sem fila e criar (PASS 4 · FAIL 0)")

    def test_sem_origin_sai_64(self):
        self.git(self.a, "remote", "remove", "origin")
        rc, out = self.grava("mover", "F1", "--topo")
        self.assertEqual(rc, 64, out)
        self.assertIn("RESULTADO: ERRO DE USO", out)
        print("AT-004 sem origin (PASS 1 · FAIL 0)")


# ======================================================================================================================
class AT005_K5(Base):
    def test_dependente_de_descartada_nao_e_indicada(self):
        self.com_fila(FILA.replace("- por que: primeiro\n", "- por que: primeiro\n- decisao: descartada 2026-11-20, sem uso\n")
                      + "\n## F3 Tres\n- features: F3_TRES\n")
        rc, out = self.le("proximo")
        self.assertEqual(rc, 0, out)
        self.assertIn("PROXIMO: F3 Tres", out)
        rc, out = self.le("estado")
        self.assertIn("espera F1 (descartada)", out)
        self.assertRegex(out, r"▶ 3\. F3")
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        self.assertIn("F2 depende de F1, que foi descartada", out)
        print("AT-005 dependente pulada (PASS 4 · FAIL 0)")

    def test_descartada_com_worktree_aberta_continua_bloqueando(self):
        self.com_fila(FILA.replace("- por que: primeiro\n",
                                   "- por que: primeiro\n- branch: feat/um\n- decisao: descartada 2026-11-20, sem uso\n"))
        self.git(self.a, "worktree", "add", "-q", "-b", "feat/um", str(self.tmp / "wt-um"), "origin/main")
        self.escreve(self.tmp / "wt-um", "sdd/features/DEFINE_F1_UM.md", "x\n")
        self.commit(self.tmp / "wt-um", "define")
        rc, out = self.le("proximo")
        self.assertEqual(rc, 20, out)
        rc, out = self.le("estado")
        self.assertIn("espera F1 (descartada)", out)
        self.assertRegex(out, r"1\. F1 Um — aberta")   # a worktree aberta mantém a descartada aberta (Decision 4 da S1)
        rc, out = self.le("lint")
        self.assertIn("F2 depende de F1, que foi descartada", out)
        print("AT-005 descartada com worktree (PASS 4 · FAIL 0)")

    def test_so_a_dependente_sai_20(self):
        self.com_fila(FILA.replace("- por que: primeiro\n", "- por que: primeiro\n- decisao: descartada 2026-11-20, sem uso\n"))
        rc, out = self.le("proximo")
        self.assertEqual(rc, 20, out)
        self.assertIn("RESULTADO: BLOQUEADO", out)
        self.assertIn("linha 13", out)   # a linha do "depois de: F1"
        print("AT-005 só a dependente (PASS 3 · FAIL 0)")

    def test_encerrada_continua_liberando(self):
        self.com_fila(FILA.replace("- por que: primeiro\n", "- por que: primeiro\n- decisao: encerrada 2026-11-20, feita\n"))
        rc, out = self.le("proximo")
        self.assertEqual(rc, 0, out)
        self.assertIn("PROXIMO: F2 Dois", out)
        print("AT-005 encerrada libera (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT006_K6(Base):
    def _fila_com_aberta_abaixo(self) -> None:
        self.com_fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n\n## F2 Dois\n- features: F2_DOIS\n")
        self.escreve(self.semente, "sdd/features/DEFINE_F2_DOIS.md", "x\n")
        self.commit(self.semente, "define f2")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")

    def test_prefere_a_aberta_e_estado_marca_a_mesma(self):
        self._fila_com_aberta_abaixo()
        rc, out = self.le("proximo")
        self.assertEqual(rc, 0, out)
        self.assertIn("PROXIMO: F2 Dois", out)
        self.assertIn("há frente aberta abaixo de F1: retome-a, ou desça F1 na fila.", out)
        rc, out = self.le("estado")
        self.assertRegex(out, r"▶ 2\. F2 Dois")
        self.assertNotRegex(out, r"▶ 1\.")
        print("AT-006 prefere a aberta (PASS 4 · FAIL 0)")

    def test_descartada_com_worktree_aberta_nao_e_a_proxima(self):
        self.com_fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n\n"
                      "## F2 Dois\n- features: F2_DOIS\n- branch: feat/dois\n- decisao: descartada 2026-11-20, sem uso\n")
        self.git(self.a, "worktree", "add", "-q", "-b", "feat/dois", str(self.tmp / "wt-dois"), "origin/main")
        self.escreve(self.tmp / "wt-dois", "sdd/features/DEFINE_F2_DOIS.md", "x\n")
        self.commit(self.tmp / "wt-dois", "define")
        rc, out = self.le("proximo")
        self.assertEqual(rc, 0, out)
        self.assertIn("PROXIMO: F1 Um", out)
        self.assertNotIn("há frente aberta abaixo", out)
        print("AT-006 descartada com worktree (PASS 3 · FAIL 0)")

    def test_primeira_aberta_sem_nota(self):
        self.com_fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n\n## F2 Dois\n- features: F2_DOIS\n")
        self.escreve(self.semente, "sdd/features/DEFINE_F1_UM.md", "x\n")
        self.commit(self.semente, "define f1")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")
        rc, out = self.le("proximo")
        self.assertIn("PROXIMO: F1 Um", out)
        self.assertNotIn("há frente aberta abaixo", out)
        print("AT-006 primeira aberta (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT007_Checar(test_checar.Base):
    def _instala(self, fila: str | None) -> None:
        for rel in ("sdd/bin/roadmap.sh", "sdd/bin/trilha.sh", "sdd/bin/lib"):
            o, d = RAIZ / rel, self.raiz / rel
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(str(o), str(d)) if o.is_dir() else shutil.copy2(str(o), str(d))
        nomes = ["sdd/bin"]
        if fila is not None:
            self.escreve("sdd/ROADMAP.md", fila)
            nomes.append("sdd/ROADMAP.md")
        self.commit(*nomes)
        self.git("push", "-q", "origin", "main")
        self.git("fetch", "-q", "origin")

    def _worktree(self, branch: str) -> Path:
        p = self.tmp / ("wt-" + branch.replace("/", "-"))
        self.git("worktree", "add", "-q", "-b", branch, str(p), "main")
        (p / "sdd/features").mkdir(parents=True, exist_ok=True)
        (p / "sdd/features/BRAINSTORM_X.md").write_text("x\n", encoding="utf-8")
        subprocess.run(["git", "add", "-A"], cwd=p, check=True, capture_output=True)
        subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-q", "--no-verify",
                        "-m", "x"], cwd=p, check=True, capture_output=True)
        return p

    def test_worktree_sem_linha_ganha_item_e_fila_malformada_tambem(self):
        self._instala("formato: 1\n\n## F1 Um\n- features: F1_UM\n- branch: feat/um\n")
        self._worktree("feat/um")
        self._worktree("feat/solta")
        out = self.roda()[1]
        self.assertIn("feat/solta", out)
        self.assertIn("sem linha no roadmap", out)
        self.assertNotRegex(out, r"feat/um\b.*sem linha")
        print("AT-007 worktree sem linha (PASS 3 · FAIL 0)")

    def test_fila_malformada_vira_item(self):
        self._instala("formato: 2\n")
        out = self.roda()[1]
        self.assertIn("sdd/ROADMAP.md", out)
        self.assertIn("roadmap.sh lint", out)
        print("AT-007 fila malformada (PASS 2 · FAIL 0)")

    def test_sem_fila_saida_igual_a_sem_script(self):
        self._worktree("feat/solta")
        sem_script = self.roda()[1]
        self._instala(None)
        com_script = self.roda()[1]
        self.assertNotIn("roadmap", com_script)
        self.assertEqual(re.sub(r"\d+", "N", com_script), re.sub(r"\d+", "N", sem_script))
        print("AT-007 sem fila (PASS 2 · FAIL 0)")


# ======================================================================================================================
LIGADAS = ("sdd-new-session", "sdd-release", "sdd-handoff", "sdd-checar-ambiente")
NO_STARTER = ("sdd-new-session", "sdd-handoff", "sdd-checar-ambiente")


ITEM = re.compile(r"^\s*(\d+\.|-)\s|^\*\*")


def trecho(linhas: list, i: int) -> list:
    """O item ou parágrafo do markdown que contém a linha i (0-based): até a linha vazia ou o começo de outro item."""
    ini = i
    while ini > 0 and not ITEM.match(linhas[ini]) and linhas[ini - 1].strip():
        ini -= 1
    fim = i
    while fim + 1 < len(linhas) and linhas[fim + 1].strip() and not ITEM.match(linhas[fim + 1]):
        fim += 1
    return linhas[ini:fim + 1]


class AT008_SemFilaNadaMuda(unittest.TestCase):
    def test_toda_frase_nova_e_condicional_ao_script_e_ao_11(self):
        n = ok = 0
        for s in LIGADAS:
            for p in sorted((SKILLS / s).rglob("*")):
                if not p.is_file() or p.suffix not in (".md", ".sh"):
                    continue
                linhas = ler(p).splitlines()
                guarda = None   # no .sh: as linhas novas moram dentro do if que testa o script
                for i, linha in enumerate(linhas, 1):
                    if p.suffix == ".sh" and linha.startswith('if [ -f "${RAIZ}/sdd/bin/roadmap.sh" ]; then'):
                        guarda = i
                    if p.suffix == ".sh" and guarda and linha == "fi":
                        guarda = -i
                    if "roadmap" not in linha.lower() or linha.lstrip().startswith("#"):
                        continue
                    n += 1
                    with self.subTest(arquivo=str(p.relative_to(RAIZ)), linha=i):
                        if p.suffix == ".sh":
                            self.assertTrue(guarda and guarda > 0, "fora do if do roadmap.sh")
                        else:
                            item = " ".join(trecho(linhas, i - 1))
                            self.assertRegex(item, r"sdd/bin/roadmap\.sh")
                            self.assertRegex(item, r"\b11\b.{0,40}nada|nada.{0,60}\b11\b|sem o script")
                        ok += 1
        self.assertGreaterEqual(n, 4)
        print("AT-008 frases condicionais (PASS %d · FAIL %d)" % (ok, n - ok))


class AT008_Starter(test_gerar_starter.Base):
    def test_starter_gerado_nao_cita_o_roadmap(self):
        rc, out, err = self.gerar()
        self.assertEqual(rc, 0, out + err)
        achados = []
        for s in NO_STARTER:
            for p in (self.starter / "skills" / s).rglob("*"):
                if p.is_file() and "roadmap" in p.read_text(encoding="utf-8", errors="replace").lower():
                    achados.append(str(p.relative_to(self.starter)))
        self.assertEqual(achados, [])
        self.assertFalse((self.starter / "skills" / "sdd-roadmap").exists())
        self.assertNotIn("FRENTES_LISTA", (self.starter / "skills/sdd-checar-ambiente/scripts/checar.sh").read_text(
            encoding="utf-8"))
        print("AT-008 starter sem roadmap (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT009_SkillELigacoes(unittest.TestCase):
    def test_sdd_roadmap_tem_os_modos_e_grava_so_pelo_gravador(self):
        texto = ler(SKILLS / "sdd-roadmap" / "SKILL.md")
        modos = ("Onde estou", "Abrir frente", "Incluir", "Reordenar", "Encerrar", "Descartar", "Adoção",
                 "Revisão semanal", "Ideia nova")
        ok = 0
        for m in modos:
            with self.subTest(modo=m):
                self.assertRegex(texto, r"(?m)^### .*%s" % re.escape(m))
                ok += 1
        self.assertIn("bash sdd/bin/roadmap-gravar.sh", texto)
        self.assertIn("--push", texto)
        self.assertNotRegex(texto, r"git push|git commit")
        self.assertEqual(len(re.findall(r"\[D\d · [^\]]+\] \*\*", texto)), 1, "uma pergunta de OK só")
        print("AT-009 sdd-roadmap (PASS %d · FAIL %d)" % (ok + 3, len(modos) - ok))

    def test_ligacoes_nas_skills(self):
        ns = ler(SKILLS / "sdd-new-session" / "SKILL.md")
        self.assertRegex(ns, r"(?s)Abrir frente.{0,80}sdd-roadmap|sdd-roadmap.{0,80}Abrir frente")
        rel = ler(SKILLS / "sdd-release" / "SKILL.md")
        pre = rel.split("**0. Pré-voo.**", 1)[1].split("**0a.", 1)[0]
        self.assertIn("roadmap.sh lint", pre)
        final = rel.split("**Relatório final.**", 1)[1].split("\n## ", 1)[0]
        self.assertIn("roadmap.sh proximo", final)
        ho = ler(SKILLS / "sdd-handoff" / "SKILL.md")
        self.assertIn("roadmap.sh proximo", ho)
        print("AT-009 ligações (PASS 4 · FAIL 0)")

    def test_docs_como_usar_a_fila(self):
        self.assertRegex(ler(RAIZ / "docs/pt-BR/fronts-queue.md"), r"(?m)^## Como usar a fila")
        self.assertRegex(ler(RAIZ / "docs/fronts-queue.md"), r"(?m)^## Using the queue")
        for p in (RAIZ / "docs/pt-BR/fronts-queue.md", RAIZ / "docs/fronts-queue.md"):
            self.assertIn("roadmap-gravar.sh", ler(p))
        print("AT-009 docs (PASS 4 · FAIL 0)")


if __name__ == "__main__":
    unittest.main()
