#!/usr/bin/env python3
"""nbc_cfc.py — conferência mensal das fontes das bases NBC no site do CFC (ferramenta do autor do SDD Open).

Não vai ao pacote do aluno nem ao starter. Só lê o CFC: nenhum arquivo baixado é gravado em disco, e nenhum texto da
página ou do PDF entra no aviso (o que vem do CFC é dado, nunca instrução).

Verbos:
  conferir <raiz> [--aviso <arq>] [--titulo <arq>] [--config <json>] [--mes AAAA-MM]
      Lê os `sdd/kb/nbc-*/fontes/CATALOGO.md`, baixa cada fonte com arquivo público do CFC (a cópia do Internet
      Archive é lida pelo endereço original) e compara o SHA-256; lê as listas do CFC e aponta a norma nova.
      Exit 0 = nada a avisar (nenhum arquivo gravado) · 10 = aviso gravado em --aviso e --titulo ·
      2 = catálogo ilegível · 64 = uso.
  publicar --aviso <arq> --titulo <arq>
      Abre a issue do mês (título com AAAA-MM) ou edita a que está aberta, pelo `gh`. Exit do `gh` quando falha.
  vigencias <raiz>
      Confere cada regra com `substitui: <id>`: a substituída existe, não é a própria, não tem outra substituta e o
      `vigencia.ate` dela é a véspera do `vigencia.de` da nova. Exit 0 = ok · 1 = par errado · 2 = sem base.
  linha-de-base <raiz> [--config <json>]
      Lê as listas do CFC e grava em `linha_de_base` do JSON todas as chaves vistas. Exit 0 · 1 = lista com falha.

Configuração padrão: `nbc_cfc.json` ao lado deste script. Só a biblioteca padrão; Python >= 3.9.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import re
import socket
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

EXIT_OK, EXIT_REPROVADO, EXIT_ILEGIVEL, EXIT_AVISO, EXIT_USO = 0, 1, 2, 10, 64

CONFIG_PADRAO = Path(__file__).resolve().with_suffix(".json")
HOSTS_PADRAO = ["cfc.org.br", "www.cfc.org.br", "www1.cfc.org.br", "www2.cfc.org.br"]
USER_AGENT = "sdd-open-nbc-cfc (leitura publica)"
BLOCO = 1 << 16
MAX_REGRAS = 10

RE_ARCHIVE = re.compile(r"^https?://web\.archive\.org/web/[^/]+/(https?://.+)$", re.I)
RE_CODIGO_BRUTO = re.compile(r'Codigo=([^"&<>]+)')
RE_CODIGO = re.compile(r"\d{4}/[A-Za-z0-9ÃÇÉÊÍÓÕÚãçéêíóõú() -]{1,40}")
# gramática de sigla da chave normalizada (Decision 2, ACHADO-4): frase da página com cara de código não é norma
RE_SIGLA = re.compile(r"\d{4}(?:\d{3,7}|(?:NBC|NBTG|ITG|CTG|OTG|REVISAO)[A-Z]{0,4}\d{0,6}(?:R\d{1,2})?)")
RE_SHA = re.compile(r"[0-9a-f]{64}")
RE_MES = re.compile(r"\d{4}-(0[1-9]|1[0-2])")
MARCAS_INDISPONIVEL = ("servico-temporariamente-indisponivel", "erro.html")
RE_ARQUIVO = re.compile(r"[^/]+\.[A-Za-z0-9]{1,5}")
EXT_DINAMICA = (".aspx", ".asp", ".php", ".html", ".htm")
CAUDA_PDF = 2048


class CatalogoIlegivel(Exception):
    pass


class UsoErrado(Exception):
    pass


# ── configuração ────────────────────────────────────────────────────────────────────────────────────────────────────

def ler_config(caminho: Path) -> dict:
    try:
        cfg = json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise UsoErrado(f"configuração ilegível: {caminho} ({type(e).__name__})")
    if not isinstance(cfg, dict):
        raise UsoErrado(f"configuração ilegível: {caminho} (não é um objeto JSON)")
    listas = cfg.get("listas", [])
    hosts = cfg.get("hosts_conferiveis", HOSTS_PADRAO)
    base = cfg.get("linha_de_base", [])
    for nome, v in (("listas", listas), ("hosts_conferiveis", hosts), ("linha_de_base", base)):
        if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
            raise UsoErrado(f"configuração: `{nome}` precisa ser uma lista de textos")
    try:
        tempo = float(cfg.get("tempo_max_s", 30))
        tamanho = float(cfg.get("tamanho_max_mb", 30))
    except (TypeError, ValueError):
        raise UsoErrado("configuração: `tempo_max_s` e `tamanho_max_mb` precisam ser números")
    if tempo <= 0 or tamanho <= 0:
        raise UsoErrado("configuração: `tempo_max_s` e `tamanho_max_mb` precisam ser maiores que zero")
    return {"listas": listas, "hosts": {h.lower() for h in hosts}, "tempo": tempo, "tamanho_mb": tamanho,
            "teto": int(tamanho * (1 << 20)), "linha_de_base": set(base), "bruto": cfg}


def num(x: float) -> str:
    return f"{x:g}"


# ── catálogos e regras ──────────────────────────────────────────────────────────────────────────────────────────────

def celulas(linha: str) -> list:
    s = linha.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def ler_catalogo(caminho: Path, base: str) -> list:
    """[{id, documento, origem, sha, base}] de cada tabela com as colunas ID, Documento, Origem e SHA-256."""
    try:
        texto = caminho.read_text(encoding="utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        raise CatalogoIlegivel(f"{base}: {type(e).__name__}")
    linhas, fontes, achou = texto.split("\n"), [], False
    i = 0
    while i < len(linhas):
        l = linhas[i]
        if l.strip().startswith("|"):
            cab = [c.lower() for c in celulas(l)]
            if all(k in cab for k in ("id", "documento", "origem", "sha-256")):
                achou = True
                pos = {k: cab.index(k) for k in ("id", "documento", "origem", "sha-256")}
                i += 1
                if i < len(linhas) and re.fullmatch(r"\|?[\s:|-]+\|?", linhas[i].strip() or "x"):
                    i += 1
                while i < len(linhas) and linhas[i].strip().startswith("|"):
                    c = celulas(linhas[i])
                    if len(c) != len(cab):
                        raise CatalogoIlegivel(f"{base}: linha de tabela com {len(c)} colunas, esperadas {len(cab)}")
                    if c[pos["id"]]:
                        fontes.append({"id": c[pos["id"]], "documento": c[pos["documento"]],
                                       "origem": c[pos["origem"]], "sha": c[pos["sha-256"]].lower(), "base": base})
                    i += 1
                continue
        i += 1
    if not achou or not fontes:
        raise CatalogoIlegivel(f"{base}: nenhuma tabela com as colunas ID, Documento, Origem e SHA-256")
    return fontes


def frontmatter(texto: str) -> dict:
    """Subconjunto do YAML das regras: chave: valor no topo e uma camada de submapa (vigencia, fonte)."""
    texto = texto.replace("\r\n", "\n")
    if not texto.startswith("---\n"):
        return {}
    fim = texto.find("\n---", 4)
    if fim < 0:
        return {}
    out, pai = {}, None
    for l in texto[4:fim].split("\n"):
        if not l.strip() or l.lstrip().startswith("#"):
            continue
        m = re.match(r"^(\s*)([\w-]+):\s*(.*)$", l)
        if not m:
            continue
        ind, chave, valor = len(m.group(1)), m.group(2), m.group(3).strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'":
            valor = valor[1:-1]
        valor = None if valor in ("", "null", "~") else valor
        if ind == 0:
            if valor is None:
                out[chave], pai = {}, chave
            else:
                out[chave], pai = valor, None
        elif pai is not None and isinstance(out.get(pai), dict):
            out[pai][chave] = valor
    return out


def ler_regras(raiz: Path) -> list:
    """[{id, base, arquivo, fm}] das regras das bases nbc-*."""
    out = []
    for f in sorted(raiz.glob("sdd/kb/nbc-*/rules/*.md")):
        try:
            fm = frontmatter(f.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            fm = {}
        out.append({"id": fm.get("regra") or f.stem, "base": f.parent.parent.name, "arquivo": f, "fm": fm})
    return out


def fonte_da_regra(r: dict):
    f = r["fm"].get("fonte")
    return f.get("id") if isinstance(f, dict) else None


# ── download ────────────────────────────────────────────────────────────────────────────────────────────────────────

def endereco_conferivel(origem: str, hosts: set, sha: str):
    """O endereço a baixar, ou None quando a origem não tem arquivo estável no CFC.

    Arquivo estável (Decision 1, ACHADO-1): host do CFC, o catálogo guarda um SHA-256 de 64 hex e o último trecho do
    caminho é um nome de arquivo com extensão, sem `?` de consulta e sem ser página dinâmica. Página de lista, pasta
    cortada (termina em `/`), `detalhes_sre.aspx?…` e linha sem SHA ficam só no rodapé.
    """
    if not RE_SHA.fullmatch(sha or ""):
        return None
    o = origem.strip()
    m = RE_ARCHIVE.match(o)
    if m:
        o = m.group(1)
    try:
        partes = urllib.parse.urlsplit(o)
        host = (partes.hostname or "").lower()
    except ValueError:
        return None
    if partes.scheme not in ("http", "https") or host not in hosts:
        return None
    if partes.query or "?" in o:
        return None
    ultimo = partes.path.rsplit("/", 1)[-1]
    if not RE_ARQUIVO.fullmatch(ultimo) or ultimo.lower().endswith(EXT_DINAMICA):
        return None
    return o


def baixar(url: str, tempo: float, teto: int, guardar: bool) -> tuple:
    """(sha256 ou bytes | None, motivo | None). Nada vai ao disco; qualquer falha vira um motivo fixo."""
    inicio = time.monotonic()
    prazo = inicio + tempo
    passou = f"passou de {num(tempo)} s"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=tempo) as r:
            final = r.geturl() or url
            tipo = (r.headers.get("Content-Type") or "").lower()
            status = getattr(r, "status", None) or r.getcode()
            if status != 200:
                return None, f"o site respondeu HTTP {status}"
            if any(m in final.lower() for m in MARCAS_INDISPONIVEL):
                return None, 'o site respondeu "serviço indisponível"'
            if urllib.parse.urlsplit(url).path.lower().endswith(".pdf") and "html" in tipo:
                return None, "o site devolveu uma página em vez do PDF"
            anunciado = r.headers.get("Content-Length")
            eh_pdf = urllib.parse.urlsplit(url).path.lower().endswith(".pdf")
            h, n, partes, cabeca, cauda = hashlib.sha256(), 0, [], b"", b""
            ler = getattr(r, "read1", None) or r.read
            while True:
                bloco = ler(BLOCO)
                if time.monotonic() > prazo:
                    return None, passou
                if not bloco:
                    break
                n += len(bloco)
                if n > teto:
                    return None, f"arquivo acima de {num(teto / (1 << 20))} MB"
                h.update(bloco)
                if len(cabeca) < 5:
                    cabeca = (cabeca + bloco)[:5]
                cauda = (cauda + bloco)[-CAUDA_PDF:]
                if guardar:
                    partes.append(bloco)
            if anunciado is not None and anunciado.strip().isdigit() and int(anunciado) != n:
                return None, "o download veio incompleto"
            if n == 0:   # HTTP 200 sem corpo não é "mudou" (ACHADO-2)
                return None, "o site devolveu um arquivo vazio"
            if eh_pdf and cabeca != b"%PDF-":
                return None, "o site devolveu um arquivo que não é PDF"
            if eh_pdf and b"%%EOF" not in cauda:   # corpo cortado sem Content-Length (ACHADO-2)
                return None, "o PDF veio incompleto"
            return (b"".join(partes) if guardar else h.hexdigest()), None
    except urllib.error.HTTPError as e:
        return None, f"o site respondeu HTTP {e.code}"
    except urllib.error.URLError as e:
        if isinstance(e.reason, (socket.timeout, TimeoutError)):
            return None, passou
        return None, f"o site não respondeu ({type(e.reason).__name__})"
    except (socket.timeout, TimeoutError):
        return None, passou
    except Exception as e:   # qualquer falha da leitura é "não conferida", nunca "mudou" (AT-003)
        return None, f"o site não respondeu ({type(e).__name__})"


# ── listas do CFC ───────────────────────────────────────────────────────────────────────────────────────────────────

def chave(texto: str) -> str:
    sem = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    return re.sub(r"[^A-Z0-9]", "", sem.upper())


def decodifica(corpo: bytes) -> str:
    try:
        return corpo.decode("utf-8")
    except UnicodeDecodeError:
        return corpo.decode("latin-1")


def codigos(pagina: str) -> list:
    """Os códigos de norma da página, só os que casam RE_CODIGO, na ordem, sem repetição."""
    out, vistos = [], set()
    for bruto in RE_CODIGO_BRUTO.findall(pagina):
        c = html.unescape(urllib.parse.unquote(bruto)).strip()
        if not RE_CODIGO.fullmatch(c):
            continue
        if not RE_SIGLA.fullmatch(chave(c)):
            continue
        if c not in vistos:
            vistos.add(c)
            out.append(c)
    return out


def ler_listas(cfg: dict) -> tuple:
    """([(código, url da lista)], [(url, motivo)])."""
    achados, falhas = [], []
    for url in cfg["listas"]:
        if urllib.parse.urlsplit(url).scheme not in ("http", "https"):
            falhas.append((url, "o endereço da lista não é http(s)"))
            continue
        corpo, motivo = baixar(url, cfg["tempo"], cfg["teto"], guardar=True)
        if motivo is None:
            cs = codigos(decodifica(corpo))
            if not cs:
                motivo = "a lista não trouxe nenhum código"
            else:
                achados.extend((c, url) for c in cs)
        if motivo is not None:
            falhas.append((url, motivo))
    return achados, falhas


def sigla_sem_revisao(k: str) -> str:
    return re.sub(r"R\d+$", "", k)


# ── conferir ────────────────────────────────────────────────────────────────────────────────────────────────────────

def bases_nbc(raiz: Path) -> list:
    return sorted(p for p in (raiz / "sdd" / "kb").glob("nbc-*") if p.is_dir())


def item_fonte(g: dict, regras_por: dict) -> str:
    bases = sorted(g["bases"])
    regras = sorted({r for b in bases for r in regras_por.get((b, g["id"]), [])})
    txt_regras = ", ".join(regras[:MAX_REGRAS]) if regras else "nenhuma"
    if len(regras) > MAX_REGRAS:
        txt_regras += f" e mais {len(regras) - MAX_REGRAS}"
    return (f"- **{g['id']}** · {g['documento']} · bases: {', '.join(bases)} · regras: {txt_regras} · "
            f"{g['url']}")


def plural(n: int, um: str, varios: str) -> str:
    return f"{n} {um if n == 1 else varios}"


def cmd_conferir(a) -> int:
    raiz = Path(a.raiz)
    cfg = ler_config(Path(a.config) if a.config else CONFIG_PADRAO)
    mes = a.mes or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m")
    if not RE_MES.fullmatch(mes):
        raise UsoErrado(f"--mes precisa ser AAAA-MM: {mes}")

    # 1. catálogos (tudo lido antes de qualquer download: catálogo ilegível sai 2 sem ir à rede)
    bases = bases_nbc(raiz)
    if not bases:
        raise CatalogoIlegivel(f"nenhuma base sdd/kb/nbc-* em {raiz}")
    fontes = []
    for b in bases:
        cat = b / "fontes" / "CATALOGO.md"
        if not cat.is_file():
            raise CatalogoIlegivel(f"{b.name}: falta fontes/CATALOGO.md")
        fontes.extend(ler_catalogo(cat, b.name))
    regras_por = {}
    for r in ler_regras(raiz):
        fid = fonte_da_regra(r)
        if fid:
            regras_por.setdefault((r["base"], fid), []).append(r["id"])

    # 2. fontes: cada endereço baixado uma vez
    cache, grupos, sem_estavel, iguais = {}, {}, 0, 0
    for f in fontes:
        conferivel = endereco_conferivel(f["origem"], cfg["hosts"], f["sha"])
        if not conferivel:   # LegisWeb, CPC, pasta local, lista, página dinâmica, sem SHA: só no rodapé
            sem_estavel += 1
            continue
        url = conferivel
        if url not in cache:
            cache[url] = baixar(url, cfg["tempo"], cfg["teto"], guardar=False)
        sha, motivo = cache[url]
        esperado = f["sha"]
        if motivo is not None:
            estado = "nao"
        else:
            if sha != esperado:
                estado = "mudou"
            else:
                iguais += 1
                continue
        g = grupos.setdefault((estado, f["id"], url, motivo or ""),
                              {"id": f["id"], "documento": f["documento"], "url": url, "motivo": motivo,
                               "bases": set()})
        g["bases"].add(f["base"])
    mudou = [g for (e, *_), g in grupos.items() if e == "mudou"]
    nao = [g for (e, *_), g in grupos.items() if e == "nao"]

    # 3. listas: norma nova
    achados, falhas_listas = ler_listas(cfg)
    ids = {chave(f["id"]): f["id"] for f in fontes}
    siglas = {}
    for k, fid in ids.items():
        siglas.setdefault(sigla_sem_revisao(k), fid)
    cita = {}
    for f in fontes:
        cita.setdefault(f["id"], set()).add(f["base"])
    novas, vistas = [], set()
    for c, url in achados:
        k = chave(c)
        depois = chave(c.split("/", 1)[1])
        if k in cfg["linha_de_base"] or depois in ids or k in vistas:
            continue
        vistas.add(k)
        rev = siglas.get(sigla_sem_revisao(depois))
        novas.append((c, url, rev))

    n_nao = len(nao) + len(falhas_listas)
    resumo = (f"{iguais} igual(is) · {len(mudou)} mudou/mudaram · {len(novas)} nova(s) · {n_nao} não conferida(s) · "
              f"{sem_estavel} sem arquivo estável")
    if not mudou and not novas and not n_nao:
        print(f"RESULTADO: NADA A AVISAR — {resumo}")
        return EXIT_OK

    # 4. aviso: só códigos aceitos, ids e documentos do catálogo do repositório e motivos fixos deste script
    partes_titulo = []
    if mudou:
        partes_titulo.append(plural(len(mudou), "mudou", "mudaram"))
    if novas:
        partes_titulo.append(plural(len(novas), "nova", "novas"))
    if n_nao:
        partes_titulo.append(plural(n_nao, "não conferida", "não conferidas"))
    titulo = f"NBC: conferência de {mes} — " + " · ".join(partes_titulo)

    corpo = [f"Conferência mensal das fontes das bases NBC no site do CFC ({mes}).", ""]
    if mudou:
        corpo += ["## Mudou", "", "O arquivo do CFC tem SHA-256 diferente do catálogo.", ""]
        corpo += [item_fonte(g, regras_por) for g in sorted(mudou, key=lambda g: (g["id"], g["url"]))]
        corpo.append("")
    if novas:
        corpo += ["## É nova", "", "Código das listas do CFC que nenhum catálogo cita e que não está na linha de base.", ""]
        for c, url, rev in novas:
            linha = f"- `{c}`"
            if rev:
                linha += f" · revisão de {rev} (citada por {', '.join(sorted(cita.get(rev, [])))})"
            corpo.append(linha + f" · lista {url}")
        corpo.append("")
    if n_nao:
        corpo += ["## Não conferida", "", "Falha de acesso não é mudança: estas ficam para o próximo mês.", ""]
        por_motivo = {}
        for g in sorted(nao, key=lambda g: (g["id"], g["url"])):
            por_motivo.setdefault(g["motivo"], []).append(f"  - **{g['id']}** · {g['documento']} · {g['url']}")
        for url, motivo in falhas_listas:
            por_motivo.setdefault(motivo, []).append(f"  - lista {url}")
        for motivo, itens in por_motivo.items():
            corpo.append(f"- {motivo}:")
            corpo += itens
        corpo.append("")
    corpo += [f"{plural(sem_estavel, 'fonte sem arquivo estável fica', 'fontes sem arquivo estável ficam')} fora da "
              f"conferência (LegisWeb, CPC, pasta local, página de lista ou sem SHA-256).", "",
              f"Para atualizar: peça ao agente \"atualize as NBC a partir do aviso {mes}\". "
              f"O robô só lê o CFC; nada foi gravado na base.", ""]

    # N1 da revisão externa da release (rodada 4): sem gravar o aviso, sai com erro claro e sem exit 10 (o job falha
    # e o GitHub avisa o dono), nunca com erro do Python
    try:
        if a.aviso:
            Path(a.aviso).write_text("\n".join(corpo), encoding="utf-8")
        else:
            print("\n".join(corpo))
        if a.titulo:
            Path(a.titulo).write_text(titulo + "\n", encoding="utf-8")
        else:
            print(titulo)
    except OSError as e:
        print(f"RESULTADO: AVISO NÃO GRAVADO — {e.filename or 'arquivo'}: {e.strerror or e}")
        return EXIT_ILEGIVEL
    print(f"RESULTADO: AVISO — {resumo}")
    print(f"→ {titulo}")
    return EXIT_AVISO


# ── publicar ────────────────────────────────────────────────────────────────────────────────────────────────────────

def gh(args: list) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, encoding="utf-8", errors="replace",
                          stdin=subprocess.DEVNULL)


def cmd_publicar(a) -> int:
    try:
        titulo = Path(a.titulo).read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")[0].strip()
        Path(a.aviso).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise UsoErrado(f"aviso ou título ilegível ({type(e).__name__})")
    m = re.match(r"^NBC: conferência de (\d{4}-\d{2})\b", titulo)
    if not m:
        raise UsoErrado("o título não começa por \"NBC: conferência de AAAA-MM\"")
    prefixo = f"NBC: conferência de {m.group(1)}"
    try:
        r = gh(["issue", "list", "--state", "open", "--search", f"\"{prefixo}\" in:title", "--json", "number,title"])
    except OSError as e:
        print(f"RESULTADO: FALHOU — o gh não rodou ({type(e).__name__})\n→ instale o gh ou rode no workflow")
        return EXIT_REPROVADO
    if r.returncode != 0:
        print(f"RESULTADO: FALHOU — gh issue list saiu {r.returncode}\n{r.stderr.strip()}")
        return r.returncode
    try:
        lista = json.loads(r.stdout or "[]")
    except ValueError:
        print("RESULTADO: FALHOU — gh issue list não devolveu JSON")
        return EXIT_REPROVADO
    numero = next((str(i.get("number")) for i in lista if isinstance(i, dict)
                   and str(i.get("title", "")).startswith(prefixo) and str(i.get("number", "")).isdigit()), None)
    if numero:
        args = ["issue", "edit", numero, "--title", titulo, "--body-file", str(a.aviso)]
    else:
        args = ["issue", "create", "--title", titulo, "--body-file", str(a.aviso)]
    r = gh(args)
    if r.returncode != 0:
        print(f"RESULTADO: FALHOU — gh {' '.join(args[:2])} saiu {r.returncode}\n{r.stderr.strip()}")
        return r.returncode
    print(f"RESULTADO: {'ISSUE EDITADA #' + numero if numero else 'ISSUE ABERTA'} — {titulo}")
    if r.stdout.strip():
        print(r.stdout.strip())
    return EXIT_OK


# ── vigencias ───────────────────────────────────────────────────────────────────────────────────────────────────────

def data(v):
    try:
        return dt.date.fromisoformat(str(v)) if v else None
    except ValueError:
        return None


def cmd_vigencias(a) -> int:
    raiz = Path(a.raiz)
    if not bases_nbc(raiz):
        print(f"RESULTADO: SEM BASE — nenhuma sdd/kb/nbc-* em {raiz}")
        return EXIT_ILEGIVEL
    regras = ler_regras(raiz)
    por_id = {}
    for r in regras:
        por_id.setdefault(r["id"], []).append(r)
    substitutas = {}
    erros, pares = [], 0
    for r in regras:
        alvo = r["fm"].get("substitui")
        if not alvo:
            continue
        pares += 1
        nova = f"{r['id']} ({r['base']})"
        if alvo == r["id"]:
            erros.append(f"{nova} substitui a si mesma")
            continue
        antigas = por_id.get(alvo, [])
        if not antigas:
            erros.append(f"{nova} substitui {alvo}, que não existe nas bases NBC")
            continue
        substitutas.setdefault(alvo, []).append(r["id"])
        vig_nova = r["fm"].get("vigencia") if isinstance(r["fm"].get("vigencia"), dict) else {}
        de = data(vig_nova.get("de"))
        if de is None:
            erros.append(f"{nova} substitui {alvo}, mas não tem vigencia.de válida")
            continue
        vespera = de - dt.timedelta(days=1)
        for antiga in antigas:
            vig = antiga["fm"].get("vigencia") if isinstance(antiga["fm"].get("vigencia"), dict) else {}
            ate = data(vig.get("ate"))
            if ate != vespera:
                erros.append(f"{alvo} ({antiga['base']}) fecha em {vig.get('ate') or 'null'}, e a véspera de "
                             f"{r['id']} é {vespera.isoformat()}")
    for alvo, novas in sorted(substitutas.items()):
        if len(novas) > 1:
            erros.append(f"{alvo} é substituída por mais de uma regra: {', '.join(sorted(novas))}")
    if erros:
        for e in erros:
            print(f"✗ {e}")
        print(f"RESULTADO: VIGENCIAS COM ERRO — {len(erros)} problema(s) em {pares} par(es)")
        print("→ a regra antiga fecha (vigencia.ate) na véspera do vigencia.de da nova, e só uma nova a substitui")
        return EXIT_REPROVADO
    print(f"RESULTADO: VIGENCIAS OK — {pares} par(es) conferido(s)")
    return EXIT_OK


# ── linha-de-base ───────────────────────────────────────────────────────────────────────────────────────────────────

def cmd_linha_de_base(a) -> int:
    caminho = Path(a.config) if a.config else CONFIG_PADRAO
    cfg = ler_config(caminho)
    achados, falhas = ler_listas(cfg)
    if falhas:
        for url, motivo in falhas:
            print(f"✗ lista {url}: {motivo}")
        print("RESULTADO: LINHA DE BASE NÃO GRAVADA — uma lista falhou; a foto ficaria incompleta")
        print("→ rode de novo quando o site do CFC responder")
        return EXIT_REPROVADO
    bruto = dict(cfg["bruto"])
    bruto["linha_de_base"] = sorted({chave(c) for c, _ in achados})
    caminho.write_text(json.dumps(bruto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"RESULTADO: LINHA DE BASE GRAVADA — {len(bruto['linha_de_base'])} código(s) de "
          f"{len(cfg['listas'])} lista(s)")
    return EXIT_OK


# ── principal ───────────────────────────────────────────────────────────────────────────────────────────────────────

class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise UsoErrado(message)


def main(argv=None) -> int:
    p = Parser(prog="nbc_cfc.py", description="Conferência das fontes das bases NBC no site do CFC.")
    sub = p.add_subparsers(dest="verbo")
    c = sub.add_parser("conferir")
    c.add_argument("raiz")
    c.add_argument("--aviso")
    c.add_argument("--titulo")
    c.add_argument("--config")
    c.add_argument("--mes")
    pb = sub.add_parser("publicar")
    pb.add_argument("--aviso", required=True)
    pb.add_argument("--titulo", required=True)
    v = sub.add_parser("vigencias")
    v.add_argument("raiz")
    lb = sub.add_parser("linha-de-base")
    lb.add_argument("raiz")
    lb.add_argument("--config")
    try:
        a = p.parse_args(argv)
        if a.verbo == "conferir":
            return cmd_conferir(a)
        if a.verbo == "publicar":
            return cmd_publicar(a)
        if a.verbo == "vigencias":
            return cmd_vigencias(a)
        if a.verbo == "linha-de-base":
            return cmd_linha_de_base(a)
        raise UsoErrado("verbo: conferir · publicar · vigencias · linha-de-base")
    except UsoErrado as e:
        print(f"RESULTADO: USO — {e}\n→ python3 -I scripts/nbc_cfc.py --help")
        return EXIT_USO
    except CatalogoIlegivel as e:
        print(f"RESULTADO: CATÁLOGO ILEGÍVEL — {e}\n→ corrija a tabela do fontes/CATALOGO.md da base")
        return EXIT_ILEGIVEL


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n. Saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
