# Encerrar IRPJ e CSLL, corrente e diferido

> **Resolve:** calcular, apresentar e explicar o tributo sobre o lucro.
> **Fonte:** NBCTG32R4, REVNBC13, REVNBC22, REVNBC31 e ITG22; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2023-01-01

## Quando usar

- Fechamento, depois de prontos os demais ajustes.

## Quando NÃO usar

- Para apurar o tributo a recolher: esta base não trata de lei fiscal.
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Receba a apuração fiscal e registre o corrente (`TG32-12-CORRENTE`).
2. Liste as posições fiscais incertas e avalie cada uma (`ITG22-9-INCERTEZA`, `ITG22-13-REAVALIAR`).
3. Monte o quadro: valor contábil, base fiscal e diferença, conta por conta. Inclua provisões, arrendamentos e imobilizado.
4. Calcule os passivos diferidos (`TG32-15-PASSIVO-DIFERIDO`, `TG32-22A-ARRENDAMENTO`).
5. Teste os ativos diferidos com projeção de lucro (`TG32-24-ATIVO-DIFERIDO`).
6. Aplique a alíquota esperada, sem desconto (`TG32-47-ALIQUOTA`, `TG12-11-FORA`).
7. Veja o que pode ser compensado no balanço (`TG32-74-COMPENSAR`).
8. Se o grupo é multinacional, verifique o Pilar Dois (`TG32-88A-PILAR-DOIS`).
9. Concilie a alíquota efetiva e escreva a nota (`TG32-81-NOTA`). Para 2027, veja `TG32-77-DRE-2027`.

## Como saber que deu certo

A conciliação da alíquota fecha sem linha "outros" relevante, e o movimento do diferido bate com o resultado e com outros resultados abrangentes.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Ativo diferido cresce com prejuízo todo ano | sem evidência de lucro futuro | refazer o passo 5 |
| Alíquota efetiva sem explicação | diferença permanente não listada | refazer o passo 3 |
| Arrendamento sem diferido | exceção antiga ainda em uso | refazer o passo 4 |

## Relacionados

- [tributo diferido sem mistério](../concepts/tributo-diferido.md)
