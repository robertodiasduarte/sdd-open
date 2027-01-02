#!/usr/bin/env python3
"""design-lint.py — confere um DESIGN contra o template do sdd-open (sdd/templates/DESIGN_TEMPLATE.md).

Só stdlib, Python >= 3.9. Uso:
    python3 sdd/bin/design-lint.py <DESIGN.md>     # exit 0 = válido · 1 = violações · 64 = uso

Regras:
  - `## Key Decisions` presente, com ≥1 decisão; todo título `###` dentro dela é
    `### Decision N: <nome>`, com N = 1, 2, 3… em ordem. Outras ferramentas leem esses títulos:
    renomear (`### Decisão 1`, `### ADR-1`) quebra quem lê.
  - `## File Manifest` lido como o `sdd-drive.sh` lê (F88): só a 1ª tabela da seção, com `File` ou `Arquivo` no
    cabeçalho; cada linha de dados (depois do separador) com `#` inteiro e único e o arquivo preenchido;
    `**Total Files:** N` igual ao número de linhas de dados, que é o número de tarefas do drive. Dependencies é a
    coluna `Dependencies` ou `Dependências` do cabeçalho (sem ela, a última) e cita só linhas que existem, sem a
    própria linha e sem ciclo (`None`, `—` e vazio = sem dependência). Ciclo deixa o build sem ordem possível.
  - O obrigatório pela forma (F88): `## Landmines aplicáveis` com linha de dados de tabela ou o texto `0 aplicáveis`;
    `## Testing Strategy` com linha de dados de tabela; o Status da tabela de `## Metadata` começando por
    `Ready for Build`; e `## LLM Prompts` quando o flag efetivo é `true` (o da linha `LLM Prompts` do DEFINE ao lado,
    trocado pela última virada `LLM Prompts: true → false`, ou `false → true`, do `## Revision History`).
  - Com a seção `## LLM Prompts` (só existe quando o DEFINE tem o flag `true`): o subtítulo `### Inventário`
    com as colunas Tipo, Versão, Completeness e Refator de? e ≥1 linha; Tipo é one-shot, loop ou ferramenta.
    Cada linha one-shot ou loop tem um bloco `#### Prompt N:` (pareado na ordem), com Autônomo?, Verification
    interna e Eval mínimo pré-ship preenchidos (e, no loop, Intenção, Perfil de risco dos efeitos e Ground
    truth disponível). Cada linha ferramenta tem um bloco `#### Ferramenta N:`, onde N é o `#` da linha, com
    Efeito, Reversível? (sim ou não), Argumentos com efeito externo e Usada por; com `não`, também
    Alternativa só leitura e Confirmação humana. Cada argumento vem como `argumento`: validação (ou
    `nenhum`) e Usada por só cita linhas one-shot ou loop. Campo vazio, só traço ou com chaves de molde é
    falta; a linha ferramenta não leva campo de prompt. Molde: sdd/templates/fragments/LLM_PROMPTS_DESIGN.md.
    DESIGN sem a seção, ou sem linha ferramenta, não muda.
  - Aviso, sem reprovar (F18/F20): o DEFINE ao lado (DESIGN_X.md → DEFINE_X.md, mesma pasta) tem a linha
    `| **Segurança** |` com 1 ou mais itens aplicados, e o DESIGN não tem `## Segurança` com conteúdo: o
    "como evitar" de cada item aplicado é decisão de design. Imprime ⚠️ e o exit não muda.
  - Avisos, sem reprovar (F88): AT do DEFINE ao lado não citado no DESIGN (faixas `AT-001 a AT-010`, `até`, `…`,
    `–` e `..` contam o intervalo; o hífen simples não); `### Decision N:` sem `**Context:**`, `**Choice:**`,
    `**Rationale:**` ou `**Alternatives Rejected:**` com conteúdo; documento com mais de 800 linhas.
  - Com a seção `## Tarefas em palavras simples` (F78 s2): tabela `| # | O que muda | Pronto quando |` com cada # do File
    Manifest uma vez, os dois textos preenchidos e de até 160 caracteres (a regra é do simples.py). Sem a seção: aviso.
  - Nenhum placeholder do template fora de código: nome em MAIÚSCULAS entre chaves, ou prosa entre
    chaves (o template só usa chaves; « » é aspa comum em português). Bloco cercado por ``` e trecho
    entre crases não contam.
"""
from __future__ import annotations

import ast
import fnmatch
import os
import re
import sys
from pathlib import Path

# F88 s3: a mesma leitura de cerca e de comentário da `sem_cerca` do sdd-fluxo.sh (INV-002; um teste compara as duas).
ABRE_CERCA = re.compile(r"^ {0,3}(`{3,}|~{3,})")
CRASE = re.compile(r"`[^`\n]*`")
PLACEHOLDER = re.compile(r"\{[A-Z][A-Z0-9_]{2,}\}|\{[^{}\n]*\s[^{}\n]*\}")
DECISAO = re.compile(r"^### Decision (\d+): \S")
TOTAL = re.compile(r"\*\*Total Files:\*\*\s*(\d+)")
COLUNAS_PROMPT = ("Tipo", "Versão", "Completeness", "Refator de?")
CAMPOS_PROMPT = ("Autônomo?", "Verification interna", "Eval mínimo pré-ship")
BLOCO_PROMPT = re.compile(r"^#### Prompt \d+\s*:")
FRASE_PROMPTS = "a seção de prompts está fora do formato, que mudou na v2.5.0; nada no código precisa mudar; faltam:"
# Variações do título contam ("(v1)", ": 1", negrito); outra seção que só começa igual ("LLM Prompt Injection") não.
TITULO_PROMPTS = re.compile(r"^##\s+(\d+(?:\.\d+)*\.?\s*)?\*{0,2}LLM\s+prompts?\*{0,2}(\s*$|\s*[(:]|\s+[—–-])", re.I)
# Começa como a seção (no plural) e traz palavras a mais ("LLM Prompts v2", "LLM prompts de produção"): antes o
# lint pulava a conferência em silêncio. O título sozinho não decide: "LLM Prompts Review" é outro assunto. Só
# reprova quando o corpo tem cara de inventário (ver parece_inventario).
TITULO_PROMPTS_QUASE = re.compile(r"^##\s+(\d+(?:\.\d+)*\.?\s*)?\*{0,2}LLM\s+prompts\b", re.I)
CHAVE = re.compile(r"\{[^{}\n]*\}")
CHAVE_MOLDE = re.compile(r"\{[^{}\n\"':]*\}")
# Na ferramenta, `{10,11}` (quantificador de regex) é validação concreta, não molde.
CHAVE_MOLDE_FERRAMENTA = re.compile(r"\{(?!\d+(?:,\d*)?\})[^{}\n\"':]*\}")
VAZIO_OU_TRACO = re.compile(r"^[\s`*–—-]*$")
CAMPOS_LOOP = ("Intenção", "Perfil de risco dos efeitos", "Ground truth disponível")
BLOCO_FERRAMENTA = re.compile(r"^#### Ferramenta (\d+)\s*:")
CAMPOS_FERRAMENTA = ("Efeito", "Reversível?", "Argumentos com efeito externo", "Usada por")
CAMPOS_IRREVERSIVEL = ("Alternativa só leitura", "Confirmação humana")
FORMA_ARGUMENTO = re.compile(r"^`[^`]+`\s*:.*\w")
NENHUM = re.compile(r"^\W*nenhum\b", re.I)
SO_SEPARADORES = re.compile(r"^[\s`*,;.]*$")
NAO_SE_APLICA = re.compile(r"^\W*(n/a|n\.a\.?|nenhum[ao]?)\W*($|\s)", re.I)
SEPARADOR = re.compile(r"[\s|:-]+")
# F88: a virada do flag na forma canônica, numa linha do Revision History.
VIRADA = re.compile(r"LLM Prompts[^|\n]*?\b(true|false)\b\s*(?:→|->)\s*(true|false)\b", re.I)
AT_ID = re.compile(r"\bAT-(\d{3})\b")
AT_FAIXA = re.compile(r"\bAT-(\d{3})\s*(?:\ba\b|\baté\b|…|–|\.\.)\s*AT-(\d{3})\b")
CAMPOS_ADR = ("Context", "Choice", "Rationale", "Alternatives Rejected")
TETO_LINHAS = 800
# F88 s3: efeito persistente que o caminho mostra (migration e edge do Supabase; o glob `layers: sql:` soma-se a eles).
EFEITO_PREFIXOS = ("supabase/migrations/", "supabase/functions/")
TITULO_RECUPERACAO = "Recuperação"
TITULO_INTERFACES = "Interfaces entre camadas"
TITULO_SIMPLES = "Tarefas em palavras simples"   # F78 s2: o texto que o cartão de retomada mostra
CITA_MANIFEST = re.compile(r"#?\s*(\d+)")


def sem_cerca(texto: str) -> str:
    """O texto com cada linha de bloco cercado ou de comentário `<!-- -->` trocada por linha vazia (o número de linhas
    não muda). Cópia da `sem_cerca` do sdd-fluxo.sh (F88 s3, INV-002): a cerca fecha só com o mesmo caractere, no
    mínimo do mesmo comprimento e sem texto depois; ```x``` numa linha só não abre; sem fechamento, vai até o fim."""
    saida, cerca, comentario = [], None, False
    for ln in (texto or "").split("\n"):
        if comentario:
            saida.append("")
            comentario = "-->" not in ln
            continue
        if cerca is not None:
            saida.append("")
            if re.match(r"^ {0,3}%s%s*[ \t]*$" % (re.escape(cerca), re.escape(cerca[0])), ln):
                cerca = None
            continue
        m = ABRE_CERCA.match(ln)
        if m and not (m.group(1)[0] == "`" and "`" in ln[m.end():]):
            cerca = m.group(1)
            saida.append("")
        elif ln.lstrip().startswith("<!--"):
            comentario = "-->" not in ln
            saida.append("")
        else:
            saida.append(ln)
    return "\n".join(saida)


def secao(linhas: list, titulo: str):
    """Linhas do título `## <titulo>` até o próximo `## `; None se o título não existe."""
    for i, ln in enumerate(linhas):
        if ln.strip() == "## " + titulo:
            fim = next((j for j in range(i + 1, len(linhas)) if linhas[j].startswith("## ")), len(linhas))
            return linhas[i + 1:fim]
    return None


def ciclo(deps: dict):
    """Uma linha que participa de ciclo, ou None."""
    estado = {}

    def visita(n):
        estado[n] = 1
        for d in deps.get(n, ()):
            if estado.get(d) == 1:
                return d
            if d not in estado:
                achou = visita(d)
                if achou is not None:
                    return achou
        estado[n] = 2
        return None

    for n in sorted(deps):
        if n not in estado:
            achou = visita(n)
            if achou is not None:
                return achou
    return None


def celulas(ln: str) -> list:
    return [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip().strip("|"))]


def tabelas(corpo: list) -> list:
    """Cada tabela como (cabeçalho, linhas de dados): blocos de linhas seguidas que começam por '|'."""
    saida, bloco = [], []
    for ln in corpo + [""]:
        if ln.lstrip().startswith("|"):
            bloco.append(ln)
            continue
        if bloco:
            sep = next((k for k, x in enumerate(bloco) if SEPARADOR.fullmatch(x.strip())), None)
            if sep is not None and sep > 0:
                saida.append((celulas(bloco[sep - 1]), [celulas(x) for x in bloco[sep + 1:]
                                                        if not SEPARADOR.fullmatch(x.strip())]))
            bloco = []
    return saida


def tem_dados(corpo) -> bool:
    """A seção tem ao menos uma linha de dados de tabela (depois do separador)?"""
    return any(dados for _, dados in tabelas(corpo or []))


def define_ao_lado(caminho):
    """Texto do DEFINE ao lado (DESIGN_X.md → DEFINE_X.md, mesma pasta), ou None."""
    if not caminho:
        return None
    nome = Path(caminho).name
    if not nome.startswith("DESIGN_"):
        return None
    try:
        return Path(caminho).with_name("DEFINE_" + nome[len("DESIGN_"):]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def flag_efetivo(linhas: list, define):
    """'true', 'false' ou None: o flag LLM Prompts do DEFINE, trocado pela última virada do Revision History."""
    flag = None
    if define:
        m = re.search(r"^\|\s*\*\*LLM Prompts\*\*\s*\|\s*`?(true|false)\b", define, re.M | re.I)
        flag = m.group(1).lower() if m else None
    if flag is None:
        return None
    for ln in secao(linhas, "Revision History") or []:
        for m in VIRADA.finditer(ln):
            flag = m.group(2).lower()  # a última virada vale
    return flag


def manifest_como_o_drive(manifest: list) -> tuple:
    """(erros, deps, arquivos) do File Manifest lido como o sdd-drive.sh lê: só a 1ª tabela, com File ou Arquivo;
    arquivos = {#: célula do arquivo}."""
    erros, arquivos = [], {}
    bloco, comecou = [], False
    for ln in manifest:
        if ln.lstrip().startswith("|"):
            bloco.append(ln)
            comecou = True
        elif comecou:
            break  # só a 1ª tabela é o manifest (a regra do drive)
    if not bloco:
        return ["## File Manifest sem nenhuma linha de arquivo"], {}, {}
    cab = celulas(bloco[0])
    c_file = next((k for k, h in enumerate(cab) if h.lower() in ("file", "arquivo")), None)
    if c_file is None:
        return ["a 1ª tabela do ## File Manifest não tem a coluna File ou Arquivo no cabeçalho (o sdd-drive.sh "
                "não acharia nenhuma tarefa): cabeçalho '%s'" % " | ".join(cab)], {}, {}
    c_num = cab.index("#") if "#" in cab else 0
    c_dep = next((k for k, h in enumerate(cab) if h.strip("*` ").lower() in ("dependencies", "dependências")),
                 len(cab) - 1)
    deps, vistos = {}, set()
    for pos, ln in enumerate(bloco[1:], 2):
        cels = celulas(ln)
        if all(re.match(r"^:?-+:?$", x) for x in cels if x) or c_file >= len(cels):
            continue
        arquivo = cels[c_file].strip("` ")
        bruto = cels[c_num] if c_num < len(cels) else ""
        numero = int(bruto) if bruto.isdecimal() else None
        if numero is None:
            if arquivo:
                erros.append("linha '%s' do manifest sem # numérico (o sdd-drive.sh a conta como tarefa)"
                             % ln.strip()[:80])
            continue
        if numero in vistos:
            erros.append("linha %d do manifest repetida (o # %d aparece mais de uma vez)" % (numero, numero))
            continue
        vistos.add(numero)
        arquivos[numero] = cels[c_file]
        if not arquivo:
            erros.append("linha %d do manifest sem arquivo (o sdd-drive.sh não a conta como tarefa)" % numero)
        dep = cels[c_dep] if c_dep < len(cels) and c_dep != c_num else ""
        deps[numero] = [int(x) for x in re.findall(r"\d+", dep)] if len(cels) > 1 else []
    if not deps and not erros:
        erros.append("## File Manifest sem nenhuma linha de arquivo")
    return erros, deps, arquivos


def raiz_do_projeto(caminho):
    """O 1º ancestral do DESIGN que tem sdd/config.yaml, ou None (F88 s3: o lint é chamado de qualquer pasta)."""
    if not caminho:
        return None
    try:
        pais = Path(caminho).resolve().parents
    except (OSError, RuntimeError):
        return None
    for d in pais:
        try:
            os.stat(d / "sdd" / "config.yaml")
        except (FileNotFoundError, NotADirectoryError):
            continue
        except OSError:
            return d   # existe e não dá para ver: a leitura em lint_recuperacao_interfaces reprova (D2, R1)
        return d
    return None


FUNCOES_DO_REPORT_LINT = ("ler_mapa", "caminhos_da_celula", "camadas_dos_caminhos")


def carregar_report_lint():
    """As 3 funções de camadas do report-lint.py desta pasta (F88 s3, Decision 1). Só os imports e essas funções rodam:
    nada do resto do módulo (nem o main, nem um sys.exit solto), e sem gravar __pycache__. Falta uma ⇒ ValueError."""
    alvo = Path(__file__).resolve().with_name("report-lint.py")
    arvore = ast.parse(alvo.read_text(encoding="utf-8"), str(alvo))
    corpo = [n for n in arvore.body if isinstance(n, (ast.Import, ast.ImportFrom))
             or (isinstance(n, ast.FunctionDef) and n.name in FUNCOES_DO_REPORT_LINT)]
    faltam = sorted(set(FUNCOES_DO_REPORT_LINT) - {n.name for n in corpo if isinstance(n, ast.FunctionDef)})
    if faltam:
        raise ValueError("faltam as funções %s" % ", ".join(faltam))
    modulo = {"__name__": "report_lint", "__file__": str(alvo)}
    exec(compile(ast.Module(body=corpo, type_ignores=[]), str(alvo), "exec"), modulo)
    return modulo


def tabela_com(corpo, colunas):
    """(cabeçalho limpo, linhas de dados) da 1ª tabela cujo cabeçalho tem cada coluna (a coluna que termina em '…'
    vale pelo começo), ou None."""
    for cab, dados in tabelas(corpo or []):
        nomes = [c.strip("*` ") for c in cab]
        if all(any(n == c or (c.endswith("…") and n.startswith(c[:-1])) for n in nomes) for c in colunas):
            return nomes, dados
    return None


def lint_recuperacao_interfaces(linhas: list, arquivos: dict, caminho) -> list:
    """F88 s3 (D5): migration ou edge do manifest sem linha em ## Recuperação; linha de Recuperação fora da forma;
    2 ou mais camadas de layers: sem ## Interfaces entre camadas; Criada em que não é # do manifest nem existente."""
    erros = []
    try:
        rl = carregar_report_lint()
    except (OSError, SyntaxError, UnicodeDecodeError, ValueError, ImportError) as e:
        # o motivo sem o caminho, que no Windows sairia com \
        motivo = getattr(e, "strerror", None) or (e.msg if isinstance(e, SyntaxError) else str(e))
        return ["não consegui carregar sdd/bin/report-lint.py, que conta as camadas de layers: (%s)" % motivo]
    raiz = raiz_do_projeto(caminho)
    if raiz is not None:
        try:
            with open(raiz / "sdd" / "config.yaml", encoding="utf-8", errors="replace") as f:
                f.read()
        except OSError as e:
            return ["não consegui ler sdd/config.yaml (%s), que diz as camadas de layers: e o glob sql: sem ele as "
                    "regras de Recuperação e de Interfaces não valem; corrija a permissão ou o arquivo"
                    % (e.strerror or e.__class__.__name__)]
    glob_sql = rl["ler_mapa"](str(raiz), "layers").get("sql", "") if raiz else ""
    caminhos = {n: rl["caminhos_da_celula"](cel) for n, cel in arquivos.items()}   # com / e normalizados

    rec = secao(linhas, TITULO_RECUPERACAO)
    com_recuperacao = set()
    tab = tabela_com(rec, ("#", "Efeito", "Como desfazer", "Reversível?")) if rec is not None else None
    if rec is not None and tab is None and tem_dados(rec):
        erros.append("## Recuperação sem a tabela de colunas #, Efeito, Como desfazer e Reversível? "
                     "(molde: sdd/templates/DESIGN_TEMPLATE.md)")
    for cels in (tab[1] if tab else []):
        valor = dict(zip(tab[0], cels))
        bruto = valor.get("#", "").strip("`* ")
        if not bruto.isdecimal() or int(bruto) not in arquivos:
            erros.append("## Recuperação cita o # '%s', que não existe no manifest" % bruto)
            continue
        n = int(bruto)
        com_recuperacao.add(n)
        reversivel = valor.get("Reversível?", "").strip("`* ").lower()
        if reversivel not in ("sim", "não"):
            erros.append("## Recuperação, # %d: Reversível? '%s' (esperado sim ou não)" % (n, reversivel))
        if vazio_ou_molde(valor.get("Como desfazer", "")):
            erros.append("## Recuperação, # %d: sem Como desfazer%s" % (n, (
                " (operação irreversível: escreva a estratégia, como backup antes com a restauração conferida, "
                "publicação em duas etapas ou janela)") if reversivel == "não" else ""))
    for n in sorted(arquivos):
        efeitos = [p for p in caminhos[n] if p.startswith(EFEITO_PREFIXOS)
                   or (glob_sql and fnmatch.fnmatchcase(p, glob_sql))]
        if efeitos and n not in com_recuperacao:
            erros.append("linha %d do manifest (%s) mexe em migration ou edge e ## Recuperação não tem linha com o # %d "
                         "(como desfazer, ou a estratégia da operação irreversível)" % (n, efeitos[0], n))

    camadas = rl["camadas_dos_caminhos"](str(raiz), [p for ps in caminhos.values() for p in ps]) if raiz else set()
    tocadas = "o manifest toca %d camadas de layers: (%s)" % (len(camadas), ", ".join(sorted(camadas)))
    inter = secao(linhas, TITULO_INTERFACES)
    tab = tabela_com(inter, ("Interface", "Criada em…")) if inter is not None else None
    for cels in (tab[1] if tab else []):
        valor = dict(zip(tab[0], cels))
        criada = next((v for k, v in valor.items() if k.startswith("Criada em")), "").strip("`* ")
        partes = [x.strip() for x in re.split(r"[,;]", criada) if x.strip()]
        citados = [CITA_MANIFEST.fullmatch(x) for x in partes]
        if criada.lower() == "existente":
            continue
        if not partes or not all(citados) or any(int(m.group(1)) not in arquivos for m in citados):
            erros.append("## Interfaces entre camadas, '%s': Criada em '%s' (esperado o # de uma linha do manifest, "
                         "ou existente)%s" % (valor.get("Interface", "")[:60], criada,
                                              "; " + tocadas if len(camadas) > 1 else ""))
    if len(camadas) >= 2 and not (tab and tab[1]):
        erros.append(tocadas + " e falta ## Interfaces entre camadas com uma linha por fronteira (Interface, "
                     "Assinatura, Formato da resposta, Quem chama, Criada em)")
    return erros


def parece_inventario(linhas: list, inicio: int) -> bool:
    """A seção que começa em `inicio` tem o subtítulo, um bloco de contrato ou a coluna do inventário?"""
    fim = next((j for j in range(inicio + 1, len(linhas)) if linhas[j].startswith("## ")), len(linhas))
    for ln in linhas[inicio + 1:fim]:
        if ln.startswith("### Inventário") or BLOCO_PROMPT.match(ln):
            return True
        if ln.lstrip().startswith("|") and any(c in celulas(ln) for c in ("Completeness", "Refator de?")):
            return True
    return False


def vazio_ou_molde(valor: str) -> bool:
    """Campo sem conteúdo: vazio, só traço ou com chaves de molde (JSON e quantificador de regex são valor)."""
    return (bool(VAZIO_OU_TRACO.match(valor)) or bool(SO_SEPARADORES.match(valor))
            or bool(CHAVE_MOLDE_FERRAMENTA.search(valor)))


def lint_ferramentas(corpo: list, ferramentas: dict, numeros_prompt: set) -> list:
    """Faltas do contrato de cada linha `ferramenta` do inventário (número do `#` -> nome) e dos blocos dela."""
    faltas = []
    blocos = {}
    for i, ln in enumerate(corpo):
        m = BLOCO_FERRAMENTA.match(ln)
        if m:
            fim = next((j for j in range(i + 1, len(corpo)) if corpo[j].startswith(("#### ", "### "))), len(corpo))
            if int(m.group(1)) in blocos:
                faltas.append("dois blocos #### Ferramenta %d (cada ferramenta tem um só)" % int(m.group(1)))
                continue
            blocos[int(m.group(1))] = corpo[i + 1:fim]
    for n, nome in sorted(ferramentas.items()):
        if n not in blocos:
            faltas.append("linha %d do inventário (ferramenta '%s') sem o bloco #### Ferramenta %d" % (n, nome, n))
    for n in sorted(blocos):
        if n not in ferramentas:
            faltas.append("bloco #### Ferramenta %d sem linha ferramenta no inventário" % n)
            continue
        nome = ferramentas[n]
        valores = {}
        for ln in blocos[n]:
            if ln.lstrip().startswith("|"):
                cels = celulas(ln)
                if len(cels) >= 2:
                    valores.setdefault(cels[0].strip("*"), cels[1])

        def falta(campo):
            return "Ferramenta %d (%s) sem o campo %s" % (n, nome, campo)

        for campo in CAMPOS_FERRAMENTA:
            if campo not in valores or vazio_ou_molde(valores[campo]):
                faltas.append(falta(campo))
        reversivel = valores.get("Reversível?", "").strip("`* ").lower()
        if "Reversível?" in valores and not vazio_ou_molde(valores["Reversível?"]) and reversivel not in ("sim", "não"):
            faltas.append("Ferramenta %d (%s) com Reversível? '%s' (esperado sim ou não)" % (n, nome, reversivel))
        if reversivel == "não":
            for campo in CAMPOS_IRREVERSIVEL:
                valor = valores.get(campo, "")
                if vazio_ou_molde(valor) or NAO_SE_APLICA.match(valor.strip()):
                    faltas.append("Ferramenta %d (%s) irreversível sem %s" % (n, nome, campo))
        if reversivel != "não":
            for campo in CAMPOS_IRREVERSIVEL:
                if CHAVE_MOLDE_FERRAMENTA.search(valores.get(campo, "")):
                    faltas.append("Ferramenta %d (%s) com %s sem preencher" % (n, nome, campo))
        argumentos = valores.get("Argumentos com efeito externo", "")
        if not vazio_ou_molde(argumentos) and not NENHUM.match(argumentos):
            itens = [x.strip() for x in argumentos.split(";") if x.strip()]
            if not itens:
                faltas.append(falta("Argumentos com efeito externo"))
            for item in itens:
                if not FORMA_ARGUMENTO.match(item):
                    faltas.append("Ferramenta %d (%s): argumento sem validação em código: %s" % (n, nome, item))
        usada = valores.get("Usada por", "")
        if not vazio_ou_molde(usada):
            refs = [x for x in (x.strip("`* .") for x in re.split(r"[,;\s]+", usada)) if x]
            if not refs:
                faltas.append(falta("Usada por"))
            for ref in refs:
                if not (ref.isdecimal() and int(ref) in numeros_prompt):
                    faltas.append("Ferramenta %d (%s): Usada por cita %s, que não é linha one-shot nem loop do "
                                  "inventário" % (n, nome, ref))
        # Outra linha do contrato com chaves de molde no valor.
        for campo, valor in valores.items():
            if campo and campo not in CAMPOS_FERRAMENTA + CAMPOS_IRREVERSIVEL and CHAVE_MOLDE_FERRAMENTA.search(valor):
                faltas.append("Ferramenta %d (%s) com %s sem preencher" % (n, nome, campo))
    return faltas


def lint_prompts(linhas: list) -> list:
    """Faltas do inventário de prompts: [] com a seção certa ou sem a seção."""
    inicio = next((i for i, ln in enumerate(linhas) if TITULO_PROMPTS.match(ln)), None)
    if inicio is None:
        for i, ln in enumerate(linhas):
            if TITULO_PROMPTS_QUASE.match(ln) and parece_inventario(linhas, i):
                return [FRASE_PROMPTS, "  o título '%s' tem palavras a mais e a seção traz um inventário de prompts: "
                        "use só '## LLM Prompts' para ela ser conferida" % ln.strip()]
        return []
    fim_secao = next((j for j in range(inicio + 1, len(linhas)) if linhas[j].startswith("## ")), len(linhas))
    corpo = linhas[inicio + 1:fim_secao]
    faltas = []
    i_inv = next((i for i, ln in enumerate(corpo) if ln.startswith("### Inventário")), None)
    if i_inv is None:
        faltas.append("falta o subtítulo ### Inventário")
        return [FRASE_PROMPTS] + ["  " + f for f in faltas]
    fim = next((j for j in range(i_inv + 1, len(corpo)) if corpo[j].startswith("### ")), len(corpo))
    # Só a 1ª tabela: linhas seguidas, a partir da primeira.
    tabela = []
    for ln in corpo[i_inv + 1:fim]:
        if ln.lstrip().startswith("|"):
            tabela.append(ln)
        elif tabela:
            break
    n_linhas = 0
    n_prompt = 0
    tipos_prompt = []
    ferramentas = {}
    numeros_prompt = set()
    if not tabela:
        faltas.append("o inventário não tem tabela")
    else:
        cabecalho = celulas(tabela[0])
        faltas += ["falta a coluna %s no inventário" % c for c in COLUNAS_PROMPT if c not in cabecalho]
        dados = [ln for ln in tabela[1:] if not re.fullmatch(r"[\s|:-]+", ln)]
        n_linhas = len(dados)
        n_prompt = n_linhas   # sem a coluna Tipo, toda linha é de prompt (contagem de antes da F23A1)
        if not dados:
            faltas.append("o inventário não tem nenhuma linha de prompt")
        if "Tipo" in cabecalho:
            coluna = cabecalho.index("Tipo")
            n_prompt = 0
            c_num = cabecalho.index("#") if "#" in cabecalho else None
            c_nome = cabecalho.index("Nome") if "Nome" in cabecalho else None
            for n, ln in enumerate(dados, 1):
                cels = celulas(ln)
                valor = cels[coluna].strip("`") if coluna < len(cels) else ""
                if any(CHAVE.search(c) for c in cels):
                    faltas.append("linha %d do inventário com o que está entre chaves sem preencher" % n)
                numero = n
                if c_num is not None and c_num < len(cels) and cels[c_num].strip().isdecimal():
                    numero = int(cels[c_num])
                nome = cels[c_nome].strip("`*") if c_nome is not None and c_nome < len(cels) else ""
                if valor == "ferramenta":
                    if c_nome is not None and VAZIO_OU_TRACO.match(nome):
                        faltas.append("linha %d do inventário (ferramenta) sem Nome" % n)
                    if numero in ferramentas or numero in numeros_prompt:
                        faltas.append("linha %d do inventário repete o # %d de outra linha" % (n, numero))
                    else:
                        ferramentas[numero] = nome
                    continue
                n_prompt += 1
                tipos_prompt.append(valor)
                if valor in ("one-shot", "loop"):
                    if numero in ferramentas:
                        faltas.append("linha %d do inventário repete o # %d de outra linha" % (n, numero))
                    numeros_prompt.add(numero)
                else:
                    faltas.append("linha %d do inventário com Tipo '%s' (esperado one-shot, loop ou ferramenta)"
                                  % (n, valor))
    blocos = [i for i, ln in enumerate(corpo) if BLOCO_PROMPT.match(ln)]
    for k, i in enumerate(blocos):
        fim_bloco = next((j for j in range(i + 1, len(corpo)) if corpo[j].startswith(("#### ", "### "))), len(corpo))
        trecho = corpo[i + 1:fim_bloco]
        titulo = corpo[i].lstrip("# ").split(":")[0]
        campos = CAMPOS_PROMPT + (CAMPOS_LOOP if k < len(tipos_prompt) and tipos_prompt[k] == "loop" else ())
        for campo in campos:
            achado = [celulas(ln) for ln in trecho
                      if ln.lstrip().startswith("|") and celulas(ln)[0].strip("*") == campo]
            if achado and len(achado[0]) >= 2 and CHAVE.search(achado[0][1]):
                faltas.append("%s com %s sem preencher" % (titulo, campo))
            elif not achado or len(achado[0]) < 2 or VAZIO_OU_TRACO.match(achado[0][1]):
                faltas.append("%s sem o campo %s" % (titulo, campo))
        # Qualquer outra linha do contrato com chaves no valor (também entre crases) é molde sem preencher.
        for ln in trecho:
            if not ln.lstrip().startswith("|"):
                continue
            cels = celulas(ln)
            nome = cels[0].strip("*") if cels else ""
            # Só o molde conta: `{"nota": 0}`, um JSON preenchido, é valor legítimo.
            if len(cels) >= 2 and nome not in campos and nome and CHAVE_MOLDE.search(cels[1]):
                faltas.append("%s com %s sem preencher" % (titulo, nome))
    if tabela and n_linhas and len(blocos) != n_prompt:
        faltas.append("são %d linha(s) no inventário e %d bloco(s) de contrato" % (n_prompt, len(blocos)))
    faltas += lint_ferramentas(corpo, ferramentas, numeros_prompt)
    return [FRASE_PROMPTS] + ["  " + f for f in faltas] if faltas else []


def lint_obrigatorio(linhas: list, caminho) -> list:
    """F88: as seções que a skill chama de obrigatórias, pela forma."""
    erros = []
    # O título com sufixo (`## Landmines aplicáveis — S2`, um DESIGN com várias fatias) também vale.
    landmines = None
    for i, ln in enumerate(linhas):
        if re.match(r"^## Landmines aplicáveis(\s*$|\s+[—–(-])", ln):
            fim = next((j for j in range(i + 1, len(linhas)) if linhas[j].startswith("## ")), len(linhas))
            landmines = (landmines or []) + linhas[i + 1:fim]
    if landmines is None:
        erros.append("falta a seção ## Landmines aplicáveis (a varredura do playbook, ou o texto '0 aplicáveis')")
    elif not tem_dados(landmines) and not any("0 aplicáveis" in ln for ln in landmines):
        erros.append("## Landmines aplicáveis sem nenhuma linha de tabela nem o texto '0 aplicáveis'")
    testes = secao(linhas, "Testing Strategy")
    if testes is None:
        erros.append("falta a seção ## Testing Strategy")
    elif not tem_dados(testes):
        erros.append("## Testing Strategy sem nenhuma linha de tabela")
    status = None
    for cab, dados in tabelas(secao(linhas, "Metadata") or []):
        for cels in dados:
            if cels and cels[0].strip("* ") == "Status" and len(cels) > 1:
                status = cels[1].strip("*` ")
                break
        if status is not None:
            break
    if status is None:
        erros.append("o ## Metadata não tem a linha Status (esperado 'Ready for Build')")
    elif not status.startswith("Ready for Build"):
        erros.append("Status do ## Metadata '%s' não começa por 'Ready for Build'" % status)
    if flag_efetivo(linhas, define_ao_lado(caminho)) == "true" and \
            not any(TITULO_PROMPTS.match(ln) for ln in linhas):
        erros.append("falta a seção ## LLM Prompts: o DEFINE ao lado tem LLM Prompts true (e o ## Revision History "
                     "não registra a virada 'LLM Prompts: true → false')")
    return erros


def carregar_simples():
    """O simples.py desta pasta (F78 s2): a regra do texto em palavras simples, a mesma do cartao.sh. Sem __pycache__."""
    alvo = Path(__file__).resolve().with_name("simples.py")
    modulo = {"__name__": "simples", "__file__": str(alvo)}
    exec(compile(alvo.read_text(encoding="utf-8"), str(alvo), "exec"), modulo)
    return modulo


def lint_simples(linhas: list, arquivos: dict) -> list:
    """F78 s2: a seção "## Tarefas em palavras simples", só quando existe (o DESIGN de antes dela não muda)."""
    if secao(linhas, TITULO_SIMPLES) is None:
        return []
    try:
        erros = carregar_simples()["conferir_tarefas"]("\n".join(linhas), set(arquivos))
    except (OSError, SyntaxError, UnicodeDecodeError, KeyError) as e:
        motivo = getattr(e, "strerror", None) or e.__class__.__name__
        return ["não consegui carregar sdd/bin/simples.py, que confere ## %s (%s)" % (TITULO_SIMPLES, motivo)]
    return ["## %s: %s" % (TITULO_SIMPLES, e) for e in erros or []]


def lint(texto: str, caminho=None) -> list:
    erros = []
    linhas = sem_cerca(texto).splitlines()
    prompts = lint_prompts(linhas)
    erros += prompts
    erros += lint_obrigatorio(linhas, caminho)

    decisoes = secao(linhas, "Key Decisions")
    if decisoes is None:
        erros.append("falta a seção ## Key Decisions")
    else:
        numeros = []
        for ln in decisoes:
            if ln.startswith("### "):
                m = DECISAO.match(ln)
                if m:
                    numeros.append(int(m.group(1)))
                else:
                    erros.append(f"título fora do padrão '### Decision N: <nome>': {ln.strip()}")
        if not numeros and not any(ln.startswith("### ") for ln in decisoes):
            erros.append("## Key Decisions sem nenhuma '### Decision N: <nome>'")
        if numeros and numeros != list(range(1, len(numeros) + 1)):
            erros.append(f"decisões fora de sequência: {numeros} (esperado 1..{len(numeros)})")

    manifest = secao(linhas, "File Manifest")
    if manifest is None:
        erros.append("falta a seção ## File Manifest")
    else:
        erros_manifest, deps, arquivos = manifest_como_o_drive(manifest)
        erros += erros_manifest
        total = TOTAL.search("\n".join(manifest))
        if not total:
            erros.append("## File Manifest sem a linha **Total Files:** N")
        elif deps and int(total.group(1)) != len(deps):
            erros.append(f"**Total Files:** {total.group(1)}, mas o manifest tem {len(deps)} linhas")
        for n, ds in sorted(deps.items()):
            for d in ds:
                if d == n:
                    erros.append(f"linha {n} do manifest depende de si mesma")
                elif d not in deps:
                    erros.append(f"linha {n} do manifest depende da linha {d}, que não existe")
        validas = {n: [d for d in ds if d in deps and d != n] for n, ds in deps.items()}
        c = ciclo(validas)
        if c is not None:
            erros.append(f"dependências do manifest formam ciclo (passa pela linha {c})")
        erros += lint_recuperacao_interfaces(linhas, arquivos, caminho)
        erros += lint_simples(linhas, arquivos)

    for n, ln in enumerate(CRASE.sub("", sem_cerca(texto)).splitlines(), 1):
        m = PLACEHOLDER.search(ln)
        if m:
            erros.append(f"linha {n}: placeholder do template sem preencher: {m.group(0)}")
    return erros


def aviso_seguranca(caminho: str, texto: str):
    """Frase do ⚠️ quando o DEFINE ao lado aplicou itens de segurança e o DESIGN não tem a seção; senão None."""
    nome = Path(caminho).name
    if not nome.startswith("DESIGN_"):
        return None
    try:
        define = Path(caminho).with_name("DEFINE_" + nome[len("DESIGN_"):]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    linha = re.search(r"^\|\s*\*\*Segurança\*\*\s*\|([^|\n]*)\|", define, re.M)
    aplicados = re.search(r"(\d+)\s+aplicad", linha.group(1)) if linha else None
    if not aplicados or int(aplicados.group(1)) == 0:
        return None
    corpo = secao(sem_cerca(texto).splitlines(), "Segurança")
    if corpo and any(ln.strip() and not ln.lstrip().startswith(">") and ln.strip() != "---" for ln in corpo):
        return None
    return ("o DEFINE tem %s item(ns) de segurança aplicado(s) e este DESIGN não tem a seção ## Segurança com o "
            "\"como evitar\" de cada um (molde: sdd/templates/DESIGN_TEMPLATE.md); não reprova" % aplicados.group(1))


def ats_citados(texto: str) -> set:
    """Os AT-NNN do texto, com as faixas ('AT-001 a AT-010', 'até', '…', '–', '..') expandidas."""
    citados = {int(m.group(1)) for m in AT_ID.finditer(texto)}
    for m in AT_FAIXA.finditer(texto):
        a, b = int(m.group(1)), int(m.group(2))
        if a <= b:
            citados.update(range(a, b + 1))
    return citados


def avisos(caminho, texto: str) -> list:
    """F88: as frases de aviso (não mudam o exit): AT não citado, campo de ADR faltando, documento longo."""
    saida = []
    linhas = sem_cerca(texto).splitlines()
    define = define_ao_lado(caminho)
    if define:
        ids = []
        for _, dados in tabelas(secao(define.splitlines(), "Acceptance Tests") or []):
            for cels in dados:
                m = re.fullmatch(r"\**AT-(\d{3})\**", cels[0]) if cels else None
                if m:
                    ids.append(int(m.group(1)))
        citados = ats_citados(texto)
        faltam = ["AT-%03d" % n for n in ids if n not in citados]
        if faltam:
            saida.append("o DESIGN não cita %s do DEFINE (decisão, arquivo ou teste que cubra cada um); não reprova"
                         % ", ".join(faltam))
    decisoes = secao(linhas, "Key Decisions") or []
    for i, ln in enumerate(decisoes):
        m = DECISAO.match(ln)
        if not m:
            continue
        fim = next((j for j in range(i + 1, len(decisoes)) if decisoes[j].startswith(("### ", "## "))), len(decisoes))
        bloco = decisoes[i + 1:fim]
        faltam = []
        for campo in CAMPOS_ADR:
            rotulo = "**%s:**" % campo
            achou = False
            for k, x in enumerate(bloco):
                if x.lstrip().startswith(rotulo):
                    resto = x.lstrip()[len(rotulo):].strip()
                    if not resto:
                        seguinte = next((y for y in bloco[k + 1:] if y.strip()), "")
                        resto = "" if seguinte.lstrip().startswith("**") else seguinte.strip()
                    achou = bool(resto)
                    break
            if not achou:
                faltam.append(rotulo)
        if faltam:
            saida.append("Decision %s sem %s com conteúdo (campos do ADR); não reprova" % (m.group(1), ", ".join(faltam)))
    if secao(linhas, "File Manifest") is not None and secao(linhas, TITULO_SIMPLES) is None:
        saida.append("sem a seção ## %s, o cartão de retomada mostra o propósito técnico de cada tarefa; não reprova"
                     % TITULO_SIMPLES)
    n = len(texto.splitlines())
    if n > TETO_LINHAS:
        saida.append("o DESIGN tem %d linhas (acima de %d): cite sdd/patterns/ ou arquivo:linha em vez de colar "
                     "código; não reprova" % (n, TETO_LINHAS))
    return saida


def main(argv: list) -> int:
    if len(argv) != 2 or not Path(argv[1]).is_file():
        print("uso: design-lint.py <DESIGN.md>", file=sys.stderr)
        return 64
    try:
        texto = Path(argv[1]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print(f"🛑 {argv[1]}: não consegui ler: {e}", file=sys.stderr)
        print("RESULTADO: VERMELHO", file=sys.stderr)
        print("→ confira a permissão e a codificação (UTF-8) do arquivo e rode de novo", file=sys.stderr)
        return 1
    erros = lint(texto, argv[1])
    aviso = aviso_seguranca(argv[1], texto)
    if aviso:
        print(f"⚠️ {argv[1]}: {aviso}")
    for frase in avisos(argv[1], texto):
        print(f"⚠️ {argv[1]}: {frase}")
    sys.stdout.flush()   # o aviso sai antes do 🛑 também num pipe, onde o stdout só sairia no fim
    for e in erros:
        print(f"🛑 {argv[1]}: {e}", file=sys.stderr)
    if erros:
        print("RESULTADO: VERMELHO", file=sys.stderr)
        if FRASE_PROMPTS in erros:
            outros = [e for e in erros if e != FRASE_PROMPTS and not e.startswith("  ")]
            print("→ copie as colunas e os campos de sdd/templates/fragments/LLM_PROMPTS_DESIGN.md"
                  + ("; corrija também os outros pontos acima" if outros else ""), file=sys.stderr)
        else:
            print("→ corrija o DESIGN nos pontos acima (molde: sdd/templates/DESIGN_TEMPLATE.md) e rode de novo",
                  file=sys.stderr)
        return 1
    print(f"✅ {argv[1]}: DESIGN válido")
    return 0


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe (o Git Bash do aluno) é cp1252 e o print troca \n por \r\n: o ✅ e o "ç"
    # quebrariam o script, e o bash que captura a saída veria um \r a mais. Saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv))
