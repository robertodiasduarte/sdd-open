#!/usr/bin/env python3
"""segredos.py — procura chave e senha em tudo o que vai subir, sem nunca imprimir o valor.

Por que existe: o agente que procura chave lendo o diff ou `git log -p` põe o valor da chave na conversa, e de lá ele
vai para o provedor do modelo e pode voltar numa resposta ou num log (alerta W007 do Snyk, F36 S7). Aqui a busca é de
um script, e o que sai é só onde (arquivo:linha), que tipo e o valor mascarado.

USO-INICIO
  python3 -I segredos.py [--raiz DIR] [--base REF] [--catalogo ARQ] [--saida ARQ]
      olha o que vai subir: o diff dos arquivos rastreados contra a base (o ponto em que a frente saiu de REF;
      padrão origin/main), cada arquivo novo não ignorado (`??`) inteiro e cada commit da frente (<base>..HEAD).
      Sem a base, olha todos os arquivos e todo o histórico.
      --catalogo: a expressão do S11 vem do catálogo da sdd-seguranca (o seguranca-varredura.sh --segredos passa);
      sem ele, vale a cópia embutida, igual à do catálogo.
      0 NADA ACHADO · 1 NÃO LI TUDO (arquivo de texto acima de 1 MB) · 2 BLOQUEADO · 64 ERRO DE USO
  Dispensa de um falso positivo: na linha, ou na de cima, `sdd-seguranca: aceito S11 — <motivo>`.
USO-FIM

Só biblioteca padrão, Python 3.9. Não usa rede e só lê.
"""
import base64
import hashlib
import json
import os
import re
import stat
import subprocess
import sys

# A expressão do S11 do catálogo da sdd-seguranca (o arquivo CATALOGO_SEGURANCA.md dela), copiada: um teste do Open
# compara as duas, e o seguranca-varredura.sh --segredos passa o catálogo, que então manda.
S11_EMBUTIDA = (r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bsk-(?:proj-|svcacct-|admin-)?(?=[A-Za-z0-9_-]*[0-9])"
                r"[A-Za-z0-9_-]{32,}|\b[rs]k_live_[A-Za-z0-9]{16,}|\bgh[posu]_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{30,}"
                r"|\bA[KS]IA[0-9A-Z]{16}\b|\bsb_secret_[A-Za-z0-9_-]{20,}|\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]*"
                r"(?:InNlcnZpY2Vfcm9sZS|ic2VydmljZV9yb2xlI|JzZXJ2aWNlX3JvbGUi)[A-Za-z0-9_-]*\.[A-Za-z0-9_-]{10,}"
                r"""|SERVICE_ROLE[A-Z_]*['"]?\s*[:=]\s*['"]?eyJ[A-Za-z0-9_-]{10,}""")
# (prefixo público que pode aparecer, tipo em palavras), na ordem: o primeiro que casa no começo do achado
TIPOS = (
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "chave privada (PEM)"),
    (re.compile(r"sk-(?:proj-|svcacct-|admin-)?"), "chave sk- (OpenAI e parecidas)"),
    (re.compile(r"[rs]k_live_"), "chave secreta do Stripe"),
    (re.compile(r"gh[posu]_|github_pat_"), "token do GitHub"),
    (re.compile(r"A[KS]IA"), "chave de acesso da AWS"),
    (re.compile(r"sb_secret_"), "chave secreta do Supabase"),
    (re.compile(r"eyJ"), "chave service_role do Supabase"),
    (re.compile(r"""SERVICE_ROLE[A-Z_]*['"]?\s*[:=]\s*['"]?"""), "chave service_role do Supabase"),
)
CORPO_SOLTO = re.compile(r"^\s*[A-Za-z0-9+/]{40,}={0,2}\s*$")   # uma linha do corpo de uma chave PEM
CORPO_PEM = re.compile(r"^(?:\s|\\n|\\r)*[A-Za-z0-9+/=]{40,}")
# Atribuição com valor literal: o nome tem a palavra de segredo (no fim ou seguida de _sufixo), e o valor vem entre
# aspas (8+ caracteres sem espaço) ou solto (8+, com letra e número). Referência e exemplo não contam (VALOR_NAO).
ATRIB = re.compile(
    r"(?<![A-Za-z0-9_])(?P<nome>[A-Za-z0-9_.-]*?(?i:api[_-]?key|secret|password|passwd|senha|token|"
    r"private[_-]?key|access[_-]?key)(?:[_-][A-Za-z0-9]+)*)['\"]?\s*(?::=|=>|[:=])\s*"
    r"(?:\"(?P<vq>(?:\\.|[^\"\\\s]){8,})\"|'(?P<vq2>(?:\\.|[^'\\\s]){8,})'|(?P<vs>(?:\$\{[^{}\s]*\}|[^\s'\"`,;#\[\](){}<>])+))")
# referência com chaves dentro de um valor solto: sai antes de medir a parte literal. `$palavra` não sai: no meio ou no
# começo de um valor ele é parte da senha (`$enhaF0rte-2026`, `Sup3r$ecret99`; revisão 8, R1); o valor feito só de
# referências já é isento pelo VALOR_NAO
REF = re.compile(r"\$\{[^{}]*\}|\{\{[^{}]*\}\}")
VALOR_NAO = re.compile(r"(?i)^(?:(?:\$\{[^{}]*\}|\{\{[^{}]*\}\}|\$[A-Za-z_]\w*)+$|%[A-Za-z_]\w*%$|<[^<>]*>$)|process\.env|os\.environ|getenv|(?:^|[-_])(?:sua|seu|your|my)[-_]|xxx|"
                       r"changeme|exemplo|example|placeholder|dummy|redacted|\*\*\*|\.\.\.|…")
ENV_NOME = re.compile(r"^[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+$")  # NOME_DE_VARIAVEL (com _), não o valor dela
PONTILHADO = re.compile(r"^[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+$")  # self.token, config.secret
ENV_EXEMPLO = (".example", ".sample", ".template")
DISPENSA = re.compile(r"sdd-seguranca:\s*aceito\s+S11\s*(?:—|-)\s*(.*)$")
# A chave que o serviço entrega para ir ao navegador não é segredo: só vale o valor inteiro com a forma dela (F60)
PUBLICAVEL = re.compile(r"sb_publishable_[A-Za-z0-9_-]+")
JWT = re.compile(r"eyJ[A-Za-z0-9_-]+\.(eyJ[A-Za-z0-9_-]+)\.[A-Za-z0-9_-]+")
MAX_BYTES = 1024 * 1024
FIM4 = 16   # só valor com 16 ou mais caracteres mostra os 4 últimos (4 de 8 seria meia senha)


def fim(rc, palavra, seta, para=sys.stdout):
    print("RESULTADO: %s" % palavra, file=para)
    print("→ %s" % seta, file=para)
    sys.exit(rc)


def uso(msg, seta="rode com --help para ver o uso; nada foi lido nem gravado."):
    # a mensagem pode trazer caminho ou argumento com forma de chave: também passa pela máscara (revisão da release, R3)
    msg = re.compile(S11_EMBUTIDA).sub(lambda m: mascarar(m.group(0), prefixo_de(m.group(0))[0]), str(msg))
    msg = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", " ", msg)
    print("🛑 segredos: %s" % msg, file=sys.stderr)
    fim(64, "ERRO DE USO", seta, sys.stderr)


def argumentos(argv):
    if argv[:1] in (["-h"], ["--help"]):
        doc = __doc__.split("USO-INICIO\n", 1)[1].split("USO-FIM", 1)[0]
        print(doc.rstrip())
        sys.exit(0)
    op = {"--raiz": None, "--base": None, "--catalogo": None, "--saida": None}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a not in op:
            uso("opção desconhecida: %s" % a)
        if i + 1 >= len(argv) or not argv[i + 1]:
            uso("%s precisa de um valor" % a)
        op[a] = argv[i + 1]
        i += 2
    return op


def git(raiz, *a):
    try:
        r = subprocess.run(["git", "-C", raiz, "-c", "core.quotepath=off", *a], capture_output=True)
    except OSError:
        return 127, b"", b""
    return r.returncode, r.stdout, r.stderr


def s11_do_catalogo(caminho):
    """A expressão do campo `padrao` da ficha S11. Ilegível ⇒ 64: sem ela, nada seria procurado."""
    try:
        texto = open(caminho, encoding="utf-8").read()
    except (OSError, UnicodeDecodeError):
        uso("catálogo ausente ou ilegível: %s" % caminho)
    ini = re.search(r"(?m)^### S11 — ", texto)
    fim_ficha = re.search(r"(?m)^##", texto[ini.end():]) if ini else None
    ficha = texto[ini.end():ini.end() + fim_ficha.start()] if fim_ficha else (texto[ini.end():] if ini else "")
    m = re.search(r"(?m)^- padrao: re:`(.+)`$", ficha)
    if not m:
        uso("o catálogo %s não tem a ficha S11 com `padrao: re:`…``" % caminho)
    try:
        re.compile(m.group(1))
    except re.error as e:
        uso("a expressão do S11 do catálogo %s não compila (%s)" % (caminho, e))
    return m.group(1)


# ── a máscara: o único ponto por onde um valor sai ─────────────────────────
def mascarar(valor, prefixo=""):
    """O prefixo público do tipo, `…` e os 4 últimos caracteres (só com 16 ou mais depois do prefixo)."""
    resto = valor[len(prefixo):]
    return prefixo + "…" + (resto[-4:] if len(resto) >= FIM4 else "")


class Saida:
    """Toda linha passa por aqui: a máscara do S11 e a troca de cada valor visto valem para o texto inteiro (caminho,
    motivo da dispensa, nome da variável), não só para o campo do valor (LM-069)."""

    def __init__(self, rx):
        self.rx, self.vistos, self.linhas = rx, set(), []

    def visto(self, valor):
        if valor:
            self.vistos.add(valor)

    def limpa(self, texto):
        # só o cabeçalho PEM, que já sai como "-----BEGIN … PRIVATE KEY-----…", é pulado; qualquer outro valor seguido
        # de "…" é mascarado de novo (revisão 1, R1: um token no nome do arquivo seguido de "…" saía inteiro)
        texto = self.rx.sub(lambda m: m.group(0) if ("PRIVATE KEY-----" in m.group(0)
                                                     and m.string[m.end():m.end() + 1] == "…")
                            else mascarar(m.group(0), prefixo_de(m.group(0))[0]), texto)
        for v in sorted(self.vistos, key=len, reverse=True):
            if v in texto:
                texto = texto.replace(v, mascarar(v))
        return re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", " ", texto)

    def diz(self, texto, tela=True, corte=None):
        texto = self.limpa(texto)
        if corte and len(texto) > corte:   # o corte vem depois da máscara: nunca sobra pedaço de segredo (revisão 1, R3)
            texto = texto[:corte - 1] + "…"
        self.linhas.append(texto)
        if tela:
            print(texto)


def prefixo_de(achado):
    for rx, tipo in TIPOS:
        m = rx.match(achado)
        if m:
            return m.group(0), tipo
    return "", "chave secreta (S11)"


def linhas_de(dado):
    """As linhas do arquivo, ou None se é binário de verdade. Texto em UTF-16 (o PowerShell 5 grava assim) tem bytes
    nulos, mas é texto: com BOM, ou com um byte nulo a cada dois, é lido como UTF-16 (revisão D2, R4)."""
    if dado[:2] in (b"\xff\xfe", b"\xfe\xff"):   # o BOM decide, haja ou não byte nulo no começo (revisão final, R3)
        return dado.decode("utf-16", "replace").replace("\r\n", "\n").split("\n")
    if b"\0" not in dado[:8192]:
        return dado.decode("utf-8", "replace").split("\n")
    cod = None
    amostra = dado[:4096]
    pares, impares = amostra[0::2], amostra[1::2]
    if len(amostra) >= 4 and impares.count(0) >= 0.9 * len(impares) and pares.count(0) == 0:
        cod = "utf-16-le"
    elif len(amostra) >= 4 and pares.count(0) >= 0.9 * len(pares) and impares.count(0) == 0:
        cod = "utf-16-be"
    if not cod:
        return None
    return dado.decode(cod, "replace").replace("\r\n", "\n").split("\n")


def chave_publica(valor):
    """O valor inteiro é uma chave feita para o navegador: `sb_publishable_…` ou um JWT cujo papel é `anon`."""
    if PUBLICAVEL.fullmatch(valor):
        return True
    m = JWT.fullmatch(valor)
    if not m:
        return False
    corpo = m.group(1)
    try:
        dados = json.loads(base64.urlsafe_b64decode(corpo + "=" * (-len(corpo) % 4)))
    except ValueError:   # base64, UTF-8 ou JSON inválido: continua tratado como segredo
        return False
    return isinstance(dados, dict) and dados.get("role") == "anon"


# ── o que procurar numa linha ──────────────────────────────────────────────
def achados_da_linha(rx, linha, seguinte):
    """[(tipo, segredo, máscara)] da linha; `seguinte` é a linha de baixo (o corpo de uma chave PEM). O segredo é o que
    nunca pode sair: o valor, ou o corpo da chave PEM."""
    saida = []
    for m in rx.finditer(linha):
        valor = m.group(0)
        if "PRIVATE KEY-----" in valor:
            corpo = CORPO_PEM.match(linha[m.end():]) or CORPO_PEM.match((seguinte or "").strip())
            if not corpo:
                continue   # só o cabeçalho é documentação
            # o segredo é o corpo: é ele que a 2ª camada da saída procura e troca, nunca o cabeçalho
            saida.append(("chave privada (PEM)", re.sub(r"^(?:\s|\\n|\\r)*", "", corpo.group(0)), valor + "…"))
            continue
        prefixo, tipo = prefixo_de(valor)
        saida.append((tipo, valor, mascarar(valor, prefixo)))
    for m in ATRIB.finditer(linha):
        # a aspa do outro tipo dentro do valor faz parte dele (revisão 10, R3)
        nome, valor = m.group("nome"), m.group("vq") or m.group("vq2") or m.group("vs")
        # o nome pode trazer uma chave (`ghp_…_PASSWORD=`): mascarada antes do corte, que a 2ª camada da saída não
        # reconheceria pela metade (revisão 10, R1)
        nome = rx.sub(lambda c: mascarar(c.group(0), prefixo_de(c.group(0))[0]), nome)
        if VALOR_NAO.search(valor) or ENV_NOME.match(valor) or PONTILHADO.match(valor) or len(set(valor)) == 1:
            continue
        if chave_publica(valor):
            continue
        if m.group("vs"):
            # solto: a parte literal (sem as referências) decide, com 8+ caracteres, letra e número (revisão final,
            # R2); seguido de `(` ou `[` é chamada ou índice, não valor (R2@claude)
            literal = REF.sub("", valor)
            if len(literal) < 8 or not (re.search(r"[A-Za-z]", literal) and re.search(r"[0-9]", literal)):
                continue
            if linha[m.end():m.end() + 1] in ("(", "["):
                continue
        if any(valor in v or v in valor for _t, v, _m in saida):
            continue   # já contado pelo S11 (API_KEY=sk-…)
        saida.append(("atribuição de segredo (%s)" % nome[-40:], valor, "%s=%s" % (nome[-40:], mascarar(valor))))
    return saida


def parte_de_pem(mapa):
    """Alguma linha acrescentada é corpo ou cabeçalho de chave PEM: a outra parte pode estar fora das acrescentadas
    (corpo mudado sob cabeçalho antigo, revisão da release, R2; cabeçalho sobre corpo antigo, revisão final, R1)."""
    return any(CORPO_SOLTO.match(v) or ("BEGIN" in v and "PRIVATE KEY-----" in v) for v in mapa.values())


def eh_env(caminho):
    nome = caminho.rsplit("/", 1)[-1]
    return (nome == ".env" or nome.startswith(".env.")) and not nome.endswith(ENV_EXEMPLO)


def dispensa(linhas, n):
    """O motivo da dispensa na linha n ou na de cima (linhas: lista, n a partir de 1); None sem dispensa válida."""
    for k in (n, n - 1):
        if 1 <= k <= len(linhas):
            m = DISPENSA.search(linhas[k - 1])
            if m:
                motivo = re.split(r"\*/|-->", m.group(1), maxsplit=1)[0].strip()
                if len(re.sub(r"\s", "", motivo)) >= 3 and not motivo.startswith("<motivo>"):   # o exemplo da ajuda não vale
                    return motivo   # o corte é na saída, depois da máscara
    return None


# ── os três lugares ────────────────────────────────────────────────────────
def nome_do_cabecalho(ln):
    alvo = ln[4:]
    if alvo.endswith("\t"):
        alvo = alvo[:-1]
    alvo = caminho_do_git(alvo)
    return alvo[2:] if alvo.startswith("b/") else None


def caminho_do_git(texto):
    """Um caminho como o git o escreve: entre aspas, com escapes, quando tem TAB, aspas ou acento."""
    if len(texto) >= 2 and texto[0] == texto[-1] == '"':
        import codecs
        return codecs.escape_decode(texto[1:-1].encode("utf-8"))[0].decode("utf-8", "replace")
    return texto


def destino_binario(par):
    """O arquivo de destino de `<origem> and <destino>` do `Binary files … differ`. O nome pode ter " and " (revisão 11,
    R1) e vir entre aspas (revisão 10, R4): vale o corte em que o destino começa por b/ e a origem é /dev/null ou o
    mesmo arquivo com a/ (com --no-renames, o nome não muda)."""
    i = par.find(" and ")
    while i >= 0:
        origem, destino = caminho_do_git(par[:i]), caminho_do_git(par[i + 5:])
        if destino.startswith("b/") and (origem == "/dev/null" or origem == "a/" + destino[2:]):
            return destino[2:]
        i = par.find(" and ", i + 1)
    return None


HUNK = re.compile(r"^(@{2,}) (?:-\S+ )+\+(\d+)(?:,\d+)? @{2,}")


def linhas_acrescentadas(texto_diff):
    """Do `git diff`/`git log -p` (com `--cc` nos merges): {(commit, arquivo): {linha: texto}} e os arquivos que
    aparecem como destino, e os destinos que o git deu como binários. O commit vem das linhas `\\x00commit <sha>` do `--format`."""
    novas, alvos, binarios, commit, atual, cabecalho, n, pais = {}, [], [], None, None, False, 0, 1
    for ln in texto_diff.split("\n"):
        if ln.startswith("\x00commit "):
            commit, atual, cabecalho = ln[8:].strip(), None, False
            continue
        if ln.startswith(("diff --git ", "diff --cc ", "diff --combined ")):
            cabecalho, atual = True, None
            continue
        if cabecalho and ln.startswith("Binary files ") and ln.endswith(" differ"):
            alvo = destino_binario(ln[len("Binary files "):-len(" differ")])
            if alvo is not None:
                binarios.append((commit, alvo))
            continue
        if cabecalho and ln.startswith("+++ "):
            atual = nome_do_cabecalho(ln)
            if atual is not None:
                alvos.append((commit, atual))
            continue
        m = HUNK.match(ln)
        if m:
            cabecalho, pais, n = False, len(m.group(1)) - 1, int(m.group(2))
            continue
        if atual is None or cabecalho or ln.startswith("\\"):
            continue
        marca = ln[:pais]
        if "-" in marca:
            continue
        if "+" in marca:
            novas.setdefault((commit, atual), {})[n] = ln[pais:]
        n += 1
    return novas, alvos, binarios


def main(argv):
    op = argumentos(argv)
    if op["--raiz"]:
        raiz = os.path.abspath(op["--raiz"])
        if not os.path.isdir(raiz):
            uso("a pasta de --raiz não existe: %s" % op["--raiz"])
    else:
        raiz = os.getcwd()
    rc, out, _ = git(raiz, "rev-parse", "--show-toplevel")
    if rc != 0 or not out.strip():
        uso("esta pasta não está num repositório git", "rode dentro do projeto (ou passe --raiz <pasta do projeto>).")
    raiz = out.decode("utf-8", "replace").rstrip("\r\n")   # sem strip(): espaço no nome da pasta vale (revisão 2, R2); rodado de uma subpasta, olha o repositório inteiro (revisão 1, R4)
    rx = re.compile(s11_do_catalogo(op["--catalogo"]) if op["--catalogo"] else S11_EMBUTIDA)
    s = Saida(rx)

    tem_head = git(raiz, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")[0] == 0
    ref = op["--base"] or "origin/main"
    base = None
    if git(raiz, "rev-parse", "--verify", "--quiet", ref + "^{commit}")[0] == 0:
        base = ref
        if tem_head:
            rc, out, _ = git(raiz, "merge-base", ref, "HEAD")
            if rc == 0 and out.strip():
                base = out.decode().strip()

    achados, aceitos, nao_lidos, pulados = [], [], [], []
    vistos_onde = set()   # (arquivo, hash do valor) já bloqueado pelo diff, pelo arquivo novo ou por um commit
    aceitos_onde = set()  # (arquivo, hash do valor) já aceito por dispensa: não esconde outra vez sem dispensa (revisão 12, R1)

    def registra(onde, arquivo, n, linhas_do_arquivo, itens, origem):
        for tipo, valor, masc in itens:
            s.visto(valor)
            chave = (arquivo, hashlib.sha256(valor.encode("utf-8", "replace")).hexdigest())
            if origem == "historico" and chave in vistos_onde:
                continue   # já bloqueado: o mesmo valor não se repete pelo commit
            motivo = dispensa(linhas_do_arquivo, n) if linhas_do_arquivo else None
            if motivo:
                if not (origem == "historico" and chave in aceitos_onde):
                    aceitos_onde.add(chave)
                    aceitos.append("✔ aceito S11 %s:%d — %s" % (arquivo, n, motivo))
            else:
                vistos_onde.add(chave)
                achados.append("🛑 S11 %s:%d · %s · %s · %s" % (arquivo, n, tipo, masc, onde))

    def abre(rel):
        """(bytes, None) ou (None, motivo). Só arquivo regular é aberto: um atalho (o git guarda só o destino dele) e
        um FIFO ou dispositivo não travam a leitura; do atalho, lê-se o destino (revisão 1, N1). Acima de 1 MB, o começo diz se é binário (pulado)
        ou texto (não lido: a pessoa confere; revisão 1, R7)."""
        caminho = os.path.join(raiz, rel)
        try:
            st = os.lstat(caminho)
            if stat.S_ISLNK(st.st_mode):   # o git versiona o texto do destino: é ele que se lê (revisão 2, R1)
                destino = os.readlink(caminho)
                return (destino if isinstance(destino, bytes) else destino.encode("utf-8", "replace")), None
            if not stat.S_ISREG(st.st_mode):
                return None, "não é arquivo comum"
            with open(caminho, "rb") as fh:
                if st.st_size > MAX_BYTES:
                    return None, ("binário" if linhas_de(fh.read(8192)) is None else "grande")
                return fh.read(MAX_BYTES + 1), None
        except FileNotFoundError:
            # o git deu o nome em bytes fora do UTF-8 e a decodificação o trocou: não é apagado, é não lido (revisão 12, R3)
            return None, ("nome fora do UTF-8" if "\ufffd" in rel else "apagado")
        except OSError:
            return None, "ilegível"

    def anota(rel, motivo):
        if motivo in ("atalho", "binário"):
            pulados.append("· pulado %s (%s)" % (rel, motivo))
        elif motivo != "apagado":
            nao_lidos.append((rel, {"grande": "maior que 1 MB", "ilegível": "não abriu"}.get(motivo, motivo)))

    def ler_arquivo(rel):
        dado, motivo = abre(rel)
        if dado is None:
            anota(rel, motivo)
            return None
        linhas = linhas_de(dado)
        if linhas is None:
            pulados.append("· pulado %s (binário)" % rel)
        return linhas

    def ler_quieto(rel):
        """Só para achar a dispensa na linha de cima: não conta como "não li"."""
        dado, _ = abre(rel)
        return linhas_de(dado) if dado is not None else None

    def ler_indice(rel):
        """O arquivo como está no índice: é dele a dispensa de um achado do `--cached` (revisão 1, R5)."""
        rc, dado, _ = git(raiz, "show", ":" + rel)
        return linhas_de(dado) if rc == 0 and len(dado) <= MAX_BYTES else None

    def varre_binario(rel, dado, onde, origem, ja=None):
        """Arquivo que o git deu como binário: se é texto em UTF-16, lê inteiro; binário de verdade só vai para a
        lista de pulados. `dado` None lê da árvore de trabalho."""
        if dado is None:
            dado, motivo = abre(rel)
            if dado is None:
                anota(rel, motivo)   # apagado da árvore: o índice ou o commit é quem tem o conteúdo
                return
        elif len(dado) > MAX_BYTES:
            anota(rel, "binário" if linhas_de(dado[:8192]) is None else "grande")
            return
        linhas = linhas_de(dado)
        if linhas is None:
            pulados.append("· pulado %s (binário)" % rel)
            return
        for n, ln in enumerate(linhas, 1):
            itens = achados_da_linha(rx, ln, linhas[n] if n < len(linhas) else "")
            if itens:
                registra(onde, rel, n, linhas, itens, origem)

    def pem_do_arquivo(mapa, linhas, rel, onde, origem):
        """Uma linha acrescentada com forma de corpo ou de cabeçalho de chave PEM: a outra parte pode estar fora do diff. Procura a chave
        PEM no arquivo inteiro (revisão da release, R2). Com o cabeçalho também no diff, o achado é o mesmo da detecção
        principal: a saída o junta e a dispensa vale igual (revisão 6, R1)."""
        if not linhas:   # o rodapé END entre as acrescentadas não basta para desistir (revisão 5, R1)
            return
        if not parte_de_pem(mapa):
            return
        for n, ln in enumerate(linhas, 1):
            if "PRIVATE KEY-----" in ln:
                itens = [i for i in achados_da_linha(rx, ln, linhas[n] if n < len(linhas) else "")
                         if i[0] == "chave privada (PEM)"]
                if itens:
                    registra(onde, rel, n, linhas, itens, origem)

    def varre_inteiro(rel, onde):
        if eh_env(rel):
            achados.append("🛑 S11 %s · arquivo .env · (valor não mostrado) · %s" % (rel, onde))
            return
        linhas = ler_arquivo(rel)
        for n, ln in enumerate(linhas or [], 1):
            itens = achados_da_linha(rx, ln, linhas[n] if n < len(linhas) else "")
            if itens:
                registra(onde, rel, n, linhas, itens, "arquivo")

    # 1) arquivos novos (`??`) inteiros
    rc, out, err = git(raiz, "ls-files", "--others", "--exclude-standard", "-z")
    if rc != 0:
        uso("o git não listou os arquivos novos (%s)" % err.decode("utf-8", "replace").strip()[:200])
    novos = sorted(p for p in out.decode("utf-8", "replace").split("\0") if p)
    for rel in novos:
        varre_inteiro(rel, "arquivo novo")

    # 2) o diff dos rastreados contra a base (sem base: todos os rastreados, inteiros)
    n_diff = 0
    # a árvore de trabalho e o índice contra a base: o commit leva o índice, que pode ter a chave que o arquivo
    # já não tem (git add e depois apagou; revisão D2, R2). Sem base, o índice contra o HEAD (revisão 1, R6); a árvore
    # vai inteira logo abaixo.
    comparacoes = [([], base), (["--cached"], base)] if base else ([(["--cached"], "HEAD")] if tem_head else [])
    env_diff, todos, vistos_diff = set(), set(), set()
    if comparacoes:
        for extra, contra in comparacoes:
            # --no-textconv: um `diff=<driver>` do repositório não troca a linha pelo que o conversor devolve (revisão 10, R2)
            rc, out, err = git(raiz, "diff", "--no-color", "--no-ext-diff", "--no-textconv", "-U0", "--no-renames",
                               "--relative", "--src-prefix=a/", "--dst-prefix=b/", *extra, contra, "--")
            if rc != 0:
                uso("o git não comparou com %s (%s)" % (ref, err.decode("utf-8", "replace").strip()[:200]))
            novas, alvos, binarios = linhas_acrescentadas(out.decode("utf-8", "replace"))
            todos.update(rel for _c, rel in alvos + binarios)
            for _c, rel in alvos + binarios:
                if eh_env(rel) and rel not in env_diff:
                    env_diff.add(rel)
                    achados.append("🛑 S11 %s · arquivo .env · (valor não mostrado) · no diff" % rel)
            for (_c, rel), mapa in sorted(novas.items()):
                if eh_env(rel):
                    continue
                linhas = ler_indice(rel) if extra else ler_quieto(rel)
                for n in sorted(mapa):
                    itens = achados_da_linha(rx, mapa[n], mapa.get(n + 1, ""))
                    if itens:   # a dispensa é a do lado lido (árvore ou índice); a saída tira a linha repetida
                        registra("no diff", rel, n, linhas, itens, "diff")
                pem_do_arquivo(mapa, linhas, rel, "no diff", "diff")
            for _c, rel in binarios:
                if eh_env(rel):
                    continue
                if extra:
                    rc, dado, _ = git(raiz, "show", ":" + rel)
                    if rc != 0:
                        continue
                    varre_binario(rel, dado, "no diff", "diff", vistos_diff)
                else:
                    varre_binario(rel, None, "no diff", "diff", vistos_diff)
        n_diff = len(todos)
    if not base:
        rc, out, _ = git(raiz, "ls-files", "-z")
        rastreados = sorted(p for p in out.decode("utf-8", "replace").split("\0") if p)
        n_diff = len(rastreados)
        for rel in rastreados:
            if eh_env(rel):
                achados.append("🛑 S11 %s · arquivo .env · (valor não mostrado) · no repositório" % rel)
                env_diff.add(rel)
                continue
            varre_binario(rel, None, "no repositório", "arquivo", vistos_diff)
            if not tem_head:   # sem nenhum commit, tudo o que está no índice vai no primeiro
                rc, dado, _ = git(raiz, "show", ":" + rel)
                if rc == 0:
                    varre_binario(rel, dado, "no índice", "diff", vistos_diff)

    # 3) cada commit da frente (a chave que entrou e saiu some do diff, mas o push leva os dois commits)
    n_commits = 0
    if tem_head:
        faixa = ["%s..HEAD" % base] if base else ["HEAD"]
        rc, out, _ = git(raiz, "rev-list", "--count", *faixa)
        n_commits = int(out.strip() or 0) if rc == 0 else 0
        rc, out, err = git(raiz, "log", "--no-color", "--no-ext-diff", "--no-textconv", "-p", "--cc", "-U0",
                           "--no-renames", "--relative", "--src-prefix=a/", "--dst-prefix=b/", "--format=%x00commit %H",
                           *faixa, "--")
        if rc != 0:
            uso("o git não leu os commits da frente (%s)" % err.decode("utf-8", "replace").strip()[:200])
        novas, alvos, binarios = linhas_acrescentadas(out.decode("utf-8", "replace"))
        for commit, rel in binarios:
            if eh_env(rel):
                alvos.append((commit, rel))
                continue
            rc, conteudo, _ = git(raiz, "show", "%s:%s" % (commit, rel))
            if rc == 0:
                varre_binario(rel, conteudo, "no commit %s" % commit[:7], "historico")
        env_vistos = set(env_diff)
        for commit, rel in alvos:
            if eh_env(rel) and rel not in env_vistos:
                env_vistos.add(rel)
                achados.append("🛑 S11 %s · arquivo .env · (valor não mostrado) · no commit %s" % (rel, commit[:7]))
        arquivo_no_commit = {}
        for (commit, rel), mapa in novas.items():
            if eh_env(rel):
                continue
            for n in sorted(mapa):
                itens = achados_da_linha(rx, mapa[n], mapa.get(n + 1, ""))
                if not itens:
                    continue
                if (commit, rel) not in arquivo_no_commit:
                    rc, conteudo, _ = git(raiz, "show", "%s:%s" % (commit, rel))
                    arquivo_no_commit[(commit, rel)] = (conteudo.decode("utf-8", "replace").split("\n")
                                                        if rc == 0 else None)
                registra("no commit %s" % commit[:7], rel, n, arquivo_no_commit[(commit, rel)], itens, "historico")
            if parte_de_pem(mapa):
                if (commit, rel) not in arquivo_no_commit:
                    rc, conteudo, _ = git(raiz, "show", "%s:%s" % (commit, rel))
                    arquivo_no_commit[(commit, rel)] = (conteudo.decode("utf-8", "replace").split("\n")
                                                        if rc == 0 else None)
                pem_do_arquivo(mapa, arquivo_no_commit[(commit, rel)], rel, "no commit %s" % commit[:7], "historico")

    # a saída: tudo pela Saida, que mascara de novo o texto inteiro
    achados[:] = list(dict.fromkeys(achados))   # o mesmo achado da árvore e do índice sai uma vez
    aceitos[:] = list(dict.fromkeys(aceitos))
    s.diz("▶ segredos — base: %s · olhei: %d arquivo(s) no diff, %d arquivo(s) novo(s), %d commit(s) da frente"
          % ("%s (%s)" % (ref, base[:7]) if base else "%s não existe: todos os arquivos e todo o histórico" % ref,
             n_diff, len(novos), n_commits))
    for linha in achados:
        s.diz(linha)
    for linha in aceitos:
        s.diz(linha, corte=240)
    nao_lidos[:] = list(dict.fromkeys(nao_lidos))
    pulados[:] = list(dict.fromkeys(pulados))
    for rel, motivo in nao_lidos:
        s.diz("⚠️ não li %s (%s): a pessoa confere este arquivo" % (rel, motivo))
    for linha in pulados:
        s.diz(linha, tela=False)

    if achados:
        rc, palavra, seta = 2, "BLOQUEADO", (
            "não abra, não copie e não mostre o valor: diga à pessoa só o arquivo:linha e o tipo. Achado num commit "
            "já está no histórico: pare, porque reescrever histórico é decisão da pessoa; se já foi enviado, a chave "
            "vazou: troque-a pelo roteiro .agents/skills/sdd-seguranca/references/TROCA_DE_CHAVE.md. Falso positivo: `sdd-seguranca: aceito S11 — <motivo>` "
            "na linha.")
    elif nao_lidos:
        rc, palavra, seta = 1, "NÃO LI TUDO", ("a pessoa confere os arquivos acima (o agente não os abre atrás de "
                                               "chave); depois, rode de novo.")
    else:
        rc, palavra, seta = 0, "NADA ACHADO", "siga; nenhum valor de chave foi impresso."
    s.linhas.append("RESULTADO: %s" % palavra)
    if op["--saida"]:
        try:
            d = os.path.dirname(os.path.abspath(op["--saida"]))
            os.makedirs(d, exist_ok=True)
            with open(op["--saida"], "w", encoding="utf-8", newline="\n") as fh:
                fh.write("\n".join(s.linhas) + "\n")
        except OSError as e:
            print(s.limpa("⚠️ não deu para gravar --saida %s (%s)" % (op["--saida"], e)))   # revisão 1, R2
    fim(rc, palavra, seta)


if __name__ == "__main__":
    # UTF-8 e "\n" também no Windows (LM-014, LM-015; F16W2)
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    main(sys.argv[1:])
