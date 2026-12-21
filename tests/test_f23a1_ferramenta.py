"""Contrato de texto da F23A1: o Tipo `ferramenta` e as frases do contrato nas superfícies que o ensinam
(DEFINE F23A1 AT-007 e AT-009; frases do Pattern 4 do DESIGN).

O comportamento do lint tem teste próprio (test_design_lint, classe Ferramentas). Aqui se confere, por arquivo,
que cada frase canônica existe e que o teste enxerga a falta: para cada par (arquivo, frase), um mutante tira a
frase do texto em memória e a MESMA função de checagem tem de reprovar. Sem o mutante, um teste que sempre passa
não seria notado.
"""
from __future__ import annotations

import re
import unittest

from apoio import RAIZ

FRAGMENTO = "sdd/templates/fragments/LLM_PROMPTS_DESIGN.md"
REGRAS = ".agents/skills/sdd-prompt-builder/references/prompt-building-rules.md"
INTEGRACAO = ".agents/skills/sdd-prompt-builder/references/sdd-integration.md"
DESIGN = ".agents/skills/sdd-design/SKILL.md"
DESIGN_WEB = ".agents/skills/sdd-design/web/references/llm-prompts.md"
BUILD = ".agents/skills/sdd-build/SKILL.md"
BUILD_WEB = ".agents/skills/sdd-build/web/references/llm-prompt-gate.md"
CATALOGO = ".agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md"
LOOP_REGRAS = ".agents/skills/sdd-loop-builder/references/loop-spec-rules.md"
DOC_EN = "docs/llm-in-code.md"
DOC_PT = "docs/pt-BR/llm-in-code.md"
LINT = "sdd/bin/design-lint.py"

FRASE_CONFIRMACAO = "a chamada da IA sem a confirmação humana não executa"

# Pattern 4 do DESIGN: arquivo -> frases (substring exata, todas obrigatórias).
TABELA = (
    (FRAGMENTO, ("`ferramenta`", "#### Ferramenta", "o nome é o verbo do efeito", "**Confirmação humana**",
                 "**Alternativa só leitura**")),
    (REGRAS, ("o nome é o verbo do efeito", "a validação em código", "ferramenta só de leitura",
              "não substitui a validação")),
    (INTEGRACAO, ("Tipo=ferramenta", "#### Ferramenta", "a descrição da ferramenta")),
    (DESIGN, ("ferramenta", "#### Ferramenta", "Confirmação humana")),
    (DESIGN_WEB, ("ferramenta", "Alternativa só leitura", "Confirmação humana")),   # F88: os rótulos do fragmento
    (BUILD, ("Tipo=ferramenta", "argumento recusado", FRASE_CONFIRMACAO)),
    (BUILD_WEB, ("tool", "argumento recusado", FRASE_CONFIRMACAO)),
    (CATALOGO, ("Tipo=ferramenta",)),
    (LOOP_REGRAS, ("Tipo=ferramenta",)),
    (DOC_EN, ("Illustrative example", "close_month", "view_balance", "Human confirmation")),
    (DOC_PT, ("Exemplo ilustrativo", "fechar_mes", "ver_balancete", "Confirmação humana")),
)

# Os 6 campos do contrato por ferramenta, na ordem do molde.
CAMPOS = ("Efeito", "Reversível?", "Alternativa só leitura", "Confirmação humana",
          "Argumentos com efeito externo", "Usada por")

# Nome de provedor ou de modelo: o pacote é vendor-agnóstico (DEFINE, Restrições técnicas). A rota para
# claude.ai/ChatGPT do modo web (linha 19 de sdd-design e sdd-build) é anterior à frente e não é exemplo do contrato.
PROVEDOR = re.compile(r"\b(openai|anthropic|claude|chatgpt|gpt-?\d\S*|gemini|openrouter|llama|mistral|deepseek|"
                      r"haiku|sonnet|opus|codex|cohere|grok|qwen)\b", re.I)
ROTA_WEB_ANTERIOR = "(claude.ai, ChatGPT)"
ONZE_DIGITOS = re.compile(r"[0-9]{11,}")


def ler(rel: str) -> str:
    return (RAIZ / rel).read_text(encoding="utf-8")


def faltas_de_frases(texto: str, frases) -> list:
    """Frases (exatas) que o texto não traz. Vazio = o arquivo cumpre."""
    return [f for f in frases if f not in texto]


def tira_frase(texto: str, frase: str) -> str:
    """Mutante: o texto sem a frase (todas as ocorrências)."""
    assert frase in texto, "frase ausente no original: o mutante não provaria nada"
    return texto.replace(frase, "")


def campos_do_lint(codigo: str) -> tuple:
    """Os nomes de campo da ferramenta, lidos por regex das constantes CAMPOS_FERRAMENTA e CAMPOS_IRREVERSIVEL."""
    nomes = []
    for constante in ("CAMPOS_FERRAMENTA", "CAMPOS_IRREVERSIVEL"):
        m = re.search(r"^%s\s*=\s*\(([^)]*)\)" % constante, codigo, re.M)
        nomes += re.findall(r"\"([^\"]+)\"", m.group(1)) if m else []
    return tuple(nomes)


def campos_do_molde(fragmento: str) -> tuple:
    """Os nomes de campo do molde `#### Ferramenta {N}` (linhas `| **Campo** | ... |` dentro dele)."""
    i = fragmento.find("#### Ferramenta {N}")
    if i < 0:
        return ()
    fim = fragmento.find("```", i)
    return tuple(re.findall(r"^\| \*\*(.+?)\*\* \|", fragmento[i:fim], re.M))


def nomes_de_provedor(texto: str) -> list:
    return PROVEDOR.findall(texto.replace(ROTA_WEB_ANTERIOR, ""))


def dono_da_confirmacao(texto: str) -> bool:
    """O texto diz que a confirmação humana é feita pelo código (a recusa é do código, não do prompt)."""
    return bool(re.search(r"o código recusa|the code refuses|a confirmação é do código", texto))


def _nome(rel: str) -> str:
    return re.sub(r"\W+", "_", rel).strip("_")


class FrasesPorArquivo(unittest.TestCase):
    """AT-007: cada arquivo traz as frases do Pattern 4; o mutante prova que o teste enxerga a falta."""


def _faz_teste_real(rel, frases):
    def teste(self):
        texto = ler(rel)
        for frase in frases:
            with self.subTest(frase=frase):
                self.assertNotIn(frase, faltas_de_frases(texto, frases), "%s não traz %r" % (rel, frase))
    return teste


def _faz_mutante(rel, frases):
    def teste(self):
        texto = ler(rel)
        for frase in frases:
            with self.subTest(frase=frase):
                mutante = tira_frase(texto, frase)
                self.assertIn(frase, faltas_de_frases(mutante, frases),
                              "sem %r o teste de %s não reprovou" % (frase, rel))
    return teste


for _rel, _frases in TABELA:
    setattr(FrasesPorArquivo, "test_frases_" + _nome(_rel), _faz_teste_real(_rel, _frases))
    setattr(FrasesPorArquivo, "test_mutante_" + _nome(_rel), _faz_mutante(_rel, _frases))


class ConfirmacaoDoCodigo(unittest.TestCase):
    """AT-009: o Build exige o teste da chamada sem confirmação, e o contrato diz que a confirmação é do código."""

    def test_frase_unica_no_sdd_build(self):
        self.assertEqual(ler(BUILD).count(FRASE_CONFIRMACAO), 1)

    def test_frase_no_modo_web(self):
        self.assertGreaterEqual(ler(BUILD_WEB).count(FRASE_CONFIRMACAO), 1)

    def test_argumento_recusado_nos_dois_modos(self):
        for rel in (BUILD, BUILD_WEB):
            with self.subTest(arquivo=rel):
                self.assertIn("argumento recusado", ler(rel))

    def test_confirmacao_e_do_codigo(self):
        for rel in (FRAGMENTO, DOC_EN, DOC_PT, BUILD, BUILD_WEB):
            with self.subTest(arquivo=rel):
                self.assertTrue(dono_da_confirmacao(ler(rel)), "%s não diz que a confirmação é do código" % rel)

    def test_mutante_frase_unica(self):
        self.assertEqual(tira_frase(ler(BUILD), FRASE_CONFIRMACAO).count(FRASE_CONFIRMACAO), 0)

    def test_mutante_dono_da_confirmacao(self):
        # cada arquivo perde as formas que dizem "do código"; o teste tem de acusar
        formas = ("o código recusa", "the code refuses", "a confirmação é do código")
        for rel in (FRAGMENTO, DOC_EN, DOC_PT, BUILD):
            with self.subTest(arquivo=rel):
                texto = ler(rel)
                for f in formas:
                    texto = texto.replace(f, "")
                self.assertFalse(dono_da_confirmacao(texto))


class CamposDoContrato(unittest.TestCase):
    """O molde do inventário e o design-lint concordam nos 6 nomes de campo."""

    def test_molde_tem_os_seis_campos(self):
        self.assertEqual(campos_do_molde(ler(FRAGMENTO)), CAMPOS)

    def test_lint_tem_os_seis_campos(self):
        self.assertEqual(sorted(campos_do_lint(ler(LINT))), sorted(CAMPOS))

    def test_molde_e_lint_concordam(self):
        self.assertEqual(set(campos_do_molde(ler(FRAGMENTO))), set(campos_do_lint(ler(LINT))))

    def test_mutante_nome_trocado_no_lint(self):
        lint = ler(LINT).replace('"Usada por"', '"Usado por"')
        self.assertNotEqual(set(campos_do_molde(ler(FRAGMENTO))), set(campos_do_lint(lint)))

    def test_mutante_nome_trocado_no_molde(self):
        molde = ler(FRAGMENTO).replace("| **Efeito** |", "| **Efeitos** |")
        self.assertNotEqual(set(campos_do_molde(molde)), set(campos_do_lint(ler(LINT))))


class SemProvedorNemNumero(unittest.TestCase):
    """Nenhum arquivo da frente traz nome de provedor/modelo nem sequência de 11 dígitos."""

    def test_sem_nome_de_provedor_ou_modelo(self):
        for rel, _ in TABELA:
            with self.subTest(arquivo=rel):
                self.assertEqual(nomes_de_provedor(ler(rel)), [])

    def test_sem_sequencia_de_onze_digitos(self):
        for rel, _ in TABELA:
            with self.subTest(arquivo=rel):
                self.assertEqual(ONZE_DIGITOS.findall(ler(rel)), [])

    def test_mutantes(self):
        self.assertEqual(nomes_de_provedor("o modelo gpt-4o da OpenAI"), ["gpt-4o", "OpenAI"])
        self.assertEqual(ONZE_DIGITOS.findall("tel " + "1" * 11), ["1" * 11])
        self.assertEqual(nomes_de_provedor("sem acesso aos arquivos " + ROTA_WEB_ANTERIOR), [])


if __name__ == "__main__":
    unittest.main()
