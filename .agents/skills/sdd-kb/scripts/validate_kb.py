#!/usr/bin/env python3
"""Structural and size lint for a knowledge-base domain folder.

Usage: python3 .agents/skills/sdd-kb/scripts/validate_kb.py <kb-domain-dir> [index-file] [--strict]

Checks the minimum viable KB (index + quick-reference + >=1 concept + >=1 pattern),
the per-type line limits, leftover template placeholders, and registration in the index.
Braces inside code (fenced blocks or `inline`) are examples — JSON, sets, template
expressions — and only an unmistakable {{UPPER_CASE}} token counts there.

Profile: `perfil: normativo | geral` in the domain's block of the index (absent = geral).
A `normativo` domain also needs a data-base, a "Conflitos entre fontes" section, the
"não é aconselhamento" notice, fontes/CATALOGO.md, at least one rules/*.md with vigência and
a catalogued source, a RULE_MAP.md generated from rules/, and — when present — tables by
vigência and test cases inside a rule's vigência. --strict also fails a normative KB still
marked PENDENTE DE REVISÃO and a rule whose `implementacao` has no `teste`, or whose `teste` file (the part
before the first ":") is missing from the project root — the folder above sdd/kb/ (run it before software
consumes the KB).

Interpretive acts (sdd-kb 2.4.0): a decisao-judicial or decisao-administrativa in the catalog needs a record,
fontes/fichas/<id>.md (whom it binds, whether it still stands); a solucao-de-consulta without one is a WARN. The record
caps the status of the rules whose `fonte` is the act: `confirmado` only when it binds the administration and stands.
`apoio: [ids]` in a rule lists the sources that support it; support never raises or lowers the status.
A formatted CPF or CNPJ in a record fails; 11 digits in a row that may be a CPF are only a WARN (sdd-kb 2.6.0).

Maintenance (both profiles, sdd-kb 2.3.0): every relative markdown link outside code and outside fontes/ must
resolve; every .md under concepts/, patterns/ and reference/ must be reachable by links from index.md (rules/ and
fontes/ stay out); log.md, when present, has entries `## [AAAA-MM-DD] <criar|adotar|ingerir|arquivar|revisar|lint> |
<title>` with dates that never go back (absent = WARN); items under "## Alterado desde a última revisão" are a WARN
(--strict fails a normative KB); no revisar/lint for more than 90 days (normativo) or 180 (geral) is a WARN, never a
FAIL. SDD_KB_HOJE=AAAA-MM-DD replaces today's date in the age checks (for reproducible tests).

Exit codes: 0 pass, 2 fail, 64 usage error. WARN lines never change the exit code.
"""
import datetime as _dt
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ inside the skill: init and sync copy the whole folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_normativo as kn  # noqa: E402  (same folder; stdlib only)

LIMITS = {"quick_reference": 100, "concept": 150, "pattern": 200}

PLACEHOLDER = re.compile(r"\{\{[^}]*\}\}|\{[A-Z][A-Z0-9_]{2,}\}|\{[^{}\n]*\s[^{}\n]*\}")
# Inside code (fenced block or `inline`), braces are examples: JSON, sets, template expressions.
# There only an unmistakable template token counts — {{UPPER_CASE}}.
CODE_PLACEHOLDER = re.compile(r"\{\{[A-Z][A-Z0-9_]*\}\}")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+)(?:(?!\1).)+?\1")


def fail(msg):
    print(f"FAIL: {msg}")
    return False


def warn(msg):
    print(f"WARN: {msg}")


def count_lines(path):
    return len(path.read_text(encoding="utf-8").splitlines())


def check_placeholders(path, ok):
    fence = None
    for num, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = FENCE.match(line)
        if fence is None and m:
            fence = m.group(1)[0] * 3
            continue
        if fence is not None:
            if line.strip().startswith(fence):
                fence = None
                continue
            found = [x.group(0) for x in CODE_PLACEHOLDER.finditer(line)]
        else:
            codes = [x.group(0) for x in INLINE_CODE.finditer(line)]
            prose = INLINE_CODE.sub(" ", line)
            found = [x.group(0) for x in PLACEHOLDER.finditer(prose)]
            found += [x.group(0) for c in codes for x in CODE_PLACEHOLDER.finditer(c)]
        # The templates carry intentional guidance after a horizontal rule; still, a
        # published KB must not ship any placeholder at all.
        for token in found:
            ok = fail(
                f"{path.name}:{num}: unsubstituted placeholder {token!r} "
                "(if it is an example, not a gap, put it in `code`)"
            ) and ok
    return ok


def read_perfil(registry, name):
    """Value of `perfil:` inside the domain's block of the index, or None."""
    lines = registry.splitlines()
    for i, line in enumerate(lines):
        m = re.match(rf"^(\s+){re.escape(name)}\s*:\s*$", line)
        if not m:
            continue
        base = len(m.group(1))
        for nxt in lines[i + 1:]:
            if not nxt.strip() or nxt.lstrip().startswith("#"):
                continue
            if len(nxt) - len(nxt.lstrip()) <= base:
                break
            # `perfil: normativo  # comentário` is still normativo — a trailing comment must never
            # silently downgrade the domain to geral and skip every normative check (review A1).
            pm = re.match(r"^\s+perfil\s*:(.*)$", nxt)
            if pm:
                return re.sub(r"\s+#.*$", "", pm.group(1)).strip().strip("\"'")
        return None
    return None


# Markers are TOKENS, not "token + digit": "LC nº 123", "EC nº 132" and "a NT da SEFAZ" count
# (avaliador ciclo 1). LC/EC/NT are whole words — (?<!\w)/(?!\w) instead of \b, so a code or
# word that merely contains them ("EC2", "ECONOMIA", "NTFS") never counts.
NORMATIVE_MARKERS = {
    "LC": re.compile(r"(?<!\w)LC(?!\w)"),
    "art.": re.compile(r"(?<!\w)art\.", re.I),
    "NT": re.compile(r"(?<!\w)NT(?!\w)"),
    "vigência": re.compile(r"vig[êe]ncia", re.I),
    "alíquota": re.compile(r"al[íi]quota", re.I),
    "EC": re.compile(r"(?<!\w)EC(?!\w)"),
}


def warn_looks_normative(root):
    # errors="replace": this scan opens files the 1.0.1 never read (reference/, specs/…); a
    # Latin-1 file there must not turn a passing geral domain into a traceback (AT-003).
    text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in sorted(root.rglob("*.md")))
    found = sorted(k for k, rx in NORMATIVE_MARKERS.items() if rx.search(text))
    if len(found) >= 3:
        warn(
            f"parece normativo ({', '.join(found)}) — if its rules hold only for a period, "
            "register the domain with `perfil: normativo` in the index"
        )


def _date(v):
    return kn.valid_date(v)


def _load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except (ValueError, OSError) as e:
        return None, f"{path.name}: invalid JSON ({e}) — fix the file"


def _s(v):
    """The value if it is a non-empty string, else None — membership tests never see a list."""
    return v if isinstance(v, str) and v else None


# Field → expected type. The frontmatter grammar admits lists and blocks anywhere, so a value of
# the wrong TYPE is reported here, by name, and replaced before anything compares it (review r1/r2:
# a list or a scalar in the wrong place used to end in a traceback instead of FAIL + exit 2).
RULE_SCALARS = ("regra", "titulo", "status", "implementacao", "teste", "severidade", "codigo")


def sanitize_rule(name, fm):
    ok = True
    for k in RULE_SCALARS:
        if fm.get(k) is not None and not isinstance(fm.get(k), str):
            ok = fail(f"{name}: {k} must be a single value, got {fm[k]!r}") and ok
            fm[k] = None
    for k, subs in (("vigencia", ("de", "ate")), ("fonte", ("id", "localizador"))):
        v = fm.get(k)
        if v is not None and not isinstance(v, dict):
            ok = fail(f"{name}: {k} must be a block with {' and '.join(subs)} (two-space indented lines), got {v!r}") and ok
            fm[k] = {}
        elif isinstance(v, dict):
            for sub in subs:
                if v.get(sub) is not None and not isinstance(v.get(sub), str):
                    ok = fail(f"{name}: {k}.{sub} must be a single value, got {v[sub]!r}") and ok
                    v[sub] = None
    cc = fm.get("conflito_com")
    if cc is not None and (not isinstance(cc, list) or not all(isinstance(x, str) for x in cc)):
        ok = fail(f"{name}: conflito_com must be a list of ids `[id, ...]`, got {cc!r}") and ok
        fm["conflito_com"] = []
    return ok


VAZIO = (None, "", "—", "-", "null")

FICHA_MAX = 80   # lines: the record says what matters, it is not the full text of the act
FICHA_TEXTO = ("ficha", "orgao", "ambito", "ato", "classificada_por")
FICHA_LISTAS = (("vincula", kn.VINCULOS), ("situacao", kn.SITUACOES), ("efeito", kn.EFEITOS))
FICHA_CAMPOS = FICHA_TEXTO + ("data_ato", "vincula", "base_do_vinculo", "situacao", "reconferir_em", "superada_em",
                              "superada_por", "efeito", "classificada_em", "regras_afetadas", "vinculada_a")
# Formatted CPF or CNPJ (digits, or the alphanumeric CNPJ), even glued to a word or a hyphen. Only a digit next to it
# rules it out: that is how old CARF case numbers look. In lower case it needs a digit before the slash, or a web
# address such as www.abc.com/2026-10 would match.
CPF_CNPJ = re.compile(r"(?<!\d)(?:\d{3}\.\d{3}\.\d{3}-\d{2}"
                      r"|[0-9A-Z]{2}\.[0-9A-Z]{3}\.[0-9A-Z]{3}/[0-9A-Z]{4}-\d{2}"
                      r"|(?=[A-Za-z.]*\d)[0-9A-Za-z]{2}\.[0-9A-Za-z]{3}\.[0-9A-Za-z]{3}/[0-9A-Za-z]{4}-\d{2})(?!\d)")

# Eleven digits in a row, on their own: not part of a longer or formatted number, nor of a code such as AC12345.
ONZE = re.compile(r"(?<![0-9])(?<![0-9][./-])(?:(?<![^\W\d_])|(?<=[Cc][Pp][Ff]))([0-9]{11})(?![0-9]|[./-][0-9]|[^\W\d_])")
ROTULO_CPF = re.compile(r"cpf[^\w\n]*(?:n[ºo°.]*[^\w\n]*)?\Z", re.I)
ENDERECO = re.compile(r"(?:(?:https?:)?//|www\.|(?<![\w.-])(?:[a-z0-9-]+\.)+[a-z]{2,}(?::[0-9]+)?[/?#])\S*", re.I)
CAMPO_DO_ATO = re.compile(r"(?:ato|superada_por|base_do_vinculo)[ \t]*:")
PEDACO = re.compile(r"[^\W\d_]+|[0-9](?:[0-9./-]*[0-9])?|\n[ \t]*\n|[^\w\s]")
# What a case or an act is called, the words that may stand between that name and its number, the marks that introduce a
# number ("nº"), and the words for a register of people: after one of these, "nº" is the number of a person, not of the case.
NOME_DE_ATO = frozenset("""processo processos proc autos recurso recursos apelação apelações agravo agravos mandado embargos
    acórdão acórdãos súmula súmulas tema temas ação ações reclamação decisão despacho sentença resolução portaria parecer protocolo
    dossiê solução soluções auto lei leis decreto decretos instrução instruções medida emenda inquérito inquéritos notificação
    notificações execução execuções habeas procedimento procedimentos petição ofício edital nota precatório incidente ato atos
    conflito remessa reexame suspensão resp aresp eresp rext re are adi adc ado adpf rcl hc rhc rms ai agint agrg edcl inq apn irdr
    iac paf nfld cda ade adn puil per dcomp perdcomp""".split())
ABREVIADO = frozenset("n nº nr num núm nro nros nums núms no nos".split())   # "n.", "No.", "núm."
MARCA = frozenset("n nº nºs nr nro nros num nums núm núms número números".split())
LIGACAO = MARCA | frozenset("""º ºs s no nos na nas em e ou o a os as de do da dos das sob administrativo
    administrativa administrativos fiscal fiscais judicial judiciais eletrônico digital especial especiais extraordinário voluntário
    ordinário interno instrumento segurança declaração divergência consulta origem cível direta inconstitucionalidade vinculante
    cosit disit stf stj carf trf tst tj trt tre rfb drj srf cnj sei pje esaj eproc projudi físico virtual infração normativa
    provisória complementar corpus coletivo coletiva apenso apensos apensado apensados originário originários conexo conexos
    relacionado relacionados paradigma paradigmas piloto antigo novo principal repetitivo repetitivos declaratório interpretativo
    executivo competência necessária necessário liminar ª turma câmara seção vara região tribunal superior regional
    federal""".split())
ESTADO = frozenset(("sc", "ms"))   # "solução de consulta" and "mandado de segurança", but also two states
CADASTRO = frozenset("""cpf rg oab crc documento identidade cadastro cadastrada cadastrado identificada identificado inscrição inscrita
    inscrito matrícula portador portadora""".split())


def cpf_valido(d):
    """The two check digits of a CPF. Eleven equal digits pass the sum and are not a CPF."""
    n = [int(c) for c in d]
    return len(set(d)) > 1 and all(sum(v * p for v, p in zip(n, range(k + 1, 1, -1))) * 10 % 11 % 10 == n[k] for k in (9, 10))


def cpf_sem_pontuacao(texto):
    """How many numbers in the record may be a CPF written without dots. The number of a case or of an act never counts,
    nor does one inside a web address. One pass over the text: `de_ato` says whether the last word or mark that decides,
    before the number, names a case or an act. `na_frase` forgives any word but those of CADASTRO, as in "recurso do
    contribuinte nº", up to the end of the clause, and only counts when "nº" introduces the number. SC and MS name an act
    only before "nº", or on their own right before the number: "João, Florianópolis/SC, <number>" still warns. The names are
    a closed list: a rare one may still warn, and that is the declared limit."""
    enderecos, pedacos = [m.span() for m in ENDERECO.finditer(texto)], PEDACO.finditer(texto)
    pedaco, antes, anterior, de_ato, na_frase, marca = next(pedacos, None), "", "", False, False, False
    achados = comeco = visto = e = 0
    for m in ONZE.finditer(texto):
        ini = m.start()
        while pedaco and pedaco.start() < ini:
            p = pedaco.group().lower()
            marca = p in MARCA or (marca and p in (".", "°", "º", "ºs", "o", "s", ":")) or (p == "." and anterior in ("no", "nos"))
            if anterior in ESTADO and p not in LIGACAO and p != "|":
                de_ato = False
            if p in ESTADO:
                de_ato = (anterior in ("", ".", ";", "|") or anterior[0] == "\n" or anterior in NOME_DE_ATO
                          or (na_frase and anterior in ("no", "nos", "do", "dos")))
            elif p in NOME_DE_ATO or (p in MARCA and anterior in ESTADO and antes != "/"):
                de_ato = na_frase = True
            elif p == ".":   # "n." and "proc." go on; the end of a sentence does not
                segue = anterior in ABREVIADO or anterior == "proc"
                de_ato, na_frase = de_ato and segue, na_frase and segue
            elif p in ";!?" or p[0] == "\n" or p in CADASTRO:
                de_ato = na_frase = False
            elif p == ",":
                na_frase = False
            elif p[0].isalpha() and p not in LIGACAO:
                de_ato = False
            antes, anterior, pedaco = anterior, p, next(pedacos, None)
        while e < len(enderecos) and enderecos[e][1] <= ini:
            e += 1
        de_ato = de_ato or (na_frase and marca)   # and the next number of the same list goes with it
        quebra = texto.rfind("\n", visto, ini)
        comeco, visto = (quebra + 1 if quebra >= 0 else comeco), ini
        if not cpf_valido(m.group(1)) or (e < len(enderecos) and enderecos[e][0] < ini):
            continue
        rotulado = ROTULO_CPF.search(texto[max(0, ini - 200):ini])
        if rotulado or not (de_ato or CAMPO_DO_ATO.match(texto, comeco)):
            achados += 1
    return achados


def _texto(v):
    """A filled text field: a string that is neither empty, nor a dash, nor has a {placeholder} left in it. Any braces
    count here: PLACEHOLDER lets {campo} go, for the prose of the bases that already exist."""
    return isinstance(v, str) and v.strip() not in VAZIO and not re.search(r"\{[^{}]*\}", v)


def _lista_de_ids(v):
    return isinstance(v, list) and all(_texto(x) for x in v)


def check_ficha(path, fm, texto, catalogo):
    """One record, by itself. True only when every field can be trusted by the checks on the rules."""
    nome, sid, ok = f"fontes/fichas/{path.name}", path.stem, True
    tipo = catalogo[sid]["degrau"] if sid in catalogo else None
    if tipo not in kn.COM_FICHA:
        ok = fail(f"{nome}: {sid} is not in fontes/CATALOGO.md as {', '.join(kn.COM_FICHA)} — the file name is the catalog id")
    for k in fm:
        if k not in FICHA_CAMPOS:
            ok = fail(f"{nome}: field {k!r} unknown — use the names in FICHA_TEMPLATE.md")
    for k in FICHA_TEXTO:
        if not _texto(fm.get(k)):
            ok = fail(f"{nome}: {k} missing or not filled in, got {fm.get(k)!r}")
    if _texto(fm.get("ficha")) and fm["ficha"] != sid:
        ok = fail(f"{nome}: ficha {fm['ficha']!r} must equal the file name {sid!r}")
    for k, validos in FICHA_LISTAS:
        if _s(fm.get(k)) not in validos:
            ok = fail(f"{nome}: {k} {fm.get(k)!r} — use one of {', '.join(validos)}")
    for k in ("data_ato", "classificada_em"):
        if not _date(fm.get(k)):
            ok = fail(f"{nome}: {k} {fm.get(k)!r} — use AAAA-MM-DD, a real calendar date")
    if _date(fm.get("classificada_em")) and _dt.date.fromisoformat(fm["classificada_em"]) > hoje():
        ok = fail(f"{nome}: classificada_em {fm['classificada_em']} is in the future — use the day the person classified the act")
    if fm.get("vincula") == "administracao" and not _texto(fm.get("base_do_vinculo")):
        ok = fail(f"{nome}: vincula administracao without base_do_vinculo — name the article or act that binds the administration")
    if fm.get("situacao") == "provisoria" and not _date(fm.get("reconferir_em")):
        ok = fail(f"{nome}: situacao provisoria without reconferir_em (AAAA-MM-DD) — say when to check the act again")
    if fm.get("situacao") == "superada" and not (_date(fm.get("superada_em")) and _texto(fm.get("superada_por"))):
        ok = fail(f"{nome}: situacao superada without superada_em (AAAA-MM-DD) and superada_por — say when and by what")
    for k in ("reconferir_em", "superada_em"):
        if fm.get(k) is not None and not _date(fm[k]):
            ok = fail(f"{nome}: {k} {fm[k]!r} — use AAAA-MM-DD, a real calendar date")
    for k in ("base_do_vinculo", "superada_por"):
        if fm.get(k) is not None and not _texto(fm[k]):
            ok = fail(f"{nome}: {k} {fm[k]!r} is not filled in — write the text or remove the line")
    if fm.get("regras_afetadas") is not None and not _lista_de_ids(fm["regras_afetadas"]):
        ok = fail(f"{nome}: regras_afetadas must be a list of rule ids `[id, ...]`, got {fm['regras_afetadas']!r}")
    mae = fm.get("vinculada_a")
    if mae is not None:
        if tipo != "solucao-de-consulta":
            ok = fail(f"{nome}: vinculada_a is only for a solucao-de-consulta")
        if _s(mae) not in catalogo or mae == sid or catalogo[mae]["degrau"] != "solucao-de-consulta":
            ok = fail(f"{nome}: vinculada_a {mae!r} — use the catalog id of the Cosit ruling this one repeats")
    if len(texto.splitlines()) > FICHA_MAX:
        ok = fail(f"{nome}: {len(texto.splitlines())} lines, limit is {FICHA_MAX} — keep the record, not the full text")
    return check_placeholders(path, ok)


def check_fichas(root, catalogo, rules):
    """The records, and what each one allows the rules that rest on it to say. `rules` already went through sanitize_rule."""
    ok = True
    boas, lidas = {}, set()
    for path, fm, texto, erro in kn.read_fichas(root):
        lidas.add(path.stem)
        if CPF_CNPJ.search(f"{path.name}\n{texto}"):   # first and alone: the other messages quote what is in the file
            ok = fail(f"fontes/fichas/{CPF_CNPJ.sub('[…]', path.name)}: CPF or CNPJ in the record — remove it; cite only the number of the act")
            continue
        if re.search(r"[0-9]{11}", path.stem) and not re.search(r"cpf", path.stem, re.I):
            # The id of the act, repeated in the record, is not a CPF — unless the record itself calls it one.
            corpo = re.sub(re.escape(path.stem), lambda m: m.group() if ROTULO_CPF.search(
                texto[max(0, m.start() - 200):m.start()]) else "", texto)
        else:
            corpo = f"{path.stem}\n{texto}"
        n = cpf_sem_pontuacao(corpo)
        if n:
            nome = re.sub(r"[0-9]{11,}", "[…]", path.name)   # any long number, even inside a code: it may be the CPF
            warn(f"fontes/fichas/{nome}: {n} number(s) of 11 digits in the record may be a CPF without dots — "
                 "if so, remove it before the commit; if it is the number of a case, write `processo nº` before it")
        if erro:
            ok = fail(f"fontes/fichas/{erro}")
        elif check_ficha(path, fm, texto, catalogo):
            boas[path.stem] = fm
        else:
            ok = False
    for sid, rec in catalogo.items():
        if rec["degrau"] in kn.COM_FICHA and sid not in lidas:
            msg = (f"fontes/CATALOGO.md: {sid}: {rec['degrau']} without fontes/fichas/{sid}.md — "
                   "record whom it binds and whether it still stands (FICHA_TEMPLATE.md)")
            if rec["degrau"] in kn.FICHA_OBRIGATORIA:
                ok = fail(msg)
            else:
                warn(msg)

    por_id = {fm["regra"]: fm for _p, fm in rules if fm.get("regra")}
    fonte_de = {rid: (fm.get("fonte") or {}).get("id") for rid, fm in por_id.items()}
    for sid, f in boas.items():
        nome = f"fontes/fichas/{sid}.md"
        if f["situacao"] == "provisoria" and _dt.date.fromisoformat(f["reconferir_em"]) < hoje():
            warn(f"{nome}: provisional act {sid} due for recheck since {f['reconferir_em']}")
        if f["efeito"] not in ("suspende", "afasta"):
            continue
        if not f.get("regras_afetadas"):
            warn(f"{nome}: efeito {f['efeito']} without regras_afetadas — name the rules of this base it reaches, if any")
        do_ato = {sid} | {rid for rid, fid in fonte_de.items() if fid == sid}
        for rid in f.get("regras_afetadas") or []:
            if rid not in por_id:
                warn(f"{nome}: regras_afetadas {rid!r} is not a rule of this base")
            elif not (do_ato - {rid}) & set(por_id[rid].get("conflito_com") or []):
                ok = fail(f"{nome}: {f['efeito']} the rule {rid}, whose conflito_com does not cite {sid} — "
                          "register the conflict in the rule and in the index")

    for path, fm in rules:
        nome = f"rules/{path.name}"
        fid = (fm.get("fonte") or {}).get("id")
        apoio = fm.get("apoio")
        if apoio is not None and not _lista_de_ids(apoio):
            ok = fail(f"{nome}: apoio must be a list of source ids `[id, ...]`, got {apoio!r}")
            apoio = fm["apoio"] = []
        for a in apoio or []:
            if a not in catalogo:
                ok = fail(f"{nome}: apoio {a!r} not in fontes/CATALOGO.md — catalog the source first")
            elif a == fid:
                ok = fail(f"{nome}: apoio repeats fonte.id {a!r} — a source supports the rule or is its fonte, not both")
        if len(set(apoio or [])) != len(apoio or []):
            ok = fail(f"{nome}: apoio has a repeated id, got {apoio!r}")
        f = boas.get(fid)
        if not f:
            continue   # a norm, or a record already reported above
        if f.get("vinculada_a"):
            ok = fail(f"{nome}: rests on {fid}, which only repeats {f['vinculada_a']} — use {f['vinculada_a']} as fonte and {fid} as apoio")
        if fm.get("status") == "confirmado" and not (f["vincula"] == "administracao" and f["situacao"] in ("vigente", "superada")):
            ok = fail(f"{nome}: status confirmado rests on {fid} (vincula {f['vincula']}, situacao {f['situacao']}) — mark it premissa")
        if f["situacao"] == "superada" and not (fm.get("vigencia") or {}).get("ate"):
            ok = fail(f"{nome}: open rule rests on {fid}, superseded on {f['superada_em']} — close it with vigencia.ate")
    return ok


def raiz_do_projeto(root):
    """<raiz>/sdd/kb/<slug> → <raiz>; anywhere else, the current directory (commands run from the root)."""
    r = root.resolve()
    if r.parent.name == "kb" and r.parent.parent.name == "sdd":
        return r.parents[2]
    return Path.cwd()


def check_normativo(root, concepts, patterns, strict):
    """Returns (ok, summary). Every FAIL names the file, the field and what to do."""
    ok = True
    projeto = raiz_do_projeto(root)
    index = root / "index.md"
    text = index.read_text(encoding="utf-8") if index.is_file() else ""

    m = re.search(r"\*\*Data-base:\*\*\s*(\d{4}-\d{2}-\d{2})", text)
    if m and not kn.valid_date(m.group(1)):
        ok = fail(f"index.md: Data-base {m.group(1)!r} is not a real calendar date") and ok
        m = None
    elif not m:
        ok = fail("index.md: Data-base missing — add `> **Data-base:** AAAA-MM-DD` (the date the content was checked against the sources)") and ok
    else:
        try:
            age = (hoje() - _dt.date.fromisoformat(m.group(1))).days
            if age > 365:
                warn(f"index.md: Data-base {m.group(1)} is {age} days old — recheck the sources and update it")
        except ValueError:
            ok = fail(f"index.md: Data-base {m.group(1)!r} is not a valid date") and ok
    if not re.search(r"^##\s+Conflitos entre fontes\s*$", text, re.M):
        ok = fail("index.md: section `## Conflitos entre fontes` missing — list each conflict, or state that none is registered up to the data-base") and ok
    if not re.search(r"não é aconselhamento", text, re.I):
        ok = fail("index.md: responsibility notice missing — the index must say the base \"não é aconselhamento tributário\" (see INDEX_NORMATIVO_TEMPLATE.md)") and ok
    # Quem revisou é obrigatório no normativo, e a pendência vale em QUALQUER linha do index fora de
    # código: "> **Situação:** PENDENTE DE REVISÃO" também é base não revisada (review r3, A1 HIGH).
    # Na linha do revisor, o valor que COMEÇA com "pendente" é pendência; "…itens pendentes" depois
    # de uma assinatura, ou "revisora independente", não (review r2 e r3).
    prosa = re.sub(r"^\s*(```|~~~).*?^\s*\1[^\n]*$", "", text, flags=re.M | re.S)  # blocos cercados
    prosa = re.sub(r"`[^`\n]*`", "", prosa)
    # [ \t]* e não \s*: o valor do revisor é o resto DESTA linha — um "Revisado por:" vazio não pode
    # pegar o título da linha seguinte como assinatura (review rodada 4, A1).
    revisor = re.search(r"Revisado por:\**[ \t]*(.*)$", prosa, re.M)
    if not revisor or not revisor.group(1).strip():
        ok = fail("index.md: `> **Revisado por:**` missing — name and registration of the reviewer, or PENDENTE DE REVISÃO") and ok
    pendente = (revisor and re.match(r"pendente", revisor.group(1).strip(), re.I)) or \
        re.search(r"pendente\s+de\s+revis[ãa]o", prosa, re.I)
    if pendente:
        if strict:
            ok = fail("index.md: base marked PENDENTE DE REVISÃO — --strict refuses an unreviewed normative KB; the professional reviews and signs first") and ok
        else:
            warn("index.md: PENDENTE DE REVISÃO — do not let software consume this KB before review (validate with --strict)")

    for path in concepts + patterns:
        head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:15])
        if not re.search(r"(\*\*)?Vale para:(\*\*)?", head):
            ok = fail(f"{path.parent.name}/{path.name}: `> **Vale para:**` missing in the header — state the period (or `atemporal`) this text holds for") and ok

    try:
        catalogo = kn.read_catalogo(root)
    except kn.KBError as e:
        return fail(str(e)) and False, "no catalog"
    for sid, rec in catalogo.items():
        if rec["degrau"] not in kn.DEGRAUS:
            ok = fail(f"fontes/CATALOGO.md: {sid}: degrau {rec['degrau']!r} unknown — use one of {', '.join(kn.DEGRAUS)}") and ok
        if not _date(rec["capturado em"]):
            ok = fail(f"fontes/CATALOGO.md: {sid}: capturado em {rec['capturado em']!r} — use AAAA-MM-DD (the date you got the file, not the file's own date)") and ok
        arq, sha = rec["arquivo"].strip("`"), rec["sha-256"].strip("`")
        if sha != "—" and not kn.SHA.match(sha):
            ok = fail(f"fontes/CATALOGO.md: {sid}: sha-256 {sha!r} is not 64 hex chars — run `kb_normativo.py sha <file>`") and ok
        if arq != "—":
            f = root / "fontes" / arq
            if not f.is_file():
                ok = fail(f"fontes/CATALOGO.md: {sid}: file listed in CATALOGO not found: fontes/{arq} — add it or write `—` in Arquivo") and ok
            elif not kn.SHA.match(sha):
                ok = fail(f"fontes/CATALOGO.md: {sid}: fontes/{arq} has no sha-256 — run `kb_normativo.py sha fontes/{arq}`") and ok
            elif kn.sha256(f) != sha:
                ok = fail(f"fontes/CATALOGO.md: {sid}: SHA-256 of fontes/{arq} differs from the catalog — the file changed; recatalog it as a new version") and ok

    try:
        rules = kn.read_rules(root)
    except kn.KBError as e:
        return fail(f"rules/{e}") and False, "rules unreadable"
    if not rules:
        ok = fail("rules/: no rule found — a normative KB needs at least one rules/*.md (RULE_TEMPLATE.md)") and ok
    for path, fm in rules:
        ok = sanitize_rule(f"rules/{path.name}", fm) and ok
    ids = {}
    for path, fm in rules:
        name = f"rules/{path.name}"
        rid = fm.get("regra")
        if not rid or not isinstance(rid, str):
            ok = fail(f"{name}: regra missing — give the rule a stable id (never reuse or renumber)") and ok
            continue
        if rid in ids:
            ok = fail(f"{name}: regra {rid!r} repeated (also in {ids[rid]})") and ok
        ids[rid] = name
        vig = fm.get("vigencia")
        if not isinstance(vig, dict) or not _date(vig.get("de")):
            ok = fail(f"{name}: vigencia.de missing or not AAAA-MM-DD — every rule says from when it holds") and ok
        elif vig.get("ate") is not None and (not _date(vig.get("ate")) or vig["ate"] < vig["de"]):
            ok = fail(f"{name}: vigencia.ate {vig.get('ate')!r} is not a date on/after vigencia.de {vig['de']} — use null when there is no end date") and ok
            vig["ate"] = None  # already reported; never compared again (a list here would raise)
        fonte = fm.get("fonte")
        if not isinstance(fonte, dict) or _s(fonte.get("id")) not in catalogo:
            got = fonte.get("id") if isinstance(fonte, dict) else None
            ok = fail(f"{name}: fonte.id {got!r} not in fontes/CATALOGO.md — catalog the source first") and ok
        else:
            if not fonte.get("localizador"):
                ok = fail(f"{name}: fonte.localizador missing — page, article or section where the rule is written") and ok
            if fm.get("status") == "confirmado" and catalogo[fonte["id"]]["degrau"] in kn.NAO_CONFIRMAM:
                rebaixa = "premissa" if catalogo[fonte["id"]]["degrau"] == "orientacao-oficial" else "nao-confirmado"
                ok = fail(f"{name}: status confirmado rests on a {catalogo[fonte['id']]['degrau']} source ({fonte['id']}) — confirm it in a normative source or mark it {rebaixa}") and ok
        if fm.get("status") not in kn.STATUS:
            ok = fail(f"{name}: status {fm.get('status')!r} — use one of {', '.join(sorted(kn.STATUS))}") and ok
        if strict:
            # Software consumes the KB only through rules that point to a real test (RULE_MAP → Verify Gate).
            impl, teste = _s(fm.get("implementacao")), _s(fm.get("teste"))
            impl = None if impl in VAZIO else impl
            teste = None if teste in VAZIO else teste
            if impl and not teste:
                ok = fail(f"{name}: implementacao {impl!r} has no teste — --strict requires the test the Verify Gate runs (RULE_TEMPLATE.md)") and ok
            elif teste:
                # F16W2: "C:\\x\\t.py:caso" é absoluto do Windows; o 1º ":" é o do drive, não o do caso
                drive = re.match(r"^[A-Za-z]:[\\/]", teste)
                arquivo = (teste[:2] + teste[2:].split(":", 1)[0]).strip() if drive else teste.split(":", 1)[0].strip()
                # Contido pela forma do caminho (normpath), não pelo destino: um teste do projeto que é
                # link simbólico para fora continua dentro da árvore.
                alvo = Path(os.path.normpath(str(projeto / arquivo)))
                if drive or Path(arquivo).is_absolute() or Path(os.path.normpath(str(projeto))) not in alvo.parents:
                    ok = fail(f"{name}: teste {teste!r}: {arquivo} is outside the project root {projeto} — use a path relative to it") and ok
                elif not alvo.is_file():
                    ok = fail(f"{name}: teste {teste!r}: {arquivo} not found from the project root {projeto}") and ok
    ok = check_fichas(root, catalogo, rules) and ok
    known = set(ids) | set(catalogo)
    com_conflito = []
    for path, fm in rules:
        cc = fm.get("conflito_com") or []
        for c in cc:
            if c not in known:
                ok = fail(f"rules/{path.name}: conflito_com {c!r} is neither a rule nor a catalogued source") and ok
        if cc and fm.get("regra"):
            com_conflito.append(fm["regra"])
    sec = re.search(r"^##\s+Conflitos entre fontes\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    for rid in com_conflito:
        if sec and not re.search(rf"(?<![\w-]){re.escape(rid)}(?![\w-])", sec.group(1)):
            ok = fail(f"index.md: rule {rid} has conflito_com but is not explained under `## Conflitos entre fontes`") and ok

    n_tab = 0
    series = {}
    tdir = root / "tabelas"
    for d in sorted(p for p in tdir.iterdir() if p.is_dir()) if tdir.is_dir() else []:
        if not kn.valid_date(d.name):
            ok = fail(f"tabelas/{d.name}/: folder name must be the start date AAAA-MM-DD (a real calendar date)") and ok
            continue
        for f in sorted(d.glob("*.json")):
            n_tab += 1
            data, err = _load_json(f)
            if err:
                ok = fail(f"tabelas/{d.name}/{err}") and ok
                continue
            vig = data.get("vigencia") if isinstance(data, dict) else None
            if isinstance(vig, dict) and vig.get("ate") is not None and not isinstance(vig.get("ate"), str):
                ok = fail(f"tabelas/{d.name}/{f.name}: vigencia.ate {vig.get('ate')!r} is not a date on/after {d.name}") and ok
                continue
            if not isinstance(vig, dict) or vig.get("de") != d.name:
                got = vig.get("de") if isinstance(vig, dict) else None
                ok = fail(f"tabelas/{d.name}/{f.name}: vigencia.de {got!r} differs from the folder {d.name} — the folder is the start date") and ok
                continue
            if vig.get("ate") is not None and (not _date(vig.get("ate")) or vig["ate"] < vig["de"]):
                ok = fail(f"tabelas/{d.name}/{f.name}: vigencia.ate {vig.get('ate')!r} is not a date on/after {vig['de']}") and ok
                continue
            fonte = data.get("fonte") if isinstance(data, dict) else None
            if not isinstance(fonte, dict) or _s(fonte.get("id")) not in catalogo:
                ok = fail(f"tabelas/{d.name}/{f.name}: fonte.id not in fontes/CATALOGO.md") and ok
            series.setdefault(f.name, []).append((vig["de"], vig.get("ate"), d.name))
    for fname, periods in series.items():
        periods.sort()
        for (de1, ate1, d1), (de2, _a2, d2) in zip(periods, periods[1:]):
            if ate1 is None or ate1 >= de2:
                ok = fail(f"tabelas/{d1}/{fname}: overlaps tabelas/{d2}/{fname} — close it with vigencia.ate before {de2}") and ok

    n_casos = 0
    cdir = root / "casos"
    rule_vig = {fm.get("regra"): (fm.get("vigencia") if isinstance(fm.get("vigencia"), dict) else {})
                for _p, fm in rules if _s(fm.get("regra"))}
    for f in sorted(cdir.glob("*.json")) if cdir.is_dir() else []:
        n_casos += 1
        data, err = _load_json(f)
        if err:
            ok = fail(f"casos/{err}") and ok
            continue
        if not isinstance(data, dict) or data.get("id") != f.stem:
            ok = fail(f"casos/{f.name}: id must equal the file name ({f.stem!r})") and ok
            continue
        rid = _s(data.get("regra"))
        if rid not in rule_vig:
            ok = fail(f"casos/{f.name}: regra {rid!r} does not exist in rules/") and ok
            continue
        if "esperado" not in data:
            ok = fail(f"casos/{f.name}: esperado missing — a case states the expected result") and ok
        cfonte = data.get("fonte")
        if cfonte is not None and (not isinstance(cfonte, dict) or _s(cfonte.get("id")) not in catalogo):
            got = cfonte.get("id") if isinstance(cfonte, dict) else cfonte
            ok = fail(f"casos/{f.name}: fonte.id {got!r} not in fontes/CATALOGO.md — catalog the source of the expected result") and ok
        fato, vig = data.get("data_fato"), rule_vig[rid] or {}
        if not _date(fato):
            ok = fail(f"casos/{f.name}: data_fato {fato!r} — use AAAA-MM-DD (the date of the taxable event / document)") and ok
        elif _date(vig.get("de")) and (fato < vig["de"] or (_date(vig.get("ate")) and fato > vig["ate"])):
            ok = fail(f"casos/{f.name}: data_fato {fato} is outside the vigência of {rid} ({vig['de']} → {vig.get('ate') or kn.SEM_TERMO_FINAL})") and ok

    try:
        expected = kn.render_rule_map(root)
        rm = root / "RULE_MAP.md"
        if not rm.is_file() or rm.read_text(encoding="utf-8") != expected:
            ok = fail("RULE_MAP.md: missing or differs from rules/ — run `python3 .agents/skills/sdd-kb/scripts/kb_normativo.py rule-map <domain>` (never edit it by hand)") and ok
    except kn.KBError as e:
        ok = fail(str(e)) and ok

    summary = f"normativo: {len(rules)} rule(s), {len(catalogo)} source(s), {n_tab} table(s), {n_casos} case(s)"
    return ok, summary


# ── maintenance (sdd-kb 2.3.0): links, orphans, log, changed-since-review, review age ───────────────────────────
_HOJE = None


def hoje():
    """Today, or SDD_KB_HOJE (AAAA-MM-DD) when set — main() checks the value before any check runs."""
    return _HOJE or _dt.date.today()


# the bare target may hold balanced parentheses: [regra](concepts/regra(2026).md)
LINK = re.compile(r'!?\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*(?:<([^>]+)>|((?:[^()\s]|\((?:[^()\s]|\([^()\s]*\))*\))+))(?:\s+"[^"]*")?\s*\)')
ESQUEMA = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
# [id]: target — not a footnote [^1]:, the line ends at the target (or a quoted title) and the target looks like a
# path (ends with "/" or with an extension that starts with a letter): "[Atenção]: confirmar", "[Vigência]: 2026-01-01",
# "[Vigência]: 01/01/2026", "[Versão]: 1.51" and "[Status]: pendente" are not links
REFERENCIA = re.compile(r'^\s{0,3}\[(?!\^)[^\]]+\]:\s*(?:<([^>]+)>|(\S+))(?:\s+"[^"]*")?\s*$')
CAMINHO = re.compile(r"(?:/|\.[A-Za-z][A-Za-z0-9]{0,4})$")
ABRE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
FECHA_LISTA = re.compile(r"^(?:#{1,6}(?:\s|$)|(?:\*[ \t]*){3,}$|(?:-[ \t]*){3,}$|(?:_[ \t]*){3,}$)")   # título ou separador (sem o recuo)
RECUO_DO_ITEM = re.compile(r"^( *)([-*+]|\d+[.)])( {1,4})")   # onde começa o conteúdo de um item de lista
INDENTADO = re.compile(r"^(?: {4}|\t)")   # indented code block: 4 spaces or a tab
CITACAO = re.compile(r"^(?: {0,3}> ?)+")   # a fence inside a block quote (> ~~~) is still a fence
ENTRADA = re.compile(r"^## \[(\d{4}-\d{2}-\d{2})\] (criar|adotar|ingerir|arquivar|revisar|lint) \| \S.*$")
ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s+\S")
ALTERADO = re.compile(r"^##\s+Alterado desde a última revisão\s*$")
PRAZO = {"normativo": 90, "geral": 180}
ORFAO_DIRS = ("concepts", "patterns", "reference")


def _linhas_fora_de_cerca(path):
    """(number, line, inside_code) — a fence closes only with the same character and at least the same length; an
    indented block (4 spaces or a tab, after a blank line, outside any list) is code too. Inside a list the same indent
    continues the item, so a link there is still checked. Lists are a stack of content indents: a heading, a thematic
    break, a fence or a paragraph after a blank line with less indent than an item closes that item (and only it)."""
    fence = None
    itens: list[int] = []   # recuo do conteúdo de cada item aberto, do externo ao mais interno
    anterior_em_branco = True
    em_codigo_indentado = False
    for num, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        corpo = CITACAO.sub("", line)
        m = ABRE.match(corpo)
        branco = not corpo.strip()
        if fence is not None:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) \
                    and not corpo.strip()[len(m.group(1)):].strip():
                fence = None
            anterior_em_branco = False
            yield num, line, True
            continue
        if em_codigo_indentado and (branco or INDENTADO.match(corpo)):
            anterior_em_branco = branco
            yield num, line, True
            continue
        em_codigo_indentado = False
        if not branco and INDENTADO.match(corpo) and anterior_em_branco and not itens:
            em_codigo_indentado = True
            anterior_em_branco = False
            yield num, line, True
            continue
        recuo = len(line) - len(line.lstrip(" "))   # na linha crua: uma citação recuada pertence ao item
        fecha = bool(m) or bool(FECHA_LISTA.match(line.lstrip(" "))) or (not branco and anterior_em_branco)
        if fecha or ITEM.match(corpo):
            while itens and recuo < itens[-1]:
                itens.pop()   # sai só dos itens cujo conteúdo começa depois deste recuo
        if ITEM.match(corpo) and not m:
            mi = RECUO_DO_ITEM.match(corpo)
            itens.append(len(mi.group(0)) if mi else recuo + 2)
        if m:
            fence = m.group(1)
            anterior_em_branco = False
            yield num, line, True
            continue
        anterior_em_branco = branco
        yield num, line, False


def links_em_prosa(path):
    """(first line of the paragraph, relative target decoded, without anchor or query) of each link outside code.

    Read by paragraph, so a link split across two lines still counts."""
    par, ini = [], 0

    def fecha():
        prosa = INLINE_CODE.sub(" ", " ".join(par))
        alvos = [a or b for a, b in LINK.findall(prosa)]
        for linha in par:
            m = REFERENCIA.match(INLINE_CODE.sub(" ", linha))
            alvo_ref = (m.group(1) or m.group(2)).split("#", 1)[0].split("?", 1)[0] if m else ""
            # an e-mail or a bare www. domain is a label value, not a file ("[Contato]: fulano@example.com")
            if m and CAMINHO.search(alvo_ref) and "@" not in alvo_ref and not alvo_ref.lower().startswith("www."):
                alvos.append(m.group(1) or m.group(2))
        for alvo in alvos:
            alvo = alvo.strip()
            if ESQUEMA.match(alvo) or alvo.startswith("#"):
                continue
            # anchor and query come off BEFORE decoding: %23 and %3F are part of a file name
            alvo = urllib.parse.unquote(alvo.split("#", 1)[0].split("?", 1)[0])
            if alvo:
                yield ini, alvo

    for num, line, cerca in _linhas_fora_de_cerca(path):
        if cerca or not line.strip():
            yield from fecha()
            par = []
            continue
        if not par:
            ini = num
        par.append(line)
    yield from fecha()


def _id(p):
    st = p.stat()
    return (st.st_dev, st.st_ino)


def _rel(root, p):
    try:
        return p.relative_to(root).as_posix()
    except ValueError:
        return str(p)


def alcancados(root):
    """File identities reachable by links from index.md (same file under another case or Unicode form counts once)."""
    raiz = root.resolve()
    vistos, fila = set(), [root / "index.md"]
    while fila:
        f = fila.pop()
        if not f.is_file() or _id(f) in vistos:
            continue
        vistos.add(_id(f))
        for _num, alvo in links_em_prosa(f):
            t = f.parent / alvo
            if t.suffix.lower() == ".md" and t.is_file() and raiz in t.resolve().parents:
                fila.append(t)
    return vistos


def check_manutencao(root, perfil, strict):
    ok = True
    fora = root / "fontes"
    # log.md is append-only history: a link to a file that later left the base cannot be fixed there
    mds = sorted(p for p in root.rglob("*.md") if fora not in p.parents and p != root / "log.md")
    for path in mds:
        for num, alvo in links_em_prosa(path):
            if not (path.parent / alvo).exists():
                ok = fail(f"{_rel(root, path)}:{num}: broken link to {alvo!r} — fix the path or remove the link") and ok

    if (root / "index.md").is_file():
        vistos = alcancados(root)
        for d in ORFAO_DIRS:
            for p in sorted((root / d).rglob("*.md")) if (root / d).is_dir() else []:
                if _id(p) not in vistos:
                    ok = fail(f"{_rel(root, p)}: orphan — no link reaches it from index.md; link it from index.md "
                              "(or from a file it reaches), or remove it from the base") and ok

    log = root / "log.md"
    if not log.is_file():
        warn("log.md missing — the base has no history; create it with the Adotar mode "
             "(references/manutencao.md), from assets/LOG_TEMPLATE.md")
    else:
        entradas, anterior, malformadas = [], None, 0
        for num, line, cerca in _linhas_fora_de_cerca(log):
            if cerca or not line.startswith("## ["):
                continue
            m = ENTRADA.match(line)
            if not m or not kn.valid_date(m.group(1)):
                ok = fail(f"log.md:{num}: entry {line.strip()!r} — expected "
                          "`## [AAAA-MM-DD] <criar|adotar|ingerir|arquivar|revisar|lint> | <title>`") and ok
                malformadas += 1
                continue
            data = m.group(1)
            if anterior and data < anterior[0]:
                ok = fail(f"log.md:{num}: date {data} goes back from log.md:{anterior[1]} ({anterior[0]}) — "
                          "the log only grows: add new entries at the end, with today's date") and ok
            else:
                anterior = (data, num)   # the latest date seen: a 2nd entry that goes back is named too
            entradas.append((data, m.group(2)))
        if not entradas and not malformadas:   # the malformed lines were already named, with the fix
            ok = fail("log.md has no entry — start it with `## [AAAA-MM-DD] criar | <title>` (or adotar)") and ok
        elif entradas:
            revs = [d for d, op in entradas if op in ("revisar", "lint")]
            base = max(revs) if revs else entradas[0][0]
            dias = (hoje() - _dt.date.fromisoformat(base)).days
            limite = PRAZO["normativo" if perfil == "normativo" else "geral"]
            if dias > limite:
                warn(f"log.md: last revisar/lint (or first entry) on {base}, {dias} days ago (limit {limite}) — "
                     "offer the Revisar mode (references/manutencao.md)")

    idx = root / "index.md"
    if idx.is_file():
        n, dentro = 0, False
        for _num, line, cerca in _linhas_fora_de_cerca(idx):
            if cerca:
                continue
            if ALTERADO.match(line):
                dentro = True
                continue
            if dentro and re.match(r"^##\s", line):
                break
            if dentro and ITEM.match(line):
                n += 1
        if n:
            msg = (f"index.md: {n} file(s) changed since the last review (## Alterado desde a última revisão) — "
                   "the professional reviews them, empties the list and logs `revisar`")
            if strict and perfil == "normativo":
                ok = fail(msg + "; --strict refuses a normative KB with unreviewed changes") and ok
            else:
                warn(msg)
    return ok


def main():
    argv = sys.argv[1:]
    strict = "--strict" in argv
    args = [a for a in argv if a != "--strict"]
    if len(args) not in (1, 2) or any(a.startswith("--") for a in args):
        print("Usage: python3 .agents/skills/sdd-kb/scripts/validate_kb.py <kb-domain-dir> [index-file] [--strict]")
        return 64

    global _HOJE
    env_hoje = os.environ.get("SDD_KB_HOJE", "").strip()
    if env_hoje:
        if not kn.valid_date(env_hoje):
            print(f"FAIL: SDD_KB_HOJE={env_hoje!r} is not a real date AAAA-MM-DD")
            return 64
        _HOJE = _dt.date.fromisoformat(env_hoje)

    root = Path(args[0])
    if not root.is_dir():
        print(f"FAIL: not a directory: {root}")
        return 64

    ok = True

    index = root / "index.md"
    quick = root / "quick-reference.md"

    if not index.is_file():
        ok = fail("missing index.md (the entry point)") and ok
    if not quick.is_file():
        ok = fail("missing quick-reference.md") and ok

    concepts = sorted((root / "concepts").glob("*.md")) if (root / "concepts").is_dir() else []
    patterns = sorted((root / "patterns").glob("*.md")) if (root / "patterns").is_dir() else []

    if not concepts:
        ok = fail("no concept found — a KB needs at least one concepts/*.md") and ok
    if not patterns:
        ok = fail("no pattern found — a KB needs at least one patterns/*.md") and ok

    if quick.is_file():
        n = count_lines(quick)
        if n > LIMITS["quick_reference"]:
            ok = fail(
                f"quick-reference.md has {n} lines, limit is {LIMITS['quick_reference']}"
            ) and ok
        ok = check_placeholders(quick, ok)

    if index.is_file():
        ok = check_placeholders(index, ok)

    for path in concepts:
        n = count_lines(path)
        if n > LIMITS["concept"]:
            ok = fail(
                f"concepts/{path.name} has {n} lines, limit is {LIMITS['concept']}"
            ) and ok
        ok = check_placeholders(path, ok)

    for path in patterns:
        n = count_lines(path)
        if n > LIMITS["pattern"]:
            ok = fail(
                f"patterns/{path.name} has {n} lines, limit is {LIMITS['pattern']}"
            ) and ok
        ok = check_placeholders(path, ok)

    # Registration: a KB that exists on disk but not in the index is invisible.
    index_file = Path(args[1]) if len(args) == 2 else root.parent / "_index.yaml"
    perfil = None
    if not index_file.is_file():
        ok = fail(
            f"index file not found: {index_file} — register the domain "
            "(create it from KB_INDEX_TEMPLATE.yaml on the first run)"
        ) and ok
    else:
        registry = index_file.read_text(encoding="utf-8")
        if not re.search(rf"^\s+{re.escape(root.name)}\s*:", registry, re.M):
            ok = fail(
                f"domain {root.name!r} is not registered in {index_file.name} "
                "— an unregistered KB is invisible to whoever consults the index"
            ) and ok
        perfil = read_perfil(registry, root.name)

    summary = ""
    if perfil not in (None, "geral", "normativo"):
        ok = fail(
            f"{index_file.name}: perfil {perfil!r} for {root.name!r} — use `normativo` or `geral`"
        ) and ok
    elif perfil == "normativo":
        try:
            nok, nsum = check_normativo(root, concepts, patterns, strict)
        except Exception as e:  # noqa: BLE001 — a lint must answer FAIL + exit 2, never a traceback
            nok, nsum = fail(
                f"normative check stopped on unexpected content ({type(e).__name__}: {e}) — "
                "check field types against RULE_TEMPLATE.md and report this message"
            ), "aborted"
        ok = nok and ok
        summary = f"; {nsum}"
    else:
        warn_looks_normative(root)

    if perfil in (None, "geral", "normativo"):
        try:
            ok = check_manutencao(root, perfil or "geral", strict) and ok
        except Exception as e:  # noqa: BLE001 — a lint must answer FAIL + exit 2, never a traceback
            ok = fail(f"maintenance check stopped on unexpected content ({type(e).__name__}: {e}) — "
                      "report this message") and ok

    if ok:
        print(
            f"PASS: KB lint passed ({len(concepts)} concept(s), {len(patterns)} pattern(s){summary})"
        )
        return 0
    return 2


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe (o Git Bash do aluno) é cp1252 e o print troca \n por \r\n: o ✅ e o "ç"
    # quebrariam o script, e o bash que captura a saída veria um \r a mais. Saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    raise SystemExit(main())
