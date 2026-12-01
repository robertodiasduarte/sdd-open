"""sdd/bin/roadmap.sh (F33, fatia S1): estado, proximo e lint sobre a fila sdd/ROADMAP.md lida da branch padrão.

Cada teste monta um repositório git temporário (datas fixas, sem rede) e roda o script de verdade, a partir da pasta
do pacote, com a pasta de trabalho na fixture. AT-001 a AT-009 do DEFINE_F33_ROADMAP; o AT-010 é o Verify Gate.
"""
from __future__ import annotations

import os
import re
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox

SCRIPT = str(RAIZ / "sdd" / "bin" / "roadmap.sh")

FILA_OPEN = """# Roadmap

> Posição = ordem. Edite só na branch padrão. Não escreva status: `bash sdd/bin/roadmap.sh estado` mostra.

formato: 1
corte: v2.30.0

## F33 Roadmap
- features: F33_ROADMAP
- branch: feat/f33-roadmap
- por que: sem a fila, eu me perco na ordem das outras frentes

## F34 Smoke com Playwright
- depois de: F33
- features: F34_SMOKE_PLAYWRIGHT
- por que: decisão R2 de 29/11, vem depois do roadmap

## F23 Economia mensurável
- features: F23_ECONOMIA_MENSURAVEL, F23B2_MODELO_POR_PAPEL, F23B3_CADEIA_REVISAO
- proxima: Grupo A (A1 a A4)
- por que: em espera desde 17/11; reavaliar antes de abrir
"""


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.git(self.r, "checkout", "-q", "-b", "main")
        self.quando("2026-11-01T09:00:00")
        self.escreve(self.r, "README.md", "projeto\n")
        self.commit(self.r, "inicio")

    # --- montagem ---------------------------------------------------------------------------------------------
    def quando(self, iso: str) -> None:
        self.env["GIT_AUTHOR_DATE"] = self.env["GIT_COMMITTER_DATE"] = iso + " -0300"

    def doc(self, rel: str, texto: str = "x\n", repo: Path | None = None, msg: str = "doc") -> None:
        self.escreve(repo or self.r, rel, texto)
        self.commit(repo or self.r, msg)

    def ledger(self, feature: str, fatia: str, versao: str, estado: str, repo: Path | None = None) -> None:
        self.doc("sdd/releases/%s/%s_%s.yaml" % (feature, fatia, versao),
                 "feature_id: %s\nslice_id: %s\nversao: %s\nestado: %s\n" % (feature, fatia, versao, estado), repo)

    def fila(self, texto: str) -> None:
        self.doc("sdd/ROADMAP.md", texto, msg="fila")

    def worktree(self, branch: str, nome: str, base: str = "main", nova: bool = True) -> Path:
        p = self.tmp / nome
        if nova:
            self.git(self.r, "worktree", "add", "-q", "-b", branch, str(p), base)
        else:
            self.git(self.r, "worktree", "add", "-q", str(p), branch)
        return p

    def branch(self, nome: str, arquivo: str, base: str = "main") -> None:
        self.git(self.r, "checkout", "-q", "-b", nome, base)
        self.doc(arquivo, "trabalho\n")
        self.git(self.r, "checkout", "-q", "main")

    def origem(self) -> None:
        self.git(self.r, "remote", "add", "origin", str(self.tmp / "nao-existe.git"))
        self.git(self.r, "update-ref", "refs/remotes/origin/main", "main")

    def rm(self, *args: str, cwd: Path | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, SCRIPT, *args], cwd or self.r)
        return rc, out + err

    def frentes(self, *blocos: str, corte: str = "") -> str:
        cab = "formato: 1\n" + ("corte: %s\n" % corte if corte else "") + "\n"
        return cab + "\n".join(blocos)


# ======================================================================================================================
class AT001_SemFila(Base):
    def test_sem_fila_os_tres_saem_11_sem_aviso(self):
        for cmd in ("estado", "proximo", "lint"):
            rc, out = self.rm(cmd)
            self.assertEqual(rc, 11, cmd + ": " + out)
            self.assertIn("RESULTADO: PULADO", out)
            self.assertNotIn("AVISO", out)
            self.assertNotIn("ERRO", out)
        print("AT-001 sem fila (PASS 3 · FAIL 0)")

    def test_fila_so_na_worktree_tambem_sai_11(self):
        wt = self.worktree("feat/x", "wt-x")
        self.doc("sdd/ROADMAP.md", self.frentes("## F1 Um\n- features: F1_UM\n"), repo=wt)
        for cmd in ("estado", "proximo", "lint"):
            rc, out = self.rm(cmd, cwd=wt)
            self.assertEqual(rc, 11, cmd + ": " + out)
        print("AT-001 fila só na worktree (PASS 3 · FAIL 0)")

    def test_com_fila_na_padrao_nao_sai_11(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("estado")
        self.assertEqual(rc, 0, out)


# ======================================================================================================================
class AT002_Estado(Base):
    def test_fase_pela_padrao_pelo_archive_e_pela_branch(self):
        self.doc("sdd/features/DEFINE_F1_UM.md")
        self.doc("sdd/archive/F2_DOIS/DESIGN_F2_DOIS.md")
        self.ledger("F2_DOIS", "s1", "v1.0.0", "parcial")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n",
                               "## F2 Dois\n- features: F2_DOIS\n",
                               "## F3 Tres\n- features: F3_TRES\n- branch: feat/f3\n"))
        wt = self.worktree("feat/f3", "wt-f3")
        self.doc("sdd/features/BRAINSTORM_F3_TRES.md", repo=wt)
        rc, out = self.rm("estado")
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"F1 Um — aberta · fase Define")
        self.assertRegex(out, r"F2 Dois — aberta · fase Release")
        self.assertIn("fatias: s1 v1.0.0 (parcial)", out)
        self.assertRegex(out, r"F3 Tres — aberta · fase Brainstorm · worktree feat/f3")
        print("AT-002 fase (PASS 3 · FAIL 0)")

    def test_ultimo_movimento_contagem_e_copia_lida(self):
        self.quando("2026-11-10T10:00:00")
        self.doc("sdd/features/DEFINE_F1_UM.md")
        self.quando("2026-11-12T10:00:00")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- proxima: s2\n", "## F2 Dois\n- features: F2_DOIS\n"))
        self.origem()
        rc, out = self.rm("estado")
        self.assertEqual(rc, 0, out)
        self.assertIn("último movimento 10/11", out)
        self.assertIn("próxima: s2", out)
        self.assertIn("1 frente aberta (F1) · 1 na fila sem começar (F2) · 0 encerradas", out)
        self.assertRegex(out, r"fila lida da origin/main \([0-9a-f]{7}, 12/11\)")
        print("AT-002 movimento e contagem (PASS 3 · FAIL 0)")

    def test_sem_origin_le_a_main_local(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("estado")
        self.assertIn("fila lida da main", out)
        self.assertNotIn("origin/main", out)


# ======================================================================================================================
class AT003_Proximo(Base):
    def test_primeira_nao_encerrada_com_dependencias_encerradas(self):
        self.ledger("F1_UM", "s1", "v1.0.0", "shipado")
        self.doc("sdd/features/BRAINSTORM_F3_TRES.md")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n",
                               "## F2 Dois\n- depois de: F3\n- features: F2_DOIS\n",
                               "## F3 Tres\n- features: F3_TRES\n"))
        rc, out = self.rm("proximo")
        self.assertEqual(rc, 0, out)
        self.assertIn("PROXIMO: F3 Tres · próxima ação: Define", out)
        self.assertIn("→ /sdd-define sdd/features/BRAINSTORM_F3_TRES.md", out)
        self.assertEqual(out.count("PROXIMO:"), 1)
        rc, est = self.rm("estado")
        marcada = [l for l in est.splitlines() if l.startswith("▶")]
        self.assertEqual(len(marcada), 1, est)
        self.assertIn("F3 Tres", marcada[0])
        print("AT-003 próxima e seta iguais (PASS 3 · FAIL 0)")

    def test_parcial_usa_a_proxima_da_fila(self):
        self.ledger("F1_UM", "s1", "v1.0.0", "parcial")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- proxima: s2 relatório\n"))
        rc, out = self.rm("proximo")
        self.assertIn("próxima ação: s2 relatório", out)
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("proximo")
        self.assertIn("próxima ação: decidir a próxima fatia", out)

    def test_sem_candidata_sai_10(self):
        self.ledger("F1_UM", "s1", "v1.0.0", "shipado")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n",
                               "## F2 Dois\n- features: F2_DOIS\n- decisao: descartada 2026-11-20, não precisa\n"))
        rc, out = self.rm("proximo")
        self.assertEqual(rc, 10, out)
        self.assertIn("RESULTADO: NADA A FAZER", out)
        print("AT-003 nada a fazer (PASS 1 · FAIL 0)")


# ======================================================================================================================
class AT004_ValeOMaisBaixo(Base):
    def test_decisao_com_worktree_aberta_fica_aberta_e_avisa(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- branch: feat/f1\n"
                               "- decisao: encerrada 2026-11-20, acabou\n",
                               "## F2 Dois\n- features: F2_DOIS\n"))
        wt = self.worktree("feat/f1", "wt-f1")
        self.doc("codigo.txt", repo=wt)
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — aberta", out)
        rc, out = self.rm("proximo")
        self.assertIn("PROXIMO: F1 Um", out)
        rc, out = self.rm("lint")
        self.assertEqual(rc, 0, out)
        self.assertIn("encerrada com a worktree feat/f1 aberta", out)
        print("AT-004 decisão com worktree (PASS 3 · FAIL 0)")

    def test_todos_shipado_com_branch_aberta_fica_aberta(self):
        self.ledger("F1_UM", "s1", "v1.0.0", "shipado")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- branch: feat/f1\n"))
        self.branch("feat/f1", "codigo.txt")
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — aberta", out)
        self.git(self.r, "branch", "-q", "-D", "feat/f1")
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — encerrada", out)
        print("AT-004 shipado com branch (PASS 2 · FAIL 0)")

    def test_pausa_fica_aberta(self):
        self.ledger("F1_UM", "s1", "v1.0.0", "shipado")
        self.ledger("F1_UM", "s2", "v1.1.0", "pausa")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — aberta", out)
        self.assertIn("s2 v1.1.0 (pausa)", out)

    def test_decisao_com_ledger_em_pausa_fica_aberta_e_avisa(self):
        # revisão externa da v2.34.0, R3: vale o mais baixo (AT-004), mas o lint diz por que a frente não fecha
        self.ledger("F1_UM", "s1", "v1.0.0", "pausa")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- decisao: encerrada 2026-11-20, acabou\n"))
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — aberta", out)
        rc, out = self.rm("lint")
        self.assertEqual(rc, 0, out)
        self.assertIn("decisao encerrada com o ledger de F1_UM em pausa", out)

    def test_versao_comparada_como_numero(self):
        self.ledger("F1_UM", "s1", "v1.10.0", "shipado")
        self.ledger("F1_UM", "s1", "v1.9.0", "parcial")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — encerrada", out)


# ======================================================================================================================
class AT005_Bloqueio(Base):
    def test_depois_de_inexistente_bloqueia(self):
        self.fila(self.frentes("## F1 Um\n- depois de: F9\n- features: F1_UM\n"))
        rc, out = self.rm("proximo")
        self.assertEqual(rc, 20, out)
        self.assertIn("RESULTADO: BLOQUEADO", out)
        self.assertRegex(out, r"linha \d+")
        rc, out = self.rm("lint")
        self.assertEqual(rc, 2, out)
        self.assertIn("depois de: F9", out)
        print("AT-005 depois de inexistente (PASS 2 · FAIL 0)")

    def test_corte_que_nao_resolve_bloqueia(self):
        for corte in ("v9.9.9", "2020-01-01"):
            self.fila(self.frentes("## F1 Um\n- features: F1_UM\n", corte=corte))
            rc, out = self.rm("proximo")
            self.assertEqual(rc, 20, corte + ": " + out)
            rc, out = self.rm("lint")
            self.assertEqual(rc, 2, corte + ": " + out)
            self.assertIn("corte", out)
        print("AT-005 corte (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT006_LeitorEstrito(Base):
    CASOS = [
        ("formato: 2\n\n## F1 Um\n- features: F1_UM\n", "formato"),
        ("\n## F1 Um\n- features: F1_UM\n", "formato"),
        ("formato: 1\n\n## F1 Um\n- features: F1_UM\n- status: quase pronto\n", "status"),
        ("formato: 1\n\n## F1 Um\n- features: F1_UM\n- decisao: em espera\n", "decisao"),
        ("formato: 1\n\n## F1 Um\n- features: F1_UM\n\n## F2 Dois\n- features: F2_DOIS, F1_UM\n", "F1_UM"),
        ("formato: 1\n\n## F1 Um\n- proxima: s2\n", "features"),
        ("formato: 1\n\n## F1 Um\n- features: F1_UM; rm -rf\n", "F1_UM; rm -rf"),
        ("formato: 1\n\n## F1 Um\n- features: F1_UM\n- branch: -x\n", "-x"),
        ("formato: 1\n\nalgum texto solto\n## F1 Um\n- features: F1_UM\n", "linha 3"),
    ]

    def test_cada_erro_reprova_com_linha_e_conserto(self):
        n = 0
        for texto, trecho in self.CASOS:
            self.fila(texto)
            rc, out = self.rm("lint")
            self.assertEqual(rc, 2, texto + "\n" + out)
            self.assertIn("sdd/ROADMAP.md, linha", out)
            self.assertIn(trecho, out)
            self.assertIn("→", out)
            self.assertIn("RESULTADO: REPROVOU", out)
            rc2, _ = self.rm("estado")
            self.assertEqual(rc2, 2)
            n += 1
        print("AT-006 erros do leitor (PASS %d · FAIL 0)" % n)

    def test_fila_valida_passa(self):
        self.fila("# Roadmap\n\n> nota\n<!-- comentário -->\n" + self.frentes(
            "## F1 Um\n- features: F1_UM, F1B_DOIS\n- branch: feat/f1.a\n- por que: motivo\n- proxima: s2\n",
            "## F2 Dois\n- depois de: F1\n- features: F2_DOIS\n- decisao: descartada 2026-11-20, sem uso\n"))
        rc, out = self.rm("lint")
        self.assertEqual(rc, 0, out)
        self.assertIn("0 erros", out)

    def test_fila_alterada_fora_da_padrao_reprova(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- branch: feat/f1\n"))
        wt = self.worktree("feat/f1", "wt-f1")
        self.doc("sdd/ROADMAP.md", self.frentes("## F1 Um\n- features: F1_UM\n- branch: feat/f1\n- proxima: s2\n"),
                 repo=wt)
        rc, out = self.rm("lint")
        self.assertEqual(rc, 2, out)
        self.assertIn("alterada fora da branch padrão", out)
        self.assertIn("feat/f1", out)
        print("AT-006 fila fora da padrão (PASS 1 · FAIL 0)")

    def test_fila_mudada_sem_commit_na_worktree_reprova(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- branch: feat/f1\n"))
        wt = self.worktree("feat/f1", "wt-f1")
        self.escreve(wt, "sdd/ROADMAP.md", "mexido\n")
        rc, out = self.rm("lint", cwd=wt)
        self.assertEqual(rc, 2, out)
        self.assertIn("alterada fora da branch padrão", out)


# ======================================================================================================================
class AT007_WorktreeEBranch(Base):
    def test_worktree_sem_linha_avisa_e_com_linha_nao(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- branch: feat/f1\n"))
        for b, nome in (("feat/f1", "wt-f1"), ("feat/solta", "wt-solta")):
            wt = self.worktree(b, nome)
            self.doc("sdd/features/DEFINE_%s.md" % nome.upper().replace("-", "_"), repo=wt)
        rc, out = self.rm("lint")
        self.assertEqual(rc, 0, out)
        self.assertIn("worktree sem linha na fila: feat/solta", out)
        self.assertNotIn("feat/f1 (", out)
        print("AT-007 worktree sem linha (PASS 2 · FAIL 0)")

    def test_conserto_pequeno_nao_avisa_e_so_documentos_avisa(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        wt = self.worktree("fix/typo", "wt-typo")
        self.doc("README.md", "projeto corrigido\n", repo=wt)
        wt2 = self.worktree("feat/nova", "wt-nova")
        self.doc("sdd/features/BRAINSTORM_NOVA.md", repo=wt2)
        rc, out = self.rm("lint")
        self.assertNotIn("fix/typo", out.split("Ignorados")[0])
        self.assertIn("worktree sem linha na fila: feat/nova", out)
        self.assertIn("1 conserto pequeno", out)
        print("AT-007 conserto pequeno (PASS 2 · FAIL 0)")

    def test_git_diff_que_falha_nao_vira_conserto_pequeno(self):
        # revisão externa da v2.34.0, N2: sem a lista de mudados, a worktree não pode passar por conserto pequeno
        import shutil
        bin_falso = self.tmp / "bin-falso"
        bin_falso.mkdir()
        falso = bin_falso / "git"
        falso.write_text("#!/bin/sh\ndiff=0; nome=0\nfor a in \"$@\"; do\n  [ \"$a\" = diff ] && diff=1\n"
                         "  [ \"$a\" = --name-only ] && nome=1\n  [ \"$a\" = -- ] && nome=0\ndone\n"
                         "[ $diff = 1 ] && [ $nome = 1 ] && exit 128\n"   # só o diff sem "--" (o do conserto_pequeno)
                         "exec %s \"$@\"\n" % shutil.which("git"), encoding="utf-8")
        falso.chmod(0o755)
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        wt = self.worktree("feat/nova", "wt-nova")
        self.doc("sdd/features/BRAINSTORM_NOVA.md", repo=wt)
        path_antes = self.env.get("PATH", "")
        self.env["PATH"] = str(bin_falso) + os.pathsep + path_antes
        try:
            rc, out = self.rm("lint")
        finally:
            self.env["PATH"] = path_antes
        self.assertIn("worktree sem linha na fila: feat/nova", out)

    def test_corte_ignora_branch_antiga_mas_nao_worktree_antiga(self):
        self.quando("2026-11-05T10:00:00")
        self.branch("feat/velha", "sdd/features/DEFINE_VELHA.md")
        self.git(self.r, "branch", "-q", "feat/velha-wt", "feat/velha")
        self.quando("2026-11-06T10:00:00")
        self.doc("marco.txt")
        self.git(self.r, "tag", "v1.0.0")
        self.quando("2026-11-07T10:00:00")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n", corte="v1.0.0"))
        self.worktree("feat/velha-wt", "wt-velha", nova=False)
        rc, out = self.rm("lint")
        self.assertNotIn("branch sem linha na fila: feat/velha,", out)
        self.assertIn("worktree sem linha na fila: feat/velha-wt", out)
        self.assertIn("1 anterior ao corte", out)
        print("AT-007 corte e worktree (PASS 2 · FAIL 0)")

    def test_branch_ja_na_padrao_e_ignorada(self):
        self.git(self.r, "branch", "-q", "feat/fundida")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("lint")
        self.assertNotIn("feat/fundida", out.split("Ignorados")[0])
        self.assertIn("1 já na main", out)


# ======================================================================================================================
class AT008_FeatureECorte(Base):
    def montar(self, corte: str) -> None:
        self.quando("2026-11-05T10:00:00")
        self.doc("sdd/features/DEFINE_F0_ANTIGA.md")
        self.git(self.r, "tag", "v1.0.0")
        self.quando("2026-11-10T10:00:00")
        self.doc("sdd/features/DEFINE_F5_NOVA.md")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n", corte=corte))

    def test_feature_pos_corte_sem_frente_avisa_por_tag_e_por_data(self):
        for corte in ("v1.0.0", "2026-11-06"):
            self.montar(corte)
            rc, out = self.rm("lint")
            self.assertEqual(rc, 0, out)
            self.assertIn("feature sem frente na fila: F5_NOVA", out)
            self.assertNotIn("F0_ANTIGA", out.split("Ignorados")[0])
            self.assertIn("1 feature anterior ao corte", out)
            self.tearDown()
            self.setUp()
        print("AT-008 feature e corte (PASS 2 · FAIL 0)")

    def test_trabalho_antes_da_dependencia_avisa(self):
        self.doc("sdd/features/DEFINE_F2_DOIS.md")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- proxima: s1\n",
                               "## F2 Dois\n- depois de: F1\n- features: F2_DOIS\n"))
        self.doc("sdd/features/BRAINSTORM_F1_UM.md")
        rc, out = self.rm("lint")
        self.assertEqual(rc, 0, out)
        self.assertIn("F2 começou antes de F1 estar encerrada", out)


# ======================================================================================================================
class AT009_SoLeituraETelas(Base):
    def foto(self) -> dict:
        fotos = {}
        for base in (self.r,) + tuple(self.tmp.glob("wt-*")):
            for raiz, _, arqs in os.walk(base):
                for a in arqs:
                    p = Path(raiz) / a
                    rel = str(p.relative_to(self.tmp))
                    if rel.endswith(os.sep + "index") or rel.endswith("FETCH_HEAD"):
                        continue
                    fotos[rel] = p.read_bytes()
        return fotos

    def montar_open(self) -> None:
        self.quando("2026-11-05T10:00:00")
        self.branch("feat/f14-playbook", "f14.txt")
        self.quando("2026-11-10T10:00:00")
        self.branch("docs/f15-slots", "f15a.txt")
        self.branch("feat/f15-slots", "f15b.txt")
        self.quando("2026-11-15T10:00:00")
        for fase in ("ESCOPO", "BRAINSTORM", "DEFINE", "DESIGN"):
            self.doc("sdd/features/%s_F23_ECONOMIA_MENSURAVEL.md" % fase)
        self.doc("sdd/reports/BUILD_REPORT_F23_ECONOMIA_MENSURAVEL.md")
        self.quando("2026-11-16T10:00:00")
        self.ledger("F23_ECONOMIA_MENSURAVEL", "s1", "v2.18.0", "parcial")
        self.doc("sdd/features/DEFINE_F23B3_CADEIA_REVISAO.md")
        self.ledger("F23B3_CADEIA_REVISAO", "b3", "v2.19.0", "parcial")
        self.quando("2026-11-17T10:00:00")
        self.doc("sdd/features/DEFINE_F23B2_MODELO_POR_PAPEL.md")
        self.ledger("F23B2_MODELO_POR_PAPEL", "b2", "v2.21.0", "parcial")
        self.quando("2026-11-22T10:00:00")
        self.doc("sdd/features/DEFINE_F25_SKILLS_DUPLICADAS.md")
        self.ledger("F25_SKILLS_DUPLICADAS", "s1", "v2.22.0", "shipado")
        self.quando("2026-11-29T07:57:32")
        self.git(self.r, "checkout", "-q", "-b", "feat/f32-kb-wiki")
        self.doc("sdd/features/DEFINE_F32_KB_WIKI.md")
        self.doc("kb.py", "codigo\n")
        self.git(self.r, "checkout", "-q", "main")
        self.quando("2026-11-29T07:57:49")
        self.escreve(self.r, "sdd/features/DEFINE_F32_KB_WIKI.md", "x\n")
        self.escreve(self.r, "kb.py", "codigo\n")
        self.ledger("F32_KB_WIKI", "unica", "v2.30.0", "shipado")
        self.git(self.r, "tag", "v2.30.0")
        self.git(self.r, "branch", "-q", "f32-publicar")
        self.quando("2026-11-29T10:00:00")
        self.fila(FILA_OPEN)
        self.origem()
        self.worktree("feat/f32-kb-wiki", "wt-f32-kb-wiki", nova=False)
        self.worktree("f32-publicar", "wt-f32-publicar", nova=False)
        wt = self.worktree("feat/f33-roadmap", "wt-f33-roadmap")
        self.quando("2026-11-29T11:00:00")
        self.doc("sdd/features/ESCOPO_F33_ROADMAP.md", repo=wt)
        self.doc("sdd/features/BRAINSTORM_F33_ROADMAP.md", repo=wt)

    def test_nao_grava_nem_usa_rede(self):
        self.montar_open()
        self.git(self.r, "remote", "set-url", "origin", "https://example.invalid/sdd/x.git")
        wt = self.worktree("fix/typo", "wt-typo")          # conserto pequeno: o trilha.sh entra na prova
        self.escreve(wt, "README.md", "projeto corrigido\n")
        traco = self.tmp / "git-trace.log"
        antes = self.foto()
        for cmd in ("estado", "proximo", "lint"):
            self.env["GIT_TRACE"] = str(traco)
            rc, out = self.rm(cmd)
            del self.env["GIT_TRACE"]
            self.assertIn(rc, (0, 10), cmd + ": " + out)
            self.assertNotIn("fatal:", out)
        self.assertEqual(antes, self.foto())
        lido = traco.read_text(encoding="utf-8", errors="replace")
        self.assertIn("for-each-ref", lido)   # o traço pegou o script (não é um arquivo vazio)
        self.assertIn("merge-base", lido)     # e o trilha.sh, chamado na worktree de conserto
        for proibido in ("git fetch", "ls-remote", "remote-http", "git pull", "worktree prune", "git gc"):
            self.assertNotIn(proibido, lido, proibido)
        print("AT-009 só leitura e sem rede (PASS 2 · FAIL 0)")

    def sha(self, ref: str) -> str:
        return self.git(self.r, "rev-parse", "--short=7", ref).strip()

    def test_as_telas_do_open(self):
        self.montar_open()
        fila, corte = self.sha("origin/main"), self.sha("v2.30.0^{commit}")
        esperado_estado = (
            "Roadmap · fila lida da origin/main (%s, 29/11) · corte v2.30.0 (%s, 29/11)\n"
            "\n"
            "▶ 1. F33 Roadmap — aberta · fase Brainstorm · worktree feat/f33-roadmap · último movimento 29/11\n"
            "  2. F34 Smoke com Playwright — sem começar · espera F33\n"
            "  3. F23 Economia mensurável — aberta · fase Release · último movimento 17/11\n"
            "       fatias: s1 v2.18.0 (parcial) · b3 v2.19.0 (parcial) · b2 v2.21.0 (parcial)\n"
            "       próxima: Grupo A (A1 a A4)\n"
            "\n"
            "2 frentes abertas (F33, F23) · 1 na fila sem começar (F34) · 0 encerradas\n"
            "RESULTADO: OK\n" % (fila, corte))
        rc, out = self.rm("estado")
        self.assertEqual((rc, out), (0, esperado_estado))
        esperado_proximo = (
            "PROXIMO: F33 Roadmap · próxima ação: Define · na worktree feat/f33-roadmap\n"
            "→ /sdd-define sdd/features/BRAINSTORM_F33_ROADMAP.md\n"
            "RESULTADO: OK\n")
        rc, out = self.rm("proximo")
        self.assertEqual((rc, out), (0, esperado_proximo))
        esperado_lint = (
            "⚠️  AVISO · worktree sem linha na fila: feat/f32-kb-wiki (pasta wt-f32-kb-wiki), último movimento 29/11,"
            " com trabalho fora da main\n"
            "    → inclua na fila ou feche a worktree.\n"
            "\n"
            "Ignorados: 1 já na main · 3 anteriores ao corte · 0 consertos pequenos · 5 features anteriores ao corte\n"
            "1 aviso, 0 erros\n"
            "RESULTADO: OK\n")
        rc, out = self.rm("lint")
        self.assertEqual((rc, out), (0, esperado_lint))
        rc, out = self.rm("lint")
        self.fila(FILA_OPEN.replace("- depois de: F33", "- depois de: F35"))
        self.git(self.r, "update-ref", "refs/remotes/origin/main", "main")
        rc, out = self.rm("lint")
        self.assertEqual(rc, 2, out)
        self.assertRegex(out, r"🛑 ERRO · sdd/ROADMAP\.md, linha 14: \"depois de: F35\" aponta para uma frente que não "
                              r"está na fila\.\n    → corrija para uma frente existente ou apague a linha\.")
        self.assertTrue(out.endswith("1 erro\nRESULTADO: REPROVOU\n"), out)
        rc, out = self.rm("proximo")
        self.assertEqual(rc, 20, out)
        print("AT-009 as 4 telas (PASS 4 · FAIL 0)")


class R6_NomesDoDisco(Base):
    def test_intruso_nao_vira_feature_e_ledger_por_data_ordena(self):
        for rel in ("sdd/reports/CUSTO_F1_UM.md", "sdd/features/PLANO_GERAL.md", "sdd/features/PESQUISA_X.md",
                    "sdd/reports/briefs/BRIEF_avaliador_F1.md", "sdd/reports/RETROATIVO_REVISORES_2026-11-10.md"):
            self.doc(rel)
        self.doc("sdd/releases/F1_UM/s1_2026-09-23.yaml", "feature_id: F1_UM\nslice_id: s1\ndata: 2026-09-23\nestado: shipado\n")
        self.doc("sdd/releases/F1_UM/s2_2026-10-01.yaml", "feature_id: F1_UM\nslice_id: s2\ndata: 2026-10-01\nestado: parcial\n")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("lint")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("feature sem frente", out)
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — aberta · fase Release", out)
        self.assertIn("s1 2026-09-23 · s2 2026-10-01 (parcial)", out)


class RevisaoDoCodigo(Base):
    """Os defeitos C1 a C10 da revisão do código em contexto fresco, cada um com o caso que o provou."""

    def test_c1_raiz_inexistente_sai_64(self):
        rc, out = self.rm("estado", "--raiz", str(self.tmp / "nao-existe"))
        self.assertEqual(rc, 64, out)
        self.assertNotIn("Traceback", out)

    def test_c2_feature_pendente_nao_deixa_a_frente_sem_acao(self):
        self.ledger("F1_UM", "s1", "v1.0.0", "shipado")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM, F1B_DOIS\n"))
        rc, out = self.rm("proximo")
        self.assertIn("PROXIMO: F1 Um · próxima ação: Brainstorm", out)

    def test_c3_remota_aberta_com_local_ja_na_padrao(self):
        self.ledger("F1_UM", "s1", "v1.0.0", "shipado")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n- branch: feat/x\n"))
        self.git(self.r, "branch", "-q", "feat/x")
        self.branch("feat/x-remota", "x.txt")
        self.git(self.r, "update-ref", "refs/remotes/origin/feat/x", "feat/x-remota")
        self.git(self.r, "branch", "-q", "-D", "feat/x-remota")
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — aberta", out)
        self.assertIn("branch origin/feat/x", out)
        rc, out = self.rm("proximo")
        self.assertIn("git push origin --delete feat/x", out)

    def test_c4_corte_por_data_no_fuso_do_commit(self):
        self.quando("2026-11-06T23:30:00")
        self.doc("sdd/features/DEFINE_F0_ANTIGA.md")
        self.quando("2026-11-08T10:00:00")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n", corte="2026-11-06"))
        for tz in ("UTC", "America/Sao_Paulo", "Asia/Tokyo"):
            self.env["TZ"] = tz
            rc, out = self.rm("lint")
            self.assertEqual(rc, 0, tz + ": " + out)
            self.assertIn("1 feature anterior ao corte", out)

    def test_c5_dependencia_circular_bloqueia(self):
        for fila in ("## F1 Um\n- depois de: F2\n- features: F1_UM\n\n## F2 Dois\n- depois de: F1\n- features: F2_DOIS\n",
                     "## F3 Tres\n- depois de: F3\n- features: F3_TRES\n"):
            self.fila(self.frentes(fila))
            rc, out = self.rm("lint")
            self.assertEqual(rc, 2, out)
            self.assertIn("dependência circular", out)
            rc, out = self.rm("proximo")
            self.assertEqual(rc, 20, out)

    def test_c6_features_vazia_reprova(self):
        self.fila(self.frentes("## F1 Um\n- features: ,\n"))
        rc, out = self.rm("lint")
        self.assertEqual(rc, 2, out)
        self.assertIn('não tem "features:"', out)

    def test_c7_bom_aceito_e_chave_fora_do_formato_recusada(self):
        self.fila("\ufeff# Roadmap\n\n" + self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("lint")
        self.assertEqual(rc, 0, out)
        for ruim in ("- Features: F1_UM\n", "-\tfeatures: F1_UM\n", "- features : F1_UM\n", "- DECISAO: x\n"):
            self.fila(self.frentes("## F1 Um\n" + ruim))
            rc, out = self.rm("lint")
            self.assertEqual(rc, 2, repr(ruim) + out)

    def test_c8_corte_fora_da_padrao_ou_expressao_recusado(self):
        self.branch("lateral", "l.txt")
        self.git(self.r, "tag", "v-lateral", "lateral")
        for corte in ("v-lateral", "HEAD~1", "main"):
            self.fila(self.frentes("## F1 Um\n- features: F1_UM\n", corte=corte))
            rc, out = self.rm("proximo")
            self.assertEqual(rc, 20, corte + ": " + out)

    def test_r1_rodada2_ledger_sem_data_dentro_usa_a_data_do_nome(self):
        self.doc("sdd/releases/F1_UM/s1_2026-12-01.yaml", "feature_id: F1_UM\nslice_id: s1\nestado: shipado\n")
        self.doc("sdd/releases/F1_UM/s2_2026-11-01.yaml",
                 "feature_id: F1_UM\nslice_id: s2\ndata: 2026-11-01\nestado: parcial\n")
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("estado")
        self.assertIn("F1 Um — encerrada", out)
        self.assertIn("s2 2026-11-01 (parcial) · s1 2026-12-01", out)

    def test_c10_estado_sem_seta_quando_o_proximo_bloqueia(self):
        self.fila(self.frentes("## F1 Um\n- features: F1_UM\n", corte="v9"))
        rc, out = self.rm("estado")
        self.assertFalse([l for l in out.splitlines() if l.startswith("▶")], out)
        self.assertIn("nenhuma frente é a próxima", out)


class Ensaio(Base):
    def test_fila_de_ensaio_le_o_arquivo_e_nao_a_padrao(self):
        rascunho = self.escreve(self.tmp, "rascunho.md", self.frentes("## F1 Um\n- features: F1_UM\n"))
        rc, out = self.rm("estado", "--fila", str(rascunho))
        self.assertEqual(rc, 0, out)
        self.assertIn("ensaio: fila lida de", out)
        self.assertIn("F1 Um — sem começar", out)
        rc, out = self.rm("estado")
        self.assertEqual(rc, 11, out)


class Uso(Base):
    def test_comando_desconhecido_sai_64(self):
        rc, out = self.rm("qualquer")
        self.assertEqual(rc, 64, out)
        self.assertIn("RESULTADO: ERRO DE USO", out)

    def test_fora_de_git_sai_64(self):
        fora = self.tmp / "fora"
        fora.mkdir()
        rc, out = self.rm("estado", cwd=fora)
        self.assertEqual(rc, 64, out)

    def test_ajuda(self):
        rc, out = self.rm("-h")
        self.assertEqual(rc, 0)
        self.assertIn("roadmap.sh estado", out)


if __name__ == "__main__":
    unittest.main()
