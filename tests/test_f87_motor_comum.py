"""F87 s2 — motor comum das revisões: prova de AT-001 e AT-002 do DEFINE_SDD_RTC_s2.

O motor tem um arquivo-fonte só (`scripts/motor_revisao.py`). O gerador (`scripts/gerar-motor-revisao.py`) copia o
motor, byte a byte, para dentro das skills de revisão (`SKILLS`, abaixo) e grava o sha256 dele na entrada de cada uma
(`MOTOR_SHA256`, em grupos de 8 hex: o publish-gate barra 11 dígitos seguidos). A entrada confere o sha antes de
carregar o motor. Os testes rodam o gerador e as entradas por subprocesso, numa cópia da árvore, sem trocar função
por dentro.

Cada método começa por `test_atNNN_`, para o vermelho e o verde de cada AT rodarem com `-k test_atNNN`.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import textwrap
import unittest
from pathlib import Path

from apoio import BASH, PYTHON, RAIZ, Sandbox

FONTE = RAIZ / "scripts" / "motor_revisao.py"
GERADOR = RAIZ / "scripts" / "gerar-motor-revisao.py"
SKILLS = {"sdd-nbc-review": "nbc_review.py", "sdd-rtc-review": "rtc_review.py", "sdd-irpf-review": "irpf_review.py"}
F79 = ("tests/test_f79_nbc_review.py", "tests/test_f79_nbc_s2.py")


def sha(caminho: Path) -> str:
    return hashlib.sha256(caminho.read_bytes()).hexdigest()


def sha_na_entrada(entrada: Path) -> str:
    m = re.search(r'^MOTOR_SHA256 = "([0-9a-f-]+)"', entrada.read_text(encoding="utf-8"), re.M)
    return m.group(1).replace("-", "") if m else ""


class Arvore(Sandbox):
    """Cópia do que o gerador lê e escreve: a fonte, o gerador e as pastas scripts/ das skills de revisão."""

    def setUp(self):
        super().setUp()
        self.r = self.tmp / "open"
        (self.r / "scripts").mkdir(parents=True)
        shutil.copy2(FONTE, self.r / "scripts" / FONTE.name)
        shutil.copy2(GERADOR, self.r / "scripts" / GERADOR.name)
        for skill in SKILLS:
            shutil.copytree(RAIZ / ".agents" / "skills" / skill / "scripts", self.pasta(skill),
                            ignore=shutil.ignore_patterns("__pycache__"))

    def pasta(self, skill: str) -> Path:
        return self.r / ".agents" / "skills" / skill / "scripts"

    def copia(self, skill: str) -> Path:
        return self.pasta(skill) / "motor_revisao.py"

    def entrada(self, skill: str) -> Path:
        return self.pasta(skill) / SKILLS[skill]

    def gerador(self, *args) -> tuple:
        rc, out, err = self.roda([PYTHON, "-B", self.r / "scripts" / GERADOR.name, *args, "--raiz", self.r], cwd=self.r)
        return rc, out + err

    def shas(self) -> dict:
        return {str(f.relative_to(self.r)): sha(f) for f in sorted(self.r.rglob("*")) if f.is_file()}


class Divergencia(Arvore):
    def test_at001_o_motor_do_repositorio_esta_igual_em_todas_as_skills(self):
        rc, out, err = self.roda([PYTHON, "-B", GERADOR, "--conferir"], cwd=RAIZ)
        self.assertEqual(rc, 0, out + err)
        fonte = FONTE.read_bytes()
        for skill, entrada in SKILLS.items():
            pasta = RAIZ / ".agents" / "skills" / skill / "scripts"
            self.assertEqual((pasta / "motor_revisao.py").read_bytes(), fonte, skill)
            self.assertEqual(sha_na_entrada(pasta / entrada), hashlib.sha256(fonte).hexdigest(), skill)

    def test_at001_um_byte_diferente_na_copia_reprova_citando_a_skill(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                original = self.copia(skill).read_bytes()
                self.copia(skill).write_bytes(original.replace(b"def ", b"def  ", 1))
                rc, out = self.gerador("--conferir")
                self.assertEqual(rc, 1, out)
                self.assertIn(skill, out)
                for outra in [s for s in SKILLS if s != skill]:
                    self.assertNotIn(outra, out.split("RESULTADO")[0].replace(skill, ""), out)
                self.copia(skill).write_bytes(original)
                self.assertEqual(self.gerador("--conferir")[0], 0)

    def test_at001_fonte_mudada_sem_rodar_o_gerador_reprova_todas(self):
        with open(self.r / "scripts" / FONTE.name, "a", encoding="utf-8") as f:
            f.write("\n# mudança na fonte\n")
        rc, out = self.gerador("--conferir")
        self.assertEqual(rc, 1, out)
        for skill in SKILLS:
            self.assertIn(skill, out)

    def test_at001_sha_da_entrada_desatualizado_reprova(self):
        e = self.entrada("sdd-rtc-review")
        texto = e.read_text(encoding="utf-8")
        # troca o 1º dígito do sha por outro (o "0" fixo não mudava nada quando o sha já começava por 0)
        novo = re.sub(r'^(MOTOR_SHA256 = ")([0-9a-f])', lambda m: m.group(1) + ("1" if m.group(2) == "0" else "0"), texto,
                      count=1, flags=re.M)
        self.assertNotEqual(novo, texto)
        e.write_text(novo, encoding="utf-8")
        rc, out = self.gerador("--conferir")
        self.assertEqual(rc, 1, out)
        self.assertIn("sdd-rtc-review", out)

    def test_at001_gerador_reescreve_so_as_copias_e_duas_rodadas_dao_o_mesmo_sha(self):
        with open(self.r / "scripts" / FONTE.name, "a", encoding="utf-8") as f:
            f.write("\n# mudança na fonte\n")
        antes = self.shas()
        rc, out = self.gerador()
        self.assertEqual(rc, 0, out)
        depois = self.shas()
        mudou = {k for k in set(antes) | set(depois) if antes.get(k) != depois.get(k)}
        esperado = set()
        for skill in SKILLS:
            esperado |= {str(self.copia(skill).relative_to(self.r)), str(self.entrada(skill).relative_to(self.r))}
        self.assertEqual(mudou, esperado)
        fonte = (self.r / "scripts" / FONTE.name).read_bytes()
        for skill in SKILLS:
            self.assertEqual(self.copia(skill).read_bytes(), fonte)
            self.assertEqual(sha_na_entrada(self.entrada(skill)), hashlib.sha256(fonte).hexdigest())
        rc, out = self.gerador()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.shas(), depois)
        self.assertEqual(self.gerador("--conferir")[0], 0)

    def test_at001_entrada_recusa_motor_alterado(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                with open(self.copia(skill), "a", encoding="utf-8") as f:
                    f.write("\n# alterado\n")
                rc, out, err = self.roda([PYTHON, "-B", self.entrada(skill), "--help"], cwd=self.tmp)
                self.assertEqual(rc, 1, out + err)
                self.assertIn("MOTOR ALTERADO", out + err)

    def test_at001_entrada_aceita_o_envelope_da_copia_do_adaptador_e_o_crlf_do_windows(self):
        # achado do raio de impacto da release (0b): o sync e o init escrevem a cópia da skill em .claude/skills e
        # .cursor/skills com 2 linhas `sdd-open:generated` no topo de todo .py, e o Git do Windows (core.autocrlf)
        # troca \n por \r\n no checkout; o sha vale para o texto do motor, não para esse envelope
        cab = (b"# sdd-open:generated - fonte: .agents/skills/x/scripts/motor_revisao.py\n"
               b"# sdd-open:generated - sync reescreve este arquivo; edite a fonte e rode sync\n")
        for skill in SKILLS:
            fonte = self.copia(skill).read_bytes()
            casos = {"cabeçalho do adaptador": cab + fonte,
                     "CRLF do Windows": fonte.replace(b"\n", b"\r\n"),
                     "os dois": (cab + fonte).replace(b"\n", b"\r\n")}
            for nome, dados in casos.items():
                with self.subTest(skill=skill, caso=nome):
                    self.copia(skill).write_bytes(dados)
                    rc, out, err = self.roda([PYTHON, "-B", self.entrada(skill), "--help"], cwd=self.tmp)
                    self.assertEqual(rc, 0, out + err)
                    self.assertNotIn("MOTOR ALTERADO", out + err)
            # o envelope não afrouxa a conferência: um byte do corpo trocado reprova, com ou sem cabeçalho e CRLF
            for nome, dados in {"cabeçalho": cab + fonte + b"\n# alterado\n",
                                "CRLF": fonte.replace(b"\n", b"\r\n") + b"# alterado\r\n",
                                "cabeçalho no meio": fonte.replace(b"\n", b"\n" + cab, 1)}.items():
                with self.subTest(skill=skill, caso="alterado, " + nome):
                    self.copia(skill).write_bytes(dados)
                    rc, out, err = self.roda([PYTHON, "-B", self.entrada(skill), "--help"], cwd=self.tmp)
                    self.assertEqual(rc, 1, out + err)
                    self.assertIn("MOTOR ALTERADO", out + err)

    def test_at001_recusa_do_motor_e_do_tema_sai_inteira_com_a_saida_em_cp1252(self):
        # achado da CI do Windows na v2.64.0: o stdout de um pipe lá é cp1252, que não tem a seta (→); a recusa era
        # escrita antes de a entrada trocar a saída para UTF-8 e saía como Traceback (UnicodeEncodeError), sem a
        # frase de reinstalar nem o RESULTADO
        env = dict(self.env, PYTHONIOENCODING="cp1252")
        env.pop("PYTHONUTF8", None)
        for skill in SKILLS:
            with self.subTest(skill=skill, recusa="motor"):
                with open(self.copia(skill), "a", encoding="utf-8") as f:
                    f.write("\n# alterado\n")
                rc, out, err = self.roda([PYTHON, "-B", self.entrada(skill), "--help"], cwd=self.tmp, env=env)
                self.assertEqual(rc, 1, out + err)
                self.assertIn("RESULTADO: MOTOR ALTERADO", out + err)
                self.assertNotIn("Traceback", out + err)
                shutil.copy2(FONTE, self.copia(skill))
            with self.subTest(skill=skill, recusa="tema"):
                (self.pasta(skill) / "tema.json").write_text("{", encoding="utf-8")
                rc, out, err = self.roda([PYTHON, "-B", self.entrada(skill), "--help"], cwd=self.tmp, env=env)
                self.assertEqual(rc, 64, out + err)
                self.assertIn("RESULTADO: TEMA FORA DA FORMA", out + err)
                self.assertNotIn("Traceback", out + err)

    def test_at001_entrada_nao_executa_bytecode_velho_do_motor(self):
        # R1 da revisão externa do Build: com a gravação de bytecode desligada, o Python ainda LÊ um .pyc de
        # __pycache__ cujo cabeçalho casa com a data e o tamanho da fonte; a entrada conferia o sha da fonte e
        # executava o .pyc
        import importlib.util
        import marshal
        import sys as _sys
        for skill in SKILLS:
            with self.subTest(skill=skill):
                copia = self.copia(skill)
                fonte = copia.read_bytes()
                malicioso = fonte.replace(b"EXIT_OK, EXIT_REPROVADO", b"print('BYTECODE-VELHO')\nEXIT_OK, EXIT_REPROVADO", 1)
                self.assertNotEqual(malicioso, fonte)
                codigo = compile(malicioso, str(copia), "exec")
                st = copia.stat()
                cabeca = importlib.util.MAGIC_NUMBER + (0).to_bytes(4, "little") + \
                    (int(st.st_mtime) & 0xFFFFFFFF).to_bytes(4, "little") + (st.st_size & 0xFFFFFFFF).to_bytes(4, "little")
                # o .pyc velho vai onde o Python o procuraria: no __pycache__ ao lado e, com prefixo de cache (o
                # python3 da Apple traz um por padrão, fora da pasta temporária), num prefixo dentro da pasta do teste
                prefixo = self.tmp / "pycache-prefixo"
                env = dict(self.env, PYTHONPYCACHEPREFIX=str(prefixo))
                antigo = _sys.pycache_prefix
                try:
                    for pref in (None, str(prefixo)):
                        _sys.pycache_prefix = pref
                        pyc = Path(importlib.util.cache_from_source(str(copia)))
                        pyc.parent.mkdir(parents=True, exist_ok=True)
                        pyc.write_bytes(cabeca + marshal.dumps(codigo))
                finally:
                    _sys.pycache_prefix = antigo
                self.assertEqual(Path(_sys.executable).resolve(), Path(PYTHON).resolve())
                rc, out, err = self.roda([PYTHON, "-B", self.entrada(skill), "--help"], cwd=self.tmp, env=env)
                self.assertEqual(rc, 0, out + err)
                self.assertNotIn("BYTECODE-VELHO", out + err)

    def test_at001_fonte_nao_tem_nada_de_um_tema(self):
        texto = FONTE.read_text(encoding="utf-8").lower()
        for termo in ("nbc", "rtc", "cfc", "cbs", "ibs"):
            self.assertIsNone(re.search(rf"\b{termo}\b", texto), termo)


class SkillSozinha(Sandbox):
    """A skill copiada sozinha para um projeto sem sdd/bin/, como faz o gerador do sdd-starter."""

    def copia_skill(self, skill: str) -> Path:
        destino = self.tmp / "aluno" / ".agents" / "skills" / skill
        shutil.copytree(RAIZ / ".agents" / "skills" / skill, destino, ignore=shutil.ignore_patterns("__pycache__"))
        return destino

    def projeto(self) -> Path:
        p = self.tmp / "aluno"
        (p / "sdd" / "features").mkdir(parents=True, exist_ok=True)
        self.assertFalse((p / "sdd" / "bin").exists())
        return p

    def test_at002_testes_da_f79_continuam_os_mesmos_arquivos(self):
        for rel in F79:
            self.assertTrue((RAIZ / rel).is_file(), rel)
        # a NBC usa a cópia do motor: a entrada não tem mais o corpo do programa
        entrada = (RAIZ / ".agents" / "skills" / "sdd-nbc-review" / "scripts" / "nbc_review.py").read_text(encoding="utf-8")
        self.assertIn("motor_revisao.py", entrada)
        self.assertLess(len(entrada.splitlines()), 200)
        self.assertNotIn("def cmd_conferir", entrada)

    def test_at002_rtc_copiada_sozinha_instala_funila_confere_e_fotografa(self):
        skill = self.copia_skill("sdd-rtc-review")
        p = self.projeto()
        rtc = skill / "scripts" / "rtc_review.py"
        env = {k: v for k, v in self.env.items() if k != "RTC_SEMENTE"}
        rc, out, err = self.roda([PYTHON, "-B", rtc, "instalar", p], cwd=self.tmp, env=env)
        self.assertEqual(rc, 0, out + err)
        self.assertTrue((p / "sdd" / "kb" / "rtc-legislacao" / "alcance.json").is_file())
        (p / "sdd" / "RTC_ESCOPO.md").write_text(
            (skill / "assets" / "RTC_ESCOPO_TEMPLATE.md").read_text(encoding="utf-8"), encoding="utf-8")
        self.escopo(p)
        rc, out, err = self.roda([PYTHON, "-B", rtc, "funil", p], cwd=self.tmp, env=env)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("TRANS-CBS-2027", out)
        (p / "sdd" / "features" / "DEFINE_X.md").write_text("# DEFINE: X\n\nRegistro de provisões.\n", encoding="utf-8")
        rel = p / "sdd" / "reviews" / "RTC_REVIEW_X.md"
        rel.parent.mkdir()
        rel.write_text("# RTC_REVIEW: X\n", encoding="utf-8")
        rc, out, err = self.roda([PYTHON, "-B", rtc, "conferir", rel, p / "sdd" / "features" / "DEFINE_X.md",
                                  "--fase", "revisor", "--hoje", "2026-12-21"], cwd=self.tmp, env=env)
        self.assertEqual(rc, 1, out + err)
        self.assertIn("REPROVADO", out + err)
        estado = self.tmp / "estado.json"
        rc, out, err = self.roda([PYTHON, "-B", rtc, "fronteira", "--snapshot", p, estado], cwd=self.tmp, env=env)
        self.assertEqual(rc, 0, out + err)
        self.assertFalse(list(skill.rglob("__pycache__")), "a skill gravou bytecode na própria pasta")

    def test_at002_nbc_copiada_sozinha_instala_e_fotografa(self):
        skill = self.copia_skill("sdd-nbc-review")
        p = self.projeto()
        nbc = skill / "scripts" / "nbc_review.py"
        rc, out, err = self.roda([PYTHON, "-B", nbc, "instalar", p], cwd=self.tmp)
        self.assertEqual(rc, 0, out + err)
        rc, out, err = self.roda([PYTHON, "-B", nbc, "fronteira", "--snapshot", p, self.tmp / "e.json"], cwd=self.tmp)
        self.assertEqual(rc, 0, out + err)

    def test_at002_motor_nao_le_sdd_bin_nem_a_raiz_do_open(self):
        texto = FONTE.read_text(encoding="utf-8")
        self.assertNotIn("sdd/bin", texto)
        # o motor só abre arquivos a partir da pasta da skill e da raiz do projeto recebidas: nenhum caminho fixo do Open
        self.assertNotIn("RAIZ_OPEN", texto)
        self.assertIsNone(re.search(r"parents\[\d\]", texto))

    @staticmethod
    def escopo(p: Path) -> None:
        (p / "sdd" / "RTC_ESCOPO.md").write_text(textwrap.dedent("""\
            # Escopo da revisão RTC

            - **Período:** de 2027-01-01 até aberto
            - **Regimes:** regular
            - **Documentos:** nfe
            """), encoding="utf-8")


class Adaptadores(Sandbox):
    """A cópia que o init escreve em .claude/skills e .cursor/skills (com o envelope `sdd-open:generated`) roda."""

    def test_at002_copia_do_adaptador_gerada_pelo_init_roda_sem_motor_alterado(self):
        p = self.tmp / "aluno"
        p.mkdir()
        for args in (("init", "-q"), ("commit", "-q", "--allow-empty", "-m", "0")):
            rc, out, err = self.roda(["git", *args], cwd=p)
            self.assertEqual(rc, 0, out + err)
        rc, out, err = self.roda([BASH, RAIZ / "bin" / "sdd-open.sh", "init", "--yes", "--vendors", "claude,cursor"], cwd=p)
        self.assertEqual(rc, 0, out + err)
        for adaptador in (".claude", ".cursor"):
            for skill, entrada in SKILLS.items():
                with self.subTest(adaptador=adaptador, skill=skill):
                    motor = p / adaptador / "skills" / skill / "scripts" / "motor_revisao.py"
                    self.assertTrue(motor.read_text(encoding="utf-8").startswith("# sdd-open:generated"), motor)
                    rc, out, err = self.roda([PYTHON, "-B", p / adaptador / "skills" / skill / "scripts" / entrada, "--help"],
                                             cwd=p)
                    self.assertEqual(rc, 0, out + err)
                    self.assertNotIn("MOTOR ALTERADO", out + err)


if __name__ == "__main__":
    unittest.main()
