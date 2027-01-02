"""F66 (AT-001 a AT-010): a abertura de toda skill — assinatura, versão e cópia da skill.

O `sdd/bin/abertura.sh` roda de verdade num projeto de mentira, com HOME, cache e repositório público trocados: o
"repositório público" é um repositório local com tags (como no test_f22_versao.py), e um `git` de mentira no PATH anota
cada consulta e repassa ao git real. A lista de skills vem das pastas de `.agents/skills/`, nunca das que já têm a linha.
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import stat
import subprocess
import time
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox, caminho_bash

SKILLS = RAIZ / ".agents" / "skills"
ABERTURA = RAIZ / "sdd/bin/abertura.sh"
SCRIPTS = ("abertura.sh", "assinatura-frase.sh", "versao-nova.sh")
VERSAO_FM = re.compile(r'^  version: "(\d+\.\d+\.\d+)"$', re.M)
MES_FM = re.compile(r'^  updated: "(20\d\d)-(0[1-9]|1[0-2])"$', re.M)
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
NOME_FM = re.compile(r"^name: \"?([a-z0-9-]+)\"?$", re.M)

# Linha de base do auditor de skills (sdd/bin/seguranca-skill.py) no origin/main 57f54ae, antes da F66:
# 0 = pode instalar, 1 = olhe antes. A instrução nova não pode piorar nenhuma (condição de parada 6 da frente).
AUDITOR_ANTES = {
    "sdd-build": 1, "sdd-checar-ambiente": 1, "sdd-configurar-revisores": 1, "sdd-iniciar-repo": 1,
    "sdd-new-session": 1, "sdd-release": 1, "sdd-seguranca-plataforma": 1, "sdd-seguranca": 1,
}

REG_CONFERIDA = "versao: v2.54.2\nassinatura: conferida\ngravado: instalação 2026-12-01\n"


def instrucao(nome: str, versao: str) -> str:
    cmd = "`bash sdd/bin/abertura.sh --skill %s --versao %s%s`" % (nome, versao, " --inicio" if nome == "sdd-brainstorm" else "")
    if nome == "sdd-define":
        cmd += " (com `--inicio` quando a frente não tem `sdd/features/BRAINSTORM_{FEATURE}.md`)"
    return ("**Abertura.** Rode %s e repita, logo depois da versão, as linhas que ele imprimir, como estão. "
            "Sem esse arquivo no projeto: se houver `sdd/bin/versao-nova.sh`, rode-o e repita a linha dele só "
            "quando sair 10; sem os dois, nada." % cmd)


def pastas_de_skill() -> list[Path]:
    return sorted(p for p in SKILLS.iterdir() if p.is_dir())


class Projeto(Sandbox):
    """Um projeto com os 3 scripts, um registro, uma skill em .agents/skills e o repositório público local."""

    def setUp(self):
        super().setUp()
        self.proj = self.tmp / "proj"
        (self.proj / "sdd" / "bin").mkdir(parents=True)
        for s in SCRIPTS:
            shutil.copy2(str(RAIZ / "sdd/bin" / s), str(self.proj / "sdd/bin" / s))
        self.cache = self.tmp / "cache"
        # o git de mentira: anota cada chamada e repassa ao git real
        self.falso = self.tmp / "falso"
        self.falso.mkdir()
        self.log = self.tmp / "git.log"
        real = shutil.which("git")
        g = self.falso / "git"
        g.write_text('#!/bin/sh\nprintf "%%s\\n" "$*" >> "%s"\nexec "%s" "$@"\n' % (caminho_bash(self.log), caminho_bash(real)),
                     encoding="utf-8")
        g.chmod(g.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        self.publico = self.remoto("v2.47.2", "v2.54.2")
        self.env_ab = {k: v for k, v in self.env.items() if k not in ("XDG_CACHE_HOME", "SDD_OPEN_CHECK_UPDATES")}
        self.env_ab.update(SDD_OPEN_CACHE=str(self.cache), SDD_OPEN_REMOTO=str(self.publico),
                           PATH=str(self.falso) + os.pathsep + self.env["PATH"])

    def remoto(self, *tags: str) -> Path:
        r = self.repo("publico")
        self.git(r, "commit", "-q", "--allow-empty", "-m", "x")
        for t in tags:
            self.git(r, "tag", t)
        return r

    def registro(self, texto: str | None) -> None:
        p = self.proj / "sdd/open-instalado.txt"
        if texto is None:
            if p.exists():
                p.unlink()
        else:
            p.write_text(texto, encoding="utf-8")

    def skill(self, base: str, nome: str, versao: str) -> None:
        self.escreve(self.proj, "%s/%s/SKILL.md" % (base, nome),
                     '---\nname: %s\nmetadata:\n  version: "%s"\n---\n\n# %s\n' % (nome, versao, nome))

    def abre(self, *args: str, env: dict | None = None) -> tuple[int, list[str], float]:
        t0 = time.monotonic()
        rc, out, err = self.roda([BASH, self.proj / "sdd/bin/abertura.sh", *args], self.proj, env=env or self.env_ab)
        gasto = time.monotonic() - t0
        self.assertEqual(err, "", "a abertura não escreve no stderr")
        return rc, [ln for ln in out.split("\n") if ln], gasto

    def frase(self, *args: str) -> str:
        rc, out, _ = self.roda([BASH, self.proj / "sdd/bin/assinatura-frase.sh", *args], self.proj, env=self.env_ab)
        self.assertEqual(rc, 0)
        return out.strip("\n")

    def consultas(self) -> int:
        if not self.log.exists():
            return 0
        return sum(1 for ln in self.log.read_text(encoding="utf-8").splitlines() if ln.startswith("-c credential.helper= ls-remote"))

    def clone_do_guia(self, git: bool = True) -> None:
        self.escreve(self.home, "sdd-open/bin/sdd-open.sh", "#!/bin/sh\n")
        if git:
            (self.home / "sdd-open/.git").mkdir(parents=True)


# ── AT-001 ─────────────────────────────────────────────────────────────────────────────────────────
class InstrucaoEmTodaSkill(unittest.TestCase):
    def test_lista_completa_de_pastas(self):
        pastas = pastas_de_skill()
        self.assertGreaterEqual(len(pastas), 27, "a lista vem das pastas de .agents/skills/")
        for d in pastas:
            with self.subTest(skill=d.name):
                s = (d / "SKILL.md").read_text(encoding="utf-8")
                self.assertEqual(NOME_FM.search(s).group(1), d.name)
                v = VERSAO_FM.search(s).group(1)
                linha = instrucao(d.name, v)
                self.assertEqual(s.count("**Abertura.** "), 1, "uma instrução só")
                self.assertIn("\n" + linha + "\n\n", s, "nada da instrução antiga logo abaixo")
                self.assertNotIn("**Assinatura.** ", s, "a instrução da F55 foi trocada pela abertura")
                if d.name != "sdd-checar-ambiente":   # a dela vai no topo: a versão só sai no fim do relatório
                    ano, mes = MES_FM.search(s).groups()   # o mês da tela é o do cabeçalho, seja qual for
                    self.assertIn("`%s v%s · %s/%s`\n\n%s\n" % (d.name, v, MESES[int(mes) - 1], ano, linha), s)
                else:   # o contrato da resposta diz onde as linhas entram
                    self.assertIn("as linhas da abertura, quando houver, vêm logo depois dela.", s)
                    self.assertIn("a resposta inteira é **o Status, a linha ✅ e, logo abaixo dela, as linhas da abertura**", s)

    def test_inicio_so_no_comeco_da_frente(self):
        for d in pastas_de_skill():
            s = (d / "SKILL.md").read_text(encoding="utf-8")
            linha = [ln for ln in s.splitlines() if ln.startswith("**Abertura.** ")][0]
            with self.subTest(skill=d.name):
                self.assertEqual("--inicio" in linha, d.name in ("sdd-brainstorm", "sdd-define"))

    def test_o_starter_nao_leva_a_linha(self):
        texto = (RAIZ / "scripts/gerar-starter.py").read_text(encoding="utf-8")
        self.assertIn("sem_abertura(sem_fluxo_encadeado(", texto)
        self.assertNotIn("Assinatura.", (RAIZ / "scripts/starter/trocas/sdd-brainstorm.md").read_text(encoding="utf-8"))

    def test_abertura_e_teste_no_manifest(self):
        m = (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8").splitlines()
        self.assertIn("sdd/bin/abertura.sh", m)
        self.assertIn("tests/test_f66_abertura.py", m)


# ── AT-002 ─────────────────────────────────────────────────────────────────────────────────────────
class ConferidaEmDia(Projeto):
    def test_uma_linha_curta(self):
        self.registro(REG_CONFERIDA)
        rc, linhas, _ = self.abre("--skill", "sdd-roadmap", "--versao", "1.7.2")
        self.assertEqual(rc, 0)
        self.assertEqual(linhas, ["🔏 SDD Open v2.54.2 · Assinatura RDD conferida na instalação em 01/12/2026 · em dia"])
        self.assertLessEqual(len(linhas[0]), 120)

    def test_registro_sem_a_linha_gravado(self):
        self.registro("versao: v2.54.2\nassinatura: conferida\n")
        _, linhas, _ = self.abre()
        self.assertEqual(linhas, ["🔏 SDD Open v2.54.2 · Assinatura RDD conferida · em dia"])

    def test_com_inicio_a_frase_da_f55(self):
        self.registro(REG_CONFERIDA)
        _, linhas, _ = self.abre("--inicio")
        self.assertEqual(linhas, [self.frase("--inicio")])
        self.assertTrue(linhas[0].startswith("🔏 Assinatura RDD conferida na instalação (v2.54.2, 01/12/2026). "))

    def test_sem_os_scripts_irmaos_nao_quebra(self):
        self.registro(REG_CONFERIDA)
        (self.proj / "sdd/bin/assinatura-frase.sh").unlink()
        (self.proj / "sdd/bin/versao-nova.sh").unlink()
        rc, linhas, _ = self.abre()
        self.assertEqual((rc, linhas), (0, []))


# ── AT-003 ─────────────────────────────────────────────────────────────────────────────────────────
class NaoConferida(Projeto):
    def test_tres_estados_com_a_frase_da_f55(self):
        for nome, texto in (("não conferida", "versao: v2.54.2\nassinatura: não conferida\ngravado: atualização 2026-12-01\n"),
                            ("sem a linha", "versao: v2.54.2\n"), ("sem registro", None)):
            with self.subTest(estado=nome):
                self.registro(texto)
                for extra in ((), ("--inicio",)):
                    _, linhas, _ = self.abre(*extra)
                    self.assertEqual(linhas, [self.frase()])
                    self.assertTrue(linhas[0].startswith("⚠️ Assinatura RDD não conferida"))


# ── AT-004 ─────────────────────────────────────────────────────────────────────────────────────────
class Desatualizado(Projeto):
    def test_com_o_clone_do_guia(self):
        self.clone_do_guia()
        self.registro(REG_CONFERIDA.replace("v2.54.2", "v2.47.2"))
        _, linhas, _ = self.abre()
        self.assertEqual(linhas[0], "🔏 SDD Open v2.47.2 · Assinatura RDD conferida na instalação em 01/12/2026")
        self.assertEqual(len(linhas), 2)
        self.assertEqual(linhas[1],
                         "⚠️ SDD Open desatualizado: este projeto está na v2.47.2, e a última publicada é a v2.54.2. "
                         "Para atualizar, na pasta do projeto: git -C ~/sdd-open fetch && git -C ~/sdd-open checkout "
                         "publicada && git -C ~/sdd-open pull && bash ~/sdd-open/bin/sdd-open.sh upgrade (ele mostra o "
                         "que muda e pergunta antes de gravar)")

    def test_sem_o_clone(self):
        self.registro(REG_CONFERIDA.replace("v2.54.2", "v2.47.2"))
        _, linhas, _ = self.abre()
        self.assertIn("este projeto está na v2.47.2, e a última publicada é a v2.54.2", linhas[1])
        self.assertIn("https://github.com/robertodiasduarte/sdd-open/releases/tag/v2.54.2", linhas[1])
        self.assertIn("bash <a pasta onde você extraiu o SDD Open>/bin/sdd-open.sh upgrade", linhas[1])

    def test_pacote_baixado_em_sdd_open_sem_git(self):
        self.clone_do_guia(git=False)
        self.registro(REG_CONFERIDA.replace("v2.54.2", "v2.47.2"))
        _, linhas, _ = self.abre()
        self.assertIn("releases/tag/v2.54.2, extraia por cima de ~/sdd-open e rode, na pasta do projeto, "
                      "bash ~/sdd-open/bin/sdd-open.sh upgrade (ele mostra", linhas[1])
        self.assertNotIn("git -C", linhas[1])

    def test_nao_conferida_e_atrasada(self):
        self.registro("versao: v2.47.2\n")
        _, linhas, _ = self.abre()
        self.assertEqual(len(linhas), 2)
        self.assertTrue(linhas[0].startswith("⚠️ Assinatura RDD não conferida"))
        self.assertTrue(linhas[1].startswith("⚠️ SDD Open desatualizado: este projeto está na v2.47.2"))

    def test_projeto_a_frente_da_publicada_esta_em_dia(self):
        self.registro(REG_CONFERIDA.replace("v2.54.2", "v2.55.0"))
        _, linhas, _ = self.abre()
        self.assertEqual(linhas, ["🔏 SDD Open v2.55.0 · Assinatura RDD conferida na instalação em 01/12/2026 · em dia"])


# ── AT-005 ─────────────────────────────────────────────────────────────────────────────────────────
class CopiaDaSkill(Projeto):
    def setUp(self):
        super().setUp()
        self.registro(REG_CONFERIDA)
        self.skill(".agents/skills", "sdd-roadmap", "1.7.1")

    def test_copia_gerada_velha_pede_sync(self):
        self.clone_do_guia()
        self.skill(".claude/skills", "sdd-roadmap", "1.3.0")
        _, linhas, _ = self.abre("--skill", "sdd-roadmap", "--versao", "1.3.0")
        self.assertEqual(linhas[-1], "⚠️ A sdd-roadmap que o agente carregou é a v1.3.0, mas a deste projeto é a v1.7.1. "
                                     "Para usar a do projeto: bash ~/sdd-open/bin/sdd-open.sh sync, e abra uma conversa "
                                     "nova com o agente")

    def test_copia_do_cursor_tambem_conta(self):
        self.skill(".cursor/skills", "sdd-roadmap", "1.3.0")
        _, linhas, _ = self.abre("--skill", "sdd-roadmap", "--versao", "1.3.0")
        self.assertIn("bash <a pasta onde você baixou o SDD Open>/bin/sdd-open.sh sync", linhas[-1])

    def test_copia_de_fora_do_projeto_pede_checar_ambiente(self):
        _, linhas, _ = self.abre("--skill", "sdd-roadmap", "--versao", "1.3.0")
        self.assertEqual(linhas[-1], "⚠️ A sdd-roadmap que o agente carregou é a v1.3.0, mas a deste projeto é a v1.7.1. "
                                     "Para usar a do projeto: peça /sdd-checar-ambiente: ela mostra onde está a outra "
                                     "cópia e como tirá-la")

    def test_mesma_versao_nao_avisa(self):
        _, linhas, _ = self.abre("--skill", "sdd-roadmap", "--versao", "1.7.1")
        self.assertEqual(len(linhas), 1)

    def test_skill_fora_do_projeto_nao_avisa(self):
        _, linhas, _ = self.abre("--skill", "sdd-kb", "--versao", "2.3.3")
        self.assertEqual(len(linhas), 1)

    def test_versao_do_projeto_fora_do_formato_nao_e_repetida(self):
        self.escreve(self.proj, ".agents/skills/sdd-roadmap/SKILL.md", '---\nmetadata:\n  version: "1.7.1; rm -rf ~"\n---\n')
        _, linhas, _ = self.abre("--skill", "sdd-roadmap", "--versao", "1.3.0")
        self.assertEqual(len(linhas), 1)


# ── AT-006 ─────────────────────────────────────────────────────────────────────────────────────────
class Desligada(Projeto):
    def setUp(self):
        super().setUp()
        self.registro(REG_CONFERIDA.replace("v2.54.2", "v2.47.2"))
        # um cache que diria "atrasado": desligado, nem ele é lido
        self.abre()
        self.assertEqual(self.consultas(), 1)

    def confere(self, env: dict) -> None:
        _, linhas, _ = self.abre(env=env)
        self.assertEqual(linhas, ["🔏 SDD Open v2.47.2 · Assinatura RDD conferida na instalação em 01/12/2026 · aviso de versão desligado"])
        self.assertEqual(self.consultas(), 1, "nenhuma consulta nova")

    def test_pela_variavel(self):
        self.confere(dict(self.env_ab, SDD_OPEN_CHECK_UPDATES="0"))

    def test_pelo_config(self):
        self.escreve(self.proj, "sdd/config.yaml", "open:\n  check_updates: false   # sem rede\n")
        self.confere(self.env_ab)


# ── AT-007 ─────────────────────────────────────────────────────────────────────────────────────────
class CacheDoDia(Projeto):
    def setUp(self):
        super().setUp()
        self.registro(REG_CONFERIDA)

    def arquivo(self) -> Path:
        arqs = list(self.cache.glob("ultima-versao-*"))
        self.assertEqual(len(arqs), 1)
        return arqs[0]

    def test_duas_chamadas_uma_consulta(self):
        self.abre()
        self.abre()
        self.assertEqual(self.consultas(), 1)
        self.assertRegex(self.arquivo().read_text(encoding="utf-8"), r"^\d{4}-\d{2}-\d{2} \d+ v2\.54\.2\n$")
        self.assertFalse(any("ultima-versao" in p.name for p in self.proj.rglob("*")), "o cache fica fora do projeto")

    def test_cache_de_outro_dia_consulta_de_novo(self):
        self.abre()
        self.arquivo().write_text("2020-01-01 1577836800 v2.54.2\n", encoding="utf-8")
        self.abre()
        self.assertEqual(self.consultas(), 2)

    def test_cache_fora_do_formato_e_ignorado(self):
        self.abre()
        hoje = self.arquivo().read_text(encoding="utf-8").split(" ")[0]
        for lixo in ("%s 1 v9.9.9 extra\n" % hoje, "%s x v9.9.9\n" % hoje, "%s 1 v9.9\n" % hoje, "lixo\n", ""):
            with self.subTest(lixo=lixo):
                antes = self.consultas()
                self.arquivo().write_text(lixo, encoding="utf-8")
                _, linhas, _ = self.abre()
                self.assertEqual(self.consultas(), antes + 1)
                self.assertNotIn("v9.9", "\n".join(linhas))

    def test_falha_vale_uma_hora(self):
        env = dict(self.env_ab, SDD_OPEN_REMOTO=str(self.tmp / "nao-existe"))
        _, linhas, _ = self.abre(env=env)
        self.assertEqual(linhas, ["🔏 SDD Open v2.54.2 · Assinatura RDD conferida na instalação em 01/12/2026 · versão nova: não deu para conferir agora"])
        self.assertEqual(self.consultas(), 1)
        self.abre(env=env)
        self.assertEqual(self.consultas(), 1, "a falha guardada segura a consulta por 1 hora")
        d, ep, v = self.arquivo().read_text(encoding="utf-8").split()
        self.assertEqual(v, "falhou")
        self.arquivo().write_text("%s %d falhou\n" % (d, int(ep) - 3601), encoding="utf-8")
        self.abre(env=env)
        self.assertEqual(self.consultas(), 2, "passada 1 hora, consulta de novo")
        self.arquivo().write_text("%s %d falhou\n" % (d, int(time.time()) + 86400), encoding="utf-8")
        self.abre(env=env)
        self.assertEqual(self.consultas(), 3, "epoch no futuro (relógio que voltou) não segura a consulta")

    def test_epoch_com_zero_a_esquerda_nao_derruba_a_linha(self):
        # 08 não é octal válido: sem o 10#, a conta aborta o script antes de imprimir a assinatura
        self.abre()
        d = self.arquivo().read_text(encoding="utf-8").split(" ")[0]
        self.arquivo().write_text("%s 08 falhou\n" % d, encoding="utf-8")
        rc, linhas, _ = self.abre()
        self.assertEqual(rc, 0)
        self.assertEqual(linhas, ["🔏 SDD Open v2.54.2 · Assinatura RDD conferida na instalação em 01/12/2026 · em dia"])
        self.assertEqual(self.consultas(), 2, "a falha de 1970 já venceu: consulta de novo")

    def test_caminho_com_barra_invertida_grava_o_cache(self):
        # no Windows o caminho chega como C:\\...\\cache; a conferência de "dentro do projeto" corta por /
        env = dict(self.env_ab, SDD_OPEN_CACHE=str(self.cache).replace("/", "\\") if os.sep == "/" else str(self.cache))
        self.abre(env=env)
        self.abre(env=env)
        self.assertEqual(self.consultas(), 1, "a 2ª chamada usa o cache")
        self.assertEqual(len(list(self.cache.glob("ultima-versao-*"))), 1)

    def test_atalho_no_lugar_do_cache_nao_e_lido(self):
        self.cache.mkdir()
        alvo = self.tmp / "alvo.txt"
        alvo.write_text("2099-01-01 1 v9.9.9\n", encoding="utf-8")
        self.abre()
        arq = self.arquivo()
        arq.unlink()
        try:
            os.symlink(str(alvo), str(arq))
        except (OSError, NotImplementedError):
            self.skipTest("sem symlink")
        _, linhas, _ = self.abre()
        self.assertNotIn("v9.9.9", "\n".join(linhas))


# ── AT-008 ─────────────────────────────────────────────────────────────────────────────────────────
def foto(pasta: Path) -> dict:
    return {str(p.relative_to(pasta)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(pasta.rglob("*")) if p.is_file()}


class NuncaBloqueia(Projeto):
    def test_matriz(self):
        arquivo = self.tmp / "um-arquivo"
        arquivo.write_text("x", encoding="utf-8")
        casos = (
            ("argumentos errados", REG_CONFERIDA, ("--skill", "../../etc", "--versao", "1.2", "--raiz"), {}),
            ("argumento desconhecido", REG_CONFERIDA, ("--qualquer", "coisa", "--versao"), {}),
            ("sem rede", REG_CONFERIDA, (), {"SDD_OPEN_REMOTO": str(self.tmp / "nao-existe")}),
            ("cache não grava", REG_CONFERIDA, (), {"SDD_OPEN_CACHE": str(arquivo / "sub")}),
            ("registro corrompido", "versao: v2.54.2; rm -rf ~\nassinatura: conferida\ngravado: instalação 2026-12-01\x1b[31m\n", (), {}),
            ("registro binário", "\x00\x01versao: \xff\n", (), {}),
            ("sem HOME", REG_CONFERIDA, (), {"HOME": str(self.tmp / "nao-existe-home")}),
        )
        for nome, reg, args, extra in casos:
            with self.subTest(caso=nome):
                self.registro(reg)
                antes = foto(self.proj)
                rc, linhas, gasto = self.abre(*args, env=dict(self.env_ab, **extra))
                self.assertEqual(rc, 0)
                self.assertLess(gasto, 7.0)
                self.assertEqual(foto(self.proj), antes, "nada escrito no projeto")
                texto = "\n".join(linhas)
                for proibido in ("rm -rf", "\x1b", "../", "\x00"):
                    self.assertNotIn(proibido, texto)
                self.assertLessEqual(len(linhas), 3)

    def test_cache_dentro_do_projeto_nao_e_gravado(self):
        self.registro(REG_CONFERIDA)
        for rel in ("cache-sdd", "sdd/novo/cache", "."):
            with self.subTest(cache=rel):
                antes = foto(self.proj)
                rc, linhas, _ = self.abre(env=dict(self.env_ab, SDD_OPEN_CACHE=str(self.proj / rel)))
                self.assertEqual(rc, 0)
                self.assertEqual(len(linhas), 1)
                self.assertEqual(foto(self.proj), antes, "nada escrito no projeto")
                self.assertFalse((self.proj / "cache-sdd").exists())
                self.assertFalse((self.proj / "sdd/novo").exists(), "nem a pasta é criada")

    def test_destino_do_cache_que_e_atalho_ou_pasta(self):
        self.registro(REG_CONFERIDA)
        self.abre()
        arq = next(self.cache.glob("ultima-versao-*"))
        alvo = self.proj / "sdd"
        for tipo in ("atalho para pasta do projeto", "pasta"):
            with self.subTest(destino=tipo):
                if arq.is_symlink() or arq.is_file():
                    arq.unlink()
                elif arq.is_dir():
                    shutil.rmtree(str(arq))
                if tipo == "pasta":
                    arq.mkdir()
                else:
                    try:
                        os.symlink(str(alvo), str(arq))
                    except (OSError, NotImplementedError):
                        continue
                antes = foto(self.proj)
                rc, linhas, _ = self.abre()
                self.assertEqual((rc, len(linhas)), (0, 1))
                self.assertEqual(foto(self.proj), antes, "nada escrito no projeto")
                if tipo == "pasta":
                    self.assertEqual(list(arq.iterdir()), [], "nada gravado dentro da pasta")

    def test_cache_com_ponto_ponto_que_cai_no_projeto(self):
        self.registro(REG_CONFERIDA)
        cam = os.path.join(str(self.tmp), "fora", "nao-existe", "..", "..", "proj", "c")
        rc, linhas, _ = self.abre(env=dict(self.env_ab, SDD_OPEN_CACHE=cam))
        self.assertEqual((rc, len(linhas)), (0, 1))
        self.assertFalse((self.proj / "c").exists(), "nem a pasta é criada no projeto")

    def test_opcao_sem_valor_nao_engole_a_seguinte(self):
        self.registro(REG_CONFERIDA)
        _, linhas, _ = self.abre("--skill", "sdd-brainstorm", "--versao", "--inicio")
        self.assertEqual(linhas, [self.frase("--inicio")])

    def test_matriz_dos_24_estados(self):
        # 3 da assinatura × 4 da versão × 2 da cópia; o pior caso são 3 linhas
        self.skill(".agents/skills", "sdd-roadmap", "1.7.2")
        regs = {"conferida": "versao: %s\nassinatura: conferida\ngravado: instalação 2026-12-01\n",
                "não conferida": "versao: %s\nassinatura: não conferida\ngravado: atualização 2026-12-01\n",
                "sem registro": None}
        versoes = {"em dia": ("v2.54.2", {}), "atrasado": ("v2.47.2", {}),
                   "falha": ("v2.54.2", {"SDD_OPEN_REMOTO": str(self.tmp / "nao-existe")}),
                   "desligada": ("v2.47.2", {"SDD_OPEN_CHECK_UPDATES": "0"})}
        for a, reg in regs.items():
            for v, (ver, extra) in versoes.items():
                for copia in ("1.7.2", "1.3.0"):
                    with self.subTest(assinatura=a, versao=v, carregada=copia):
                        if self.cache.exists():
                            shutil.rmtree(str(self.cache))
                        self.registro(reg % ver if reg else None)
                        rc, linhas, gasto = self.abre("--skill", "sdd-roadmap", "--versao", copia,
                                                      env=dict(self.env_ab, **extra))
                        self.assertEqual(rc, 0)
                        self.assertLess(gasto, 7.0)
                        atraso = reg is not None and v == "atrasado"
                        esperado = 1 + int(atraso) + int(copia != "1.7.2")
                        self.assertEqual(len(linhas), esperado, linhas)
                        self.assertTrue(linhas[0].startswith("🔏 " if a == "conferida" else "⚠️ Assinatura RDD"))
                        if atraso:
                            self.assertTrue(linhas[1].startswith("⚠️ SDD Open desatualizado"))
                        if copia != "1.7.2":
                            self.assertTrue(linhas[-1].startswith("⚠️ A sdd-roadmap que o agente carregou é a v1.3.0"))
                        if a == "conferida":
                            fim = {"em dia": " · em dia", "falha": " · versão nova: não deu para conferir agora",
                                   "desligada": " · aviso de versão desligado"}.get(v)
                            if fim:
                                self.assertTrue(linhas[0].endswith(fim), linhas[0])
                            else:
                                self.assertFalse(linhas[0].endswith(" · em dia"))

    def test_stdin_fechado_nao_pergunta(self):
        self.registro(REG_CONFERIDA)
        r = subprocess.run([BASH, str(self.proj / "sdd/bin/abertura.sh")], cwd=str(self.proj), env=self.env_ab,
                           stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", timeout=30)
        self.assertEqual(r.returncode, 0)


# ── AT-009 ─────────────────────────────────────────────────────────────────────────────────────────
class Documentos(unittest.TestCase):
    PT = ("docs/pt-BR/guia-do-aluno.md", "docs/pt-BR/upgrade.md", "README.pt-BR.md")
    EN = ("docs/upgrade.md", "README.md")

    def test_descrevem_a_linha_e_cada_aviso(self):
        for rel in self.PT:
            t = (RAIZ / rel).read_text(encoding="utf-8")
            with self.subTest(doc=rel):
                self.assertIn("abertura", t)
                self.assertIn("desatualizado", t)
                self.assertIn("carregou", t)
        for rel in self.EN:
            t = (RAIZ / rel).read_text(encoding="utf-8")
            with self.subTest(doc=rel):
                self.assertIn("opening line", t)
                self.assertIn("out of date", t)
                self.assertIn("loaded", t)

    def test_nada_promete_prova(self):
        for rel, marca, proibidas in [(r, "abertura", ("segur", "garant", "prova ")) for r in self.PT] + \
                                     [(r, "opening line", ("secure", "guarantee", "proves")) for r in self.EN]:
            t = (RAIZ / rel).read_text(encoding="utf-8")
            for par in t.split("\n\n"):
                if marca not in par:
                    continue
                with self.subTest(doc=rel, trecho=par[:60]):
                    for p in proibidas:
                        self.assertNotIn(p, par.lower())

    def test_new_session_e_release_nao_repetem_o_aviso(self):
        ns = (SKILLS / "sdd-new-session/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Se a abertura desta resposta já mostrou o aviso de SDD Open\n   desatualizado, não repita.", ns)
        cf = (SKILLS / "sdd-release/references/como-falar.md").read_text(encoding="utf-8")
        self.assertIn("só se a abertura da skill ainda não mostrou o aviso de SDD Open\ndesatualizado", cf)


# ── AT-010 ─────────────────────────────────────────────────────────────────────────────────────────
class Regressao(Sandbox):
    def test_auditor_nao_piora_nenhuma_skill(self):
        env = dict(self.env, SDD_HOME=str(self.tmp / "sddhome"))
        for d in pastas_de_skill():
            with self.subTest(skill=d.name):
                rc, out, _ = self.roda(["python3", "-I", RAIZ / "sdd/bin/seguranca-skill.py", "--sem-registro", d], RAIZ, env=env)
                self.assertIn(rc, (0, 1), out)
                self.assertLessEqual(rc, AUDITOR_ANTES.get(d.name, 0), out)

    def test_frase_da_f55_sem_curto_continua_calada(self):
        p = self.tmp / "p"
        self.escreve(p, "sdd/open-instalado.txt", REG_CONFERIDA)
        rc, out, _ = self.roda([BASH, RAIZ / "sdd/bin/assinatura-frase.sh", "--raiz", p], self.tmp)
        self.assertEqual((rc, out), (0, ""))
        rc, out, _ = self.roda([BASH, RAIZ / "sdd/bin/assinatura-frase.sh", "--curto", "--raiz", p], self.tmp)
        self.assertEqual(out, "🔏 SDD Open v2.54.2 · Assinatura RDD conferida na instalação em 01/12/2026\n")


if __name__ == "__main__":
    unittest.main()
