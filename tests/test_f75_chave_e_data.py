"""F75 (com a F48): o segredo fora da tela e os testes de data que não quebram na virada do dia.

AT-001 a AT-005 rodam os mesmos casos contra os dois scripts que pedem um segredo, o guardar-chave.sh (chave do
OpenRouter) e o quadro-token.sh (token do quadro), num terminal de mentira. AT-006 confere quem digita nos testes: só com
a exibição desligada. AT-007 repete a virada do dia da v2.59.0 sem depender da hora; AT-008 varre tests/ atrás de data
calculada na carga. AT-009 confere que as conferências do segredo na saída continuam lá.

A chave e o token são montados em pedaços (LM-020, LM-054), e nenhuma mensagem de falha deste arquivo os escreve.
"""
from __future__ import annotations

import ast
import json
import os
import signal
import subprocess
import unittest
from pathlib import Path

import apoio
import test_f28_revisores as f28
import test_f42_quadro_token_arquivo as f42
from apoio import BASH, PYTHON, RAIZ, SEM_PTY, Sandbox

SEGREDO = "fal" + "so" + "Ab3" + "9xZ" + "7" * 5 + "Kk2"
TESTES = RAIZ / "tests"
# posta por BASH_ENV: alarga o intervalo entre a frase e a leitura, que numa máquina lenta já acontece sozinho
LEITURA_LENTA = 'read() { if [ -t 0 ]; then sleep 1; fi; builtin read "$@"; }\n'


class Pedido:
    """Um dos dois scripts: como se chama, a frase e onde o segredo é gravado."""

    def __init__(self, nome: str, args: list, frase: bytes, gravado: str, env: dict):
        self.nome, self.args, self.frase, self.gravado, self.env = nome, args, frase, gravado, env


CHAVE = Pedido("guardar-chave", [str(f28.GUARDAR)], "Cole a chave".encode(), "home/.bashrc",
               {"SDD_REVISORES_SISTEMA": "linux", "SHELL": "/bin/bash"})
TOKEN = Pedido("quadro-token", [f42.TOKEN_SH, "guardar", "p1"], "Cole o token".encode(), "cfg/sdd/quadro/p1", {})
PEDIDOS = (CHAVE, TOKEN)


class Base(Sandbox):
    def ambiente(self, pedido: Pedido, **mais: str) -> dict:
        return dict(self.env, XDG_CONFIG_HOME=str(self.tmp / "cfg"), **dict(pedido.env, **mais))

    def pede(self, pedido: Pedido, entrada: bytes = b"", env: dict | None = None, **opc) -> apoio.Terminal:
        return apoio.roda_pty([BASH] + pedido.args, self.tmp, env or self.ambiente(pedido), pedido.frase, entrada, **opc)

    def gravado(self, pedido: Pedido) -> Path:
        return self.tmp / pedido.gravado

    def fora_da_tela(self, saida: str) -> None:
        """Como o assertNotIn do segredo, sem pôr o segredo na mensagem de falha."""
        self.assertFalse(SEGREDO in saida, "o segredo apareceu na tela")

    def placar(self, at: str, casos) -> None:
        """Roda cada (nome, função) e imprime a linha que o gate lê, com o que passou e o que falhou."""
        ok = 0
        for nome, f in casos:
            with self.subTest(caso=nome):
                f()
                ok += 1
        print("%s (PASS %d · FAIL %d)" % (at, ok, len(casos) - ok))


# ======================================================================================================================
@unittest.skipIf(*SEM_PTY)
class Corrida(Base):
    def digita_ao_ver(self, pedido: Pedido) -> None:
        lento = self.tmp / "leitura-lenta.sh"
        lento.write_text(LEITURA_LENTA, encoding="utf-8")
        t = self.pede(pedido, SEGREDO.encode() + b"\n", self.ambiente(pedido, BASH_ENV=str(lento)), espera=False)
        self.fora_da_tela(t.saida)
        self.assertIs(t.ao_ver, False, "a exibição ainda estava ligada quando a frase apareceu")
        self.assertEqual(t.rc, 0)
        self.assertTrue(SEGREDO in self.gravado(pedido).read_text(encoding="utf-8"), "o segredo não foi gravado")

    def test_at001_chave_digitada_ao_ver_a_frase_nao_aparece(self):
        self.placar("AT-001", [(CHAVE.nome, lambda: self.digita_ao_ver(CHAVE))])

    def test_at002_token_digitado_ao_ver_a_frase_nao_aparece(self):
        self.placar("AT-002", [(TOKEN.nome, lambda: self.digita_ao_ver(TOKEN))])


@unittest.skipIf(*SEM_PTY)
class Volta(Base):
    def interrompe(self, pedido: Pedido, esperado: int, **opc) -> None:
        t = self.pede(pedido, repete=1.0, **opc)   # o sinal perdido antes do read (bash 3.2) vai de novo
        self.assertEqual(t.rc, -esperado, t.saida)
        self.assertTrue(t.no_fim, "a exibição ficou desligada")
        self.assertFalse(self.gravado(pedido).exists())

    def test_at003_interrompido_a_exibicao_volta(self):
        sinais = (("Ctrl-C", signal.SIGINT, {"entrada": b"abc\x03"}), ("SIGTERM", signal.SIGTERM, {"sinal": signal.SIGTERM}),
                  ("SIGHUP", signal.SIGHUP, {"sinal": signal.SIGHUP}))
        self.placar("AT-003", [("%s %s" % (p.nome, nome), lambda p=p, s=s, o=o: self.interrompe(p, int(s), **o))
                               for p in PEDIDOS for nome, s, o in sinais])

    def responde(self, pedido: Pedido, entrada: bytes, rc: int) -> None:
        t = self.pede(pedido, entrada)
        self.assertEqual(t.rc, rc)
        self.assertTrue(t.no_fim, "a exibição ficou desligada")

    def test_at004_respondido_a_exibicao_continua_voltando(self):
        valores = (("aceito", SEGREDO.encode() + b"\n", 0), ("vazio", b"\n", 1), ("recusado", b"a b\n", 1), ("Ctrl-D", b"\x04", 1))
        self.placar("AT-004", [("%s %s" % (p.nome, nome), lambda p=p, e=e, rc=rc: self.responde(p, e, rc))
                               for p in PEDIDOS for nome, e, rc in valores])

    def sem_esconder(self, pedido: Pedido, corpo: str) -> None:
        falso = self.tmp / "bin-falso"
        falso.mkdir(exist_ok=True)
        (falso / "stty").write_text("#!/bin/sh\n" + corpo, encoding="utf-8")
        (falso / "stty").chmod(0o755)
        env = self.ambiente(pedido, PATH=str(falso) + os.pathsep + self.env["PATH"])
        t = self.pede(pedido, SEGREDO.encode() + b"\n", env, espera=False)
        self.assertIsNone(t.ao_ver, "o script pediu o segredo sem conseguir escondê-lo")
        self.assertEqual(t.rc, 1)
        self.assertIn("Nada foi gravado", t.saida)
        self.assertFalse(self.gravado(pedido).exists())

    def test_at005_sem_conseguir_esconder_nao_pede(self):
        falhas = (("não lê o estado", "exit 1\n"), ("não desliga", 'case "$1" in -g) echo 0:0 ;; *) exit 1 ;; esac\n'))
        self.placar("AT-005", [("%s %s" % (p.nome, nome), lambda p=p, c=c: self.sem_esconder(p, c))
                               for p in PEDIDOS for nome, c in falhas])


@unittest.skipIf(*SEM_PTY)
class QuemDigita(Base):
    """AT-006: os testes da F28 e da F42 contra um script que demora a desligar a exibição, e contra um que não desliga."""

    def script(self, corpo: str) -> str:
        p = self.tmp / "demora.sh"
        p.write_text("printf 'Cole a chave. Cole o token: '\n" + corpo, encoding="utf-8")
        return str(p)

    def suite_espera(self, classe, modulo, constante: str, chama) -> None:
        caso = classe(chama[0])
        caso.setUp()
        antigo = getattr(modulo, constante)
        setattr(modulo, constante, self.script("sleep 0.5\nIFS= read -rs X\nexit 0\n"))
        try:
            rc, saida = chama[1](caso)
        finally:
            setattr(modulo, constante, antigo)
            caso.tearDown()
        self.assertEqual(rc, 0)
        self.fora_da_tela(saida)

    def nunca_desliga(self) -> None:
        script = self.script("IFS= read -r X\nexit 0\n")
        with self.assertRaisesRegex(AssertionError, "a exibição do terminal não desligou em 1 s: nada foi digitado"):
            apoio.roda_pty([BASH, script], self.tmp, self.env, b"Cole", b"x\n", prazo=1.0)

    def test_o_sinal_espera_o_pid_do_script(self):
        # revisão do código, rodada 1, R2: a frase pode aparecer antes de o lider.py gravar o PID
        lento = self.tmp / "lider.py"
        texto = apoio.TERMINAL_LIDER.read_text(encoding="utf-8")
        self.assertEqual(texto.count("p = subprocess.Popen(sys.argv[2:])\n"), 1)
        lento.write_text(texto.replace("p = subprocess.Popen(sys.argv[2:])\n",
                                       "p = subprocess.Popen(sys.argv[2:])\n__import__('time').sleep(0.5)\n"), encoding="utf-8")
        antigo, apoio.TERMINAL_LIDER = apoio.TERMINAL_LIDER, lento
        try:
            t = apoio.roda_pty([BASH, self.script("IFS= read -rs X\n")], self.tmp, self.env, b"Cole", sinal=signal.SIGTERM)
        finally:
            apoio.TERMINAL_LIDER = antigo
        self.assertEqual(t.rc, -signal.SIGTERM)

    def test_at006_o_ajudante_espera_a_exibicao_desligar(self):
        linha = SEGREDO.encode() + b"\n"
        self.placar("AT-006", [
            ("F28", lambda: self.suite_espera(f28.GuardarChave, f28, "GUARDAR", (
                "test_avisa_chave_em_outro_perfil", lambda c: c.roda_pty(linha)))),
            ("F42", lambda: self.suite_espera(f42.AT001_Guardar, f42, "TOKEN_SH", (
                "test_at001_troca_o_token_antigo", lambda c: c.roda_pty(["guardar", "p1"], linha)))),
            ("não desliga", self.nunca_desliga),
        ])


# ======================================================================================================================
class Datas(Base):
    def test_at007_os_testes_de_data_passam_com_o_dia_virando(self):
        env = apoio.relogio_fixo(dict(os.environ), "2026-12-20")
        r = subprocess.run([PYTHON, "-B", str(apoio.RELOGIO / "virada.py"), str(TESTES)], cwd=str(RAIZ), env=env,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=600)
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        fim = json.loads(r.stdout.splitlines()[-1])
        print("AT-007 (PASS %d · FAIL %d)" % (fim["rodados"] - len(fim["falhas"]), len(fim["falhas"])))
        self.assertGreaterEqual(fim["rodados"], 12, "a virada deixou de rodar os testes que caíram na v2.59.0")
        self.assertEqual(fim["falhas"], [])

    def test_at008_nenhum_modulo_de_teste_calcula_a_data_na_carga(self):
        achados = [(p.relative_to(RAIZ).as_posix(), n) for p in sorted(TESTES.rglob("*.py"))
                   if TESTES / "fixtures" not in p.parents   # lá está o próprio relógio de teste (virada.py)
                   for n in relogio_na_carga(p.read_text(encoding="utf-8"))]
        print("AT-008 (PASS %d · FAIL %d)" % (0 if achados else 1, len(achados)))
        self.assertEqual(achados, [], "calcule a data dentro do teste, ou fixe-a com apoio.relogio_fixo")

    def test_at008_a_varredura_acusa_cada_forma(self):
        for ruim in ("HOJE = datetime.date.today().isoformat()", "class A:\n    H = date.today()", "X = time.strftime('%F')",
                     "if 1:\n    X = datetime.datetime.now()", "def f(d=date.today()):\n    pass"):
            self.assertTrue(relogio_na_carga(ruim), ruim)
        for boa in ("def f():\n    return date.today()", "class A:\n    def f(self):\n        return time.strftime('%F')",
                    "f = lambda: date.today()"):
            self.assertEqual(relogio_na_carga(boa), [], boa)

    def test_at009_a_conferencia_do_segredo_continua(self):
        for modulo, linha, vezes in ((f28, "self.assertNotIn(CHAVE, out)", 1), (f42, "self.assertNotIn(TOKEN, out)", 1),
                                     (f42, "self.assertNotIn(TOKEN, out + err)", 1)):
            self.assertGreaterEqual(Path(modulo.__file__).read_text(encoding="utf-8").count(linha), vezes, linha)
        print("AT-009 (PASS 3 · FAIL 0)")


def relogio_na_carga(codigo: str) -> list:
    """As linhas em que a data do dia é lida quando o módulo carrega: fora de corpo de função, inclusive em corpo de classe
    e em valor padrão de argumento."""
    achados = []

    def anda(no) -> None:
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Attribute) \
                and no.func.attr in ("today", "now", "utcnow", "strftime", "localtime", "gmtime"):
            achados.append(no.lineno)
        if isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            filhos = list(no.args.defaults) + [d for d in no.args.kw_defaults if d] + list(getattr(no, "decorator_list", []))
        else:
            filhos = list(ast.iter_child_nodes(no))
        for f in filhos:
            anda(f)

    anda(ast.parse(codigo))
    return achados


if __name__ == "__main__":
    unittest.main()
