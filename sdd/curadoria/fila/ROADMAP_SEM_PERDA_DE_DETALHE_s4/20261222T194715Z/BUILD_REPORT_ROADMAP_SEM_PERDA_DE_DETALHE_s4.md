# BUILD REPORT: ROADMAP_SEM_PERDA_DE_DETALHE_s4 — fatia 4 da F62, a investigação com mais de um destino

> Várias investigações por frente (`investigacao <ID> --de <arquivo> --nome <nome>` grava
> `sdd/investigacoes/<ID>/<nome>.md`), o verbo `apontamento` (uma linha em `sdd/apontamentos/<ID>.md` para a
> investigação ou o anexo de outra frente, com troca no lugar e `--retirar`), o Prompt de início e o comando novo
> `roadmap.sh investigacoes <ID>` com a data de cada investigação e os apontamentos, o `investigacao-resumo.sh` que
> grava fora do repositório só os itens e as seções escolhidos, e o Verify Gate que reconhece
> `sdd/investigacoes/<ID>.md` na linha Investigação (D-3). `sdd-roadmap` 1.12.0.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s4 |
| **Date** | 2026-12-21 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md](../features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md) |
| **DESIGN** | [DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md](../features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md) |
| **Status** | Complete |

revisão do DESIGN: rodada D1 (o `review-design` disse EXIGIDO: 3 arquivos novos); 1 achado do auditor aplicado (N1).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 10/10 |
| **Files Created** | 3 (`sdd/bin/apontamentos.py`, `sdd/bin/investigacao-resumo.sh`, `tests/test_f62_apontamento.py`), mais 11 alterados |
| **Lines of Code** | cerca de 1640 inserções em código, testes, skill e docs |
| **Build Time** | 2 sessões (2026-12-21 e 2026-12-22) |
| **Tests Passing** | 62 testes da s4; suíte inteira no Verify Gate (4671 de 4672; a falha de ambiente dispensada pelo Roberto) |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | as linhas de `sdd/bin/apontamentos.py`, `sdd/bin/investigacao-resumo.sh` e `tests/test_f62_apontamento.py` no mesmo commit dos arquivos |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-061 | ✔ tratado | `grep -rnF '1.11.0'`: o teste `tests/test_f73_upgrade_atrasado.py` fixa a versão e passou a 1.12.0; versão, linha de versão e **Abertura** em 1.12.0; `check-versions.py --base v2.64.0` VERDE |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-038 | ✔ tratado | 383 linhas (teto 500) |
| `sdd/bin/investigacao-resumo.sh` | LM-064 | ✔ tratado | modo 100644, como os outros scripts do pacote; roda por `bash` |
| `tests/test_f62_apontamento.py` | LM-012 | ✔ tratado | o CPF e o e-mail de teste nascem em tempo de execução, como na s1 a s3 |
| `sdd/bin/roadmap.sh` | LM-081 | ✔ tratado | `git fetch` em 2026-12-21: a `origin/main` só trouxe commits de fila (F23, F90), sem mudar `sdd/bin`, skills, docs nem tests |
| (nenhum arquivo gerado) | LM-022 | N.A. | nenhum gerador nesta fatia |

---

## Candidatos ao playbook

| Candidato | Por quê |
|---|---|
| `git log --format=%cs` só existe no git ≥ 2.25; o pacote promete git ≥ 2.20: usar `--format=%cd --date=short` | o teste da F33 s3 pega o `%cs` no leitor, mas só na suíte inteira; o Build da s4 escreveu `%cs` de novo e o Verify Gate reprovou |

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | teste falhando (baseline vermelho) | (direct) | ✅ Complete | - | `AT-nnn.antes.log` numa cópia de `abe70f68` (antes do código) com o teste final e o mesmo comando |
| 2 | `sdd/bin/apontamentos.py`: molde da linha, alvo nas 3 formas, leitura, troca no lugar, retirar, data do cabeçalho | (direct) | ✅ Complete | - | um lugar só para o gravador e o leitor |
| 3 | `investigacao --nome` no gravador | (direct) | ✅ Complete | - | `sdd/investigacoes/<ID>/<nome>.md`; sem `--nome`, o endereço de hoje |
| 4 | verbo `apontamento` no gravador: opções, recusas, varredura, reenvio, aviso antes do envio | (direct) | ✅ Complete | - | `--texto` ou `--retirar`; o aviso do G14 sem `--push` |
| 5 | `roadmap.sh investigacoes <ID>` e o bloco no `ficha --prompt` | (direct) | ✅ Complete | - | "conferida em" pelo cabeçalho, senão "gravada em" pelo último commit; ⚠️ no alvo que sumiu |
| 6 | `sdd/bin/investigacao-resumo.sh` | (direct) | ✅ Complete | - | `--listar`, `--itens`, `--secoes`, `--para` fora de repositório, varredura, avisos |
| 7 | `verify-gate.sh` reconhece `sdd/investigacoes/<ID>.md` e a extra | (direct) | ✅ Complete | - | o defeito anotado na s3 (Issue 3 de lá) |
| 8 | `sdd-roadmap` 1.12.0, `DEFINE_TEMPLATE.md`, `docs/fronts-queue.md` e a versão em pt-BR, `docs/cli-conventions.md`, `WORKFLOW_CONTRACTS.yaml` | (direct) | ✅ Complete | - | "retirar não é eliminar" e `sdd/apontamentos/` no caminho do G14 |
| 9 | `tests/test_f62_apontamento.py`, o teste de versão e `MANIFEST.txt` | (direct) | ✅ Complete | - | AT-001 a AT-010 |
| 10 | revisão do código | (direct) | ✅ Complete | - | 8 rodadas: 14 achados aplicados (rodadas 1 a 4, 6 e 7), 8 do auditor rebatidos com prova; rodadas 5 e 8 sem achados do revisor |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 14 arquivos, acoplados (o gravador e o leitor importam o mesmo `apontamentos.py`; skill e docs citam o uso; 1 teste fixa a versão da `sdd-roadmap`) |
| Recomendação | default — um autor mantém o molde da linha igual no gravador, no leitor e nos testes |
| Decisão do usuário | default, pipeline autônomo pedido pelo Roberto, 2026-12-21 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `sdd/bin/investigacao-resumo.sh` | o destino dentro de repositório recusa também quando o git não lê a pasta (`.git` numa pasta acima) e no repositório bare (revisão, rodadas 1 e 3) | desvio aprovado | coberto pelo AT-008 |
| 2 | `sdd/bin/investigacao-resumo.sh` e `sdd/bin/apontamentos.py` | a cerca fecha só com o mesmo caractere, de comprimento igual ou maior e sem texto; a data e a versão do cabeçalho ignoram o que está em cerca (revisão, rodadas 1 a 3) | desvio aprovado | coberto pelo AT-005 e pelo AT-007 |
| 3 | `sdd/bin/investigacao-resumo.sh` | itens e seções que se cruzam saem uma vez, na ordem do documento; o título de nível 1 também fecha a seção; o aviso de item de fora olha o que o resumo leva (revisão, rodadas 1, 2 e 4) | desvio aprovado | coberto pelo AT-007 |
| 4 | `sdd/bin/apontamentos.py` | o teto de 300 caracteres vale também na leitura: a linha acima dele é fora do molde (revisão, rodada 2) | desvio aprovado | coberto pelo AT-005 |
| 5 | `sdd/bin/investigacao-resumo.sh` | o nome do repositório conta como palavra inteira, de qualquer tamanho (revisão, rodada 4) | desvio aprovado | coberto pelo AT-007 |
| 7 | `tests/test_f62_apontamento.py` | o AT-010 ficou em 2 classes: `AT010_ContinuaIgual` (o que já existia; antes verde, o quadro com o arquivo de apontamentos posto direto na semente) e `AT010_VersaoDoModuloNovo` (a conferência de versão do módulo novo; antes vermelho) | desvio aprovado | o `report-lint` exige o antes verde no `shall continue to` com o mesmo comando |
| 8 | `sdd/bin/roadmap-gravar.sh` | no reenvio do `--retirar`, o arquivo da padrão com linha fora do molde não é dado como já retirado (revisão, rodada 6) | desvio aprovado | coberto pelo AT-006 |
| 9 | `sdd/bin/roadmap.sh` | as investigações extras saem na ordem do caminho, não da linha do `ls-tree` (revisão, rodada 6) | desvio aprovado | coberto pelo AT-005 |
| 10 | `sdd/bin/investigacao-resumo.sh` | a data e a versão do cabeçalho vêm só da linha que começa com `Conferido em` (ou `Commit`); o repositório de origem do aviso é o do arquivo de verdade, com o link simbólico resolvido (revisão, rodadas 6 e 7) | desvio aprovado | coberto pelo AT-007 |
| 6 | `sdd/bin/roadmap.sh` | a data "gravada em" usa `%cd --date=short` (git 2.20), não `%cs` (achado do Verify Gate) | desvio aprovado | `test_f33s3_roadmap_quadro.AT002_Json`; vermelho antes em `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/GATE-CS.antes.log` |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/apontamentos.py` | 153 | (direct) | ✅ | o molde da linha do apontamento, num lugar só |
| `sdd/bin/investigacao-resumo.sh` | 397 | (direct) | ✅ | o resumo com o que foi escolhido |
| `tests/test_f62_apontamento.py` | 772 | (direct) | ✅ | AT-001 a AT-010 e os testes das revisões |
| `sdd/reports/evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/` | - | (direct) | ✅ | antes, depois, sabotagens, gate e o vermelho de cada conserto |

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
s4: 57 testes OK. Suíte inteira: dentro do Verify Gate (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/GATE.log).
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (2434362f). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-21 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** APROVADO na rodada 9: revisor e auditor sem achados (`sdd-fluxo.sh loop`: PRONTO), conferida sobre o código final
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md`
**Proveniência:** revisor `codex` (gpt-6.1-sol) na D1 e nas 9 rodadas; auditor `openrouter:deepseek/deepseek-v4-flash` em todas (chave carregada só no comando); nenhuma engine trocada; revisor2 dispensado em todas (sem superfície de risco)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D1 | N1 (auditor): o título com até 3 espaços antes do # não era seção | MED | APLICADA | `EXTERNAL_REVIEW_20261221-171740`; `test_titulo_com_espacos_antes_do_cerquilha` |
| 1 | R1: o git que não lê a pasta de `--para` não prova que ela está fora de repositório | HIGH | APLICADA | `EXTERNAL_REVIEW_20261221-173025`; `test_dentro_de_repositorio_que_o_git_nao_le_tambem_recusa`, vermelho antes |
| 1 | R2: a cerca aninhada fechava com outro marcador | MED | APLICADA | `test_cerca_aninhada_nao_fecha_com_outro_marcador`, vermelho antes |
| 1 | R3: o item que entrou pela seção era dado como de fora | LOW | APLICADA | `test_item_que_entrou_pela_secao_nao_e_dado_como_de_fora`, vermelho antes |
| 1 | N1 (auditor): nome reservado do Windows na extra | MED | REBATIDA_EVIDENCIA | `sdd/bin/roadmap-gravar.sh:622` já recusa; `test_nome_reservado_e_nome_vazio_recusados` verde |
| 2 | R1: item e seção que se cruzam saíam duas vezes, fora de ordem | MED | APLICADA | `EXTERNAL_REVIEW_20261221-173628`; `test_item_e_secao_que_se_cruzam_saem_uma_vez_na_ordem_do_documento`, vermelho antes |
| 2 | R2: a frase acima do teto no arquivo passava na leitura | MED | APLICADA | `test_frase_acima_do_teto_no_arquivo_e_fora_do_molde`, vermelho antes |
| 2 | R3: data de exemplo dentro de cerca contava | MED | APLICADA | `test_data_de_exemplo_dentro_de_cerca_nao_conta`, vermelho antes |
| 2 | N1 (auditor): `m_frente.group(1)` com `m_frente` vazio | HIGH | REBATIDA_EVIDENCIA | a condição do Python é avaliada antes do ramo; `test_sem_cabecalho_e_fora_de_sdd_investigacoes` verde |
| 3 | R1: data e commit de exemplo em cerca entravam no cabeçalho do resumo | MED | APLICADA | `EXTERNAL_REVIEW_20261221-174338`; `test_data_e_commit_de_exemplo_em_cerca_nao_contam`, vermelho antes |
| 3 | R2: destino num repositório bare | MED | APLICADA | `test_dentro_de_repositorio_bare_recusa`, vermelho antes |
| 3 | N1 (auditor): reenvio da investigação sem conferir a mudança no meio | HIGH | REBATIDA_EVIDENCIA | `sdd/bin/roadmap-gravar.sh:1514` para com 20; `test_a_mesma_extra_com_outro_texto_no_meio_sai_20` verde |
| 4 | R1: o título de nível 1 não fechava a seção (o apêndice entrava) | HIGH | APLICADA | `EXTERNAL_REVIEW_20261221-174755`; `test_titulo_de_nivel_1_fecha_a_secao`, vermelho antes |
| 4 | R2: nome curto do repositório não avisava | LOW | APLICADA | `test_nome_curto_do_repositorio_tambem_avisa`, vermelho antes |
| 5 | N1 (auditor): recuo da subseção no `--listar` | MED | REBATIDA_EVIDENCIA | a saída tem 3 espaços; `test_listar_mostra_itens_e_secoes` verde |
| 5 | sem achados do revisor | - | - | `EXTERNAL_REVIEW_20261221-175350` |
| 6 | R1: o reenvio do `--retirar` dava a linha fora do molde como já retirada | MED | APLICADA | `EXTERNAL_REVIEW_20261222-061447`; `test_retirar_com_a_linha_fora_do_molde_no_meio_nao_sai_0`, vermelho antes |
| 6 | R2: data e commit citados no meio do texto entravam no cabeçalho do resumo | MED | APLICADA | `test_data_e_commit_citados_no_meio_do_texto_nao_contam`, vermelho antes |
| 6 | R3: as extras saíam na ordem do hash | LOW | APLICADA | `test_extras_na_ordem_do_nome_e_nao_do_hash`, vermelho antes |
| 6 | N1 (auditor): `Conferido em` no meio da linha no leitor | MED | REBATIDA_EVIDENCIA | só o começo da linha conta; `test_conferido_em_no_meio_da_linha_nao_e_a_data` verde antes |
| 6 | N2 (auditor): arquivo sem título `##` | MED | REBATIDA_EVIDENCIA | só a linha que começa com `Conferido em` vale, e ela é o próprio campo |
| 6 | N3 (auditor): o gate leria a coluna errada | HIGH | REBATIDA_EVIDENCIA | o `split` do awk deixa `c[1]` vazio; `test_investigacao_da_frente_nao_avisa` verde |
| 7 | R1: investigação lida por link simbólico perdia o aviso do nome do repositório | MED | APLICADA | `EXTERNAL_REVIEW_20261222-063622`; `test_investigacao_lida_por_link_simbolico_tambem_avisa`, vermelho antes |
| 8 | N1 (auditor): tabela do topo daria a data e a versão | HIGH | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261222-065558`; `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/REVISAO-R8-N1.log` |
| 8 | sem achados do revisor | - | - | `EXTERNAL_REVIEW_20261222-065558` |
| 9 | sem achados (revisor e auditor), sobre os testes ajustados para o Windows | - | - | `EXTERNAL_REVIEW_20261222-092132` |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define registrou S10 e S17 como já atendidos (AT-004, AT-003); nada recusado nem adiado |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | os testes falhavam no push da semente depois de o gravador enviar (non-fast-forward) | a base de teste sincroniza a semente antes (`em_dia`) | pequeno |
| 2 | o vermelho antes do código não foi gravado no começo | refeito numa cópia `git archive abe70f68` com o teste final, com a nota no log (como na s3) | pequeno |
| 3 | o 1º Verify Gate reprovou: `test_f33s3_roadmap_quadro.AT002_Json` (o `%cs` no leitor) | trocado por `%cd --date=short`; vermelho e verde em `GATE-CS.antes.log` e `GATE-CS.log`; o 1º gate guardado em `GATE-1.log` | pequeno |
| 4 | `test_python_resolver.Limpeza` falha nesta sessão (a guarda de `rm` no PATH da sessão) | falha igual numa cópia limpa da `origin/main` (`evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/RESOLVER-MAIN.log`); fora do raio da fatia | nenhum |
| 7 | a 1ª publicação foi barrada pela CI do Windows: `AT001_Extra.test_nome_reservado_e_nome_vazio_recusados` (o Git Bash expande `***` como curinga) e `AT003_Recusas.test_recusas_sem_commit` (a quebra de linha não chega inteira num argumento) | o nome vazio passou a `!!!`, e o caso da quebra de linha roda só fora do Windows; o código não mudou; a tag v2.65.0 é recriada no commit corrigido | pequeno |
| 6 | o gate final (sobre o código das 8 rodadas) saiu 2 só com o `test_python_resolver.Limpeza` (4671 de 4672) | dispensado pelo Roberto em 2026-12-22 (WAIVED, teste vermelho comprovadamente pré-existente; o registro no ledger da release) | nenhum |
| 5 | no 2º gate, `test_f75_chave_e_data.Volta` (sinal na leitura da chave, sensível a tempo) falhou em 32,8 s; no 1º gate passou em 3,0 s | não usa arquivo desta fatia; sozinho passa 3 vezes em 0,85 s (`evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/F75-VOLTA.log`) | nenhum |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| destino em repositório que o git não lê, ou bare, também recusa | revisão, rodadas 1 e 3 | o resumo nunca cai dentro de um repositório |
| regras de cerca e de título como no Markdown comum | revisão, rodadas 1 a 4 | o resumo leva o que a pessoa escolheu, nada a mais |
| teto da frase também na leitura | revisão, rodada 2 | o leitor e o gravador concordam sobre o molde |
| `%cd --date=short` no lugar de `%cs` | Verify Gate | o leitor funciona no git 2.20 |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto não tem `sdd/config.yaml` com `layers:`; é o próprio pacote: scripts, skills e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 4 sabotagens.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a pessoa roda `roadmap-gravar.sh investigacao <ID> --de <arquivo> --nome <nome> --push`, the system **shall** gravar `sdd/investigacoes/<ID>/<nome>.md` na `origin/<padrão>`, num commit só com ele, sem mudar `sdd/investigacoes/<ID>.md`, as outras extras, `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff, a linha do aviso antes do envio, e não enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-001.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-001.log` |
| AT-002 | **When** a pessoa roda `roadmap-gravar.sh apontamento <ID> --para <caminho> --texto <frase> --push` com um alvo de outra frente que existe na padrão, the system **shall** pôr a linha `- <caminho> · <frase>` em `sdd/apontamentos/<ID>.md` (no fim, ou no lugar da linha do mesmo alvo), num commit só com ele; e, **when** roda com `--retirar`, **shall** tirar só essa linha; as outras ficam byte a byte | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-002.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-002.log` |
| AT-003 | **If** a frente não está na fila, o alvo não existe na padrão, está fora das 3 formas, é da própria frente ou (no retirar) não está no arquivo, a frase está vazia ou passa de 300 caracteres, ou o arquivo da padrão está fora do molde, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada; e, se nada muda, **shall** sair 10 | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-003.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-003.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-003.sabotagem.log` |
| AT-004 | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido na frase, na investigação extra ou no resumo, ou a frase ou o resumo traz a dispensa `docs-varredura:`, **then** the system **shall** recusar com exit 2, sem o trecho na saída e sem gravar nada; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-004.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-004.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-004.sabotagem-resumo.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-004.sabotagem.log` |
| AT-005 | **When** a frente tem investigação ou apontamento, `roadmap.sh ficha <ID> --prompt` **shall** mostrar, depois do prompt e antes dos anexos, cada investigação com "conferida em" ou "gravada em" e a data, e cada apontamento com o caminho, a data (se o alvo é investigação), a frase e ⚠️ se o alvo não existe mais; `roadmap.sh investigacoes <ID>` **shall** mostrar o mesmo bloco, sair 11 sem nenhum e 2 com linha fora do molde; e o `lint` **shall** aceitar as extras de uma frente da fila | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-005.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-005.log` |
| AT-006 | **When** o 1º push é recusado porque outra sessão mudou a padrão, the system **shall** conferir o alvo de novo e refazer o apontamento sobre o arquivo novo; **if** a linha do mesmo alvo, ou a mesma investigação extra, mudou nesse meio, **then** **shall** sair 20 sem enviar; e, se a padrão já tem o resultado pedido, **shall** sair 0 dizendo que o envio tinha entrado | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-006.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-006.log` |
| AT-007 | **When** a pessoa roda `investigacao-resumo.sh <investigação> --itens <I-nn,…>` e/ou `--secoes <n,…>` com `--para <arquivo>`, the system **shall** gravar só o cabeçalho e o que foi escolhido, com a classe e a evidência de cada afirmação sem mudança, sem o nome do repositório nem o do arquivo de origem no cabeçalho; e **shall** mostrar na tela o aviso do que a varredura não reconhece, os itens citados que ficaram de fora e se o texto traz o nome do repositório; `--listar` **shall** mostrar os códigos e as seções numeradas | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-007.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-007.log` |
| AT-008 | **If** um item ou uma seção não existe ou se repete no documento, nada foi escolhido, o `--para` já existe ou fica dentro de um repositório git, ou a investigação não é texto em UTF-8, **then** the system **shall** recusar (2, ou 64 no erro de uso) com o conserto e sem gravar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-008.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-008.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-008.sabotagem.log` |
| AT-009 | **When** a linha Investigação do DEFINE traz `sdd/investigacoes/<ID>.md` ou `sdd/investigacoes/<ID>/<nome>.md`, com ou sem crases, o `verify-gate.sh` **shall** seguir sem o aviso; **if** a linha falta, está vazia ou traz o molde sem preencher, **then** **shall** avisar como hoje, sem mudar o exit; e a skill `sdd-roadmap`, o `DEFINE_TEMPLATE.md`, os `-h` e os 2 guias da fila **shall** documentar os comandos, a leitura do resumo pela pessoa, que retirar não apaga do histórico, que a frase e a investigação extra não trazem dado pessoal de terceiros, e o caminho do pedido de eliminação (G14) para os arquivos novos | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-009.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-009.log` |
| AT-010 | The system **shall continue to** gravar a investigação sem `--nome` no endereço de hoje, dar o mesmo `quadro --json`, `estado --json` e `sdd/ROADMAP.md` com e sem extras e apontamentos, dar o mesmo `ficha --prompt` para a frente sem investigação e sem apontamento, e aplicar a conferência de versão do gravador também ao módulo novo | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-010.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-010.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-010.versao.log` (a parte nova; antes: `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-010.versao.antes.log`, vermelho) |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 2 (`--strict`, 4672 testes, 11 pulados, sobre `0f4633ef`, o código final): a única falha é `test_python_resolver.Limpeza`, de ambiente (falha igual na `origin/main`: `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/RESOLVER-MAIN.log`), dispensada pelo Roberto em 2026-12-22 · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/GATE.log`. Gates anteriores: `GATE-1.log` (achou o `%cs`, consertado).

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
- [x] All verification checks pass — o Verify Gate final saiu 2 só com a falha de ambiente do Issue 4, dispensada pelo Roberto (Issue 6)
- [x] All tests pass — fora a de ambiente, que falha igual na `origin/main`
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` — a investigação com mais de um destino (F62, fatia 4)
