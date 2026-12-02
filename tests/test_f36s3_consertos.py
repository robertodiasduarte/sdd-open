"""F36S3 — consertos do sdd/bin/seguranca-app.sh (DEFINE_F36S3_SEGURANCA_APP_CONSERTOS).

Um teste por AT (test_at00N_*), com o servidor local da S1/S2 (tests/test_f36_seguranca_app.py). A variável
SDD_SEGURANCA_APP troca o script testado: é como o Build roda a mesma bateria contra o script de antes (baseline
vermelho) e contra as sabotagens, sem tocar no arquivo do repositório (LM-009).
"""
from __future__ import annotations

import os
import re
from pathlib import Path

import test_f36_seguranca_app as s1   # só o módulo: importar as classes faria o unittest rodar os testes da S1 duas vezes
from apoio import BASH, RAIZ

SCRIPT = Path(os.environ.get("SDD_SEGURANCA_APP") or (RAIZ / "sdd/bin/seguranca-app.sh"))
F = s1.F


def com_cabecalho(dados: dict, nome: str, *valores: str) -> dict:
    """Troca o cabeçalho `nome` da página por um ou mais valores (vários = várias linhas do mesmo cabeçalho)."""
    cab = [c for c in dados["rotas"]["/"]["cabecalhos"] if c[0].lower() != nome.lower()]
    dados["rotas"]["/"]["cabecalhos"] = cab + [[nome, v] for v in valores]
    return dados


class Base(s1.Base):
    def confere(self, p, *extra: str, env: dict | None = None) -> tuple[int, str, str]:
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", s1.CATALOGO, "--feature", F, *extra], p, env=env)
        rel = p / "sdd/reports/evidence" / F / "APP_PUBLICADO.md"
        return rc, out + err, rel.read_text(encoding="utf-8") if rel.exists() else ""

    def rodada(self, nome: str, dados: dict | None = None, caminho: str = "/", env: dict | None = None):
        s = self.servidor(dados or s1.caso(nome))
        p = self.projeto(s.base + caminho)
        rc, out, rel = self.confere(p, env=env)
        return rc, out, rel, s, p

    def ficha(self, p, define_texto: str) -> str:
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % F, define_texto)
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", s1.CATALOGO, "--feature", F, "--ficha", "--define", d], p)
        self.assertEqual(rc, 0, out + err)
        return out.strip()

    def ficha_sem_catalogo(self, p, *extra: str) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, SCRIPT, "--feature", F, "--ficha", *extra], p)
        return rc, out + err


class Isolamento(Base):
    def test_at001_modulo_plantado_na_pasta_ou_no_pythonpath_nao_roda(self):
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        plantado = "open(__file__ + '.rodou', 'w').write('x')\nraise SystemExit(99)\n"
        self.escreve(p, "json.py", plantado)
        outra = self.tmp / "outra"
        self.escreve(outra, "base64.py", plantado)
        self.escreve(outra, "sitecustomize.py", plantado)   # a sondagem da versão também não o roda (revisão S3, rodada 3)
        env = dict(self.env, PYTHONPATH=str(outra))
        rc, out, rel = self.confere(p, env=env)
        self.assertFalse((p / "json.py.rodou").exists(), "o json.py da pasta atual rodou")
        self.assertFalse((outra / "base64.py.rodou").exists(), "o base64.py do PYTHONPATH rodou")
        self.assertFalse((outra / "sitecustomize.py.rodou").exists(), "o sitecustomize.py do PYTHONPATH rodou")
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: SEM ACHADO", out)


class Corte(Base):
    def test_at002_corpo_maior_que_512_kib_e_leitura_parcial(self):
        d = s1.caso("correto")
        d["rotas"]["/"]["corpo"] = d["rotas"]["/"]["corpo"].replace(
            "<script src=\"/app.js\">", "<script src=\"/grande.js?v=7\">")
        d["rotas"]["/grande.js"] = {"status": 200, "cabecalhos": [["Content-Type", "application/javascript"]],
                                    "corpo": "var a = 1;\n" + "/" * (600 * 1024)}
        rc, out, rel, s, _ = self.rodada("correto", d)
        self.assertRegex(rel, r"(?m)^nota: A\+ \(parcial\) · ")
        self.assertIn("- maior que 512 KiB, lido só o começo: ` %s/grande.js `" % s.base, rel)
        self.assertNotIn("v=7", rel)
        # abaixo do limite, nada muda
        rc, out, rel, _, _ = self.rodada("correto")
        self.assertRegex(rel, r"(?m)^nota: A\+ · ")
        self.assertNotIn("maior que 512 KiB", rel)


class Cabecalhos(Base):
    CSP_BASE = "default-src 'self'; script-src 'self'; frame-ancestors 'self'"

    def test_at003_script_src_elem_e_attr_frouxos_sao_achado(self):
        for extra in ("script-src-elem 'self' 'unsafe-inline'", "script-src-attr 'unsafe-inline'"):
            d = com_cabecalho(s1.caso("correto"), "Content-Security-Policy", "%s; %s" % (self.CSP_BASE, extra))
            rc, out, rel, _, _ = self.rodada("correto", d)
            self.assertIn("### S13 · A13-csp", rel, extra)
            self.assertEqual(rc, 1, extra)
        for extra in ("script-src-elem 'self'", "script-src-elem 'self' 'unsafe-inline' 'nonce-abcdefgh12'",
                      "script-src-attr 'none'"):
            d = com_cabecalho(s1.caso("correto"), "Content-Security-Policy", "%s; %s" % (self.CSP_BASE, extra))
            rc, out, rel, _, _ = self.rodada("correto", d)
            self.assertNotIn("A13-csp", rel, extra)
            self.assertEqual(rc, 0, extra)

    def test_at004_hsts_malformado_e_achado(self):
        for valor in ("max-age=31536000abc", "max-age=31536000; max-age=0", 'max-age="31536000',
                      "max-age=31536000; includeSubDomains; includeSubDomains", "max-age=; includeSubDomains",
                      'max-age=31536000; includeSubDomains="',        # revisão S3, R1@codex
                      "max-age=31536000; includeSubDomains=true"):     # rodada 3, R1@codex
            d = com_cabecalho(s1.caso("correto"), "Strict-Transport-Security", valor)
            rc, out, rel, _, _ = self.rodada("correto", d)
            self.assertIn("### S13 · A13-hsts", rel, valor)
        for valor in ('max-age="31536000"; includeSubDomains', "includeSubDomains; MAX-AGE = 31536000 ; preload",
                      'max-age=31536000; ext="a;b"'):            # `;` dentro de aspas não corta (revisão S3, R2)
            d = com_cabecalho(s1.caso("correto"), "Strict-Transport-Security", valor)
            rc, out, rel, _, _ = self.rodada("correto", d)
            self.assertNotIn("A13-hsts", rel, valor)
            self.assertEqual(rc, 0, valor)

    def test_at005_referrer_policy_pelo_ultimo_valor_conhecido(self):
        for valores in (("strict-orign",), ("same-origin unsafe-url",), ("no-referrer", "unsafe-url"),
                        ("strict-origin, futuro-valor, unsafe-url",),
                        ("unsafe-url, NO-REFERRER",)):                 # rodada 3, R2@codex: o valor vale como veio
            d = com_cabecalho(s1.caso("correto"), "Referrer-Policy", *valores)
            rc, out, rel, _, _ = self.rodada("correto", d)
            self.assertIn("### S13 · A13-referrer", rel, valores)
        for valores in (("no-referrer, futuro-valor",), ("futuro-valor, strict-origin",), ("unsafe-url", "same-origin")):
            d = com_cabecalho(s1.caso("correto"), "Referrer-Policy", *valores)
            rc, out, rel, _, _ = self.rodada("correto", d)
            self.assertNotIn("A13-referrer", rel, valores)
            self.assertEqual(rc, 0, valores)


class SondasSemResposta(Base):
    def test_at006_sonda_de_arquivo_interno_sem_resposta_e_nao_conferida(self):
        d = s1.caso("correto")
        laco = lambda c: {"status": 302, "cabecalhos": [["Location", c]], "corpo": ""}
        d["rotas"]["/.env"] = laco("/.env")              # redirecionamentos demais: seguir() devolve (None, motivo)
        d["rotas"]["/app.js.map"] = laco("/app.js.map")
        rc, out, rel, s, _ = self.rodada("correto", d)
        self.assertIn("- A23-env: a sonda não teve resposta", rel)
        self.assertIn("- A15-map ` %s/app.js.map `: a sonda não teve resposta" % s.base, rel)
        self.assertEqual(rel.count("a sonda não teve resposta"), 2)
        self.assertRegex(rel, r"(?m)^nota: A\+ \(parcial\) · ")
        self.assertNotIn("A23-git:", rel)               # a que respondeu (404) não entra


class Ficha(Base):
    def test_at007_ficha_sem_catalogo_ou_com_define_ilegivel_sai_0(self):
        rc, out, rel, s, p = self.rodada("origem")      # relatório com achados, gravado com o catálogo
        self.assertEqual(rc, 1, out)
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % F,
                         "# D\n\n| **Segurança** | 1 aplicados (S13) · 0 recusados · 0 adiados | 2026-12-01 |\n")
        rc, out = self.ficha_sem_catalogo(p, "--define", d)     # o projeto não tem .agents/: sem catálogo
        self.assertEqual(rc, 0, out)
        self.assertRegex(out.strip(), r"^- ℹ️ Site: nota C, 2 aviso\(s\), não vêm desta frente \(APP_PUBLICADO.md\) "
                                      r"\(o DEFINE não registra os gatilhos, e sem o catálogo .*\)$")
        rc, out = self.ficha_sem_catalogo(p, "--define", p / "sdd/features/NAO_EXISTE.md")
        self.assertEqual(rc, 0, out)
        self.assertIn("(DEFINE ilegível: os gatilhos da frente não foram lidos)", out)
        rc, out = self.ficha_sem_catalogo(p)                       # chamada errada continua 64
        self.assertEqual(rc, 64, out)
        self.assertIn("--ficha precisa de --define", out)

    def test_at008_erro_de_uso_da_mesma_publicacao_diz_o_motivo(self):
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        rc, out, rel = self.confere(p, "--url", "http://fora.invalid/", "--commit", "abc1234def")
        self.assertEqual(rc, 64, out)
        self.assertRegex(rel, r"(?m)^data: \S+ · commit: abc1234def · seguranca-app ")
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % F, "# D\n")
        args = [BASH, SCRIPT, "--catalogo", s1.CATALOGO, "--feature", F, "--ficha", "--define", d]
        rc, out, err = self.roda(args + ["--commit", "abc1234"], p)
        self.assertEqual(rc, 0, out + err)
        self.assertRegex(out.strip(), r"^- ℹ️ Conferência do app publicado não rodou: a URL está fora dos domínios permitidos")
        rc, out, err = self.roda(args + ["--commit", "9999999"], p)
        self.assertIn("(o relatório é de outro commit)", out)

    def test_at009_gatilhos_com_maiuscula_acento_ou_espaco_e_textos(self):
        rc, out, rel, s, p = self.rodada("origem")
        for gatilhos in ("Rota pública", "**Banco**", "dado de terceiros, rota_publica"):   # um gatilho da frente por vez
            linha = self.ficha(p, "# D\n\n## Clarifications\n\n### Segurança\n\n- [x] (segurança) gatilhos: %s\n" % gatilhos)
            self.assertTrue(linha.startswith("- 🔒 App publicado: nota C · 2 achado(s): S13"), "%s → %s" % (gatilhos, linha))
            self.assertNotIn("não registra", linha)
        seg = (RAIZ / ".agents/skills/sdd-release/references/seguranca.md").read_text(encoding="utf-8")
        self.assertIn("nenhum achado no que foi conferido", seg)
        self.assertIn("nunca sai 64 por estado do projeto", seg)
        web = (RAIZ / ".agents/skills/sdd-define/web/MODO_WEB.md").read_text(encoding="utf-8")
        trecho = web[web.index("(segurança) gatilhos:"):][:900]
        for nome in ("login", "rota-publica", "dado-de-terceiros", "upload", "ia", "banco"):
            self.assertRegex(trecho, r"`%s`" % re.escape(nome))


class RevisaoDoCodigo(Base):
    """Revisão externa do código, rodada 1 (EXTERNAL_REVIEW_20261201-190437)."""

    def test_r1_claude_map_achado_depois_de_outro_sem_resposta_diz_qual_map_ficou_sem_resposta(self):
        d = s1.caso("correto")
        d["rotas"]["/"]["corpo"] = '<html><script src="/a.js"></script><script src="/b.js"></script></html>'
        d["rotas"]["/a.js"] = d["rotas"]["/app.js"]
        d["rotas"]["/b.js"] = d["rotas"]["/app.js"]
        d["rotas"]["/a.js.map"] = {"status": 302, "cabecalhos": [["Location", "/a.js.map"]], "corpo": ""}
        d["rotas"]["/b.js.map"] = {"status": 200, "cabecalhos": [], "corpo": "{\"version\":3,\"mappings\":\"AAAA\"}"}
        rc, out, rel, s, _ = self.rodada("correto", d)
        self.assertIn("### S15 · A15-map", rel)
        # rodada 2 (R1@codex, N1): o .map sem resposta continua listado, com o endereço, e a nota continua parcial
        self.assertIn("- A15-map ` %s/a.js.map `: a sonda não teve resposta" % s.base, rel)
        self.assertNotIn("- A15-map: a sonda não teve resposta", rel)
        self.assertRegex(rel, r"(?m)^nota: \S+ \(parcial\) · ")

    def test_r2_claude_corte_de_resposta_do_banco_nao_grava_o_nome(self):
        d = s1.caso("supabase")
        rota = "/storage/v1/object/public/avatares/sdd-seguranca-app-sonda"
        d["banco"]["rotas"][rota] = {"status": 404, "cabecalhos": [["Content-Type", "application/json"]],
                                     "corpo": '{"error":"Bucket not found"}' + " " * (600 * 1024)}
        b = self.servidor(d["banco"])
        a = self.servidor(d["app"], banco=b.base)
        p = self.projeto(a.base + "/", "127.0.0.1:%d" % b.porta)
        rc, out, rel = self.confere(p)
        self.assertIn("- maior que 512 KiB, lido só o começo: ` uma resposta do banco `", rel)
        self.assertNotIn("avatares", rel)


def chave_publica(fim: str) -> str:
    """Chave anon com a forma de JWT, montada aqui (LM-054), terminada em `fim` (a máscara mostra os 4 últimos)."""
    b64 = lambda o: s1.base64.urlsafe_b64encode(s1.json.dumps(o).encode()).decode().rstrip("=")
    return "%s.%s.%s" % (b64({"alg": "HS256", "typ": "JWT"}), b64({"iss": "teste-sdd", "role": "anon"}),
                         "assinatura" + "DeTeste" + fim)


class RevisaoRodada4(Base):
    """Revisão externa, rodada 4 (exceção D3 ao teto; EXTERNAL_REVIEW_20261201-230419)."""

    def test_r4_codex_banco_no_supabase_co_usa_a_chave_do_proprio_cliente(self):
        # R1@codex: no endereço *.supabase.co, createClient( e o endereço eram dois marcos da mesma chamada
        a, b = chave_publica("AAAA"), chave_publica("BBBB")
        d = s1.caso("correto")
        d["rotas"]["/app.js"] = {"status": 200, "cabecalhos": [["Content-Type", "application/javascript"]],
                                 "corpo": 'const v = createClient("https://foradalistaxx.supabase.co", "%s");\n'
                                          'const db = createClient("https://bancodalista.supabase.co", "%s");\n' % (a, b)}
        s = self.servidor(d)
        p = self.projeto(s.base + "/", "bancodalista.supabase.co")
        # nenhum pedido sai da máquina: o proxy aponta para uma porta fechada
        env = dict(self.env, https_proxy="http://127.0.0.1:9", HTTPS_PROXY="http://127.0.0.1:9", no_proxy="127.0.0.1",
                   NO_PROXY="127.0.0.1")
        rc, out, rel = self.confere(p, env=env)
        self.assertIn("chave pública ` …BBBB `", rel, out)

    def test_r4_codex_hsts_com_milhares_de_digitos_nao_derruba_a_conferencia(self):
        # R2@codex: int() de mais de 4300 dígitos levanta ValueError no Python 3.11+
        d = com_cabecalho(s1.caso("correto"), "Strict-Transport-Security", "max-age=" + "9" * 5000)
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertNotIn("Traceback", out)
        self.assertEqual(rc, 0, out[-2000:])
        self.assertNotIn("A13-hsts", rel)

    def test_r4_claude_cadastro_grande_nao_deixa_a_s1_parcial(self):
        # R1@claude: a sonda informativa do cadastro restaurava fora e teto, mas não o corte de 512 KiB
        d = s1.caso("correto")
        d["rotas"]["/"]["corpo"] = d["rotas"]["/"]["corpo"].replace("</body>", '<a href="/cadastro">Criar conta</a></body>')
        d["rotas"]["/cadastro"] = {"status": 200, "cabecalhos": [["Content-Type", "text/html"]],
                                   "corpo": "<html>" + " " * (600 * 1024) + "</html>"}
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertIn("Supabase não achado", rel)
        self.assertRegex(rel, r"(?m)^nota: A\+ · ")
        self.assertNotIn("maior que 512 KiB", rel)

    def test_r4_claude_ficha_sem_catalogo_com_linha_de_gatilhos_e_achados(self):
        # R2@claude: o caminho da Decision 7 sem teste (catálogo ausente, linha de gatilhos presente, com achados)
        rc, out, rel, s, p = self.rodada("origem")
        self.assertEqual(rc, 1, out)
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % F,
                         "# D\n\n### Segurança\n\n- [x] (segurança) gatilhos: rota-publica\n")
        rc, out = self.ficha_sem_catalogo(p, "--define", d)
        self.assertEqual(rc, 0, out)
        self.assertRegex(out.strip(), r"^- 🔒 App publicado: nota C · 2 achado\(s\): S13 → APP_PUBLICADO.md$")
