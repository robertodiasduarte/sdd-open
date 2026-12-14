"""F73: projeto atrasado chega à versão atual (DEFINE_UPGRADE_PROJETO_ATRASADO, AT-001 a AT-008).

- AT-001 a AT-003: o projeto é montado da tag v2.47.2 do próprio clone (`git archive`, molde do `PacoteReal` da F22),
  com a fila criada pelo gravador da v2.47.2 num remoto local; o `upgrade` é o desta árvore. No CI, sem a tag, falha.
- AT-004 e AT-005: pacote de teste (`copia_pacote` da F22, VERSION v9.8.6) e "repositório público" local com tags
  (`SDD_OPEN_REMOTO`); a foto do projeto antes e depois.
- AT-006: `roadmap.sh decisoes --na-ficha` sobre uma fila de teste (remoto temporário da F38).
- AT-007 e AT-008: o texto da `sdd-roadmap` e as páginas "Atualize seu SDD Open".
AT-009 é a suíte inteira (o `cmd` do Verify Gate).
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox, apaga, caminho_bash
import test_f38_ficha_da_frente as f38
from test_f22_versao import copia_pacote, sha

TAG = os.environ.get("SDD_F73_TAG") or "v2.47.2"   # costura só para o teste do ramo de falha (AT-003)
NO_CI = os.environ.get("GITHUB_ACTIONS") == "true"
LIB = RAIZ / "bin" / "lib" / "versao.sh"
EDITADO = ".agents/skills/sdd-roadmap/SKILL.md"   # mudou depois da v2.47.2 e não é o gravador
SKILL = RAIZ / ".agents" / "skills" / "sdd-roadmap" / "SKILL.md"
DOCS = RAIZ / "docs"
FILA_VAZIA = "# Roadmap\n\nformato: 1\n"


def versao_desta_arvore(teste: Sandbox) -> str:
    rc, out, err = teste.roda([BASH, "-c", '. "$1"; versao_do_pacote "$2"; printf "%s\\n" "$VERSAO_PKG"', "x",
                               caminho_bash(LIB), caminho_bash(RAIZ)], teste.tmp)
    teste.assertEqual(rc, 0, out + err)
    return out.strip()


# ── AT-001 a AT-003 ──────────────────────────────────────────────────────────────────────────────────────────────────
class SaltoDaV2472(Sandbox):
    """Projeto instalado pelo init da v2.47.2, com a fila da v2.47.2 no remoto e 1 arquivo do pacote editado."""

    def setUp(self):
        super().setUp()
        rc, _, _ = self.roda(["git", "-C", str(RAIZ), "rev-parse", "-q", "--verify", "refs/tags/%s^{commit}" % TAG], RAIZ)
        if rc != 0:
            motivo = ("sem a tag %s aqui (cópia de git archive, ou clone sem tags): o salto real só roda no CI e na "
                      "máquina de quem mantém" % TAG)
            if NO_CI:
                self.fail("AT-003: no CI a tag %s tem de existir (o publish-gate faz fetch-depth: 0); %s" % (TAG, motivo))
            self.skipTest(motivo)
        velho = self.tmp / "velho.tar"
        rc, out, err = self.roda(["git", "-C", str(RAIZ), "archive", "--prefix=sdd-open-%s/" % TAG, "-o", str(velho),
                                  TAG], self.tmp)
        self.assertEqual(rc, 0, out + err)
        rc, out, err = self.roda(["tar", "-xf", velho.name], self.tmp)
        self.assertEqual(rc, 0, out + err)
        self.velho = self.tmp / ("sdd-open-%s" % TAG)
        # o remoto (bare) e o projeto, na main
        self.bare = self.tmp / "origem.git"
        self.git(self.tmp, "init", "-q", "--bare", str(self.bare))
        self.git(self.bare, "symbolic-ref", "HEAD", "refs/heads/main")
        p = self.repo("projeto")
        self.git(p, "checkout", "-q", "-b", "main")
        self.git(p, "commit", "-q", "--allow-empty", "-m", "raiz")
        self.git(p, "remote", "add", "origin", str(self.bare))
        rc, out, err = self.roda([BASH, self.velho / "bin/sdd-open.sh", "init", "--yes", "--vendors", "claude"], p)
        # AT-003: o init da v2.47.2 que falha reprova sempre (no CI e fora dele); nunca vira pulo
        self.assertEqual(rc, 0, "AT-003: o init da %s saiu %d\n%s" % (TAG, rc, out + err))
        self.commit(p, "instala %s" % TAG)
        self.git(p, "push", "-q", "origin", "main")
        # a fila nasce antes do upgrade, pelo gravador da v2.47.2 instalado no projeto
        fila = self.escreve(self.tmp, "fila.md", FILA_VAZIA)
        for args in (["criar", "--de", str(fila)], ["incluir", "F1", "--nome", "Loja", "--features", "F1_LOJA"]):
            rc, out, err = self.roda([BASH, p / "sdd/bin/roadmap-gravar.sh", *args, "--push"], p)
            self.assertEqual(rc, 0, "gravador da %s: %s\n%s" % (TAG, " ".join(args), out + err))
        self.git(p, "fetch", "-q", "origin")
        # 1 arquivo do pacote editado e commitado numa frente (o hook do pacote recusa commit direto na main)
        self.git(p, "switch", "-q", "-c", "trabalho")
        alvo = p / EDITADO
        alvo.write_text(alvo.read_text(encoding="utf-8") + "\nMINHA_EDICAO_F73\n", encoding="utf-8")
        self.commit(p, "edito a skill")
        self.p = p
        self.sha_editado = sha(alvo)
        self.commits = self.git(p, "rev-list", "--count", "HEAD").strip()
        rc, out, err = self.roda([BASH, RAIZ / "bin/sdd-open.sh", "upgrade", "--yes"], p)
        self.rc_up, self.out_up = rc, out + err
        self.vk = versao_desta_arvore(self)

    def test_at001_salto_num_upgrade_so(self):
        p, out = self.p, self.out_up
        self.assertEqual(self.rc_up, 0, out)
        self.assertIn("RESULTADO: ATUALIZADO, 1 PARA MESCLAR", out)
        # o editado ficou byte a byte; a versão nova (a do pacote) e o diff ao lado
        self.assertEqual(sha(p / EDITADO), self.sha_editado)
        up = p / "sdd/upgrade" / self.vk
        self.assertEqual((up / (EDITADO + ".novo")).read_bytes(), (RAIZ / EDITADO).read_bytes())
        self.assertTrue((up / (EDITADO + ".diff")).is_file())
        # registro na versão do pacote, e cada instalável não editado igual ao do pacote
        reg = (p / "sdd/open-instalado.txt").read_text(encoding="utf-8")
        self.assertIn("versao: %s\n" % self.vk, reg)
        n = 0
        for ln in reg.splitlines():
            if not re.match(r"[0-9a-f]{64}  ", ln) or ln[66:] == EDITADO:
                continue
            n += 1
            with self.subTest(arquivo=ln[66:]):
                self.assertEqual(sha(p / ln[66:]), ln[:64])
                if (RAIZ / ln[66:]).is_file():
                    self.assertEqual(sha(p / ln[66:]), sha(RAIZ / ln[66:]))
        self.assertGreater(n, 100)
        # nada commitado, nada no índice
        self.assertEqual(self.git(p, "rev-list", "--count", "HEAD").strip(), self.commits)
        self.assertEqual(self.git(p, "diff", "--cached", "--name-only").strip(), "")

    def test_at002_decisao_depois_do_salto(self):
        p = self.p
        self.assertEqual(self.rc_up, 0, self.out_up)
        gravar = p / "sdd/bin/roadmap-gravar.sh"
        rc, out, err = self.roda([BASH, gravar, "decisao"], p)
        self.assertEqual(rc, 64, out + err)
        self.assertIn("decisao pede o <ID> da frente e --texto", out + err)
        self.assertNotIn("verbo desconhecido", out + err)
        self.assertNotIn("remoto origin", out + err)
        rc, out, err = self.roda([BASH, gravar, "decisao", "F1", "--texto", "a loja abre com 3 produtos", "--push"], p)
        self.assertEqual(rc, 0, out + err)
        self.git(p, "fetch", "-q", "origin")
        gravado = self.tmp / "F1-decisoes.md"
        gravado.write_text(self.git(p, "show", "origin/main:sdd/decisoes/F1.md"), encoding="utf-8")
        self.assertIn("· proposta · a loja abre com 3 produtos", gravado.read_text(encoding="utf-8"))
        rc, out, err = self.roda([BASH, p / "sdd/bin/roadmap.sh", "decisoes", "--checar", gravado], p)
        self.assertEqual(rc, 0, out + err)


class SaltoNoCiSemTag(Sandbox):
    """AT-003: o ramo de falha roda de verdade — no CI, sem a tag, a classe do salto reprova, nunca pula."""

    def test_at003_no_ci_sem_a_tag_falha_em_vez_de_pular(self):
        env = dict(self.env, GITHUB_ACTIONS="true", SDD_F73_TAG="v0.0.0", PYTHONDONTWRITEBYTECODE="1")
        r = subprocess.run([sys.executable, "-B", "-m", "unittest", "-v", "test_f73_upgrade_atrasado.SaltoDaV2472"],
                           cwd=str(RAIZ / "tests"), env=env, capture_output=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=120)
        saida = r.stdout + r.stderr
        self.assertNotEqual(r.returncode, 0, saida)
        self.assertIn("FAILED", saida)
        self.assertIn("a tag v0.0.0 tem de existir", saida)
        self.assertNotIn("skipped", saida)


# ── AT-004 e AT-005 ──────────────────────────────────────────────────────────────────────────────────────────────────
class PacoteAtrasado(Sandbox):
    """Pacote v9.8.6 (pasta ou raiz de clone) contra um "repositório público" local com tags."""

    VERSAO = "v9.8.6"

    @classmethod
    def setUpClass(cls):
        import tempfile
        cls._base = Path(tempfile.mkdtemp(prefix="sdd-open-f73-")).resolve()
        cls.pkg = copia_pacote(cls._base / "pacote", cls.VERSAO)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(str(cls._base), ignore_errors=True)

    def cli(self, cwd: Path, *args: str, env: dict | None = None, pkg: Path | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, (pkg or self.pkg) / "bin/sdd-open.sh", *args], cwd, env=env)
        return rc, out + err

    def remoto(self, *tags: str) -> Path:
        r = self.repo("remoto-%d" % len(list(self.tmp.glob("remoto-*"))))
        self.git(r, "commit", "-q", "--allow-empty", "-m", "x")
        for t in tags:
            self.git(r, "tag", t)
        return r

    def ligada(self, remoto: Path) -> dict:
        return dict(self.env, SDD_OPEN_CHECK_UPDATES="1", SDD_OPEN_REMOTO=str(remoto))

    def projeto(self, nome: str = "projeto", instalado: bool = False) -> Path:
        p = self.repo(nome)
        self.escreve(p, "README.md", "projeto\n")
        self.commit(p, "raiz")
        self.git(p, "remote", "add", "origin", str(self.tmp / "nao-existe.git"))
        if instalado:   # o init com a checagem desligada (o padrão da suíte), commitado
            rc, out = self.cli(p, "init", "--yes", "--vendors", "claude")
            self.assertEqual(rc, 0, out)
            self.commit(p, "instala")
        return p

    def foto(self, p: Path) -> dict:
        arq = {}
        for raiz, dirs, nomes in os.walk(str(p)):
            dirs[:] = [d for d in dirs if d != ".git"]
            for n in nomes:
                q = Path(raiz) / n
                arq[str(q.relative_to(p))] = q.read_bytes()
        return {"arquivos": arq, "config": (p / ".git/config").read_bytes(),
                "indice": self.git(p, "ls-files", "--stage"),
                "status": self.git(p, "status", "--porcelain", "--untracked-files=all"),
                "head": self.git(p, "rev-parse", "HEAD")}

    def clone_do_pacote(self) -> Path:
        c = self.tmp / "sdd-open"
        shutil.copytree(str(self.pkg), str(c))
        self.git(c, "init", "-q")
        self.commit(c, "pacote")
        return c

    # AT-004 ─────────────────────────────────────────────────────────────────────────────────────────────────────────
    def test_at004_pacote_atrasado_para_sem_escrever(self):
        env = self.ligada(self.remoto("v9.8.5", "v9.8.6", "v9.8.7"))
        instalado = self.projeto("instalado", instalado=True)
        novo = self.projeto("novo")
        clone = self.clone_do_pacote()
        casos = [(instalado, ("upgrade", "--yes")), (instalado, ("upgrade", "--dry-run")),
                 (novo, ("init", "--yes", "--vendors", "claude")), (novo, ("init", "--dry-run", "--vendors", "claude"))]
        for pkg, conserto in ((self.pkg, "/tag/v9.8.7"), (clone, "checkout publicada")):
            for p, args in casos:
                with self.subTest(pacote=pkg.name, args=args):
                    antes = self.foto(p)
                    rc, out = self.cli(p, *args, env=env, pkg=pkg)
                    self.assertEqual(rc, 64, out)
                    self.assertIn("🛑 este pacote (v9.8.6) está atrás da última versão publicada (v9.8.7): o %s "
                                  "instalaria a versão velha. Nada foi escrito." % args[0], out)
                    self.assertIn("RESULTADO: ERRO", out)
                    self.assertIn(conserto, out)
                    self.assertIn("SDD_OPEN_CHECK_UPDATES=0", out)
                    self.assertEqual(self.foto(p), antes, "o projeto mudou")
        # a pasta aponta para a Release da versão publicada; o clone, para os comandos do git
        rc, out = self.cli(instalado, "upgrade", "--yes", env=env)
        self.assertIn("https://github.com/robertodiasduarte/sdd-open/releases/tag/v9.8.7", out)
        self.assertNotIn("checkout publicada", out)
        rc, out = self.cli(instalado, "upgrade", "--yes", env=env, pkg=clone)
        self.assertIn("git -C %s fetch" % caminho_bash(clone), out)
        self.assertNotIn("/releases/tag/", out)

    # AT-005 ─────────────────────────────────────────────────────────────────────────────────────────────────────────
    def compara_com_desligada(self, p: Path, args: tuple, env: dict) -> tuple[str, str]:
        """Roda `args` com a checagem desligada e com `env`, sobre a mesma cópia do projeto (mesmo caminho), e
        devolve as duas saídas depois de conferir o exit e a foto."""
        reserva = self.tmp / ("reserva-" + p.name)
        shutil.copytree(str(p), str(reserva), symlinks=True)
        rc0, out0 = self.cli(p, *args, env=dict(self.env, SDD_OPEN_CHECK_UPDATES="0"))
        foto0 = self.foto(p)
        apaga(p)
        shutil.copytree(str(reserva), str(p), symlinks=True)
        apaga(reserva)
        rc1, out1 = self.cli(p, *args, env=env)
        self.assertEqual(rc1, rc0, out0 + "\n----\n" + out1)
        self.assertEqual(self.foto(p), foto0, "a foto do projeto difere da execução com a checagem desligada")
        return out0, out1

    def test_at005_nao_conferida_uma_linha_e_segue(self):
        env = self.ligada(self.tmp / "remoto-que-nao-existe.git")
        casos = [(self.projeto("instalado", instalado=True), ("upgrade", "--yes")),
                 (self.projeto("novo"), ("init", "--yes", "--vendors", "claude"))]
        for p, args in casos:
            with self.subTest(args=args):
                out0, out1 = self.compara_com_desligada(p, args, env)
                linhas = [l for l in out1.splitlines() if l.startswith("ℹ️  versão do pacote: não conferida — ")]
                self.assertEqual(len(linhas), 1, out1)
                self.assertNotIn("versão do pacote:", out0)
                self.assertNotIn("🛑", out1)

    def test_at005_desligada_pelo_config_e_em_dia_dao_a_mesma_saida(self):
        atrasado = self.remoto("v9.8.6", "v9.8.7")
        p = self.projeto("instalado", instalado=True)
        cfg = p / "sdd/config.yaml"
        texto = cfg.read_text(encoding="utf-8")
        self.assertIn("\nopen:\n  check_updates: true\n", texto)
        cfg.write_text(texto.replace("\nopen:\n  check_updates: true\n", "\nopen:\n  check_updates: false\n"),
                       encoding="utf-8")
        self.commit(p, "desliga a checagem")
        out0, out1 = self.compara_com_desligada(p, ("upgrade", "--yes"), self.ligada(atrasado))
        self.assertEqual(out1, out0)
        q = self.projeto("em-dia", instalado=True)
        out0, out1 = self.compara_com_desligada(q, ("upgrade", "--yes"), self.ligada(self.remoto("v9.8.5", "v9.8.6")))
        self.assertEqual(out1, out0)


# ── AT-006 ───────────────────────────────────────────────────────────────────────────────────────────────────────────
DECISOES_F1 = (
    "# F1 Loja\r\n\r\n## Objetivo\r\n\r\nVender.\r\n\r\n## Decisões\r\n\r\n"
    "<!-- O que já foi decidido, com a data. -->\r\n\r\n"
    "- usar markdown\r\n  no editor\r\n* sem   banco\r\n1. publicar às 9h\r\n\r\n"
    "Parágrafo solto sobre o tema.\r\n\r\n"
    "- <!-- só comentário -->\r\n\r\n"
    "```text\r\n## dentro da cerca\r\n```\r\n\r\n"
    "- depois da cerca\r\n\r\n"
    "## Perguntas abertas\r\n\r\n- isto não é decisão\r\n"
)
DECISOES_F2 = "# F2 Blog\n\n## Decisões\n\n<!-- O que já foi decidido,\ncom a data. -->\n\n## Perguntas abertas\n\nnada\n"


class DecisoesNaFicha(f38.Base):
    def le(self, *args: str, cwd: Path | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, f38.LER, "decisoes", "--na-ficha", *args], cwd or self.a)
        return rc, out + err

    def setUp(self):
        super().setUp()
        self.no_semente("sdd/frentes/F1.md", DECISOES_F1)
        self.no_semente("sdd/frentes/F2.md", DECISOES_F2)

    def test_at006_lista_itens_e_contagem_do_registro(self):
        antes = self.foto(self.a)
        rc, out = self.le()
        self.assertEqual(rc, 0, out)
        itens = [l for l in out.splitlines() if l.startswith("F")]
        self.assertEqual(itens, [
            "F1 · 1 · usar markdown no editor",
            "F1 · 2 · sem banco",
            "F1 · 3 · publicar às 9h",
            "F1 · 4 · Parágrafo solto sobre o tema.",
            "F1 · 5 · ```text ## dentro da cerca ```",
            "F1 · 6 · depois da cerca",
            "F1: 0 decisão(ões) no registro sdd/decisoes/F1.md",
        ])
        self.assertNotIn("O que já foi decidido", out)
        self.assertNotIn("isto não é decisão", out)
        self.assertIn("RESULTADO: OK", out)
        self.assertEqual(self.foto(self.a), antes, "a pasta de trabalho ou o git mudou")
        # a contagem vem do registro da frente (dec.ler)
        self.no_semente("sdd/decisoes/F1.md", "# Decisões da frente F1\n\n"
                        "- DEC-1 · 2026-12-01 · proposta · um\n- DEC-2 · 2026-12-02 · decidida por Ana · dois\n")
        rc, out = self.le("F1")
        self.assertEqual(rc, 0, out)
        self.assertIn("F1: 2 decisão(ões) no registro sdd/decisoes/F1.md", out)

    def test_at006_titulo_em_comentario_e_cerca_maior_nao_cortam_a_secao(self):
        # revisão externa R1 e R2: "## " dentro de comentário de várias linhas, e "```" dentro de cerca de 4 crases,
        # não acabam a seção; o comentário não vaza para o item
        self.no_semente("sdd/frentes/F3.md", "# F3\n\n## Decisões\n\n- primeira\n\n<!--\n## Notas\nrascunho\n-->\n\n"
                        "- segunda\n\n````\n```\n## Exemplo\n````\n\n- terceira\n\n## Perguntas abertas\n\n- fora\n")
        rc, out = self.le("F3")
        self.assertEqual(rc, 0, out)
        itens = [l for l in out.splitlines() if l.startswith("F3 · ")]
        self.assertEqual(itens[:2], ["F3 · 1 · primeira", "F3 · 2 · segunda"], out)
        self.assertEqual(itens[-1], "F3 · %d · terceira" % len(itens), out)
        self.assertNotIn("<!--", out)
        self.assertNotIn("rascunho", out)
        self.assertNotIn("fora", out)

    def test_at006_comentario_dentro_da_cerca_fica_no_item(self):
        # revisão externa, rodada 2, N1: o "<!-- -->" dentro de um bloco de código é texto do bloco, não comentário
        self.no_semente("sdd/frentes/F4.md", "# F4\n\n## Decisões\n\n- antes\n\n```html\n<!-- exemplo -->\n```\n\n"
                        "- depois <!-- some --> fica\n\n## Fim\n")
        rc, out = self.le("F4")
        self.assertEqual(rc, 0, out)
        itens = [l for l in out.splitlines() if l.startswith("F4 · ")]
        self.assertEqual(itens, ["F4 · 1 · antes", "F4 · 2 · ```html <!-- exemplo --> ```", "F4 · 3 · depois fica"], out)

    def test_at006_exits(self):
        antes = self.foto(self.a)
        rc, out = self.le("F2")   # ficha só com o comentário do molde
        self.assertEqual(rc, 10, out)
        self.assertIn("RESULTADO: NADA A FAZER", out)
        self.assertNotIn("F2 · ", out)
        rc, out = self.le("F9")   # sem ficha na padrão
        self.assertEqual(rc, 11, out)
        for args in (("../x",), ("--checar", str(self.tmp / "x.md"))):
            rc, out = self.le(*args)
            self.assertEqual(rc, 64, "%s: %s" % (args, out))
            self.assertIn("RESULTADO: ERRO DE USO", out)
        self.assertEqual(self.foto(self.a), antes, "a pasta de trabalho ou o git mudou")
        # sem fila na padrão
        vazio = self.repo("sem-fila")
        self.escreve(vazio, "README.md", "x\n")
        self.commit(vazio, "x")
        self.git(vazio, "branch", "-M", "main")
        rc, out = self.le(cwd=vazio)
        self.assertEqual(rc, 11, out)
        self.assertNotIn("Traceback", out)


# ── AT-007 e AT-008 ──────────────────────────────────────────────────────────────────────────────────────────────────
def secao(texto: str, titulo: str, nivel: str) -> str:
    i = texto.index(nivel + " " + titulo)
    resto = texto[i + 1:]
    m = re.search(r"^%s " % re.escape(nivel), resto, flags=re.M)
    return resto[:m.start()] if m else resto


class TextosDaFrente(unittest.TestCase):
    def test_at007_modo_da_sdd_roadmap(self):
        texto = SKILL.read_text(encoding="utf-8")
        self.assertIn('version: "1.10.0"', texto)
        modo = re.sub(r"\s+", " ", secao(texto, "Decisões que estão nas fichas", "###"))
        for frase in ("roadmap.sh decisoes --na-ficha", "o que já está no registro não é proposto de novo",
                      "uma decisão por vez", "**sem** `--push`", "regra de toda gravação", "`--decidida --por <quem>`",
                      "primeiro nome ou o papel", "nunca o nome completo de terceiro",
                      "nunca edite nem apague o texto da ficha"):
            with self.subTest(frase=frase):
                self.assertIn(frase, modo)

    def test_at008_paginas_atualize(self):
        paginas = {
            "pt": (DOCS / "pt-BR/atualize-seu-sdd-open.md", "../update-your-sdd-open.md", "upgrade.md#os-comandos",
                   "Pacote atrasado", DOCS / "pt-BR/upgrade.md", "atualize-seu-sdd-open.md"),
            "en": (DOCS / "update-your-sdd-open.md", "pt-BR/atualize-seu-sdd-open.md", "upgrade.md#the-commands",
                   "Package behind", DOCS / "upgrade.md", "update-your-sdd-open.md"),
        }
        for lingua, (pag, outra, comandos, atrasado, upgrade, link) in paginas.items():
            with self.subTest(lingua=lingua):
                texto = pag.read_text(encoding="utf-8")
                self.assertIn("(%s)" % outra, texto.splitlines()[2])   # o link da outra língua na 2ª linha não vazia
                self.assertIn(comandos, texto)
                self.assertIn("sdd-open.sh upgrade --dry-run", texto)
                self.assertIn("v2.55.0", texto)
                self.assertIn(atrasado, texto)
                self.assertIn("SDD_OPEN_CHECK_UPDATES=0", texto)
                # o texto pronto: um bloco text, até 600 caracteres, com o link da página
                pronto = re.findall(r"```text\n(.*?)```", texto, flags=re.S)
                self.assertEqual(len(pronto), 1, texto)
                self.assertLessEqual(len(pronto[0].strip()), 600)
                self.assertIn("docs/" + ("pt-BR/" if lingua == "pt" else "") + pag.name, pronto[0])
                # o upgrade.md da mesma língua aponta para a página e tem a seção do pacote atrasado
                up = upgrade.read_text(encoding="utf-8")
                self.assertIn("(%s)" % link, up)
                self.assertIn("## " + atrasado, up)
                self.assertIn("SDD_OPEN_CHECK_UPDATES=0", secao(up, atrasado, "##"))


if __name__ == "__main__":
    unittest.main()
