"""F36 — conferência automática do app publicado (sdd/bin/seguranca-app.sh).

Um teste por AT do DEFINE_F36_SEGURANCA_APP (test_at0NN_*). O app é um servidor local que serve as respostas gravadas
de sdd/fixtures/seguranca-app/ e anota cada requisição (método, caminho, cabeçalho Cookie). A chave e os marcadores são
montados aqui, na hora (LM-054): nenhum arquivo do repositório traz uma chave com a forma de verdade.
"""
from __future__ import annotations

import http.server
import json
import re
import socket
import threading
import unittest
import urllib.parse

from apoio import BASH, RAIZ, Sandbox

SCRIPT = RAIZ / "sdd/bin/seguranca-app.sh"
VARREDURA = RAIZ / "sdd/bin/seguranca-varredura.sh"
CATALOGO = RAIZ / ".agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md"
CASOS = RAIZ / "sdd/fixtures/seguranca-app"
F = "F99_TESTE"
CHAVE = "sk" + "_live_" + "Zx9Qw7" * 4          # casa a expressão do S11; montada aqui (LM-054)
MARCADOR = "MARCADOR" + "f36" + "x7q"


def caso(nome: str) -> dict:
    return json.loads((CASOS / ("%s.json" % nome)).read_text(encoding="utf-8"))


class Servidor:
    """Serve um caso gravado; anota (método, caminho, Cookie) de cada requisição."""

    def __init__(self, dados: dict, fora: str = ""):
        self.dados, self.log, self.fora = dados, [], fora
        dono = self

        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def version_string(self):
                # o Server do caso (ou um sem versão): o padrão do http.server traz a versão do Python
                r = dono.rota(self.path)
                return next((v for k, v in r["cabecalhos"] if k.lower() == "server"), "app-de-teste")

            def _servir(self):
                dono.log.append((self.command, self.path, self.headers.get("Cookie")))
                if self.command == "OPTIONS" and dono.dados.get("options"):
                    o = dono.dados["options"]
                    self.send_response(204)
                    if o.get("refletir") and self.headers.get("Origin"):
                        self.send_header("Access-Control-Allow-Origin", self.headers["Origin"])
                    if o.get("credenciais"):
                        self.send_header("Access-Control-Allow-Credentials", "true")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                r = dono.rota(self.path)
                corpo = dono.troca(r["corpo"]).encode("utf-8")
                self.send_response(r["status"])
                o = dono.dados.get("options") or {}
                if self.command == "GET" and o.get("refletir_get") and self.headers.get("Origin"):
                    self.send_header("Access-Control-Allow-Origin", self.headers["Origin"])
                    self.send_header("Access-Control-Allow-Credentials", "true")
                for k, v in r["cabecalhos"]:
                    if k.lower() != "server":
                        # bytes como um servidor de verdade manda; o http.client os lê em latin-1
                        self.send_header(k, dono.troca(v).encode("utf-8").decode("latin-1"))
                self.send_header("Content-Length", str(len(corpo)))
                self.end_headers()
                if self.command != "HEAD":
                    self.wfile.write(corpo)

            do_GET = do_HEAD = do_OPTIONS = do_POST = do_PUT = do_PATCH = do_DELETE = _servir

        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.porta = self.srv.server_address[1]
        self.base = "http://127.0.0.1:%d" % self.porta
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def rota(self, caminho: str) -> dict:
        return self.dados["rotas"].get(urllib.parse.unquote(caminho.split("?", 1)[0])) or self.dados["padrao"]

    def troca(self, texto: str) -> str:
        return texto.replace("{{CHAVE}}", CHAVE).replace("{{MARCADOR}}", MARCADOR).replace("{{FORA}}", self.fora)

    def fecha(self):
        self.srv.shutdown()
        self.srv.server_close()


def porta_fechada() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.servidores = []
        self.n = 0

    def tearDown(self):
        for s in self.servidores:
            s.fecha()
        super().tearDown()

    def servidor(self, dados: dict, fora: str = "") -> Servidor:
        s = Servidor(dados, fora)
        self.servidores.append(s)
        return s

    def projeto(self, app_url: str, dominios: str = "") -> "Path":
        self.n += 1
        p = self.repo("app%d" % self.n)
        self.escreve(p, "sdd/config.yaml",
                     "project:\n  default_branch: main\nsecurity:\n  app_url: \"%s\"\n  app_dominios: \"%s\"\n" % (app_url, dominios))
        return p

    def confere(self, p, *extra: str) -> tuple[int, str, str]:
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--feature", F, *extra], p)
        rel = p / "sdd/reports/evidence" / F / "APP_PUBLICADO.md"
        return rc, out + err, rel.read_text(encoding="utf-8") if rel.exists() else ""

    def rodada(self, nome: str, dados: dict | None = None, caminho: str = "/") -> tuple[int, str, str, Servidor, "Path"]:
        s = self.servidor(dados or caso(nome))
        p = self.projeto(s.base + caminho)
        rc, out, rel = self.confere(p)
        return rc, out, rel, s, p

    def ficha(self, p, define_texto: str) -> str:
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % F, define_texto)
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--feature", F, "--ficha", "--define", d], p)
        self.assertEqual(rc, 0, out + err)
        return out.strip()


class Cabecalhos(Base):
    def test_at001_caso_de_origem_hsts_zero_e_csp_vazia(self):
        rc, out, rel, _, _ = self.rodada("origem")
        self.assertEqual(rc, 1, out)
        self.assertIn("RESULTADO: ACHADOS", out)
        self.assertIn("## Achados (2)", rel)
        self.assertIn("### S13 · A13-hsts — Cabeçalhos de segurança ausentes (gravidade media)", rel)
        self.assertIn("### S13 · A13-csp — Cabeçalhos de segurança ausentes (gravidade media)", rel)
        self.assertRegex(rel, r"(?m)^nota: C · por presença \(.*\): A$")
        for rotulo in ("- **O que é:**", "- **O risco neste app:**", "- **Como consertar:**", "- **Como provar:**"):
            self.assertEqual(rel.count(rotulo), 2, rotulo)
        self.assertIn("max-age=0", rel)
        self.assertIn("## Verde enganoso", rel)
        self.assertIn("- A13-hsts: o cabeçalho presente conta como verde, mesmo com `max-age=0`; aqui é achado.", rel)

    def test_at001_nonce_vazio_nao_protege_script_inline(self):
        d = caso("correto")
        d["rotas"]["/"]["cabecalhos"] = [c if c[0] != "Content-Security-Policy" else
                                         [c[0], "default-src 'self'; script-src 'self' 'unsafe-inline' 'nonce-'; frame-ancestors 'self'"]
                                         for c in d["rotas"]["/"]["cabecalhos"]]
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertIn("### S13 · A13-csp", rel)

    def test_at002_app_correto_sai_0_com_a_mais(self):
        rc, out, rel, s, _ = self.rodada("correto")
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: SEM ACHADO", out)
        self.assertRegex(rel, r"(?m)^nota: A\+ · por presença")
        self.assertIn("## Informativos (3)", rel)
        self.assertIn("## Achados (0)", rel)
        # aviso de limpeza tira o "+", sem mudar a saída
        d = caso("correto")
        d["rotas"]["/"]["cabecalhos"].append(["X-XSS-Protection", "1; mode=block"])
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertEqual(rc, 0, out)
        self.assertRegex(rel, r"(?m)^nota: A · por presença")
        self.assertIn("A13-xss-obsoleto", rel)


class Cors(Base):
    def test_at003_origem_refletida_com_credenciais_e_estrela(self):
        rc, out, rel, _, _ = self.rodada("cors-refletido")
        self.assertEqual(rc, 1, out)
        self.assertIn("### S14 · A14-reflexo", rel)
        rc, out, rel, _, _ = self.rodada("cors-estrela")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("### S14", rel)
        self.assertIn("- A14-estrela (S14):", rel)


    def test_at003_reflexo_so_no_get_tambem_e_achado(self):
        d = caso("correto")
        d["options"] = {"refletir_get": True}
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertEqual(rc, 1, out)
        self.assertIn("### S14 · A14-reflexo", rel)


class Vazamento(Base):
    def test_at004_rastro_map_e_versao(self):
        rc, out, rel, _, _ = self.rodada("rastro-404")
        self.assertEqual(rc, 1, out)
        self.assertIn("### S15 · A15-rastro", rel)
        self.assertIn("### S15 · A15-versao", rel)
        self.assertNotIn("KeyError", rel)
        self.assertNotIn("/usr/src/app", rel)
        rc, out, rel, _, _ = self.rodada("map-env-git")
        self.assertIn("### S15 · A15-map", rel)
        rc, out, rel, _, _ = self.rodada("correto")
        self.assertNotIn("S15", rel)


    def test_at004_app_de_pagina_unica_nao_acusa_rastro_falso(self):
        d = caso("correto")
        d["padrao"] = {"status": 200, "cabecalhos": [["Content-Type", "text/html"]],
                       "corpo": "<html><script src=\"/node_modules/x/y.js\"></script> /" + "home/build/app</html>"}
        # o caminho é montado aqui: o publish-gate barra caminho de pasta pessoal escrito no pacote
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertNotIn("A15-rastro", rel)

    def test_at004_rastro_forte_conta_mesmo_com_200_e_map_do_2o_script(self):
        d = caso("correto")
        d["padrao"] = {"status": 200, "cabecalhos": [["Content-Type", "text/plain"]],
                       "corpo": "Traceback (most recent call last):\n  KeyError: 'x'\n"}
        d["rotas"]["/"]["corpo"] = '<html><script src="/a.js"></script><script src="/b.js"></script></html>'
        d["rotas"]["/a.js"] = d["rotas"]["/app.js"]
        d["rotas"]["/b.js"] = d["rotas"]["/app.js"]
        d["rotas"]["/b.js.map"] = {"status": 200, "cabecalhos": [], "corpo": "{\"version\":3,\"mappings\":\"AAAA\"}"}
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertIn("### S15 · A15-rastro", rel)
        self.assertIn("### S15 · A15-map", rel)

    def test_at004_caminho_do_windows_no_erro(self):
        d = caso("correto")
        d["padrao"] = {"status": 500, "cabecalhos": [], "corpo": "erro em C:" + "\\Users\\app\\main.py linha 3"}
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertIn("### S15 · A15-rastro", rel)

    def test_at004_endereco_de_script_malformado_nao_derruba_a_conferencia(self):
        d = caso("correto")
        d["rotas"]["/"]["corpo"] += '<script src="http://[::1"></script>'
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertIn(rc, (0, 1), out)
        self.assertIn("RESULTADO:", out)
        self.assertIn("resultado: SEM ACHADO", rel)


class ChaveArquivoCookie(Base):
    def test_at005_chave_no_js_sai_2_mascarada(self):
        rc, out, rel, _, _ = self.rodada("forjado")
        self.assertEqual(rc, 2, out)
        self.assertIn("RESULTADO: CHAVE EXPOSTA", out)
        self.assertIn("modo incidente", out)
        self.assertNotIn(CHAVE, out + rel)
        self.assertIn("…" + CHAVE[-4:], rel)
        self.assertIn("### S11 · A11-js", rel)
        self.assertRegex(rel, r"(?m)^nota: F")

    def test_at005_chave_em_js_redirecionado_dentro_da_lista(self):
        d = caso("correto")
        d["rotas"]["/"]["corpo"] = '<html><head><script src="/r.js"></script></head></html>'
        d["rotas"]["/r.js"] = {"status": 302, "cabecalhos": [["Location", "/chave.js"]], "corpo": ""}
        d["rotas"]["/chave.js"] = {"status": 200, "cabecalhos": [["Content-Type", "application/javascript"]],
                                   "corpo": "const k = \"{{CHAVE}}\";"}
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertEqual(rc, 2, out)
        self.assertNotIn(CHAVE, out + rel)

    def test_at005_chave_no_caminho_do_js_sai_mascarada(self):
        d = caso("correto")
        # o endereço com a chave no caminho vai para "fora dos domínios permitidos, não lido"
        d["rotas"]["/"]["corpo"] = '<html><script src="https://cdn.invalid/js/{{CHAVE}}.js"></script><script src="/k.js"></script></html>'
        d["rotas"]["/k.js"] = {"status": 200, "cabecalhos": [], "corpo": "const k = \"{{CHAVE}}\";"}
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertEqual(rc, 2, out)
        self.assertNotIn(CHAVE, out + rel)

    def test_at005_env_atras_de_redirecionamento_na_lista(self):
        d = caso("correto")
        d["rotas"]["/.env"] = {"status": 302, "cabecalhos": [["Location", "/config.env"]], "corpo": ""}
        d["rotas"]["/config.env"] = {"status": 200, "cabecalhos": [], "corpo": "DB_PASSWORD={{MARCADOR}}\n"}
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertIn("### S23 · A23-env", rel)
        self.assertNotIn(MARCADOR, out + rel)

    def test_at005_env_git_e_cookie(self):
        rc, out, rel, _, _ = self.rodada("map-env-git")
        self.assertEqual(rc, 1, out)
        self.assertIn("### S23 · A23-env", rel)
        self.assertIn("### S23 · A23-git", rel)
        rc, out, rel, _, _ = self.rodada("cookie")
        self.assertEqual(rc, 1, out)
        self.assertEqual(rel.count("### S24 · A24-cookie"), 1, rel)
        self.assertIn("sessao (sem travas)", rel)


class Fronteira(Base):
    def test_at006_slot_vazio_e_url_fora_nao_pedem_nada(self):
        s = self.servidor(caso("correto"))
        p = self.projeto("")
        rc, out, rel = self.confere(p)
        self.assertEqual(rc, 64, out)
        self.assertEqual(s.log, [])
        self.assertIn("resultado: DESLIGADA", rel)
        p2 = self.projeto(s.base + "/")
        rc, out, _ = self.confere(p2, "--url", "http://127.0.0.2:%d/" % s.porta)
        self.assertEqual(rc, 64, out)
        self.assertEqual(s.log, [])

    def test_at006_redirecionamento_para_fora_nao_e_seguido(self):
        fora = self.servidor(caso("correto"))
        s = self.servidor(caso("forjado"), fora="http://localhost:%d" % fora.porta)
        p = self.projeto(s.base + "/sair")
        rc, out, rel = self.confere(p)
        self.assertEqual(fora.log, [])
        self.assertIn("fora dos domínios permitidos, não lido:", rel)

    def test_at006_pagina_que_redireciona_para_fora_sai_3_sem_julgar_o_3xx(self):
        fora = self.servidor(caso("correto"))
        s = self.servidor(caso("forjado"), fora="http://localhost:%d" % fora.porta)
        p = self.projeto(s.base + "/sair")
        rc, out, rel = self.confere(p)
        self.assertEqual(rc, 3, out)
        self.assertNotIn("### S13", rel)
        self.assertNotIn("\nnota:", rel)

    def test_at006_location_malformado_ou_redirecionamento_sem_fim_sai_3(self):
        for loc in ("http://[::1", "/"):
            with self.subTest(location=loc):
                d = caso("correto")
                d["rotas"]["/"] = {"status": 302, "cabecalhos": [["Location", loc]], "corpo": ""}
                rc, out, rel, _, _ = self.rodada("correto", d)
                self.assertEqual(rc, 3, out)
                self.assertIn("resultado: INCONCLUSIVO", rel)
                self.assertNotIn("Traceback", out)

    def test_at006_app_url_com_porta_invalida_sai_64(self):
        p = self.projeto("http://127.0.0.1:99999/")
        rc, out, rel = self.confere(p)
        self.assertEqual(rc, 64, out)
        self.assertNotIn("Traceback", out)
        self.assertIn("resultado: ERRO DE USO", rel)

    def test_at006_pagina_com_erro_sai_3_sem_nota(self):
        d = caso("correto")
        d["rotas"]["/"]["status"] = 500
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertEqual(rc, 3, out)
        self.assertNotIn("### S13", rel)

    def test_at006_raiz_inexistente_nao_cria_pastas(self):
        p = self.tmp / "nao-existe"
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--raiz", p, "--feature", F], self.tmp)
        self.assertEqual(rc, 64, out + err)
        self.assertFalse(p.exists())

    def test_at006_pagina_que_nao_responde_sai_3(self):
        p = self.projeto("http://127.0.0.1:%d/" % porta_fechada())
        rc, out, rel = self.confere(p)
        self.assertEqual(rc, 3, out)
        self.assertIn("RESULTADO: INCONCLUSIVO", out)
        self.assertIn("resultado: INCONCLUSIVO", rel)
        self.assertNotIn("\nnota:", rel)

    def test_at007_so_metodos_de_leitura_sem_cookie_e_teto_de_30(self):
        for nome in ("origem", "correto", "cors-refletido", "map-env-git", "cookie", "forjado"):
            with self.subTest(caso=nome):
                _, _, _, s, _ = self.rodada(nome)
                self.assertTrue(s.log)
                self.assertTrue(all(m in ("GET", "HEAD", "OPTIONS") for m, _, _ in s.log), s.log)
                self.assertTrue(all(c is None for _, _, c in s.log), s.log)
        d = caso("correto")
        d["rotas"]["/"]["corpo"] = "<html><head>%s</head></html>" % "".join(
            '<script src="/js%d.js"></script>' % k for k in range(40))
        rc, out, rel, s, _ = self.rodada("correto", d)
        self.assertLessEqual(len(s.log), 30)
        self.assertIn("teto de 30 requisições atingido", rel)


class Sigilo(Base):
    def test_at008_relatorio_sem_cookie_corpo_nem_chave(self):
        d = caso("correto")
        d["rotas"]["/"]["corpo"] += "<!-- %s -->" % MARCADOR
        for nome, dados in (("cookie", None), ("map-env-git", None), ("forjado", None), ("correto", d)):
            with self.subTest(caso=nome):
                rc, out, rel, _, _ = self.rodada(nome, dados)
                self.assertTrue(rel)
                self.assertNotIn(MARCADOR, rel)
                self.assertNotIn(CHAVE, rel)

    def test_at008_url_com_query_dentro_de_um_cabecalho_sai_sem_a_query(self):
        d = caso("origem")
        d["rotas"]["/"]["cabecalhos"].append(
            ["Content-Security-Policy-Report-Only", "default-src 'self'; report-uri https://r.invalid/c?key={{MARCADOR}}"])
        d["rotas"]["/"]["cabecalhos"] = [c if c[0] != "Content-Security-Policy" else
                                         [c[0], "upgrade-insecure-requests; report-uri https://r.invalid/c?key={{MARCADOR}}"]
                                         for c in d["rotas"]["/"]["cabecalhos"]]
        rc, out, rel, _, _ = self.rodada("origem", d)
        self.assertIn("A13-csp", rel)
        self.assertIn("https://r.invalid/c", rel)
        self.assertNotIn(MARCADOR, out + rel)

    def test_at008_query_com_virgula_sai_inteira(self):
        d = caso("origem")
        d["rotas"]["/"]["cabecalhos"].append(["Report-To", "https://r.invalid/c?a=1,key={{MARCADOR}}"])
        d["rotas"]["/"]["cabecalhos"] = [c if c[0] != "Content-Security-Policy" else
                                         [c[0], "upgrade-insecure-requests; report-uri https://r.invalid/c?a=1,key={{MARCADOR}}"]
                                         for c in d["rotas"]["/"]["cabecalhos"]]
        rc, out, rel, _, _ = self.rodada("origem", d)
        self.assertIn("A13-csp", rel)
        self.assertNotIn(MARCADOR, out + rel)

    def test_at008_url_relativa_com_query_e_max_age_de_outra_diretiva(self):
        d = caso("origem")
        d["rotas"]["/"]["cabecalhos"] = [c if c[0] != "Content-Security-Policy" else
                                         [c[0], "upgrade-insecure-requests; report-uri /csp?token={{MARCADOR}}"]
                                         for c in d["rotas"]["/"]["cabecalhos"]]
        d["rotas"]["/"]["cabecalhos"] = [c if c[0] != "Strict-Transport-Security" else [c[0], "x-max-age=31536000; max-age=0"]
                                         for c in d["rotas"]["/"]["cabecalhos"]]
        rc, out, rel, _, _ = self.rodada("origem", d)
        self.assertNotIn(MARCADOR, out + rel)
        self.assertIn("### S13 · A13-hsts", rel)

    def test_at008_js_fora_da_lista_torna_a_nota_parcial(self):
        d = caso("correto")
        d["rotas"]["/"]["corpo"] = '<html><script src="https://cdn.invalid/x.js"></script></html>'
        rc, out, rel, _, _ = self.rodada("correto", d)
        self.assertRegex(rel, r"(?m)^nota: A\+ \(parcial\)")

    def test_at008_query_de_endereco_sem_barra_tambem_sai(self):
        d = caso("origem")
        d["rotas"]["/"]["cabecalhos"] = [c if c[0] != "Content-Security-Policy" else
                                         [c[0], "upgrade-insecure-requests; report-uri csp?token={{MARCADOR}}"]
                                         for c in d["rotas"]["/"]["cabecalhos"]]
        rc, out, rel, _, _ = self.rodada("origem", d)
        self.assertIn("A13-csp", rel)
        self.assertNotIn(MARCADOR, out + rel)

    def test_at011_chave_e_env_mascarados_na_tela_no_relatorio_e_na_ficha(self):
        define = "| **Segurança** | 1 aplicados (S13) | x |\n\n### Segurança\n\n- [x] (segurança) gatilhos: rota-publica\n"
        for nome in ("forjado", "map-env-git"):
            with self.subTest(caso=nome):
                rc, out, rel, _, p = self.rodada(nome)
                linha = self.ficha(p, define)
                for onde in (out, rel, linha):
                    self.assertNotIn(CHAVE, onde)
                    self.assertNotIn(MARCADOR, onde)
                    self.assertNotIn("DB_PASSWORD", onde)

    def test_at012_texto_do_app_nao_forja_linha_nem_fecha_o_codigo(self):
        fora = self.servidor(caso("correto"))
        s = self.servidor(caso("forjado"), fora="http://localhost:%d" % fora.porta)
        p = self.projeto(s.base + "/")
        _, out, rel = self.confere(p)
        titulos = re.findall(r"(?m)^#+ .*$", rel)
        self.assertTrue(all("FORJADO" not in t for t in titulos), titulos)
        self.assertNotIn("token=", rel)
        self.assertNotIn(MARCADOR, rel + out)
        # a crase vinda do app não fecha o trecho de código: toda linha com "nota A+" forjada está dentro de um trecho
        linhas = [ln for ln in rel.splitlines() if "FORJADO" in ln]
        self.assertTrue(linhas, rel)   # o nome do cookie traz crase, | e ## forjado (quebra de linha o HTTP já descarta)
        for ln in linhas:
            self.assertRegex(ln, r"(`{2,}) [^\n]*FORJADO[^\n]* \1", ln)
        # e o caminho de redirecionamento com crase e token também
        p2 = self.projeto(s.base + "/sair")
        _, out2, rel2 = self.confere(p2)
        self.assertNotIn("token=", rel2)
        self.assertNotIn(MARCADOR, rel2 + out2)


class Catalogo(Base):
    def fichas_lidas_aqui(self) -> dict:
        texto = CATALOGO.read_text(encoding="utf-8").split("\n## Itens\n", 1)[1].split("\n## ", 1)[0]
        saida = {}
        for bloco in re.split(r"(?m)^### ", texto)[1:]:
            cab, *linhas = bloco.strip().splitlines()
            campos = dict(re.match(r"^- ([a-z]+): (.*)$", ln).groups() for ln in linhas if ln.startswith("- "))
            saida[cab.split(" — ", 1)[0]] = campos
        return saida

    def test_at009_os_dois_leitores_veem_as_mesmas_fichas(self):
        p = self.repo()
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--fichas"], p)
        self.assertEqual(rc, 0, out + err)
        vistas = {ln.split()[0]: ln.split()[1] for ln in out.splitlines()}
        aqui = {sid: c["gravidade"] for sid, c in self.fichas_lidas_aqui().items()}
        self.assertEqual(vistas, aqui)
        self.assertIn("S23", vistas)
        self.assertIn("S24", vistas)
        for modo in ("--stack", "--checklist", "--regras", "--agents"):
            rc, out, err = self.roda([BASH, VARREDURA, "--catalogo", CATALOGO, modo], p)
            self.assertEqual(rc, 0, modo + out + err)

    def test_at009_a_varredura_e_o_script_novo_veem_as_mesmas_fichas_e_a_mesma_ordem(self):
        p = self.repo()
        self.escreve(p, "package.json", "{}")
        self.escreve(p, "vercel.json", "{}")
        self.escreve(p, "supabase/config.toml", "")
        rc, out, err = self.roda([BASH, VARREDURA, "--catalogo", CATALOGO, "--checklist"], p)
        self.assertEqual(rc, 0, out + err)
        ids_varredura = [ln.split("[", 1)[1][:3] for ln in out.splitlines() if ln[:1].isdigit()]
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--fichas"], p)
        app = {ln.split()[0]: ln.split()[1] for ln in out.splitlines()}
        fora_da_bancada = {sid for sid, c in self.fichas_lidas_aqui().items() if c["fase"] != "bancada"}
        self.assertEqual(set(ids_varredura), fora_da_bancada)
        self.assertTrue(set(ids_varredura) <= set(app))
        ordem = {"alta": 0, "media": 1, "baixa": 2}
        depois_dos_5 = [ordem[app[sid]] for sid in ids_varredura[5:]]
        self.assertEqual(depois_dos_5, sorted(depois_dos_5), "a gravidade do script novo diverge da ordem da varredura")

    def test_at009_sonda_com_ficha_inexistente_ou_sem_regra_sai_64(self):
        p = self.repo()
        for linha in ("| A99-nova | S99 | achado | x | — |", "| A13-nova | S13 | achado | x | — |"):
            with self.subTest(linha=linha):
                cat = self.escreve(p, "cat.md", CATALOGO.read_text(encoding="utf-8").rstrip("\n") + "\n" + linha + "\n")
                rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", cat, "--fichas"], p)
                self.assertEqual(rc, 64, out + err)
                rc, out, err = self.roda([BASH, VARREDURA, "--catalogo", cat, "--stack"], p)
                self.assertEqual(rc, 0, out + err)


class Ficha(Base):
    COM = "| **Segurança** | 1 aplicados (S13) | x |\n\n### Segurança\n\n- [x] (segurança) gatilhos: rota-publica, login\n"
    SEM = "| **Segurança** | 1 aplicados (S10) | x |\n\n### Segurança\n\n- [x] (segurança) gatilhos: dado-de-terceiros\n"
    ANTIGO = "| **Segurança** | 1 aplicados (S13) · 0 recusados | x |\n"

    def test_at010_linha_da_ficha_pelo_gatilho_do_define(self):
        rc, out, rel, s, p = self.rodada("origem")
        com = self.ficha(p, self.COM)
        self.assertTrue(com.startswith("- 🔒 App publicado: nota C · 2 achado(s): S13"), com)
        sem = self.ficha(p, self.SEM)
        self.assertTrue(sem.startswith("- ℹ️ Site: nota C, 2 aviso(s), não vêm desta frente"), sem)
        antigo = self.ficha(p, self.ANTIGO)
        self.assertTrue(antigo.startswith("- 🔒 App publicado"), antigo)
        self.assertIn("(o DEFINE não registra os gatilhos)", antigo)
        for linha in (com, sem, antigo):
            self.assertNotIn("🐛", linha)

    def test_at010_rodada_nova_inconclusiva_ou_desligada_nao_repete_nota_velha(self):
        rc, out, rel, s, p = self.rodada("correto")
        self.assertIn("✅ App publicado: nota A+", self.ficha(p, self.COM))
        sem = self.ficha(p, self.SEM)
        self.assertTrue(sem.startswith("- ℹ️ Site: nota A+, nenhum aviso, não vêm desta frente"), sem)
        self.escreve(p, "sdd/config.yaml", "security:\n  app_url: \"http://127.0.0.1:%d/\"\n" % porta_fechada())
        rc, out, _ = self.confere(p)
        self.assertEqual(rc, 3, out)
        self.assertIn("inconclusiva", self.ficha(p, self.COM))
        self.escreve(p, "sdd/config.yaml", "security:\n  app_url: \"\"\n")
        rc, out, _ = self.confere(p)
        self.assertEqual(rc, 64, out)
        self.assertIn("desligada: preencha security.app_url", self.ficha(p, self.COM))

    def test_at010_erro_de_uso_e_conferencia_parcial_nao_viram_aprovacao(self):
        rc, out, rel, s, p = self.rodada("correto")
        self.assertIn("✅ App publicado: nota A+", self.ficha(p, self.COM))
        ruim = self.escreve(p, "ruim.md", "# x\n\n## Itens\n\n### S01 — x\n- stack: web\n")
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", ruim, "--feature", F], p)
        self.assertEqual(rc, 64, out + err)
        self.assertIn("não rodou", self.ficha(p, self.COM))
        d = caso("correto")
        d["rotas"]["/"]["corpo"] = "<html><head>%s</head></html>" % "".join(
            '<script src="/js%d.js"></script>' % k for k in range(40))
        rc, out, rel, s, p2 = self.rodada("correto", d)
        self.assertIn("(parcial)", rel)
        linha = self.ficha(p2, self.COM)
        self.assertFalse(linha.startswith("- ✅"), linha)
        self.assertIn("(parcial)", linha)

    def test_at010_gatilho_so_vale_na_sessao_seguranca(self):
        rc, out, rel, s, p = self.rodada("origem")
        exemplo = ("| **Segurança** | 1 aplicados (S10) | x |\n\n## Exemplo\n\n- [x] (segurança) gatilhos: rota-publica\n\n"
                   "### Segurança\n\n- [x] (segurança) gatilhos: dado-de-terceiros\n")
        self.assertTrue(self.ficha(p, exemplo).startswith("- ℹ️ Site:"))

    def test_at010_gatilho_entre_crases_ou_negrito_tambem_vale(self):
        rc, out, rel, s, p = self.rodada("origem")
        crases = "### Segurança\n\n- [x] (segurança) gatilhos: `rota-publica`, **login**\n"
        self.assertTrue(self.ficha(p, crases).startswith("- 🔒 App publicado"))

    def test_at010_erro_de_argumento_tambem_regrava_o_relatorio(self):
        rc, out, rel, s, p = self.rodada("correto")
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--feature", F, "--opcao-que-nao-existe"], p)
        self.assertEqual(rc, 64, out + err)
        self.assertIn("não rodou", self.ficha(p, self.COM))

    def test_at010_ficha_de_outra_publicacao_e_erro_antes_do_ficha(self):
        rc, out, rel, s, p = self.rodada("correto")
        feito = re.search(r"commit: (\S+)", rel).group(1)
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % F, self.COM)
        base = [BASH, SCRIPT, "--catalogo", CATALOGO, "--feature", F, "--ficha", "--define", d]
        rc, out, err = self.roda(base + ["--commit", "abcdef1234"], p)
        self.assertIn("não rodou nesta publicação", out)
        rc, out, err = self.roda(base + ["--commit", feito], p)
        self.assertIn("✅ App publicado", out)
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--feature", F, "--opcao-ruim", "--ficha"], p)
        self.assertEqual(rc, 64, out + err)
        self.assertIn("resultado: SEM ACHADO", (p / "sdd/reports/evidence" / F / "APP_PUBLICADO.md").read_text(encoding="utf-8"))

    def test_at010_textos_da_release_e_da_skill(self):
        release = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        ref = (RAIZ / ".agents/skills/sdd-release/references/seguranca.md").read_text(encoding="utf-8")
        skill = (RAIZ / ".agents/skills/sdd-seguranca/SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("a linha fixa `/sdd-seguranca app <URL>`", release)
        self.assertNotIn("A ficha termina com a linha:", ref)
        self.assertIn("seguranca-app.sh", release)
        self.assertIn("seguranca-app.sh --ficha --define", ref)
        self.assertIn("nunca 🐛", ref)
        self.assertIn("nunca em `## Alertas`", ref)
        self.assertNotIn("a única parada possível é o smoke vermelho", release)
        self.assertNotIn("Uma parada só depois do OK", release)   # raio de impacto da release
        self.assertNotIn("A skill não acessa a URL por conta própria", skill)
        self.assertIn("(segurança) gatilhos:", skill)


if __name__ == "__main__":
    unittest.main()
