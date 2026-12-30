"""F88 s3 (SDD_DESIGN_CONFERIDO_s3) — interfaces entre camadas, recuperação por efeito, premissas e os 5 pontos da s2.

Um método `test_at0NN_*` por AT do DEFINE (`sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s3.md`):
  AT-001          os 2 templates: ## Recuperação, ## Interfaces entre camadas e **Premissas:**; o manifest como antes
  AT-002, AT-003  design-lint.py: migration ou edge sem linha em ## Recuperação; a linha de Recuperação fora da forma
  AT-004          design-lint.py: 2 ou mais camadas de layers: sem ## Interfaces entre camadas
  AT-005          shall continue to: 1 camada passa, o acervo dá o exit de antes, o drive e o report-lint como antes
  AT-006          a cerca: o lint lê como a sem_cerca do sdd-fluxo.sh (as 2 cópias iguais)
  AT-007, AT-008  a skill sdd-design (Open e web) pede as seções e as premissas; a sondagem com as travas da S20
  AT-009, AT-010  os 5 pontos ✨ da s2: o drive com a classe e o roteiro do BLOQUEADO; o lint do ledger, o loop e a
                  nota do template web

Tudo roda os scripts de verdade, por subprocess, em pastas temporárias; nenhum teste chama modelo nem rede.
"""
from __future__ import annotations

import ast
import re
import shutil
import subprocess
import unittest
from pathlib import Path

import test_f88_design_conferido as s1
import test_f88_s2_classe_condicionais as s2
from apoio import BASH, PYTHON, RAIZ, Sandbox
from test_drive import D as D_DRIVE, PROGRESS as PROGRESS_DRIVE, define as define_drive
from test_gerar_starter import Base as BaseGerador

LINT = RAIZ / "sdd/bin/design-lint.py"
REPORT_LINT = RAIZ / "sdd/bin/report-lint.py"
FLUXO = RAIZ / "sdd/bin/sdd-fluxo.sh"
LINT_LEDGER = RAIZ / "sdd/bin/ledger-revisao-lint.sh"
DRIVE = RAIZ / "sdd/bin/sdd-drive.sh"
FX = RAIZ / "sdd/fixtures/f88s3"
COM = FX / "DESIGN_MIGRATION_COM_RECUPERACAO.md"
SEM = FX / "DESIGN_MIGRATION_SEM_RECUPERACAO.md"
TEMPLATES = s2.TEMPLATES
SKILL = RAIZ / ".agents/skills/sdd-design/SKILL.md"
WEB = RAIZ / ".agents/skills/sdd-design/web"
# A origin/main em que a s3 começou (com a s2 publicada na v2.71.2): o código de antes, para a não regressão.
ANTES = "825697c2"
CAB_REC = "| # | Efeito | Como desfazer | Reversível? |"
CAB_INT = "| Interface | Assinatura | Formato da resposta | Quem chama | Criada em (# do manifest) |"


def ler(p) -> str:
    return Path(p).read_text(encoding="utf-8")


def plano(texto: str) -> str:
    """O texto numa linha só (as quebras e o `>` das notas viram espaço)."""
    return re.sub(r"\s*\n>?\s*", " ", texto)


def do_antes(rel: str) -> str:
    return subprocess.run(["git", "-C", str(RAIZ), "show", "%s:%s" % (ANTES, rel)], capture_output=True,
                          check=True).stdout.decode("utf-8")


def cabecalho_do_manifest(texto: str) -> str:
    corpo = s2.secao(texto, "File Manifest")
    return next(ln.strip() for ln in corpo.splitlines() if ln.lstrip().startswith("| #"))


def troca_linha(texto: str, numero: int, nova: str) -> str:
    """O texto com a linha `| <numero> | …` do manifest trocada por `nova`."""
    i = texto.index("## File Manifest")
    j = texto.index("**Total Files:**", i)
    trecho = re.sub(r"(?m)^\| %d \|.*$" % numero, lambda _: nova, texto[i:j], count=1)
    return texto[:i] + trecho + texto[j:]


def caminho_da_linha(texto: str, numero: int, caminho: str) -> str:
    linha = re.search(r"(?m)^\| %d \| `[^`]+` \|.*$" % numero, texto).group(0)
    return troca_linha(texto, numero, re.sub(r"`[^`]+`", lambda _: "`%s`" % caminho, linha, count=1))


def inicio(texto: str, titulo: str) -> int:
    """Onde começa a seção `## <titulo>` (a linha do título; a nota do topo da fixture também cita os títulos)."""
    return re.search(r"(?m)^## %s\s*$" % re.escape(titulo), texto).start()


def carrega(fonte: str, arquivo: str) -> dict:
    """Um script Python como módulo, sem rodar o main."""
    modulo = {"__name__": "carregado", "__file__": arquivo}
    exec(compile(fonte, arquivo, "exec"), modulo)
    return modulo


class Lint(Sandbox):
    """Roda o design-lint.py sobre um DESIGN gravado num projeto de teste, com ou sem sdd/config.yaml."""

    def lint(self, texto: str, config: str | None = None, projeto="proj", nome="X"):
        raiz = self.tmp / projeto
        d = raiz / "sdd" / "features" / ("DESIGN_%s.md" % nome)
        d.parent.mkdir(parents=True, exist_ok=True)
        d.write_text(texto, encoding="utf-8")
        if config is not None:
            (raiz / "sdd" / "config.yaml").write_text(config, encoding="utf-8")
        rc, out, err = self.roda([PYTHON, "-B", LINT, d], RAIZ)
        return rc, out + err

    def projeto(self) -> Path:
        """Uma cópia do projeto de 3 camadas (api, ui, sql) das fixtures."""
        destino = self.tmp / ("projeto%d" % len(list(self.tmp.glob("projeto*"))))
        shutil.copytree(str(FX / "projeto"), str(destino))
        return destino

    def lint_arquivo(self, d: Path):
        rc, out, err = self.roda([PYTHON, "-B", LINT, d], RAIZ)
        return rc, out + err


# ── AT-001: os 2 templates ──────────────────────────────────────────────────────────────────────────────────────
class AT001Templates(Sandbox):
    def test_at001_recuperacao_interfaces_e_premissas_nos_2_templates(self):
        for p in TEMPLATES:
            texto = ler(p)
            with self.subTest(template=p.parent.name, secao="Recuperação"):
                rec = s2.secao(texto, "Recuperação")
                self.assertIn(CAB_REC, rec)
                regra = plano(rec)
                for termo in ("**por efeito**", "`supabase/migrations`", "`supabase/functions`", "`layers: sql:`",
                              "todo cron", "escrita em dado de produção", "`sim` ou `não`",
                              "backup antes, com a restauração conferida", "publicação em duas etapas",
                              "`N.A. — <motivo>`"):
                    self.assertIn(termo, regra)
                self.assertGreater(texto.index("## Recuperação"), texto.index("**Total Files:**"))
            with self.subTest(template=p.parent.name, secao="Interfaces entre camadas"):
                inter = s2.secao(texto, "Interfaces entre camadas")
                self.assertIn(CAB_INT, inter.replace("|---|---|---|---|---|", ""))
                regra = plano(inter)
                for termo in ("2 ou mais camadas de `layers:`", "uma linha por fronteira", "`existente`",
                              "`N.A. — <motivo>`"):
                    self.assertIn(termo, regra)
                self.assertGreater(texto.index("## Interfaces entre camadas"), texto.index("## Integration Points"))
            with self.subTest(template=p.parent.name, secao="Premissas"):
                self.assertIn("**Premissas:**", texto)
                nota = plano(texto[texto.index("**Premissas:**"):])[:900]
                for termo in ("`codigo` com `arquivo:linha`", "`dados` com a consulta", "`documentado`", "`informado`",
                              "`conferida`", "`pendente`", "`nenhuma`"):
                    self.assertIn(termo, nota)

    def test_at001_manifest_components_e_integration_points_como_antes(self):
        for p in TEMPLATES:
            texto, velho = ler(p), do_antes(p.relative_to(RAIZ).as_posix())   # o git show quer /, também no Windows
            with self.subTest(template=p.parent.name):
                self.assertEqual(cabecalho_do_manifest(texto), cabecalho_do_manifest(velho))
                for titulo in ("Components", "Integration Points"):
                    self.assertEqual(s2.secao(texto, titulo), s2.secao(velho, titulo))


# ── AT-002: efeito persistente sem linha em ## Recuperação ─────────────────────────────────────────────────────
class AT002Efeito(Lint):
    def test_at002_fixtures_e_cada_linha_sem_recuperacao_com_o_numero_e_o_caminho(self):
        rc, out = self.lint(ler(COM))
        self.assertEqual(rc, 0, out)
        rc, out = self.lint(ler(SEM))   # sem sdd/config.yaml: a regra vale com qualquer número de camadas
        self.assertEqual(rc, 1, out)
        self.assertIn("linha 1 do manifest (supabase/migrations/0001_pedidos.sql) mexe em migration ou edge "
                      "e ## Recuperação não tem linha com o # 1", out)
        self.assertIn("linha 2 do manifest (supabase/functions/avisa-pedido/index.ts)", out)
        self.assertNotIn("linha 3 do manifest", out)

    def test_at002_so_migration_so_edge_e_com_config_de_1_camada(self):
        so_migration = caminho_da_linha(ler(SEM), 2, "docs/avisa-pedido.md")
        so_edge = caminho_da_linha(ler(SEM), 1, "docs/pedidos.md")
        for nome, texto, sim, nao in (("só migration", so_migration, "linha 1 do", "linha 2 do"),
                                      ("só edge", so_edge, "linha 2 do", "linha 1 do")):
            for config in (None, "layers:\n  api: \"src/**\"\n"):
                with self.subTest(caso=nome, config=bool(config)):
                    rc, out = self.lint(texto, config, projeto="p-%s-%s" % (nome[-4:], bool(config)))
                    self.assertEqual(rc, 1, out)
                    self.assertIn(sim, out)
                    self.assertNotIn(nao, out)

    def test_at002_caminho_escrito_de_outro_jeito_cai_na_regra_com_barra_normal(self):
        for escrito in (".\\supabase\\migrations\\1.sql", "./supabase/./migrations/1.sql",
                        "supabase/migrations/../migrations/1.sql"):
            with self.subTest(caminho=escrito):
                rc, out = self.lint(caminho_da_linha(ler(SEM), 1, escrito))
                self.assertEqual(rc, 1, out)
                self.assertIn("linha 1 do manifest (supabase/migrations/1.sql)", out)
                self.sem_barra_invertida_no_manifest(out)

    def test_at002_caminho_do_design_com_barra_invertida_nao_conta(self):
        # Windows (v2.72.0): o lint repete o caminho do DESIGN como veio (`D:\a\_temp\...`); a regra é a do caminho do
        # manifest. O nome com `\` imita isso no Mac e no Linux; no Windows, vira uma pasta a mais
        rc, out = self.lint(caminho_da_linha(ler(SEM), 1, ".\\supabase\\migrations\\1.sql"), nome="W\\X")
        self.assertEqual(rc, 1, out)
        self.assertIn("\\", out)
        self.sem_barra_invertida_no_manifest(out)

    def sem_barra_invertida_no_manifest(self, out: str):
        citados = re.findall(r"linha \d+ do manifest \(([^)]*)\)", out)
        self.assertTrue(citados, out)
        for c in citados:
            self.assertNotIn("\\", c, out)

    def test_at002_pasta_com_barra_no_fim_cai_na_regra(self):
        # raio de impacto da release: a normpath tirava a barra, e `supabase/migrations/` escapava da regra
        for escrito in ("supabase/migrations/", "supabase/functions/avisa-pedido/"):
            with self.subTest(caminho=escrito):
                rc, out = self.lint(caminho_da_linha(ler(SEM), 1, escrito))
                self.assertEqual(rc, 1, out)
                self.assertIn("linha 1 do manifest (%s)" % escrito, out)

    def test_at002_glob_sql_do_projeto(self):
        r = self.projeto()
        d = r / "sdd/features/DESIGN_DUAS_CAMADAS.md"
        texto = ler(d)
        i, j = inicio(texto, "Recuperação"), inicio(texto, "Landmines aplicáveis")
        d.write_text(texto[:i] + texto[j:], encoding="utf-8")
        rc, out = self.lint_arquivo(d)
        self.assertEqual(rc, 1, out)
        self.assertIn("linha 3 do manifest (db/migrations/001_pedidos.sql)", out)

    def test_at002_config_achado_e_ilegivel_reprova(self):
        raiz = self.tmp / "ilegivel"
        (raiz / "sdd" / "config.yaml").mkdir(parents=True)   # uma pasta no lugar do arquivo: abrir falha em todo SO
        rc, out = self.lint(ler(COM), projeto="ilegivel")
        self.assertEqual(rc, 1, out)
        self.assertIn("não consegui ler sdd/config.yaml", out)

    def test_at002_report_lint_sem_as_funcoes_reprova_sem_rodar_o_falso(self):
        r = self.tmp / "falso"
        (r / "sdd/bin").mkdir(parents=True)
        shutil.copy(str(LINT), str(r / "sdd/bin/design-lint.py"))
        (r / "sdd/bin/report-lint.py").write_text("import sys\nprint('rodou o falso')\nsys.exit(0)\n", encoding="utf-8")
        d = r / "sdd/features/DESIGN_X.md"
        d.parent.mkdir(parents=True)
        d.write_text(ler(SEM), encoding="utf-8")
        rc, out, err = self.roda([PYTHON, "-B", r / "sdd/bin/design-lint.py", d], r)
        self.assertEqual(rc, 1, out + err)
        self.assertIn("não consegui carregar sdd/bin/report-lint.py", out + err)
        self.assertNotIn("rodou o falso", out + err)

    def test_at002_report_lint_com_import_que_falha_reprova_com_o_motivo(self):
        # revisão do código, rodada 2, N1 do auditor: o import que falha também é "não carrega", sem traceback
        r = self.tmp / "import"
        (r / "sdd/bin").mkdir(parents=True)
        shutil.copy(str(LINT), str(r / "sdd/bin/design-lint.py"))
        (r / "sdd/bin/report-lint.py").write_text("import modulo_que_nao_existe\n" + ler(REPORT_LINT), encoding="utf-8")
        d = r / "sdd/features/DESIGN_X.md"
        d.parent.mkdir(parents=True)
        d.write_text(ler(SEM), encoding="utf-8")
        rc, out, err = self.roda([PYTHON, "-B", r / "sdd/bin/design-lint.py", d], r)
        self.assertEqual(rc, 1, out + err)
        self.assertIn("não consegui carregar sdd/bin/report-lint.py", out + err)
        self.assertNotIn("Traceback", out + err)

    def test_at002_report_lint_normaliza_o_caminho_da_celula(self):
        rl = carrega(ler(REPORT_LINT), str(REPORT_LINT))
        self.assertEqual(rl["caminhos_da_celula"]("`./src/./api/x.py` e `.\\src\\ui\\y.tsx`"),
                         ["src/api/x.py", "src/ui/y.tsx"])
        r = self.projeto()
        self.assertEqual(rl["camadas_dos_caminhos"](str(r), rl["caminhos_da_celula"]("`./src/./api/x.py`")), {"api"})
        self.assertEqual(rl["caminhos_da_celula"]("`src/api/` e `./db/migrations/`"), ["src/api/", "db/migrations/"])


# ── AT-003: a linha de ## Recuperação fora da forma ────────────────────────────────────────────────────────────
class AT003Linha(Lint):
    LINHA_2 = ("| 2 | publica a edge `avisa-pedido` | `supabase functions delete avisa-pedido` e a versão anterior "
               "publicada de novo | sim |")
    LINHA_1 = re.compile(r"(?m)^\| 1 \| cria a tabela `pedidos`.*$")

    def test_at003_numero_inexistente_reversivel_e_como_desfazer(self):
        base = ler(COM)
        self.assertIn(self.LINHA_2, base)
        casos = {
            "# inexistente": (base.replace(self.LINHA_2, self.LINHA_2 + "\n| 9 | outra coisa | volta | sim |"),
                              "## Recuperação cita o # '9', que não existe no manifest"),
            "talvez": (base.replace(self.LINHA_2, self.LINHA_2[:-len("| sim |")] + "| talvez |"),
                       "## Recuperação, # 2: Reversível? 'talvez' (esperado sim ou não)"),
            "vazio": (base.replace(self.LINHA_2, "| 2 | publica a edge |  | sim |"), "## Recuperação, # 2: sem Como desfazer"),
            "traço": (base.replace(self.LINHA_2, "| 2 | publica a edge | — | sim |"), "## Recuperação, # 2: sem Como desfazer"),
            "molde": (base.replace(self.LINHA_2, "| 2 | publica a edge | {o comando de volta} | sim |"),
                      "## Recuperação, # 2: sem Como desfazer"),
            "irreversível sem estratégia": (self.LINHA_1.sub("| 1 | apaga a coluna `antigo` | — | não |", base),
                                            "## Recuperação, # 1: sem Como desfazer (operação irreversível: escreva a "
                                            "estratégia"),
        }
        for nome, (texto, trecho) in casos.items():
            with self.subTest(caso=nome):
                rc, out = self.lint(texto, projeto="p%d" % len(list(self.tmp.glob("p*"))))
                self.assertEqual(rc, 1, out)
                self.assertIn(trecho, out)

    def test_at003_irreversivel_com_estrategia_passa(self):
        rc, out = self.lint(ler(COM))   # a linha 1 é `não`, com backup e a restauração conferida
        self.assertEqual(rc, 0, out)


# ── AT-004: 2 ou mais camadas sem ## Interfaces entre camadas ──────────────────────────────────────────────────
class AT004Interfaces(Lint):
    def test_at004_sem_interfaces_reprova_nomeando_as_camadas(self):
        r = self.projeto()
        rc, out = self.lint_arquivo(r / "sdd/features/DESIGN_DUAS_CAMADAS_SEM_INTERFACES.md")
        self.assertEqual(rc, 1, out)
        self.assertIn("o manifest toca 3 camadas de layers: (api, sql, ui) e falta ## Interfaces entre camadas", out)
        rc, out = self.lint_arquivo(r / "sdd/features/DESIGN_DUAS_CAMADAS.md")
        self.assertEqual(rc, 0, out)

    def test_at004_duas_camadas_e_secao_sem_linha_de_dados(self):
        r = self.projeto()
        d = r / "sdd/features/DESIGN_DUAS_CAMADAS.md"
        texto = ler(d)
        so_duas = caminho_da_linha(texto, 3, "docs/pedidos.md")   # tira a camada sql: ficam api e ui
        i, j = inicio(so_duas, "Interfaces entre camadas"), inicio(so_duas, "Testing Strategy")
        for nome, corpo in (("sem a seção", ""),
                            ("sem linha de dados", "## Interfaces entre camadas\n\n%s\n|---|---|---|---|---|\n\n---\n\n"
                             % CAB_INT)):
            with self.subTest(caso=nome):
                d.write_text(so_duas[:i] + corpo + so_duas[j:], encoding="utf-8")
                rc, out = self.lint_arquivo(d)
                self.assertEqual(rc, 1, out)
                self.assertIn("toca 2 camadas de layers: (api, ui)", out)

    def test_at004_criada_em(self):
        r = self.projeto()
        d = r / "sdd/features/DESIGN_DUAS_CAMADAS.md"
        texto = ler(d)
        self.assertIn("| ui, `src/ui/pedidos.tsx` | 1 |", texto)
        for valor, esperado in (("9", 1), ("talvez", 1), ("", 1), ("existente", 0), ("#3", 0), ("1, 3", 0)):
            with self.subTest(criada_em=valor):
                d.write_text(texto.replace("| ui, `src/ui/pedidos.tsx` | 1 |", "| ui, `src/ui/pedidos.tsx` | %s |" % valor),
                             encoding="utf-8")
                rc, out = self.lint_arquivo(d)
                self.assertEqual(rc, esperado, out)
                if esperado:
                    self.assertIn("Criada em '%s' (esperado o # de uma linha do manifest, ou existente)" % valor, out)
                    # revisão do código, R2: o AT-004 pede as camadas também aqui
                    self.assertIn("o manifest toca 3 camadas de layers: (api, sql, ui)", out)


# ── AT-005: o que passava continua passando ────────────────────────────────────────────────────────────────────
class AT005Continua(Lint):
    def test_at005_uma_camada_e_projeto_sem_layers_passam_sem_as_secoes(self):
        rc, out = self.lint(ler(s1.VALIDO))
        self.assertEqual(rc, 0, out)
        r = self.projeto()
        d = r / "sdd/features/DESIGN_DUAS_CAMADAS_SEM_INTERFACES.md"
        for nome, config in (("sem config", None), ("layers: vazio", "layers:\n  api: \"\"\n  ui:\n"),
                             ("sem layers:", "flow:\n  autonomous: false\n")):
            with self.subTest(caso=nome):
                cfg = r / "sdd/config.yaml"
                if config is None:
                    cfg.unlink()
                else:
                    cfg.write_text(config, encoding="utf-8")
                rc, out = self.lint_arquivo(d)
                self.assertEqual(rc, 0, out)

    def test_at005_acervo_com_o_exit_de_antes(self):
        designs = s1.acervo()
        if not designs:
            self.skipTest("sem sdd/features nem sdd/archive (pacote publicado): o acervo é do repositório")
        antes = self.tmp / "antes" / "design-lint.py"
        antes.parent.mkdir()
        antes.write_text(do_antes("sdd/bin/design-lint.py"), encoding="utf-8")
        for d in designs:
            with self.subTest(design=d.name):
                rc_agora = self.roda([PYTHON, "-B", LINT, d], RAIZ)[0]
                rc_antes = self.roda([PYTHON, "-B", antes, d], RAIZ)[0]
                self.assertEqual(rc_agora, rc_antes)
        self.assertEqual(len(s1.EXCECOES_LINT), 9)   # a lista fechada da s1 não cresceu

    def test_at005_drive_semeia_o_total_com_a_recuperacao_depois_do_manifest(self):
        texto = ler(COM)
        total = int(re.search(r"\*\*Total Files:\*\*\s*(\d+)", texto).group(1))
        self.assertEqual(self.tarefas_do_drive(texto.replace("| Create |", "| Modify |")), total)

    def tarefas_do_drive(self, texto: str) -> int:
        r = self.repo("drive")
        self.git(r, "symbolic-ref", "HEAD", "refs/heads/frente")
        for s in ("sdd/bin/sdd-drive.sh", "sdd/bin/verify-gate.sh", "sdd/bin/sdd-fluxo.sh", "sdd/bin/design-lint.py",
                  "sdd/bin/revisoes-define.py"):
            self.copia(s, r)
        self.escreve(r, "sdd/bin/report-lint.py", "import sys\nsys.exit(0)\n" + ler(REPORT_LINT))
        self.escreve(r, ".gitignore", ".verde\ngate.calls\n")
        self.escreve(r, D_DRIVE, define_drive())
        self.escreve(r, "sdd/features/DESIGN_F.md", texto)
        self.commit(r)
        rc, out, err = self.roda([BASH, "sdd/bin/sdd-drive.sh", "iniciar", D_DRIVE], r)
        self.assertTrue((r / PROGRESS_DRIVE).is_file(), out + err)
        return len(re.findall(r"(?m)^- \[ \] ", ler(r / PROGRESS_DRIVE)))

    def test_at005_report_lint_conta_as_mesmas_camadas_de_antes(self):
        r = self.projeto()
        velho = carrega(do_antes("sdd/bin/report-lint.py"), "report-lint-antes.py")
        novo = carrega(ler(REPORT_LINT), str(REPORT_LINT))
        for feature in ("DUAS_CAMADAS", "DUAS_CAMADAS_SEM_INTERFACES"):
            with self.subTest(feature=feature):
                self.assertEqual(novo["camadas_do_design"](str(r), feature), velho["camadas_do_design"](str(r), feature))
                self.assertEqual(novo["camadas_do_design"](str(r), feature)[0], 3)

    def test_at005_pasta_com_barra_no_fim_conta_como_antes(self):
        # raio de impacto da release: `src/api/` casava `src/api/**` antes da s3 e tem de continuar casando
        r = self.projeto()
        d = r / "sdd/features/DESIGN_DUAS_CAMADAS.md"
        texto = caminho_da_linha(caminho_da_linha(ler(d), 1, "src/api/"), 2, "src/ui/")
        d.write_text(texto, encoding="utf-8")
        velho = carrega(do_antes("sdd/bin/report-lint.py"), "report-lint-antes.py")
        novo = carrega(ler(REPORT_LINT), str(REPORT_LINT))
        self.assertEqual(velho["camadas_do_design"](str(r), "DUAS_CAMADAS")[0], 3)
        self.assertEqual(novo["camadas_do_design"](str(r), "DUAS_CAMADAS"), velho["camadas_do_design"](str(r), "DUAS_CAMADAS"))


# ── AT-006: a cerca, como a sem_cerca do sdd-fluxo.sh ─────────────────────────────────────────────────────────
def funcao(fonte: str, nome: str) -> ast.FunctionDef:
    return next(n for n in ast.walk(ast.parse(fonte)) if isinstance(n, ast.FunctionDef) and n.name == nome)


def python_do_fluxo() -> str:
    """O Python embutido no sdd-fluxo.sh, da `def sem_cerca` até a próxima `def` de 1º nível."""
    texto = ler(FLUXO)
    i = texto.index("\ndef sem_cerca(")
    j = texto.index("\ndef ", i + 1)
    abre = re.search(r"(?m)^ABRE_CERCA = .*$", texto).group(0)
    return "import re\n" + abre + "\n" + texto[i:j]


class AT006Cerca(Lint):
    TEXTOS = (
        "a\n```\nb\n```\nc",
        "````markdown\n```\n| # | x |\n```\n## Recuperação\n````\nfim",
        "```text title=x\n## Interfaces entre camadas\n```\n",
        "~~~\n```\n~~~\nfora",
        "<!--\n## Recuperação\n-->\ndepois",
        "``` em linha ``` não abre\n| 1 |",
        "```\nsem fechamento\n## Recuperação",
        "   ~~~~\n~~~\n   ~~~~  \nx",
    )

    def test_at006_as_2_copias_da_sem_cerca_sao_iguais(self):
        lint_src, fluxo_src = ler(LINT), python_do_fluxo()
        corpo = [ast.dump(n) for n in funcao(lint_src, "sem_cerca").body[1:]]   # sem a docstring
        self.assertEqual(corpo, [ast.dump(n) for n in funcao(fluxo_src, "sem_cerca").body[1:]])
        self.assertEqual(re.search(r"(?m)^ABRE_CERCA = .*$", lint_src).group(0),
                         re.search(r"(?m)^ABRE_CERCA = .*$", ler(FLUXO)).group(0))
        no_lint = carrega("import re\n" + re.search(r"(?m)^ABRE_CERCA = .*$", lint_src).group(0) + "\n"
                          + ast.get_source_segment(lint_src, funcao(lint_src, "sem_cerca")), "lint")
        no_fluxo = carrega(fluxo_src, "fluxo")
        for t in self.TEXTOS:
            with self.subTest(texto=t[:30]):
                self.assertEqual(no_lint["sem_cerca"](t), no_fluxo["sem_cerca"](t))

    def test_at006_secoes_cercadas_nao_atendem_e_migration_cercada_nao_dispara(self):
        com, sem = ler(COM), ler(SEM)
        rec = com[inicio(com, "Recuperação"):inicio(com, "Landmines aplicáveis")]
        for nome, (abre, fecha) in (("4 crases com 3 dentro", ("````markdown\n```\nx\n```\n", "````\n\n")),
                                    ("com rótulo", ("```text title=exemplo\n", "```\n\n")),
                                    ("de tis", ("~~~\n", "~~~\n\n"))):
            with self.subTest(cerca=nome, caso="Recuperação cercada"):
                k = inicio(sem, "Landmines aplicáveis")
                texto = sem[:k] + abre + rec + fecha + sem[k:]
                rc, out = self.lint(texto, projeto="c%d" % len(list(self.tmp.glob("c*"))))
                self.assertEqual(rc, 1, out)
                self.assertIn("linha 1 do manifest", out)
            with self.subTest(cerca=nome, caso="migration cercada"):
                exemplo = ("| # | File | Action | Purpose | Agent | Dependencies |\n|---|---|---|---|---|---|\n"
                           "| 1 | `supabase/migrations/9.sql` | Create | x | (general) | None |\n")
                valido = s1.Lint.valido()
                k = inicio(valido, "File Manifest")
                texto = valido[:k] + abre + exemplo + fecha + valido[k:]
                rc, out = self.lint(texto, projeto="m%d" % len(list(self.tmp.glob("m*"))))
                self.assertEqual(rc, 0, out)

    def test_at006_interfaces_cercada_nao_atende(self):
        r = self.projeto()
        d = r / "sdd/features/DESIGN_DUAS_CAMADAS.md"
        texto = ler(d)
        i, j = inicio(texto, "Interfaces entre camadas"), inicio(texto, "Testing Strategy")
        d.write_text(texto[:i] + "````markdown\n```\nx\n```\n" + texto[i:j] + "````\n\n" + texto[j:], encoding="utf-8")
        rc, out = self.lint_arquivo(d)
        self.assertEqual(rc, 1, out)
        self.assertIn("falta ## Interfaces entre camadas", out)


# ── AT-007 e AT-008: a skill sdd-design, nas 2 variantes ───────────────────────────────────────────────────────
TRAVAS = ("sondagem só leitura", "`[D1 · não se desfaz]`", "a consulta antes de rodar", "OK da pessoa",
          "nunca grava, apaga nem altera esquema", "uma consulta por premissa", "nunca o valor de um registro",
          "a credencial de conexão nunca vai ao DESIGN, à consulta mostrada nem ao", "a premissa fica `pendente`")
ORIGENS = ("`codigo`", "`dados`", "`documentado`", "`informado`", "`conferida`", "`pendente`")


class AT007Skill(Sandbox):
    def test_at007_skill_do_open_pede_as_secoes_e_as_premissas(self):
        skill = plano(ler(SKILL))
        for termo in ("**`## Recuperação`**", CAB_REC, "**`## Interfaces entre camadas`**", "sdd-investigar",
                      "[ ] Premissas com origem e estado",
                      "[ ] ## Recuperação para cada efeito persistente; ## Interfaces entre camadas com 2+ camadas") + ORIGENS:
            self.assertIn(termo, skill)

    def test_at007_modo_web_e_protocolo_pedem_as_secoes_e_as_premissas(self):
        web = plano(ler(WEB / "MODO_WEB.md"))
        protocolo = plano(ler(WEB / "references/design-protocol.md"))
        for termo in ("`## Recuperação`", "`## Interfaces entre camadas`", "premissas com origem e estado") + ORIGENS:
            self.assertIn(termo, web)
        for termo in (CAB_REC, CAB_INT, "backup antes, com a restauração conferida") + ORIGENS:
            self.assertIn(termo, protocolo)
        for p in [WEB / "MODO_WEB.md"] + sorted((WEB / "references").glob("*.md")) + sorted((WEB / "assets").glob("*")):
            with self.subTest(arquivo=p.name):
                self.assertNotIn("sdd/patterns/", ler(p))


class AT007Gerado(BaseGerador):
    def test_at007_skill_gerada_cabe_em_500_linhas_sem_sdd_patterns_e_com_as_travas(self):
        rc, out, err = self.gerar()
        self.assertEqual(rc, 0, out + err)
        pasta = self.starter / "skills/sdd-design"
        gerado = (pasta / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(gerado.splitlines()), 500)
        for p in sorted(pasta.rglob("*.md")):
            with self.subTest(arquivo=p.name):
                self.assertNotIn("sdd/patterns/", p.read_text(encoding="utf-8"))
        self.assertIn("## Recuperação", gerado)
        protocolo = plano((pasta / "references/design-protocol.md").read_text(encoding="utf-8"))
        for termo in TRAVAS:
            self.assertIn(termo, protocolo)


class AT008Sondagem(Sandbox):
    def test_at008_as_travas_nas_2_variantes(self):
        for nome, texto in (("SKILL", plano(ler(SKILL))), ("design-protocol",
                                                            plano(ler(WEB / "references/design-protocol.md")))):
            for termo in TRAVAS + ("decisão de risco", "migration", "dinheiro", "dado de terceiros"):
                with self.subTest(arquivo=nome, termo=termo):
                    self.assertIn(termo, texto)
        web = plano(ler(WEB / "MODO_WEB.md"))
        self.assertIn("ofereça a sondagem só leitura antes de gravar, com as travas de `references/design-protocol.md`",
                      web)


# ── AT-009: o drive com a classe e o roteiro do BLOQUEADO ──────────────────────────────────────────────────────
class AT009Drive(Sandbox):
    def test_at009_acao_revisao_design_cita_a_classe_e_a_skill_o_bloqueado(self):
        acao = plano(re.search(r'"REVISAO_DESIGN": \((.*?)\),\n', ler(DRIVE), re.S).group(1).replace('"', ""))
        self.assertIn("na 8ª coluna, a classe do revisor (— sem ela)", acao)
        skill = plano(ler(RAIZ / ".agents/skills/sdd-drive/SKILL.md"))
        self.assertIn("na 8ª coluna, a `classe` do revisor", skill)
        for termo in ("sai BLOQUEADO (20) com `o DESIGN mudou depois da revisão` ou `não tem a chave deste DESIGN`",
                      "`[D4 · limite de tentativas]`", "`--teto <n+1>`", "continua a numeração do ledger da frente"):
            self.assertIn(termo, skill)


# ── AT-010: a mensagem do lint do ledger, a frase do loop e a nota do template web ─────────────────────────────
class AT010Ledger(s2.Base):
    def test_at010_a_celula_que_falta(self):
        pasta = "EXTERNAL_REVIEW_20261223-000000"
        casos = {"7 sob 8": (s2.CAB7 + " classe |\n" + s2.SEP7 + "---|\n| R1 | HIGH | APLICADA | rodada=D1 | x | nao | %s |\n"
                             % pasta, "falta a célula `classe`", "falta a célula `dano`"),
                 "6 sob 7": (s2.CAB7 + "\n" + s2.SEP7 + "\n| R1 | HIGH | APLICADA | rodada=1 | x | %s |\n" % pasta,
                             "falta a célula `dano`", "falta a célula `classe`")}
        for nome, (tabela, sim, nao) in casos.items():
            with self.subTest(caso=nome):
                p = self.escreve(self.tmp, "LEDGER_REVISAO_%s.md" % nome[0], "# X\n\n" + tabela)
                rc, out = self.lint(p)
                self.assertEqual(rc, 2, out)
                self.assertIn(sim, out)
                self.assertNotIn(nao, out)


class AT010Loop(s1.Fluxo):
    cena = s2.AT008Loop.cena

    def test_at010_chave_ausente_e_hash_diferente(self):
        for nome, campo, frase, outra in (
                ("outro DESIGN", "sdd/features/DESIGN_Y.md=" + "0" * 64, "o META da revisão não tem a chave deste DESIGN "
                 "(sdd/features/DESIGN_X.md)", "≠ o atual"),
                ("hash diferente", "sdd/features/DESIGN_X.md=" + "0" * 64,
                 "o DESIGN mudou depois da revisão (design_sha256 do META ≠ o atual)", "não tem a chave")):
            with self.subTest(caso=nome):
                rc, out, led, _ = self.cena(campo)
                self.assertEqual(rc, 10, out)
                self.assertIn(frase, out)
                self.assertNotIn(outra, out)
                self.assertNotIn("concluída:", led)


class AT010NotaWeb(Sandbox):
    def test_at010_nota_do_advisor_ledger_no_template_web(self):
        nota = plano(s2.secao(ler(TEMPLATES[1]), "Advisor Ledger"))
        self.assertIn("a revisão vai no ledger da revisão da frente, com a rodada `D<n>` e a classe de cada achado", nota)
        self.assertNotIn("sdd/reviews", nota)
        self.assertNotIn("sdd-fluxo", nota)


if __name__ == "__main__":
    unittest.main()
