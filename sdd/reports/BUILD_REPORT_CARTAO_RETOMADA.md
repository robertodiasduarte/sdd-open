# BUILD REPORT: CARTAO_RETOMADA, fatia 1 da F78 (o cartão a pedido)

> Quem volta de uma interrupção escreve "voltei" ou "onde estou" e vê, em até 8 linhas, a frente, para quê, a fatia, a
> fase e a tarefa em andamento da pasta em que está. Comando novo `sdd/bin/cartao.sh`, só leitura; `sdd-roadmap` 1.11.0
> mostra o cartão antes da fila; `sdd-build` 2.22.0 grava a lista de progresso em todo modo, de onde vem a tarefa.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA |
| **Date** | 2026-12-17 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_CARTAO_RETOMADA.md](../features/DEFINE_CARTAO_RETOMADA.md) |
| **DESIGN** | [DESIGN_CARTAO_RETOMADA.md](../features/DESIGN_CARTAO_RETOMADA.md) |
| **Status** | Complete |

revisão do DESIGN: dispensável (2 arquivos novos, sem superfície de segurança); a revisão externa rodou sobre o código.

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 14/14 |
| **Files Created** | 2 (`sdd/bin/cartao.sh`, `tests/test_f78_cartao.py`); os demais, alterados |
| **Build Time** | 1 sessão (2026-12-17) |
| **Tests Passing** | 27 testes da F78; suíte inteira no Verify Gate: 4338 OK, 11 pulados |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | as 2 linhas no mesmo commit dos arquivos |
| `.agents/skills/sdd-build/SKILL.md`, `.agents/skills/sdd-roadmap/SKILL.md` | LM-061 | ✔ tratado | versão trocada nas skills, no `web/MODO_WEB.md` e nos 6 testes que a fixam |
| `.agents/skills/*/SKILL.md` | LM-038 | ✔ tratado | 404 e 371 linhas (teto 500) |
| `sdd/bin/cartao.sh` | LM-014, LM-015, LM-029, LM-030 | ✔ tratado | UTF-8 e `\n` na saída; o `roadmap.sh` roda com o mesmo bash |
| `sdd/bin/cartao.sh` | LM-017 | ✔ tratado | o que falta é dito; sem Python, 64 com o conserto |
| `tests/test_f78_cartao.py` | LM-058 | ✔ tratado | `test -f` no gate |

---

## Candidatos ao playbook

nenhum candidato

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | testes falhando (baseline vermelho) | (direct) | ✅ Complete | - | AT-010 verde antes: é de continuidade |
| 2 | `sdd/bin/cartao.sh` | (direct) | ✅ Complete | - | |
| 3 | `sdd-roadmap` 1.11.0 e o exemplo do cartão | (direct) | ✅ Complete | - | itens 3 e 4 do manifest |
| 4 | `sdd-build` 2.22.0 e as referências | (direct) | ✅ Complete | - | itens 5 a 7 |
| 5 | docs, contrato, MANIFEST e testes de versão | (direct) | ✅ Complete | - | itens 8 a 14 |
| 6 | revisão externa do código | (direct) | ✅ Complete | - | 3 rodadas, 4 achados, todos rebatidos com evidência; loop PRONTO |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 14 itens acoplados: o script, o texto das skills que o chamam e os testes |
| Recomendação | default, um autor mantém o formato da lista igual no script, nas skills e nos testes |
| Decisão do usuário | default, pela rotina do pipeline autônomo pedido por Roberto em 2026-12-17 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | tabela de sabotagens do DESIGN, AT-008 | a sabotagem declarada não era pega: uma proteção de rede cobria a outra e o teste não precisava do remoto | revisar a spec | teste reforçado e DESIGN 1.1 |
| 2 | `sdd/bin/cartao.sh` | a fase pronta saía "com documento pronto"; o DEFINE pede "concluída" | revisar a spec | script, teste e DESIGN alinhados ao DEFINE |
| 3 | `sdd/bin/cartao.sh`, raio de impacto | frente sem nome na fila mostrava outra frente; fatia descartada saía com o motivo no lugar do nome; lista de progresso antiga da main reabria o Build | revisar a spec | 3 consertos, com teste vermelho antes (`evidence/CARTAO_RETOMADA/RAIO.antes.log`), e DESIGN 1.2 |
| 4 | `sdd-build`, lista de progresso | o manifest que cresce no Build deixava a lista incompleta | revisar a spec | a skill manda acrescentar a linha do item novo e commitar a lista |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/cartao.sh` | 406 | (direct) | ✅ | o cartão |
| `tests/test_f78_cartao.py` | 349 | (direct) | ✅ | AT-001 a AT-010 |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

Suíte inteira dentro do Verify Gate (`evidence/CARTAO_RETOMADA/GATE.log`).

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (ce771ce). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-17 · sdd/bin/adversarial-review.sh
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CARTAO_RETOMADA.md` (uma linha por achado)
**Proveniência:** o revisor configurado, `codex`, parou por cota na 1ª tentativa (exit 67); no lugar dele, `openrouter:deepseek/deepseek-v4-pro`, com o auditor `openrouter:qwen/qwen3.7-plus`
**VERDICT do advisor:** APROVADO COM RESSALVAS na rodada 3 (EXTERNAL_REVIEW_20261217-133305); R1 e N1 rebatidos no ledger, 0 graves abertos

---

## Segurança

nenhum (nada recusado nem adiado no Define)

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | a fixture do AT-010 não tinha o que o `sdd-drive.sh` exige de um DEFINE e de um DESIGN | fixture completada; o `.antes.log` foi regravado com o drive sem mudança | pequeno |
| 2 | 1ª execução do Verify Gate vermelha: `test_calco_velho_sai_e_o_novo_fica` estourou 120 s, porque o `rm` da sessão do Claude Code é um protetor que entra em laço no PATH restrito do teste | código sem mudança; Roberto rodou o gate no Terminal, sem o protetor, e saiu verde; ficha do teste a abrir | cerca de 2 h |

---

## Deviations from Design

nenhum além do drift acima

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (script de linha de comando e o texto das skills que o chamam)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 8 sabotagens (AT-001 a AT-008).

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** `cartao.sh` roda numa pasta cuja branch está na fila, the system **shall** sair 0 e imprimir, em até 8 linhas, a frente com o código, o Objetivo da ficha, a fatia com o nome e o que entrega, a fase, o que fazer agora, "Espera de você" e como ver a fila | `evidence/CARTAO_RETOMADA/AT-001.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-001.log` · `evidence/CARTAO_RETOMADA/AT-001.sabotagem.log` |
| AT-002 | **While** o build tem lista de progresso com tarefa pendente, the system **shall** mostrar "tarefa N de M", a 1ª tarefa pendente e o propósito dela no File Manifest; e, com todas prontas, **shall** dizer que faltam o teste final e o relatório | `evidence/CARTAO_RETOMADA/AT-002.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-002.log` · `evidence/CARTAO_RETOMADA/AT-002.sabotagem.log` |
| AT-003 | **When** não há lista de progresso em aberto, the system **shall** mostrar a fase do documento mais avançado, "em andamento" ou "concluída" conforme a marca de fase, com a próxima ação, e a fatia do sufixo `_s<m>` | `evidence/CARTAO_RETOMADA/AT-003.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-003.log` · `evidence/CARTAO_RETOMADA/AT-003.sabotagem.log` |
| AT-004 | **Where** o projeto não usa a fila, ou nenhuma frente tem a branch da pasta, the system **shall** sair 0 com o cartão menor (Feature e o para quê do DEFINE), sem linha de frente, de fatia nem de fila e sem mensagem de erro | `evidence/CARTAO_RETOMADA/AT-004.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-004.log` · `evidence/CARTAO_RETOMADA/AT-004.sabotagem.log` |
| AT-005 | **If** o build está aberto sem lista de progresso, ou com uma lista sem caixinhas, **then** the system **shall** dizer "tarefa não registrada" e **shall** não citar nenhum arquivo como a tarefa | `evidence/CARTAO_RETOMADA/AT-005.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-005.log` · `evidence/CARTAO_RETOMADA/AT-005.sabotagem.log` |
| AT-006 | **If** a pasta está na branch padrão, com HEAD solto ou sem nada começado nem frente na fila, **then** the system **shall** sair 10 sem cartão; **if** há mais de uma feature possível sem marca que decida, **then** **shall** sair 20 com os nomes e aceitar `--feature`; e, fora de git ou com opção desconhecida, **shall** sair 64 com causa e conserto | `evidence/CARTAO_RETOMADA/AT-006.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-006.log` · `evidence/CARTAO_RETOMADA/AT-006.sabotagem.log` |
| AT-007 | **If** a ficha, a fatia, o DEFINE ou o DESIGN traz texto longo, quebra de linha ou caractere de controle, **then** the system **shall** manter cada texto numa linha de até 160 caracteres, sem o caractere, e o cartão em até 8 linhas | `evidence/CARTAO_RETOMADA/AT-007.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-007.log` · `evidence/CARTAO_RETOMADA/AT-007.sabotagem.log` |
| AT-008 | The system **shall** não alterar arquivo, índice nem ref do repositório e não chamar o remoto, mesmo com o remoto inacessível | `evidence/CARTAO_RETOMADA/AT-008.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-008.log` · `evidence/CARTAO_RETOMADA/AT-008.sabotagem.log` |
| AT-009 | The system **shall** instruir: na `sdd-roadmap`, "onde estou" e "voltei" rodando o `cartao.sh` antes da fila, com cada exit tratado; na `sdd-build`, criar a lista de progresso antes da 1ª tarefa e marcar cada uma ao concluir, no formato do `sdd-drive`, sem apagar a que já existe; e documentar o comando no guia da fila (2 línguas), no guia do aluno e nas convenções | `evidence/CARTAO_RETOMADA/AT-009.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-009.log` |
| AT-010 | The system **shall continue to** ler, no `sdd-drive.sh`, a lista de progresso escrita como a `sdd-build` manda, e a dar as mesmas saídas no `roadmap.sh` | `evidence/CARTAO_RETOMADA/AT-010.antes.log` | true | `evidence/CARTAO_RETOMADA/AT-010.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 (4338 testes OK, 11 pulados) · `evidence/CARTAO_RETOMADA/GATE.log`

**Sem prova:** os testes mostram que o cartão diz o que está registrado, não que ele ajuda quem volta de uma
interrupção. Isso pede mostrar o cartão a 2 ou 3 alunos antes da fatia 2.

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

**If Complete:** `sdd-release`, o cartão de retomada a pedido (F78, fatia 1)
