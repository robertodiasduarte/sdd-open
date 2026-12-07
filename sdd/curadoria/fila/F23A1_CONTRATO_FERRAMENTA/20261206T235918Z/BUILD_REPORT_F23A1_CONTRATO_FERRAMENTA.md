# BUILD REPORT: F23A1 Contrato de ferramenta (fatia A1+A2 da F23, Grupo A: IA confiável)

> O inventário de prompts do DESIGN ganha o Tipo `ferramenta`: cada função que a IA do app chama vira uma linha, com um
> bloco `#### Ferramenta N:` de 6 campos (efeito, reversível?, alternativa só leitura, confirmação humana, argumentos com
> efeito externo e quem a usa). O `design-lint.py` confere o contrato; as skills de design, build, prompt-builder,
> segurança e loop-builder, nos dois modos, e os docs ensinam a regra; a Build exige o teste "a chamada da IA sem a
> confirmação humana não executa".

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F23A1_CONTRATO_FERRAMENTA (família F23_ECONOMIA_MENSURAVEL, Grupo A) |
| **Date** | 2026-12-06 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_F23A1_CONTRATO_FERRAMENTA.md](../features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md) |
| **DESIGN** | [DESIGN_F23A1_CONTRATO_FERRAMENTA.md](../features/DESIGN_F23A1_CONTRATO_FERRAMENTA.md) (v1.3) |
| **Status** | Complete — Verify Gate verde em `5ab9890` (3.791 testes, 15 pulados); 6 revisões externas do código (o limite de 3 rodadas passou, com o OK do Roberto na 6ª: ver Advisor Ledger) |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 19/19 linhas do manifest, mais os testes de versão, 6 rodadas de consertos de revisão e o ledger |
| **Files Created** | 1 de código: `tests/test_f23a1_ferramenta.py` (36 testes); o resto é edição de 18 arquivos do manifest e 11 testes de versão |
| **Lines of Code** | ver `git diff --stat origin/main..HEAD` |
| **Build Time** | 2026-12-06, 0h34m ativos de build (marcas da fase) e 0h36m de revisão; o gate inteiro leva cerca de 50 min |
| **Tests Passing** | Verify Gate exit 0 no commit final (3.791 testes em 44 min, 15 pulados (`evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r7.log`)); partida: 3.775 testes na 2ª volta; `test_design_lint` 78 testes (35 de antes + 43 da classe `Ferramentas`) |
| **Agents Used** | 19 executores em contexto novo (1 tarefa por subagente), 0 especialistas |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 19 linhas de manifest em 1 camada (texto de skills, 1 lint, testes), cada tarefa com o arquivo e o teste dela |
| Recomendação | briefs — o `sdd-drive.sh` roda uma tarefa por subagente em contexto novo e o script decide o gate |
| Decisão do usuário | pipeline autônomo até a release (prompt de sessão e "siga o pipeline ate o release", 2026-12-06) |
| Refatorar | ligado (padrão) |

---

## Landmines lidas no build

Varredura `sdd/bin/playbook-lint.sh --grep` em 2026-12-06 (termos: design-lint, inventário, prompt-builder, starter, MANIFEST,
eval, ferramenta): LM-001, LM-002, LM-011, LM-012, LM-035, LM-037, LM-038, LM-053, LM-054, LM-060 — ✔ tratado ou N.A. conforme a
tabela do DESIGN. Hit novo do build: nenhum além do candidato abaixo (`git add -f`).

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `git add -f` `__pycache__` `.pyc` `publish-gate` `undeclared file`
regra: `git add -f <pasta>` (usado para pôr evidência ignorada no commit) também força `.pyc` e `__pycache__` que o `.gitignore` barra; o `publish-gate` recusa o pacote ("undeclared file") e o Verify Gate inteiro, depois de montar a cópia limpa, gasta uma das 3 rodadas do `sdd-drive.sh`. **Do instead:** `git add -f` só com o caminho exato do arquivo, e `git ls-files | grep -c '\.pyc'` antes do commit.
evidencia: sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r5.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | molde do inventário: Tipo `ferramenta`, regra do nome e bloco | (general) | ✅ Complete | — | `655c6c1` |
| 2 | `design-lint.py` confere o contrato | (general) | ✅ Complete | — | `1480663` |
| 3 | classe `Ferramentas` em `test_design_lint.py` | (general) | ✅ Complete | — | `e551221` |
| 4 | `DESIGN_TEMPLATE.md` | (general) | ✅ Complete | — | `57538be` |
| 5 | regra `<tools>` do prompt-builder | (general) | ✅ Complete | — | `87a996b` |
| 6 | integração do prompt-builder | (general) | ✅ Complete | — | `d43fee9` |
| 7 | sdd-prompt-builder v2.3.0 | (general) | ✅ Complete | — | `869674f` |
| 8 | sdd-design v2.13.0 (passo 5.5) | (general) | ✅ Complete | — | `7b03a8b` |
| 9 | modo web da sdd-design: Type `tool` | (general) | ✅ Complete | — | `586df57` |
| 10 | `web/MODO_WEB.md` do sdd-design | (general) | ✅ Complete | — | `e4e2a96` |
| 11 | sdd-build v2.19.0 | (general) | ✅ Complete | — | `8e29eb0` |
| 12 | gate de prompts do modo web da sdd-build | (general) | ✅ Complete | — | `dad62a5` |
| 13 | `web/MODO_WEB.md` do sdd-build | (general) | ✅ Complete | — | `2a66e2c` |
| 14 | S20 do catálogo e sdd-seguranca v1.7.1 | (general) | ✅ Complete | — | `0bfd18d` |
| 15 | loop-builder: `safety_and_effects` aponta para a linha; v1.0.3 | (general) | ✅ Complete | — | `7848c00` |
| 16 | `docs/llm-in-code.md` | (general) | ✅ Complete | — | `58e2bdf` |
| 17 | `docs/pt-BR/llm-in-code.md` | (general) | ✅ Complete | — | `536db0a` |
| 18 | `tests/test_f23a1_ferramenta.py` | (general) | ✅ Complete | — | `fb4afbe` |
| 19 | `MANIFEST.txt` | (general) | ✅ Complete | — | `c5683bf` |

**Legend:** ✅ Complete | 🔄 In Progress | ⏳ Pending | ❌ Blocked

**Agent Key:**
- `(general)` = executor em contexto novo, sem especialista no projeto

---

## Agent Contributions

| Agent | Files | Specialization Applied |
|-------|-------|------------------------|
| (general) | 19 | só os Patterns 3 e 4 do DESIGN (mensagens exatas do lint e frases por arquivo) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | 11 testes de versão (`test_contrato_build_release`, `test_correcoes_w0`, `test_f15_slots_textos`, `test_f18_f20_textos`, `test_f19_textos`, `test_f27_textos`, `test_f36s4`, `test_f36s5`, `test_f36s6`, `test_f39` e `test_f41_s3_custo_no_quadro`) | o manifest não os listava: fixam versões antigas das skills | desvio aprovado (consequência de subir as versões) | pins atualizados; `test_f41` passou a pular só o `check-ignore` sem `.git` (falha que já existia na `main` em `git archive`) |
| 2 | DESIGN | frases do gate web em português (os arquivos de referência do modo web são em português) | revisar a spec | DESIGN v1.2 |
| 3 | `design-lint.py` e DESIGN (Pattern 3) | a revisão externa achou furos de borda do lint: número repetido, só separadores, chaves concretas, traço em marcação, `N.A.` na irreversível, # entre prompt e ferramenta | revisar a spec | DESIGN v1.3 e testes novos |
| 4 | molde (`LLM_PROMPTS_DESIGN.md`) | o critério "a ação muda algo" deixava de fora a ferramenta que só lê, contra o DEFINE ("cada ferramenta que a IA chama") | revisar a spec | roteador e docs: toda ferramenta que a IA chama entra |

Varredura de prompt: nenhum arquivo do manifest é prompt de produção (são moldes e regras de skill).

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f23a1_ferramenta.py` | 209 | (general) | ✅ | frases do Pattern 4 por arquivo com mutante, AT-009, 6 campos do molde × lint, sem provedor nem 11 dígitos |

---

## Verification Results

### Lint · Typecheck

N/A — o Open não tem `sdd/config.yaml` com `lint_cmd` nem `typecheck_cmd`.

lint: slot vazio

### Testes

```text
$ bash sdd/bin/sdd-drive.sh verificar sdd/features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md --fundo   # HEAD 5ab9890
   │ Ran 3791 tests in 2656.125s
   │ OK (skipped=15)
✅ GATE VERDE (test) — pass_when: 'exit 0' satisfeito (rc=0).
```

Voltas do Verify Gate (`sdd-drive.sh`): r1 vermelha (7 falhas: linhas do modo web, meses das versões, teste sem `.git`), r2 verde em
`b500d3f` (3.775 testes), r3 e r6 paradas por mim para refazer sobre o commit final (não gastam rodada), r5 vermelha por 2 `.pyc`
que entraram no commit por `git add -f` (`publish-gate` G3), r7 verde em `5ab9890` (3.791 testes, 15 pulados). Os 2 commits
depois dele só trazem evidência (`37a2ca6`, `666f76d`).

**Status:** ✅ Pass | 0 Fail

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (e33e5a0). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-06 · `sdd/bin/adversarial-review.sh` (pastas em `sdd/reports/reviews/`)
**VERDICT do advisor:** rodada 6 sem grave; 1 MED confirmado e adiado para o backlog (falso positivo de `{0, 1, 2}` em argumento), 2 LOW rebatidos com evidência.
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_F23A1_CONTRATO_FERRAMENTA.md` (uma linha por achado, com a marca `dano`; conferido por `sdd/bin/ledger-revisao-lint.sh`)
**Proveniência:** revisor codex (assinatura, `gpt-6.1-sol`); 2º revisor claude (superfície de risco: segurança), `claude-opus-5-5` nas rodadas 1 a 3 e `claude-sonnet-5-5` na 4; auditor OpenRouter `deepseek/deepseek-v4-flash`; sem fallback de engine.

| Rodada | Pasta | Achados | Decisão |
|---|---|---|---|
| DESIGN D1 | `EXTERNAL_REVIEW_20261206-153058` | 1 HIGH de escopo | rebatido (a revisão pediu a implementação, que é a fase Build) |
| código 1 | `EXTERNAL_REVIEW_20261206-174358` | 7 + 3 do auditor | 8 aplicados com teste, 2 rebatidos (`nenhum: só lê` é decisão do DESIGN) |
| código 2 | `EXTERNAL_REVIEW_20261206-175452` | 7 + 0 | 6 aplicados, 1 rebatido com evidência (teste sem `.git`) |
| código 3 | `EXTERNAL_REVIEW_20261206-180446` | 6 + 1 do auditor | 6 aplicados com teste, 1 rebatido (`sk-` sem 32 caracteres não é chave; varredura NADA ACHADO) |
| código 4 (conferência da versão final) | `EXTERNAL_REVIEW_20261206-181135` e `-181227` | 7 + 2 e 2 + 2 | 7 aplicados com teste, 6 rebatidos com evidência; a 4ª a 6ª rodadas passaram o limite de 3 (ver Decidi sozinho) |
| código 5 | `EXTERNAL_REVIEW_20261206-192920` | 3 | 1 aplicado com teste (`isdecimal`), 2 rebatidos com evidência |
| código 6 (conferência final, a que a release confere) | `EXTERNAL_REVIEW_20261206-194649` | 3 | 1 MED confirmado e adiado (backlog), 2 LOW rebatidos; `--conferir`: sha256 igual |

Custo: pago US$ 0,0253 (OpenRouter); claude, codex e o resto por assinatura, nominal US$ 4,87 + n/d na revisão e ≈ US$ 19,15 + n/d na
frente toda (`sdd/reports/CUSTO_F23A1_CONTRATO_FERRAMENTA.md`). Nada acima do teto de US$ 20 pago.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | N.A. | o Define marcou segurança N.A.: a fatia só muda texto do método e um lint (sem login, rota pública, dado de terceiros, upload, banco nem chamada paga); S20 e S21 seguem como referência no catálogo |

Varredura `bash sdd/bin/seguranca-varredura.sh --base origin/main`: NADA ACHADO em 2026-12-06 (inclui a forma `sk-` do exemplo ilustrativo, que a LM-054 manda descrever em palavras).

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | 1ª volta do Verify Gate com 7 falhas (linhas do modo web, meses das versões, teste sem `.git`) | consertos no `b500d3f`; o `test_f41` falha em `git archive` desde antes (também na `main`) | +1 gate (~50 min) |
| 2 | o drive exigiu o `## Advisor Ledger` no DESIGN antes do gate | seção criada (`f1012da`) | — |
| 3 | `git add -f` pôs 2 `.pyc` no commit; o `publish-gate` recusou (G3) | saíram do git (`fc1022c`); candidato ao playbook | +1 rodada do drive e 1 gate (~50 min) |
| 4 | a 4ª revisão (conferência) ainda achou furos de borda do lint | aplicados com teste (`5ab9890`); sem 5ª revisão (ver Decidi sozinho) | +1 gate |
| 5 | `sabotagem.sh --cmd` com `| tail` esconde o exit e dá falso vermelho | `--cmd` sem pipe | +1 min |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| `FORMA_ARGUMENTO` passa de `\S` para "ao menos um caractere de palavra depois dos dois-pontos" | R1 e R2 das rodadas 2 e 3: traço, mesmo entre crases, não é validação; `-100 <= x` é | DESIGN v1.3 |
| constantes novas `CHAVE_MOLDE_FERRAMENTA`, `SO_SEPARADORES` e `NAO_SE_APLICA` | rodadas 1 a 4: chaves concretas (`{10,11}`), campo só de separadores e `N.A.` na irreversível | só dentro de `lint_ferramentas`; as 2 condições das sabotagens seguem 1 vez no arquivo |
| número repetido (linha ou bloco de ferramenta, ou ferramenta com o # de um prompt) é falta | R1 da rodada 1 e N2 da 4 | falta nova só para DESIGN com linha `ferramenta` |

---

## Blockers (if any)

| Blocker | Required Action | Owner |
|---------|-----------------|-------|
| nenhum | — | — |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (texto de skills e moldes, 1 lint e testes; o Open não tem `layers:`)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada) — os ATs foram provados por execução, um log por AT, com o log de antes e as sabotagens

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **Where** o inventário de `## LLM Prompts` tem uma linha `Tipo=ferramenta` com o bloco `#### Ferramenta N:` completo e `Usada por` citando uma linha de prompt, o `design-lint.py` **shall** sair 0, sem exigir dela os campos de prompt (Autônomo?, Verification interna, Eval mínimo pré-ship). | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-001.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-001.log` |
| AT-002 | **If** o bloco de uma linha `ferramenta` não tem Efeito, Reversível?, Argumentos com efeito externo ou Usada por, ou o tem vazio, entre chaves ou só com traço, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o campo. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-002.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-002.log` |
| AT-003 | **If** `Reversível?` não é `sim` nem `não`, ou é `não` e a `Alternativa só leitura` ou a `Confirmação humana` falta ou está vazia, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-003.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-003.log`, `evidence/F23A1_CONTRATO_FERRAMENTA/AT-003.sabotagem.log` |
| AT-004 | **If** um item de `Argumentos com efeito externo` não traz a validação em código (forma `` `argumento`: validação ``, itens separados por `;`, ou a palavra `nenhum`), **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o argumento. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-004.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-004.log`, `evidence/F23A1_CONTRATO_FERRAMENTA/AT-004.sabotagem.log` |
| AT-005 | **If** `Usada por` cita um número que não é linha `one-shot` nem `loop` do inventário, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o número. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-005.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-005.log` |
| AT-006 | O `design-lint.py` **shall continue to** dar o mesmo exit e as mesmas faltas para DESIGN sem linha `ferramenta` (sem a seção de prompts, só com `one-shot` e `loop`, e os DESIGNs de `sdd/features/`), e a contar linhas e blocos juntos (uma linha de ferramenta sem bloco é falta). | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-006.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-006.log` |
| AT-007 | O molde do inventário, a regra `<tools>` e a integração do prompt-builder, a `sdd-design` e a `sdd-build` (nos dois modos), a S20 da `sdd-seguranca` e a `sdd-loop-builder` **shall** trazer o Tipo `ferramenta` e as frases do contrato, conferidos por teste de texto com um mutante que tira a frase. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-007.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-007.log` |
| AT-008 | O pacote **shall** manter a suíte inteira verde, com o gerador do starter verde (troca em `scripts/starter/trocas/` para texto que só vale no Open), todo arquivo novo no `MANIFEST.txt` e as skills dentro do teto de 500 linhas. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-008.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-008.log` |
| AT-009 | A `sdd-build` (nos dois modos) **shall** exigir, para cada ferramenta com `Reversível?` = `não`, um teste em que a chamada vinda da IA sem a confirmação humana não executa a ação, e o contrato **shall** dizer que a confirmação é do código, não do prompt. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-009.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-009.log`, `evidence/F23A1_CONTRATO_FERRAMENTA/AT-009.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 em 5ab9890 · `evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r7.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| lint sobre os DESIGNs existentes | mesmo exit e mesmas faltas | iguais ao lint de `e33e5a0` (AT-006) | ✅ |

---

## Decidi sozinho

| Decisão | Opções | Escolha e motivo | Reversível |
|---|---|---|---|
| fatiamento do Grupo A | S1 = A1+A2 / S2 = A3+A4 · tudo junto · 4 fatias | S1 e S2 (recomendado da INVESTIGAÇÃO): a S1 não depende da S2 | sim |
| só linhas `ferramenta` são conferidas | avisar prompt sem linha de ferramenta · só conferir as linhas | só as linhas (DEFINE, edge cases): achar "ferramenta" no texto dá aviso falso | sim (YAGNI) |
| modo web só em texto | lint no modo web · só texto | só texto: o aluno do starter não tem `design-lint.py` | sim |
| `nenhum: só lê` vale | exigir só a palavra · aceitar texto depois | aceitar (DESIGN, Pattern 3); o auditor pediu o contrário nas rodadas 1 e 2 e foi rebatido | sim |
| a ferramenta que só lê também entra no inventário | só a que muda algo · toda ferramenta que a IA chama | toda (DEFINE); a rodada 2 pegou o molde dizendo o contrário | sim |
| comparação com o lint de antes só onde há `.git` | embutir o lint antigo no pacote · golden da fixture + comparação por git | golden da fixture roda no gate; a comparação com `sdd/features` roda onde há `.git` (a pasta não existe no pacote do gate) | sim |
| revisões 4 a 6 passaram do limite de 3 rodadas | parar e perguntar · aplicar e seguir · dispensar | perguntei ao Roberto (2026-12-06), que escolheu "mais 1 revisão e publicar": a 6ª foi a conferência da versão final, sem mais código depois dela; o MED que ela achou (`{0, 1, 2}` lido como molde) ficou como pendência 🐛 na ficha | sim |
| pins de versão dos testes | pular os testes · subir os pins | subir os pins (mais seguro: o teste continua conferindo a versão) | sim |
| `test_f41_s3_custo_no_quadro` pula só o `check-ignore` sem `.git` | pular o teste todo · pular o trecho que precisa do git | pular só o trecho (os asserts de `.gitattributes` seguem rodando) | sim |
| drive sem commit do PROGRESS | commitar o PROGRESS · deixar fora | fora (`sdd/reports/progress/` e `sdd/traces/` ficam sem commit, como nas outras frentes) | sim |

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida (nenhum "por raciocínio")
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` — contrato de ferramenta (A1+A2 da F23), com a 10ª geração do starter a decidir pelo Roberto.
