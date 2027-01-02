"""F62 s3: a fatia planejada na fila e a conferência da versão do gravador.

`roadmap-gravar.sh fatia <ID> --nome <n> --entrega <t> [--depois-de s<j>] [--antes-de s<j>]` inclui uma linha em
`sdd/fatias/<ID>.md` na branch padrão; `fatia <ID> s<m> …` edita, `fatia <ID> s<m> --descartar --motivo <t>` descarta;
`roadmap.sh fatias <ID>` lista com o estado derivado; o `estado`, o `proximo` e o `ficha --prompt` leem o arquivo. Em
todo verbo, o gravador igual a uma versão antiga do da padrão recusa. Remoto temporário (molde da s1 e da s2).
AT-001 a AT-010 do DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.

O CPF e o e-mail de teste são montados em tempo de execução (LM-012, LM-054), como na s1 e na s2.
"""
from __future__ import annotations

import datetime
import re
import shutil
import subprocess
import unittest

from apoio import BASH, RAIZ, relogio_fixo
import test_f38_ficha_da_frente as f38
import test_f62_anexo as s1

SKILLS = RAIZ / ".agents" / "skills"
GRAVAR = RAIZ / "sdd" / "bin" / "roadmap-gravar.sh"
LER = RAIZ / "sdd" / "bin" / "roadmap.sh"
ARQ = "sdd/fatias/F1.md"
HOJE = "2026-12-16"   # fixa, e o gravador também a vê (relogio_fixo): a suíte pode atravessar a meia-noite (F75)
SIMPLES = "Texto simples."
CABECALHO = ("# Fatias da frente F1\n\n<!-- Gravado só pelo gravador (roadmap-gravar.sh fatia); a ordem das linhas é a "
             "ordem planejada. -->\n\n")
LEDGER = "estado: %s\nslice_id: s%d\nversao: 1.%d.0\ndata: 2026-12-0%d\n"


class Base(s1.Base):
    def setUp(self):
        super().setUp()
        self.env = relogio_fixo(self.env, HOJE)

    def fatia(self, *args: str, env: dict | None = None) -> tuple[int, str]:
        # F78 s2: incluir exige --simples; aqui vai sempre o mesmo, e o linhas() o tira. A linha inteira, com o campo, é
        # conferida no test_f78_s2_palavras_simples.py
        incluir = "--nome" in args and "--entrega" in args and not re.match(r"s[0-9]+$", (args + ("", ""))[1])
        return self.grava("fatia", *args, *(("--simples", SIMPLES) if incluir else ()), env=env)

    def ok(self, *args: str) -> str:
        rc, out = self.fatia(*args, "--push")
        self.assertEqual(rc, 0, out)
        return out

    def linhas(self, rel: str = ARQ) -> list[str]:
        return [l.replace(" · em palavras simples: " + SIMPLES, "")
                for l in (self.no_bare(rel) or "").splitlines() if l.startswith("- s")]

    def duas_features(self) -> None:
        self.com_fila(f38.FILA.replace("- features: F1_LOJA", "- features: F1_LOJA, F1_CUPOM"))

    def ledger(self, m: int, estado: str = "shipado", feat: str = "F1_LOJA") -> None:
        self.no_semente("sdd/releases/%s/s%d_v1.%d.0.yaml" % (feat, m, m), LEDGER % (estado, m, m, m))

    def semeia(self, *linhas: str, rel: str = ARQ) -> None:
        self.no_semente(rel, CABECALHO.replace("F1", rel.rsplit("/", 1)[1][:-3]) + "".join(l + "\n" for l in linhas))


# ======================================================================================================================
class AT001_Incluir(Base):
    def test_primeira_fatia_cria_o_arquivo_num_commit_so(self):
        fila = self.no_bare()
        antes = self.commits_main()
        out = self.ok("F1", "--nome", "carrinho", "--entrega", "o carrinho com cupom")
        self.assertIn("s1", out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {ARQ})
        self.assertEqual(self.topo_msg(), "roadmap: fatia F1 s1")
        self.assertEqual(self.no_bare(ARQ), CABECALHO + "- s1 · carrinho · o carrinho com cupom · em palavras simples: %s\n" % SIMPLES)
        self.assertEqual(self.no_bare(), fila, "a fila mudou")
        self.assertEqual(self.git(self.a, "status", "--porcelain").strip(), "", "a pasta de trabalho mudou")

    def test_codigo_sobe_do_maior_do_arquivo_ledger_e_documento(self):
        self.ledger(2)
        self.no_semente("sdd/features/DEFINE_F1_LOJA_s4.md", "# define\n")
        self.ok("F1", "--nome", "frete", "--entrega", "o frete")
        self.assertEqual(self.linhas(), ["- s5 · frete · o frete"])
        self.ok("F1", "--nome", "cupom", "--entrega", "o cupom", "--depois-de", "s5")
        self.assertEqual(self.linhas()[-1], "- s6 · cupom · o cupom · depois de s5")

    def test_codigo_conta_todas_as_features_da_frente(self):
        # raio de impacto: a s3 saiu pela 1ª feature; a feature nova não faz o código voltar a 1
        self.duas_features()
        self.ledger(3)
        self.ok("F1", "--nome", "a", "--entrega", "o a")
        self.assertEqual(self.linhas(), ["- s4 · a · o a"])

    def test_dependencia_de_uma_publicada_vale(self):
        self.ledger(1)
        self.ok("F1", "--nome", "b", "--entrega", "o b", "--depois-de", "s1")
        self.assertEqual(self.linhas(), ["- s2 · b · o b · depois de s1"])

    def test_antes_de_poe_a_linha_no_lugar(self):
        self.ok("F1", "--nome", "a", "--entrega", "o a")
        self.ok("F1", "--nome", "b", "--entrega", "o b")
        self.ok("F1", "--nome", "c", "--entrega", "o c", "--antes-de", "s1")
        self.assertEqual(self.linhas(), ["- s3 · c · o c", "- s1 · a · o a", "- s2 · b · o b"])

    def test_sem_push_mostra_e_nao_envia(self):
        antes = self.commits_main()
        rc, out = self.fatia("F1", "--nome", "a", "--entrega", "o a")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes)
        self.assertIn("+++ b/" + ARQ, out)
        self.assertIn("+- s1 · a · o a", out)
        self.assertIn("não enviado", out)


class AT002_EditarDescartar(Base):
    def setUp(self):
        super().setUp()
        self.semeia("- s1 · a · o a", "- s2 · b · o b · depois de s1", "- s3 · c · o c")

    def test_editar_muda_so_a_linha(self):
        self.ok("F1", "s2", "--entrega", "o b novo")
        self.assertEqual(self.linhas(), ["- s1 · a · o a", "- s2 · b · o b novo · depois de s1", "- s3 · c · o c"])
        self.ok("F1", "s2", "--nome", "bê", "--depois-de", "")
        self.assertEqual(self.linhas()[1], "- s2 · bê · o b novo")
        self.assertEqual(self.topo_msg(), "roadmap: fatia F1 s2")

    def test_fim_de_linha_misturado_fica_byte_a_byte(self):
        # revisão do código, rodada 3, R1: cada linha que não muda guarda o próprio fim de linha
        texto = CABECALHO + "- s1 · a · o a\r\n- s2 · b · o b\n- s3 · c · o c\r\n"
        self.no_semente(ARQ, texto)
        self.ok("F1", "s2", "--entrega", "o b novo")
        self.ok("F1", "s3", "--antes-de", "s1")
        self.ok("F1", "--nome", "d", "--entrega", "o d")
        bruto = subprocess.run(["git", "show", "main:" + ARQ], cwd=str(self.bare), stdout=subprocess.PIPE,
                               check=True).stdout.decode("utf-8")
        self.assertEqual(bruto, CABECALHO + "- s3 · c · o c\r\n- s1 · a · o a\r\n- s2 · b · o b novo\n"
                         "- s4 · d · o d · em palavras simples: %s\n" % SIMPLES)

    def test_ultima_linha_sem_quebra_fica_sem_quebra(self):
        # revisão do código, rodada 4, R1: a última linha sem quebra de linha não muda quando outra é editada
        self.no_semente(ARQ, CABECALHO + "- s1 · a · o a\n- s2 · b · o b")
        self.ok("F1", "s1", "--entrega", "o a novo")
        bruto = subprocess.run(["git", "show", "main:" + ARQ], cwd=str(self.bare), stdout=subprocess.PIPE,
                               check=True).stdout.decode("utf-8")
        self.assertEqual(bruto, CABECALHO + "- s1 · a · o a novo\n- s2 · b · o b")
        self.ok("F1", "--nome", "c", "--entrega", "o c")
        self.assertEqual(self.linhas(), ["- s1 · a · o a novo", "- s2 · b · o b", "- s3 · c · o c"])

    def test_editar_a_posicao(self):
        self.ok("F1", "s3", "--antes-de", "s1")
        self.assertEqual([l[:4] for l in self.linhas()], ["- s3", "- s1", "- s2"])
        self.ok("F1", "s3", "--fim")
        self.assertEqual([l[:4] for l in self.linhas()], ["- s1", "- s2", "- s3"])

    def test_descartar_deixa_a_linha_com_data_e_motivo(self):
        self.ok("F1", "s3", "--descartar", "--motivo", "virou outra frente")
        self.assertEqual(self.linhas()[2], "- s3 · c · o c · descartada %s: virou outra frente" % HOJE)
        self.ok("F1", "s2", "--descartar", "--motivo", "junto da s1", "--data", "2026-12-01")
        self.assertEqual(self.linhas()[1], "- s2 · b · o b · depois de s1 · descartada 2026-12-01: junto da s1")
        self.assertEqual(len(self.linhas()), 3)

    def test_motivo_com_outro_descarte_no_meio_le_inteiro(self):
        # revisão do código, rodada 1, R2: o sufixo de descarte é o primeiro, e o motivo fica inteiro
        self.ok("F1", "s2", "--descartar", "--motivo", "substituída · descartada 2026-12-01: teste")
        rc, out = self.le("fatias", "F1")
        self.assertEqual(rc, 0, out)
        self.assertIn("s2 · descartada %s: substituída · descartada 2026-12-01: teste · b · o b · depois de s1" % HOJE,
                      out)


class AT003_Recusas(Base):
    def setUp(self):
        super().setUp()
        self.ledger(1)
        self.semeia("- s1 · a · o a", "- s2 · b · o b · depois de s1", "- s3 · c · o c · depois de s2",
                    "- s4 · d · o d · descartada 2026-12-01: saiu")

    def test_descartar_publicada_por_uma_feature_anterior_recusa(self):
        self.duas_features()
        antes = self.commits_main()
        rc, out = self.fatia("F1", "s1", "--descartar", "--motivo", "x", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("já foi publicada", out)
        self.assertEqual(self.commits_main(), antes)

    def test_recusa_sem_commit(self):
        antes = self.commits_main()
        futuro = (datetime.date.fromisoformat(HOJE) + datetime.timedelta(days=2)).isoformat()
        casos = [
            (("F9", "--nome", "x", "--entrega", "y"), 2),
            (("F1", "--nome", "   ", "--entrega", "y"), 2),
            (("F1", "--nome", "n" * 81, "--entrega", "y"), 2),
            (("F1", "--nome", "a · b", "--entrega", "y"), 2),
            (("F1", "--nome", "x", "--entrega", "   "), 2),
            (("F1", "--nome", "x", "--entrega", "e" * 301), 2),
            (("F1", "--nome", "x", "--entrega", "algo · depois de s1"), 2),
            (("F1", "--nome", "x", "--entrega", "algo · descartada ontem"), 2),
            (("F1", "--nome", "x", "--entrega", "y", "--depois-de", "s9"), 2),
            (("F1", "--nome", "x", "--entrega", "y", "--antes-de", "s9"), 2),
            (("F1", "s9", "--nome", "x"), 2),
            (("F1", "s2", "--descartar"), 2),
            (("F1", "s2", "--descartar", "--motivo", "m" * 201), 2),
            (("F1", "s2", "--descartar", "--motivo", "m", "--data", futuro), 2),
            (("F1", "s1", "--descartar", "--motivo", "publicada"), 2),
            (("F1", "s4", "--descartar", "--motivo", "de novo"), 2),
            (("F1", "s4", "--nome", "volta"), 2),
            (("F1", "s2", "--depois-de", "s2"), 2),
            (("F1", "s2", "--depois-de", "s3"), 2),
            (("F1", "s2", "--antes-de", "s2"), 2),
            (("F1",), 64),
            (("F1", "s2"), 64),
            (("F1", "--nome", "x"), 64),
            (("F1", "x2", "--nome", "x"), 64),
            (("F1", "--nome", "x", "--entrega", "y", "--fim"), 64),
            (("F1", "--nome", "x", "--entrega", "y", "--depois-de", "2"), 64),
            (("F1", "s2", "--descartar", "--motivo", "m", "--nome", "x"), 64),
            (("F1", "s2", "--motivo", "m"), 64),
            (("F1", "s2", "--antes-de", "s3", "--fim"), 64),
            (("F1", "s2", "--descartar", "--motivo", "m", "--data", "01/12/2026"), 64),
            (("../x", "--nome", "x", "--entrega", "y"), 64),
        ]
        for args, esperado in casos:
            rc, out = self.fatia(*args, "--push")
            self.assertEqual(rc, esperado, "%s: %s" % (args, out))
            self.assertIn("RESULTADO: REPROVOU" if esperado == 2 else "RESULTADO: ERRO DE USO", out)
            self.assertNotIn("Traceback", out)
        self.assertEqual(self.commits_main(), antes)

    def test_nada_muda_sai_10(self):
        antes = self.commits_main()
        for args in (("F1", "s2", "--nome", "b"), ("F1", "s1", "--antes-de", "s2"), ("F1", "s3", "--depois-de", "s2")):
            rc, out = self.fatia(*args, "--push")
            self.assertEqual(rc, 10, "%s: %s" % (args, out))
        self.assertEqual(self.commits_main(), antes)

    def test_no_teto_exato_passa(self):
        self.ok("F1", "--nome", "n" * 80, "--entrega", "e" * 300)
        self.ok("F1", "s3", "--descartar", "--motivo", "m" * 200)

    def test_arquivo_fora_do_molde_recusa(self):
        self.semeia("- s1 · a · o a", "linha solta")
        antes = self.commits_main()
        rc, out = self.fatia("F1", "--nome", "x", "--entrega", "y", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("%s:6" % ARQ, out)
        self.assertEqual(self.commits_main(), antes)


class AT004_Varredura(Base):
    @unittest.skipUnless(s1.TEM_GITLEAKS, "a varredura de segredo precisa do gitleaks")
    def test_dado_pessoal_recusado_sem_o_trecho(self):
        self.semeia("- s1 · a · o a")
        antes = self.commits_main()
        cpf, email = s1.cpf_valido(), s1.email_de_pessoa()
        casos = ((("F1", "--nome", "cliente %s" % cpf, "--entrega", "y"), cpf),
                 (("F1", "--nome", "x", "--entrega", "contato %s" % email), email),
                 (("F1", "s1", "--descartar", "--motivo", "pedido de %s" % email), email))
        for args, valor in casos:
            rc, out = self.fatia(*args, "--push")
            self.assertEqual(rc, 2, out)
            self.assertNotIn(valor, out, "o trecho apareceu na saída")
            self.assertIn("a fatia", out)
        self.assertEqual(self.commits_main(), antes)

    def test_a_dispensa_nao_vale_na_fatia(self):
        rc, out = self.fatia("F1", "--nome", "x", "--entrega", "exemplo docs-varredura: aceito — x", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("docs-varredura:", out)
        self.assertEqual(self.no_bare(ARQ), None)

    def test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias(self):
        env = self.env_sem_gitleaks()
        rc, out = self.fatia("F1", "--nome", "x", "--entrega", "limpa", "--push", env=env)
        self.assertEqual(rc, 2, out)
        self.assertIn("--aceito-nao-conferido", out)
        cpf = s1.cpf_valido()
        rc, out = self.fatia("F1", "--nome", "x", "--entrega", "cliente %s" % cpf, "--aceito-nao-conferido", "--push",
                             env=env)
        self.assertEqual(rc, 2, out)
        self.assertNotIn(cpf, out)
        rc, out = self.fatia("F1", "--nome", "x", "--entrega", "limpa", "--aceito-nao-conferido", "--push", env=env)
        self.assertEqual(rc, 0, out)
        self.assertIn("não rodou", out)


class AT005_Leitor(Base):
    def test_fatias_lista_com_o_estado_derivado(self):
        self.ledger(1)
        self.ledger(2, estado="parcial")
        self.no_semente("sdd/features/DEFINE_F1_LOJA_s4.md", "# define\n")
        self.semeia("- s2 · b · o b", "- s4 · d · o d · depois de s2", "- s5 · e · o e · depois de s4",
                    "- s6 · f · o f · descartada 2026-12-01: saiu", "- s7 · g · o g · depois de s9")
        rc, out = self.le("fatias", "F1")
        self.assertEqual(rc, 0, out)
        self.assertEqual([l for l in out.splitlines() if l.startswith("s")], [
            "s1 · publicada v1.1.0",
            "s2 · publicada v1.2.0 (parcial) · b · o b",
            "s4 · em construção · d · o d · depois de s2",
            "s5 · planejada · e · o e · depois de s4",
            "s6 · descartada 2026-12-01: saiu · f · o f",
            "s7 · planejada · g · o g · depois de s9 ⚠️ depende de s9, que não existe",
        ])

    def test_em_construcao_pela_branch_aberta_da_frente(self):
        self.com_fila(f38.FILA.replace("- features: F1_LOJA", "- features: F1_LOJA\n- branch: loja-s2"))
        self.semeia("- s2 · b · o b")
        self.git(self.a, "switch", "-q", "-c", "loja-s2", "origin/main")
        self.escreve(self.a, "sdd/features/BRAINSTORM_F1_LOJA_s2.md", "# b\n")
        self.commit(self.a, "brainstorm")
        rc, out = self.le("fatias", "F1")
        self.assertEqual(rc, 0, out)
        self.assertIn("s2 · em construção · b · o b", out)

    def test_frente_com_duas_features_conta_as_publicadas_de_todas(self):
        # raio de impacto: o que saiu pela 1ª feature continua publicado depois que a frente ganha a 2ª
        self.duas_features()
        self.ledger(1)
        self.ledger(5)
        self.no_semente("sdd/features/DEFINE_F1_LOJA_s2.md", "# define\n")
        self.semeia("- s1 · a · o a", "- s2 · b · o b", "- s3 · c · o c")
        rc, out = self.le("fatias", "F1")
        self.assertEqual(rc, 0, out)
        self.assertIn("s1 · publicada v1.1.0", out)
        self.assertIn("s2 · em construção", out)
        self.assertIn("s3 · planejada", out)
        self.assertIn("s5 · publicada v1.5.0", out)

    def test_sem_fatias_fora_da_fila_e_fora_do_molde(self):
        rc, out = self.le("fatias", "F2")
        self.assertEqual(rc, 10, out)
        rc, out = self.le("fatias", "F9")
        self.assertEqual(rc, 2, out)
        self.semeia("- s1 · a · o a", "texto solto")
        rc, out = self.le("fatias", "F1")
        self.assertEqual(rc, 2, out)
        self.assertIn("s1 · planejada · a · o a", out)
        self.assertIn("🔴 %s:6" % ARQ, out)

    def test_checar(self):
        boa = CABECALHO + "- s1 · a · o a\n- s2 · b · o b · depois de s1\n- s3 · c · o c · descartada 2026-12-01: x\n"
        rc, out = self.le("fatias", "--checar", self.arquivo("boa.md", boa))
        self.assertEqual(rc, 0, out)
        ruins = {
            "repetido": "- s1 · a · o a\n- s1 · b · o b\n",
            "dela mesma": "- s1 · a · o a · depois de s1\n",
            "ciclo": "- s1 · a · o a · depois de s2\n- s2 · b · o b · depois de s1\n",
            "solta": "- s1 · a · o a\ntexto solto\n",
            "sem os campos": "- s1 · só o nome\n",
            "sem código": "- a · o a\n",
        }
        for nome, texto in ruins.items():
            rc, out = self.le("fatias", "--checar", self.arquivo("ruim.md", texto))
            self.assertEqual(rc, 2, "%s: %s" % (nome, out))
            self.assertRegex(out, r"ruim\.md:\d+", nome)


class AT006_EstadoProximoPrompt(Base):
    def setUp(self):
        super().setUp()
        self.ledger(1, estado="parcial")

    def test_estado_acrescenta_as_nao_publicadas(self):
        self.no_semente("sdd/features/DEFINE_F1_LOJA_s2.md", "# define\n")
        self.semeia("- s1 · a · o a", "- s2 · b · o b", "- s3 · c · o c", "- s4 · d · o d · descartada 2026-12-01: x")
        rc, out = self.le("estado")
        self.assertEqual(rc, 0, out)
        self.assertIn("fatias: s1 v1.1.0 (parcial) · s2 em construção (b) · s3 planejada (c)", out)

    def test_linha_fatias_tambem_sem_ledger(self):
        self.semeia("- s1 · a · o a", rel="sdd/fatias/F2.md")
        rc, out = self.le("estado")
        self.assertEqual(rc, 0, out)
        self.assertIn("fatias: s1 planejada (a)", out)

    def test_proximo_diz_a_primeira_planejada(self):
        rc, out = self.le("proximo")
        self.assertIn("próxima ação: decidir a próxima fatia", out)
        self.semeia("- s2 · frete · o frete", "- s3 · cupom · o cupom")
        rc, out = self.le("proximo")
        self.assertEqual(rc, 0, out)
        self.assertIn("próxima ação: s2 frete", out)
        self.com_fila(f38.FILA.replace("- features: F1_LOJA", "- features: F1_LOJA\n- proxima: escrever o README"))
        rc, out = self.le("proximo")
        self.assertIn("próxima ação: escrever o README", out)

    def test_ficha_prompt_termina_com_as_fatias(self):
        self.no_semente("sdd/frentes/F1.md", f38.ficha(titulo="# F1 Loja"))
        rc, sem = self.le("ficha", "F1", "--prompt")
        self.assertEqual(rc, 0, sem)
        self.semeia("- s1 · a · o a", "- s2 · b · o b · depois de s1", "- s3 · c · o c · descartada 2026-12-01: x")
        rc, com = self.le("ficha", "F1", "--prompt")
        self.assertEqual(rc, 0, com)
        self.assertTrue(com.startswith(sem.replace("RESULTADO: OK", "").rstrip("\n")), com)
        self.assertEqual([l for l in com.rstrip("\n").splitlines() if l][-3:], [
            "Fatias da frente (sdd/fatias/F1.md):",
            "s1 · publicada v1.1.0 (parcial) · a · o a",
            "s2 · planejada · b · o b · depois de s1",
        ])

    def test_ficha_prompt_traz_as_publicadas_so_do_ledger(self):
        # revisão do código, rodada 2, R1: a s1 só tem ledger; a sessão nova precisa vê-la antes das do arquivo
        self.no_semente("sdd/frentes/F1.md", f38.ficha(titulo="# F1 Loja"))
        self.semeia("- s2 · b · o b")
        rc, com = self.le("ficha", "F1", "--prompt")
        self.assertEqual(rc, 0, com)
        self.assertEqual([l for l in com.rstrip("\n").splitlines() if l][-3:], [
            "Fatias da frente (sdd/fatias/F1.md):",
            "s1 · publicada v1.1.0 (parcial)",
            "s2 · planejada · b · o b",
        ])

    def test_ficha_prompt_avisa_a_dependencia_que_nao_existe(self):
        # revisão do código, rodada 4, R2: o mesmo ⚠️ do roadmap.sh fatias
        self.no_semente("sdd/frentes/F1.md", f38.ficha(titulo="# F1 Loja"))
        self.semeia("- s2 · b · o b · depois de s1", "- s3 · c · o c · depois de s9")
        rc, out = self.le("ficha", "F1", "--prompt")
        self.assertEqual(rc, 0, out)
        self.assertIn("s2 · planejada · b · o b · depois de s1\n", out)
        self.assertIn("s3 · planejada · c · o c · depois de s9 ⚠️ depende de s9, que não existe", out)

    def test_ficha_prompt_so_com_descartadas_mantem_o_bloco(self):
        # revisão do código, rodada 6, R1
        self.no_semente("sdd/frentes/F2.md", f38.ficha())
        self.semeia("- s1 · a · o a · descartada 2026-12-01: x", rel="sdd/fatias/F2.md")
        rc, out = self.le("ficha", "F2", "--prompt")
        self.assertEqual(rc, 0, out)
        self.assertEqual([l for l in out.rstrip("\n").splitlines() if l][-2:], [
            "Fatias da frente (sdd/fatias/F2.md):",
            "(nenhuma em aberto; as descartadas ficam no arquivo)",
        ])

    def test_ficha_prompt_sem_a_frente_na_fila_mostra_o_arquivo(self):
        self.no_semente("sdd/frentes/F3.md", f38.ficha(titulo="# F3 Agenda"))
        self.semeia("- s1 · a · o a", "linha solta", rel="sdd/fatias/F3.md")
        rc, out = self.le("ficha", "F3", "--prompt")
        self.assertEqual(rc, 0, out)
        self.assertIn("s1 · planejada · a · o a", out)
        self.assertIn("1 linha(s) fora do molde", out)


class AT007_Reenvio(Base):
    def entre_tentativas(self, texto: str) -> None:
        """Outra sessão muda o arquivo entre a busca e o push: o remoto recusa o 1º push e põe a dela na main."""
        b = self.clone("b")
        self.escreve(b, ARQ, texto)
        self.commit(b, "roadmap: fatia F1 (outra sessão)")
        self.git(b, "push", "-q", "origin", "HEAD:refs/heads/outra")
        sha = self.git(b, "rev-parse", "HEAD").strip()
        cont = self.tmp / "recusas"
        cont.write_text("0", encoding="utf-8")
        h = self.bare / "hooks" / "pre-receive"
        h.write_text("#!/bin/sh\nif [ \"$(cat '%s')\" = 0 ]; then echo 1 > '%s'; "
                     "env -u GIT_QUARANTINE_PATH git update-ref refs/heads/main %s; exit 1; fi\nexit 0\n"
                     % (cont.as_posix(), cont.as_posix(), sha), encoding="utf-8")
        h.chmod(0o755)

    def setUp(self):
        super().setUp()
        self.base_fat = CABECALHO + "- s1 · a · o a\n"
        self.no_semente(ARQ, self.base_fat)

    def test_incluir_refaz_com_o_proximo_codigo(self):
        self.entre_tentativas(self.base_fat + "- s2 · OUTRA_SESSAO · o outro\n")
        out = self.ok("F1", "--nome", "MINHA_SESSAO", "--entrega", "o meu")
        self.assertIn("o código mudou: s2 → s3", out)
        self.assertEqual(self.linhas()[1:], ["- s2 · OUTRA_SESSAO · o outro", "- s3 · MINHA_SESSAO · o meu"])

    def test_editar_a_linha_mudada_no_meio_sai_20(self):
        self.entre_tentativas(CABECALHO + "- s1 · a · o a da outra sessão\n")
        rc, out = self.fatia("F1", "s1", "--entrega", "o a meu", "--push")
        self.assertEqual(rc, 20, out)
        self.assertEqual(self.linhas(), ["- s1 · a · o a da outra sessão"])

    def test_descartar_com_outra_linha_mudada_segue(self):
        self.entre_tentativas(self.base_fat + "- s2 · b · o b\n")
        self.ok("F1", "s1", "--descartar", "--motivo", "saiu")
        self.assertEqual(self.linhas(), ["- s1 · a · o a · descartada %s: saiu" % HOJE, "- s2 · b · o b"])

    def test_o_mesmo_pedido_ja_na_padrao_sai_0(self):
        self.entre_tentativas(CABECALHO + "- s1 · a · o a novo\n")
        out = self.ok("F1", "s1", "--entrega", "o a novo")
        self.assertIn("o 1º envio tinha entrado", out)

    def test_o_mesmo_pedido_ja_na_padrao_com_outra_linha_nova_sai_0(self):
        # revisão do código, rodada 1, R3: vale a linha pedida (e a posição pedida), não o arquivo inteiro
        self.entre_tentativas(CABECALHO + "- s1 · a · o a novo\n- s2 · b · o b\n")
        out = self.ok("F1", "s1", "--entrega", "o a novo")
        self.assertIn("o 1º envio tinha entrado", out)
        self.assertEqual(self.linhas(), ["- s1 · a · o a novo", "- s2 · b · o b"])

    def test_a_linha_igual_fora_da_posicao_pedida_sai_20(self):
        self.no_semente(ARQ, self.base_fat + "- s2 · b · o b\n")
        self.entre_tentativas(CABECALHO + "- s1 · a · o a novo\n- s2 · b · o b\n")
        rc, out = self.fatia("F1", "s1", "--entrega", "o a novo", "--fim", "--push")
        self.assertEqual(rc, 20, out)


class AT008_Versao(Base):
    def copia_do_bin(self) -> str:
        pasta = self.tmp / "bin-copia"
        shutil.copytree(str(RAIZ / "sdd" / "bin"), str(pasta))
        return str(pasta / "roadmap-gravar.sh")

    def roda_cmd(self, cmd):
        return self.roda(cmd, self.a)

    def test_gravador_igual_a_uma_versao_antiga_recusa_em_todo_verbo(self):
        copia = self.copia_do_bin()
        with open(copia, encoding="utf-8", newline="") as h:
            velho = h.read()
        self.no_semente("sdd/bin/roadmap-gravar.sh", velho)
        self.no_semente("sdd/bin/roadmap-gravar.sh", velho + "# a versão nova\n")
        antes = self.commits_main()
        for args in (("fatia", "F1", "--nome", "a", "--entrega", "o a", "--simples", SIMPLES), ("editar", "F1", "--proxima", "x", "--push"),
                     ("decisao", "F1", "--texto", "x", "--push")):
            rc, out, err = self.roda_cmd([BASH, copia, *args])
            self.assertEqual(rc, 2, out + err)
            self.assertIn("sdd/bin/roadmap-gravar.sh", out + err)
            self.assertIn("versão antiga", out + err)
            self.assertIn("git pull", out + err)
            self.assertIn("de propósito", out + err)
        self.assertEqual(self.commits_main(), antes)

    def test_versao_antiga_trocada_num_merge_tambem_recusa(self):
        # revisão do código, rodada 1, R1: a padrão foi de B para C num merge com conflito; B continua antiga
        copia = self.copia_do_bin()
        with open(copia, encoding="utf-8", newline="") as h:
            velho = h.read()
        rel, sem = "sdd/bin/roadmap-gravar.sh", self.semente
        self.no_semente(rel, "# A\n")
        self.git(sem, "branch", "lado")
        self.no_semente(rel, velho)
        self.git(sem, "checkout", "-q", "lado")
        self.escreve(sem, rel, "# D\n")
        self.commit(sem, "lado")
        self.git(sem, "checkout", "-q", "main")
        rc, _, _ = self.roda(["git", "merge", "-q", "--no-edit", "lado"], sem)
        self.assertNotEqual(rc, 0, "o merge devia ter conflito")
        self.escreve(sem, rel, "# C\n")
        self.git(sem, "add", rel)
        self.git(sem, "commit", "-q", "--no-edit")
        self.git(sem, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")
        antes = self.commits_main()
        rc, out, err = self.roda_cmd([BASH, copia, "fatia", "F1", "--nome", "a", "--entrega", "o a", "--simples", SIMPLES, "--push"])
        self.assertEqual(rc, 2, out + err)
        self.assertIn("versão antiga", out + err)
        self.assertEqual(self.commits_main(), antes)

    def test_crlf_na_pasta_e_lf_na_padrao_e_igual(self):
        copia = self.copia_do_bin()
        fat = self.tmp / "bin-copia" / "fatias.py"
        lf = (RAIZ / "sdd" / "bin" / "fatias.py").read_bytes()
        fat.write_bytes(lf.replace(b"\n", b"\r\n"))
        self.no_semente("sdd/bin/fatias.py", lf.decode("utf-8"))
        self.git(self.a, "config", "core.autocrlf", "true")
        rc, out, err = self.roda_cmd([BASH, copia, "fatia", "F1", "--nome", "a", "--entrega", "o a", "--simples", SIMPLES])
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("difere", out + err)

    def test_vizinho_antigo_tambem_recusa(self):
        copia = self.copia_do_bin()
        fat = (RAIZ / "sdd" / "bin" / "fatias.py").read_text(encoding="utf-8")
        self.no_semente("sdd/bin/fatias.py", fat)
        self.no_semente("sdd/bin/fatias.py", fat + "# nova\n")
        rc, out, err = self.roda_cmd([BASH, copia, "fatia", "F1", "--nome", "a", "--entrega", "o a", "--simples", SIMPLES, "--push"])
        self.assertEqual(rc, 2, out + err)
        self.assertIn("sdd/bin/fatias.py", out + err)

    def vizinho_antigo(self, nome: str) -> None:
        copia = self.copia_do_bin()
        txt = (RAIZ / "sdd" / "bin" / nome).read_text(encoding="utf-8")
        self.no_semente("sdd/bin/" + nome, txt)
        self.no_semente("sdd/bin/" + nome, txt + "# nova\n")
        antes = self.commits_main()
        rc, out, err = self.roda_cmd([BASH, copia, "fatia", "F1", "--nome", "a", "--entrega", "o a", "--simples", SIMPLES, "--push"])
        self.assertEqual(rc, 2, out + err)
        self.assertIn("sdd/bin/" + nome, out + err)
        self.assertIn("versão antiga", out + err)
        self.assertEqual(self.commits_main(), antes)

    def test_varredura_antiga_tambem_recusa(self):
        # raio de impacto: as regras da varredura moram no .py, não no .sh que o chama
        self.vizinho_antigo("docs-varredura.py")

    def test_carteira_antiga_tambem_recusa(self):
        self.vizinho_antigo("carteira.sh")

    def test_diferente_e_fora_do_historico_avisa_e_grava(self):
        self.no_semente("sdd/bin/roadmap-gravar.sh", "# um gravador de outra frente\n")
        out = self.ok("F1", "--nome", "a", "--entrega", "o a")
        self.assertIn("⚠️", out)
        self.assertIn("difere", out)
        self.assertEqual(self.linhas(), ["- s1 · a · o a"])

    def test_ausente_na_padrao_grava_sem_aviso(self):
        out = self.ok("F1", "--nome", "a", "--entrega", "o a")
        self.assertNotIn("difere", out)
        self.assertNotIn("versão antiga", out)


class AT009_ContinuaIgual(Base):
    def test_quadro_e_json_iguais_com_e_sem_o_arquivo(self):
        antes = {cmd: self.doc_json(cmd) for cmd in ("quadro", "estado")}
        rc, quadro_antes = self.le("quadro")
        self.no_semente(ARQ, CABECALHO + "- s1 · FATIA_NOME · FATIA_ENTREGA\n")
        for cmd in ("quadro", "estado"):
            rc, doc, bruto = self.doc_json(cmd)
            self.assertEqual(rc, 0, bruto)
            self.assertEqual(s1.sem_commit(doc), s1.sem_commit(antes[cmd][1]), cmd)
            for proibido in ("FATIA_NOME", "FATIA_ENTREGA", "sdd/fatias"):
                self.assertNotIn(proibido, bruto, cmd)
        rc, quadro = self.le("quadro")
        self.assertEqual(quadro.split("\n", 1)[1], quadro_antes.split("\n", 1)[1])   # a 1ª linha traz o commit

    def test_estado_e_prompt_de_outra_frente_iguais(self):
        self.no_semente("sdd/frentes/F2.md", f38.ficha())
        rc, prompt_antes = self.le("ficha", "F2", "--prompt")
        rc, estado_antes = self.le("estado")
        self.no_semente(ARQ, CABECALHO + "- s1 · a · o a\n")
        rc, prompt = self.le("ficha", "F2", "--prompt")
        self.assertEqual(prompt, prompt_antes)
        rc, estado = self.le("estado")
        f2 = lambda t: [l for l in t.splitlines() if "F2" in l]
        self.assertEqual(f2(estado), f2(estado_antes))

    def test_gravador_igual_ao_da_padrao_nao_muda_a_saida(self):
        rc, sem = self.grava("editar", "F1", "--proxima", "x")
        with open(str(GRAVAR), encoding="utf-8", newline="") as h:
            self.no_semente("sdd/bin/roadmap-gravar.sh", h.read())
        rc, com = self.grava("editar", "F1", "--proxima", "x")
        self.assertEqual(rc, 0, com)
        for marca in ("⚠️", "🛑", "difere", "versão antiga"):
            self.assertEqual(marca in com, marca in sem, marca)


class AT010_Docs(unittest.TestCase):
    def test_uso_do_gravador_e_do_leitor(self):
        t = GRAVAR.read_text(encoding="utf-8")
        uso = t[t.index("# USO-INICIO"):t.index("# USO-FIM")]
        for termo in ("fatia <ID> --nome", "--entrega", "--descartar --motivo", "sdd/fatias/<ID>.md",
                      "Versão do gravador", "versão antiga"):
            self.assertIn(termo, uso, termo)
        ler = LER.read_text(encoding="utf-8")
        uso = ler[ler.index("# USO-INICIO"):ler.index("# USO-FIM")]
        for termo in ("roadmap.sh fatias <ID>", "roadmap.sh fatias --checar"):
            self.assertIn(termo, uso, termo)

    def test_skill_sdd_roadmap(self):
        t = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("**Fatia planejada**", t)
        bloco = t[t.index("**Fatia planejada**"):][:3000]
        for termo in ("fatia <ID> --nome", "--entrega", "OK", "--push", "--descartar", "roadmap.sh fatias",
                      "dado pessoal", "versão antiga", "à mão"):
            self.assertIn(termo, bloco, termo)

    def test_skill_sdd_release(self):
        t = (SKILLS / "sdd-release" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("roadmap.sh fatias", t)
        self.assertLessEqual(len(t.splitlines()), 500)

    def test_contrato_de_maquina(self):
        t = (RAIZ / "sdd" / "WORKFLOW_CONTRACTS.yaml").read_text(encoding="utf-8")
        for linha in ('      - "fatia"\n', '    - "fatias"\n', "sdd/fatias/<ID>.md"):
            self.assertIn(linha, t)

    def test_docs(self):
        for doc in ("docs/fronts-queue.md", "docs/pt-BR/fronts-queue.md"):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            for termo in ("fatia <ID> --nome", "sdd/fatias/<ID>.md", "roadmap.sh fatias", "--descartar"):
                self.assertIn(termo, t, "%s sem %s" % (doc, termo))
            self.assertIn("sdd/fatias/", t[t.index("filter-repo") - 600:t.index("filter-repo") + 600],
                          "%s: o pedido de eliminação não vale para sdd/fatias/" % doc)


if __name__ == "__main__":
    unittest.main()
