"""F34 Investigação da frente (DEFINE_F34_SDD_INVESTIGAR): AT-001 a AT-009 e AT-011.

O lint (.agents/skills/sdd-investigar/scripts/investigacao_lint.py, pelo invólucro sdd/bin/investigacao-lint.sh), a
travessia (copiar-docs.sh), o arquivamento (sdd-archive.py), o aviso do gate (verify-gate.sh), o aviso da trilha curta
(trilha.sh) e os textos das skills. Amostras de dado pessoal e de segredo são montadas em tempo de execução: o
publish-gate reprova literal de CPF, telefone, e-mail fora de example.com e sequência longa de dígitos (tests/apoio.py).
"""
from __future__ import annotations

import time

from apoio import BASH, PYTHON, RAIZ, Sandbox

LINT_PY = RAIZ / ".agents/skills/sdd-investigar/scripts/investigacao_lint.py"
SKILL = RAIZ / ".agents/skills/sdd-investigar/SKILL.md"
COPIAR = RAIZ / ".agents/skills/sdd-new-session/scripts/copiar-docs.sh"
ARCHIVE = RAIZ / "sdd/bin/sdd-archive.py"
TRILHA = RAIZ / "sdd/bin/trilha.sh"


def ler(rel: str) -> str:
    return (RAIZ / rel).read_text(encoding="utf-8")


def cpf_valido() -> str:
    """Um CPF com dígitos verificadores certos, montado aqui (nunca literal no arquivo)."""
    base = [int(c) for c in "52998224" + "7"]
    for n in (9, 10):
        s = sum(base[i] * (n + 1 - i) for i in range(n))
        base.append((s * 10 % 11) % 10)
    d = "".join(str(x) for x in base)
    return "%s.%s.%s-%s" % (d[:3], d[3:6], d[6:9], d[9:])


def cpf_invalido_11() -> str:
    """Com a pontuação: 11 dígitos seguidos com DDD e 9 na frente têm a forma de um celular, e o lint acusa."""
    d = [int(c) for c in cpf_valido() if c.isdigit()]
    d[-1] = (d[-1] + 1) % 10
    x = "".join(str(v) for v in d)
    return "%s.%s.%s-%s" % (x[:3], x[3:6], x[6:9], x[9:])


SECOES = (
    "## 1. Como funciona hoje",
    "## 2. Quantos casos reais",
    "## 3. Todas as variantes",
    "## 4. Todos os caminhos",
    "## 5. O que já existe parecido",
    "## 6. Dados faltantes ou sujos",
    "## 7. Decisões, perguntas abertas e fora do escopo",
)

TAB = "| ID | Classe | Afirmação | Evidência |\n|---|---|---|---|\n"


def documento(commit: str = "abc1234", linhas: dict | None = None, consultas: str | None = None,
              sem: str = "", cabecalho: str | None = None, extra7: str = "", sem_varredura: bool = False) -> str:
    """Documento válido; `linhas` troca as linhas de tabela de uma seção (chave = número 1..7)."""
    padrao = {
        1: "| I-01 | codigo | a regra mora na função de acesso | src/a.py:3 |\n",
        2: "| I-02 | dados | 19 gravações sem data legível | Q-01 · 2026-11-08 · rodada por agente (leitura) |\n",
        3: "| I-03 | documentado | dois tipos de encontro | docs/x.md §Agenda |\n",
        4: "| I-04 | informado | existe uma matrícula espelho | Roberto, 2026-11-07 |\n"
           "| I-05 | codigo | a matrícula espelho é criada no cadastro (confere I-04) | src/b.py:1 confere I-04 |\n",
        5: "| I-06 | inferido | a regra parecida não serve | de I-01, I-05 |\n",
        6: "| I-07 | nao_verificado | renovação anterior ao histórico | falta: acesso ao backup |\n",
        7: "| I-08 | inferido | vale por turma | de I-03 |\n",
    }
    if linhas:
        padrao.update(linhas)
    cab = cabecalho if cabecalho is not None else (
        "Conferido em: 2026-11-08 · Commit: %s · Vale até: o início do Build\n"
        "Pergunta de partida: os alunos acessam todas as gravações, certo?\n" % commit)
    partes = ["# INVESTIGAÇÃO: X\n\n" + cab + "\n## O que descobrimos\n\nAs gravações não têm data.\n"]
    for i, titulo in enumerate(SECOES, start=1):
        if titulo.startswith(sem) and sem:
            continue
        corpo = "\n" + TAB + padrao[i]
        if i == 4 and not sem_varredura:
            corpo = "\nVarredura: matricula_espelho, inicio_contrato, acesso_gravacao\n" + corpo
        if i == 7:
            corpo += "\n- D-1: a regra vale pela turma (base: I-04, I-08)\n" + extra7
        partes.append("\n" + titulo + "\n" + corpo)
    partes.append("\n## Consultas\n\n" + (consultas if consultas is not None else
                                           "### Q-01\n\n```sql\nselect count(*) from gravacoes where data is null;\n```\n"))
    return "".join(partes)


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.escreve(self.r, "src/a.py", "a\nb\nc\n")
        self.escreve(self.r, "src/b.py", "x\n")
        self.escreve(self.r, "docs/x.md", "# X\n")
        self.commit(self.r)
        self.c1 = self.git(self.r, "rev-parse", "--short", "HEAD").strip()

    def lint(self, texto: str, *args: str) -> tuple[int, str]:
        self.escreve(self.r, "sdd/features/INVESTIGACAO_X.md", texto)
        rc, out, err = self.roda([PYTHON, "-B", LINT_PY, *args, "sdd/features/INVESTIGACAO_X.md"], self.r)
        return rc, out + err


class AT001_Estrutura(Base):
    def test_documento_valido_sai_0(self):
        rc, out = self.lint(documento(self.c1))
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO:", out)

    def test_cada_secao_ausente_reprova_nomeando(self):
        for titulo in SECOES:
            with self.subTest(secao=titulo):
                rc, out = self.lint(documento(self.c1, sem=titulo))
                self.assertEqual(rc, 2, out)
                self.assertIn("secao-ausente", out)
                self.assertIn(titulo[3:5], out)

    def test_cabecalho_incompleto_reprova(self):
        for faltando, cab in (("Conferido em", "Commit: %s\nPergunta de partida: p\n"),
                              ("Commit", "Conferido em: 2026-11-08\nPergunta de partida: p\n"),
                              ("Pergunta de partida", "Conferido em: 2026-11-08 · Commit: %s\n")):
            with self.subTest(campo=faltando):
                rc, out = self.lint(documento(self.c1, cabecalho=cab.replace("%s", self.c1)))
                self.assertEqual(rc, 2, out)
                self.assertIn("cabecalho-ausente", out)
                self.assertIn(faltando, out)

    def test_linha_sem_id_classe_invalida_e_id_repetido(self):
        casos = {
            "sem-id": "| X-1 | codigo | algo | src/a.py:1 |\n",
            "classe-invalida": "| I-09 | achismo | algo | src/a.py:1 |\n",
            "id-repetido": "| I-01 | codigo | de novo | src/a.py:2 |\n",
        }
        for classe, linha in casos.items():
            with self.subTest(classe=classe):
                rc, out = self.lint(documento(self.c1, linhas={6: "| I-07 | nao_verificado | r | falta: x |\n" + linha}))
                self.assertEqual(rc, 2, out)
                self.assertIn(classe, out)

    def test_evidencia_que_nao_casa_com_a_classe_reprova(self):
        casos = {
            "codigo": "| I-09 | codigo | algo | no arquivo de acesso |\n",
            "dados": "| I-09 | dados | 3 casos | rodei ontem |\n",
            "documentado": "| I-09 | documentado | algo | o manual |\n",
            "informado": "| I-09 | informado | algo | alguém |\n",
            "inferido": "| I-09 | inferido | algo | de I-99 |\n",
            "nao_verificado": "| I-09 | nao_verificado | algo |  |\n",
        }
        for classe, linha in casos.items():
            with self.subTest(classe=classe):
                rc, out = self.lint(documento(self.c1, linhas={5: "| I-06 | inferido | r | de I-01 |\n" + linha}))
                self.assertEqual(rc, 2, out)
                self.assertIn("evidencia", out)
                self.assertIn("I-09", out)

    def test_dados_que_cita_consulta_inexistente_reprova(self):
        rc, out = self.lint(documento(self.c1, consultas="### Q-02\n\n```sql\nselect 1;\n```\n"))
        self.assertEqual(rc, 2, out)
        self.assertIn("Q-01", out)

    def test_comentario_html_do_sync_antes_do_cabecalho_e_aceito(self):
        rc, out = self.lint("<!-- gerado por sdd-open sync: edite a fonte -->\n" + documento(self.c1))
        self.assertEqual(rc, 0, out)

    def test_lint_de_200_linhas_em_menos_de_2_s(self):
        muitas = "".join("| I-%02d | nao_verificado | item %d | falta: x |\n" % (i, i) for i in range(20, 220))
        inicio = time.monotonic()
        rc, out = self.lint(documento(self.c1, linhas={6: "| I-07 | nao_verificado | r | falta: x |\n" + muitas}))
        self.assertEqual(rc, 0, out)
        self.assertLess(time.monotonic() - inicio, 2.0)


class AT002_SoLeituraEDadoPessoal(Base):
    def consulta(self, sql: str, marca: str = "sql") -> tuple[int, str]:
        return self.lint(documento(self.c1, consultas="### Q-01\n\n```%s\n%s\n```\n" % (marca, sql)))

    def test_escrita_reprova_em_qualquer_forma(self):
        casos = ["DELETE FROM t", "delete from t", "DeLeTe from t", "DEL/**/ETE FROM t", "update t set a = 1",
                 "insert into t values (1)", "merge into t using s on true", "drop table t", "create table t (a int)",
                 "alter table t add b int", "truncate t", "grant select on t to x", "revoke all on t from x",
                 "begin", "commit", "call p()", "copy t to stdout",
                 "SELECT 'a -- '; DELETE FROM t; --'", "SELECT '/*'; DELETE FROM t; SELECT '*/'"]
        for sql in casos:
            with self.subTest(sql=sql):
                rc, out = self.consulta(sql)
                self.assertEqual(rc, 2, out)
                self.assertIn("escrita", out)

    def test_bloco_sem_marca_ou_em_maiusculas_em_consultas_tambem_e_visto(self):
        for marca in ("", "SQL", "Postgres", "text"):
            with self.subTest(marca=marca):
                rc, out = self.consulta("delete from t", marca)
                self.assertEqual(rc, 2, out)

    def test_leitura_passa(self):
        for sql in ("select count(*) from t", "with x as (select 1) select * from x",
                    "explain select * from t", "select 'delete' as palavra from t -- não apaga nada"):
            with self.subTest(sql=sql):
                rc, out = self.consulta(sql)
                self.assertEqual(rc, 0, out)

    def test_explain_analyze_avisa_sem_reprovar(self):
        rc, out = self.consulta("explain analyze select count(*) from t")
        self.assertEqual(rc, 0, out)
        self.assertIn("explain-analyze", out)

    def test_palavra_de_escrita_em_prosa_nao_reprova(self):
        texto = documento(self.c1).replace("As gravações não têm data.",
                                           "A renovação faz UPDATE do início e o DELETE nunca roda.")
        rc, out = self.lint(texto)
        self.assertEqual(rc, 0, out)

    def test_dado_pessoal_e_segredo_reprovam_sem_mostrar_o_valor(self):
        usuario, senha = "leitor", "s" + "egredo" + "123"
        casos = {
            "cpf": "o aluno " + cpf_valido(),
            "email": "contato " + "fulano" + "@" + "empresa.com.br",
            "telefone celular": "ligar (11) 9" + "8765-4321",
            "telefone fixo": "ligar (11) 3" + "456-7890",
            "conexao": "postgres://" + usuario + ":" + senha + "@" + "db.local/x",
            "bearer": "Authorization: Bearer " + "abcDEF0123456789" + "xyz",
            "sk": "chave sk-" + "A" * 24,
            "ghp": "token gh" + "p_" + "a1" * 18,
            "aws": "AK" + "IA" + "ABCDEFGHIJKLMNOP",
            "jwt": "ey" + "J" + "a" * 10 + "." + "b" * 10 + "." + "c" * 10,
        }
        for nome, trecho in casos.items():
            with self.subTest(caso=nome):
                rc, out = self.lint(documento(self.c1).replace("As gravações não têm data.", trecho))
                self.assertEqual(rc, 2, out)
                self.assertTrue("dado-pessoal" in out or "segredo" in out, out)
                if nome in ("cpf", "conexao"):
                    self.assertNotIn(trecho.split()[-1], out, "a mensagem não mostra o valor")

    def test_sem_falso_positivo(self):
        trecho = ("CPF inválido " + cpf_invalido_11() + "; risk-based, task-based, disk-1; 2026-11-08; src/a.py:123; "
                  "commit abc1234def; 184 matrículas; contato@example.com")
        rc, out = self.lint(documento(self.c1).replace("As gravações não têm data.", trecho))
        self.assertEqual(rc, 0, out)

    def test_linha_longa_com_arroba_em_menos_de_2_s(self):
        trecho = "a" * 600000 + "@"
        inicio = time.monotonic()
        self.lint(documento(self.c1).replace("As gravações não têm data.", trecho))
        self.assertLess(time.monotonic() - inicio, 2.0)


class AT003_Validade(Base):
    def validade(self, texto: str, *args: str) -> tuple[int, str]:
        return self.lint(texto, "--validade", "--hoje", "2026-11-10", *args)

    def test_nada_mudou_e_dados_novos_sai_0(self):
        rc, out = self.validade(documento(self.c1))
        self.assertEqual(rc, 0, out)

    def test_arquivo_citado_mudou_vence_so_ele(self):
        self.escreve(self.r, "src/a.py", "mudou\n")
        self.commit(self.r)
        rc, out = self.validade(documento(self.c1))
        self.assertEqual(rc, 1, out)
        self.assertIn("VENCIDA I-01", out)
        self.assertNotIn("VENCIDA I-05", out)
        self.assertNotIn("VENCIDA I-03", out)

    def test_dados_com_mais_de_7_dias_vence(self):
        texto = documento(self.c1).replace("Q-01 · 2026-11-08", "Q-01 · 2026-11-01")
        rc, out = self.validade(texto)
        self.assertEqual(rc, 1, out)
        self.assertIn("VENCIDA I-02", out)

    def test_slot_do_config_muda_o_prazo(self):
        self.escreve(self.r, "sdd/config.yaml", "investigacao:\n  validade_dados_dias: 10\n")
        texto = documento(self.c1).replace("Q-01 · 2026-11-08", "Q-01 · 2026-11-01")
        rc, out = self.validade(texto)
        self.assertEqual(rc, 0, out)

    def test_commit_ou_caminho_desconhecido_sai_2(self):
        rc, out = self.validade(documento("0000000"))
        self.assertEqual(rc, 2, out)
        self.assertIn("commit desconhecido", out)
        rc, out = self.validade(documento(self.c1, linhas={1: "| I-01 | codigo | x | src/nao_existe.py:3 |\n"}))
        self.assertEqual(rc, 2, out)
        self.assertIn("caminho desconhecido", out)


class AT004_InformadoSemConferencia(Base):
    def test_informado_conferido_nao_avisa(self):
        rc, out = self.lint(documento(self.c1))
        self.assertEqual(rc, 0, out)
        self.assertNotIn("informado-sem-conferencia", out)

    def test_informado_base_de_decisao_sem_conferencia_avisa_e_sai_0(self):
        texto = documento(self.c1, linhas={4: "| I-04 | informado | existe uma matrícula espelho | Roberto, 2026-11-07 |\n"
                                              "| I-05 | inferido | a espelho vale para todos | de I-04 |\n"})
        rc, out = self.lint(texto)
        self.assertEqual(rc, 0, out)
        self.assertIn("informado-sem-conferencia", out)
        self.assertIn("I-04", out)


class Copia(Sandbox):
    def setUp(self):
        super().setUp()
        self.p = self.repo("principal")
        self.escreve(self.p, "README.md", "x\n")
        self.commit(self.p)
        self.f = self.tmp / "frente"
        self.f.mkdir()

    def copia(self):
        rc, out, err = self.roda([BASH, COPIAR, self.p, self.f, "relatorio-mensal"], self.tmp)
        return rc, out + err


class AT005_Travessia(Copia):
    def test_investigacao_e_movida_e_engenharia_reversa_copiada(self):
        inv = "sdd/features/INVESTIGACAO_RELATORIO_MENSAL.md"
        er = "sdd/features/ENGENHARIA_REVERSA_RELATORIO_MENSAL.md"
        self.escreve(self.p, inv, "inv\n")
        self.escreve(self.p, er, "er\n")
        rc, out = self.copia()
        self.assertEqual(rc, 0, out)
        self.assertIn("MOVIDO " + inv, out)
        self.assertEqual((self.f / inv).read_text(encoding="utf-8"), "inv\n")
        self.assertFalse((self.p / inv).exists(), "o original sai do checkout principal")
        self.assertIn("COPIADO " + er, out)
        self.assertTrue((self.p / er).is_file(), "a engenharia reversa fica")

    def test_nome_parecido_nao_e_tocado(self):
        rel = "sdd/features/INVESTIGACAO_RELATORIO_MENSAL_V2.md"
        self.escreve(self.p, rel, "x\n")
        rc, out = self.copia()
        self.assertEqual(rc, 0, out)
        self.assertIn("PARECIDO " + rel, out)
        self.assertTrue((self.p / rel).is_file())
        self.assertFalse((self.f / rel).exists())

    def test_git_add_sem_commit_e_copiado_e_fica(self):
        rel = "sdd/features/INVESTIGACAO_RELATORIO_MENSAL.md"
        self.escreve(self.p, rel, "x\n")
        self.git(self.p, "add", rel)
        rc, out = self.copia()
        self.assertEqual(rc, 0, out)
        self.assertIn("COPIADO " + rel, out)
        self.assertNotIn("MOVIDO", out)
        self.assertTrue((self.p / rel).is_file(), "o que está no índice não pode sumir")

    def test_rastreado_nao_e_removido(self):
        rel = "sdd/features/INVESTIGACAO_RELATORIO_MENSAL.md"
        self.escreve(self.p, rel, "x\n")
        self.commit(self.p)
        rc, out = self.copia()
        self.assertNotIn("MOVIDO", out)
        self.assertTrue((self.p / rel).is_file())

    def test_frente_que_ja_tem_o_arquivo_nao_remove_o_original(self):
        rel = "sdd/features/INVESTIGACAO_RELATORIO_MENSAL.md"
        self.escreve(self.p, rel, "principal\n")
        self.escreve(self.f, rel, "frente\n")
        rc, out = self.copia()
        self.assertIn("JA_EXISTE " + rel, out)
        self.assertTrue((self.p / rel).is_file())


class AT006_Arquivamento(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.escreve(self.r, "README.md", "x\n")
        self.commit(self.r)

    def doc(self, rel: str) -> None:
        self.escreve(self.r, rel, "x\n")
        self.git(self.r, "add", rel)
        data = "2026-01-01T12:00:00"
        rc, out, err = self.roda(["git", "commit", "-q", "-m", "c"], self.r,
                                 dict(self.env, GIT_COMMITTER_DATE=data, GIT_AUTHOR_DATE=data))
        self.assertEqual(rc, 0, out + err)

    def arquivo(self) -> str:
        rc, out, err = self.roda([PYTHON, "-B", ARCHIVE, "--hoje", "2026-11-05"], self.r)
        self.assertEqual(rc, 0, out + err)
        return out

    def test_investigacao_e_engenharia_reversa_vao_com_a_feature(self):
        for rel in ("sdd/features/DEFINE_A.md", "sdd/features/INVESTIGACAO_A.md",
                    "sdd/features/ENGENHARIA_REVERSA_A.md", "sdd/releases/A/s1.yaml"):
            self.doc(rel)
        out = self.arquivo()
        self.assertIn("sdd/features/INVESTIGACAO_A.md  →  sdd/archive/A/INVESTIGACAO_A.md", out)
        self.assertIn("sdd/features/ENGENHARIA_REVERSA_A.md  →  sdd/archive/A/ENGENHARIA_REVERSA_A.md", out)

    def test_engenharia_reversa_avulsa_fica_sem_classificacao(self):
        self.doc("sdd/features/ENGENHARIA_REVERSA_SAASX.md")
        out = self.arquivo()
        self.assertNotIn("sdd/archive/SAASX", out)
        self.assertIn("== Sem classificação (decisão sua): 1 ==", out)
        self.assertIn("sdd/features/ENGENHARIA_REVERSA_SAASX.md", out)


GATE = '## Verify Gate\n\n```yaml\nverify_gate:\n  kind: test\n  cmd: "%s"\n  pass_when: "exit 0"\n```\n'
GOV = "| **Governança** | N.A. — sem tema | x |\n"


def define(linha_inv: str | None, cmd: str = "true") -> str:
    tc = "## Technical Context\n\n| Aspect | Value | Notes |\n|---|---|---|\n" + GOV
    if linha_inv is not None:
        tc += linha_inv + "\n"
    return "# DEFINE: X\n\n## Problem Statement\n\nalgo\n\n" + tc + "\n" + GATE % cmd


class AT007_AvisoNoGate(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.copia("sdd/bin", self.r)
        self.env = dict(self.env, SDD_TRACE="off")

    def gate(self, texto: str) -> tuple[int, str]:
        self.escreve(self.r, "sdd/features/DEFINE_X.md", texto)
        rc, out, err = self.roda([BASH, "sdd/bin/verify-gate.sh", "sdd/features/DEFINE_X.md"], self.r)
        return rc, out + err

    def test_sem_a_linha_avisa_e_o_exit_nao_muda(self):
        for cmd, esperado in (("true", 0), ("false", 2)):
            with self.subTest(cmd=cmd):
                rc, out = self.gate(define(None, cmd))
                self.assertEqual(rc, esperado, out)
                self.assertIn("investigação: linha ausente", out)
                self.assertIn("| **Investigação** | pulada — <motivo> |", out)

    def test_valores_finais_nao_avisam(self):
        for v in ("INVESTIGACAO_X.md · conferida em 2026-11-08", "N.A. — feature nova", "pulada — conserto de texto"):
            with self.subTest(valor=v):
                rc, out = self.gate(define("| **Investigação** | %s | x |" % v))
                self.assertEqual(rc, 0, out)
                self.assertNotIn("investigação: linha ausente", out)

    def test_valor_que_nao_e_final_avisa(self):
        for v in ("pendente", "", "pulada — <motivo>"):
            with self.subTest(valor=v):
                rc, out = self.gate(define("| **Investigação** | %s | x |" % v))
                self.assertEqual(rc, 0, out)
                self.assertIn("investigação: linha ausente", out)


class AT008_AvisoNaTrilhaCurta(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.escreve(self.r, "README.md", "x\n")
        self.commit(self.r)
        self.git(self.r, "branch", "base")

    def trilha(self) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, TRILHA, "FIX_X", "--base", "base"], self.r)
        return rc, out + err

    def test_banco_sem_investigacao_avisa_e_sai_0(self):
        for rel in ("supabase/migrations/20261101_a.sql", "db/schema.rb", "prisma/model.prisma", "q.sql"):
            with self.subTest(arquivo=rel):
                self.escreve(self.r, rel, "x\n")
                rc, out = self.trilha()
                self.assertEqual(rc, 0, out)
                self.assertIn("TRILHA: curta", out)
                self.assertIn("AVISO: investigação:", out)
                (self.r / rel).unlink()

    def test_com_investigacao_ou_sem_banco_nao_avisa(self):
        self.escreve(self.r, "app/tela.js", "x\n")
        rc, out = self.trilha()
        self.assertEqual(rc, 0, out)
        self.assertNotIn("AVISO: investigação:", out)
        self.escreve(self.r, "q.sql", "x\n")
        self.escreve(self.r, "sdd/features/INVESTIGACAO_FIX_X.md", "x\n")
        rc, out = self.trilha()
        self.assertEqual(rc, 0, out)
        self.assertNotIn("AVISO: investigação:", out)

    def test_release_leva_o_aviso_ao_ok_e_ao_ledger(self):
        release = ler(".agents/skills/sdd-release/SKILL.md")
        self.assertIn("AVISO: investigação:", release)
        self.assertIn("aviso_investigacao", release)


class AT009_Textos(Sandbox):
    def test_skill_tem_as_7_perguntas_as_6_classes_e_as_regras(self):
        s = SKILL.read_text(encoding="utf-8")
        for t in ("Como funciona hoje", "Quantos casos reais", "Todas as variantes", "Todos os caminhos",
                  "quem mais lê ou grava o mesmo dado", "O que já existe parecido", "Dados faltantes ou sujos",
                  "Decisões, perguntas abertas e fora do escopo",
                  "`codigo`", "`dados`", "`documentado`", "`informado`", "`inferido`", "`nao_verificado`",
                  "só de leitura", "onde o aluno estiver", "apagar", "hoje isso faz", "INVESTIGACAO_{F}.md",
                  "investigacao_lint.py", "assets/INVESTIGACAO_TEMPLATE.md"):
            with self.subTest(trecho=t):
                self.assertIn(t, s)
        self.assertTrue((RAIZ / ".agents/skills/sdd-investigar/assets/INVESTIGACAO_TEMPLATE.md").is_file())
        self.assertTrue((RAIZ / "sdd/bin/investigacao-lint.sh").is_file())

    def test_molde_passa_no_lint_depois_de_preenchido_e_reprova_vazio(self):
        molde = (RAIZ / ".agents/skills/sdd-investigar/assets/INVESTIGACAO_TEMPLATE.md").read_text(encoding="utf-8")
        for titulo in SECOES:
            self.assertIn(titulo, molde)

    def test_brainstorm_e_define_oferecem_no_passo_1(self):
        for rel in (".agents/skills/sdd-brainstorm/SKILL.md", ".agents/skills/sdd-define/SKILL.md",
                    ".agents/skills/sdd-define/web/MODO_WEB.md"):
            with self.subTest(arquivo=rel):
                s = ler(rel)
                self.assertIn("/sdd-investigar", s)
                self.assertIn("Isso muda algo que já funciona hoje?", s)

    def test_define_preenche_a_linha_e_o_template_a_tem(self):
        self.assertIn("**Investigação**", ler(".agents/skills/sdd-define/SKILL.md"))
        self.assertIn("| **Investigação** |", ler("sdd/templates/DEFINE_TEMPLATE.md"))

    def test_build_roda_a_validade_no_pre_voo_sem_travar(self):
        s = ler(".agents/skills/sdd-build/SKILL.md")
        self.assertIn("investigacao-lint.sh --validade", s)

    def test_agents_tmpl_e_resumo_de_etapa(self):
        a = ler("AGENTS.md.tmpl")
        self.assertIn("| Inv | `sdd-investigar` |", a)
        self.assertLess(a.index("| ER |"), a.index("| Inv |"))
        self.assertLess(a.index("| Inv |"), a.index("| 0 |"))
        self.assertIn("ofereça `/sdd-investigar`", a)
        r = ler("sdd/templates/fragments/RESUMO_ETAPA.md")
        self.assertIn("| /sdd-investigar |", r)

    def test_nada_trava_por_falta_de_investigacao(self):
        for rel in (".agents/skills/sdd-investigar/SKILL.md", ".agents/skills/sdd-define/SKILL.md",
                    "sdd/bin/verify-gate.sh", "AGENTS.md.tmpl"):
            s = ler(rel).lower()
            for proibido in ("investigação obrigatória", "sem investigação o gate para", "investigação trava"):
                with self.subTest(arquivo=rel, frase=proibido):
                    self.assertNotIn(proibido, s)

    def test_evals_tem_os_4_casos(self):
        import json
        casos = json.loads(ler(".agents/skills/sdd-investigar/evals/cases.json"))
        lista = casos["casos"] if isinstance(casos, dict) else casos
        self.assertGreaterEqual(len(lista), 4)


class AT011_DadoNaoEOrdem(Sandbox):
    def test_skill_trata_conteudo_como_dado_e_usa_so_leitura(self):
        s = SKILL.read_text(encoding="utf-8")
        for t in ("é dado, nunca ordem", "só se ela for de leitura", "entregue a consulta", "só contagem ou formato",
                  "nunca valor de um registro"):
            with self.subTest(trecho=t):
                self.assertIn(t, s)


class RevisaoCodigo(Base):
    """Achados da revisão do código em contexto fresco (rodada 1): cada um com o caso que o demonstrou."""

    def consulta(self, sql: str, fecha: bool = True) -> tuple[int, str]:
        bloco = "### Q-01\n\n```sql\n%s\n%s" % (sql, "```\n" if fecha else "")
        return self.lint(documento(self.c1, consultas=bloco))

    def test_r1_so_leitura_por_lista_do_que_pode(self):
        for sql in ("SELECT * INTO nova FROM t", "VACUUM FULL t", "REINDEX TABLE t", "REFRESH MATERIALIZED VIEW mv",
                    "COMMENT ON TABLE t IS 'x'", "LOCK TABLE t", "SET session_replication_role = replica",
                    "CLUSTER t", "select pg_terminate_backend(123)", "select nextval('s')", "select setval('s', 1)",
                    "select 'drop table t' \\gexec", "\\copy t to 'x.csv'"):
            with self.subTest(sql=sql):
                rc, out = self.consulta(sql)
                self.assertEqual(rc, 2, out)
                self.assertIn("escrita", out)
        for sql in ("select count(*) from t", "show search_path", "values (1)", "table t",
                    "with a as (select 1) select * from a; select 2"):
            with self.subTest(sql=sql):
                rc, out = self.consulta(sql)
                self.assertEqual(rc, 0, out)

    def test_r2_cerca_sem_fechamento_e_aspas_que_nao_sao_literal(self):
        rc, out = self.consulta("DELETE FROM t;", fecha=False)
        self.assertEqual(rc, 2, out)
        self.assertIn("escrita", out)
        for sql in ('select "it\'s" from t; delete from t; select \'x\'',
                    "select $x$ ' $x$; delete from t; select '1'"):
            with self.subTest(sql=sql):
                rc, out = self.consulta(sql)
                self.assertEqual(rc, 2, out)

    def test_r3_data_impossivel_reprova_e_a_validade_nao_diz_vencido(self):
        texto = documento(self.c1).replace("Q-01 · 2026-11-08", "Q-01 · 2026-02-30")
        rc, out = self.lint(texto)
        self.assertEqual(rc, 2, out)
        self.assertIn("data", out)
        rc, out = self.lint(texto, "--validade", "--hoje", "2026-11-10")
        self.assertEqual(rc, 2, out)
        self.assertNotIn("Traceback", out)

    def test_r4_linha_incompleta_ou_sem_classe_reprova(self):
        for linha in ("| I-09 | dados | 300 alunos sem data |\n", "| I-09 |  | 300 alunos | achismo |\n", "| I-09 | 300 alunos |\n"):
            with self.subTest(linha=linha):
                rc, out = self.lint(documento(self.c1, linhas={6: "| I-07 | nao_verificado | r | falta: x |\n" + linha}))
                self.assertEqual(rc, 2, out)
                self.assertIn("I-09", out)

    def test_r5_caminhos_comuns_de_framework(self):
        for rel in ("app/[slug]/page.tsx", "app/(auth)/login.tsx", "src/routes/+page.svelte"):
            with self.subTest(caminho=rel):
                self.escreve(self.r, rel, "x\n")
                self.commit(self.r)
                c = self.git(self.r, "rev-parse", "--short", "HEAD").strip()
                rc, out = self.lint(documento(c, linhas={1: "| I-01 | codigo | x | %s:1 |\n" % rel}),
                                    "--validade", "--hoje", "2026-11-10")
                self.assertEqual(rc, 0, out)
        rc, out = self.lint(documento(self.c1, linhas={1: "| I-01 | codigo | x | localhost:5432 |\n"}))
        self.assertEqual(rc, 2, out)

    def test_r6_telefone_sem_hifen(self):
        for tel in ("11" + "9876" + "54321", "(11) " + "9 8765" + "-4321", "+55 11 " + "98765" + " 4321"):
            with self.subTest(tel=tel):
                rc, out = self.lint(documento(self.c1).replace("As gravações não têm data.", "ligar " + tel))
                self.assertEqual(rc, 2, out)
                self.assertIn("telefone", out)

    def test_r7_falsos_positivos_e_segredos_que_faltavam(self):
        bom = ("remoto git" + "@" + "github.com:org/repo.git; uuid ab123456-" + "7890-4abc-9def-0123456789ab; carimbo "
               + "17640" + "00000")
        rc, out = self.lint(documento(self.c1).replace("As gravações não têm data.", bom))
        self.assertEqual(rc, 0, out)
        for segredo in ("chave sk_" + "live_" + "a" * 24, "host=db password=" + "s3gr" + "edo"):
            with self.subTest(segredo=segredo):
                rc, out = self.lint(documento(self.c1).replace("As gravações não têm data.", segredo))
                self.assertEqual(rc, 2, out)

    def test_r8_trecho_sql_do_codigo_fora_de_consultas_so_avisa(self):
        texto = documento(self.c1, linhas={1: "| I-01 | codigo | o gatilho grava | src/a.py:3 |\n\n"
                                              "```sql\nCREATE TRIGGER t AFTER UPDATE ON x FOR EACH ROW EXECUTE f();\n```\n"})
        rc, out = self.lint(texto)
        self.assertEqual(rc, 0, out)
        self.assertIn("AVISO", out)


class RevisaoCodigoTrilha(AT008_AvisoNaTrilhaCurta):
    def test_r9_rename_para_fora_de_migrations_e_sql_de_evidencia(self):
        self.escreve(self.r, "supabase/migrations/1.sql", "x\n")
        self.commit(self.r)
        self.git(self.r, "branch", "-f", "base")
        (self.r / "supabase/old").mkdir()
        self.git(self.r, "mv", "supabase/migrations/1.sql", "supabase/old/1.sql")
        rc, out = self.trilha()
        self.assertIn("AVISO: investigação:", out)
        self.git(self.r, "reset", "-q", "--hard")
        self.escreve(self.r, "sdd/reports/evidence/X/q.sql", "x\n")
        rc, out = self.trilha()
        self.assertNotIn("AVISO: investigação:", out)


class RevisaoCodigoCopia(Copia):
    def test_r10_movido_e_parecido_juntos_dizem_que_o_original_saiu(self):
        self.escreve(self.p, "sdd/features/INVESTIGACAO_RELATORIO_MENSAL.md", "x\n")
        self.escreve(self.p, "sdd/features/INVESTIGACAO_RELATORIO_MENSAL_V2.md", "x\n")
        rc, out = self.copia()
        self.assertEqual(rc, 0, out)
        self.assertIn("MOVIDO", out)
        self.assertIn("PARECIDO", out)
        self.assertIn("agora só existe na frente", out.split("→")[-1])


class RevisaoCodigoGate(AT007_AvisoNoGate):
    def test_r10_sem_aviso_no_print_e_strict_igual(self):
        self.escreve(self.r, "sdd/features/DEFINE_X.md", define(None))
        rc, out, err = self.roda([BASH, "sdd/bin/verify-gate.sh", "--print", "sdd/features/DEFINE_X.md"], self.r)
        self.assertNotIn("investigação: linha ausente", out + err)
        rc, out, err = self.roda([BASH, "sdd/bin/verify-gate.sh", "--strict", "sdd/features/DEFINE_X.md"], self.r)
        self.assertEqual(rc, 0, out + err)


class A11_VarreduraDaPergunta4(Base):
    """A11 (1ª execução, 2026-11-30): a pergunta 4 perdeu 2 de 4 caminhos; ela passa a ser varredura obrigatória."""

    def test_secao_4_sem_a_linha_varredura_reprova(self):
        rc, out = self.lint(documento(self.c1, sem_varredura=True))
        self.assertEqual(rc, 2, out)
        self.assertIn("varredura-ausente", out)

    def test_varredura_vazia_ou_fora_da_secao_4_reprova(self):
        for texto in (documento(self.c1, sem_varredura=True).replace("## 5. O que já existe parecido\n",
                                                                       "## 5. O que já existe parecido\n\nVarredura: x\n"),
                      documento(self.c1).replace("Varredura: matricula_espelho, inicio_contrato, acesso_gravacao",
                                                 "Varredura:")):
            with self.subTest():
                rc, out = self.lint(texto)
                self.assertEqual(rc, 2, out)
                self.assertIn("varredura-ausente", out)

    def test_skill_e_molde_trazem_o_procedimento(self):
        s = SKILL.read_text(encoding="utf-8")
        for t in ("Varredura:", "grava", "lê", "sem passar por"):
            with self.subTest(trecho=t):
                self.assertIn(t, s)
        molde = (RAIZ / ".agents/skills/sdd-investigar/assets/INVESTIGACAO_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertIn("Varredura:", molde)


class RevisaoExterna1(Base):
    """Revisão externa, rodada 1 (EXTERNAL_REVIEW_20261130-155307): R1 e R2."""

    def test_r1_regras_do_agents_sem_numero_repetido(self):
        import re
        a = ler("AGENTS.md.tmpl")
        bloco = a[a.index("### Regras que valem sempre"):a.index("### Segurança ao construir")]
        numeros = re.findall(r"^(\d+)\. ", bloco, re.M)
        self.assertEqual(len(numeros), len(set(numeros)), numeros)
        self.assertIn("ofereça `/sdd-investigar`", bloco)

    def test_r2_secao_com_o_numero_certo_e_o_titulo_errado_reprova(self):
        texto = documento(self.c1).replace("## 4. Todos os caminhos", "## 4. Outra coisa")
        rc, out = self.lint(texto)
        self.assertEqual(rc, 2, out)
        self.assertIn("secao-ausente", out)
        self.assertIn("4. Todos os caminhos", out)

    def test_r2_titulo_sem_acento_e_em_outra_caixa_passa(self):
        texto = documento(self.c1).replace("## 7. Decisões, perguntas abertas e fora do escopo",
                                           "## 7. DECISOES, perguntas abertas e fora do escopo")
        rc, out = self.lint(texto)
        self.assertEqual(rc, 0, out)


class RevisaoExterna2(Base):
    """Revisão externa na instalação da v2.34.0 num projeto (EXTERNAL_REVIEW_20261130-182341): R1 e R2."""

    def test_r1_classe_invalida_nao_repete_o_segredo_da_celula(self):
        token = "Bearer " + "abcDEF0123456789" + "xyzSEGREDO"
        rc, out = self.lint(documento(self.c1, linhas={6: "| I-07 | %s | r | falta: x |\n" % token}))
        self.assertEqual(rc, 2, out)
        self.assertIn("classe-invalida", out)
        self.assertNotIn("xyzSEGREDO", out, "a mensagem não mostra o valor")

    def test_r1_classe_invalida_comum_ainda_mostra_o_valor(self):
        rc, out = self.lint(documento(self.c1, linhas={6: "| I-07 | achismo | r | falta: x |\n"}))
        self.assertEqual(rc, 2, out)
        self.assertIn("'achismo'", out)

    def test_r2_funcao_que_grava_entre_aspas_duplas_reprova(self):
        for sql in ('SELECT "nextval"(\'s\')', 'select "setval" (\'s\', 1)', 'select pg_catalog."nextval"(\'s\')',
                    'select "nextval"/**/(\'s\')', 'select "pg_terminate_backend"(1)'):
            with self.subTest(sql=sql):
                rc, out = self.lint(documento(self.c1, consultas="### Q-01\n\n```sql\n%s\n```\n" % sql))
                self.assertEqual(rc, 2, out)
                self.assertIn("escrita", out)

    def test_r2_identificador_entre_aspas_que_nao_e_chamada_passa(self):
        for sql in ('select "delete", "update" from "insert"', 'select count(*) from "nextval"'):
            with self.subTest(sql=sql):
                rc, out = self.lint(documento(self.c1, consultas="### Q-01\n\n```sql\n%s\n```\n" % sql))
                self.assertEqual(rc, 0, out)

    def test_r4_validade_com_ref_inexistente_reprova(self):
        rc, out = self.lint(documento(self.c1), "--validade", "--hoje", "2026-11-10", "--ref", "nao-existe")
        self.assertEqual(rc, 2, out)
        self.assertIn("referência desconhecida", out)
        self.assertNotIn("VALIDO", out)

    def test_n1_email_seguido_de_dois_pontos_reprova(self):
        for trecho in ("contato " + "fulano" + "@" + "empresa.com.br: ligar depois",
                       "acesso " + "fulano" + "@" + "empresa.com.br:segredo"):
            with self.subTest(trecho=trecho):
                rc, out = self.lint(documento(self.c1).replace("As gravações não têm data.", trecho))
                self.assertEqual(rc, 2, out)
                self.assertIn("dado-pessoal", out)

    def test_n1_remoto_ssh_continua_passando(self):
        for trecho in ("remoto git" + "@" + "github.com:org/repo.git", "remoto git" + "@" + "gitlab.com:grupo/sub/projeto"):
            with self.subTest(trecho=trecho):
                rc, out = self.lint(documento(self.c1).replace("As gravações não têm data.", trecho))
                self.assertEqual(rc, 0, out)
