"""F103 s1 — AT-010: a base só é publicada com o que ainda pode mudar conferido há poucos dias (scripts/kb-frescor.py).

As datas são fixas (HOJE), para o teste não envelhecer; quem compara com a data do dia é o Verify Gate. Só a biblioteca
padrão, sem rede.
"""
import datetime as dt
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = RAIZ / "scripts" / "kb-frescor.py"
BASE = RAIZ / "sdd" / "kb" / "irpf-legislacao"
HOJE = dt.date(2027, 3, 10)
ASSUNTOS = ("Liminar dos lucros de 2025", "Medida provisória das apostas", "Instrução da tributação mínima",
            "Instrução da declaração do exercício 2027")
CABECA = "| Assunto | Conferido em | Quem conferiu | Fonte consultada | Resultado |\n|---|---|---|---|---|\n"
FICHA = "---\nficha: STF-X\nsituacao: provisoria\nreconferir_em: {}\n---\n\n# Ato\n"

sys.dont_write_bytecode = True


def carregar():
    spec = importlib.util.spec_from_file_location("kb_frescor", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def linha(assunto="Liminar", quando="2027-03-05", quem="Fulana de Tal", fonte="https://exemplo.gov.br/ato",
          resultado="sem mudança: segue sem julgamento"):
    return f"| {assunto} | {quando} | {quem} | {fonte} | {resultado} |\n"


class Frescor(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.base = Path(self._tmp.name) / "base"
        (self.base / "fontes" / "fichas").mkdir(parents=True)
        self.mod = carregar()

    def gravar(self, linhas, log=None, reconferir="2027-06-01"):
        (self.base / "index.md").write_text(
            "# Base\n\n## O que ainda pode mudar\n\nTexto.\n\n" + CABECA + linhas + "\n## Outra seção\n\n| a | b |\n",
            encoding="utf-8")
        (self.base / "log.md").write_text(
            log if log is not None else "# Log\n\n## [2027-03-05] lint | Conferência\n\n- Liminar: sem mudança; conferido por Fulana de Tal\n",
            encoding="utf-8")
        (self.base / "fontes" / "fichas" / "STF-X.md").write_text(FICHA.format(reconferir), encoding="utf-8")

    def problemas(self, linhas=None, dias=7, **kw):
        self.gravar(linha() if linhas is None else linhas, **kw)
        return self.mod.conferir(self.base, dias, HOJE)

    def reprova(self, trecho, linhas=None, **kw):
        p = self.problemas(linhas, **kw)
        self.assertEqual(len(p), 1, p)
        self.assertIn(trecho, p[0])

    def test_registro_completo_passa(self):
        self.assertEqual(self.problemas(), [])

    def test_no_limite_dos_dias_passa(self):
        self.assertEqual(self.problemas(linha(quando="2027-03-03"), log="## [2027-03-03] lint | x\n\n- Liminar, por Fulana de Tal\n"), [])

    def test_um_dia_alem_do_limite_reprova(self):
        self.reprova("Liminar: conferido há 8 dias", linha(quando="2027-03-02"),
                     log="## [2027-03-02] lint | x\n\n- Liminar, por Fulana de Tal\n")

    def test_data_futura_reprova(self):
        self.reprova("Liminar: data futura", linha(quando="2027-03-11"), log="## [2027-03-11] lint | x\n\n- Liminar, por Fulana de Tal\n")

    def test_data_impossivel_ou_fora_da_forma_reprova(self):
        for quando in ("2027-02-30", "05/03/2027", "20270305", "—", ""):
            with self.subTest(quando=quando):
                self.reprova("Liminar: data", linha(quando=quando))

    def test_sem_pessoa_reprova(self):
        for quem in ("", "—", "PENDENTE", "PENDENTE DE REVISÃO", "a confirmar", "N/A", "null", "ninguém", "Claude", "agente de IA", "GPT-6",
                     "Codex", "Gemini"):
            with self.subTest(quem=quem):
                self.reprova("Liminar: falta a pessoa", linha(quem=quem))

    def test_aviso_ou_equipe_no_lugar_da_pessoa_reprova(self):
        for quem in ("A conferir", "Não conferido", "Sem conferência", "Equipe SDD", "Ninguém ainda"):
            with self.subTest(quem):
                self.assertFalse(self.mod.e_pessoa(quem))

    def test_nome_de_pessoa_parecido_com_marca_passa(self):
        for quem in ("Maria Pia", "Claudete Dias", "Cláudia Iara"):
            with self.subTest(quem=quem):
                self.assertEqual(self.problemas(linha(quem=quem), log=f"## [2027-03-05] lint | x\n\n- Liminar, por {quem}\n"), [])

    def test_fonte_sem_endereco_reprova(self):
        for fonte in ("", "site da Receita", "http://", "https://"):
            with self.subTest(fonte=fonte):
                self.reprova("Liminar: falta o endereço", linha(fonte=fonte))

    def test_resultado_fora_da_forma_reprova(self):
        for resultado in ("", "—", "ok", "mudou", "mudou:", "sem mudanças relevantes"):
            with self.subTest(resultado=resultado):
                self.reprova("Liminar: resultado", linha(resultado=resultado))

    def test_resultado_com_mudanca_passa(self):
        self.assertEqual(self.problemas(linha(resultado="mudou: o Plenário referendou a liminar")), [])

    def test_um_assunto_esquecido_reprova_so_ele(self):
        self.reprova("Bets: conferido há 37 dias", linha() + linha("Bets", quando="2027-02-01"),
                     log="## [2027-02-01] lint | x\n\n- Bets, por Fulana de Tal\n\n"
                         "## [2027-03-05] lint | x\n\n- Liminar, por Fulana de Tal\n")

    def test_assunto_repetido_reprova(self):
        self.reprova("Liminar: aparece em mais de uma linha", linha() + linha())

    def test_conferencia_fora_do_log_reprova(self):
        for log in ("", "## [2027-03-04] lint | x\n\n- Liminar\n", "## [2027-03-05] lint | x\n\n- Bets\n",
                    "## [2027-03-05] ingerir | x\n\n- outra\n\n## [2027-03-06] lint | x\n\n- Liminar\n"):
            with self.subTest(log=log):
                self.reprova("Liminar: a conferência de 2027-03-05 não está no log.md", log=log)

    def test_log_sem_a_conferencia_ou_sem_a_pessoa_reprova(self):
        for log, falta in (("## [2027-03-05] ingerir | x\n\n- Liminar, por Fulana de Tal\n", "não está no log.md"),
                           ("## [2027-03-05] lint | x\n\n- Liminar\n", "não diz que Fulana"),
                           ("## [2027-03-05] lint | x\n\n- Liminar\n\n## [2027-03-05] lint | y\n\n- Bets, por Fulana de Tal\n",
                            "não diz que Fulana"),
                           ("## [2027-03-05] lint | x\n\n- Liminar\n- Bets, por Fulana de Tal\n", "não diz que Fulana"),
                           ("## [2027-03-05] lint | x\n\n- Liminar, por Defulana de Tal\n", "não diz que Fulana")):
            with self.subTest(log=log):
                self.reprova(falta, log=log)

    def test_pessoa_confirma_em_outro_dia_sem_mexer_no_log(self):
        antes = "## [2027-03-05] lint | x\n\n- Liminar\n\n"
        self.assertEqual(self.problemas(log=antes + "## [2027-03-08] lint | Confirmação\n\n- Liminar, por Fulana de Tal\n"), [])
        for data in ("2027-03-04", "2027-03-11"):  # antes da conferência ou no futuro não vale
            with self.subTest(data=data):
                self.reprova("não diz que Fulana", log=antes + f"## [{data}] lint | y\n\n- Liminar, por Fulana de Tal\n")

    def test_ficha_sem_o_campo_ou_fora_do_utf8_reprova(self):
        ficha = self.base / "fontes" / "fichas" / "STF-X.md"
        for conteudo, falta in ((b"---\nreconferir-em: 2027-01-05\n---\n", "falta o valor de reconferir_em"),
                                (b"---\nreconferir_em:\n---\n", "falta o valor de reconferir_em"),
                                ("reconferir_em: null\nsituação\n".encode("latin-1"), "ficha ilegível")):
            with self.subTest(falta=falta):
                self.gravar(linha())
                ficha.write_bytes(conteudo)
                self.assertEqual(len(p := self.mod.conferir(self.base, 7, HOJE)), 1, p)
                self.assertIn(f"STF-X: {falta}", p[0])

    def test_indice_ou_log_fora_do_utf8_reprova_citando_o_arquivo(self):
        for nome in ("index.md", "log.md"):
            with self.subTest(nome):
                self.gravar(linha())
                (self.base / nome).write_bytes("# Seção\n".encode("latin-1"))
                achados = [p for p in self.mod.conferir(self.base, 7, HOJE) if p.startswith(nome)]
                self.assertEqual(achados, [f"{nome}: ilegível, não está em UTF-8"])

    def test_linha_com_coluna_a_menos_reprova(self):
        self.reprova("5 colunas", linha() + "| Bets | 2027-03-05 | Fulana de Tal |\n")

    def test_sem_secao_ou_sem_linha_reprova(self):
        self.reprova("nenhum assunto", "")
        (self.base / "index.md").write_text("# Base\n", encoding="utf-8")
        self.assertIn("O que ainda pode mudar", self.mod.conferir(self.base, 7, HOJE)[0])

    def test_ficha_vencida_reprova(self):
        self.reprova("STF-X: reconferir_em venceu em 2027-03-09", reconferir="2027-03-09")

    def test_ficha_no_dia_passa_e_sem_data_passa(self):
        self.assertEqual(self.problemas(reconferir="2027-03-10"), [])
        self.assertEqual(self.problemas(reconferir="null"), [])

    def test_ficha_com_data_ilegivel_reprova(self):
        self.reprova("STF-X: reconferir_em ilegível", reconferir="março de 2027")

    def rodar(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], capture_output=True, text=True,
                              encoding="utf-8", errors="replace")

    def test_linha_de_comando(self):
        self.gravar(linha())
        for args, rc, palavra in (
                (("--dias", "7", "--hoje", "2027-03-10"), 0, "RESULTADO: VERDE"),
                (("--dias", "7", "--hoje", "2027-03-20"), 1, "RESULTADO: REPROVADO"),
                (("--dias", "-1"), 64, "RESULTADO: ERRO DE USO"),
                (("--dias", "sete"), 64, "RESULTADO: ERRO DE USO"),
                (("--dias", "7", "--hoje", "2027-02-30"), 64, "RESULTADO: ERRO DE USO"),
                ((), 64, "RESULTADO: ERRO DE USO")):
            with self.subTest(args=args):
                r = self.rodar(str(self.base), *args)
                self.assertEqual(r.returncode, rc, r.stdout + r.stderr)
                self.assertIn(palavra, r.stdout)
        r = self.rodar(str(self.base / "nao-existe"), "--dias", "7")
        self.assertEqual(r.returncode, 64)


class BaseDoIrpf(unittest.TestCase):
    def test_os_quatro_assuntos_estao_na_tabela(self):
        linhas, _ = carregar().registros((BASE / "index.md").read_text(encoding="utf-8"))
        self.assertEqual(tuple(r["assunto"] for r in linhas), ASSUNTOS)


if __name__ == "__main__":
    unittest.main()
