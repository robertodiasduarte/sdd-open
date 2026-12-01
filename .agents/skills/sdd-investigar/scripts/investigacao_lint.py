#!/usr/bin/env python3
"""investigacao_lint.py — lint e validade do documento da investigação da frente (sdd/features/INVESTIGACAO_{F}.md).

Uso:
  investigacao_lint.py <INVESTIGACAO_F.md>                                   lint
  investigacao_lint.py --validade [--ref HEAD] [--hoje AAAA-MM-DD] <arquivo>  o que venceu

Lint: cabeçalho (Conferido em, Commit, Pergunta de partida), "O que descobrimos" e as 7 seções, a 4 com a linha
`Varredura: <termos buscados>`; toda linha de tabela
das seções 1 a 7 é uma afirmação `| I-nn | <classe> | <afirmação> | <evidência> |` com a evidência que a classe exige;
consulta só de leitura; nenhum CPF, CNPJ, e-mail, telefone ou segredo. Avisos (não reprovam): `informado` que sustenta
decisão da seção 7 sem conferência; `EXPLAIN ANALYZE` (executa a consulta).
Validade: `codigo` vence quando um arquivo citado mudou entre o Commit do cabeçalho e --ref; `dados` vence com mais de
`investigacao.validade_dados_dias` dias (sdd/config.yaml; padrão 7). As outras classes não vencem.

Saída: uma linha por FALHA, AVISO ou VENCIDA, depois `RESULTADO:` e `→`. Nunca mostra o valor de um dado pessoal ou
segredo, só a linha e o tipo.
Exit: 0 ok (lint) / válido (validade) · 1 vencido (só --validade) · 2 reprovado, commit ou caminho desconhecido ·
64 uso. Python >= 3.9, biblioteca padrão; a validade usa o git.
"""
from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

CLASSES = ("codigo", "dados", "documentado", "informado", "inferido", "nao_verificado")
CLASSES_QUE_CONFEREM = ("codigo", "dados", "documentado")
SECOES = {
    1: "Como funciona hoje",
    2: "Quantos casos reais",
    3: "Todas as variantes",
    4: "Todos os caminhos",
    5: "O que já existe parecido",
    6: "Dados faltantes ou sujos",
    7: "Decisões, perguntas abertas e fora do escopo",
}
# a palavra que o título da seção precisa ter, sem acento e em minúsculas (o número sozinho não basta)
CHAVE_DA_SECAO = {1: "como funciona", 2: "quantos casos", 3: "variantes", 4: "caminhos", 5: "parecido",
                  6: "faltantes", 7: "decis"}
PRAZO_DADOS_PADRAO = 7
ESCRITA = ("INSERT", "UPDATE", "DELETE", "MERGE", "CREATE", "ALTER", "DROP", "TRUNCATE",
           "GRANT", "REVOKE", "BEGIN", "COMMIT", "CALL", "COPY")
MARCAS_SQL = ("sql", "postgres", "postgresql", "psql")

RE_DATA = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
RE_ID = re.compile(r"^I-\d+$")
RE_REF_ID = re.compile(r"\bI-\d+\b")
RE_Q = re.compile(r"\bQ-\d+\b")
_SEG = r"[\w.@+()\[\]{}-]"   # segmento de caminho: também app/[slug], app/(auth), src/routes/+page, @scope
RE_CAMINHO_LINHA = re.compile(r"(?<!" + _SEG + r")((?:" + _SEG + r"+/)*" + _SEG + r"*[A-Za-z_]" + _SEG + r"*):(\d+)\b")
RE_CAMINHO_CRASE = re.compile(r"`([^`\n]+?):(\d+)`")   # caminho com espaço vai entre crases
RE_CONFERE = re.compile(r"\bconfere\s+(I-\d+(?:\s*,\s*I-\d+)*)", re.I)
RE_CERCA = re.compile(r"^\s*(```+|~~~+)\s*([^\s`]*)")
RE_COMENTARIO_HTML = re.compile(r"^\s*<!--.*?-->\s*", re.S)
TOKEN_SQL = re.compile(r"\$(\w*)\$.*?\$\1\$|\"(?:[^\"]|\"\")*\"|'(?:[^']|'')*'|--[^\n]*|/\*.*?\*/", re.S)
RE_ABRE_CHAMADA = re.compile(r"(?:\s|--[^\n]*|/\*.*?\*/)*\(", re.S)   # o "(" de uma chamada, depois de espaço ou comentário
INICIO_LEITURA = ("SELECT", "WITH", "EXPLAIN", "SHOW", "VALUES", "TABLE", "(")
RE_FUNCAO_QUE_GRAVA = re.compile(r"\b(NEXTVAL|SETVAL|PG_TERMINATE_BACKEND|PG_CANCEL_BACKEND|PG_RELOAD_CONF|SET_CONFIG|"
                                 r"DBLINK_EXEC|LO_[A-Z_]+)\s*\(")
RE_EXPLAIN_ANALYZE = re.compile(r"\bEXPLAIN\b[^;]*?\bANALYZE\b")

RE_CPF = re.compile(r"(?<![\d.\w])(\d{3}\.?\d{3}\.?\d{3}-?\d{2})(?![\d\w])")
RE_CNPJ = re.compile(r"(?<![\d.\w])(\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2})(?![\d\w])")
RE_TELEFONE = re.compile(r"(?<![\w-])(?:\+?55[\s-]?)?\(?(\d{2})\)?[\s-]?(\d(?:[\s-]?\d){7,8})(?![\w-])")
RE_EMAIL_ANTES = re.compile(r"[A-Za-z0-9._%+-]{1,64}$")
RE_EMAIL_DEPOIS = re.compile(r"^[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63}){0,8}\.[A-Za-z]{2,24}")
DOMINIOS_DE_EXEMPLO = ("example.com", "example.org", "example.net")
JANELA_EMAIL = 64
RE_CAMINHO_DE_REMOTO = re.compile(r"[^\s:@]*(?:/|\.git\b)")   # o caminho de um remoto ssh tem / ou .git
LIMITE_VALOR_NA_MENSAGEM = 40   # caracteres de uma célula repetidos numa mensagem de erro
SEGREDOS = (
    ("string de conexão com senha", re.compile(r"[a-z][a-z0-9+.-]{1,20}://[^:\s/@]{1,64}:[^@\s]{1,128}@", re.I)),
    ("Bearer", re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{16,}")),
    ("chave sk-", re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}")),
    ("token do GitHub", re.compile(r"\bghp_[A-Za-z0-9]{36}\b")),
    ("token do GitHub", re.compile(r"\bgithub_pat_\w{20,}")),
    ("chave da AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token do Slack", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("JWT", re.compile(r"\beyJ[\w-]{8,}\.[\w-]{8,}\.[\w-]{8,}")),
    ("chave do Stripe", re.compile(r"(?<![A-Za-z0-9])[sr]k_(?:live|test)_[A-Za-z0-9]{16,}")),
    ("senha em string de conexão", re.compile(r"\bpassword\s*=\s*[^\s'\";]{4,}", re.I)),
)


class Documento:
    """O documento lido uma vez: cabeçalho, seções, afirmações e consultas."""

    def __init__(self, texto: str) -> None:
        self.texto = RE_COMENTARIO_HTML.sub("", texto, count=1)
        self.linhas = self.texto.splitlines()
        self.cabecalho: list[str] = []
        self.titulos: list[str] = []
        self.secao_da_linha: list[object] = []
        self.afirmacoes: list[dict] = []
        self.consultas: dict[str, list[str]] = {}
        self.blocos_sql: list[tuple[int, str, bool]] = []
        self._ler()

    def _ler(self) -> None:
        secao: object = "cabecalho"
        cerca = ""
        q_atual = ""
        bloco: list[str] = []
        bloco_inicio = 0
        bloco_conta = False
        for n, linha in enumerate(self.linhas, start=1):
            m = RE_CERCA.match(linha)
            if cerca:
                if m and m.group(1)[0] == cerca[0] and len(m.group(1)) >= len(cerca) and not m.group(2):
                    if bloco_conta:
                        sql = "\n".join(bloco)
                        self.blocos_sql.append((bloco_inicio, sql, secao == "consultas"))
                        if secao == "consultas" and q_atual:
                            self.consultas.setdefault(q_atual, []).append(sql)
                    cerca, bloco = "", []
                else:
                    bloco.append(linha)
                self.secao_da_linha.append(secao)
                continue
            if m:
                cerca, bloco, bloco_inicio = m.group(1), [], n
                bloco_conta = secao == "consultas" or m.group(2).lower() in MARCAS_SQL
                self.secao_da_linha.append(secao)
                continue
            if linha.startswith("## "):
                titulo = linha[3:].strip()
                self.titulos.append(titulo)
                num = re.match(r"(\d)\.\s", titulo)
                if num:
                    secao = int(num.group(1))
                elif titulo.lower().startswith("consultas"):
                    secao = "consultas"
                else:
                    secao = titulo
            elif linha.startswith("### ") and secao == "consultas":
                q = RE_Q.search(linha)
                q_atual = q.group(0) if q else ""
            elif secao == "cabecalho":
                self.cabecalho.append(linha)
            self.secao_da_linha.append(secao)
        if cerca and bloco_conta:  # cerca sem fechamento: o resto do arquivo é a consulta, e é conferido
            self.blocos_sql.append((bloco_inicio, "\n".join(bloco), secao == "consultas"))
        self._ler_afirmacoes()

    def _ler_afirmacoes(self) -> None:
        for i, linha in enumerate(self.linhas):
            secao = self.secao_da_linha[i]
            if not isinstance(secao, int) or not linha.lstrip().startswith("|"):
                continue
            if eh_separador(linha):
                continue
            seguinte = self.linhas[i + 1] if i + 1 < len(self.linhas) else ""
            if eh_separador(seguinte):
                continue  # cabeçalho da tabela
            celulas = celulas_da_linha(linha) + ["", "", "", ""]
            self.afirmacoes.append({"linha": i + 1, "secao": secao, "id": celulas[0], "classe": celulas[1],
                                    "afirmacao": celulas[2], "evidencia": celulas[3],
                                    "celulas": len(celulas_da_linha(linha))})


def sem_acento(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn").lower()


def celulas_da_linha(linha: str) -> list[str]:
    corpo = linha.strip()
    if corpo.startswith("|"):
        corpo = corpo[1:]
    if corpo.endswith("|") and not corpo.endswith("\\|"):
        corpo = corpo[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", corpo)]


def eh_separador(linha: str) -> bool:
    return bool(re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", linha))


def limpa_sql(sql: str) -> str:
    # uma passada, da esquerda para a direita: literal vira '', comentário some sem espaço (DEL/**/ETE -> DELETE);
    # identificador entre aspas duplas seguido de "(" é chamada de função e volta sem aspas ("nextval"( -> NEXTVAL(),
    # para a lista de funções que gravam enxergá-lo; fora disso vira '', como nome de coluna ou tabela
    def troca(m: re.Match) -> str:
        token = m.group(0)
        if token[0] == '"' and RE_ABRE_CHAMADA.match(sql, m.end()):
            return token[1:-1].replace('""', '"')
        return "''" if token[0] in "'\"$" else ""
    return TOKEN_SQL.sub(troca, sql).upper()


def escrita_em(sql: str) -> list[str]:
    """O que grava, ou o que não é sabidamente leitura: lista de proibidas e lista do que pode, juntas."""
    limpo = limpa_sql(sql)
    achados = [p for p in ESCRITA if re.search(r"\b" + p + r"\b", limpo)]
    for comando in limpo.split(";"):
        comando = comando.strip()
        if comando and not comando.startswith(INICIO_LEITURA):
            achados.append(comando.split()[0][:20])
    if re.search(r"\bINTO\b", limpo):
        achados.append("INTO")
    achados += [m.group(1) for m in RE_FUNCAO_QUE_GRAVA.finditer(limpo)]
    if "\\" in limpo:
        achados.append("comando do psql (\\)")
    return sorted(set(achados))


def cpf_valido(d: str) -> bool:
    if len(d) != 11 or d == d[0] * 11:
        return False
    for n in (9, 10):
        s = sum(int(d[i]) * (n + 1 - i) for i in range(n))
        if (s * 10 % 11) % 10 != int(d[n]):
            return False
    return True


def cnpj_valido(d: str) -> bool:
    if len(d) != 14 or d == d[0] * 14:
        return False
    pesos = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)
    for tam in (12, 13):
        resto = sum(int(d[i]) * pesos[i + 13 - tam] for i in range(tam)) % 11
        if (0 if resto < 2 else 11 - resto) != int(d[tam]):
            return False
    return True


def tem_email(linha: str) -> bool:
    """Só olha a vizinhança de cada @, com teto (LM-046): linha longa não fica quadrática."""
    i = linha.find("@")
    while i != -1:
        antes = RE_EMAIL_ANTES.search(linha[max(0, i - JANELA_EMAIL):i])
        depois = RE_EMAIL_DEPOIS.match(linha[i + 1:i + 1 + 600])
        fim = i + 1 + (depois.end() if depois else 0)
        remoto_ssh = linha[fim:fim + 1] == ":" and bool(RE_CAMINHO_DE_REMOTO.match(linha, fim + 1))   # git@host:org/repo
        if antes and depois and not remoto_ssh and depois.group(0).lower() not in DOMINIOS_DE_EXEMPLO:
            return True
        i = linha.find("@", i + 1)
    return False


def tem_telefone(linha: str) -> bool:
    """DDD de 11 a 99 e o número local: 9 dígitos começando por 9 (celular) ou 8 começando por 2 a 5 (fixo)."""
    for m in RE_TELEFONE.finditer(linha):
        local = re.sub(r"\D", "", m.group(2))
        if 11 <= int(m.group(1)) <= 99 and ((len(local) == 9 and local[0] == "9") or
                                             (len(local) == 8 and local[0] in "2345")):
            return True
    return False


def valor_para_mensagem(celula: str) -> str:
    """O valor de uma célula para repetir numa mensagem: entre aspas e curto, ou omitido quando parece dado pessoal ou
    segredo (a linha ainda reprova pela varredura de dados_sensiveis, que só diz o tipo)."""
    sensiveis = dados_sensiveis(celula)
    if sensiveis:
        return "um valor omitido (parece %s)" % sensiveis[0][1]
    return "'%s'" % celula[:LIMITE_VALOR_NA_MENSAGEM]


def dados_sensiveis(linha: str) -> list[tuple[str, str]]:
    achados = []
    for m in RE_CPF.finditer(linha):
        if cpf_valido(re.sub(r"\D", "", m.group(1))):
            achados.append(("dado-pessoal", "CPF"))
    for m in RE_CNPJ.finditer(linha):
        if cnpj_valido(re.sub(r"\D", "", m.group(1))):
            achados.append(("dado-pessoal", "CNPJ"))
    if "@" in linha and tem_email(linha):
        achados.append(("dado-pessoal", "e-mail"))
    if tem_telefone(linha):
        achados.append(("dado-pessoal", "telefone"))
    for nome, rx in SEGREDOS:
        if rx.search(linha):
            achados.append(("segredo", nome))
    return achados


def caminhos_de(evidencia: str) -> list[str]:
    """caminho:linha da evidência: entre crases (pode ter espaço) ou solto; precisa de '/' ou '.' (localhost:5432 não é)."""
    achados = [m.group(1).strip() for m in RE_CAMINHO_CRASE.finditer(evidencia)]
    for m in RE_CAMINHO_LINHA.finditer(RE_CAMINHO_CRASE.sub(" ", evidencia)):
        p = m.group(1)
        while p.startswith("(") and ")" not in p:
            p = p[1:]
        achados.append(p)
    return [p for p in achados if ("/" in p or "." in p) and not RE_DATA.fullmatch(p)]


def data_valida(texto: str) -> bool:
    try:
        datetime.date.fromisoformat(texto)
        return True
    except ValueError:
        return False


def evidencia_ok(a: dict, ids: set, consultas: dict) -> str:
    """Vazio se a evidência casa com a classe; senão, o que falta."""
    ev = a["evidencia"]
    classe = a["classe"]
    if classe == "codigo":
        return "" if caminhos_de(ev) else "codigo pede caminho:linha"
    for d in RE_DATA.findall(ev):
        if not data_valida(d):
            return "data impossível: %s" % d
    if classe == "dados":
        q = RE_Q.search(ev)
        if not (q and RE_DATA.search(ev) and re.search(r"rodada por\s+\S", ev, re.I)):
            return "dados pede 'Q-nn · AAAA-MM-DD · rodada por <quem>'"
        if q.group(0) not in consultas:
            return "a consulta %s não está em ## Consultas (### %s com um bloco cercado)" % (q.group(0), q.group(0))
        return ""
    if classe == "documentado":
        return "" if re.search(r"§\s*\S", ev) else "documentado pede '<documento> §<seção>'"
    if classe == "informado":
        return "" if re.search(r"\S.*,\s*\d{4}-\d{2}-\d{2}", ev) else "informado pede '<quem>, AAAA-MM-DD'"
    if classe == "inferido":
        refs = RE_REF_ID.findall(ev)
        if not re.match(r"^\s*de\s+I-\d+", ev) or not refs:
            return "inferido pede 'de I-nn[, I-nn]'"
        faltam = [r for r in refs if r not in ids]
        return ("inferido cita ID que não existe: " + ", ".join(faltam)) if faltam else ""
    return "" if re.search(r"falta:\s*\S", ev, re.I) else "nao_verificado pede 'falta: <o que faltou>'"


def checar(doc: Documento) -> tuple[list[str], list[str]]:
    falhas: list[str] = []
    avisos: list[str] = []
    cab = "\n".join(doc.cabecalho)
    for campo, rx in (("Conferido em", r"Conferido em:\**\s*\**\s*\d{4}-\d{2}-\d{2}"),
                      ("Commit", r"Commit:\**\s*\**\s*`?[0-9a-f]{7,40}\b"),
                      ("Pergunta de partida", r"Pergunta de partida:\**\s*\**\s*\S")):
        if not re.search(rx, cab):
            falhas.append("cabecalho-ausente: falta a linha '%s:' antes da 1ª seção" % campo)
    if not any(t.lower().startswith("o que descobrimos") for t in doc.titulos):
        falhas.append("secao-ausente: ## O que descobrimos")
    numeros = {int(m.group(1)) for t in doc.titulos for m in [re.match(r"(\d)\.\s", t)]
               if m and CHAVE_DA_SECAO.get(int(m.group(1)), "") in sem_acento(t)}
    for n, nome in SECOES.items():
        if n not in numeros:
            falhas.append("secao-ausente: ## %d. %s" % (n, nome))

    varredura = [l for i, l in enumerate(doc.linhas) if doc.secao_da_linha[i] == 4
                 and re.match(r"^\s*\**Varredura:\**\s*\S", l)]
    if 4 in numeros and not varredura:
        falhas.append("varredura-ausente: a seção 4 precisa da linha 'Varredura: <termos buscados>' (cada coluna, tabela "
                      "ou chave que a mudança toca, buscada em todo o repositório)")

    ids: set = set()
    for a in doc.afirmacoes:
        if not RE_ID.match(a["id"]):
            falhas.append("sem-id: linha %d (a 1ª célula tem de ser I-nn)" % a["linha"])
            continue
        if a["id"] in ids:
            falhas.append("id-repetido: %s (linha %d)" % (a["id"], a["linha"]))
        ids.add(a["id"])
    for a in doc.afirmacoes:
        if not RE_ID.match(a["id"]):
            continue
        if a["celulas"] < 4:
            falhas.append("afirmacao-incompleta: %s (linha %d) tem %d célula(s); são 4: | I-nn | classe | afirmação | "
                          "evidência |" % (a["id"], a["linha"], a["celulas"]))
            continue
        if a["classe"] not in CLASSES:
            falhas.append("classe-invalida: %s (linha %d) tem %s; use uma de: %s"
                          % (a["id"], a["linha"], valor_para_mensagem(a["classe"]), ", ".join(CLASSES)))
            continue
        motivo = evidencia_ok(a, ids, doc.consultas)
        if motivo:
            falhas.append("evidencia: %s (linha %d): %s" % (a["id"], a["linha"], motivo))

    for inicio, sql, em_consultas in doc.blocos_sql:
        palavras = escrita_em(sql)
        if palavras and not em_consultas:
            avisos.append("trecho-sql: o bloco da linha %d tem %s; se é código citado, tudo bem; se é consulta, vai em "
                          "## Consultas, e só leitura" % (inicio, ", ".join(palavras)))
        elif palavras:
            falhas.append("escrita: consulta da linha %d tem %s; a investigação só lê" % (inicio, ", ".join(palavras)))
        elif RE_EXPLAIN_ANALYZE.search(limpa_sql(sql)):
            avisos.append("explain-analyze: consulta da linha %d executa a consulta; rode com cuidado" % inicio)

    for n, linha in enumerate(doc.linhas, start=1):
        for classe, tipo in dados_sensiveis(linha):
            falhas.append("%s: linha %d tem %s; no documento entram só contagens" % (classe, n, tipo))

    conferidos = set()
    for a in doc.afirmacoes:
        if a["classe"] in CLASSES_QUE_CONFEREM:
            for m in RE_CONFERE.finditer(a["evidencia"]):
                conferidos.update(RE_REF_ID.findall(m.group(1)))
    texto_7 = "\n".join(l for i, l in enumerate(doc.linhas) if doc.secao_da_linha[i] == 7)
    citados_7 = set(RE_REF_ID.findall(texto_7))
    for a in doc.afirmacoes:
        if a["classe"] == "informado" and a["id"] in citados_7 and a["id"] not in conferidos:
            avisos.append("informado-sem-conferencia: %s sustenta a seção 7 e ninguém conferiu "
                          "(uma afirmação codigo, dados ou documentado com 'confere %s')" % (a["id"], a["id"]))
    return falhas, avisos


def git(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, encoding="utf-8", errors="replace")


def prazo_dados(raiz: Path) -> int:
    cfg = raiz / "sdd/config.yaml"
    if not cfg.is_file():
        return PRAZO_DADOS_PADRAO
    secao = ""
    with cfg.open(encoding="utf-8", errors="replace") as f:
        for linha in f:
            if re.match(r"^[^\s#][^:]*:", linha):
                secao = linha.split(":", 1)[0].strip()
            elif secao == "investigacao":
                m = re.match(r"^\s+validade_dados_dias:\s*(\d+)", linha)
                if m:
                    return int(m.group(1))
    return PRAZO_DADOS_PADRAO


def validade(doc: Documento, arquivo: Path, ref: str, hoje: datetime.date) -> tuple[int, list[str]]:
    cwd = arquivo.resolve().parent
    topo = git(cwd, "rev-parse", "--show-toplevel")
    if topo.returncode != 0:
        return 2, ["FALHA validade: o arquivo não está num repositório git"]
    raiz = Path(topo.stdout.strip())
    m = re.search(r"Commit:\**\s*\**\s*`?([0-9a-f]{7,40})\b", "\n".join(doc.cabecalho))
    commit = m.group(1) if m else ""
    if not commit or git(raiz, "rev-parse", "--verify", "-q", commit + "^{commit}").returncode != 0:
        return 2, ["FALHA validade: commit desconhecido: %s" % (commit or "(sem Commit no cabeçalho)")]
    if git(raiz, "rev-parse", "--verify", "-q", ref + "^{commit}").returncode != 0:
        return 2, ["FALHA validade: referência desconhecida: %s (confira o --ref)" % ref]
    linhas: list[str] = []
    for a in doc.afirmacoes:
        if a["classe"] != "codigo":
            continue
        for caminho in caminhos_de(a["evidencia"]):
            if git(raiz, "cat-file", "-e", "%s:%s" % (commit, caminho)).returncode != 0:
                return 2, ["FALHA validade: caminho desconhecido: %s (%s) não existe em %s" % (caminho, a["id"], commit)]
            diff = git(raiz, "diff", "--name-only", "--no-renames", commit, ref, "--", caminho)
            if diff.returncode != 0:
                return 2, ["FALHA validade: git diff %s %s falhou para %s (%s)" % (commit, ref, caminho, a["id"])]
            vencida = bool(diff.stdout.strip())
            if vencida:
                linhas.append("VENCIDA %s (codigo: %s mudou desde %s)" % (a["id"], caminho, commit))
                break
    prazo = prazo_dados(raiz)
    for a in doc.afirmacoes:
        if a["classe"] != "dados":
            continue
        d = RE_DATA.search(a["evidencia"])
        if not d:
            continue
        if not data_valida(d.group(1)):
            return 2, ["FALHA validade: data impossível em %s: %s" % (a["id"], d.group(1))]
        idade = (hoje - datetime.date.fromisoformat(d.group(1))).days
        if idade > prazo:
            linhas.append("VENCIDA %s (dados: %d dias; o prazo é %d)" % (a["id"], idade, prazo))
    return (1 if linhas else 0), linhas


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(add_help=True, description="lint e validade do INVESTIGACAO_{F}.md")
    p.add_argument("arquivo")
    p.add_argument("--validade", action="store_true")
    p.add_argument("--ref", default="HEAD")
    p.add_argument("--hoje", default="")
    try:
        a = p.parse_args(argv)
    except SystemExit as e:
        return 0 if e.code == 0 else 64
    arquivo = Path(a.arquivo)
    if not arquivo.is_file():
        print("🛑 investigacao-lint: arquivo não encontrado: %s" % a.arquivo, file=sys.stderr)
        print("RESULTADO: ERRO DE USO\n→ passe o caminho do INVESTIGACAO_{F}.md.")
        return 64
    try:
        hoje = datetime.date.fromisoformat(a.hoje) if a.hoje else datetime.date.today()
    except ValueError:
        print("🛑 investigacao-lint: --hoje tem de ser AAAA-MM-DD", file=sys.stderr)
        print("RESULTADO: ERRO DE USO\n→ corrija a data e rode de novo.")
        return 64
    doc = Documento(arquivo.read_text(encoding="utf-8", errors="replace"))
    falhas, avisos = checar(doc)
    for f in falhas:
        print("FALHA " + f)
    for w in avisos:
        print("AVISO " + w)
    if falhas:
        print("RESULTADO: REPROVADO (%d falha(s))\n→ corrija cada linha acima e rode de novo." % len(falhas))
        return 2
    if not a.validade:
        print("RESULTADO: OK%s\n→ o documento pode ser lido pelo Brainstorm e pelo Define."
              % (" (%d aviso(s))" % len(avisos) if avisos else ""))
        return 0
    rc, linhas = validade(doc, arquivo, a.ref, hoje)
    for linha in linhas:
        print(linha)
    if rc == 2:
        print("RESULTADO: NAO DECIDIDO\n→ corrija o cabeçalho ou o caminho citado; nada foi dado como válido.")
    elif rc == 1:
        print("RESULTADO: VENCIDO (%d afirmação(ões))\n→ refaça só as vencidas com a skill sdd-investigar e rode de novo."
              % len(linhas))
    else:
        print("RESULTADO: VALIDO\n→ nada venceu; siga.")
    return rc


if __name__ == "__main__":
    # LM-015: saída em UTF-8 e "\n" também no console do Windows
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
