"""motor_revisao.py — o motor comum das revisões do DEFINE contra uma base de regras (só biblioteca padrão, sem rede).

Não edite a cópia que está dentro de uma skill: edite scripts/motor_revisao.py, no repositório do SDD Open, e rode
scripts/gerar-motor-revisao.py, que copia este arquivo byte a byte para cada skill e grava o sha256 dele na entrada.

Quem roda é a entrada da skill: ela confere o sha256 deste arquivo, lê o tema.json da própria pasta e chama
main(tema, argv, doc=<docstring da entrada>, skill=<pasta da skill>, entrada=<caminho da entrada>). Tudo o que é de
um tema (nomes, bases, perguntas do escopo, modo do funil, termos do alarme, textos) vem do tema.json.

Exit: 0 ok · 1 reprovado · 3 escopo ausente · 64 uso.
"""
import base64
import contextlib
import functools
import hashlib
import io
import json
import os
import re
import secrets
import shutil
import stat
import sys
import tempfile
import types
import unicodedata
from collections import Counter
from datetime import date, datetime, timezone

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass

EXIT_OK, EXIT_REPROVADO, EXIT_ESCOPO, EXIT_USO = 0, 1, 3, 64

VEREDITOS = ("de acordo", "divergente", "incompleto", "fora da base")
RESULTADOS = ("REVISADO", "NAO_SE_APLICA", "FORA_DA_JURISDICAO")
DECISOES = ("aplicar", "recusar", "adiar")
FORCA_CONFIRA = "Confira antes de aceitar"
FORCA_CORRIGIR = "Corrigir"
FORCA_CONFLITO = FORCA_CONFIRA + " — fontes em conflito"
FRASE_FINAL = "A skill recomenda; o contador decide e responde."

# recursos.tipos: o tipo do achado sai do veredito; a recomendação só por um dos 3 motivos fechados
TIPO_DO_VEREDITO = {"divergente": "correção", "incompleto": "aprimoramento", "de acordo": "recomendação"}
MOTIVOS = ("conflito entre fontes", "premissa ou data não confirmada", "regra que muda no período")
MOTIVO_TRANSICAO = "regra que muda no período"

# as linhas do Technical Context que os passos 11 a 14 da sdd-define escrevem: falam da revisão, não do sistema
# as linhas que os passos 11 a 14 do sdd-define escrevem; as das revisões com relatório próprio vêm do tema.json
LINHAS_DE_REVISAO = ("Governança", "Segurança", "Desempenho")
# o marcador que o passo 14 grava antes do despacho: diz o nome da revisão, que pode ser termo do alarme dela
RE_MARCADOR_DE_REVISAO = re.compile(r"\[NEEDS CLARIFICATION: revisão [A-Z]+ não rodou\b[^\]\n]*\]")
PASTA_HISTORICO = ("sdd", "reviews", "historico")
RE_DECIDIDO = re.compile(r"^\s*-\s*\*\*Decisão:\*\*\s*(?:" + "|".join(DECISOES) + r")\b", re.M)
RE_REVISAO_ANTERIOR = re.compile(r"^\*\*Revisão anterior:\*\*[ \t]*(.*?)[ \t]*\r?$", re.M)
RE_CPF_MANTIDO = re.compile(r"^\*\*CPF mantido:\*\*[ \t]*(.*?)[ \t]*\r?$", re.M)
# recursos.provisoria: o que a leitura de uma decisão provisória tem de dizer (comparado sem acento e em minúsculas)
FRASE_PROVISORIA = "ainda nao e definitiva"

# o tema da chamada, preenchido por configurar()
T = types.SimpleNamespace()


def configurar(tema, skill, entrada):
    """Lê o tema.json e preenche T; fora da forma, exit 64."""
    def falta(chave):
        sair(EXIT_USO, "TEMA FORA DA FORMA", [f"tema.json sem a chave {chave}"])

    if not isinstance(tema, dict):
        falta("(raiz)")
    for chave in ("nomes", "bases", "escopo", "funil", "alarme", "verbos", "textos"):
        if chave not in tema:
            falta(chave)
    n = tema["nomes"]
    for chave in ("skill", "script", "escopo", "relatorio", "semente", "variavel_semente", "tmp", "tema", "bases_glob",
                  "n_bases"):
        if chave not in n:
            falta(f"nomes.{chave}")
    T.tema = tema
    T.skill = skill
    T.entrada = entrada
    T.skill_nome = n["skill"]
    T.script = n["script"]
    T.escopo_rel = n["escopo"]
    T.escopo_arquivo = os.path.basename(n["escopo"])
    T.relatorio = n["relatorio"]
    T.semente_rel = n["semente"]
    T.semente_padrao = os.path.join(skill, *n["semente"].split("/"))
    T.var_semente = n["variavel_semente"]
    T.tmp = n["tmp"]
    T.nome_tema = n["tema"]
    T.bases_glob = n["bases_glob"]
    T.n_bases = n["n_bases"]
    T.registro = n.get("registro")
    T.registro_template = n.get("registro_template")
    T.registro_cpf = n.get("registro_cpf")
    T.registro_cpf_template = n.get("registro_cpf_template")
    b = tema["bases"]
    T.prefixo = b.get("prefixo")
    T.lista = list(b.get("lista") or [])
    T.propria = b.get("propria")
    if not T.prefixo and not T.lista:
        falta("bases.prefixo ou bases.lista")
    e = tema["escopo"]
    T.campos = e.get("campos") or falta("escopo.campos")
    T.pergunta = e.get("pergunta") or falta("escopo.pergunta")
    T.dimensoes = tuple(c["chave"] for c in T.campos if c.get("tipo") == "lista")
    f = tema["funil"]
    T.modo = f.get("modo")
    if T.modo not in ("ano-e-fonte", "periodo-e-familia"):
        falta("funil.modo (ano-e-fonte | periodo-e-familia)")
    T.alcance = [(tuple(p), tuple(portes), setor) for p, portes, setor in f.get("alcance", [])]
    demais = f.get("demais") or [[], None]
    T.alcance_demais = (tuple(demais[0]), demais[1])
    a = tema["alarme"]
    T.alarme = [tuple(x) for x in a.get("termos", [])]
    exc = a.get("excecao_orgao") or {}
    T.alarme_excecao = exc.get("termo")
    T.orgaos = tuple(exc.get("seguintes") or ())
    exc = a.get("excecao_motivo") or {}
    T.exc_motivo = exc.get("motivo")
    T.exc_exige = tuple(exc.get("exige") or ())
    T.exc_comuns = tuple(exc.get("comuns") or ())
    T.jurisdicoes = tuple(tema.get("jurisdicoes") or ())
    T.jurisdicao_recusa = tuple(tema.get("jurisdicao_recusa") or ())
    T.homonimos = tuple(tema.get("homonimos") or ())
    T.forma_de_pais = tuple(tema.get("forma_de_pais") or ())
    T.base_sempre_tocada = tema.get("base_sempre_tocada")
    T.linhas_de_revisao = LINHAS_DE_REVISAO + tuple(tema.get("linhas_de_revisao") or ())
    r = tema.get("recursos") or {}
    T.tipos = bool(r.get("tipos"))
    T.vigia_tudo = bool(r.get("vigia_tudo"))
    T.conflito = bool(r.get("conflito"))
    T.data_base = bool(r.get("data_base"))
    T.aviso_dias = r.get("aviso_base_velha_dias")
    T.frase_final = bool(r.get("frase_final"))
    T.conferido = bool(r.get("conferido"))
    T.motivos = tuple(r.get("motivos") or MOTIVOS)
    T.adiar_com_motivo = bool(r.get("adiar_com_motivo", T.conflito))
    T.aceita_sem_tipo = bool(r.get("aceita_sem_tipo"))
    T.cpf = bool(r.get("cpf"))
    T.provisoria = bool(r.get("provisoria"))
    T.trilha_rigida = bool(r.get("trilha_rigida"))   # vazio não é nome; id de achado não se repete; N.A. não traz achado;
    #                                                  nada se grava por link que sai do projeto
    if T.cpf and not T.registro_cpf:
        falta("nomes.registro_cpf")
    T.marcadoras = dict((tema.get("cobertura") or {}).get("marcadoras") or {})
    T.verbos = list(tema["verbos"])
    T.textos = tema["textos"]
    de_cobertura = ("cobertura", "cobertura_antes", "cobertura_desconhecida", "cobertura_declaracao")
    for chave in ("falta_bases", "ja_instalada", "termos_juris") + (de_cobertura if T.marcadoras else ()):
        if chave not in T.textos:
            falta(f"textos.{chave}")
    if T.prefixo:
        T.re_base = re.escape(T.prefixo) + r"[^/]+"
    else:
        T.re_base = "(?:" + "|".join(re.escape(x) for x in T.lista) + ")"
    T.re_regra_semente = re.compile(rf"({T.re_base})/rules/([^/]+)\.md")
    # a ficha do ato (sdd-kb 2.4.0): o nome do arquivo é o id do catálogo e vai ao comando que a tela mostra
    T.re_ficha = re.compile(rf"({T.re_base})/fontes/fichas/([A-Za-z0-9][A-Za-z0-9._-]*)\.md")
    x = tema.get("novidades") if isinstance(tema.get("novidades"), dict) else {}
    T.ext_familias = x.get("familias")   # nome do arquivo de famílias na base (ex.: alcance.json); None = sem fichas
    T.ext_tabelas = x.get("tabelas")     # pasta das tabelas na base (ex.: tabelas); None = sem fichas
    T.extras = bool(T.ext_familias or T.ext_tabelas)
    # o nome da tabela vai ao id e ao comando que a ficha mostra: só letras, dígitos, '.', '-' e '_'; outro nome fica
    # na contagem dos outros arquivos, sem ficha
    T.re_tabela = (re.compile(rf"({T.re_base})/{re.escape(T.ext_tabelas)}/(\d{{4}}-\d{{2}}-\d{{2}})/"
                              r"([A-Za-z0-9][A-Za-z0-9._-]*)")
                   if T.ext_tabelas else None)


def base_do_tema(nome):
    """A pasta é uma das bases do tema (nunca a base própria do aluno)."""
    if T.prefixo:
        return nome.startswith(T.prefixo)
    return nome in T.lista


# ── CPF (recursos.cpf) ───────────────────────────────────────────────────────────────────────────────────────

# formas aceitas (A, B e C de 3 dígitos, D de 2; letras porque a trava de publicação barra 11 dígitos seguidos):
# A.B.C-D · ABCD · A B C D · A B C-D · ABC-D · A.B.C/D · A.B.C.D · espaço duro · hífens tipográficos (U+2010 a U+2013) · colado a "CPF" · entre parênteses, crases, barras
# verticais, seguido de vírgula ou ponto, entre vírgulas sem espaço (CSV, lista). Recusadas: dentro de código sha ou
# palavra, de número maior, de valor com decimal ("0," antes; ponto e algarismo, ou vírgula e 1 ou 2 algarismos, depois)
RE_CPF = re.compile(
    r"(?:(?<![^\W_])|(?<=[cC][pP][fF]))(?<!\d[.\-])(?<!\b0,)"
    r"(\d{3})([. \u00a0]?)(\d{3})\2(\d{3})(?P<sep>[.\-/ \u00a0\u2010-\u2013])?(?P<final>\d{2})"
    r"(?![^\W_])(?![.\-]\d)(?(sep)|(?!,\d{1,2}(?!\d)))")


def _dv(digitos, pesos):
    s = sum(int(d) * p for d, p in zip(digitos, pesos)) % 11
    return 0 if s < 2 else 11 - s


def cpf_valido(n):
    if len(n) != 11 or len(set(n)) == 1:
        return False
    d1 = _dv(n[:9], range(10, 1, -1))
    d2 = _dv(n[:9] + str(d1), range(11, 1, -1))
    return n[9:] == f"{d1}{d2}"


def mascara_do_cpf(m):
    """O trecho achado, só com os 2 dígitos finais; o que não passa na conta do dígito verificador fica como está."""
    return f"***.***.***-{m['final']}" if cpf_valido(re.sub(r"\D", "", m.group())) else m.group()


def cpfs(texto):
    """[(linha, máscara)] de cada CPF com dígito verificador certo; o número inteiro não sai daqui."""
    return [(n, mascara_do_cpf(m)) for n, linha in enumerate(texto.splitlines(), 1) for m in RE_CPF.finditer(linha)
            if mascara_do_cpf(m) != m.group()]


def numeros_dos_cpfs(texto):
    """Os 11 dígitos de cada CPF que `cpfs` acha, com repetição. Só para calcular o código do número: o que sai daqui não vai
    para tela nem para arquivo."""
    return ["".join(str(int(d)) for d in re.sub(r"\D", "", m.group())) for linha in texto.splitlines() for m in RE_CPF.finditer(linha)
            if mascara_do_cpf(m) != m.group()]


def mostrar(texto):
    """O texto que vai à tela: com `recursos.cpf`, todo CPF válido sai mascarado."""
    if not getattr(T, "cpf", False):   # `uso` e `sair` também falam antes de o tema estar lido
        return texto
    return RE_CPF.sub(mascara_do_cpf, texto)


def erro_de_cpf(args):
    """Um erro por argumento com CPF. main() chama com todos os argumentos, antes do verbo: opção, nome de arquivo e
    pasta. O `--snapshot` chama de novo com a raiz e as pastas de skill por extenso, que ele grava no estado."""
    return [f"o comando traz um CPF ({mostrar(a)}): escreva sem ele, ou troque o nome do arquivo ou da pasta"
            for a in args if cpfs(a)] if T.cpf else []


def recusar_cpf_no_comando(args):
    erros = erro_de_cpf(args)
    if erros:
        sair(EXIT_REPROVADO, "CPF NO COMANDO", erros + ["nada foi gravado"])


def etiquetar(texto, sal):
    """O texto mascarado e, se havia CPF, um código do texto inteiro: textos diferentes nunca ficam iguais na
    comparação."""
    limpo = mostrar(texto)
    if limpo == texto:
        return texto
    codigo = hashlib.sha256((sal + texto).encode("utf-8", "surrogateescape")).hexdigest()[:16]
    return f"{limpo} [{codigo}]"


def sem_cpf_nos_nomes(inv, sal):
    """O inventário da fronteira sem CPF inteiro, no nome e no destino de link. O `--snapshot` sorteia o sal e o guarda
    no estado; o `--comparar` lê o mesmo sal."""
    return {etiquetar(rel, sal): etiquetar(str(v), sal) for rel, v in inv.items()}


# ── saída ────────────────────────────────────────────────────────────────────────────────────────────────────

def tela(texto=""):
    print(mostrar(texto))


def sair(codigo, resultado, linhas=()):
    for l in linhas:
        tela(f"  → {l}")
    tela(f"RESULTADO: {resultado}")
    sys.exit(codigo)


def uso(msg):
    print(mostrar(f"uso: {msg}"), file=sys.stderr)
    print(f"  → rode {T.script} --help para ver os verbos.", file=sys.stderr)
    print("RESULTADO: ERRO DE USO", file=sys.stderr)
    sys.exit(EXIT_USO)


def ler(caminho):
    with open(caminho, "r", encoding="utf-8", newline="") as f:
        return f.read()


def pode_gravar(caminho):
    """O arquivo, se existe, e a pasta dele (ou a mais próxima que existe) aceitam escrita: o `gravar` troca o arquivo por
    um novo, criado ao lado."""
    if os.path.exists(caminho) and not os.access(caminho, os.W_OK):
        return False
    pasta = os.path.dirname(os.path.abspath(caminho))
    while not os.path.isdir(pasta):
        pasta = os.path.dirname(pasta)
    return os.access(pasta, os.W_OK | os.X_OK)


class CpfInteiro(OSError):
    """O texto que iria para o disco traz CPF inteiro: gravá-lo espalharia o número."""


def gravar(caminho, texto, cpf_decidido=False):
    """Grava num arquivo ao lado e troca de uma vez: um disco cheio no meio deixa o arquivo como estava, nunca
    cortado. Com `recursos.cpf`, nenhum texto com CPF inteiro passa daqui: só o DEFINE em que o dono decidiu mantê-lo
    (`cpf_decidido`)."""
    achados = [] if cpf_decidido or not getattr(T, "cpf", False) else cpfs(texto)
    if achados:
        raise CpfInteiro(f"o texto de {os.path.basename(caminho)} traz um CPF inteiro ({', '.join(m for _, m in achados)})")
    os.makedirs(os.path.dirname(caminho) or ".", exist_ok=True)
    tmp = f"{caminho}.{os.getpid()}.tmp"
    try:
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            f.write(texto)
        if os.path.exists(caminho):
            shutil.copymode(caminho, tmp)
        os.replace(tmp, caminho)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def sem_acento(texto, caixa=False):
    """Minúsculas (ou, com caixa=True, a caixa como está) e sem acento, caractere a caractere: o índice de cada letra
    é o mesmo do original."""
    saida = []
    for c in texto:
        b = unicodedata.normalize("NFD", c)[0]
        b = b if caixa else b.lower()
        saida.append(b if len(b) == 1 else c)
    return "".join(saida)


# ── bases ────────────────────────────────────────────────────────────────────────────────────────────────────

def bases_instaladas(raiz):
    """As bases do tema que existem em sdd/kb/ (a base própria do aluno fica de fora)."""
    kb = os.path.join(raiz, "sdd", "kb")
    if not os.path.isdir(kb):
        return []
    return sorted(n for n in os.listdir(kb) if base_do_tema(n) and os.path.isdir(os.path.join(kb, n)))


def ler_lista_yaml(valor):
    """`[A, B]` → ['A', 'B']; vazio ou `[]` → []."""
    v = (valor or "").strip()
    if v.startswith("[") and v.endswith("]"):
        v = v[1:-1]
    return [x.strip().strip("\"'") for x in v.split(",") if x.strip().strip("\"'")]


def ler_regra(texto):
    """Frontmatter simples (sem PyYAML): regra, titulo, vigencia.de/ate, fonte.id, apoio, status, conflito_com."""
    campos = campos_do_topo(texto)
    if campos is None:
        return None
    nulo = lambda v: None if v in (None, "", "null", "~") else v
    return {
        "id": campos.get("regra", ""),
        "titulo": campos.get("titulo", ""),
        "de": nulo(campos.get("vigencia.de")),
        "ate": nulo(campos.get("vigencia.ate")),
        "fonte": campos.get("fonte.id", ""),
        "localizador": campos.get("fonte.localizador", ""),
        "apoio": ler_lista_yaml(nulo(campos.get("apoio"))),
        "status": campos.get("status", ""),
        "substitui": nulo(campos.get("substitui")),
        "conflito_com": ler_lista_yaml(nulo(campos.get("conflito_com"))),
    }


def campos_do_topo(texto):
    """{campo: valor cru} do bloco `---` do começo do arquivo (`pai.filho` no 2º nível), ou None sem ele."""
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", texto, re.S)
    if not m:
        return None
    campos, pai = {}, None
    for linha in m.group(1).splitlines():
        if not linha.strip() or linha.lstrip().startswith("#"):
            continue
        mm = re.match(r"^( *)([A-Za-z_][\w-]*):\s*(.*)$", linha)
        if not mm:
            continue
        ind, chave, valor = len(mm.group(1)), mm.group(2), mm.group(3).strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'":
            valor = valor[1:-1]
        if ind == 0:
            pai = chave if valor == "" else None
            campos[chave] = valor
        elif pai:
            campos[f"{pai}.{chave}"] = valor
    return campos


def sem_cr(texto):
    """O fim de linha do Windows não é edição; compara-se sempre com \n."""
    return texto.replace("\r\n", "\n")


def sha_texto(texto):
    return hashlib.sha256(sem_cr(texto).encode("utf-8")).hexdigest()


def base_pendente(raiz, base):
    idx = os.path.join(raiz, "sdd", "kb", base, "index.md")
    if not os.path.isfile(idx):
        return True
    return re.search(r"Revisado por:\**\s*PENDENTE DE REVIS", ler(idx)) is not None


def data_base_de(raiz, base):
    """A linha `Data-base:` do index.md da base (AAAA-MM-DD) ou None."""
    idx = os.path.join(raiz, "sdd", "kb", base, "index.md")
    if not os.path.isfile(idx):
        return None
    m = re.search(r"Data-base:\**\s*(\d{4}-\d{2}-\d{2})", ler(idx))
    return m.group(1) if m else None


def familias_de(raiz, base):
    """[(prefixo, valor de cada T.dimensoes)] do alcance.json da base; sem o arquivo, []."""
    cam = os.path.join(raiz, "sdd", "kb", base, "alcance.json")
    if not os.path.isfile(cam):
        return []
    try:
        dado = json.loads(ler(cam))
    except ValueError:
        return []
    out = []
    for f in dado.get("familias", []) if isinstance(dado, dict) else []:
        if isinstance(f, dict) and isinstance(f.get("prefixo"), str):
            out.append((f["prefixo"],) + tuple(f.get(d, "todos") for d in T.dimensoes))
    return out


def familia_da_regra(rid, familias):
    """A família de prefixo mais longo que é igual ao id ou vem seguida de '-' no id; None se nenhuma casa."""
    melhor = None
    for fam in familias:
        if rid == fam[0] or rid.startswith(fam[0] + "-"):
            if melhor is None or len(fam[0]) > len(melhor[0]):
                melhor = fam
    return melhor


def carregar_regras_da_pasta(raiz, base, regras):
    pasta = os.path.join(raiz, "sdd", "kb", base, "rules")
    if not os.path.isdir(pasta):
        return
    familias = familias_de(raiz, base) if T.modo == "periodo-e-familia" and base != T.propria else []
    for nome in sorted(os.listdir(pasta)):
        if not nome.endswith(".md"):
            continue
        texto = ler(os.path.join(pasta, nome))
        r = ler_regra(texto)
        if not r:
            continue
        r["id"] = r["id"] or nome[:-3]
        r["base"] = base
        r["sha"] = sha_texto(texto)
        if T.modo == "periodo-e-familia" and base != T.propria:
            r["familia"] = familia_da_regra(r["id"], familias)
        regras[r["id"]] = r


def carregar_kb(raiz):
    """(bases do tema, {id: regra}, bases pendentes de revisão). A base própria do aluno, quando o tema tem uma e ela
    existe, entra nas regras (base = o nome dela), não na lista de bases."""
    regras = {}
    bases = bases_instaladas(raiz)
    for base in bases:
        carregar_regras_da_pasta(raiz, base, regras)
    if T.propria and os.path.isdir(os.path.join(raiz, "sdd", "kb", T.propria)):
        carregar_regras_da_pasta(raiz, T.propria, regras)
    pendentes = [b for b in bases if base_pendente(raiz, b)]
    return bases, regras, pendentes


def alcance(fonte_id, base):
    """(portes, setor) de uma regra pela fonte; a primeira linha da tabela que casa vence."""
    for padroes, portes, setor in T.alcance:
        for p in padroes:
            if p.startswith("@"):
                casa = base == p[1:]
            elif p.endswith("*"):
                casa = fonte_id.startswith(p[:-1])
            else:
                casa = fonte_id == p
            if casa:
                return portes, setor
    return T.alcance_demais


def na_vigencia(regra, ano):
    de, ate = regra["de"], regra["ate"]
    if de and de > f"{ano}-12-31":
        return False
    if ate and ate < f"{ano}-01-01":
        return False
    return True


def no_periodo(regra, escopo):
    de, ate = regra["de"], regra["ate"]
    if de and escopo["ate"] and de > escopo["ate"]:
        return False
    if ate and ate < escopo["de"]:
        return False
    return True


def cruza(valor, escolhidos):
    if valor == "todos":
        return True
    lista = valor if isinstance(valor, list) else [valor]
    return bool(set(lista) & set(escolhidos))


def no_funil(regra, escopo):
    if T.modo == "periodo-e-familia":
        if not no_periodo(regra, escopo):
            return False
        if regra["base"] == T.propria:
            return True
        fam = regra.get("familia")
        if fam is None:
            return True   # sem família no alcance.json: entra, marcada (nada some em silêncio)
        return all(cruza(v, escopo[d]) for d, v in zip(T.dimensoes, fam[1:]))
    if not na_vigencia(regra, escopo["ano"]):
        return False
    portes, setor = alcance(regra["fonte"], regra["base"])
    if not set(portes) & set(escopo["porte"]):
        return False
    return setor is None or setor in escopo["setor"]


def funil(regras, escopo):
    return {i: r for i, r in regras.items() if no_funil(r, escopo)}


def muda_no_periodo(regra, escopo):
    """A vigência começa ou acaba dentro do período; fim do período None = aberto."""
    de, ate = regra["de"], regra["ate"]
    ini, fim = escopo["de"], escopo["ate"]
    comeca = bool(de) and de > ini and (fim is None or de <= fim)
    acaba = bool(ate) and ate >= ini and (fim is None or ate < fim)
    return comeca or acaba


def anos_marcados(regras):
    """Os anos cuja regra-marcadora (tema.cobertura) está na base do aluno, em ordem."""
    return sorted(int(ano) for ano, rid in T.marcadoras.items() if rid in regras)


def aviso_de_cobertura(regras, escopo):
    """O texto que o relatório precisa trazer, ou None quando o período cabe no que a base cobre."""
    if not T.marcadoras:   # tema sem o recurso; a base sem nenhuma marcadora é o caso de baixo
        return None
    anos = anos_marcados(regras)
    if not anos:
        return T.textos["cobertura_desconhecida"]
    primeiro, ultimo = anos[0], anos[-1]
    partes = []
    if int(escopo["de"][:4]) < primeiro:
        partes.append(T.textos["cobertura_antes"].format(primeiro=primeiro))
    if escopo["ate"] is None or int(escopo["ate"][:4]) > ultimo:
        partes.append(T.textos["cobertura"].format(ultimo=ultimo, seguinte=ultimo + 1))
    return " ".join(partes) or None


def linhas_de_cobertura(regras, escopo):
    """O que o `funil` diz dos anos: o aviso que o relatório copia e, no último ano coberto, o lembrete da declaração."""
    aviso = aviso_de_cobertura(regras, escopo)
    linhas = [f"**Anos cobertos:** {aviso}"] if aviso else []
    anos = anos_marcados(regras)
    if anos and escopo["ate"] and int(escopo["ate"][:4]) == anos[-1]:
        linhas.append("ℹ️ " + T.textos["cobertura_declaracao"].format(ultimo=anos[-1], seguinte=anos[-1] + 1))
    return linhas


# ── escopo ───────────────────────────────────────────────────────────────────────────────────────────────────

def data_valida(v):
    try:
        date.fromisoformat(v)
    except (TypeError, ValueError):
        return False
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", v))


def ler_escopo(raiz):
    """(escopo, faltas), com os campos de tema.escopo.campos."""
    caminho = os.path.join(raiz, *T.escopo_rel.split("/"))
    if not os.path.isfile(caminho):
        return None, [f"{T.escopo_rel} não existe"]
    texto = ler(caminho)

    def campo(nome):
        m = re.search(rf"^\s*[-*]?\s*\**{nome}:\**\s*(.*)$", texto, re.M | re.I)
        if not m:
            return None
        v = re.sub(r"\(.*?\)", "", m.group(1)).strip()
        return v or None

    faltas, escopo = [], {}
    for c in T.campos:
        nome, chave, tipo = c["nome"], c["chave"], c["tipo"]
        v = campo(nome)
        if tipo == "lista":
            validos = tuple(c["valores"])
            itens = [sem_acento(x).strip() for x in re.split(r"[,;]", v)] if v else []
            itens = [x for x in itens if x]
            if not itens or any(x not in validos for x in itens):
                faltas.append(f"{nome} ausente ou fora de {' · '.join(validos)}")
            escopo[chave] = itens
        elif tipo == "ano":
            if v and re.fullmatch(r"\d{4}", v):
                escopo[chave] = int(v)
            else:
                faltas.append(f"{nome} ausente ou fora da forma AAAA")
        elif tipo == "periodo":
            m = re.fullmatch(r"de\s+(\S+)\s+ate\s+(\S+)", sem_acento(v or "").strip())
            if not m or not data_valida(m.group(1)) or not (m.group(2) == "aberto" or data_valida(m.group(2))):
                faltas.append(f"{nome} ausente ou fora da forma 'de AAAA-MM-DD até AAAA-MM-DD' (ou 'até aberto')")
                continue
            ini, fim = m.group(1), (None if m.group(2) == "aberto" else m.group(2))
            if fim is not None and fim < ini:
                faltas.append(f"{nome} com o fim ({fim}) antes do início ({ini})")
                continue
            escopo["de"], escopo["ate"] = ini, fim
        elif tipo == "anos":
            m = re.fullmatch(r"de\s+([0-9]{4})\s+ate\s+([0-9]{4}|aberto)", sem_acento(v or "").strip())
            if not m:
                faltas.append(f"{nome} ausente ou fora da forma 'de AAAA até AAAA' (ou 'até aberto')")
                continue
            ini, fim = m.group(1), (None if m.group(2) == "aberto" else m.group(2))
            if fim is not None and fim < ini:
                faltas.append(f"{nome} com o ano final ({fim}) antes do inicial ({ini})")
                continue
            escopo["de"], escopo["ate"] = f"{ini}-01-01", (f"{fim}-12-31" if fim else None)
    return (None, faltas) if faltas else (escopo, [])


def exigir_escopo(raiz):
    escopo, faltas = ler_escopo(raiz)
    if escopo is None:
        sair(EXIT_ESCOPO, "ESCOPO AUSENTE", faltas + [T.pergunta])
    return escopo


def exigir_bases(raiz):
    bases, regras, pendentes = carregar_kb(raiz)
    if not bases:
        sair(EXIT_REPROVADO, "BASE NÃO INSTALADA",
             [f"nenhuma pasta {T.bases_glob} no projeto → rode {T.script} instalar <raiz>"])
    return bases, regras, pendentes


def descreve_escopo(e):
    partes = []
    for c in T.campos:
        rotulo = c.get("rotulo", c["chave"])
        if c["tipo"] == "lista":
            partes.append(f"{rotulo} {', '.join(e[c['chave']])}")
        elif c["tipo"] == "ano":
            partes.append(f"{rotulo} {e[c['chave']]}")
        elif c["tipo"] == "anos":
            partes.append(f"{rotulo} de {e['de'][:4]} até {e['ate'][:4] if e['ate'] else 'aberto'}")
        else:
            partes.append(f"{rotulo} de {e['de']} até {e['ate'] or 'aberto'}")
    return " · ".join(partes)


# ── instalar ─────────────────────────────────────────────────────────────────────────────────────────────────

INDEX_NOVO = """# Índice das bases de conhecimento deste projeto.
# Um domínio que existe em pasta mas não está aqui é invisível — por isso o registro é obrigatório.

version: "1.0"

# Limites de tamanho, em linhas.
limits:
  quick_reference: 100
  concept: 150
  pattern: 200

domains:
"""


def carregar_semente(caminho):
    try:
        s = json.loads(ler(caminho))
    except (OSError, ValueError) as e:
        sair(EXIT_USO, "SEMENTE ILEGÍVEL", [f"{caminho}: {e}"])
    if s.get("formato") != 1 or not isinstance(s.get("arquivos"), dict) or not isinstance(s.get("dominios"), dict):
        sair(EXIT_USO, "SEMENTE FORA DA FORMA", [f"{caminho}: esperado formato 1 com 'dominios' e 'arquivos'"])
    if not isinstance(s.get("historico"), dict):   # semente sem histórico
        s["historico"] = {}
    return s


def registrar_dominios(index_txt, dominios):
    """Acrescenta as entradas que faltam sob `domains:`, sem apagar nenhuma."""
    faltam = [n for n in sorted(dominios) if not re.search(rf"^  {re.escape(n)}:\s*$", index_txt, re.M)]
    if not faltam:
        return index_txt, []
    bloco = "".join(dominios[n].rstrip("\n") + "\n" for n in faltam)
    linhas = index_txt.splitlines(keepends=True)
    pos = None
    for i, l in enumerate(linhas):
        if re.match(r"^domains:\s*(\{\s*\}|\[\s*\])?\s*(#.*)?$", l):
            if re.search(r"[\[{]", l):
                linhas[i] = "domains:\n"
            pos = i + 1
            while pos < len(linhas) and (linhas[pos].startswith((" ", "\t")) or not linhas[pos].strip()):
                pos += 1
            while pos > i + 1 and not linhas[pos - 1].strip():   # linhas em branco do fim ficam depois do bloco
                pos -= 1
            break
    if pos is None:
        texto = index_txt
        if texto and not texto.endswith("\n"):
            texto += "\n"
        return texto + "\ndomains:\n" + bloco, faltam
    if pos > 0 and not linhas[pos - 1].endswith("\n"):
        linhas[pos - 1] += "\n"
    linhas.insert(pos, bloco)
    return "".join(linhas), faltam


def contagem_com_extras(raiz, semente):
    """As linhas do `instalar` com a base já instalada, no tema com famílias e tabelas: por base, regras novas e
    mudadas, famílias e tabelas (a mesma conta do `novidades`)."""
    conta = {b: {"nova": 0, "mudada": 0, "familia": 0, "tabela": 0} for b in bases_instaladas(raiz)
             if base_do_tema(b) and b != T.propria}   # a base sem novidade também aparece, com zeros
    n_fichas = 0
    for item in calcular_novidades(raiz, semente, ler_registro(raiz)[1])[0]:
        c = conta.setdefault(item["base"], {"nova": 0, "mudada": 0, "familia": 0, "tabela": 0})
        classe = item.get("classe", "regra")
        if classe == "ficha":
            n_fichas += 1
            continue
        c[item["tipo"] if classe == "regra" else classe] += 1
    if not n_fichas and not any(any(c.values()) for c in conta.values()):
        return ["a semente desta versão não traz regra, família nem tabela nova ou mudada em relação à sua base"]
    linhas = ["a semente desta versão traz, em relação à sua base:"]
    for b in sorted(conta):
        c = conta[b]
        linhas.append(f"{b}: {c['nova']} regra(s) nova(s) · {c['mudada']} mudada(s) · {c['familia']} família(s) · "
                      f"{c['tabela']} tabela(s)")
    if n_fichas:
        linhas.append(linha_das_fichas(n_fichas))
    linhas.append(f"a sua base não foi alterada: veja cada item com `{T.script} novidades <raiz>` e decida um por vez "
                  "com `decidir` (trazer · recusar · adiar)")
    return linhas


def linha_das_fichas(n):
    return f"{n} ficha(s) de ato nova(s) ou mudada(s), sem regra que a(s) traga junto"


def cmd_instalar(args):
    if len(args) != 1:
        uso(f"{T.script} instalar <raiz>")
    raiz = args[0]
    if not os.path.isdir(raiz):
        uso(f"raiz inexistente: {raiz}")
    semente = carregar_semente(os.environ.get(T.var_semente, T.semente_padrao))
    existentes = bases_instaladas(raiz)
    kb = os.path.join(raiz, "sdd", "kb")
    if existentes:
        linhas = [T.textos["ja_instalada"].format(n=len(existentes))]
        if "novidades" not in T.verbos:
            if T.textos.get("sem_novidades"):
                linhas.append(T.textos["sem_novidades"])
            sair(EXIT_OK, "BASE JÁ INSTALADA", linhas)
        if T.extras:
            exigir_semente_na_forma(semente)
            sair(EXIT_OK, "BASE JÁ INSTALADA", linhas + contagem_com_extras(raiz, semente))
        # a mesma conta do `novidades`: fim de linha do Windows não conta, recusada com o mesmo texto não volta
        novas, mudadas, n_fichas = {}, {}, 0
        for item in calcular_novidades(raiz, semente, ler_registro(raiz)[1])[0]:
            if item.get("classe") == "ficha":
                n_fichas += 1
                continue
            alvo = novas if item["tipo"] == "nova" else mudadas
            alvo[item["base"]] = alvo.get(item["base"], 0) + 1
        total_n, total_m = sum(novas.values()), sum(mudadas.values())
        if total_n or total_m or n_fichas:
            linhas.append(f"a semente desta versão traz {total_n} regra(s) nova(s) e {total_m} mudada(s) em relação à sua base:")
            for b in sorted(set(novas) | set(mudadas)):
                linhas.append(f"{b}: {novas.get(b, 0)} nova(s) · {mudadas.get(b, 0)} mudada(s)")
            if n_fichas:
                linhas.append(linha_das_fichas(n_fichas))
            linhas.append(f"a sua base não foi alterada: veja cada uma com `{T.script} novidades <raiz>` e decida uma "
                          "por vez com `decidir` (trazer · recusar · adiar)")
        else:
            linhas.append("a semente desta versão não traz regra nova nem mudada em relação à sua base")
        sair(EXIT_OK, "BASE JÁ INSTALADA", linhas)

    index = os.path.join(kb, "_index.yaml")
    atual = ler(index) if os.path.isfile(index) else INDEX_NOVO
    exigir_destinos(raiz, "BASE NÃO INSTALADA", {index: atual, **{
        os.path.join(kb, rel.split("/")[0]): "" for rel in semente["arquivos"]}})
    for rel, texto in sorted(semente["arquivos"].items()):
        partes = rel.split("/")
        if rel.startswith("/") or ".." in partes or not base_do_tema(partes[0]):
            sair(EXIT_USO, "SEMENTE FORA DA FORMA", [f"caminho recusado na semente: {uma_linha(sem_controle(rel))}"])
        gravar(os.path.join(kb, *partes), texto)
    novo, registradas = registrar_dominios(atual, semente["dominios"])
    if novo != atual or not os.path.isfile(index):
        gravar(index, novo)
    bases = sorted({r.split("/")[0] for r in semente["arquivos"]})
    n_regras = sum(1 for r in semente["arquivos"] if T.re_regra_semente.fullmatch(r))
    sair(EXIT_OK, f"INSTALADO — {len(bases)} bases, {n_regras} regras", [
        f"bases em sdd/kb/: {', '.join(bases)}",
        f"{len(registradas)} registrada(s) em sdd/kb/_index.yaml (nenhum domínio existente foi apagado)",
        "a base agora é sua: revise cada uma e troque 'PENDENTE DE REVISÃO' pelo seu nome no index.md",
    ])


# ── interpretações adotadas (recursos.conflito) ──────────────────────────────────────────────────────────────

RE_QUANDO = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?Z")
CAMPOS_INTERPRETACAO = ("regra", "versao", "leitura", "data_base", "quem", "quando", "motivo", "relatorio")
FORMA_INTERPRETACAO = {"versao": r"[0-9a-f]{64}", "data_base": r"\d{4}-\d{2}-\d{2}", "quando": RE_QUANDO.pattern}
CAB_INTERPRETACOES = ("| Regra | Versão (sha256) | Leitura adotada | Data-base | Quem | Quando (UTC) | Motivo | Relatório "
                      "| Situação |\n|---|---|---|---|---|---|---|---|---|\n")


def caminho_interpretacoes(raiz):
    return os.path.join(raiz, "sdd", "kb", T.propria, "interpretacoes.md") if T.propria else None


def ler_interpretacoes(raiz):
    """[{regra, versao, leitura, data_base, quem, quando, motivo, relatorio, situacao, linha}] da tabela."""
    cam = caminho_interpretacoes(raiz)
    if not cam or not os.path.isfile(cam):
        return []
    out = []
    nomes = CAMPOS_INTERPRETACAO + ("situacao",)
    for i, c in linhas_tabela(ler(cam)):
        if not c or c[0].strip() in ("Regra", "") or re.fullmatch(r":?-+:?", c[0].strip()):
            continue
        # a linha cortada (menos de 9 colunas) entra com as que faltam vazias: vira "incompleta", nunca some
        item = dict(zip(nomes, [x.strip() for x in c[:9]] + [""] * (9 - min(len(c), 9))))
        item["cortada"] = len(c) < 9
        item["linha"] = i
        out.append(item)
    return out


def situacao(interp, regras):
    if interp.get("cortada") or any(not interp[c] or interp[c] in VAZIO for c in CAMPOS_INTERPRETACAO):
        return "incompleta"
    if any(not re.fullmatch(padrao, interp[c]) for c, padrao in FORMA_INTERPRETACAO.items()):
        return "incompleta"
    if interp["situacao"] != "válida":
        return "substituída"
    if interp["regra"] not in regras or regras[interp["regra"]]["sha"] != interp["versao"]:
        return "vencida"
    return "válida"


def situacoes(interps, regras):
    """A situação calculada de cada interpretação; duas válidas para a mesma regra e versão viram `duplicada`."""
    sits = [situacao(x, regras) for x in interps]
    chaves = {}
    for i, (x, s) in enumerate(zip(interps, sits)):
        if s == "válida":
            chaves.setdefault((x["regra"], x["versao"]), []).append(i)
    for idxs in chaves.values():
        if len(idxs) > 1:
            for i in idxs:
                sits[i] = "duplicada"
    return sits


def interpretacao_valida(interps, sits, rid):
    """A interpretação válida da regra (com a versão de hoje), ou None."""
    for x, s in zip(interps, sits):
        if s == "válida" and x["regra"] == rid:
            return x
    return None


def duplicadas(interps, sits):
    out = {}
    for x, s in zip(interps, sits):
        if s == "duplicada":
            out.setdefault(x["regra"], []).append(x)
    return out


# ── funil ────────────────────────────────────────────────────────────────────────────────────────────────────

def linha_do_funil(r, datas):
    if T.modo != "periodo-e-familia":
        return f"{r['id']} · {r['titulo']} · {r['status']} · {r['base']}"
    if r["base"] == T.propria:
        return f"{r['id']} · {r['titulo']} · {r['status']} · {r['base']} · regra sua"
    linha = f"{r['id']} · {r['titulo']} · {r['status']} · {r['base']} · data-base {datas.get(r['base']) or '—'}"
    return linha + (" · sem alcance" if r.get("familia") is None else "")


def cmd_funil(args):
    if len(args) != 1:
        uso(f"{T.script} funil <raiz>")
    raiz = args[0]
    escopo = exigir_escopo(raiz)
    bases, regras, _ = exigir_bases(raiz)
    f = funil(regras, escopo)
    datas = {b: data_base_de(raiz, b) for b in bases}
    linhas = [linha_do_funil(r, datas) for r in sorted(f.values(), key=lambda r: (r["base"], r["id"]))]
    if T.conflito:
        interps = ler_interpretacoes(raiz)
        sits = situacoes(interps, regras)
        for x, s in zip(interps, sits):
            if s != "substituída":
                linhas.append(f"INTERPRETAÇÃO · {x['regra']} · leitura {x['leitura'] or '—'} · {s}")
        dup = duplicadas(interps, sits)
        if dup:
            sair(EXIT_REPROVADO, f"INTERPRETAÇÃO DUPLICADA — {len(dup)} regra(s)", linhas + [
                f"{rid}: {len(xs)} interpretações válidas ({' · '.join('leitura ' + x['leitura'] for x in xs)}); "
                "nenhuma vale até ficar uma só" for rid, xs in sorted(dup.items())])
    linhas += linhas_de_cobertura(regras, escopo)
    sair(EXIT_OK, f"FUNIL — {len(f)} de {len(regras)} regras ({descreve_escopo(escopo)})", linhas)


# ── conferir ─────────────────────────────────────────────────────────────────────────────────────────────────

SEG = r"[A-Z0-9]+(?:\.[A-Z0-9]+)*"   # segmento do id; o ponto só entre dígitos/letras (TG48-3.1.1-RECONHECER)
RE_ID = re.compile(rf"\[([A-Z][A-Z0-9]*(?:-{SEG})+)\]")
RE_ID_SOLTO = re.compile(rf"^[A-Z][A-Z0-9]*(?:-{SEG})+$")
VAZIO = ("", "—", "–", "-", "--", "…", "...", "{…}", "n/a", "N/A", "n.a.", "N.A.")


RE_ID_NO_TEXTO = re.compile(rf"(?<![A-Za-z0-9.-])[A-Z][A-Z0-9]*(?:-{SEG})+(?![.-]?[A-Za-z0-9])")
RE_ID_NO_ALVO = re.compile(r"rules/([A-Za-z][A-Za-z0-9.-]*?)\.md", re.I)
RE_LEITURA = re.compile(r"^[ \t]*-[ \t]*\*\*Leitura ([A-Z]) — ([^:*\n]+?):\*\*[ \t]*(.*)$", re.M)


def sem_extensao(t):
    """O id solto de um alvo `rules/<ID>.MD` vem com a extensão (o ponto vale dentro do id): tira."""
    return t[:-3] if t.upper().endswith(".MD") else t


def ids_de(texto):
    """Todo id citado: no rótulo, no alvo `rules/<ID>.md` de qualquer link e solto, com qualquer pontuação em volta."""
    ids = []
    for t in RE_ID_NO_ALVO.findall(texto) + RE_ID_NO_TEXTO.findall(texto):
        t = sem_extensao(t)
        if RE_ID_SOLTO.match(t) and t not in ids:
            ids.append(t)
    return ids


RE_ROTULO = re.compile(r"\[\s*([A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+(?:\.[A-Za-z0-9]+)*)+)\s*\]")
SECOES_COM_ID_SOLTO = ("Achados", "Vereditos por AT", "Fora da base", "Regra delegada")


def familia(rid):
    """As letras do começo do id: TG1001-10-12 → TG."""
    m = re.match(r"[A-Z]+", rid)
    return m.group(0) if m else ""


def ids_no_relatorio(texto):
    """Toda citação do relatório. Devolve (links, soltos): links `rules/<ID>.md` no texto inteiro, que sempre se
    conferem; rótulos `[ID]` no texto inteiro e ids soltos nas seções de achados, vereditos, fora da base e regra
    delegada, que o `conferir` só trata como regra quando são de uma família de ids da base. A linha `Decisão` e o
    `Motivo` do cabeçalho ficam de fora: são texto livre do aluno. Ids de AT e de achado não contam."""
    sem_decisao = re.sub(r"^\s*-\s*\*\*Decisão:\*\*.*$", "", texto, flags=re.M)
    links = limpa_ids(RE_ID_NO_ALVO.findall(sem_decisao))
    soltos = RE_ROTULO.findall(sem_decisao)
    sec = secoes(sem_decisao)
    for nome in SECOES_COM_ID_SOLTO:
        soltos += RE_ID_NO_TEXTO.findall(sec.get(nome, ""))
    return links, limpa_ids(soltos)


def limpa_ids(achados):
    ids = []
    for t in achados:
        t = sem_extensao(t)
        if re.fullmatch(r"(?:AT|A)-?\d+", t, re.I):
            continue
        t = t.upper() if RE_ID_SOLTO.match(t.upper()) else t
        if RE_ID_SOLTO.match(t) and t not in ids:
            ids.append(t)
    return ids


def ats_do_define(texto):
    vistos = []
    for m in re.finditer(r"^\|\s*\**\s*(AT-\d+)\s*\**\s*\|", texto, re.M):
        if m.group(1) not in vistos:
            vistos.append(m.group(1))
    return vistos


def secoes(texto):
    """{título de ## : corpo}. Um título de 1º nível (# Anexo) fecha a seção."""
    out, atual, buf = {}, None, []
    for l in texto.splitlines():
        m = re.match(r"^##\s+(?!#)(.*?)\s*$", l)
        if re.match(r"#\s", l):
            if atual is not None:
                out[atual] = "\n".join(buf)
            atual, buf = None, []
        elif m:
            if atual is not None:
                out[atual] = "\n".join(buf)
            atual, buf = m.group(1), []
        elif atual is not None:
            buf.append(l)
    if atual is not None:
        out[atual] = "\n".join(buf)
    return out


def sem_cercas(texto):
    """O texto com as linhas de dentro de cerca (``` ou ~~~) em branco: exemplo cercado não vale como relatório."""
    out, cerca = [], False
    for l in texto.splitlines():
        if re.match(r"\s*(```|~~~)", l):
            cerca = not cerca
            out.append("")
        else:
            out.append("" if cerca else l)
    return "\n".join(out)


def cabecalho(texto, campo):
    m = re.search(rf"^\*\*{campo}:\*\*\s*(.*?)\s*$", texto, re.M)
    return m.group(1) if m else None


def item_do_achado(b, nome):
    m = re.search(rf"^\s*-\s*\*\*{nome}:\*\*\s*(.*?)\s*$", b, re.M)
    return m.group(1) if m else None


def ler_decisao(texto_linha):
    campos = "Quem|Quando|Motivo|Leitura escolhida" if T.conflito else "Quem|Quando|Motivo"
    partes = {}
    pedacos = re.split(rf"\s+·\s+\*\*({campos}):\*\*", texto_linha)
    partes["Decisão"] = pedacos[0]
    for k in range(1, len(pedacos) - 1, 2):
        partes[pedacos[k]] = pedacos[k + 1]
    limpo = lambda v: (v or "").strip().strip("*").strip()
    dec = {
        "decisao": limpo(partes.get("Decisão")).lower(),
        "quem": limpo(partes.get("Quem")),
        "quando": limpo(partes.get("Quando")),
        "motivo": limpo(partes.get("Motivo")),
    }
    if T.conflito:
        dec["leitura"] = limpo(partes.get("Leitura escolhida"))
    return dec


def ler_relatorio(texto):
    """Lê as âncoras do relatório. Devolve (dados, problemas de forma). O que está dentro de cerca não conta."""
    prob = []
    texto = sem_cercas(texto)
    d = {"resultado": None, "bases": None, "motivo": None, "achados": [], "vereditos": [],
         "citadas": ids_no_relatorio(texto)}   # (links, soltos)
    r = cabecalho(texto, "Resultado")
    if r is None:
        prob.append("falta a linha **Resultado:**")
    else:
        r = r.split()[0] if r.split() else ""
        if r not in RESULTADOS:
            prob.append(f"Resultado '{r}' fora de {' | '.join(RESULTADOS)}")
        d["resultado"] = r
    d["bases"] = cabecalho(texto, "Bases")
    if d["bases"] is None:
        prob.append(T.textos["falta_bases"])
    d["motivo"] = cabecalho(texto, "Motivo")

    for l in texto.splitlines():   # título de achado com # a menos (viraria seção) ou a mais (ficaria fora do achado): o achado sumiria
        if re.match(r"(?:#{1,2}|#{4,6})\s+A\d+\b", l) or re.match(r"(?: {1,3}|\s*>\s*)(?:\s*>\s*)*#{1,6}\s+A\d+\b", l):
            prob.append(f"achado fora da forma (título em ###, sem recuo nem citação): {l.strip()[:80]}")
    sec = secoes(texto)
    corpo_achados = sec.get("Achados")
    if corpo_achados is None:
        prob.append("falta a seção ## Achados")
        corpo_achados = ""
    blocos = re.split(r"^(?=###\s)", corpo_achados, flags=re.M)
    for b in blocos:
        if not b.startswith("###"):
            continue
        titulo = b.splitlines()[0]
        if T.tipos:
            m = re.match(r"^###\s+(A\d+)\s+·\s+(AT-\d+|novo)\s+·\s+([^·]+?)\s+·\s+([^·]+?)\s+·\s+(.+?)\s*$", titulo)
            forma = "'### A<n> · <AT|novo> · <veredito> · <tipo> · <força>'"
        else:
            m = re.match(r"^###\s+(A\d+)\s+·\s+(AT-\d+|novo)\s+·\s+([^·]+?)\s+·\s+(.+?)\s*$", titulo)
            forma = "'### A<n> · <AT|novo> · <veredito> · <força>'"
        sem_tipo = False
        if T.aceita_sem_tipo:   # a forma anterior aos 3 tipos: a força (que pode ter "·") logo depois do veredito
            velho = re.match(r"^###\s+(A\d+)\s+·\s+(AT-\d+|novo)\s+·\s+([^·]+?)\s+·\s+(.+?)\s*$", titulo)
            if velho and velho.group(4).startswith((FORCA_CONFIRA, FORCA_CORRIGIR)):
                m, sem_tipo = velho, True
        if not m:
            prob.append(f"achado fora da forma {forma}: {titulo.strip()}")
            continue
        forca_txt = m.group(m.lastindex).strip()
        if forca_txt.startswith(FORCA_CONFIRA):
            forca = FORCA_CONFIRA
        elif forca_txt == FORCA_CORRIGIR:
            forca = FORCA_CORRIGIR
        else:
            forca = None
        ach = {"id": m.group(1), "at": m.group(2), "veredito": m.group(3).strip(), "forca": forca,
               "forca_txt": forca_txt, "regras": [], "decisao": None}
        if T.tipos:
            ach["tipo"] = None if sem_tipo else m.group(4).strip()
            ach["motivo_rec"] = item_do_achado(b, "Motivo da recomendação")
            ach["premissa"] = item_do_achado(b, "Premissa sugerida")
        mr = re.search(r"^\s*-\s*\*\*Regras:\*\*(.*)$", b, re.M)
        if mr:
            ach["regras"] = ids_de(mr.group(1))
            ach["regras_linha"] = mr.group(1)
        if T.conflito:
            ach["leituras"] = [(x.group(1), x.group(2).strip(), x.group(3).strip()) for x in RE_LEITURA.finditer(b)]
        md = re.search(r"^\s*-\s*\*\*Decisão:\*\*(.*)$", b, re.M)
        if md:
            ach["decisao"] = ler_decisao(md.group(1))
        d["achados"].append(ach)

    corpo_v = sec.get("Vereditos por AT")
    if corpo_v is None:
        d["vereditos"] = None
    else:
        for l in corpo_v.splitlines():
            celulas = [c.strip() for c in l.strip().strip("|").split("|")] if l.strip().startswith("|") else []
            if len(celulas) < 2 or not re.fullmatch(r"\**AT-\d+\**", celulas[0]):
                continue
            d["vereditos"].append({
                "at": celulas[0].strip("*"),
                "veredito": celulas[1].strip("*").strip(),
                "regras": ids_de(celulas[2]) if len(celulas) > 2 else [],
                "achado": celulas[3] if len(celulas) > 3 else "",
            })
    if T.data_base:
        d["data_revisao"] = cabecalho(texto, "Data da revisão")
        d["data_base"] = cabecalho(texto, "Data-base")
        depois_titulo = [l for l in texto.splitlines()[1:] if l.strip()]
        d["primeira_linha"] = depois_titulo[0] if depois_titulo else ""
    if T.frase_final:
        ultimas = [l.strip().strip("*").strip() for l in texto.splitlines() if l.strip()]
        d["frase_final"] = bool(ultimas) and ultimas[-1] == FRASE_FINAL
    return d, prob


def sem_linhas_de_revisao(texto):
    """O DEFINE sem o que os passos 11 a 14 escrevem nele, fora de cerca: as linhas da tabela do Technical Context e o
    marcador de revisão que não rodou."""
    out, cerca, secao = [], False, False
    for l in texto.splitlines(keepends=True):
        if re.match(r"\s*(```|~~~)", l):
            cerca = not cerca
        elif not cerca and re.match(r"#{1,2}\s", l):   # um título # (Anexo) também fecha o Technical Context
            secao = bool(re.match(r"##\s+Technical Context\b", l))
        elif not cerca and secao and l.lstrip().startswith("|"):
            nome = l.strip().strip("|").split("|")[0].strip().strip("*").strip()
            if nome in T.linhas_de_revisao:
                continue
        out.append(l if cerca else RE_MARCADOR_DE_REVISAO.sub("", l))
    return "".join(out)


def alarme(define_txt):
    """Termos do alarme achados no DEFINE, sem as linhas das próprias revisões e sem a exceção do órgão (quando o tema
    tem uma). É a mesma regra do verbo `alarme`, do N.A. e do "fora da jurisdição"."""
    define_txt = sem_linhas_de_revisao(define_txt)
    norm = sem_acento(define_txt)
    achados = []
    for rotulo, padrao in T.alarme:
        # entre as palavras do termo vale qualquer espaço, inclusive a quebra de linha
        flexivel = padrao.replace(" ", r"\s+")
        for m in re.finditer(rf"(?<![\w]){flexivel}(?![\w])", norm):
            if T.alarme_excecao and rotulo == T.alarme_excecao and receita_orgao(define_txt, norm, m.start(), m.end()):
                continue
            achados.append(rotulo)
            break
    return achados


def excecao_do_motivo(motivo, define_txt, termos):
    """A única saída do N.A. com termo do alarme (tema.alarme.excecao_motivo): o motivo é o do tema, o DEFINE cita uma das
    palavras exigidas e todo termo achado serve também ao assunto que não é o da skill."""
    if not T.exc_motivo or (motivo or "").strip() != T.exc_motivo:
        return False
    norm = sem_acento(sem_linhas_de_revisao(define_txt))
    cita = any(re.search(rf"(?<!\w){re.escape(x)}(?!\w)", norm) for x in T.exc_exige)
    return cita and all(t in T.exc_comuns for t in termos)


def ler_define(caminho):
    try:
        return ler(caminho)
    except (OSError, UnicodeDecodeError) as e:
        uso(f"não consegui ler o DEFINE {caminho}: {e}")


def cmd_alarme(args):
    """Sem base nem escopo, sem gravar. A palavra final decide; o exit só diz se o DEFINE foi lido."""
    if len(args) != 1:
        uso(f"{T.script} alarme <define>")
    termos = alarme(ler_define(args[0]))
    sair(EXIT_OK, f"ALARME — {len(termos)} termo(s)" if termos else "SEM ALARME", [f"termo: {x}" for x in termos])


def receita_orgao(orig, norm, ini, fim):
    """Só o termo seguido de um dos órgãos do tema (Federal, Estadual, Municipal) é o órgão; todo outro dispara."""
    seguinte = re.match(r"\s+(\w+)", norm[fim:])
    return bool(seguinte) and seguinte.group(1) in T.orgaos


def jurisdicao_ok(relatorio_txt, define_txt):
    """(ok, motivo): a linha `**Jurisdição:** "<trecho>"` cita um trecho literal do DEFINE que nomeia país ou órgão
    estrangeiro da lista do tema."""
    valor = cabecalho(relatorio_txt, "Jurisdição")
    if valor is None:
        return False, "falta a linha **Jurisdição:**"
    m = re.fullmatch(r'["“](.+)["”]', valor.strip())
    if not m or not m.group(1).strip():
        return False, 'a linha **Jurisdição:** não traz o trecho entre aspas'
    junta = lambda t: re.sub(r"\s+", " ", t).strip()
    trecho = junta(m.group(1))
    if trecho not in junta(define_txt):
        return False, f'o trecho "{trecho}" não está no DEFINE'
    norm = sem_acento(trecho, caixa=True)
    for nome in T.jurisdicoes:
        padrao = r"\s+".join(re.escape(p) for p in sem_acento(nome, caixa=True).split())
        for achado in re.finditer(rf"(?<!\w){padrao}(?!\w)", norm):
            if nome not in T.homonimos:
                return True, None
            antes = re.search(r"(?:^|\s)(\w+)\s+$", norm[:achado.start()])
            if antes and antes.group(1).lower() in T.forma_de_pais:
                return True, None
    return False, f'o trecho "{trecho}" não nomeia país ou órgão estrangeiro da lista da skill'


def motivo_sustentado(motivo, regras_citadas, regras, escopo):
    if motivo == "conflito entre fontes":
        return any(regras[r]["conflito_com"] for r in regras_citadas if r in regras)
    if motivo == "premissa ou data não confirmada":
        return any(regras[r]["status"] == "premissa" for r in regras_citadas if r in regras)
    if motivo == "regra que muda no período":
        return any(muda_no_periodo(regras[r], escopo) for r in regras_citadas if r in regras)
    return False


def dias_entre(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def conferir_datas(d, datas, hoje, fase):
    """AT-010: a data-base mais antiga das bases do tema, a idade em dias e o aviso de base velha."""
    prob = []
    validas = sorted(x for x in datas.values() if x)
    if not validas:
        return ["as bases instaladas não têm a linha Data-base: no index.md"]
    for b, x in sorted(datas.items()):
        if not x and b != T.propria:
            prob.append(f"{b}: o index.md não tem a linha Data-base: (sem ela, a idade da base e a data das "
                        "citações não se conferem)")
    mais_antiga = validas[0]
    dr = d.get("data_revisao")
    if not dr or not data_valida(dr.strip()):
        prob.append("falta a linha **Data da revisão:** AAAA-MM-DD")
        return prob
    dr = dr.strip()
    if fase == "revisor" and dr != hoje:
        prob.append(f"Data da revisão {dr}: na fase revisor é o dia de hoje ({hoje}, UTC)")
    idade = dias_entre(mais_antiga, dr)
    m = re.fullmatch(r"(\d{4}-\d{2}-\d{2})\s*·\s*(\d+)\s+dias?", (d.get("data_base") or "").strip())
    if not m or m.group(1) != mais_antiga or int(m.group(2)) != idade:
        prob.append(f"linha Data-base: esperado '{mais_antiga} · {idade} {'dia' if idade == 1 else 'dias'}' "
                    "(a data-base mais antiga das bases e a idade na data da revisão)")
    if T.aviso_dias is not None and idade > T.aviso_dias and not d.get("primeira_linha", "").startswith("> ⚠️ Base com"):
        prob.append(f"base com {idade} dias (mais de {T.aviso_dias}): a 1ª linha depois do título tem de ser o aviso "
                    f"'> ⚠️ Base com {idade} dias: pode haver {T.textos.get('o_que_sai_de_novo', 'nota técnica nova')} "
                    f"depois de {mais_antiga}. …'")
    return prob


def ids_repetidos(achados):
    """Um problema por id que aparece em mais de um achado: o `registrar` só alcança o primeiro."""
    ids = [a["id"] for a in achados]
    return [f"{ids.count(i)} achados com o id {i}: cada achado tem o seu número, e a decisão vai a um só"
            for i in sorted({i for i in ids if ids.count(i) > 1})] if T.trilha_rigida else []


def conferir(relatorio_txt, define_txt, bases, regras, pendentes, escopo, fase, contexto=None):
    """Devolve (problemas, dados do relatório). `contexto` (recursos novos): {datas, hoje, interps, relatorio}."""
    contexto = contexto or {}
    d, prob = ler_relatorio(relatorio_txt)
    prob += ids_repetidos(d["achados"])
    funil_ids = set(funil(regras, escopo))
    res = d["resultado"]

    # a linha das bases não revisadas
    if d["bases"] is not None:
        n, total = len(pendentes), len(bases)
        linha = d["bases"]
        if T.n_bases == 1:
            certa = f"A base ainda não foi revisada por você: {pendentes[0]}." if n else "A base foi revisada por você."
            if linha != certa:
                prob.append(f"linha Bases: esperado '{certa}'")
        elif n:
            if f"{n} das {total} bases ainda não foram revisadas por você" not in linha:
                prob.append(f"linha Bases: esperado '{n} das {total} bases ainda não foram revisadas por você: <nomes>'")
            faltam = [b for b in pendentes if b not in linha]
            if faltam:
                prob.append(f"linha Bases sem o nome de: {', '.join(faltam)}")
        elif "ainda não" in linha or "foram revisadas por você" not in linha:
            prob.append(f"linha Bases: esperado 'As {total} bases foram revisadas por você.'")

    if T.data_base:
        prob += conferir_datas(d, contexto.get("datas", {}), contexto.get("hoje"), fase)
    if T.frase_final and not d.get("frase_final"):
        prob.append(f"falta a última linha '{FRASE_FINAL}'")
    anos = aviso_de_cobertura(regras, escopo)
    if anos and cabecalho(relatorio_txt, "Anos cobertos") != anos:
        prob.append(f"linha Anos cobertos: esperado '**Anos cobertos:** {anos}'")
    if T.cpf:
        prob += conferir_cpf(relatorio_txt, define_txt, contexto)

    if res in ("NAO_SE_APLICA", "FORA_DA_JURISDICAO") and (d["motivo"] or "").strip() in VAZIO:
        prob.append(f"Resultado {res} sem **Motivo:** de 1 linha")

    if T.trilha_rigida and res in ("NAO_SE_APLICA", "FORA_DA_JURISDICAO") and d["achados"]:
        prob.append(f"Resultado {res} não traz achado: {', '.join(a['id'] for a in d['achados'])} → ou é REVISADO, ou o "
                    "achado sai")

    # N.A. com termo do alarme
    if res == "NAO_SE_APLICA":
        termos = alarme(define_txt)
        if termos and not excecao_do_motivo(d["motivo"], define_txt, termos):
            prob.append(f"N.A. recusado: o DEFINE contém termo(s) do alarme: {', '.join(termos)} → revise")

    # fora da jurisdição com termo do alarme exige o trecho do DEFINE que nomeia a outra jurisdição
    if res == "FORA_DA_JURISDICAO":
        termos = alarme(define_txt)
        daqui = [x for x in termos if x in T.jurisdicao_recusa]
        if daqui:
            prob.append(f"fora da jurisdição recusado: o DEFINE trata de {', '.join(daqui)}, que segue a lei brasileira "
                        "mesmo quando a outra parte está em outro país → revise")
        elif termos:
            juris_ok, falta = jurisdicao_ok(relatorio_txt, define_txt)
            if not juris_ok:
                prob.append(f"fora da jurisdição sem o trecho do DEFINE que nomeia o país ({falta}); achei termos "
                            f"{T.textos['termos_juris']}: {', '.join(termos)} → revise o DEFINE ou cite o trecho na "
                            "linha Jurisdição")

    # citação inexistente ou fora do funil
    citadas = []
    for a in d["achados"]:
        citadas += [(rid, a["id"]) for rid in a["regras"]]
    for v in d["vereditos"] or []:
        citadas += [(rid, v["at"]) for rid in v["regras"]]
    links, soltos = d["citadas"]
    familias = {familia(r) for r in regras}
    # os ids de fonte das leituras de um conflito (conflito_com) não são regra: não se conferem como citação
    fontes = {f for r in regras.values() for f in r.get("conflito_com", []) if f not in regras} if T.conflito else set()
    citadas += [(rid, "citada no relatório") for rid in links]
    citadas += [(rid, "citada no relatório") for rid in soltos if familia(rid) in familias and rid not in fontes]
    ruins = {}
    for rid, onde in citadas:
        if rid not in regras:
            ruins.setdefault(rid, f"{rid} não existe em sdd/kb/ do projeto ({onde})")
            continue
        if rid not in funil_ids:
            ruins.setdefault(rid, f"{rid} está fora do funil do escopo ({descreve_escopo(escopo)}) ({onde})")
    prob += list(ruins.values())

    # um veredito por AT
    ats = ats_do_define(define_txt)
    if res == "REVISADO":
        if d["vereditos"] is None:
            prob.append("falta a seção ## Vereditos por AT")
        else:
            por_at = {}
            for v in d["vereditos"]:
                por_at.setdefault(v["at"], []).append(v)
            for at in ats:
                linhas = por_at.get(at, [])
                if not linhas:
                    prob.append(f"{at} sem veredito na tabela Vereditos por AT")
                elif len(linhas) > 1:
                    prob.append(f"{at} com {len(linhas)} vereditos (um só por AT)")
                elif linhas[0]["veredito"] not in VEREDITOS:
                    prob.append(f"{at} com veredito '{linhas[0]['veredito']}' fora de {' · '.join(VEREDITOS)}")
            for at in por_at:
                if at not in ats:
                    prob.append(f"{at} na tabela Vereditos por AT, mas o DEFINE não tem esse AT")

    # achados: forma, força, requisito que falta, decisão
    veredito_at = {v["at"]: v["veredito"] for v in d["vereditos"] or []}
    tocadas = {regras[r]["base"] for v in d["vereditos"] or [] for r in v["regras"] if r in regras}
    tocadas |= {regras[r]["base"] for a in d["achados"] if a["at"] != "novo" for r in a["regras"] if r in regras}
    # a base que vale para todo DEFINE do tema (quando o tema tem uma) conta como tocada
    if d.get("resultado") == "REVISADO" and T.base_sempre_tocada:
        tocadas.add(T.base_sempre_tocada)
    interps = contexto.get("interps") or []
    sits = situacoes(interps, regras) if T.conflito else []
    transicoes = {}
    com_tipo = [a for a in d["achados"] if a.get("tipo")]
    # o relatório anterior aos 3 tipos: só vale já decidido, e só quando nenhum achado tem tipo
    antigo = T.aceita_sem_tipo and fase == "final" and not com_tipo
    if T.tipos and not antigo:
        com_achado = {a["at"] for a in d["achados"]}
        for at, ver in veredito_at.items():
            if ver in ("divergente", "incompleto") and at not in com_achado:
                prob.append(f"{at}: veredito '{ver}' na tabela e sem achado (a correção ou o aprimoramento vai em "
                            "## Achados, para o aluno decidir)")
    for a in d["achados"]:
        nome = f"{a['id']} ({a['at']})"
        if a["veredito"] not in VEREDITOS:
            prob.append(f"{nome}: veredito '{a['veredito']}' fora de {' · '.join(VEREDITOS)}")
        if a["forca"] is None:
            prob.append(f"{nome}: força '{a['forca_txt']}' fora de '{FORCA_CORRIGIR}' | '{FORCA_CONFIRA} — <motivo>'")
        if a["at"] != "novo":
            if res == "REVISADO" and a["at"] not in ats:
                prob.append(f"{nome}: o DEFINE não tem esse AT")
            if a["at"] in veredito_at and veredito_at[a["at"]] != a["veredito"]:
                prob.append(f"{nome}: veredito '{a['veredito']}' diferente do da tabela ('{veredito_at[a['at']]}')")
        if a["veredito"] in ("divergente", "incompleto"):
            if not a["regras"]:
                prob.append(f"{nome}: achado {a['veredito']} sem regra citada na linha **Regras:**")
            fracas = [r for r in a["regras"] if r in regras and
                      (regras[r]["status"] == "premissa" or regras[r]["base"] in pendentes)]
            if fracas and a["forca"] != FORCA_CONFIRA:
                motivo = []
                if any(regras[r]["status"] == "premissa" for r in fracas):
                    motivo.append("regra premissa")
                if any(regras[r]["base"] in pendentes for r in fracas):
                    motivo.append("base PENDENTE DE REVISÃO")
                prob.append(f"{nome}: apoia-se em {' e '.join(motivo)} ({', '.join(fracas)}) e não está marcado "
                            f"'{FORCA_CONFIRA}'")
        if a["at"] == "novo":
            boas = [r for r in a["regras"] if r in funil_ids and regras[r]["base"] in tocadas]
            if not boas:
                prob.append(f"{nome}: requisito que falta precisa citar regra do funil de uma base que algum AT toca "
                            f"({', '.join(sorted(tocadas)) or 'nenhuma base tocada'})")
        if T.tipos and a["tipo"] is None:
            if not antigo:
                prob.append(f"{nome}: achado sem tipo no título (correção · aprimoramento · recomendação)")
        elif T.tipos:
            prob += conferir_tipo(a, nome, regras, escopo, transicoes)
        if T.data_base:
            prob += conferir_data_base_citada(a, nome, regras, contexto.get("datas", {}))
        dec = a["decisao"]
        if dec is None:
            prob.append(f"{nome}: falta a linha **Decisão:**")
            continue
        if fase == "revisor":
            if dec["decisao"] != "pendente":
                prob.append(f"{nome}: na fase revisor a decisão é 'pendente' (quem decide é o aluno), veio '{dec['decisao']}'")
            continue
        incompleto = []
        dec, motivo = dec["decisao"], ("" if dec["motivo"] in VAZIO else dec["motivo"])
        if dec not in DECISOES:
            incompleto.append(f"decisão '{dec}' fora de {' · '.join(DECISOES)}")
        if a["decisao"]["quem"] in VAZIO:
            incompleto.append("sem quem decidiu")
        if not quando_valido(a["decisao"]["quando"]):
            incompleto.append("sem data e hora em UTC (AAAA-MM-DDTHH:MMZ)")
        if dec == "recusar" and not motivo:
            incompleto.append("recusa sem motivo")
        if T.adiar_com_motivo and dec == "adiar" and not motivo and not antigo:
            incompleto.append("adiamento sem motivo")
        if T.conflito and dec == "aplicar" and a.get("leituras"):
            escolhida = a["decisao"].get("leitura", "")
            ids_leitura = [x[1] for x in a["leituras"]]
            if escolhida not in ids_leitura:
                incompleto.append(f"conflito aplicado sem **Leitura escolhida:** entre {', '.join(ids_leitura)}")
            else:
                regra_a = regra_da_leitura_a(a)
                valida = interpretacao_valida(interps, sits, regra_a)
                if valida is None or valida["leitura"] != escolhida:
                    incompleto.append(f"a leitura {escolhida} de {regra_a} não está válida em "
                                      f"sdd/kb/{T.propria}/interpretacoes.md (registre a decisão com `registrar`)")
        if incompleto:
            prob.append(f"{nome}: {'; '.join(incompleto)}")

    if T.conflito:
        prob += conferir_conflitos(d, regras, funil_ids, interps, sits, contexto.get("raiz_kb"))
    if fase == "final":
        if T.tipos:
            prob += conferir_premissas_do_define(define_txt)
        prob += conferir_revisao_anterior(relatorio_txt, contexto.get("raiz"), contexto.get("anteriores") or [])
    return prob, d


def regra_da_leitura_a(a):
    """A regra do conflito é a da Leitura A, em qualquer ordem que as leituras venham no relatório."""
    return next((x[1] for x in a["leituras"] if x[0] == "A"), a["leituras"][0][1])


def conferir_tipo(a, nome, regras, escopo, transicoes):
    """recursos.tipos: o tipo sai do veredito; recomendação só em AT de acordo e por um motivo que a regra sustenta."""
    prob = []
    if a["veredito"] == "fora da base":
        return [f"{nome}: veredito 'fora da base' não tem achado"]
    if a["at"] == "novo" and (a["veredito"], a.get("tipo")) != ("incompleto", "aprimoramento"):
        prob.append(f"{nome}: o requisito que falta (AT novo) é sempre 'incompleto · aprimoramento', "
                    f"não '{a['veredito']} · {a.get('tipo')}'")
    esperado = TIPO_DO_VEREDITO.get(a["veredito"])
    if esperado and a.get("tipo") != esperado:
        prob.append(f"{nome}: tipo '{a.get('tipo')}' não sai do veredito '{a['veredito']}' (esperado '{esperado}')")
    if a.get("tipo") == "recomendação":
        motivo = (a.get("motivo_rec") or "").strip()
        if motivo not in T.motivos:
            prob.append(f"{nome}: recomendação sem **Motivo da recomendação:** entre {' · '.join(T.motivos)}")
        elif not motivo_sustentado(motivo, a["regras"], regras, escopo):
            prob.append(f"{nome}: motivo '{motivo}' não é sustentado pelas regras citadas "
                        f"({', '.join(a['regras']) or 'nenhuma'})")
        if a["forca"] != FORCA_CONFIRA:
            prob.append(f"{nome}: recomendação sem a força '{FORCA_CONFIRA} — <motivo>'")
        if not a.get("leituras") and (a.get("premissa") or "").strip() in VAZIO:
            prob.append(f"{nome}: recomendação sem **Premissa sugerida:** (é o texto que o DEFINE recebe se o aluno aplicar)")
        if motivo == MOTIVO_TRANSICAO:
            transicoes[a["at"]] = transicoes.get(a["at"], 0) + 1
            if transicoes[a["at"]] == 2:
                prob.append(f"{a['at']}: mais de uma recomendação '{MOTIVO_TRANSICAO}' (a transição vai numa só, "
                            "com todas as regras do período)")
    return prob


def conferir_data_base_citada(a, nome, regras, datas):
    """Toda regra de base do tema citada na linha Regras leva a data-base da base; a da base própria, `regra sua`."""
    prob = []
    linha = a.get("regras_linha") or ""
    for rid in a["regras"]:
        if rid not in regras:
            continue
        base = regras[rid]["base"]
        if base == T.propria:
            if "regra sua" not in linha:
                prob.append(f"{nome}: {rid} é regra sua e a linha Regras não diz 'regra sua'")
        elif datas.get(base) and f"data-base {datas[base]}" not in linha:
            prob.append(f"{nome}: {rid} citada sem 'data-base {datas[base]}' na linha Regras")
    return prob


def situacao_da_ficha(raiz, base, fid):
    """O campo `situacao` da ficha do ato na base da regra (ou, se a regra é da base própria, na base do tema que a tem);
    None sem o recurso, sem a ficha ou com ela ilegível."""
    if not T.provisoria or not raiz or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", fid):
        return None
    for b in [base] + (bases_instaladas(raiz) if base == T.propria else []):
        cam = os.path.join(raiz, "sdd", "kb", b, "fontes", "fichas", f"{fid}.md")
        if os.path.isfile(cam):
            try:
                texto, _ = ler_do_aluno(cam)
            except OSError:   # sem permissão de leitura
                return None
            return (campos_do_topo(texto or "") or {}).get("situacao")
    return None


def conferir_conflitos(d, regras, funil_ids, interps, sits, raiz=None):
    """AT-007: AT que cita regra do funil com conflito_com, sem interpretação válida, tem achado com as duas leituras."""
    prob = []
    por_at = {}
    for v in d["vereditos"] or []:
        por_at.setdefault(v["at"], set()).update(v["regras"])
    for a in d["achados"]:
        chave = a["at"] if a["at"] != "novo" else f"novo ({a['id']})"
        por_at.setdefault(chave, set()).update(a["regras"])
    for at, citadas in sorted(por_at.items()):
        for rid in sorted(citadas):
            r = regras.get(rid)
            if not r or rid not in funil_ids or not r["conflito_com"]:
                continue
            if interpretacao_valida(interps, sits, rid) is not None:
                continue
            achados = [a for a in d["achados"] if (a["at"] if a["at"] != "novo" else f"novo ({a['id']})") == at]
            ok = False
            for a in achados:
                ids = {x[1]: x[0] for x in a.get("leituras", [])}
                if ids.get(rid) == "A" and all(f in ids for f in r["conflito_com"]) and a["forca_txt"] == FORCA_CONFLITO:
                    ok = True
                    break
            if not ok:
                prob.append(f"{at}: cita {rid}, que tem conflito entre fontes ({', '.join(r['conflito_com'])}), e não "
                            f"traz achado com 'Leitura A — {rid}', uma leitura para cada fonte e a força "
                            f"'{FORCA_CONFLITO}'")
    for a in d["achados"]:
        for letra, lid, texto in a.get("leituras", []):
            if not texto.strip() or texto.strip() in VAZIO:
                prob.append(f"{a['id']}: a Leitura {letra} — {lid} está vazia (diga o que a fonte diz)")
            r = regras.get(regra_da_leitura_a(a))
            if r is None:
                continue
            if situacao_da_ficha(raiz, r["base"], lid) == "provisoria" and FRASE_PROVISORIA not in sem_acento(texto):
                prob.append(f"{a['id']}: a Leitura {letra} — {lid} vem de decisão provisória: escreva nela que a decisão "
                            "ainda não é definitiva")
    for x, s in zip(interps, sits):
        if s == "incompleta":
            faltam = [c for c in CAMPOS_INTERPRETACAO if not x[c] or x[c] in VAZIO]
            prob.append(f"interpretação incompleta de {x['regra'] or '?'} em sdd/kb/{T.propria}/interpretacoes.md: "
                        + (f"falta {', '.join(faltam)}" if faltam else
                           "a linha tem menos de 9 colunas" if x.get("cortada") else "campo fora da forma")
                        + " (registre a decisão de novo com `registrar`)")
    dup = duplicadas(interps, sits)
    for rid, xs in sorted(dup.items()):
        prob.append(f"interpretação duplicada de {rid}: {' · '.join('leitura ' + x['leitura'] for x in xs)}")
    return prob


def re_bloco_define():
    marca = re.escape(T.textos.get("marcador_define", "revisao"))
    return re.compile(rf"<!-- {marca}:(.+?):inicio -->\n(.*?)<!-- {marca}:\1:fim -->", re.S)


def conferir_premissas_do_define(define_txt):
    """AT-013: toda premissa ou pendência gravada no DEFINE traz o caminho do relatório em que foi decidida."""
    prob = []
    for m in re_bloco_define().finditer(define_txt.replace("\r\n", "\n")):
        rel = m.group(1)
        for l in m.group(2).splitlines():
            if l.startswith("- ") and rel not in l:
                prob.append(f"premissa ou pendência sem o caminho do relatório ({rel}): {l[:80]}")
    return prob


def achar_raiz(relatorio):
    """A pasta mais próxima, subindo, que tem base ou escopo. No tema com CPF basta ter sdd/: o registro de quem manteve o
    número é do projeto do DEFINE, com ou sem base, e nunca do projeto em volta dele."""
    p = os.path.dirname(os.path.abspath(relatorio))
    while True:
        if (T.cpf and os.path.isdir(os.path.join(p, "sdd"))) or os.path.isdir(os.path.join(p, "sdd", "kb")) \
                or os.path.isfile(os.path.join(p, *T.escopo_rel.split("/"))):
            return p
        pai = os.path.dirname(p)
        if pai == p:
            return os.getcwd()
        p = pai


def tirar_opcao(args, nome, padrao=None, flag=False):
    if nome not in args:
        return padrao
    i = args.index(nome)
    if flag:
        del args[i]
        return True
    if i + 1 >= len(args):
        uso(f"{nome} sem valor")
    v = args[i + 1]
    del args[i:i + 2]
    return v


def hoje_utc():
    return datetime.now(timezone.utc).date().isoformat()


def caminho_no_projeto(caminho, raiz):
    """O caminho relativo à raiz, com '/' e os links resolvidos."""
    try:
        return os.path.relpath(canon(caminho), canon(raiz)).replace(os.sep, "/")
    except ValueError:   # Windows: não há caminho relativo entre duas unidades (C: e D:)
        uso(f"{caminho} está em outro disco, fora do projeto ({raiz}): copie o arquivo para o projeto e rode de novo")


def contexto_de(raiz, bases, hoje, relatorio=None, define=None):
    ctx = {"hoje": hoje, "raiz_kb": raiz}
    if define and T.cpf:   # só o registro do CPF mantido usa o caminho; o tema sem ele aceita o DEFINE de outro disco
        ctx["define"] = caminho_no_projeto(define, raiz)
    if T.data_base:
        ctx["datas"] = {b: data_base_de(raiz, b) for b in bases}
    if T.conflito:
        ctx["interps"] = ler_interpretacoes(raiz)
    if relatorio:
        ctx["relatorio"] = relatorio
        ctx["raiz"] = raiz
        ctx["anteriores"] = copias_guardadas(raiz, relatorio)
    return ctx


def cmd_conferir(args):
    args = list(args)
    fase = tirar_opcao(args, "--fase", "final")
    raiz = tirar_opcao(args, "--raiz")
    hoje = tirar_opcao(args, "--hoje") if T.data_base else None
    extra = " [--hoje AAAA-MM-DD]" if T.data_base else ""
    if fase not in ("revisor", "final") or len(args) != 2 or (hoje is not None and not data_valida(hoje)):
        uso(f"{T.script} conferir <relatorio> <define> [--fase revisor|final] [--raiz <raiz>]{extra}")
    relatorio, define = args
    for c in (relatorio, define):
        if not os.path.isfile(c):
            uso(f"arquivo inexistente: {c}")
    raiz = raiz or achar_raiz(relatorio)
    escopo = exigir_escopo(raiz)
    bases, regras, pendentes = exigir_bases(raiz)
    ctx = contexto_de(raiz, bases, hoje or hoje_utc(), relatorio, define)
    prob, d = conferir(ler(relatorio), ler(define), bases, regras, pendentes, escopo, fase, ctx)
    if prob:
        sair(EXIT_REPROVADO, f"REPROVADO — {len(prob)} problema(s) (fase {fase})", prob)
    sair(EXIT_OK, f"APROVADO — fase {fase}", [
        f"Resultado {d['resultado']} · {len(d['achados'])} achado(s) · {len(d['vereditos'] or [])} AT(s) com veredito",
    ])


# ── CPF mantido no DEFINE (recursos.cpf) ─────────────────────────────────────────────────────────────────────

CAB_CPF_MANTIDO = "| Quando (UTC) | DEFINE | Números | Quem | Motivo |\n|---|---|---|---|---|\n"


def caminho_cpf_mantido(raiz):
    return os.path.join(raiz, *T.registro_cpf.split("/"))


# A impressão digital do número (F109): o registro do projeto só tem os 2 dígitos finais, e cerca de 10 milhões de CPFs
# dividem cada final. O que distingue dois números fica fora do projeto, no computador de quem decidiu: um arquivo por
# decisão, com os códigos dos CPFs (conta lenta, com um valor sorteado por decisão) e nunca o número.
CPF_ITERACOES, CPF_ITERACOES_TETO = 600_000, 10_000_000
FORMATO_IMPRESSAO = 1


def pasta_das_impressoes(raiz):
    """`$XDG_CONFIG_HOME` ou `~/.config`, mais sdd/cpf-mantido. OSError se o lugar não serve: dentro do projeto, ou atalho."""
    casa = next((c for c in (os.environ.get("HOME") or "", os.path.expanduser("~")) if os.path.isabs(c)), None)
    xdg = os.environ.get("XDG_CONFIG_HOME") or ""
    if not os.path.isabs(xdg) and casa is None:
        raise OSError("não achei a pasta pessoal, onde fica sdd/cpf-mantido")
    do_pacote = os.path.join(os.path.abspath(xdg if os.path.isabs(xdg) else os.path.join(casa, ".config")), "sdd")
    pasta = os.path.join(do_pacote, "cpf-mantido")
    atalho = next((c for c in (do_pacote, pasta) if os.path.islink(c)), None)
    if atalho:
        raise OSError(f"{pasta}: {atalho} é um atalho (link)")
    if dentro(pasta, raiz):
        raise OSError(f"{pasta} fica dentro do projeto")
    return pasta


def arquivo_da_impressao(raiz, r):
    """O nome sai das 5 células da linha: a linha editada à mão procura outro arquivo, que não existe."""
    linha = json.dumps([r[c] for c in ("quando", "define", "numeros", "quem", "motivo")], ensure_ascii=False)
    return os.path.join(pasta_das_impressoes(raiz), hashlib.sha256(linha.encode("utf-8")).hexdigest()[:32] + ".json")


@functools.lru_cache(maxsize=None)
def codigo_do_cpf(numero, sal, iteracoes):
    return hashlib.pbkdf2_hmac("sha256", numero.encode("ascii"), bytes.fromhex(sal), iteracoes).hex()


def ler_impressao(caminho):
    """O conteúdo do arquivo local; None se ele não existe. OSError ou ValueError se é atalho, não se lê ou está fora da
    forma (repetições de menos ou de mais, inclusive)."""
    if not os.path.lexists(caminho):
        return None
    if os.path.islink(caminho) or not os.path.isfile(caminho):
        raise OSError(f"{caminho} não é um arquivo comum")
    with open(caminho, "rb") as f:
        dado = json.loads(f.read().decode("utf-8"))
    hexa = lambda v, n: isinstance(v, str) and re.fullmatch(rf"[0-9a-f]{{{n}}}", v)
    if not (isinstance(dado, dict) and dado.get("formato") == FORMATO_IMPRESSAO and type(dado.get("iteracoes")) is int
            and CPF_ITERACOES <= dado["iteracoes"] <= CPF_ITERACOES_TETO and hexa(dado.get("sal"), 32)
            and isinstance(dado.get("codigos"), list) and all(hexa(c, 64) for c in dado["codigos"])):
        raise ValueError(f"{caminho} fora da forma")
    return dado


def guardar_impressao(raiz, r, numeros):
    """Grava os códigos dos números da decisão `r` e devolve o caminho e o que havia nele (None se não existia), para
    `devolver_impressao`. OSError se não grava, ou se no lugar já há um atalho ou um arquivo estragado: nada passa por cima
    dele."""
    caminho = arquivo_da_impressao(raiz, r)
    try:
        havia = ler_impressao(caminho)
    except (OSError, ValueError, RecursionError) as e:
        raise OSError(f"{caminho} já existe e é um atalho, não se lê ou foi alterado; apague-o e rode de novo") from e
    sal = secrets.token_hex(16)
    dado = {"formato": FORMATO_IMPRESSAO, "iteracoes": CPF_ITERACOES, "sal": sal,
            "codigos": sorted(codigo_do_cpf(n, sal, CPF_ITERACOES) for n in numeros)}
    gravar_impressao(caminho, dado)
    return caminho, havia


def devolver_impressao(caminho, havia):
    """Desfaz `guardar_impressao`: a linha não entrou no registro, e o arquivo de uma decisão anterior volta como estava."""
    with contextlib.suppress(OSError):
        if havia is None:
            os.remove(caminho)
        else:
            gravar_impressao(caminho, havia)


def gravar_impressao(caminho, dado):
    """Troca o arquivo local de uma vez, com leitura só para o dono do computador."""
    pasta = os.path.dirname(caminho)
    os.makedirs(pasta, mode=0o700, exist_ok=True)
    if stat.S_IMODE(os.stat(pasta).st_mode) & 0o077:
        os.chmod(pasta, 0o700)
    tmp = f"{caminho}.{secrets.token_hex(4)}.tmp"
    try:
        with os.fdopen(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as f:
            json.dump(dado, f)
        os.replace(tmp, caminho)
    except BaseException:
        with contextlib.suppress(OSError):
            os.remove(tmp)
        raise


def registro_da_linha(celulas):
    """{quando, define, numeros, quem, motivo, mascaras, faltam, completo} de uma linha da tabela do registro."""
    r = dict(zip(("quando", "define", "numeros", "quem", "motivo"), celulas + [""] * 5))
    r["mascaras"] = re.findall(r"\*{3}\.\*{3}\.\*{3}-\d{2}", r["numeros"])
    r["faltam"] = [x for x in ("quem", "motivo") if r[x] in VAZIO] + ([] if quando_valido(r["quando"]) else ["quando"])
    r["completo"] = not r["faltam"]
    return r


def ler_cpf_mantido(raiz):
    """As linhas do registro (`registro_da_linha`), na ordem do arquivo."""
    cam = caminho_cpf_mantido(raiz)
    if not os.path.isfile(cam):
        return []
    with open(cam, encoding="utf-8", errors="replace") as f:
        texto = f.read()
    out = []
    for _, c in linhas_tabela(fora_das_cercas(texto)):
        if c[0] == "Quando (UTC)" or re.fullmatch(r":?-+:?", c[0]):
            continue
        out.append(registro_da_linha(c))
    return out


def falta_da_linha(raiz, r, define_txt):
    """None se a decisão da linha vale para todos os CPFs do texto, com repetição; senão, o motivo em 1 frase."""
    if r["faltam"]:
        return f"uma linha deste DEFINE não vale: falta {', '.join(r['faltam'])}"
    decisao = f"a decisão de {r['quando']}"
    if Counter(m for _, m in cpfs(define_txt)) - Counter(r["mascaras"]):
        return f"{decisao} não cobre todos os números de agora"
    try:
        dado = ler_impressao(arquivo_da_impressao(raiz, r))
        if dado is None:
            return (f"{decisao} não vale neste computador: foi tomada em outro, ou numa versão anterior da skill, ou o arquivo "
                    "local dela foi apagado, ou a linha foi editada depois")
        codigos = [codigo_do_cpf(n, dado["sal"], dado["iteracoes"]) for n in numeros_dos_cpfs(define_txt)]
    except (OSError, ValueError, RecursionError):
        return f"{decisao} não vale: o arquivo local dela não se lê ou foi alterado"
    if Counter(codigos) - Counter(dado["codigos"]):
        return f"{decisao} é de outro número, com os mesmos 2 dígitos finais"
    return None


def registros_que_cobrem(raiz, define_rel, define_txt):
    """As linhas do DEFINE cuja decisão vale para os CPFs do texto, da mais nova à mais antiga."""
    for r in reversed(ler_cpf_mantido(raiz)):
        if r["define"] == define_rel and falta_da_linha(raiz, r, define_txt) is None:
            yield r


def registro_que_cobre(raiz, define_rel, define_txt):
    return next(registros_que_cobrem(raiz, define_rel, define_txt), None)


def valor_cpf_mantido(r):
    """O que a linha **CPF mantido:** do relatório diz de um registro."""
    return f"{len(r['mascaras'])} · {r['quem']} · {r['quando']} · {r['motivo']}"


def linhas_dos_cpfs(achados):
    return [f"linha {n}: {m}" for n, m in achados]


def como_manter():
    return (f"→ troque por um número fictício ou, para manter, registre quem decidiu: {T.script} manter-cpf <define> "
            "--quem <nome> --quando <AAAA-MM-DDTHH:MMZ> --motivo <texto>")


def cpf_no_relatorio(texto):
    return [f"linha {n} do relatório traz um CPF inteiro ({m}): o relatório escreve [CPF] no lugar do número"
            for n, m in cpfs(texto)]


def conferir_cpf(relatorio_txt, define_txt, contexto):
    """Nenhum CPF inteiro no relatório; e, se o DEFINE traz algum, a linha **CPF mantido:** igual a um registro que o
    cobre."""
    prob = cpf_no_relatorio(relatorio_txt)
    achados = cpfs(define_txt)
    if not achados:
        return prob
    raiz, define_rel = contexto.get("raiz_kb"), contexto.get("define")
    aceitas = [valor_cpf_mantido(r) for r in registros_que_cobrem(raiz, define_rel, define_txt)] if raiz else []
    if not aceitas:
        prob.append(f"o DEFINE traz CPF sem registro de quem o manteve ({', '.join(linhas_dos_cpfs(achados))}) "
                    + como_manter())
        return prob + (faltas_do_registro(raiz, define_rel, define_txt) if raiz else [])
    citadas = RE_CPF_MANTIDO.findall(relatorio_txt)
    if len(citadas) != 1 or citadas[0] not in aceitas:
        prob.append(f"linha CPF mantido: esperado, uma vez só, '**CPF mantido:** {aceitas[0]}' (quem a escreve é o "
                    "`fronteira --comparar`)")
    return prob


def citar_no_relatorio(raiz, define_rel, define_txt, r):
    """O relatório pronto que cita uma decisão que não vale mais aqui (tomada em outro computador, por exemplo) passa a citar
    `r`, a que vale: sem isso ele só voltaria a passar com um revisor novo. Devolve a frase da tela, ou None."""
    nome = re.fullmatch(r"DEFINE_(.+)\.md", define_rel.split("/")[-1])
    relatorio = f"sdd/reviews/{T.relatorio}_{nome.group(1) if nome else ''}.md"
    cam = os.path.join(raiz, *relatorio.split("/"))
    if not os.path.isfile(cam) or not dentro(cam, raiz):
        return None
    try:
        texto = ler(cam)
        citadas = RE_CPF_MANTIDO.findall(texto)
        validas = [valor_cpf_mantido(x) for x in registros_que_cobrem(raiz, define_rel, define_txt)]
        if len(citadas) != 1 or citadas[0] in validas:
            return None
        gravar(cam, linha_no_cabecalho(texto, "CPF mantido", valor_cpf_mantido(r)))
    except (OSError, UnicodeDecodeError) as e:
        return f"{relatorio} ainda cita a decisão anterior, e não consegui trocar a linha: {e}. Resolva e rode de novo"
    return f"{relatorio} citava uma decisão que não vale mais aqui: agora cita esta. Os achados não mudaram"


def faltas_do_registro(raiz, define_rel, define_txt):
    """Por que cada linha do registro que fala deste DEFINE não vale para os números de agora."""
    faltas = (falta_da_linha(raiz, r, define_txt) for r in ler_cpf_mantido(raiz) if r["define"] == define_rel)
    return [f"{T.registro_cpf}: {x}" for x in faltas if x]


def exigir_registro_do_cpf(raiz, define_rel, define_txt):
    """Sai 1 se algum CPF do DEFINE não tem registro completo que o cubra, dizendo o que falta; senão, devolve o registro
    (None quando não há CPF)."""
    no_registro, achados = cpfs_do_arquivo(caminho_cpf_mantido(raiz)), cpfs(define_txt)
    if no_registro:
        sair(EXIT_REPROVADO, "CPF NO REGISTRO", [f"{T.registro_cpf} traz um CPF inteiro, escrito à mão"]
             + linhas_dos_cpfs(no_registro) + ["→ apague o número desse arquivo e rode de novo; não despache o revisor"])
    if not achados:
        return None
    r = registro_que_cobre(raiz, define_rel, define_txt)
    if r is None:
        sair(EXIT_REPROVADO, f"CPF SEM DECISÃO — {len(achados)}", linhas_dos_cpfs(achados)
             + faltas_do_registro(raiz, define_rel, define_txt) + [como_manter(), "não despache o revisor"])
    return r


def cmd_cpf(args):
    """Quantos CPFs válidos o DEFINE traz, e em que linha. Não grava, e nunca mostra o número inteiro. Com --exigir, só
    sai 0 se não há CPF ou se todos têm quem decidiu mantê-los: é a pergunta de antes de qualquer revisor."""
    args = list(args)
    raiz, exigir = tirar_opcao(args, "--raiz"), tirar_opcao(args, "--exigir", flag=True)
    if len(args) != 1:
        uso(f"{T.script} cpf <define> [--exigir] [--raiz <raiz>]")
    define = args[0]
    define_txt = ler_define(define)
    achados = cpfs(define_txt)
    if exigir:
        raiz = raiz or achar_raiz(define)
        r = exigir_registro_do_cpf(raiz, caminho_no_projeto(define, raiz), define_txt)
        if r:
            sair(EXIT_OK, f"CPF DECIDIDO — {len(achados)}", linhas_dos_cpfs(achados) + [
                f"já mantido por {r['quem']} em {r['quando']}: {r['motivo']}"])
    if not achados:
        sair(EXIT_OK, "SEM CPF", ["nenhum CPF válido no DEFINE"])
    raiz = raiz or achar_raiz(define)
    define_rel = caminho_no_projeto(define, raiz)
    r = registro_que_cobre(raiz, define_rel, define_txt)
    sair(EXIT_OK, f"CPF NO DEFINE — {len(achados)}", linhas_dos_cpfs(achados) + (
        [f"já mantido por {r['quem']} em {r['quando']}: {r['motivo']}"] if r
        else faltas_do_registro(raiz, define_rel, define_txt) + [como_manter()]))


def cmd_manter_cpf(args):
    """Registra quem decidiu manter o CPF no DEFINE, quando e por quê: uma linha a mais, com os números mascarados. Antes
    dela, guarda no computador, fora do projeto, o código que reconhece os números; sem ele, a linha não entra."""
    args = list(args)
    quem, quando = tirar_opcao(args, "--quem"), tirar_opcao(args, "--quando")
    motivo, raiz = tirar_opcao(args, "--motivo"), tirar_opcao(args, "--raiz")
    if len(args) != 1:
        uso(f"{T.script} manter-cpf <define> --quem <nome> --quando <AAAA-MM-DDTHH:MMZ> --motivo <texto> [--raiz <raiz>]")
    define = args[0]
    erros, limpos = limpar_textos({"--quem": quem, "--motivo": motivo})
    erros += faltas_de_quem_e_quando(limpos["--quem"], quando)
    if not limpos["--motivo"]:
        erros.append("manter o CPF pede --motivo <texto>")
    if erros:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", erros + ["→ corrija e rode de novo; nada foi gravado"])
    define_txt = ler_define(define)
    achados = cpfs(define_txt)
    if not achados:
        sair(EXIT_REPROVADO, "SEM CPF", ["nenhum CPF válido no DEFINE: não há o que manter", "nada foi gravado"])
    raiz = raiz or achar_raiz(define)
    cam = caminho_cpf_mantido(raiz)
    exigir_dentro(raiz, "DECISÃO NÃO GRAVADA", define, cam)
    define_rel = caminho_no_projeto(define, raiz)
    if campo_ruim(define_rel):
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", ["o caminho do DEFINE tem barra vertical, caractere de controle ou mais "
                                                     "de 200 caracteres: renomeie o arquivo", "nada foi gravado"])
    if os.path.lexists(cam) and (os.path.islink(cam) or not os.path.isfile(cam)):
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"{T.registro_cpf} não é um arquivo comum (pasta ou link)",
                                                     "→ troque-o pelo arquivo do registro; nada foi gravado"])
    travar_sdd(raiz, lambda: trava_no_temporario(raiz))   # o projeto pode não ter base nenhuma instalada
    molde = os.path.join(T.skill, *(T.registro_cpf_template or "").split("/"))
    try:
        texto = ler(cam) if os.path.isfile(cam) else ler(molde) if os.path.isfile(molde) else CAB_CPF_MANTIDO
        if cpfs(texto):
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"{T.registro_cpf} traz um CPF inteiro, escrito à mão"]
                 + linhas_dos_cpfs(cpfs(texto)) + ["→ apague o número desse arquivo e rode de novo; nada foi gravado"])
        numeros = f"{len(achados)}: {', '.join(m for _, m in achados)}"
        linha = f"| {quando} | {define_rel} | {numeros} | {limpos['--quem']} | {limpos['--motivo']} |"
        novo = inserir_na_tabela(texto, [linha], "| Quando")
        if novo is None:   # a tabela saiu do arquivo: entra outra no fim, e o que havia fica
            novo = texto.rstrip("\n") + "\n\n" + CAB_CPF_MANTIDO + linha + "\n"
        decisao = registro_da_linha(linhas_tabela(linha)[0][1])
        try:
            local, havia = guardar_impressao(raiz, decisao, numeros_dos_cpfs(define_txt))
        except (OSError, UnicodeError) as e:
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
                f"não consegui guardar, fora do projeto, o código que reconhece o número: {e}",
                "→ rode de novo com permissão para gravar na sua pasta pessoal, ou troque o CPF do DEFINE por [CPF]; nada foi "
                "gravado"])
        try:
            gravar(cam, novo)
        except BaseException:   # sem a linha, o código novo não serve para nada
            devolver_impressao(local, havia)
            raise
    except (OSError, UnicodeDecodeError) as e:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"não consegui gravar {T.registro_cpf}: {e}", "nada foi gravado"])
    no_relatorio = citar_no_relatorio(raiz, define_rel, define_txt, decisao)
    sair(EXIT_OK, f"CPF MANTIDO — {len(achados)}", linhas_dos_cpfs(achados) + [
        f"a decisão ficou em {T.registro_cpf}"] + ([no_relatorio] if no_relatorio else []) + [
        f"o arquivo que reconhece o número, sem trazê-lo, ficou fora do projeto: {local}",
        "apagá-lo é seguro: só faz a pergunta voltar"])


def exigir_cpf_decidido(raiz, define, alvo):
    """Antes da foto: nenhum caminho gravado no estado traz CPF, e todo CPF do DEFINE tem registro que o cobre. Devolve o
    caminho do DEFINE no projeto."""
    if not os.path.isfile(define):
        uso(f"arquivo inexistente: {define}")
    if not dentro(define, raiz):
        uso(f"o DEFINE fica fora da raiz: {define}")
    recusar_cpf_no_comando([raiz, canon(define)] + ([canon(alvo)] if alvo else []) + [p for _, p in pastas_skill(raiz)])
    define_rel = caminho_no_projeto(define, raiz)
    define_txt = ler_define(define)
    achados = cpfs(define_txt)
    no_registro = cpfs_do_arquivo(caminho_cpf_mantido(raiz))   # o motivo dele vai para o relatório
    if no_registro:
        sair(EXIT_REPROVADO, "CPF NO REGISTRO", [f"{T.registro_cpf} traz um CPF inteiro, escrito à mão"]
             + linhas_dos_cpfs(no_registro) + ["→ apague o número desse arquivo e rode de novo; a foto não foi tirada: não "
                                               "despache o revisor"])
    if achados and registro_que_cobre(raiz, define_rel, define_txt) is None:
        sair(EXIT_REPROVADO, "CPF SEM DECISÃO", linhas_dos_cpfs(achados) + faltas_do_registro(raiz, define_rel, define_txt) + [
            como_manter(), "a foto não foi tirada: não despache o revisor"])
    return define_rel


def cpfs_do_arquivo(caminho):
    """Os CPFs inteiros de um arquivo, mesmo fora de UTF-8; vazio se ele não existe ou não se lê."""
    try:
        with open(caminho, "rb") as f:
            return cpfs(f.read().decode("utf-8", errors="replace"))
    except OSError:
        return []


def anotar_cpf_mantido(raiz, define_rel, relatorio):
    """Copia do registro para o relatório quem manteve o CPF. O revisor não escreve esta linha."""
    try:
        define_txt = ler(os.path.join(raiz, *define_rel.split("/")))
        r = registro_que_cobre(raiz, define_rel, define_txt) if cpfs(define_txt) else None
        if r:
            gravar(relatorio, linha_no_cabecalho(ler(relatorio), "CPF mantido", valor_cpf_mantido(r)))
    except (OSError, UnicodeDecodeError) as e:
        sair(EXIT_REPROVADO, "CPF MANTIDO NÃO ANOTADO", [f"não consegui escrever a linha **CPF mantido:** no relatório: {e}"])


# ── fronteira ────────────────────────────────────────────────────────────────────────────────────────────────

IGNORAR_PASTAS = {".git", "node_modules", "__pycache__"}
# o que é do aluno (DEFINE, escopo, bases, relatórios): aí dentro nenhuma pasta é ignorada e o link para pasta é seguido
VIGIADAS = ("sdd",)
# de .git, o que o governanca-fronteira.sh também vigia: branch, índice, configuração, exclude e hooks


def vigiadas():
    """`sdd/` sempre; com `recursos.vigia_tudo`, o projeto inteiro (a skill instalada, node_modules, __pycache__)."""
    return VIGIADAS + (("*",) if T.vigia_tudo else ())


def canon(p):
    return os.path.realpath(os.path.abspath(p))


def sha_do_inventario(cam, rel):
    h = hashlib.sha256()
    try:
        with open(cam, "rb") as f:
            for bloco in iter(lambda: f.read(1 << 20), b""):
                h.update(bloco)
    except OSError as e:
        sair(EXIT_USO, "FRONTEIRA NÃO VERIFICADA", [f"não consegui ler {rel}: {e}"])
    return h.hexdigest()


def inventario(raiz, ignorar, ignorar_pastas=IGNORAR_PASTAS, prefixo="", com_git=True, seguir_links=False,
               _vistas=None, vigiadas=()):
    """{caminho relativo com '/': sha256 | 'link:<destino>[:sha256]'}; `prefixo` vai na frente de cada caminho.

    O link para arquivo guarda também o SHA-256 do que ele aponta, e, com `seguir_links` (as pastas de skill), o link
    para pasta entra no inventário com tudo o que há dentro dela."""
    inv = {}
    vistas = _vistas if _vistas is not None else {canon(raiz)}
    for pasta, dirs, arqs in os.walk(raiz, followlinks=False):
        for dn in list(dirs):
            cam = os.path.join(pasta, dn)
            rel = prefixo + os.path.relpath(cam, raiz).replace(os.sep, "/")
            vigiada = "*" in vigiadas or rel.split("/")[0] in vigiadas
            if dn in ignorar_pastas and not (vigiada and dn != ".git"):
                dirs.remove(dn)
            elif os.path.islink(cam):
                dirs.remove(dn)
                inv[rel] = "link:" + os.readlink(cam)
                alvo = canon(cam)
                if (seguir_links or vigiada) and os.path.isdir(alvo) and alvo not in vistas:
                    vistas.add(alvo)
                    inv.update(inventario(alvo, ignorar, {".git"} if vigiada else ignorar_pastas, rel + "/", False,
                                          True, vistas))
        for fn in arqs:
            cam = os.path.join(pasta, fn)
            if canon(cam) in ignorar:
                continue
            rel = prefixo + os.path.relpath(cam, raiz).replace(os.sep, "/")
            if os.path.islink(cam):
                alvo = canon(cam)
                inv[rel] = "link:" + os.readlink(cam) + (":" + sha_do_inventario(alvo, rel) if os.path.isfile(alvo) else "")
                continue
            inv[rel] = sha_do_inventario(cam, rel)
    if com_git:
        inv.update(inventario_git(raiz))
    return inv


def dentro(caminho, raiz):
    c, r = canon(caminho), canon(raiz)
    return c == r or c.startswith(r.rstrip(os.sep) + os.sep)


def pastas_skill(raiz):
    """A pasta desta skill e a da sdd-kb irmã, quando existem fora da raiz do projeto: o revisor também as alcança em
    ~/.claude/skills ou ~/.codex/skills."""
    out = []
    for nome, pasta in ((T.skill_nome, T.skill), ("sdd-kb", os.path.join(os.path.dirname(T.skill), "sdd-kb"))):
        if os.path.isdir(pasta) and not dentro(pasta, raiz):
            out.append((nome, canon(pasta)))
    return out


def inventario_skills(skills, ignorar):
    """Nas pastas de skill nada é ignorado, nem __pycache__: um .pyc plantado roda no import."""
    inv = {}
    for nome, pasta in sorted(skills.items()):
        if os.path.isdir(pasta):
            inv.update(inventario(pasta, ignorar, ignorar_pastas=(), prefixo=f"@{nome}/", com_git=False,
                                  seguir_links=True))
    return inv


def pastas_git(raiz):
    """(pasta do git desta árvore, pasta comum): numa worktree, `.git` é arquivo e hooks e config ficam na comum."""
    g = os.path.join(raiz, ".git")
    if os.path.isfile(g):
        try:
            with open(g, encoding="utf-8") as f:
                linha = f.read().strip()
        except OSError:
            return None, None
        if not linha.startswith("gitdir:"):
            return None, None
        g = os.path.join(raiz, linha[len("gitdir:"):].strip())
    if not os.path.isdir(g):
        return None, None
    comum = g
    try:
        with open(os.path.join(g, "commondir"), encoding="utf-8") as f:
            comum = os.path.join(g, f.read().strip())
    except OSError:
        pass
    return g, comum


def inventario_git(raiz):
    """O que de .git o revisor poderia mudar para agir depois: branch, índice, configuração, exclude e hooks."""
    g, comum = pastas_git(raiz)
    if not g:
        return {}
    alvos = [(os.path.join(g, n), ".git/" + n) for n in ("HEAD", "index")]
    alvos += [(os.path.join(comum, n), ".git/" + n) for n in ("config", "info/exclude")]
    hooks = os.path.join(comum, "hooks")
    if os.path.isdir(hooks):
        alvos += [(os.path.join(hooks, n), ".git/hooks/" + n) for n in sorted(os.listdir(hooks))]
    inv = {}
    for cam, rel in alvos:
        if os.path.islink(cam):
            alvo = canon(cam)
            inv[rel] = "link:" + os.readlink(cam) + (":" + sha_do_inventario(alvo, rel) if os.path.isfile(alvo) else "")
        elif os.path.isfile(cam):
            try:
                inv[rel] = sha_arquivo(cam)
            except OSError as e:
                sair(EXIT_USO, "FRONTEIRA NÃO VERIFICADA", [f"não consegui ler {rel}: {e}"])
    return inv


def sha_arquivo(caminho):
    with open(caminho, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def copias_guardadas(raiz, relatorio):
    """As cópias do relatório em sdd/reviews/historico/, da mais antiga à mais nova (a data está no nome)."""
    pasta = os.path.join(raiz, *PASTA_HISTORICO)
    nome = re.escape(os.path.splitext(os.path.basename(relatorio))[0])
    if not os.path.isdir(pasta):
        return []
    return [os.path.join(pasta, f) for f in sorted(os.listdir(pasta))   # link quebrado não é cópia que se lê
            if re.fullmatch(nome + r"--\d{8}T\d{6}Z-[0-9a-f]{8}\.md", f) and os.path.isfile(os.path.join(pasta, f))]


def guardar_decididos(raiz, relatorio=None):
    """Antes de um revisor regravar o relatório: cópia fiel de cada um que já tem achado decidido (o indicado, ou todos
    os do tema). Devolve os caminhos relativos das cópias novas; sem conseguir guardar, levanta OSError."""
    pasta_reviews = os.path.join(raiz, "sdd", "reviews")
    if relatorio:
        alvos = [relatorio] if os.path.isfile(relatorio) else []
    else:
        nomes = sorted(os.listdir(pasta_reviews)) if os.path.isdir(pasta_reviews) else []
        alvos = [os.path.join(pasta_reviews, f) for f in nomes if f.startswith(T.relatorio + "_") and f.endswith(".md")]
    novas, criadas = [], []
    try:
        _guardar(raiz, alvos, novas, criadas)
    except (OSError, UnicodeDecodeError):
        for c in criadas:   # recusa sem mudar nada: as cópias desta chamada saem
            try:
                os.remove(c)
            except OSError:
                pass
        raise
    return novas


def _guardar(raiz, alvos, novas, criadas):
    for alvo in alvos:
        with open(alvo, "rb") as f:
            dados = f.read()
        legivel = dados.decode("utf-8", errors="replace")
        if not RE_DECIDIDO.search(legivel):
            continue
        if T.cpf and cpfs(legivel):
            raise CpfInteiro("; ".join(cpf_no_relatorio(legivel)))
        sha = hashlib.sha256(dados).hexdigest()
        if any(sha_arquivo(c) == sha for c in copias_guardadas(raiz, alvo)):
            continue
        pasta = os.path.join(raiz, *PASTA_HISTORICO)
        if not dentro(pasta, raiz):
            raise OSError(f"{'/'.join(PASTA_HISTORICO)} aponta para fora do projeto")
        os.makedirs(pasta, exist_ok=True)
        agora = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        copia = os.path.join(pasta, f"{os.path.splitext(os.path.basename(alvo))[0]}--{agora}-{sha[:8]}.md")
        gravar(copia, dados.decode("utf-8"))
        criadas.append(copia)
        if sha_arquivo(copia) != sha:
            raise OSError(f"a cópia {copia} não ficou igual ao relatório")
        novas.append(os.path.relpath(copia, raiz).replace(os.sep, "/"))


def decisoes_legiveis(texto):
    """{(achado, decisão com quem, quando e motivo)} do relatório, a vigente e as anteriores."""
    out, achado = set(), None
    for l in texto.splitlines():
        m = re.match(r"###\s+(A\d+)\s", l)
        if m:
            achado = m.group(1)
        m = re.match(r"\s*-\s*\*\*Decisão(?: anterior)?:\*\*\s*(.*?)\s*$", l)
        if m and m.group(1).startswith(DECISOES):
            out.add((achado, m.group(1)))
    return out


def linha_no_cabecalho(texto, rotulo, valor):
    """O relatório com a linha **<rotulo>:** trocada ou, se falta, posta depois da linha DEFINE ou Resultado."""
    fim = "\r\n" if "\r\n" in texto else "\n"
    linha = f"**{rotulo}:** {valor}"
    ja_tem = re.compile(rf"^\*\*{re.escape(rotulo)}:\*\*.*$", re.M)
    if ja_tem.search(texto):
        return ja_tem.sub(lambda m: linha + ("\r" if m.group(0).endswith("\r") else ""), texto, count=1)
    m = re.search(r"^\*\*(?:DEFINE|Resultado):\*\*.*\n", texto, re.M)
    if not m:
        return texto.rstrip("\r\n") + fim + fim + linha + fim
    return texto[:m.end()] + linha + fim + texto[m.end():]


def conferir_revisao_anterior(texto, raiz, copias):
    """AT-014: o relatório que tomou o lugar de um já decidido cita a cópia guardada, e ela existe."""
    m = RE_REVISAO_ANTERIOR.search(texto)
    if m:
        citada = m.group(1).strip().strip("`")
        existe = any(os.path.relpath(c, raiz).replace(os.sep, "/") == citada for c in copias) if raiz else True
        return [] if existe else [f"a linha **Revisão anterior:** cita um arquivo que não existe: {citada or '(vazia)'}"]
    # se toda decisão da cópia ainda se lê aqui (o revisor novo não chegou a gravar), nada se perdeu
    aqui = decisoes_legiveis(texto)
    outras = [c for c in copias if not decisoes_legiveis(ler(c)) <= aqui]
    if not outras:
        return []
    return ["falta a linha **Revisão anterior:** com o caminho da versão já decidida: "
            + os.path.relpath(outras[-1], raiz).replace(os.sep, "/")]


def cmd_fronteira(args):
    args = list(args)
    selo = tirar_opcao(args, "--selo")
    define = tirar_opcao(args, "--define") if T.cpf else None
    if args[:1] == ["--snapshot"] and len(args) in (3, 4):
        raiz, estado = args[1], args[2]
        alvo = args[3] if len(args) == 4 else None
        if not os.path.isdir(raiz):
            uso(f"raiz inexistente: {raiz}")
        if not os.path.isdir(os.path.dirname(os.path.abspath(estado))):
            uso(f"pasta do arquivo de estado inexistente: {estado}")
        r = canon(raiz)
        if alvo and not dentro(alvo, r):
            uso(f"o relatório fica fora da raiz: {alvo}")
        if T.cpf and dentro(estado, r):   # ele leva o sal e o código de cada nome com CPF: não pode ir ao git do projeto
            uso(f"o arquivo de estado fica fora do projeto, numa pasta temporária do sistema: {estado}")
        if T.cpf and not define:
            uso(f"{T.script} fronteira --snapshot <raiz> <arquivo-estado> [<relatorio>] --define <define>")
        define_rel = exigir_cpf_decidido(r, define, alvo) if T.cpf else None
        try:
            guardadas = guardar_decididos(r, alvo)
        except CpfInteiro as e:
            sair(EXIT_REPROVADO, "CPF NO RELATÓRIO", [
                str(e), "→ apague o número do relatório já decidido e rode de novo; a foto não foi tirada: não despache o revisor"])
        except (OSError, UnicodeDecodeError) as e:
            sair(EXIT_REPROVADO, "DECISÃO ANTERIOR NÃO GUARDADA", [
                f"o relatório já decidido não pôde ser copiado para {'/'.join(PASTA_HISTORICO)}/: {e}",
                "libere a escrita e rode de novo; a foto não foi tirada: não despache o revisor"])
        skills = {}
        for nome, pasta in pastas_skill(r):
            skills[nome] = pasta
        inv = inventario(r, {canon(estado)}, vigiadas=vigiadas())
        inv.update(inventario_skills(skills, {canon(estado)}))
        dado = {"formato": 1, "raiz": r, "skills": skills, "arquivos": inv}
        if T.cpf:
            dado["define"], dado["sal"] = define_rel, secrets.token_hex(16)
            dado["arquivos"] = sem_cpf_nos_nomes(inv, dado["sal"])
        texto = json.dumps(dado, ensure_ascii=False, sort_keys=True, indent=0)
        with open(estado, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto + "\n")
        s = sha_arquivo(estado)
        linhas = [f"{len(inv)} arquivo(s) no estado"] + [f"versão já decidida guardada em {c}" for c in guardadas]
        if skills:
            linhas.append(f"pastas de skill vigiadas fora do projeto: {', '.join(skills[n] for n in sorted(skills))}")
        sair(EXIT_OK, "SNAPSHOT GRAVADO", linhas + [
            f"selo: {s}",
            f"skill: {sha_arquivo(os.path.abspath(T.entrada))}",
            "confira o sha da skill com uma ferramenta do sistema (shasum -a 256 / certutil -hashfile … SHA256) antes do --comparar",
            "guarde o selo na conversa e devolva-o em --comparar --selo; despache o revisor",
        ])
    if args[:1] == ["--comparar"] and len(args) == 4:
        raiz, estado, relatorio = args[1], args[2], args[3]
        if not selo:
            uso("fronteira --comparar <raiz> <arquivo-estado> <relatorio> --selo <selo>")
        if not os.path.isfile(estado):
            sair(EXIT_REPROVADO, "ESTADO DA FRONTEIRA ALTERADO", [f"o arquivo de estado sumiu: {estado}",
                                                                 "descarte a revisão e despache um revisor novo"])
        selo_lido = sha_arquivo(estado)
        if selo_lido != selo:
            sair(EXIT_REPROVADO, "ESTADO DA FRONTEIRA ALTERADO", [
                "o selo do arquivo de estado não é o que o --snapshot imprimiu: alguém reescreveu o estado",
                "descarte a revisão e despache um revisor novo"])
        try:
            antes = json.loads(ler(estado))
        except ValueError:
            sair(EXIT_REPROVADO, "ESTADO DA FRONTEIRA ALTERADO", ["arquivo de estado ilegível"])
        r = canon(raiz)
        if T.cpf and not ("sal" in antes and "define" in antes):
            sair(EXIT_REPROVADO, "ESTADO DA FRONTEIRA ALTERADO", ["o estado não é o que o --snapshot desta skill grava",
                                                                 "descarte a revisão e despache um revisor novo"])
        if antes.get("raiz") != r:
            uso(f"o estado foi gravado para outra raiz ({antes.get('raiz')})")
        perm_abs = canon(relatorio)
        if not perm_abs.startswith(r + os.sep):
            uso(f"o relatório fica fora da raiz: {relatorio}")
        permitido = os.path.relpath(perm_abs, r).replace(os.sep, "/")
        skills = antes.get("skills") if isinstance(antes.get("skills"), dict) else {}
        a, d = antes.get("arquivos", {}), inventario(r, {canon(estado)}, vigiadas=vigiadas())
        d.update(inventario_skills(skills, {canon(estado)}))
        if T.cpf:
            d = sem_cpf_nos_nomes(d, antes["sal"])
        fora = []
        # o link da pasta irmã trocado, ou a sdd-kb criada durante a revisão, muda o que se carrega; o estado guarda o
        # destino de cada pasta, e ele não pode mudar
        atuais = dict(pastas_skill(r))
        for nome in sorted(set(skills) | set(atuais)):
            if skills.get(nome) != atuais.get(nome):
                tipo = "criado" if nome not in skills else "apagado" if nome not in atuais else "alterado"
                fora.append(f"{tipo}: @{nome}/ (a pasta da skill fora do projeto mudou de lugar)")
        for rel in sorted(set(a) | set(d)):
            if a.get(rel) == d.get(rel):
                continue
            if rel == permitido and not str(d.get(rel, "")).startswith("link:") and not str(a.get(rel, "")).startswith("link:"):
                continue
            tipo = "criado" if rel not in a else "apagado" if rel not in d else "alterado"
            fora.append(f"{tipo}: {rel}")
        if fora:
            fim = ["nada foi apagado: confira cada arquivo, descarte a revisão e avise o aluno"]
            mexidas = sorted({l.split(": ", 1)[1].split("/", 1)[0][1:] for l in fora if ": @" in l})
            if mexidas:
                fim.insert(0, f"🛑 a revisão mexeu na própria skill ({', '.join(skills.get(n, n) for n in mexidas)}). "
                              "Nada foi apagado; a revisão foi descartada. Reinstale a skill antes de revisar de novo.")
            sair(EXIT_REPROVADO, f"ESCRITA FORA DO PERMITIDO — {len(fora)} arquivo(s)", fora + fim)
        mudou = a.get(permitido) != d.get(permitido)
        inteiros = cpfs_do_arquivo(perm_abs) if T.cpf and mudou else []
        if inteiros:   # nada se escreve num relatório com CPF inteiro: quem o reprova é o `conferir`, no passo seguinte
            sair(EXIT_OK, "SÓ O RELATÓRIO MUDOU", [
                f"permitido: {permitido}", "o relatório traz um CPF inteiro: nenhuma linha foi escrita nele, e o conferir o reprova"]
                + linhas_dos_cpfs(inteiros))
        copias = copias_guardadas(r, perm_abs)
        if mudou and copias and os.path.isfile(perm_abs):
            # a cópia do relatório que estava lá na foto de antes; sem ela, a mais nova (o nome começa pela hora)
            exata = [c for c in copias if sha_arquivo(c) == a.get(permitido)]
            copia_rel = os.path.relpath((exata or copias)[-1], r).replace(os.sep, "/")
            try:
                gravar(perm_abs, linha_no_cabecalho(ler(perm_abs), "Revisão anterior", copia_rel))
            except (OSError, UnicodeDecodeError) as e:
                sair(EXIT_REPROVADO, "REVISÃO ANTERIOR NÃO CITADA", [
                    f"não consegui escrever a linha **Revisão anterior:** em {permitido}: {e}",
                    f"a versão já decidida está em {copia_rel}"])
        if T.cpf and mudou and os.path.isfile(perm_abs):
            anotar_cpf_mantido(r, antes["define"], perm_abs)
        sair(EXIT_OK, "SÓ O RELATÓRIO MUDOU" if mudou else "NADA MUDOU", [f"permitido: {permitido}"])
    uso(f"{T.script} fronteira --snapshot <raiz> <arquivo-estado> [<relatorio>]{' --define <define>' if T.cpf else ''} | "
        "--comparar <raiz> <arquivo-estado> <relatorio> --selo <selo>")


# ── gabarito ─────────────────────────────────────────────────────────────────────────────────────────────────

def normalizar_nome(nome):
    return re.sub(r"\s+", " ", sem_acento(nome)).strip()


def hash_nome(nome):
    dig = hashlib.sha256(normalizar_nome(nome).encode("utf-8")).digest()
    return base64.b32encode(dig).decode("ascii").rstrip("=")


def janelas(texto):
    norm = sem_acento(texto)
    tok_a = [t.strip(".,;:!?()[]{}\"'`*_|<>/\\“”‘’«»") for t in norm.split()]
    tok_a = [t for t in tok_a if t]
    tok_b = re.findall(r"\w+", norm)
    for toks in (tok_a, tok_b):
        for i in range(len(toks)):
            for n in range(1, 5):
                if i + n <= len(toks):
                    yield " ".join(toks[i:i + n])


def cnpj_valido(n):
    if len(n) != 14 or len(set(n)) == 1:
        return False
    p1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    d1 = _dv(n[:12], p1)
    d2 = _dv(n[:12] + str(d1), [6] + p1)
    return n[12:] == f"{d1}{d2}"


def documentos_validos(texto):
    achados = []
    for m in re.finditer(r"(?<![\d./-])\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2}(?![\d/-])", texto):
        if cnpj_valido(re.sub(r"\D", "", m.group())):
            achados.append(f"CNPJ válido: {m.group()}")
    for m in re.finditer(r"(?<![\d./-])\d{3}\.?\d{3}\.?\d{3}-?\d{2}(?![\d/-])", texto):
        if cpf_valido(re.sub(r"\D", "", m.group())):
            achados.append(f"CPF válido: {m.group()}")
    return achados


def como_lista(v):
    return v if isinstance(v, list) else [v]


def bate_esperado(esp, d, regras):
    base = esp["base"]
    # "veredito" (e, com tipos, "at", "tipo", "motivo" e "regra") é um texto ou uma lista de valores aceitos
    aceitos = como_lista(esp["veredito"])
    de_base = lambda ids: any(r in regras and regras[r]["base"] == base for r in ids)
    extras = any(k in esp for k in ("tipo", "motivo", "regra"))

    def achado_bate(a):
        if "tipo" in esp and a.get("tipo") not in como_lista(esp["tipo"]):
            return False
        if "motivo" in esp and (a.get("motivo_rec") or "").strip() not in como_lista(esp["motivo"]):
            return False
        return True

    for at in como_lista(esp["at"]):
        if at == "novo":
            if any(a["at"] == "novo" and a["veredito"] in aceitos and de_base(a["regras"]) and achado_bate(a)
                   and ("regra" not in esp or set(a["regras"]) & set(como_lista(esp["regra"])))
                   for a in d["achados"]):
                return True
            continue
        linhas = [v for v in d["vereditos"] or [] if v["at"] == at]
        if len(linhas) != 1 or linhas[0]["veredito"] not in aceitos:
            continue
        ids = list(linhas[0]["regras"])
        for a in d["achados"]:
            if a["at"] == at:
                ids += a["regras"]
        if not de_base(ids):
            continue
        if not extras:
            return True
        if "regra" in esp and not set(ids) & set(como_lista(esp["regra"])):
            continue
        if ("tipo" in esp or "motivo" in esp) and not any(a["at"] == at and achado_bate(a) for a in d["achados"]):
            continue
        return True
    return False


def cmd_gabarito(args):
    args = list(args)
    nome = tirar_opcao(args, "--hash")
    if nome is not None:
        if args:
            uso(f'{T.script} gabarito --hash "<nome>"')
        print(hash_nome(nome))
        sys.exit(EXIT_OK)
    if len(args) != 1:
        uso(f"{T.script} gabarito <evals>")
    evals = os.path.abspath(args[0])
    try:
        gab = json.loads(ler(os.path.join(evals, "gabarito.json")))
    except (OSError, ValueError) as e:
        sair(EXIT_REPROVADO, "GABARITO ILEGÍVEL", [str(e)])
    semente_cam = os.environ.get(T.var_semente) or os.path.join(os.path.dirname(evals), *T.semente_rel.split("/"))
    semente = carregar_semente(semente_cam)
    proibidos = set(gab.get("proibidos", []))
    prob, ok = [], 0
    tmp = tempfile.mkdtemp(prefix=f"{T.tmp}gabarito-")
    try:
        kb = os.path.join(tmp, "sdd", "kb")
        for rel, texto in semente["arquivos"].items():
            gravar(os.path.join(kb, *rel.split("/")), texto)
        for caso, spec in sorted(gab.get("casos", {}).items()):
            pasta = os.path.join(evals, "casos", caso)
            rel_cam = os.path.join(evals, "relatorios", f"{caso}.md")
            faltas = [c for c in (os.path.join(pasta, "DEFINE.md"), os.path.join(pasta, T.escopo_arquivo), rel_cam)
                      if not os.path.isfile(c)]
            if faltas:
                prob.append(f"{caso}: falta {', '.join(os.path.relpath(c, evals) for c in faltas)}")
                continue
            destino_escopo = os.path.join(tmp, *T.escopo_rel.split("/"))
            os.makedirs(os.path.dirname(destino_escopo), exist_ok=True)
            shutil.copyfile(os.path.join(pasta, T.escopo_arquivo), destino_escopo)
            if T.propria:   # a base própria do caso (só a dele: a de um caso não vaza para o outro)
                shutil.rmtree(os.path.join(kb, T.propria), ignore_errors=True)
                if os.path.isdir(os.path.join(pasta, T.propria)):
                    shutil.copytree(os.path.join(pasta, T.propria), os.path.join(kb, T.propria))
            bases, regras, pendentes = carregar_kb(tmp)
            escopo, f_esc = ler_escopo(tmp)
            if escopo is None:
                prob.append(f"{caso}: escopo do caso incompleto: {'; '.join(f_esc)}")
                continue
            define_txt, rel_txt = ler(os.path.join(pasta, "DEFINE.md")), ler(rel_cam)
            ctx = {}
            if T.data_base or T.conflito:
                data_rel = (cabecalho(rel_txt, "Data da revisão") or "").strip()
                ctx = contexto_de(tmp, bases, data_rel if data_valida(data_rel) else hoje_utc())
            p_caso, d = conferir(rel_txt, define_txt, bases, regras, pendentes, escopo, "revisor", ctx)
            p_caso = [f"conferir: {p}" for p in p_caso]
            if d["resultado"] not in como_lista(spec.get("resultado")):
                esperado = spec.get("resultado")
                esperado = " ou ".join(esperado) if isinstance(esperado, list) else esperado
                p_caso.append(f"Resultado {d['resultado']}, esperado {esperado}")
            if T.conferido and spec.get("real") and spec.get("esperados") and \
                    (spec.get("conferido_por") or "").strip() in VAZIO + ("PENDENTE DE REVISÃO",):
                p_caso.append("caso real com achados esperados sem conferido_por (quem conferiu como contador)")
            for esp in spec.get("esperados", []):
                if not bate_esperado(esp, d, regras):
                    ver = esp["veredito"] if isinstance(esp["veredito"], str) else " ou ".join(esp["veredito"])
                    at = esp["at"] if isinstance(esp["at"], str) else " ou ".join(esp["at"])
                    p_caso.append(f"achado esperado ausente: {at} · {ver} · {esp['base']}")
            if spec.get("real"):
                textos = [(os.path.join("casos", caso, n), ler(os.path.join(pasta, n))) for n in sorted(os.listdir(pasta))
                          if os.path.isfile(os.path.join(pasta, n))]
                textos.append((os.path.join("relatorios", f"{caso}.md"), rel_txt))
                for onde, t in textos:
                    if any(hash_nome(j) in proibidos for j in janelas(t)):
                        p_caso.append(f"{onde}: traz nome da lista de proibidos")
                    for doc in documentos_validos(t):
                        p_caso.append(f"{onde}: {doc}")
            if p_caso:
                prob += [f"{caso}: {p}" for p in p_caso]
            else:
                ok += 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    total = len(gab.get("casos", {}))
    if prob:
        sair(EXIT_REPROVADO, f"GABARITO REPROVADO — {ok} de {total} casos", prob)
    sair(EXIT_OK, f"GABARITO APROVADO — {ok} de {total} casos", [])


# ── semente ──────────────────────────────────────────────────────────────────────────────────────────────────

def dominios_do_index(texto):
    """{nome: bloco de texto da entrada} para cada base do tema sob domains:."""
    out, atual, buf, dentro = {}, None, [], False
    for l in texto.splitlines():
        if re.match(r"^domains:\s*$", l):
            dentro = True
            continue
        if not dentro:
            continue
        if l and not l.startswith((" ", "\t")) and not l.startswith("#"):
            break
        m = re.match(r"^  ([\w.-]+):\s*$", l)
        if m:
            if atual:
                out[atual] = "\n".join(buf).rstrip() + "\n"
            atual, buf = (m.group(1) if base_do_tema(m.group(1)) else None), [l]
        elif atual:
            buf.append(l)
    if atual:
        out[atual] = "\n".join(buf).rstrip() + "\n"
    return out


def chave_familia(base, prefixo):
    """O id de uma família: `<base>/<arquivo de famílias>:<prefixo>` (DESIGN SDD_RTC_s4, Decision 2)."""
    return f"{base}/{T.ext_familias}:{prefixo}"


def sha_familia(entrada):
    """O sha256 do JSON canônico da entrada: indentação e fim de linha do arquivo não contam."""
    return hashlib.sha256(json.dumps(entrada, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


RE_PREFIXO = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


FORA_DE_UTF8 = "não está em UTF-8: salve-o como UTF-8"


def ler_do_aluno(caminho):
    """(texto, None) de um arquivo da base do aluno, ou (None, o que está errado) se ele não está em UTF-8 (A6)."""
    try:
        return ler(caminho), None
    except UnicodeDecodeError:
        return None, FORA_DE_UTF8


def alcance_do_aluno(caminho):
    """O arquivo de famílias do aluno lido e conferido: (dado, None) ou (None, o que está errado)."""
    texto, erro = ler_do_aluno(caminho)
    return (None, erro) if erro else ler_alcance(texto)


def ler_alcance(texto):
    """(dado, None) do arquivo de famílias na forma esperada, ou (None, o que está errado)."""
    try:
        dado = json.loads(texto)
    except ValueError as e:
        return None, f"não é JSON válido ({e})"
    if not isinstance(dado, dict) or not isinstance(dado.get("familias"), list):
        return None, "não tem a lista 'familias'"
    prefixos = []
    for f in dado["familias"]:
        if not isinstance(f, dict) or not isinstance(f.get("prefixo"), str) or not f["prefixo"]:
            return None, "tem família sem 'prefixo'"
        if not RE_PREFIXO.fullmatch(f["prefixo"]):   # o prefixo vai ao cabeçalho da ficha e ao id: nada de espaço
            return None, f"tem prefixo fora da forma (só letras, dígitos, '.', '-' e '_'): {f['prefixo']!r}"
        prefixos.append(f["prefixo"])
    if len(set(prefixos)) != len(prefixos):
        repetidos = sorted({x for x in prefixos if prefixos.count(x) > 1})
        return None, f"tem prefixo repetido: {', '.join(repetidos)}"
    return dado, None


def exigir_semente_na_forma(semente):
    """Todo caminho da semente fica dentro de uma base do tema: nunca a base própria, `..` ou caminho absoluto."""
    ruins = []
    for rel in sorted(semente["arquivos"]):
        partes = rel.replace("\\", "/").split("/")
        if (rel.startswith(("/", "\\")) or ".." in partes or not partes[0] or not base_do_tema(partes[0])
                or partes[0] == T.propria
                or any(unicodedata.category(c) in ("Cc", "Zl", "Zp") for c in rel)):   # o caminho vai à ficha
            ruins.append(rel)
    if ruins:
        sair(EXIT_USO, "SEMENTE FORA DA FORMA", [f"caminho recusado na semente: {uma_linha(sem_controle(r))}" for r in ruins[:10]]
             + ["nada foi gravado; reinstale a skill"])


def chave_linha(base, fid):
    """O id da linha de uma fonte no histórico: `<base>/fontes/CATALOGO.md:<id>`."""
    return f"{base}/fontes/CATALOGO.md:{fid}"


def sha_linha(linha):
    return hashlib.sha256(linha.rstrip("\r\n").encode("utf-8")).hexdigest()


def historico_dos_atos(arquivos, hist_ant, arq_ant, hist):
    """Acrescenta a `hist` as versões publicadas de cada ficha e de cada linha do catálogo que mudou alguma vez. Linha
    que nunca mudou não ganha entrada: a semente sem ato fica igual à da versão anterior do motor. O que saiu desta
    versão guarda o histórico: se voltar, ele vale."""
    def anteriores(chave):
        v = hist_ant.get(chave)
        return {x for x in v if isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x)} if isinstance(v, list) else set()

    for rel in sorted(arquivos):
        if T.re_ficha.fullmatch(rel):
            antes = {sha_texto(arq_ant[rel])} if isinstance(arq_ant.get(rel), str) else set()
            hist[rel] = sorted(anteriores(rel) | antes | {sha_texto(arquivos[rel])})
        m = re.fullmatch(rf"({T.re_base})/fontes/CATALOGO\.md", rel)
        if not m:
            continue
        antigas = catalogo_por_id(arq_ant[rel]) if isinstance(arq_ant.get(rel), str) else {}
        for fid, (linha, _) in catalogo_por_id(arquivos[rel]).items():
            chave = chave_linha(m.group(1), fid)
            shas = anteriores(chave) | {sha_linha(linha)}
            if fid in antigas:
                shas.add(sha_linha(antigas[fid][0]))
            if len(shas) > 1:
                hist[chave] = sorted(shas)
        for fid, (linha, _) in antigas.items():   # a linha que saiu agora
            chave = chave_linha(m.group(1), fid)
            if chave not in hist and fid not in catalogo_por_id(arquivos[rel]):
                hist[chave] = sorted(anteriores(chave) | {sha_linha(linha)})
    for chave in hist_ant:
        if chave not in hist and (T.re_ficha.fullmatch(chave) or "/fontes/CATALOGO.md:" in chave) and anteriores(chave):
            hist[chave] = sorted(anteriores(chave))
    for rel in arq_ant:   # a ficha que saiu agora
        if T.re_ficha.fullmatch(rel) and rel not in hist and isinstance(arq_ant[rel], str):
            hist[rel] = [sha_texto(arq_ant[rel])]


def historico_de(arquivos, anterior):
    """{regra: [sha256 de cada versão publicada]}, ordenado. Une o histórico da semente anterior (ou, sem ele, o sha do
    texto anterior) e o sha do texto novo; gerar 2× da mesma base dá o mesmo histórico."""
    hist_ant = anterior.get("historico") if isinstance(anterior.get("historico"), dict) else {}
    arq_ant = anterior.get("arquivos") if isinstance(anterior.get("arquivos"), dict) else {}
    hist = {}
    for rel in sorted(arquivos):
        if not T.re_regra_semente.fullmatch(rel):
            continue
        shas = {x for x in hist_ant.get(rel, []) if isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x)}
        if isinstance(arq_ant.get(rel), str):
            shas.add(sha_texto(arq_ant[rel]))
        shas.add(sha_texto(arquivos[rel]))
        hist[rel] = sorted(shas)
    historico_dos_atos(arquivos, hist_ant, arq_ant, hist)
    if T.ext_tabelas:
        for rel in sorted(arquivos):
            if not T.re_tabela.fullmatch(rel):
                continue
            shas = {x for x in hist_ant.get(rel, []) if isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x)}
            if isinstance(arq_ant.get(rel), str):
                shas.add(sha_texto(arq_ant[rel]))
            shas.add(sha_texto(arquivos[rel]))
            hist[rel] = sorted(shas)
    if T.extras:   # item de família ou de tabela que saiu desta versão guarda o histórico: se voltar, ele vale
        for chave, shas in hist_ant.items():
            familia = T.ext_familias and re.fullmatch(rf"({T.re_base})/{re.escape(T.ext_familias)}:[^/]+", chave)
            tabela = T.re_tabela and T.re_tabela.fullmatch(chave)
            if (familia or tabela) and isinstance(shas, list) and chave not in hist:
                hist[chave] = sorted({x for x in shas if isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x)})
    if T.ext_familias:
        for rel in sorted(arquivos):
            base = rel.split("/")[0]
            if rel != f"{base}/{T.ext_familias}" or not base_do_tema(base):
                continue
            dado, erro = ler_alcance(arquivos[rel])
            if erro:
                continue
            dado_ant, erro_ant = ler_alcance(arq_ant[rel]) if isinstance(arq_ant.get(rel), str) else (None, "sem")
            ant = {} if erro_ant else {f["prefixo"]: f for f in dado_ant["familias"]}
            for f in dado["familias"]:
                chave = chave_familia(base, f["prefixo"])
                shas = {x for x in hist_ant.get(chave, []) if isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x)}
                if f["prefixo"] in ant:
                    shas.add(sha_familia(ant[f["prefixo"]]))
                shas.add(sha_familia(f))
                hist[chave_familia(base, f["prefixo"])] = sorted(shas)
    return dict(sorted(hist.items()))


def gerar_semente(raiz, anterior=None):
    bases = bases_instaladas(raiz)
    if not bases:
        sair(EXIT_REPROVADO, "BASE MÃE AUSENTE", [f"nenhuma pasta {T.bases_glob} em {raiz}"])
    kb = os.path.join(raiz, "sdd", "kb")
    index = os.path.join(kb, "_index.yaml")
    doms = dominios_do_index(ler(index)) if os.path.isfile(index) else {}
    sem_registro = [b for b in bases if b not in doms]
    if sem_registro:
        sair(EXIT_REPROVADO, "BASE MÃE SEM REGISTRO", [f"{b} não está em sdd/kb/_index.yaml" for b in sem_registro])
    arquivos = {}
    for b in bases:
        for pasta, dirs, arqs in os.walk(os.path.join(kb, b)):
            dirs[:] = sorted(x for x in dirs if x not in IGNORAR_PASTAS)
            for fn in sorted(arqs):
                cam = os.path.join(pasta, fn)
                arquivos[os.path.relpath(cam, kb).replace(os.sep, "/")] = ler(cam)
    s = {"formato": 1, "dominios": {b: doms[b] for b in bases}, "arquivos": arquivos,
         "historico": historico_de(arquivos, anterior or {})}
    return escapar_numeros_longos(json.dumps(s, ensure_ascii=False, sort_keys=True, indent=1)) + "\n", len(bases), len(arquivos)


NUMERO_LONGO = re.compile(r"[0-9]{11,}")


def escapar_numeros_longos(texto_json):
    """O publish-gate barra 11 dígitos seguidos (LM-012). Os das bases são carimbos do web.archive e SHA-256 do
    catálogo de fontes; na semente, cada dígito dessas sequências vai como escape \\u003X do JSON, que o json.loads
    devolve idêntico."""
    return NUMERO_LONGO.sub(lambda m: "".join("\\u%04x" % ord(c) for c in m.group(0)), texto_json)


def cmd_semente(args):
    args = list(args)
    saida = tirar_opcao(args, "--saida", T.semente_padrao)
    so_conferir = tirar_opcao(args, "--conferir", flag=True)
    if len(args) != 1:
        uso(f"{T.script} semente <raiz-open> [--saida <arquivo>] [--conferir]")
    anterior = {}
    if os.path.isfile(saida):
        try:
            anterior = json.loads(ler(saida))
        except (OSError, ValueError):
            anterior = {}
        if not isinstance(anterior, dict):
            anterior = {}
    texto, n_bases, n_arq = gerar_semente(args[0], anterior)
    if so_conferir:
        atual = ler(saida) if os.path.isfile(saida) else None
        if atual != texto:
            sair(EXIT_REPROVADO, "SEMENTE DIFERENTE DA BASE MÃE", [
                f"{saida} não é a cópia de {T.bases_glob} → rode {T.script} semente <raiz-open>"])
        sair(EXIT_OK, f"SEMENTE IGUAL À BASE MÃE — {n_bases} bases, {n_arq} arquivos", [])
    gravar(saida, texto)
    sair(EXIT_OK, f"SEMENTE GERADA — {n_bases} bases, {n_arq} arquivos", [saida])


# ── novidades e decidir ──────────────────────────────────────────────────────────────────────────────────────

DECISOES_SEMENTE = ("trazer", "recusar", "adiar")
CAB_REGISTRO = ("| Quando (UTC) | Regra | Base | Decisão | Quem | Semente | Antes | Depois | Motivo |\n"
                "|---|---|---|---|---|---|---|---|---|\n")
FRASE_FICHA = FRASE_FINAL


def registro_padrao():
    """Usado só quando o molde da skill falta (skill copiada pela metade)."""
    return (f"{T.textos.get('registro_titulo', '# Registro')}\n\n"
            f"> Gravado por `{T.script} decidir`, uma linha por regra decidida. Não apague linhas.\n\n"
            "## Decisões\n\n" + CAB_REGISTRO + "\n## Texto que saiu\n")


def versao_skill():
    try:
        v = json.loads(ler(os.path.join(T.skill, "manifest.json"))).get("version")
    except (OSError, ValueError, AttributeError):
        v = None
    return v if isinstance(v, str) and re.fullmatch(r"\d+\.\d+\.\d+", v) else "0.0.0"


def data_br(iso):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", iso or "")
    return f"{m.group(3)}/{m.group(2)}/{m.group(1)}" if m else (iso or "—")


def vale(regra):
    inicio = f"de {data_br(regra.get('de'))}" if regra.get("de") else "sem data inicial"
    return f"{inicio} até {data_br(regra['ate'])}" if regra.get("ate") else f"{inicio}, sem data final"


def linhas_tabela(texto):
    """[(índice da linha, células)] de cada linha de tabela."""
    out = []
    for i, l in enumerate(texto.splitlines()):
        if l.strip().startswith("|"):
            out.append((i, [c.strip() for c in l.strip().strip("|").split("|")]))
    return out


def catalogo_por_id(texto):
    """{id: (linha crua, células)} das linhas de dados do catálogo de fontes."""
    out = {}
    linhas = texto.splitlines()
    for i, c in linhas_tabela(texto):
        fid = c[0].strip("`") if c else ""
        if not fid or fid.lower() == "id" or re.fullmatch(r":?-+:?", fid):
            continue
        out.setdefault(fid, (linhas[i], c))
    return out


def o_que_diz(texto):
    """A seção `## O que a regra diz`; sem ela, o corpo depois do frontmatter."""
    t = sem_cr(texto)
    m = re.search(r"(?ms)^## O que a regra diz[ \t]*\n(.*?)(?=^## |\Z)", t)
    corpo = m.group(1) if m else re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
    return corpo.strip("\n") or "(vazia)"


def ler_registro(raiz):
    """(texto | None, [linha]) do registro do tema; cada linha é um dicionário com as 9 colunas."""
    if not T.registro:
        return None, []
    cam = os.path.join(raiz, *T.registro.split("/"))
    if not os.path.isfile(cam):
        return None, []
    texto = ler(cam)
    nomes = ("quando", "id", "base", "decisao", "quem", "semente", "antes", "depois", "motivo")
    out = []
    for _, c in linhas_tabela(fora_das_cercas(texto)):
        if len(c) >= 9 and RE_QUANDO.fullmatch(c[0]):
            out.append(dict(zip(nomes, c[:9])))
    return texto, out


def fora_das_cercas(texto):
    """O texto sem as linhas de dentro das cercas de código: o texto que saiu de uma regra editada é guardado numa
    cerca, e uma linha de tabela dele nunca vale como decisão."""
    out, cerca = [], None
    for l in texto.splitlines():
        m = re.match(r"\s{0,3}(`{3,}|~{3,})", l)
        if cerca is None:
            if m:
                cerca = m.group(1)
                continue
            out.append(l)
        elif m and m.group(1)[0] == cerca[0] and len(m.group(1)) >= len(cerca) and not l.strip()[len(m.group(1)):].strip():
            cerca = None
    return "\n".join(out)


def ultima_decisao(registro, rid, sha_semente, decisoes):
    achadas = [l for l in registro if l["id"] == rid and l["semente"] == sha_semente and l["decisao"] in decisoes]
    return achadas[-1] if achadas else None


def ato_decidido(registro, x):
    """A última decisão deste ato, se foi sobre a versão que a semente traz e a base do aluno ainda é a que ele deixou:
    trazido e depois trocado por outra versão publicada, ou recusado quando a base tinha outro texto, volta a ser item."""
    achadas = [l for l in registro if l["id"] == x["id"] and l["decisao"] in ("trazer", "recusar")]
    if not achadas or achadas[-1]["semente"] != x["sha"]:
        return None
    ja = achadas[-1]
    ficou = x["estado"] == "igual" or x["editada"] or (ja["decisao"] == "recusar" and ja["antes"] == (x["aluno_sha"] or "—"))
    return ja if ficou else None


def calcular_novidades(raiz, semente, registro):
    """([item], {id: regra da semente}). Item: regra nova ou mudada em relação à base do aluno, com a substituída
    no mesmo item quando ela também mudou (o par); a recusada ou trazida com o mesmo texto fica de fora."""
    kb = os.path.join(raiz, "sdd", "kb")
    hist = semente.get("historico") or {}
    instaladas = set(bases_instaladas(raiz))
    regras = {}
    for rel, texto in sorted(semente["arquivos"].items()):
        m = T.re_regra_semente.fullmatch(rel)
        if not m or m.group(1) not in instaladas or m.group(2) in regras:
            continue
        base, rid = m.groups()
        destino = os.path.join(kb, base, "rules", f"{rid}.md")
        aluno = ler(destino) if os.path.isfile(destino) else None
        if aluno is None:
            estado = "nova"
        else:
            estado = "igual" if sem_cr(aluno) == sem_cr(texto) else "mudada"
        regras[rid] = {
            "id": rid, "base": base, "rel": rel, "texto": texto, "aluno": aluno, "destino": destino, "estado": estado,
            "editada": estado == "mudada" and sha_texto(aluno) not in hist.get(rel, []),
            "sha": sha_texto(texto), "regra": ler_regra(texto) or {},
        }
    # o trazer que parou no meio (o log da base já tem a entrada, o registro ainda não tem a linha) segue dono do par
    # inteiro, mesmo com a regra nova já igual à semente
    pendentes = {rid for rid, r in regras.items() if trazer_pendente(raiz, registro, r)}

    def cadeia_de(rid):
        """As regras que `rid` substitui, da mais nova para a mais antiga (C substitui B, que substitui A), só as que
        ainda diferem da semente; a do trazer pendente atravessa as que já foram gravadas (devolvidas à parte)."""
        out, iguais, atual, vistas = [], [], rid, {rid}
        while True:
            x = regras[atual]["regra"].get("substitui")
            if x not in regras or x in vistas:
                break
            if regras[x]["estado"] == "igual" and rid not in pendentes:
                break
            vistas.add(x)
            atual = x
            (out if regras[x]["estado"] != "igual" else iguais).append(regras[x])
        return out, iguais

    def ativa(rid):
        return regras[rid]["estado"] != "igual" or rid in pendentes

    dono = {}
    for rid in regras:
        if ativa(rid):
            for c in sum(cadeia_de(rid), []):
                dono.setdefault(c["id"], rid)
    itens = []
    for rid, r in sorted(regras.items(), key=lambda kv: kv[1]["rel"]):
        if not ativa(rid) or rid in dono:
            continue
        cadeia, iguais = cadeia_de(rid)
        if ultima_decisao(registro, rid, r["sha"], ("trazer", "recusar")):
            continue
        itens.append({"id": rid, "base": r["base"], "tipo": r["estado"] if r["estado"] != "igual" else "mudada",
                      "regra": r, "par": cadeia[0] if cadeia else None, "cadeia": cadeia,
                      "retomada": rid in pendentes,
                      "ja_gravadas": ([r] if r["estado"] == "igual" else []) + iguais,
                      "adiada": ultima_decisao(registro, rid, r["sha"], ("adiar",))})
    itens += extras_de(raiz, semente, registro, itens)[0]
    return itens, regras


ROTULO = {"familia": "Família", "tabela": "Tabela", "ficha": "Ficha do ato"}


# ── o ato: a linha do catálogo e a ficha, sempre como um par (DESIGN KB_DEGRAU_DECISAO_JUDICIAL_s3) ──────────────

def catalogo_da_semente(semente, base):
    texto = semente["arquivos"].get(f"{base}/fontes/CATALOGO.md")
    return catalogo_por_id(texto) if isinstance(texto, str) else {}


def ficha_da_semente(semente, base, fid):
    rel = f"{base}/fontes/fichas/{fid}.md"
    texto = semente["arquivos"].get(rel)
    return (rel, texto) if isinstance(texto, str) and T.re_ficha.fullmatch(rel) else (rel, None)


def fontes_da_regra(semente, base, regra):
    """Os ids que a regra cita (fonte, apoio e, do conflito, o que é fonte do catálogo), com os que eles puxam."""
    cat = catalogo_da_semente(semente, base)
    fila = [x for x in [regra.get("fonte")] + list(regra.get("apoio") or []) if x]
    return com_vinculadas(semente, base, fila + [x for x in regra.get("conflito_com") or [] if x in cat])


def com_vinculadas(semente, base, fids):
    """Os ids sem repetir, mais a solução que a ficha de cada um repete (`vinculada_a`): o validador da sdd-kb a pede no
    catálogo. A que nem a semente tem também entra, para o aviso de fonte que falta."""
    fila, out = list(fids), []
    while fila:
        fid = fila.pop(0)
        if fid in out:
            continue
        out.append(fid)
        texto = ficha_da_semente(semente, base, fid)[1]
        mae = (campos_do_topo(texto) or {}).get("vinculada_a") if texto else None
        if mae not in (None, "", "null", "~"):
            fila.append(uma_linha(sem_controle(mae)))
    return out


def catalogo_do_aluno(raiz, base):
    """(texto ou None, {id: (linha, células)}) do catálogo da base do aluno."""
    cam = os.path.join(raiz, "sdd", "kb", base, "fontes", "CATALOGO.md")
    texto = ler(cam) if os.path.isfile(cam) else None
    return texto, catalogo_por_id(texto) if texto is not None else {}


def sha_do_ato(ficha, linha):
    """Um número só para o par: muda se a ficha ou a linha do catálogo mudar. `—` é o que falta."""
    return sha_texto(f"{sha_texto(ficha) if ficha is not None else '—'}\n{sha_linha(linha) if linha else '—'}")


TIPOS_DE_ATO = ("decisao-judicial", "decisao-administrativa", "solucao-de-consulta", "orientacao-oficial")


def ato_sem_ficha(semente, base, fid, do_aluno):
    """A fonte é um ato pelo tipo, na semente ou no catálogo do aluno, e a semente não traz a ficha dele: a orientação
    oficial, por exemplo, não a pede."""
    tipos = {degrau_da_linha(c[fid][1]) for c in (catalogo_da_semente(semente, base), do_aluno) if fid in c}
    return ficha_da_semente(semente, base, fid)[1] is None and bool(tipos & set(TIPOS_DE_ATO))


def estado_do_ato(raiz, semente, base, fid, do_aluno):
    """O que há do ato (a ficha e a linha do catálogo) dos dois lados, ou None se a fonte não é um ato. No ato que a
    semente traz sem ficha (`texto` None), vale só a linha: a ficha que o aluno tenha é dele e fica (`ficha_dele`).
    `presa`: a linha também fica, porque o tipo mudou e a ficha dele não caberia no tipo novo. `editada` quando o que o
    aluno tem não é o de nenhuma versão publicada."""
    rel, texto = ficha_da_semente(semente, base, fid)
    if texto is None and not ato_sem_ficha(semente, base, fid, do_aluno):
        return None
    destino = os.path.join(raiz, "sdd", "kb", *rel.split("/"))
    aluno, erro = None, None
    if texto is not None and os.path.lexists(destino):
        try:
            aluno, erro = ler_do_aluno(destino)
        except OSError:
            erro = "não abre: ela tem de ser um arquivo comum"
    ficha_dele = texto is None and os.path.lexists(destino)
    tipos = [degrau_da_linha(c[fid][1]) for c in (catalogo_da_semente(semente, base), do_aluno) if fid in c]
    hist = semente.get("historico") or {}
    linha = (catalogo_da_semente(semente, base).get(fid) or (None,))[0]
    linha_aluno = (do_aluno.get(fid) or (None,))[0]
    ficha_igual = texto is None or aluno is not None and sem_cr(aluno) == sem_cr(texto)
    linha_igual = not linha or not linha_aluno or sha_linha(linha_aluno) == sha_linha(linha)
    ficha_editada = bool(erro) or (aluno is not None and not ficha_igual and sha_texto(aluno) not in (hist.get(rel) or []))
    linha_editada = not linha_igual and sha_linha(linha_aluno) not in (hist.get(chave_linha(base, fid)) or [])
    return {"id": rel, "fid": fid, "base": base, "destino": destino, "texto": texto, "aluno": aluno, "erro": erro,
            "linha": linha, "linha_aluno": linha_aluno, "sha": sha_do_ato(texto, linha),
            "aluno_sha": "?" if erro else sha_do_ato(aluno, linha_aluno) if aluno is not None or linha_aluno else None,
            "estado": "mudada" if erro else "nova" if (aluno if texto is not None else linha_aluno) is None else
            "igual" if ficha_igual and linha_igual else "mudada",
            "ficha_igual": ficha_igual, "linha_igual": linha_igual, "ficha_editada": ficha_editada,
            "linha_editada": linha_editada, "ficha_dele": ficha_dele, "presa": ficha_dele and len(set(tipos)) > 1, "editada": ficha_editada or linha_editada}




def degrau_da_linha(celulas):
    return celulas[2] if len(celulas) > 2 else ""


def levar_fontes(raiz, semente, base, fids, do_aluno, mandou=()):
    """O que levar das fontes `fids` para a base do aluno: {novas: [linha], trocas: {id: linha}, fichas: {destino: texto},
    arquivos: [rel], sem_linha: [id], avisos: [texto], trocados: [texto do log], sairam: [(id, o que é, texto)]}.
    A linha que falta entra; a de um ato que mudou na semente e o aluno não editou é trocada (a de lei ou norma não); a
    ficha acompanha a linha. O que o aluno editou só é trocado para os ids de `mandou` (ele decidiu trazer aquele ato),
    e o texto que sai é devolvido."""
    cat_sem = catalogo_da_semente(semente, base)
    hist = semente.get("historico") or {}
    v = {"novas": [], "trocas": {}, "fichas": {}, "arquivos": [], "sem_linha": [], "avisos": [], "trocados": [],
         "sairam": []}
    onde = f"decida o ato em `{T.script} novidades <raiz>`"
    for fid in fids:
        if fid not in cat_sem:
            if fid not in do_aluno:
                v["sem_linha"].append(fid)
            continue
        x = estado_do_ato(raiz, semente, base, fid, do_aluno)
        linha, final, trocou = cat_sem[fid][0], cat_sem[fid][1], []
        if fid not in do_aluno:
            v["novas"].append(linha)
        elif sha_linha(do_aluno[fid][0]) != sha_linha(linha):
            dele = do_aluno[fid][0]
            publicadas = hist.get(chave_linha(base, fid)) or []
            if x is not None and x["presa"]:
                # outro tipo de documento, sem ficha na semente: a linha nova com a ficha dele lá reprova no validador
                v["avisos"].append(f"⚠️ {fid}: o tipo deste ato mudou na versão nova e ele não tem mais ficha; a sua linha "
                                   "e a sua ficha ficaram como estão → acerte as duas com a sdd-kb")
                final = do_aluno[fid][1]
            elif x is None:
                final = do_aluno[fid][1]   # lei ou norma: a linha dela fica como está, como sempre foi (AT-012)
            elif sha_linha(dele) in publicadas or fid in mandou:
                v["trocas"][fid] = linha
                trocou.append(f"linha do catálogo {sha_linha(dele)} → {sha_linha(linha)}")
                if sha_linha(dele) not in publicadas:
                    v["sairam"].append((fid, "linha do catálogo que saiu", dele))
            else:
                final = do_aluno[fid][1]
                if publicadas or x:
                    v["avisos"].append(f"⚠️ {fid}: você mudou a linha dele em fontes/CATALOGO.md de {base}; ela ficou "
                                       f"como está → {onde if x else 'compare com a versão da skill pela sdd-kb'}")
        if x is not None and not x["ficha_igual"]:
            if x["erro"]:
                v["avisos"].append(f"⚠️ {fid}: a sua ficha {x['id']} {x['erro']}; ela ficou como está")
            elif x["ficha_editada"] and fid not in mandou:
                v["avisos"].append(f"⚠️ {fid}: você mudou a ficha deste ato; ela ficou como está → {onde}")
            elif degrau_da_linha(final) != degrau_da_linha(cat_sem[fid][1]):
                v["avisos"].append(f"⚠️ {fid}: a ficha deste ato não entrou, porque o tipo dele no seu catálogo é outro "
                                   f"({uma_linha(sem_controle(degrau_da_linha(final))) or '—'}) → {onde}")
            else:
                v["fichas"][x["destino"]] = x["texto"]
                v["arquivos"].append(f"fontes/fichas/{fid}.md")
                if x["aluno"] is not None:
                    trocou.insert(0, f"ficha {sha_texto(x['aluno'])} → {sha_texto(x['texto'])}")
                    if x["ficha_editada"]:
                        v["sairam"].insert(0, (fid, "texto que saiu", sem_cr(x["aluno"])))
        if trocou:
            v["trocados"].append(f"{fid} ({'; '.join(trocou)})")
    return v


def choques_da_ficha(fid, texto, regras):
    """{(regra, tipo): frase} do que o validador da sdd-kb recusa nas `regras` da base com esta ficha do ato."""
    c = campos_do_topo(texto) if texto else None
    if c is None:
        return {}
    c = {k: (None if v in ("", "null", "~") else v) for k, v in c.items()}
    out = {}
    if c.get("efeito") in ("suspende", "afasta"):
        do_ato = {fid} | {rid for rid, r in regras.items() if r["fonte"] == fid}
        for rid in ler_lista_yaml(c.get("regras_afetadas")):
            if rid in regras and not (do_ato - {rid}) & set(regras[rid]["conflito_com"]):
                out[(rid, "conflito")] = f"o ato {c['efeito']} essa regra, e o conflito_com dela não cita {fid}"
    situacao, vincula = c.get("situacao"), c.get("vincula")
    for rid, r in regras.items():
        if r["fonte"] != fid:
            continue
        if c.get("vinculada_a"):
            out[(rid, "vinculada")] = f"a fonte dela passa a só repetir {uma_linha(sem_controle(c['vinculada_a']))}"
        if r["status"] == "confirmado" and not (vincula == "administracao" and situacao in ("vigente", "superada")):
            out[(rid, "status")] = "ela está como confirmado, e a fonte dela não sustenta mais isso"
        if situacao == "superada" and not r["ate"]:
            out[(rid, "aberta")] = "a fonte dela foi superada, e a regra segue sem data de fim (vigencia.ate)"
    return out


NAO_CONFIRMAM = ("orientacao-oficial", "doutrina", "pratica-propria")   # os mesmos da sdd-kb


def choques_novos(raiz, base, v, do_aluno, textos=()):
    """[(regra, frase)] do que passa a ser recusado pela sdd-kb quando o que `levar_fontes` devolveu (`v`: as fichas e as
    linhas trocadas) entra na base do aluno, junto com as regras de `textos`. O que já era recusado hoje fica de fora."""
    regras, out, fichas = {}, [], v["fichas"]
    if fichas or v["trocas"]:
        carregar_regras_da_pasta(raiz, base, regras)
    for r in filter(None, map(ler_regra, textos)):
        regras[r["id"]] = r
    for destino, texto in fichas.items():
        fid = os.path.basename(destino)[:-3]
        hoje = choques_da_ficha(fid, ler_do_aluno(destino)[0] if os.path.isfile(destino) else None, regras)
        out += [(uma_linha(sem_controle(rid)), frase)
                for (rid, tipo), frase in choques_da_ficha(fid, texto, regras).items() if (rid, tipo) not in hoje]
    for fid, linha in v["trocas"].items():
        novo, hoje = degrau_da_linha(catalogo_por_id(linha)[fid][1]), degrau_da_linha(do_aluno[fid][1])
        if novo in NAO_CONFIRMAM and hoje not in NAO_CONFIRMAM:
            out += [(uma_linha(sem_controle(rid)), "ela está como confirmado, e a fonte dela não sustenta mais isso")
                    for rid, r in regras.items() if r["fonte"] == fid and r["status"] == "confirmado"]
    return out


def conferidor_da_kb():
    """O validate_kb.py da sdd-kb instalada ao lado da skill, como módulo, ou None. Lido da fonte e sem gravar cache."""
    pasta = os.path.join(os.path.dirname(T.skill), "sdd-kb", "scripts")
    cam = os.path.join(pasta, "validate_kb.py")
    if not os.path.isfile(cam):
        return None
    caminhos, antes, cache = list(sys.path), sys.modules.pop("kb_normativo", None), sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    mod = types.ModuleType("validate_kb_sdd_kb")
    mod.__file__ = cam
    try:
        exec(compile(ler(cam), cam, "exec", dont_inherit=True), mod.__dict__)
    except (Exception, SystemExit):   # noqa: BLE001 — sdd-kb quebrada: fica a conferência que o procedimento manda fazer no fim
        return None
    finally:
        sys.path[:], sys.dont_write_bytecode = caminhos, cache
        sys.modules.pop("kb_normativo", None)
        if antes is not None:
            sys.modules["kb_normativo"] = antes
    return mod


def reprovacoes(mod, pasta):
    """O que o validador reprova na base em `pasta`, sem o número da linha, que muda quando o arquivo cresce."""
    saida, argv = io.StringIO(), sys.argv
    sys.argv = [mod.__file__, pasta]
    try:
        with contextlib.redirect_stdout(saida):
            mod.main()
    finally:
        sys.argv = argv
    return [re.sub(r":\d+(?=\W)", "", l[6:]) for l in saida.getvalue().splitlines() if l.startswith("FAIL: ")]


def copiar_base(origem, copia):
    """A base numa pasta temporária, com o conteúdo dos links no lugar deles: gravar na cópia nunca alcança o original. O
    que não se copia (link quebrado, arquivo sem leitura, link que volta para uma pasta de cima) fica de fora."""
    def voltam(pasta, nomes):
        aqui = os.path.realpath(pasta) + os.sep
        links = [n for n in nomes if os.path.islink(os.path.join(pasta, n))]
        return [n for n in links if aqui.startswith(os.path.realpath(os.path.join(pasta, n)) + os.sep)]
    try:
        shutil.copytree(origem, copia, ignore=voltam, copy_function=shutil.copyfile, ignore_dangling_symlinks=True)
    except shutil.Error:
        pass
    for pasta, _, _ in os.walk(copia):
        os.chmod(pasta, 0o700)


def link_que_existe(pasta, recusa):
    """A recusa é de um link para fora da base, que a cópia não tem, e o arquivo existe no projeto do aluno."""
    m = re.match(r"(.+?): broken link to (['\"])(.+?)\2 ", recusa)
    return bool(m) and os.path.exists(os.path.join(pasta, os.path.dirname(m.group(1)), m.group(3)))


def recusas_novas(raiz, base, escritas):
    """O que o validador da sdd-kb passaria a reprovar na base do aluno com as `escritas` {caminho: texto}. Confere numa
    cópia temporária, antes e depois; a base dele não é tocada. Se a conferência não roda, None."""
    mod = conferidor_da_kb()
    if mod is None:
        return None
    kb = os.path.join(raiz, "sdd", "kb")
    tmp = tempfile.mkdtemp(prefix=f"{T.tmp}conferir-")
    try:
        copia = os.path.join(tmp, "sdd", "kb", base)
        copiar_base(os.path.join(kb, base), copia)
        if os.path.isfile(os.path.join(kb, "_index.yaml")):
            shutil.copy(os.path.join(kb, "_index.yaml"), os.path.dirname(copia))
        antes = reprovacoes(mod, copia)
        for caminho, texto in escritas.items():
            rel = os.path.relpath(caminho, os.path.join(kb, base))
            if not rel.startswith(os.pardir):
                gravar(os.path.join(copia, rel), texto)
        return [uma_linha(sem_controle(l)) for l in reprovacoes(mod, copia)
                if l not in antes and not link_que_existe(os.path.join(kb, base), l)]
    except (Exception, SystemExit):   # noqa: BLE001 — a conferência não derruba a decisão; quem chama diz que ela não rodou
        return None
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


CONSERTO_DA_RECUSA = "→ decida o que ainda está nas novidades e tem a ver com isso, ou acerte a base com a sdd-kb"


def linhas_das_recusas(base, recusas):
    """O que a sdd-kb diria, com o que fazer. O texto é o do validador: quem conduz a conversa o diz em palavras."""
    mais = [f"e mais {len(recusas) - 5}"] if len(recusas) > 5 else []
    mais += [CONSERTO_DA_RECUSA] if recusas else []
    return [f"a sdd-kb recusaria a base {base}: {l}" for l in recusas[:5]] + mais


def aviso_sem_conferir(base):
    return f"⚠️ não consegui conferir a base {base} antes de gravar → confira-a agora com a sdd-kb"


def recusa_do_ato(base, linhas):
    sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
        f"trazer só este ato não é aceito por enquanto: a base {base} ficaria fora do que a sdd-kb aceita"]
        + linhas + ["ou adie este ato; nada foi gravado"])


def plano_do_ato(raiz, semente, item):
    """O que trazer só este ato (com a solução que ele repete, se falta na base) grava: (o de `levar_fontes`, {caminho:
    texto}, {rel: texto} do que muda o RULE_MAP, o catálogo do aluno), sem gravar nada."""
    base = item["base"]
    pasta = os.path.join(raiz, "sdd", "kb", base)
    cat, do_aluno = catalogo_do_aluno(raiz, base)
    v = levar_fontes(raiz, semente, base, fids_do_ato(semente, item, do_aluno), do_aluno, {item["fid"]})
    escritas, novos = dict(v["fichas"]), {}
    if cat is not None and (v["novas"] or v["trocas"]):
        novo_cat = trocar_linhas(cat, v["trocas"])
        if v["novas"]:
            novo_cat = inserir_na_tabela(novo_cat, v["novas"])
        novos["fontes/CATALOGO.md"] = escritas[os.path.join(pasta, "fontes", "CATALOGO.md")] = novo_cat
    return v, escritas, novos, do_aluno


def travas_do_ato(raiz, semente, item, itens_regra, com_validador=True):
    """As linhas do que impede trazer só este ato: a regra que ele atinge, o que ficaria como está ou o que o validador
    da sdd-kb recusaria (o `decidir` o roda depois, com o log e o índice). A retomada só completa: nunca trava."""
    if item["retomada"]:
        return []
    v, escritas, novos, do_aluno = plano_do_ato(raiz, semente, item)
    choques = choques_novos(raiz, item["base"], v, do_aluno)
    if choques:
        return [linha_do_choque(rid, frase, itens_regra) for rid, frase in choques]
    if not escritas:
        return v["avisos"] or ["a versão nova não traz a linha deste ato no catálogo → atualize a skill ou avise o autor dela"]
    if not com_validador or None in escritas.values():   # catálogo sem tabela: quem diz é o decidir
        return []
    rm = mapa_regerado(carregar_kb_normativo(), os.path.join(raiz, "sdd", "kb", item["base"]), item["base"], novos)[0]
    if rm is not None:
        escritas[os.path.join(raiz, "sdd", "kb", item["base"], "RULE_MAP.md")] = rm
    return linhas_das_recusas(item["base"], recusas_novas(raiz, item["base"], escritas) or [])


def fids_do_ato(semente, item, do_aluno):
    """O ato e a solução que ele repete, que só vem se falta na base: a que já está lá muda na decisão dela, ou na da
    regra dela."""
    return [f for f in com_vinculadas(semente, item["base"], [item["fid"]]) if f == item["fid"] or f not in do_aluno]


def linha_do_choque(rid, frase, itens_regra, quando="primeiro"):
    """A regra atingida e o que fazer: decidir a versão nova dela, se está na lista, ou acertá-la com a sdd-kb."""
    pendente = next((x["id"] for x in itens_regra if rid in [x["id"]] + [c["id"] for c in x["cadeia"]]), None)
    return f"{rid}: {frase} → " + (f"decida {pendente} {quando}" if pendente else f"acerte {rid} com a sdd-kb {quando}")


def aviso_sem_linha(base, fids):
    return f"a fonte {', '.join(uma_linha(sem_controle(f)) for f in fids)} falta no catálogo de {base} e na semente → acrescente-a com a sdd-kb"


def linha_dos_trocados(trocados):
    """A linha do log com o antes e o depois de cada ficha e linha do catálogo trocada; sem troca, nada."""
    return f"- atos trocados: {' · '.join(trocados)}\n" if trocados else ""


RE_TROCADO = re.compile(r"(ficha|linha do catálogo) ([0-9a-f]{64}) → ([0-9a-f]{64})")


def ler_trocados(textos):
    """{id do ato: {componente: (antes, depois)}} do que `levar_fontes` e a linha do log escrevem."""
    return {t.split(" (", 1)[0]: {o_que: (a, d) for o_que, a, d in RE_TROCADO.findall(t)} for t in textos}


def log_da_retomada(raiz, base, iid, rotulo, v, do_aluno):
    """O log.md com a linha `- atos trocados:` da tentativa que caiu refeita, ou None se ela já está certa. A skill pode
    ter sido atualizada entre as duas tentativas: o antes é o da 1ª, o depois é o que a base passa a ter agora."""
    pedacos = re.split(r"(?m)^(?=## )", log_da_base(raiz, base))
    entradas = entradas_de_trazer("".join(pedacos), iid, rotulo)
    if not entradas:
        return None
    i = max(k for k, p in enumerate(pedacos) if sem_cr(p) == entradas[-1])
    m = re.search(r"(?m)^- atos trocados: (.*)\n", entradas[-1])
    antigos = ler_trocados(m.group(1).split(" · ")) if m else {}
    novos = ler_trocados(v["trocados"])
    certos = []
    for fid in list(antigos) + [f for f in novos if f not in antigos]:
        destino = os.path.join(raiz, "sdd", "kb", base, "fontes", "fichas", f"{fid}.md")
        ficha_txt = v["fichas"].get(destino) or (ler_do_aluno(destino)[0] if os.path.isfile(destino) else None)
        linha_txt = v["trocas"].get(fid) or (do_aluno.get(fid) or (None,))[0]
        agora = {"ficha": sha_texto(ficha_txt) if ficha_txt is not None else None,
                 "linha do catálogo": sha_linha(linha_txt) if linha_txt else None}
        antes = {o_que: par[0] for o_que, par in {**novos.get(fid, {}), **antigos.get(fid, {})}.items()}
        partes = [f"{o_que} {antes[o_que]} → {agora[o_que]}" for o_que in agora
                  if o_que in antes and agora[o_que] not in (None, antes[o_que])]
        if partes:
            certos.append(f"{fid} ({'; '.join(partes)})")
    certa = linha_dos_trocados(certos)
    if certa == (m.group(0) if m else ""):
        return None
    if m:
        entrada = entradas[-1][:m.start()] + certa + entradas[-1][m.end():]
    else:
        entrada = re.sub(r"(?m)^(?=- decisão do aluno: trazer\b)", lambda _: certa, entradas[-1], count=1)
    pedacos[i] = entrada.replace("\n", "\r\n") if "\r\n" in pedacos[i] else entrada
    return "".join(pedacos)


def tentativa_no_log(raiz, base, iid, dia, rotulo="Regra"):
    """(dia, [arquivo de `fontes/`]) da entrada do trazer que caiu: a retomada completa o índice com o que a 1ª
    tentativa anunciou, no dia dela. Sem a entrada, (`dia`, [])."""
    for e in reversed(entradas_de_trazer(log_da_base(raiz, base), iid, rotulo)):
        m = re.search(r"(?m)^- arquivos: (.*)$", e)
        return e[4:14], [a for a in (m.group(1).split(", ") if m else []) if a.startswith("fontes/")]
    return dia, []


def trocar_linhas(texto, trocas):
    """O catálogo com as linhas dos ids de `trocas` no lugar das antigas; as outras ficam byte a byte iguais."""
    linhas, vistas = texto.splitlines(keepends=True), set()
    for i, c in linhas_tabela(texto):
        fid = c[0].strip("`") if c else ""
        if fid in trocas and fid not in vistas:
            vistas.add(fid)
            fim = linhas[i][len(linhas[i].rstrip("\r\n")):]
            linhas[i] = trocas[fid].rstrip("\r\n") + fim
    return "".join(linhas)


def exigir_dentro_da_base(raiz, base, destinos):
    """O que a decisão traz só se grava dentro da base do item: pasta que é link para fora recusa a decisão inteira."""
    pasta = os.path.join(raiz, "sdd", "kb", base)
    for d in destinos:
        if not dentro(d, pasta):
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
                f"{os.path.relpath(d, raiz).replace(os.sep, '/')} aponta para fora da base {base} (pasta ou arquivo que é link)",
                "→ troque o link por uma pasta comum e rode de novo; nada foi gravado"])


def exigir_destinos(raiz, resultado, escritas):
    """O último passo antes de gravar, com tudo o que vai ser gravado ({caminho: texto}): com `trilha_rigida`, nenhum
    destino sai do projeto por link; com `cpf`, nenhum arquivo é regravado com um número inteiro escrito à mão nele."""
    rel = lambda c: os.path.relpath(c, raiz).replace(os.sep, "/")
    erros = [f"{rel(c)} aponta para fora do projeto (pasta ou arquivo que é link)"
             for c in escritas if not dentro(c, raiz)] if T.trilha_rigida else []
    if erros:
        erros.append("→ troque o link por uma pasta ou um arquivo comum e rode de novo; nada foi gravado")
    com_cpf = [f"{rel(c)} traz um CPF inteiro ({', '.join(m for _, m in cpfs(texto))})"
               for c, texto in escritas.items() if cpfs(texto)] if T.cpf else []
    if com_cpf:
        erros += com_cpf + ["→ apague o número desse arquivo e rode de novo; nada foi gravado"]
    if erros:
        sair(EXIT_REPROVADO, resultado, erros)


def mapa_regerado(km, pasta, base, novos):
    """(RULE_MAP novo ou None se não muda, aviso ou None), pela sdd-kb instalada ao lado."""
    rm_cam = os.path.join(pasta, "RULE_MAP.md")
    if km is None:
        return None, (f"→ regenere o RULE_MAP com a sdd-kb: kb_normativo.py rule-map sdd/kb/{base} "
                      "(a sdd-kb não está instalada ao lado desta skill)")
    try:
        rm = rule_map_novo(km, pasta, novos)
    except Exception as e:   # noqa: BLE001 — catálogo ou regra que a sdd-kb recusa
        return None, f"→ regenere o RULE_MAP com a sdd-kb: kb_normativo.py rule-map sdd/kb/{base} ({e})"
    if not os.path.isfile(rm_cam) or sem_cr(ler(rm_cam)) != sem_cr(rm):   # CRLF do Windows não é mudança
        return rm, None
    return None, None


def anotar_conflitos(indice, xs):
    """Uma linha em `## Conflitos entre fontes` para cada regra trazida que declara conflito e que a seção não cita: o
    validador da sdd-kb pede. As linhas que já estão lá não mudam; a seção que falta é criada."""
    titulo = r"(?m)^##[ \t]+Conflitos entre fontes[ \t]*\r?$"
    if not any(x["regra"].get("conflito_com") for x in xs):
        return indice
    if not re.search(titulo, indice):   # antes das alterações, como no molde da sdd-kb; senão, no fim
        depois = re.search(r"(?m)^## (Alterado desde a última revisão|O que (este domínio|esta base) NÃO cobre)", indice)
        corte = depois.start() if depois else len(indice)
        antes = indice[:corte].rstrip("\n")
        indice = f"{antes}\n\n## Conflitos entre fontes\n" + ("\n" + indice[corte:] if depois else "")
    m = re.search(titulo, indice)
    fim = re.search(r"(?m)^(## |---[ \t]*\r?$)", indice[m.end():])
    corte = m.end() + (fim.start() if fim else len(indice) - m.end())
    secao, resto = indice[m.end():corte], indice[corte:]
    ate_o_titulo = re.split(r"(?m)^## ", indice[m.end():])[0]   # para o validador, a seção passa do separador
    novas = []
    for x in xs:
        com = x["regra"].get("conflito_com") or []
        if not com or re.search(rf"(?<![\w-]){re.escape(x['id'])}(?![\w-])", ate_o_titulo):
            continue
        novas.append(f"- **{x['id']}** — em conflito com {', '.join(com)}. Linha escrita ao trazer a regra da "
                     f"{T.skill_nome} {versao_skill()}: o que cada fonte diz está em `rules/{x['id']}.md` e, quando a "
                     "fonte é um ato, na ficha dele em `fontes/fichas/`.\n")
    if not novas:
        return indice
    com_texto = re.match(r"(?s).*\S[^\n]*\n?", secao)   # até a última linha escrita, com os espaços e o \r dela
    if not com_texto:
        return indice[:m.end()] + "\n\n" + "".join(novas) + "\n" + resto
    escrito = com_texto.group(0)
    return (indice[:m.end()] + escrito + ("" if escrito.endswith("\n") else "\n") + "".join(novas)
            + (secao[len(escrito):] or "\n") + resto)


NOME_SITUACAO = {"vigente": "vigente", "recorrivel": "ainda cabe recurso", "provisoria": "provisória",
                 "superada": "superada"}
NOME_VINCULO = {"administracao": "a administração tributária", "julgadores": "só quem julga", "partes": "só as partes"}


def nome_de(valor, nomes):
    return nomes.get(valor) or uma_linha(sem_controle(str(valor or "—")))


def linhas_dos_atos(raiz, semente, xs):
    """As linhas `Ato:` da regra: o que vem junto com ela, dito antes da decisão."""
    out, vistos = [], set()
    for x in xs:
        do_aluno = catalogo_do_aluno(raiz, x["base"])[1]
        for fid in fontes_da_regra(semente, x["base"], x["regra"]):
            f = estado_do_ato(raiz, semente, x["base"], fid, do_aluno)
            if f is None or f["id"] in vistos:
                continue
            vistos.add(f["id"])
            como = ("você tem a ficha dele, e o tipo mudou: a sua linha não é trocada" if f["presa"] else
                    "você mudou este ato: o seu texto não é trocado" if f["editada"] else
                    {"nova": "ficha nova, vem junto" if f["texto"] is not None else "novo, vem junto", "mudada": "atualizado, vem junto",
                     "igual": "a sua base já tem"}[f["estado"]])
            if f["texto"] is None:
                tipo = degrau_da_linha(catalogo_da_semente(semente, x["base"])[fid][1])
                sit = ("orientação oficial" if tipo == "orientacao-oficial" else uma_linha(sem_controle(tipo))) + ", sem ficha"
            else:
                c = campos_do_topo(f["texto"]) or {}
                sit = f"{nome_de(c.get('situacao'), NOME_SITUACAO)} · obriga {nome_de(c.get('vincula'), NOME_VINCULO)}"
            out.append(f"  Ato: {uma_linha(sem_controle(fid))} — {sem_controle(documento_da_fonte(semente, x['base'], fid))} · {sit} · {como}")
    return out


def fichas_de(raiz, semente, registro, itens_regra):
    """([item], {id: item}, [aviso]) dos atos que mudaram (ficha ou linha do catálogo), ou sem ficha na base do aluno, que
    já os tem no catálogo. O que vem com uma regra pendente fica com ela (`dono`) e não vira item."""
    dono = {}
    for item in itens_regra:
        for x in [item["regra"]] + item["cadeia"]:
            for fid in fontes_da_regra(semente, x["base"], x["regra"]):
                dono.setdefault(f"{x['base']}/fontes/fichas/{fid}.md", item["id"])
    itens, todos, avisos, catalogos = [], {}, [], {}
    instaladas = set(bases_instaladas(raiz))
    sem_ficha = [f"{base}/fontes/fichas/{fid}.md" for base in sorted(instaladas) for fid in catalogo_da_semente(semente, base)]
    for rel in sorted(set(semente["arquivos"]) | set(sem_ficha)):   # o ato sem ficha entra pela linha do catálogo
        m = T.re_ficha.fullmatch(rel)
        if not m and rel in semente["arquivos"] and "/fontes/fichas/" in rel and rel.split("/")[0] in instaladas:
            avisos.append(f"a ficha {uma_linha(sem_controle(rel))} tem o nome fora da forma na semente da skill: ela ficou "
                          "de fora; atualize a skill ou avise o autor dela")
        if not m or m.group(1) not in instaladas:
            continue
        base, fid = m.groups()
        if base not in catalogos:
            catalogos[base] = catalogo_do_aluno(raiz, base)[1]
        x = estado_do_ato(raiz, semente, base, fid, catalogos[base])
        if x is None:
            continue
        x.update(classe="ficha", tipo=x["estado"] if x["estado"] != "igual" else "mudada", dono=dono.get(rel))
        x["retomada"] = pendente_extra(raiz, registro, base, rel, "ficha")
        todos[rel] = x
        if x["dono"] or (x["estado"] == "igual" and not x["retomada"]):
            continue
        if x["erro"]:
            avisos.append(f"a sua ficha {rel} {x['erro']}: corrija-a para ver a novidade dela")
            continue
        if fid not in catalogos[base] and not x["retomada"]:   # ato que a base dele não cita: só entra com uma regra
            continue
        if ato_decidido(registro, x) and not x["retomada"]:
            continue
        x["adiada"] = ultima_decisao(registro, rel, x["sha"], ("adiar",))
        itens.append(x)
    return itens, todos, avisos


def pendente_extra(raiz, registro, base, iid, classe):
    """O trazer deste item começou (o log da base tem a entrada) e não terminou (o registro não tem a linha)."""
    rotulo = ROTULO[classe]
    if not trazer_no_log(raiz, base, iid, rotulo):
        return False
    trazidas = sum(1 for l in registro if l["id"] == iid and l["decisao"] == "trazer")
    return len(entradas_de_trazer(log_da_base(raiz, base), iid, rotulo)) > trazidas


def extras_de(raiz, semente, registro, itens_regra):
    """([item para decidir], {id: item, inclusive os iguais}, [aviso]) das famílias, das tabelas (DESIGN SDD_RTC_s4,
    Decisions 1 a 4) e das fichas de ato da semente nas bases instaladas."""
    kb = os.path.join(raiz, "sdd", "kb")
    hist = semente.get("historico") or {}
    instaladas = set(bases_instaladas(raiz))
    todos, avisos = {}, []

    def novo(iid, base, classe, sha, aluno_sha, editavel, destino, **kw):
        estado = "nova" if aluno_sha is None else "igual" if aluno_sha == sha else "mudada"
        x = {"id": iid, "base": base, "classe": classe, "sha": sha, "aluno_sha": aluno_sha, "destino": destino,
             "estado": estado, "tipo": estado if estado != "igual" else "mudada",
             "editada": estado == "mudada" and editavel and aluno_sha not in hist.get(iid, []), **kw}
        todos[iid] = x

    if T.ext_familias:
        for base in sorted(instaladas):
            rel = f"{base}/{T.ext_familias}"
            if not isinstance(semente["arquivos"].get(rel), str):
                continue
            dado_s, erro_s = ler_alcance(semente["arquivos"][rel])
            if erro_s:
                avisos.append(f"o {T.ext_familias} de {base} na semente {erro_s}: as famílias dessa base ficaram de fora")
                continue
            cam = os.path.join(kb, base, T.ext_familias)
            if os.path.isfile(cam):
                dado_a, erro_a = alcance_do_aluno(cam)
            else:
                dado_a, erro_a = {"familias": []}, None
            if erro_a:
                avisos.append(f"o seu {T.ext_familias} de {base} {erro_a}: corrija-o para ver as famílias dessa base")
                continue
            do_aluno = {f["prefixo"]: f for f in dado_a["familias"]}
            for f in dado_s["familias"]:
                atual = do_aluno.get(f["prefixo"])
                novo(chave_familia(base, f["prefixo"]), base, "familia", sha_familia(f),
                     sha_familia(atual) if atual is not None else None, True, cam,
                     entrada=f, aluno=atual, prefixo=f["prefixo"])
    if T.ext_tabelas:
        for rel, texto in sorted(semente["arquivos"].items()):
            m = T.re_tabela.fullmatch(rel)
            if not m or m.group(1) not in instaladas:
                continue
            destino = os.path.join(kb, *rel.split("/"))
            aluno, erro_t = ler_do_aluno(destino) if os.path.isfile(destino) else (None, None)
            if erro_t:
                avisos.append(f"a sua tabela {rel} {erro_t}: corrija-a para ver essa tabela")
                continue
            novo(rel, m.group(1), "tabela", sha_texto(texto), sha_texto(aluno) if aluno is not None else None, True,
                 destino, texto=texto, aluno=aluno, data=m.group(2), arquivo=m.group(3))
    itens = []
    for iid, x in todos.items():
        x["retomada"] = pendente_extra(raiz, registro, x["base"], iid, x["classe"])
        if x["estado"] == "igual" and not x["retomada"]:
            continue
        if ultima_decisao(registro, iid, x["sha"], ("trazer", "recusar")):
            continue
        x["adiada"] = ultima_decisao(registro, iid, x["sha"], ("adiar",))
        itens.append(x)
    fichas, todas, avisos_f = fichas_de(raiz, semente, registro, itens_regra)
    return itens + fichas, {**todos, **todas}, avisos + avisos_f


def outros_mudados(raiz, semente):
    """Quantos arquivos da semente, fora de regras, famílias, tabelas, fichas de ato e log.md, faltam ou diferem na base
    do aluno."""
    kb = os.path.join(raiz, "sdd", "kb")
    instaladas = set(bases_instaladas(raiz))
    n = 0
    for rel, texto in semente["arquivos"].items():
        base = rel.split("/")[0]
        if (base not in instaladas or T.re_regra_semente.fullmatch(rel) or T.re_ficha.fullmatch(rel)
                or rel == f"{base}/log.md"):
            continue
        if (T.ext_familias and rel == f"{base}/{T.ext_familias}") or (T.re_tabela and T.re_tabela.fullmatch(rel)):
            continue
        cam = os.path.join(kb, *rel.split("/"))
        if not os.path.isfile(cam) or sem_cr(ler(cam)) != sem_cr(texto):
            n += 1
    return n


def avisos_da_propria(raiz):
    """({regra: leitura da interpretação adotada válida}, {regra: [regras próprias que declaram conflito com ela]}),
    só lendo a base própria do aluno (DESIGN SDD_RTC_s4, Decision 5)."""
    if not T.propria or not os.path.isdir(os.path.join(raiz, "sdd", "kb", T.propria)):
        return {}, {}
    _, regras, _ = carregar_kb(raiz)
    interps = ler_interpretacoes(raiz) if T.conflito else []
    sits = situacoes(interps, regras)
    validas = {x["regra"]: x["leitura"] for x, s in zip(interps, sits) if s == "válida"}
    conflitos = {}
    for r in sorted(regras.values(), key=lambda y: y["id"]):
        if r["base"] == T.propria:
            for alvo in r.get("conflito_com") or []:
                conflitos.setdefault(alvo, []).append(r["id"])
    return validas, conflitos


def documento_da_fonte(semente, base, fonte_id):
    cat = semente["arquivos"].get(f"{base}/fontes/CATALOGO.md", "")
    achado = catalogo_por_id(cat).get(fonte_id)
    return achado[1][1] if achado and len(achado[1]) > 1 and achado[1][1] else fonte_id or "—"


def sem_controle(texto):
    """Caractere de controle (ESC e afins) da semente não vai cru ao terminal: vira espaço; a tabulação fica."""
    return re.sub(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]", " ", texto)


def recuar(texto, n=6):
    return "\n".join((" " * n + l) if l.strip() else "" for l in sem_controle(texto).splitlines())


def ficha(i, n, item, semente):
    r, par, cadeia = item["regra"], item["par"], item["cadeia"]
    fm = r["regra"]
    editadas = [x["id"] for x in [r] + cadeia if x["editada"]]
    linhas = [f"regra {i} de {n} · {item['base']} · {item['id']} — {sem_controle(str(fm.get('titulo') or item['id'])).replace(chr(10), ' ')}",
              f"  Norma: {documento_da_fonte(semente, item['base'], fm.get('fonte'))} · {fm.get('localizador') or '—'}",
              f"  Vale: {vale(fm)}",
              f"  Tipo: {item['tipo']}"]
    if par:
        linhas.append(f"  Par: esta regra substitui {par['id']} a partir de {data_br(fm.get('de'))}; trazer traz as duas "
                      f"(a antiga ganha data final em {data_br(par['regra'].get('ate'))})")
        for ant, dep in zip(cadeia[1:], cadeia):
            linhas.append(f"  Cadeia: {dep['id']} substitui {ant['id']}; trazer traz também {ant['id']} "
                          f"(data final em {data_br(ant['regra'].get('ate'))})")
    linhas += item.get("atos") or []
    linhas.append(f"  Editada por você: {'sim (' + ', '.join(editadas) + ')' if editadas else 'não'}")
    if editadas:
        linhas.append("  ⚠️ você mudou esta regra na sua base. Trazer troca o seu texto; ele fica guardado em "
                      f"{T.registro}.")
    for leitura in [item["interpretacao"]] if item.get("interpretacao") else []:
        linhas.append(f"  ⚠️ você adotou a leitura {leitura} para esta regra na {T.propria}; trazer a deixa vencida e o "
                      "conflito volta a ser perguntado na próxima revisão.")
    for propria in item.get("conflitos") or []:
        linhas.append(f"  ⚠️ a sua regra {propria} ({T.propria}) declara conflito com esta.")
    if item.get("retomada"):
        linhas.append("  ↻ o trazer anterior desta regra parou no meio: trazer de novo completa o que falta.")
    if item["adiada"]:
        linhas.append(f"  Adiada por você em {data_br(item['adiada']['quando'][:10])}.")
    for x in [r] + cadeia:
        rotulo = "" if x is r else f" ({x['id']})"
        linhas.append(f"  Hoje a sua base diz{rotulo}:")
        linhas.append(recuar(o_que_diz(x["aluno"])) if x["aluno"] is not None else "      não tem esta regra")
    for x in [r] + cadeia:
        rotulo = "" if x is r else f" ({x['id']}, vale {vale(x['regra'])})"
        linhas.append(f"  A versão nova diz{rotulo}:")
        linhas.append(recuar(o_que_diz(x["texto"])))
    linhas.append(f"  Recomendada: {'adiar (você mudou a regra: compare com calma)' if editadas else 'trazer'}")
    linhas.append(f"  {FRASE_FICHA}")
    return linhas


def corpo_da_ficha(texto):
    return re.sub(r"\A---\n.*?\n---\n", "", sem_cr(texto), flags=re.S).strip("\n") or "(vazia)"


def ficha_do_ato(i, n, item, semente, regras_do_aluno, travas=()):
    """A ficha que mudou sozinha: os campos que mudam, o texto de antes e o de depois, e quem se apoia nela."""
    if item["texto"] is None:   # ato sem ficha: só a linha do catálogo
        item = dict(item, texto="", aluno="")
    sem_ficha = item["texto"] == ""
    novo = campos_do_topo(item["texto"]) or {}
    atual = campos_do_topo(item["aluno"]) or {} if item["aluno"] is not None else None
    linhas = [f"ficha {i} de {n} · {item['base']} · {item['id']} — "
              f"{uma_linha(sem_controle(documento_da_fonte(semente, item['base'], item['fid'])))}",
              f"  Tipo: {item['tipo']}", f"  Editada por você: {'sim' if item['editada'] else 'não'}"]
    if item["editada"]:
        o_que = " e ".join(n for n, e in (("a ficha", item["ficha_editada"]),
                                          ("a linha dele no catálogo", item["linha_editada"])) if e)
        linhas.append(f"  ⚠️ você mudou {o_que} na sua base. Trazer troca o seu texto; ele fica guardado em "
                      f"{T.registro}.")
    if item.get("retomada"):
        linhas.append("  ↻ o trazer anterior desta ficha parou no meio: trazer de novo completa o que falta.")
    if item.get("adiada"):
        linhas.append(f"  Adiada por você em {data_br(item['adiada']['quando'][:10])}.")
    def v(d, k):
        return uma_linha(sem_controle(str(d.get(k) or "—"))) or "—"
    if atual is None:
        linhas.append("  Hoje a sua base: tem o ato no catálogo, sem ficha")
        linhas += [f"  {k}: {v(novo, k)}" for k in novo]
    else:
        mudam = [k for k in list(dict.fromkeys(list(atual) + list(novo))) if v(atual, k) != v(novo, k)]
        linhas += [f"  {uma_linha(sem_controle(k))}: {v(atual, k)} → {v(novo, k)}" for k in mudam]
        if not mudam:
            linhas.append("  A sua ficha deste ato fica como está; muda só a linha do catálogo." if item["ficha_dele"] else
                          "  Este ato não tem ficha; muda só a linha do catálogo." if sem_ficha else
                          "  A ficha é a mesma; muda só a linha do catálogo." if item["ficha_igual"] else
                          "  Os campos são os mesmos; muda só o texto.")
    if not item["linha_igual"]:
        linhas += [f"  Linha no seu catálogo: {uma_linha(sem_controle(item['linha_aluno']))}",
                   f"  Linha na versão nova: {uma_linha(sem_controle(item['linha']))}"]
    usam = sorted(r["id"] for r in regras_do_aluno.values() if r["base"] == item["base"]
                  and item["fid"] in [r.get("fonte")] + list(r.get("apoio") or []) + list(r.get("conflito_com") or []))
    if usam:
        linhas.append(f"  Regras da sua base que citam este ato: {', '.join(uma_linha(u) for u in usam)}")
    if atual is not None and corpo_da_ficha(item["aluno"]) != corpo_da_ficha(item["texto"]):
        linhas += ["  Hoje a sua base diz:", recuar(corpo_da_ficha(item["aluno"]))]
    if atual is None or corpo_da_ficha(item["aluno"]) != corpo_da_ficha(item["texto"]):
        linhas += ["  A versão nova diz:", recuar(corpo_da_ficha(item["texto"]))]
    if travas:
        linhas.append("  ⚠️ trazer só este ato não é aceito por enquanto:")
        linhas += [f"    {x}" for x in travas]
    linhas.append("  Recomendada: " + ("adiar (acerte antes o que está acima)" if travas else
                                       "adiar (você mudou: compare com calma)" if item["editada"] else "trazer"))
    linhas.append(f"  Decida: {T.script} decidir <raiz> {item['id']} trazer|recusar|adiar --quem <nome> "
                  "--quando <AAAA-MM-DDTHH:MMZ>")
    linhas.append(f"  {FRASE_FICHA}")
    return linhas


def ficha_extra(i, n, item):
    nome = "família" if item["classe"] == "familia" else "tabela"
    if item["classe"] == "familia":
        linhas = [f"família {i} de {n} · {item['base']} · {item['id']} — prefixo {item['prefixo']}"]
    else:
        linhas = [f"tabela {i} de {n} · {item['base']} · {item['id']} — vale a partir de {data_br(item['data'])}"]
    linhas += [f"  Tipo: {item['tipo']}", f"  Editada por você: {'sim' if item['editada'] else 'não'}"]
    if item["editada"]:
        linhas.append(f"  ⚠️ você mudou esta {nome} na sua base. Trazer troca o seu texto; ele fica guardado em "
                      f"{T.registro}.")
    if item.get("retomada"):
        linhas.append(f"  ↻ o trazer anterior desta {nome} parou no meio: trazer de novo completa o que falta.")
    if item.get("adiada"):
        linhas.append(f"  Adiada por você em {data_br(item['adiada']['quando'][:10])}.")
    if item["classe"] == "familia":
        linhas.append("  Hoje a sua base diz:")
        linhas.append(recuar(json.dumps(item["aluno"], ensure_ascii=False, indent=2)) if item["aluno"] is not None
                      else "      não tem esta família")
        linhas.append("  A versão nova diz:")
        linhas.append(recuar(json.dumps(item["entrada"], ensure_ascii=False, indent=2)))
    else:
        if item["aluno"] is None:
            linhas.append("  Hoje a sua base: não tem esta tabela")
        else:
            linhas.append(f"  Hoje a sua base: tem outra versão desta tabela (sha256 {item['aluno_sha'][:12]}…)")
        linhas.append("  A versão nova:")
        try:
            desc = json.loads(item["texto"]).get("descricao")
        except (ValueError, AttributeError):
            desc = None
        if isinstance(desc, str) and desc.strip():
            linhas.append(recuar(f"descrição: {uma_linha(desc)}"))
        linhas.append(recuar(f"sha256 {item['sha'][:12]}… · {len(sem_cr(item['texto']).splitlines())} linha(s) de texto"))
    linhas.append(f"  Recomendada: {'adiar (você mudou: compare com calma)' if item['editada'] else 'trazer'}")
    linhas.append(f"  Decida: {T.script} decidir <raiz> {item['id']} trazer|recusar|adiar --quem <nome> "
                  "--quando <AAAA-MM-DDTHH:MMZ>")
    linhas.append(f"  {FRASE_FICHA}")
    return linhas


def cmd_novidades(args):
    if len(args) != 1:
        uso(f"{T.script} novidades <raiz>")
    raiz = args[0]
    if not os.path.isdir(raiz):
        uso(f"raiz inexistente: {raiz}")
    exigir_bases(raiz)
    semente = carregar_semente(os.environ.get(T.var_semente, T.semente_padrao))
    exigir_semente_na_forma(semente)
    registro = ler_registro(raiz)[1]
    itens, _ = calcular_novidades(raiz, semente, registro)
    for x in itens:   # os atos que vêm com cada regra, ditos antes da decisão
        if x.get("classe", "regra") == "regra":
            x["atos"] = linhas_dos_atos(raiz, semente, [x["regra"]] + x["cadeia"])
    if T.extras or any(x.get("classe") == "ficha" for x in itens) or fichas_de(raiz, semente, registro, itens_de_regra(itens))[2]:
        return novidades_com_extras(raiz, semente, registro, itens)
    if not itens:
        sair(EXIT_OK, "SEM NOVIDADES", ["a semente desta versão não traz regra nova nem mudada para decidir; "
                                        "a sua base não foi alterada"])
    n_novas = sum(1 for x in itens if x["tipo"] == "nova")
    tela(f"ℹ️ a semente da {T.skill_nome} {versao_skill()} traz {len(itens)} regra(s) para decidir "
          f"({n_novas} nova(s) · {len(itens) - n_novas} mudada(s)); a sua base não foi alterada.")
    for i, item in enumerate(itens, 1):
        tela()
        tela("\n".join(ficha(i, len(itens), item, semente)))
    tela()
    sair(EXIT_OK, f"NOVIDADES — {len(itens)} regra(s) para decidir", [
        f"decida uma por vez: {T.script} decidir <raiz> <regra> trazer|recusar|adiar --quem <nome> "
        "--quando <AAAA-MM-DDTHH:MMZ> [--motivo <texto>]"])


def itens_de_regra(itens):
    return [x for x in itens if x.get("classe", "regra") == "regra"]


def novidades_com_extras(raiz, semente, registro, itens):
    """O `novidades` com famílias, tabelas ou fichas de ato: tudo numa lista só, com os avisos da base própria e a
    contagem dos outros arquivos (DESIGN SDD_RTC_s4, Decisions 1, 5 e 9)."""
    validas, conflitos = avisos_da_propria(raiz)
    avisos = extras_de(raiz, semente, registro, itens_de_regra(itens))[2]
    outros = outros_mudados(raiz, semente) if T.extras else 0
    linha_outros = (f"ℹ️ {outros} outro(s) arquivo(s) da semente diferem da sua base (conceitos, padrões, índices): eles "
                    "não têm decisão por item; compare com a /sdd-kb.") if outros else None
    if not itens:
        for a in avisos:
            tela(f"⚠️ {a}")
        nada = "regra, família nem tabela nova ou mudada" if T.extras else "regra nem ficha de ato nova ou mudada"
        sair(EXIT_OK, "SEM NOVIDADES", [f"a semente desta versão não traz {nada} para "
                                        "decidir; a sua base não foi alterada"] + ([linha_outros] if linha_outros else []))
    conta = {c: sum(1 for x in itens if x.get("classe", "regra") == c) for c in ("regra", "familia", "tabela", "ficha")}
    partes = [f"{conta['regra']} regra(s)"]
    if T.extras:
        partes += [f"{conta['familia']} família(s)", f"{conta['tabela']} tabela(s)"]
    if conta["ficha"]:
        partes.append(f"{conta['ficha']} ficha(s) de ato")
    tela(f"ℹ️ a semente da {T.skill_nome} {versao_skill()} traz {len(itens)} item(ns) para decidir ({' · '.join(partes)}); "
          "a sua base não foi alterada.")
    for a in avisos:
        tela(f"⚠️ {a}")
    regras_do_aluno = carregar_kb(raiz)[1] if conta["ficha"] else {}
    for i, item in enumerate(itens, 1):
        tela()
        if item.get("classe") == "ficha":
            travas = travas_do_ato(raiz, semente, item, itens_de_regra(itens))
            tela("\n".join(ficha_do_ato(i, len(itens), item, semente, regras_do_aluno, travas)))
            continue
        if item.get("classe") in ("familia", "tabela"):
            tela("\n".join(ficha_extra(i, len(itens), item)))
            continue
        item = dict(item, interpretacao=validas.get(item["id"]), conflitos=conflitos.get(item["id"]))
        tela("\n".join(ficha(i, len(itens), item, semente)))
    tela()
    if linha_outros:
        tela(linha_outros)
    sair(EXIT_OK, f"NOVIDADES — {len(itens)} item(ns) para decidir", [
        f"decida um por vez: {T.script} decidir <raiz> <item> trazer|recusar|adiar --quem <nome> "
        "--quando <AAAA-MM-DDTHH:MMZ> [--motivo <texto>]"])


def campo_ruim(v):
    """Barra vertical, quebra de linha ou caractere de controle forjam linha no registro."""
    return len(v) > 200 or any(c == "|" or unicodedata.category(c) in ("Cc", "Zl", "Zp") for c in v)


def quando_valido(v):
    if not v or not RE_QUANDO.fullmatch(v):
        return False
    try:   # com segundos, eles também são conferidos
        datetime.strptime(v[:-1], "%Y-%m-%dT%H:%M:%S" if len(v) == 20 else "%Y-%m-%dT%H:%M")
    except ValueError:
        return False
    return True


def carregar_kb_normativo():
    """O kb_normativo.py da sdd-kb instalada ao lado da skill, lido da fonte (nunca de um .pyc) e sem gravar cache."""
    cam = os.path.join(os.path.dirname(T.skill), "sdd-kb", "scripts", "kb_normativo.py")
    if not os.path.isfile(cam):
        return None
    sys.dont_write_bytecode = True
    mod = types.ModuleType("kb_normativo_sdd_kb")
    mod.__file__ = cam
    sys.modules[mod.__name__] = mod
    try:
        exec(compile(ler(cam), cam, "exec", dont_inherit=True), mod.__dict__)
    except Exception:   # noqa: BLE001 — sdd-kb quebrada: a regra é gravada e o aluno regera o RULE_MAP depois
        sys.modules.pop(mod.__name__, None)
        return None
    return mod


def rule_map_novo(km, pasta_base, novos):
    """O RULE_MAP da base com os textos novos, calculado numa cópia de rules/ e do catálogo fora do projeto."""
    from pathlib import Path
    tmp = tempfile.mkdtemp(prefix=f"{T.tmp}decidir-")
    try:
        os.makedirs(os.path.join(tmp, "rules"))
        os.makedirs(os.path.join(tmp, "fontes"))
        regras = os.path.join(pasta_base, "rules")
        for nome in (os.listdir(regras) if os.path.isdir(regras) else []):
            if nome.endswith(".md") and os.path.isfile(os.path.join(regras, nome)):
                shutil.copyfile(os.path.join(regras, nome), os.path.join(tmp, "rules", nome))
        cat = os.path.join(pasta_base, "fontes", "CATALOGO.md")
        if os.path.isfile(cat):
            shutil.copyfile(cat, os.path.join(tmp, "fontes", "CATALOGO.md"))
        for rel, texto in novos.items():
            gravar(os.path.join(tmp, *rel.split("/")), texto)
        return km.render_rule_map(Path(tmp))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def inserir_na_tabela(texto, linhas_novas, cabecalho_tabela=None):
    """Acrescenta linhas ao fim da 1ª tabela (ou da que começa por `cabecalho_tabela`)."""
    linhas = texto.splitlines(keepends=True)
    inicio = None
    for i, l in enumerate(linhas):
        if l.strip().startswith("|") and (cabecalho_tabela is None or l.strip().startswith(cabecalho_tabela)):
            inicio = i
            break
    if inicio is None:
        return None
    fim = inicio
    while fim + 1 < len(linhas) and linhas[fim + 1].strip().startswith("|"):
        fim += 1
    if not linhas[fim].endswith("\n"):
        linhas[fim] += "\n"
    linhas[fim + 1:fim + 1] = [l + "\n" for l in linhas_novas]
    return "".join(linhas)


def anotar_indice(texto, entradas):
    """Acrescenta as entradas em `## Alterado desde a última revisão` (cria a seção se faltar)."""
    t = texto if texto.endswith("\n") else texto + "\n"
    faltam = [e for e in entradas if not re.search(rf"(?m)^{re.escape(e)}\s*$", t)]
    if not faltam:
        return t
    bloco = "".join(e + "\n" for e in faltam)
    m = re.search(r"(?m)^## Alterado desde a última revisão[ \t]*\r?\n", t)
    if m:
        fim = re.search(r"(?m)^(## |---[ \t]*$)", t[m.end():])
        corte = m.end() + (fim.start() if fim else len(t) - m.end())
        antes = t[:corte].rstrip("\n") + "\n"
        depois = t[corte:]
        return antes + bloco + ("\n" + depois if depois else "")
    secao = "## Alterado desde a última revisão\n\n" + bloco + "\n"
    m = re.search(r"(?m)^## O que (este domínio|esta base) NÃO cobre", t)
    if m:
        return t[:m.start()] + secao + t[m.start():]
    return t + "\n" + secao


def cerca_para(texto):
    maior = max((len(x) for x in re.findall(r"`+", texto)), default=0)
    return "`" * max(4, maior + 1)


def trazer_no_log(raiz, base, rid, rotulo="Regra"):
    """O log.md da base tem a entrada do `trazer` desta regra (`ingerir | Regra da semente <skill> <versão>: <id>` com
    `- decisão do aluno: trazer`): só assim a regra igual à semente e sem registro é retomada de um decidir que caiu
    antes de registrar, e não cópia feita à mão."""
    cam = os.path.join(raiz, "sdd", "kb", base, "log.md")
    if not os.path.isfile(cam):
        return False
    titulo = re.compile(rf"^## \[[^\]]*\] ingerir \| {rotulo} da semente {re.escape(T.skill_nome)} \S+: {re.escape(rid)}(?![\w.-])")
    for entrada in re.split(r"(?m)^(?=## )", sem_cr(ler(cam))):
        if titulo.match(entrada) and re.search(r"(?m)^- decisão do aluno: trazer\b", entrada):
            return True
    return False


def log_tem_trazer(log, rid):
    """O log.md já tem a entrada do trazer em que `rid` é a dona (ou o par de outra base)."""
    titulo = re.compile(rf"^## \[[^\]]*\] ingerir \| Regra da semente {re.escape(T.skill_nome)} \S+: .*(?<![\w-]){re.escape(rid)}(?![\w.-])")
    return any(titulo.match(e) and re.search(r"(?m)^- decisão do aluno: trazer\b", e)
               for e in re.split(r"(?m)^(?=## )", sem_cr(log)))


def entradas_de_trazer(log, rid, rotulo="Regra"):
    """As entradas do log.md em que `rid` foi trazida (dona, substituída ou par de outra base), na ordem do log."""
    titulo = re.compile(rf"^## \[[^\]]*\] ingerir \| {rotulo} da semente {re.escape(T.skill_nome)} \S+: .*(?<![\w-]){re.escape(rid)}(?![\w.-])")
    return [e for e in re.split(r"(?m)^(?=## )", sem_cr(log))
            if titulo.match(e) and re.search(r"(?m)^- decisão do aluno: trazer\b", e)]


def log_da_base(raiz, base):
    cam = os.path.join(raiz, "sdd", "kb", base, "log.md")
    return ler(cam) if os.path.isfile(cam) else ""


def trazer_pendente(raiz, registro, r):
    """O trazer desta regra começou (o log da base tem a entrada) e não terminou (o registro não tem a linha). Conta,
    em vez de procurar qualquer linha do registro: um adiar, ou o trazer de uma versão anterior, não esconde o trazer
    que caiu agora."""
    if not trazer_no_log(raiz, r["base"], r["id"]):
        return False
    trazidas = sum(1 for l in registro if l["id"] == r["id"] and l["decisao"] == "trazer")
    return len(entradas_de_trazer(log_da_base(raiz, r["base"]), r["id"])) > trazidas


def antes_no_log(raiz, x, rotulo="Regra"):
    """O SHA-256 que a regra tinha antes do trazer que caiu, anotado na linha `- antes:` da entrada do log (gravada
    antes da base)."""
    for e in reversed(entradas_de_trazer(log_da_base(raiz, x["base"]), x["id"], rotulo)):
        m = re.search(rf"(?m)^- antes:.*?(?<![\w-]){re.escape(x['id'])} ([0-9a-f]{{64}}|—)", e)
        if m:
            return m.group(1)
    return "?"


def trava_no_temporario(raiz):
    """Um arquivo vazio por projeto, fora dele: todo `manter-cpf` do projeto disputa o mesmo, qualquer que seja o DEFINE."""
    nome = hashlib.sha256(os.path.normcase(canon(raiz)).encode("utf-8", "surrogatepass")).hexdigest()[:12]
    caminho = os.path.join(tempfile.gettempdir(), f"sdd-cpf-{nome}.lock")
    os.close(os.open(caminho, os.O_RDWR | os.O_CREAT, 0o600))
    return caminho


def travar_sdd(raiz, alvo=None):
    """Um decidir (ou registrar) por vez; a trava some com o processo, mesmo depois de uma queda. No POSIX, é a da
    pasta sdd/ (fcntl); no Windows (msvcrt), a de um byte bem além do fim de um arquivo que já existe na base e que a
    decisão não regrava (`alvo`, caminho ou função que o devolve; sem ele, sdd/kb/_index.yaml): nenhum arquivo novo na
    base do aluno, e a leitura do arquivo não é bloqueada. Sem nenhuma das duas, não grava: sem trava, duas decisões juntas perdem uma à outra."""
    global _TRAVA
    ocupado = ["outro decidir está gravando nesta base agora", "→ espere ele terminar e rode de novo; nada foi gravado"]
    try:
        import fcntl
    except ImportError:
        fcntl = None
    if fcntl is not None:
        try:
            _TRAVA = os.open(os.path.join(raiz, "sdd"), os.O_RDONLY)
        except OSError as e:
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"não consegui abrir a pasta sdd/ do projeto: {e.strerror or e}",
                                                         "→ rode na raiz do projeto ou passe --raiz; nada foi gravado"])
        try:
            fcntl.flock(_TRAVA, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", ocupado)
        return
    try:
        import msvcrt
    except ImportError:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", ["este sistema não tem trava de arquivo (fcntl nem msvcrt)",
                                                     "nada foi gravado"])
    arquivo = alvo or os.path.join(raiz, "sdd", "kb", "_index.yaml")
    try:
        if callable(arquivo):
            arquivo = arquivo()
        _TRAVA = os.open(arquivo, os.O_RDWR)
        os.lseek(_TRAVA, TRAVA_POSICAO, os.SEEK_SET)
    except OSError as e:
        em_uso = "a pasta temporária do computador" if callable(arquivo) else nome_do_travado(arquivo, raiz)
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"não consegui travar a base: {e.strerror or e}",
                                                     f"→ feche o que estiver usando {em_uso} e rode de novo; nada foi "
                                                     "gravado"])
    try:
        msvcrt.locking(_TRAVA, msvcrt.LK_NBLCK, 1)
    except OSError:   # o byte está com outro decidir
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", ocupado)


def nome_do_travado(arquivo, raiz):
    """O arquivo da trava para a mensagem: relativo ao projeto, se ele estiver no mesmo disco."""
    try:
        return os.path.relpath(arquivo, raiz)
    except ValueError:   # Windows: a pasta temporária e o projeto em discos diferentes
        return arquivo


_TRAVA = None
TRAVA_POSICAO = 0x7FFFFF00   # byte da trava do Windows: bem além do fim do arquivo


CURINGA = re.compile(r"[*?\[,;\s]")
TUDO = ("todas", "todos", "tudo", "all")


def um_item(rid):
    """O id é de um item só: nada de lista, curinga ou 'todas' (S20: uma decisão por item)."""
    return not (CURINGA.search(rid) or rid.strip().lower() in TUDO)


def exigir_alcance_do_aluno(raiz, base):
    """O arquivo de famílias da base, se existe, tem de estar na forma; senão, nada é gravado (AT-006)."""
    if not base or not base_do_tema(base) or base == T.propria:
        return
    cam = os.path.join(raiz, "sdd", "kb", base, T.ext_familias)
    erro = alcance_do_aluno(cam)[1] if os.path.isfile(cam) else None
    if erro:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"o seu {T.ext_familias} de {base} {erro}",
                                                     "→ corrija-o e rode de novo; nada foi gravado"])


def decidir_extra(raiz, rid, decisao, quem, quando, motivo, semente, reg_txt, registro, itens_regra):
    """O `decidir` de uma família, de uma tabela (DESIGN SDD_RTC_s4, Decision 4) ou da ficha de um ato: trocar só aquela
    entrada do arquivo de famílias, copiar aquela tabela, ou gravar a ficha e a linha do ato no catálogo; log, índice e
    registro como no trazer de regra."""
    itens, todos, avisos_x = extras_de(raiz, semente, registro, itens_regra)
    x = todos.get(rid)
    rotulo = ROTULO[x["classe"]] if x else None
    ja = None if x is None else (ato_decidido(registro, x) if x["classe"] == "ficha"
                                 else ultima_decisao(registro, rid, x["sha"], ("trazer", "recusar")))
    if ja and not x["retomada"]:
        sair(EXIT_OK, "JÁ DECIDIDA", [f"ℹ️ esta versão de {rid} já foi decidida em {data_br(ja['quando'][:10])} "
                                      f"({ja['decisao']}); nada foi gravado."])
    item = next((y for y in itens if y["id"] == rid), None)
    if item is None and x is not None and x.get("dono"):
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"a ficha {rid} vem junto com a regra {x['dono']}",
                                                     f"→ decida {x['dono']}", "nada foi gravado"])
    if item is None:
        sobre = [a for a in avisos_x if f" {rid} " in f" {a} "]
        if sobre:
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", sobre + ["nada foi gravado"])
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"{rid} não está na lista das novidades desta semente",
                                                     f"→ rode {T.script} novidades <raiz> e use um id da lista",
                                                     "nada foi gravado"])
    if item["retomada"] and decisao != "trazer":
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
            f"o trazer anterior de {rid} parou no meio: parte dele já está na sua base",
            f"→ complete com: {T.script} decidir <raiz> {rid} trazer --quem <nome> --quando <AAAA-MM-DDTHH:MMZ>",
            "nada foi gravado"])
    base, dia = item["base"], quando[:10]
    pasta = os.path.join(raiz, "sdd", "kb", base)
    escritas, blocos, avisos = {}, [], []
    antes = item["aluno_sha"] or "—"
    if item["retomada"]:
        antes = antes_no_log(raiz, item, rotulo)
    arquivo = (T.ext_familias if item["classe"] == "familia"
               else "" if item["classe"] == "ficha"
               else f"{T.ext_tabelas}/{item['data']}/{item['arquivo']}")
    arquivos = [arquivo]
    trocados = []
    if decisao == "trazer" and item["classe"] == "ficha":   # o ato é o par: a ficha e a linha do catálogo
        travas = travas_do_ato(raiz, semente, item, itens_regra, com_validador=False)
        if travas:
            recusa_do_ato(base, travas)
        v, do_ato, novos, do_aluno = plano_do_ato(raiz, semente, item)
        avisos += v["avisos"]
        if v["sem_linha"]:
            avisos.append(aviso_sem_linha(base, v["sem_linha"]))
        trocados = v["trocados"]
        escritas.update(do_ato)
        arquivos = list(v["arquivos"])
        cat_cam = os.path.join(pasta, "fontes", "CATALOGO.md")
        if novos:
            if novos["fontes/CATALOGO.md"] is None:
                sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"não achei a tabela de fontes/CATALOGO.md de {base}",
                                                             "→ corrija-o com a sdd-kb e rode de novo; nada foi gravado"])
            arquivos.append("fontes/CATALOGO.md")
        if novos or item["retomada"]:   # a 1ª tentativa pode ter gravado o catálogo e caído antes do mapa
            rm, av_rm = mapa_regerado(carregar_kb_normativo(), pasta, base, novos)
            avisos += [av_rm] if av_rm else []
            if rm is not None:
                escritas[os.path.join(pasta, "RULE_MAP.md")] = rm
                arquivos.append("RULE_MAP.md")
        if item["retomada"]:
            log_certo = log_da_retomada(raiz, base, rid, rotulo, v, do_aluno)
            if log_certo is not None:
                escritas[os.path.join(pasta, "log.md")] = log_certo
            dia, ja_anunciados = tentativa_no_log(raiz, base, rid, dia, rotulo)
            arquivos += [a for a in ja_anunciados if a not in arquivos]
        exigir_dentro_da_base(raiz, base, [item["destino"], cat_cam] + list(v["fichas"]))
        blocos += [bloco_que_saiu(rid, o_que, texto, quando) for _, o_que, texto in v["sairam"]]
    elif decisao == "trazer" and not (item["retomada"] and item["estado"] == "igual"):
        if item["classe"] == "familia":
            cam = item["destino"]
            if os.path.isfile(cam):
                dado, erro = alcance_do_aluno(cam)
                if erro:
                    sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"o seu {T.ext_familias} de {base} {erro}",
                                                                 "→ corrija-o e rode de novo; nada foi gravado"])
            else:
                dado = {"familias": []}
            familias = dado["familias"]
            nova_entrada = item["entrada"]
            i = next((k for k, f in enumerate(familias) if f["prefixo"] == item["prefixo"]), None)
            if i is None:
                familias.append(nova_entrada)
            else:
                familias[i] = nova_entrada
            escritas[cam] = json.dumps(dado, ensure_ascii=False, indent=2) + "\n"
            saiu = json.dumps(item["aluno"], ensure_ascii=False, indent=2) if item["editada"] else None
        else:
            escritas[item["destino"]] = item["texto"]
            saiu = sem_cr(item["aluno"]) if item["editada"] else None
            if saiu is not None and saiu.endswith("\n"):
                saiu = saiu[:-1]   # o bloco devolve esta quebra; as linhas em branco do fim ficam
        if saiu is not None:
            cerca = cerca_para(saiu)
            blocos.append(f"### {rid} — texto que saiu em {quando}\n\n{cerca}json\n{saiu}\n{cerca}\n")
    if decisao == "trazer":
        exigir_dentro_da_base(raiz, base, [item["destino"]])
        log_cam = os.path.join(pasta, "log.md")
        log = ler(log_cam) if os.path.isfile(log_cam) else f"# Log — {base}\n"
        log = log if log.endswith("\n") else log + "\n"
        if not item["retomada"]:
            escritas[log_cam] = (log + f"\n## [{dia}] ingerir | {rotulo} da semente {T.skill_nome} {versao_skill()}: "
                                 f"{rid}\n\n- arquivos: {', '.join(arquivos)}, index.md\n- antes: {rid} {antes}\n"
                                 f"{linha_dos_trocados(trocados)}"
                                 f"- decisão do aluno: trazer ({quem}, {quando})\n")
        idx_cam = os.path.join(pasta, "index.md")
        if os.path.isfile(idx_cam):
            idx = ler(idx_cam)
            # a retomada completa o índice, sem repetir a entrada que a 1ª tentativa já gravou (com outra data)
            faltam = [a for a in arquivos if a != "RULE_MAP.md"
                      and not (item["retomada"] and item["classe"] != "ficha" and re.search(rf"(?m)^- {re.escape(a)} — ", idx))]
            if faltam:
                escritas[idx_cam] = anotar_indice(idx, [f"- {a} — {dia} (ingerir)" for a in faltam])
        else:
            avisos.append(f"{base} não tem index.md: anote a mudança à mão")
        if item["classe"] == "ficha" and not item["retomada"]:   # com tudo o que vai ser gravado, inclusive a data no log
            recusas = recusas_novas(raiz, base, escritas)
            if recusas:
                recusa_do_ato(base, linhas_das_recusas(base, recusas))
            avisos += [aviso_sem_conferir(base)] if recusas is None else []
    depois = item["sha"] if decisao == "trazer" else "—"
    if decisao != "trazer":   # a base não muda: antes e depois são o que ela tem (— se não tem o item)
        antes = depois = item["aluno_sha"] or "—"
    linha = f"| {quando} | {rid} | {base} | {decisao} | {quem} | {item['sha']} | {antes} | {depois} | {motivo or '—'} |"
    gravar_decisao(raiz, reg_txt, [linha], blocos, escritas, rid)
    nome = rotulo.upper()
    if decisao == "trazer":
        sair(EXIT_OK, f"{nome} TRAZIDA — {rid}", [
            f"✅ {rid} trazida para {base}; log e índice anotados.", f"a decisão ficou em {T.registro}"] + avisos)
    if decisao == "recusar":
        sair(EXIT_OK, f"RECUSA REGISTRADA — {rid}", [
            f"{rid} recusada: não volta enquanto a semente trouxer a mesma versão; a sua base não foi alterada",
            f"o motivo ficou em {T.registro}"])
    sair(EXIT_OK, f"ADIADA — {rid}", [f"{rid} adiada ({nome.lower()}): volta na próxima revisão; a sua base não foi "
                                      "alterada"])


def bloco_que_saiu(rid, o_que, texto, quando):
    texto = texto[:-1] if texto.endswith("\n") else texto   # o bloco devolve esta quebra
    cerca = cerca_para(texto)
    return f"### {rid} — {o_que} em {quando}\n\n{cerca}markdown\n{texto}\n{cerca}\n"


def gravar_decisao(raiz, reg_txt, linhas_reg, blocos, escritas, rid):
    """Grava a decisão: o texto que saiu e a base primeiro, o registro com as linhas por último. Nada é gravado se
    um destino não aceita escrita, ou se um caminho cai na base própria do aluno, que nunca é gravada."""
    propria = os.path.join(raiz, "sdd", "kb", T.propria) if T.propria else None
    dentro = [c for c in escritas if propria and (os.path.realpath(c) + os.sep).startswith(
        os.path.realpath(propria) + os.sep)]
    if dentro:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"a decisão gravaria em {T.propria}, que é só sua: "
                                                     f"{os.path.relpath(dentro[0], raiz)}", "nada foi gravado"])
    # o registro: criado do template se faltar; linhas na tabela, texto que saiu no fim
    reg = reg_txt
    # o texto que saiu já guardado por uma tentativa que caiu depois de guardá-lo não entra 2 vezes
    blocos = [b for b in blocos if not (reg and b.strip("\n") in reg)]
    # o que a pessoa escreveu na base dela pode trazer CPF: o registro nunca ganha uma cópia do número
    com_cpf = [f"o texto que sairia de {b.splitlines()[0][4:].split(' — ')[0]} traz um CPF inteiro ({m})"
               for b in blocos for _, m in cpfs(b)] if T.cpf else []
    if com_cpf:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", com_cpf + [
            "→ no arquivo da sua base, escreva [CPF] no lugar do número e rode de novo; nada foi gravado"])
    template = os.path.join(T.skill, *T.registro_template.split("/")) if T.registro_template else None
    if reg is None:
        reg = ler(template) if template and os.path.isfile(template) else registro_padrao()
    novo_reg = inserir_na_tabela(reg, linhas_reg, "| Quando")
    if novo_reg is None:
        novo_reg = (reg if reg.endswith("\n") else reg + "\n") + "\n## Decisões\n\n" + CAB_REGISTRO + \
            "".join(l + "\n" for l in linhas_reg)
    if blocos:
        if not re.search(r"(?m)^## Texto que saiu\s*$", novo_reg):
            novo_reg += "\n## Texto que saiu\n"
        novo_reg = novo_reg.rstrip("\n") + "\n\n" + "\n".join(blocos)

    # nada é gravado se algum destino não aceita escrita; e o texto que saiu de uma regra editada vai ao registro antes
    # da base, para nunca ficar só na memória
    reg_cam = os.path.join(raiz, *T.registro.split("/"))
    exigir_destinos(raiz, "DECISÃO NÃO GRAVADA", {**escritas, reg_cam: novo_reg})
    sem_escrita = [os.path.relpath(c, raiz) for c in list(escritas) + [reg_cam] if not pode_gravar(c)]
    if sem_escrita:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"sem permissão de escrita: {', '.join(sem_escrita)}",
                                                     "→ libere a escrita e rode de novo; nada foi gravado"])
    # o log de cada base vai antes das regras, e é ele que marca o trazer começado; se o disco falhar no meio, o mesmo
    # comando, rodado de novo, completa o par
    ordem = sorted(escritas, key=lambda c: 0 if os.path.basename(c) == "log.md" else 1)
    try:
        if blocos:
            guardado = reg if reg.endswith("\n") else reg + "\n"
            if not re.search(r"(?m)^## Texto que saiu\s*$", guardado):
                guardado += "\n## Texto que saiu\n"
            gravar(reg_cam, guardado.rstrip("\n") + "\n\n" + "\n".join(blocos))
        # a base, e o registro com as linhas por último (a retomada só registra)
        for cam in ordem:
            gravar(cam, escritas[cam])
        gravar(reg_cam, novo_reg)
    except OSError as e:
        sair(EXIT_REPROVADO, "DECISÃO INTERROMPIDA", [
            f"falhou ao gravar {os.path.relpath(e.filename, raiz) if e.filename else 'um arquivo'}: {e.strerror or e}",
            f"→ resolva (espaço em disco, permissão) e rode de novo o mesmo comando: o trazer de {rid} continua de "
            "onde parou"])


def cmd_decidir(args):
    args = list(args)
    quem = tirar_opcao(args, "--quem")
    quando = tirar_opcao(args, "--quando")
    motivo = tirar_opcao(args, "--motivo")
    if len(args) != 3:
        uso(f"{T.script} decidir <raiz> <item> trazer|recusar|adiar --quem <nome> --quando <AAAA-MM-DDTHH:MMZ> "
            "[--motivo <texto>] — uma decisão por item")
    raiz, rid, decisao = args
    if not os.path.isdir(raiz):
        uso(f"raiz inexistente: {raiz}")
    if not um_item(rid):
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
            f"uma decisão por item: '{rid}' parece lista, curinga ou 'todas'",
            f"→ rode {T.script} novidades <raiz> e decida cada item numa chamada própria; nada foi gravado"])

    # (1) entrada válida; nada é gravado antes disto
    erros = []
    if decisao not in DECISOES_SEMENTE:
        erros.append(f"decisão '{decisao}' fora de {' · '.join(DECISOES_SEMENTE)}")
    for nome, v in (("--quem", quem), ("--motivo", motivo)):
        if v is None:
            continue
        if campo_ruim(v):
            erros.append(f"{nome} com barra vertical, quebra de linha, caractere de controle ou mais de 200 caracteres")
    if T.trilha_rigida:
        erros += [e for e in limpar_textos({"--quem": quem, "--motivo": motivo})[0] if e not in erros]
    quem, motivo = (quem or "").strip(), (motivo or "").strip()
    if not quem:
        erros.append("falta --quem <nome de quem decide>")
    if not quando_valido(quando):
        erros.append("falta --quando válido, em UTC: AAAA-MM-DDTHH:MMZ (ex.: 2027-02-03T14:05Z)")
    if decisao == "recusar" and not motivo:
        erros.append(f"recusar pede --motivo <texto>: o motivo fica em {T.registro}")
    if erros:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", erros + ["→ corrija e rode de novo; nada foi gravado"])

    exigir_bases(raiz)
    if T.registro:
        reg_cam = os.path.join(raiz, *T.registro.split("/"))
        if os.path.lexists(reg_cam) and (os.path.islink(reg_cam) or not os.path.isfile(reg_cam)):
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"{T.registro} não é um arquivo comum (pasta ou link)",
                                                         "→ troque-o pelo arquivo do registro; nada foi gravado"])
    travar_sdd(raiz)
    semente = carregar_semente(os.environ.get(T.var_semente, T.semente_padrao))
    exigir_semente_na_forma(semente)
    reg_txt, registro = ler_registro(raiz)
    itens, regras = calcular_novidades(raiz, semente, registro)
    if T.ext_familias:   # AT-006: com o arquivo de famílias da base do item fora da forma, nada é gravado
        base_item = rid.split("/", 1)[0] if "/" in rid else (regras.get(rid) or {}).get("base")
        exigir_alcance_do_aluno(raiz, base_item)
    if "/" in rid and (T.extras or T.re_ficha.fullmatch(rid)):
        return decidir_extra(raiz, rid, decisao, quem, quando, motivo, semente, reg_txt, registro, itens_de_regra(itens))
    vencidas = avisos_da_propria(raiz)[0] if decisao == "trazer" else {}

    # (2) a mesma versão já decidida (trazer ou recusar) não repete efeito
    r = regras.get(rid)
    ja = ultima_decisao(registro, rid, r["sha"], ("trazer", "recusar")) if r else None
    if ja is not None:
        sair(EXIT_OK, "JÁ DECIDIDA", [f"ℹ️ esta versão de {rid} já foi decidida em {data_br(ja['quando'][:10])} "
                                      f"({ja['decisao']}); nada foi gravado."])

    # (3) só item da lista atual, salvo a retomada de um trazer que caiu antes de registrar
    item = next((x for x in itens if x["id"] == rid), None)
    retomada = (item is None and decisao == "trazer" and r is not None and r["estado"] == "igual"
                and not any(l["id"] == rid for l in registro) and trazer_no_log(raiz, r["base"], rid))
    if item is None and not retomada:
        linhas = [f"{rid} não está na lista das novidades desta semente"]
        dono = next((x["id"] for x in itens if any(c["id"] == rid for c in x.get("cadeia", ()))), None)
        if dono:
            linhas.append(f"→ {rid} vem junto com {dono}, que a substitui: decida {dono}")
        else:
            linhas.append(f"→ rode {T.script} novidades <raiz> e use um id da lista")
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", linhas + ["nada foi gravado"])
    if item is not None and item.get("retomada") and decisao != "trazer":
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
            f"o trazer anterior de {rid} parou no meio: parte do par já está na sua base",
            f"→ complete com: {T.script} decidir <raiz> {rid} trazer --quem <nome> --quando <AAAA-MM-DDTHH:MMZ>",
            "nada foi gravado"])

    def linha(x, antes, depois):
        m = motivo
        if x["id"] in vencidas:   # o trazer vence a interpretação adotada na base própria (G04)
            m = (motivo + "; " if motivo else "") + f"vence a interpretação adotada {vencidas[x['id']]}"
        return (f"| {quando} | {x['id']} | {x['base']} | {decisao} | {quem} | {x['sha']} | {antes} | {depois} | "
                f"{m or '—'} |")

    escritas, linhas_reg, blocos, avisos, conferir = {}, [], [], [], []
    if retomada:   # o sha de antes ficou na linha `- antes:` do log, gravado antes da regra
        linhas_reg.append(linha(r, antes_no_log(raiz, r), r["sha"]))
    elif decisao != "trazer":
        r0 = item["regra"]
        igual = (sha_texto(r0["aluno"]) if r0["aluno"] is not None else "—") if T.extras else "—"
        linhas_reg.append(linha(r0, igual, igual))
    else:
        gravadas = [x for x in [item["regra"]] + item["cadeia"] if x["estado"] != "igual"]
        ja = item.get("ja_gravadas") or []   # trazer pendente: gravadas antes da queda; só registro e índice

        def antes_de(x):
            return antes_no_log(raiz, x) if x in ja else sha_texto(x["aluno"]) if x["aluno"] is not None else "—"

        por_base = {}
        for x in sorted(ja + gravadas, key=lambda y: ([item["regra"]] + item["cadeia"] + ja).index(y)):
            por_base.setdefault(x["base"], []).append(x)
            if x in ja:
                linhas_reg.append(linha(x, antes_no_log(raiz, x), x["sha"]))
                continue
            escritas[x["destino"]] = x["texto"]
            linhas_reg.append(linha(x, antes_de(x), x["sha"]))
            editada = x["editada"]
            if not editada:
                continue
            saiu = sem_cr(x["aluno"]).rstrip("\n")
            cerca = cerca_para(saiu)
            blocos.append(f"### {x['id']} — texto que saiu em {quando}\n\n{cerca}markdown\n{saiu}\n{cerca}\n")
        km = carregar_kb_normativo()
        dia = quando[:10]
        for base, xs in sorted(por_base.items()):
            pasta = os.path.join(raiz, "sdd", "kb", base)
            exigir_dentro_da_base(raiz, base, [x["destino"] for x in xs])
            arquivos = [f"rules/{x['id']}.md" for x in xs]
            novos = {f"rules/{x['id']}.md": x["texto"] for x in xs}
            # as fontes que a regra cita: a linha que falta ou mudou no catálogo e a ficha de cada ato
            cat_cam = os.path.join(pasta, "fontes", "CATALOGO.md")
            cat_aluno, do_aluno = catalogo_do_aluno(raiz, base)
            fids = []
            for x in xs:
                fids += [f for f in fontes_da_regra(semente, base, x["regra"]) if f not in fids]
            v = levar_fontes(raiz, semente, base, fids, do_aluno)
            if v["sem_linha"]:
                avisos.append(aviso_sem_linha(base, v["sem_linha"]))
            if v["novas"] or v["trocas"]:
                novo_cat = trocar_linhas(cat_aluno, v["trocas"]) if cat_aluno is not None else None
                if v["novas"] and novo_cat is not None:
                    novo_cat = inserir_na_tabela(novo_cat, v["novas"])
                if novo_cat is None:
                    faltam = set(catalogo_por_id("\n".join(v["novas"]))) | set(v["sem_linha"])
                    avisos.append(f"não achei a tabela de fontes/CATALOGO.md de {base} → acrescente "
                                  f"{', '.join(f for f in fids if f in faltam)} com a sdd-kb")
                else:
                    escritas[cat_cam] = novo_cat
                    novos["fontes/CATALOGO.md"] = novo_cat
                    arquivos.append("fontes/CATALOGO.md")
            if v["fichas"] or "fontes/CATALOGO.md" in arquivos:
                exigir_dentro_da_base(raiz, base, list(v["fichas"]) + [cat_cam])
            escritas.update(v["fichas"])
            arquivos += v["arquivos"]
            avisos += v["avisos"]
            # o ato que veio pode alcançar outra regra da base: recusar travaria duas regras do mesmo ato, então avisa
            outras = [x for x in itens_de_regra(itens) if x is not item]
            choques = choques_novos(raiz, base, v, do_aluno, [x["texto"] for x in xs])
            avisos += [f"⚠️ {linha_do_choque(rid_x, frase, outras, 'em seguida')}" for rid_x, frase in choques]
            if any(x["regra"].get("apoio") or x["regra"].get("conflito_com") for x in xs) or any(
                    estado_do_ato(raiz, semente, base, f, do_aluno) for f in fids):   # regra sem ato segue como na v2.74.0
                conferir.append((base, {rid_x for rid_x, _ in choques}))
            # RULE_MAP regerado pela sdd-kb instalada ao lado
            rm, aviso_rm = mapa_regerado(km, pasta, base, novos)
            if aviso_rm:
                avisos.append(aviso_rm)
            if rm is not None:
                escritas[os.path.join(pasta, "RULE_MAP.md")] = rm
                arquivos.append("RULE_MAP.md")
            # log.md e índice
            arquivos.append("index.md")
            subst = [c["id"] for c in item["cadeia"] + ja if c in xs and c is not item["regra"]]
            titulo = item["id"] + (f" (substitui {', '.join(subst)})" if subst else "")
            if base != item["base"]:
                titulo = f"{', '.join(x['id'] for x in xs)} (par de {item['id']})"
            log_cam = os.path.join(pasta, "log.md")
            log = ler(log_cam) if os.path.isfile(log_cam) else f"# Log — {base}\n"
            log = log if log.endswith("\n") else log + "\n"
            if not (item.get("retomada") and log_tem_trazer(log, item["id"])):
                escritas[log_cam] = (log + f"\n## [{dia}] ingerir | Regra da semente {T.skill_nome} {versao_skill()}: "
                                     f"{titulo}\n\n- arquivos: {', '.join(arquivos)}\n"
                                     f"- antes: {', '.join(x['id'] + ' ' + antes_de(x) for x in xs)}\n"
                                     f"{linha_dos_trocados(v['trocados'])}"
                                     f"- decisão do aluno: trazer ({quem}, {quando})\n")
            else:
                log_certo = log_da_retomada(raiz, base, item["id"], "Regra", v, do_aluno)
                if log_certo is not None:
                    escritas[log_cam] = log_certo
            idx_cam = os.path.join(pasta, "index.md")
            if os.path.isfile(idx_cam):
                dia_idx = dia
                if item.get("retomada"):   # o que a 1ª tentativa gravou e não chegou a anotar no índice
                    dia_idx, ja_anunciados = tentativa_no_log(raiz, base, item["id"], dia)
                    arquivos += [a for a in ja_anunciados if a not in arquivos]
                entradas = [f"- {a} — {dia_idx} (ingerir)" for a in arquivos if a.startswith(("rules/", "fontes/"))]
                escritas[idx_cam] = anotar_indice(anotar_conflitos(ler(idx_cam), xs), entradas)
            else:
                avisos.append(f"{base} não tem index.md: anote a mudança à mão")

    for base, ditas in conferir:   # o que as regras acima não previram: quem diz é o validador, sobre uma cópia
        recusas = recusas_novas(raiz, base, escritas)
        if recusas is None:
            avisos.append(aviso_sem_conferir(base))
            continue
        recusas = [l for l in recusas if not any(re.search(rf"(?<![\w-]){re.escape(d)}(?![\w-])", l) for d in ditas)]
        avisos += [l if l.startswith("→") else f"⚠️ {l}" for l in linhas_das_recusas(base, recusas)]
    gravar_decisao(raiz, reg_txt, linhas_reg, blocos, escritas, rid)

    if retomada:
        sair(EXIT_OK, f"DECISÃO REGISTRADA — {rid}", [
            f"↻ {rid} já estava igual à semente na sua base (o decidir anterior parou antes de registrar): só registrei"]
            + avisos)
    if decisao == "trazer":
        par = f" (com {', '.join(c['id'] for c in item['cadeia'])}, que ela substitui)" if item["cadeia"] else ""
        sair(EXIT_OK, f"REGRA TRAZIDA — {rid}", [
            f"✅ {rid}{par} trazida para {item['base']}; log e índice anotados.",
            f"a decisão ficou em {T.registro}"] + avisos)
    if decisao == "recusar":
        sair(EXIT_OK, f"RECUSA REGISTRADA — {rid}", [
            f"{rid} recusada: não volta enquanto o texto da semente for o mesmo; a sua base não foi alterada",
            f"o motivo ficou em {T.registro}"])
    sair(EXIT_OK, f"ADIADA — {rid}", [f"{rid} adiada: volta na próxima revisão; a sua base não foi alterada"])


# ── registrar e aplicar (recursos.conflito) ──────────────────────────────────────────────────────────────────

def raiz_do_relatorio(relatorio, raiz):
    return raiz or achar_raiz(relatorio)


def criar_propria(raiz, quem, quando):
    """{caminho: texto} da base própria do aluno (index.md, log.md, interpretacoes.md) e o _index.yaml com a entrada,
    para gravar junto com a 1ª interpretação adotada. `rules/` nasce vazia."""
    pasta = os.path.join(raiz, "sdd", "kb", T.propria)
    molde = os.path.join(T.skill, *T.textos.get("propria_template", "assets/PROPRIA.md").split("/"))
    idx = ler(molde) if os.path.isfile(molde) else f"# {T.propria}\n\n> **Revisado por:** {{quem}}\n"
    escritas = {
        os.path.join(pasta, "interpretacoes.md"): T.textos.get("interpretacoes_titulo", "# Interpretações adotadas")
        + "\n\n" + CAB_INTERPRETACOES,
    }
    # a base própria que o escritório já tem (regras, índice e histórico, ainda sem interpretação) não é recriada:
    # só ganha a tabela e uma linha no log
    cam_idx, cam_log = os.path.join(pasta, "index.md"), os.path.join(pasta, "log.md")
    if not os.path.isfile(cam_idx):
        escritas[cam_idx] = idx.replace("{quem}", quem).replace("{quando}", quando[:10])
    entrada_log = (f"## [{quando[:10]}] criar | tabela de interpretações adotadas\n\n"
                   f"- criada pelo {T.script} registrar ({quem}, {quando})\n")
    if os.path.isfile(cam_log):
        escritas[cam_log] = ler(cam_log).rstrip("\n") + "\n\n" + entrada_log
    else:
        escritas[cam_log] = f"# Log — {T.propria}\n\n## [{quando[:10]}] criar | base própria do escritório\n\n" \
                            f"- criada pelo {T.script} registrar ({quem}, {quando})\n"
    index = os.path.join(raiz, "sdd", "kb", "_index.yaml")
    atual = ler(index) if os.path.isfile(index) else INDEX_NOVO
    entrada = T.textos.get("propria_dominio", f"  {T.propria}:\n    path: {T.propria}/\n").replace(
        "{quando}", quando[:10])
    novo, _ = registrar_dominios(atual, {T.propria: entrada})
    if novo != atual or not os.path.isfile(index):
        escritas[index] = novo
    return escritas


def limpar_textos(campos):
    """([erro], {opção: valor limpo}) dos textos que a pessoa escreve na decisão. O marcador de vazio ("-", "—", "…")
    vale como ausente: é o mesmo critério do funil e do conferir."""
    erros = [f"{nome} com barra vertical, quebra de linha, caractere de controle ou mais de 200 caracteres"
             for nome, v in campos.items() if v is not None and campo_ruim(v)]
    limpos = {}
    for nome, v in campos.items():
        v = (v or "").strip()
        if v and v in VAZIO:
            erros.append(f"{nome} '{v}' é marcador de vazio: escreva o valor de verdade")
        if "**" in v:
            erros.append(f"{nome} com '**', a marca dos campos da linha de decisão: escreva sem ela")
        limpos[nome] = "" if v in VAZIO else v
    return erros, limpos


def faltas_de_quem_e_quando(quem, quando):
    faltas = [] if quem else ["falta --quem <nome de quem decide>"]
    if not quando_valido(quando):
        faltas.append("falta --quando válido, em UTC: AAAA-MM-DDTHH:MMZ (ex.: 2027-02-03T14:05Z)")
    return faltas


def travar_para_registrar(raiz):
    """A trava antes de ler o que se vai regravar: dois registros juntos nunca preparam a escrita da mesma leitura. No
    Windows ela fica no index.md de uma base do tema, que estes verbos nunca regravam (o 1º registrar regrava
    sdd/kb/_index.yaml, e um arquivo aberto não pode ser trocado por os.replace)."""
    instaladas = bases_instaladas(raiz)
    travar_sdd(raiz, os.path.join(raiz, "sdd", "kb", instaladas[0], "index.md") if instaladas else None)


def exigir_dentro(raiz, resultado, *caminhos):
    """AT-011: com os links resolvidos, o que se vai gravar fica dentro do projeto; senão, nada é lido nem gravado."""
    fora = [c for c in caminhos if not dentro(c, raiz)]
    if fora:
        sair(EXIT_REPROVADO, resultado, [f"fora da raiz do projeto: {c}" for c in fora] + ["nada foi gravado"])
    recusar_cpf_no_comando([caminho_no_projeto(c, raiz) for c in caminhos])   # um link pode levar a um nome com CPF


def trocar_decisao(rel_txt, achado_id, linha_nova, guardar=False):
    """O relatório com a linha Decisão do achado trocada; None se o achado ou a linha não existem. Com `guardar`, a
    linha antiga fica logo abaixo, inteira, acima das que já estavam guardadas."""
    linhas = rel_txt.splitlines(keepends=True)
    dentro_do_achado = cerca = False
    for i, l in enumerate(linhas):
        if re.match(r"\s*(```|~~~)", l):   # exemplo cercado não é o achado: o mesmo critério do ler_relatorio
            cerca = not cerca
            continue
        if cerca:
            continue
        m = re.match(r"^###\s+(A\d+)\s", l)
        if m:
            dentro_do_achado = m.group(1) == achado_id
            continue
        if re.match(r"#{1,2}\s", l):
            dentro_do_achado = False
        if dentro_do_achado and re.match(r"^\s*-\s*\*\*Decisão:\*\*", l):
            fim = "\r\n" if l.endswith("\r\n") else "\n" if l.endswith("\n") else ""
            antiga = re.sub(r"^\s*-\s*\*\*Decisão:\*\*", "- **Decisão anterior:**", l.rstrip("\r\n"))
            linhas[i] = linha_nova + (("\n" if not fim else fim) + antiga if guardar else "") + fim
            return "".join(linhas)
    return None


def cmd_registrar(args):
    args = list(args)
    quem = tirar_opcao(args, "--quem")
    quando = tirar_opcao(args, "--quando")
    motivo = tirar_opcao(args, "--motivo")
    leitura = tirar_opcao(args, "--leitura")
    raiz = tirar_opcao(args, "--raiz")
    if len(args) != 3:
        uso(f"{T.script} registrar <relatorio> <achado> aplicar|recusar|adiar --quem <nome> "
            "--quando <AAAA-MM-DDTHH:MMZ> [--motivo <texto>] [--leitura <id>] [--raiz <raiz>]")
    relatorio, achado_id, decisao = args
    if not os.path.isfile(relatorio):
        uso(f"arquivo inexistente: {relatorio}")

    # (1) a entrada, antes de abrir qualquer arquivo para escrita
    erros = []
    if decisao not in DECISOES:
        erros.append(f"decisão '{decisao}' fora de {' · '.join(DECISOES)}")
    ruins, limpos = limpar_textos({"--quem": quem, "--motivo": motivo, "--leitura": leitura})
    quem, motivo, leitura = limpos["--quem"], limpos["--motivo"], limpos["--leitura"]
    erros += ruins + faltas_de_quem_e_quando(quem, quando)
    if decisao in ("recusar", "adiar") and not motivo:
        erros.append(f"{decisao} pede --motivo <texto>")
    if erros:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", erros + ["→ corrija e rode de novo; nada foi gravado"])

    raiz = raiz_do_relatorio(relatorio, raiz)
    exigir_dentro(raiz, "DECISÃO NÃO GRAVADA", relatorio)
    travar_para_registrar(raiz)
    escopo = exigir_escopo(raiz)
    bases, regras, _ = exigir_bases(raiz)
    rel_txt = ler(relatorio)
    if T.cpf and cpfs(rel_txt):
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", cpf_no_relatorio(rel_txt) + ["nada foi gravado"])
    d, _ = ler_relatorio(rel_txt)
    repetidos = ids_repetidos(d["achados"])
    if repetidos:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", repetidos + ["nada foi gravado"])
    achado = next((a for a in d["achados"] if a["id"] == achado_id), None)
    if achado is None:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"o relatório não tem o achado {achado_id}", "nada foi gravado"])
    conflito = bool(achado.get("leituras"))
    ids_leitura = [x[1] for x in achado.get("leituras", [])]
    if conflito and decisao == "aplicar":
        falta = []
        if leitura not in ids_leitura:
            falta.append(f"escolha a leitura: --leitura {' | '.join(ids_leitura)}")
        if not motivo:
            falta.append("diga o motivo da escolha: --motivo <texto> (fica na trilha da interpretação)")
        texto_leitura = next((x[2] for x in achado["leituras"] if x[1] == leitura), None)
        if texto_leitura is not None and (not texto_leitura.strip() or texto_leitura.strip() in VAZIO):
            falta.append(f"a leitura {leitura} está vazia no relatório: peça ao revisor o que a fonte diz antes de escolher")
        if falta:
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", falta + ["nada foi gravado"])
    elif leitura:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", ["--leitura só vale para aplicar um achado de fontes em conflito",
                                                     "nada foi gravado"])

    rel_rel = os.path.relpath(canon(relatorio), canon(raiz)).replace(os.sep, "/")
    gravada = achado["decisao"] or {}
    ja_decidido = gravada.get("decisao") in DECISOES
    valor = lambda campo: "" if (gravada.get(campo) or "") in VAZIO else gravada[campo]
    igual = ja_decidido and (gravada["decisao"], valor("quem"), valor("motivo"), valor("leitura")) == \
        (decisao, quem, motivo, leitura)
    if ja_decidido and not igual and not motivo:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
            f"{achado_id} já foi decidido ({gravada['decisao']}, por {gravada['quem']}): diga por que muda, com --motivo <texto>",
            "nada foi gravado"])
    if igual and not (conflito and decisao == "aplicar"):
        sair(EXIT_OK, f"DECISÃO JÁ GRAVADA — {achado_id} · {decisao}", [f"nada mudou em {rel_rel}"])
    linha_dec = f"- **Decisão:** {decisao} · **Quem:** {quem} · **Quando:** {quando} · **Motivo:** {motivo or '—'}"
    if T.conflito:
        linha_dec += f" · **Leitura escolhida:** {leitura or '—'}"
    # igual num conflito: a linha fica como está, mas a interpretação vencida ou que falta na tabela é gravada de novo
    novo_rel = rel_txt if igual else trocar_decisao(rel_txt, achado_id, linha_dec, guardar=ja_decidido)
    if novo_rel is None:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"o achado {achado_id} não tem a linha **Decisão:**",
                                                     "nada foi gravado"])
    escritas = {} if igual else {canon(relatorio): novo_rel}
    avisos = []
    if ja_decidido and not igual:
        avisos.append(f"a decisão anterior de {achado_id} ({gravada['decisao']}) continua no relatório, logo abaixo da nova")
    if conflito and decisao == "aplicar":
        rid = regra_da_leitura_a(achado)
        r = regras.get(rid)
        if r is None:
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"{rid} (a Leitura A) não existe em sdd/kb/",
                                                         "nada foi gravado"])
        interps = ler_interpretacoes(raiz)
        sits = situacoes(interps, regras)
        dup = duplicadas(interps, sits).get(rid)
        if dup:
            sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
                f"{rid} já tem {len(dup)} interpretações válidas na tabela ({' · '.join('leitura ' + x['leitura'] for x in dup)}): "
                "deixe uma só antes de escolher de novo", "nada foi gravado"])
        valida = interpretacao_valida(interps, sits, rid)
        cam = caminho_interpretacoes(raiz)
        if valida is not None and valida["leitura"] == leitura:
            avisos.append(f"JÁ ADOTADA: a leitura {leitura} de {rid} já é a interpretação válida; a tabela não mudou")
        else:
            if not os.path.isfile(cam):
                escritas.update(criar_propria(raiz, quem, quando))
            datas = sorted(x for x in (data_base_de(raiz, b) for b in bases) if x)
            data_base = datas[0] if datas else "—"
            if r["base"] != T.propria and data_base_de(raiz, r["base"]):
                data_base = data_base_de(raiz, r["base"])
            linha_int = (f"| {rid} | {r['sha']} | {leitura} | {data_base} | {quem} | {quando} | {motivo} | {rel_rel} "
                         "| válida |")
            texto = escritas.get(cam) or ler(cam)
            if valida is not None:
                linhas = texto.splitlines(keepends=True)
                i = valida["linha"]
                linhas[i] = re.sub(r"\|\s*válida\s*\|\s*$", f"| substituída em {quando} |", linhas[i].rstrip("\n")) + \
                    ("\n" if linhas[i].endswith("\n") else "")
                texto = "".join(linhas)
                avisos.append(f"a leitura anterior de {rid} ({valida['leitura']}) ficou marcada 'substituída em {quando}'")
            novo = inserir_na_tabela(texto, [linha_int], "| Regra")
            if novo is None:
                novo = texto.rstrip("\n") + "\n\n" + CAB_INTERPRETACOES + linha_int + "\n"
            escritas[cam] = novo
            avisos.append(f"interpretação adotada gravada em sdd/kb/{T.propria}/interpretacoes.md: {rid} → leitura "
                          f"{leitura}")
    exigir_destinos(raiz, "DECISÃO NÃO GRAVADA", escritas)
    sem_escrita = [os.path.relpath(c, raiz) for c in escritas if not pode_gravar(c)]
    if sem_escrita:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"sem permissão de escrita: {', '.join(sem_escrita)}",
                                                     "nada foi gravado"])
    try:
        # a interpretação antes do relatório: a decisão só aparece gravada com a trilha já no lugar
        for cam in sorted(escritas, key=lambda c: 1 if c == canon(relatorio) else 0):
            gravar(cam, escritas[cam])
    except OSError as e:
        sair(EXIT_REPROVADO, "DECISÃO INTERROMPIDA", [f"falhou ao gravar: {e.strerror or e}",
                                                      "→ resolva e rode de novo o mesmo comando"])
    sair(EXIT_OK, f"DECISÃO GRAVADA — {achado_id} · {decisao}", avisos + [f"a decisão ficou em {rel_rel}"])


def uma_linha(texto):
    """O texto do relatório vira uma linha do DEFINE: barra vertical e quebras viram espaço."""
    return re.sub(r"\s+", " ", (texto or "").replace("|", " ")).strip()


def cmd_aplicar(args):
    args = list(args)
    raiz = tirar_opcao(args, "--raiz")
    if len(args) != 2:
        uso(f"{T.script} aplicar <relatorio> <define> [--raiz <raiz>]")
    relatorio, define = args
    for c in (relatorio, define):
        if not os.path.isfile(c):
            uso(f"arquivo inexistente: {c}")
    raiz = raiz_do_relatorio(relatorio, raiz)
    exigir_dentro(raiz, "DEFINE NÃO ALTERADO", relatorio, define)
    escopo = exigir_escopo(raiz)
    bases, regras, pendentes = exigir_bases(raiz)
    ctx = contexto_de(raiz, bases, hoje_utc(), relatorio, define)
    define_txt = ler(define)
    prob, d = conferir(ler(relatorio), define_txt, bases, regras, pendentes, escopo, "final", ctx)
    if prob:
        sair(EXIT_REPROVADO, "DEFINE NÃO ALTERADO", ["o conferir final reprovou o relatório:"] + prob)
    rel_rel = os.path.relpath(canon(relatorio), canon(raiz)).replace(os.sep, "/")
    data_base_geral = (d.get("data_base") or "").split("·")[0].strip() or "—"

    def data_base_da(rid):
        """A data-base da base da regra citada (a própria, sem data-base, fica com a mais antiga do relatório)."""
        r = regras.get(rid)
        return (data_base_de(raiz, r["base"]) if r else None) or data_base_geral

    premissa = T.textos.get("rotulo_premissa", "Premissa")
    origem = lambda rid: f"regra {rid}" + (f" · data-base {data_base_da(rid)}" if T.data_base else "") + f" · {rel_rel}"
    linhas = []
    for a in d["achados"]:
        dec = a["decisao"] or {}
        rotulo = f"{a['id']} · {a['at']}"
        if dec.get("decisao") == "aplicar" and a.get("leituras"):
            escolhida = dec.get("leitura")
            texto = next((x[2] for x in a["leituras"] if x[1] == escolhida), "")
            linhas.append(f"- {premissa} ({rotulo}): leitura adotada {escolhida}: {uma_linha(texto)} — "
                          + origem(regra_da_leitura_a(a)))
        elif dec.get("decisao") == "aplicar" and a.get("tipo") == "recomendação":
            regra = a["regras"][0] if a["regras"] else "—"
            linhas.append(f"- {premissa} ({rotulo}): {uma_linha(a.get('premissa'))} — {origem(regra)}")
        elif dec.get("decisao") == "adiar":
            linhas.append(f"- Pendência adiada ({rotulo}): {uma_linha(a['forca_txt'])} — motivo: "
                          f"{uma_linha(dec.get('motivo'))} · {rel_rel}")
    secao = T.textos.get("secao_define", "## Revisão — premissas e pendências")
    marca = T.textos.get("marcador_define", "revisao")
    inicio, fim = f"<!-- {marca}:{rel_rel}:inicio -->", f"<!-- {marca}:{rel_rel}:fim -->"
    bloco = inicio + "\n" + "".join(l + "\n" for l in linhas) + fim + "\n"
    crlf = "\r\n" in define_txt
    texto = define_txt.replace("\r\n", "\n") if crlf else define_txt
    existente = re.search(re.escape(inicio) + r"\n.*?" + re.escape(fim) + r"\n?", texto, re.S)
    if existente:
        texto = texto[:existente.start()] + (bloco if linhas else "") + texto[existente.end():]
    elif linhas:
        if not re.search(rf"(?m)^{re.escape(secao)}\s*$", texto):
            m = re.search(r"(?m)^## Out of Scope", texto)
            novo = secao + "\n\n"
            texto = texto[:m.start()] + novo + texto[m.start():] if m else texto.rstrip("\n") + "\n\n" + novo
        m = re.search(rf"(?m)^{re.escape(secao)}\s*\n\n?", texto)
        texto = texto[:m.end()] + bloco + "\n" + texto[m.end():]
    if crlf:
        texto = texto.replace("\n", "\r\n")
    if texto == define_txt:
        sair(EXIT_OK, "NADA A APLICAR", ["nenhuma recomendação aplicada nem achado adiado neste relatório; "
                                         "o DEFINE não mudou"])
    gravar(define, texto, cpf_decidido=True)
    sair(EXIT_OK, f"DEFINE ATUALIZADO — {len(linhas)} linha(s)", [
        f"{sum(1 for l in linhas if l.startswith('- Premissa'))} premissa(s) e "
        f"{sum(1 for l in linhas if l.startswith('- Pendência'))} pendência(s) em '{secao[3:]}'",
        "a correção e o aprimoramento aplicados a skill reescreve nos ATs"])


# ── entrada ──────────────────────────────────────────────────────────────────────────────────────────────────

TODOS_OS_VERBOS = {
    "instalar": cmd_instalar,
    "funil": cmd_funil,
    "alarme": cmd_alarme,
    "cpf": cmd_cpf,
    "manter-cpf": cmd_manter_cpf,
    "conferir": cmd_conferir,
    "fronteira": cmd_fronteira,
    "gabarito": cmd_gabarito,
    "semente": cmd_semente,
    "novidades": cmd_novidades,
    "decidir": cmd_decidir,
    "registrar": cmd_registrar,
    "aplicar": cmd_aplicar,
}


def main(tema, argv, doc="", skill=None, entrada=None):
    configurar(tema, skill, entrada)
    verbos = {v: TODOS_OS_VERBOS[v] for v in T.verbos if v in TODOS_OS_VERBOS}
    if not argv or argv[0] in ("-h", "--help"):
        print(doc)
        sys.exit(EXIT_OK if argv else EXIT_USO)
    recusar_cpf_no_comando(argv)
    verbo = verbos.get(argv[0])
    if verbo is None:
        uso(f"verbo desconhecido: {argv[0]} (use {' · '.join(verbos)})")
    verbo(argv[1:])
