# BUILD REPORT: CARTEIRA_DE_FRENTES — fatia 1, a conta da frente

> A conta da frente (F53, fatia 1): `carteira.sh` (conta, conferir, lista) em frações exatas, a conta gravada pelo
> gravador da fila no mesmo commit da inclusão, o "não fazer" com as horas poupadas, a máscara de reais no quadro e a
> `sdd-roadmap` 1.5.0 na ordem nova (conta primeiro, ficha curta depois).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES |
| **Date** | 2026-12-11 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_CARTEIRA_DE_FRENTES.md](../features/DEFINE_CARTEIRA_DE_FRENTES.md) |
| **DESIGN** | [DESIGN_CARTEIRA_DE_FRENTES.md](../features/DESIGN_CARTEIRA_DE_FRENTES.md) |
| **Status** | Complete |

revisão do DESIGN: exigida (4 arquivos novos); feita nas rodadas D1 a D4, laço PRONTO (`sdd/reviews/LEDGER_REVISAO_CARTEIRA_DE_FRENTES.md`).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 12/12 |
| **Files Created** | 4 (mais 8 alterados) |
| **Lines of Code** | cerca de 1.550 inserções em código, testes, skill e docs |
| **Build Time** | 1 sessão (2026-12-11) |
| **Tests Passing** | 39/39 da F53; suíte inteira no Verify Gate |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `tests/fixtures/carteira/casos.json` | LM-012 | ✔ tratado | a nota do caso de 12 meses trazia o número do float por extenso (mais de 11 dígitos); o publish-gate barrou, e a nota virou texto |
| `quadro --json` | LM-054 | ✔ tratado | nenhum texto de caso com forma de chave |
| `tests/test_f53_carteira_de_frentes.py` | LM-030 | ✔ tratado | o teste não exporta `PYTHONIOENCODING` |
| `sdd/bin/carteira.sh` | LM-014 / LM-015 / LM-017 | ✔ tratado | cabeçalho `_sdd_0` e saída UTF-8 com `\n`, como o `roadmap.sh` |
| `sdd/bin/roadmap-gravar.sh` | LM-064 | ✔ tratado | a conta entra pelo mesmo `montar_commit` em bytes |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Processo
sup: `rebase` `release` `roadmap-gravar.sh`
regra: Duas frentes em paralelo no mesmo script de base (o gravador da fila) colidem na release, e a versão da skill que uma já publicou deixa de valer para a outra. **Do instead:** antes do Verify Gate final, `git fetch` e compare `origin/main` com a base da branch; se a main andou no mesmo arquivo, rebaseie e reaplique sobre a estrutura nova antes de rodar gate, sabotagens e revisão.
evidencia: sdd/reports/BUILD_REPORT_CARTEIRA_DE_FRENTES.md (Issues 2: a F59 publicou a v2.48.0 com o incluir sem ID durante o build)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Processo
sup: `sinal` `SIGINT` `&` `teste de tempo` `gate`
regra: Lançar o Verify Gate (ou qualquer suíte) com `&` num shell não interativo faz cada processo nascer ignorando o SIGINT, e um teste que manda Ctrl-C ao processo (o `test_sinal_na_serie_mata_o_agente` da F23) falha só ali, parecendo instável. **Do instead:** rode a suíte em primeiro plano ou pelo segundo plano da ferramenta do agente, nunca com `&` ou `nohup … &`; um vermelho de sinal visto só no gate se confere rodando o teste das duas formas antes de culpar a carga (LM-031).
evidencia: sdd/reports/BUILD_REPORT_CARTEIRA_DE_FRENTES.md (Issues 4: o mesmo subteste caiu em 2 gates lançados com &, e passou em primeiro plano)
ficha: —
mordeu_antes: LM-031 (parecia carga)
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | teste e casos falhando (baseline vermelho) | (direct) | ✅ Complete | - | `AT-nnn.antes.log` |
| 2 | `carteira.sh` e o molde da conta | (direct) | ✅ Complete | - | 16 testes da fórmula verdes de primeira |
| 3 | máscara e recusa de reais no `roadmap.sh` | (direct) | ✅ Complete | - | - |
| 4 | `--conta`, verbo `conta`, "não fazer", recusas no gravador | (direct) | ✅ Complete | - | refeito sobre o incluir da F59 |
| 5 | `sdd-roadmap` 1.5.0 e `como-falar.md` | (direct) | ✅ Complete | - | remontada sobre a 1.4.0 da F59 |
| 6 | docs, `cli-conventions`, MANIFEST | (direct) | ✅ Complete | - | - |

**Legend:** ✅ Complete | 🔄 In Progress | ⏳ Pending | ❌ Blocked

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 12 arquivos, acoplados (o gravador chama o `carteira.sh`; os testes chamam os dois) |
| Recomendação | default — um autor lembra nomes e assinaturas entre o script e o gravador |
| Decisão do usuário | default, pipeline autônomo pedido pelo Roberto, 2026-12-11 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `sdd/bin/roadmap-gravar.sh` | a F59 (publicada na v2.48.0 durante o build) tirou o `<ID>` do `incluir`: o gravador dá o código F<n>. A conta segue o mesmo caminho da ficha: `sdd/contas/F<n>.md`, com `{{CODIGO}}` no título | desvio aprovado (a main mudou) | rebase e reaplicação; testes com o código F3 |
| 2 | `.agents/skills/sdd-roadmap/SKILL.md` | a versão 1.4.0 foi usada pela F59; esta frente sobe para 1.5.0 | desvio aprovado | versão 1.5.0; o Open sobe para v2.49.0 |
| 3 | `sdd/bin/carteira.sh` | trechos das sabotagens com constantes nomeadas (`p > NAO_FAZER_ACIMA`) em vez do literal 36 | revisar a spec | tabela de sabotagens do DESIGN atualizada |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/carteira.sh` | 477 | (direct) | ✅ | conta, conferir, lista |
| `tests/fixtures/carteira/casos.json` | 169 | (direct) | ✅ | 20 casos, fonte única da fórmula |
| `tests/test_f53_carteira_de_frentes.py` | 510 | (direct) | ✅ | AT-001 a AT-013 |
| `sdd/templates/CONTA_FRENTE_TEMPLATE.md` | 31 | (direct) | ✅ | molde da conta |

---

## Verification Results

### Lint

lint: slot vazio

```text
N/A - project.lint_cmd e project.typecheck_cmd vazios
```

**Status:** ⏭️ Skipped

### Typecheck

```text
N/A - não configurado
```

**Status:** ⏭️ Skipped

### Testes

```text
Suíte da F53: 38 testes OK. Vizinhas (F33, F33S2, F33S3, F38, F40, F59, decisoes, docs, skill_lint): 280 testes OK.
Suíte inteira: dentro do Verify Gate (evidence/CARTEIRA_DE_FRENTES/GATE.log).
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-11 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** PRONTO (`sdd-fluxo.sh loop`, rodada 3 de 3, 0 grave aberto)
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CARTEIRA_DE_FRENTES.md`
**Proveniência:** revisor `codex`, auditor `openrouter:deepseek/deepseek-v4-flash`; revisor2 dispensado nas 3 rodadas (sem superfície de risco)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1 | R1: o gravador relia escolha e motivo diferente do `carteira.sh` (linha com recuo) | HIGH | APLICADA | `EXTERNAL_REVIEW_20261211-174811`; teste do não fazer com recuo, vermelho antes |
| 1 | R2: multa com "não sei" nas vezes num ano dava TypeError | MED | APLICADA | 2 casos novos no `casos.json`, vermelhos antes |
| 1 | R3: ponto de equilíbrio na multa | MED | REBATIDA_EVIDENCIA | na multa V = 1 é artifício do DEFINE; o auditor discordou |
| 2 | R1: comentário apagado fundia duas linhas da conta | HIGH | APLICADA | `EXTERNAL_REVIEW_20261211-181453`; caso de comentário entre linhas, vermelho antes |
| 2 | R2: equilíbrio na multa (de novo) | MED | REBATIDA_EVIDENCIA | o mesmo da rodada 1 |
| 2 | R3: frente sem arquivo de conta fora do "sem conta" | MED | REBATIDA_EVIDENCIA | "sem conta" é o veredito de uma conta gravada; frente sem conta é da fila antiga (AT-011) |
| 2 | N1: texto do nunca se paga no melhor caso | MED | REBATIDA_EVIDENCIA | no melhor caso manter = 0 e ganho > 0; o ramo não ocorre |
| 3 | R1: equilíbrio na multa (de novo) | MED | REBATIDA_EVIDENCIA | o mesmo das rodadas 1 e 2 |
| 3 | R2: espaço Unicode na escolha | MED | APLICADA | `EXTERNAL_REVIEW_20261211-182105`; gravador lê linha a linha com strip(); caso com espaço não separável, vermelho antes |
| 3 | N1: o mesmo N1 da rodada 2 | MED | REBATIDA_EVIDENCIA | o auditor diz que as validações impedem o cenário |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define aplicou o S17 (AT-013); nada recusado nem adiado |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o publish-gate barrou a nota do caso de 12 meses (LM-012: mais de 11 dígitos seguidos) | a nota virou texto | pequeno |
| 2 | a F59 publicou a v2.48.0 durante o build, com o `incluir` sem ID e a `sdd-roadmap` 1.4.0 | rebase sobre a main; gravador e skill reaplicados sobre a estrutura nova; sabotagens e gate refeitos | médio |
| 3 | a revisão do código achou 3 vezes o mesmo tipo de defeito: dois leitores da conta (gravador e `carteira.sh`) com regras diferentes | o gravador passou a ler linha a linha como o `carteira.sh`; 3 casos no teste do não fazer | médio |
| 4 | dois Verify Gates finais caíram no mesmo subteste da F23 (`test_sinal_na_serie_mata_o_agente`, SIGINT) | causa: o gate foi lançado com `&` num shell não interativo, e o processo nasce ignorando o SIGINT; provado rodando o teste sozinho em primeiro plano (OK) e com `&` (ERROR); gate refeito sem `&` | grande (2 gates de ~50 min) |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| `incluir --conta` sem `<ID>`; a conta vai para `sdd/contas/F<n>.md` | o incluir da F59 | o molde da conta tem `{{CODIGO}}` no título |
| `sdd-roadmap` 1.5.0 e Open v2.49.0 | a 1.4.0 e a v2.48.0 foram da F59 | só o número |
| `escolha` aceita também `sem conta` e `obrigatoria`, iguais ao veredito | sem isso, o "sem conta" pediria motivo para entrar | o `conferir` recusa `obrigatoria` fora da frente obrigatória |
| a data da decisão "não fazer" é a `data` da conta | a decisão sai determinística e igual à da conta | - |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto não tem `sdd/config.yaml` com `layers:`; é o próprio pacote: scripts, skill e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código (4 rodadas) e as 5 sabotagens.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a skill `sdd-roadmap` inclui uma frente não obrigatória, the system **shall** fazer as 4 perguntas da conta, uma por vez, e devolver "se paga em N", o ponto de equilíbrio, o custo por unidade e um dos 4 vereditos, todos vindos do script | `evidence/CARTEIRA_DE_FRENTES/AT-001.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-001.log` |
| AT-002 | **When** o script recebe o caso da conciliação e o do painel, the system **shall** devolver "cerca de 5 semanas" e "cerca de 30 anos" | `evidence/CARTEIRA_DE_FRENTES/AT-002.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-002.log` |
| AT-003 | **When** o script recebe 600 × 2 min, hora R$ 50, manter R$ 300 + 6 h e 40 h de implantação, the system **shall** devolver 8 h líquidas, payback de 5 meses, equilíbrio de 460, R$ 1,67 e R$ 1,00, e "fazer agora" | `evidence/CARTEIRA_DE_FRENTES/AT-003.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-003.log` |
| AT-004 | **If** o ganho por mês é menor ou igual ao custo de manter, **then** the system **shall** devolver "não fazer" com "nunca se paga", sem payback | `evidence/CARTEIRA_DE_FRENTES/AT-004.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-004.log` · `evidence/CARTEIRA_DE_FRENTES/AT-004.sabotagem.log` |
| AT-005 | **When** o aluno aceita "não fazer", the system **shall** gravar a conta e a frente com a decisão num commit só, e a lista **shall** mostrar as horas poupadas e o total | `evidence/CARTEIRA_DE_FRENTES/AT-005.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-005.log` |
| AT-006 | **When** o aluno escolhe outro caminho, the system **shall** gravar o veredito, a escolha e o motivo; o gravador **shall** recusar a conta contrariada sem motivo | `evidence/CARTEIRA_DE_FRENTES/AT-006.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-006.log` · `evidence/CARTEIRA_DE_FRENTES/AT-006.sabotagem.log` |
| AT-007 | **Where** a frente é obrigatória, the system **shall** gravar a conta só com o tipo e a descrição, e recusar obrigatória sem descrição | `evidence/CARTEIRA_DE_FRENTES/AT-007.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-007.log` |
| AT-008 | **If** um texto que sai no quadro traz `R$` seguido de número, **then** o gravador **shall** recusar, e o `quadro --json` **shall** sair sem valor em reais e com as mesmas chaves | `evidence/CARTEIRA_DE_FRENTES/AT-008.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-008.log` · `evidence/CARTEIRA_DE_FRENTES/AT-008.sabotagem.log` |
| AT-009 | The system **shall** ter um arquivo de casos como fonte única da fórmula, e os testes **shall** rodar o script contra cada caso | `evidence/CARTEIRA_DE_FRENTES/AT-009.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-009.log` |
| AT-010 | The system **shall** ter, no texto da `sdd-roadmap`, payback, ponto de equilíbrio, ordem de grandeza e o aviso de repositório público | `evidence/CARTEIRA_DE_FRENTES/AT-010.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-010.log` |
| AT-011 | The system **shall continue to** ler e gravar a fila, a ficha, a prioridade, o esforço, o apetite e o quadro como antes | `evidence/CARTEIRA_DE_FRENTES/AT-011.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-011.log` |
| AT-012 | **If** o caso cai numa fronteira, **then** the system **shall** devolver o resultado da aritmética exata, com um caso que o float erra | `evidence/CARTEIRA_DE_FRENTES/AT-012.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-012.log` · `evidence/CARTEIRA_DE_FRENTES/AT-012.sabotagem.log` |
| AT-013 | **If** um valor da conta ou um motivo traz quebra de linha, **then** o gravador **shall** recusar sem gravar; e a 1ª pergunta **shall** pedir o cargo | `evidence/CARTEIRA_DE_FRENTES/AT-013.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES/AT-013.log` · `evidence/CARTEIRA_DE_FRENTES/AT-013.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 (`--strict`, 3958 testes, 10 pulados) · `evidence/CARTEIRA_DE_FRENTES/GATE.log`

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

**If Complete:** `sdd-release` — a conta da frente (F53, fatia 1), Open v2.49.0
