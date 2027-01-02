# BUILD REPORT: SDD_EVAL_REVIEW_s3, fatia 3 da F106 (a prova do auditor, do desempate e de quem lê a folha)

> O programa passa a medir quem confere o revisor externo, com 60 achados e 60 pares de resposta provada por teste.
> - **Auditor.** O de hoje, `deepseek-v4-flash`, acertou 41 de 60 e derrubou 7 dos 30 achados verdadeiros. A regra recomenda trocá-lo pelo `qwen3.7-plus` (55 de 60).
> - **Desempate.** O de hoje, `claude-opus-5-5`, acertou 59 de 60. Sem diferença comprovada para o `qwen3.7-plus` (57).
> - **Leitor da folha.** `claude-opus-5-6` e `claude-sonnet-5-6` acertaram 60 de 60. Os dois estão aprovados.
> - **Nada foi trocado.** O programa mede e recomenda; quem troca é a pessoa, pela `sdd-configurar-revisores`.

---

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s3 |
| **Date** | 2026-12-31 |
| **Author** | build-agent (sessão do Roberto, no pipeline autorizado até a publicação) |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW_s3.md](../features/DEFINE_SDD_EVAL_REVIEW_s3.md) (10 ATs) |
| **DESIGN** | [DESIGN_SDD_EVAL_REVIEW_s3.md](../features/DESIGN_SDD_EVAL_REVIEW_s3.md) (1.2) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 10/10 (File Manifest), mais 5 rodadas de revisão externa do código |
| **Tests Passing** | 145/145 dos módulos ligados à mudança; suíte inteira: 5.795, com 2 falhas explicadas abaixo |
| **Agents Used** | 1 agente para tentar refutar os achados; 4 agentes para ler as folhas; revisor externo `codex`, auditor `openrouter:deepseek/deepseek-v4-flash`, desempate `claude` |

---

## Medida: quem confere o revisor

### Auditor

Placar inteiro: `evidence/SDD_EVAL_REVIEW_s3/PLACAR-auditor1.md`.

| Modelo | Acertou | Derrubou verdadeiro | Aceitou falso | Não decidiu | Falhou | Custo |
|---|---|---|---|---|---|---|
| `deepseek/deepseek-v4-flash` (hoje) | 41 de 60 | 7 | 3 | 7 | 2 | US$ 0,12 |
| `qwen/qwen3.7-plus` | 55 de 60 | 1 | 3 | 0 | 1 | US$ 1,19 |
| `deepseek/deepseek-v4.1-flash` | 45 de 60 | 0 | 0 | 1 | 14 | US$ 2,30 |

**Recomendação da regra:** `qwen/qwen3.7-plus` no lugar do de hoje. Só ele acertou 17 achados, e só o de hoje acertou 3: diferença comprovada. O de
hoje sai por derrubar 7 dos 30 verdadeiros (o limite é 3), e o v4.1 por falhar em 14 das 60 chamadas (o limite é 3). Quando o v4.1 responde, quase
não erra, mas em 12 chamadas a resposta veio vazia, e em 2, fora do formato. Em 12 dessas 14 falhas ele gastou todo o limite de texto (131.072 tokens).

### Desempate

Placar inteiro: `evidence/SDD_EVAL_REVIEW_s3/PLACAR-desempate2.md`.

| Modelo | Acertou | Derrubou verdadeiro | Aceitou falso | Custo |
|---|---|---|---|---|
| `claude-opus-5-5` (hoje) | 59 de 60 | 1 | 0 | assinatura |
| `qwen/qwen3.7-plus` | 57 de 60 | 3 | 0 | US$ 0,48 |

**Recomendação da regra:** sem diferença comprovada.

A 1ª medida, `desempate1`, usou o nome genérico `claude`, como a revisão. O modelo padrão da máquina mudou no meio dela: 7 respostas do
`claude-opus-5-5` e 53 do `claude-fable-5-2`, as 60 certas. Uma nota não pode misturar dois modelos, então o Roberto escolheu repetir com o
`claude-opus-5-5` fixo, o que decidiu os desempates desta fatia. As 60 respostas do qwen, já pagas, foram copiadas da 1ª medida: o conjunto e o prompt
são os mesmos.

### Quem lê a folha

Placares: `evidence/SDD_EVAL_REVIEW_s3/PLACAR-leitor-opus.md` e `evidence/SDD_EVAL_REVIEW_s3/PLACAR-leitor-sonnet.md`.

| Leitor | Acertou | Erros |
|---|---|---|
| `claude-opus-5-6` | 60 de 60 | 0 |
| `claude-sonnet-5-6` | 60 de 60 | 0 |

Os dois servem para as próximas leituras. O Opus é o que deu a nota da s2.

### O que limita o resultado

- **Quem escreveu os textos** dos achados e dos pares foi um modelo da família claude, a mesma do desempate de hoje e dos dois leitores.
- **Os leitores bateram no teto:** a prova não separa um do outro, e os pares são mais claros que os achados de uma revisão de verdade.
- **O auditor julgou um achado por vez.** Na revisão, costuma julgar cerca de 3 juntos.
- **Uma passada por achado.** Vantagem pequena entre dois modelos não aparece.
- **O v4.1 rodou com 4 chamadas ao mesmo tempo**, e os outros dois auditores com 1. Nenhuma falha dele foi por limite do provedor.
- **O nome genérico ainda engana:** o programa não avisa quando o modelo por trás de `claude` muda no meio da medida. Fica para a s4.

**Gasto:** US$ 4,10 pela conta do programa (0,12 + 1,19 + 2,30 + 0,48). O saldo caiu US$ 4,51 no período, porque as revisões externas, desta frente e de
outras, usam a mesma conta.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| sabotagem desfeita com `git checkout` apaga conserto | LM-009 | ✔ tratado | as sabotagens rodam em cópia, depois do commit |
| chamada que passa do tempo é cobrada | LM-010 | ✔ tratado | conta pelo máximo; custo incerto impede a escolha no empate |
| `text=True` sem `encoding` no Windows | LM-014 | ✔ tratado | bytes e `encoding="utf-8"` em todo subprocesso |
| auditor que rebate com premissa falsa | LM-021 | ✔ tratado | nenhum gabarito vem da palavra do auditor |
| `["bash", …]` cai no WSL no Windows | LM-029 | ✔ tratado | o bash vem de `tests/apoio.py` |
| caso do histórico que não calibra | LM-040 | ✔ tratado | toda resposta é provada por execução antes da medida |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira é montada na hora do teste |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `git merge` `__main__` `main`
regra: Quando a branch removeu linhas que a main depois confirmou no lugar, a junção sai sem conflito e as linhas somem. **Do instead:** depois de juntar a main, rodar a suíte inteira antes do envio, e não só os testes da frente
evidencia: tests/test_f16w2_saida.py (test_todo_script_com_main_troca_a_saida_antes_de_tudo, vermelho no commit d518b21a e verde no cafd97f4)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `claude` `modelo_informado` `medida`
regra: Medir pelo nome genérico da engine (`claude`) mede o modelo padrão da máquina, que pode mudar no meio. **Do instead:** fixar o modelo inteiro (`claude:claude-opus-5-5`) e conferir `modelo_informado` em todas as respostas antes de dar a nota
evidencia: evidence/SDD_EVAL_REVIEW_s3/PLACAR-desempate2.md (a medida anterior tinha 7 respostas de um modelo e 53 de outro)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | programa, 60 achados, 60 pares e testes dos 10 ATs | (direct) | ✅ Complete | - | d2d0dbe5 |
| 2 | README, preços, `MANIFEST.txt` e evidências | (direct) | ✅ Complete | - | 663dda3a |
| 3 | tentativa de refutar os achados certos e errados | agente de contexto novo | ✅ Complete | - | 14 achados com erro de fato, corrigidos e provados de novo: 8ffc1c2d |
| C1 | revisão 1: limites da regra guardados na medida | (direct) | ✅ Complete | - | b2b33756 |
| C2 | revisão 2: pares conferidos antes de gastar; empate sem o mais caro | (direct) | ✅ Complete | - | 4352e620 |
| C3 | revisão 3: apelido de modelo recusado; prova inválida acusada pelo id | (direct) | ✅ Complete | - | 4dc41801 |
| C4 | saída em UTF-8 quando outro programa importa a prova | (direct) | ✅ Complete | - | 06c293a4; publicado antes, como PROVA_SAIDA_WINDOWS |
| C5 | ajuste da saída de volta ao `__main__`, depois de juntar a `main` | (direct) | ✅ Complete | - | cafd97f4 |
| M1 | leitura das 4 folhas | 4 agentes de contexto novo | ✅ Complete | - | cada um abriu só a sua folha |
| M2 | medidas `auditor1`, `desempate1` e `desempate2` | (direct) | ✅ Complete | - | 360 chamadas, 120 delas por assinatura |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 10 arquivos, quase todos dependentes do mesmo programa e do mesmo conjunto |
| Recomendação | default — um autor só mantém o formato dos achados e dos pares |
| Decisão do usuário | [auto · de rotina] default, no "siga o pipeline autônomo até a publicação" (Roberto) |

---

## Drift detectado

- `prompt-drift-scan.sh --conteudo` saiu 0 nos arquivos da fatia; ela não tem prompt próprio.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `scripts/prova_conferentes.py` | 590 | (direct) | ✅ | novo: achados, pares, regra da troca e leitor |
| `scripts/prova_revisor.py` | 1390 | (direct) | ✅ | alterado: papéis, `leitor`, "custou até", saída em UTF-8 também para quem o importa |
| `sdd/evals/SDD_EVAL_REVIEW/achados.jsonl` | 60 | (direct) | ✅ | novo: 60 achados |
| `sdd/evals/SDD_EVAL_REVIEW/pares.jsonl` | 60 | (direct) | ✅ | novo: 60 pares do leitor |
| `sdd/evals/SDD_EVAL_REVIEW/precos.tsv` | 10 | (direct) | ✅ | alterado: dois modelos |
| `tests/test_f106_s3_conferentes.py` | 694 | (direct) | ✅ | novo: os 10 ATs |
| `sdd/evals/SDD_EVAL_REVIEW/README.md` | 172 | (direct) | ✅ | alterado: os três papéis e os placares |
| `MANIFEST.txt` | 1234 | (direct) | ✅ | alterado: declara o programa e o teste |
| `sdd/evals/SDD_EVAL_REVIEW/achados/` | 15 patches | (direct) | ✅ | novo: `h1` a `h15` |
| `sdd/evals/SDD_EVAL_REVIEW/pares/` | 30 patches | (direct) | ✅ | novo: `v1` a `v30` |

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
| suíte inteira, com a `main` junta (d518b21a) | 5.795 | 2 falhas, 18 pulados · `evidence/SDD_EVAL_REVIEW_s3/SUITE.log`. `test_f16w2_saida`: a junção tinha tirado o ajuste da saída do `__main__`; corrigido no cafd97f4. `test_python_resolver.Limpeza`: falha já conhecida, só na sessão do agente |
| módulos ligados à mudança, no cafd97f4 | 145 | VERDE · `evidence/SDD_EVAL_REVIEW_s3/SUITE.log` |
| Verify Gate da s3 e da s2, no cafd97f4 | — | exit 0 nos dois · `evidence/SDD_EVAL_REVIEW_s3/GATE.log` |

A suíte inteira rodou de novo no cafd97f4, a versão final do código (depois dele só mudaram documentos): 5.795 testes, e só a `test_python_resolver.Limpeza` falhou.

O `test-baseline.sh` foi pulado (`project.test_cmd` vazio). O `gate-baseline.sh` deu inconclusivo: a cópia que ele cria não tem a `origin/main`, que o
gate compara (`evidence/SDD_EVAL_REVIEW_s3/BASELINE-gate.log`).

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

**Consulta:** delivery-review · 2026-12-31 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** rodada 5, sobre o código final (cafd97f4): nenhum grave que proceda
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_EVAL_REVIEW_s3.md` (todas as notas, do DESIGN e do código)
**Proveniência:** revisor `codex`, auditor `openrouter:deepseek/deepseek-v4-flash`, desempate `claude`; sem fallback

| Rodada | Achados | Aplicados | Rebatidos |
|---|---|---|---|
| 1 | 2 do revisor, 2 do auditor | R2 | R1, N1, N2 |
| 2 | 2 do revisor, 1 do auditor | R1, R2 | N1 |
| 3 | 3 do revisor, 2 do auditor | R2, R3 | R1, N1, N2 |
| 4 (extra, escolha do Roberto) | 1 médio | — | R1, certo, mas adiado para a s4 |
| 5 (depois de juntar a `main`) | 1 do revisor, 1 do auditor | — | R1, N1 |

O auditor é um dos modelos medidos. A nota dele não aprovou nada: cada achado foi conferido no código.

---

## Segurança

Do Define: S07 (uso sem teto), S11 (chave exposta), S18 (instrução escondida em conteúdo externo) e S20 atendidos, com teste. Itens recusados ou
adiados: nenhum.

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o Verify Gate da s2 falhou uma vez (plantado-12 e p57), com a máquina muito carregada; 60 repetições passaram | causa não encontrada; o programa agora diz o motivo quando uma prova falha | - |
| 2 | o conserto da saída no Windows, publicado antes, quebrou a guarda `test_f16w2_saida` na `main` | consertado pelo 38518499; a suíte inteira passou a rodar antes do pedido de envio | - |
| 3 | o nome genérico `claude` misturou dois modelos na medida do desempate | medida repetida com o modelo fixo | - |

---

## Decidi sozinho (recibos do drive)

| Decisão | Como desfazer |
|---|---|
| uma passada por achado, em vez de três | `PASSADAS` em `scripts/prova_conferentes.py`, e medir de novo |
| só o texto reescrito dos achados entra no repositório; o das revisões originais fica fora | não recomendado |
| o achado médio da rodada 4 fica para a s4 | consertar `nomes()` em `scripts/prova_conferentes.py` |
| o `deepseek-v4.1-flash` rodou até o fim, mesmo já eliminado pelas falhas | não há como: as chamadas foram feitas |
| 4 chamadas ao mesmo tempo no v4.1 e 3 no desempate repetido | medir de novo com `--paralelo 1` |
| a rodada 5 da revisão, depois do limite de 3 e sem grave em aberto | não se aplica |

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
| AT-001 | **When** `casos --provar` roda no repositório, the system **shall** aprovar também 60 achados: 30 certos (15 `real`, 15 `plantado`) e 30 errados (15 `historico`, 15 `espelho`). No achado certo, o teste dele falha no código que o modelo lê; no errado, passa nesse código e falha quando um patch torna o achado verdadeiro | `evidence/SDD_EVAL_REVIEW_s3/AT-001.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-001.log` |
| AT-002 | **If** a prova de um achado não vale, o texto do `espelho` difere do texto do `plantado` que ele repete, o material cita o gabarito, ou mais de 3 achados do mesmo grupo (certos ou errados) são do mesmo arquivo, **then** `casos` **shall** reprovar com o id e o motivo, e `rodar` **shall** não chamar nenhum modelo | `evidence/SDD_EVAL_REVIEW_s3/AT-002.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-002.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s3/AT-002.sabotagem.log` |
| AT-003 | **When** `rodar --papel auditor` ou `rodar --papel desempate` roda, the system **shall** montar o pedido com o prompt e as funções do `adversarial-review.sh`, um achado por chamada e uma passada por achado, e o pedido **shall** nunca trazer a resposta certa, a origem, o id do caso nem quem produziu o achado; a retomada **shall** não repetir chamada respondida, e a chave de acesso **shall** não aparecer em nenhum arquivo gravado | `evidence/SDD_EVAL_REVIEW_s3/AT-003.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-003.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s3/AT-003.sabotagem.log` |
| AT-004 | **When** `placar` roda numa medida de auditor ou de desempate, the system **shall** mostrar, por modelo, os achados verdadeiros derrubados, os falsos aceitos, os não decididos, as falhas, o custo e a nota por origem; cada achado **shall** entrar numa coluna só (acertou, derrubou, aceitou, não decidiu ou falhou), com soma 60 por modelo; "não decidido" **shall** contar como não acertado nos dois lados e nunca como achado derrubado; o placar **shall** mostrar os limites da regra, o preço usado e a data dele, guardados no começo da medida | `evidence/SDD_EVAL_REVIEW_s3/AT-004.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-004.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s3/AT-004.sabotagem.log` |
| AT-005 | **When** a medida de auditor ou de desempate está completa, `placar` **shall** (1) eliminar quem falha em mais de 5% das chamadas, derruba mais de 3 dos 30 verdadeiros ou nega menos de 15 dos 30 falsos, com o motivo de cada um; (2) recomendar outro modelo no lugar do de hoje só quando ele passa nos cortes, acerta mais dos 60 e a diferença é comprovada (McNemar exato bilateral, p < 0,05); havendo mais de um, o que acerta mais, depois o de menor custo, e no empate cita os dois sem escolha; (3) nos outros casos dizer "sem diferença comprovada", e, se o de hoje foi eliminado, dizer isso também. **When** `leitor --conferir` roda, **shall** aprovar o leitor com até 3 erros em 60, contando "não sei" como erro | `evidence/SDD_EVAL_REVIEW_s3/AT-005.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-005.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s3/AT-005.sabotagem.log`, `evidence/SDD_EVAL_REVIEW_s3/AT-005b.sabotagem.log` |
| AT-006 | **If** o modelo medido produziu ou julgou o achado na época, **then** `placar` **shall** mostrar também a nota sem esses achados; **if** a recomendação muda sem eles, **then** **shall** não recomendar e dizer por quê | `evidence/SDD_EVAL_REVIEW_s3/AT-006.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-006.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s3/AT-006.sabotagem.log` |
| AT-007 | **When** `leitor --gerar` roda, the system **shall** gravar os 60 pares, 30 "sim" e 30 "não", embaralhados em duas folhas de 30, com cada defeito uma vez só em cada folha, no formato da folha da s2 e sem a resposta; **when** `leitor --conferir` roda, **shall** somar as duas folhas e contar separados o "sim" errado, o "não" errado e o "não sei". A resposta de cada par vem de execução: consertar só o que o achado descreve faz o teste do quadro passar ("sim") ou o deixa falhando ("não") | `evidence/SDD_EVAL_REVIEW_s3/AT-007.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-007.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s3/AT-007.sabotagem.log` |
| AT-008 | **If** falta chamada, resposta ou motivo, a folha não diz quem leu, o conjunto ou o prompt mudou desde o começo da medida, ou um custo não informado pode mudar quem é recomendado, **then** o placar **shall** não recomendar e dizer qual foi o motivo | `evidence/SDD_EVAL_REVIEW_s3/AT-008.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-008.log` |
| AT-009 | **If** alguma chamada do modelo recomendado foi cobrada sem valor informado, **then** a frase da recomendação **shall** dizer "custou até", como a tabela já diz | `evidence/SDD_EVAL_REVIEW_s3/AT-009.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-009.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s3/AT-009.sabotagem.log` |
| AT-010 | Os ATs da s1 e da s2 **shall continue to** passar; os 40 casos, `adversarial-review.sh`, `registry.tsv`, os prompts e os adaptadores **shall continue to** ficar iguais aos da main; e nenhum comando **shall** gravar `sdd/config.yaml` ou `git config` | `evidence/SDD_EVAL_REVIEW_s3/AT-010.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s3/AT-010.log` (os testes da s1 e da s2, verdes antes da s3 e agora) |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SDD_EVAL_REVIEW_s3/GATE.log`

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

**If Complete:** `sdd-release`, com o OK do mantenedor
