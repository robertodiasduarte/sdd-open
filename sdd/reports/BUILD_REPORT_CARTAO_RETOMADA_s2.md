# BUILD REPORT: CARTAO_RETOMADA_s2, fatia 2 da F78 (palavras simples e o cartão que aparece sozinho)

> O cartão de retomada agora sai sozinho quando cada fase abre, com até 5 linhas, e a construção mostra 2 linhas por tarefa: o que muda e quando está pronta.
> - **Palavras simples:** frente, fatia, DEFINE e DESIGN novos trazem um texto curto, de até 160 caracteres, e a conferência reprova se ele estiver vazio ou longo.
> - **Documento antigo:** continua valendo, sem edição; o cartão usa o texto técnico.
> - **Na prática:** em 5 sessões novas do agente, o cartão apareceu na resposta das 5. O que não é garantido é a mensagem no meio do trabalho, antes de cada tarefa.

---

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA_s2 |
| **Date** | 2027-01-02 |
| **Author** | build-agent (sessão do Roberto) |
| **DEFINE** | [DEFINE_CARTAO_RETOMADA_s2.md](../features/DEFINE_CARTAO_RETOMADA_s2.md) (10 ATs) |
| **DESIGN** | [DESIGN_CARTAO_RETOMADA_s2.md](../features/DESIGN_CARTAO_RETOMADA_s2.md) (1.1) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 18/18 (File Manifest), mais os consertos da avaliação, do raio de impacto e de 4 rodadas de revisão |
| **Tests Passing** | 446 testes, 0 falhas no Verify Gate; suíte inteira: 5.906 testes, 1 falha conhecida, 18 pulados |
| **Agents Used** | 1 autor; revisor externo `codex`, auditor `openrouter:qwen/qwen3.7-plus`; sessões novas do agente só para a avaliação |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| regra nova no lint do DESIGN | LM-091 | ✔ tratado | sem a seção, só aviso; a fixture comum não mudou, porque a mudança derrubou 5 testes da F88 |
| versão de skill fixada em testes | LM-037, LM-061 | ✔ tratado | 8 módulos atualizados; `check-versions.py --base` verde |
| teto de 500 linhas da SKILL.md | LM-038 | ✔ tratado | a maior, `sdd-define`, tem 493 |
| saída no Windows | LM-014, LM-015, LM-030 | ✔ tratado | `simples.py` troca a saída no começo do bloco principal, como o teste da F16W2 exige |
| aviso gasto por `2>/dev/null` | LM-019 | ✔ tratado | a abertura roda o cartão em processo próprio e fica calada no erro |
| guarda do `rm` na sessão do agente | LM-090 | ✔ tratado | `test_python_resolver.Limpeza` vale pelo CI, e está fora do Verify Gate desta fatia |
| teste que lê o repositório | LM-100 | ✔ tratado | o AT-005 deixou de ler `sdd/frentes/` e `sdd/fatias/` (regra da F104); a medida ficou em `AT-005.repositorio.log` |
| número longo de run | LM-012 | ✔ tratado | nenhum citado |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `SKILL.md` `como-falar.md` `claude -p`
regra: Instrução "rode o comando e repita as linhas" passa em todo teste de texto e o agente pode rodar e não mostrar: a saída do comando não chega à pessoa. **Do instead:** prender o texto à resposta que encerra o pedido, pô-lo no exemplo que a skill dá ao agente, e medir em sessões novas, com projeto instalado da versão final
evidencia: sdd/reports/evidence/CARTAO_RETOMADA_s2/AVAL-resumo.md (1ª redação 0 de 1; final 3 de 3)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1–18 | File Manifest inteiro | (direct) | ✅ Complete | - | 76cd390f |
| C1 | avaliação: as 2 linhas da tarefa na resposta que para, e o cartão no exemplo | (direct) | ✅ Complete | - | f4d057fd |
| C2 | revisão 1: molde pela metade reprova; cartão também no `ralph`; suíte: saída do `simples.py` e teste que lia a fila | (direct) | ✅ Complete | - | f4d057fd |
| C3 | revisão 2: no `briefs`, toda tarefa da leva tem as 2 linhas | (direct) | ✅ Complete | - | f1043829 |
| C4 | raio de impacto: dica da fila com `--simples`, guias, formas do rótulo (INV-005), `sdd-iterate` 2.2.5 e um teste que dependia da branch | (direct) | ✅ Complete | - | 92c0683e |
| C5 | revisão 4: número da tarefa com prontas fora de ordem; continuação da frase do DEFINE | (direct) | ✅ Complete | - | fcbd426d |
| C6 | revisão 5: continuação em negrito | (direct) | ✅ Complete | - | b5dac493 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 18 itens acoplados pela mesma regra |
| Recomendação | default — um autor só |
| Decisão do usuário | [auto · de rotina] default (pipeline autônomo pedido pelo Roberto) |

---

## Drift detectado

nenhum

**Raio de impacto (3 leitores sem contexto, antes da publicação):** nenhum consumidor de produção quebra; uma dica da fila ensinava o comando antigo, e foi corrigida.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/simples.py` | 207 | (direct) | ✅ | novo: a regra do texto simples e o comando `define` |
| `sdd/bin/cartao.sh` | 494 | (direct) | ✅ | alterado: cartão da abertura, cartão da tarefa e os consertos da s1 |
| `sdd/bin/abertura.sh` | 201 | (direct) | ✅ | alterado: o cartão no fim, nas 6 fases |
| `sdd/bin/fatias.py` | 205 | (direct) | ✅ | alterado: o campo "em palavras simples" |
| `sdd/bin/roadmap.sh` | 2017 | (direct) | ✅ | alterado: mostra o campo |
| `sdd/bin/roadmap-gravar.sh` | 1733 | (direct) | ✅ | alterado: cobra o texto em frente e fatia novas |
| `sdd/bin/design-lint.py` | 791 | (direct) | ✅ | alterado: confere a seção das tarefas |
| `tests/test_f78_s2_palavras_simples.py` | 563 | (direct) | ✅ | novo: os 10 ATs |

Mais 5 skills (`sdd-define` 2.16.0, `sdd-design` 2.21.0, `sdd-build` 2.24.0, `sdd-roadmap` 1.13.0, `sdd-iterate` 2.2.5), 3 moldes e os da web, 4 guias, o contrato, o `MANIFEST.txt` e 12 módulos de teste ajustados.

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Resultado |
|---|---|
| Verify Gate, na versão final do código | 446 testes, 0 falhas, mais versões e pacote · exit 0 · `evidence/CARTAO_RETOMADA_s2/VERIFY_GATE.log` |
| suíte inteira | 5.906 testes no commit final, 1 falha conhecida, 18 pulados · `evidence/CARTAO_RETOMADA_s2/SUITE.log` · a falha é a `test_python_resolver.Limpeza`, que só acontece na sessão do agente (LM-090), e nada desta fatia toca nela |
| fichas e fatias do repositório | 57 fichas e 11 listas aceitas, sem edição · `evidence/CARTAO_RETOMADA_s2/AT-005.repositorio.log` |
| tempo da abertura com o cartão | cerca de 1 s nesta pasta (limite do DEFINE: 5 s) |

O `test-baseline.sh` foi pulado (`project.test_cmd` vazio).

**Status:** ✅ Pass

---

## Avaliação do comportamento (A-001)

Cinco sessões novas do agente, em projetos instalados da versão final, com pedidos que não citam o cartão. Detalhe e as redações descartadas: `evidence/CARTAO_RETOMADA_s2/AVAL-resumo.md`.

| Situação | Resultado |
|---|---|
| abrir uma fase | cartão da fase em 1 de 1 |
| fazer uma tarefa do Build | cartão da fase em 3 de 3; as 2 linhas da tarefa que vem, na resposta final, em 3 de 3; antes de mexer no código, em 0 de 3 |
| voltar no meio ("voltei") | cartão com a tarefa 3 de 5 em 1 de 1 |

**Limite:** a mensagem antes de cada tarefa está na instrução, mas não apareceu nestas sessões, que rodaram no modo sem conversa (`-p`). Na conversa aberta não foi medida.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (cc107a7). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2027-01-02 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** rodada 6, sobre a versão final do código: o codex aprovou, sem achado; o ponto do auditor não procede
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CARTAO_RETOMADA_s2.md`
**Proveniência:** revisor `codex` (gpt-6.1-sol), auditor `openrouter:qwen/qwen3.7-plus`; sem 2º revisor, sem desempate e sem fallback
**Gasto:** US$ 0,2515 em 6 rodadas

| Rodada | Achados | Aplicados | Rebatidos |
|---|---|---|---|
| 1 | 2 do revisor, 1 do auditor | R1, R2 | N1 |
| 2 | 1 do revisor | R1 | — |
| 3 | 2 do auditor | — | N1, N2 |
| 4 | 2 do revisor | R1, R2 | — |
| 5 | 1 do revisor | R1 | — |
| 6 | 1 do auditor | — | N1 |

A revisão externa do DESIGN foi dispensada pela regra: `review-design` respondeu DISPENSÁVEL (2 arquivos novos, sem superfície de segurança).

---

## Segurança

Do Define: N.A. (leitura local, sem login, rota, envio, banco nem chamada paga). O texto do projeto é dado a mostrar, nunca instrução (AT-008).
Itens recusados ou adiados: nenhum.

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o agente rodava o cartão da tarefa e não mostrava as linhas | três redações medidas em sessões novas; ficou a que prende as linhas à resposta final | - |
| 2 | as cópias de uma rodada da avaliação guardavam um ajuste descartado | avaliação refeita do zero, com projetos instalados da versão final; só ela conta | - |
| 3 | a 1ª suíte acusou 2 falhas reais (saída do `simples.py` e teste que lia a fila) | consertadas; suíte inteira rodada de novo no commit final | - |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| a fixture comum do DESIGN não ganhou a seção nova | derrubava 5 testes da F88 (LM-091) | a seção é testada só no módulo desta fatia |
| as 2 linhas saem também na resposta que termina com tarefa pendente | a mensagem do meio do trabalho não é garantida | a pessoa que volta lê a tarefa que vem na última resposta |
| texto com qualquer `{…}` é recusado | revisão 1, R2 | texto simples não pode ter chaves |

---

## Decidi sozinho

| Decisão | Como desfazer |
|---|---|
| dispensar a revisão externa do DESIGN, pela regra | rodar `sdd-fluxo.sh review-design` e a revisão |
| no cartão, a fatia com texto simples sai `s2: <texto>`, sem o nome | trocar em `sdd/bin/cartao.sh` |
| não pôr aviso na saída do comando da tarefa: medido, não ajudou | — |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (ferramenta de linha de comando)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o `abertura.sh` roda para uma das 6 skills de fase numa pasta com trabalho aberto, the system **shall** imprimir, depois das linhas de hoje, o cartão de até 5 linhas com a fase da skill "em andamento", sem "Espera de você" nem "Fila inteira" | `evidence/CARTAO_RETOMADA_s2/AT-001.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-001.log` · sabotagem pega: `evidence/CARTAO_RETOMADA_s2/AT-001.sabotagem.log` |
| AT-002 | **If** a skill não é de fase, a pasta está na branch padrão ou sem nada começado, ou o `cartao.sh` falta ou falha, **then** the system **shall** imprimir a mesma abertura de antes, com exit 0; e, com mais de uma feature aberta, **shall** acrescentar uma linha com os nomes | `evidence/CARTAO_RETOMADA_s2/AT-002.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-002.log` |
| AT-003 | **While** o build tem tarefa pendente, the system **shall** imprimir, no cartão da tarefa, "Tarefa N de M" com o texto simples da linha certa do manifest e "Pronto quando", também com vários arquivos na célula e com nome repetido | `evidence/CARTAO_RETOMADA_s2/AT-003.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-003.log` · sabotagem pega: `evidence/CARTAO_RETOMADA_s2/AT-003.sabotagem.log` |
| AT-004 | **When** há texto simples, the system **shall** usá-lo em Para quê, Fatia e Agora, inteiro até 160 caracteres, com a frase do DEFINE acima do campo da fatia | `evidence/CARTAO_RETOMADA_s2/AT-004.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-004.log` |
| AT-005 | **Where** o documento não tem texto simples, the system **shall** mostrar o texto técnico e manter o exit da conferência de antes em todos os DESIGNs e fichas do repositório; e, no DESIGN sem a seção, **shall** avisar | `evidence/CARTAO_RETOMADA_s2/AT-005.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-005.log` |
| AT-006 | **If** o campo simples existe e está vazio, com o texto do molde, acima de 160 caracteres ou sem cobrir os `#` do manifest, **then** the system **shall** reprovar o DEFINE ou o DESIGN com a linha e o conserto, e o gravador **shall** recusar a frente nova e a fatia nova, sem enviar nada | `evidence/CARTAO_RETOMADA_s2/AT-006.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-006.log` · sabotagem pega: `evidence/CARTAO_RETOMADA_s2/AT-006.sabotagem.log` |
| AT-007 | **If** a fatia depende de outra, a frente está encerrada ou descartada, ou a fila não pode ser lida, **then** the system **shall** mostrar, nesta ordem, a linha da fatia sem "depois de", "frente encerrada" ou "descartada" sem próxima ação de começar, e uma linha de aviso sobre a fila | `evidence/CARTAO_RETOMADA_s2/AT-007.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-007.log` · sabotagem pega: `evidence/CARTAO_RETOMADA_s2/AT-007.sabotagem.log` |
| AT-008 | The system **shall** manter cada texto do projeto numa linha sem caractere de controle e não alterar arquivo, índice nem ref, nem chamar o remoto, ao mostrar o cartão automático e o da tarefa | `evidence/CARTAO_RETOMADA_s2/AT-008.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-008.log` |
| AT-009 | The system **shall** instruir: a `sdd-define`, a `sdd-design` e a `sdd-roadmap` a escrever e conferir o texto simples; a `sdd-build` a rodar o cartão da tarefa antes de cada uma; os moldes a trazer o campo com exemplo; e os guias (2 línguas) a descrever os dois cartões | `evidence/CARTAO_RETOMADA_s2/AT-009.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-009.log` |
| AT-010 | The system **shall continue to** ler fatias e fichas sem o campo novo, dar o cartão de até 8 linhas em "voltei" e "onde estou", e aceitar no `sdd-drive.sh` e no `sdd-fluxo.sh` o DESIGN com a seção nova, com a mesma decisão de revisão externa | `evidence/CARTAO_RETOMADA_s2/AT-010.antes.log` | true | `evidence/CARTAO_RETOMADA_s2/AT-010.log` · os testes novos deste critério: `evidence/CARTAO_RETOMADA_s2/AT-010.novos.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/CARTAO_RETOMADA_s2/VERIFY_GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release`, autorizada antes pelo Roberto para quando tudo estivesse certo
