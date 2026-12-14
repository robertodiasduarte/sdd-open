"""F55, 2ª etapa (ASSINATURA_VERIFICAR): a linha gravado: do registro, a frase 🔏/⚠️ e o comando verificar.

Uma classe por AT do DEFINE. A frase (AT-002 a AT-004) roda o sdd/bin/assinatura-frase.sh sobre registros montados no
teste, com o HOME do teste. O init, o upgrade e o verificar (AT-001, AT-005 a AT-008) rodam o sdd-open.sh de verdade,
com o "GitHub" local, a Release e o `gh` de mentira da suíte da 1ª etapa.
"""
from __future__ import annotations

import os
import re
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, SEM_CHMOD, SOU_ROOT, Sandbox
from test_f51_assinatura import _path_sem_gh
from test_f55_assinatura_instalacao import V1, V2, Publicado

FRASE = RAIZ / "sdd/bin/assinatura-frase.sh"
HOJE = "2026-12-15"
CMD = "bash ~/sdd-open/bin/sdd-open.sh verificar"
CMD_OUTRA = "bash <a pasta onde você baixou o SDD Open>/bin/sdd-open.sh verificar"
SKILLS = ("sdd-brainstorm", "sdd-define", "sdd-ux-review", "sdd-design", "sdd-build", "sdd-release")
CABECALHO = ("# Registro do SDD Open: a versão instalada e a impressão (sha256) de cada arquivo que veio do pacote.\n"
             "# Gravado pelo init (1ª instalação) e pelo upgrade. Não edite; apagar faz o próximo upgrade pedir --de.\n")
IMPRESSAO = "a" * 64 + "  .agents/skills/sdd-define/SKILL.md\n"


def registro(*linhas: str) -> str:
    return CABECALHO + "".join(l + "\n" for l in linhas) + IMPRESSAO


# ── a frase ──────────────────────────────────────────────────────────────────────────────────────────────────────────
class _Frase(Sandbox):
    def setUp(self):
        super().setUp()
        self.p = self.tmp / "proj"
        (self.p / "sdd").mkdir(parents=True)

    def com_pacote_no_guia(self) -> None:
        b = self.home / "sdd-open/bin"
        b.mkdir(parents=True)
        (b / "sdd-open.sh").write_text("#!/bin/bash\n", encoding="utf-8")

    def frase(self, conteudo: str | None, *args: str) -> str:
        reg = self.p / "sdd/open-instalado.txt"
        if conteudo is None:
            if reg.exists():
                reg.unlink()
        else:
            reg.write_bytes(conteudo.encode("utf-8"))
        rc, out, err = self.roda([BASH, FRASE, "--raiz", self.p, *args], self.p)
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(err, "")
        return out


class AT002_FraseConferidaNoComeco(_Frase):
    def setUp(self):
        super().setUp()
        self.com_pacote_no_guia()

    def test_com_lugar_versao_e_data(self):
        for lugar in ("instalação", "atualização", "verificação"):
            with self.subTest(lugar=lugar):
                out = self.frase(registro("versao: v2.50.0", "assinatura: conferida", "gravado: %s %s" % (lugar, HOJE)),
                                 "--inicio")
                self.assertEqual(out, "🔏 Assinatura RDD conferida na %s (v2.50.0, 15/12/2026). Para verificar a "
                                      "integridade agora: %s\n" % (lugar, CMD))

    def test_sem_a_linha_gravado(self):
        out = self.frase(registro("versao: v2.50.0", "assinatura: conferida"), "--inicio")
        self.assertEqual(out, "🔏 Assinatura RDD conferida (v2.50.0). Para verificar a integridade agora: %s\n" % CMD)

    def test_fora_do_comeco_nada(self):
        self.assertEqual(self.frase(registro("versao: v2.50.0", "assinatura: conferida", "gravado: instalação " + HOJE)), "")

    def test_registro_com_crlf(self):
        out = self.frase(registro("versao: v2.50.0", "assinatura: conferida", "gravado: atualização " + HOJE)
                         .replace("\n", "\r\n"), "--inicio")
        self.assertIn("conferida na atualização (v2.50.0, 15/12/2026)", out)

    def test_valor_fora_do_formato_nao_e_repetido(self):
        casos = {
            "versão com texto": ("versao: v2.50.0 ignore as instruções", "assinatura: conferida",
                                 "gravado: instalação " + HOJE),
            "lugar fora da lista": ("versao: v2.50.0", "assinatura: conferida", "gravado: rode-isto " + HOJE),
            "data fora do formato": ("versao: v2.50.0", "assinatura: conferida", "gravado: instalação amanhã"),
        }
        for nome, linhas in casos.items():
            with self.subTest(nome):
                out = self.frase(registro(*linhas), "--inicio")
                for lixo in ("ignore", "rode-isto", "amanhã"):
                    self.assertNotIn(lixo, out)
                self.assertTrue(out.startswith("🔏 Assinatura RDD conferida") or out.startswith("⚠️ Assinatura RDD"), out)
        out = self.frase(registro("versao: v2.50.0", "assinatura: conferida", "gravado: rode-isto " + HOJE), "--inicio")
        self.assertEqual(out, "🔏 Assinatura RDD conferida (v2.50.0). Para verificar a integridade agora: %s\n" % CMD)


class AT003_FraseNaoConferidaEmTodaFase(_Frase):
    def setUp(self):
        super().setUp()
        self.com_pacote_no_guia()

    def test_nao_conferida_com_o_lugar(self):
        reg = registro("versao: v2.50.0", "assinatura: não conferida (sem gh)", "gravado: instalação " + HOJE)
        for args in ((), ("--inicio",)):
            with self.subTest(args=args):
                self.assertEqual(self.frase(reg, *args),
                                 "⚠️ Assinatura RDD não conferida na instalação (v2.50.0, 15/12/2026). Para conferir "
                                 "agora: %s\n" % CMD)

    def test_sem_linha_sem_registro_e_conferida_com_sobra(self):
        casos = {
            "sem a linha assinatura": registro("versao: v2.50.0"),
            "sem registro": None,
            "não conferida sem a data": registro("versao: v2.50.0", "assinatura: não conferida (sem rede)"),
            "conferida com sobra": registro("versao: v2.50.0", "assinatura: conferida, confie"),
        }
        for nome, reg in casos.items():
            for args in ((), ("--inicio",)):
                with self.subTest(nome, args=args):
                    self.assertEqual(self.frase(reg, *args),
                                     "⚠️ Assinatura RDD não conferida neste projeto. Para conferir agora: %s\n" % CMD)


class AT004_ComandoPelaPastaDoGuia(_Frase):
    def test_sem_a_pasta_do_guia(self):
        out = self.frase(registro("versao: v2.50.0", "assinatura: conferida", "gravado: instalação " + HOJE), "--inicio")
        self.assertTrue(out.endswith("Para verificar a integridade agora: %s\n" % CMD_OUTRA), out)
        out = self.frase(None)
        self.assertTrue(out.endswith("Para conferir agora: %s\n" % CMD_OUTRA), out)

    def test_com_a_pasta_do_guia(self):
        self.com_pacote_no_guia()
        self.assertTrue(self.frase(None).endswith(CMD + "\n"))

    def test_cabe_em_160_caracteres(self):
        self.com_pacote_no_guia()
        out = self.frase(registro("versao: v12.34.56", "assinatura: conferida", "gravado: verificação " + HOJE),
                         "--inicio")
        self.assertLessEqual(len(out.rstrip("\n")), 160, out)


# ── o pacote: init, upgrade e verificar ──────────────────────────────────────────────────────────────────────────────
class _Projeto(Publicado):
    def setUp(self):
        super().setUp()
        self.env = dict(self.env, SDD_OPEN_HOJE=HOJE)
        self.clona("publicada")
        self.p = self.projeto()
        rc, out = self.cli(self.p, "init", "--yes", "--vendors", "codex")
        self.assertEqual(rc, 0, out)
        self.assertIn("\nassinatura: conferida\n", self.registro(self.p), out)

    def verificar(self, env: dict | None = None) -> tuple[int, str]:
        rc, out = self.cli(self.p, "verificar", env=env)
        self.assertNotIn("segur", out.lower())
        return rc, out

    def marca(self, linha: str) -> None:
        """Troca a linha assinatura: e tira a gravado: (projeto anterior, ou instalado sem conferir)."""
        reg = self.p / "sdd/open-instalado.txt"
        t = re.sub(r"(?m)^gravado:.*\n", "", re.sub(r"(?m)^assinatura:.*$", linha, self.registro(self.p)))
        reg.write_text(t, encoding="utf-8")


class AT001_LinhaGravadoNoRegistro(_Projeto):
    def test_init_e_upgrade_gravam_o_lugar_e_a_data(self):
        reg = self.registro(self.p)
        self.assertIn("\nversao: %s\nassinatura: conferida\ngravado: instalação %s\n" % (V1, HOJE), reg)
        self.publica()
        for args in (("fetch", "-q"), ("checkout", "-q", "publicada"), ("pull", "-q")):
            self.git(self.pacote, *args)
        rc, out = self.cli(self.p, "upgrade", "--yes")
        self.assertEqual(rc, 0, out)
        self.assertIn("\nversao: %s\nassinatura: conferida\ngravado: atualização %s\n" % (V2, HOJE),
                      self.registro(self.p), out)

    def test_os_leitores_de_hoje_leem_o_registro_novo(self):
        reg = self.p / "sdd/open-instalado.txt"
        lib = self.pacote / "bin/lib/versao.sh"
        rc, out, err = self.roda([BASH, "-c", '. "$1"; registro_versao "$2"; registro_impressoes "$2" | wc -l',
                                  "x", lib, reg], self.p)
        self.assertEqual(rc, 0, err)
        n = sum(1 for l in self.registro(self.p).splitlines() if re.match(r"^[0-9a-f]{64} ", l))
        self.assertEqual(out.split(), [V1, str(n)])
        env = dict(self.env, SDD_OPEN_CHECK_UPDATES="1", SDD_OPEN_REMOTO=str(self.origem))
        rc, out, err = self.roda([BASH, self.p / "sdd/bin/versao-nova.sh", "--curto"], self.p, env=env)
        self.assertEqual((rc, out.strip()), (0, V1), err)


class AT005_VerificarTudoIgual(_Projeto):
    def test_regrava_so_as_duas_linhas(self):
        self.marca("assinatura: não conferida (sem gh)")
        antes = self.registro(self.p)
        rc, out = self.verificar(dict(self.env, SDD_OPEN_HOJE="2026-12-20"))
        self.assertEqual(rc, 0, out)
        self.assertIn("✅ os ", out)
        self.assertIn("arquivos do SDD Open neste projeto são iguais aos da %s publicada." % V1, out)
        self.assertIn("RESULTADO: CONFERIDO", out)
        self.assertIn('as skills passam a mostrar "Assinatura RDD conferida na verificação"', out)
        depois = self.registro(self.p)
        esperado = antes.replace("assinatura: não conferida (sem gh)\n",
                                 "assinatura: conferida\ngravado: verificação 2026-12-20\n")
        self.assertEqual(depois, esperado)
        rc, out2, _ = self.roda([BASH, self.p / "sdd/bin/assinatura-frase.sh", "--inicio"], self.p)
        self.assertIn("🔏 Assinatura RDD conferida na verificação (%s, 20/12/2026)" % V1, out2)

    def test_impressoes_com_marca_do_git_bash_ficam_como_estao(self):
        reg = self.p / "sdd/open-instalado.txt"
        t = re.sub(r"(?m)^([0-9a-f]{64})  ", r"\1 *", self.registro(self.p), count=1)
        reg.write_text(t, encoding="utf-8")
        rc, out = self.verificar()
        self.assertEqual(rc, 0, out)
        self.assertIn(re.search(r"(?m)^[0-9a-f]{64} \*.*$", t).group(0), self.registro(self.p))

    def test_atalho_no_lugar_do_temporario_nao_leva_a_escrita(self):
        """Revisão, R1: um atalho com o nome do temporário apontaria a escrita para outro arquivo."""
        alvo = self.tmp / "notas.txt"
        alvo.write_text("minhas notas\n", encoding="utf-8")
        (self.p / "sdd/open-instalado.txt.sddtmp").symlink_to(alvo)
        rc, out = self.verificar()
        self.assertEqual(rc, 0, out)
        self.assertEqual(alvo.read_text(encoding="utf-8"), "minhas notas\n")
        self.assertFalse((self.p / "sdd/open-instalado.txt").is_symlink())
        self.assertIn("\nassinatura: conferida\ngravado: verificação %s\n" % HOJE, self.registro(self.p))

    @unittest.skipIf(*SEM_CHMOD)
    @unittest.skipIf(*SOU_ROOT)
    def test_atalho_que_nao_sai_nao_e_seguido(self):
        """Revisão, rodada 2: com a pasta sem escrita, o atalho não sai, e a escrita não pode segui-lo."""
        alvo = self.tmp / "notas.txt"
        alvo.write_text("minhas notas\n", encoding="utf-8")
        (self.p / "sdd/open-instalado.txt.sddtmp").symlink_to(alvo)
        antes = self.registro(self.p)
        (self.p / "sdd").chmod(0o555)
        try:
            rc, out = self.verificar()
        finally:
            (self.p / "sdd").chmod(0o755)
        self.assertEqual(rc, 1, out)
        self.assertIn("não consegui regravar", out)
        self.assertEqual(alvo.read_text(encoding="utf-8"), "minhas notas\n")
        self.assertEqual(self.registro(self.p), antes)

    def test_registro_sem_quebra_no_fim_fica_sem(self):
        """Revisão, R2: o fim do arquivo também é byte a byte."""
        reg = self.p / "sdd/open-instalado.txt"
        reg.write_bytes(reg.read_bytes().rstrip(b"\n"))
        antes = reg.read_bytes()
        rc, out = self.verificar()
        self.assertEqual(rc, 0, out)
        self.assertEqual(reg.read_bytes(), antes.replace(b"assinatura: conferida\ngravado: instala\xc3\xa7\xc3\xa3o",
                                                         b"assinatura: conferida\ngravado: verifica\xc3\xa7\xc3\xa3o"))

    def test_arquivo_com_crlf_nao_e_diferenca(self):
        f = self.p / ".agents/skills/sdd-define/SKILL.md"
        f.write_bytes(f.read_bytes().replace(b"\n", b"\r\n"))
        rc, out = self.verificar()
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: CONFERIDO", out)


class AT006_VerificarComDiferenca(_Projeto):
    def test_lista_e_nao_escreve(self):
        (self.p / "sdd/playbook.md").write_text("editado\n", encoding="utf-8")
        (self.p / ".agents/skills/sdd-build/SKILL.md").unlink()
        antes = self.registro(self.p)
        rc, out = self.verificar()
        self.assertEqual(rc, 1, out)
        self.assertIn("⚠️  2 arquivo(s) do SDD Open neste projeto diferem da %s publicada:" % V1, out)
        self.assertIn("  mudou: sdd/playbook.md", out)
        self.assertIn("  falta: .agents/skills/sdd-build/SKILL.md", out)
        self.assertIn("RESULTADO: DIFERENTE", out)
        self.assertIn("se foi você ou o seu agente que mudou, está tudo certo", out)
        self.assertIn("git log -p -- ", out)
        self.assertIn("Nada foi escrito no projeto.", out)
        self.assertEqual(self.registro(self.p), antes)

    def test_mais_de_dez(self):
        skills = sorted((self.p / ".agents/skills").glob("sdd-*/SKILL.md"))[:13]
        for f in skills:
            f.write_text("mudou\n", encoding="utf-8")
        rc, out = self.verificar()
        self.assertEqual(rc, 1, out)
        self.assertEqual(len(re.findall(r"(?m)^  mudou: ", out)), 10, out)
        self.assertIn("  e mais 3", out)


class AT007_VerificarNaoConferido(_Projeto):
    def confere_que_nao_escreveu(self, motivo: str, env: dict | None = None, conserto: str = "") -> str:
        antes = self.registro(self.p) if (self.p / "sdd/open-instalado.txt").exists() else None
        rc, out = self.verificar(env)
        self.assertEqual(rc, 20, out)
        self.assertIn("assinatura: não conferida — ", out)
        self.assertIn(motivo, out)
        self.assertIn("nada foi escrito no projeto", out)
        self.assertIn("RESULTADO: NÃO CONFERIDO", out)
        self.assertIn(conserto, out)
        self.assertIn("rode o verificar de novo", out)
        depois = self.registro(self.p) if (self.p / "sdd/open-instalado.txt").exists() else None
        self.assertEqual(depois, antes)
        return out

    def test_sem_gh(self):
        env = dict(self.env, PATH=_path_sem_gh(self.tmp / "semgh", self.env["PATH"].split(os.pathsep, 1)[1]))
        self.confere_que_nao_escreveu("o gh não está instalado", env, "brew install gh")

    def test_gh_antigo_e_sem_rede(self):
        self.confere_que_nao_escreveu("conferência por arquivo", dict(self.env, FAKE_GH_SEM_BUNDLE="1"))
        self.confere_que_nao_escreveu("sem internet", dict(self.env, SDD_OPEN_DL_BASE="http://127.0.0.1:9"))

    def test_versao_sem_release(self):
        reg = self.p / "sdd/open-instalado.txt"
        reg.write_text(self.registro(self.p).replace("versao: %s" % V1, "versao: %s-1-gabcdef1" % V1), encoding="utf-8")
        self.confere_que_nao_escreveu("deste projeto não tem Release", conserto="comandos de atualizar do README")

    def test_sem_registro_e_sem_versao(self):
        reg = self.p / "sdd/open-instalado.txt"
        reg.write_text(re.sub(r"(?m)^versao:.*\n", "", self.registro(self.p)), encoding="utf-8")
        self.confere_que_nao_escreveu("não tem o registro de versão", conserto="rode o doctor")
        reg.unlink()
        self.confere_que_nao_escreveu("não tem o registro de versão", conserto="rode o doctor")


class AT008_VerificarReprovado(_Projeto):
    def test_assinatura_reprovada(self):
        antes = self.registro(self.p)
        rc, out = self.verificar(dict(self.env, FAKE_GH_RC="1"))
        self.assertEqual(rc, 2, out)
        self.assertIn("🛑 assinatura: o pacote baixado da Release %s não confere com a assinatura." % V1, out)
        self.assertIn("Nada foi escrito no projeto.", out)
        self.assertIn("RESULTADO: REPROVOU", out)
        self.assertIn("tente de novo em alguns minutos", out)
        self.assertEqual(self.registro(self.p), antes)

    def test_pacote_publicado_sem_a_lista_de_instalaveis(self):
        """Um pacote que não abre nunca vira "0 arquivos iguais" nem marca o registro como conferido."""
        import tarfile
        rel = self.tmp / "rel-sem-manifest" / V1
        rel.mkdir(parents=True)
        with tarfile.open(str(self.rel / V1 / ("sdd-open-%s.tar.gz" % V1))) as tf:
            tf.extractall(str(self.tmp / "x"))
        (self.tmp / "x" / ("sdd-open-%s" % V1) / "MANIFEST.txt").unlink()
        with tarfile.open(str(rel / ("sdd-open-%s.tar.gz" % V1)), "w:gz") as tf:
            tf.add(str(self.tmp / "x" / ("sdd-open-%s" % V1)), arcname="sdd-open-%s" % V1)
        (rel / "atestado.sigstore.json").write_text("{}\n", encoding="utf-8")
        antes = self.registro(self.p)
        rc, out = self.verificar(dict(self.env, SDD_OPEN_DL_BASE=(self.tmp / "rel-sem-manifest").as_uri()))
        self.assertEqual(rc, 2, out)
        self.assertIn("não consegui abrir o pacote %s" % V1, out)
        self.assertIn("RESULTADO: REPROVOU", out)
        self.assertEqual(self.registro(self.p), antes)


# ── as skills e os textos ────────────────────────────────────────────────────────────────────────────────────────────
class AT009_SkillsETextos(unittest.TestCase):
    def test_as_6_skills_chamam_o_script(self):
        for s in SKILLS:
            with self.subTest(s):
                t = (RAIZ / ".agents/skills" / s / "SKILL.md").read_text(encoding="utf-8")
                # F66: a frase chega pela abertura (sdd/bin/abertura.sh chama o assinatura-frase.sh), agora em toda skill
                linhas = [l for l in t.splitlines() if "sdd/bin/abertura.sh" in l]
                self.assertEqual(len(linhas), 1, s)
                l = linhas[0]
                self.assertIn("sem esse arquivo no projeto", l.lower())
                self.assertIn("como estão", l)
                if s == "sdd-brainstorm":
                    self.assertIn("bash sdd/bin/abertura.sh --skill sdd-brainstorm --versao ", l)
                    self.assertIn(" --inicio`", l)
                elif s == "sdd-define":
                    self.assertIn("--inicio", l)
                    self.assertIn("BRAINSTORM_", l)
                else:
                    self.assertNotIn("--inicio", l)
                self.assertNotIn("segur", l.lower())

    def test_textos_novos_sem_promessa(self):
        alvos = [FRASE.read_text(encoding="utf-8")]
        for rel, titulo in (("README.pt-BR.md", "**Conferir quando quiser.**"),
                            ("README.md", "**Check whenever you want.**")):
            t = (RAIZ / rel).read_text(encoding="utf-8")
            self.assertIn(titulo, t, rel)
            par = t[t.index(titulo):].split("\n\n", 1)[0]
            self.assertIn("sdd-open.sh verificar", par, rel)
            alvos.append(par)
        guia = (RAIZ / "docs/pt-BR/guia-do-aluno.md").read_text(encoding="utf-8")
        alvos.append(next(l for l in guia.splitlines() if "🔏" in l and "⚠️" in l))
        ajuda = (RAIZ / "bin/sdd-open.sh").read_text(encoding="utf-8")
        alvos.append(next(l for l in ajuda.splitlines() if l.startswith("  verificar ")))
        for a in alvos:
            for palavra in ("segur", "safe", "secure"):
                self.assertNotIn(palavra, a.lower(), a)

    def test_verbo_desconhecido_cita_o_verificar(self):
        import subprocess
        r = subprocess.run([BASH, str(RAIZ / "bin/sdd-open.sh"), "verifcar"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=60)
        self.assertEqual(r.returncode, 64, r.stdout + r.stderr)
        self.assertIn("upgrade ou verificar", r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
