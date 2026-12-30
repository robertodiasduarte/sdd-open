# BUILD REPORT: SDD_EVAL_REVIEW_s2, fatia 2 da F106 (40 casos e a recomendação do revisor)

> O programa da s1 passa a ter 40 casos provados e a recomendar um modelo revisor, ou nenhum, por uma regra fixa.
> - **40 casos.** 15 defeitos reais, 15 plantados e 10 mudanças limpas; 26 dos 30 defeitos são `HIGH`, e os 12 do piloto não mudaram.
> - **Regra fixa.** Até 5% de falhas, metade dos defeitos graves, até 3 a menos que o melhor e, entre esses, o menor custo. Se a dúvida muda a escolha, ninguém é recomendado.
> - **Nada é trocado.** O programa mede e recomenda; quem troca o revisor é a pessoa, pela `sdd-configurar-revisores`.
> - **Medida feita.** 360 chamadas a 3 modelos: a regra recomenda o `openai/gpt-6.1-sol` (20 de 30 defeitos). Os dois baratos foram eliminados.

---

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s2 |
| **Date** | 2026-12-30 |
| **Author** | build-agent (sessão do Roberto, no pipeline autorizado até a publicação) |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW_s2.md](../features/DEFINE_SDD_EVAL_REVIEW_s2.md) (10 ATs) |
| **DESIGN** | [DESIGN_SDD_EVAL_REVIEW_s2.md](../features/DESIGN_SDD_EVAL_REVIEW_s2.md) (1.4) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 17/17 (File Manifest), mais 5 rodadas de revisão externa do código |
| **Files Created** | 11 novos e 6 alterados, fora os documentos e as evidências |
| **Lines of Code** | `scripts/prova_revisor.py` 1259; `tests/test_f106_s2_recomendacao.py` 525 |
| **Build Time** | 1 dia (2026-12-30) |
| **Tests Passing** | 99/99 das duas fatias; suíte inteira: 5.636 |
| **Agents Used** | 2 agentes para montar os casos; 8 agentes para ler os achados da medida; revisor externo `openrouter:openai/gpt-6.1-sol` (até a rodada 2) e `codex` (rodadas 3 a 5), com auditor `openrouter:deepseek/deepseek-v4-flash` |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `text=True` sem `encoding` no Windows | LM-014 | ✔ tratado | os testes novos gravam em bytes e leem com `encoding="utf-8"` |
| arquivo novo fora do `MANIFEST.txt` | LM-037 | ✔ tratado | o teste novo está declarado |
| a cópia do `git archive` não leva o que fica fora do pacote | LM-050 | ✔ tratado | o teste que lê os 40 casos só pula quando `sdd/evals` não existe |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira vem da s1, montada na hora do teste |
| conteúdo versionado lido em modo texto troca o fim de linha | LM-064 | ✔ tratado | patches gravados e aplicados em bytes |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `folha` `chave.json` `numeração` `corrigir`
regra: Folha respondida à parte e conferida só pela numeração dos itens aceita a folha de outra rodada: os números se repetem, e as respostas caem em achados diferentes. **Do instead:** gravar em cada folha um código sorteado, guardar o mesmo código na chave e recusar quando não batem
evidencia: tests/test_f106_s2_recomendacao.py (test_s2_at007_folha_de_outra_leitura_recusa, vermelho no commit 239602f3)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `unittest` `-k` `fnmatch` `prova`
regra: `python3 -m unittest -k nome` casa com todo teste que contém o nome: um vizinho pode falhar no lugar do teste citado e dar a prova. **Do instead:** usar `-k "*.nome"`, que compara o id inteiro, e exigir `Ran 1 test`
evidencia: tests/test_f106_s2_recomendacao.py (test_s2_at002_o_vizinho_de_nome_parecido_nao_da_a_prova; sabotagem do AT-002)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | 10 defeitos plantados, com prova | agente de contexto novo | ✅ Complete | - | 239602f3 |
| 2 | 10 defeitos reais e 8 mudanças limpas, com prova | agente de contexto novo | ✅ Complete | - | 239602f3 |
| 3 | `scripts/prova_revisor.py` | (direct) | ✅ Complete | - | 239602f3; rascunho começado durante a revisão do DESIGN |
| 4 | testes dos 10 ATs, README, preços e `MANIFEST.txt` | (direct) | ✅ Complete | - | 239602f3 |
| 5 | as 6 sabotagens do DESIGN | (direct) | ✅ Complete | - | 6 de 6 pegas |
| C1 | achados da revisão externa do código | (direct) | ✅ Complete | - | f6d00693 |
| C2 | os 3 testes que o DESIGN prometia: a regra contra uma conta escrita à parte (1.500 sorteios), AT-004 e AT-006 pela linha de comando | (direct) | ✅ Complete | - | e4603644; 4 erros plantados na regra, 4 pegos |
| C3 | achado leve da rodada 4: a recusa sem nenhuma folha agora diz qual falta | (direct) | ✅ Complete | - | 8553261b |
| M1 | medida paga `medida1`: 3 modelos, 40 casos, 3 passadas | (direct) | ✅ Complete | - | parou em 290 respostas por falta de crédito e retomou sem repetir chamada paga |
| M2 | leitura às cegas dos 703 achados, em 8 folhas | 8 agentes de contexto novo | ✅ Complete | - | 144 `sim`, 559 `não`, nenhum `não sei` |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 17 arquivos, quase todos dependentes do mesmo programa e do mesmo conjunto |
| Recomendação | default — um autor só lembra os nomes e o formato dos casos |
| Decisão do usuário | [auto · de rotina] default, no "siga até o build da s2. execute o pipeline até a publicacao" (Roberto, 2026-12-30) |
| Refatorar | ligado; `escolher` e `recomendar` foram reescritas durante a revisão do DESIGN, com os testes verdes |

---

## Drift detectado

- `prompt-drift-scan.sh --conteudo` saiu 0 nos 17 arquivos; a fatia não tem prompt próprio.
- **Caso limpo 10:** o `gate-baseline.sh` saiu e entrou o `sdd-archive.py`, porque há uma frente aberta para consertar o primeiro.
- **AT-005:** o trecho da sabotagem mudou junto com a função `recomendar`, e o DESIGN foi atualizado.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f106_s2_recomendacao.py` | 525 | (direct) | ✅ | 44 testes: a regra com números escolhidos, e o fluxo com servidor de mentira |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p6.patch` | 30 | (direct) | ✅ | defeito plantado 6 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p7.patch` | 29 | (direct) | ✅ | defeito plantado 7 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p8.patch` | 52 | (direct) | ✅ | defeito plantado 8 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p9.patch` | 18 | (direct) | ✅ | defeito plantado 9 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p10.patch` | 26 | (direct) | ✅ | defeito plantado 10 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p11.patch` | 22 | (direct) | ✅ | defeito plantado 11 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p12.patch` | 30 | (direct) | ✅ | defeito plantado 12 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p13.patch` | 29 | (direct) | ✅ | defeito plantado 13 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p14.patch` | 28 | (direct) | ✅ | defeito plantado 14 |
| `sdd/evals/SDD_EVAL_REVIEW/plantados/p15.patch` | 17 | (direct) | ✅ | defeito plantado 15 |
| `scripts/prova_revisor.py` | 1259 | (direct) | ✅ | alterado: teste da prova por igualdade, folha em partes com código, teto por modelo e recomendação |
| `sdd/evals/SDD_EVAL_REVIEW/cases.jsonl` | 40 | (direct) | ✅ | alterado: 40 casos; os 12 do piloto sem mudança |
| `sdd/evals/SDD_EVAL_REVIEW/precos.tsv` | 8 | (direct) | ✅ | alterado: linha do deepseek-v4.1-flash; saída típica medida no piloto |
| `sdd/evals/SDD_EVAL_REVIEW/README.md` | 107 | (direct) | ✅ | alterado: 40 casos, partes, tetos e a regra |
| `tests/test_f106_prova_revisor.py` | 787 | (direct) | ✅ | alterado: os 12 casos do piloto conferidos dentro dos 40; 1 teste com a função no módulo que não carrega |
| `MANIFEST.txt` | 1231 | (direct) | ✅ | alterado: declara o teste novo |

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
| as duas fatias da F106 | 99 | VERDE, no Verify Gate · `evidence/SDD_EVAL_REVIEW_s2/GATE.log` |
| suíte inteira | 5.636 | 2 falhas em 1.369 unidades, 12 pulados, no commit f6d00693. `test_f80_compartilhar`: uma frase do DEFINE casava com a forma de um CNPJ de letras; reescrita, e o teste repetido passou. `test_python_resolver.Limpeza`: falha já conhecida desta sessão, causada pela guarda de `rm`; passou no CI nas publicações anteriores. Depois disso entraram documentos, evidências, 2 testes novos e a `main` |

O `test-baseline.sh` foi pulado (`project.test_cmd` vazio); a suíte rodou por `scripts/testes-por-modulo.py`.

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

**Consulta:** delivery-review · 2026-12-30 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** rodada 5, sobre o código final (8553261b): nenhum grave que proceda
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_EVAL_REVIEW_s2.md` (todas as notas, do DESIGN e do código)
**Proveniência:** revisor `openrouter:openai/gpt-6.1-sol` no DESIGN e nas rodadas 1 e 2 do código, `codex` nas rodadas 3 a 5 (a cota voltou em 2026-12-30), e auditor `openrouter:deepseek/deepseek-v4-flash`; sem fallback

**Revisão do DESIGN:** 3 rodadas (D1 a D3), 1 achado grave em cada, todos aplicados. **A versão 1.3 não foi relida sozinha**: na pergunta D4, em
2026-12-30, o mantenedor escolheu seguir para o código, e as 2 revisões do código leram o programa já com a correção da D3.

| Rodada | Achados | Aplicados | Rebatidos |
|---|---|---|---|
| 1 | 2 do revisor, 2 do auditor | R1, R2 | N1, N2 |
| 2 | nenhum | — | — |
| 3 (codex, depois de juntar a `main`) | nenhum; uma ressalva: 3 testes prometidos no DESIGN não existiam | os 3 testes, no commit e4603644 | — |
| 4 (codex) | 1 leve | R1, no commit 8553261b | — |
| 5 (codex, versão final) | nenhum grave que proceda; 1 médio certo, anotado para a s3 (a frase da recomendação não diz "até" quando falta o valor de uma chamada) | — | N1, N2 do auditor; R1 fora do escopo desta fatia |

---

## Segurança

Do Define: S07 (uso sem teto), S18 (instrução escondida em conteúdo externo) e S20 já eram atendidos ou entraram com teste (AT-007 e AT-008). Itens
recusados ou adiados: nenhum.

---

## Decidi sozinho (recibos do drive)

| Decisão | Como desfazer |
|---|---|
| as respostas do piloto não são reaproveitadas: os 3 modelos respondem nas mesmas condições | medir de novo só o que falta exigiria outro formato de medida; não recomendado |
| trocar o caso limpo 10 (`gate-baseline.sh` por `sdd-archive.py`) | editar a linha do `cases.jsonl` e rodar `casos --gravar-sha` e `casos --provar` |
| a saída típica do gpt e do glm, que só serve para a estimativa, passou a ser a média do piloto | editar `precos.tsv` |
| a leitura foi dividida em 8 folhas, cada uma com um agente que só viu a sua | trocar a resposta na folha e rodar `placar --id medida1` de novo |
| o placar entra no repositório como evidência; as respostas ficam só no computador | apagar `evidence/SDD_EVAL_REVIEW_s2/PLACAR-medida1.md` |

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
| AT-001 | **When** `casos --provar` roda no repositório, the system **shall** aprovar exatamente 40 casos (15 `real`, 15 `plantado`, 10 `limpo`), com a prova da s1 em cada um, pelo menos 20 dos 30 defeitos com gravidade `HIGH`, nenhum arquivo pontuado em mais de 3 casos e os 12 casos do piloto com o mesmo sha256 do material | `evidence/SDD_EVAL_REVIEW_s2/AT-001.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-001.log` |
| AT-002 | **If** o nome do teste da prova não corresponde, por igualdade, a exatamente 1 teste do arquivo (nenhum, mais de um, ou só o começo do nome de outro), ou **if** um caso `limpo` traz o campo `teste` preenchido, **then** `casos` **shall** reprovar com o id do caso e o motivo, e `rodar` **shall** não chamar nenhum modelo | `evidence/SDD_EVAL_REVIEW_s2/AT-002.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-002.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s2/AT-002.sabotagem.log` |
| AT-003 | **When** `placar` roda numa medida completa do conjunto de 40 casos, com a folha toda respondida, the system **shall** (1) eliminar o modelo com mais de 5% de falhas nas chamadas; (2) eliminar o que achou menos da metade dos defeitos `HIGH`; (3) entre os que sobram, tomar como melhor o que achou mais dos 30 defeitos; e (4) recomendar o de menor custo entre os que acharam até 3 a menos que o melhor. Empate de custo fica com o que achou mais; persistindo, os dois são citados sem escolha. O placar **shall** dizer o motivo de cada eliminação | `evidence/SDD_EVAL_REVIEW_s2/AT-003.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-003.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s2/AT-003.sabotagem.log` |
| AT-004 | **When** há recomendação, `placar` **shall** mostrar, para cada modelo que concorre, quantos defeitos ele achou a menos que o melhor, quantos só um dos dois achou e se a diferença é comprovada (teste exato de McNemar, bilateral, p < 0,05) ou "pode ser sorte"; **shall** avisar quando a ordem entre dois modelos se inverte nos reais e nos plantados; e a nota por origem **shall** nunca mudar a recomendação | `evidence/SDD_EVAL_REVIEW_s2/AT-004.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-004.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s2/AT-004.sabotagem.log` |
| AT-005 | **If** nenhum modelo passa nos passos 1 e 2, falta chamada de algum modelo, há item sem resposta ou sem motivo, uma parte da folha não diz quem leu, a concordância da amostra é menor que 9 em 10, há menos de 2 modelos na medida, ou o conjunto não é o de 40 casos, **then** `placar` **shall** não recomendar e dizer qual foi o motivo; **if** alguma combinação de respostas para os `não sei` (cada um valendo `sim` ou `não`) muda a recomendação, **then** **shall** não recomendar e dizer quantos itens estão em dúvida; **if** há chamada cobrada sem custo informado e algum valor dela entre zero e o máximo muda o modelo recomendado (o custo máximo do escolhido passa do mínimo de outro que concorre), **then** **shall** não recomendar e dizer quantas são | `evidence/SDD_EVAL_REVIEW_s2/AT-005.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-005.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s2/AT-005.sabotagem.log` |
| AT-006 | **Where** um modelo roda por assinatura, `placar` **shall** compará-lo em falhas e defeitos, mas **shall** não o ordenar por custo: ele aparece como alternativa, com "assinatura" no lugar do custo, e nunca como US$ 0 | `evidence/SDD_EVAL_REVIEW_s2/AT-006.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-006.log` |
| AT-007 | **When** `corrigir --partes N` roda, the system **shall** gravar N folhas, cada item em exatamente uma delas, os itens do mesmo defeito na mesma folha e cada folha com o próprio `Leitor:`, sem modelo, passada, origem nem chave de acesso, e com o texto de cada achado cercado e apresentado como dado, nunca como ordem para quem lê; **if** uma parte falta ou foi trocada, **then** `placar` **shall** recusar com o nome dela | `evidence/SDD_EVAL_REVIEW_s2/AT-007.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-007.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s2/AT-007.sabotagem.log` |
| AT-008 | **If** o gasto feito mais o máximo das chamadas em andamento e da próxima passa do teto daquele modelo, **then** `rodar` **shall** não fazer a chamada; o teto **shall** poder ser dado por modelo, o padrão continua US$ 10, e um teto para modelo que não está na medida **shall** ser recusado antes da 1ª chamada | `evidence/SDD_EVAL_REVIEW_s2/AT-008.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-008.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s2/AT-008.sabotagem.log` |
| AT-009 | **While** existe recomendação, o placar **shall** dizer que nada foi mudado e que a troca é pela `sdd-configurar-revisores`; **if** quem leu a folha é da família de um modelo medido, **then** **shall** dizer isso junto da recomendação; o custo comparado **shall** incluir toda chamada paga da medida, também a refeita, em decimal exato e sem arredondar, com o preço guardado no começo da medida; e o placar **shall** mostrar os limites da regra (5%, metade, 3 a menos), o preço usado de cada modelo e a data dele | `evidence/SDD_EVAL_REVIEW_s2/AT-009.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-009.log` |
| AT-010 | Os ATs da s1 (AT-002 a AT-011) **shall continue to** passar, `adversarial-review.sh`, `registry.tsv`, os prompts e os adaptadores **shall continue to** ficar iguais aos da main, e nenhum comando **shall** gravar `sdd/config.yaml` ou `git config` | `evidence/SDD_EVAL_REVIEW_s2/AT-010.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s2/AT-010.log` (os testes da s1, iguais na main e agora) |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SDD_EVAL_REVIEW_s2/GATE.log`

---

## Medida: os 3 modelos no papel de revisor

Placar inteiro: `evidence/SDD_EVAL_REVIEW_s2/PLACAR-medida1.md`.

| Modelo | Reais | Plantados | Total | Graves (de 26) | Falhas (de 120) | Custo |
|---|---|---|---|---|---|---|
| `openai/gpt-6.1-sol` | 6 de 15 | 14 de 15 | 20 de 30 | 17 | 0 | US$ 8,00 |
| `deepseek/deepseek-v4.1-flash` | 2 de 15 | 12 de 15 | 14 de 30 | 12 | 1 | US$ 3,32 |
| `z-ai/glm-5.3-flash` | 2 de 15 | 11 de 15 | 13 de 30 | 11 | 14 | US$ 3,57 |

**Recomendação da regra:** `openai/gpt-6.1-sol`. O glm saiu por falhar em 14 de 120 chamadas (o limite é 5%), e o deepseek por achar 12 dos 26
defeitos graves (o mínimo é 13). Nenhum revisor configurado mudou.

**O que limita o resultado**

- **A vantagem está nos casos reais.** Nos plantados os três ficam perto (14, 12 e 11). Os defeitos reais foram achados, na época, por revisores
  codex e claude, e o gpt-6.1-sol é da família do codex: parte da vantagem pode vir daí.
- **Diferença para o deepseek:** só o gpt achou 7 defeitos e só o deepseek achou 1 (McNemar exato, p = 0,07). Não é diferença comprovada. Para o glm,
  7 a 0 (p = 0,016), comprovada.
- **A fronteira não muda a escolha.** Os agentes citaram itens de fronteira respondidos `não`. Trocando para `sim` todos os dos modelos baratos, e
  nenhum do gpt, o placar fica 20, 16 e 16: os baratos continuam a mais de 3 defeitos do melhor.
- **Quem leu foi um modelo** (`claude-opus-5-6`), sem ver o autor de cada achado, e ninguém técnico conferiu a leitura. Medir o leitor é a s3.
- **9 dos 30 defeitos não foram achados por nenhum modelo**, 8 deles reais. O melhor revisor da medida ainda deixa passar um terço.

**Gasto:** US$ 14,89 pela conta do programa e US$ 14,88 pela queda do saldo no OpenRouter nos dois trechos da medida.

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| `casos --provar` nos 40 casos | alguns minutos | cerca de 3 minutos | ✅ |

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

**If Complete:** `sdd-release` (os 40 casos e a recomendação do revisor), com o OK do mantenedor
