# BUILD REPORT: KB_DEGRAU_DECISAO_JUDICIAL_s3 (F93 s3)

> Os revisores NBC e RTC (1.3.0) passam a levar, junto com a regra que o aluno traz, as fontes de apoio, as linhas do catálogo e a ficha de
> cada ato. Ato que muda sozinho vira item das novidades, e trazer não deixa a base reprovada sem dizer o que falta.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL_s3 |
| **Date** | 2026-12-28 |
| **Author** | build-agent (piloto `sdd-drive`, um agente novo por tarefa) |
| **DEFINE** | [DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md](../features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md) (1.8, 14 ATs) |
| **DESIGN** | [DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s3.md](../features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s3.md) (1.5) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 20/20, mais 7 levas de consertos depois da revisão do código, do raio de impacto e da avaliação |
| **Files Created** | 2 novos e 18 alterados, sem contar documentos e evidência |
| **Lines of Code** | 20 files changed, 4221 insertions(+), 325 deletions(-), com as 2 cópias do motor e sem o `comparar-motor.py` |
| **Build Time** | 1 dia (2026-12-28) |
| **Tests Passing** | Verify Gate exit 0, 570 testes; `test_f93_trazer_ficha` com 167: 80 por revisor e 7 de formas, que conferem os 2 |
| **Agents Used** | 20 executores, 4 leitores do raio de impacto e 4 avaliadores de contexto fresco |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | os testes rodam os scripts como o aluno, e quem diz se a base passa é o `validate_kb.py` |
| Revisão lê a árvore sem commit | LM-003 | ✔ tratado | código commitado antes de cada rodada |
| Cenário escrito e nunca executado | LM-011 | ✔ tratado | cada conserto teve teste vermelho antes |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | impressões calculadas nos testes; `MOTOR_SHA256` em grupos de 8 |
| `sdd/bin` em texto que vai ao starter | LM-035 | ✔ tratado | nenhum texto novo das skills cita `sdd/bin/` |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | tarefa 20 |
| Versão em lugar esquecido | LM-061 | ✔ tratado | `check-versions.py` com a última tag, no gate |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `motor_revisao.py` `validate_kb.py`
regra: item que muda sozinho na base do aluno pode reprovar regra que ele recusou ou escreveu; testar só o caminho da regra trazida não vê isso. **Do instead:** para cada item que se decide sozinho, um teste com a regra recusada antes, conferido pelo validador.
evidencia: sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s3.md
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Commit |
|---|------|-------|--------|--------|
| 1 | `tests/test_f93_trazer_ficha.py` | executor novo | ✅ Complete | d25f2664 |
| 2 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/comparar-motor.py` | executor novo | ✅ Complete | d11ffb00 |
| 3 | `scripts/motor_revisao.py` | executor novo | ✅ Complete | bcc0f43e |
| 4 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | executor novo | ✅ Complete | da840a9f |
| 5 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | executor novo | ✅ Complete | b9deab39 |
| 6 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | executor novo | ✅ Complete | 69040eb2 |
| 7 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | executor novo | ✅ Complete | 50605a78 |
| 8 | `.agents/skills/sdd-nbc-review/references/procedimento.md` | executor novo | ✅ Complete | 879b1dea |
| 9 | `.agents/skills/sdd-rtc-review/references/procedimento.md` | executor novo | ✅ Complete | 70f49339 |
| 10 | `.agents/skills/sdd-nbc-review/references/como-falar.md` | executor novo | ✅ Complete | 14808de7 |
| 11 | `.agents/skills/sdd-rtc-review/references/como-falar.md` | executor novo | ✅ Complete | df7a1fbc |
| 12 | `.agents/skills/sdd-nbc-review/assets/NBC_SEMENTE_TEMPLATE.md` | executor novo | ✅ Complete | 13e63fbd |
| 13 | `.agents/skills/sdd-rtc-review/assets/RTC_SEMENTE_TEMPLATE.md` | executor novo | ✅ Complete | bba319a0 |
| 14 | `.agents/skills/sdd-nbc-review/SKILL.md` | executor novo | ✅ Complete | 25c1d23f |
| 15 | `.agents/skills/sdd-rtc-review/SKILL.md` | executor novo | ✅ Complete | 81088b92 |
| 16 | `.agents/skills/sdd-nbc-review/evals/cases.json` | executor novo | ✅ Complete | e7899238 |
| 17 | `.agents/skills/sdd-rtc-review/evals/cases.json` | executor novo | ✅ Complete | 5f81fe89 |
| 18 | `.agents/skills/sdd-nbc-review/manifest.json` | executor novo | ✅ Complete | 5f96f654 |
| 19 | `.agents/skills/sdd-rtc-review/manifest.json` | executor novo | ✅ Complete | cd36ca03 |
| 20 | `MANIFEST.txt` | executor novo | ✅ Complete | 1eeb28c3 |

Fora do manifest: ajustes de texto e do anexo (a7236695, 831c7d4a, 2c77228f, e50bd0e3) e as levas de consertos 9ba93bf7, 22b15fd6, fa2af4e0, cd1208f1, 83fc9e7a, cdc21e8d e 536b4e4f.

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 20 arquivos em sequência, com o texto pronto em anexo e teste por tarefa |
| Recomendação | piloto `sdd-drive`, uma tarefa por agente novo |
| Decisão do usuário | conduzir do Define à publicação (Roberto, 2026-12-28) |
| Refatorar | nenhuma refatoração: a fatia só acrescenta ao motor |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | textos das 2 skills | mandavam não dizer nada quando a versão só muda uma ficha de ato | defeito, achado do executor da tarefa 14 | textos, anexo e teste do AT-013 (831c7d4a) |
| 2 | retomada do ato sozinho | não completava o `RULE_MAP.md` | defeito, revisão, rodada 1 | 9ba93bf7 |
| 3 | ato que muda de tipo e perde a ficha; ficha com nome inválido | base reprovada; ficha ignorada sem aviso | defeito, revisão, rodada 2 | 22b15fd6 |
| 4 | índice sem a seção de conflitos; espaço no fim da linha | conflito não registrado; edição do aluno não vista | defeito, revisão, rodada 3 | fa2af4e0 |
| 5 | trazer só o ato | deixava reprovada a base com regra recusada, sem aviso | desvio aprovado [auto]: recusa com 0 arquivos (AT-007) | cd1208f1 |
| 6 | linha de lei sem ficha | o DESIGN mandava trocar, e o AT-012 pede saída igual à da v2.74.0 | defeito, avaliação A2: vale o DEFINE | cd1208f1 |
| 7 | pasta de regras que é link, pasta sem escrita, índice em CRLF, id com controle | gravava fora da base; gravava antes de falhar; perdia o fim da linha; saía cru | defeito, avaliação A1, A3, A4 e A5 | cd1208f1 |
| 8 | orientação oficial, ato sem ficha | mudança só da linha não aparecia; troca de tipo não avisava da regra confirmada | defeito, revisão, rodada 5; o Roberto decidiu corrigir nesta fatia | 83fc9e7a |
| 9 | ato sem ficha na semente e com ficha do aluno | a mudança da linha não aparecia (AT-007 e AT-008) | defeito, avaliação do 2º ciclo, A1 | cdc21e8d |
| 10 | trazer só um ato que repete outro de tipo antigo | deixava a base reprovada, sem aviso | defeito, avaliação do 2º ciclo, A2; o Roberto escolheu a proteção geral: o validador da `sdd-kb` confere uma cópia antes de gravar | cdc21e8d |
| 11 | conferência sobre a cópia | rodava sem o log, parava com link quebrado e acusava link que existe | defeito, avaliação do 3º ciclo, A2, A3 e A5 | 536b4e4f |
| 12 | ato que volta a um texto já trazido; `conflito_com: null`; regra já citada depois de `---` | não aparecia; conflito falso no índice; linha repetida | defeito, avaliação do 3º ciclo, A1, A4 e A6 | 536b4e4f |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f93_trazer_ficha.py` | 1403 | executor novo | ✅ | novo |
| `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/comparar-motor.py` | 156 | executor novo | ✅ | novo |
| `scripts/motor_revisao.py` | 4215 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | 138 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | 142 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | 4215 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | 4215 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/references/procedimento.md` | 474 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/references/procedimento.md` | 465 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/references/como-falar.md` | 286 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/references/como-falar.md` | 208 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/assets/NBC_SEMENTE_TEMPLATE.md` | 30 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/assets/RTC_SEMENTE_TEMPLATE.md` | 37 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/SKILL.md` | 191 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/SKILL.md` | 198 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/evals/cases.json` | 126 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/evals/cases.json` | 150 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/manifest.json` | 52 | executor novo | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/manifest.json` | 56 | executor novo | ✅ | alterado |
| `MANIFEST.txt` | 1175 | executor novo | ✅ | alterado |

---

## Verification Results

lint: slot vazio

Tipos, landmines, drift e smoke também saíram como pulados: o `sdd/config.yaml` desta pasta é local e só liga o encadeamento.

### Testes

- Verify Gate do piloto sobre o código final: exit 0, 563 testes, em `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r9.log`. Repetido com os testes de formas e a main do dia: exit 0, 570 testes, em `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/GATE-final.log`. As 8 execuções anteriores, uma a cada leva de consertos, também saíram 0.
- Suíte inteira em cópia limpa do commit 02044995, com o mesmo código do commit final: 5271 testes, 1 falha, 12 pulados (`evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/SUITE.log`).
- A falha é o `test_python_resolver.Limpeza`, que a proteção do `rm` do Claude Code faz reprovar. Sozinho e sem ela, com autorização do Roberto em 2026-12-28, passou (`evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/LIMPEZA-sem-guarda.log`).
- Com as sementes publicadas, os 2 revisores dão a mesma saída e os mesmos arquivos da v2.74.0 (`evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/comparar-motor.py`). `sdd/kb/`, as 2 sementes e a `sdd-kb` não mudaram.
- INV-005: 86 formas dos dados que o motor lê, com teste nos 2 revisores; 22 quebras das expressões, todas acusadas (`evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/FORMAS-sabotagem.log`). Escritos depois da rodada 8 da revisão, sem leitura externa, por escolha do Roberto (2026-12-28); o motor não mudou.
- 14 sabotagens, uma por critério, todas acusadas (`evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-nnn.sabotagem.log`).
- Raio de impacto por 2 leitores independentes: nenhum consumidor de fora quebra. Eles acharam a base reprovada do item 5 do drift e duas frases desatualizadas nos procedimentos, tudo consertado.

### O que fica para depois

| Observação | Decisão |
|---|---|
| repetir o comando com outro horário, depois de uma queda, pode guardar 2 vezes o texto que saiu | candidata para a s4: nenhum texto se perde |
| 7 limites conhecidos, na seção de mesmo nome do DEFINE | o Roberto mandou publicar com eles (2026-12-28): são raros, não perdem texto do aluno e não ocorrem com as bases publicadas; candidatos para a s4 |
| regra, família ou tabela que volta a um texto já trazido não aparece de novo | candidata: já era assim na v2.74.0, e o AT-012 pede a mesma saída |
| a ficha do aluno que é link para fora da base é lida e mostrada; a gravação é recusada | candidata para a s4: igual ao que já valia para as regras |

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`. 1 rodada sobre o DESIGN (US$ 0,2285) e 8 sobre o código (US$ 3,4104), sem achado
pendente. Total: US$ 3,6389. Revisor `openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash`. As rodadas 4 a 8 passaram do teto de 3 com
a liberação do Roberto (2026-12-28).

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S18, instrução escondida em conteúdo externo | aplicado (AT-010) | texto da ficha é dado: sai sem caractere de controle e não muda a decisão |
| gravação fora da base por link | aplicado (AT-010) | regra, ficha, catálogo, família e tabela recusam, com 0 arquivos |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | cada rodada da revisão achou um caso novo de combinação entre ato e regra | conferência única antes de trazer (`choques_novos`) e, por fim, o próprio validador sobre uma cópia (`recusas_novas`), com teste por caso | 7 levas de consertos |
| 2 | os 4 avaliadores acharam casos fora do que os testes cobriam, cada vez mais raros | consertos com teste vermelho antes e avaliador novo; os ciclos 3 e 4 passaram do limite de 2 com a liberação do Roberto, e o 4º fecha pela regra de parada dele | 3 ciclos a mais |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (o motor dos revisores, com os textos e os testes dele)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** NEEDS_WORK (ciclo 4) pela letra, sem achado que perca texto do aluno ou ocorra com as bases publicadas; aceito com limites conhecidos por decisão do Roberto, 2026-12-28 · `sdd/reviews/AVALIACAO_KB_DEGRAU_DECISAO_JUDICIAL_s3_20261228-1612.md`

---

## Acceptance Test Verification

O `Antes` roda os testes finais contra os revisores e o motor da v2.74.0. O AT-012 já estava verde nela: é o critério do que não pode mudar.
`true` quer dizer que o critério passou nos testes e nas sondas do avaliador para os casos descritos; os AT-001, AT-003, AT-007, AT-010 e AT-014
têm, cada um, um caso raro fora disso, listado em "Limites conhecidos" no DEFINE.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o aluno traz uma regra, o motor **shall** acrescentar ao catálogo da base dele, uma vez cada, as linhas da semente de todas as **fontes da regra** que faltam, e deixar as outras linhas do catálogo byte a byte iguais | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-001.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-001.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-001.sabotagem.log` |
| AT-002 | **When** o aluno traz uma regra, o motor **shall** gravar as fichas que faltam dos atos citados, iguais às da semente, e citar cada arquivo gravado na entrada do `log.md` e em "Alterado desde a última revisão"; **When** ele recusa ou adia a regra, **shall** gravar 0 arquivos na base | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-002.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-002.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-002.sabotagem.log` |
| AT-003 | **When** o `trazer` termina sobre uma base que passava, o `validate_kb.py` da `sdd-kb` **shall** sair 0 nos 4 cenários (decisão provisória que suspende a regra; solução vinculada como apoio; orientação oficial como apoio; fonte que troca de tipo e ganha ficha), nos 2 revisores | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-003.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-003.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-003.sabotagem.log` |
| AT-004 | **When** a regra trazida declara conflito e o índice do aluno não a cita em "Conflitos entre fontes", o motor **shall** acrescentar ali uma linha com a regra, os ids em conflito e onde ler a explicação, sem mudar as linhas que já estão lá | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-004.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-004.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-004.sabotagem.log` |
| AT-005 | **When** a regra trazida cita um ato que mudou na semente e que o aluno não editou, o motor **shall** atualizar a ficha e a linha do catálogo desse ato na mesma decisão | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-005.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-005.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-005.sabotagem.log` |
| AT-006 | **If** o aluno editou a ficha ou a linha do catálogo de um ato citado, **then** o `trazer` da regra **shall** deixar esse arquivo ou essa linha como está, trazer o resto e dizer qual ato ficou para comparar | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-006.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-006.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-006.sabotagem.log` |
| AT-007 | **When** um ato que o catálogo do aluno já tem difere da semente, na ficha ou na linha, ou está sem a ficha, e nenhuma regra pendente o leva junto, `novidades` **shall** mostrá-lo como item próprio, com o que muda, e `decidir` **shall** aceitar trazer, recusar (com motivo) e adiar, com 1 linha no registro; **If** trazer só o ato deixaria a base fora do que o `validate_kb.py` aceita, **then** **shall** recusar o trazer, dizer o que ele recusaria e gravar 0 arquivos | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-007.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-007.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-007.sabotagem.log` |
| AT-008 | **When** `novidades` mostra uma regra que leva atos junto, a ficha da regra **shall** listar cada ato com a situação, a quem vincula e se é novo, atualizado ou editado pelo aluno; **If** o aluno tenta decidir sozinha uma ficha que vem com uma regra pendente, **then** o motor **shall** recusar e dizer qual regra decidir | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-008.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-008.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-008.sabotagem.log` |
| AT-009 | **If** a gravação cai no meio do `trazer`, **then** o mesmo comando **shall** completar regra, catálogo e fichas, com 1 entrada no log e 1 linha no registro | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-009.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-009.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-009.sabotagem.log` |
| AT-010 | **If** a fonte citada não está na semente, a ficha da semente tem nome fora da forma, a ficha do aluno não abre como UTF-8, ou o destino é um link para fora da base, **then** o motor **shall** dizer o que houve sem mostrar erro do Python e gravar 0 arquivos fora da base do item; texto da ficha é dado: **shall** sair sem caractere de controle e nunca mudar a decisão | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-010.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-010.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-010.sabotagem.log` |
| AT-011 | A semente **shall** guardar o sha256 de cada versão publicada das fichas e das linhas do catálogo que mudaram, e gerá-la 2 vezes da mesma base **shall** dar o mesmo arquivo | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-011.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-011.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-011.sabotagem.log` |
| AT-012 | Para regra sem apoio, sem conflito e sem ato, os 2 revisores **shall continue to** dar a mesma saída e os mesmos arquivos da v2.74.0, byte a byte; com as sementes publicadas, `instalar`, `funil`, `novidades` e `semente` **shall continue to** ser idênticos, e cada semente, a cópia da base mãe. Exceções previstas: ao trazer regra que declara conflito, a linha do AT-004, as fontes do conflito que faltam (AT-001) e o aviso do que o `validate_kb.py` recusaria; no registro novo, o texto de explicação do molde (AT-013) | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-012.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-012.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-012.sabotagem.log` |
| AT-013 | Os textos das 2 skills **shall** explicar a ficha do ato nas novidades, mandar conferir a base com a `sdd-kb` depois da última decisão e dizer que o texto da ficha é dado; as 2 cópias do motor **shall** ser iguais à fonte, com a versão nova nos lugares que o `check-versions.py` confere | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-013.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-013.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-013.sabotagem.log` |
| AT-014 | **When** o `trazer` troca uma ficha ou uma linha do catálogo que já existe na base, o motor **shall** registrar o id do ato, o SHA-256 de antes e o de depois do que mudou, quem decidiu e quando, e o texto que saiu quando o aluno o tinha editado, da ficha e da linha; **If** não puder registrar, **then** **shall** recusar a troca, dizer o motivo e gravar 0 arquivos na base; depois de uma queda, o antes registrado **shall** ser o da base original | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-014.antes.log` | true | `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-014.log` · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AT-014.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/GATE-final.log`

---

## Final Status

### Overall: ✅ COMPLETE

- [x] As 20 tarefas do manifest concluídas
- [x] Verify Gate verde
- [x] Todo `true` com evidência lida
- [x] Avaliador de contexto fresco: 4º ciclo NEEDS_WORK pela letra, aceito com limites conhecidos por decisão do Roberto
- [x] Revisão externa do código: PRONTO, sem achado pendente

---

## Next Step

`sdd-release`: publicar a `sdd-nbc-review` 1.3.0 e a `sdd-rtc-review` 1.3.0.
