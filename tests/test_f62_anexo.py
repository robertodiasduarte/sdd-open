"""F62 s1: o verbo anexo do gravador da fila e a varredura antes de enviar.

`roadmap-gravar.sh anexo <ID> --de <arquivo> [--nome <nome>] [--aceito-nao-conferido]` grava
`sdd/anexos/<ID>/<nome>.<ext>` na branch padrão; o anexo e a investigação passam pelo `docs-varredura` antes do envio;
`roadmap.sh ficha <ID> --prompt` termina com a lista dos anexos. Remoto temporário (molde da F38 e da F40).
AT-001 a AT-010 do DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.

Os valores sensíveis (e-mail de pessoa, CPF, chave privada, token) são montados aqui, em tempo de execução: escritos
por extenso, o publish-gate e a varredura do próprio pacote barrariam este arquivo (LM-020, LM-054, LM-012).
"""
from __future__ import annotations

import random
import shutil
import string
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, path_restrito
import test_f38_ficha_da_frente as f38

SKILLS = RAIZ / ".agents" / "skills"
GRAVAR = RAIZ / "sdd" / "bin" / "roadmap-gravar.sh"
AMOSTRAS = ("sdd/features/PESQUISA_F33_ROADMAP.md", "sdd/features/ESCOPO_F33_ROADMAP.md")
LIMPO = "# Desenho da fatia 3\n\nA fila guarda a ordem das fatias.\n"
FERRAMENTAS = ("bash", "sh", "sed", "grep", "cat", "git", "mktemp", "find", "rm", "dirname", "uname", "env", "tr",
               "head", "ls")
TEM_GITLEAKS = shutil.which("gitleaks") is not None


def cpf_valido() -> str:
    """Um CPF com dígito verificador válido, calculado agora (nunca escrito no arquivo)."""
    d = [random.randint(1, 9) for _ in range(9)]
    for n in (9, 10):
        s = sum(v * (n + 1 - i) for i, v in enumerate(d[:n]))
        d.append((s * 10) % 11 % 10)
    t = "".join(map(str, d))
    return "%s.%s.%s-%s" % (t[:3], t[3:6], t[6:9], t[9:])


def email_de_pessoa() -> str:
    return "fulana.silva" + "@" + "escritorio-real.com.br"


def chave_privada() -> str:
    return "-----BEGIN " + "RSA PRIVATE" + " KEY-----\nMIIBOgIBAAJBAK\n-----END " + "RSA PRIVATE KEY-----\n"


def token_github() -> str:
    return "gh" + "p_" + "".join(random.choice(string.ascii_letters + string.digits) for _ in range(36))


def sem_commit(v):
    if isinstance(v, dict):
        return {k: sem_commit(x) for k, x in v.items()}
    if isinstance(v, list):
        return [sem_commit(x) for x in v]
    if isinstance(v, str) and len(v) == 40 and all(c in "0123456789abcdef" for c in v):
        return "<commit>"
    return v


class Base(f38.Base):
    def anexo(self, *args: str, env: dict | None = None) -> tuple[int, str]:
        return self.grava("anexo", *args, env=env)

    def topo_msg(self) -> str:
        return self.git(self.bare, "log", "-1", "--format=%s", "main").strip()

    def amostra(self, rel: str) -> str:
        destino = self.tmp / "amostras" / Path(rel).name
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(str(RAIZ / rel), str(destino))
        return str(destino)

    def env_sem_gitleaks(self) -> dict:
        env = dict(self.env)
        env["PATH"] = path_restrito(self.tmp / "bin-sem-gitleaks", FERRAMENTAS, ausentes=("gitleaks",))
        return env

    def gravador_sem_varredura(self) -> str:
        """Uma cópia do gravador numa pasta sem o docs-varredura ao lado (projeto que copiou só o gravador)."""
        pasta = self.tmp / "bin-so-gravador"
        (pasta / "lib").mkdir(parents=True)
        shutil.copy2(str(GRAVAR), str(pasta / "roadmap-gravar.sh"))
        shutil.copy2(str(RAIZ / "sdd" / "bin" / "lib" / "python.sh"), str(pasta / "lib" / "python.sh"))
        return str(pasta / "roadmap-gravar.sh")


# ======================================================================================================================
class AT001_Grava(Base):
    def test_as_duas_amostras_um_commit_cada_so_o_anexo(self):
        fila = self.no_bare()
        for rel, nome in zip(AMOSTRAS, ("pesquisa-f33-roadmap.md", "escopo-f33-roadmap.md")):
            antes = self.commits_main()
            rc, out = self.anexo("F2", "--de", self.amostra(rel), "--push")
            self.assertEqual(rc, 0, out)
            self.assertEqual(self.commits_main(), antes + 1)
            self.assertEqual(self.arquivos_do_topo(), {"sdd/anexos/F2/" + nome})
            self.assertEqual(self.topo_msg(), "roadmap: anexo F2 " + nome)
            original = (RAIZ / rel).read_text(encoding="utf-8")
            self.assertEqual(self.no_bare("sdd/anexos/F2/" + nome), original)
        self.assertEqual(self.no_bare(), fila, "a fila mudou")
        self.assertEqual(self.git(self.a, "status", "--porcelain").strip(), "", "a pasta de trabalho mudou")

    def test_sem_push_mostra_e_nao_envia(self):
        antes = self.commits_main()
        rc, out = self.anexo("F1", "--de", self.arquivo("desenho.md", LIMPO))
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes)
        self.assertIn("+++ b/sdd/anexos/F1/desenho.md", out)
        self.assertIn("+A fila guarda a ordem das fatias.", out)
        self.assertIn("não enviado", out)


class AT002_Nome(Base):
    def caminho(self, arquivo: str, *extra: str) -> str:
        rc, out = self.anexo("F1", "--de", self.arquivo(arquivo, LIMPO), *extra, "--push")
        self.assertEqual(rc, 0, out)
        (novo,) = self.arquivos_do_topo()
        return novo

    def test_reducao_do_nome_e_extensao(self):
        self.assertEqual(self.caminho("Pesquisa Web (13-12).MD"), "sdd/anexos/F1/pesquisa-web-13-12.md")
        self.assertEqual(self.caminho("x.md", "--nome", "Desenho da Fatia 3"), "sdd/anexos/F1/desenho-da-fatia-3.md")
        self.assertEqual(self.caminho("Catálogo_Ações.CSV"), "sdd/anexos/F1/catalogo-acoes.csv")
        self.assertEqual(self.caminho("notas"), "sdd/anexos/F1/notas.md")
        self.assertEqual(self.caminho("dados.yml"), "sdd/anexos/F1/dados.yml")

    def test_corte_em_60(self):
        novo = self.caminho("a.md", "--nome", "b" * 80)
        self.assertEqual(novo, "sdd/anexos/F1/" + "b" * 60 + ".md")

    def test_nome_com_barra_e_pontos_nao_sai_da_pasta(self):
        self.assertEqual(self.caminho("a.md", "--nome", "../../ROADMAP"), "sdd/anexos/F1/roadmap.md")
        self.assertEqual(self.caminho("a.md", "--nome", "x/../y"), "sdd/anexos/F1/x-y.md")

    def test_nome_reservado_do_windows_recusado(self):
        # revisão do código, R1: com1.md, nul.txt etc. são dispositivos no Windows; recusa com o conserto, sem enviar
        for nome in ("COM1", "nul", "Lpt9", "aux", "con", "PRN"):
            antes = self.commits_main()
            rc, out = self.anexo("F1", "--de", self.arquivo("a.md", LIMPO), "--nome", nome, "--push")
            self.assertEqual(rc, 2, out)
            self.assertIn("reservado", out)
            self.assertIn("--nome", out)
            self.assertNotIn("Traceback", out)
            self.assertEqual(self.commits_main(), antes)
        self.assertEqual(self.caminho("a.md", "--nome", "com10"), "sdd/anexos/F1/com10.md")
        self.assertEqual(self.caminho("a.md", "--nome", "console"), "sdd/anexos/F1/console.md")


class AT003_Regravar(Base):
    def test_troca_so_aquele_e_igual_sai_10(self):
        rc, out = self.anexo("F1", "--de", self.arquivo("um.md", LIMPO), "--push")
        self.assertEqual(rc, 0, out)
        rc, out = self.anexo("F1", "--de", self.arquivo("dois.md", LIMPO + "dois\n"), "--push")
        self.assertEqual(rc, 0, out)
        dois = self.no_bare("sdd/anexos/F1/dois.md")
        rc, out = self.anexo("F1", "--de", self.arquivo("um.md", LIMPO + "nova versão\n"), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.no_bare("sdd/anexos/F1/um.md"), LIMPO + "nova versão\n")
        self.assertEqual(self.no_bare("sdd/anexos/F1/dois.md"), dois, "o outro anexo mudou")
        antes = self.commits_main()
        rc, out = self.anexo("F1", "--de", self.arquivo("um.md", LIMPO + "nova versão\n"), "--push")
        self.assertEqual(rc, 10, out)
        self.assertEqual(self.commits_main(), antes)


class AT004_Recusas(Base):
    def test_recusa_sem_commit(self):
        antes = self.commits_main()
        casos = [
            (("F9", "--de", self.arquivo("a.md", LIMPO)), 2),
            (("F1", "--de", self.arquivo("vazio.md", " \n\n")), 2),
            (("F1", "--de", self.arquivo("nulo.md", "a\x00b\n")), 2),
            (("F1", "--de", self.arquivo("grande.md", "x" * (100 * 1024 + 1))), 2),
            (("F1", "--de", self.arquivo("doc.pdf", LIMPO)), 2),
            (("F1", "--de", self.arquivo("a.md", LIMPO), "--nome", "!!!"), 2),
            (("../x", "--de", self.arquivo("a.md", LIMPO)), 64),
            (("F1",), 64),
        ]
        latin = self.tmp / "latin.md"
        latin.write_bytes("investigação".encode("latin-1"))
        casos.append((("F1", "--de", str(latin)), 64))
        for args, esperado in casos:
            rc, out = self.anexo(*args, "--push")
            self.assertEqual(rc, esperado, "%s: %s" % (args, out))
            self.assertIn("RESULTADO: REPROVOU" if esperado == 2 else "RESULTADO: ERRO DE USO", out)
        self.assertEqual(self.commits_main(), antes)

    def test_no_teto_exato_passa(self):
        rc, out = self.anexo("F1", "--de", self.arquivo("teto.md", "x" * (100 * 1024 - 1) + "\n"), "--push")
        self.assertEqual(rc, 0, out)


@unittest.skipUnless(TEM_GITLEAKS, "a varredura de segredo precisa do gitleaks")
class AT005_Varredura(Base):
    def recusa(self, verbo: str, texto: str, valor: str, regra: str) -> None:
        antes = self.commits_main()
        arq = self.arquivo("doc.md", texto)
        if verbo == "anexo":
            args = ("anexo", "F1", "--de", arq)
        elif verbo == "investigacao":
            args = ("investigacao", "F1", "--de", arq)
        else:
            args = ("incluir", "--nome", "Agenda", "--features", "F3_AGENDA", "--investigacao", arq)
        rc, out = self.grava(*args, "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn(regra, out)
        self.assertNotIn(valor, out, "o trecho apareceu na saída")
        self.assertNotIn("sdd-roadmap-varredura", out, "o caminho temporário apareceu na saída")
        self.assertRegex(out, r"(o anexo|a investigação):\d+")
        self.assertEqual(self.commits_main(), antes)

    def test_dado_de_pessoa_e_segredo_recusados_nos_tres_caminhos(self):
        cpf, email, tok = cpf_valido(), email_de_pessoa(), token_github()
        for verbo in ("anexo", "investigacao", "incluir"):
            self.recusa(verbo, "cliente %s\n" % cpf, cpf, "CPF")
            self.recusa(verbo, "contato: %s\n" % email, email, "e-mail")
            self.recusa(verbo, "linha 1\n" + chave_privada(), "MIIBOgIBAAJBAK", "chave privada")
            self.recusa(verbo, "token = \"%s\"\n" % tok, tok, "segredo")

    def test_o_texto_final_com_o_codigo_trocado_e_o_conferido(self):
        # revisão do código, rodada 2, R1: um dado partido pelo {{CODIGO}} só aparece depois da troca
        email = "fulana." + "{{CODIGO}}" + "@" + "escritorio-real.com.br"
        for verbo, fid in (("investigacao", "F1"), ("incluir", "F3")):
            self.recusa(verbo, "contato: %s\n" % email, email.replace("{{CODIGO}}", fid), "e-mail")

    def test_a_dispensa_do_cpf_de_exemplo_vale(self):
        texto = "<!-- docs-varredura: aceito — CPF de exemplo do caso -->\ncliente %s\n" % cpf_valido()
        rc, out = self.anexo("F1", "--de", self.arquivo("caso.md", texto), "--push")
        self.assertEqual(rc, 0, out)

    def test_investigacao_limpa_continua_gravando(self):
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("inv.md", LIMPO), "--push")
        self.assertEqual(rc, 0, out)


class AT006_NaoConferido(Base):
    def test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias(self):
        env = self.env_sem_gitleaks()
        antes = self.commits_main()
        rc, out = self.anexo("F1", "--de", self.arquivo("a.md", LIMPO), "--push", env=env)
        self.assertEqual(rc, 2, out)
        self.assertIn("--aceito-nao-conferido", out)
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("inv.md", LIMPO), "--push", env=env)
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.commits_main(), antes)
        cpf = cpf_valido()
        for texto, valor, regra in (("cliente %s\n" % cpf, cpf, "CPF"),
                                    ("x\n" + chave_privada(), "MIIBOgIBAAJBAK", "chave privada"),
                                    ("contato %s\n" % email_de_pessoa(), email_de_pessoa(), "e-mail")):
            rc, out = self.anexo("F1", "--de", self.arquivo("b.md", texto), "--aceito-nao-conferido", "--push", env=env)
            self.assertEqual(rc, 2, out)
            self.assertIn(regra, out)
            self.assertNotIn(valor, out)
        self.assertEqual(self.commits_main(), antes)
        rc, out = self.anexo("F1", "--de", self.arquivo("c.md", LIMPO), "--aceito-nao-conferido", "--push", env=env)
        self.assertEqual(rc, 0, out)
        self.assertIn("gitleaks", out)
        self.assertIn("não rodou", out)
        self.assertEqual(self.commits_main(), antes + 1)
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("inv.md", LIMPO), "--aceito-nao-conferido",
                             "--push", env=env)
        self.assertEqual(rc, 0, out)

    def test_sem_varredura_ao_lado_recusa_com_e_sem_a_opcao(self):
        script = self.gravador_sem_varredura()
        antes = self.commits_main()
        for extra in ((), ("--aceito-nao-conferido",)):
            rc, out, err = self.roda([BASH, script, "anexo", "F1", "--de", self.arquivo("a.md", LIMPO), *extra, "--push"],
                                     self.a)
            self.assertEqual(rc, 2, out + err)
            self.assertIn("docs-varredura", out + err)
        self.assertEqual(self.commits_main(), antes)


class AT007_Prompt(Base):
    def setUp(self):
        super().setUp()
        self.no_semente("sdd/frentes/F2.md", f38.ficha())

    def prompt(self) -> str:
        rc, out = self.le("ficha", "F2", "--prompt")
        self.assertEqual(rc, 0, out)
        return out

    def test_sem_anexo_o_prompt_de_sempre(self):
        self.assertEqual(self.prompt().strip(), "PROMPT_SECRETO comece pelo editor.")

    def test_com_anexos_a_ultima_linha_lista_em_ordem(self):
        sem = self.prompt()
        self.no_semente("sdd/anexos/F2/pesquisa-web.md", LIMPO)
        self.no_semente("sdd/anexos/F2/desenho-s3.md", LIMPO)
        self.no_semente("sdd/anexos/F1/de-outra-frente.md", LIMPO)
        com = self.prompt()
        self.assertTrue(com.startswith(sem.rstrip("\n")), com)
        linhas = com.rstrip("\n").splitlines()
        self.assertEqual(linhas[-2], "")
        self.assertEqual(linhas[-1], "Anexos da frente (sdd/anexos/F2/): desenho-s3.md, pesquisa-web.md")

    def test_subpasta_nao_entra_na_lista(self):
        # revisão do código, rodada 2, R2: só os arquivos diretos da pasta da frente são anexos
        self.no_semente("sdd/anexos/F2/pesquisa-web.md", LIMPO)
        self.no_semente("sdd/anexos/F2/fontes/pagina.md", LIMPO)
        linhas = self.prompt().rstrip("\n").splitlines()
        self.assertEqual(linhas[-1], "Anexos da frente (sdd/anexos/F2/): pesquisa-web.md")


class AT008_Concorrencia(Base):
    def entre_tentativas(self, texto: str, mexe_na_fila: bool = False) -> None:
        """Outra sessão grava o anexo entre a busca e o push: o remoto recusa o 1º push e põe o commit dela na main."""
        b = self.clone("b")
        self.escreve(b, "sdd/anexos/F1/desenho.md", texto)
        if mexe_na_fila:
            # revisão do código, R2: a outra sessão também muda outra frente da fila no mesmo commit
            fila = (b / "sdd" / "ROADMAP.md").read_text(encoding="utf-8")
            self.assertIn("- prioridade: alta", fila)
            self.escreve(b, "sdd/ROADMAP.md", fila.replace("- prioridade: alta", "- prioridade: media"))
        self.commit(b, "roadmap: anexo F1 desenho.md")
        self.git(b, "push", "-q", "origin", "HEAD:refs/heads/outra")
        sha = self.git(b, "rev-parse", "HEAD").strip()
        cont = self.tmp / "recusas"
        cont.write_text("0", encoding="utf-8")
        h = self.bare / "hooks" / "pre-receive"
        h.write_text("#!/bin/sh\nif [ \"$(cat '%s')\" = 0 ]; then echo 1 > '%s'; "
                     "env -u GIT_QUARANTINE_PATH git update-ref refs/heads/main %s; exit 1; fi\nexit 0\n"
                     % (cont.as_posix(), cont.as_posix(), sha), encoding="utf-8")
        h.chmod(0o755)

    def test_o_da_outra_sessao_nao_e_sobrescrito(self):
        self.no_semente("sdd/anexos/F1/desenho.md", LIMPO)
        self.entre_tentativas("OUTRA_SESSAO\n")
        rc, out = self.anexo("F1", "--de", self.arquivo("desenho.md", "MINHA_SESSAO\n"), "--push")
        self.assertEqual(rc, 20, out)
        self.assertEqual(self.no_bare("sdd/anexos/F1/desenho.md"), "OUTRA_SESSAO\n")

    def test_o_mesmo_pedido_ja_na_padrao_sai_0(self):
        self.no_semente("sdd/anexos/F1/desenho.md", LIMPO)
        self.entre_tentativas("MINHA_SESSAO\n")
        rc, out = self.anexo("F1", "--de", self.arquivo("desenho.md", "MINHA_SESSAO\n"), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("já tem esta mudança", out)

    def test_o_mesmo_pedido_com_a_fila_mudada_por_outra_sessao_sai_0(self):
        self.no_semente("sdd/anexos/F1/desenho.md", LIMPO)
        self.entre_tentativas("MINHA_SESSAO\n", mexe_na_fila=True)
        rc, out = self.anexo("F1", "--de", self.arquivo("desenho.md", "MINHA_SESSAO\n"), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("já tem esta mudança", out)
        self.assertIn("- prioridade: media", self.no_bare())


class AT009_QuadroIgual(Base):
    def test_quadro_e_estado_iguais_com_e_sem_anexos(self):
        antes = {cmd: self.doc_json(cmd) for cmd in ("quadro", "estado")}
        self.no_semente("sdd/anexos/F2/segredo-do-anexo.md", "ANEXO_CONTEUDO\n")
        for cmd in ("quadro", "estado"):
            rc, doc, bruto = self.doc_json(cmd)
            self.assertEqual(rc, 0, bruto)
            # o commit da padrão (40 hex, em qualquer nível) muda com o commit do anexo; o resto não
            self.assertEqual(sem_commit(doc), sem_commit(antes[cmd][1]), cmd)
            for proibido in ("segredo-do-anexo", "ANEXO_CONTEUDO", "sdd/anexos"):
                self.assertNotIn(proibido, bruto, cmd)
            rc, out = self.le(cmd)
            self.assertEqual(rc, 0, out)
            self.assertNotIn("segredo-do-anexo", out)


class AT010_Docs(unittest.TestCase):
    def test_uso_do_gravador(self):
        t = GRAVAR.read_text(encoding="utf-8")
        uso = t[t.index("# USO-INICIO"):t.index("# USO-FIM")]
        for termo in ("anexo <ID> --de <arquivo>", "--nome", "--aceito-nao-conferido", "sdd/anexos/<ID>/"):
            self.assertIn(termo, uso, termo)

    def test_skill_sdd_roadmap(self):
        t = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        for termo in ("anexo <ID> --de <arquivo>", "sdd/anexos/<ID>/", "--aceito-nao-conferido",
                      "**Documento de apoio (anexo)**"):
            self.assertIn(termo, t, termo)
        bloco = t[t.index("**Documento de apoio (anexo)**"):][:1500]
        self.assertIn("OK", bloco)
        self.assertIn("--push", bloco)

    def test_docs(self):
        for doc, arq in (("docs/fronts-queue.md", "<file>"), ("docs/pt-BR/fronts-queue.md", "<arquivo>")):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            for termo in ("anexo <ID> --de " + arq, "sdd/anexos/<ID>/", "--aceito-nao-conferido"):
                self.assertIn(termo, t, "%s sem %s" % (doc, termo))


if __name__ == "__main__":
    unittest.main()
