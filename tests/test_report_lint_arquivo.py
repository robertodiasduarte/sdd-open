"""report-lint.py depois do arquivamento (item 15 da sdd-release): a família inteira vai para sdd/archive/{F}/ e o
relatório arquivado continua provado pelas avaliações, pelo DEFINE e pelo DESIGN que foram junto. Antes, o script só
procurava em sdd/reviews/ e sdd/features/, e uma release posterior da mesma feature parava no report-lint.

F82 (HOTFIX_REPORT_LINT_ARQUIVO). Os 5 primeiros casos são os da issue #50, de @pauloferreiracontabil; os demais
cobrem a fatia (`_S<n>`) arquivada na pasta do nome base, os ATs do DEFINE arquivado, as camadas do DESIGN arquivado,
o DEFINE de outra feature e os 3 BUILD_REPORTs arquivados do próprio repositório.
"""
from __future__ import annotations

import unittest

from apoio import PYTHON, RAIZ, Sandbox

SCRIPT = "sdd/bin/report-lint.py"
ARQ = "sdd/archive/EXEMPLO/"
TAB = "| ID | Critério | Resultado | Evidência |\n|---|---|---|---|\n"
TAB_ANTES = "| ID | Critério | Antes | Resultado | Evidência |\n|---|---|---|---|---|\n"
TS = "2026" + "1030" + "-1200"  # montado em execução: 11+ dígitos seguidos reprovam no G2 do publish-gate
DEFINE = "## Verify Gate\n\n```yaml\nverify_gate:\n  kind: test\n```\n"
DEFINE_ATS = ("# DEFINE\n\n| ID | Padrão | Critério (EARS) | Gate (`kind`) |\n|----|----|----|----|\n"
              "| AT-001 | Event-driven | **When** x, the system **shall** y | test |\n\n" + DEFINE)
AVAL = "<<<AVALIACAO\nVEREDITO: PASS\n>>>\n"
ARQUIVO = RAIZ / "sdd" / "archive"
REAIS = ("UPGRADE_PROJETO_ATRASADO", "AVISO_ASSINATURA_CODIGO_FONTE", "CHAVE_SEM_ECO_E_TESTES_DE_DATA")


class Arquivada(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.copia(SCRIPT, self.r)

    def lint(self, texto: str, nome: str = ARQ + "BUILD_REPORT_EXEMPLO.md") -> tuple[int, str]:
        self.escreve(self.r, nome, texto)
        rc, out, err = self.roda([PYTHON, "-B", SCRIPT, nome], self.r)
        return rc, out + err

    def relatorio(self, extra: str = "") -> str:
        return "# BUILD REPORT\n\n" + TAB + "| AT-001 | x | false | — |\n\n" + extra

    def design(self, pasta: str, *caminhos: str) -> None:
        linhas = "".join("| %d | `%s` | Create | x | (general) | None |\n" % (i + 1, c) for i, c in enumerate(caminhos))
        self.escreve(self.r, pasta + "DESIGN_EXEMPLO.md",
                     "# DESIGN\n\n## File Manifest\n\n| # | File | Action | Purpose | Agent | Dependencies |\n"
                     "|---|---|---|---|---|---|\n" + linhas + "\n**Total Files:** %d\n\n## Code Patterns\n" % len(caminhos))

    # ── AT-001: a avaliação arquivada prova e é citada ────────────────────────────────────────────────
    def test_avaliacao_arquivada_prova_a_existencia(self):
        """AT-001"""
        self.escreve(self.r, ARQ + "DEFINE_EXEMPLO.md", DEFINE)
        self.escreve(self.r, ARQ + "AVALIACAO_EXEMPLO_" + TS + ".md", AVAL)
        rc, out = self.lint(self.relatorio())
        self.assertEqual(rc, 0, out)

    def test_avaliacao_arquivada_citada_como_evidencia_e_no_veredito(self):
        """AT-001"""
        nome = "AVALIACAO_EXEMPLO_" + TS + ".md"
        self.escreve(self.r, ARQ + "DEFINE_EXEMPLO.md", DEFINE)
        self.escreve(self.r, ARQ + nome, AVAL)
        texto = ("# BUILD REPORT\n\n" + TAB + "| AT-001 | x | true | `sdd/reviews/" + nome + "` |\n\n"
                 "**Veredito do avaliador:** PASS `sdd/reviews/" + nome + "`\n")
        rc, out = self.lint(texto)
        self.assertEqual(rc, 0, out)

    def test_fatia_arquivada_na_pasta_do_nome_base(self):
        """AT-001: F = EXEMPLO_S2, com a família em sdd/archive/EXEMPLO/ (o nome sem o sufixo da fatia)."""
        nome = "AVALIACAO_EXEMPLO_S2_" + TS + ".md"
        self.escreve(self.r, ARQ + "DEFINE_EXEMPLO.md", DEFINE)
        self.escreve(self.r, ARQ + nome, AVAL)
        texto = ("# BUILD REPORT\n\n" + TAB + "| AT-001 | x | true | `sdd/reviews/" + nome + "` |\n\n"
                 "**Veredito do avaliador:** PASS `sdd/reviews/" + nome + "`\n")
        rc, out = self.lint(texto, nome=ARQ + "BUILD_REPORT_EXEMPLO_S2.md")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("[avaliação ausente]", out)

    # ── AT-002: DEFINE e DESIGN arquivados ────────────────────────────────────────────────────────────
    def test_define_arquivado_da_o_kind_do_gate(self):
        """AT-002: recibo humano só vale em gate manual-ux; com o DEFINE arquivado, o kind ainda é lido de lá."""
        self.escreve(self.r, ARQ + "DEFINE_EXEMPLO.md", DEFINE.replace("kind: test", "kind: manual-ux"))
        self.escreve(self.r, ARQ + "AVALIACAO_EXEMPLO_" + TS + ".md", AVAL)
        texto = "# BUILD REPORT\n\n" + TAB + "| AT-001 | x | true | recibo: Ana 2026-10-30 |\n"
        rc, out = self.lint(texto)
        self.assertEqual(rc, 0, out)
        self.assertNotIn("localizável", out)

    def test_ats_do_define_arquivado_sao_conferidos(self):
        """AT-002: com o DEFINE arquivado, a coluna `Antes` do AT de gate test é conferida (antes: só um aviso)."""
        nome = "AVALIACAO_EXEMPLO_" + TS + ".md"
        self.escreve(self.r, ARQ + "DEFINE_EXEMPLO.md", DEFINE_ATS)
        self.escreve(self.r, "sdd/reviews/" + nome, AVAL)
        texto = "# BUILD REPORT\n\n" + TAB_ANTES + "| AT-001 | x | — | true | `sdd/reviews/" + nome + "` |\n"
        rc, out = self.lint(texto)
        self.assertEqual(rc, 1, out)
        self.assertIn("[vermelho antes] AT-001", out)
        self.assertIn("não cita `evidence/EXEMPLO/AT-001.antes.log`", out)

    def test_camadas_do_design_arquivado_sao_contadas(self):
        """AT-002: com o DESIGN arquivado tocando 2 camadas, `avaliador: N.A.` não vale (antes: aceito com aviso)."""
        self.escreve(self.r, "sdd/config.yaml", 'project:\n  name: x\nlayers:\n  api: "src/api/**"\n  ui: "src/ui/**"\n')
        self.escreve(self.r, ARQ + "DEFINE_EXEMPLO.md", DEFINE)
        self.design(ARQ, "src/api/conta.py", "src/ui/tela.js")
        rc, out = self.lint(self.relatorio("avaliador: N.A. (é pequeno)\n"))
        self.assertEqual(rc, 1, out)
        self.assertIn("`N.A.` não vale", out)
        self.assertIn("toca 2 camadas (api, ui)", out)

    def test_define_da_pasta_de_trabalho_vem_antes_do_arquivado(self):
        """AT-002 (revisão externa, R1): o DEFINE base vivo em sdd/features/ vale mais que um DEFINE de nome exato da
        fatia no arquivo; o kind é o do DEFINE de trabalho (test), e o recibo humano é recusado."""
        self.escreve(self.r, "sdd/features/DEFINE_EXEMPLO.md", DEFINE)
        self.escreve(self.r, "sdd/archive/EXEMPLO_S2/DEFINE_EXEMPLO_S2.md", DEFINE.replace("kind: test", "kind: manual-ux"))
        self.escreve(self.r, "sdd/reviews/AVALIACAO_EXEMPLO_S2_" + TS + ".md", AVAL)
        texto = "# BUILD REPORT\n\n" + TAB + "| AT-001 | x | true | recibo: Ana 2026-10-30 |\n"
        rc, out = self.lint(texto, nome="sdd/reports/BUILD_REPORT_EXEMPLO_S2.md")
        self.assertEqual(rc, 1, out)
        self.assertIn("recibo humano só vale em gate manual-ux (o DEFINE da feature tem kind=test)", out)

    def test_define_exato_arquivado_vem_antes_da_fatia_irma(self):
        """AT-002 (revisão externa, rodada 2, R1@claude): o glob aberto DEFINE_{base}*.md só entra sem nome exato nem
        base em pasta nenhuma; o DEFINE de outra fatia em sdd/features/ não passa na frente do exato arquivado."""
        self.escreve(self.r, "sdd/features/DEFINE_EXEMPLO_S3.md", DEFINE.replace("kind: test", "kind: manual-ux"))
        self.escreve(self.r, "sdd/archive/EXEMPLO_S2/DEFINE_EXEMPLO_S2.md", DEFINE)
        self.escreve(self.r, "sdd/reviews/AVALIACAO_EXEMPLO_S2_" + TS + ".md", AVAL)
        texto = "# BUILD REPORT\n\n" + TAB + "| AT-001 | x | true | recibo: Ana 2026-10-30 |\n"
        rc, out = self.lint(texto, nome="sdd/reports/BUILD_REPORT_EXEMPLO_S2.md")
        self.assertEqual(rc, 1, out)
        self.assertIn("recibo humano só vale em gate manual-ux (o DEFINE da feature tem kind=test)", out)

    def test_design_da_pasta_de_trabalho_vem_antes_do_arquivado(self):
        """AT-002 (revisão externa, R1): o DESIGN base vivo em sdd/features/ (1 camada) vale mais que um DESIGN de nome
        exato da fatia no arquivo (2 camadas); `avaliador: N.A.` é conferido contra o de trabalho."""
        self.escreve(self.r, "sdd/config.yaml", 'project:\n  name: x\nlayers:\n  api: "src/api/**"\n  ui: "src/ui/**"\n')
        self.escreve(self.r, "sdd/features/DEFINE_EXEMPLO.md", DEFINE)
        self.design("sdd/features/", "src/api/conta.py")
        self.design("sdd/archive/EXEMPLO_S2/", "src/api/conta.py", "src/ui/tela.js")
        (self.r / "sdd/archive/EXEMPLO_S2/DESIGN_EXEMPLO.md").rename(self.r / "sdd/archive/EXEMPLO_S2/DESIGN_EXEMPLO_S2.md")
        rc, out = self.lint(self.relatorio("avaliador: N.A. (é pequeno)\n"), nome="sdd/reports/BUILD_REPORT_EXEMPLO_S2.md")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("não vale", out)

    # ── AT-003: a pasta de outra feature não conta ────────────────────────────────────────────────────
    def test_avaliacao_arquivada_de_outra_feature_nao_prova(self):
        """AT-003: e a mensagem continua mandando gravar em sdd/reviews/."""
        self.escreve(self.r, "sdd/archive/OUTRA/AVALIACAO_EXEMPLO_" + TS + ".md", AVAL)
        rc, out = self.lint(self.relatorio())
        self.assertEqual(rc, 1, out)
        self.assertIn("[avaliação ausente]", out)
        self.assertIn("em sdd/reviews/", out)
        self.assertNotIn("sdd/archive", out)

    def test_define_arquivado_de_outra_feature_nao_conta(self):
        """AT-003: o DEFINE manual-ux em sdd/archive/OUTRA/ não é o desta feature (o kind fica desconhecido)."""
        self.escreve(self.r, "sdd/archive/OUTRA/DEFINE_EXEMPLO.md", DEFINE.replace("kind: test", "kind: manual-ux"))
        self.escreve(self.r, ARQ + "AVALIACAO_EXEMPLO_" + TS + ".md", AVAL)
        texto = "# BUILD REPORT\n\n" + TAB + "| AT-001 | x | true | recibo: Ana 2026-10-30 |\n"
        rc, out = self.lint(texto)
        self.assertIn("recibo aceito sem DEFINE_EXEMPLO.md localizável", out)

    # ── AT-005: sem avaliação em pasta nenhuma, continua reprovando ───────────────────────────────────
    def test_sem_arquivo_continua_reprovando(self):
        """AT-005"""
        rc, out = self.lint(self.relatorio(), nome="sdd/reports/BUILD_REPORT_EXEMPLO.md")
        self.assertEqual(rc, 1, out)
        self.assertIn("[avaliação ausente]", out)


@unittest.skipUnless(ARQUIVO.is_dir(), "sem sdd/archive/ (cópia do pacote): os casos reais só existem no checkout")
class Reais(Sandbox):
    """AT-004: os 3 BUILD_REPORTs arquivados que reprovavam no main v2.61.0, pelo report-lint na raiz do clone."""

    def test_tres_features_arquivadas_saem_verde(self):
        for f in REAIS:
            with self.subTest(feature=f):
                rel = "sdd/archive/%s/BUILD_REPORT_%s.md" % (f, f)
                self.assertTrue((RAIZ / rel).is_file(), "%s sumiu: o caso real de regressão precisa dele" % rel)
                rc, out, err = self.roda([PYTHON, "-B", SCRIPT, rel], RAIZ)
                self.assertEqual(rc, 0, out + err)


if __name__ == "__main__":
    unittest.main()
