#!/usr/bin/env python3
"""nbc_review.py — instalar · funil · conferir · fronteira · gabarito · semente (skill sdd-nbc-review).

Uso:
  nbc_review.py instalar <raiz>
      copia as 9 bases da semente para <raiz>/sdd/kb/ e registra cada uma em sdd/kb/_index.yaml, só se nenhuma
      pasta sdd/kb/nbc-* existe; se existe, não grava nada e só conta as regras novas ou mudadas da semente.
  nbc_review.py funil <raiz>
      lista as regras de sdd/kb/nbc-* que valem no porte, no setor e no ano de sdd/NBC_ESCOPO.md.
  nbc_review.py conferir <relatorio> <define> [--fase revisor|final] [--raiz <raiz>]
      confere o relatório: citação, cobertura, força do achado, alarme do N.A. e (fase final) a decisão do aluno.
      Sem --raiz, sobe da pasta do relatório até achar sdd/; senão usa a pasta atual.
  nbc_review.py fronteira --snapshot <raiz> <arquivo-estado>
      grava o sha256 de cada arquivo do projeto e imprime o selo do estado (guarde-o na conversa).
  nbc_review.py fronteira --comparar <raiz> <arquivo-estado> <relatorio> --selo <selo>
      sai 0 se só o relatório foi criado ou mudou; 1 listando cada arquivo criado, alterado ou apagado fora dele.
  nbc_review.py gabarito <evals>
      confere os 10 relatórios gravados contra evals/gabarito.json e varre as fixtures reais.
  nbc_review.py gabarito --hash "<nome>"
      imprime o hash de um nome para a lista de proibidos do gabarito.json.
  nbc_review.py semente <raiz-open> [--saida <arquivo>] [--conferir]
      gera semente/nbc-kb.json a partir de <raiz-open>/sdd/kb/nbc-*; com --conferir, só compara (diferença sai 1).
      A chave `historico` guarda o sha256 de cada versão publicada de cada regra (lido da semente anterior).
  nbc_review.py novidades <raiz>
      lista, uma ficha por regra, o que a semente traz de novo ou de mudado em relação à base do aluno; não grava nada.
  nbc_review.py decidir <raiz> <regra> trazer|recusar|adiar --quem <nome> --quando <AAAA-MM-DDTHH:MMZ> [--motivo <t>]
      grava uma decisão: trazer copia a regra (e a substituída, num par), anota catálogo, RULE_MAP, log e índice da
      base; recusar (com motivo) e adiar só registram. Tudo fica em sdd/NBC_SEMENTE.md.

Exit: 0 ok · 1 reprovado · 3 escopo ausente · 64 uso. Só biblioteca padrão, sem rede.
"""
import base64
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import types
import unicodedata
from datetime import date, datetime

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except (AttributeError, ValueError):
        pass

EXIT_OK, EXIT_REPROVADO, EXIT_ESCOPO, EXIT_USO = 0, 1, 3, 64

AQUI = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(AQUI)
SEMENTE_PADRAO = os.path.join(SKILL, "semente", "nbc-kb.json")

PORTES = ("grande", "pequena", "micro")
SETORES = ("nenhum", "sem-fins-lucrativos", "agronegocio")
BASE_QUADRO_GERAL = "nbc-quadro-geral"
VEREDITOS = ("de acordo", "divergente", "incompleto", "fora da base")
RESULTADOS = ("REVISADO", "NAO_SE_APLICA", "FORA_DA_JURISDICAO")
DECISOES = ("aplicar", "recusar", "adiar")
FORCA_CONFIRA = "Confira antes de aceitar"
FORCA_CORRIGIR = "Corrigir"

# Decision 2 do DESIGN: (padrão, portes, setor). `*` no fim é prefixo; sem `*`, igualdade. A primeira que casa vence.
ALCANCE = (
    (("NBCTG1002",), ("micro",), None),
    (("NBCTG1001",), ("pequena",), None),
    (("NBCTG1000*", "ITG1000"), ("pequena", "micro"), None),
    (("ITG2002*",), PORTES, "sem-fins-lucrativos"),
    (("NBCTG29*",), ("grande",), "agronegocio"),
    (("REVNBC*", "OTCFC*", "CTG*", "@nbc-quadro-geral"), PORTES, None),
)
ALCANCE_DEMAIS = (("grande",), None)

# Decision 6 do DESIGN: termos do alarme (sem acento e sem caixa; plural aceito), por palavra inteira.
ALARME = (
    ("lançamento", r"lancamentos?"),
    ("débito e crédito", r"debitos? e creditos?"),
    ("partida dobrada", r"partidas? dobradas?"),
    ("plano de contas", r"planos? de contas"),
    ("DRE", r"dres?"),
    ("demonstração do resultado", r"demonstrac(?:ao|oes) dos? resultados?"),
    ("balanço", r"balancos?"),
    ("balancete", r"balancetes?"),
    ("receita", r"receitas?"),
    ("depreciação", r"depreciac(?:ao|oes)"),
    ("amortização", r"amortizac(?:ao|oes)"),
    ("provisão", r"provis(?:ao|oes)"),
    ("estoque", r"estoques?"),
    ("ativo biológico", r"ativos? biologicos?"),
    ("imobilizado", r"imobilizados?"),
    ("intangível", r"intangive(?:l|is)"),
    ("valor justo", r"valor(?:es)? justos?"),
    ("arrendamento", r"arrendamentos?"),
    ("competência contábil", r"competencia contabil"),
    ("reconhecimento de receita", r"reconhecimento d[ae]s? receitas?"),
    ("custo dos produtos/serviços vendidos", r"custos? d[oa]s? (?:produtos|servicos|mercadorias)(?: e servicos)? vendid[oa]s"),
    ("patrimônio líquido", r"patrimonios? liquidos?"),
    ("nota explicativa", r"notas? explicativas?"),
    ("ajuste a valor presente", r"ajustes? a valor presente"),
    ("impairment", r"impairment"),
    ("redução ao valor recuperável", r"reduc(?:ao|oes) ao valor recuperavel"),
    ("equivalência patrimonial", r"equivalencia patrimonial"),
    ("consolidação", r"consolidac(?:ao|oes)"),
)
ORGAOS = ("federal", "estadual", "municipal")

# Decision 7 (s2): "fora da jurisdição" com termo do alarme só passa com o trecho do DEFINE que nomeia um destes
# (países, blocos e normas estrangeiras), por palavra inteira, sem acento e com a caixa como está escrita ("criação de
# peru" não é o Peru: ACHADO-5 do avaliador, ciclo 1). A lista cresce por mudança da skill.
JURISDICOES = (
    "Portugal", "Angola", "Moçambique", "Cabo Verde", "Guiné-Bissau", "São Tomé", "Timor-Leste", "Espanha", "França",
    "Itália", "Alemanha", "Reino Unido", "Irlanda", "Estados Unidos", "EUA", "Canadá", "México", "Argentina", "Chile",
    "Uruguai", "Paraguai", "Bolívia", "Peru", "Colômbia", "Venezuela", "China", "Japão", "Índia", "União Europeia",
    "SNC", "US GAAP", "HMRC", "IRS",
)
# ACHADO-C2-1 do avaliador, ciclo 2: estes nomes também são palavra comum ("Peru e frango…", "galinha d'Angola",
# "carne de Peru"). Só valem na forma de país: logo depois de uma destas palavras (sem acento, em minúsculas); "de"
# fica de fora de propósito ("galinha de Angola"). Quem tem o país do outro jeito cita outro trecho do DEFINE.
HOMONIMOS = ("Peru", "Angola", "Chile", "China", "Índia")
FORMA_DE_PAIS = ("em", "no", "na", "do", "da", "ao", "a", "pelo", "pela", "para", "republica")


# ── saída ────────────────────────────────────────────────────────────────────────────────────────────────────

def sair(codigo, resultado, linhas=()):
    for l in linhas:
        print(f"  → {l}")
    print(f"RESULTADO: {resultado}")
    sys.exit(codigo)


def uso(msg):
    print(f"uso: {msg}", file=sys.stderr)
    print("  → rode nbc_review.py --help para ver os verbos.", file=sys.stderr)
    print("RESULTADO: ERRO DE USO", file=sys.stderr)
    sys.exit(EXIT_USO)


def ler(caminho):
    with open(caminho, "r", encoding="utf-8", newline="") as f:
        return f.read()


def pode_gravar(caminho):
    """O arquivo aceita escrita (ou, se ainda não existe, a pasta mais próxima que existe aceita)."""
    if os.path.exists(caminho):
        return os.access(caminho, os.W_OK)
    pasta = os.path.dirname(os.path.abspath(caminho))
    while not os.path.isdir(pasta):
        pasta = os.path.dirname(pasta)
    return os.access(pasta, os.W_OK | os.X_OK)


def gravar(caminho, texto):
    """Grava num arquivo ao lado e troca de uma vez (N1 da revisão externa da release, rodada 2): um disco cheio no
    meio deixa o arquivo como estava, nunca cortado."""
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
    kb = os.path.join(raiz, "sdd", "kb")
    if not os.path.isdir(kb):
        return []
    return sorted(n for n in os.listdir(kb) if n.startswith("nbc-") and os.path.isdir(os.path.join(kb, n)))


def ler_regra(texto):
    """Frontmatter simples (sem PyYAML): regra, titulo, vigencia.de/ate, fonte.id, status."""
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
    nulo = lambda v: None if v in (None, "", "null", "~") else v
    return {
        "id": campos.get("regra", ""),
        "titulo": campos.get("titulo", ""),
        "de": nulo(campos.get("vigencia.de")),
        "ate": nulo(campos.get("vigencia.ate")),
        "fonte": campos.get("fonte.id", ""),
        "localizador": campos.get("fonte.localizador", ""),
        "status": campos.get("status", ""),
        "substitui": nulo(campos.get("substitui")),
    }


def sem_cr(texto):
    """Decision 6 (s2): o fim de linha do Windows não é edição; compara-se sempre com \n."""
    return texto.replace("\r\n", "\n")


def sha_texto(texto):
    return hashlib.sha256(sem_cr(texto).encode("utf-8")).hexdigest()


def base_pendente(raiz, base):
    idx = os.path.join(raiz, "sdd", "kb", base, "index.md")
    if not os.path.isfile(idx):
        return True
    return re.search(r"Revisado por:\**\s*PENDENTE DE REVIS", ler(idx)) is not None


def carregar_kb(raiz):
    """{id: {id, titulo, de, ate, fonte, status, base}} e a lista de bases pendentes de revisão."""
    regras = {}
    bases = bases_instaladas(raiz)
    for base in bases:
        pasta = os.path.join(raiz, "sdd", "kb", base, "rules")
        if not os.path.isdir(pasta):
            continue
        for nome in sorted(os.listdir(pasta)):
            if not nome.endswith(".md"):
                continue
            r = ler_regra(ler(os.path.join(pasta, nome)))
            if not r:
                continue
            r["id"] = r["id"] or nome[:-3]
            r["base"] = base
            regras[r["id"]] = r
    pendentes = [b for b in bases if base_pendente(raiz, b)]
    return bases, regras, pendentes


def alcance(fonte_id, base):
    """(portes, setor) de uma regra pela fonte; a primeira linha da tabela que casa vence."""
    for padroes, portes, setor in ALCANCE:
        for p in padroes:
            if p.startswith("@"):
                casa = base == p[1:]
            elif p.endswith("*"):
                casa = fonte_id.startswith(p[:-1])
            else:
                casa = fonte_id == p
            if casa:
                return portes, setor
    return ALCANCE_DEMAIS


def na_vigencia(regra, ano):
    de, ate = regra["de"], regra["ate"]
    if de and de > f"{ano}-12-31":
        return False
    if ate and ate < f"{ano}-01-01":
        return False
    return True


def no_funil(regra, escopo):
    if not na_vigencia(regra, escopo["ano"]):
        return False
    portes, setor = alcance(regra["fonte"], regra["base"])
    if not set(portes) & set(escopo["porte"]):
        return False
    return setor is None or setor in escopo["setor"]


def funil(regras, escopo):
    return {i: r for i, r in regras.items() if no_funil(r, escopo)}


# ── escopo ───────────────────────────────────────────────────────────────────────────────────────────────────

def ler_escopo(raiz):
    """(escopo, faltas). Escopo: {porte: [...], setor: [...], ano: int}."""
    caminho = os.path.join(raiz, "sdd", "NBC_ESCOPO.md")
    if not os.path.isfile(caminho):
        return None, ["sdd/NBC_ESCOPO.md não existe"]
    texto = ler(caminho)

    def campo(nome):
        m = re.search(rf"^\s*[-*]?\s*\**{nome}:\**\s*(.*)$", texto, re.M | re.I)
        if not m:
            return None
        v = re.sub(r"\(.*?\)", "", m.group(1)).strip()
        return v or None

    faltas, escopo = [], {}
    for nome, chave, validos in (("Porte", "porte", PORTES), ("Setor", "setor", SETORES)):
        v = campo(nome)
        itens = [sem_acento(x).strip() for x in re.split(r"[,;]", v)] if v else []
        itens = [x for x in itens if x]
        if not itens or any(x not in validos for x in itens):
            faltas.append(f"{nome} ausente ou fora de {' · '.join(validos)}")
        escopo[chave] = itens
    v = campo("Ano")
    if v and re.fullmatch(r"\d{4}", v):
        escopo["ano"] = int(v)
    else:
        faltas.append("Ano ausente ou fora da forma AAAA")
    return (None, faltas) if faltas else (escopo, [])


def exigir_escopo(raiz):
    escopo, faltas = ler_escopo(raiz)
    if escopo is None:
        sair(EXIT_ESCOPO, "ESCOPO AUSENTE",
             faltas + ["faça as 3 perguntas (porte, setor, ano), grave sdd/NBC_ESCOPO.md e rode de novo"])
    return escopo


def exigir_bases(raiz):
    bases, regras, pendentes = carregar_kb(raiz)
    if not bases:
        sair(EXIT_REPROVADO, "BASE NÃO INSTALADA", ["nenhuma pasta sdd/kb/nbc-* no projeto → rode nbc_review.py instalar <raiz>"])
    return bases, regras, pendentes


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
    if not isinstance(s.get("historico"), dict):   # semente da s1 (1.0.x): sem histórico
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


def cmd_instalar(args):
    if len(args) != 1:
        uso("nbc_review.py instalar <raiz>")
    raiz = args[0]
    if not os.path.isdir(raiz):
        uso(f"raiz inexistente: {raiz}")
    semente = carregar_semente(os.environ.get("NBC_SEMENTE", SEMENTE_PADRAO))
    existentes = bases_instaladas(raiz)
    kb = os.path.join(raiz, "sdd", "kb")
    if existentes:
        # a mesma conta do `novidades` (s2): fim de linha do Windows não conta, recusada com o mesmo texto não volta
        novas, mudadas = {}, {}
        for item in calcular_novidades(raiz, semente, ler_registro(raiz)[1])[0]:
            alvo = novas if item["tipo"] == "nova" else mudadas
            alvo[item["base"]] = alvo.get(item["base"], 0) + 1
        linhas = [f"o projeto já tem {len(existentes)} base(s) NBC: a skill nunca sobrescreve a sua base; nada foi copiado"]
        total_n, total_m = sum(novas.values()), sum(mudadas.values())
        if total_n or total_m:
            linhas.append(f"a semente desta versão traz {total_n} regra(s) nova(s) e {total_m} mudada(s) em relação à sua base:")
            for b in sorted(set(novas) | set(mudadas)):
                linhas.append(f"{b}: {novas.get(b, 0)} nova(s) · {mudadas.get(b, 0)} mudada(s)")
            linhas.append("a sua base não foi alterada: veja cada uma com `nbc_review.py novidades <raiz>` e decida uma "
                          "por vez com `decidir` (trazer · recusar · adiar)")
        else:
            linhas.append("a semente desta versão não traz regra nova nem mudada em relação à sua base")
        sair(EXIT_OK, "BASE JÁ INSTALADA", linhas)

    for rel, texto in sorted(semente["arquivos"].items()):
        partes = rel.split("/")
        if rel.startswith("/") or ".." in partes or not partes[0].startswith("nbc-"):
            sair(EXIT_USO, "SEMENTE FORA DA FORMA", [f"caminho recusado na semente: {rel}"])
        gravar(os.path.join(kb, *partes), texto)
    index = os.path.join(kb, "_index.yaml")
    atual = ler(index) if os.path.isfile(index) else INDEX_NOVO
    novo, registradas = registrar_dominios(atual, semente["dominios"])
    if novo != atual or not os.path.isfile(index):
        gravar(index, novo)
    bases = sorted({r.split("/")[0] for r in semente["arquivos"]})
    n_regras = sum(1 for r in semente["arquivos"] if re.fullmatch(r"nbc-[^/]+/rules/[^/]+\.md", r))
    sair(EXIT_OK, f"INSTALADO — {len(bases)} bases, {n_regras} regras", [
        f"bases em sdd/kb/: {', '.join(bases)}",
        f"{len(registradas)} registrada(s) em sdd/kb/_index.yaml (nenhum domínio existente foi apagado)",
        "a base agora é sua: revise cada uma e troque 'PENDENTE DE REVISÃO' pelo seu nome no index.md",
    ])


# ── funil ────────────────────────────────────────────────────────────────────────────────────────────────────

def descreve_escopo(e):
    return f"porte {', '.join(e['porte'])} · setor {', '.join(e['setor'])} · ano {e['ano']}"


def cmd_funil(args):
    if len(args) != 1:
        uso("nbc_review.py funil <raiz>")
    raiz = args[0]
    escopo = exigir_escopo(raiz)
    _, regras, _ = exigir_bases(raiz)
    f = funil(regras, escopo)
    linhas = [f"{r['id']} · {r['titulo']} · {r['status']} · {r['base']}"
              for r in sorted(f.values(), key=lambda r: (r["base"], r["id"]))]
    sair(EXIT_OK, f"FUNIL — {len(f)} de {len(regras)} regras ({descreve_escopo(escopo)})", linhas)


# ── conferir ─────────────────────────────────────────────────────────────────────────────────────────────────

SEG = r"[A-Z0-9]+(?:\.[A-Z0-9]+)*"   # segmento do id; o ponto só entre dígitos/letras (NBC TG 48: TG48-3.1.1-RECONHECER)
RE_ID = re.compile(rf"\[([A-Z][A-Z0-9]*(?:-{SEG})+)\]")
RE_ID_SOLTO = re.compile(rf"^[A-Z][A-Z0-9]*(?:-{SEG})+$")
VAZIO = ("", "—", "-", "…", "...", "{…}")


RE_ID_NO_TEXTO = re.compile(rf"(?<![A-Za-z0-9.-])[A-Z][A-Z0-9]*(?:-{SEG})+(?![.-]?[A-Za-z0-9])")
RE_ID_NO_ALVO = re.compile(r"rules/([A-Za-z][A-Za-z0-9.-]*?)\.md", re.I)


def sem_extensao(t):
    """O id solto de um alvo `rules/<ID>.MD` vem com a extensão (o ponto vale dentro do id, NBC TG 48): tira."""
    return t[:-3] if t.upper().endswith(".MD") else t


def ids_de(texto):
    """Todo id citado: no rótulo, no alvo `rules/<ID>.md` de qualquer link e solto, com qualquer pontuação em volta
    (avaliação do Build, ciclos 1, 2 e 3)."""
    ids = []
    for t in RE_ID_NO_ALVO.findall(texto) + RE_ID_NO_TEXTO.findall(texto):
        t = sem_extensao(t)
        if RE_ID_SOLTO.match(t) and t not in ids:
            ids.append(t)
    return ids


RE_ROTULO = re.compile(r"\[\s*([A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+(?:\.[A-Za-z0-9]+)*)+)\s*\]")
SECOES_COM_ID_SOLTO = ("Achados", "Vereditos por AT", "Fora da base", "Regra delegada")


def familia(rid):
    """As letras do começo do id: TG1001-10-12 → TG; REVNBC23-1 → REVNBC."""
    m = re.match(r"[A-Z]+", rid)
    return m.group(0) if m else ""


def ids_no_relatorio(texto):
    """Toda citação do relatório, fora das 2 âncoras (avaliação do Build, ciclo 4). Devolve (links, soltos):
    links `rules/<ID>.md` no texto inteiro, que sempre se conferem; rótulos `[ID]` no texto inteiro e ids soltos nas
    seções de achados, vereditos, fora da base e regra delegada, que o `conferir` só trata como regra quando são de
    uma família de ids da base (ciclo 5: SAF-T, UTF-8, AAAA-MM, SHA-256 não são regra). A linha `Decisão` e o `Motivo`
    do cabeçalho ficam de fora: são texto livre do aluno. Ids de AT e de achado não contam."""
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
    """{título de ## : corpo}."""
    out, atual, buf = {}, None, []
    for l in texto.splitlines():
        m = re.match(r"^##\s+(?!#)(.*?)\s*$", l)
        if m:
            if atual is not None:
                out[atual] = "\n".join(buf)
            atual, buf = m.group(1), []
        elif atual is not None:
            buf.append(l)
    if atual is not None:
        out[atual] = "\n".join(buf)
    return out


def cabecalho(texto, campo):
    m = re.search(rf"^\*\*{campo}:\*\*\s*(.*?)\s*$", texto, re.M)
    return m.group(1) if m else None


def ler_relatorio(texto):
    """Lê as âncoras da Decision 3. Devolve (dados, problemas de forma)."""
    prob = []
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
        prob.append("falta a linha **Bases:** (quantas das 9 bases você ainda não revisou)")
    d["motivo"] = cabecalho(texto, "Motivo")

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
        m = re.match(r"^###\s+(A\d+)\s+·\s+(AT-\d+|novo)\s+·\s+([^·]+?)\s+·\s+(.+?)\s*$", titulo)
        if not m:
            prob.append(f"achado fora da forma '### A<n> · <AT|novo> · <veredito> · <força>': {titulo.strip()}")
            continue
        forca_txt = m.group(4).strip()
        if forca_txt.startswith(FORCA_CONFIRA):
            forca = FORCA_CONFIRA
        elif forca_txt == FORCA_CORRIGIR:
            forca = FORCA_CORRIGIR
        else:
            forca = None
        ach = {"id": m.group(1), "at": m.group(2), "veredito": m.group(3).strip(), "forca": forca,
               "forca_txt": forca_txt, "regras": [], "decisao": None}
        mr = re.search(r"^\s*-\s*\*\*Regras:\*\*(.*)$", b, re.M)
        if mr:
            ach["regras"] = ids_de(mr.group(1))
        md = re.search(r"^\s*-\s*\*\*Decisão:\*\*(.*)$", b, re.M)
        if md:
            partes = {"Decisão": md.group(1)}
            pedacos = re.split(r"\s+·\s+\*\*(Quem|Quando|Motivo):\*\*", md.group(1))
            partes["Decisão"] = pedacos[0]
            for k in range(1, len(pedacos) - 1, 2):
                partes[pedacos[k]] = pedacos[k + 1]
            limpo = lambda v: (v or "").strip().strip("*").strip()
            ach["decisao"] = {
                "decisao": limpo(partes.get("Decisão")).lower(),
                "quem": limpo(partes.get("Quem")),
                "quando": limpo(partes.get("Quando")),
                "motivo": limpo(partes.get("Motivo")),
            }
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
    return d, prob


def alarme(define_txt):
    """Termos do alarme achados no DEFINE (Decision 6), sem a exceção do órgão Receita."""
    norm = sem_acento(define_txt)
    achados = []
    for rotulo, padrao in ALARME:
        # avaliação do Build, ciclo 4: entre as palavras do termo vale qualquer espaço, inclusive a quebra de linha
        flexivel = padrao.replace(" ", r"\s+")
        for m in re.finditer(rf"(?<![\w]){flexivel}(?![\w])", norm):
            if rotulo == "receita" and receita_orgao(define_txt, norm, m.start(), m.end()):
                continue
            achados.append(rotulo)
            break
    return achados


def receita_orgao(orig, norm, ini, fim):
    """Só "Receita Federal", "Estadual" ou "Municipal" é o órgão; toda outra receita dispara (decisão do aluno no
    Build, depois de 3 ciclos de avaliação: pela escrita não se separa o órgão da conta)."""
    seguinte = re.match(r"\s+(\w+)", norm[fim:])
    return bool(seguinte) and seguinte.group(1) in ORGAOS


def jurisdicao_ok(relatorio_txt, define_txt):
    """(ok, motivo): a linha `**Jurisdição:** "<trecho>"` cita um trecho literal do DEFINE que nomeia país ou órgão
    estrangeiro da lista JURISDICOES."""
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
    for nome in JURISDICOES:
        padrao = r"\s+".join(re.escape(p) for p in sem_acento(nome, caixa=True).split())
        for achado in re.finditer(rf"(?<!\w){padrao}(?!\w)", norm):
            if nome not in HOMONIMOS:
                return True, None
            antes = re.search(r"(?:^|\s)(\w+)\s+$", norm[:achado.start()])
            if antes and antes.group(1).lower() in FORMA_DE_PAIS:
                return True, None
    return False, f'o trecho "{trecho}" não nomeia país ou órgão estrangeiro da lista da skill'


def conferir(relatorio_txt, define_txt, bases, regras, pendentes, escopo, fase):
    """Devolve (problemas, dados do relatório)."""
    d, prob = ler_relatorio(relatorio_txt)
    funil_ids = set(funil(regras, escopo))
    res = d["resultado"]

    # AT-007: a linha das bases não revisadas
    if d["bases"] is not None:
        n, total = len(pendentes), len(bases)
        linha = d["bases"]
        if n:
            if f"{n} das {total} bases ainda não foram revisadas por você" not in linha:
                prob.append(f"linha Bases: esperado '{n} das {total} bases ainda não foram revisadas por você: <nomes>'")
            faltam = [b for b in pendentes if b not in linha]
            if faltam:
                prob.append(f"linha Bases sem o nome de: {', '.join(faltam)}")
        elif "ainda não" in linha or "foram revisadas por você" not in linha:
            prob.append(f"linha Bases: esperado 'As {total} bases foram revisadas por você.'")

    if res in ("NAO_SE_APLICA", "FORA_DA_JURISDICAO") and (d["motivo"] or "").strip() in VAZIO:
        prob.append(f"Resultado {res} sem **Motivo:** de 1 linha")

    # AT-008: N.A. com termo do alarme
    if res == "NAO_SE_APLICA":
        termos = alarme(define_txt)
        if termos:
            prob.append(f"N.A. recusado: o DEFINE contém termo(s) do alarme: {', '.join(termos)} → revise")

    # AT-009 (s2): fora da jurisdição com termo do alarme exige o trecho do DEFINE que nomeia a outra jurisdição
    if res == "FORA_DA_JURISDICAO":
        termos = alarme(define_txt)
        if termos:
            juris_ok, falta = jurisdicao_ok(relatorio_txt, define_txt)
            if not juris_ok:
                prob.append(f"fora da jurisdição sem o trecho do DEFINE que nomeia o país ({falta}); achei termos "
                            f"contábeis: {', '.join(termos)} → revise o DEFINE ou cite o trecho na linha Jurisdição")

    # AT-005: citação inexistente ou fora do funil
    citadas = []
    for a in d["achados"]:
        citadas += [(rid, a["id"]) for rid in a["regras"]]
    for v in d["vereditos"] or []:
        citadas += [(rid, v["at"]) for rid in v["regras"]]
    links, soltos = d["citadas"]
    familias = {familia(r) for r in regras}
    citadas += [(rid, "citada no relatório") for rid in links]
    citadas += [(rid, "citada no relatório") for rid in soltos if familia(rid) in familias]
    ruins = {}
    for rid, onde in citadas:
        if rid not in regras:
            ruins.setdefault(rid, f"{rid} não existe em sdd/kb/ do projeto ({onde})")
            continue
        if rid not in funil_ids:
            ruins.setdefault(rid, f"{rid} está fora do funil do escopo ({descreve_escopo(escopo)}) ({onde})")
    prob += list(ruins.values())

    # AT-006: um veredito por AT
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

    # achados: forma, força (AT-007), requisito que falta, decisão (AT-011)
    veredito_at = {v["at"]: v["veredito"] for v in d["vereditos"] or []}
    tocadas = {regras[r]["base"] for v in d["vereditos"] or [] for r in v["regras"] if r in regras}
    tocadas |= {regras[r]["base"] for a in d["achados"] if a["at"] != "novo" for r in a["regras"] if r in regras}
    # qual norma vale para a entidade é premissa de todo DEFINE contábil: o quadro geral conta como tocado
    if d.get("resultado") == "REVISADO":
        tocadas.add(BASE_QUADRO_GERAL)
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
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?Z", a["decisao"]["quando"]):
            incompleto.append("sem data e hora em UTC (AAAA-MM-DDTHH:MMZ)")
        if dec == "recusar" and not motivo:
            incompleto.append("recusa sem motivo")
        if incompleto:
            prob.append(f"{nome}: {'; '.join(incompleto)}")
    return prob, d


def achar_raiz(relatorio):
    p = os.path.dirname(os.path.abspath(relatorio))
    while True:
        if os.path.isdir(os.path.join(p, "sdd", "kb")) or os.path.isfile(os.path.join(p, "sdd", "NBC_ESCOPO.md")):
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


def cmd_conferir(args):
    args = list(args)
    fase = tirar_opcao(args, "--fase", "final")
    raiz = tirar_opcao(args, "--raiz")
    if fase not in ("revisor", "final") or len(args) != 2:
        uso("nbc_review.py conferir <relatorio> <define> [--fase revisor|final] [--raiz <raiz>]")
    relatorio, define = args
    for c in (relatorio, define):
        if not os.path.isfile(c):
            uso(f"arquivo inexistente: {c}")
    raiz = raiz or achar_raiz(relatorio)
    escopo = exigir_escopo(raiz)
    bases, regras, pendentes = exigir_bases(raiz)
    prob, d = conferir(ler(relatorio), ler(define), bases, regras, pendentes, escopo, fase)
    if prob:
        sair(EXIT_REPROVADO, f"REPROVADO — {len(prob)} problema(s) (fase {fase})", prob)
    sair(EXIT_OK, f"APROVADO — fase {fase}", [
        f"Resultado {d['resultado']} · {len(d['achados'])} achado(s) · {len(d['vereditos'] or [])} AT(s) com veredito",
    ])


# ── fronteira ────────────────────────────────────────────────────────────────────────────────────────────────

IGNORAR_PASTAS = {".git", "node_modules", "__pycache__"}
# de .git, o que o governanca-fronteira.sh também vigia: branch, índice, configuração, exclude e hooks
# (avaliação, ciclo 1, achado 3)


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
               _vistas=None):
    """{caminho relativo com '/': sha256 | 'link:<destino>[:sha256]'}; `prefixo` vai na frente de cada caminho.

    R1 da revisão externa da release (rodada 2): o link para arquivo guarda também o SHA-256 do que ele aponta, e,
    com `seguir_links` (as pastas de skill), o link para pasta entra no inventário com tudo o que há dentro dela."""
    inv = {}
    vistas = _vistas if _vistas is not None else {canon(raiz)}
    for pasta, dirs, arqs in os.walk(raiz, followlinks=False):
        for dn in list(dirs):
            cam = os.path.join(pasta, dn)
            if dn in ignorar_pastas:
                dirs.remove(dn)
            elif os.path.islink(cam):
                dirs.remove(dn)
                rel = prefixo + os.path.relpath(cam, raiz).replace(os.sep, "/")
                inv[rel] = "link:" + os.readlink(cam)
                alvo = canon(cam)
                if seguir_links and os.path.isdir(alvo) and alvo not in vistas:
                    vistas.add(alvo)
                    inv.update(inventario(alvo, ignorar, ignorar_pastas, rel + "/", False, True, vistas))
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
    """Decision 8 (s2): a pasta desta skill e a da sdd-kb irmã (a que o `decidir` carrega), quando existem fora da raiz
    do projeto: o revisor também as alcança em ~/.claude/skills ou ~/.codex/skills."""
    out = []
    for nome, pasta in (("sdd-nbc-review", SKILL), ("sdd-kb", os.path.join(os.path.dirname(SKILL), "sdd-kb"))):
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


def cmd_fronteira(args):
    args = list(args)
    selo = tirar_opcao(args, "--selo")
    if args[:1] == ["--snapshot"] and len(args) == 3:
        raiz, estado = args[1], args[2]
        if not os.path.isdir(raiz):
            uso(f"raiz inexistente: {raiz}")
        if not os.path.isdir(os.path.dirname(os.path.abspath(estado))):
            uso(f"pasta do arquivo de estado inexistente: {estado}")
        r = canon(raiz)
        skills = {}
        for nome, pasta in pastas_skill(r):
            skills[nome] = pasta
        inv = inventario(r, {canon(estado)})
        inv.update(inventario_skills(skills, {canon(estado)}))
        texto = json.dumps({"formato": 1, "raiz": r, "skills": skills, "arquivos": inv}, ensure_ascii=False,
                           sort_keys=True, indent=0)
        with open(estado, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto + "\n")
        s = sha_arquivo(estado)
        linhas = [f"{len(inv)} arquivo(s) no estado"]
        if skills:
            linhas.append(f"pastas de skill vigiadas fora do projeto: {', '.join(skills[n] for n in sorted(skills))}")
        sair(EXIT_OK, "SNAPSHOT GRAVADO", linhas + [
            f"selo: {s}",
            f"skill: {sha_arquivo(os.path.abspath(__file__))}",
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
        if antes.get("raiz") != r:
            uso(f"o estado foi gravado para outra raiz ({antes.get('raiz')})")
        perm_abs = canon(relatorio)
        if not perm_abs.startswith(r + os.sep):
            uso(f"o relatório fica fora da raiz: {relatorio}")
        permitido = os.path.relpath(perm_abs, r).replace(os.sep, "/")
        skills = antes.get("skills") if isinstance(antes.get("skills"), dict) else {}
        a, d = antes.get("arquivos", {}), inventario(r, {canon(estado)})
        d.update(inventario_skills(skills, {canon(estado)}))
        fora = []
        # R1 da revisão externa da release (rodada 3): o link da pasta irmã trocado, ou a sdd-kb criada durante a
        # revisão, muda o que o decidir carrega; o estado guarda o destino de cada pasta, e ele não pode mudar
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
        sair(EXIT_OK, "SÓ O RELATÓRIO MUDOU" if mudou else "NADA MUDOU", [f"permitido: {permitido}"])
    uso("nbc_review.py fronteira --snapshot <raiz> <arquivo-estado> | "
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


def _dv(digitos, pesos):
    s = sum(int(d) * p for d, p in zip(digitos, pesos)) % 11
    return 0 if s < 2 else 11 - s


def cpf_valido(n):
    if len(n) != 11 or len(set(n)) == 1:
        return False
    d1 = _dv(n[:9], range(10, 1, -1))
    d2 = _dv(n[:9] + str(d1), range(11, 1, -1))
    return n[9:] == f"{d1}{d2}"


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


def bate_esperado(esp, d, regras):
    base = esp["base"]
    # "veredito" é um texto ou uma lista de vereditos aceitos (leitura defensável nos dois sentidos)
    aceitos = esp["veredito"] if isinstance(esp["veredito"], list) else [esp["veredito"]]
    de_base = lambda ids: any(r in regras and regras[r]["base"] == base for r in ids)
    if esp["at"] == "novo":
        return any(a["at"] == "novo" and a["veredito"] in aceitos and de_base(a["regras"]) for a in d["achados"])
    linhas = [v for v in d["vereditos"] or [] if v["at"] == esp["at"]]
    if len(linhas) != 1 or linhas[0]["veredito"] not in aceitos:
        return False
    ids = list(linhas[0]["regras"])
    for a in d["achados"]:
        if a["at"] == esp["at"]:
            ids += a["regras"]
    return de_base(ids)


def cmd_gabarito(args):
    args = list(args)
    nome = tirar_opcao(args, "--hash")
    if nome is not None:
        if args:
            uso('nbc_review.py gabarito --hash "<nome>"')
        print(hash_nome(nome))
        sys.exit(EXIT_OK)
    if len(args) != 1:
        uso("nbc_review.py gabarito <evals>")
    evals = os.path.abspath(args[0])
    try:
        gab = json.loads(ler(os.path.join(evals, "gabarito.json")))
    except (OSError, ValueError) as e:
        sair(EXIT_REPROVADO, "GABARITO ILEGÍVEL", [str(e)])
    semente_cam = os.environ.get("NBC_SEMENTE") or os.path.join(os.path.dirname(evals), "semente", "nbc-kb.json")
    semente = carregar_semente(semente_cam)
    proibidos = set(gab.get("proibidos", []))
    prob, ok = [], 0
    tmp = tempfile.mkdtemp(prefix="nbc-gabarito-")
    try:
        kb = os.path.join(tmp, "sdd", "kb")
        for rel, texto in semente["arquivos"].items():
            gravar(os.path.join(kb, *rel.split("/")), texto)
        bases, regras, pendentes = carregar_kb(tmp)
        for caso, spec in sorted(gab.get("casos", {}).items()):
            pasta = os.path.join(evals, "casos", caso)
            rel_cam = os.path.join(evals, "relatorios", f"{caso}.md")
            faltas = [c for c in (os.path.join(pasta, "DEFINE.md"), os.path.join(pasta, "NBC_ESCOPO.md"), rel_cam)
                      if not os.path.isfile(c)]
            if faltas:
                prob.append(f"{caso}: falta {', '.join(os.path.relpath(c, evals) for c in faltas)}")
                continue
            shutil.copyfile(os.path.join(pasta, "NBC_ESCOPO.md"), os.path.join(tmp, "sdd", "NBC_ESCOPO.md"))
            escopo, f_esc = ler_escopo(tmp)
            if escopo is None:
                prob.append(f"{caso}: escopo do caso incompleto: {'; '.join(f_esc)}")
                continue
            define_txt, rel_txt = ler(os.path.join(pasta, "DEFINE.md")), ler(rel_cam)
            p_caso, d = conferir(rel_txt, define_txt, bases, regras, pendentes, escopo, "revisor")
            p_caso = [f"conferir: {p}" for p in p_caso]
            if d["resultado"] != spec.get("resultado"):
                p_caso.append(f"Resultado {d['resultado']}, esperado {spec.get('resultado')}")
            for esp in spec.get("esperados", []):
                if not bate_esperado(esp, d, regras):
                    ver = esp["veredito"] if isinstance(esp["veredito"], str) else " ou ".join(esp["veredito"])
                    p_caso.append(f"achado esperado ausente: {esp['at']} · {ver} · {esp['base']}")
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
    """{nome: bloco de texto da entrada} para cada nbc-* sob domains:."""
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
            atual, buf = (m.group(1) if m.group(1).startswith("nbc-") else None), [l]
        elif atual:
            buf.append(l)
    if atual:
        out[atual] = "\n".join(buf).rstrip() + "\n"
    return out


RE_REGRA_SEMENTE = re.compile(r"(nbc-[^/]+)/rules/([^/]+)\.md")


def historico_de(arquivos, anterior):
    """Decision 5 (s2): {regra: [sha256 de cada versão publicada]}, ordenado. Une o histórico da semente anterior
    (ou, sem ele, o sha do texto anterior) e o sha do texto novo; gerar 2× da mesma base dá o mesmo histórico."""
    hist_ant = anterior.get("historico") if isinstance(anterior.get("historico"), dict) else {}
    arq_ant = anterior.get("arquivos") if isinstance(anterior.get("arquivos"), dict) else {}
    hist = {}
    for rel in sorted(arquivos):
        if not RE_REGRA_SEMENTE.fullmatch(rel):
            continue
        shas = {x for x in hist_ant.get(rel, []) if isinstance(x, str) and re.fullmatch(r"[0-9a-f]{64}", x)}
        if isinstance(arq_ant.get(rel), str):
            shas.add(sha_texto(arq_ant[rel]))
        shas.add(sha_texto(arquivos[rel]))
        hist[rel] = sorted(shas)
    return hist


def gerar_semente(raiz, anterior=None):
    bases = bases_instaladas(raiz)
    if not bases:
        sair(EXIT_REPROVADO, "BASE MÃE AUSENTE", [f"nenhuma pasta sdd/kb/nbc-* em {raiz}"])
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
    """Decision 8: o publish-gate barra 11 dígitos seguidos (LM-012). Os das bases são carimbos do web.archive e
    SHA-256 do catálogo de fontes; na semente, cada dígito dessas sequências vai como escape \\u003X do JSON, que o
    json.loads devolve idêntico. O teste confere que cada sequência escapada é carimbo ou parte de SHA-256."""
    return NUMERO_LONGO.sub(lambda m: "".join("\\u%04x" % ord(c) for c in m.group(0)), texto_json)


def cmd_semente(args):
    args = list(args)
    saida = tirar_opcao(args, "--saida", SEMENTE_PADRAO)
    so_conferir = tirar_opcao(args, "--conferir", flag=True)
    if len(args) != 1:
        uso("nbc_review.py semente <raiz-open> [--saida <arquivo>] [--conferir]")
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
                f"{saida} não é a cópia de sdd/kb/nbc-* → rode nbc_review.py semente <raiz-open>"])
        sair(EXIT_OK, f"SEMENTE IGUAL À BASE MÃE — {n_bases} bases, {n_arq} arquivos", [])
    gravar(saida, texto)
    sair(EXIT_OK, f"SEMENTE GERADA — {n_bases} bases, {n_arq} arquivos", [saida])


# ── novidades e decidir (s2) ─────────────────────────────────────────────────────────────────────────────────

REGISTRO = os.path.join("sdd", "NBC_SEMENTE.md")
TEMPLATE_REGISTRO = os.path.join(SKILL, "assets", "NBC_SEMENTE_TEMPLATE.md")
DECISOES_SEMENTE = ("trazer", "recusar", "adiar")
RE_QUANDO = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?Z")
CAB_REGISTRO = ("| Quando (UTC) | Regra | Base | Decisão | Quem | Semente | Antes | Depois | Motivo |\n"
                "|---|---|---|---|---|---|---|---|---|\n")
# usado só quando o template da skill falta (skill copiada pela metade)
REGISTRO_PADRAO = ("# NBC_SEMENTE — as suas decisões sobre as novidades da semente das NBC\n\n"
                   "> Gravado por `nbc_review.py decidir`, uma linha por regra decidida. Não apague linhas.\n\n"
                   "## Decisões\n\n" + CAB_REGISTRO + "\n## Texto que saiu\n")
FRASE_FICHA = "A skill recomenda; o contador decide e responde."


def versao_skill():
    try:
        v = json.loads(ler(os.path.join(SKILL, "manifest.json"))).get("version")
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
    """(texto | None, [linha]) de sdd/NBC_SEMENTE.md; cada linha é um dicionário com as 9 colunas."""
    cam = os.path.join(raiz, REGISTRO)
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
    cerca, e uma linha de tabela dele nunca vale como decisão (R3 da revisão externa da release)."""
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


def calcular_novidades(raiz, semente, registro):
    """([item], {id: regra da semente}). Item: regra nova ou mudada em relação à base do aluno, com a substituída
    no mesmo item quando ela também mudou (o par); a recusada ou trazida com o mesmo texto fica de fora."""
    kb = os.path.join(raiz, "sdd", "kb")
    hist = semente.get("historico") or {}
    instaladas = set(bases_instaladas(raiz))
    regras = {}
    for rel, texto in sorted(semente["arquivos"].items()):
        m = RE_REGRA_SEMENTE.fullmatch(rel)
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
    # R2 da revisão externa da release (rodada 2): o trazer que parou no meio (o log da base já tem a entrada, o
    # registro ainda não tem a linha) segue dono do par inteiro, mesmo com a regra nova já igual à semente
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
    return itens, regras


def documento_da_fonte(semente, base, fonte_id):
    cat = semente["arquivos"].get(f"{base}/fontes/CATALOGO.md", "")
    achado = catalogo_por_id(cat).get(fonte_id)
    return achado[1][1] if achado and len(achado[1]) > 1 and achado[1][1] else fonte_id or "—"


def recuar(texto, n=6):
    return "\n".join((" " * n + l) if l.strip() else "" for l in texto.splitlines())


def ficha(i, n, item, semente):
    r, par, cadeia = item["regra"], item["par"], item["cadeia"]
    fm = r["regra"]
    editadas = [x["id"] for x in [r] + cadeia if x["editada"]]
    linhas = [f"regra {i} de {n} · {item['base']} · {item['id']} — {fm.get('titulo') or item['id']}",
              f"  Norma: {documento_da_fonte(semente, item['base'], fm.get('fonte'))} · {fm.get('localizador') or '—'}",
              f"  Vale: {vale(fm)}",
              f"  Tipo: {item['tipo']}"]
    if par:
        linhas.append(f"  Par: esta regra substitui {par['id']} a partir de {data_br(fm.get('de'))}; trazer traz as duas "
                      f"(a antiga ganha data final em {data_br(par['regra'].get('ate'))})")
        for ant, dep in zip(cadeia[1:], cadeia):
            linhas.append(f"  Cadeia: {dep['id']} substitui {ant['id']}; trazer traz também {ant['id']} "
                          f"(data final em {data_br(ant['regra'].get('ate'))})")
    linhas.append(f"  Editada por você: {'sim (' + ', '.join(editadas) + ')' if editadas else 'não'}")
    if editadas:
        linhas.append("  ⚠️ você mudou esta regra na sua base. Trazer troca o seu texto; ele fica guardado em "
                      "sdd/NBC_SEMENTE.md.")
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


def cmd_novidades(args):
    if len(args) != 1:
        uso("nbc_review.py novidades <raiz>")
    raiz = args[0]
    if not os.path.isdir(raiz):
        uso(f"raiz inexistente: {raiz}")
    exigir_bases(raiz)
    semente = carregar_semente(os.environ.get("NBC_SEMENTE", SEMENTE_PADRAO))
    itens, _ = calcular_novidades(raiz, semente, ler_registro(raiz)[1])
    if not itens:
        sair(EXIT_OK, "SEM NOVIDADES", ["a semente desta versão não traz regra nova nem mudada para decidir; "
                                        "a sua base não foi alterada"])
    n_novas = sum(1 for x in itens if x["tipo"] == "nova")
    print(f"ℹ️ a semente da sdd-nbc-review {versao_skill()} traz {len(itens)} regra(s) para decidir "
          f"({n_novas} nova(s) · {len(itens) - n_novas} mudada(s)); a sua base não foi alterada.")
    for i, item in enumerate(itens, 1):
        print()
        print("\n".join(ficha(i, len(itens), item, semente)))
    print()
    sair(EXIT_OK, f"NOVIDADES — {len(itens)} regra(s) para decidir", [
        "decida uma por vez: nbc_review.py decidir <raiz> <regra> trazer|recusar|adiar --quem <nome> "
        "--quando <AAAA-MM-DDTHH:MMZ> [--motivo <texto>]"])


def campo_ruim(v):
    """R4: barra vertical, quebra de linha ou caractere de controle forjam linha no registro."""
    return len(v) > 200 or any(c == "|" or unicodedata.category(c) in ("Cc", "Zl", "Zp") for c in v)


def quando_valido(v):
    if not v or not RE_QUANDO.fullmatch(v):
        return False
    try:   # R4 da revisão externa da release: com segundos, eles também são conferidos
        datetime.strptime(v[:-1], "%Y-%m-%dT%H:%M:%S" if len(v) == 20 else "%Y-%m-%dT%H:%M")
    except ValueError:
        return False
    return True


def carregar_kb_normativo():
    """O kb_normativo.py da sdd-kb instalada ao lado da skill, lido da fonte (nunca de um .pyc) e sem gravar cache."""
    cam = os.path.join(os.path.dirname(SKILL), "sdd-kb", "scripts", "kb_normativo.py")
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
    tmp = tempfile.mkdtemp(prefix="nbc-decidir-")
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


def trazer_no_log(raiz, base, rid):
    """O log.md da base tem a entrada do `trazer` desta regra (`ingerir | Regra da semente sdd-nbc-review <versão>:
    <id>` com `- decisão do aluno: trazer`): só assim a regra igual à semente e sem registro é retomada de um decidir
    que caiu antes de registrar, e não cópia feita à mão (ACHADO-3 do avaliador, ciclo 1; Decision 6)."""
    cam = os.path.join(raiz, "sdd", "kb", base, "log.md")
    if not os.path.isfile(cam):
        return False
    titulo = re.compile(rf"^## \[[^\]]*\] ingerir \| Regra da semente sdd-nbc-review \S+: {re.escape(rid)}(?![\w-])")
    for entrada in re.split(r"(?m)^(?=## )", sem_cr(ler(cam))):
        if titulo.match(entrada) and re.search(r"(?m)^- decisão do aluno: trazer\b", entrada):
            return True
    return False


def log_tem_trazer(log, rid):
    """O log.md já tem a entrada do trazer em que `rid` é a dona (ou o par de outra base)."""
    titulo = re.compile(rf"^## \[[^\]]*\] ingerir \| Regra da semente sdd-nbc-review \S+: .*(?<![\w-]){re.escape(rid)}(?![\w-])")
    return any(titulo.match(e) and re.search(r"(?m)^- decisão do aluno: trazer\b", e)
               for e in re.split(r"(?m)^(?=## )", sem_cr(log)))


def entradas_de_trazer(log, rid):
    """As entradas do log.md em que `rid` foi trazida (dona, substituída ou par de outra base), na ordem do log."""
    titulo = re.compile(rf"^## \[[^\]]*\] ingerir \| Regra da semente sdd-nbc-review \S+: .*(?<![\w-]){re.escape(rid)}(?![\w-])")
    return [e for e in re.split(r"(?m)^(?=## )", sem_cr(log))
            if titulo.match(e) and re.search(r"(?m)^- decisão do aluno: trazer\b", e)]


def log_da_base(raiz, base):
    cam = os.path.join(raiz, "sdd", "kb", base, "log.md")
    return ler(cam) if os.path.isfile(cam) else ""


def trazer_pendente(raiz, registro, r):
    """O trazer desta regra começou (o log da base tem a entrada) e não terminou (o registro não tem a linha).

    R2 da revisão externa da release (rodada 3): conta, em vez de procurar qualquer linha do registro; um adiar, ou o
    trazer de uma versão anterior, não esconde o trazer que caiu agora."""
    if not trazer_no_log(raiz, r["base"], r["id"]):
        return False
    trazidas = sum(1 for l in registro if l["id"] == r["id"] and l["decisao"] == "trazer")
    return len(entradas_de_trazer(log_da_base(raiz, r["base"]), r["id"])) > trazidas


def antes_no_log(raiz, x):
    """R3 da revisão externa da release (rodada 3): o SHA-256 que a regra tinha antes do trazer que caiu, anotado na
    linha `- antes:` da entrada do log (gravada antes da base)."""
    for e in reversed(entradas_de_trazer(log_da_base(raiz, x["base"]), x["id"])):
        m = re.search(rf"(?m)^- antes:.*?(?<![\w-]){re.escape(x['id'])} ([0-9a-f]{{64}}|—)", e)
        if m:
            return m.group(1)
    return "?"


def travar_sdd(raiz):
    """N1 da revisão externa da release (rodada 3): um decidir por vez; a trava some com o processo, mesmo depois de
    uma queda. No POSIX, é a da pasta sdd/ (fcntl); no Windows (R1 da rodada 4), a do arquivo sdd/.nbc-decidir.lock
    (msvcrt). Sem nenhuma das duas, não grava: sem trava, duas decisões juntas perdem uma à outra."""
    global _TRAVA
    ocupado = ["outro decidir está gravando nesta base agora", "→ espere ele terminar e rode de novo; nada foi gravado"]
    try:
        import fcntl
    except ImportError:
        fcntl = None
    if fcntl is not None:
        _TRAVA = os.open(os.path.join(raiz, "sdd"), os.O_RDONLY)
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
    # O Windows trava um byte além do fim de sdd/kb/_index.yaml, que já existe (exigir_bases): nenhum arquivo novo na base
    # do aluno, e a leitura do índice não é bloqueada, porque o byte travado está fora do texto.
    try:
        _TRAVA = os.open(os.path.join(raiz, "sdd", "kb", "_index.yaml"), os.O_RDWR)
        os.lseek(_TRAVA, TRAVA_POSICAO, os.SEEK_SET)
    except OSError as e:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"não consegui travar a base: {e.strerror or e}",
                                                     "→ feche o que estiver usando sdd/kb/_index.yaml e rode de novo; "
                                                     "nada foi gravado"])
    try:
        msvcrt.locking(_TRAVA, msvcrt.LK_NBLCK, 1)
    except OSError:   # o byte está com outro decidir
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", ocupado)


_TRAVA = None
TRAVA_POSICAO = 0x7FFFFF00   # byte da trava do Windows: bem além do fim do arquivo


def cmd_decidir(args):
    args = list(args)
    quem = tirar_opcao(args, "--quem")
    quando = tirar_opcao(args, "--quando")
    motivo = tirar_opcao(args, "--motivo")
    if len(args) != 3:
        uso("nbc_review.py decidir <raiz> <regra> trazer|recusar|adiar --quem <nome> --quando <AAAA-MM-DDTHH:MMZ> "
            "[--motivo <texto>]")
    raiz, rid, decisao = args
    if not os.path.isdir(raiz):
        uso(f"raiz inexistente: {raiz}")

    # (1) entrada válida; nada é gravado antes disto
    erros = []
    if decisao not in DECISOES_SEMENTE:
        erros.append(f"decisão '{decisao}' fora de {' · '.join(DECISOES_SEMENTE)}")
    for nome, v in (("--quem", quem), ("--motivo", motivo)):
        if v is None:
            continue
        if campo_ruim(v):
            erros.append(f"{nome} com barra vertical, quebra de linha, caractere de controle ou mais de 200 caracteres")
    quem, motivo = (quem or "").strip(), (motivo or "").strip()
    if not quem:
        erros.append("falta --quem <nome de quem decide>")
    if not quando_valido(quando):
        erros.append("falta --quando válido, em UTC: AAAA-MM-DDTHH:MMZ (ex.: 2027-02-03T14:05Z)")
    if decisao == "recusar" and not motivo:
        erros.append("recusar pede --motivo <texto>: o motivo fica em sdd/NBC_SEMENTE.md")
    if erros:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", erros + ["→ corrija e rode de novo; nada foi gravado"])

    exigir_bases(raiz)
    travar_sdd(raiz)
    semente = carregar_semente(os.environ.get("NBC_SEMENTE", SEMENTE_PADRAO))
    reg_txt, registro = ler_registro(raiz)
    itens, regras = calcular_novidades(raiz, semente, registro)

    # (2) a mesma versão já decidida (trazer ou recusar) não repete efeito (G10)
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
        dono = next((x["id"] for x in itens if any(c["id"] == rid for c in x["cadeia"])), None)
        if dono:
            linhas.append(f"→ {rid} vem junto com {dono}, que a substitui: decida {dono}")
        else:
            linhas.append("→ rode nbc_review.py novidades <raiz> e use um id da lista")
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", linhas + ["nada foi gravado"])
    if item is not None and item.get("retomada") and decisao != "trazer":
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [
            f"o trazer anterior de {rid} parou no meio: parte do par já está na sua base",
            f"→ complete com: nbc_review.py decidir <raiz> {rid} trazer --quem <nome> --quando <AAAA-MM-DDTHH:MMZ>",
            "nada foi gravado"])

    def linha(x, antes, depois):
        return (f"| {quando} | {x['id']} | {x['base']} | {decisao} | {quem} | {x['sha']} | {antes} | {depois} | "
                f"{motivo or '—'} |")

    escritas, linhas_reg, blocos, avisos = {}, [], [], []
    if retomada:
        linhas_reg.append(linha(r, r["sha"], r["sha"]))
    elif decisao != "trazer":
        linhas_reg.append(linha(item["regra"], "—", "—"))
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
            arquivos = [f"rules/{x['id']}.md" for x in xs]
            novos = {f"rules/{x['id']}.md": x["texto"] for x in xs}
            # a fonte que falta no catálogo do aluno vem da linha do catálogo da semente
            cat_cam = os.path.join(pasta, "fontes", "CATALOGO.md")
            cat_aluno = ler(cat_cam) if os.path.isfile(cat_cam) else None
            cat_sem = catalogo_por_id(semente["arquivos"].get(f"{base}/fontes/CATALOGO.md", ""))
            faltam = []
            for x in xs:
                fid = x["regra"].get("fonte")
                if not fid or (cat_aluno is not None and fid in catalogo_por_id(cat_aluno)) or fid in faltam:
                    continue
                faltam.append(fid)
            if faltam:
                novas_linhas = [cat_sem[f][0] for f in faltam if f in cat_sem]
                sem_linha = [f for f in faltam if f not in cat_sem]
                if sem_linha:
                    avisos.append(f"a fonte {', '.join(sem_linha)} falta no catálogo de {base} e na semente → "
                                  "acrescente-a com a sdd-kb")
                novo_cat = inserir_na_tabela(cat_aluno, novas_linhas) if cat_aluno is not None and novas_linhas else None
                if novo_cat is None and novas_linhas:
                    avisos.append(f"não achei a tabela de fontes/CATALOGO.md de {base} → acrescente {', '.join(faltam)} "
                                  "com a sdd-kb")
                elif novo_cat is not None:
                    escritas[cat_cam] = novo_cat
                    novos["fontes/CATALOGO.md"] = novo_cat
                    arquivos.append("fontes/CATALOGO.md")
            # RULE_MAP regerado pela sdd-kb instalada ao lado
            rm_cam = os.path.join(pasta, "RULE_MAP.md")
            if km is None:
                avisos.append(f"→ regenere o RULE_MAP com a sdd-kb: kb_normativo.py rule-map sdd/kb/{base} "
                              "(a sdd-kb não está instalada ao lado desta skill)")
            else:
                try:
                    rm = rule_map_novo(km, pasta, novos)
                except Exception as e:   # noqa: BLE001 — catálogo ou regra que a sdd-kb recusa
                    avisos.append(f"→ regenere o RULE_MAP com a sdd-kb: kb_normativo.py rule-map sdd/kb/{base} ({e})")
                else:
                    if not os.path.isfile(rm_cam) or ler(rm_cam) != rm:
                        escritas[rm_cam] = rm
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
                escritas[log_cam] = (log + f"\n## [{dia}] ingerir | Regra da semente sdd-nbc-review {versao_skill()}: "
                                     f"{titulo}\n\n- arquivos: {', '.join(arquivos)}\n"
                                     f"- antes: {', '.join(x['id'] + ' ' + antes_de(x) for x in xs)}\n"
                                     f"- decisão do aluno: trazer ({quem}, {quando})\n")
            idx_cam = os.path.join(pasta, "index.md")
            if os.path.isfile(idx_cam):
                entradas = [f"- {a} — {dia} (ingerir)" for a in arquivos if a.startswith(("rules/", "fontes/"))]
                escritas[idx_cam] = anotar_indice(ler(idx_cam), entradas)
            else:
                avisos.append(f"{base} não tem index.md: anote a mudança à mão")

    # o registro: criado do template se faltar; linhas na tabela, texto que saiu no fim
    reg = reg_txt
    if reg is None:
        reg = ler(TEMPLATE_REGISTRO) if os.path.isfile(TEMPLATE_REGISTRO) else REGISTRO_PADRAO
    novo_reg = inserir_na_tabela(reg, linhas_reg, "| Quando")
    if novo_reg is None:
        novo_reg = (reg if reg.endswith("\n") else reg + "\n") + "\n## Decisões\n\n" + CAB_REGISTRO + \
            "".join(l + "\n" for l in linhas_reg)
    if blocos:
        if not re.search(r"(?m)^## Texto que saiu\s*$", novo_reg):
            novo_reg += "\n## Texto que saiu\n"
        novo_reg = novo_reg.rstrip("\n") + "\n\n" + "\n".join(blocos)

    # R1 da revisão externa da release: nada é gravado se algum destino não aceita escrita; e o texto que saiu de uma
    # regra editada vai ao registro antes da base, para nunca ficar só na memória
    reg_cam = os.path.join(raiz, REGISTRO)
    sem_escrita = [os.path.relpath(c, raiz) for c in list(escritas) + [reg_cam] if not pode_gravar(c)]
    if sem_escrita:
        sair(EXIT_REPROVADO, "DECISÃO NÃO GRAVADA", [f"sem permissão de escrita: {', '.join(sem_escrita)}",
                                                     "→ libere a escrita e rode de novo; nada foi gravado"])
    # R2 e N1 da revisão externa da release (rodada 2): o log de cada base vai antes das regras, e é ele que marca o
    # trazer começado; se o disco falhar no meio, o mesmo comando, rodado de novo, completa o par
    ordem = sorted(escritas, key=lambda c: 0 if os.path.basename(c) == "log.md" else 1)
    try:
        if blocos:
            guardado = reg if reg.endswith("\n") else reg + "\n"
            if not re.search(r"(?m)^## Texto que saiu\s*$", guardado):
                guardado += "\n## Texto que saiu\n"
            gravar(reg_cam, guardado.rstrip("\n") + "\n\n" + "\n".join(blocos))
        # a base, e o registro com as linhas por último (Decision 6: a retomada só registra)
        for cam in ordem:
            gravar(cam, escritas[cam])
        gravar(reg_cam, novo_reg)
    except OSError as e:
        sair(EXIT_REPROVADO, "DECISÃO INTERROMPIDA", [
            f"falhou ao gravar {os.path.relpath(e.filename, raiz) if e.filename else 'um arquivo'}: {e.strerror or e}",
            f"→ resolva (espaço em disco, permissão) e rode de novo o mesmo comando: o trazer de {rid} continua de "
            "onde parou"])

    if retomada:
        sair(EXIT_OK, f"DECISÃO REGISTRADA — {rid}", [
            f"↻ {rid} já estava igual à semente na sua base (o decidir anterior parou antes de registrar): só registrei"]
            + avisos)
    if decisao == "trazer":
        par = f" (com {', '.join(c['id'] for c in item['cadeia'])}, que ela substitui)" if item["cadeia"] else ""
        sair(EXIT_OK, f"REGRA TRAZIDA — {rid}", [
            f"✅ {rid}{par} trazida para {item['base']}; log e índice anotados.",
            "a decisão ficou em sdd/NBC_SEMENTE.md"] + avisos)
    if decisao == "recusar":
        sair(EXIT_OK, f"RECUSA REGISTRADA — {rid}", [
            f"{rid} recusada: não volta enquanto o texto da semente for o mesmo; a sua base não foi alterada",
            "o motivo ficou em sdd/NBC_SEMENTE.md"])
    sair(EXIT_OK, f"ADIADA — {rid}", [f"{rid} adiada: volta na próxima revisão; a sua base não foi alterada"])


# ── entrada ──────────────────────────────────────────────────────────────────────────────────────────────────

VERBOS = {
    "instalar": cmd_instalar,
    "funil": cmd_funil,
    "conferir": cmd_conferir,
    "fronteira": cmd_fronteira,
    "gabarito": cmd_gabarito,
    "semente": cmd_semente,
    "novidades": cmd_novidades,
    "decidir": cmd_decidir,
}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(EXIT_OK if argv else EXIT_USO)
    verbo = VERBOS.get(argv[0])
    if verbo is None:
        uso(f"verbo desconhecido: {argv[0]} (use {' · '.join(VERBOS)})")
    verbo(argv[1:])


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n. Saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    main(sys.argv[1:])
