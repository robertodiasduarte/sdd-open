"""F36S6 — rodada semanal do app publicado, com aviso só quando piora (DEFINE_F36S6_SEGURANCA_APP_CONTINUO).

Um teste por AT (test_at0NN_*). Os de ponta a ponta usam o servidor local da S1/S2 (tests/test_f36_seguranca_app.py):
a "última publicação" é um relatório gravado em sdd/reports/evidence/F99_BASE/ do projeto temporário, e a rodada
semanal grava o dela numa pasta fora do projeto. Os da regra fixa trocam o seguranca-app.sh por um falso que só copia
um relatório pronto (SDD_SEGURANCA_APP), para cobrir cada combinação de nota e de achados novos.
SDD_SEGURANCA_SEMANAL troca o script testado (baseline vermelho e sabotagens, LM-009).
"""
from __future__ import annotations

import json
import os
import re
import stat
from pathlib import Path

import test_f36_seguranca_app as s1   # só os módulos: importar as classes rodaria os testes deles de novo
import test_f36s5_didatico as s5
from apoio import BASH, RAIZ, SEM_SYMLINK, WINDOWS

SEMANAL = Path(os.environ.get("SDD_SEGURANCA_SEMANAL") or (RAIZ / "sdd/bin/seguranca-semanal.sh"))
MODELO = RAIZ / "sdd/templates/workflows/seguranca-semanal.yml"
CATALOGO = s5.CATALOGO
NOMES = ("pedidos", "clientes", "auditoria", "fechar_pedido", "avatares")   # os nomes do banco da fixture supabase
MARCA = re.compile(r"<!-- sdd-seguranca-semanal:[0-9a-f]{16} -->")
EXECUCAO = "https://github.com/aluno-exemplo/app-exemplo/actions/runs/123"
FALSO = """#!/usr/bin/env bash
out=""
while [ $# -gt 0 ]; do
  case "$1" in --saida) out="$2"; shift 2 ;; *) shift ;; esac
done
[ -n "$FAKE_REL" ] && cat "$FAKE_REL" > "$out"
exit "${FAKE_RC:-0}"
"""


def relatorio(resultado="ACHADOS", nota="C", achados="A13-csp,A13-hsts", anterior="2026-11-30T10:00:00Z",
              nota_ant="A+", novos="-", grav=(0, 0, 0), parcial=False) -> str:
    """Um relatório com as 4 linhas de máquina, como o seguranca-app.sh 1.4.0 grava."""
    return "\n".join([
        "# Conferência do app publicado", "", "resultado: %s" % resultado,
        "data: 2026-12-01T10:00:00Z · commit: abc1234 · seguranca-app 1.4.0",
        "url: https://app.example.com/ · requisições: 12 de 30",
        "nota: %s%s · por presença (o que um verificador público de cabeçalhos daria): A" % (nota, " (parcial)" if parcial else ""),
        "por que esta nota: %s — teste" % nota,
        "conferencia: v1 · achados=%s · limpeza=- · sem-conferir=-" % achados,
        "comparacao: v1 · anterior=%s · nota-anterior=%s · novos=%s · novos-gravidade=alta:%d,media:%d,baixa:%d" % (
            anterior, nota_ant, novos, *grav), ""])


class Base(s5.Base):
    def semanal(self, p, *extra: str, pasta: Path | None = None, env: dict | None = None):
        d = pasta or (self.tmp / ("rodada%d" % self.n))
        cmd = [BASH, SEMANAL, "rodada", "--raiz", p, "--dir", d, "--catalogo", CATALOGO, *extra]
        rc, out, err = self.roda(cmd, p, env=env) if env else self.roda(cmd, p)
        return rc, out + err, d

    def le(self, d: Path, nome: str) -> str:
        f = d / nome
        return f.read_text(encoding="utf-8") if f.exists() else ""

    def com_falso(self, texto: str | None, *extra: str, rc_app: int = 1):
        """A rodada com o seguranca-app.sh trocado por um que só copia `texto` para o --saida."""
        falso = self.escreve(self.tmp, "falso/seguranca-app.sh", FALSO)
        rel = self.escreve(self.tmp, "falso/rel%d.md" % self.n, texto or "")
        self.n += 1
        p = self.repo("falso%d" % self.n)
        env = dict(self.env, SDD_SEGURANCA_APP=str(falso), FAKE_REL=str(rel) if texto is not None else "",
                   FAKE_RC=str(rc_app))
        return self.semanal(p, *extra, env=env)

    def base_e_agora(self, antes: dict, depois: dict, banco: dict | None = None):
        """Publicação com `antes` (o relatório versionado), depois o host muda para `depois` e a rodada roda."""
        s = self.servidor(antes)
        p = self.projeto(s.base + "/")
        rc, out, _ = self.confere(p, feature="F99_BASE")
        self.assertIn(rc, (0, 1, 2), out)
        s.dados = depois
        return (*self.semanal(p, "--execucao", EXECUCAO), s, p)


class RegraPiorou(Base):
    def test_at001_nota_caiu_avisa_e_o_resto_nao(self):
        rc, out, d, s, _ = self.base_e_agora(s1.caso("correto"), s1.caso("origem"))
        self.assertEqual(rc, 10, out)
        self.assertIn("RESULTADO: AVISO", out)
        rel = self.le(d, "APP_PUBLICADO.md")
        nota_base = re.search(r"(?m)^comparacao: v1 · anterior=\S+ · nota-anterior=(A\+|A|B) · ", rel)
        self.assertTrue(nota_base, rel)
        self.assertEqual(self.le(d, "TITULO.txt").strip(), "Segurança do app: a nota caiu de %s para C" % nota_base.group(1))
        for antes, depois in (("origem", "origem"), ("origem", "correto")):     # igual e melhor: sem aviso
            with self.subTest(antes=antes, depois=depois):
                rc, out, d, _, _ = self.base_e_agora(s1.caso(antes), s1.caso(depois))
                self.assertEqual(rc, 0, out)
                self.assertIn("RESULTADO: SEM AVISO", out)
                self.assertFalse((d / "TITULO.txt").exists())
                self.assertFalse((d / "ISSUE.md").exists())

    def test_at001_regra_fixa_nas_combinacoes(self):
        casos = (  # (relatório, rc esperado, trecho do título)
            (relatorio(nota="C", nota_ant="B"), 10, "a nota caiu de B para C"),
            (relatorio(nota="C", nota_ant="C", novos="A13-csp", grav=(0, 1, 0)), 10, "1 problema(s) novo(s)"),
            (relatorio(nota="C", nota_ant="C"), 0, None),
            (relatorio(nota="B", nota_ant="C"), 0, None),
            (relatorio(nota="C", nota_ant="B", parcial=True), 10, "a nota caiu de B para C"),   # (parcial) não conta
            (relatorio(nota="A", nota_ant="A", achados="-", novos="-"), 0, None),               # limpeza não é novo
            (relatorio(nota="F", nota_ant="-"), 0, None),                    # sem nota anterior legível: só os novos
            (relatorio(nota="F", nota_ant="-", novos="A13-csp", grav=(0, 1, 0)), 10, "1 problema(s) novo(s)"),
        )
        for texto, esperado, trecho in casos:
            with self.subTest(trecho=trecho, esperado=esperado):
                rc, out, d = self.com_falso(texto)
                self.assertEqual(rc, esperado, out)
                if trecho:
                    self.assertIn(trecho, self.le(d, "TITULO.txt"))


class PrimeiraEChave(Base):
    def test_at002_sem_anterior_avisa_so_com_achado(self):
        s = self.servidor(s1.caso("origem"))
        p = self.projeto(s.base + "/")
        rc, out, d = self.semanal(p)
        self.assertEqual(rc, 10, out)
        self.assertIn("primeira rodada semanal achou problema (nota C)", self.le(d, "TITULO.txt"))
        self.assertIn("| Problemas novos | 2 (gravidade alta: 0 · média: 2 · baixa: 0) |", self.le(d, "ISSUE.md"))
        s2 = self.servidor(s1.caso("correto"))
        p2 = self.projeto(s2.base + "/")
        rc, out, d = self.semanal(p2)
        self.assertEqual(rc, 0, out)
        self.assertFalse((d / "TITULO.txt").exists())
        rc, out, d = self.com_falso(relatorio(anterior="erro", nota_ant="-"))   # comparação com erro: como primeira
        self.assertEqual(rc, 10, out)
        self.assertIn("primeira rodada", self.le(d, "TITULO.txt"))

    def test_at002_chave_exposta_sempre_avisa(self):
        rc, out, d, _, _ = self.base_e_agora(s1.caso("forjado"), s1.caso("forjado"))   # nada novo, mesma nota
        self.assertEqual(rc, 10, out)
        self.assertIn("chave secreta exposta no site (nota F)", self.le(d, "TITULO.txt"))
        self.assertIn("/sdd-seguranca incidente", self.le(d, "ISSUE.md"))
        self.assertIn("| Problemas novos | 0 (gravidade alta: 0 · média: 0 · baixa: 0) |", self.le(d, "ISSUE.md"))


class DesligadaInconclusivaErro(Base):
    def test_at003_desligada_sem_pedido(self):
        s = self.servidor(s1.caso("correto"))
        p = self.projeto("")
        rc, out, d = self.semanal(p)
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: DESLIGADA", out)
        self.assertEqual(s.log, [])

    def test_at003_inconclusiva_sem_aviso(self):
        p = self.projeto("http://127.0.0.1:%d/" % s1.porta_fechada())
        rc, out, d = self.semanal(p)
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: INCONCLUSIVO", out)
        self.assertFalse((d / "TITULO.txt").exists())

    def test_at003_erro_de_verdade_sai_64(self):
        p = self.projeto("http://[::1]:x/")                       # slot preenchido e inválido
        rc, out, _ = self.semanal(p)
        self.assertEqual(rc, 64, out)
        self.assertIn("RESULTADO: ERRO", out)
        rc, out, _ = self.com_falso(None, rc_app=1)                # o script não gravou relatório
        self.assertEqual(rc, 64, out)
        p = self.repo("sem-app")
        env = dict(self.env, SDD_SEGURANCA_APP=str(self.tmp / "nao-existe.sh"))
        rc, out, _ = self.semanal(p, env=env)
        self.assertEqual(rc, 64, out)
        self.assertIn("seguranca-app.sh não está neste projeto", out)
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        rc, out, _ = self.semanal(p, pasta=p / "sdd/reports/rodada")   # --dir dentro de sdd/reports: recusado
        self.assertEqual(rc, 64, out)
        self.assertEqual(s.log, [])


class TextoDaIssue(Base):
    def test_at004_issue_curta_sem_nomes_nem_chave(self):
        d0 = s1.caso("supabase")
        d0["app"]["rotas"]["/app.js"]["corpo"] += 'const admin = "{{SERVICO}}";\n'   # S11: chave de serviço exposta
        b = self.servidor(d0["banco"])
        a = self.servidor(d0["app"], banco=b.base)
        p = self.projeto(a.base + "/", "127.0.0.1:%d" % b.porta)
        rc, out, d = self.semanal(p, "--execucao", EXECUCAO)
        self.assertEqual(rc, 10, out)
        titulo, corpo, rel = self.le(d, "TITULO.txt"), self.le(d, "ISSUE.md"), self.le(d, "APP_PUBLICADO.md")
        self.assertIn("chave secreta exposta", titulo)
        for nome in NOMES + ("127.0.0.1", a.base, b.base, s1.ANON, s1.SERVICO, "A11-js", "A01-tabela"):
            with self.subTest(nome=nome):
                self.assertNotIn(nome, titulo + corpo + out)
        for chave in (s1.ANON, s1.SERVICO):
            self.assertNotIn(chave, rel)                            # nem no relatório anexado
        self.assertIn(EXECUCAO, corpo)
        self.assertEqual(len(MARCA.findall(corpo)), 1)
        self.assertTrue(corpo.rstrip().endswith("-->"))

    def test_at004_link_e_marca(self):
        rc, out, d = self.com_falso(relatorio(nota="C", nota_ant="B"), "--execucao", "https://evil.example.com/x")
        self.assertEqual(rc, 10, out)
        corpo = self.le(d, "ISSUE.md")
        self.assertNotIn("evil", corpo)
        self.assertIn("aba Actions", corpo)
        rc, out, d2 = self.com_falso(relatorio(nota="C", nota_ant="B"), "--execucao", EXECUCAO)
        self.assertEqual(MARCA.findall(corpo), MARCA.findall(self.le(d2, "ISSUE.md")))    # mesmo estado, mesma marca
        rc, out, d3 = self.com_falso(relatorio(nota="C", nota_ant="B", achados="A13-csp,A14-cors"))
        self.assertNotEqual(MARCA.findall(corpo), MARCA.findall(self.le(d3, "ISSUE.md")))
        self.assertIn("| Nota na última publicação | B |", corpo)
        self.assertIn("| Nota agora | C |", corpo)
        rc, out, d4 = self.com_falso(relatorio(nota="C", nota_ant="C", novos="A13-csp,A14-cors", grav=(1, 1, 0)))
        self.assertIn("| Problemas novos | 2 (gravidade alta: 1 · média: 1 · baixa: 0) |", self.le(d4, "ISSUE.md"))


class IssueAberta(Base):
    def abertas(self, itens) -> Path:
        return self.escreve(self.tmp, "abertas%d.json" % self.n, itens if isinstance(itens, str) else json.dumps(itens))

    def test_at005_nao_repete_so_pela_conta_da_action(self):
        texto = relatorio(nota="C", nota_ant="B")
        rc, out, d = self.com_falso(texto)
        self.assertEqual(rc, 10, out)
        marca = MARCA.search(self.le(d, "ISSUE.md")).group(0)
        corpo = "texto\n\n%s" % marca
        for login in ("app/github-actions", "github-actions[bot]"):
            with self.subTest(login=login):
                arq = self.abertas([{"number": 7, "author": {"login": login, "is_bot": True}, "body": corpo}])
                rc, out, d = self.com_falso(texto, "--abertas", str(arq))
                self.assertEqual(rc, 0, out)
                self.assertIn("#7", out)
                self.assertFalse((d / "TITULO.txt").exists())
        ruins = (
            [{"number": 8, "author": {"login": "atacante", "is_bot": False}, "body": corpo}],   # S17: outra conta
            [{"number": 9, "author": {"login": "app/github-actions"}, "body": "outra coisa %s" % marca}],  # marca no meio
            [{"number": 10, "author": {"login": "github-actions", "is_bot": False}, "body": corpo}],    # login sem [bot]
            "isto não é json",
            {"number": 7},
            "[" + " " * (1024 * 1024 + 10) + "]",
        )
        for itens in ruins:
            with self.subTest(itens=str(itens)[:40]):
                rc, out, d = self.com_falso(texto, "--abertas", str(self.abertas(itens)))
                self.n += 1
                self.assertEqual(rc, 10, out)
                self.assertTrue((d / "TITULO.txt").exists())


class Publico(Base):
    def test_at006_repositorio_publico(self):
        texto = relatorio(nota="C", nota_ant="C")
        rc, out, d = self.com_falso(texto, "--publico")
        self.assertEqual(rc, 0, out)
        self.assertTrue(self.le(d, "APP_PUBLICADO.md").rstrip().endswith(
            "Este relatório é visível a qualquer pessoa: o repositório é público."))
        rc, out, d = self.com_falso(texto)
        self.assertEqual(self.le(d, "APP_PUBLICADO.md"), texto)
        for resultado in ("DESLIGADA", "INCONCLUSIVO"):                 # também sem nota (R2@codex, rodada 1)
            with self.subTest(resultado=resultado):
                rc, out, d = self.com_falso("# C\n\nresultado: %s\nmotivo: teste\n" % resultado, "--publico")
                self.assertEqual(rc, 0, out)
                self.assertTrue(self.le(d, "APP_PUBLICADO.md").rstrip().endswith("o repositório é público."))


class ModeloDeAction(s1.Base):
    def test_at007_permissao_gatilhos_e_pecas_presas(self):
        t = MODELO.read_text(encoding="utf-8")
        bloco = t.split("\npermissions:\n", 1)[1].split("\n\n", 1)[0]
        self.assertEqual(sorted(ln.strip() for ln in bloco.splitlines()), ["contents: read", "issues: write"])
        self.assertNotIn("write-all", t)
        self.assertEqual(t.count("permissions:"), 1)
        gatilhos = t.split("\non:\n", 1)[1].split("\n\n", 1)[0]
        self.assertEqual(re.findall(r"(?m)^  ([a-z_]+):", gatilhos), ["schedule", "workflow_dispatch"])
        self.assertRegex(gatilhos, r'cron: "\d{1,2} \d{1,2} \* \* [0-6]"')
        usos = re.findall(r"(?m)^\s*(?:- )?uses: (\S+)", t)
        self.assertEqual(len(usos), 2)
        for u in usos:
            self.assertRegex(u, r"^[a-z-]+/[a-z-]+@[0-9a-f]{40}$")
        self.assertIn("persist-credentials: false", t)
        run = t.split("run: |\n", 1)[1].split("\n      - uses:", 1)[0]
        self.assertNotIn("${{", run)                                  # S16: valores do evento só por env:
        self.assertIn("bash sdd/bin/seguranca-semanal.sh rodada", run)
        self.assertIn('if [ ! -f sdd/bin/seguranca-semanal.sh ]; then', run)
        self.assertIn("exit 0", run.split("fi", 1)[0])
        self.assertIn("APP_PUBLICADO.md", t.split("upload-artifact", 1)[1])
        for proibido in ("git push", "git commit", "contents: write", "pull_request"):
            self.assertNotIn(proibido, t)


class Instalar(s1.Base):
    def instala(self, p, *extra):
        return self.roda([BASH, SEMANAL, "instalar", "--raiz", p, *extra], p)

    def test_at008_instala_e_nunca_sobrescreve(self):
        p = self.repo("inst")
        rc, out, err = self.instala(p)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("RESULTADO: INSTALADO", out)
        wf = p / ".github/workflows/seguranca-semanal.yml"
        self.assertEqual(wf.read_bytes(), MODELO.read_bytes())
        wf.write_text("meu\n", encoding="utf-8")
        rc, out, err = self.instala(p)
        self.assertEqual(rc, 10, out + err)
        self.assertIn("NADA A FAZER", out)
        self.assertEqual(wf.read_text(encoding="utf-8"), "meu\n")
        semgit = self.tmp / "semgit"
        semgit.mkdir()
        rc, out, err = self.instala(semgit)
        self.assertEqual(rc, 64, out + err)
        self.assertFalse((semgit / ".github").exists())

    @s1.unittest.skipIf(*SEM_SYMLINK)
    def test_at008_atalho_nao_e_seguido(self):
        p = self.repo("inst-atalho")
        fora = self.tmp / "fora"
        fora.mkdir()
        (p / ".github").mkdir()
        os.symlink(str(fora), str(p / ".github/workflows"))
        rc, out, err = self.instala(p)
        self.assertEqual(rc, 10, out + err)
        self.assertEqual(list(fora.iterdir()), [])


class ContinuaIgual(s5.Base):
    def test_at009_saidas_pedidos_e_ficha_iguais_com_a_linha_nova(self):
        esperado = {"origem": (1, "C"), "correto": (0, None), "forjado": (2, "F"), "cors-refletido": (1, None)}
        for nome, (rc_esp, nota) in esperado.items():
            with self.subTest(caso=nome):
                rc, out, rel, s, _ = self.rodada(nome)
                self.assertEqual(rc, rc_esp, out)
                if nota:
                    self.assertRegex(rel, r"(?m)^nota: %s" % nota)
                self.assertEqual(len(re.findall(r"(?m)^comparacao: ", rel)), 1)
                achados = re.search(r"(?m)^conferencia: v1 · achados=(\S+) · ", rel).group(1)
                m = re.search(r"(?m)^comparacao: v1 · anterior=- · nota-anterior=- · novos=(\S+) · "
                              r"novos-gravidade=alta:(\d+),media:(\d+),baixa:(\d+)$", rel)
                self.assertTrue(m, rel)
                self.assertEqual(m.group(1), achados)          # sem anterior, todo achado conta como novo
                self.assertEqual(sum(int(x) for x in m.group(2, 3, 4)), 0 if achados == "-" else len(achados.split(",")))
                self.assertTrue(all(m in ("GET", "HEAD", "OPTIONS") for m, *_ in s.log))
                linhas = rel.splitlines()
                self.assertEqual(linhas[linhas.index(next(ln for ln in linhas if ln.startswith("conferencia: "))) + 1][:12],
                                 "comparacao: ")
        rc, out, rel, s, _ = self.par("correto", "origem")
        self.assertRegex(rel, r"(?m)^comparacao: v1 · anterior=\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ · nota-anterior=(A\+|A|B) · "
                              r"novos=A13-csp,A13-hsts · novos-gravidade=alta:0,media:2,baixa:0$")
        # o número de pedidos de cada caso continua fixado pelos testes da F36 e da S5, que a suíte inteira roda

    def test_at009_ficha_igual(self):
        rc, out, rel, s, p = self.rodada("origem")
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % s5.F, "# D\n\n- [x] (segurança) gatilhos: rota-publica\n")
        rc, out, err = self.roda([BASH, s5.SCRIPT, "--catalogo", CATALOGO, "--feature", s5.F, "--ficha", "--define", d], p)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("C", out)


class Textos(s1.Base):
    def test_at010_skills_docs_manifest_versoes(self):
        skill = (RAIZ / ".agents/skills/sdd-seguranca/SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "1.7.1"', skill)   # F43
        self.assertIn("seguranca-semanal.sh instalar", skill)
        falar = (RAIZ / ".agents/skills/sdd-seguranca/references/como-falar.md").read_text(encoding="utf-8")
        for termo in ("rodada semanal", "issue"):
            self.assertIn(termo, falar.lower())
        release = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "2.29.0"', release)
        ref = (RAIZ / ".agents/skills/sdd-release/references/seguranca.md").read_text(encoding="utf-8")
        self.assertIn("seguranca-semanal.sh instalar", ref)
        for doc in ("docs/security.md", "docs/pt-BR/security.md"):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            with self.subTest(doc=doc):
                self.assertIn("seguranca-semanal.sh", t)
                self.assertIn("60", t)
        manifest = (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8").splitlines()
        for arq in ("sdd/bin/seguranca-semanal.sh", "sdd/templates/workflows/seguranca-semanal.yml",
                    "tests/test_f36s6_continuo.py"):
            self.assertIn(arq, manifest)
        self.assertIn('VERSAO = "1.4.1"', (RAIZ / "sdd/bin/seguranca-app.sh").read_text(encoding="utf-8"))
        self.assertIn('VERSAO = "1.0.0"', SEMANAL.read_text(encoding="utf-8"))
        self.assertTrue(WINDOWS or os.stat(SEMANAL).st_mode & stat.S_IXUSR)
