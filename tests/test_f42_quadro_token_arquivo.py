"""F42: o token do quadro num arquivo do usuário e o publicador sem falha silenciosa.

AT-001 a AT-010 do DEFINE_F42_QUADRO_TOKEN_ARQUIVO. O token de teste é montado em pedaços (LM-020, LM-054) e nenhum
teste grava o valor em evidência: o comando falso só escreve `igual` ou `diferente`.
"""
from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, SEM_CHMOD, SEM_PTY, SEM_SYMLINK, SOU_ROOT, WINDOWS
import test_f33_roadmap

TOKEN_SH = str(RAIZ / "sdd" / "bin" / "quadro-token.sh")
PUBLICAR = str(RAIZ / "sdd" / "bin" / "roadmap-publicar.sh")
SKILLS = RAIZ / ".agents" / "skills"
TOKEN = "tq" + "_" + "Ab3" + "9xZ" + "7" * 6 + "Kk2"   # montado em pedaços: nunca literal no repositório


def ler(p: Path) -> str:
    return Path(p).read_text(encoding="utf-8")


class Base(test_f33_roadmap.Base):
    def setUp(self):
        super().setUp()
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n")
        self.cfg = self.tmp / "cfg"
        self.env = dict(self.env, XDG_CONFIG_HOME=str(self.cfg))

    def pasta(self) -> Path:
        return self.cfg / "sdd" / "quadro"

    def guarda(self, nome: str, valor: str, modo: int = 0o600) -> Path:
        p = self.pasta()
        p.mkdir(parents=True, exist_ok=True)
        if not WINDOWS:
            os.chmod(str(self.cfg / "sdd"), 0o700)   # como o guardar deixa (revisão R1, rodada 4)
            os.chmod(str(p), 0o700)
        f = p / nome
        f.write_bytes((valor + "\n").encode("utf-8"))
        if not WINDOWS:
            os.chmod(str(f), modo)
        return f

    def slot(self, cmd: str | None, token: str | None = None) -> None:
        texto = "project:\n  default_branch: main\n"
        if cmd is not None or token is not None:
            texto += "roadmap:\n"
            if cmd is not None:
                texto += "  publicar_cmd: %s\n" % cmd
            if token is not None:
                texto += "  publicar_token: %s\n" % token
        self.escreve(self.r, "sdd/config.yaml", texto)

    def compara(self) -> tuple[str, str]:
        """Um comando que diz se o $SDD_QUADRO_TOKEN chegou igual ao esperado, sem nunca escrever o valor."""
        esperado = self.tmp / "esperado"
        esperado.write_text(TOKEN, encoding="utf-8")
        saida = (self.tmp / "veredito").as_posix()
        script = self.tmp / "compara.sh"
        script.write_text(
            '#!/bin/bash\ncat >/dev/null\nif [ "${SDD_QUADRO_TOKEN-}" = "$(cat \'%s\')" ]; then echo igual > \'%s\';'
            ' else echo diferente > \'%s\'; fi\n' % (esperado.as_posix(), saida, saida), encoding="utf-8")
        return "\"bash '%s'\"" % script.as_posix(), saida

    def publica(self, env: dict | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, PUBLICAR], self.r, env)
        return rc, out + err

    def avisos(self, out: str) -> list[str]:
        return [l for l in out.splitlines() if "AVISO" in l]


# ======================================================================================================================
@unittest.skipIf(*SEM_PTY)
class AT001_Guardar(Base):
    def roda_pty(self, args: list[str], entrada: bytes | None) -> tuple[int, str]:
        import pty
        pid, fd = pty.fork()
        if pid == 0:
            os.chdir(str(self.tmp))
            os.execve(BASH, [BASH, TOKEN_SH] + args, self.env)
        saida, enviado = b"", False
        while True:
            try:
                d = os.read(fd, 1024)
            except OSError:
                break
            if not d:
                break
            saida += d
            if entrada is not None and not enviado and b"cole o token" in saida.lower():   # só no pedido: o eco do tty não conta
                os.write(fd, entrada)
                enviado = True
        _, st = os.waitpid(pid, 0)
        return os.WEXITSTATUS(st), saida.decode("utf-8", "replace")

    def test_at001_grava_sem_eco_com_permissao_600_e_confere(self):
        rc, out = self.roda_pty(["guardar", "meu-projeto"], TOKEN.encode() + b"\n")
        self.assertEqual(rc, 0, out)
        self.assertNotIn(TOKEN, out)
        f = self.pasta() / "meu-projeto"
        self.assertEqual(f.read_bytes().decode("utf-8").rstrip("\n"), TOKEN)
        self.assertEqual(stat.S_IMODE(os.stat(str(f)).st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(os.stat(str(self.pasta())).st_mode), 0o700)
        rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", "meu-projeto"], self.tmp)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("guardado", out)
        self.assertNotIn(TOKEN, out + err)
        rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", "outro"], self.tmp)
        self.assertEqual(rc, 1, out + err)
        print("AT-001 guardar e conferir (PASS 9 · FAIL 0)")

    def test_at001_troca_o_token_antigo(self):
        self.guarda("p1", "antigo-1234")
        rc, out = self.roda_pty(["guardar", "p1"], TOKEN.encode() + b"\n")
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(self.pasta() / "p1").rstrip("\n"), TOKEN)
        print("AT-001 troca (PASS 2 · FAIL 0)")

    def test_at002_valor_vazio_ou_com_espaco_nao_grava(self):
        ok = 0
        for nome, entrada in (("vazio", b"\n"), ("espaço", b"abc def\n"), ("aspas", b"abc'def\n")):
            with self.subTest(caso=nome):
                rc, out = self.roda_pty(["guardar", "p2"], entrada)
                self.assertEqual(rc, 1, out)
                self.assertFalse((self.pasta() / "p2").exists())
                ok += 1
        print("AT-002 valor inválido (PASS %d · FAIL %d)" % (ok, 3 - ok))


class AT002_Recusas(Base):
    def test_at002_sem_tty_nao_grava(self):
        rc, out, err = self.roda([BASH, TOKEN_SH, "guardar", "p3"], self.tmp)
        self.assertEqual(rc, 64, out + err)
        self.assertFalse((self.pasta() / "p3").exists())
        self.assertIn("terminal", out + err)
        print("AT-002 sem tty (PASS 3 · FAIL 0)")

    def test_at002_nome_invalido_e_uso(self):
        ok = 0
        for args in (["guardar", "../fora"], ["guardar", "Maiusculo"], ["guardar", ""], ["guardar"], ["apagar", "x"],
                     ["conferir", "a/b"], []):
            with self.subTest(args=args):
                rc, out, err = self.roda([BASH, TOKEN_SH] + args, self.tmp)
                self.assertEqual(rc, 64, out + err)
                ok += 1
        self.assertFalse((self.cfg / "fora").exists())
        print("AT-002 nome e uso (PASS %d · FAIL %d)" % (ok + 1, 7 - ok))

    @unittest.skipIf(*SEM_SYMLINK)
    @unittest.skipIf(*SEM_PTY)
    def test_at002_link_simbolico_nao_grava(self):
        alvo = self.tmp / "alvo"
        alvo.write_text("nada\n", encoding="utf-8")
        self.pasta().mkdir(parents=True)
        os.symlink(str(alvo), str(self.pasta() / "p4"))
        rc, out = AT001_Guardar.roda_pty(self, ["guardar", "p4"], TOKEN.encode() + b"\n")
        self.assertEqual(rc, 64, out)
        self.assertEqual(ler(alvo), "nada\n")
        print("AT-002 link (PASS 2 · FAIL 0)")

    def test_at002_help(self):
        rc, out, err = self.roda([BASH, TOKEN_SH, "-h"], self.tmp)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("guardar", out)
        print("AT-002 ajuda (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT003_Entrega(Base):
    def test_at003_o_comando_recebe_o_token_e_a_saida_nao_o_mostra(self):
        self.guarda("p5", TOKEN)
        cmd, veredito = self.compara()
        self.slot(cmd, '"p5"')
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(Path(veredito)).strip(), "igual")
        self.assertNotIn(TOKEN, out)
        self.assertIn("publicado", out)
        print("AT-003 entrega (PASS 4 · FAIL 0)")

    def test_at003_crlf_no_fim_sai(self):
        f = self.guarda("p6", TOKEN)
        f.write_bytes((TOKEN + "\r\n").encode("utf-8"))
        cmd, veredito = self.compara()
        self.slot(cmd, "p6")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(Path(veredito)).strip(), "igual")
        print("AT-003 crlf (PASS 2 · FAIL 0)")

    def test_at003_sem_xdg_usa_o_home(self):
        env = {k: v for k, v in self.env.items() if k != "XDG_CONFIG_HOME"}
        p = self.home / ".config" / "sdd" / "quadro"
        p.mkdir(parents=True)
        (p / "p7").write_bytes((TOKEN + "\n").encode("utf-8"))
        if not WINDOWS:
            os.chmod(str(p.parent), 0o700)   # a pasta sdd aberta também (revisão R1, rodada 4)
            os.chmod(str(p), 0o700)   # a pasta aberta também é recusada (revisão N3)
            os.chmod(str(p / "p7"), 0o600)
        cmd, veredito = self.compara()
        self.slot(cmd, "p7")
        rc, out = self.publica(env)
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(Path(veredito)).strip(), "igual")
        print("AT-003 HOME (PASS 2 · FAIL 0)")


class AT004_Ausente(Base):
    def test_at004_sem_arquivo_nao_roda_e_diz_o_conserto(self):
        marca = (self.tmp / "rodou").as_posix()
        ok = 0
        for nome, prepara in (("ausente", None), ("vazio", "")):
            with self.subTest(caso=nome):
                if prepara is not None:
                    self.guarda("p8", prepara)
                self.slot('"touch \'%s\'"' % marca, "p8")
                rc, out = self.publica()
                self.assertEqual(rc, 20, out)
                self.assertFalse(os.path.exists(marca))
                self.assertEqual(len(self.avisos(out)), 1, out)
                self.assertIn("não está guardado", out)
                self.assertIn("quadro-token.sh guardar <apelido>", out)   # o nome não é ecoado (revisão N2, rodada 5)
                ok += 1
        print("AT-004 ausente (PASS %d · FAIL %d)" % (ok, 2 - ok))


@unittest.skipIf(*SEM_CHMOD)
class AT005_Permissao(Base):
    def test_at005_arquivo_aberto_nao_roda(self):
        marca = (self.tmp / "rodou").as_posix()
        ok = 0
        for modo in (0o644, 0o640, 0o604):
            with self.subTest(modo=oct(modo)):
                f = self.guarda("p9", TOKEN, modo)
                self.slot('"touch \'%s\'"' % marca, "p9")
                rc, out = self.publica()
                self.assertEqual(rc, 20, out)
                self.assertFalse(os.path.exists(marca))
                self.assertIn("chmod 600", out)
                self.assertIn(str(f.parent / "<apelido>"), out)   # o nome não é ecoado (revisão N2, rodada 5)
                self.assertNotIn(TOKEN, out)
                ok += 1
        print("AT-005 permissão (PASS %d · FAIL %d)" % (ok, 3 - ok))

    @unittest.skipIf(*SEM_SYMLINK)
    def test_at005_link_simbolico_nao_roda(self):
        marca = (self.tmp / "rodou").as_posix()
        alvo = self.tmp / "alvo"
        alvo.write_text(TOKEN + "\n", encoding="utf-8")
        os.chmod(str(alvo), 0o600)
        self.pasta().mkdir(parents=True)
        os.chmod(str(self.cfg / "sdd"), 0o700)
        os.chmod(str(self.pasta()), 0o700)   # as pastas fechadas: o que se testa é o atalho no arquivo
        os.symlink(str(alvo), str(self.pasta() / "p10"))
        self.slot('"touch \'%s\'"' % marca, "p10")
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertFalse(os.path.exists(marca))
        self.assertIn("atalho", out)
        print("AT-005 link (PASS 3 · FAIL 0)")

    @unittest.skipIf(*SEM_PTY)
    def test_at005_conferir_acusa_permissao_aberta(self):
        self.guarda("p11", TOKEN, 0o644)
        rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", "p11"], self.tmp)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("chmod 600", out + err)
        print("AT-005 conferir (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT006_GitConfig(Base):
    def test_at006_slot_do_git_config_quando_o_arquivo_nao_tem(self):
        self.guarda("p12", TOKEN)
        cmd, veredito = self.compara()
        self.slot(None)
        self.git(self.r, "config", "--local", "sdd.quadro-publicar-cmd", cmd.strip('"'))
        self.git(self.r, "config", "--local", "sdd.quadro-token", "p12")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(Path(veredito)).strip(), "igual")
        print("AT-006 git config (PASS 2 · FAIL 0)")

    def test_at006_o_arquivo_vence(self):
        marca = (self.tmp / "do-arquivo").as_posix()
        outra = (self.tmp / "do-git").as_posix()
        self.slot('"touch \'%s\'"' % marca)
        self.git(self.r, "config", "--local", "sdd.quadro-publicar-cmd", "touch '%s'" % outra)
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertTrue(os.path.exists(marca))
        self.assertFalse(os.path.exists(outra))
        print("AT-006 o arquivo vence (PASS 3 · FAIL 0)")

    def test_at006_numa_worktree_tambem(self):
        self.guarda("p13", TOKEN)
        cmd, veredito = self.compara()
        self.git(self.r, "config", "--local", "sdd.quadro-publicar-cmd", cmd.strip('"'))
        self.git(self.r, "config", "--local", "sdd.quadro-token", "p13")
        w = self.tmp / "frente"
        self.git(self.r, "worktree", "add", "-q", "-b", "frente", str(w))
        rc, out, err = self.roda([BASH, PUBLICAR], w)
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(ler(Path(veredito)).strip(), "igual")
        print("AT-006 worktree (PASS 2 · FAIL 0)")


class AT007_FilaVelha(Base):
    def test_at007_roadmap_saiu_2_diz_atualizar(self):
        marca = (self.tmp / "rodou").as_posix()
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n- chave_do_futuro: x\n")
        self.slot('"touch \'%s\'"' % marca)
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertFalse(os.path.exists(marca))
        self.assertEqual(len(self.avisos(out)), 1, out)
        self.assertIn("mais velho", out)
        self.assertIn("roadmap.sh lint", out)
        self.assertIn("upgrade", out)
        print("AT-007 fila mais nova (PASS 6 · FAIL 0)")


class AT008_Recusa(Base):
    def test_at008_exit_22_diz_que_a_plataforma_recusou(self):
        self.slot('"exit 22"', None)
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertIn("saiu 22", out)
        self.assertIn("recusou", out)
        self.assertEqual(len(self.avisos(out)), 1, out)
        print("AT-008 recusa (PASS 4 · FAIL 0)")

    def test_at008_outro_exit_continua_generico(self):
        self.slot('"exit 3"')
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertIn("saiu 3", out)
        self.assertNotIn("recusou", out)
        print("AT-008 outro exit (PASS 3 · FAIL 0)")


class AT009_JeitoAntigo(Base):
    def test_at009_variavel_de_ambiente_continua(self):
        esperado = self.tmp / "esperado"
        esperado.write_text(TOKEN, encoding="utf-8")
        veredito = (self.tmp / "veredito").as_posix()
        self.slot('"cat >/dev/null; [ \\"$MEU_TOKEN\\" = \\"$(cat \'%s\')\\" ] && echo igual > \'%s\'"'
                  % (esperado.as_posix(), veredito))
        rc, out = self.publica(dict(self.env, MEU_TOKEN=TOKEN))
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(Path(veredito)).strip(), "igual")
        self.assertNotIn(TOKEN, out)
        print("AT-009 variável de ambiente (PASS 3 · FAIL 0)")

    def test_at009_sem_slot_de_token_o_ambiente_nao_ganha_a_variavel(self):
        veredito = (self.tmp / "veredito").as_posix()
        self.slot('"cat >/dev/null; echo ${SDD_QUADRO_TOKEN-AUSENTE} > \'%s\'"' % veredito)
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(Path(veredito)).strip(), "AUSENTE")
        print("AT-009 sem token (PASS 2 · FAIL 0)")

    def test_at009_sem_slot_continua_pulado_em_silencio(self):
        self.slot(None)
        rc, out = self.publica()
        self.assertEqual(rc, 11, out)
        self.assertEqual([l for l in out.splitlines() if l.strip()], ["RESULTADO: PULADO"], out)
        print("AT-009 pulado (PASS 2 · FAIL 0)")


# ======================================================================================================================
LIGADAS = ("sdd-new-session", "sdd-release", "sdd-handoff")


class AT010_Textos(unittest.TestCase):
    def test_at010_skills_repetem_o_aviso_no_resumo_final(self):
        ok = 0
        for s in LIGADAS:
            with self.subTest(skill=s):
                texto = ler(SKILLS / s / "SKILL.md")
                i = texto.find("roadmap-publicar.sh")
                self.assertGreater(i, 0, s)
                self.assertRegex(texto[i: i + 500], r"repetida\s+no\s+resumo\s+final")
                ok += 1
        for t in ("sdd-new-session.md", "sdd-handoff.md"):
            with self.subTest(troca=t):
                texto = ler(RAIZ / "scripts" / "starter" / "trocas" / t)
                if "roadmap-publicar.sh" in texto:
                    self.assertRegex(texto, r"repetida\s+no\s+resumo\s+final")
                ok += 1
        print("AT-010 skills (PASS %d · FAIL %d)" % (ok, 5 - ok))

    def test_at010_docs_e_config(self):
        ok = 0
        for d in ("docs/fronts-queue.md", "docs/pt-BR/fronts-queue.md"):
            with self.subTest(doc=d):
                texto = ler(RAIZ / d)
                for termo in ("quadro-token.sh guardar", "publicar_token", "SDD_QUADRO_TOKEN", "sdd.quadro-publicar-cmd",
                              "sdd.quadro-token", "chmod 600"):
                    self.assertIn(termo, texto, d)
                ok += 1
        cfg = ler(RAIZ / "sdd" / "config.example.yaml")
        self.assertRegex(cfg, r"(?m)^  publicar_token: \"\"$")
        cli = ler(RAIZ / "docs" / "cli-conventions.md")
        self.assertIn("quadro-token.sh", cli)
        self.assertIn("sdd/bin/quadro-token.sh", ler(RAIZ / "MANIFEST.txt"))
        print("AT-010 docs (PASS %d · FAIL 0)" % (ok + 3))

    def test_at010_o_script_novo_e_executavel_e_bash32(self):
        texto = ler(RAIZ / "sdd" / "bin" / "quadro-token.sh")
        self.assertTrue(texto.startswith("#!/usr/bin/env bash"))
        self.assertNotRegex(texto, r"declare -A|\$\{[a-zA-Z_]+,,\}|mapfile|readarray")
        print("AT-010 script (PASS 2 · FAIL 0)")


# ======================================================================================================================
# Revisão do código, rodada 1 (EXTERNAL_REVIEW_20261203-210819): R1 e R2 do codex, N1 e N3 do auditor
@unittest.skipIf(*SEM_PTY)
@unittest.skipIf(*SEM_CHMOD)
class Revisao1(Base):
    def chmod_falso(self) -> dict:
        """Um chmod que falha sem mexer em nada: o que acontece quando a pasta é de outro usuário."""
        b = self.tmp / "bin-falso"
        b.mkdir()
        f = b / "chmod"
        f.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        os.chmod(str(f), 0o755)
        return dict(self.env, PATH="%s:%s" % (b, self.env.get("PATH", "")))

    def test_r1_pasta_que_continua_aberta_nao_grava(self):
        self.pasta().mkdir(parents=True)
        os.chmod(str(self.cfg / "sdd"), 0o700)
        os.chmod(str(self.pasta()), 0o777)
        self.env = self.chmod_falso()
        rc, out = AT001_Guardar.roda_pty(self, ["guardar", "r1"], TOKEN.encode() + b"\n")
        self.assertEqual(rc, 1, out)
        self.assertFalse((self.pasta() / "r1").exists())
        self.assertIn("chmod 700", out)
        self.assertNotIn(TOKEN, out)
        print("R1 pasta aberta (PASS 4 · FAIL 0)")

    def test_r2_pasta_com_o_nome_do_token_nao_grava(self):
        (self.pasta() / "r2").mkdir(parents=True)
        rc, out = AT001_Guardar.roda_pty(self, ["guardar", "r2"], TOKEN.encode() + b"\n")
        self.assertEqual(rc, 1, out)
        self.assertEqual(list((self.pasta() / "r2").iterdir()), [])
        print("R2 pasta no lugar do arquivo (PASS 2 · FAIL 0)")

    @unittest.skipIf(*SEM_SYMLINK)
    def test_n1_pasta_atalho_na_leitura_nao_roda(self):
        marca = (self.tmp / "rodou").as_posix()
        outra = self.tmp / "outra"
        outra.mkdir()
        os.chmod(str(outra), 0o700)
        (outra / "n1").write_text(TOKEN + "\n", encoding="utf-8")
        os.chmod(str(outra / "n1"), 0o600)
        (self.cfg / "sdd").mkdir(parents=True)
        os.symlink(str(outra), str(self.pasta()))
        self.slot('"touch \'%s\'"' % marca, "n1")
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertFalse(os.path.exists(marca))
        self.assertIn("atalho", out)
        print("N1 pasta atalho (PASS 3 · FAIL 0)")

    def test_n3_pasta_aberta_na_leitura_e_no_conferir(self):
        marca = (self.tmp / "rodou").as_posix()
        self.guarda("n3", TOKEN)
        os.chmod(str(self.pasta()), 0o755)
        self.slot('"touch \'%s\'"' % marca, "n3")
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertFalse(os.path.exists(marca))
        self.assertIn("chmod 700", out)
        rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", "n3"], self.tmp)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("chmod 700", out + err)
        print("N3 pasta aberta (PASS 5 · FAIL 0)")


@unittest.skipIf(*SEM_SYMLINK)
@unittest.skipIf(*SEM_CHMOD)
class Revisao2(Base):
    def test_r2_conferir_com_a_pasta_atalho_diz_atalho(self):
        outra = self.tmp / "outra"
        outra.mkdir()
        os.chmod(str(outra), 0o700)
        (outra / "r2").write_text(TOKEN + "\n", encoding="utf-8")
        os.chmod(str(outra / "r2"), 0o600)
        (self.cfg / "sdd").mkdir(parents=True)
        os.chmod(str(self.cfg / "sdd"), 0o700)
        os.symlink(str(outra), str(self.pasta()))
        rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", "r2"], self.tmp)
        self.assertEqual(rc, 1, out + err)
        self.assertIn("atalho", out + err)
        self.assertNotIn("chmod 700", out + err)
        print("R2 conferir com pasta atalho (PASS 3 · FAIL 0)")


    @unittest.skipIf(*SEM_PTY)
    def test_n3_guardar_recusa_a_pasta_atalho(self):
        outra = self.tmp / "outra-g"
        outra.mkdir()
        (self.cfg / "sdd").mkdir(parents=True)
        os.symlink(str(outra), str(self.pasta()))
        rc, out = AT001_Guardar.roda_pty(self, ["guardar", "n3g"], TOKEN.encode() + b"\n")
        self.assertEqual(rc, 64, out)
        self.assertEqual(list(outra.iterdir()), [])
        self.assertNotIn(TOKEN, out)
        print("N3 guardar com pasta atalho (PASS 3 · FAIL 0)")


# Revisão do código, rodada 4 (EXTERNAL_REVIEW_20261203-212749): R1, R2 e R3 do codex, R1 do claude, N1 do auditor
@unittest.skipIf(*SEM_CHMOD)
class Revisao4(Base):
    def test_r1_pasta_sdd_aberta_na_leitura_e_no_conferir(self):
        marca = (self.tmp / "rodou").as_posix()
        self.guarda("r1", TOKEN)
        os.chmod(str(self.cfg / "sdd"), 0o777)
        self.slot('"touch \'%s\'"' % marca, "r1")
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertFalse(os.path.exists(marca))
        self.assertIn("chmod 700", out)
        rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", "r1"], self.tmp)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("chmod 700 %s" % (self.cfg / "sdd"), out + err)
        print("R1 pasta sdd aberta (PASS 5 · FAIL 0)")

    @unittest.skipUnless(hasattr(os, "mkfifo"), "sem mkfifo")
    def test_r2_fifo_no_lugar_do_token_nao_trava(self):
        marca = (self.tmp / "rodou").as_posix()
        self.guarda("outro", TOKEN)
        os.mkfifo(str(self.pasta() / "r2"), 0o600)
        self.slot('"touch \'%s\'"' % marca, "r2")
        try:
            r = subprocess.run([BASH, PUBLICAR], cwd=str(self.r), env=self.env, capture_output=True, encoding="utf-8",
                               errors="replace", stdin=subprocess.DEVNULL, timeout=20)
        except subprocess.TimeoutExpired:
            self.fail("o publicador travou lendo um FIFO no lugar do token")
        self.assertEqual(r.returncode, 20, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(marca))
        self.assertIn("arquivo comum", r.stdout + r.stderr)
        print("R2 FIFO (PASS 3 · FAIL 0)")

    def test_r3_token_com_byte_estranho_nao_roda_e_nao_quebra(self):
        marca = (self.tmp / "rodou").as_posix()
        for nome, valor in (("r3a", b"ab\x00cd\n"), ("r3b", b"ab cd\n"), ("r3c", b"\xff\xfe\n")):
            f = self.guarda(nome, "x")
            f.write_bytes(valor)
            self.slot('"touch \'%s\'"' % marca, nome)
            rc, out = self.publica()
            self.assertEqual(rc, 20, "%s: %s" % (nome, out))
            self.assertNotIn("Traceback", out)
            self.assertIn("caractere", out)
            self.assertFalse(os.path.exists(marca))
        print("R3 token com caractere estranho (PASS 12 · FAIL 0)")

    def test_r1c_nome_invalido_nao_e_mostrado(self):
        self.slot('"true"', TOKEN)   # a pessoa pôs o próprio token no lugar do nome
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertNotIn(TOKEN, out)
        self.assertNotIn(TOKEN[:12], out)
        self.assertIn("publicar_token", out)
        print("R1 nome inválido sem eco (PASS 4 · FAIL 0)")


# Revisão do código, rodada 5 (EXTERNAL_REVIEW_20261203-214748): R1 do codex, R2 e R3 do claude, N2 do auditor
@unittest.skipIf(*SEM_CHMOD)
class Revisao5(Base):
    def test_r1_token_grande_demais_nao_e_cortado(self):
        marca = (self.tmp / "rodou").as_posix()
        f = self.guarda("r1", "x")
        f.write_bytes(b"a" * 5000 + b"\n")
        self.slot('"touch \'%s\'"' % marca, "r1")
        rc, out = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertFalse(os.path.exists(marca))
        self.assertIn("grande demais", out)
        print("R1 token grande demais (PASS 3 · FAIL 0)")

    def test_n2_nome_com_cara_de_token_nunca_aparece(self):
        marca = (self.tmp / "rodou").as_posix()
        nome = "a3f9" * 8   # 32 letras minúsculas e números: passa no filtro do nome e podia ser um token
        casos = []
        casos.append(("ausente", lambda: None))
        casos.append(("aberto", lambda: self.guarda(nome, TOKEN, 0o644)))
        casos.append(("caractere", lambda: self.guarda(nome, "ab cd")))
        casos.append(("pasta", lambda: (self.guarda("outro", TOKEN), (self.pasta() / nome).mkdir())))
        if not SEM_SYMLINK[0]:
            casos.append(("atalho", lambda: (self.guarda("alvo", TOKEN), os.symlink(str(self.pasta() / "alvo"),
                                                                                    str(self.pasta() / nome)))))
        for caso, prepara in casos:
            with self.subTest(caso=caso):
                shutil.rmtree(str(self.cfg), ignore_errors=True)
                prepara()
                self.slot('"touch \'%s\'"' % marca, nome)
                rc, out = self.publica()
                self.assertEqual(rc, 20, out)
                self.assertFalse(os.path.exists(marca))
                self.assertNotIn(nome, out)
                self.assertNotIn(nome[:12], out)
        print("N2 nome sem eco (PASS %d · FAIL 0)" % (4 * len(casos)))

    @unittest.skipIf(*SEM_PTY)
    def test_r2c_guardar_fecha_a_pasta_sdd_que_ja_existia(self):
        (self.cfg / "sdd").mkdir(parents=True)
        os.chmod(str(self.cfg / "sdd"), 0o755)
        rc, out = AT001_Guardar.roda_pty(self, ["guardar", "r2c"], TOKEN.encode() + b"\n")
        self.assertEqual(rc, 0, out)
        self.assertEqual(stat.S_IMODE(os.stat(str(self.cfg / "sdd")).st_mode), 0o700)
        cmd, veredito = self.compara()
        self.slot(cmd, "r2c")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(ler(Path(veredito)).strip(), "igual")
        print("R2 guardar fecha a pasta sdd (PASS 4 · FAIL 0)")

    def test_r3c_conferir_acusa_o_valor_que_o_publicador_recusa(self):
        for nome, valor in (("r3a", b"ab cd\n"), ("r3b", b"ab\x00cd\n"), ("r3c", b"a" * 5000 + b"\n")):
            f = self.guarda(nome, "x")
            f.write_bytes(valor)
            rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", nome], self.tmp)
            self.assertEqual(rc, 1, "%s: %s" % (nome, out + err))
            self.assertIn("guardar %s" % nome, out + err)
        print("R3 conferir confere o valor (PASS 6 · FAIL 0)")


# Revisão do código, rodada 6 (EXTERNAL_REVIEW_20261203-220227): R1 do codex e do claude, R2 do claude
@unittest.skipIf(*SEM_CHMOD)
class Revisao6(Base):
    def test_r1_conferir_recusa_quebra_de_linha_no_meio(self):
        for nome, valor in (("r1a", b"ab\ncd\n"), ("r1b", b"ab\rcd\n"), ("r1c", b"\nabcd\n")):
            f = self.guarda(nome, "x")
            f.write_bytes(valor)
            rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", nome], self.tmp)
            self.assertEqual(rc, 1, "%s: %s" % (nome, out + err))
        for nome, valor in (("r1d", b"abcd\r\n"), ("r1e", b"abcd"), ("r1f", b"abcd\n\n")):
            f = self.guarda(nome, "x")
            f.write_bytes(valor)
            rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", nome], self.tmp)
            self.assertEqual(rc, 0, "%s: %s" % (nome, out + err))
        print("R1 conferir e a quebra de linha (PASS 6 · FAIL 0)")

    @unittest.skipIf(*SOU_ROOT)
    def test_r2_conferir_arquivo_ilegivel_nao_diz_guardado(self):
        f = self.guarda("r2", TOKEN, 0o200)
        try:
            rc, out, err = self.roda([BASH, TOKEN_SH, "conferir", "r2"], self.tmp)
        finally:
            os.chmod(str(f), 0o600)
        self.assertEqual(rc, 1, out + err)
        self.assertNotIn("✅", out + err)
        self.assertIn("chmod 600", out + err)   # o conserto certo, não o "guarde de novo" do valor recusado
        print("R2 conferir com arquivo ilegível (PASS 3 · FAIL 0)")


if __name__ == "__main__":
    unittest.main()
