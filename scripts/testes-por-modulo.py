#!/usr/bin/env python3
"""Roda a suíte de tests/ módulo a módulo, por classe de teste, cada uma num processo próprio, com teto, tempo e contagem.

F16W: no Windows (Git Bash + Python nativo) a suíte inteira não cabe num job só, e um módulo pendurado comia o
teto do job inteiro sem dizer qual era. Aqui a unidade é a classe de teste (`modulo.Classe`, lida pelo próprio
unittest, que vê também os testes herdados): cada uma tem o seu teto, a sua linha no relatório e a sua saída
guardada, e um módulo grande (test_sdd_open) se espalha por várias fatias; classe com mais de 8 testes, ou mais que o
limite dela em GRUPO_DA_CLASSE, vira partes (`modulo.Classe[1de3]`). Módulo que nem importa vira uma unidade
inteira, para o erro aparecer. A suíte se divide em fatias estáveis (--fatia I/N) para rodar em jobs paralelos.

Uso (de quem mantém o pacote; o `init` não copia scripts/ para o projeto do aluno):
  python3 scripts/testes-por-modulo.py [--fatia I/N] [--teto-unidade S] [--paralelo K] [--saida DIR]
                                       [--so a,b] [--pasta DIR] [--lista]
  --fatia I/N       roda só a fatia I de N (1 ≤ I ≤ N); as fatias saem do tempo esperado de cada unidade, sempre iguais
  --teto-unidade S  segundos por unidade (padrão 900); estourou ⇒ ela é morta, com os filhos, e conta como TETO
  --paralelo K      unidades ao mesmo tempo (padrão 1)
  --saida DIR       grava a saída inteira de cada unidade em DIR/<unidade>.log e o resumo em DIR/resumo.tsv
  --so a,b          só estes módulos (test_x), classes (test_x.Classe, com as partes) ou unidades, sem fatiar
  --pasta DIR       a pasta dos testes (padrão: tests/ ao lado deste script)
  --lista           só imprime as unidades da fatia, uma por linha, e sai 0
Exit: 0 todas as unidades verdes · 1 alguma falhou, deu erro ou bateu no teto · 64 uso.
"""
from __future__ import annotations

import contextlib
import io
import math
import os
import re
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
NO_WINDOWS = os.name == "nt"
RAN = re.compile(r"^Ran (\d+) tests? in ([\d.]+)s", re.M)
FINAL = re.compile(r"^(OK|FAILED)(?: \(([^)]*)\))?\s*$", re.M)
QUEDA = re.compile(r"^(FAIL|ERROR): (\S+) \(([^)]+)\)", re.M)


def uso(msg: str) -> int:
    print("🛑 testes-por-modulo: " + msg, file=sys.stderr)
    print((__doc__ or "").split("Uso", 1)[1].split("Exit:", 1)[0].rstrip(), file=sys.stderr)
    print("RESULTADO: ERRO DE USO", file=sys.stderr)
    return 64


def _folhas(suite):
    for t in suite:
        if isinstance(t, unittest.TestSuite):
            yield from _folhas(t)
        else:
            yield t


GRUPO = 8   # testes por unidade, no máximo: uma classe maior se divide em partes (avaliador, ciclos 1 e 2: com 12,
#             test_claude_adapter.Projeto levou 154 s no Mac, ~600 s no Windows: o teto da unidade)
# Classes cujos testes são lentos demais para partes de GRUPO: no Windows, cada uma já teve parte perto ou acima de 400 s,
# para um teto de 600 s (F87 s3 e F105). Com 2 testes por parte, a pior fica em cerca de 340 s. Só elas mudam, para não
# aumentar os processos do resto da suíte.
GRUPO_DA_CLASSE = {
    "test_claude_adapter.Projeto": 2,
    "test_f17c_gerador.ModoWeb": 2,
    "test_f17c_textos.ModoWebGerado": 2,
    "test_f22_upgrade.ComRegistro": 2,
    "test_f22_upgrade.SemRegistro": 2,
    "test_f51_assinatura.AT006_NaoConferida": 2,
    "test_gerar_starter.Gera": 2,
    "test_gerar_starter.SkillDeModo": 2,
    "test_sdd_open.Projeto": 2,
}
# Segundos por teste no Windows das classes lentas (30 s ou mais), pelo pior tempo de 12 execuções do publish-gate de
# 31/12/2026 a 02/01/2027 (F105). Serve só para repartir as fatias: pelo número de testes, as partes lentas caíam juntas e
# uma fatia chegou a 44 dos 45 min. Para atualizar: segundos ÷ testes da parte, no resumo.tsv dos artefatos.
SEGUNDOS_DA_CLASSE = {
    "test_alarme.TestCopiaGerada": 44,
    "test_apoio_ambiente.Ambiente": 70,
    "test_claude_adapter.Projeto": 52,
    "test_contexto_lint.Sabotagem": 35,
    "test_drive.SelfTest": 78,
    "test_f13_textos.Instalacao": 160,
    "test_f16w2_processos.Contagem": 46,
    "test_f17b_passo0.Gerador": 40,
    "test_f17c_gerador.ModoWeb": 75,
    "test_f17c_passo0.ExemploNoStarter": 70,
    "test_f17c_textos.ModoWebGerado": 54,
    "test_f17c_textos.UmJeitoSoDePasta": 64,
    "test_f19_textos.NoProjeto": 45,
    "test_f21_textos.NoProjeto": 51,
    "test_f22_upgrade.ComRegistro": 100,
    "test_f22_upgrade.SemRegistro": 74,
    "test_f22_versao.AvisoNoDoctor": 33,
    "test_f22_versao.HooksDeOutraWorktree": 40,
    "test_f22_versao.StarterSemOAviso": 66,
    "test_f26_marca_starter.Marca": 37,
    "test_f26_marca_starter.OpenSemMarca": 44,
    "test_f30_starter.AT008Starter": 66,
    "test_f30_textos_s2.AT015Starter": 66,
    "test_f30_textos_s3.AT022Starter": 70,
    "test_f33s2_roadmap_ligacao.AT008_Starter": 64,
    "test_f33s3_roadmap_quadro.AT006_Starter": 63,
    "test_f41_custo_da_frente.AT005SemRegressao": 262,
    "test_f51_assinatura.AT004_Conferida": 84,
    "test_f51_assinatura.AT005_Reprovada": 64,
    "test_f51_assinatura.AT006_NaoConferida": 96,
    "test_f55_assinatura_instalacao.AT001_InstalarPelosDocumentos": 66,
    "test_f55_assinatura_instalacao.AT002_AtualizarPelosDocumentos": 35,
    "test_f55_assinatura_instalacao.AT005_InitConfere": 102,
    "test_f55_assinatura_instalacao.AT006_Reprova": 47,
    "test_f55_assinatura_instalacao.AT007_NaoConferida": 38,
    "test_f55_assinatura_instalacao.AT008_VeioDaMainComArquivosIguais": 159,
    "test_f55_assinatura_instalacao.AT009_VeioDaMainComArquivosNaoPublicados": 58,
    "test_f55_assinatura_instalacao.AT011_NaoRegressao": 34,
    "test_f55_assinatura_verificar.AT001_LinhaGravadoNoRegistro": 39,
    "test_f55_assinatura_verificar.AT006_VerificarComDiferenca": 36,
    "test_f55_assinatura_verificar.AT008_VerificarReprovado": 34,
    "test_f60_chave_secreta.AT002Publicacao": 34,
    "test_f63_seguranca_plataforma.AT003GabaritoCloudflare": 43,
    "test_f63_seguranca_plataforma.AT004ComportamentosPortados": 44,
    "test_f73_upgrade_atrasado.PacoteAtrasado": 112,
    "test_f73_upgrade_atrasado.SaltoDaV2472": 120,
    "test_f87_motor_comum.Adaptadores": 66,
    "test_f88_s3_interfaces_recuperacao.AT007Gerado": 63,
    "test_gerar_starter.CaminhoDoIniciante": 64,
    "test_gerar_starter.Gera": 81,
    "test_gerar_starter.Lint": 56,
    "test_gerar_starter.SkillDeModo": 103,
    "test_gerar_starter.Trava": 65,
    "test_prompt_drift_scan.AutoTeste": 42,
    "test_sdd_open.Hooks": 37,
    "test_sdd_open.Projeto": 77,
    "test_testes_por_modulo.SuiteReal": 30,
}
SEGUNDOS_COMUM = 3   # por teste, na classe fora da lista: a média medida é cerca de 2; com 3 a previsão errou menos


def peso(unidade: str, testes: int) -> int:
    """Quanto a unidade deve demorar no Windows, em segundos. Uma parte pesa pela classe dela."""
    return testes * SEGUNDOS_DA_CLASSE.get(unidade.split("[", 1)[0], SEGUNDOS_COMUM)


def unidades(pasta: Path) -> list:
    """(unidade, alvos do unittest, nº de testes), em ordem de nome. Unidade = `modulo.Classe` pelo id dos testes; a classe herdada
    de outro módulo conta uma vez só, no módulo dela. Classe com mais de GRUPO testes (ou do limite dela em GRUPO_DA_CLASSE) vira `modulo.Classe[ideN]`, cada
    parte com os ids dela, em ordem. Módulo que não importa = o próprio módulo, com ele mesmo de alvo."""
    sys.path.insert(0, str(pasta))
    cont, vistos = {}, set()
    for p in sorted(pasta.glob("test_*.py")):
        try:
            # o que o módulo imprime ao ser importado não pode sujar o --lista; um sys.exit na importação não pode
            # derrubar o executor: o processo da unidade mostra o erro
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                ids = [t.id() for t in _folhas(unittest.defaultTestLoader.loadTestsFromName(p.stem))]
        except (Exception, SystemExit):  # noqa: BLE001
            ids = None
        if ids is None or any(i.startswith("unittest.") for i in ids):
            cont[p.stem] = None
            continue
        for i in ids:
            if i in vistos:   # a classe importada por outro módulo traz os mesmos ids: contam uma vez (revisão R3)
                continue
            vistos.add(i)
            cont.setdefault(i.rsplit(".", 1)[0], []).append(i)
    saida = []
    for k, ids in cont.items():
        if ids is None:
            saida.append((k, [k], 1))
        elif len(ids) <= GRUPO_DA_CLASSE.get(k, GRUPO):
            saida.append((k, [k], len(ids)))
        else:
            ids = sorted(ids)
            n = -(-len(ids) // GRUPO_DA_CLASSE.get(k, GRUPO))
            # partes de tamanho parecido (não 12 + resto), para o peso não ficar torto
            tam = -(-len(ids) // n)
            for j in range(n):
                parte = ids[j * tam:(j + 1) * tam]
                saida.append(("%s[%dde%d]" % (k, j + 1, n), parte, len(parte)))
    return sorted(saida)


def fatiar(mods: list, n: int) -> list:
    """N listas de nomes. Maior primeiro, cada um na fatia mais leve (empate: a de menor índice): estável."""
    cargas = [0] * n
    fatias = [[] for _ in range(n)]
    for nome, peso in sorted(mods, key=lambda m: (-m[1], m[0])):
        i = min(range(n), key=lambda k: (cargas[k], k))
        fatias[i].append(nome)
        cargas[i] += max(peso, 1)
    return [sorted(f) for f in fatias]


def contar(saida: str) -> dict:
    """Lê o fim de `python -m unittest -v`: testes, falhas, erros, pulados e os nomes que caíram."""
    c = {"testes": 0, "falhas": 0, "erros": 0, "pulados": 0, "final": "", "quedas": []}
    m = RAN.findall(saida)
    if m:
        c["testes"] = int(m[-1][0])
    f = FINAL.findall(saida)
    if f:
        c["final"] = f[-1][0]
        for parte in (f[-1][1] or "").split(","):
            k, _, v = parte.strip().partition("=")
            if v.isdigit():
                chave = {"failures": "falhas", "errors": "erros", "skipped": "pulados"}.get(k)
                if chave:
                    c[chave] += int(v)
    for t, nome, cls in QUEDA.findall(saida):
        # Python 3.9: "(modulo.Classe)"; 3.11+: "(modulo.Classe.teste)"
        if cls.endswith("." + nome):
            cls = cls[: -len(nome) - 1]
        c["quedas"].append("%s %s.%s" % (t, cls.rsplit(".", 1)[-1], nome))
    return c


def matar_arvore(p: subprocess.Popen) -> None:
    """Mata o processo e os filhos. No Windows, sinal de grupo não existe: taskkill /T leva a árvore (LM-016)."""
    try:
        if NO_WINDOWS:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=60)
        else:
            os.killpg(p.pid, signal.SIGKILL)
    except Exception:  # noqa: BLE001 — já morto, ou sem taskkill: o kill abaixo ainda tenta
        pass
    try:
        p.kill()
    except Exception:  # noqa: BLE001
        pass


def rodar(nome: str, alvos: list, pasta: Path, teto: float) -> dict:
    """Roda um módulo. A saída vai para um arquivo, não para um pipe: um neto vivo segurando o pipe prenderia
    a leitura além do teto (o mesmo defeito do vigia do checar.sh no Windows)."""
    # A unidade vê o ambiente do aluno: sem PYTHONIOENCODING (nem o que viria de fora), como o Sandbox de
    # tests/apoio.py. Pôr UTF-8 aqui faria verde, no Windows, o teste que chama um script que quebra no cp1252 do
    # Git Bash (raio de impacto). A saída da unidade é lida em UTF-8 com errors="replace", sem depender disso.
    env = {k: v for k, v in os.environ.items() if k != "PYTHONIOENCODING"}
    env["PYTHONUNBUFFERED"] = "1"
    inicio = time.monotonic()
    with tempfile.TemporaryFile() as out:
        extra = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if NO_WINDOWS else {"start_new_session": True}
        p = subprocess.Popen([sys.executable, "-B", "-m", "unittest", "-v", *alvos], cwd=str(pasta), env=env,
                             stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, **extra)
        estourou = False
        try:
            rc = p.wait(timeout=teto)
        except subprocess.TimeoutExpired:
            estourou = True
            matar_arvore(p)
            try:
                rc = p.wait(timeout=60)
            except subprocess.TimeoutExpired:
                rc = -9
        out.seek(0)
        # \r\n do Windows vira \n: gravado em modo texto lá, o log ficava com \r\r\n (1ª medição da F16W)
        texto = re.sub(r"\r+\n", "\n", out.read().decode("utf-8", errors="replace"))   # \r\r\n também (CI do PR, F16W2)
    c = contar(texto)
    c.update(nome=nome, rc=rc, segundos=time.monotonic() - inicio, saida=texto)
    if estourou:
        c["estado"] = "TETO"
    elif rc == 0 and c["final"] == "OK":
        c["estado"] = "OK"
    elif c["final"] == "FAILED":
        c["estado"] = "FALHOU"
    else:
        c["estado"] = "ERRO"   # não chegou ao resumo do unittest (processo morto, sys.exit na importação); o import
        #                        quebrado o unittest relata como FAILED (errors=1): sai FALHOU, com o _FailedTest
    return c


def linha(c: dict) -> str:
    return "%-44s %-6s testes=%-4d falhas=%-3d erros=%-3d pulados=%-3d %7.1fs" % (
        c["nome"], c["estado"], c["testes"], c["falhas"], c["erros"], c["pulados"], c["segundos"])


def main(argv: list) -> int:
    fatia, n, teto, paralelo, saida, so, pasta, lista = 1, 1, 900.0, 1, None, None, RAIZ / "tests", False
    it = iter(argv)
    try:
        for a in it:
            if a == "--fatia":
                v = next(it)
                m = re.fullmatch(r"(\d+)/(\d+)", v)
                if not m or not 1 <= int(m.group(1)) <= int(m.group(2)) <= 1000:   # avaliador, ciclo 2, B3
                    return uso("--fatia espera I/N com 1 ≤ I ≤ N ≤ 1000, veio %r" % v)
                fatia, n = int(m.group(1)), int(m.group(2))
            elif a == "--teto-unidade":
                teto = float(next(it))
                if not math.isfinite(teto) or teto <= 0:   # nan e inf também (avaliador, ciclo 1, A1)
                    return uso("--teto-unidade espera segundos > 0")
            elif a == "--paralelo":
                paralelo = int(next(it))
                if paralelo < 1:
                    return uso("--paralelo espera um inteiro ≥ 1")
            elif a == "--saida":
                saida = Path(next(it))
            elif a == "--so":
                so = [x for x in next(it).split(",") if x]
            elif a == "--pasta":
                pasta = Path(next(it))
            elif a == "--lista":
                lista = True
            else:
                return uso("argumento desconhecido: %s" % a)
    except StopIteration:
        return uso("falta o valor de %s" % a)
    except ValueError:
        return uso("valor que não é número em %s" % a)
    if not pasta.is_dir():
        return uso("pasta de testes não existe: %s" % pasta)
    if not any(pasta.glob("test_*.py")):
        return uso("nenhum test_*.py em %s" % pasta)
    todos = unidades(pasta)
    nomes = [u for u, _, _ in todos]
    alvos = {u: a for u, a, _ in todos}
    pesos = {u: k for u, _, k in todos}

    def casa(u, x):   # x é um módulo, uma classe (pega as partes dela) ou a unidade exata
        return u == x or u.startswith(x + ".") or u.startswith(x + "[")

    if so is not None:
        fora = [x for x in so if not any(casa(u, x) for u in nomes)]
        if fora:
            return uso("módulo ou unidade inexistente: %s" % ", ".join(fora))
        escolhidos = [u for u in nomes if any(casa(u, x) for x in so)]
    else:
        escolhidos = fatiar([(u, peso(u, pesos[u])) for u in nomes], n)[fatia - 1]
    if lista:   # a lista de uma fatia vazia é informação: sai 0 sem linha
        if escolhidos:
            print("\n".join(escolhidos))
        return 0
    if not escolhidos:   # rodar nada não pode sair verde: verde com 0 testes não prova nada (avaliador, A4)
        return uso("a seleção ficou vazia: nenhuma unidade para rodar")

    print("fatia %d/%d: %d unidade(s), %d teste(s); teto por unidade %ds; paralelo %d"
          % (fatia, n, len(escolhidos), sum(pesos[x] for x in escolhidos), teto, paralelo), flush=True)
    if saida:
        saida.mkdir(parents=True, exist_ok=True)
    trava = threading.Lock()
    feitos = []

    def um(nome):
        c = rodar(nome, alvos[nome], pasta, teto)
        with trava:
            feitos.append(c)
            print(linha(c), flush=True)
            for q in c["quedas"]:
                print("    " + q, flush=True)
            if c["estado"] in ("TETO", "ERRO"):
                for ult in c["saida"].strip().splitlines()[-8:]:
                    print("    | " + ult, flush=True)
            if saida:
                with open(str(saida / (nome + ".log")), "w", encoding="utf-8", newline="\n") as f:
                    f.write(c["saida"])

    inicio = time.monotonic()
    with ThreadPoolExecutor(max_workers=paralelo) as ex:
        list(ex.map(um, escolhidos))
    feitos.sort(key=lambda c: c["nome"])
    tot = {k: sum(c[k] for c in feitos) for k in ("testes", "falhas", "erros", "pulados")}
    ruins = [c for c in feitos if c["estado"] != "OK"]
    if saida:
        cab = "unidade\testado\ttestes\tfalhas\terros\tpulados\tsegundos\n"
        (saida / "resumo.tsv").write_text(cab + "".join(
            "%s\t%s\t%d\t%d\t%d\t%d\t%.1f\n" % (c["nome"], c["estado"], c["testes"], c["falhas"], c["erros"],
                                                c["pulados"], c["segundos"]) for c in feitos), encoding="utf-8")
    print("total: %d unidade(s), %d teste(s): %d falha(s), %d erro(s), %d pulado(s) em %.1fs"
          % (len(feitos), tot["testes"], tot["falhas"], tot["erros"], tot["pulados"], time.monotonic() - inicio))
    if ruins:
        print("unidades com problema: " + ", ".join("%s (%s)" % (c["nome"], c["estado"]) for c in ruins))
        print("RESULTADO: VERMELHO")
        return 1
    print("RESULTADO: VERDE")
    return 0


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe (o Git Bash do aluno) é cp1252 e o print troca \n por \r\n: o ✅ e o "ç"
    # quebrariam o script, e o bash que captura a saída veria um \r a mais. Saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
