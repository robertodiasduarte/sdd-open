"""F16W (AT-001, AT-002) e F105 (AT-003, AT-007): scripts/testes-por-modulo.py, o executor da suíte módulo a módulo
(unidade = classe).

Roda sobre uma pasta de testes falsa: um módulo verde, um que falha, um com pulo, um que pendura com um neto
vivo segurando a saída. O executor não usa git (o Verify Gate roda numa cópia sem .git, LM-006).
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest import mock

from apoio import RAIZ, Sandbox

EXECUTOR = RAIZ / "scripts" / "testes-por-modulo.py"

VERDE = """import unittest
class T(unittest.TestCase):
    def test_a(self): pass
    def test_b(self): pass
"""
FALHA = """import unittest
class T(unittest.TestCase):
    def test_ok(self): pass
    def test_cai(self): self.assertEqual(1, 2)
    def test_quebra(self): raise RuntimeError("x")
"""
PULO = """import unittest
class T(unittest.TestCase):
    @unittest.skip("sem o recurso")
    def test_pulado(self): pass
    def test_ok(self): pass
"""
# O neto herda a saída e fica vivo mais que o teto: sem matar a árvore, quem lê a saída esperaria por ele. Enquanto vive,
# ele anota um tique por 0,2 s num arquivo: tiques que param provam que ele morreu (avaliador, ciclo 1, A2), sem
# os.kill(pid, 0), que no Windows mandaria Ctrl+C ao grupo.
def pendura(tiques) -> str:
    neto = "import time\\nwhile True:\\n    open(%r, 'a').write('.')\\n    time.sleep(0.2)" % tiques.as_posix()   # barra normal: no Windows, \\ viraria escape
    return ("import subprocess, sys, time, unittest\n"
            "class T(unittest.TestCase):\n"
            "    def test_pendura(self):\n"
            "        subprocess.Popen([sys.executable, '-c', \"%s\"])\n"
            "        time.sleep(120)\n" % neto)


QUEBRADO = "import modulo_que_nao_existe\n"
# Sai na importação depois de imprimir fora do cp1252: o processo da unidade morre sem o resumo do unittest (ERRO), e a
# cauda que o executor mostra tem 🛑.
# Os bytes vão em UTF-8 direto: no Windows a unidade escreve em cp1252 (o executor não lhe dá PYTHONIOENCODING), e o
# teste mede o stdout do EXECUTOR, não o da unidade (revisão rodada 2, R2).
SAI_NA_IMPORTACAO = ('import sys\nsys.stdout.buffer.write("🛑 parei na importação\\n".encode("utf-8"))\n'
                     'sys.stdout.flush()\nsys.exit(3)\n')


class PastaFalsa(Sandbox):
    def setUp(self):
        super().setUp()
        self.pasta = self.tmp / "tests"
        self.pasta.mkdir()

    def modulo(self, nome: str, texto: str) -> None:
        (self.pasta / (nome + ".py")).write_text(texto, encoding="utf-8")

    def executa(self, *args, timeout=120, env_extra=None):
        r = subprocess.run([sys.executable, "-B", str(EXECUTOR), "--pasta", str(self.pasta), *map(str, args)],
                           cwd=str(self.tmp), env=dict(self.env, **(env_extra or {})), capture_output=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, timeout=timeout)
        return r.returncode, r.stdout, r.stderr


class Executor(PastaFalsa):
    def test_verde_sai_0_com_a_linha_de_cada_modulo(self):
        self.modulo("test_um", VERDE)
        self.modulo("test_dois", PULO)
        saida = self.tmp / "saida"
        rc, out, err = self.executa("--saida", saida)
        self.assertEqual(rc, 0, out + err)
        self.assertRegex(out, r"test_um\.T\s+OK\s+testes=2\s+falhas=0\s+erros=0\s+pulados=0")
        self.assertRegex(out, r"test_dois\.T\s+OK\s+testes=2\s+falhas=0\s+erros=0\s+pulados=1")
        self.assertIn("total: 2 unidade(s), 4 teste(s): 0 falha(s), 0 erro(s), 1 pulado(s)", out)
        self.assertTrue(out.rstrip().endswith("RESULTADO: VERDE"), out)
        self.assertTrue((saida / "test_um.T.log").is_file())
        resumo = (saida / "resumo.tsv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(resumo[0].split("\t"), ["unidade", "estado", "testes", "falhas", "erros", "pulados", "segundos"])
        self.assertEqual([l.split("\t")[:2] for l in resumo[1:]], [["test_dois.T", "OK"], ["test_um.T", "OK"]])

    def test_falha_e_erro_saem_1_com_os_nomes(self):
        self.modulo("test_um", VERDE)
        self.modulo("test_ruim", FALHA)
        self.modulo("test_quebrado", QUEBRADO)
        rc, out, err = self.executa()
        self.assertEqual(rc, 1, out + err)
        self.assertRegex(out, r"test_ruim\.T\s+FALHOU\s+testes=3\s+falhas=1\s+erros=1")
        self.assertIn("FAIL T.test_cai", out)
        self.assertIn("ERROR T.test_quebra", out)
        # import quebrado: a unidade é o módulo inteiro, e o unittest relata 1 erro de carga
        self.assertRegex(out, r"test_quebrado\s+FALHOU")
        self.assertIn("unidades com problema: test_quebrado (FALHOU), test_ruim.T (FALHOU)", out)
        self.assertTrue(out.rstrip().endswith("RESULTADO: VERMELHO"), out)

    def test_teto_mata_a_arvore_e_segue(self):
        tiques = self.tmp / "tiques.txt"
        self.modulo("test_a_pendura", pendura(tiques))
        self.modulo("test_b_verde", VERDE)
        inicio = time.monotonic()
        rc, out, err = self.executa("--teto-unidade", "3", timeout=100)
        gasto = time.monotonic() - inicio
        self.assertEqual(rc, 1, out + err)
        self.assertRegex(out, r"test_a_pendura\.T\s+TETO")
        self.assertRegex(out, r"test_b_verde\.T\s+OK")
        # o neto vive 120 s ou mais: terminar bem antes disso prova que ninguém esperou por ele
        self.assertLess(gasto, 60, out)
        # e ele morreu junto: o arquivo de tiques parou de crescer
        self.assertTrue(tiques.exists(), "o neto nem começou")
        antes = tiques.stat().st_size
        time.sleep(1.5)
        self.assertEqual(tiques.stat().st_size, antes, "o neto continua vivo: a árvore não foi morta")

    def test_fatias_disjuntas_completas_e_estaveis(self):
        pesos = {"test_a": 8, "test_b": 7, "test_c": 5, "test_d": 3, "test_e": 1, "test_f": 1, "test_g": 0}
        unidades = sorted(m + ".T" for m, k in pesos.items() if k)   # módulo sem teste não vira unidade
        for nome, n in pesos.items():
            self.modulo(nome, "import unittest\nclass T(unittest.TestCase):\n" +
                        "".join("    def test_%d(self): pass\n" % i for i in range(n)) + "    pass\n")
        for n in range(1, 9):
            with self.subTest(n=n):
                fatias = []
                for i in range(1, n + 1):
                    rc, out, err = self.executa("--lista", "--fatia", "%d/%d" % (i, n))
                    self.assertEqual(rc, 0, err)
                    fatias.append([l for l in out.splitlines() if l])
                juntas = [m for f in fatias for m in f]
                self.assertEqual(sorted(juntas), unidades)
                self.assertEqual(len(juntas), len(set(juntas)))
                de_novo = [self.executa("--lista", "--fatia", "%d/%d" % (i, n))[1].split() for i in range(1, n + 1)]
                self.assertEqual(fatias, de_novo)
        # 2 fatias (8 = o maior que não se divide): 8 na 1ª, 7 na 2ª, 5 na 2ª (7 < 8), 3 na 1ª (8 < 12), 1 na 1ª
        # (11 < 12), e no empate (12, 12) a 1ª ⇒ a, d, e, f | b, c
        self.assertEqual(self.executa("--lista", "--fatia", "1/2")[1].split(), ["test_a.T", "test_d.T", "test_e.T", "test_f.T"])

    def test_classes_viram_unidades_e_a_herdada_conta_uma_vez(self):
        self.modulo("test_base", "import unittest\nclass Base(unittest.TestCase):\n    def test_x(self): pass\n")
        self.modulo("test_filho", "import unittest\nfrom test_base import Base\n"
                                  "class A(Base):\n    def test_y(self): pass\nclass B(unittest.TestCase):\n"
                                  "    def test_z(self): pass\n")
        rc, out, err = self.executa("--lista")
        self.assertEqual(rc, 0, err)
        # A herda test_x: a unidade A tem 2 testes; Base, importada em test_filho, fica só em test_base
        self.assertEqual(out.split(), ["test_base.Base", "test_filho.A", "test_filho.B"])
        # revisão R3: Base, também importada em test_filho, pesa 1 (não 2): 1 + 2 + 1 = 4
        rc, out, err = self.executa()
        self.assertIn("fatia 1/1: 3 unidade(s), 4 teste(s);", out)
        rc, out, err = self.executa("--so", "test_filho")
        self.assertEqual(rc, 0, out + err)
        self.assertRegex(out, r"test_filho\.A\s+OK\s+testes=2")
        self.assertNotIn("test_base", out)

    def test_saida_fora_do_cp1252_nao_derruba_o_executor(self):
        # revisão R1 (LM-015): no Windows o stdout do executor num pipe é cp1252 estrito; aqui, forçado
        self.modulo("test_sai", SAI_NA_IMPORTACAO)
        self.modulo("test_um", VERDE)
        saida = self.tmp / "saida"
        rc, out, err = self.executa("--saida", saida, env_extra={"PYTHONIOENCODING": "cp1252:strict"})
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn("Traceback", err)
        self.assertRegex(out, r"test_sai\s+ERRO")
        self.assertIn("🛑 parei na importação", out)
        self.assertTrue(out.rstrip().endswith("RESULTADO: VERMELHO"), out)
        self.assertTrue((saida / "resumo.tsv").is_file())
        # o --lista também sobrevive ao módulo que sai e imprime na importação
        rc, out, err = self.executa("--lista")
        self.assertEqual((rc, out.split()), (0, ["test_sai", "test_um.T"]), err)

    def test_classe_grande_vira_partes_que_somam_tudo(self):
        self.modulo("test_grande", "import unittest\nclass G(unittest.TestCase):\n" +
                    "".join("    def test_%02d(self): pass\n" % i for i in range(30)))
        rc, out, err = self.executa("--lista")
        # 30 testes em partes de no máximo 8, de tamanho parecido: 8, 8, 8, 6
        self.assertEqual(out.split(), ["test_grande.G[%dde4]" % i for i in range(1, 5)], err)
        saida = self.tmp / "saida"
        rc, out, err = self.executa("--so", "test_grande.G", "--saida", saida)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("fatia 1/1: 4 unidade(s), 30 teste(s);", out)
        contagens = __import__("re").findall(r"G\[\dde4\]\s+OK\s+testes=(\d+) ", out)
        self.assertEqual(sorted(map(int, contagens)), [6, 8, 8, 8], out)
        self.assertTrue((saida / "test_grande.G[2de4].log").is_file())

    def test_a_unidade_ve_o_ambiente_do_aluno_sem_pythonioencoding(self):
        # raio de impacto: com UTF-8 posto pelo executor, o teste que chama um script que quebra no cp1252 do Git Bash
        # sairia verde no Windows. A unidade não recebe a variável, nem a que viria de fora.
        self.modulo("test_amb", "import os, unittest\nclass T(unittest.TestCase):\n"
                                "    def test_sem(self): self.assertIsNone(os.environ.get('PYTHONIOENCODING'))\n")
        rc, out, err = self.executa(env_extra={"PYTHONIOENCODING": "utf-8"})
        self.assertEqual(rc, 0, out + err)
        self.assertRegex(out, r"test_amb\.T\s+OK")

    def test_log_da_unidade_sem_cr(self):
        # 1ª medição da F16W: no Windows a unidade escreve \r\n e o log saía com \r\r\n; agora sempre \n
        self.modulo("test_crlf", "import unittest\nprint('linha um\\r\\nlinha dois', end='\\r\\n')\n"
                                 "class T(unittest.TestCase):\n    def test_a(self): pass\n")
        saida = self.tmp / "saida"
        rc, out, err = self.executa("--saida", saida)
        self.assertEqual(rc, 0, out + err)
        log = (saida / "test_crlf.T.log").read_bytes()
        self.assertIn(b"linha um\nlinha dois\n", log)
        self.assertNotIn(b"\r", log)

    def test_so_roda_os_escolhidos(self):
        self.modulo("test_um", VERDE)
        self.modulo("test_ruim", FALHA)
        rc, out, err = self.executa("--so", "test_um")
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("test_ruim", out)

    def test_uso_errado_sai_64_sem_rodar(self):
        self.modulo("test_ruim", FALHA)
        for args in (["--fatia", "0/3"], ["--fatia", "4/3"], ["--fatia", "x"], ["--teto-unidade", "abc"],
                     ["--teto-unidade", "0"], ["--teto-unidade", "nan"], ["--teto-unidade", "inf"],
                     ["--paralelo", "0"], ["--so", "test_nao_existe"], ["--nada"], ["--fatia"],
                     ["--so", ","], ["--fatia", "3/3"],   # seleção vazia: 1 unidade só, 3 fatias
                     ["--fatia", "1/1" + "0" * 11]):   # B3: N absurdo não esgota a memória (montado: LM-012)
            with self.subTest(args=args):
                rc, out, err = self.executa(*args)
                self.assertEqual(rc, 64, out + err)
                self.assertIn("RESULTADO: ERRO DE USO", err)
                self.assertNotIn("test_ruim", out)
        vazia = self.tmp / "vazia"
        vazia.mkdir()
        r = subprocess.run([sys.executable, "-B", str(EXECUTOR), "--pasta", str(vazia)], capture_output=True,
                           encoding="utf-8", errors="replace", env=self.env, stdin=subprocess.DEVNULL, timeout=60)
        self.assertEqual(r.returncode, 64, r.stdout + r.stderr)


class SuiteReal(unittest.TestCase):
    def test_as_16_fatias_cobrem_a_suite(self):
        r = subprocess.run([sys.executable, "-B", str(EXECUTOR), "--lista", "--fatia", "1/1"], capture_output=True,
                           encoding="utf-8", stdin=subprocess.DEVNULL, timeout=120)
        todos = r.stdout.split()
        # todo módulo de teste aparece em pelo menos uma unidade
        modulos = {u.split(".", 1)[0] for u in todos}
        self.assertEqual(modulos, {p.stem for p in (RAIZ / "tests").glob("test_*.py")})
        fatias = []
        for i in range(1, 17):
            fatias += subprocess.run([sys.executable, "-B", str(EXECUTOR), "--lista", "--fatia", "%d/16" % i],
                                     capture_output=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=120).stdout.split()
        self.assertEqual(sorted(fatias), sorted(todos))
        self.assertEqual(len(fatias), len(set(fatias)))


# F105: as classes que já tiveram parte perto ou acima de 400 s no Windows. Por extenso, e não lidas do script: lida de lá,
# a classe tirada da tabela sairia também daqui, e o teste ficaria verde.
LENTAS = (
    "test_claude_adapter.Projeto",
    "test_f17c_gerador.ModoWeb",
    "test_f17c_textos.ModoWebGerado",
    "test_f22_upgrade.ComRegistro",
    "test_f22_upgrade.SemRegistro",
    "test_f51_assinatura.AT006_NaoConferida",
    "test_gerar_starter.Gera",
    "test_gerar_starter.SkillDeModo",
    "test_sdd_open.Projeto",
)


class ClassesLentas(PastaFalsa):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        spec = importlib.util.spec_from_file_location("testes_por_modulo", EXECUTOR)
        cls.m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.m)
        # unidades() põe a pasta no sys.path; o -k de quem roda não encolhe a lista
        with mock.patch.object(sys, "path", list(sys.path)), \
                mock.patch.object(unittest.defaultTestLoader, "testNamePatterns", None):
            reais = cls.m.unidades(RAIZ / "tests")
        cls.testes = {u: k for u, _, k in reais}
        cls.partes = {}   # classe -> nº de testes de cada parte dela
        for u, k in cls.testes.items():
            cls.partes.setdefault(u.split("[", 1)[0], []).append(k)

    def test_at003_classe_lenta_em_partes_de_ate_2(self):
        for classe in LENTAS:
            with self.subTest(classe=classe):
                self.assertIn(classe, self.partes, "%s não está na suíte: foi renomeada ou apagada?" % classe)
                self.assertLessEqual(max(self.partes[classe]), 2,
                                     "%s voltou a ter parte com mais de 2 testes: no Windows, ela chega perto do teto de 600 s "
                                     "(GRUPO_DA_CLASSE)" % classe)

    def test_at003_classe_lenta_tem_tempo_medido(self):
        for classe in LENTAS:
            with self.subTest(classe=classe):
                self.assertGreater(self.m.SEGUNDOS_DA_CLASSE.get(classe, 0), self.m.SEGUNDOS_COMUM,
                                   "%s está sem o tempo medido em SEGUNDOS_DA_CLASSE" % classe)

    def test_at003_tabelas_so_citam_classe_que_existe(self):
        for tabela in ("GRUPO_DA_CLASSE", "SEGUNDOS_DA_CLASSE"):
            sobra = sorted(set(getattr(self.m, tabela)) - set(self.partes))
            self.assertEqual(sobra, [], "%s cita classe que não existe mais: %s" % (tabela, ", ".join(sobra)))

    def test_at003_as_16_fatias_reais_pesam_parecido(self):
        def carga(i):
            r = subprocess.run([sys.executable, "-B", str(EXECUTOR), "--lista", "--fatia", "%d/16" % i], env=self.env,
                               capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=120)
            self.assertEqual(r.returncode, 0, r.stderr)
            return sum(self.m.peso(u, self.testes[u]) for u in r.stdout.split())
        with ThreadPoolExecutor(max_workers=4) as ex:
            cargas = list(ex.map(carga, range(1, 17)))
        self.assertEqual(sum(cargas), sum(self.m.peso(u, k) for u, k in self.testes.items()))
        media = sum(cargas) / 16
        # repartidas pelo número de testes, a mais pesada vai de 1,10 a 1,61 vez a média, conforme as classes que a suíte tem
        # (medido com até 12 classes a mais); pelo peso, fica em 1,00
        self.assertLessEqual(max(cargas), 1.10 * media,
                             "a fatia %d pesa %d s, para uma média de %d s" % (cargas.index(max(cargas)) + 1, max(cargas), media))

    def test_at007_peso_so_para_a_classe_da_lista(self):
        segundos = self.m.SEGUNDOS_DA_CLASSE["test_f22_upgrade.ComRegistro"]
        self.assertEqual(self.m.peso("test_f22_upgrade.ComRegistro", 2), 2 * segundos)
        self.assertEqual(self.m.peso("test_f22_upgrade.ComRegistro[1de3]", 2), 2 * segundos)
        # fora da lista, só o número de testes conta
        self.assertEqual(self.m.peso("test_um.T", 5), 5 * self.m.SEGUNDOS_COMUM)
        self.assertEqual(self.m.peso("test_um.T[2de3]", 5), 5 * self.m.SEGUNDOS_COMUM)

    def test_at007_a_tela_mostra_testes_e_nao_peso(self):
        self.modulo("test_f22_upgrade", "import unittest\nclass ComRegistro(unittest.TestCase):\n    def test_a(self): pass\n")
        self.modulo("test_um", VERDE)
        self.modulo("test_dois", VERDE)
        # pelo número de testes (1, 2, 2), ela dividiria a fatia com test_dois; pelo tempo, fica sozinha
        rc, out, err = self.executa("--fatia", "1/2")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("fatia 1/2: 1 unidade(s), 1 teste(s);", out)
        self.assertRegex(out, r"test_f22_upgrade\.ComRegistro\s+OK\s+testes=1")
        rc, out, err = self.executa("--fatia", "2/2")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("fatia 2/2: 2 unidade(s), 4 teste(s);", out)


if __name__ == "__main__":
    unittest.main()
