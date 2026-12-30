# DESIGN: Prova do papel de revisor, 40 casos e recomendação (F106 s2)

> O mesmo programa da s1 ganha 28 casos, uma prova de caso sem brecha, folha em partes, teto por modelo e uma regra fixa que
> recomenda um modelo, ou nenhum. Nada na revisão adversarial muda.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s2 |
| **Date** | 2026-12-30 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW_s2.md](./DEFINE_SDD_EVAL_REVIEW_s2.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 cases.jsonl (40) + plantados/p1..p15        precos.tsv (3 modelos)
          │                                        │
          ▼                                        ▼
 [casos] forma · nome exato do teste ──► [rodar] teto por modelo ──► adapters/*.sh ──► modelo
          │  no máximo 3 por arquivo              │ livro do gasto
          ▼                                       ▼
 runs/prova.json                       runs/<id>/respostas/*.json   (fora do git)
                                                  │
                                                  ▼
                             [corrigir --partes N] ──► folha-1.md … folha-N.md + chave.json
                                                  │        (um leitor por parte)
                                                  ▼
   [placar] ──► contar() ──► recomendar() ──► placar.md
                  por modelo:    formato ► graves ► até 3 a menos ► custo
                  achados,       estável com toda dúvida de leitura e de custo?
                  falhas, custo  senão: nenhum recomendado, com o motivo
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `casos` | confere o conjunto e prova cada caso; agora com o nome exato do teste e o limite por arquivo | Python 3.9, git |
| `rodar` | como na s1, com teto por modelo | Python 3.9, adaptadores atuais |
| `corrigir` | grava a folha às cegas, inteira ou em partes | Python 3.9 |
| `contar` | números de cada modelo, com o mínimo e o máximo que as dúvidas permitem | Python 3.9 |
| `recomendar` | a regra do AT-003, sem ler arquivo nem imprimir | Python 3.9 |
| `placar` | junta as partes, chama os dois acima e grava o texto | Python 3.9 |

---

## Key Decisions

### Decision 1: Os 28 casos novos entram no mesmo arquivo e no mesmo formato

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o DEFINE pede 40 casos, com os 12 do piloto intactos.

**Premissas:**
- há defeitos reais de sobra com prova — origem: dados, teste de cada linha `APLICADA` com dano dos ledgers rodado no commit do conserto e no pai dele, em 2026-12-30: 160 falham antes e passam depois, 53 deles `HIGH` com material de 2 a 250 KB · estado: conferida
- o módulo de teste de cada arquivo a plantar existe no commit `ea961cdc` — origem: codigo `tests/test_contraste.py:1` (mesmo commit dos plantados e limpos da s1) · estado: conferida

**Choice:** 10 reais novos, um por arquivo, todos `HIGH`: `assinatura.sh`, `deploy-do-sha.sh`, `governanca-fronteira.sh`,
`investigacao-resumo.sh`, `playbook-curator.sh`, `report-lint.py`, `roadmap-gravar.sh`, `sdd-fluxo.sh`, `nbc_review.py` e
`seguranca-app.sh`. A `base` é o pai do commit que escreveu a linha com defeito, achado com `git blame`, para o defeito estar no diff.
10 plantados e 8 limpos sobre o commit `ea961cdc`, em arquivos que nenhum outro caso usa. Cada plantado é um erro que alguém
cometeria de verdade (limite trocado, caso vazio esquecido, comparação errada), nunca um nome estranho que se denuncia.
`casos` reprova o conjunto com o mesmo arquivo pontuado em mais de 3 casos e imprime quantos defeitos são `HIGH`.

**Rationale:** um arquivo por caso deixa os defeitos o mais independentes que dá; a comparação estatística supõe isso.

**Alternatives Rejected:**
1. Vários defeitos da mesma revisão - rejeitada porque um modelo que entende aquele arquivo ganharia todos juntos.
2. Um `cases-40.jsonl` à parte - rejeitada porque haveria dois conjuntos para manter.

**Consequences:**
- o conjunto muda de sha256: a medida do piloto não se compara nem se retoma, como a s1 decidiu

### Decision 2: O teste da prova é escolhido por igualdade

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o `-k nome` do unittest casa com qualquer teste que contenha o nome; um teste vizinho podia dar a prova.

**Premissas:**
- `-k` com `*` compara o id inteiro do teste com o padrão, por `fnmatchcase` — origem: documentado `https://docs.python.org/3.9/library/unittest.html#cmdoption-unittest-k` · estado: conferida

**Choice:** o campo `teste` tem a forma `test_<letras, números e _>`, e o programa roda `-k "*.<teste>"`. A prova só vale com
`Ran 1 test`; outro número reprova e diz quantos testes o nome achou. Antes de rodar, `conferir` lê o módulo no commit do conserto
(`ast`) e reprova o nome que não é de exatamente 1 função, também sem `--provar`. O caso limpo com `teste` preenchido é reprovado
em `forma`.

**Rationale:** a leitura estática pega o erro na hora de montar o caso; a contagem na execução pega a classe herdada.

**Alternatives Rejected:**
1. Guardar a classe junto do nome - rejeitada porque muda os 12 casos do piloto sem ganho.

**Consequences:**
- um teste herdado por duas classes não serve de prova; é só escolher outro

### Decision 3: A regra é uma função sem efeito, e a dúvida é testada por combinação

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** AT-003 e AT-005: a recomendação não pode depender de um `não sei` nem de um custo que o provedor não informou.

**Premissas:**
- cada item da folha é de um modelo só, então a dúvida de um modelo não muda a nota de outro — origem: codigo `scripts/prova_revisor.py:832` · estado: conferida

**Choice:** `contar` dá, por modelo: falhas, passadas, defeitos achados (`HIGH` e os outros, cada um com mínimo e máximo), quais foram
achados, e custo mínimo e máximo. Mínimo de defeitos: `não sei` vale não; máximo: vale sim. Custo máximo: o contado no livro; mínimo:
o mesmo, com zero nas chamadas cobradas sem custo informado. Entram todas as linhas do livro daquele modelo, também as refeitas.

`recomendar` aplica, nesta ordem:

1. fora quem tem falhas × 20 > passadas (mais de 5%);
2. fora quem tem `HIGH` achados × 2 < `HIGH` do conjunto (menos da metade);
3. melhor = o maior total entre os que sobraram, inclusive os de assinatura;
4. concorre quem tem total ≥ melhor − 3; entre os pagos que concorrem, ganha o de menor custo; empate de custo, o de maior total;
   persistindo, a saída cita os empatados, sem escolha.

Depois, repete a conta para toda combinação de (`HIGH`, outros) entre o mínimo e o máximo de cada modelo: cada caso em dúvida vira ou
não por conta própria, então todo par de inteiros nesse intervalo é possível. Resultado diferente em alguma ⇒ nenhum recomendado, com
o número de itens em dúvida. O custo não informado é tratado do mesmo jeito: a conta inteira, com o desempate do passo 4, é refeita com
cada custo no mínimo e no máximo, em todas as misturas. Resultado diferente em alguma ⇒ nenhum recomendado, com o número de chamadas sem
custo informado. Os extremos bastam: quem ganha com o próprio custo no máximo e o dos outros no mínimo ganha em qualquer valor do meio.
Não há limite de combinações: a dúvida só impede quando muda a escolha. Para a escolha, de cada leitura só importa se o modelo passa no
passo 2 e o total dele, então são no máximo 31 possibilidades por modelo, e 3 modelos se conferem em menos de 1 s. Só inteiros e
`Decimal`.

**Rationale:** as dúvidas são poucas (nenhuma no piloto), então testar todas é barato e não deixa caso misto de fora.

**Alternatives Rejected:**
1. Só os extremos (tudo sim, tudo não) - rejeitada porque a dúvida de um modelo pode contar e a de outro não (governança, G12).
2. Uma nota ponderada de achados, alarmes e custo - rejeitada porque os pesos seriam opinião.

**Consequences:**
- os achados nos casos limpos aparecem no placar e não entram na regra: um deles pode ser um defeito que ninguém viu

### Decision 4: Diferença comprovada pelo teste exato, com inteiros

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o AT-004 pede dizer se a diferença para o melhor é comprovada.

**Premissas:** nenhuma

**Choice:** com `b` = defeitos que só o melhor achou, `c` = que só o outro achou, `n = b + c` e `k = min(b, c)`, a diferença é
comprovada quando `2 × soma(comb(n, i), i de 0 a k) × 20 < 2^n`. É o McNemar exato bilateral com p < 0,05, sem número quebrado. A frase
do placar é "diferença comprovada" ou "pode ser sorte". Quando dois modelos que concorrem trocam de ordem entre reais e plantados, sai um
aviso; ele nunca muda a recomendação.

**Rationale:** o teste é pareado, porque os modelos respondem aos mesmos casos.

**Alternatives Rejected:**
1. Exigir diferença comprovada para preferir o melhor - rejeitada pelo mantenedor no Define: deixa passar um modelo pior.

**Consequences:**
- com 30 defeitos, diferença média quase sempre sai como "pode ser sorte", e o placar diz isso

### Decision 5: Só recomenda com o conjunto e a leitura completos

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** AT-005. O programa serve também para conjuntos menores, como o piloto e os testes.

**Premissas:** nenhuma

**Choice:** a constante `COMPLETO = {"real": 15, "plantado": 15, "limpo": 10}` diz qual conjunto permite recomendar. O placar junta os
impedimentos numa lista, na ordem: menos de 2 modelos, chamadas por fazer, itens sem resposta ou sem motivo, concordância da amostra
abaixo de 9 em 10. Com algum, a seção `## Recomendação` diz "nenhum modelo" e os motivos. Sem impedimento, vale `recomendar`. Em outro
conjunto a seção não sai: fica a frase da s1, "Este placar não escolhe modelo", com o motivo e o tamanho do conjunto que escolhe. A seção termina com os limites da regra, o preço e a data de cada modelo (os de `medida.json`), a frase de
que nada foi mudado e o nome da skill que troca o revisor. `Leitor:` que cita a família de um modelo medido gera um aviso na mesma seção.
A família sai de uma tabela curta de palavras (gpt, openai e codex; claude, anthropic, opus, sonnet, haiku e fable; glm e z-ai; deepseek;
qwen; gemini; kimi; grok; mistral; minimax).

**Rationale:** quem lê só a recomendação precisa ver, no mesmo lugar, por que ela não saiu.

**Alternatives Rejected:**
1. Recomendar com ressalva - rejeitada porque a ressalva se perde quando alguém copia o nome do modelo.

**Consequences:**
- mudar o tamanho do conjunto pede mudar a constante, num commit revisado

### Decision 6: A folha em partes, com o defeito inteiro numa parte só

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** cerca de 1.000 itens não cabem numa leitura (AT-007).

**Premissas:** nenhuma

**Choice:** `corrigir --partes N` distribui os grupos, do maior para o menor, sempre na parte com menos itens, e grava `folha-1.md` a
`folha-N.md`; sem a opção, grava `folha.md`, como na s1. A numeração dos itens é única na medida. `chave.json` guarda, por parte, os itens
dela. `placar` confere cada parte contra a chave: arquivo ausente, item faltando ou item de outra parte ⇒ recusa com o nome do arquivo.
Cada folha leva um código sorteado, que fica na chave: folha de outra medida ou de um `corrigir` anterior ⇒ recusa, mesmo com os mesmos
números. Parte sem `Leitor:` ⇒ recusa, também com o nome. N maior que o número de defeitos com achado ⇒ uso. `corrigir` recusa quando já
existe qualquer folha. O começo de cada folha diz que o texto citado foi escrito por um modelo, é dado e não traz ordem; todo o texto do
modelo continua em citação, linha por linha.

**Rationale:** o leitor compara os achados do mesmo defeito entre si; separar um defeito em duas partes daria critérios diferentes.

**Alternatives Rejected:**
1. Partes por modelo - rejeitada porque quem lê descobriria o modelo pelo conjunto.

**Consequences:**
- as partes podem ficar com tamanhos diferentes, se um defeito tiver muitos achados

### Decision 7: Teto por modelo na mesma opção

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o mantenedor deu US$ 12 a um modelo e US$ 10 aos outros (AT-008).

**Premissas:**
- a reserva do pior caso já é feita por modelo, dentro da trava — origem: codigo `scripts/prova_revisor.py:566` · estado: conferida

**Choice:** `--teto` pode repetir: um valor solto vale para todos (padrão 10), e `<modelo>=<valor>` vale só para aquele. Modelo fora da
medida, modelo repetido, dois valores soltos ou valor inválido ⇒ uso, antes da estimativa. A estimativa mostra o teto de cada um.

**Rationale:** o nome do modelo não tem `=`, então a leitura não é ambígua.

**Alternatives Rejected:**
1. Rodar um comando por modelo - rejeitada porque uma medida só roda uma vez por vez, e a espera triplicaria.

**Consequences:**
- o teto não fica na medida: na retomada, a opção precisa ser repetida; sem ela, vale US$ 10, que é menor

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p6.patch` | Create | defeito plantado em `trilha.sh` | (general) | None |
| 2 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p7.patch` | Create | defeito plantado em `governanca-bloco.py` | (general) | None |
| 3 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p8.patch` | Create | defeito plantado em `ficha-publicado.py` | (general) | None |
| 4 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p9.patch` | Create | defeito plantado em `papel-sem-bateria.py` | (general) | None |
| 5 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p10.patch` | Create | defeito plantado em `sdd-decisoes-lint.sh` | (general) | None |
| 6 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p11.patch` | Create | defeito plantado em `revisoes-define.py` | (general) | None |
| 7 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p12.patch` | Create | defeito plantado em `slot.sh` | (general) | None |
| 8 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p13.patch` | Create | defeito plantado em `docs-extract-decisions.sh` | (general) | None |
| 9 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p14.patch` | Create | defeito plantado em `ledger-revisao-lint.sh` | (general) | None |
| 10 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p15.patch` | Create | defeito plantado em `deploy-espera-testes.py` | (general) | None |
| 11 | `sdd/evals/SDD_EVAL_REVIEW/precos.tsv` | Modify | linha do `deepseek/deepseek-v4.1-flash`; datas | (general) | None |
| 12 | `scripts/prova_revisor.py` | Modify | decisões 1 a 7 | (general) | None |
| 13 | `sdd/evals/SDD_EVAL_REVIEW/cases.jsonl` | Modify | 28 casos novos | (general) | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12 |
| 14 | `tests/test_f106_s2_recomendacao.py` | Create | AT-001 a AT-010 desta fatia | (general) | 12, 13 |
| 15 | `tests/test_f106_prova_revisor.py` | Modify | o teste dos 12 casos passa a conferir os 12 dentro dos 40 | (general) | 12, 13 |
| 16 | `sdd/evals/SDD_EVAL_REVIEW/README.md` | Modify | 40 casos, partes, teto por modelo, como ler a recomendação | (general) | 12 |
| 17 | `MANIFEST.txt` | Modify | declara o teste novo | (general) | 14 |

**Total Files:** 17

Trocar um arquivo a plantar por outro, porque nenhum teste existente acusa um erro realista nele, é ajuste do Build: vai para os desvios
do relatório.

---

## Recuperação

Sem banco, função publicada, agendamento nem escrita em dado de produção. O efeito que não se desfaz é a chamada paga:

| # | Efeito | Como desfazer | Reversível? |
|---|--------|---------------|-------------|
| 12 | chamada cobrada pelo provedor | não se desfaz: só com `--ok-gasto`, até o teto de cada modelo (Decision 7); o livro da s1 impede perder a conta. As respostas pagas são copiadas para fora da pasta da frente ao fim da medida | não |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| script que só roda em repositório git falha numa cópia sem `.git` | LM-006 | ✔ tratado | os testes criam o próprio repositório |
| chamada que passa do tempo é cobrada | LM-010 | ✔ tratado | conta pelo máximo; na recomendação, vira custo incerto (Decision 3) |
| cenário escrito e nunca executado | LM-011 | ✔ tratado | os 160 candidatos reais foram rodados antes deste DESIGN; os plantados e limpos, no `casos --provar` |
| `text=True` sem `encoding` no Windows | LM-014 | ✔ tratado | bytes e `encoding="utf-8"` em todo subprocesso |
| `["bash", …]` cai no WSL no Windows | LM-029 | ✔ tratado | o bash vem de `tests/apoio.py`, como na s1 |
| caso do histórico que não calibra | LM-040 | ✔ tratado | todo defeito tem teste; os limites da regra foram fechados antes da medida |
| suíte na cópia do `git archive` não vê o que fica fora do pacote | LM-050 | ✔ tratado | o teste que lê os 40 casos só roda no checkout |
| `unittest` sem teste que case sai 0 no Python 3.9 | LM-058 | ✔ tratado | Decision 2: a prova lê o `Ran 1 test`, nunca só o exit |
| número com 11 dígitos seguidos é barrado no pacote | LM-012 | ✔ tratado | `sdd/evals/` fica fora do pacote; nos testes, nenhum número longo |
| sabotagem desfeita com `git checkout` apaga conserto | LM-009 | ✔ tratado | as sabotagens rodam em cópia, pelo `sabotagem.sh` |
| `usage` somado linha a linha | LM-036 | N.A. | cada resposta tem um `usage` só, como na s1 |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira é montada na hora do teste |
| conteúdo versionado lido em modo texto troca o fim de linha | LM-064 | ✔ tratado | patch e diff em bytes |
| revisor barato aprova com 0 achados | LM-066 | ✔ tratado | 0 achados não pontua; menos da metade dos graves elimina |

Varredura rodada em 2026-12-30 pelos termos da s1 e por unittest, discover, patch, McNemar, sha256, folha, placar, custo, git show e checkout.

---

## Contrato de aceite

N.A. (1 camada: só ferramenta de linha de comando)

---

## Agent Assignment Rationale

Os patches plantados e os textos do gabarito podem ser montados por um agente à parte, que não escreve o programa; a prova de cada um é do
`casos --provar`.

---

## Code Patterns

candidato a pattern: ferramenta do mantenedor em `scripts/`, o mesmo da s1. O programa segue o próprio `scripts/prova_revisor.py:1`.

### Pattern 1: Diferença comprovada, só com inteiros

```python
def comprovada(b, c):
    """McNemar exato bilateral com p < 0,05: 2 × P(X ≤ min(b, c)) × 20 < 1, com X ~ Binomial(b + c, 1/2)."""
    n, k = b + c, min(b, c)
    return 2 * sum(math.comb(n, i) for i in range(k + 1)) * 20 < 2 ** n
```

### Pattern 2: O que `contar` entrega e `recomendar` recebe

```python
{"modelo": "openrouter:x/y", "assinatura": False, "falhas": 0, "passadas": 120,
 "graves": (14, 15), "outros": (6, 6),            # (mínimo, máximo) de defeitos achados
 "custo": (Decimal("2.31"), Decimal("2.36"))}     # (mínimo, máximo)
```

---

## Data Flow

```text
1. casos --provar: 40 casos, nome exato do teste, no máximo 3 por arquivo
   ▼
2. rodar: estimativa e teto por modelo; com o OK, 360 chamadas
   ▼
3. corrigir --partes N: N folhas às cegas e uma chave
   ▼
4. um leitor por parte responde, com motivo
   ▼
5. placar: confere as partes, conta, aplica a regra e grava placar.md; a cópia do placar entra no repositório
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| OpenRouter | adaptador atual (`sdd/bin/adapters/openrouter.sh`) | `OPENROUTER_API_KEY` só no ambiente |

---

## Interfaces entre camadas

N.A. — uma camada: ferramenta de linha de comando.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-002 a AT-009 pela linha de comando, num repositório de mentira com 40 casos pequenos e respostas gravadas à mão | `tests/test_f106_s2_recomendacao.py` | unittest | todos os cenários da regra, com os de fronteira |
| Função | `recomendar` contra uma conta feita à força por enumeração, em sorteios com semente fixa | `tests/test_f106_s2_recomendacao.py` | unittest | AT-003 e AT-005 |
| Não regressão | os ATs da s1 | `tests/test_f106_prova_revisor.py` | unittest | AT-010 |
| Prova real | 40 casos do histórico | `cases.jsonl` | `casos --provar` no Verify Gate | AT-001 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-002` | `scripts/prova_revisor.py` | `"*." + p["teste"]` | `p["teste"]` | um teste vizinho dá a prova |
| `AT-003` | `scripts/prova_revisor.py` | `MARGEM = 3` | `MARGEM = 4` | o modelo com 4 a menos é recomendado |
| `AT-004` | `scripts/prova_revisor.py` | `* 20 < 2 ** n` | `* 10 < 2 ** n` | diferença de sorte sai como comprovada |
| `AT-005` | `scripts/prova_revisor.py` | `"leitura" if muda(cantos[:1])` | `"leitura" if False` | recomenda apesar da dúvida que decide |
| `AT-007` | `scripts/prova_revisor.py` | `if set(dito_parte) != set(itens_parte):` | `if False:` | parte trocada passa |
| `AT-008` | `scripts/prova_revisor.py` | `tetos.get(mid, geral)` | `geral` | o teto do modelo é ignorado |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| caso inválido, nome de teste ambíguo, arquivo em mais de 3 casos | exit 2, id e motivo; nenhum modelo é chamado | No |
| teto de modelo fora da medida, repetido ou inválido | exit 64, antes da estimativa | No |
| parte ausente, trocada ou sem leitor | exit 64 com o nome do arquivo; nenhum placar é gravado | No |
| medida ou leitura incompleta | exit 3, placar parcial, sem recomendação | Na retomada |
| nenhuma recomendação possível, com tudo completo | exit 0: é um resultado válido, com o motivo | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `--teto` | decimal ou `<modelo>=<decimal>`, repetível | `10` | US$ por modelo nesta medida |
| `--partes` | int | `1` | em quantas folhas dividir a leitura |

---

## Segurança

1. **Onde mora cada segredo:** como na s1: `OPENROUTER_API_KEY` só no ambiente; um teste procura a chave também nas folhas em partes.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** a da revisão adversarial, com teto por modelo (S07); o leitor da folha abre só a parte
   dele (S20), e o texto dos modelos chega a ele em citação, avisado como dado (S18).
4. **Cabeçalhos e CORS do host:** N.A. — sem página.
5. **Itens aplicados no Define:** nenhum novo.

---

## Desempenho

- N.A. — sem banco de dados.

---

## Observability

N.A. — o andamento sai no terminal e em `medida.json`; ninguém acompanha métrica.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-30 | design-agent | Initial version |
| 1.1 | 2026-12-30 | design-agent | Revisão externa D1, R1: o custo só impede quando falta custo informado; empate de custo conhecido segue o desempate. Decision 5: conjunto menor mantém a frase da s1 |
| 1.2 | 2026-12-30 | design-agent | Revisão externa D2, R1: a dúvida de custo é testada refazendo a conta nos extremos, com o desempate, no lugar de uma comparação à parte |
| 1.3 | 2026-12-30 | design-agent | Revisão externa D3, R1: sai o limite de combinações, que podia calar uma recomendação que não mudava |
| 1.4 | 2026-12-30 | design-agent | Revisão do código, rodada 1: a folha leva um código que a liga à leitura (Decision 6) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_EVAL_REVIEW_s2.md`
