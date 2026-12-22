"""F62 s4: a investigação com mais de um destino.

`roadmap-gravar.sh investigacao <ID> --de <arquivo> --nome <nome>` grava uma investigação extra em
`sdd/investigacoes/<ID>/<nome>.md`; `apontamento <ID> --para <caminho> --texto <frase>` (ou `--retirar`) grava em
`sdd/apontamentos/<ID>.md` um ponteiro para a investigação ou o anexo de outra frente; `roadmap.sh investigacoes <ID>` e o
`ficha --prompt` mostram as investigações, com a data, e os apontamentos; `investigacao-resumo.sh` monta o resumo que sai
para outro repositório; o `verify-gate.sh` reconhece a investigação da frente na linha Investigação do DEFINE. Remoto
temporário (molde da s1 a s3). AT-001 a AT-010 do DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s4.

O CPF e o e-mail de teste são montados em tempo de execução (LM-012, LM-020), como nas s1 a s3. As investigações de
exemplo do resumo são montadas aqui, sem ler sdd/investigacoes/ (LM-006: a cópia do gate pode não ter a pasta).
"""
from __future__ import annotations

import hashlib
import shutil
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, SEM_SYMLINK, WINDOWS, Sandbox
import test_f34_sdd_investigar as f34
import test_f38_ficha_da_frente as f38
import test_f62_anexo as s1

SKILLS = RAIZ / ".agents" / "skills"
GRAVAR = RAIZ / "sdd" / "bin" / "roadmap-gravar.sh"
LER = RAIZ / "sdd" / "bin" / "roadmap.sh"
RESUMO = RAIZ / "sdd" / "bin" / "investigacao-resumo.sh"
APO = "sdd/apontamentos/F2.md"
CABECALHO = ("# Apontamentos da frente F2\n\n<!-- Gravado só pelo gravador (roadmap-gravar.sh apontamento); uma linha por "
             "alvo. -->\n\n")
INV_F1 = "# Investigação da F1\n\nConferido em: 2026-12-10 · Commit: abc1234\n\n## Achados\n\nA loja vende.\n"
AVISO_G14 = "a varredura não reconhece nome de cliente nem outro dado pessoal em texto livre"

EXEMPLO = """# Investigação: a fila

Conferido em: 2026-12-10 · Commit: abc1234 · Vale até: o Build

## O que descobrimos

### 1. Como funciona hoje

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | o leitor lê a fila | sdd/bin/roadmap.sh:10 |
| I-02 | codigo | o gravador envia DADO_DO_I02 | sdd/bin/roadmap-gravar.sh:20 |
| I-03 | inferido | a fila não perde detalhe | de I-01, I-02 |

### 2. Fora do escopo

texto da seção dois
```
## não é título
| I-09 | dentro de cerca |
```

### 3. Depois

texto da seção três
"""


class Base(s1.Base):
    def setUp(self):
        super().setUp()
        self.no_semente("sdd/investigacoes/F1.md", INV_F1)
        self.no_semente("sdd/anexos/F1/tabela.md", "# Tabela\n\n| a | b |\n")

    def em_dia(self) -> None:
        """A semente alcança a main do remoto: o gravador enviou commits que ela não tem."""
        self.git(self.semente, "fetch", "-q", str(self.bare), "main")
        self.git(self.semente, "reset", "-q", "--hard", "FETCH_HEAD")

    def no_semente(self, rel: str, texto: str, msg: str = "doc") -> None:
        self.em_dia()
        super().no_semente(rel, texto, msg)

    def apaga(self, rel: str) -> None:
        self.em_dia()
        self.git(self.semente, "rm", "-q", rel)
        self.commit(self.semente, "apaga")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")

    def apontamento(self, *args: str, env: dict | None = None) -> tuple[int, str]:
        return self.grava("apontamento", *args, env=env)

    def ok(self, *args: str) -> str:
        rc, out = self.apontamento(*args, "--push")
        self.assertEqual(rc, 0, out)
        return out

    def linhas(self, rel: str = APO) -> list[str]:
        return [l for l in (self.no_bare(rel) or "").splitlines() if l.startswith("- ")]


# ======================================================================================================================
class AT001_Extra(Base):
    def test_extra_num_commit_so_sem_mudar_a_principal_nem_a_fila(self):
        self.no_semente("sdd/investigacoes/F1/outra.md", "# outra\n\nfica.\n")
        fila, principal = self.no_bare(), self.no_bare("sdd/investigacoes/F1.md")
        antes = self.commits_main()
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("web.md", "# Pesquisa web\n\nachado.\n"),
                             "--nome", "Pesquisa Web", "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {"sdd/investigacoes/F1/pesquisa-web.md"})
        self.assertEqual(self.topo_msg(), "roadmap: investigacao F1 pesquisa-web")
        self.assertEqual(self.no_bare("sdd/investigacoes/F1/pesquisa-web.md"), "# Pesquisa web\n\nachado.\n")
        self.assertEqual(self.no_bare("sdd/investigacoes/F1.md"), principal)
        self.assertEqual(self.no_bare("sdd/investigacoes/F1/outra.md"), "# outra\n\nfica.\n")
        self.assertEqual(self.no_bare(), fila, "a fila mudou")
        self.assertEqual(self.git(self.a, "status", "--porcelain").strip(), "", "a pasta de trabalho mudou")

    def test_sem_push_mostra_o_diff_e_o_aviso_e_nao_envia(self):
        antes = self.commits_main()
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("web.md", "# Pesquisa\n\nLINHA_NOVA\n"),
                             "--nome", "web")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes)
        self.assertIn("+++ b/sdd/investigacoes/F1/web.md", out)
        self.assertIn("+LINHA_NOVA", out)
        self.assertIn(AVISO_G14, out)
        self.assertIn("retirar não apaga", out)

    def test_a_principal_sem_push_nao_mostra_o_aviso(self):
        rc, out = self.grava("investigacao", "F2", "--de", self.arquivo("p.md", "# P\n\nx.\n"))
        self.assertEqual(rc, 0, out)
        self.assertNotIn(AVISO_G14, out)

    def test_nome_reservado_e_nome_vazio_recusados(self):
        antes = self.commits_main()
        # CI do Windows da v2.65.0: o Git Bash expande "***" como curinga de arquivo; "!!!" também fica vazio e não é
        for nome in ("con", "!!!"):
            rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("x.md", "# x\n"), "--nome", nome, "--push")
            self.assertEqual(rc, 2, out)
        self.assertEqual(self.commits_main(), antes)

    def test_a_mesma_extra_sai_10(self):
        self.no_semente("sdd/investigacoes/F1/web.md", "# Pesquisa\n")
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("web.md", "# Pesquisa\n"), "--nome", "web",
                             "--push")
        self.assertEqual(rc, 10, out)
        self.assertIn("sdd/investigacoes/F1/web.md", out)


class AT002_Apontar(Base):
    def test_aponta_investigacao_e_anexo_num_commit_cada(self):
        fila = self.no_bare()
        antes = self.commits_main()
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "leia a seção Achados")
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {APO})
        self.assertEqual(self.topo_msg(), "roadmap: apontamento F2 sdd/investigacoes/F1.md")
        self.assertEqual(self.no_bare(APO), CABECALHO + "- sdd/investigacoes/F1.md · leia a seção Achados\n")
        self.ok("F2", "--para", "sdd/anexos/F1/tabela.md", "--texto", "a tabela · com o ponto no meio")
        self.assertEqual(self.linhas(), ["- sdd/investigacoes/F1.md · leia a seção Achados",
                                         "- sdd/anexos/F1/tabela.md · a tabela · com o ponto no meio"])
        self.assertEqual(self.no_bare(), fila, "a fila mudou")
        self.assertEqual(self.git(self.a, "status", "--porcelain").strip(), "", "a pasta de trabalho mudou")

    def test_apontar_de_novo_troca_a_frase_no_lugar(self):
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "frase velha")
        self.ok("F2", "--para", "sdd/anexos/F1/tabela.md", "--texto", "a tabela")
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "frase nova")
        self.assertEqual(self.linhas(), ["- sdd/investigacoes/F1.md · frase nova", "- sdd/anexos/F1/tabela.md · a tabela"])

    def test_retirar_tira_so_a_linha_e_o_cabecalho_fica(self):
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "a")
        self.ok("F2", "--para", "sdd/anexos/F1/tabela.md", "--texto", "b")
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--retirar")
        self.assertEqual(self.topo_msg(), "roadmap: apontamento F2 retirar sdd/investigacoes/F1.md")
        self.assertEqual(self.linhas(), ["- sdd/anexos/F1/tabela.md · b"])
        self.ok("F2", "--para", "sdd/anexos/F1/tabela.md", "--retirar")
        self.assertEqual(self.no_bare(APO), CABECALHO)

    def test_retirar_vale_com_o_alvo_ja_apagado(self):
        self.ok("F2", "--para", "sdd/anexos/F1/tabela.md", "--texto", "b")
        self.apaga("sdd/anexos/F1/tabela.md")
        self.ok("F2", "--para", "sdd/anexos/F1/tabela.md", "--retirar")
        self.assertEqual(self.linhas(), [])

    def test_sem_push_mostra_o_diff_e_o_aviso(self):
        antes = self.commits_main()
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "FRASE_NOVA")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes)
        self.assertIn("+- sdd/investigacoes/F1.md · FRASE_NOVA", out)
        self.assertIn(AVISO_G14, out)


class AT003_Recusas(Base):
    def test_recusas_sem_commit(self):
        self.no_semente("sdd/frentes/F1.md", f38.ficha(titulo="# F1 Loja"))
        antes = self.commits_main()
        casos = (
            (("F9", "--para", "sdd/investigacoes/F1.md", "--texto", "x"), 2, "não está na fila"),
            (("F2", "--para", "sdd/investigacoes/F7.md", "--texto", "x"), 2, "não existe na origin"),
            (("F2", "--para", "sdd/frentes/F1.md", "--texto", "x"), 64, "fora do molde"),
            (("F2", "--para", "sdd/anexos/F1/../tabela.md", "--texto", "x"), 64, "fora do molde"),
            (("F2", "--para", "sdd/investigacoes/F2.md", "--texto", "x"), 2, "própria frente"),
            (("F2", "--para", "sdd/investigacoes/F1.md", "--retirar"), 2, "não aponta"),
            (("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "   "), 2, "vazia"),
            (("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "x" * 301), 2, "301 caracteres"),
            (("F2", "--para", "sdd/investigacoes/F1.md"), 64, "--texto"),
            (("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "x", "--retirar"), 64, "um dos dois"),
            (("F2", "--texto", "x"), 64, "--para"),
        )
        if not WINDOWS:
            # CI do Windows da v2.65.0: a quebra de linha não chega inteira num argumento pelo Git Bash
            casos += ((("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "a\nb"), 64, "quebra de linha"),)
        for args, rc_esperado, termo in casos:
            with self.subTest(args=args[:3]):
                rc, out = self.apontamento(*args, "--push")
                self.assertEqual(rc, rc_esperado, out)
                self.assertIn(termo, out)
        self.assertEqual(self.commits_main(), antes)

    def test_frase_no_teto_passa(self):
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "x" * 300)
        self.assertEqual(self.linhas(), ["- sdd/investigacoes/F1.md · " + "x" * 300])

    def test_arquivo_da_padrao_fora_do_molde_recusa(self):
        self.no_semente(APO, CABECALHO + "- sdd/investigacoes/F1.md · a\nlinha solta\n")
        antes = self.commits_main()
        rc, out = self.apontamento("F2", "--para", "sdd/anexos/F1/tabela.md", "--texto", "b", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("fora do molde", out)
        self.assertEqual(self.commits_main(), antes)

    def test_a_mesma_frase_sai_10(self):
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "a")
        antes = self.commits_main()
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "a", "--push")
        self.assertEqual(rc, 10, out)
        self.assertEqual(self.commits_main(), antes)


class AT004_Varredura(Base):
    @unittest.skipUnless(s1.TEM_GITLEAKS, "a varredura de segredo precisa do gitleaks")
    def test_dado_pessoal_recusado_sem_o_trecho(self):
        antes = self.commits_main()
        cpf, email = s1.cpf_valido(), s1.email_de_pessoa()
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "cliente %s" % cpf, "--push")
        self.assertEqual(rc, 2, out)
        self.assertNotIn(cpf, out, "o trecho apareceu na saída")
        self.assertIn("o apontamento", out)
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("w.md", "# W\n\ncontato %s\n" % email),
                             "--nome", "web", "--push")
        self.assertEqual(rc, 2, out)
        self.assertNotIn(email, out, "o trecho apareceu na saída")
        self.assertEqual(self.commits_main(), antes)

    def test_a_dispensa_nao_vale_no_apontamento(self):
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto",
                                   "exemplo docs-varredura: aceito — x", "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("docs-varredura:", out)
        self.assertEqual(self.no_bare(APO), None)

    def test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias(self):
        env = self.env_sem_gitleaks()
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "limpa", "--push", env=env)
        self.assertEqual(rc, 2, out)
        self.assertIn("--aceito-nao-conferido", out)
        cpf = s1.cpf_valido()
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "cliente %s" % cpf,
                                   "--aceito-nao-conferido", "--push", env=env)
        self.assertEqual(rc, 2, out)
        self.assertNotIn(cpf, out)
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "limpa",
                                   "--aceito-nao-conferido", "--push", env=env)
        self.assertEqual(rc, 0, out)
        self.assertIn("não rodou", out)


class AT005_Leitor(Base):
    def setUp(self):
        super().setUp()
        self.no_semente("sdd/investigacoes/F2.md", "# Investigação da F2\n\n**Conferido em:** 2026-12-05\n\n## A\n\nx\n")
        self.quando("2026-11-20T10:00:00")
        self.no_semente("sdd/investigacoes/F2/web.md", "# Pesquisa web\n\nsem cabeçalho.\n")
        self.no_semente("sdd/frentes/F2.md", f38.ficha())
        self.no_semente("sdd/anexos/F2/nota.md", "# nota\n")
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "leia Achados")
        self.ok("F2", "--para", "sdd/anexos/F1/tabela.md", "--texto", "a tabela")
        self.git(self.a, "fetch", "-q", "origin")

    BLOCO = ["Investigações da frente:",
             "- sdd/investigacoes/F2.md · conferida em 2026-12-05",
             "- sdd/investigacoes/F2/web.md · gravada em 2026-11-20",
             "Apontamentos da frente (sdd/apontamentos/F2.md):",
             "- sdd/investigacoes/F1.md · conferida em 2026-12-10 · leia Achados",
             "- sdd/anexos/F1/tabela.md · a tabela"]

    def test_investigacoes_mostra_o_bloco(self):
        rc, out = self.le("investigacoes", "F2")
        self.assertEqual(rc, 0, out)
        ls = out.splitlines()
        i = ls.index(self.BLOCO[0])
        self.assertEqual(ls[i:i + len(self.BLOCO)], self.BLOCO)

    def test_prompt_traz_o_bloco_depois_do_prompt_e_antes_dos_anexos(self):
        rc, out = self.le("ficha", "F2", "--prompt")
        self.assertEqual(rc, 0, out)
        ls = out.splitlines()
        p, i = ls.index("PROMPT_SECRETO comece pelo editor."), ls.index(self.BLOCO[0])
        a = next(n for n, l in enumerate(ls) if l.startswith("Anexos da frente"))
        self.assertLess(p, i)
        self.assertEqual(ls[i - 1], "")
        self.assertEqual(ls[i:i + len(self.BLOCO)], self.BLOCO)
        self.assertLess(i + len(self.BLOCO), a)

    def test_extras_na_ordem_do_nome_e_nao_do_hash(self):
        # revisão do código, rodada 6, R3: o ls-tree traz o hash antes do caminho; a ordem é a do nome
        def blob(c: str) -> str:
            b = c.encode()
            return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
        achou = next(((ca, cb) for ca, cb in (("# a %d\n" % i, "# b %d\n" % i) for i in range(200))
                      if blob(cb) < blob(ca)), None)
        self.assertIsNotNone(achou)
        self.no_semente("sdd/investigacoes/F2/a.md", achou[0])
        self.no_semente("sdd/investigacoes/F2/b.md", achou[1])
        self.git(self.a, "fetch", "-q", "origin")
        rc, out = self.le("investigacoes", "F2")
        self.assertEqual(rc, 0, out)
        self.assertLess(out.index("sdd/investigacoes/F2/a.md"), out.index("sdd/investigacoes/F2/b.md"))

    def test_conferido_em_no_meio_da_linha_nao_e_a_data(self):
        # revisão do código, rodada 6, N1 do auditor (rebatido): só a linha que começa com "Conferido em" é o campo
        self.no_semente("sdd/investigacoes/F2/ex.md", "# Ex\n\nExemplo: `Conferido em: 2020-01-01`\n\n"
                                                      "Conferido em: 2026-12-07\n\n## A\n\nx\n")
        self.git(self.a, "fetch", "-q", "origin")
        rc, out = self.le("investigacoes", "F2")
        self.assertIn("- sdd/investigacoes/F2/ex.md · conferida em 2026-12-07", out.splitlines())

    def test_alvo_apagado_aparece_com_aviso(self):
        self.apaga("sdd/anexos/F1/tabela.md")
        rc, out = self.le("investigacoes", "F2")
        self.assertEqual(rc, 0, out)
        self.assertIn("- sdd/anexos/F1/tabela.md · a tabela ⚠️ o arquivo não existe mais", out)

    def test_frente_sem_nada_sai_11_e_fora_do_molde_sai_2(self):
        rc, out = self.le("investigacoes", "F9")
        self.assertEqual(rc, 11, out)
        self.no_semente(APO, CABECALHO + "- sdd/investigacoes/F1.md · a\nlinha solta\n")
        rc, out = self.le("investigacoes", "F2")
        self.assertEqual(rc, 2, out)
        self.assertIn("🔴 sdd/apontamentos/F2.md:6", out)
        rc, out = self.le("ficha", "F2", "--prompt")
        self.assertEqual(rc, 0, out)
        self.assertIn("1 linha(s) fora do molde", out)

    def test_frase_acima_do_teto_no_arquivo_e_fora_do_molde(self):
        # revisão do código, rodada 2, R2
        self.no_semente(APO, CABECALHO + "- sdd/investigacoes/F1.md · " + "x" * 301 + "\n")
        rc, out = self.le("investigacoes", "F2")
        self.assertEqual(rc, 2, out)
        rc, out = self.apontamento("F2", "--para", "sdd/anexos/F1/tabela.md", "--texto", "b", "--push")
        self.assertEqual(rc, 2, out)

    def test_data_de_exemplo_dentro_de_cerca_nao_conta(self):
        # revisão do código, rodada 2, R3: a cerca de tils não fecha com crases
        self.no_semente("sdd/investigacoes/F2.md", "# I\n\n~~~~\n```\nConferido em: 2026-12-20\n```\n~~~~\n\n## A\n")
        rc, out = self.le("investigacoes", "F2")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("conferida em 2026-12-20", out)
        self.assertIn("- sdd/investigacoes/F2.md · gravada em", out)

    def test_lint_aceita_a_extra_de_frente_da_fila(self):
        rc, out = self.le("lint")
        self.assertNotIn("sdd/investigacoes/F2/web.md", out)
        self.no_semente("sdd/investigacoes/F9/solta.md", "# solta\n")
        rc, out = self.le("lint")
        self.assertIn("investigação sem frente na fila: sdd/investigacoes/F9/solta.md", out)


class AT006_Reenvio(Base):
    def entre_tentativas(self, texto: str | None, rel: str = APO) -> None:
        """Outra sessão muda o arquivo entre a busca e o push: o remoto recusa o 1º push e põe a dela na main."""
        b = self.clone("b")
        self.escreve(b, rel, texto)
        self.commit(b, "roadmap: (outra sessão)")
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
        self.base_apo = CABECALHO + "- sdd/investigacoes/F1.md · a\n"
        self.no_semente(APO, self.base_apo)

    def test_outro_alvo_gravado_no_meio_fica(self):
        self.entre_tentativas(self.base_apo + "- sdd/anexos/F1/tabela.md · da outra sessão\n")
        self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "a minha")
        self.assertEqual(self.linhas(), ["- sdd/investigacoes/F1.md · a minha",
                                         "- sdd/anexos/F1/tabela.md · da outra sessão"])

    def test_o_mesmo_alvo_mudado_no_meio_sai_20(self):
        self.entre_tentativas(CABECALHO + "- sdd/investigacoes/F1.md · da outra sessão\n")
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "a minha", "--push")
        self.assertEqual(rc, 20, out)
        self.assertEqual(self.linhas(), ["- sdd/investigacoes/F1.md · da outra sessão"])

    def test_o_mesmo_pedido_ja_na_padrao_sai_0(self):
        self.entre_tentativas(CABECALHO + "- sdd/investigacoes/F1.md · a minha\n")
        out = self.ok("F2", "--para", "sdd/investigacoes/F1.md", "--texto", "a minha")
        self.assertIn("o 1º envio tinha entrado", out)

    def test_retirar_com_a_linha_fora_do_molde_no_meio_nao_sai_0(self):
        # revisão do código, rodada 6, R1: a linha do alvo que a outra sessão deixou acima do teto não é "já retirada"
        longa = CABECALHO + "- sdd/investigacoes/F1.md · " + "x" * 301 + "\n"
        self.entre_tentativas(longa)
        rc, out = self.apontamento("F2", "--para", "sdd/investigacoes/F1.md", "--retirar", "--push")
        self.assertIn(rc, (2, 20), out)
        self.assertNotIn("o 1º envio tinha entrado", out)
        self.assertEqual(self.no_bare(APO), longa)

    def test_a_mesma_extra_com_outro_texto_no_meio_sai_20(self):
        self.no_semente("sdd/investigacoes/F1/web.md", "# web v1\n")
        self.entre_tentativas("# web da outra sessão\n", rel="sdd/investigacoes/F1/web.md")
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("web.md", "# web minha\n"), "--nome", "web",
                             "--push")
        self.assertEqual(rc, 20, out)
        self.assertEqual(self.no_bare("sdd/investigacoes/F1/web.md"), "# web da outra sessão\n")


# ======================================================================================================================
class BaseResumo(Sandbox):
    def setUp(self):
        super().setUp()
        self.fora = self.tmp / "fora"
        (self.fora / "sdd" / "investigacoes").mkdir(parents=True)
        self.inv = self.fora / "sdd" / "investigacoes" / "F9.md"
        self.inv.write_text(EXEMPLO, encoding="utf-8")
        self.saida = self.tmp / "saida"
        self.saida.mkdir()

    def resumo(self, *args: str, arq: Path | None = None, env: dict | None = None) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, str(RESUMO), str(arq or self.inv), *args], self.tmp, env)
        return rc, out + err

    def grava_resumo(self, *args: str, arq: Path | None = None, env: dict | None = None,
                     nome: str = "r.md") -> tuple[int, str, str | None]:
        destino = self.saida / nome
        rc, out = self.resumo(*args, "--para", str(destino), arq=arq, env=env)
        return rc, out, destino.read_text(encoding="utf-8") if destino.exists() else None


class AT007_Resumo(BaseResumo):
    def test_listar_mostra_itens_e_secoes(self):
        rc, out = self.resumo("--listar")
        self.assertEqual(rc, 0, out)
        self.assertIn("Itens: I-01, I-02, I-03", out)
        self.assertNotIn("I-09", out)
        for termo in ("1. O que descobrimos", "2.   1. Como funciona hoje", "3.   2. Fora do escopo"):
            self.assertIn(termo, out)
        self.assertNotIn("não é título", out)

    def test_itens_escolhidos_com_cabecalho_sem_o_nome_do_arquivo(self):
        rc, out, r = self.grava_resumo("--itens", "I-01,I-03")
        self.assertEqual(rc, 0, out)
        self.assertIn("GRAVADO:", out)
        esperado = ("# Resumo de investigação\n\nOrigem: investigação da frente F9\nConferida em: 2026-12-10\n"
                    "Versão do código: abc1234\n\n")
        self.assertTrue(r.startswith(esperado), r)
        self.assertIn("| ID | Classe | Afirmação | Evidência |\n|---|---|---|---|\n| I-01 |", r)
        self.assertIn("| I-03 | inferido |", r)
        self.assertNotIn("I-02 | codigo", r)
        self.assertNotIn("DADO_DO_I02", r)
        self.assertNotIn("F9.md", r)
        self.assertNotIn("seção dois", r)
        self.assertIn("I-03 cita I-02, que ficou de fora", out)
        self.assertNotIn("cita I-01", out)
        self.assertIn("leia o arquivo inteiro antes de usar", out)

    def test_secoes_escolhidas_ate_o_proximo_titulo_do_mesmo_nivel(self):
        rc, out, r = self.grava_resumo("--secoes", "3")
        self.assertEqual(rc, 0, out)
        self.assertIn("### 2. Fora do escopo\n\ntexto da seção dois\n```\n## não é título", r)
        self.assertNotIn("seção três", r)
        self.assertNotIn("I-01", r)

    def test_sem_cabecalho_e_fora_de_sdd_investigacoes(self):
        arq = self.tmp / "INVESTIGACAO_X.md"
        arq.write_text("# Investigação\n\nData: 3 de dezembro\n\n## Achados\n\nalgo achado\n", encoding="utf-8")
        rc, out, r = self.grava_resumo("--secoes", "1", arq=arq)
        self.assertEqual(rc, 0, out)
        for linha in ("Origem: investigação de outro repositório", "Conferida em: não informada",
                      "Versão do código: não informada", "## Achados\n\nalgo achado"):
            self.assertIn(linha, r)
        self.assertNotIn("INVESTIGACAO_X", r)

    def test_titulo_com_espacos_antes_do_cerquilha(self):
        # revisão do DESIGN, D1, N1: até 3 espaços antes do # ainda é título, e o nível conta os # depois deles
        arq = self.tmp / "recuo.md"
        arq.write_text("# T\n\n   ## Primeira\n\num\n\n  ### Dentro\n\ndois\n\n ## Segunda\n\ntrês\n", encoding="utf-8")
        rc, out = self.resumo("--listar", arq=arq)
        self.assertIn("1. Primeira", out)
        self.assertIn("2.   Dentro", out)
        self.assertIn("3. Segunda", out)
        rc, out, r = self.grava_resumo("--secoes", "1", arq=arq)
        self.assertEqual(rc, 0, out)
        self.assertIn("um", r)
        self.assertIn("dois", r)
        self.assertNotIn("três", r)

    def test_cerca_aninhada_nao_fecha_com_outro_marcador(self):
        # revisão do código, rodada 1, R2: a cerca fecha só com o mesmo caractere, de comprimento igual ou maior
        arq = self.tmp / "cercas.md"
        arq.write_text("# T\n\n## A\n\n| I-01 | codigo | real | x |\n\n~~~~markdown\n```\n| I-99 | codigo | exemplo | x |\n"
                       "## Falso\n```\n~~~~\n\n## B\n\nb\n", encoding="utf-8")
        rc, out = self.resumo("--listar", arq=arq)
        self.assertEqual(rc, 0, out)
        self.assertIn("Itens: I-01\n", out)
        self.assertNotIn("I-99", out)
        self.assertNotIn("Falso", out)
        self.assertIn("2. B", out)

    def test_item_que_entrou_pela_secao_nao_e_dado_como_de_fora(self):
        # revisão do código, rodada 1, R3: o aviso olha o que o resumo leva, itens e seções
        rc, out, r = self.grava_resumo("--itens", "I-03", "--secoes", "2")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("ficou de fora", out)
        rc, out, r = self.grava_resumo("--secoes", "2", nome="s.md")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("ficou de fora", out)

    def test_item_e_secao_que_se_cruzam_saem_uma_vez_na_ordem_do_documento(self):
        # revisão do código, rodada 2, R1: o item que está numa seção escolhida não se repete; seção e subseção juntas
        # saem uma vez; tudo na ordem do documento
        rc, out, r = self.grava_resumo("--itens", "I-03", "--secoes", "2")
        self.assertEqual(rc, 0, out)
        self.assertEqual(r.count("| I-03 |"), 1, r)
        self.assertLess(r.index("### 1. Como funciona hoje"), r.index("| I-03 |"))
        rc, out, r = self.grava_resumo("--secoes", "1,2", nome="s.md")
        self.assertEqual(rc, 0, out)
        self.assertEqual(r.count("### 1. Como funciona hoje"), 1, r)
        rc, out, r = self.grava_resumo("--secoes", "4", "--itens", "I-01", nome="o.md")
        self.assertEqual(rc, 0, out)
        self.assertLess(r.index("| I-01 |"), r.index("### 3. Depois"))

    def test_data_e_commit_de_exemplo_em_cerca_nao_contam(self):
        # revisão do código, rodada 3, R1
        arq = self.tmp / "sdd" / "investigacoes" / "F8.md"
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text("# I\n\n```\nConferido em: 2020-01-01 · Commit: abcdef0\n```\n\nConferido em: 2026-12-10 · Commit: "
                       "1234567\n\n## A\n\na\n", encoding="utf-8")
        rc, out, r = self.grava_resumo("--secoes", "1", arq=arq)
        self.assertEqual(rc, 0, out)
        self.assertIn("Conferida em: 2026-12-10\nVersão do código: 1234567\n", r)

    def test_data_e_commit_citados_no_meio_do_texto_nao_contam(self):
        # revisão do código, rodada 6, R2: só a linha que começa com "Conferido em" é o campo do cabeçalho
        arq = self.tmp / "sdd" / "investigacoes" / "F7.md"
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text("# I\n\nExemplo: `Conferido em: 2020-01-01 · Commit: deadbee`\n\nConferido em: 2026-12-10 · "
                       "Commit: abc1234\n\n## A\n\na\n", encoding="utf-8")
        rc, out, r = self.grava_resumo("--secoes", "1", arq=arq)
        self.assertEqual(rc, 0, out)
        self.assertIn("Conferida em: 2026-12-10\nVersão do código: abc1234\n", r)

    def test_titulo_de_nivel_1_fecha_a_secao(self):
        # revisão do código, rodada 4, R1: o apêndice depois de um "# " não entra na seção de cima
        arq = self.tmp / "apendice.md"
        arq.write_text("# T\n\n## Pública\n\npublico\n\n# Apêndice\n\nAPENDICE_INTERNO\n\n## Outra\n\nx\n",
                       encoding="utf-8")
        rc, out, r = self.grava_resumo("--secoes", "1", arq=arq)
        self.assertEqual(rc, 0, out)
        self.assertIn("publico", r)
        self.assertNotIn("APENDICE_INTERNO", r)

    def test_nome_curto_do_repositorio_tambem_avisa(self):
        # revisão do código, rodada 4, R2: o nome curto conta como palavra inteira
        repo = self.repo("rh")
        arq = self.escreve(repo, "sdd/investigacoes/F9.md", EXEMPLO.replace("o leitor lê a fila", "o RH lê a fila"))
        rc, out, r = self.grava_resumo("--itens", "I-01,I-02", arq=arq)
        self.assertEqual(rc, 0, out)
        self.assertIn("cita o nome do repositório de origem (1 vez(es))", out)

    @unittest.skipIf(*SEM_SYMLINK)
    def test_investigacao_lida_por_link_simbolico_tambem_avisa(self):
        # revisão do código, rodada 7, R1: o repositório é o do arquivo de verdade, não o da pasta do link
        repo = self.repo("projeto-sigiloso")
        arq = self.escreve(repo, "sdd/investigacoes/F9.md", EXEMPLO.replace("o leitor lê a fila",
                                                                             "o Projeto-Sigiloso lê a fila"))
        link = self.saida / "entrada.md"
        link.symlink_to(arq)
        rc, out, r = self.grava_resumo("--itens", "I-01", arq=link)
        self.assertEqual(rc, 0, out)
        self.assertIn("cita o nome do repositório de origem (1 vez(es))", out)

    def test_nome_do_repositorio_no_texto_avisa_sem_mostrar_o_nome(self):
        repo = self.repo("projeto-sigiloso")
        arq = self.escreve(repo, "sdd/investigacoes/F9.md", EXEMPLO.replace("o leitor lê a fila",
                                                                             "o Projeto-Sigiloso lê a fila"))
        rc, out, r = self.grava_resumo("--itens", "I-01", arq=arq)
        self.assertEqual(rc, 0, out)
        self.assertIn("cita o nome do repositório de origem (1 vez(es))", out)
        self.assertNotIn("sigiloso", out.lower())


class AT008_RecusasDoResumo(BaseResumo):
    def test_recusas_sem_gravar(self):
        repetido = self.tmp / "repetido.md"
        repetido.write_text(EXEMPLO + "\n| I-01 | codigo | de novo | x |\n", encoding="utf-8")
        invalido = self.tmp / "invalido.md"
        invalido.write_bytes(b"# x\n\n## A\n\n\xff\xfe\n")
        existe = self.saida / "existe.md"
        existe.write_text("antes\n", encoding="utf-8")
        repo = self.repo("destino")
        casos = (
            (("--itens", "I-99"), None, None, 2, "não está"),
            (("--secoes", "99"), None, None, 2, "não existe"),
            (("--itens", "I-01,I-01"), None, None, 2, "mais de uma vez"),
            (("--itens", "I-09"), None, None, 2, "não está"),
            (("--itens", "I-01"), repetido, None, 2, "aparece 2 vezes"),
            (("--secoes", "1"), invalido, None, 2, "UTF-8"),
            (("--itens", "1"), None, None, 64, "fora do molde"),
            (("--itens", "I-01"), None, existe, 2, "já existe"),
            (("--itens", "I-01"), None, repo / "r.md", 2, "repositório git"),
            (("--itens", "I-01"), None, self.tmp / "nao-ha" / "r.md", 2, "não existe"),
        )
        for args, arq, para, rc_esperado, termo in casos:
            with self.subTest(args=args, arq=arq, para=para):
                destino = para or self.saida / "r.md"
                rc, out = self.resumo(*args, "--para", str(destino), arq=arq)
                self.assertEqual(rc, rc_esperado, out)
                self.assertIn(termo, out)
                self.assertFalse((self.saida / "r.md").exists())
                self.assertFalse((repo / "r.md").exists())
        self.assertEqual(existe.read_text(encoding="utf-8"), "antes\n")
        rc, out = self.resumo()
        self.assertEqual(rc, 64, out)
        rc, out = self.resumo("--itens", "I-01")
        self.assertEqual(rc, 64, out)
        self.assertIn("--para", out)
        self.assertEqual(list(self.saida.iterdir()), [existe])

    def test_dentro_de_repositorio_que_o_git_nao_le_tambem_recusa(self):
        # revisão do código, rodada 1, R1: o git falhar (safe.directory, git ausente) não prova que a pasta está fora
        repo = self.repo("cego")
        (repo / "sub").mkdir()
        env = dict(self.env, GIT_DIR=str(self.tmp / "nao-existe"))   # o rev-parse falha, como com safe.directory
        rc, out = self.resumo("--itens", "I-01", "--para", str(repo / "sub" / "r.md"), env=env)
        self.assertEqual(rc, 2, out)
        self.assertIn("repositório git", out)
        self.assertFalse((repo / "sub" / "r.md").exists())

    def test_dentro_de_repositorio_bare_recusa(self):
        # revisão do código, rodada 3, R2
        bare = self.tmp / "nu.git"
        self.git(self.tmp, "init", "-q", "--bare", str(bare))
        rc, out = self.resumo("--itens", "I-01", "--para", str(bare / "r.md"))
        self.assertEqual(rc, 2, out)
        self.assertIn("repositório git", out)
        self.assertFalse((bare / "r.md").exists())

    def test_dado_pessoal_e_dispensa_recusados_sem_gravar(self):
        cpf = s1.cpf_valido()
        arq = self.tmp / "com-cpf.md"
        arq.write_text(EXEMPLO.replace("DADO_DO_I02", "cliente %s" % cpf).replace(
            "texto da seção três", "exemplo docs-varredura: aceito — teste"), encoding="utf-8")
        env = s1.Base.env_sem_gitleaks(self)
        rc, out, r = self.grava_resumo("--itens", "I-02", arq=arq, env=env)
        self.assertEqual(rc, 2, out)
        self.assertIn("--aceito-nao-conferido", out)
        rc, out, r = self.grava_resumo("--itens", "I-02", "--aceito-nao-conferido", arq=arq, env=env)
        self.assertEqual(rc, 2, out)
        self.assertNotIn(cpf, out, "o trecho apareceu na saída")
        self.assertIsNone(r)
        rc, out, r = self.grava_resumo("--secoes", "4", arq=arq)
        self.assertEqual(rc, 2, out)
        self.assertIn("docs-varredura:", out)
        self.assertIsNone(r)
        rc, out, r = self.grava_resumo("--itens", "I-01", "--aceito-nao-conferido", arq=arq, env=env)
        self.assertEqual(rc, 0, out)
        self.assertIn("não rodou", out)

    @unittest.skipUnless(s1.TEM_GITLEAKS, "a varredura de segredo precisa do gitleaks")
    def test_email_de_pessoa_recusado_com_o_gitleaks(self):
        email = s1.email_de_pessoa()
        arq = self.tmp / "com-email.md"
        arq.write_text(EXEMPLO.replace("DADO_DO_I02", "contato %s" % email), encoding="utf-8")
        rc, out, r = self.grava_resumo("--itens", "I-02", arq=arq)
        self.assertEqual(rc, 2, out)
        self.assertNotIn(email, out)
        self.assertIsNone(r)

    def test_sem_a_varredura_ao_lado_recusa(self):
        pasta = self.tmp / "bin-so-resumo"
        (pasta / "lib").mkdir(parents=True)
        shutil.copy2(str(RESUMO), str(pasta / "investigacao-resumo.sh"))
        shutil.copy2(str(RAIZ / "sdd" / "bin" / "lib" / "python.sh"), str(pasta / "lib" / "python.sh"))
        rc, out, err = self.roda([BASH, str(pasta / "investigacao-resumo.sh"), str(self.inv), "--itens", "I-01",
                                  "--para", str(self.saida / "r.md")], self.tmp)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("docs-varredura", out + err)
        self.assertFalse((self.saida / "r.md").exists())


# ======================================================================================================================
class AT009_Gate(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.copia("sdd/bin", self.r)
        self.env = dict(self.env, SDD_TRACE="off")

    def gate(self, texto: str) -> tuple[int, str]:
        self.escreve(self.r, "sdd/features/DEFINE_X.md", texto)
        rc, out, err = self.roda([BASH, "sdd/bin/verify-gate.sh", "sdd/features/DEFINE_X.md"], self.r)
        return rc, out + err

    def test_investigacao_da_frente_nao_avisa(self):
        for v in ("sdd/investigacoes/F62.md · conferida em 2026-12-13", "`sdd/investigacoes/F51.md` · conferida",
                  "sdd/investigacoes/F62/pesquisa-web.md"):
            with self.subTest(valor=v):
                rc, out = self.gate(f34.define("| **Investigação** | %s | x |" % v))
                self.assertEqual(rc, 0, out)
                self.assertNotIn("investigação: linha ausente", out)

    def test_vazia_molde_e_quase_caminho_avisam(self):
        for v in ("", "{INVESTIGACAO_<F>.md · conferida em AAAA-MM-DD}", "sdd/investigacoes/F62.mdx",
                  "sdd/investigacoes/<ID>.md"):
            with self.subTest(valor=v):
                rc, out = self.gate(f34.define("| **Investigação** | %s | x |" % v))
                self.assertEqual(rc, 0, out)
                self.assertIn("investigação: linha ausente", out)


class AT009_Docs(unittest.TestCase):
    def test_uso_dos_tres_scripts(self):
        for arq, termos in ((GRAVAR, ("apontamento <ID> --para", "--retirar", "sdd/apontamentos/<ID>.md", "--nome <nome>",
                                      "sdd/investigacoes/<ID>/<nome>.md", "apontamentos.py", "Retirar não é eliminar")),
                            (LER, ("roadmap.sh investigacoes <ID>", "conferida em", "gravada em")),
                            (RESUMO, ("--listar", "--itens", "--secoes", "--para", "leia o arquivo inteiro"))):
            t = arq.read_text(encoding="utf-8")
            uso = t[t.index("# USO-INICIO"):t.index("# USO-FIM")]
            for termo in termos:
                self.assertIn(termo, uso, "%s sem %s" % (arq.name, termo))

    def test_skill_sdd_roadmap(self):
        t = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("**Investigação extra, apontamento e resumo**", t)
        bloco = t[t.index("**Investigação extra, apontamento e resumo**"):][:3500]
        for termo in ("--nome", "apontamento <ID>", "--retirar", "investigacao-resumo.sh", "leia", "OK", "--push",
                      "dado pessoal", "histórico", "roadmap.sh investigacoes"):
            self.assertIn(termo, bloco, termo)
        self.assertLessEqual(len(t.splitlines()), 500)

    def test_molde_do_define(self):
        t = (RAIZ / "sdd" / "templates" / "DEFINE_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertIn("sdd/investigacoes/<ID>.md · conferida em", t)

    def test_contrato_de_maquina(self):
        t = (RAIZ / "sdd" / "WORKFLOW_CONTRACTS.yaml").read_text(encoding="utf-8")
        for termo in ('      - "apontamento"\n', '    - "investigacoes"\n', "sdd/apontamentos/<ID>.md",
                      "investigacao-resumo.sh"):
            self.assertIn(termo, t)

    def test_docs(self):
        for doc in ("docs/fronts-queue.md", "docs/pt-BR/fronts-queue.md"):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            for termo in ("apontamento <ID>", "sdd/apontamentos/<ID>.md", "roadmap.sh investigacoes",
                          "investigacao-resumo.sh", "--retirar", "sdd/investigacoes/<ID>/<nome>.md"):
                self.assertIn(termo, t, "%s sem %s" % (doc, termo))
            perto = t[t.index("filter-repo") - 900:t.index("filter-repo") + 900]
            self.assertIn("sdd/apontamentos/", perto, "%s: o pedido de eliminação não vale para sdd/apontamentos/" % doc)
        t = (RAIZ / "docs" / "cli-conventions.md").read_text(encoding="utf-8")
        for termo in ("investigacao-resumo.sh", "roadmap.sh investigacoes"):
            self.assertIn(termo, t)


# ======================================================================================================================
class AT010_ContinuaIgual(Base):
    def test_investigacao_sem_nome_grava_a_principal(self):
        rc, out = self.grava("investigacao", "F2", "--de", self.arquivo("p.md", "# P\n\nx.\n"), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.arquivos_do_topo(), {"sdd/investigacoes/F2.md"})
        self.assertEqual(self.topo_msg(), "roadmap: investigacao F2")

    def test_quadro_estado_e_json_iguais_com_e_sem_os_arquivos(self):
        antes = {cmd: self.doc_json(cmd) for cmd in ("quadro", "estado")}
        rc, quadro_antes = self.le("quadro")
        self.no_semente("sdd/investigacoes/F1/extra.md", "# EXTRA_MARCA\n")
        self.no_semente("sdd/apontamentos/F2.md", "# Apontamentos da F2\n\n- sdd/investigacoes/F1.md · APO_MARCA\n")
        self.git(self.a, "fetch", "-q", "origin")
        for cmd in ("quadro", "estado"):
            rc, doc, bruto = self.doc_json(cmd)
            self.assertEqual(rc, 0, bruto)
            self.assertEqual(s1.sem_commit(doc), s1.sem_commit(antes[cmd][1]), cmd)
            for proibido in ("EXTRA_MARCA", "APO_MARCA", "sdd/apontamentos", "extra.md"):
                self.assertNotIn(proibido, bruto, cmd)
        rc, quadro = self.le("quadro")
        self.assertEqual(quadro.split("\n", 1)[1], quadro_antes.split("\n", 1)[1])   # a 1ª linha traz o commit
        self.assertNotIn("sdd/apontamentos", self.no_bare())

    def test_prompt_de_frente_sem_nada_igual(self):
        self.no_semente("sdd/frentes/F2.md", f38.ficha())
        rc, antes = self.le("ficha", "F2", "--prompt")
        self.no_semente("sdd/investigacoes/F1/extra.md", "# extra\n")
        rc, depois = self.le("ficha", "F2", "--prompt")
        self.assertEqual(depois, antes)
        self.assertNotIn("Investigações da frente", depois)


# ======================================================================================================================
class AT010_VersaoDoModuloNovo(Base):
    """AT-010, a parte nova: a conferência de versão do gravador vale também para o módulo novo."""

    def test_gravador_com_apontamentos_antigo_recusa(self):
        pasta = self.tmp / "bin-copia"
        shutil.copytree(str(RAIZ / "sdd" / "bin"), str(pasta))
        with open(str(pasta / "apontamentos.py"), encoding="utf-8", newline="") as h:
            velho = h.read()
        self.no_semente("sdd/bin/apontamentos.py", velho)
        self.no_semente("sdd/bin/apontamentos.py", velho + "# a versão nova\n")
        antes = self.commits_main()
        rc, out, err = self.roda([BASH, str(pasta / "roadmap-gravar.sh"), "apontamento", "F2", "--para",
                                  "sdd/investigacoes/F1.md", "--texto", "x", "--push"], self.a)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("sdd/bin/apontamentos.py", out + err)
        self.assertIn("versão antiga", out + err)
        self.assertEqual(self.commits_main(), antes)


if __name__ == "__main__":
    unittest.main()
