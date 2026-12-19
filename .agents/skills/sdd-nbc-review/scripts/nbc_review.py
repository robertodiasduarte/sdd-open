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
import unicodedata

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


def gravar(caminho, texto):
    os.makedirs(os.path.dirname(caminho) or ".", exist_ok=True)
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        f.write(texto)


def sem_acento(texto):
    """Minúsculas e sem acento, caractere a caractere: o índice de cada letra é o mesmo do original."""
    saida = []
    for c in texto:
        b = unicodedata.normalize("NFD", c)[0].lower()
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
        "status": campos.get("status", ""),
    }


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
        novas, mudadas = {}, {}
        for rel, texto in sorted(semente["arquivos"].items()):
            partes = rel.split("/")
            if len(partes) != 3 or partes[1] != "rules" or not partes[2].endswith(".md"):
                continue
            destino = os.path.join(kb, *partes)
            if not os.path.isfile(destino):
                novas[partes[0]] = novas.get(partes[0], 0) + 1
            elif ler(destino) != texto:
                mudadas[partes[0]] = mudadas.get(partes[0], 0) + 1
        linhas = [f"o projeto já tem {len(existentes)} base(s) NBC: a skill nunca sobrescreve a sua base; nada foi copiado"]
        total_n, total_m = sum(novas.values()), sum(mudadas.values())
        if total_n or total_m:
            linhas.append(f"a semente desta versão traz {total_n} regra(s) nova(s) e {total_m} mudada(s) em relação à sua base:")
            for b in sorted(set(novas) | set(mudadas)):
                linhas.append(f"{b}: {novas.get(b, 0)} nova(s) · {mudadas.get(b, 0)} mudada(s)")
            linhas.append("compare e traga para a sua base só o que você revisar (nada foi copiado)")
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


def inventario(raiz, ignorar):
    """{caminho relativo com '/': sha256 | 'link:<destino>'}."""
    inv = {}
    for pasta, dirs, arqs in os.walk(raiz, followlinks=False):
        for dn in list(dirs):
            cam = os.path.join(pasta, dn)
            if dn in IGNORAR_PASTAS:
                dirs.remove(dn)
            elif os.path.islink(cam):
                dirs.remove(dn)
                inv[os.path.relpath(cam, raiz).replace(os.sep, "/")] = "link:" + os.readlink(cam)
        for fn in arqs:
            cam = os.path.join(pasta, fn)
            if canon(cam) in ignorar:
                continue
            rel = os.path.relpath(cam, raiz).replace(os.sep, "/")
            if os.path.islink(cam):
                inv[rel] = "link:" + os.readlink(cam)
                continue
            h = hashlib.sha256()
            try:
                with open(cam, "rb") as f:
                    for bloco in iter(lambda: f.read(1 << 20), b""):
                        h.update(bloco)
            except OSError as e:
                sair(EXIT_USO, "FRONTEIRA NÃO VERIFICADA", [f"não consegui ler {rel}: {e}"])
            inv[rel] = h.hexdigest()
    inv.update(inventario_git(raiz))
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
            inv[rel] = "link:" + os.readlink(cam)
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
        inv = inventario(r, {canon(estado)})
        texto = json.dumps({"formato": 1, "raiz": r, "arquivos": inv}, ensure_ascii=False, sort_keys=True, indent=0)
        with open(estado, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto + "\n")
        s = sha_arquivo(estado)
        sair(EXIT_OK, "SNAPSHOT GRAVADO", [
            f"{len(inv)} arquivo(s) no estado",
            f"selo: {s}",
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
        a, d = antes.get("arquivos", {}), inventario(r, {canon(estado)})
        fora = []
        for rel in sorted(set(a) | set(d)):
            if a.get(rel) == d.get(rel):
                continue
            if rel == permitido and not str(d.get(rel, "")).startswith("link:") and not str(a.get(rel, "")).startswith("link:"):
                continue
            tipo = "criado" if rel not in a else "apagado" if rel not in d else "alterado"
            fora.append(f"{tipo}: {rel}")
        if fora:
            sair(EXIT_REPROVADO, f"ESCRITA FORA DO PERMITIDO — {len(fora)} arquivo(s)", fora + [
                "nada foi apagado: confira cada arquivo, descarte a revisão e avise o aluno"])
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


def gerar_semente(raiz):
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
    s = {"formato": 1, "dominios": {b: doms[b] for b in bases}, "arquivos": arquivos}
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
    texto, n_bases, n_arq = gerar_semente(args[0])
    if so_conferir:
        atual = ler(saida) if os.path.isfile(saida) else None
        if atual != texto:
            sair(EXIT_REPROVADO, "SEMENTE DIFERENTE DA BASE MÃE", [
                f"{saida} não é a cópia de sdd/kb/nbc-* → rode nbc_review.py semente <raiz-open>"])
        sair(EXIT_OK, f"SEMENTE IGUAL À BASE MÃE — {n_bases} bases, {n_arq} arquivos", [])
    gravar(saida, texto)
    sair(EXIT_OK, f"SEMENTE GERADA — {n_bases} bases, {n_arq} arquivos", [saida])


# ── entrada ──────────────────────────────────────────────────────────────────────────────────────────────────

VERBOS = {
    "instalar": cmd_instalar,
    "funil": cmd_funil,
    "conferir": cmd_conferir,
    "fronteira": cmd_fronteira,
    "gabarito": cmd_gabarito,
    "semente": cmd_semente,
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
