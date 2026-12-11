"""F33, fatia S3: o quadro e a ligação com fora.

`roadmap.sh quadro` (K1, K8), `--json` no estado e no quadro (K2), a chave `apetite` no leitor e no gravador (K7), a
fase da fatia aberta numa branch nova (achado da abertura) e o publicador `roadmap-publicar.sh` com as chamadas nas
skills (K3, K4). AT-001 a AT-009 do DEFINE_F33S3_ROADMAP_QUADRO; o AT-010 é o Verify Gate.
"""
from __future__ import annotations

import json
import os
import re
import socket
import sys
import time
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, SEM_SINAL, WINDOWS, caminho_neutro
import test_f33_roadmap
import test_f33s2_roadmap_ligacao
import test_gerar_starter

LER = str(RAIZ / "sdd" / "bin" / "roadmap.sh")
PUBLICAR = str(RAIZ / "sdd" / "bin" / "roadmap-publicar.sh")
SKILLS = RAIZ / ".agents" / "skills"

TOPO = {"formato", "comando", "fila", "corte", "proximo", "referencias_quebradas", "resumo", "frentes"}
FILA_CHAVES = {"ref", "commit", "data", "ensaio"}
FRENTE = {"id", "nome", "posicao", "estado", "coluna", "fase", "features", "depois_de", "espera", "branch", "onde",
          "ultimo_movimento", "fatias", "proxima", "por_que", "decisao", "apetite", "prioridade", "esforco", "ficha",
          "cadastro", "conclusao", "investigacao", "codigos"}   # F40 e F59 s2: só acréscimo
SECAO = re.compile(r"^(NÃO INICIADO|PRÓXIMO|EM ANDAMENTO|PUBLICADO) \((\d+)\)$")


def ler(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def lugar(s: str) -> str:
    """O lugar, não a grafia: no Windows o pwd do Git Bash dá /d/a/…, e o Python, D:\\a\\… (CI da v2.33.0)."""
    return caminho_neutro(s) if WINDOWS else os.path.realpath(s)


class Base(test_f33_roadmap.Base):
    """Repositório `repo` com a main (molde da S1); `rm` roda o roadmap.sh e devolve stdout+stderr juntos."""

    def le(self, *args: str, cwd: Path | None = None) -> tuple[int, str, str]:
        return self.roda([BASH, LER, *args], cwd or self.r)

    def json_de(self, *args: str, cwd: Path | None = None) -> tuple[int, dict | None, str, str]:
        rc, out, err = self.le(*args, cwd=cwd)
        try:
            doc = json.loads(out) if out.strip() else None
        except ValueError:
            doc = None
        return rc, doc, out, err

    def quadro(self, out: str) -> dict:
        """{seção: [(marcado, id)]} e a linha das descartadas."""
        secoes, atual = {}, None
        for linha in out.splitlines():
            m = SECAO.match(linha)
            if m:
                atual = m.group(1)
                secoes[atual] = {"n": int(m.group(2)), "itens": []}
                continue
            if atual and (linha.startswith("▶ ") or linha.startswith("  ")) and linha.strip() not in ("—", ""):
                partes = linha[2:].split(" ")
                secoes[atual]["itens"].append((linha.startswith("▶ "), partes[0]))
            elif atual and not linha.startswith(" ") and not linha.startswith("▶"):
                atual = None
        return secoes


FILA_SEM_ABERTA = """formato: 1

## F5 Cinco
- features: F5_CINCO

## F1 Um
- features: F1_UM

## F2 Dois
- depois de: F1
- features: F2_DOIS

## F3 Tres
- features: F3_TRES
- decisao: descartada 2026-11-20, saiu do plano
"""


# ======================================================================================================================
class AT001_Quadro(Base):
    def montar(self, fila: str = FILA_SEM_ABERTA) -> None:
        self.ledger("F5_CINCO", "s1", "v1.0.0", "shipado")
        self.fila(fila)

    def test_colunas_e_fronteira_do_proximo(self):
        self.montar()
        rc, out, err = self.le("quadro")
        self.assertEqual(rc, 0, out + err)
        q = self.quadro(out)
        esperado = {"NÃO INICIADO": [(False, "F2")], "PRÓXIMO": [(True, "F1")], "EM ANDAMENTO": [],
                    "PUBLICADO": [(False, "F5")]}
        ok = 0
        for secao, itens in esperado.items():
            with self.subTest(secao=secao):
                self.assertIn(secao, q, out)
                self.assertEqual(q[secao]["itens"], itens, out)
                self.assertEqual(q[secao]["n"], len(itens), out)
                ok += 1
        self.assertEqual(list(q), ["NÃO INICIADO", "PRÓXIMO", "EM ANDAMENTO", "PUBLICADO"], "ordem das colunas")
        self.assertRegex(out, r"(?m)^Descartadas: F3 \(2026-11-20\)")
        self.assertIn("RESULTADO: OK", out)
        print("AT-001 colunas sem aberta (PASS %d · FAIL %d)" % (ok, len(esperado) - ok))

    def test_aberta_pelo_k6_fica_em_andamento_e_proximo_vazio(self):
        fila = FILA_SEM_ABERTA + "\n## F4 Quatro\n- features: F4_QUATRO\n"
        self.doc("sdd/features/DEFINE_F4_QUATRO.md")
        self.montar(fila)
        rc, out, err = self.le("quadro")
        self.assertEqual(rc, 0, out + err)
        q = self.quadro(out)
        self.assertEqual(q["PRÓXIMO"]["itens"], [], out)
        self.assertEqual(q["EM ANDAMENTO"]["itens"], [(True, "F4")], out)
        self.assertEqual(q["NÃO INICIADO"]["itens"], [(False, "F1"), (False, "F2")], out)
        self.assertIn("há frente aberta abaixo de F1", out)
        print("AT-001 aberta pelo K6 (PASS 4 · FAIL 0)")

    def test_cada_frente_no_estado_que_o_estado_da(self):
        fila = FILA_SEM_ABERTA + "\n## F4 Quatro\n- features: F4_QUATRO\n"
        self.doc("sdd/features/DEFINE_F4_QUATRO.md")
        self.montar(fila)
        _, est, _ = self.le("estado")
        _, out, _ = self.le("quadro")
        q = self.quadro(out)
        coluna_de = {i: s for s, v in q.items() for _, i in v["itens"]}
        por_estado = {"sem começar": ("NÃO INICIADO", "PRÓXIMO"), "aberta": ("EM ANDAMENTO",), "encerrada": ("PUBLICADO",)}
        ok = n = 0
        for m in re.finditer(r"(?m)^(?:▶ |  )\d+\. (\w+) \S+ — (sem começar|aberta|encerrada)", est):
            if m.group(1) == "F3":
                continue
            n += 1
            with self.subTest(frente=m.group(1)):
                self.assertIn(coluna_de.get(m.group(1)), por_estado[m.group(2)], out)
                ok += 1
        self.assertEqual(n, 4)
        print("AT-001 quadro = estado (PASS %d · FAIL %d)" % (ok, n - ok))

    def test_descartada_com_worktree_aberta_aparece_no_rodape(self):
        # revisão do código, item 2: a descartada com worktree não some do quadro
        self.montar(FILA_SEM_ABERTA.replace("- features: F3_TRES\n", "- features: F3_TRES\n- branch: f3\n"))
        self.worktree("f3", "f3")
        rc, out, err = self.le("quadro")
        self.assertEqual(rc, 0, out + err)
        self.assertRegex(out, r"(?m)^Descartadas: F3 \(2026-11-20, worktree f3 ainda aberta: feche-a\)")
        print("AT-001 descartada com worktree (PASS 1 · FAIL 0)")

    def test_json_antes_do_comando_nao_vaza(self):
        # revisão do código, item 4
        self.montar()
        rc, out, err = self.le("--json", "quadro")
        self.assertEqual(rc, 0, err)
        self.assertEqual(json.loads(out)["comando"], "quadro")
        rc, out, err = self.le("--json", "nada")
        self.assertEqual((rc, out), (64, ""))
        print("AT-001 --json antes do comando (PASS 3 · FAIL 0)")

    def test_exits_iguais_ao_estado(self):
        casos = [("sem fila", None, 11), ("malformada", "formato: 1\n\n## F1 Um\n- prazo: x\n", 2),
                 ("sem frentes", "formato: 1\n", 10)]
        ok = 0
        for nome, fila, esperado in casos:
            with self.subTest(caso=nome):
                if fila is not None:
                    self.fila(fila)
                rc, out, err = self.le("quadro")
                self.assertEqual(rc, esperado, out + err)
                rc2, _, _ = self.le("estado")
                self.assertEqual(rc2, esperado)
                ok += 1
        print("AT-001 exits (PASS %d · FAIL %d)" % (ok, len(casos) - ok))


# ======================================================================================================================
class AT002_Json(Base):
    def setUp(self):
        super().setUp()
        self.ledger("F5_CINCO", "s1", "v1.0.0", "shipado")
        self.fila(FILA_SEM_ABERTA)

    def test_documento_unico_formato_1(self):
        rc, doc, out, err = self.json_de("estado", "--json")
        self.assertEqual(rc, 0, err)
        self.assertIsNotNone(doc, "stdout não é JSON: " + out[:300])
        rc, doc2, _, err2 = self.json_de("quadro", "--json")
        self.assertEqual(rc, 0, err2)
        self.assertIsNotNone(doc2)
        verificacoes = [
            (doc["formato"], 1), (doc["comando"], "estado"), (doc2["comando"], "quadro"),
            (dict(doc, comando=None), dict(doc2, comando=None)),
            ([f["id"] for f in doc["frentes"]], ["F5", "F1", "F2", "F3"]),
            ([f["coluna"] for f in doc["frentes"]], ["publicado", "proximo", "depois", "descartada"]),
            ([f["estado"] for f in doc["frentes"]], ["encerrada", "sem_comecar", "sem_comecar", "encerrada"]),
            ([f["posicao"] for f in doc["frentes"]], [1, 2, 3, 4]),
            (doc["proximo"]["id"], "F1"), (doc["proximo"]["acao"], "Brainstorm"),
            (doc["frentes"][0]["fase"], "release"), (doc["frentes"][1]["fase"], None),
            (doc["frentes"][0]["fatias"], [{"slice": "s1", "rotulo": "v1.0.0", "estado": "shipado", "codigo": "F5.1/s1"}]),
            (doc["frentes"][2]["depois_de"], ["F1"]), (doc["frentes"][2]["espera"], [{"id": "F1", "descartada": False}]),
            (doc["frentes"][3]["decisao"], {"tipo": "descartada", "data": "2026-11-20", "motivo": "saiu do plano"}),
            (doc["resumo"], {"abertas": 0, "sem_comecar": 2, "encerradas": 2}),
            (doc["fila"]["ref"], "main"), (doc["fila"]["ensaio"], False),
            (bool(re.match(r"^[0-9a-f]{40}$", doc["fila"]["commit"])), True),
            (bool(re.match(r"^\d{4}-\d{2}-\d{2}$", doc["fila"]["data"])), True),
            (doc["frentes"][0]["ultimo_movimento"], "2026-11-01"),
        ]
        ok = 0
        for i, (achado, esperado) in enumerate(verificacoes):
            with self.subTest(i=i):
                self.assertEqual(achado, esperado)
                ok += 1
        self.assertIn("RESULTADO: OK", err)
        self.assertNotIn("RESULTADO", out)
        print("AT-002 documento (PASS %d · FAIL %d)" % (ok, len(verificacoes) - ok))

    def test_referencia_quebrada_aparece_no_documento(self):
        # revisão do DESIGN, item 7: "proximo": null sozinho não distingue "nada a fazer" de "fila quebrada"
        self.fila("formato: 1\n\n## F1 Um\n- depois de: F9\n- features: F1_UM\n")
        rc, doc, _, err = self.json_de("quadro", "--json")
        self.assertEqual(rc, 0, err)
        self.assertEqual((doc["proximo"], doc["referencias_quebradas"]), (None, 1))
        print("AT-002 referência quebrada (PASS 1 · FAIL 0)")

    def test_datas_sem_placeholder_do_git_novo(self):
        # revisão do código, rodada 1, N1: o %cs só existe no git >= 2.25; o pacote promete git >= 2.20
        self.assertNotIn("%cs", ler(Path(LER)))
        print("AT-002 datas no git 2.20 (PASS 1 · FAIL 0)")

    def test_formato_fixo_so_cresce(self):
        _, doc, _, _ = self.json_de("quadro", "--json")
        self.assertEqual(set(doc), TOPO)
        self.assertEqual(set(doc["fila"]), FILA_CHAVES)
        ok = 0
        for f in doc["frentes"]:
            with self.subTest(frente=f["id"]):
                self.assertEqual(set(f), FRENTE)
                ok += 1
        print("AT-002 chaves fixas (PASS %d · FAIL %d)" % (ok + 2, len(doc["frentes"]) - ok))


# ======================================================================================================================
class AT003_JsonSemDadoDoComputador(Base):
    def test_nada_da_pasta_da_maquina_nem_da_pessoa(self):
        nome = "Fulana" + "Pessoa"
        self.git(self.r, "config", "user.name", nome + " Teste")
        self.git(self.r, "config", "user.email", nome.lower() + "@example.com")
        self.ledger("F5_CINCO", "s1", "v1.0.0", "shipado")
        self.fila(FILA_SEM_ABERTA + "\n## F4 Quatro\n- features: F4_QUATRO\n- branch: f4\n")
        pasta = self.tmp / ("Pasta" + nome) / "f4"
        pasta.parent.mkdir()
        self.git(self.r, "worktree", "add", "-q", "-b", "f4", str(pasta), "main")
        self.doc("sdd/features/DEFINE_F4_QUATRO.md", repo=pasta)
        ensaio = self.tmp / ("Pasta" + nome) / "fila-ensaio.md"
        ensaio.write_text(ler(self.r / "sdd/ROADMAP.md"), encoding="utf-8")
        proibidos = [str(self.tmp), os.path.realpath(str(self.tmp)), str(self.home), nome, "git worktree",
                     socket.gethostname(), "/sdd-"]
        ok = n = 0
        for args in (("estado", "--json"), ("quadro", "--json"), ("quadro", "--json", "--fila", str(ensaio))):
            rc, doc, out, err = self.json_de(*args)
            self.assertEqual(rc, 0, err)
            self.assertIsNotNone(doc)
            for p in proibidos:
                if not p:
                    continue
                n += 1
                with self.subTest(args=args, proibido=p):
                    self.assertNotIn(p, out)
                    ok += 1
        _, doc, _, _ = self.json_de("quadro", "--json", "--fila", str(ensaio))
        self.assertTrue(doc["fila"]["ensaio"])
        f4 = [f for f in doc["frentes"] if f["id"] == "F4"][0]
        self.assertEqual(f4["onde"], {"tipo": "worktree", "remota": False})
        self.assertEqual(f4["branch"], "f4")
        print("AT-003 nada do computador (PASS %d · FAIL %d)" % (ok, n - ok))

    def test_sem_fila_ou_malformada_stdout_vazio(self):
        casos = [("sem fila", None, 11), ("malformada", "formato: 1\n\n## F1 Um\n- prazo: x\n", 2),
                 ("sem frentes", "formato: 1\n", 10)]
        ok = 0
        for nome, fila, esperado in casos:
            with self.subTest(caso=nome):
                if fila is not None:
                    self.fila(fila)
                for cmd in ("estado", "quadro"):
                    rc, out, err = self.le(cmd, "--json")
                    self.assertEqual(rc, esperado, err)
                    self.assertEqual(out, "")
                    self.assertIn("RESULTADO:", err)
                ok += 1
        rc, out, err = self.le("proximo", "--json")
        self.assertEqual(rc, 64, out + err)
        print("AT-003 stdout vazio fora do 0 (PASS %d · FAIL %d)" % (ok + 1, len(casos) - ok))


# ======================================================================================================================
class Publicador(test_f33_roadmap.Base):
    def setUp(self):
        super().setUp()
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n")

    def slot(self, cmd: str | None, secao: str = "roadmap") -> None:
        if cmd is None:
            texto = "project:\n  default_branch: main\n"
        else:
            texto = "project:\n  default_branch: main\n%s:\n  publicar_cmd: %s\n" % (secao, cmd)
        self.escreve(self.r, "sdd/config.yaml", texto)

    def publica(self, cwd: Path | None = None, env: dict | None = None) -> tuple[int, str, float]:
        inicio = time.monotonic()
        rc, out, err = self.roda([BASH, PUBLICAR], cwd or self.r, env)
        return rc, out + err, time.monotonic() - inicio


class AT004_Publica(Publicador):
    def test_entrega_o_json_do_quadro_no_stdin_uma_vez_na_raiz(self):
        recebido = (self.tmp / "recebido.json").as_posix()
        conta = (self.tmp / "conta").as_posix()
        onde = (self.tmp / "onde").as_posix()
        self.slot('"cat > \'%s\'; echo x >> \'%s\'; pwd > \'%s\'"' % (recebido, conta, onde))
        sub = self.r / "sdd"
        rc, out, _ = self.publica(cwd=sub)
        doc = json.loads(Path(recebido).read_text(encoding="utf-8"))
        verificacoes = [(rc, 0), ("publicado" in out, True), ("RESULTADO: OK" in out, True),
                        (doc["comando"], "quadro"), (doc["formato"], 1),
                        (Path(conta).read_text(encoding="utf-8"), "x\n"),
                        (lugar(Path(onde).read_text(encoding="utf-8").strip()), lugar(str(self.r)))]
        ok = 0
        for i, (achado, esperado) in enumerate(verificacoes):
            with self.subTest(i=i):
                self.assertEqual(achado, esperado, out)
                ok += 1
        print("AT-004 entrega (PASS %d · FAIL %d)" % (ok, len(verificacoes) - ok))

    def test_comando_que_nao_le_o_stdin_tambem_publica(self):
        self.slot('"true"')
        rc, out, _ = self.publica()
        self.assertEqual(rc, 0, out)
        print("AT-004 comando que não lê (PASS 1 · FAIL 0)")


class AT005_NuncaPara(Publicador):
    def test_vazio_ausente_sem_config_e_sem_fila_saem_11_sem_rodar(self):
        marca = (self.tmp / "rodou").as_posix()
        casos = [("sem config", None, None), ("vazio", '""', None), ("outra seção", '"touch \'%s\'"' % marca, "smoke"),
                 ("sem fila", '"touch \'%s\'"' % marca, "semfila")]
        ok = 0
        for nome, cmd, secao in casos:
            with self.subTest(caso=nome):
                if secao == "semfila":
                    self.git(self.r, "rm", "-q", "sdd/ROADMAP.md")
                    self.commit(self.r, "sem fila")
                    secao = "roadmap"
                if cmd is None:
                    p = self.r / "sdd/config.yaml"
                    if p.exists():
                        p.unlink()
                else:
                    self.slot(cmd, secao or "roadmap")
                rc, out, _ = self.publica()
                self.assertEqual(rc, 11, out)
                self.assertEqual([l for l in out.splitlines() if l.strip()], ["RESULTADO: PULADO"], out)
                self.assertFalse(os.path.exists(marca), "o comando rodou")
                ok += 1
        print("AT-005 pulado (PASS %d · FAIL %d)" % (ok, len(casos) - ok))

    def test_falha_vira_uma_linha_de_aviso_sem_o_comando_nem_a_saida(self):
        isca = "ISCA" + "SEGREDO"
        casos = [("sai 3", '"echo %s; echo %s >&2; exit 3"' % (isca, isca)),
                 ("não existe", '"comando_que_nao_existe_%s"' % isca.lower()),
                 ("aspas sem fechar", '"echo %s' % isca), ("bloco do YAML", ">\n    echo %s" % isca)]
        ok = 0
        for nome, cmd in casos:
            with self.subTest(caso=nome):
                self.slot(cmd)
                rc, out, _ = self.publica()
                self.assertEqual(rc, 20, out)
                self.assertNotIn(isca, out)
                self.assertNotIn(isca.lower(), out)
                self.assertEqual(len([l for l in out.splitlines() if "AVISO" in l]), 1, out)
                self.assertIn("RESULTADO: NAO PUBLICADO", out)
                if nome == "bloco do YAML":
                    self.assertIn("bloco de várias linhas", out)   # o motivo é o formato, não "o comando saiu 2"
                ok += 1
        print("AT-005 falha em 1 linha (PASS %d · FAIL %d)" % (ok, len(casos) - ok))

    def test_fila_malformada_avisa_sem_rodar(self):
        marca = (self.tmp / "rodou").as_posix()
        self.fila("formato: 1\n\n## F1 Um\n- prazo: x\n")
        self.slot('"touch \'%s\'"' % marca)
        rc, out, _ = self.publica()
        self.assertEqual(rc, 20, out)
        self.assertFalse(os.path.exists(marca))
        self.assertEqual(len([l for l in out.splitlines() if "AVISO" in l]), 1, out)
        print("AT-005 fila malformada (PASS 3 · FAIL 0)")

    def test_fila_sem_frentes_sai_11_sem_aviso(self):
        # revisão D1, N2: fila recém-criada, ainda sem frente, não é falha de ninguém
        marca = (self.tmp / "rodou").as_posix()
        self.fila("formato: 1\n")
        self.slot('"touch \'%s\'"' % marca)
        rc, out, _ = self.publica()
        self.assertEqual(rc, 11, out)
        self.assertNotIn("AVISO", out)
        self.assertFalse(os.path.exists(marca))
        print("AT-005 fila sem frentes (PASS 3 · FAIL 0)")

    def test_teto_mata_o_comando(self):
        # o pid do FILHO (o sleep), não o do bash: matar só o bash deixaria o sleep órfão (revisão do código, item 3)
        pid = (self.tmp / "pid").as_posix()
        self.slot('"sleep 30 & echo $! > \'%s\'; wait"' % pid)
        env = dict(self.env, SDD_ROADMAP_PUBLICAR_TETO="2")
        rc, out, gasto = self.publica(env=env)
        self.assertEqual(rc, 20, out)
        self.assertLess(gasto, 20)
        self.assertIn("passou de 2 s", out)
        if not SEM_SINAL[0]:   # o Windows não mata o grupo de processos (A-001 do DEFINE)
            time.sleep(0.3)
            with self.assertRaises(OSError):
                os.kill(int(Path(pid).read_text(encoding="utf-8").strip()), 0)
        print("AT-005 teto (PASS 3 · FAIL 0)")


# ======================================================================================================================
LIGADAS = ("sdd-new-session", "sdd-release", "sdd-handoff")


class AT006_Ligacoes(unittest.TestCase):
    def test_chamadas_condicionais_que_nunca_param(self):
        ok = 0
        for s in LIGADAS:
            with self.subTest(skill=s):
                texto = ler(SKILLS / s / "SKILL.md")
                i = texto.find("sdd/bin/roadmap-publicar.sh")
                self.assertGreater(i, 0, s)
                trecho = texto[max(0, i - 400): i + 400]
                self.assertRegex(trecho, r"\b11\b[^.]{0,30}nada")
                self.assertRegex(trecho, r"\b20\b[^.]{0,40}aviso")
                self.assertRegex(trecho, r"nunca\s+para|sem\s+parar")
                ok += 1
        rel = ler(SKILLS / "sdd-release" / "SKILL.md")
        final = rel.split("**Relatório final.**", 1)[1].split("\n## ", 1)[0]
        self.assertIn("roadmap-publicar.sh", final)
        ho = ler(SKILLS / "sdd-handoff" / "SKILL.md")
        # F41 s3: a frase ganhou a linha ℹ️ do custo; a ordem de pular continua no mesmo parágrafo
        self.assertRegex(ho, r"(?s)roadmap-publicar\.sh[^#]{0,450}Chamada\s+pela\s+`sdd-release`, pule")
        print("AT-006 chamadas (PASS %d · FAIL %d)" % (ok + 2, len(LIGADAS) - ok))

    def test_abrir_frente_grava_a_feature_nova(self):
        texto = ler(SKILLS / "sdd-roadmap" / "SKILL.md")
        abrir = texto.split("### Abrir frente", 1)[1].split("\n### ", 1)[0]
        self.assertIn("feature <ID> <FEATURE>", abrir)
        self.assertIn("2 commits", abrir)
        print("AT-006 abrir frente com feature (PASS 2 · FAIL 0)")


class AT006_Starter(test_gerar_starter.Base):
    def test_starter_nao_cita_o_publicador(self):
        rc, out, err = self.gerar()
        self.assertEqual(rc, 0, out + err)
        achados = [str(p.relative_to(self.starter)) for p in (self.starter / "skills").rglob("*")
                   if p.is_file() and "roadmap" in p.read_text(encoding="utf-8", errors="replace").lower()]
        self.assertEqual(achados, [])
        print("AT-006 starter sem o publicador (PASS 1 · FAIL 0)")


# ======================================================================================================================
class AT007_Apetite(Base):
    def fila_com(self, linha: str) -> None:
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n%s\n" % linha)

    def test_molde_aceito_e_mostrado(self):
        casos = [("- apetite: 20 h até 2026-12-15", "apetite 20 h até 15/12", {"horas": 20, "ate": "2026-12-15"}),
                 ("- apetite: 20 h", "apetite 20 h", {"horas": 20, "ate": None}),
                 ("- apetite: até 2026-12-15", "apetite até 15/12", {"horas": None, "ate": "2026-12-15"}),
                 ("- apetite: ate 2026-12-15", "apetite até 15/12", {"horas": None, "ate": "2026-12-15"})]
        ok = 0
        for linha, texto, js in casos:
            with self.subTest(linha=linha):
                self.fila_com(linha)
                rc, est, err = self.le("estado")
                self.assertEqual(rc, 0, est + err)
                self.assertIn(texto, est)
                _, qd, _ = self.le("quadro")
                self.assertIn(texto, qd)
                _, doc, _, _ = self.json_de("estado", "--json")
                self.assertEqual(doc["frentes"][0]["apetite"], js)
                ok += 1
        self.fila_com("- por que: sem apetite")
        _, doc, _, _ = self.json_de("estado", "--json")
        self.assertIsNone(doc["frentes"][0]["apetite"])
        print("AT-007 apetite aceito (PASS %d · FAIL %d)" % (ok + 1, len(casos) - ok))

    def test_fora_do_molde_reprova_com_linha_e_conserto(self):
        ruins = ["- apetite: 0 h", "- apetite: 20h", "- apetite: até 2026-02-30", "- apetite: vinte horas",
                 "- apetite: 20 h até", "- apetite: 20 h  até 2026-12-15", "- apetite: 10000 h",
                 "- apetite: 20 h\n- apetite: 30 h", "- apetite: \uff12\uff10 h", "- apetite: 0020 h"]
        ok = 0
        for linha in ruins:
            with self.subTest(linha=linha):
                self.fila_com(linha)
                rc, out, err = self.le("lint")
                self.assertEqual(rc, 2, out + err)
                self.assertRegex(out, r"linha \d+")
                self.assertIn("apetite", out)
                ok += 1
        print("AT-007 apetite recusado (PASS %d · FAIL %d)" % (ok, len(ruins) - ok))

    def test_chave_desconhecida_fala_da_versao_do_pacote(self):
        self.fila_com("- prazo: amanhã")
        rc, out, err = self.le("lint")
        self.assertEqual(rc, 2)
        self.assertIn("versão mais nova do SDD Open", out)
        print("AT-007 chave desconhecida (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT008_GravarApetite(test_f33s2_roadmap_ligacao.Base):
    def setUp(self):
        super().setUp()
        self.com_fila()

    def bloco(self, fid: str) -> list:
        texto = self.no_bare() or ""
        return texto.split("## %s " % fid, 1)[1].split("\n## ", 1)[0].strip().splitlines()[1:]

    def test_incluir_editar_e_apagar(self):
        rc, out = self.grava("incluir", "--nome", "Tres", "--features", "F3_TRES", "--por-que", "teste",
                             "--apetite", "20 h", "--push")
        self.assertEqual(rc, 0, out)
        passos = [(self.bloco("F3"), ["- features: F3_TRES", "- por que: teste", "- apetite: 20 h"])]
        rc, out = self.grava("editar", "F1", "--apetite", "até 2026-12-15", "--push")
        self.assertEqual(rc, 0, out)
        passos.append((self.bloco("F1"), ["- features: F1_UM", "- por que: primeiro", "- apetite: até 2026-12-15"]))
        rc, out = self.grava("editar", "F1", "--apetite", "30 h", "--push")
        self.assertEqual(rc, 0, out)
        passos.append((self.bloco("F1"), ["- features: F1_UM", "- por que: primeiro", "- apetite: 30 h"]))
        rc, out = self.grava("editar", "F1", "--apetite", "", "--push")
        self.assertEqual(rc, 0, out)
        passos.append((self.bloco("F1"), ["- features: F1_UM", "- por que: primeiro"]))
        ok = 0
        for i, (achado, esperado) in enumerate(passos):
            with self.subTest(passo=i):
                self.assertEqual(achado, esperado)
                ok += 1
        print("AT-008 --apetite (PASS %d · FAIL %d)" % (ok, len(passos) - ok))

    def test_fora_do_molde_sai_2_sem_push(self):
        antes = self.no_bare()
        rc, out = self.grava("editar", "F1", "--apetite", "0 h", "--push")
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.no_bare(), antes)
        print("AT-008 recusado (PASS 2 · FAIL 0)")


# ======================================================================================================================
class AT009_FatiaAberta(Base):
    """Fatia de mesmo id (s1 publicada na main, s2 aberta numa worktree nova)."""

    def montar(self) -> Path:
        self.doc("sdd/features/DEFINE_F1_UM.md")
        self.ledger("F1_UM", "s1", "v1.0.0", "parcial")
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n- branch: f1-s2\n- proxima: s2 relatório\n")
        self.quando("2026-11-02T09:00:00")
        return self.worktree("f1-s2", "f1-s2")

    def test_fatia_nova_sem_documento_da_brainstorm(self):
        wt = self.montar()
        self.doc("sdd/handoffs/SESSION_PROMPT_S2.md", repo=wt)
        ok = 0
        for pasta in (self.r, wt):
            with self.subTest(pasta=pasta.name):
                rc, out, err = self.le("proximo", cwd=pasta)
                self.assertEqual(rc, 0, out + err)
                self.assertIn("próxima ação: Brainstorm", out)
                self.assertIn("→ /sdd-brainstorm", out)
                ok += 1
        print("AT-009 fatia sem documento (PASS %d · FAIL 0)" % ok)

    def test_documento_mudado_na_branch_da_a_fase(self):
        wt = self.montar()
        self.doc("sdd/features/BRAINSTORM_F1_UM.md", "s2\n", repo=wt)
        self.doc("sdd/features/DEFINE_F1_UM.md", "s2 mudado\n", repo=wt)
        rc, out, err = self.le("proximo")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("próxima ação: Design", out)
        self.assertIn("→ /sdd-design sdd/features/DEFINE_F1_UM.md", out)
        _, doc, _, _ = self.json_de("estado", "--json")
        self.assertEqual(doc["frentes"][0]["fase"], "define")
        print("AT-009 fase pela branch (PASS 3 · FAIL 0)")

    def test_branch_que_produziu_o_ledger_continua_como_antes(self):
        wt = self.worktree("f1-s1", "f1-s1")
        self.doc("sdd/features/DEFINE_F1_UM.md", repo=wt)
        self.ledger("F1_UM", "s1", "v1.0.0", "parcial", repo=wt)
        self.doc("sdd/features/DEFINE_F1_UM.md", "squash\n")
        self.ledger("F1_UM", "s1", "v1.0.0", "parcial")
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n- branch: f1-s1\n- proxima: s2 relatório\n")
        rc, out, err = self.le("proximo")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("próxima ação: s2 relatório", out)
        self.assertIn("→ /sdd-new-session", out)
        print("AT-009 branch da fatia publicada (PASS 2 · FAIL 0)")

    def test_branch_que_mexe_num_ledger_da_frente_nao_e_fatia_nova(self):
        # revisão D1, N1: a branch que regrava um ledger da frente está publicando; vale a regra de antes
        wt = self.montar()
        self.doc("sdd/features/DEFINE_F1_UM.md", "s2\n", repo=wt)
        self.doc("sdd/releases/F1_UM/s1_v1.0.0.yaml", "feature_id: F1_UM\nslice_id: s1\nversao: v1.0.0\n"
                 "estado: parcial\nnota: refeito\n", repo=wt)
        rc, out, err = self.le("proximo")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("→ /sdd-new-session", out)
        print("AT-009 branch que mexe no ledger (PASS 1 · FAIL 0)")

    def test_documento_arquivado_da_padrao_nao_vira_o_comando(self):
        # revisão do DESIGN, item 1: o caminho do comando é o que a branch mudou
        self.doc("sdd/archive/F1_UM/DEFINE_F1_UM.md")
        self.ledger("F1_UM", "s1", "v1.0.0", "parcial")
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n- branch: f1-s2\n")
        wt = self.worktree("f1-s2", "f1-s2")
        self.doc("sdd/features/BRAINSTORM_F1_UM.md", repo=wt)
        self.doc("sdd/features/DEFINE_F1_UM.md", repo=wt)
        rc, out, err = self.le("proximo")
        self.assertIn("→ /sdd-design sdd/features/DEFINE_F1_UM.md", out, err)
        print("AT-009 caminho da branch (PASS 1 · FAIL 0)")

    def test_feature_sem_ledger_em_curso_segue_o_calculo_de_antes(self):
        # revisão do DESIGN, item 2: com FB em curso, o DESIGN mexido de FA (que tem ledger) não muda a fase
        self.doc("sdd/features/DESIGN_FA.md")
        self.ledger("FA", "s1", "v1.0.0", "parcial")
        self.fila("formato: 1\n\n## F1 Um\n- features: FA, FB\n- branch: f1-b\n")
        wt = self.worktree("f1-b", "f1-b")
        self.doc("sdd/features/BRAINSTORM_FB.md", repo=wt)
        self.doc("sdd/features/DESIGN_FA.md", "nota\n", repo=wt)
        rc, out, err = self.le("proximo")
        self.assertIn("→ /sdd-define sdd/features/BRAINSTORM_FB.md", out, err)
        print("AT-009 frente com duas features (PASS 1 · FAIL 0)")

    def test_pausa_sem_documento_mantem_a_proxima_da_fila(self):
        # revisão do DESIGN, item 5
        self.doc("sdd/features/DEFINE_F1_UM.md")
        self.ledger("F1_UM", "s1", "v1.0.0", "pausa")
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n- branch: f1-s2\n- proxima: retomar a s1\n")
        wt = self.worktree("f1-s2", "f1-s2")
        self.doc("sdd/handoffs/SESSION_PROMPT.md", repo=wt)
        rc, out, err = self.le("proximo")
        self.assertIn("próxima ação: retomar a s1", out, err)
        print("AT-009 pausa (PASS 1 · FAIL 0)")

    def test_documento_apagado_ou_arquivado_nao_e_da_fatia_nova(self):
        # revisão do código, item 1
        self.doc("sdd/features/DESIGN_F1_UM.md")
        self.ledger("F1_UM", "s1", "v1.0.0", "parcial")
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n- branch: f1-s2\n")
        wt = self.worktree("f1-s2", "f1-s2")
        self.git(wt, "mv", "sdd/features/DESIGN_F1_UM.md", "sdd/DESIGN_F1_UM.velho")
        self.escreve(wt, "sdd/archive/F1_UM/DESIGN_F1_UM.md", "arquivado\n")
        self.commit(wt, "arquiva")
        rc, out, err = self.le("proximo")
        self.assertIn("→ /sdd-brainstorm", out, err)
        print("AT-009 apagado ou arquivado (PASS 1 · FAIL 0)")

    def test_worktree_sem_commit_continua_como_antes(self):
        self.montar()
        rc, out, err = self.le("proximo")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("→ /sdd-new-session", out)
        print("AT-009 worktree sem commit (PASS 1 · FAIL 0)")


if __name__ == "__main__":
    unittest.main()
