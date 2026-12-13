# BUILD REPORT: ROADMAP_SEM_PERDA_DE_DETALHE — fatia 1 da F62, o verbo anexo

> O verbo `anexo` do gravador da fila (F62, fatia 1): vários documentos de apoio por frente em
> `sdd/anexos/<ID>/<nome>.<ext>`, gravados na branch padrão num commit só; a varredura de dado e segredo antes do
> envio, também na investigação; a lista dos anexos no fim do Prompt de início; nada no quadro; `sdd-roadmap` 1.7.0.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE |
| **Date** | 2026-12-13 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md](../features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md) |
| **DESIGN** | [DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE.md](../features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE.md) |
| **Status** | Complete |

revisão do DESIGN: rodada D1, 1 achado HIGH aplicado (R1, o gravador sem o `docs-varredura.sh` ao lado), no ledger `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE.md`.

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 7/7 |
| **Files Created** | 1 teste (mais 7 alterados) |
| **Lines of Code** | cerca de 590 inserções em código, testes, skill e docs |
| **Build Time** | 1 sessão (2026-12-13) |
| **Tests Passing** | 25 testes da F62; suíte inteira no Verify Gate |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `tests/test_f62_anexo.py` | LM-020 / LM-054 | ✔ tratado | a chave privada, o token e o e-mail de teste são montados em tempo de execução; nenhum log traz o valor |
| `tests/test_f62_anexo.py` | LM-012 | ✔ tratado | o CPF válido nasce pelo dígito verificador, nunca escrito no arquivo |
| `MANIFEST.txt` | LM-037 | ✔ tratado | a linha do teste novo no mesmo commit do teste |
| `tests/test_f53s2_tese.py` | LM-061 | ✔ tratado | a versão da `sdd-roadmap` passou a "1.6.0 ou maior" |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-038 | ✔ tratado | 314 linhas, abaixo do teto de 500 |
| `tests/test_f62_anexo.py` | LM-034 / LM-042 | ✔ tratado | "sem gitleaks" por `path_restrito`, plataforma pelas constantes de `tests/apoio.py` |
| `sdd/bin/roadmap-gravar.sh` | LM-014 | ✔ tratado | a varredura roda com `encoding="utf-8", errors="replace"` |
| `sdd/bin/roadmap-gravar.sh` | LM-072 | N.A. | o gravador só lê o `--de` e a pasta temporária que ele mesmo cria |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sabotagem.sh` `--cmd` `tests/apoio.py`
regra: O `--cmd` da sabotagem roda na raiz de uma cópia sem `.git`; um teste que importa `apoio` (ou outro módulo de `tests/`) por `python3 -m unittest tests.x` falha no import e a sabotagem sai INCONCLUSIVO. **Do instead:** passe `--cmd 'cd tests && … -m unittest test_x.Classe'`, como o Verify Gate faz com `discover -s tests`.
evidencia: sdd/reports/BUILD_REPORT_ROADMAP_SEM_PERDA_DE_DETALHE.md (Issues 1: as 3 sabotagens saíram INCONCLUSIVO pelo import; com `cd tests`, VERDE)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | teste falhando (baseline vermelho) | (direct) | ✅ Complete | - | `AT-nnn.antes.log`; AT-009 verde antes (não regressão) |
| 2 | verbo `anexo`, `nome_anexo`, `varrer` e `--aceito-nao-conferido` no gravador | (direct) | ✅ Complete | - | a varredura vale para `anexo`, `investigacao` e `incluir --investigacao` |
| 3 | a linha dos anexos no `roadmap.sh ficha --prompt` | (direct) | ✅ Complete | - | lida da mesma ref da ficha |
| 4 | `sdd-roadmap` 1.7.0 | (direct) | ✅ Complete | - | quando usar; OK antes do `--push` e do `--aceito-nao-conferido` |
| 5 | `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` | (direct) | ✅ Complete | - | - |
| 6 | `tests/test_f62_anexo.py` e `MANIFEST.txt` | (direct) | ✅ Complete | - | 25 testes |
| 7 | revisão do código (rodadas 1 a 3) | (direct) | ✅ Complete | - | 4 achados aplicados nas rodadas 1 e 2; rodada 3 sem achados |

**Legend:** ✅ Complete | 🔄 In Progress | ⏳ Pending | ❌ Blocked

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 8 arquivos, acoplados (o teste chama o gravador e o leitor; a skill e as docs citam o uso) |
| Recomendação | default — um autor lembra nomes e mensagens entre o gravador, o leitor e os testes |
| Decisão do usuário | default, pipeline autônomo pedido pelo Roberto, 2026-12-13 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `sdd/bin/roadmap-gravar.sh` | os trechos das sabotagens do AT-005 (`p.returncode`) e do AT-006 (`regras(rel, dados, False)`) | revisar a spec | tabela de sabotagens do DESIGN atualizada para o código real |
| 2 | `tests/test_f53s2_tese.py` | arquivo fora do manifest: o teste da fatia 2 da F53 fixava a `sdd-roadmap` 1.6.0 (LM-061) | desvio aprovado | a versão passou a "1.6.0 ou maior"; nenhum outro teste mudou |
| 3 | `sdd/bin/roadmap-gravar.sh` | nome reservado do Windows recusado (revisão, rodada 1, R1) | desvio aprovado | regra a mais na redução do nome, coberta pelo AT-002 |
| 4 | `sdd/bin/roadmap-gravar.sh` | o "já entrou" do anexo olha só o anexo, não a fila inteira (revisão, rodada 1, R2) | desvio aprovado | o AT-008 pede saída 0 quando o pedido já está na padrão |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f62_anexo.py` | 394 | (direct) | ✅ | AT-001 a AT-010 |
| `sdd/reports/evidence/ROADMAP_SEM_PERDA_DE_DETALHE/` | - | (direct) | ✅ | antes, depois, sabotagens, gate e o vermelho da revisão |

---

## Verification Results

### Lint

lint: slot vazio

```text
N/A - project.lint_cmd e project.typecheck_cmd vazios (o repositório do pacote não tem sdd/config.yaml)
```

**Status:** ⏭️ Skipped

### Typecheck

```text
N/A - não configurado
```

**Status:** ⏭️ Skipped

### Testes

```text
F62: 25 testes OK. Vizinhas do gravador (F33, F33s2, F33s3, F34, F38, F40, F53s2, F59, F59s2): OK.
Suíte inteira: dentro do Verify Gate (evidence/ROADMAP_SEM_PERDA_DE_DETALHE/GATE.log).
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (65ac540). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-13 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** APROVADO na rodada 4, revisor e auditor completos, 0 achados (`sdd-fluxo.sh loop --teto 4`: PRONTO; `adversarial-review.sh --conferir`: CONFERE, diversidade vendor)
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE.md`
**Proveniência:** revisor `codex` (gpt-6.1-sol) nas 5 rodadas (D1, 1 a 4); auditor `openrouter:deepseek/deepseek-v4-flash` falhou por credencial nas rodadas D1 a 3 (OPENROUTER_API_KEY fora do ambiente da sessão) e rodou na 4 (US$ 0,0018); nenhuma engine trocada; revisor2 dispensado na rodada 4 (sem superfície de risco)
**Teto:** o laço tem teto de 3 rodadas; a rodada 4 foi só a revisão completa do mesmo código da 3, com o auditor, e rodou com `--teto 4`

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D1 | R1: o gravador seguia sem o `docs-varredura.sh` ao lado | HIGH | APLICADA | DESIGN Decision 3; `test_sem_varredura_ao_lado_recusa_com_e_sem_a_opcao` |
| 1 | R1: nome reservado do Windows (`com1.md`) quebrava com traceback | MED | APLICADA | `EXTERNAL_REVIEW_20261213-140216`; `test_nome_reservado_do_windows_recusado`, vermelho antes |
| 1 | R2: o anexo já na padrão saía 20 quando outra frente mudou no meio | MED | APLICADA | `test_o_mesmo_pedido_com_a_fila_mudada_por_outra_sessao_sai_0`, vermelho antes |
| 2 | R1: a investigação era varrida antes da troca do `{{CODIGO}}` | HIGH | APLICADA | `EXTERNAL_REVIEW_20261213-141100`; `test_o_texto_final_com_o_codigo_trocado_e_o_conferido`, vermelho antes |
| 2 | R2: subpasta de `sdd/anexos/<ID>/` aparecia como anexo no prompt | LOW | APLICADA | `test_subpasta_nao_entra_na_lista`, vermelho antes |
| 3 | sem achados (só o revisor) | - | - | `EXTERNAL_REVIEW_20261213-141817` |
| 4 | sem achados (revisor e auditor) | - | - | `EXTERNAL_REVIEW_20261213-152628` |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define registrou S10 e S17 como já atendidos (AT-005, AT-006, AT-002, AT-004); nada recusado nem adiado |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | as 3 sabotagens saíram INCONCLUSIVO na 1ª chamada: o `--cmd` rodava `-m unittest tests.test_f62_anexo` na raiz da cópia, e o import de `apoio` falhava | `--cmd 'cd tests && … -m unittest test_f62_anexo.<Classe>'`; candidato ao playbook | pequeno |
| 2 | o AT-009 saía vermelho no antes: o `quadro --json` traz o sha do commit | o teste compara com os shas normalizados (`sem_commit`) | pequeno |
| 3 | o teste da F53 fatia 2 fixava a `sdd-roadmap` 1.6.0 (LM-061) | "1.6.0 ou maior" | pequeno |
| 4 | o auditor da revisão externa não rodou nas rodadas D1 a 3 (credencial fora do ambiente) | o Roberto apontou `~/.config/rdd-eval.env`; a rodada 4 carregou só a variável no comando e completou | pequeno |
| 5 | os 10 `AT-nnn.antes.log` da 1ª gravação mostravam a falha dos testes, mas terminavam em `[exit=0]` (o exit gravado não era o do comando) e sem o `-v` do log de depois; o `report-lint` recusou | refeitos numa cópia limpa da `origin/main` com o teste final e o mesmo comando do log de depois: 9 vermelhos (exit 1) e o AT-009 verde; os logs de depois refeitos no código final | pequeno |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| nome reservado do Windows recusado | revisão, rodada 1, R1 | mais uma recusa no AT-002, com o conserto |
| o "já entrou" do anexo compara só o anexo | revisão, rodada 1, R2 | o AT-008 sai 0 mesmo com outra frente mudada |
| a investigação é varrida depois da troca do `{{CODIGO}}`, por tentativa | revisão, rodada 2, R1 | a varredura confere os bytes que vão ao commit |
| a lista do prompt pega só arquivos (blob) | revisão, rodada 2, R2 | subpasta não vira anexo |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto não tem `sdd/config.yaml` com `layers:`; é o próprio pacote: scripts, skill e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código (4 rodadas, a última com o auditor) e as 3 sabotagens, refeitas no commit final.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a pessoa roda `roadmap-gravar.sh anexo <ID> --de <arquivo> --push` com uma frente da fila, the system **shall** gravar `sdd/anexos/<ID>/<nome>.<ext>` na `origin/<padrão>` num commit só (`roadmap: anexo <ID> <nome>.<ext>`), sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff do anexo e não enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-001.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-001.log` |
| AT-002 | The system **shall** dar ao anexo o nome do `--nome` ou do arquivo, reduzido pela regra (minúsculas sem acento, `[a-z0-9-]`, até 60), com a extensão do arquivo em `md`, `txt`, `csv`, `json`, `yaml` ou `yml` (`md` sem extensão) | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-002.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-002.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-002.sabotagem.log` |
| AT-003 | **When** a frente já tem anexos e a pessoa grava de novo um nome que existe, the system **shall** trocar só aquele anexo, deixando os outros como estão; e, com o mesmo conteúdo, **shall** sair 10 sem commit | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-003.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-003.log` |
| AT-004 | **If** a frente não está na fila, o arquivo está vazio, fora de UTF-8, tem byte nulo, passa de 100 KB, tem extensão fora da lista ou o nome fica vazio depois da redução, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-004.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-004.log` |
| AT-005 | **If** a varredura acha segredo, e-mail de pessoa, certificado, CPF/CNPJ válido ou compactado no anexo ou na investigação (`anexo`, `investigacao`, `incluir --investigacao`), **then** the system **shall** recusar com exit 2, citando a regra e a linha sem o trecho e sem o caminho temporário, e não enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-005.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-005.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-005.sabotagem.log` |
| AT-006 | **If** a varredura sai NÃO CONFERIDO (sem gitleaks) ou o `docs-varredura.sh` não está ao lado do gravador, **then** the system **shall** recusar com exit 2 e o conserto; **where** a pessoa passa `--aceito-nao-conferido`, the system **shall** ainda recusar um arquivo com e-mail de pessoa, CPF/CNPJ válido ou chave privada, e gravar o limpo dizendo, na saída, que a busca de segredo do gitleaks não rodou; sem o `docs-varredura` ao lado, **shall** recusar também com a opção | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-006.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-006.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-006.sabotagem.log` |
| AT-007 | **When** a frente tem anexos na branch padrão, `roadmap.sh ficha <ID> --prompt` **shall** imprimir o prompt e, depois de uma linha em branco, `Anexos da frente (sdd/anexos/<ID>/): ` com os nomes em ordem alfabética; e, sem anexo, **shall** imprimir só o prompt, como hoje | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-007.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-007.log` |
| AT-008 | **When** o 1º push é recusado e, na nova busca, o mesmo anexo mudou na padrão por outra sessão, the system **shall** parar com exit 20 sem regravar; e, se o anexo na padrão já é o pedido, **shall** sair 0 dizendo que o envio tinha entrado | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-008.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-008.log` |
| AT-009 | The system **shall continue to** dar o mesmo `quadro` e `quadro --json` (mesmas chaves por frente, nenhum nome nem conteúdo de anexo) com e sem anexos na padrão, e a mesma saída de todos os outros verbos para entradas que a varredura deixa passar | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-009.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-009.log` |
| AT-010 | The system **shall** documentar o verbo no uso do gravador (`-h`), na skill `sdd-roadmap` (quando usar: documento de apoio que a conversa levantou e que a frente vai precisar; o OK antes do `--push` e antes do `--aceito-nao-conferido`) e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-010.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/AT-010.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 (`--strict`, 4057 testes, 10 pulados, sobre o código final `d8aeb4d`) · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE/GATE.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| desempenho | N.A. (sem banco; o DEFINE marca N.A.) | - | ✅ |

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` — o verbo `anexo` do gravador e a varredura antes do envio (F62, fatia 1)
