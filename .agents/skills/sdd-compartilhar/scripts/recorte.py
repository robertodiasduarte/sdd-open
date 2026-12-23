"""recorte.py — o que cada tipo da biblioteca aceita, e a leitura da origem sem alterar nada nela.

Os limites não estão no contrato v1: são os que a biblioteca aplicava em dez/2026 (DESIGN, Decision 9). Se ela mudar, a
recusa dela continua explicada; aqui eles só evitam gastar a autorização da pessoa com um envio que seria recusado.
Só biblioteca padrão, Python 3.9. Não usa rede.
"""
import os
import re
import stat

MAX_BYTES = 1048576
MAX_CAMINHO = 240
TIPOS = {
    "kb_sdd": {"nome": "Base de conhecimento", "max": 40, "ext": ("md", "txt", "yaml", "yml")},
    "engenharia_reversa": {"nome": "Engenharia reversa", "max": 20, "ext": ("md", "txt")},
    "especificacao": {"nome": "Especificação", "max": 20, "ext": ("md", "txt")},
}
ESTUDO = re.compile(r"^ENGENHARIA_REVERSA_.+\.(?:md|txt)$")
SPEC = re.compile(r"^(BRAINSTORM|DEFINE)_(.+)\.md$")
# controle, separador de linha, largura zero, troca de direção e barra invertida: o nome na tela seria outro
NOME_RUIM = re.compile(r"[\x00-\x1f\x7f-\x9f\u00ad\u061c\u115f\u1160\u180b-\u180f\u200b-\u200f\u2028-\u202e\u2060-\u206f\u2800\u3164"
                       r"\ud800-\uf8ff\ufeff\uffa0\ufff9-\ufffb\U000110bd\U000110cd\U000e0000-\U0010ffff\\]")


JUNCAO = 0xA0000003   # IO_REPARSE_TAG_MOUNT_POINT


class ForaDoRecorte(Exception):
    """A origem não pode ser publicada. args: (arquivo, motivo)."""


def visivel(texto, limite=200):
    """Nome de arquivo ou texto de fora, seguro para a tela: sem controle nem invisível."""
    s = NOME_RUIM.sub("?", str(texto))
    return s if len(s) <= limite else s[:limite - 1] + "…"


def e_atalho(caminho):
    """Link simbólico ou, no Windows, junção de pasta, que `islink` não vê. Só essa marca: a pasta do OneDrive tem outra."""
    if os.path.islink(caminho):
        return True
    try:
        return getattr(os.lstat(caminho), "st_reparse_tag", 0) == JUNCAO
    except (OSError, ValueError):
        return False


def sem_atalho(raiz, caminho):
    """Nenhuma parte do caminho, da raiz para baixo, é um atalho, e ele está dentro da raiz."""
    rel = os.path.relpath(caminho, raiz)
    if rel == os.pardir or rel.startswith(os.pardir + os.sep) or os.path.isabs(rel):
        raise ForaDoRecorte(visivel(caminho.replace(os.sep, "/")), "está fora da pasta do projeto")
    atual = raiz
    for parte in ([] if rel == os.curdir else rel.split(os.sep)):
        atual = os.path.join(atual, parte)
        if e_atalho(atual):
            raise ForaDoRecorte(visivel(os.path.relpath(atual, raiz).replace(os.sep, "/")), "é um atalho (link simbólico ou junção); aponte o arquivo de verdade")
    return rel.replace(os.sep, "/")


def ler(raiz, caminho, mostrar):
    """Os bytes do arquivo; recusa atalho, pasta, arquivo especial, vazio, grande ou que não é texto em UTF-8."""
    sem_atalho(raiz, caminho)
    try:
        st = os.lstat(caminho)
        if not stat.S_ISREG(st.st_mode):
            raise ForaDoRecorte(mostrar, "não é um arquivo comum")
        if st.st_size > MAX_BYTES:
            raise ForaDoRecorte(mostrar, "passa de 1 MB; divida-o em partes menores")
        with open(caminho, "rb") as f:
            dado = f.read(MAX_BYTES + 1)
    except OSError:
        raise ForaDoRecorte(mostrar, "não consegui ler")
    if len(dado) > MAX_BYTES:
        raise ForaDoRecorte(mostrar, "passa de 1 MB; divida-o em partes menores")
    try:
        texto = dado.decode("utf-8")
    except UnicodeDecodeError:
        raise ForaDoRecorte(mostrar, "não é texto em UTF-8; salve-o de novo com essa codificação")
    if "\0" in texto:
        raise ForaDoRecorte(mostrar, "não é um arquivo de texto")
    if not texto.strip():
        raise ForaDoRecorte(mostrar, "está vazio")
    return dado


def conferir_nome(nome, tipo):
    ext = nome.rsplit("/", 1)[-1].rpartition(".")
    if not ext[0] or ext[2].lower() not in TIPOS[tipo]["ext"]:
        raise ForaDoRecorte(visivel(nome), "extensão não aceita; este tipo aceita %s" %
                            ", ".join("." + e for e in TIPOS[tipo]["ext"]))
    forma = {"engenharia_reversa": ESTUDO, "especificacao": SPEC}.get(tipo)
    if forma and not forma.match(nome):   # vale também para a cópia: um DESIGN posto lá não sai como especificação
        raise ForaDoRecorte(visivel(nome), "não entra neste tipo; aqui só vai %s" % (
            "ENGENHARIA_REVERSA_<NOME>.md" if tipo == "engenharia_reversa" else "BRAINSTORM_<NOME>.md e DEFINE_<NOME>.md"))
    if re.match(r"(?i)^(?:DESIGN|BUILD_REPORT)_.+\.", nome.rsplit("/", 1)[-1]):
        raise ForaDoRecorte(visivel(nome), "Design e relatório de construção não entram na biblioteca")
    if len(nome) > MAX_CAMINHO or ".." in nome or NOME_RUIM.search(nome) or \
            any(not p.strip() or p == "." for p in nome.split("/")):
        raise ForaDoRecorte(visivel(nome), "nome não aceito; use letras, números e hífen, sem dois pontos seguidos")


def _kb(raiz, origens):
    if len(origens) != 1:
        raise ForaDoRecorte("a origem", "a base de conhecimento é uma pasta só, dentro de sdd/kb/")
    pasta = origens[0]
    rel = sem_atalho(raiz, pasta)
    partes = rel.split("/")
    if not os.path.isdir(pasta) or len(partes) != 3 or partes[:2] != ["sdd", "kb"]:
        raise ForaDoRecorte(visivel(rel), "não é uma pasta de sdd/kb/ (exemplo: sdd/kb/honorarios)")
    saida = []

    def falhou(_e):
        raise ForaDoRecorte(visivel(rel), "não consegui listar a pasta")
    for base, pastas, nomes in os.walk(pasta, onerror=falhou):
        for p in pastas:
            if not p.startswith("."):
                sem_atalho(raiz, os.path.join(base, p))
        pastas[:] = sorted(p for p in pastas if not p.startswith("."))
        for n in sorted(nomes):
            if n.startswith("."):
                continue   # arquivo oculto do sistema (.DS_Store) nunca vai
            c = os.path.join(base, n)
            saida.append((c, os.path.relpath(c, os.path.join(raiz, "sdd", "kb")).replace(os.sep, "/")))
    return saida


def _estudo(raiz, origens):
    for c in origens:
        rel = sem_atalho(raiz, c)
        if not ESTUDO.match(os.path.basename(c)):
            raise ForaDoRecorte(visivel(rel), "não é um estudo de engenharia reversa (ENGENHARIA_REVERSA_<NOME>.md)")
    return [(c, os.path.basename(c)) for c in origens]


def _especificacao(raiz, origens):
    features, tem_define = set(), False
    for c in origens:
        rel = sem_atalho(raiz, c)
        m = SPEC.match(os.path.basename(c))
        if not m:
            raise ForaDoRecorte(visivel(rel), "não entra: a especificação é só o Brainstorm e o Define "
                                "(BRAINSTORM_<NOME>.md e DEFINE_<NOME>.md)")
        features.add(m.group(2))
        tem_define = tem_define or m.group(1) == "DEFINE"
    if len(features) > 1:
        raise ForaDoRecorte("a origem", "o Brainstorm e o Define são de trabalhos diferentes; publique um por vez")
    if len({os.path.basename(c) for c in origens}) != len(origens):
        raise ForaDoRecorte("a origem", "há dois arquivos com o mesmo nome em pastas diferentes; diga qual deles vai")
    if not tem_define:
        raise ForaDoRecorte("a origem", "falta o DEFINE: sem ele a especificação não é aceita")
    return [(c, os.path.basename(c)) for c in origens]


def escolher(raiz, tipo, origens):
    """[(caminho, nome na biblioteca, bytes)] do que o tipo aceita, ou ForaDoRecorte. Só lê."""
    vistos, unicos = set(), []
    for o in origens:
        c = os.path.normpath(os.path.join(os.getcwd(), o))
        # a raiz vem resolvida; a pasta de quem chama pode chegar por um atalho acima do projeto (/tmp no macOS)
        acima = os.path.realpath(os.path.dirname(c))
        real = os.path.join(acima, os.path.basename(c))
        try:
            dentro = os.path.commonpath([raiz, os.path.normpath(c)]) == raiz
        except ValueError:   # unidades diferentes no Windows
            dentro = False
        c = c if dentro else real
        sem_atalho(raiz, c)
        if not os.path.lexists(c):
            raise ForaDoRecorte(visivel(o), "não existe")
        if c not in vistos:
            vistos.add(c)
            unicos.append(c)
    pares = {"kb_sdd": _kb, "engenharia_reversa": _estudo, "especificacao": _especificacao}[tipo](raiz, unicos)
    if not pares:
        raise ForaDoRecorte("a origem", "não tem nenhum arquivo")
    if len(pares) > TIPOS[tipo]["max"]:
        raise ForaDoRecorte("a origem", "tem %d arquivos, e o limite deste tipo é %d" % (len(pares), TIPOS[tipo]["max"]))
    saida = []
    for c, nome in pares:
        conferir_nome(nome, tipo)
        saida.append((c, nome, ler(raiz, c, visivel(nome))))
    return saida
