"""F62 s2: o verbo decisao do gravador da fila e as decisões que valem no Prompt de início.

`roadmap-gravar.sh decisao <ID> (--texto <t> [--decidida] [--por <quem>] [--substitui DEC-<n>] | --confirma DEC-<n>
--por <quem>) [--data AAAA-MM-DD]` acrescenta uma linha a `sdd/decisoes/<ID>.md` na branch padrão; `roadmap.sh decisoes`
lista e confere; `roadmap.sh ficha <ID> --prompt` termina com as decididas e as propostas que valem. Remoto temporário
(molde da s1, `test_f62_anexo`). AT-001 a AT-010 do DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.

O CPF e o e-mail de teste são montados em tempo de execução (LM-012, LM-054), como na s1.
"""
from __future__ import annotations

import datetime
import unittest

from apoio import BASH, RAIZ, relogio_fixo
import test_f38_ficha_da_frente as f38
import test_f62_anexo as s1

SKILLS = RAIZ / ".agents" / "skills"
GRAVAR = RAIZ / "sdd" / "bin" / "roadmap-gravar.sh"
ARQ = "sdd/decisoes/F1.md"
HOJE = "2026-12-16"   # fixa, e o gravador também a vê (relogio_fixo): a suíte pode atravessar a meia-noite (F75)
CABECALHO = ("# Decisões da frente F1\n\n<!-- Gravado só pelo gravador (roadmap-gravar.sh decisao); só por acréscimo: "
             "nunca edite uma linha. -->\n\n")


class Base(s1.Base):
    def setUp(self):
        super().setUp()
        self.env = relogio_fixo(self.env, HOJE)

    def decisao(self, *args: str, env: dict | None = None) -> tuple[int, str]:
        return self.grava("decisao", *args, env=env)

    def ok(self, *args: str) -> str:
        rc, out = self.decisao(*args, "--push")
        self.assertEqual(rc, 0, out)
        return out

    def linhas(self, rel: str = ARQ) -> list[str]:
        return [l for l in (self.no_bare(rel) or "").splitlines() if l.startswith("- DEC-")]


# ======================================================================================================================
class AT001_Grava(Base):
    def test_primeira_decisao_cria_o_arquivo_num_commit_so(self):
        fila = self.no_bare()
        antes = self.commits_main()
        self.ok("F1", "--texto", "a fatia sai em 4 partes")
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {ARQ})
        self.assertEqual(self.topo_msg(), "roadmap: decisao F1 DEC-1")
        self.assertEqual(self.no_bare(ARQ), CABECALHO + "- DEC-1 · %s · proposta · a fatia sai em 4 partes\n" % HOJE)
        self.assertEqual(self.no_bare(), fila, "a fila mudou")
        self.assertEqual(self.git(self.a, "status", "--porcelain").strip(), "", "a pasta de trabalho mudou")

    def test_sem_push_mostra_e_nao_envia(self):
        antes = self.commits_main()
        rc, out = self.decisao("F1", "--texto", "anexo primeiro")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes)
        self.assertIn("+++ b/" + ARQ, out)
        self.assertIn("+- DEC-1 · %s · proposta · anexo primeiro" % HOJE, out)
        self.assertIn("não enviado", out)


class AT002_CodigoEstado(Base):
    def test_codigos_em_sequencia_e_linhas_antigas_intactas(self):
        self.ok("F1", "--texto", "um")
        antes = self.no_bare(ARQ)
        self.ok("F1", "--texto", "dois", "--por", "agente")
        self.assertTrue(self.no_bare(ARQ).startswith(antes), "uma linha antiga mudou")
        antes = self.no_bare(ARQ)
        self.ok("F1", "--texto", "três", "--decidida", "--por", "Roberto", "--data", "2026-12-01")
        self.assertTrue(self.no_bare(ARQ).startswith(antes), "uma linha antiga mudou")
        self.assertEqual(self.linhas(), [
            "- DEC-1 · %s · proposta · um" % HOJE,
            "- DEC-2 · %s · proposta por agente · dois" % HOJE,
            "- DEC-3 · 2026-12-01 · decidida por Roberto · três",
        ])

    def test_codigo_continua_do_maior(self):
        self.no_semente(ARQ, CABECALHO + "- DEC-7 · 2026-12-01 · proposta · antiga\n")
        self.ok("F1", "--texto", "nova")
        self.assertEqual(self.linhas()[-1], "- DEC-8 · %s · proposta · nova" % HOJE)


class AT003_SubstituiConfirma(Base):
    def test_substitui_e_confirma_com_o_texto_identico(self):
        self.ok("F1", "--texto", "ordem: anexo · decisão · fatia", "--por", "agente")
        self.ok("F1", "--texto", "ordem antiga", "--decidida", "--por", "Roberto")
        self.ok("F1", "--texto", "ordem nova", "--decidida", "--por", "Roberto", "--substitui", "DEC-2")
        self.ok("F1", "--confirma", "DEC-1", "--por", "Roberto")
        self.assertEqual(self.linhas()[2:], [
            "- DEC-3 · %s · decidida por Roberto · ordem nova · substitui DEC-2" % HOJE,
            "- DEC-4 · %s · decidida por Roberto · ordem: anexo · decisão · fatia · substitui DEC-1" % HOJE,
        ])

    def test_mesma_decisao_que_vale_sai_10(self):
        self.ok("F1", "--texto", "igual")
        antes = self.commits_main()
        rc, out = self.decisao("F1", "--texto", "igual", "--push")
        self.assertEqual(rc, 10, out)
        self.assertEqual(self.commits_main(), antes)


class AT004_Recusas(Base):
    def test_recusa_sem_commit(self):
        self.ok("F1", "--texto", "proposta um")
        self.ok("F1", "--texto", "decidida dois", "--decidida", "--por", "Roberto")
        self.ok("F1", "--texto", "troca", "--decidida", "--por", "Roberto", "--substitui", "DEC-2")
        antes = self.commits_main()
        futuro = (datetime.date.fromisoformat(HOJE) + datetime.timedelta(days=2)).isoformat()
        casos = [
            (("F9", "--texto", "x"), 2),
            (("F1", "--texto", "x", "--decidida"), 2),
            (("F1", "--confirma", "DEC-1"), 2),
            (("F1", "--texto", "x", "--substitui", "DEC-9"), 2),
            (("F1", "--texto", "x", "--substitui", "DEC-2"), 2),
            (("F1", "--confirma", "DEC-3", "--por", "Roberto"), 2),
            (("F1", "--confirma", "DEC-1", "--por", "R", "--texto", "x"), 64),
            (("F1", "--confirma", "DEC-1", "--por", "R", "--substitui", "DEC-3"), 64),
            (("F1", "--confirma", "DEC-1", "--por", "R", "--decidida"), 64),
            (("F1", "--texto", "   "), 2),
            (("F1", "--texto", "x" * 501), 2),
            (("F1", "--texto", "a decisão · substitui DEC-1"), 2),
            (("F1", "--texto", "x", "--por", "p" * 61), 2),
            (("F1", "--texto", "x", "--por", "Ana · Bia"), 2),
            (("F1", "--texto", "x", "--data", "13/12/2026"), 64),
            (("F1", "--texto", "x", "--data", ""), 64),
            (("F1", "--texto", "x", "--data", futuro), 2),
            (("F1", "--texto", "x", "--substitui", "D2"), 64),
            (("F1",), 64),
            (("../x", "--texto", "x"), 64),
        ]
        for args, esperado in casos:
            rc, out = self.decisao(*args, "--push")
            self.assertEqual(rc, esperado, "%s: %s" % (args, out))
            self.assertIn("RESULTADO: REPROVOU" if esperado == 2 else "RESULTADO: ERRO DE USO", out)
            self.assertNotIn("Traceback", out)
        self.assertEqual(self.commits_main(), antes)

    def test_no_teto_exato_passa(self):
        self.ok("F1", "--texto", "x" * 500, "--por", "p" * 60)


class AT005_Varredura(Base):
    @unittest.skipUnless(s1.TEM_GITLEAKS, "a varredura de segredo precisa do gitleaks")
    def test_dado_pessoal_no_texto_e_no_por_recusado_sem_o_trecho(self):
        antes = self.commits_main()
        cpf, email = s1.cpf_valido(), s1.email_de_pessoa()
        for args, valor in ((("--texto", "cliente %s" % cpf), cpf), (("--texto", "contato %s" % email), email),
                            (("--texto", "ok", "--por", email), email)):
            rc, out = self.decisao("F1", *args, "--push")
            self.assertEqual(rc, 2, out)
            self.assertNotIn(valor, out, "o trecho apareceu na saída")
            self.assertNotIn("sdd-roadmap-varredura", out)
            self.assertIn("a decisão", out)
        self.assertEqual(self.commits_main(), antes)

    def test_a_proposta_editada_a_mao_com_a_dispensa_nao_e_confirmada(self):
        # revisão do código, rodada 1, R1: o texto copiado pelo --confirma passa pela mesma recusa da dispensa
        self.no_semente(ARQ, CABECALHO + "- DEC-1 · 2026-12-13 · proposta · exemplo docs-varredura: aceito — x\n")
        rc, out = self.decisao("F1", "--confirma", "DEC-1", "--por", "Roberto", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("docs-varredura:", out)
        self.assertEqual(len(self.linhas()), 1)

    @unittest.skipUnless(s1.TEM_GITLEAKS, "a varredura de segredo precisa do gitleaks")
    def test_a_dispensa_nao_vale_na_decisao(self):
        rc, out = self.decisao("F1", "--texto", "cliente %s docs-varredura: aceito — exemplo" % s1.cpf_valido(), "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("docs-varredura:", out)
        self.assertEqual(self.no_bare(ARQ), None)

    def test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias(self):
        env = self.env_sem_gitleaks()
        rc, out = self.decisao("F1", "--texto", "limpa", "--push", env=env)
        self.assertEqual(rc, 2, out)
        self.assertIn("--aceito-nao-conferido", out)
        cpf = s1.cpf_valido()
        rc, out = self.decisao("F1", "--texto", "cliente %s" % cpf, "--aceito-nao-conferido", "--push", env=env)
        self.assertEqual(rc, 2, out)
        self.assertNotIn(cpf, out)
        rc, out = self.decisao("F1", "--texto", "limpa", "--aceito-nao-conferido", "--push", env=env)
        self.assertEqual(rc, 0, out)
        self.assertIn("não rodou", out)


class AT006_Prompt(Base):
    def setUp(self):
        super().setUp()
        self.no_semente("sdd/frentes/F2.md", f38.ficha())

    def prompt(self) -> str:
        rc, out = self.le("ficha", "F2", "--prompt")
        self.assertEqual(rc, 0, out)
        return out

    def test_sem_decisoes_o_prompt_de_sempre(self):
        self.assertEqual(self.prompt().strip(), "PROMPT_SECRETO comece pelo editor.")

    def test_decididas_depois_propostas_sem_as_substituidas(self):
        sem = self.prompt()
        self.no_semente("sdd/anexos/F2/desenho.md", s1.LIMPO)
        texto = (CABECALHO.replace("F1", "F2")
                 + "- DEC-1 · 2026-12-13 · proposta por agente · anexo primeiro\n"
                 + "- DEC-2 · 2026-12-13 · decidida por Roberto · quatro fatias\n"
                 + "- DEC-3 · 2026-12-14 · decidida por Roberto · anexo primeiro · substitui DEC-1\n"
                 + "- DEC-4 · 2026-12-14 · proposta · versão do gravador na s3\n"
                 + "- DEC-5 · 2026-12-14 · decidida por Roberto · três fatias · substitui DEC-2\n")
        self.no_semente("sdd/decisoes/F2.md", texto)
        com = self.prompt()
        self.assertTrue(com.startswith(sem.rstrip("\n")), com)
        fim = com.rstrip("\n").splitlines()
        self.assertEqual(fim[-8:], [
            "",
            "Anexos da frente (sdd/anexos/F2/): desenho.md",
            "",
            "Decisões da frente (sdd/decisoes/F2.md):",
            "- DEC-3 · 2026-12-14 · decidida por Roberto · anexo primeiro",
            "- DEC-5 · 2026-12-14 · decidida por Roberto · três fatias",
            "Propostas, a confirmar com a pessoa:",
            "- DEC-4 · 2026-12-14 · proposta · versão do gravador na s3",
        ])

    def test_linha_fora_do_molde_avisa_sem_esconder_as_boas(self):
        self.no_semente("sdd/decisoes/F2.md", CABECALHO + "- DEC-1 · 2026-12-13 · proposta · boa\nlixo solto\n")
        out = self.prompt()
        self.assertIn("- DEC-1 · 2026-12-13 · proposta · boa", out)
        self.assertIn("1 linha(s) fora do molde", out)


class AT007_Leitor(Base):
    def test_decisoes_lista_com_o_estado(self):
        self.ok("F1", "--texto", "um", "--por", "agente")
        self.ok("F1", "--confirma", "DEC-1", "--por", "Roberto")
        rc, out = self.le("decisoes", "F1")
        self.assertEqual(rc, 0, out)
        self.assertIn("- DEC-1 · %s · proposta por agente · um  → substituída por DEC-2" % HOJE, out)
        self.assertIn("- DEC-2 · %s · decidida por Roberto · um · substitui DEC-1  → vale" % HOJE, out)
        rc, out = self.le("decisoes", "F2")
        self.assertEqual(rc, 11, out)

    def test_checar(self):
        boa = CABECALHO + "- DEC-1 · 2026-12-13 · proposta · a\n- DEC-2 · 2026-12-13 · decidida por R · a · substitui DEC-1\n"
        rc, out = self.le("decisoes", "--checar", self.arquivo("boa.md", boa))
        self.assertEqual(rc, 0, out)
        ruins = {
            "repetido": "- DEC-1 · 2026-12-13 · proposta · a\n- DEC-1 · 2026-12-13 · proposta · b\n",
            "inexistente": "- DEC-1 · 2026-12-13 · proposta · a · substitui DEC-5\n",
            "duas vezes": ("- DEC-1 · 2026-12-13 · proposta · a\n- DEC-2 · 2026-12-13 · proposta · b · substitui DEC-1\n"
                           "- DEC-3 · 2026-12-13 · proposta · c · substitui DEC-1\n"),
            "solta": "- DEC-1 · 2026-12-13 · proposta · a\ntexto solto\n",
            "decidida sem quem": "- DEC-1 · 2026-12-13 · decidida · a\n",
            "decidida por em branco": "- DEC-1 · 2026-12-13 · decidida por   · a\n",
            "proposta por em branco": "- DEC-1 · 2026-12-13 · proposta por   · a\n",
            "quem é o ponto": "- DEC-1 · 2026-12-13 · decidida por · · a\n",
        }
        for nome, texto in ruins.items():
            rc, out = self.le("decisoes", "--checar", self.arquivo("ruim.md", texto))
            self.assertEqual(rc, 2, "%s: %s" % (nome, out))
            self.assertRegex(out, r"ruim\.md:\d+", nome)


class AT008_Concorrencia(Base):
    def entre_tentativas(self, texto: str) -> None:
        """Outra sessão acrescenta uma decisão entre a busca e o push: o remoto recusa o 1º push e põe a dela na main."""
        b = self.clone("b")
        self.escreve(b, ARQ, texto)
        self.commit(b, "roadmap: decisao F1 (outra sessão)")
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
        self.base_dec = CABECALHO + "- DEC-1 · 2026-12-13 · proposta · primeira\n"
        self.no_semente(ARQ, self.base_dec)

    def test_a_da_outra_sessao_fica_e_o_codigo_sobe(self):
        self.entre_tentativas(self.base_dec + "- DEC-2 · 2026-12-13 · proposta · OUTRA_SESSAO\n")
        out = self.ok("F1", "--texto", "MINHA_SESSAO")
        self.assertIn("o código mudou: DEC-2 → DEC-3", out)
        self.assertEqual(self.linhas()[1:], ["- DEC-2 · 2026-12-13 · proposta · OUTRA_SESSAO",
                                             "- DEC-3 · %s · proposta · MINHA_SESSAO" % HOJE])

    def test_alvo_substituido_no_meio_recusa(self):
        self.entre_tentativas(self.base_dec + "- DEC-2 · 2026-12-13 · decidida por Bia · outra · substitui DEC-1\n")
        rc, out = self.decisao("F1", "--confirma", "DEC-1", "--por", "Roberto", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("já não vale", out)

    def test_o_mesmo_pedido_ja_na_padrao_sai_0(self):
        self.entre_tentativas(self.base_dec + "- DEC-2 · %s · proposta · MINHA_SESSAO\n" % HOJE)
        out = self.ok("F1", "--texto", "MINHA_SESSAO")
        self.assertIn("já tem esta decisão", out)
        self.assertEqual(len(self.linhas()), 2)

    def test_a_igual_ja_substituida_nao_conta_como_enviada(self):
        # revisão do código, rodada 6, R1: no reenvio, uma linha igual que já foi substituída não é "o 1º envio"
        base = (CABECALHO + "- DEC-1 · %s · proposta · REPETIDA\n- DEC-2 · %s · proposta · outra · substitui DEC-1\n"
                % (HOJE, HOJE))
        self.no_semente(ARQ, base)
        self.entre_tentativas(base + "- DEC-3 · %s · proposta · OUTRA_SESSAO\n" % HOJE)
        out = self.ok("F1", "--texto", "REPETIDA")
        self.assertNotIn("já tem esta decisão", out)
        self.assertEqual(self.linhas()[-1], "- DEC-4 · %s · proposta · REPETIDA" % HOJE)


class AT009_QuadroIgual(Base):
    def test_quadro_e_estado_iguais_com_e_sem_decisoes(self):
        antes = {cmd: self.doc_json(cmd) for cmd in ("quadro", "estado")}
        self.no_semente("sdd/decisoes/F2.md", CABECALHO.replace("F1", "F2")
                        + "- DEC-1 · 2026-12-13 · decidida por Roberto · DECISAO_CONTEUDO\n")
        for cmd in ("quadro", "estado"):
            rc, doc, bruto = self.doc_json(cmd)
            self.assertEqual(rc, 0, bruto)
            self.assertEqual(s1.sem_commit(doc), s1.sem_commit(antes[cmd][1]), cmd)
            for proibido in ("DECISAO_CONTEUDO", "sdd/decisoes", "DEC-1"):
                self.assertNotIn(proibido, bruto, cmd)

    def test_encerrar_continua_gravando_a_chave_decisao_da_fila(self):
        self.no_semente("sdd/decisoes/F1.md", CABECALHO + "- DEC-1 · 2026-12-13 · proposta · datada\n")
        rc, out = self.grava("encerrar", "F1", "--motivo", "entregue", "--data", "2026-12-13", "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("- decisao: encerrada 2026-12-13, entregue", self.no_bare())


class AT010_Docs(unittest.TestCase):
    def test_uso_do_gravador_e_do_leitor(self):
        t = GRAVAR.read_text(encoding="utf-8")
        uso = t[t.index("# USO-INICIO"):t.index("# USO-FIM")]
        for termo in ("decisao <ID> --texto", "--confirma DEC-<n>", "--substitui DEC-<n>", "sdd/decisoes/<ID>.md",
                      "proposta"):
            self.assertIn(termo, uso, termo)
        ler = (RAIZ / "sdd" / "bin" / "roadmap.sh").read_text(encoding="utf-8")
        self.assertIn("roadmap.sh decisoes <ID>", ler[ler.index("# USO-INICIO"):ler.index("# USO-FIM")])

    def test_skill_sdd_roadmap(self):
        t = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("**Decisão datada**", t)
        bloco = t[t.index("**Decisão datada**"):][:2500]
        for termo in ("decisao <ID> --texto", "--confirma", "proposta", "--decidida", "--por", "OK", "--push",
                      "dado pessoal", "decisao:"):
            self.assertIn(termo, bloco, termo)

    def test_molde_da_ficha(self):
        t = (RAIZ / "sdd" / "templates" / "FICHA_FRENTE_TEMPLATE.md").read_text(encoding="utf-8")
        secao = t[t.index("## Decisões"):t.index("## Perguntas abertas")]
        self.assertIn("roadmap-gravar.sh decisao", secao)

    def test_docs(self):
        for doc in ("docs/fronts-queue.md", "docs/pt-BR/fronts-queue.md"):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            for termo in ("decisao <ID> --texto", "sdd/decisoes/<ID>.md", "--confirma DEC-<n>", "roadmap.sh decisoes",
                          "filter-repo"):
                self.assertIn(termo, t, "%s sem %s" % (doc, termo))


if __name__ == "__main__":
    unittest.main()
