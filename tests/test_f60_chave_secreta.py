"""F60: chave secreta barrada no commit e antes de publicar, com o roteiro de troca.

Cada teste commita de verdade num repositório temporário, com os hooks do pacote (sdd/hooks), ou roda as duas
verificações da publicação. Toda chave é falsa e montada em execução: nenhuma forma real fica gravada aqui (LM-020).
Rodar: python3 -B -m unittest discover -s tests -p 'test_f60*.py'
"""
from __future__ import annotations

import base64
import importlib.util
import json
import random
import re
import shutil
import string
import unittest

from apoio import BASH, PYTHON, RAIZ, Sandbox, path_restrito
from test_alarme import cpf

HIGIENE = ".agents/skills/sdd-higiene-dado"
SEGURANCA = ".agents/skills/sdd-seguranca"
RELEASE = ".agents/skills/sdd-release"
PRE_COMMIT = RAIZ / HIGIENE / "scripts/pre-commit.sh"
CATALOGO = RAIZ / SEGURANCA / "references/CATALOGO_SEGURANCA.md"
ROTEIRO = SEGURANCA + "/references/TROCA_DE_CHAVE.md"
SEGREDOS = RELEASE + "/scripts/segredos.py"
SENHA_EM_CLARO = '{"pass%s": "%s"}\n' % ("word", "Tr0c4r-" + "Agora")   # montada aqui: a busca de segredos também lê este arquivo
DISPENSA = "sdd-seguranca: aceito S11 — chave falsa de teste"
FERRAMENTAS = ("bash", "sh", "git", "awk", "sed", "grep", "tr", "wc", "basename", "dirname", "mktemp",
               "cat", "head", "cmp", "od", "rm", "env", "cut", "sort", "uniq", "ls")
LETRAS = string.ascii_letters + string.digits


def aleatorio(rng: random.Random, n: int, alfabeto: str = LETRAS) -> str:
    return "".join(rng.choice(alfabeto) for _ in range(n - 1)) + "7"


def jwt(rng: random.Random, papel: str, ref: str = "abcdefghij") -> str:
    def b64(d: dict) -> str:
        return base64.urlsafe_b64encode(json.dumps(d, separators=(",", ":")).encode()).decode().rstrip("=")
    return ".".join((b64({"alg": "HS256", "typ": "JWT"}),
                     b64({"iss": "supabase", "ref": ref, "role": papel, "iat": 1}), aleatorio(rng, 43)))


def secretas(rng: random.Random) -> dict[str, str]:
    """Uma chave falsa por formato da tabela "A lista" do DEFINE (a PEM fica à parte: são duas linhas)."""
    maiusculas = string.ascii_uppercase + string.digits
    k = {"sb_secret": "sb_" + "secret_" + aleatorio(rng, 31),
         "sk-": "sk-" + aleatorio(rng, 48), "sk-proj": "sk-" + "proj-" + aleatorio(rng, 60),
         "sk-ant": "sk-" + "ant-api03-" + aleatorio(rng, 60), "sk-or": "sk-" + "or-v1-" + aleatorio(rng, 64)}
    for i, ref in enumerate(("a" * 18, "a" * 19, "a" * 20)):   # as 3 posições do papel dentro do base64
        k["service_role %d" % i] = jwt(rng, "service_role", ref)
    for p in ("sk", "rk"):
        k[p + "_live"] = p + "_live_" + aleatorio(rng, 24)
    for p in ("ghp", "gho", "ghs", "ghu"):
        k[p] = p + "_" + aleatorio(rng, 36)
    k["github_pat"] = "github_" + "pat_" + aleatorio(rng, 60)
    for p in ("AKIA", "ASIA"):
        k[p] = p + aleatorio(rng, 16, maiusculas)
    return k


def publicas(rng: random.Random) -> dict[str, str]:
    k = {"sb_publishable": "sb_" + "publishable_" + aleatorio(rng, 31)}
    for i, ref in enumerate(("a" * 18, "a" * 19, "a" * 20)):
        k["anon %d" % i] = jwt(rng, "anon", ref)
    return k


def pem(corpo: str) -> tuple[str, str]:
    return "-" * 5 + "BEGIN " + "PRIVATE" + " KEY" + "-" * 5, corpo


def s11() -> str:
    c = CATALOGO.read_text(encoding="utf-8")
    return re.search(r"^- padrao: re:`(.+)`$", c[c.index("### S11 — "):c.index("### S12 — ")], re.M).group(1)


def traduz(expressao: str) -> str:
    """A tradução mecânica da expressão do catálogo (Python) para a do awk (Decision 2 do DESIGN)."""
    for de, para in ((r"(?=[A-Za-z0-9_-]*[0-9])", ""), (r"\b", ""), ("(?:", "("), (r"\s", "[[:space:]]")):
        expressao = expressao.replace(de, para)
    return expressao


def expressao_do_alarme(texto: str) -> str:
    return re.search(r"(?m)^IFS= read -r CHAVES_RE <<'FIM_RE'\n(.+)\nFIM_RE$", texto).group(1)


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.rng = random.Random(60)
        self.p = self.repo("projeto")
        self.git(self.p, "symbolic-ref", "HEAD", "refs/heads/frente")
        for rel in ("sdd/hooks", "sdd/bin", "sdd/playbook.md", HIGIENE, SEGURANCA, RELEASE):
            self.copia(rel, self.p)
        shutil.copy2(str(RAIZ / "sdd/config.example.yaml"), str(self.p / "sdd/config.yaml"))
        self.git(self.p, "config", "core.hooksPath", "sdd/hooks")
        self.escreve(self.p, "app.ts", "// começo\n\n\n\n\n\n// fim\n")
        self.git(self.p, "add", "-A")
        self.git(self.p, "commit", "-q", "--no-verify", "-m", "base")
        self.git(self.p, "update-ref", "refs/remotes/origin/main", "HEAD")
        # o gitleaks de quem roda a suíte fica de fora; o AT-004 o chama de propósito
        self.sem_extra = dict(self.env, PATH=path_restrito(self.tmp / "path", FERRAMENTAS, python=False,
                                                           ausentes=("python3", "python", "py", "gitleaks")))

    def _formatMessage(self, msg, standardMsg):
        """A mensagem de uma falha vai para o log de evidência: nenhuma chave falsa sai inteira dela (LM-020)."""
        return re.sub(r"[A-Za-z0-9+_-]{20,}", "<valor de teste>", super()._formatMessage(msg, standardMsg) or "")

    def tenta_commit(self, env: dict | None = None, *extra: str) -> tuple[int, str]:
        self.roda(["git", "add", "-A"], self.p)
        rc, out, err = self.roda(["git", "commit", "-q", "-m", "t", *extra], self.p, env=env or self.sem_extra)
        return rc, out + err

    def desfaz(self) -> None:
        self.git(self.p, "reset", "-q", "--hard")

    def alarme(self, ligado: bool) -> None:
        self.git(self.p, "config", "sdd.higieneDado", "on" if ligado else "off")

    def publicacao(self) -> dict[str, tuple[int, str]]:
        """As duas verificações que a sdd-release roda antes do OK."""
        r = {}
        for nome, extra in (("padrão", ()), ("segredos", ("--segredos",))):
            rc, out, err = self.roda([BASH, "sdd/bin/seguranca-varredura.sh", *extra], self.p)
            r[nome] = (rc, out + err)
        return r

    def assertSemValor(self, saida: str, valor: str) -> None:
        self.assertNotIn(valor, saida)
        # nenhum pedaço além do prefixo público e dos 4 últimos
        meio = valor[len(valor) // 2 - 6:len(valor) // 2 + 6]
        self.assertNotIn(meio, saida)


class AT001Commit(Base):
    def test_at001_cada_formato_e_recusado_com_o_alarme_ligado_e_desligado(self):
        for ligado in (False, True):
            self.alarme(ligado)
            for nome, v in secretas(self.rng).items():
                for forma, linha in (("solta", 'const x = "%s";' % v), ("em variável", "MINHA_API_KEY=%s" % v),
                                     ("sem aspas no texto", "use %s no servidor" % v)):
                    with self.subTest(ligado=ligado, formato=nome, forma=forma):
                        self.escreve(self.p, "src/cli.ts", "// a\n// b\n%s\n" % linha)
                        rc, saida = self.tenta_commit()
                        self.assertEqual(rc, 1, saida)
                        self.assertEqual(saida.count("src/cli.ts:3: chave"), 1, saida)
                        self.assertIn("RESULTADO: COMMIT RECUSADO", saida)
                        self.assertSemValor(saida, v)
                        self.desfaz()

    def test_at001_service_role_em_variavel_antiga_sai_uma_vez(self):
        v = jwt(self.rng, "service_role")
        self.escreve(self.p, "a.env.ts", "SUPABASE_SERVICE_ROLE_KEY='%s'\n" % v)
        rc, saida = self.tenta_commit()
        self.assertEqual((rc, saida.count("a.env.ts:1: ")), (1, 1), saida)

    def test_at001_chave_privada_na_mesma_linha_e_na_seguinte(self):
        cab, corpo = pem(aleatorio(self.rng, 64))
        for texto in ("%s\n%s\n" % (cab, corpo), '"k": "%s\\n%s"\n' % (cab, corpo)):
            with self.subTest(texto=texto[-8:]):
                self.escreve(self.p, "k.txt", texto)
                rc, saida = self.tenta_commit()
                self.assertEqual((rc, saida.count("k.txt:1: chave privada")), (1, 1), saida)
                self.assertSemValor(saida, corpo)
                self.desfaz()

    def test_at001_corpo_novo_sob_cabecalho_antigo(self):
        cab, corpo = pem(aleatorio(self.rng, 64))
        self.escreve(self.p, "k.txt", cab + "\nresto\n")
        self.assertEqual(self.tenta_commit()[0], 0)
        self.escreve(self.p, "k.txt", "%s\n%s\n" % (cab, corpo))
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 1, saida)

    def test_at001_duas_chaves_na_linha_e_no_meio_de_arquivo_grande(self):
        k = secretas(self.rng)
        linhas = ["linha %d" % i for i in range(400)]
        self.escreve(self.p, "g.txt", "\n".join(linhas) + "\n")
        self.assertEqual(self.tenta_commit()[0], 0)
        linhas[200] = "%s %s" % (k["ghp"], k["AKIA"])
        self.escreve(self.p, "g.txt", "\n".join(linhas) + "\n")
        rc, saida = self.tenta_commit()
        self.assertEqual((rc, saida.count("g.txt:201: chave")), (1, 2), saida)

    def test_at001_arquivo_com_espaco_e_fim_de_linha_do_windows(self):
        v = secretas(self.rng)["sb_secret"]
        (self.p / "meu arquivo.ts").write_bytes(("// a\r\nx = '%s'\r\n" % v).encode())
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 1, saida)
        self.assertIn("meu arquivo.ts:2: chave", saida)

    def test_at001_uma_vez_por_achado_no_arquivo_de_configuracao(self):
        v = secretas(self.rng)["sk-"]
        self.escreve(self.p, "c.json", '{"api_key": "%s"}\n' % v)
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 1, saida)
        self.assertEqual(saida.count("c.json"), 1, saida)

    def test_at001_busca_que_nao_rodou_recusa(self):
        d = self.tmp / "awk-quebrado"
        d.mkdir()
        (d / "awk").write_text("#!/bin/sh\nexit 2\n", encoding="utf-8")
        (d / "awk").chmod(0o755)
        self.escreve(self.p, "n.md", "nada\n")
        import os
        rc, saida = self.tenta_commit(dict(self.sem_extra, PATH=str(d) + os.pathsep + self.sem_extra["PATH"]))
        self.assertEqual(rc, 1, saida)
        self.assertIn("não consegui conferir", saida)

    def test_at001_script_ausente_avisa(self):
        shutil.rmtree(str(self.p / HIGIENE))
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 0, saida)
        self.assertIn("a busca por chave secreta não rodou", saida)


    def test_at001_script_de_versao_anterior_avisa_e_nao_confere_planilha(self):
        alvo = self.p / HIGIENE / "scripts/pre-commit.sh"
        alvo.write_text("#!/usr/bin/env bash\necho velho; exit 1\n", encoding="utf-8")
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 0, saida)
        self.assertIn("é de versão anterior", saida)

    def test_at001_script_de_versao_anterior_nao_solta_a_credencial(self):
        # o script antigo ignora os argumentos e sai 0: não pode valer como dispensa, nem esvaziar a mensagem
        alvo = self.p / HIGIENE / "scripts/pre-commit.sh"
        alvo.write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8")
        for ligado in (True, False):
            with self.subTest(alarme=ligado):
                self.alarme(ligado)
                self.escreve(self.p, "src/task-runner/config.json", SENHA_EM_CLARO)
                rc, saida = self.tenta_commit()
                self.assertEqual(rc, 1, saida)
                self.assertIn("src/task-runner/config.json: credencial", saida)
                self.assertIn("é de versão anterior", saida)

    def test_at001_sem_o_script_a_credencial_sai_com_o_arquivo_e_sem_a_chave(self):
        shutil.rmtree(str(self.p / HIGIENE))
        for nome, v in secretas(self.rng).items():
            with self.subTest(formato=nome):
                self.escreve(self.p, "src/task-runner/%s.json" % v, SENHA_EM_CLARO)
                rc, saida = self.tenta_commit()
                self.assertEqual(rc, 1, saida)
                self.assertIn("src/task-runner/", saida)
                self.assertSemValor(saida, v)
                self.desfaz()

    def test_at001_sem_o_script_pasta_parecida_com_chave_sai_inteira(self):
        shutil.rmtree(str(self.p / HIGIENE))
        for arquivo in ("src/task-management-service/config.json", "docs/go_live_checklist-2026.json"):
            with self.subTest(arquivo=arquivo):
                self.escreve(self.p, arquivo, SENHA_EM_CLARO)
                rc, saida = self.tenta_commit()
                self.assertEqual(rc, 1, saida)
                self.assertIn(arquivo + ": credencial", saida)
                self.desfaz()

    def test_at001_chave_em_arquivo_recusado_pelo_nome_sai_com_linha_e_roteiro(self):
        v = secretas(self.rng)["sb_secret"]
        for arquivo in (".env", "clientes.csv"):
            for ligado in (True, False):
                with self.subTest(arquivo=arquivo, alarme=ligado):
                    self.alarme(ligado)
                    self.escreve(self.p, arquivo, "A=1\nB=%s\n" % v)
                    rc, saida = self.tenta_commit()
                    self.assertEqual(rc, 1, saida)
                    self.assertEqual(saida.count("%s:2: chave secreta do Supabase" % arquivo), 1, saida)
                    self.assertIn("TROCA_DE_CHAVE.md", saida)
                    self.assertSemValor(saida, v)
                    self.desfaz()

    def test_at001_mais_de_dez_chaves_no_arquivo_saem_todas(self):
        self.escreve(self.p, "app.ts", "".join('const x = "sb_%s_%s";\n' % ("secret", aleatorio(self.rng, 31)) for _ in range(14)))
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 1, saida)
        for n in range(1, 15):
            self.assertIn("app.ts:%d: chave" % n, saida)


class AT002Publicacao(Base):
    def test_at002_diff_arquivo_novo_e_commit_desfeito(self):
        for nome, v in secretas(self.rng).items():
            for onde in ("diff", "novo", "commit"):
                with self.subTest(formato=nome, onde=onde):
                    if onde == "diff":
                        self.escreve(self.p, "app.ts", 'const x = "%s";\n' % v)
                    else:
                        self.escreve(self.p, "novo.ts", 'const x = "%s";\n' % v)
                    if onde == "commit":
                        self.assertEqual(self.tenta_commit(None, "--no-verify")[0], 0)
                        (self.p / "novo.ts").unlink()
                        self.assertEqual(self.tenta_commit(None, "--no-verify")[0], 0)
                    r = self.publicacao()
                    self.assertEqual(r["segredos"][0], 2, r)
                    if onde != "commit":
                        self.assertEqual(r["padrão"][0], 2, r)
                    for _rc, saida in r.values():
                        self.assertSemValor(saida, v)
                    self.git(self.p, "reset", "-q", "--hard", "refs/remotes/origin/main")
                    self.git(self.p, "clean", "-fdq")

    def test_at002_a_release_manda_rodar_as_duas(self):
        skill = (RAIZ / RELEASE / "SKILL.md").read_text(encoding="utf-8")
        item = skill[skill.index("10. **Segurança (varredura"):skill.index("11. **Desempenho (varredura")]
        comandos = [c for c in re.findall(r"`(bash sdd/bin/seguranca-varredura\.sh[^`]*)`", item)]
        self.assertEqual(len(comandos), 2, comandos)
        v = secretas(self.rng)["sb_secret"]
        self.escreve(self.p, "novo.ts", 'const x = "%s";\n' % v)
        self.assertEqual(self.tenta_commit(None, "--no-verify")[0], 0)
        (self.p / "novo.ts").unlink()
        self.assertEqual(self.tenta_commit(None, "--no-verify")[0], 0)
        rcs = [self.roda([BASH, "-c", c.replace("{F}", "X")], self.p)[0] for c in comandos]
        self.assertIn(2, rcs, comandos)
        iniciante = "".join(f.read_text(encoding="utf-8") for f in (RAIZ / RELEASE / "references").glob("*INICIANTE*"))
        self.assertIn("segredos.py", iniciante)


class AT003Publicas(Base):
    def test_at003_publica_passa_no_commit_e_na_publicacao(self):
        for nome, v in publicas(self.rng).items():
            with self.subTest(formato=nome):
                self.escreve(self.p, "p.ts", 'const x = "%s";\nconst SUPABASE_ANON_KEY = "%s";\n'
                                             'const SUPABASE_API_KEY = "%s";\n' % (v, v, v))
                self.escreve(self.p, "p.json", '{"anon_key": "%s", "api_key": "%s"}\n' % (v, v))
                self.escreve(self.p, "p.yml", "api_key: '%s'\n" % v)
                for nome_v, (rc, saida) in self.publicacao().items():
                    self.assertEqual(rc, 0, nome_v + saida)
                for ligado in (True, False):
                    self.alarme(ligado)
                    rc, saida = self.tenta_commit()
                    self.assertEqual((rc, saida.strip()), (0, ""), saida)
                    self.git(self.p, "reset", "-q", "--soft", "refs/remotes/origin/main")

    def test_at003_senha_que_contem_a_forma_publica_continua_barrada(self):
        v = "Zx9" + publicas(self.rng)["sb_publishable"]
        self.escreve(self.p, "p.json", '{"password": "%s"}\n' % v)
        self.assertEqual(self.tenta_commit()[0], 1)
        self.assertEqual(self.publicacao()["segredos"][0], 2)


class AT004Gitleaks(Base):
    FALSO = """#!/bin/sh
echo "$*" > "$GL_ARGS"
[ -n "$GL_VELHO" ] && case "$*" in *" -c "*) echo "erro de configuração" >&2; exit 1 ;; esac
[ -z "$GL_SAIDA" ] && exit 0
printf '%b' "$GL_SAIDA"; exit 1
"""

    def falso(self, **extra) -> dict:
        import os
        d = self.tmp / "gl"
        d.mkdir(exist_ok=True)
        (d / "gitleaks").write_text(self.FALSO, encoding="utf-8")
        (d / "gitleaks").chmod(0o755)
        return dict(self.sem_extra, PATH=str(d) + os.pathsep + self.sem_extra["PATH"],
                    GL_ARGS=str(self.tmp / "args"), **extra)

    def args(self) -> str:
        return (self.tmp / "args").read_text(encoding="utf-8")

    @staticmethod
    def bloco(arq: str, linha: int) -> str:
        return "Finding:     REDACTED\\nRuleID:      regra-x\\nFile:        %s\\nLine:        %d\\n" % (arq, linha)

    def test_at004_usa_a_configuracao_do_motor_so_sem_a_do_projeto(self):
        self.escreve(self.p, "n.md", "a\n")
        self.assertEqual(self.tenta_commit(self.falso())[0], 0)
        self.assertIn("-c sdd/bin/seguranca-motor/gitleaks.toml", self.args())
        self.escreve(self.p, ".gitleaks.toml", "title = 'x'\n")
        self.assertEqual(self.tenta_commit(self.falso())[0], 0)
        self.assertNotIn(" -c ", self.args())

    def test_at004_variavel_de_configuracao_do_gitleaks_vale(self):
        self.escreve(self.p, "n.md", "a\n")
        self.assertEqual(self.tenta_commit(self.falso(GITLEAKS_CONFIG="/x"))[0], 0)
        self.assertNotIn(" -c ", self.args())

    def test_at004_gitleaks_que_nao_le_a_configuracao_roda_sem_ela(self):
        self.escreve(self.p, "n.md", "a\n")
        rc, saida = self.tenta_commit(self.falso(GL_VELHO="1"))
        self.assertEqual(rc, 0, saida)
        self.assertNotIn(" -c ", self.args())

    def test_at004_achado_dispensado_sai_e_o_outro_fica(self):
        self.escreve(self.p, "s.ts", "a // %s\nb\nc\n" % DISPENSA)
        rc, saida = self.tenta_commit(self.falso(GL_SAIDA=self.bloco("s.ts", 1) + "leaks found: 1\\n"))
        self.assertEqual(rc, 0, saida)
        self.escreve(self.p, "s.ts", "a // %s\nb\nc2\n" % DISPENSA)
        rc, saida = self.tenta_commit(self.falso(GL_SAIDA=self.bloco("s.ts", 1) + self.bloco("s.ts", 3) + "leaks found: 2\\n"))
        self.assertEqual(rc, 1, saida)
        self.assertIn("gitleaks: RuleID: regra-x File: s.ts Line: 3", saida)
        self.assertNotIn("Line: 1", saida)

    def test_at004_achado_sem_linha_e_bloco_que_nao_se_le_valem(self):
        self.escreve(self.p, "s.ts", "a // %s\n" % DISPENSA)
        for saida_gl in ("Finding: x\\nFile: s.ts\\nleaks found: 1\\n", "leaks found: 2\\n",
                         self.bloco("s.ts", 1) + "leaks found: 2\\n"):
            with self.subTest(saida=saida_gl[:30]):
                rc, saida = self.tenta_commit(self.falso(GL_SAIDA=saida_gl))
                self.assertEqual(rc, 1, saida)
                self.assertIn("[H3] gitleaks:", saida)

    def test_at004_chave_publica_acusada_pela_regra_generica_passa_e_o_valor_secreto_nao_sai(self):
        self.escreve(self.p, "s.ts", "a\n")
        v = publicas(self.rng)["sb_publishable"]
        rc, saida = self.tenta_commit(self.falso(GL_SAIDA="Finding: x\\nSecret: \\033[1;3;m%s\\033[0m\\nFile: s.ts\\nLine: 1\\nleaks found: 1\\n" % v))
        self.assertEqual(rc, 0, saida)
        self.escreve(self.p, "s.ts", "b\n")
        outra = aleatorio(self.rng, 30)
        rc, saida = self.tenta_commit(self.falso(GL_SAIDA="Finding: k=%s\\nSecret: %s\\nFile: s.ts\\nLine: 1\\nleaks found: 1\\n" % (outra, outra)))
        self.assertEqual(rc, 1, saida)
        self.assertSemValor(saida, outra)

    def test_at004_o_que_o_alarme_ja_mostrou_nao_se_repete(self):
        self.escreve(self.p, "s.ts", "x = '%s'\n" % secretas(self.rng)["ghp"])
        rc, saida = self.tenta_commit(self.falso(GL_SAIDA=self.bloco("s.ts", 1) + "leaks found: 1\\n"))
        self.assertEqual((rc, saida.count("s.ts")), (1, 1), saida)

    def test_at004_chave_no_nome_do_arquivo_nao_sai_inteira(self):
        v = secretas(self.rng)["ghp"]
        for nome in ("n-%s.ts" % v, "n-%s.json" % v):
            with self.subTest(nome=nome[-5:]):
                self.escreve(self.p, nome, '{"api_key": "%s"}\n' % v)
                rc, saida = self.tenta_commit(self.falso(GL_SAIDA=self.bloco(nome, 1) + "leaks found: 1\\n"))
                self.assertEqual((rc, saida.count(":1: chave"), saida.count("gitleaks:")), (1, 1, 0), saida)
                self.assertSemValor(saida, v)
                self.desfaz()
        nome = "n-%s.ts" % v   # o achado é só do gitleaks: o nome sai mascarado
        self.escreve(self.p, nome, "a\n")
        rc, saida = self.tenta_commit(self.falso(GL_SAIDA=self.bloco(nome, 1) + "leaks found: 1\\n"))
        self.assertEqual(rc, 1, saida)
        self.assertIn("n-ghp_…", saida)
        self.assertSemValor(saida, v)

    @unittest.skipUnless(shutil.which("gitleaks"), "gitleaks não está instalado")
    def test_at004_gitleaks_de_verdade(self):
        import os
        d = self.tmp / "gl-real"
        d.mkdir()
        (d / "gitleaks").symlink_to(shutil.which("gitleaks"))
        env = dict(self.sem_extra, PATH=str(d) + os.pathsep + self.sem_extra["PATH"])
        for nome, v in publicas(self.rng).items():
            with self.subTest(publica=nome):
                self.escreve(self.p, "p.ts", 'const SUPABASE_ANON_KEY = "%s";\n' % v)
                rc, saida = self.tenta_commit(env)
                self.assertEqual(rc, 0, saida)
        k = secretas(self.rng)
        for nome in ("sb_secret", "service_role 0"):
            with self.subTest(secreta=nome):
                self.escreve(self.p, "s.ts", 'const x = "%s";\n' % k[nome])
                rc, saida = self.tenta_commit(env)
                self.assertEqual(rc, 1, saida)
                self.assertSemValor(saida, k[nome])
                self.escreve(self.p, "s.ts", '// %s\nconst x = "%s";\n' % (DISPENSA, k[nome]))
                rc, saida = self.tenta_commit(env)
                self.assertEqual(rc, 0, saida)


class AT005Dispensa(Base):
    def casos(self, v: str):
        bom, ruim = DISPENSA, "sdd-seguranca: aceito S11"
        yield "na linha", 'x = "%s" // %s\n' % (v, bom), True
        yield "na de cima", '// %s\nx = "%s"\n' % (bom, v), True
        yield "com hífen", 'x = "%s" // sdd-seguranca: aceito S11 - chave falsa\n' % v, True
        yield "sem motivo", 'x = "%s" // %s\n' % (v, ruim), False
        yield "motivo curto", 'x = "%s" // %s — x\n' % (v, ruim), False
        yield "motivo do exemplo", 'x = "%s" // %s — <motivo>\n' % (v, ruim), False
        yield "motivo do exemplo com espaços", 'x = "%s" // %s —    <motivo>\n' % (v, ruim), False
        yield "duas letras com acento", 'x = "%s" // %s — já\n' % (v, ruim), False
        yield "três letras com acento", 'x = "%s" // %s — não\n' % (v, ruim), True
        yield "só o fecho do comentário", 'x = "%s" /* %s — */\n' % (v, ruim), False
        yield "duas linhas acima", '// %s\n\nx = "%s"\n' % (bom, v), False
        yield "na de baixo", 'x = "%s"\n// %s\n' % (v, bom), False
        yield "outro item", 'x = "%s" // sdd-seguranca: aceito S10 — chave falsa\n' % v, False

    def test_at005_commit_e_publicacao(self):
        v = secretas(self.rng)["sb_secret"]
        for nome, texto, passa in self.casos(v):
            with self.subTest(caso=nome):
                self.escreve(self.p, "d.ts", texto)
                for qual, (rc, saida) in self.publicacao().items():
                    self.assertEqual(rc == 0, passa, "%s: %s" % (qual, saida))
                    self.assertSemValor(saida, v)
                rc, saida = self.tenta_commit()
                self.assertEqual(rc == 0, passa, saida)
                self.assertSemValor(saida, v)
                self.git(self.p, "reset", "-q", "--hard", "refs/remotes/origin/main")

    def test_at005_dispensa_antiga_na_linha_de_cima(self):
        v = secretas(self.rng)["ghp"]
        self.escreve(self.p, "d.ts", "a\n// %s\nx = 1\nb\n" % DISPENSA)
        self.assertEqual(self.tenta_commit()[0], 0)
        self.escreve(self.p, "d.ts", 'a\n// %s\nx = "%s"\nb\n' % (DISPENSA, v))
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 0, saida)

    def test_at005_h3_respeita_a_dispensa(self):
        v = "Zx9" + aleatorio(self.rng, 14)
        self.escreve(self.p, "c.yml", "# %s\npassword: '%s'\n" % (DISPENSA, v))
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 0, saida)
        self.escreve(self.p, "c.yml", "# %s\npassword: '%s'\ntoken: '%s'\n" % (DISPENSA, v, v))
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 1, saida)
        self.assertIn("(chave: token)", saida)


class AT006Mascara(Base):
    def test_at006_mascara_tem_no_maximo_os_4_ultimos(self):
        for nome, v in secretas(self.rng).items():
            with self.subTest(formato=nome):
                self.escreve(self.p, "m.ts", 'x = "%s"\n' % v)
                rc, saida = self.tenta_commit()
                self.assertEqual(rc, 1)
                masc = re.search(r"m\.ts:1: (chave.*)$", saida, re.M).group(1)
                self.assertIn("…" + v[-4:], masc)
                self.assertNotIn(v[-5:], masc)
                self.desfaz()

    def test_at006_chave_no_nome_do_arquivo(self):
        v = secretas(self.rng)["ghp"]
        self.escreve(self.p, "n-%s.ts" % v, 'x = "%s"\n' % v)
        rc, saida = self.tenta_commit()
        self.assertEqual(rc, 1)
        self.assertSemValor(saida, v)

    def test_at006_service_role_em_variavel_no_nome_sai_sem_o_miolo_e_sem_a_assinatura(self):
        for nome, v in secretas(self.rng).items():
            if not nome.startswith("service_role"):
                continue
            with self.subTest(formato=nome):
                self.escreve(self.p, "SERVICE_" + "ROLE_KEY=%s.json" % v, SENHA_EM_CLARO)
                rc, saida = self.tenta_commit()
                self.assertEqual(rc, 1, saida)
                self.assertTrue("credencial" in saida, "a recusa da credencial não saiu")
                for i, parte in enumerate(v.split(".")):
                    self.assertTrue(parte not in saida, "a parte %d da chave saiu inteira" % i)
                self.assertTrue(".json" in saida, "o fim do nome sumiu")
                self.desfaz()

    def test_at006_chave_no_nome_de_planilha_com_o_alarme_ligado(self):
        self.alarme(True)
        for nome, v in secretas(self.rng).items():
            with self.subTest(formato=nome):
                self.escreve(self.p, "n-%s.csv" % v, "a,b\n")
                rc, saida = self.tenta_commit()
                self.assertEqual(rc, 1, saida)
                self.assertIn("planilha nova", saida)
                self.assertSemValor(saida, v)
                self.desfaz()


class AT007SemFerramentas(Base):
    def test_at007_copiado_em_git_hooks_sem_o_resto_do_pacote(self):
        outro = self.repo("outro")
        rc, out, err = self.roda([BASH, str(RAIZ / HIGIENE / "scripts/alarme.sh"), "instalar"], outro)
        self.assertEqual(rc, 0, out + err)
        for nome, v in secretas(self.rng).items():
            with self.subTest(formato=nome):
                self.escreve(outro, "x.ts", 'x = "%s"\n' % v)
                self.git(outro, "add", "-A")
                rc, out, err = self.roda(["git", "commit", "-q", "-m", "t"], outro, env=self.sem_extra)
                self.assertEqual(rc, 1, out + err)
                self.assertIn("x.ts:1: chave", out + err)
                self.assertIn("https://github.com/robertodiasduarte/sdd-open/blob/main/" + ROTEIRO, out + err)
                self.assertSemValor(out + err, v)

    def test_at007_verificar_avisa_da_copia_de_versao_anterior(self):
        outro = self.repo("outro")
        alarme = str(RAIZ / HIGIENE / "scripts/alarme.sh")
        self.assertEqual(self.roda([BASH, alarme, "instalar"], outro)[0], 0)
        rc, out, _ = self.roda([BASH, alarme, "verificar"], outro)
        self.assertEqual(rc, 0)
        self.assertNotIn("versão anterior", out)
        versao = re.search(r'(?m)^  version: "(.+)"$', (RAIZ / HIGIENE / "SKILL.md").read_text(encoding="utf-8")).group(1)
        self.assertIn("# versão: %s\n" % versao, (outro / ".git/hooks/pre-commit").read_text(encoding="utf-8"))
        hook = outro / ".git/hooks/pre-commit"
        hook.write_text(re.sub(r"(?m)^# versão: .*$", "# versão: 1.0.0", hook.read_text(encoding="utf-8")), encoding="utf-8")
        rc, out, _ = self.roda([BASH, alarme, "verificar"], outro)
        self.assertEqual(rc, 0)
        self.assertIn("versão anterior", out)
        self.assertIn("1.0.0", out)
        self.assertRegex(out, r"alarme\.sh\"? instalar")

    def test_at007_opcao_desconhecida_sai_64(self):
        rc, out, err = self.roda([BASH, str(PRE_COMMIT), "--xis"], self.p)
        self.assertEqual(rc, 64, out + err)


class AT008UmaLista(Base):
    def test_at008_segredos_py_igual_e_alarme_traduzido(self):
        spec = importlib.util.spec_from_file_location("segredos_f60", RAIZ / SEGREDOS)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        self.assertEqual(m.S11_EMBUTIDA, s11())
        self.assertEqual(expressao_do_alarme(PRE_COMMIT.read_text(encoding="utf-8")), traduz(s11()))

    def test_at008_a_traducao_nao_deixa_construcao_que_o_awk_nao_le(self):
        self.assertNotRegex(traduz(s11()), r"\(\?|\\[bwdsWDSB]")

    def test_at008_cada_formato_casa_e_nenhuma_publica(self):
        rx = re.compile(s11())
        for nome, v in secretas(self.rng).items():
            self.assertTrue(rx.search('"%s"' % v), nome)
        for nome, v in publicas(self.rng).items():
            self.assertFalse(rx.search('"%s"' % v), nome)

    def test_at008_copia_alterada_e_acusada(self):
        texto = PRE_COMMIT.read_text(encoding="utf-8").replace("sb_secret_[", "sb_secreta_[", 1)
        self.assertNotEqual(expressao_do_alarme(texto), traduz(s11()))


class AT009Roteiro(Base):
    def test_at009_as_mensagens_apontam_o_roteiro(self):
        v = secretas(self.rng)["sb_secret"]
        self.escreve(self.p, "r.ts", 'x = "%s"\n' % v)
        for qual, (_rc, saida) in self.publicacao().items():
            self.assertIn("TROCA_DE_CHAVE.md", saida, qual)
        self.assertIn(ROTEIRO, self.tenta_commit()[1])
        self.assertTrue((RAIZ / ROTEIRO).is_file())

    def test_at009_o_roteiro_tem_a_ordem_e_as_secoes(self):
        texto = (RAIZ / ROTEIRO).read_text(encoding="utf-8")
        geral = texto[texto.index("## Para qualquer chave"):]
        passos = [geral.index(p) for p in ("1. **Revogue ou troque", "2. **Atualize a variável", "3. **Publique de novo",
                                           "4. **Confira que a antiga parou")]
        self.assertEqual(passos, sorted(passos))
        self.assertRegex(texto, r"(?m)^## Supabase: .*`sb_secret_`")
        antiga = texto[re.search(r"(?m)^## Supabase: .*`service_role`", texto).start():]
        self.assertRegex(antiga, r"(?s)também a .{0,20}`anon`")
        self.assertIn("nunca cole a chave", texto.lower())
        self.assertIn("TROCA_DE_CHAVE.md", (RAIZ / SEGURANCA / "references/INCIDENTE.md").read_text(encoding="utf-8"))
        self.assertIn("TROCA_DE_CHAVE.md", (RAIZ / SEGURANCA / "SKILL.md").read_text(encoding="utf-8"))


class AT010NaoRegressao(Base):
    def test_at010_cpf_env_e_planilha_so_com_o_alarme_ligado(self):
        for nome, texto in (("c.md", "cpf %s\n" % cpf(self.rng)), (".env", "PORTA=3000\n"), ("p.csv", "a,b\n")):
            for ligado in (False, True):
                with self.subTest(arquivo=nome, ligado=ligado):
                    self.alarme(ligado)
                    self.escreve(self.p, nome, texto)
                    rc, saida = self.tenta_commit()
                    self.assertEqual(rc, 1 if ligado else 0, saida)
                    self.git(self.p, "reset", "-q", "--hard", "refs/remotes/origin/main")

    def test_at010_o_que_parece_chave_e_nao_e(self):
        cab, _ = pem("")
        self.escreve(self.p, "e.css", ".sk-" + "fading-circle-" * 4 + "dot { color: red }\n")
        self.escreve(self.p, "e.md", "O arquivo começa com %s\ne segue.\n" % cab)
        self.escreve(self.p, "e.txt", "ta" + "sk-" + aleatorio(self.rng, 40) + "\nX" + "AKIA" + "Q" * 16 + "R\n")
        rc, saida = self.tenta_commit()
        self.assertEqual((rc, saida.strip()), (0, ""), saida)

    def test_at010_so_remover_a_chave_passa(self):
        v = secretas(self.rng)["sk-proj"]
        self.escreve(self.p, "z.ts", 'a\nx = "%s"\nb\n' % v)
        self.assertEqual(self.tenta_commit(None, "--no-verify")[0], 0)
        self.escreve(self.p, "z.ts", "a\nb\n")
        rc, saida = self.tenta_commit()
        self.assertEqual((rc, saida.strip()), (0, ""), saida)

    def test_at010_linha_vizinha_da_chave_antiga_passa(self):
        v = secretas(self.rng)["ghs"]
        self.escreve(self.p, "z.ts", 'x = "%s"\nb\n' % v)
        self.assertEqual(self.tenta_commit(None, "--no-verify")[0], 0)
        self.escreve(self.p, "z.ts", 'x = "%s"\nb2\n' % v)
        rc, saida = self.tenta_commit()
        self.assertEqual((rc, saida.strip()), (0, ""), saida)


if __name__ == "__main__":
    unittest.main()
