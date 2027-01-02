# GOVERNANÇA: SDD_EVAL_REVIEW

CONTAMINAÇÃO: sim — o ambiente que abriu este agente copiou, junto dos 5 campos, respostas curtas do mantenedor na conversa do Define (piloto de 12 casos, leitura dos duvidosos, só local, frequência e tempo) e a memória do projeto; a revisão foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_EVAL_REVIEW | 2026-12-29 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f106-sdd-eval-review/sdd/features/DEFINE_SDD_EVAL_REVIEW.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = outro prazo, enquanto o repositório existir.

**Gatilhos encontrados:** dinheiro, no sentido de gasto em dólar com teto (AT-004; Success Criteria, linha 55; Constraints, linha 141) · cobrança, "chamada cobrada sem custo informado" (AT-004) · valor, custo gravado por resposta e mostrado no placar (AT-003, AT-008, AT-009). Sem lançamento contábil, nota fiscal, tributo, folha nem dado pessoal.

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 14 N.A. · 4 na 2ª camada

## Lacunas

### G09 — Aritmética exata · severidade alta

**O que muda no app:** o custo de cada chamada, a soma do gasto e a comparação com o teto são feitos em decimal exato, e o arredondamento só acontece ao mostrar, por uma regra escrita.

**Por quê:** o DEFINE põe um teto em dólar (AT-004) e mostra o custo por modelo (AT-008), mas não diz com que tipo de número a conta é feita nem como arredonda. O custo chega como número em JSON, que o Python lê, por padrão, em ponto flutuante. Nesse tipo, 0,10 + 0,20 dá um pouco mais que 0,30: com teto de 0,30, o programa recusaria uma chamada que cabe. O erro em dinheiro é minúsculo no piloto; a severidade alta é a do catálogo. O que pesa aqui é que o teto é uma trava, e trava tem de dar a mesma resposta sempre; e que um custo pequeno arredondado cedo demais aparece como zero no placar, o que o AT-009 já proíbe para a assinatura. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** um custo, o custo máximo ou o teto não é um decimal válido, finito e não negativo, ou se a conta passaria por ponto flutuante, **then** the system **shall** recusar esse número na conta: teto inválido impede a medida antes da primeira chamada; custo inválido de uma chamada feita conta pelo custo máximo (AT-004); e soma, estimativa e comparação com o teto usam só decimal exato, sem arredondar os valores gravados. O arredondamento **shall** ocorrer só ao mostrar, em 4 casas, metade para cima, e um custo maior que zero **shall** nunca aparecer como zero.

**Como provar:** `prova_manual`, com o revisor de mentira do AT-003 (sem rede):

1. Rode `rodar` com teto de US$ 0,30, uma chamada já feita que custou 0,10 e custo máximo da próxima de 0,20. Esperado: a próxima chamada é feita, porque a soma dá exatamente 0,30 e não passa do teto.
2. Repita com custo máximo da próxima de 0,2001. Esperado: `rodar` para antes da chamada e diz quantas faltam.
3. Rode com teto `NaN`, `-1` e `abc`. Esperado: as três medidas são recusadas, com 0 chamadas.
4. Faça o revisor de mentira informar custo negativo. Esperado: a chamada conta pelo custo máximo.
5. Grave três custos de 0,00001 e rode `placar`. Esperado: o total sai maior que zero, e a soma dos valores gravados é exatamente 0,00003.

`prova_script`: não se adapta a esta feature. O script do catálogo para o G09 lê as colunas de um banco Postgres, e o DEFINE declara que não há banco de dados (linhas 103 e 158); num banco sem tabelas ele sai reprovado, então ligá-lo ao `cmd` travaria o gate sem provar nada. Como o Verify Gate é por comando, os 5 passos cabem num teste de `tests/test_f106_prova_revisor.py`. Se virar AT novo, o número dele precisa entrar também na lista `01 … 10` do `cmd`, que hoje só confere os ATs de 001 a 010.

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-29

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G10 — Importação idempotente | Pelo sentido (repetir a execução não duplica a cobrança nem a resposta): AT-005, a chamada já respondida não se repete na retomada; AT-003, uma vez por passada; Success Criteria, linha 51, "0 chamadas repetidas numa retomada". |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Não há lançamento contábil: o que se grava é resposta de modelo e medida de custo. |
| G02 — Partidas dobradas no banco | Não há débito nem crédito, nem banco de dados. |
| G03 — Fechamento de período | Não há competência nem período contábil. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil. |
| G05 — Log forense de segurança | Sem login, sem dado sensível para ler ou exportar e sem certificado digital: os casos vêm só do histórico público (linha 140). |
| G06 — Prova de que o log não foi editado | Não há trilha de auditoria contábil para proteger. |
| G07 — Segregação de funções | Não há lançamento a aprovar, e o DEFINE tem um usuário só, o mantenedor, que autoriza o próprio gasto (AT-004). |
| G08 — Documento-fonte imutável | Não há lançamento ligado a documento de origem. O material dos casos já é conferido por sha256 (AT-002). |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | Sem dado pessoal tratado e sem registro contábil sob guarda legal. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e os modelos medidos revisam código, não sugerem lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G19 — Taxa de correção | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento, e não há período a fechar. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature. Recomendado: gravar, com a medida, o preço por token e a data usados na estimativa e no custo máximo, para refazer a conta depois que o preço mudar. |
| G12 — Conciliação com totais de controle | Não obrigatório nesta feature. Recomendado: comparar a soma dos custos gravados com o consumo mostrado pelo provedor e anotar a diferença, sem ajustar em silêncio. |
| G15 — Backup com restauração testada | Não obrigatório nesta feature. As respostas pagas e a folha respondida ficam numa pasta que o git ignora (AT-010); perdê-la significa pagar e ler de novo. Recomendado: uma cópia da pasta e um `placar` rodado a partir dela. |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. A regra da chave está em Constraints (linha 142), mas nenhum AT a prova. Recomendado: um teste com chave de mentira que a procure nas respostas gravadas, na saída e nos argumentos, e não ache. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: a lacuna foi aplicada |

## Aplicado no DEFINE

- G09 → AT-011 (novo). Nenhum AT contradizia o requisito. Prova: os 5 passos, em `tests/test_f106_prova_revisor.py`.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
