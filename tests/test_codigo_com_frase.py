"""Conserto CODIGO_COM_FRASE: código de frente, fatia, tarefa ou decisão sempre com uma frase do que é.

Confere o texto que o agente lê: a regra no bloco "Como falar com o aluno" de toda skill que já tem a regra
do termo técnico, logo depois dela, e a seção dona no PERGUNTA_DECISAO.md. Não confere a obediência do agente.
"""
from __future__ import annotations

import unittest

from apoio import RAIZ

SKILLS = RAIZ / ".agents/skills"
FRAGMENTO = RAIZ / "sdd/templates/fragments/PERGUNTA_DECISAO.md"
TERMO = "- Termo técnico só com a explicação junto, na primeira vez"
REGRA = "- Código de frente, fatia, tarefa ou decisão (F62, s2, AT-005, D-4) sempre com uma frase curta do que é, "


def com_termo():
    return sorted(p for p in SKILLS.glob("*/SKILL.md") if TERMO in p.read_text(encoding="utf-8"))


class CodigoComFrase(unittest.TestCase):
    def test_sao_26_skills_com_a_regra_do_termo(self):
        self.assertEqual(len(com_termo()), 29)  # F103 s2: sdd-irpf-review · F80: sdd-compartilhar · F87: sdd-rtc-review · F79: sdd-nbc-review

    def test_regra_logo_depois_do_termo_em_cada_skill(self):
        for p in com_termo():
            with self.subTest(skill=p.parent.name):
                linhas = p.read_text(encoding="utf-8").split("\n")
                i = next(k for k, l in enumerate(linhas) if l.startswith(TERMO))
                self.assertTrue(linhas[i + 1].startswith(REGRA))
                self.assertIn("toda vez que aparece, não só na primeira", linhas[i + 1])
                # Revisão rodada 3, R1: a exceção das opções de pergunta (item 5) junto da regra curta.
                self.assertIn("Nas opções de uma pergunta, o código vai no fim, entre parênteses (item 5", linhas[i + 1])

    def test_regra_uma_vez_so_por_skill(self):
        for p in com_termo():
            with self.subTest(skill=p.parent.name):
                self.assertEqual(p.read_text(encoding="utf-8").count(REGRA), 1)

    def test_variantes_com_bloco_de_fala_proprio_tambem_tem_a_regra(self):
        # Revisão rodada 2, R1: o MODO_WEB de build, define e design e o MODO_INICIANTE da release têm bloco
        # de fala próprio e anunciam a mesma versão do SKILL.md.
        for rel in ("sdd-build/web/MODO_WEB.md", "sdd-define/web/MODO_WEB.md", "sdd-design/web/MODO_WEB.md",
                    "sdd-release/references/MODO_INICIANTE.md"):
            with self.subTest(arquivo=rel):
                self.assertEqual((SKILLS / rel).read_text(encoding="utf-8").count(REGRA), 1)

    def test_fragmento_dono_tem_a_secao(self):
        texto = FRAGMENTO.read_text(encoding="utf-8")
        secao = texto.split("\n## Códigos com frase\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("**toda vez que aparece**", secao)
        self.assertIn("vale o item 5", secao)
        self.assertLess(texto.index("## Códigos com frase"), texto.index("## Parada"))


if __name__ == "__main__":
    unittest.main()
