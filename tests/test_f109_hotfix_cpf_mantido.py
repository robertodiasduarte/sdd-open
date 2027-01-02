"""F109 — CPF mantido vale só para o número autorizado, e gate que não erra com texto grande: AT-001 a AT-012 do
DEFINE_HOTFIX_CPF_MANTIDO.

Os testes rodam os programas como o aluno roda (subprocesso). Nenhum CPF fica escrito: `cpf()` monta o número na hora. O
arquivo local da decisão cai na pasta pessoal do `Sandbox` (`HOME`), nunca na de quem roda a suíte. Cada método começa por
`test_atNNN_`: o Verify Gate procura um por AT.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import stat
import unittest
from pathlib import Path

from apoio import PYTHON, RAIZ, SEM_CHMOD, SEM_SYMLINK, SOU_ROOT
from test_f103_irpf_review import (FONTE, GEMEO, IRPF, N1, N2, QUANDO, QUEM, SKILLS, Irpf, arvore, cpf, mascara,
                                   partes)
import test_gate_baseline as gb
import test_verify_gate as vg

REGISTRO = "sdd/IRPF_CPF_MANTIDO.md"
TERCEIRO = next(n for n in (cpf(f"{k:09d}") for k in range(200000001, 200009999)) if n[9:] == N1[9:])
DEPOIS = "2026-12-30T09:00Z"
MINIMO = 600_000
GRANDE = 340_000   # bytes: o pipe do macOS e do Linux guarda até 64 KB, e a falha aparecia sempre com 300 KB
ENCHIMENTO = ("linha comum da saida do programa, sem sinal nenhum\n" * (GRANDE // 50))


class Mantido(Irpf):
    @property
    def local(self) -> Path:
        return self.home / ".config" / "sdd" / "cpf-mantido"

    def entradas(self) -> list:
        return sorted(self.local.glob("*.json"))

    @property
    def reg(self) -> Path:
        return self.p / REGISTRO

    def exigir(self, define: Path, env: dict | None = None) -> tuple:
        rc, out, err = self.roda([PYTHON, "-B", IRPF, "cpf", define, "--exigir"],
                                 self.tmp, env)
        self.assertNotIn("Traceback", out + err)
        return rc, out + err

    def mantido(self, texto: str) -> Path:
        """Projeto com o DEFINE já decidido e o relatório aprovado, com a linha **CPF mantido:**."""
        self.projeto()
        d = self.define(texto)
        rc, out = self.manter(d)
        self.assertEqual(rc, 0, out)
        rc, out, estado, selo = self.foto(d)
        self.assertEqual(rc, 0, out)
        self.grava(self.dividendos())
        rc, out = self.compara(estado, selo)
        self.assertEqual(rc, 0, out)
        estado.unlink()
        self.aceita(d)
        rc, out = self.confere(d)
        self.assertEqual(rc, 0, out)
        return d

    def aceita(self, define: Path) -> str:
        rc, out = self.exigir(define)
        self.assertEqual(rc, 0, out)
        self.assertIn("CPF DECIDIDO", out)
        return out

    def recusa_nos_tres(self, define: Path, *trechos: str) -> None:
        """`cpf --exigir`, a foto e o `conferir` recusam, dizem a linha e os 2 dígitos, e não gravam nada."""
        antes = arvore(self.p)
        for nome, (rc, out) in (("exigir", self.exigir(define)), ("foto", self.foto(define)[:2]),
                                ("conferir", self.confere(define))):
            with self.subTest(ponto=nome):
                self.assertEqual(rc, 1, out)
                self.assertIn("sem registro de quem o manteve" if nome == "conferir" else "CPF SEM DECISÃO", out)
                self.assertRegex(out, r"linha 3: \*{3}\.\*{3}\.\*{3}-" + N1[9:])
                for t in trechos:
                    self.assertIn(t, out)
                for n in (N1, GEMEO, TERCEIRO):
                    self.assertNotIn(n, re.sub(r"[.\-]", "", out))
        self.assertFalse((self.tmp / "estado.json").exists(), "a foto recusada gravou o estado")
        self.assertEqual(arvore(self.p), antes)


# ── a decisão vale só para o número autorizado ───────────────────────────────────────────────────────────────

class OutroNumero(Mantido):
    def test_at001_cpf_trocado_por_outro_de_mesmo_final_pede_decisao_nova(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        self.assertEqual(mascara(N1), mascara(GEMEO))
        d.write_text(d.read_text(encoding="utf-8").replace(N1, GEMEO), encoding="utf-8")
        self.recusa_nos_tres(d, "outro número")

    def test_at002_os_mesmos_numeros_nao_perguntam_de_novo(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        a, b, c, dd = partes(N1)
        original = d.read_text(encoding="utf-8")
        for nome, texto in (("outro trecho", original + "\nMais um parágrafo.\n"),
                            ("outra linha", original.replace("# DEFINE: X", "# DEFINE: X\n\nNova introdução.")),
                            ("outra pontuação", original.replace(N1, f"{a}.{b}.{c}-{dd}"))):
            with self.subTest(nome):
                d.write_text(texto, encoding="utf-8")
                self.aceita(d)
                self.assertEqual(self.confere(d)[0], 0)
        outra = self.tmp / "copia-do-projeto"
        shutil.copytree(self.p, outra)
        self.aceita(outra / "sdd" / "features" / "DEFINE_X.md")
        self.assertEqual(len(self.entradas()), 1)

    def test_at002_algarismos_de_outro_alfabeto_nao_quebram_a_decisao(self):
        self.projeto()
        d = self.define("Titular " + N1[:9].translate({ord(str(i)): chr(0x0660 + i) for i in range(10)}) + N1[9:])
        self.assertIn("CPF SEM DECISÃO", self.exigir(d)[1])
        rc, out = self.manter(d)
        self.assertEqual(rc, 0, out)
        self.aceita(d)

    def test_at002_define_com_milhares_de_cpfs(self):
        self.projeto()
        d = self.define(f"Massa de teste:\n{N1}\n" + f"{N1}\n" * 16_000)
        rc, out = self.manter(d)
        self.assertEqual(rc, 0, out[:600])
        self.assertGreater(self.entradas()[0].stat().st_size, 1 << 20)
        rc, out = self.exigir(d)
        self.assertEqual(rc, 0, out[-600:])

    def test_at003_dois_cpfs_de_mesmo_final(self):
        d = self.mantido(f"Titular {N1} e {GEMEO}")
        original = d.read_text(encoding="utf-8")
        d.write_text(original.replace(N1, "@").replace(GEMEO, N1).replace("@", GEMEO), encoding="utf-8")
        self.aceita(d)   # a ordem não importa
        for nome, de, para in (("o 1º trocado", N1, TERCEIRO), ("o 2º trocado", GEMEO, TERCEIRO),
                               ("um no lugar do outro", GEMEO, N1)):
            with self.subTest(nome):
                d.write_text(original.replace(de, para), encoding="utf-8")
                self.recusa_nos_tres(d, "outro número")
        d.write_text(original, encoding="utf-8")
        self.aceita(d)


class SemImpressao(Mantido):
    def test_at004_registro_sem_impressao_digital_pede_de_novo_e_a_linha_antiga_fica(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        antiga = self.reg.read_text(encoding="utf-8")
        shutil.rmtree(self.local)   # registro anterior a esta versão, outro computador ou arquivo perdido: o mesmo estado
        self.recusa_nos_tres(d, "neste computador")
        rc, out = self.manter(d, quando=DEPOIS)
        self.assertEqual(rc, 0, out)
        self.assertTrue(self.reg.read_text(encoding="utf-8").startswith(antiga.rstrip("\n")))
        self.assertIn(DEPOIS, self.aceita(d))

    def test_at004_relatorio_ja_revisado_passa_a_citar_a_decisao_nova(self):
        """O relatório cita a decisão tomada em outro computador: decidir de novo basta, sem revisor novo."""
        d = self.mantido(f"Dividendos do titular {N1}")
        pendente = self.rel.read_text(encoding="utf-8")
        self.assertEqual(self.registrar("A1", "aplicar")[0], 0)
        decidido = self.rel.read_text(encoding="utf-8")
        shutil.rmtree(self.local)
        self.assertEqual(self.irpf("aplicar", self.rel, d)[0], 1)   # sem decisão neste computador, nada passa
        for fase, texto, quando in (("revisor", pendente, DEPOIS), ("final", decidido, "2026-12-30T10:00Z")):
            with self.subTest(fase=fase):
                shutil.rmtree(self.local, ignore_errors=True)
                self.grava(texto)
                rc, out = self.manter(d, quando=quando)
                self.assertEqual(rc, 0, out)
                self.assertIn("agora cita esta", out)
                citacao = f"**CPF mantido:** 1 · {QUEM} · {QUANDO} ·"
                self.assertEqual(texto.count(citacao), 1)
                self.assertEqual(self.rel.read_text(encoding="utf-8"), texto.replace(citacao, citacao.replace(QUANDO, quando)))
                rc, out = self.confere(d, fase)
                self.assertEqual(rc, 0, out)
        rc, out = self.irpf("aplicar", self.rel, d)
        self.assertEqual(rc, 0, out)

    def test_at004_o_relatorio_nunca_cita_a_decisao_de_outro_numero(self):
        for nome, apaga in (("com o arquivo local antigo", False), ("sem ele", True)):
            with self.subTest(nome):
                shutil.rmtree(getattr(self, "p", self.local), ignore_errors=True)
                shutil.rmtree(self.local, ignore_errors=True)
                d = self.mantido(f"Dividendos do titular {N1}")
                antigo = self.rel.read_text(encoding="utf-8")
                if apaga:
                    shutil.rmtree(self.local)
                d.write_text(d.read_text(encoding="utf-8").replace(N1, GEMEO), encoding="utf-8")
                self.assertEqual(self.manter(d, quem="Outra Pessoa", quando=DEPOIS)[0], 0)
                self.assertIn(f"**CPF mantido:** 1 · Outra Pessoa · {DEPOIS} ·", self.rel.read_text(encoding="utf-8"))
                self.assertEqual(self.confere(d)[0], 0)
                self.grava(antigo)   # a citação antiga de volta, à mão
                rc, out = self.confere(d)
                self.assertEqual(rc, 1, out)
                self.assertIn("linha CPF mantido: esperado", out)

    def test_at004_manter_nao_mexe_em_relatorio_que_nao_precisa(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        bom = self.rel.read_text(encoding="utf-8")
        sem_linha = re.sub(r"(?m)^\*\*CPF mantido:.*\n", "", bom)
        self.assertNotEqual(sem_linha, bom)
        for i, (nome, texto) in enumerate((("a citação ainda vale", bom), ("sem a linha", sem_linha))):
            with self.subTest(nome):
                self.grava(texto)
                rc, out = self.manter(d, quando=f"2026-12-30T1{i}:00Z")
                self.assertEqual(rc, 0, out)
                self.assertNotIn("agora cita esta", out)
                self.assertEqual(self.rel.read_text(encoding="utf-8"), texto)

    @unittest.skipIf(*SEM_CHMOD)
    @unittest.skipIf(*SOU_ROOT)
    def test_at004_relatorio_que_nao_grava_e_dito_na_tela(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        antes = self.rel.read_text(encoding="utf-8")
        shutil.rmtree(self.local)
        self.rel.parent.chmod(0o500)
        try:
            rc, out = self.manter(d, quando=DEPOIS)
        finally:
            self.rel.parent.chmod(0o700)
        self.assertEqual(rc, 0, out)   # a decisão ficou gravada; falta o relatório
        self.assertIn("ainda cita a decisão anterior", out)
        self.assertEqual(self.rel.read_text(encoding="utf-8"), antes)
        self.assertEqual(self.manter(d, quando="2026-12-30T10:00Z")[0], 0)
        self.assertEqual(self.confere(d)[0], 0)

    def test_at004_os_textos_dizem_quando_a_pergunta_volta(self):
        textos = {nome: " ".join((SKILLS / nome).read_text(encoding="utf-8").replace("\n> ", "\n").split()) for nome in (
            "sdd-irpf-review/references/procedimento.md", "sdd-irpf-review/assets/IRPF_CPF_MANTIDO_TEMPLATE.md",
            "sdd-define/references/revisoes-automaticas.md")}
        for nome, t in textos.items():
            with self.subTest(nome):
                self.assertIn("outro computador", t)
                self.assertNotIn("a decisão antiga ainda vale", t)

    def falha_ao_manter(self, d: Path, env: dict | None = None) -> str:
        antes = arvore(self.p)
        rc, out, err = self.roda([PYTHON, "-B", IRPF, "manter-cpf", d, "--quem", QUEM,
                                  "--quando", QUANDO, "--motivo", "massa fictícia"], self.tmp, env)
        out += err
        self.assertNotIn("Traceback", out)
        self.assertEqual(rc, 1, out)
        self.assertIn("DECISÃO NÃO GRAVADA", out)
        self.assertIn("cpf-mantido", out)
        self.assertIn("nada foi gravado", out)
        self.assertIn("[CPF]", out)   # a outra saída: trocar o número
        self.assertEqual(arvore(self.p), antes)
        self.assertEqual(self.exigir(d, env)[0], 1)
        return out

    def test_at005_pasta_que_nao_serve_recusa_a_decisao(self):
        self.projeto()
        d = self.define(f"Titular {N1}")
        self.escreve(self.home, ".config/sdd", "um arquivo no lugar da pasta\n")
        self.falha_ao_manter(d)
        (self.home / ".config" / "sdd").unlink()
        self.local.parent.mkdir()
        self.escreve(self.local.parent, "cpf-mantido", "idem\n")
        self.falha_ao_manter(d)
        self.local.unlink()
        dentro = dict(self.env, XDG_CONFIG_HOME=str(self.p / "sdd"))   # a pasta pessoal dentro do projeto
        self.assertIn("dentro do projeto", self.falha_ao_manter(d, dentro))

    def test_at005_xdg_config_home_vale_se_for_caminho_absoluto(self):
        self.projeto()
        d = self.define(f"Titular {N1}")
        for valor, pasta in ((str(self.tmp / "xdg"), self.tmp / "xdg" / "sdd" / "cpf-mantido"), ("relativa", self.local)):
            with self.subTest(valor):
                env = dict(self.env, XDG_CONFIG_HOME=valor)
                rc, out, err = self.roda([PYTHON, "-B", IRPF, "manter-cpf", d, "--quem",
                                          QUEM, "--quando", QUANDO, "--motivo", "massa fictícia"], self.tmp, env)
                self.assertEqual(rc, 0, out + err)
                self.assertEqual(len(list(pasta.glob("*.json"))), 1)
                self.assertEqual(self.exigir(d, env)[0], 0)
        self.assertFalse((self.tmp / "relativa").exists())

    @unittest.skipIf(*SEM_SYMLINK)
    def test_at005_atalho_na_pasta_ou_no_arquivo_nao_vale(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        alvo = self.tmp / "fora"
        alvo.mkdir()
        arq = self.entradas()[0]
        shutil.move(str(arq), str(alvo / arq.name))
        arq.symlink_to(alvo / arq.name)
        self.recusa_nos_tres(d, "não se lê ou foi alterado")
        arq.unlink()
        for pasta in (self.local, self.local.parent):
            with self.subTest(pasta.name):
                shutil.rmtree(pasta)
                pasta.symlink_to(alvo, target_is_directory=True)
                self.assertEqual(self.exigir(d)[0], 1)
                self.reg.unlink()
                self.falha_ao_manter(d)
                self.assertEqual([f.name for f in alvo.iterdir()], [arq.name])
                pasta.unlink()
                pasta.mkdir()
                self.escreve(self.p, REGISTRO, "")

    @unittest.skipIf(*SEM_CHMOD)
    @unittest.skipIf(*SOU_ROOT)
    def test_at005_sem_permissao_nao_aceita_nem_quebra(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        arq = self.entradas()[0]
        arq.chmod(0)
        self.recusa_nos_tres(d, "não se lê ou foi alterado")
        arq.unlink()
        self.local.chmod(0o500)
        try:
            self.falha_ao_manter(d)
        finally:
            self.local.chmod(0o700)

    def lugar_ocupado(self) -> tuple:
        """O DEFINE sem decisão no registro e o caminho em que `falha_ao_manter` gravaria o arquivo local."""
        self.projeto()
        d = self.define(f"Titular {N1}")
        self.assertEqual(self.manter(d, motivo="massa fictícia")[0], 0)
        self.reg.unlink()
        return d, self.entradas()[0]

    def test_at005_manter_nao_passa_por_cima_de_arquivo_estragado(self):
        d, arq = self.lugar_ocupado()
        for conteudo in (b"{", b"[]", b"[" * 200_000, b"\xff\xfe"):
            with self.subTest(conteudo[:4]):
                arq.write_bytes(conteudo)
                self.assertIn(arq.name, self.falha_ao_manter(d))
                self.assertEqual(arq.read_bytes(), conteudo)
        arq.unlink()
        arq.mkdir()
        self.assertIn(arq.name, self.falha_ao_manter(d))

    @unittest.skipIf(*SEM_CHMOD)
    @unittest.skipIf(*SOU_ROOT)
    def test_at005_registro_que_nao_grava_devolve_o_arquivo_local_como_estava(self):
        d, arq = self.lugar_ocupado()
        antes, sdd = arq.read_bytes(), self.p / "sdd"
        for nome, havia in (("já havia decisão igual", True), ("não havia", False)):
            with self.subTest(nome):
                if not havia:
                    arq.unlink()
                sdd.chmod(0o500)
                try:
                    rc, out = self.manter(d, motivo="massa fictícia")
                finally:
                    sdd.chmod(0o700)
                self.assertEqual(rc, 1, out)
                self.assertIn("DECISÃO NÃO GRAVADA", out)
                self.assertEqual([f.read_bytes() for f in self.local.iterdir()], [antes] if havia else [])

    @unittest.skipIf(*SEM_SYMLINK)
    def test_at005_manter_nao_passa_por_cima_de_atalho(self):
        d, arq = self.lugar_ocupado()
        for alvo in (self.escreve(self.tmp, "fora.json", arq.read_text(encoding="utf-8")), self.tmp / "nao-existe.json"):
            with self.subTest(alvo.name):
                arq.unlink()
                arq.symlink_to(alvo)
                self.assertIn(arq.name, self.falha_ao_manter(d))
                self.assertTrue(arq.is_symlink())

    def test_at005_arquivo_corrompido_pede_a_decisao(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        arq = self.entradas()[0]
        bom = json.loads(arq.read_text(encoding="utf-8"))
        ruins = {"vazio": b"", "cortado": arq.read_bytes()[:40], "não é texto": b"\xff\xfe\x00\x01", "lista": b"[]",
                 "número": b"7", "aninhado": b"[" * 200_000}
        for campo, valores in (("formato", (99, None)), ("iteracoes", ("600000", None, True, 10 ** 12)),
                               ("sal", ("zz", 7, "", None)), ("codigos", (None, "x", [7], {}, []))):
            for v in valores:
                ruins[f"{campo}={v!r}"] = json.dumps(dict(bom, **{campo: v})).encode("utf-8")
            ruins[f"sem {campo}"] = json.dumps({k: v for k, v in bom.items() if k != campo}).encode("utf-8")
        for nome, conteudo in ruins.items():
            with self.subTest(nome):
                arq.write_bytes(conteudo)
                rc, out = self.exigir(d)
                self.assertEqual(rc, 1, out)
                self.assertIn("CPF SEM DECISÃO", out)
        arq.write_bytes(b"{")
        self.recusa_nos_tres(d, "não se lê ou foi alterado")
        rc, out = self.manter(d, quando=DEPOIS)   # e a decisão nova resolve
        self.assertEqual(rc, 0, out)
        self.aceita(d)


class NadaNoProjeto(Mantido):
    def test_at006_o_projeto_nao_guarda_o_numero_nem_codigo_dele(self):
        d = self.mantido(f"Titular {N1}")
        rc, out = self.manter(d, quando=DEPOIS)   # a mesma pessoa, o mesmo CPF, outra decisão
        self.assertEqual(rc, 0, out)
        self.sem_o_numero(out, fora=(d,))
        dados = [json.loads(f.read_text(encoding="utf-8")) for f in self.entradas()]
        self.assertEqual(len(dados), 2)
        self.assertNotEqual(dados[0]["sal"], dados[1]["sal"])
        self.assertFalse(set(dados[0]["codigos"]) & set(dados[1]["codigos"]))
        segredos = [x for dado in dados for x in [dado["sal"], *dado["codigos"]]]
        a, b, c, dd = partes(N1)
        segredos += [getattr(hashlib, h)(t.encode()).hexdigest() for h in ("md5", "sha1", "sha256")
                     for t in (N1, f"{a}.{b}.{c}-{dd}")]
        for f in self.p.rglob("*"):
            if f.is_file():
                t = f.read_text(encoding="utf-8", errors="replace")
                for s in segredos:
                    self.assertNotIn(s[:16], t, f)
        for f in self.entradas():
            self.assertNotIn(N1, re.sub(r"\D", "", f.name) + f.read_text(encoding="utf-8"))
        self.assertNotIn(self.p, self.local.parents)

    @unittest.skipIf(*SEM_CHMOD)
    def test_at006_so_o_dono_le_o_arquivo_local(self):
        self.mantido(f"Titular {N1}")
        modo = lambda p: stat.S_IMODE(p.stat().st_mode)
        self.assertEqual([modo(f) for f in self.entradas()], [0o600])
        self.assertEqual(modo(self.local), 0o700)


class NaoRegressao(Mantido):
    def test_at007_outro_final_repetido_a_mais_e_linha_incompleta(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        original = d.read_text(encoding="utf-8")
        for nome, texto in (("outro final", original.replace(N1, N2)), ("repetido a mais", original + f"\n{N1}\n"),
                            ("um a mais", original + f"\n{N2}\n")):
            with self.subTest(nome):
                d.write_text(texto, encoding="utf-8")
                rc, out = self.exigir(d)
                self.assertEqual(rc, 1, out)
                self.assertIn("não cobre todos os números de agora", out)
        d.write_text(original, encoding="utf-8")
        linha = self.reg.read_text(encoding="utf-8")
        for campo, valor in (("quem", QUEM), ("motivo", "massa de teste fictícia"), ("quando", QUANDO)):
            with self.subTest(campo):
                self.reg.write_text(linha.replace(f"| {valor} |", "| — |"), encoding="utf-8")
                rc, out = self.exigir(d)
                self.assertEqual(rc, 1, out)
                self.assertIn(f"falta {campo}", out)

    def test_at007_mesmas_colunas_mesma_linha_e_motores_iguais(self):
        self.mantido(f"Dividendos do titular {N1}")
        self.assertIn(f"| Quando (UTC) | DEFINE | Números | Quem | Motivo |\n|---|---|---|---|---|\n| {QUANDO} | "
                      f"sdd/features/DEFINE_X.md | 1: {mascara(N1)} | {QUEM} | massa de teste fictícia |\n",
                      self.reg.read_text(encoding="utf-8"))
        self.assertIn(f"**CPF mantido:** 1 · {QUEM} · {QUANDO} · massa de teste fictícia\n",
                      self.rel.read_text(encoding="utf-8"))
        for s in ("nbc", "rtc", "irpf"):
            self.assertEqual((SKILLS / f"sdd-{s}-review" / "scripts" / "motor_revisao.py").read_bytes(),
                             FONTE.read_bytes(), s)

    def test_at007_define_sem_cpf_nao_cria_arquivo_local(self):
        self.projeto()
        d = self.define("Dividendos do titular [CPF]")
        self.assertEqual(self.exigir(d)[0], 0)
        self.assertEqual(self.foto(d)[0], 0)
        self.assertFalse((self.home / ".config").exists())


class LinhaDoRegistro(Mantido):
    def test_at011_linha_apagada_ou_trocada_pede_a_decisao(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        certo = self.reg.read_text(encoding="utf-8")
        linha = next(x for x in certo.splitlines(keepends=True) if QUANDO in x)
        casos = {"apagada": certo.replace(linha, ""), "quem": certo.replace(QUEM, "Outra Pessoa"),
                 "quando": certo.replace(QUANDO, DEPOIS), "motivo": certo.replace("massa de teste", "cliente de teste")}
        for nome, texto in casos.items():
            with self.subTest(nome):
                self.assertNotEqual(texto, certo)
                self.reg.write_text(texto, encoding="utf-8")
                self.recusa_nos_tres(d, *(() if nome == "apagada" else ("neste computador",)))
        self.assertEqual(len(self.entradas()), 1)   # a impressão digital continuava no computador
        self.reg.write_text(certo, encoding="utf-8")
        self.aceita(d)

    def test_at011_decisao_nova_nao_mexe_nas_anteriores(self):
        d = self.mantido(f"Dividendos do titular {N1}")
        antes = self.reg.read_text(encoding="utf-8")
        d.write_text(d.read_text(encoding="utf-8").replace(N1, GEMEO), encoding="utf-8")
        rc, out = self.manter(d, motivo="segundo motivo", quando=DEPOIS)
        self.assertEqual(rc, 0, out)
        depois = self.reg.read_text(encoding="utf-8")
        self.assertEqual([x for x in depois.splitlines() if DEPOIS not in x], antes.splitlines())
        self.aceita(d)
        d.write_text(d.read_text(encoding="utf-8").replace(GEMEO, N1), encoding="utf-8")
        self.assertIn(QUANDO, self.aceita(d))   # a decisão antiga continua valendo para o número dela


class ContaLenta(Mantido):
    def test_at012_pbkdf2_com_as_repeticoes_gravadas_e_aviso_na_tela(self):
        self.projeto()
        d = self.define(f"Titular {N1}")
        rc, out = self.manter(d)
        self.assertEqual(rc, 0, out)
        self.assertIn(str(self.local), out)
        self.assertRegex(out, r"apagá-lo é seguro: só faz a pergunta voltar")
        arq = self.entradas()[0]
        dado = json.loads(arq.read_text(encoding="utf-8"))
        self.assertGreaterEqual(dado["iteracoes"], MINIMO)
        conta = lambda n: hashlib.pbkdf2_hmac("sha256", N1.encode(), bytes.fromhex(dado["sal"]), n).hex()
        self.assertEqual(dado["codigos"], [conta(dado["iteracoes"])])
        self.aceita(d)
        for n in (1, MINIMO - 1):
            with self.subTest(repeticoes=n):
                arq.write_text(json.dumps(dict(dado, iteracoes=n, codigos=[conta(n)])), encoding="utf-8")
                rc, out = self.exigir(d)
                self.assertEqual(rc, 1, out)
                self.assertIn("não se lê ou foi alterado", out)


# ── o gate com texto grande ──────────────────────────────────────────────────────────────────────────────────

class GateTextoGrande(vg.VerifyGate):
    """Cada caso roda com a saída pequena e com a grande: o resultado tem de ser o mesmo."""

    def test_at008_marcador_de_revisao_com_texto_grande_mostra_a_orientacao(self):
        abre = "[NEEDS " + "CLARIFICATION: "
        outras = "".join(f"{abre}dúvida {i} sobre um ponto do texto do documento?]\n\n" for i in range(5000))
        self.assertGreater(len(outras), 300_000)
        for nome, marcador, orientacao in (
                ("revisão", "revisão NBC não rodou — tentativa 1 de 2", "rode só o passo 14 do sdd-define sobre"),
                ("governança", "governança não rodou", 'o marcador "governança não rodou" na linha')):
            for tamanho, resto in (("pequeno", ""), ("grande", outras)):
                with self.subTest(marcador=nome, tamanho=tamanho):
                    rc, out = self.gate(vg.define(corpo=f"{abre}{marcador}]\n\n{resto}"))
                    self.assertEqual(rc, 5, out[:600])
                    self.assertTrue(orientacao in out, f"sem {orientacao!r}: …{out[-600:]}")

    def test_at009_sinal_no_comeco_de_saida_grande(self):
        for nome, sinal, fim, kind, passa, esperado, frase in (
                ("vermelho declarado com código 0", "RESULTADO: VERMELHO", 0, "test", "exit 0", 2, "declarou VERMELHO"),
                ("contains satisfeito", "tudo certo aqui", 0, "test", "contains: tudo certo aqui", 0, "GATE VERDE"),
                ("inconclusivo declarado", "RESULTADO: INCONCLUSIVO", 3, "test", "exit 0", 3, "declarou INCONCLUSIVO"),
                ("403 em smoke", "HTTP 403 Forbidden", 1, "smoke", "exit 0", 3, "smoke recebeu 403"),
                ("403 esperado", "HTTP 403 Forbidden", 0, "smoke", "contains: 403", 0, "GATE VERDE"),
                ("ferramenta ausente", "bash: jq: command not found", 1, "test", "exit 0", 3, "ferramenta ausente"),
                ("ruído e vermelho", "bash: jq: command not found\nGATE VERMELHO", 1, "test", "exit 0", 2,
                 "declarou VERMELHO"),
                ("vermelho e código 127", "RESULTADO: VERMELHO\nbash: jq: command not found", 127, "test", "exit 0", 2,
                 "declarou VERMELHO"),
                ("só o código 127", "nada", 127, "test", "exit 0", 3, "ferramenta ausente")):
            for tamanho, resto in (("pequena", ""), ("grande", ENCHIMENTO)):
                with self.subTest(nome, saida=tamanho):
                    self.escreve(self.r, "saida.txt", sinal + "\n" + resto)
                    rc, out = self.gate(vg.define(kind=kind, cmd=f"cat saida.txt; exit {fim}", pass_when=passa))
                    self.assertEqual(rc, esperado, out[-600:])
                    self.assertTrue(frase in out, f"sem {frase!r}: …{out[-600:]}")

    def test_at009_nenhuma_busca_que_fecha_o_pipe_antes(self):
        for s in ("verify-gate.sh", "gate-baseline.sh"):
            codigo = "\n".join(x for x in (RAIZ / "sdd" / "bin" / s).read_text(encoding="utf-8").splitlines()
                               if not x.lstrip().startswith("#"))
            self.assertNotRegex(codigo, r"\|\s*grep -[a-zA-Z]*q", s)


class BaselineTextoGrande(gb.GateBaseline):
    def test_at010_falha_no_comeco_de_saida_grande_prova_dentes(self):
        encher = "head -c 340000 /dev/zero | tr '\\0' x | fold -w 80\n"
        for nome, sinal, resto, esperado, frase in (
                ("pequena", "FAILED (failures=1)", "", 0, "RESULTADO: VERDE"),
                ("grande", "FAILED (failures=1)", encher, 0, "RESULTADO: VERDE"),
                ("grande sem sinal", "FAILED (errors=1)", encher, 3, "INCONCLUSIVO")):
            with self.subTest(saida=nome):
                self.escreve(self.r, "checa.sh", f"grep -q novo app.txt && exit 0\necho '{sinal}'\n{resto}exit 1\n")
                rc, out = self.roda_gate("bash checa.sh", "--sobrepor", "checa.sh")
                self.assertEqual(rc, esperado, out[-600:])
                self.assertIn(frase, out)


# as classes-mãe dos dois testes do gate trazem os testes delas: aqui rodam só os desta frente
for _classe, _mae in ((GateTextoGrande, vg.VerifyGate), (BaselineTextoGrande, gb.GateBaseline)):
    for _nome in dir(_mae):
        if _nome.startswith("test_"):
            setattr(_classe, _nome, None)


def load_tests(loader, _testes, _padrao):
    """Só as classes deste arquivo: as importadas (e as abstratas) não rodam duas vezes."""
    s = unittest.TestSuite()
    for c in (OutroNumero, SemImpressao, NadaNoProjeto, NaoRegressao, LinhaDoRegistro, ContaLenta, GateTextoGrande,
              BaselineTextoGrande):
        s.addTests(loader.loadTestsFromTestCase(c))
    return s


if __name__ == "__main__":
    unittest.main()
