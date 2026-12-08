"""ID de lição com 4 caracteres depois do LM-999 (DEFINE PLAYBOOK_ID_4_CARACTERES, AT-001 a AT-008).

O formato: LM-000 a LM-999 (antigo, nunca renumerado) e, depois, LM- + letra A-Z + 3 de 0-9A-Z, em base 36 com os
dígitos antes das letras (LM-A000, LM-A001, … LM-A00Z, LM-A010, … LM-ZZZZ). Os testes executam os scripts com fixtures
dos dois lados; o AT-008 compara a saída com a da versão anterior (580027f), gravada em sdd/fixtures/playbook/regressao/.
"""
from __future__ import annotations

import re
import shutil

from apoio import BASH, RAIZ, Sandbox

LINT = "sdd/bin/playbook-lint.sh"
CUR = "sdd/bin/playbook-curator.sh"
CTX = "sdd/bin/contexto-lint.sh"
PAT = "sdd/bin/patterns-lint.sh"
FXC = "sdd/fixtures/playbook/curadoria"
INVALIDOS = ("LM-1000", "LM-0019", "LM-A00", "LM-A0000", "LM-a000")


def bullet(lm, sup="t", sec_tomb=False):
    if sec_tomb:
        return "- [%s] ☠ 2026-09-01 :: aposentada" % lm
    return ("- [%s] ajudou=0 mordeu=0 · conf=2026-09-01 · sup: `%s` :: regra %s. **Do instead:** ação. · promovido_para: —"
            % (lm, sup, lm))


def playbook(ativos, tombs=()):
    linhas = ["# Playbook de teste", "", "## Sempre", ""]
    linhas += [bullet(lm, "sup_" + lm.lower().replace("-", "_")) for lm in ativos]
    linhas += ["", "## Tombstones", ""]
    linhas += [bullet(lm, sec_tomb=True) for lm in tombs]
    return "\n".join(linhas) + "\n"


ADD = "ADD Sempre :: sup: `novo` :: Regra nova. **Do instead:** fazer. · promovido_para: —\n"


def novos_ids(antes, depois):
    ids = lambda t: re.findall(r"(?m)^- \[(LM-[0-9A-Za-z]+)\]", t)
    return [i for i in ids(depois) if i not in ids(antes)]


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.env = dict(self.env, SDD_TRACE="off")
        self.r = self.repo()
        for rel in (LINT, CUR, CTX, PAT, "sdd/bin/papel-medir.sh", "sdd/fixtures/DEFINE_FIXTURE_CONTROLE.md"):
            (self.r / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(str(RAIZ / rel), str(self.r / rel))
        for rel in ("sdd/fixtures/playbook", "sdd/fixtures/contexto", "sdd/fixtures/patterns"):
            shutil.copytree(str(RAIZ / rel), str(self.r / rel))
        self.commit(self.r)

    def sh(self, script, *args, cwd=None):
        rc, out, err = self.roda([BASH, self.r / script, *[str(a) for a in args]], cwd or self.r)
        return rc, out, err

    def pb(self, texto, nome="pb.md"):
        return self.escreve(self.r, nome, texto)

    def aplica(self, pb_texto, delta, nome="pb.md"):
        p = self.pb(pb_texto, nome)
        d = self.escreve(self.r, "delta.txt", delta)
        return self.sh(CUR, "--aplicar", d, p, "conf=2026-12-08")

    def lint_ok(self, texto):
        p = self.pb(texto, "saida.md")
        rc, out, err = self.sh(LINT, p)
        self.assertEqual(rc, 0, out + err)


class AT001DepoisDo999(Base):
    def test_add_depois_do_999_entra_como_A000_e_depois_A001(self):
        antes = playbook(["LM-001", "LM-999"], ["LM-500"])
        rc, out, err = self.aplica(antes, ADD)
        self.assertEqual(rc, 0, err)
        self.assertEqual(novos_ids(antes, out), ["LM-A000"])
        self.lint_ok(out)
        rc, out2, err = self.aplica(out, ADD)
        self.assertEqual(rc, 0, err)
        self.assertEqual(novos_ids(out, out2), ["LM-A001"])
        self.lint_ok(out2)
        ids = re.findall(r"(?m)^- \[(LM-[0-9A-Z]+)\]", out2)
        self.assertEqual(len(ids), len(set(ids)), "colisão de ID")
        self.assertNotIn("LM-1000", out2)


class AT001LoteDaFila(Sandbox):
    """O caso que parou o lote: 2 entradas da fila propõem lição nova num playbook que chegou ao LM-999."""

    def setUp(self):
        super().setUp()
        self.env = dict(self.env, TMPDIR=str(self.tmp), SDD_TRACE="off")
        self.r = self.repo("p")
        (self.r / "sdd/features").mkdir(parents=True)
        base = (RAIZ / FXC / "playbook-base.md").read_text(encoding="utf-8").replace("[LM-022]", "[LM-999]")
        self.escreve(self.r, "sdd/playbook.md", base)
        for f in ("FA", "FB"):
            shutil.copyfile(str(RAIZ / FXC / "DESIGN_FIXTURE.md"), str(self.r / ("sdd/features/DESIGN_%s.md" % f)))
            (self.r / "sdd/reports/evidence" / f).mkdir(parents=True)
            shutil.copyfile(str(RAIZ / FXC / "BUILD_REPORT_FIXTURE.md"), str(self.r / ("sdd/reports/BUILD_REPORT_%s.md" % f)))
            shutil.copyfile(str(RAIZ / FXC / "AVAL-AT-002.log"), str(self.r / "sdd/reports/evidence" / f / "AVAL-AT-002.log"))
        self.commit(self.r, "docs")

    def cur(self, *args):
        return self.roda([BASH, RAIZ / CUR, *args], self.r)

    def test_conferir_entrada_e_aplicar_numeram_A000_em_diante(self):
        for f in ("FA", "FB"):
            rc, out, err = self.cur("--enfileirar", f, "sdd/playbook.md")
            self.assertEqual(rc, 0, out + err)
        self.commit(self.r, "papel")
        adds = []
        for f in ("FA", "FB"):
            [e] = sorted((self.r / "sdd/curadoria/fila" / f).iterdir())
            rc, out, err = self.cur("--conferir-entrada", e, "sdd/playbook.md")
            self.assertEqual(rc, 0, out + err)
            stg = re.search(r"(?m)^staging: (.+)$", out).group(1)
            with open(stg + "/colheita.txt", encoding="utf-8") as fh:
                colheita = fh.read()
            self.assertRegex(colheita, r"(?m)^CANDIDATO #1 → LM-A000 ")
            adds += [ln.strip()[len("delta: "):] for ln in colheita.split("\n") if ln.strip().startswith("delta: ADD ")]
        self.assertGreaterEqual(len(adds), 2)
        delta = self.escreve(self.tmp, "lote-delta.txt", "\n".join(adds) + "\n")
        antes = (self.r / "sdd/playbook.md").read_text(encoding="utf-8")
        rc, novo, err = self.cur("--aplicar", delta, "sdd/playbook.md")
        self.assertEqual(rc, 0, err)
        esperado = ["LM-A00%d" % n for n in range(len(adds))]
        self.assertEqual(sorted(novos_ids(antes, novo)), esperado)  # cada um na sua seção
        self.escreve(self.r, "novo.md", novo)
        rc, out, err = self.roda([BASH, RAIZ / LINT, "novo.md"], self.r)
        self.assertEqual(rc, 0, out + err)


class AT002Fronteiras(Base):
    def caso(self, ativos, tombs, n, esperado):
        antes = playbook(ativos, tombs)
        rc, out, err = self.aplica(antes, ADD * n)
        self.assertEqual(rc, 0, err)
        self.assertEqual(novos_ids(antes, out), esperado)

    def test_998_999_A000_exato(self):
        self.caso(["LM-001", "LM-998"], [], 2, ["LM-999", "LM-A000"])

    def test_998_um_so_da_999(self):
        self.caso(["LM-998"], [], 1, ["LM-999"])

    def test_viradas_da_base_36(self):
        self.caso(["LM-999", "LM-A009"], [], 1, ["LM-A00A"])
        self.caso(["LM-A00Z"], [], 1, ["LM-A010"])
        self.caso(["LM-A0ZZ"], [], 1, ["LM-A100"])
        self.caso(["LM-AZZZ"], [], 1, ["LM-B000"])
        self.caso(["LM-Y999", "LM-YZZZ"], [], 1, ["LM-Z000"])

    def test_ordem_mistura_e_tombstone_nunca_reusado(self):
        self.caso(["LM-999", "LM-A003", "LM-076"], ["LM-A005"], 1, ["LM-A006"])
        self.caso(["LM-B000", "LM-A00Z"], [], 1, ["LM-B001"])

    def test_colheita_numera_candidatos_depois_do_999(self):
        stg = self.tmp / "stg"
        stg.mkdir()
        for n in ("DESIGN_FIXTURE.md", "BUILD_REPORT_FIXTURE.md", "AVAL-AT-002.log"):
            shutil.copyfile(str(RAIZ / FXC / n), str(stg / n))
        base = (RAIZ / FXC / "playbook-base.md").read_text(encoding="utf-8").replace("[LM-022]", "[LM-999]")
        p = self.pb(base, "base999.md")
        rc, out, err = self.sh(CUR, "--colher", stg, p)
        self.assertEqual(rc, 0, out + err)
        self.assertRegex(out, r"(?m)^CANDIDATO #1 → LM-A000 ")
        self.assertRegex(out, r"(?m)^CANDIDATO #2 → LM-A001 ")


class AT003LintMistura(Base):
    MISTO = playbook(["LM-001", "LM-999", "LM-A000", "LM-B7K2"], ["LM-500", "LM-A001"])

    def test_lint_grep_fichas_stats(self):
        p = self.pb(self.MISTO)
        rc, out, err = self.sh(LINT, p)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("4 ativos, 2 tombstones", out)
        rc, out, err = self.sh(LINT, "--grep", "sup_lm_a000", p)
        self.assertEqual(rc, 0, err)
        self.assertRegex(out, r"(?m)^LM-A000 ")
        rc, out, err = self.sh(LINT, "--grep-all", "regra LM-B7K2", p)
        self.assertEqual(rc, 0, err)
        self.assertRegex(out, r"(?m)^LM-B7K2 ")
        rc, out, err = self.sh(LINT, "--check-fichas", p)
        self.assertEqual(rc, 0, err)
        rc, out, err = self.sh(LINT, "--stats", p)
        self.assertEqual(rc, 0, err)
        self.assertIn("ativos=4 tombstones=2", out)

    def test_anti_collapse_ve_o_id_novo(self):
        head = self.pb(self.MISTO, "head.md")
        staged = self.pb(self.MISTO.replace(bullet("LM-A000", "sup_lm_a000") + "\n", ""), "staged.md")
        rc, out, err = self.sh(LINT, "--anti-collapse", head, staged)
        self.assertEqual(rc, 1, out + err)
        self.assertRegex(err, r"DESAPARECERAM do staged:.* LM-A000")
        rc, out, err = self.sh(LINT, "--anti-collapse", head, head)
        self.assertEqual(rc, 0, err)
        self.assertIn("6 IDs em HEAD", out)

    def test_duplicado_novo(self):
        p = self.pb(self.MISTO.replace("## Tombstones", bullet("LM-A000", "dup") + "\n\n## Tombstones"))
        rc, out, err = self.sh(LINT, p)
        self.assertEqual(rc, 2)
        self.assertIn("ID duplicado: LM-A000", err)


def renomeia(texto):
    """LM-0ab → LM-A0ab: o mesmo universo, com IDs de 4 caracteres e a mesma ordem."""
    return re.sub(r"LM-0(\d\d)\b", r"LM-A0\1", texto)


class AT004CuradorAceitaONovo(Base):
    def test_todas_as_formas_de_delta(self):
        antes = playbook(["LM-999", "LM-A000", "LM-A001", "LM-A002", "LM-A003"])
        delta = ("LM-A000 ajudou+2\nLM-A000 mordeu+1\nLM-A001 promovido_para=sdd/bin/x.sh\n"
                 "REFINE LM-A002 :: regra refinada. **Do instead:** outra ação.\nTOMBSTONE LM-A003 :: aposentada\n" + ADD)
        rc, out, err = self.aplica(antes, delta)
        self.assertEqual(rc, 0, err)
        self.assertRegex(out, r"(?m)^- \[LM-A000\] ajudou=2 mordeu=1 · conf=2026-12-08")
        self.assertRegex(out, r"(?m)^- \[LM-A001\] .*promovido_para: sdd/bin/x\.sh$")
        self.assertRegex(out, r"(?m)^- \[LM-A002\] .*:: regra refinada\. \*\*Do instead:\*\* outra ação\.")
        self.assertRegex(out, r"(?m)^- \[LM-A003\] ☠ 2026-12-08 :: aposentada$")
        self.assertRegex(out, r"(?m)^- \[LM-A004\] ajudou=0 mordeu=0 · conf=2026-12-08 · sup: `novo`")
        self.lint_ok(out)

    def test_delta_com_id_novo_inexistente_e_recusado(self):
        rc, out, err = self.aplica(playbook(["LM-A000"]), "LM-A001 ajudou+1\n")
        self.assertEqual(rc, 2)
        self.assertIn("LM-A001 não existe como bullet ativo", err)

    def universo_inv(self, ren):
        f = (lambda t: renomeia(t)) if ren else (lambda t: t)
        pb = self.pb(f((RAIZ / FXC / "playbook-inv.md").read_text(encoding="utf-8")), "pi%d.md" % ren)
        inv = self.pb(f((RAIZ / FXC / "invariants-inv.md").read_text(encoding="utf-8")), "ii%d.md" % ren)
        return pb, inv

    def test_invariantes_validar_cruzar_e_aplicar_iguais_ao_universo_antigo(self):
        pa, ia = self.universo_inv(0)
        pn, inn = self.universo_inv(1)
        norm = lambda s, a, b: s.replace(str(a), "PB").replace(str(b), "INV")
        rca, oa, ea = self.sh(CUR, "--validar-inv", pa, ia)
        rcn, on, en = self.sh(CUR, "--validar-inv", pn, inn)
        self.assertEqual(rca, rcn, on + en)
        self.assertEqual(renomeia(norm(oa + ea, pa, ia)), norm(on + en, pn, inn))
        for delta in ("TOMBSTONE LM-031 :: t\n", "TOMBSTONE LM-035 :: t\n", "LM-036 mordeu+1\nLM-037 promovido_para=sdd/bin/x.sh\n"):
            with self.subTest(delta=delta):
                da = self.escreve(self.r, "da.txt", delta)
                dn = self.escreve(self.r, "dn.txt", renomeia(delta))
                rca, oa, ea = self.sh(CUR, "--cruzar", da, pa, ia)
                rcn, on, en = self.sh(CUR, "--cruzar", dn, pn, inn)
                self.assertEqual(rca, rcn, on + en)
                self.assertEqual(renomeia(norm(oa + ea, pa, ia).replace(str(da), "D")), norm(on + en, pn, inn).replace(str(dn), "D"))
        self.assertIn("origem=LM-A030", inn.read_text(encoding="utf-8"))
        linhas = self.escreve(self.r, "linhas.txt", "- [LM-A036] descartado :: teste\nREMOVER LM-A035\n"
                              "- [INV-006] estado=humano origem=LM-999,LM-A037 :: Regra seis · por quê: pq · motivo: julgamento\n")
        rc, out, err = self.sh(CUR, "--aplicar-inv", linhas, inn)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("- [LM-A036] descartado :: teste", out)
        self.assertNotIn("[LM-A035]", out)
        self.assertIn("origem=LM-999,LM-A037", out)

    def test_conferir_bloco_com_ids_novos(self):
        stg = self.tmp / "stg"
        stg.mkdir()
        for n in ("DESIGN_FIXTURE.md", "BUILD_REPORT_FIXTURE.md", "AVAL-AT-002.log"):
            (stg / n).write_text(renomeia((RAIZ / FXC / n).read_text(encoding="utf-8")), encoding="utf-8")
        base = self.pb(renomeia((RAIZ / FXC / "playbook-base.md").read_text(encoding="utf-8")), "base.md")
        rc, col, err = self.sh(CUR, "--colher", stg, base, cwd=self.tmp)
        self.assertEqual(rc, 0, col + err)
        self.assertRegex(col, r"(?m)^DELTA LM-A020 ajudou\+1 ")
        self.assertRegex(col, r"(?m)^CANDIDATO #1 → LM-A023 ")
        colheita = self.escreve(stg, "colheita.txt", col)
        rc, selo, err = self.sh(CUR, "--selar", stg, cwd=self.tmp)
        self.assertEqual(rc, 0, err)
        selo = self.escreve(self.tmp, "selo.txt", selo)
        comparar = self.escreve(self.tmp, "comparar.txt", "RESULTADO: SÓ O PERMITIDO MUDOU\n→ siga.\n")
        bloco = self.escreve(self.tmp, "bloco.txt", renomeia((RAIZ / FXC / "bloco-ok.txt").read_text(encoding="utf-8")))
        rc, out, err = self.sh(CUR, "--conferir-bloco", colheita, bloco, base, selo, comparar, cwd=self.tmp)
        self.assertEqual(rc, 0, out + err)
        self.assertRegex(out, r"(?m)^AUTO LM-A020 ajudou\+1$")
        self.assertRegex(out, r"(?m)^AUTO LM-A016 mordeu\+1$")
        self.assertRegex(out, r"(?m)^PERGUNTA 6 promover LM-A004 promovido_para=sdd/hooks/pre-commit$")

    def test_papel_medir_conta_o_id_novo(self):
        texto = (RAIZ / "sdd/bin/papel-medir.sh").read_text(encoding="utf-8")
        ns = {"re": re}
        for nome in ("CONTAGEM_RE", "MUDANCA_RE"):
            linha = next(l for l in texto.split("\n") if l.startswith(nome + " = re.compile("))
            exec(linha, ns)
        self.assertEqual(ns["CONTAGEM_RE"].match("LM-A000 ajudou+1").group(1), "LM-A000")
        self.assertEqual(ns["CONTAGEM_RE"].match("LM-020 mordeu+1").group(1), "LM-020")
        self.assertEqual(ns["MUDANCA_RE"].match("REFINE LM-B7K2 :: x").group(2), "LM-B7K2")
        self.assertIsNone(ns["CONTAGEM_RE"].match("LM-A00 ajudou+1"))


class AT005IdInvalido(Base):
    def test_lint_recusa_cabecalho_com_id_invalido(self):
        for lm in INVALIDOS:
            with self.subTest(lm=lm):
                p = self.pb(playbook(["LM-001", lm]))
                rc, out, err = self.sh(LINT, p)
                self.assertEqual(rc, 2, out + err)
                self.assertIn("ID fora do formato: %s " % lm, err)
                self.assertNotRegex(out + err, r"LM-(100|001)\b(?!\])" if lm == "LM-1000" else r"$^")

    def test_lint_recusa_id_invalido_antes_da_primeira_secao(self):
        # Revisão rodada 2 (R1): o cabeçalho antes do 1º "## " não entrava na checagem do ID.
        for lm in INVALIDOS:
            with self.subTest(lm=lm):
                titulo, resto = playbook(["LM-001"]).split("\n", 1)
                linha = "- [%s] ajudou=0 mordeu=0 · conf=2026-09-01 · sup: `x` :: antes. **Do instead:** y" % lm
                p = self.pb(titulo + "\n" + linha + "\n" + resto)
                rc, out, err = self.sh(LINT, p)
                self.assertEqual(rc, 2, out + err)
                self.assertIn("ID fora do formato: %s " % lm, err)

    def test_digito_unicode_nao_e_digito(self):
        # Revisão rodada 3 (R1): o \d do Python aceita "１２３" (dígito de largura cheia); o lint não.
        lm = "LM-１２３"
        rc, out, err = self.aplica(playbook(["LM-001", lm]), ADD)
        self.assertNotEqual(rc, 0)
        self.assertEqual(out, "")
        self.assertIn("ID fora do formato: %s " % lm, err)
        rc, out, err = self.sh(LINT, self.pb(playbook(["LM-001", lm])))
        self.assertEqual(rc, 2, out + err)
        self.assertIn("ID fora do formato: %s " % lm, err)

    def test_curador_recusa_playbook_com_id_invalido(self):
        for lm in INVALIDOS:
            with self.subTest(lm=lm):
                rc, out, err = self.aplica(playbook(["LM-001", lm]), ADD)
                self.assertNotEqual(rc, 0)
                self.assertEqual(out, "")
                self.assertIn("ID fora do formato: %s " % lm, err)
                self.assertNotIn("LM-100 ", err)

    def test_curador_recusa_delta_com_id_invalido(self):
        for linha in ("%s ajudou+1", "%s promovido_para=sdd/bin/x.sh", "TOMBSTONE %s :: x", "REFINE %s :: r. **Do instead:** a."):
            for lm in INVALIDOS:
                with self.subTest(linha=linha, lm=lm):
                    rc, out, err = self.aplica(playbook(["LM-001", "LM-100"]), linha % lm + "\n")
                    self.assertEqual(rc, 2, err)
                    self.assertEqual(out, "")
                    self.assertIn("ID fora do formato: %s " % lm, err)


    def test_colheita_nao_le_lm_1000_como_lm_100(self):
        stg = self.tmp / "stg"
        stg.mkdir()
        (stg / "DESIGN_X.md").write_text(
            "# DESIGN: X\n\n## Landmines aplicáveis\n\n| Landmine | Fonte | Veredito | Como |\n|---|---|---|---|\n"
            "| citada com ID errado | `LM-1000` | ✔ tratado | x |\n| citada com ID novo | `LM-A000` | ✔ tratado | y |\n",
            encoding="utf-8")
        p = self.pb(playbook(["LM-100", "LM-999", "LM-A000"]), "pbc.md")
        rc, out, err = self.sh(CUR, "--colher", stg, p)
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("LM-100 ", out)
        self.assertRegex(out, r"(?m)^DELTA LM-A000 ajudou\+1 ")


class AT006LintsDeDocumento(Base):
    def prepara(self, cita, extra_pb="", extra_tomb=""):
        pbt = (self.r / "sdd/fixtures/contexto/playbook.md").read_text(encoding="utf-8")
        pbt = pbt.replace("## Tombstones", extra_pb + "\n## Tombstones") + extra_tomb + "\n"
        self.pb(pbt, "sdd/fixtures/contexto/playbook.md")
        c = (self.r / "sdd/fixtures/contexto/valido-completo.md").read_text(encoding="utf-8")
        ctx = self.pb(c.replace("- `checkout` → [LM-001] — fixture ativa", "- `checkout` → [%s] — fixture ativa" % cita), "ctx.md")
        pa = (self.r / "sdd/fixtures/patterns/valido-completo.md").read_text(encoding="utf-8")
        pat = self.pb(pa.replace("- [LM-001] — fixture ativa", "- [%s] — fixture ativa" % cita).replace("__HOJE__", "2026-12-08"),
                      "pat/pedidos.md").parent
        dom = ("--dominio", "sdd/fixtures/contexto/dominio.md", "--playbook", "sdd/fixtures/contexto/playbook.md")
        rc1, o1, e1 = self.sh(CTX, *dom, ctx)
        rc2, o2, e2 = self.sh(PAT, "--playbook", "sdd/fixtures/contexto/playbook.md", pat)
        return (rc1, o1 + e1), (rc2, o2 + e2)

    def test_lm_1000_e_recusado_inteiro(self):
        for rc, out in self.prepara("LM-1000", bullet("LM-100", "cem")):
            self.assertEqual(rc, 2, out)
            self.assertIn("[lm-morto]", out)
            self.assertIn("ID fora do formato: LM-1000", out)
            self.assertNotRegex(out, r"LM-100(?!0)")

    def test_lm_A000_ativo_passa(self):
        for rc, out in self.prepara("LM-A000", bullet("LM-A000", "checkout")):
            self.assertEqual(rc, 0, out)

    def test_lm_A000_ausente_ou_aposentado_e_morto(self):
        for rc, out in self.prepara("LM-A001", bullet("LM-A000", "x")):
            self.assertEqual(rc, 2, out)
            self.assertIn("cita LM-A001, que não existe", out)
        for rc, out in self.prepara("LM-A002", extra_tomb="- [LM-A002] ☠ 2026-09-01 :: fora"):
            self.assertEqual(rc, 2, out)
            self.assertIn("LM-A002, que está aposentado", out)


class AT007Esgotado(Base):
    def test_depois_de_ZZZZ_recusa_sem_gravar(self):
        rc, out, err = self.aplica(playbook(["LM-999", "LM-ZZZZ"]), ADD)
        self.assertEqual(rc, 2)
        self.assertEqual(out, "")
        self.assertIn("IDs de lição esgotados", err)

    def test_um_antes_do_fim_ainda_entra_e_o_segundo_nao(self):
        rc, out, err = self.aplica(playbook(["LM-ZZZY"]), ADD)
        self.assertEqual(rc, 0, err)
        self.assertIn("[LM-ZZZZ]", out)
        rc, out, err = self.aplica(playbook(["LM-ZZZY"]), ADD * 2)
        self.assertEqual(rc, 2)
        self.assertEqual(out, "")
        self.assertIn("IDs de lição esgotados", err)

    def test_colheita_com_candidato_recusa(self):
        stg = self.tmp / "stg"
        stg.mkdir()
        for n in ("DESIGN_FIXTURE.md", "BUILD_REPORT_FIXTURE.md", "AVAL-AT-002.log"):
            shutil.copyfile(str(RAIZ / FXC / n), str(stg / n))
        base = (RAIZ / FXC / "playbook-base.md").read_text(encoding="utf-8").replace("[LM-022]", "[LM-ZZZZ]")
        rc, out, err = self.sh(CUR, "--colher", stg, self.pb(base, "basez.md"))
        self.assertNotEqual(rc, 0)
        self.assertIn("IDs de lição esgotados", err)
        self.assertNotIn("CANDIDATO #1", out)


# AT-008: saídas de referência gravadas a partir da versão anterior (580027f) em sdd/fixtures/playbook/regressao/, uma
# vez, pelo gerador da frente; o teste não depende do histórico do git (roda numa cópia sem .git e num clone raso).
# As datas "de hoje" (conf= da colheita) viram AAAA-MM-DD dos dois lados.
REGRESSAO = "sdd/fixtures/playbook/regressao"
FX = "sdd/fixtures/playbook/"
CASOS_REGRESSAO = (
    [("lint-" + f, (LINT, FX + "playbook-%s.md" % f)) for f in ("valido", "invalido", "colapso", "delta-ok")]
    + [("grep-" + f, (LINT, "--grep", "deploy", FX + "playbook-%s.md" % f)) for f in ("valido", "delta-ok")]
    + [("grep-all-" + f, (LINT, "--grep-all", "regra", FX + "playbook-%s.md" % f)) for f in ("valido", "invalido")]
    + [("stats-" + f, (LINT, "--stats", FX + "playbook-%s.md" % f)) for f in ("valido", "delta-ok")]
    + [("fichas-valido", (LINT, "--check-fichas", FX + "playbook-valido.md")),
       ("anti-collapse-colapso", (LINT, "--anti-collapse", FX + "playbook-valido.md", FX + "playbook-colapso.md")),
       ("anti-collapse-delta-ok", (LINT, "--anti-collapse", FX + "playbook-valido.md", FX + "playbook-delta-ok.md")),
       ("aplicar-base", (CUR, "--aplicar", "reg-delta.txt", FXC + "/playbook-base.md", "conf=2026-12-08")),
       ("aplicar-998", (CUR, "--aplicar", "reg-delta2.txt", "reg-pb998.md", "conf=2026-12-08")),
       ("aplicar-invalido", (CUR, "--aplicar", "reg-delta-ruim.txt", FXC + "/playbook-base.md", "conf=2026-12-08")),
       ("colher", (CUR, "--colher", FXC, FXC + "/playbook-base.md")),
       ("validar-inv", (CUR, "--validar-inv", FXC + "/playbook-inv.md", FXC + "/invariants-inv.md")),
       ("cruzar", (CUR, "--cruzar", "reg-cruzar.txt", FXC + "/playbook-inv.md", FXC + "/invariants-inv.md"))])


def prepara_regressao(pasta):
    """Os arquivos de entrada que não são fixture do pacote, iguais na geração e no teste."""
    entradas = {"reg-delta.txt": ADD + "LM-001 ajudou+1\nTOMBSTONE LM-021 :: aposentada\n",
                "reg-delta2.txt": ADD,
                "reg-delta-ruim.txt": "LM-020 ajudou++\nLM-999 ajudou+1\nREFINE LM-020 :: sem ação\n",
                "reg-pb998.md": playbook(["LM-001", "LM-998"]),
                "reg-cruzar.txt": "TOMBSTONE LM-031 :: t\nLM-036 mordeu+1\n"}
    for nome, texto in entradas.items():
        with open(str(pasta) + "/" + nome, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto)


def normaliza(rc, out, err, nome=""):
    # conf= é a data de hoje; o `wc -w` do lint conta "·" e "—" como palavra ou não conforme o locale (o Windows do CI deu 32,
    # o macOS 28): a contagem de palavras do resumo sai da comparação
    hoje = lambda s: re.sub(r"(\d+|tem \d+) palavras", "N palavras",
                            re.sub(r"conf=\d{4}-\d{2}-\d{2}", "conf=AAAA-MM-DD", s))
    if nome.startswith("stats-"):
        # stale depende da data de hoje; a ordem das seções vem de um array do awk (muda entre macOS e Linux),
        # e o alinhamento da coluna também: o printf do awk do macOS conta bytes ("Domínio" tem 8), o do Linux, letras
        out = re.sub(r"stale\(conf>180d\)=\d+", "stale(conf>180d)=N", out)
        out = re.sub(r" {2,}", " ", out)
        out = "".join(sorted(out.splitlines(True)))
    return "rc=%d\n--- stdout\n%s--- stderr\n%s" % (rc, hoje(out), hoje(err))


class AT008SemRegressao(Base):
    """Mesma saída que a versão anterior (580027f) sobre playbooks só com 3 dígitos."""

    def test_saida_igual_a_da_versao_anterior(self):
        prepara_regressao(self.r)
        for nome, args in CASOS_REGRESSAO:
            with self.subTest(caso=nome):
                esperado = (RAIZ / REGRESSAO / (nome + ".txt")).read_text(encoding="utf-8")
                rc, out, err = self.roda([BASH, *args], self.r)
                self.assertEqual(normaliza(rc, out, err, nome), esperado)

    def test_numeracao_abaixo_de_999_igual(self):
        self.assertIn("- [LM-023] ajudou=0 mordeu=0", (RAIZ / REGRESSAO / "aplicar-base.txt").read_text(encoding="utf-8"))
        self.assertIn("- [LM-999] ajudou=0 mordeu=0", (RAIZ / REGRESSAO / "aplicar-998.txt").read_text(encoding="utf-8"))
