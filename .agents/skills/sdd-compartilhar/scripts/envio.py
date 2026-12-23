"""envio.py — a conversa com a biblioteca, pelo contrato v1, com a permissão só na memória deste processo.

Regras (DESIGN, Decisions 5 a 7): redirecionamento é erro, nunca é seguido; a permissão só vai nos 3 passos que a
pedem; o texto do servidor não é impresso (a frase vem do contrato local); só se repete o que não duplica nada.
Só biblioteca padrão, Python 3.9.
"""
import base64
import datetime
import http.client
import json
import os
import re
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

from recorte import visivel

TEMPO_LIMITE = 30
FOLGA = 5   # segundos que uma consulta já feita pode passar da espera pedida
MAX_RESPOSTA = 1024 * 1024
ESPERAS = (1, 3)
INTERVALO = 5
RELOGIO = 0.05   # folga somada ao intervalo: o relógio do Windows anda em saltos de 16 ms, e a consulta sairia cedo
COM_PERMISSAO = ("criar-rascunho", "registrar", "publicar")
SEM_REPETIR = ("criar-rascunho", "publicar")   # a queda depois de enviar pode ter valido
CODIGO = re.compile(r"^[a-z_]{1,60}\Z")
FORMA_CODIGO_TERMINAL = re.compile(r"^bsdt_[A-Za-z0-9_-]{16,200}\Z")
FORMA_PERMISSAO = re.compile(r"^bsdd_[A-Za-z0-9_-]{16,400}\Z")
FORMA_CODIGO_CURTO = re.compile(r"^[A-Z0-9]{2,8}(?:-[A-Z0-9]{2,8}){0,3}\Z")
TIPOS_ACHADOS = {
    "cpf": "CPF", "cnpj": "CNPJ", "caractere_invisivel": "caractere invisível", "senha_ou_chave": "senha ou chave",
    "url_com_senha": "endereço com senha", "chave_privada": "chave privada",
}
LOCAIS = ("127.0.0.1", "localhost")


class Recusa(Exception):
    """O servidor disse não: nada foi publicado."""

    def __init__(self, passo, codigo, corpo=None):
        super().__init__(passo)
        self.passo, self.codigo, self.corpo = passo, codigo, corpo if isinstance(corpo, dict) else {}


class Indisponivel(Exception):
    """Sem resposta útil, e nada foi publicado. args: (motivo em palavras,)."""


class NaoSeSabe(Exception):
    """A resposta de `publicar` se perdeu: pode ter publicado."""


class SemDesvio(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # sem desvio


def endereco_valido(bruto):
    """O endereço sem a barra do fim, ou None: https, ou http só na própria máquina; sem usuário, consulta nem âncora."""
    texto = (bruto or "").strip()
    if not texto or not texto.isascii() or re.search(r"[\s\x00-\x1f\x7f\\<>\"'`]", texto):
        return None
    try:
        u = urllib.parse.urlsplit(texto)
        host, _porta = u.hostname, u.port
    except ValueError:
        return None
    if not host or u.username is not None or u.password is not None or "?" in texto or "#" in texto:
        return None
    if u.scheme != "https" and not (u.scheme == "http" and host in LOCAIS):
        return None
    return texto.rstrip("/")


def local(endereco):
    return urllib.parse.urlsplit(endereco).hostname in LOCAIS


def link_valido(url):
    """O link da página como texto seguro de mostrar, ou None."""
    if not isinstance(url, str) or len(url) > 500 or not url.isascii() or re.search(r"[\s\x00-\x1f\x7f\\<>\"'`]", url):
        return None
    try:
        u = urllib.parse.urlsplit(url)
        host, _porta = u.hostname, u.port
    except ValueError:
        return None
    if not host or u.username is not None or u.password is not None:
        return None
    return url if u.scheme == "https" or (u.scheme == "http" and host in LOCAIS) else None


def daqui_a(quando):
    """'daqui a N minutos' de uma data ISO do servidor, ou '' se ela não se lê como data."""
    if not isinstance(quando, str) or not re.match(r"^\d{4}-\d\d-\d\dT[\d:.]{5,16}(?:Z|[+-]\d\d:?\d\d)$", quando):
        return ""
    bruto = re.sub(r"\.\d+", "", quando).replace("Z", "+00:00")
    bruto = re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", bruto)
    try:
        falta = (datetime.datetime.fromisoformat(bruto) - datetime.datetime.now(datetime.timezone.utc)).total_seconds()
    except ValueError:
        return ""
    minutos = max(1, int(falta // 60) + 1)
    if minutos < 90:
        return "daqui a %d minuto%s" % (minutos, "" if minutos == 1 else "s")
    return "daqui a %d horas" % round(minutos / 60)


class Contrato:
    def __init__(self, pasta):
        with open(os.path.join(pasta, "contrato.v1.json"), encoding="utf-8") as f:
            self.dados = json.load(f)
        with open(os.path.join(pasta, "consertos.json"), encoding="utf-8") as f:
            self.consertos = json.load(f)
        self.passos = {p["passo"]: p for p in self.dados["passos"]}

    def conhece(self, passo, codigo):
        return isinstance(codigo, str) and CODIGO.match(codigo) is not None and (
            codigo in self.passos[passo]["respostas"] or codigo in self.dados["erros_gerais"]["respostas"])

    def nada_mudou(self, passo, codigo):
        """O contrato só garante isso no código que ele mesmo põe em 503; outro código com status 503 não prova nada."""
        if not self.conhece(passo, codigo):
            return False
        r = self.passos[passo]["respostas"].get(codigo) or self.dados["erros_gerais"]["respostas"][codigo]
        return r.get("status") == 503

    def frase(self, passo, codigo):
        if not self.conhece(passo, codigo):
            return "A biblioteca recusou por um motivo que esta versão da skill não conhece."
        r = self.passos[passo]["respostas"].get(codigo) or self.dados["erros_gerais"]["respostas"][codigo]
        # "rode o comando" e nome de campo são para quem está no terminal; quem lê aqui conversa com o agente, e o
        # conserto diz o que pedir
        frases = [f for f in re.split(r"(?<=[.!?])\s+", r["mensagem"]) if not re.search(r"(?i)\b(?:rode|chame)\b|\w_\w", f)]
        return " ".join(frases) or "A biblioteca não aceitou o pedido desta versão da skill."

    def conserto(self, passo, codigo):
        if not self.conhece(passo, codigo):
            return self.consertos["desconhecido"]
        return self.consertos.get(passo, {}).get(codigo) or self.consertos["geral"].get(codigo) or ""


def com_prazo(funcao, prazo):
    """O resultado de `funcao`, ou TimeoutError: o tempo do soquete vale por pedaço, e um servidor que pinga bytes, no corpo ou
    no cabeçalho, prenderia o comando. A espera é em fatias para o Ctrl-C valer também no Windows."""
    saida = []

    def roda():
        try:
            saida.append((True, funcao()))
        except BaseException as e:   # sobe em quem espera
            saida.append((False, e))
    linha = threading.Thread(target=roda, daemon=True)
    fim = time.monotonic() + prazo
    linha.start()
    while linha.is_alive():
        falta = fim - time.monotonic()
        if falta <= 0:
            raise TimeoutError("resposta lenta demais")
        linha.join(min(falta, 0.2))
    certo, valor = saida[0]
    if not certo:
        raise valor
    return valor


class Biblioteca:
    def __init__(self, contrato, endereco, versao, dormir=time.sleep, minimo=INTERVALO):
        self.contrato, self.endereco, self.versao, self.dormir = contrato, endereco, versao, dormir
        self.minimo = self.piso = minimo   # segundos entre duas consultas: o piso sobe com o que o servidor pede
        partes = [SemDesvio()]
        if local(endereco):
            partes.append(urllib.request.ProxyHandler({}))
        self.abridor = urllib.request.build_opener(*partes)

    def _uma_vez(self, passo, corpo, permissao, prazo=TEMPO_LIMITE):
        """(status, corpo JSON ou None). OSError e afins sobem para quem decide se repete."""
        p = self.contrato.passos[passo]
        cabecalhos = {"Content-Type": "application/json", "Accept": "application/json",
                      "User-Agent": "sdd-compartilhar/" + self.versao}
        if passo in COM_PERMISSAO:
            cabecalhos["Authorization"] = "Bearer " + permissao
        pedido = urllib.request.Request(self.endereco + self.contrato.dados["enderecos"][p["endereco"]],
                                        data=json.dumps(corpo, ensure_ascii=False).encode("utf-8"),
                                        headers=cabecalhos, method=p["metodo"])

        def troca():
            try:
                with self.abridor.open(pedido, timeout=prazo) as r:
                    return r.status, r.read(MAX_RESPOSTA)
            except urllib.error.HTTPError as e:
                with e:
                    return e.code, e.read(MAX_RESPOSTA)
        status, bruto = com_prazo(troca, prazo)
        try:
            dados = json.loads(bruto.decode("utf-8"))
        except (UnicodeDecodeError, ValueError, RecursionError):
            dados = None
        return status, dados if isinstance(dados, dict) else None

    def pedir(self, passo, corpo, permissao=None, piso=0, limite=None):
        """O corpo da resposta 200, ou Recusa, Indisponivel ou NaoSeSabe. Até 3 tentativas do que não duplica;
        entre elas, ao menos `piso` segundos. Só `consultar` passa `limite`: a repetição que não cabe na espera pedida
        vira "aguardando"."""
        # o prazo cobre a subida: um arquivo de 1 MB em internet lenta (10 KB/s) ainda cabe
        total = TEMPO_LIMITE + len(corpo.get("conteudo_base64", "")) // 10240
        for tentativa in range(len(ESPERAS) + 1):
            ultima = tentativa == len(ESPERAS)
            try:
                # a consulta acaba com a espera pedida, mais uma folga: cortar cedo perderia a permissão, que vem uma vez só
                prazo = total if limite is None else min(TEMPO_LIMITE, max(FOLGA, limite - time.monotonic()))
                status, dados = self._uma_vez(passo, corpo, permissao, prazo)
            except (OSError, http.client.HTTPException) as e:
                causa = getattr(e, "reason", e)
                if isinstance(causa, ssl.SSLCertVerificationError):
                    raise Indisponivel("o certificado de segurança do endereço não foi confirmado; não continuei")
                if isinstance(causa, (ConnectionRefusedError, socket.gaierror)):   # nem chegou a abrir: repetir é seguro
                    if ultima:
                        raise Indisponivel("não consegui falar com a biblioteca")
                else:
                    self._perdida(passo, ultima, "a biblioteca não respondeu")
                pausa = max(ESPERAS[tentativa], piso + RELOGIO)
                if limite is not None and time.monotonic() + pausa > limite:
                    return {"situacao": "aguardando"}
                self.dormir(pausa)
                continue
            codigo = (dados or {}).get("error")
            if status == 200:
                if dados is None and passo == "publicar":
                    raise NaoSeSabe()
                if dados is None:
                    raise Indisponivel("a biblioteca respondeu algo que não entendi")
                if "error" in dados and passo != "publicar":   # 200 com erro não é sucesso
                    raise Indisponivel("a biblioteca respondeu algo que não entendi")
                return dados
            if status >= 500 or status == 408:   # inclui os 52x de quem fica na frente do servidor: ele pode ter concluído
                conhecido = self.contrato.conhece(passo, codigo)
                if status == 503 and self.contrato.nada_mudou(passo, codigo):   # o contrato diz: nada mudou
                    if ultima:
                        raise Recusa(passo, codigo, dados)
                elif conhecido and passo != "publicar" and (ultima or passo == "criar-rascunho"):
                    raise Recusa(passo, codigo, dados)
                else:
                    self._perdida(passo, ultima, "a biblioteca está fora do ar")
                pausa = max(ESPERAS[tentativa], piso + RELOGIO)
                if limite is not None and time.monotonic() + pausa > limite:
                    return {"situacao": "aguardando"}
                self.dormir(pausa)
                continue
            if passo == "publicar" and not 400 <= status < 500:   # só um "não" claro prova que nada saiu
                raise NaoSeSabe()
            raise Recusa(passo, codigo, dados)
        raise Indisponivel("a biblioteca não respondeu")

    @staticmethod
    def _perdida(passo, ultima, motivo):
        """A resposta não veio: para no passo que não se repete e na última tentativa; senão, volta para repetir."""
        if passo in SEM_REPETIR:
            raise NaoSeSabe() if passo == "publicar" else Indisponivel("a resposta da biblioteca se perdeu no meio do caminho")
        if ultima:
            raise Indisponivel(motivo)

    # ── os passos ───────────────────────────────────────────────────────────────────────────────────────────────
    def abrir(self, agente):
        r = self.pedir("abrir", {"acao": "abrir", "agente": agente})
        url, curto, codigo = link_valido(r.get("url")), r.get("codigo_curto"), r.get("codigo_terminal")
        # o link é sempre a página de autorização do contrato: outro caminho não é mostrado
        if not url or self.contrato.dados["enderecos"]["pagina"] not in urllib.parse.urlsplit(url).path or not isinstance(curto, str) or not FORMA_CODIGO_CURTO.match(curto) \
                or not isinstance(codigo, str) or not FORMA_CODIGO_TERMINAL.match(codigo):
            raise Indisponivel("a biblioteca respondeu algo que não entendi")
        return url, curto, codigo, self.intervalo(r)

    def intervalo(self, r):
        """O que o servidor pediu, nunca menos que o mínimo; acima de 10 minutos o pedido já venceu."""
        v = r.get("intervalo_s")
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            self.piso = max(self.minimo, min(v, 600))
        return self.piso

    def consultar(self, codigo_terminal, limite=None):
        """A permissão, ou None se a pessoa ainda não decidiu; o intervalo a esperar fica em `piso`."""
        try:
            r = self.pedir("consultar", {"acao": "consultar", "codigo_terminal": codigo_terminal}, piso=self.piso,
                           limite=limite)
        except Recusa as e:
            if e.codigo == "consulta_cedo":
                return None
            raise
        if r.get("situacao") == "aguardando":
            self.intervalo(r)
            return None
        permissao = r.get("permissao")
        if r.get("situacao") != "autorizado" or not isinstance(permissao, str) or not FORMA_PERMISSAO.match(permissao):
            raise Indisponivel("a biblioteca respondeu algo que não entendi")
        return permissao

    def criar(self, permissao, plano):
        corpo = {"acao": "criar-rascunho", "tipo": plano["tipo"], "titulo": plano["titulo"], "categoria_slug": plano["categoria"]}
        if plano["descricao"]:
            corpo["descricao_curta"] = plano["descricao"]
        rid = self.pedir("criar-rascunho", corpo, permissao).get("id")
        if not isinstance(rid, str) or not re.match(r"^[A-Za-z0-9_-]{1,80}\Z", rid):
            raise Indisponivel("a biblioteca respondeu algo que não entendi")
        return rid

    def registrar(self, permissao, rid, nome, dado):
        r = self.pedir("registrar", {"acao": "registrar", "artefato_id": rid, "nome_arquivo": nome,
                                 "conteudo_base64": base64.b64encode(dado).decode("ascii")}, permissao)
        if "arquivo" not in r:
            raise Indisponivel("a biblioteca não confirmou o arquivo %s" % visivel(nome))

    def publicar(self, permissao, rid):
        if self.pedir("publicar", {"acao": "publicar", "artefato_id": rid}, permissao).get("ok") is not True:
            raise NaoSeSabe()


def explicar(contrato, recusa, enviados, arquivo_atual=None):
    """As linhas que a pessoa lê. Do corpo só saem: nome que está em `enviados`, tipo da lista fechada, número e data."""
    linhas = ["🛑 " + contrato.frase(recusa.passo, recusa.codigo)]
    achados = recusa.corpo.get("arquivos")
    citou = False
    for a in achados[:50] if isinstance(achados, list) else []:
        if not isinstance(a, dict) or a.get("arquivo") not in enviados:
            continue
        tipos = a.get("tipos") if isinstance(a.get("tipos"), list) else []
        nomes = sorted({TIPOS_ACHADOS.get(t, "senha ou chave") for t in tipos if isinstance(t, str)})
        linhas.append("   %s: %s" % (visivel(a["arquivo"]), ", ".join(nomes) or "dado que não pode ser publicado"))
        citou = True
    if arquivo_atual and not citou:
        linhas.append("   arquivo: " + visivel(arquivo_atual))
    maximo = recusa.corpo.get("max")
    if isinstance(maximo, int) and not isinstance(maximo, bool) and 0 < maximo < 10 ** 9 and recusa.codigo in (
            "limite_diario", "limite_arquivos_atingido"):
        linhas.append("   limite: %d" % maximo)
    prazo = daqui_a(recusa.corpo.get("proximo_em"))
    if prazo:
        linhas.append("   dá para tentar de novo %s" % prazo)
    linhas.append("   Como corrigir: " + contrato.conserto(recusa.passo, recusa.codigo))
    return linhas
