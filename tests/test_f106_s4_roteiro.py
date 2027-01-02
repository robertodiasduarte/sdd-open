"""F106 s4: a medida que misturou modelos, a prova com valor de outro tipo e o roteiro de quem mede os revisores.

Os testes do roteiro tiram os comandos e as linhas de tabela do texto e os executam num repositório de mentira: a palavra escrita não
basta. Sem rede e sem custo. AT-001 a AT-010 do DEFINE_SDD_EVAL_REVIEW_s4.
"""
from __future__ import annotations

import contextlib
import fnmatch
import io
import json
import re
import shlex
import subprocess
import unittest

import test_f106_prova_revisor as s1
import test_f106_s3_conferentes as s3
import test_f28_revisores as f28
from apoio import BASH, PYTHON, RAIZ

p, pc = s3.p, s3.pc
A, B = s1.A, s1.B
ROTEIRO = s1.EVALS / "ROTEIRO.md"
DIAG = ".agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh"
OUTROS = (123, ["x"], {"a": 1}, True)
CAMPOS = {"cases": ("modulo", "teste", "sem"), "achados": ("modulo", "teste", "patch", "testes_de"), "pares": ("modulo", "teste", "patch", "testes_de")}


def fala(modelo, provedor="P", texto=None):
    """A resposta do servidor de mentira, com o modelo e o provedor que ele diz ter usado."""
    corpo = json.loads(s1.resposta(texto or s1.texto())[1])
    corpo.update(model=modelo, provider=provedor)
    return 200, json.dumps({k: v for k, v in corpo.items() if v is not None})


class Mistura(s1.Base):
    """O papel de revisor: 3 casos × 3 passadas, 9 chamadas por modelo."""

    def troca_na(self, n, **extra):
        """Modelo A responde como `um` até a chamada n-1 dele, e como `dois` daí em diante; B não muda."""
        vistos = []

        def regra(corpo, _):
            if corpo["model"] != "modelo/a":
                return fala("modelo/b")
            vistos.append(1)
            return fala("dois" if len(vistos) >= n else "um", **extra)
        self.serve(regra)
        return vistos

    def test_s4_at001_para_o_nome_que_mudou_e_o_outro_segue(self):
        vistos = self.troca_na(4)
        rc, out = self.mede("--modelo", B)
        self.assertEqual(rc, 4, out)
        self.assertEqual(len(vistos), 4, out)
        self.assertEqual(sum(1 for c in self.srv.pedidos if c["model"] == "modelo/b"), 9)
        self.assertIn("respondeu dois, e antes respondia um", out)
        self.assertIn("medida nova, com outro --id", out)
        self.assertNotIn("rode o mesmo comando", out)
        quem = [json.loads(x.read_text(encoding="utf-8"))["modelo_informado"] for x in (self.runs / "m" / "respostas").rglob("*.json")]
        self.assertEqual(sorted(q for q in quem if "modelo/b" not in q), ["dois via P", "um via P", "um via P", "um via P"])   # nada pago se perde

    def test_s4_at001_na_ultima_chamada_e_na_retomada(self):
        self.troca_na(9)
        rc, out = self.mede()
        self.assertEqual(rc, 4, out)   # não falta chamada, e mesmo assim a medida não vale
        self.assertIn("respondeu dois, e antes respondia um", out)
        self.serve(lambda corpo, n: fala("um"))
        rc, out = self.mede()
        self.assertEqual((rc, self.srv.pedidos), (4, []), out)

    def test_s4_at001_retomada_com_outro_modelo(self):
        self.serve(lambda corpo, n: fala("um") if n <= 2 else (402, '{"error":{"code":402}}'))
        self.assertEqual(self.mede()[0], 4)
        self.serve(lambda corpo, n: fala("dois"))
        rc, out = self.mede()
        self.assertEqual((rc, len(self.srv.pedidos)), (4, 1), out)
        self.assertIn("respondeu dois, e antes respondia um", out)

    def test_s4_at001_em_paralelo_guarda_o_que_ja_estava_no_ar(self):
        vistos = self.troca_na(3)
        rc, out = self.mede("--paralelo", "3")
        self.assertEqual(rc, 4, out)
        self.assertLessEqual(len(vistos), 3 + 2, out)
        self.assertEqual(len(self.respostas()), len(vistos))

    def test_s4_at003_provedor_ou_nome_ausente_nao_e_troca(self):
        self.serve(lambda corpo, n: fala("x/y", "Um" if n % 2 else "Dois"))
        rc, out = self.mede()
        self.assertEqual((rc, len(self.srv.pedidos)), (0, 9), out)
        for dito, esperado in (("x/y via Um", "x/y"), ("x/y", "x/y"), ("", None), (None, None), (7, None)):
            self.assertEqual(p.quem_respondeu({"modelo_informado": dito}), esperado)
        self.assertIsNone(p.quem_respondeu({}))

    def test_s4_at004_nome_sem_o_modelo_e_avisado_antes_do_gasto(self):
        rc, out = self.prova("rodar", "--modelo", "claude", "--modelo", A, "--id", "m")
        self.assertEqual(rc, 3, out)
        self.assertIn("⚠️ claude não fixa o modelo", out)
        self.assertIn("claude:<modelo>", out)
        self.assertLess(out.index("não fixa o modelo"), out.index("FALTA O OK DO GASTO"))
        rc, out = self.prova("rodar", "--modelo", "claude:claude-x", "--modelo", A, "--id", "m")
        self.assertEqual(rc, 3, out)
        self.assertNotIn("não fixa o modelo", out)

    def test_s4_at002_placar_do_revisor(self):
        """Medida antiga, de antes do aviso: o placar conta o que está no disco."""
        self.serve(s1.acerta)
        self.assertEqual(self.mede("--modelo", B)[0], 0)
        self.assertEqual(self.prova("corrigir", "--id", "m")[0], 0)
        self.responde_folha(lambda k: "sim")
        rc, limpo = self.completo("placar", "--id", "m")
        self.assertEqual(rc, 0, limpo)
        self.assertNotIn("Nenhum modelo recomendado", limpo)
        self.assertIn("- Quem respondeu como %s: 9 de modelo-secreto; 0 sem informar; total 9." % A, limpo)
        arqs = sorted(x for x in (self.runs / "m" / "respostas").rglob("*.json") if "modelo-a" in x.parent.name)
        for arq, dito in ((arqs[0], "outro via P"), (arqs[1], None)):
            d = json.loads(arq.read_text(encoding="utf-8"))
            d["modelo_informado"] = dito
            arq.write_bytes(json.dumps(d).encode("utf-8"))
        rc, out = self.completo("placar", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.assertIn("**Nenhum modelo recomendado.** Motivo: as respostas de %s vieram de mais de um modelo (7 de modelo-secreto e 1 de outro)" % A, out)
        self.assertIn("⚠️ Quem respondeu como %s: 7 de modelo-secreto, 1 de outro; 1 sem informar; total 9." % A, out)

    def completo(self, *args):
        """O programa com o conjunto de 3 casos valendo como completo."""
        cod = ("import sys; sys.path.insert(0, sys.argv[1]); import prova_revisor as p; p.COMPLETO = {o: 1 for o in p.ORIGENS}; "
               "sys.exit(p.main(sys.argv[2:]))")
        rc, out, err = self.roda([PYTHON, "-B", "-c", cod, RAIZ / "scripts", *args, "--pasta", self.pasta], self.r, self.env)
        return rc, out + err


class MisturaNoPapel(s3.Base):
    def test_s4_at002_placar_dos_dois_papeis(self):
        certo = {"auditor": ("AGREE", "DISAGREE_EVIDENCE"), "desempate": ("PROCEDE", "REFUTADO")}
        for papel in pc.PAPEIS:
            sim, nao = certo[papel]
            ditos = {"a1": sim, "a2": sim, "a3": nao, "a4": nao}
            self.medida(papel, {A: ditos, B: ditos}, mid=papel)
            med = p.Medida(self.conjunto(), papel)
            for m, quem in ((A, ("um via P", "um via Q", "dois via P", None)), (B, ("x via P",) * 4)):
                for aid, q in zip(ditos, quem):
                    arq = med.resposta(m, aid, 1)
                    p.grava_json(arq, dict(p.le_json(arq), modelo_informado=q))
            rc, out = self.menor("placar", "--id", papel)
            self.assertEqual(rc, 0, out)
            self.assertIn("**Nenhuma recomendação.** Motivo: as respostas de %s vieram de mais de um modelo (2 de um e 1 de dois)." % A, out)
            self.assertIn("Quem respondeu como %s: 2 de um, 1 de dois; 1 sem informar; total 4." % A, out)
            self.assertIn("Quem respondeu como %s: 4 de x; 0 sem informar; total 4." % B, out)


class Tipos(s3.Base):
    def estraga(self, arquivo, campo, valor):
        """Põe o valor no campo da prova de um item; devolve o id dele."""
        itens = {"cases": self.casos, "achados": self.achados, "pares": self.pares}[arquivo]
        alvo = next(x for x in itens if isinstance(x.get("prova"), dict))
        alvo["prova"][campo] = valor
        nome = "sdd/evals/F/%s.jsonl" % arquivo
        self.escreve(nome, "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in itens))
        return alvo["id"]

    def test_s4_at005_todo_campo_e_todo_tipo(self):
        """No mesmo processo, para caber em segundos; a linha de comando está no teste seguinte."""
        for arquivo, campos in CAMPOS.items():
            inteiro = (self.pasta / (arquivo + ".jsonl")).read_bytes()
            for campo in campos:
                for valor in OUTROS:
                    with self.subTest(arquivo=arquivo, campo=campo, valor=valor):
                        xid = self.estraga(arquivo, campo, valor)
                        err = io.StringIO()
                        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as saiu:
                            p.main(["casos", "--pasta", str(self.pasta)])
                        self.assertEqual(saiu.exception.code, 2)
                        self.assertEqual(re.findall(r"(?m)^🛑 (\S+): (.*)$", err.getvalue())[:1], [(xid, "o campo %s da prova tem de ser texto" % campo)])
                        self.assertEqual(len(re.findall(r"(?m)^🛑 [a-z]+-?\d+: ", err.getvalue())), 1, err.getvalue())
                    (self.pasta / (arquivo + ".jsonl")).write_bytes(inteiro)
                    self.casos, self.achados, self.pares = ([json.loads(x) for x in (self.pasta / (n + ".jsonl")).read_text(
                        encoding="utf-8").splitlines()] for n in ("cases", "achados", "pares"))

    def test_s4_at005_pela_linha_de_comando_sem_chamar_modelo(self):
        for arquivo in CAMPOS:
            antes = (self.pasta / (arquivo + ".jsonl")).read_bytes()
            xid = self.estraga(arquivo, "teste", 123)
            self.serve(s1.acerta)
            for rc, out in (self.prova("casos"), self.roda_papel("auditor", "--ok-gasto")):
                self.assertEqual(rc, 2, out)
                self.assertIn("🛑 %s: o campo teste da prova tem de ser texto" % xid, out)
                self.assertNotIn("Traceback", out)
            self.assertEqual(self.srv.pedidos, [])
            (self.pasta / (arquivo + ".jsonl")).write_bytes(antes)


class Passos:
    """Os passos do roteiro e os comandos deles, com valores de mentira no lugar das marcas."""

    @classmethod
    def setUpClass(cls):
        if not ROTEIRO.parent.is_dir():
            raise unittest.SkipTest("sdd/evals fica fora do pacote")
        super().setUpClass()
        cls.texto = ROTEIRO.read_text(encoding="utf-8")
        partes = re.split(r"(?m)^## (\d+)\. .*$", cls.texto)
        cls.passos = {int(n): t for n, t in zip(partes[1::2], partes[2::2])}

    def comandos(self, passo):
        return [c.strip() for c in re.findall(r"(?ms)^ *```bash\n(.*?)^ *```", self.passos[passo])]

    def troca(self, cmd, **marcas):
        """Sobra de marca é erro do roteiro."""
        valores = dict({"papel": "auditor", "id": "m", "modelo de hoje": A, "modelo novo": B, "teto": "1", "partes": "2", "pasta da cópia": (self.tmp / "guardado").as_posix()}, **marcas)
        for k, v in valores.items():
            cmd = cmd.replace("<%s>" % k, v)
        self.assertIsNone(re.search(r"<[a-zçãáéíó][^<>()|]*>", cmd), cmd)
        cmd = cmd.replace("python3 -B scripts/prova_revisor.py", "%s -B %s" % (shlex.quote(PYTHON.replace("\\", "/")), shlex.quote(s1.PROVA.as_posix())))
        cmd = re.sub(r"(prova_revisor\.py'? \w+)", r"\1 --pasta sdd/evals/F", cmd)
        return cmd.replace("sdd/evals/SDD_EVAL_REVIEW", "sdd/evals/F")


class Roteiro(Passos, s3.Base):
    def executa(self, cmd):
        amb = dict(self.env, SDD_PROVA_BASH=BASH, SDD_PROVA_ESPERA="0", OPENROUTER_API_KEY=s1.CHAVE, PYTHONIOENCODING="utf-8",
                   SDD_REVIEW_OPENROUTER_URL=self.srv.url if self.srv else "http://127.0.0.1:9/")
        rc, out, err = self.roda([BASH, "-c", cmd], self.r, amb)
        self.assertNotIn(s1.CHAVE, out + err)
        return rc, out + err

    def test_s4_at006_os_passos_e_os_tres_oks(self):
        self.assertEqual(sorted(self.passos), list(range(1, 10)))
        self.assertLessEqual(len(self.texto.splitlines()), 120)
        self.assertEqual([n for n, t in sorted(self.passos.items()) if "**OK " in t], [3, 8, 9])
        com_gasto = {n for n in self.passos for c in self.comandos(n) if "--ok-gasto" in c}
        self.assertEqual(com_gasto, {4})
        for dito in ("estimativa", "teto", "saldo", "openrouter.ai/settings/credits"):
            self.assertIn(dito, self.passos[3])
        self.assertIn("saldo", self.passos[7])
        for n in self.passos:
            for c in self.comandos(n):
                self.assertNotRegex(c, r"OPENROUTER_API_KEY|printenv|\benv\b|sk-or-", c)
        self.assertIn("uma pergunta por vez", self.texto)

    def test_s4_at006_auditor_do_comeco_a_copia(self):
        self.serve(s3.Pedido.julga.__get__(self))
        estimativa = self.troca(self.comandos(3)[-1])
        rc, out = self.executa(estimativa)
        self.assertEqual((rc, self.srv.pedidos), (3, []), out)
        rc, out = self.executa(self.troca(self.comandos(4)[-1]))
        self.assertEqual((rc, len(self.srv.pedidos)), (0, 8), out)
        rc, out = self.executa(self.troca(self.comandos(6)[0]))
        self.assertEqual(rc, 0, out)
        copia = self.troca("\n".join(self.comandos(7)))
        rc, out = self.executa("set -e\n" + copia)
        self.assertEqual(rc, 0, out)
        self.assertTrue((self.tmp / "guardado" / "m" / "respostas").is_dir())
        guardado = self.runs / "m-copia" / "placar.md"
        guardado.write_bytes(guardado.read_bytes() + b"mudou\n")
        rc, out = self.executa([c for c in copia.splitlines() if c.startswith("diff ")][0])
        self.assertEqual(rc, 1, out)   # o comando de comparar sabe reprovar

    def test_s4_at006_revisor_com_a_leitura(self):
        self.serve(s1.acerta)
        for passo, rc_esperado in ((3, 3), (4, 0)):
            rc, out = self.executa(self.troca(self.comandos(passo)[0]))
            self.assertEqual(rc, rc_esperado, out)
        rc, out = self.executa(self.troca(self.comandos(5)[0]))
        self.assertEqual(rc, 0, out)
        folhas = sorted((self.runs / "m").glob("folha-*.md"))
        self.assertEqual(len(folhas), 2)
        self.assertIn("não abre `chave.json`", self.passos[5])
        for f in folhas:
            t = f.read_text(encoding="utf-8")
            t = re.sub(r"(?m)^Leitor:.*$", "Leitor: agente", t)
            t = re.sub(r"(?m)^Resposta:.*$", "Resposta: sim", t)
            f.write_text(re.sub(r"(?m)^Motivo:.*$", "Motivo: é o mesmo", t), encoding="utf-8")
        rc, out = self.executa(self.troca(self.comandos(6)[0]))
        self.assertEqual(rc, 0, out)

    def test_s4_at006_desvio_do_leitor_com_a_medida_ja_aberta(self):
        """A pasta da medida já existe no passo 5: o leitor precisa de outro id, e as folhas dela não mudam."""
        folha = self.runs / "m" / "folha-1.md"
        folha.parent.mkdir(parents=True)
        folha.write_bytes(b"da medida\n")
        gera, confere = (next(c for c in self.comandos(5) if "leitor --" + modo in c) for modo in ("gerar", "conferir"))
        rc, out = self.executa(self.troca(gera, **{"id do leitor": "leitor1"}))
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(list((self.runs / "leitor1").glob("folha-*.md"))), 2)
        self.assertEqual(folha.read_bytes(), b"da medida\n")
        rc, out = self.executa(self.troca(confere, **{"id do leitor": "leitor1"}))
        self.assertNotIn("não existe", out)


class Revisores(Passos, f28.Base):
    """Os passos 8 e 9 contra o diagnóstico de verdade, sem nenhum agente de IA instalado."""

    def projeto_dos_revisores(self):
        d = self.projeto()
        self.copia(".agents/skills/sdd-configurar-revisores", d)
        return d

    def executa(self, cmd, d, clis=()):
        rc, out, err = self.roda([BASH, "-c", cmd], d, dict(self.env, PATH=self.path_com(*clis), SDD_REVISORES_OPENROUTER_URL=self.url))
        return rc, out + err

    def test_s4_at007_a_linha_da_tabela_vira_sugestao(self):
        d = self.projeto_dos_revisores()
        marcas = {"modelo": "prov/novo", "evidência": "acertou 59 de 60 vereditos", "data": "2027-01-02", "entrada": "0.40", "saída": "1.50"}
        sugestao, preco = (self.troca(c, **marcas) for c in self.comandos(8)[:2])
        for cmd, arq, antiga in ((sugestao, "sugestoes.tsv", "auditor\t"), (preco, "precos.tsv", "openrouter\tprov/novo\t")):
            rc, out = self.executa(cmd, d)
            self.assertEqual(rc, 0, out)
            alvo = d / "sdd" / "review" / arq
            linhas = [x for x in alvo.read_text(encoding="utf-8").splitlines() if not x.startswith(antiga)]
            alvo.write_bytes(("\n".join(linhas + [out.strip("\n")]) + "\n").encode("utf-8"))
        rc, out = self.executa("bash " + DIAG, d)
        self.assertRegex(out, r"(?m)^par sugerido: revisor openrouter:\S+ · auditor openrouter:prov/novo")
        self.assertIn("prov/novo: US$ 0,40 / 1,50 (sdd/review/precos.tsv", out)
        t = self.passos[8]
        for dito in ("api/v1/models", "milhão de tokens", "nunca o de `sdd/evals/SDD_EVAL_REVIEW/precos.tsv`", "desempate", "assinatura", "versão nova"):
            self.assertIn(dito, t)

    def test_s4_at008_a_troca_grava_so_pelo_diagnostico_e_se_desfaz(self):
        d = self.projeto_dos_revisores()
        t = self.passos[9]
        cmds = self.comandos(9)
        self.assertLess(t.index("gpt-6.1-sol"), t.index("--gravar"))   # o mesmo modelo por dois caminhos: a conferência vem antes
        for c in cmds:
            self.assertNotRegex(c, r"git config (--local )?sdd\.", c)
        antes = ("codex", "openrouter:qwen/qwen3.7-plus")
        for chave, v in zip(("sdd.revisor1", "sdd.auditor"), antes):
            self.git(d, "config", "--local", chave, v)
        marcas = {"revisor de hoje": antes[0], "auditor de hoje": antes[1], "revisor": antes[0], "auditor": "openrouter:prov/novo"}
        mostra, desfaz, grava = (self.troca(c, **marcas) for c in cmds)
        apaga = re.search(r"Com os dois vazios, é `([^`]+)`", t).group(1)
        rc, out = self.executa(mostra, d)
        self.assertEqual((rc, tuple(out.split())), (0, antes))
        for cmd, auditor in ((grava, "openrouter:prov/novo"), (desfaz, antes[1])):
            rc, out = self.executa(cmd, d)
            self.assertEqual(rc, 0, out)
            self.assertEqual(self.git(d, "config", "--get", "sdd.auditor").strip(), auditor)
        rc, out = self.executa(self.troca(cmds[2], **dict(marcas, auditor=antes[0])), d)
        self.assertNotEqual(rc, 0, out)   # o mesmo nome nos dois papéis é recusado
        self.assertEqual(self.git(d, "config", "--get", "sdd.auditor").strip(), antes[1])
        self.assertEqual(self.executa(apaga, d)[0], 0)   # quem não tinha par volta a não ter
        rc, out = self.executa(mostra, d)
        self.assertEqual(out.strip(), "")
        self.assertIn("um saiu vazio, não ofereça a troca aqui", t)


class Pacote(unittest.TestCase):
    def test_s4_at009_fora_do_pacote_e_sem_publicar_versao(self):
        if not ROTEIRO.is_file():
            self.skipTest("sdd/evals fica fora do pacote")
        rel = ROTEIRO.relative_to(RAIZ).as_posix()
        yml = (RAIZ / ".github" / "workflows" / "release.yml").read_text(encoding="utf-8")
        caminhos = re.findall(r"(?m)^ +- '([^']+)'$", yml.split("paths:", 1)[1].split("tags:", 1)[0])
        self.assertIn("sdd/review/**", caminhos)
        self.assertEqual([c for c in caminhos if fnmatch.fnmatch(rel, c)], [])
        self.assertNotIn(rel, (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8").splitlines())
        r = subprocess.run(["git", "check-attr", "export-ignore", "--", rel], cwd=str(RAIZ), capture_output=True)
        if r.returncode:
            self.skipTest("sem repositório git")
        self.assertTrue(r.stdout.decode("utf-8").strip().endswith(": set"), r.stdout)


class NadaMuda(s3.Base):
    def test_s4_at010_nenhum_comando_grava_configuracao_nem_tabela(self):
        for rel in ("sdd/review/sugestoes.tsv", "sdd/review/precos.tsv"):
            self.escreve(rel, "intocado\n")
        alvos = [self.r / x for x in ("sdd/review/sugestoes.tsv", "sdd/review/precos.tsv", "sdd/config.yaml", ".git/config")]
        antes = [x.read_bytes() for x in alvos]
        self.serve(s3.Pedido.julga.__get__(self))
        self.assertEqual(self.prova("casos", "--provar")[0], 0)
        self.assertEqual(self.roda_papel("auditor", "--ok-gasto", modelos=(A, B))[0], 0)
        self.assertEqual(self.prova("placar", "--id", "m")[0], 0)
        self.assertEqual([x.read_bytes() for x in alvos], antes)

    @unittest.skipUnless(s1.EVALS.is_dir(), "sdd/evals fica fora do pacote")
    def test_s4_at010_os_conjuntos_sao_os_mesmos(self):
        c = pc.exige(p.Conjunto(str(s1.EVALS)))
        self.assertEqual([x[:12] for x in (c.conj.digest, c.digest_achados, c.digest_pares)], ["4769f0e0a385", "d459196d43d6", "a7b0e498cefe"])


if __name__ == "__main__":
    unittest.main()
