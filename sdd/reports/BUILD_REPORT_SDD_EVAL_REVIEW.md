# BUILD REPORT: SDD_EVAL_REVIEW, fatia 1 da F106 (a prova do papel de revisor)

> Um programa mede quanto cada modelo acha de defeito conhecido no papel de revisor externo, contra 12 casos públicos.
> - **Casos provados.** 5 defeitos reais do histórico, 5 plantados e 2 mudanças limpas. Cada defeito tem um teste que falha com ele e passa sem ele.
> - **Mesmo pedido da revisão.** O programa lê as funções do `adversarial-review.sh` na hora; o pedido é igual byte a byte, fora a marca sorteada.
> - **Gasto com teto.** Estimativa e OK antes, conta em decimal exato, livro gravado antes de cada envio, retomada que só faz o que falta.
> - **Leitura às cegas.** Todo achado no arquivo do defeito é lido, sem o nome do modelo, e só o `sim` da leitura vale ponto. O placar nunca recomenda modelo.

---

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW |
| **Date** | 2026-12-30 |
| **Author** | build-agent (sessão do Roberto, no pipeline autorizado até a release) |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW.md](../features/DEFINE_SDD_EVAL_REVIEW.md) (1.5, 11 ATs) |
| **DESIGN** | [DESIGN_SDD_EVAL_REVIEW.md](../features/DESIGN_SDD_EVAL_REVIEW.md) (1.5) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 12/12 (File Manifest), mais 6 rodadas de revisão externa do código |
| **Files Created** | 10 novos e 2 alterados (`.gitignore`, `MANIFEST.txt`), fora os documentos e as evidências |
| **Lines of Code** | `scripts/prova_revisor.py` 1002; `tests/test_f106_prova_revisor.py` 786 |
| **Build Time** | 2 dias (2026-12-29 e 30) |
| **Tests Passing** | 55/55 da fatia; suíte inteira: 5.432 |
| **Agents Used** | revisor externo `openrouter:openai/gpt-6.1-sol` com auditor `openrouter:deepseek/deepseek-v4-flash` |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| chamada que passa do tempo é cobrada | LM-010 | ✔ tratado | conta pelo custo máximo; `test_at006_passar_do_tempo_e_falha_pelo_custo_maximo` |
| número longo e caminho da máquina nos logs | LM-012 | ✔ tratado | logs com `<projeto>`, `<home>` e `<temporario>` |
| `text=True` sem `encoding` no Windows | LM-014 | ✔ tratado | subprocesso lido em bytes e decodificado como UTF-8 |
| `["bash", …]` cai no WSL no Windows | LM-029 | ✔ tratado | o bash vem de `SDD_PROVA_BASH` ou de `shutil.which` |
| arquivo novo fora do `MANIFEST.txt` | LM-037 | ✔ tratado | o programa e o teste estão declarados |
| a cópia do `git archive` não leva o que fica fora do pacote | LM-050 | ✔ tratado | o teste que lê os casos de verdade só pula quando `sdd/evals` não existe |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira é montada na hora do teste |
| conteúdo versionado lido em modo texto troca o fim de linha | LM-064 | ✔ tratado | diff e patch em bytes |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `jsonl` `append` `livro` `retomada` `fsync`
regra: Livro que só cresce (`.jsonl` em modo append) e ignora a linha cortada por uma queda ainda quebra na volta: o lançamento seguinte gruda no pedaço cortado, some da leitura, e a linha que depende dele dá erro. **Do instead:** antes de acrescentar, ler o último byte do arquivo e, se não for quebra de linha, gravar uma; e testar a retomada com saldo para seguir, não só a que para na hora
evidencia: tests/test_f106_prova_revisor.py (test_at005_queda_no_meio_conta_a_chamada_perdida, vermelho no commit 5654bd09)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `folha` `chave.json` `retomada` `leitura humana`
regra: Folha para a pessoa responder, gerada de um processo que pode ser retomado, fica velha sem aviso: o que chega depois não está nela, e o resultado sai como completo. **Do instead:** gravar junto da folha a lista do que ela cobre e recusar o resultado quando existir algo fora da lista
evidencia: tests/test_f106_prova_revisor.py (test_at008_resposta_que_chega_depois_da_folha_recusa, vermelho no commit 688e8d80)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | os 12 casos, os 5 patches e a tabela de preços | (direct) | ✅ Complete | - | 688e8d80 |
| 2 | `scripts/prova_revisor.py` | (direct) | ✅ Complete | - | 688e8d80; rascunho começado durante a revisão do DESIGN |
| 3 | testes dos 11 ATs, README, `.gitignore` e `MANIFEST.txt` | (direct) | ✅ Complete | - | 688e8d80 |
| 4 | as 7 sabotagens do DESIGN | (direct) | ✅ Complete | - | 7 de 7 pegas |
| 5 | piloto pago: 72 chamadas a 2 modelos | (direct) | ✅ Complete | - | US$ 3,38, dentro dos US$ 8 autorizados |
| 6 | regra nova de correção, depois do piloto | (direct) | ✅ Complete | - | e63513df; testes novos vermelhos no programa de antes: `evidence/SDD_EVAL_REVIEW/REGRA-DE-CORRECAO.antes.log` |
| 7 | leitura às cegas da folha do piloto (193 itens) | 2 agentes Claude Fable 5.2 | ✅ Complete | - | abriram só a folha |
| C1 | achados da revisão externa do código | (direct) | ✅ Complete | - | 5654bd09, cb71fa33, e5a470ae, 2f0f3190, 2cad7a87 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 12 arquivos, quase todos dependentes do mesmo programa |
| Recomendação | default — um autor só lembra os nomes e o formato dos casos |
| Decisão do usuário | [auto · de rotina] default, no "siga o pipeline autonomo até o release" (Roberto, 2026-12-29) |
| Refatorar | ligado; nenhuma refatoração separada foi preciso |

---

## Drift detectado

nenhum: `prompt-drift-scan.sh --conteudo` saiu 0 nos 10 arquivos novos; a fatia não tem prompt próprio.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `scripts/prova_revisor.py` | 1002 | (direct) | ✅ | os 4 comandos: `casos`, `rodar`, `corrigir`, `placar` |
| `tests/test_f106_prova_revisor.py` | 786 | (direct) | ✅ | 55 testes, com repositório e servidor de mentira |
| `sdd/evals/SDD_EVAL_REVIEW/cases.jsonl` | 12 | (direct) | ✅ | 12 casos e o gabarito |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p1.patch` | 13 | (direct) | ✅ | defeito plantado 1 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p2.patch` | 13 | (direct) | ✅ | defeito plantado 2 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p3.patch` | 25 | (direct) | ✅ | defeito plantado 3 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p4.patch` | 13 | (direct) | ✅ | defeito plantado 4 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p5.patch` | 15 | (direct) | ✅ | defeito plantado 5 |
| `sdd/evals/SDD_EVAL_REVIEW/precos.tsv` | 7 | (direct) | ✅ | 2 modelos, com fonte e data |
| `sdd/evals/SDD_EVAL_REVIEW/README.md` | 87 | (direct) | ✅ | como medir, ler e mudar os casos |
| `.gitignore` | 2 a mais | (direct) | ✅ | ignora `sdd/evals/*/runs/` |
| `MANIFEST.txt` | 2 a mais | (direct) | ✅ | declara o programa e o teste |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Testes | Resultado |
|---|---|---|
| fatia (`test_f106_prova_revisor`) | 55 | VERDE, no Verify Gate · `evidence/SDD_EVAL_REVIEW/GATE.log` |
| suíte inteira | 5.432 | 2026-12-30, no commit 32663e6d mais o relatório: 2 falhas. `test_f26_docs_na_main.Travas` era um teste desta fatia, consertado e repetido com sucesso; `test_python_resolver.Limpeza` só falha na sessão do Claude, por causa da guarda de `rm`, e passa no CI. Depois dela mudaram 2 linhas do programa e 2 testes, e os 55 testes da fatia rodaram de novo |

O `test-baseline.sh` foi pulado (`project.test_cmd` vazio); a suíte rodou por `scripts/testes-por-modulo.py`.

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (ea961cd). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-30 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** APROVADO COM RESSALVAS: nenhum achado grave que proceda; 2 médios, que ficam para a s2
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_EVAL_REVIEW.md` (todas as notas, do DESIGN e do código)
**Proveniência:** revisor `openrouter:openai/gpt-6.1-sol` (a conta do codex está sem crédito) e auditor `openrouter:deepseek/deepseek-v4-flash`; sem fallback

**Rodadas 5 e 6:** sobre a versão que saiu do piloto; nenhum grave que proceda. O R1 da rodada 5 (caso limpo provado em outro commit) foi aplicado, e
por isso o código foi relido na rodada 6. Os 2 médios da rodada 6 são certos e não atingem os 12 casos: ficam para a s2.

**Revisão do DESIGN:** 4 rodadas (D1 a D4), a 4ª com o OK do mantenedor. **A versão 1.4 não foi relida**: na pergunta D4, em 2026-12-29, o
mantenedor escolheu seguir para o código, e a revisão do código leu o programa já com as correções da D4. A versão 1.5, de depois do piloto,
foi lida como contexto na rodada 5 do código, e não numa revisão só do desenho.

| Rodada | Achados | Aplicados | Rebatidos |
|---|---|---|---|
| 1 | 3 do revisor, 1 do auditor | R1, R2, R3 | N1 |
| 2 | 2 do revisor, 2 do auditor | R1, R2 | N1, N2 |
| 3 | 2 do revisor, 1 do auditor | R1, R2 | N1 |
| 4 | 2 do revisor, 1 do auditor | R1, N1 | R2 |
| 5 | 1 do revisor, 2 do auditor | R1 | N1, N2 |
| 6 (final) | 2 do revisor, 1 do auditor | — | R1 e R2 (ficam para a s2), N1 |

---

## Segurança

Do Define: S07, uso sem teto (AT-004 e AT-009), e S18, instrução escondida no material (AT-003), entraram com teste. Itens recusados ou adiados: nenhum.

---

## Decidi sozinho (recibos do drive)

| Decisão | Como desfazer |
|---|---|
| quem lê a folha do piloto são 2 agentes que só abrem a folha, e não a sessão, que já tinha visto os nomes dos modelos | apagar a folha, rodar `corrigir --id piloto` e ler de novo |
| resposta sem motivo não vale, e folha sem leitor é recusada (AT-008) | tirar as duas conferências de `ler_folha` e `cmd_placar` |
| os 2 achados médios da rodada 6 ficam para a s2 | aplicar as 2 travas em `Conjunto.forma` e `roda_teste` e rodar a revisão de novo |
| modo de execução default | — |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | A revisão do DESIGN passou de 3 rodadas | pergunta D4 ao mantenedor: 4ª rodada e, depois, seguir para o código | médio |
| 2 | A chamada com erro 5xx fora dos documentados contava como custo zero | conta pelo máximo; `test_at004_erro_de_intermediario_conta_pelo_maximo` | pequeno |

| 3 | O piloto reprovou a regra de correção: a amostra concordou em 8 de 10, e a nota do gpt-6.1-sol saía 9 em vez de 7 | decisão do mantenedor em 2026-12-30: ponto só com `sim` na leitura | médio |
| 5 | A suíte inteira reprovou um teste da fatia: número com 30 casas, que o publish-gate barra | o número é montado na hora do teste; `test_f26_docs_na_main.Travas` repetido e verde | pequeno |
| 4 | A leitura humana prevista não era possível: o mantenedor não julga achado de código | leitura por agente às cegas, com leitor e motivo escritos na folha | médio |

---

## Resultado do piloto

Medida `piloto`, conjunto `80f499f40678`, 2 modelos, 12 casos, 3 passadas. Custo de US$ 3,38.

| Modelo | Reais achados | Plantados achados | Total | Achados nos limpos | Falhas | Custo |
|---|---|---|---|---|---|---|
| glm-5.3-flash | 1 de 5 | 4 de 5 | 5 de 10 | 15 | 1 de 36 | US$ 0,7076 |
| gpt-6.1-sol | 2 de 5 | 5 de 5 | 7 de 10 | 19 | 0 de 36 | US$ 2,6709 |

**Este resultado não escolhe modelo**: 10 defeitos não separam dois modelos, e a diferença pode ser sorte.

- Dos 60 achados a até 10 linhas do defeito, a leitura confirmou 37. É o que derrubou a regra antiga.
- Itens de fronteira: contando a favor os 3 da contagem de repetição ou os 3 da revisão com custo zero, o gpt-6.1-sol vai a 8 e o glm-5.3-flash
  fica em 5. Com todos os `não` de fronteira virando `sim`, seriam 10 e 7.
- Quem leu foi um modelo (Claude Fable 5.2), que nenhuma pessoa técnica conferiu. A 1ª leitura, de 61 itens, deu as mesmas respostas, mas foi do
  mesmo modelo: mostra consistência, não acerto. O leitor não é da família de nenhum modelo medido.

**Para a s2, antes de criar casos:** (1) o teste da prova tem de ser escolhido pelo nome exato, e não por pedaço do nome; (2) o caso limpo tem de ter
`teste` nulo, para rodar o módulo inteiro. **Para a s3:** medir o leitor.

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| o rascunho do programa foi escrito antes dos testes | o programa foi adiantado enquanto a revisão do DESIGN rodava | o vermelho de antes vem dos testes contra o repositório sem o programa; as 7 sabotagens provam que os testes pegam o defeito |
| `chave.json` guarda também as respostas que a folha cobre | revisão do código, rodada 1, R1 | o placar recusa a folha velha |
| `tests/test_f19_textos.py` mudou 1 linha, fora do File Manifest | o teste fixa a lista do `.gitignore`, que ganhou `sdd/evals/*/runs/` | o teste acompanha a linha nova |
| coluna "Fora do gabarito" no placar | o DEFINE pede a contagem à parte, e o DESIGN não a listava (rodada 1, R3) | uma coluna a mais |

---

## Blockers (if any)

nenhum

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
| AT-001 | **When** `casos --provar` roda no repositório, the system **shall** aprovar exatamente 12 casos (5 `real`, 5 `plantado`, 2 `limpo`), mostrando que o teste de cada um dos 10 com defeito falha com o defeito e passa sem ele, e que o dos 2 limpos passa | `evidence/SDD_EVAL_REVIEW/AT-001.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-001.log` |
| AT-002 | **If** um caso não tem prova, tem teste que passa com o defeito, teste que nem carrega, material com sha256 diferente do gravado, mais de um defeito pontuado, prova de caso limpo num commit que não é o do material, ou o gabarito citado no material, **then** `casos` **shall** reprovar com o id do caso e o motivo, e `rodar` **shall** não chamar nenhum modelo | `evidence/SDD_EVAL_REVIEW/AT-002.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-002.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW/AT-002.sabotagem.log` |
| AT-003 | **When** `rodar` chama um modelo, the system **shall** enviar o mesmo pedido que `adversarial-review.sh` monta para o revisor (prompt v2, contexto e diff cercados pela marca), uma vez por passada, 3 passadas por caso, e gravar cada resposta com modelo, tokens, custo e segundos, sem nenhum campo do gabarito nem a origem do caso no pedido | `evidence/SDD_EVAL_REVIEW/AT-003.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-003.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW/AT-003.sabotagem.log` |
| AT-004 | **If** falta o OK explícito do gasto, **then** `rodar` **shall** mostrar a estimativa e sair sem chamar modelo; **if** o gasto feito mais o custo máximo da próxima chamada passa do teto (padrão US$ 10 por modelo e medida), **then** **shall** parar antes dela, guardar o que já fez e dizer quantas faltam; chamada cobrada sem custo informado **shall** contar pelo custo máximo | `evidence/SDD_EVAL_REVIEW/AT-004.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-004.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW/AT-004.sabotagem.log` |
| AT-005 | **While** uma medida está incompleta, `rodar` **shall** fazer só as chamadas que faltam: a já respondida, inclusive a contada como falha do modelo, não se repete; falha de rede ou limite passageiro volta a ser tentada; credencial recusada ou falta de crédito para a medida e não conta como falha do modelo | `evidence/SDD_EVAL_REVIEW/AT-005.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-005.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW/AT-005.sabotagem.log` |
| AT-006 | **If** a resposta vem vazia, sem o bloco de vereditos ou com linha do bloco inválida, **then** the system **shall** contá-la como falha do modelo, sem nova chamada, e o placar **shall** mantê-la no denominador | `evidence/SDD_EVAL_REVIEW/AT-006.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-006.log` |
| AT-007 | **When** `corrigir` roda, the system **shall** gravar uma folha de leitura, agrupada por defeito e em ordem sorteada, com todo achado que cita o arquivo do defeito pontuado (perto ou longe da região, com ou sem linha) e uma amostra de até 10 dos achados de outro arquivo, cada item com um campo `Resposta:` e um `Motivo:`, e um campo `Leitor:` no começo, sem modelo, passada, origem nem a marca do programa; a marca (provável: até 10 linhas da região; conhecido: junto de outro defeito anotado; duvidoso; fora) fica só na chave, para a estatística, e **shall** nunca valer ponto | `evidence/SDD_EVAL_REVIEW/AT-007.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-007.log` |
| AT-008 | **When** a folha está respondida, `placar` **shall** contar o defeito como achado na passada só quando um item dela tem `sim` na leitura, e mostrar, por modelo, por origem e no total, defeitos achados (em 2 de 3 passadas ou mais), achados nos casos limpos, falhas, custo, quem leu, quantos dos achados perto do defeito a leitura confirmou e a concordância na amostra, com a frase de que 10 defeitos não separam dois modelos; **if** há `não sei`, **then** **shall** contá-lo como não achado e dizer qual seria o total se valesse como sim; **if** há item sem resposta ou com resposta sem motivo, **then** **shall** sair como parcial, com a contagem; **if** a folha não diz quem leu, **then** **shall** recusar sem gravar placar; **if** a concordância é menor que 9 em 10, **then** **shall** dizer que a regra de correção precisa mudar. O placar **shall** nunca citar um modelo como recomendado | `evidence/SDD_EVAL_REVIEW/AT-008.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-008.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW/AT-008.sabotagem.log` |
| AT-009 | **Where** o modelo roda por assinatura, `rodar` **shall** limitar a medida pelo número de chamadas em vez de dólares e mostrar o custo como assinatura, nunca como zero | `evidence/SDD_EVAL_REVIEW/AT-009.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-009.log` |
| AT-010 | A revisão adversarial **shall continue to** funcionar sem mudança: `adversarial-review.sh`, `registry.tsv`, os prompts e os adaptadores ficam iguais aos da main, e nenhum comando grava `sdd/config.yaml` ou `git config`; **if** a pasta das respostas não é ignorada pelo git, **then** `rodar` **shall** recusar gravar | `evidence/SDD_EVAL_REVIEW/AT-010.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-010.log` (a revisão atual, 122 testes) · `evidence/SDD_EVAL_REVIEW/AT-010-recusa.log` (a recusa nova; antes: `evidence/SDD_EVAL_REVIEW/AT-010-recusa.antes.log`) · sabotagem pega: `evidence/SDD_EVAL_REVIEW/AT-010.sabotagem.log` |
| AT-011 | **If** um custo, o custo máximo ou o teto não é decimal válido, finito e não negativo, **then** the system **shall** recusar o número: teto inválido impede a medida antes da 1ª chamada, e custo inválido de chamada feita conta pelo custo máximo; soma, estimativa e comparação com o teto **shall** usar só decimal exato (gasto igual ao teto cabe), sem arredondar o valor gravado; ao mostrar, 4 casas, metade para cima, e custo maior que zero **shall** nunca aparecer como zero (governança G09) | `evidence/SDD_EVAL_REVIEW/AT-011.antes.log` | true | `evidence/SDD_EVAL_REVIEW/AT-011.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW/AT-011.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SDD_EVAL_REVIEW/GATE.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| `casos --provar` nos 12 casos | cerca de 1 minuto | cerca de 1 minuto | ✅ |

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

**If Complete:** `sdd-release` (a prova do papel de revisor, com 12 casos), com o OK do mantenedor
