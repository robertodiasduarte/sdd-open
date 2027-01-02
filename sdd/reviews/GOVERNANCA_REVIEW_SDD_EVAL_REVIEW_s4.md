# GOVERNANÇA: SDD_EVAL_REVIEW_s4

CONTAMINAÇÃO: sim — o ambiente que abriu este agente copiou, junto dos 5 campos, o pedido inicial do mantenedor, três respostas dele na conversa do Define (para quem é, roteiro curto, o que fazer com a recomendação), a memória do projeto e o estado do git; a revisão foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_EVAL_REVIEW_s4 | 2027-01-02 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f106-sdd-eval-review/sdd/features/DEFINE_SDD_EVAL_REVIEW_s4.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = outro prazo, enquanto o repositório existir.

**Gatilhos encontrados:** dinheiro, no sentido de gasto com chamada paga (Problem, linha 23; Goals, linha 41; AT-004; Constraints, linha 151) · saldo, o crédito disponível para a medida (AT-006) · preço, a linha de `sdd/review/precos.tsv` que a recomendação leva aos alunos (AT-007). Sem lançamento contábil, nota fiscal, tributo, folha de pagamento nem dado pessoal.

**Cobertura:** 20 itens: 2 já cobertos · 0 lacunas · 14 N.A. · 4 na 2ª camada

## Lacunas

Nenhuma. Os itens do mínimo inegociável que se aplicam a esta feature (G09 e G10) já estão exigidos, com teste, pelos ATs da s1, da s2 e da s3 que o AT-010 mantém.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G09 — Aritmética exata | AT-010: continuam valendo o AT-011 da s1 (recusa teto ou custo inválido, soma e compara com o teto em decimal exato, e custo maior que zero nunca aparece como zero) e o AT-009 da s2 (custo comparado em decimal exato, sem arredondar). O `cmd` do Verify Gate roda os testes dessas fatias, e esta não cria conta nova de dinheiro no programa. |
| G10 — Importação idempotente | Pelo sentido (repetir a execução não duplica cobrança nem resposta). AT-010: o AT-005 da s1 e o AT-003 da s3 continuam valendo, e a retomada não repete chamada respondida. AT-001: depois da troca de modelo, as respostas que já vieram ficam guardadas, e a retomada não começa outra chamada daquele nome. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Não há lançamento contábil: o que se grava é resposta de modelo e medida de custo. |
| G02 — Partidas dobradas no banco | Não há débito nem crédito, nem banco de dados (linha 113). |
| G03 — Fechamento de período | Não há competência nem período contábil. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil. Nenhum comando do programa grava configuração nem tabela (AT-010), e cada troca pede um OK (AT-007, AT-008). |
| G05 — Log forense de segurança | Sem login, sem dado sensível para ler ou exportar e sem certificado digital (linha 109). |
| G06 — Prova de que o log não foi editado | Não há trilha de auditoria contábil para proteger. |
| G07 — Segregação de funções | Não há lançamento a aprovar. A independência entre revisor e auditor, que é outro assunto, está no AT-008. |
| G08 — Documento-fonte imutável | Não há lançamento ligado a documento de origem. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | Sem dado pessoal tratado e sem registro contábil sob guarda legal. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e nenhuma IA grava, classifica ou sugere lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G19 — Taxa de correção | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento, e não há período a fechar. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature. O AT-007 pede a linha de preço "numa forma que o `diagnosticar.sh` lê", mas não diz qual preço vai nela. Há duas tabelas com regras diferentes: a da medida (`sdd/evals/SDD_EVAL_REVIEW/precos.tsv`) usa o mais alto entre os provedores, e a dos alunos (`sdd/review/precos.tsv`) usa a lista pública. Para `qwen/qwen3.7-plus`, a entrada é 0.5 numa e 0.32 na outra, por milhão de tokens. Copiar de uma para a outra muda a estimativa que o aluno vê, e o teste do AT-007 passaria. Recomendado: o roteiro dizer de qual fonte sai o preço, em US$ por milhão de tokens, com a fonte e a data da conferência. Como provar: 1) siga o roteiro com uma recomendação de mentira; 2) a linha traz o valor da fonte que o roteiro manda usar, na unidade certa; 3) fonte e data estão preenchidas; 4) o diagnóstico mostra esse preço e essa data. |
| G12 — Conciliação com totais de controle | Não obrigatório nesta feature. Faltam dois pontos. (1) AT-002 e AT-003 mostram as respostas de cada modelo e as que não informaram o modelo, mas não pedem que a conta feche. Recomendado: respostas por modelo + sem modelo informado = total de respostas guardadas daquele nome, e o placar recusar a conta que não fecha. (2) O AT-006 pede o saldo antes do OK, sem dizer de onde ele vem. O `diagnosticar.sh --testar` lê o limite e o resto do limite da chave, e não o crédito da conta. Recomendado: o roteiro dizer qual número é o saldo, anotar o valor antes e depois da medida e comparar a diferença com o custo do placar, ou registrar por que não bate. |
| G15 — Backup com restauração testada | Não obrigatório nesta feature. O AT-006 exige a cópia das respostas pagas antes de qualquer troca, mas não pede testar a cópia. Recomendado: o roteiro rodar `placar` sobre a cópia e conferir que a recomendação é a mesma, como a linha 52 já faz com as medidas antigas. |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O AT-010 mantém a procura da chave de mentira na saída e nos arquivos gravados pelo programa (AT-003 da s3). O que é novo é o roteiro, com comandos que dependem da chave, e nenhum AT confere isso nele. Recomendado: o teste do AT-006 conferir que nenhum comando do roteiro imprime a chave, grava a chave em arquivo ou a passa como argumento. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: sem lacuna a aceitar |

## Aplicado no DEFINE

Nenhuma lacuna a aplicar. As 4 recomendações da 2ª camada entraram no texto: G11 no AT-007, G12 no AT-003 e no AT-006, G15 e G16 no AT-006.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
