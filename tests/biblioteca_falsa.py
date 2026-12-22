"""Servidor falso da biblioteca, em 127.0.0.1, montado a partir do contrato v1 que vem na skill (F80).

Não é a biblioteca: responde com o status e os campos que o contrato lista, confere o que o contrato pede do terminal
(login só nos 3 passos que o usam, intervalo entre consultas) e guarda cada pedido para o teste olhar. Os segredos dele são
inventados a cada servidor. Nenhum teste fala com um servidor de verdade.
"""
from __future__ import annotations

import base64
import datetime
import json
import secrets
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

CONTRATO = Path(__file__).resolve().parents[1] / ".agents/skills/sdd-compartilhar/references/contrato.v1.json"
DO_TERMINAL = ("abrir", "consultar", "criar-rascunho", "registrar", "publicar")
COM_LOGIN = ("criar-rascunho", "registrar", "publicar")
QUEDA = "<a conexão cai sem resposta>"


class Crua:
    """Uma resposta fora do contrato: status, corpo e cabeçalhos como o teste quiser."""

    def __init__(self, status: int, corpo=b"", cabecalhos=()):
        self.status, self.cabecalhos = status, list(cabecalhos)
        self.corpo = corpo if isinstance(corpo, bytes) else json.dumps(corpo, ensure_ascii=False).encode("utf-8")


class BibliotecaFalsa:
    """`roteiro[passo]` é a fila do que responder: um código do contrato, (código, campos), QUEDA ou Crua. Fila vazia
    responde o normal. `esperas` é quantas consultas respondem "aguardando" antes de "autorizado"."""

    def __init__(self, intervalo: float = 0.05):
        self.contrato = json.loads(CONTRATO.read_text(encoding="utf-8"))
        self.passos = {p["passo"]: p for p in self.contrato["passos"]}
        self.intervalo, self.esperas = intervalo, 0
        self.pedidos: list[dict] = []
        self.roteiro: dict[str, list] = {}
        self.arquivos: dict[str, bytes] = {}
        self.publicados: list[str] = []
        self.cedo = 0                      # consultas feitas antes do intervalo pedido
        self.ultima = None
        self.ao_receber = None             # chamada com o passo, antes de responder
        self.codigo_terminal = "bsdt_" + secrets.token_urlsafe(32)
        self.permissao = "bsdd_" + secrets.token_urlsafe(32)
        self.curto = "ABCD-2345"
        dono = self

        class Atende(BaseHTTPRequestHandler):
            def log_message(self, *_a):
                pass

            def do_POST(self):
                corpo = self.rfile.read(int(self.headers.get("Content-Length") or 0))
                dono.atender(self, corpo)

            def do_GET(self):   # só chega aqui quem seguiu um redirecionamento
                dono.atender(self, b"")

        self.http = ThreadingHTTPServer(("127.0.0.1", 0), Atende)
        self.http.daemon_threads = True
        self.url = "http://127.0.0.1:%d" % self.http.server_address[1]
        self.fio = threading.Thread(target=self.http.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        self.fio.start()

    def fechar(self):
        self.http.shutdown()
        self.http.server_close()
        self.fio.join(5)

    def passos_pedidos(self) -> list[str]:
        return [p["passo"] for p in self.pedidos]

    # ── respostas ──────────────────────────────────────────────────────────────────────────────────────────────
    def do_contrato(self, passo: str, codigo: str, campos: dict | None = None) -> Crua:
        r = self.passos[passo]["respostas"].get(codigo) or self.contrato["erros_gerais"]["respostas"][codigo]
        daqui_a_pouco = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=7)).isoformat()
        valores = {"error": codigo, "mensagem": r["mensagem"], "proximo_em": daqui_a_pouco, "max": 10, "min": 3,
                   "campos": ["titulo"], "arquivos": [], "tipo": "kb_sdd", "permitidas": ["md"]}
        valores.update(campos or {})
        corpo = {c: valores[c] for c in r["campos"] if c in valores}
        faltam = [c for c in r["campos"] if c not in corpo]
        if faltam:
            raise AssertionError("o servidor falso não sabe preencher %s em %s/%s" % (faltam, passo, codigo))
        return Crua(r["status"], corpo)

    def normal(self, passo: str, corpo: dict) -> Crua:
        iso = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=10)).isoformat()
        if passo == "abrir":
            return self.do_contrato(passo, "ok", {
                "codigo_curto": self.curto, "codigo_terminal": self.codigo_terminal, "expira_em": iso,
                "url": self.url + self.contrato["enderecos"]["pagina"] + "?c=" + self.curto, "intervalo_s": self.intervalo})
        if passo == "consultar":
            if corpo.get("codigo_terminal") != self.codigo_terminal:
                return self.do_contrato(passo, "pedido_inexistente")
            if self.esperas > 0:
                self.esperas -= 1
                return self.do_contrato(passo, "aguardando", {"situacao": "aguardando", "intervalo_s": self.intervalo})
            return self.do_contrato(passo, "autorizado", {"situacao": "autorizado", "permissao": self.permissao,
                                                          "vence_em": iso, "autor": "Pessoa de Teste"})
        if passo == "criar-rascunho":
            return self.do_contrato(passo, "ok", {"id": "rascunho-1", "slug": "item", "visibilidade": "alunos"})
        if passo == "registrar":
            self.arquivos[corpo["nome_arquivo"]] = base64.b64decode(corpo["conteudo_base64"], validate=True)
            return self.do_contrato(passo, "ok", {"arquivo": corpo["nome_arquivo"], "envio": 1, "max": 40})
        self.publicados.append(corpo["artefato_id"])
        return self.do_contrato(passo, "ok", {"ok": True, "publicado_em": iso, "versao_atual": 1})

    def atender(self, conexao, bruto: bytes) -> None:
        agora = time.monotonic()
        try:
            corpo = json.loads(bruto.decode("utf-8")) if bruto else {}
        except ValueError:
            corpo = {}
        passo = corpo.get("acao", "?")
        login = conexao.headers.get("Authorization")
        self.pedidos.append({"passo": passo, "caminho": conexao.path, "corpo": corpo, "login": login, "hora": agora,
                             "cabecalhos": dict(conexao.headers.items())})
        if self.ao_receber:
            self.ao_receber(passo)
        if passo not in DO_TERMINAL:
            r = Crua(404, {"error": "fora_do_contrato"})
        else:
            p = self.passos[passo]
            if passo == "consultar":
                # 5 ms de folga: o relógio daqui e o de quem chama não são lidos no mesmo instante
                if self.ultima is not None and agora - self.ultima < self.intervalo - 0.005:
                    self.cedo += 1
                self.ultima = agora
            fila = self.roteiro.get(passo) or []
            if conexao.path != self.contrato["enderecos"][p["endereco"]] or conexao.command != p["metodo"]:
                r = Crua(404, {"error": "fora_do_contrato"})
            elif p["sem_login"] and login:
                r = Crua(400, {"error": "sessao_nao_aceita", "mensagem": "x"})
            elif not p["sem_login"] and login != "Bearer " + self.permissao:
                r = self.do_contrato(passo, "unauthorized")
            elif fila:
                r = fila.pop(0)
                if isinstance(r, str) and r != QUEDA:
                    r = self.normal(passo, corpo) if r == "ok" else self.do_contrato(passo, r)
                elif isinstance(r, tuple):
                    r = self.do_contrato(passo, *r)
            else:
                r = self.normal(passo, corpo)
        if r == QUEDA:
            conexao.close_connection = True
            return
        try:
            conexao.send_response(r.status)
            conexao.send_header("Content-Type", "application/json")
            conexao.send_header("Content-Length", str(len(r.corpo)))
            for k, v in r.cabecalhos:
                conexao.send_header(k, v)
            conexao.end_headers()
            conexao.wfile.write(r.corpo)
        except OSError:
            pass   # quem chamou já foi embora (o teste da interrupção)
