# Testar a perda de valor

> **Resolve:** decidir se há perda, calcular, lançar e divulgar.
> **Fonte:** NBCTG01R4; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2018-01-01

## Quando usar

- Todo fim de período, para a análise de indícios. Todo ano, para ágio e intangível de vida indefinida ou não pronto.

## Quando NÃO usar

- Estoques, tributo diferido, ativos financeiros e imóvel a valor justo: têm regra própria.

## Passo a passo

1. Liste os indícios externos e internos e registre a conclusão (`TG01-9-INDICIO`).
2. Separe o que exige teste anual (`TG01-10-TESTE-ANUAL`).
3. Com indício, defina se o ativo gera caixa sozinho. Se não, monte a unidade geradora de caixa (`TG01-66-UGC`).
4. Estime o mais fácil: valor justo menos venda ou valor em uso. Se já supera o contábil, pare (`TG01-18-RECUPERAVEL`).
5. Se precisar do valor em uso, projete o caixa conforme `TG01-33-VALOR-EM-USO`.
6. Havendo perda, lance no resultado. Em unidade, siga a ordem (`TG01-104-ORDEM`).
7. Recalcule a depreciação futura sobre o novo valor (item 63).
8. Verifique se perdas antigas, menos as do ágio, podem ser revertidas (`TG01-117-REVERSAO`).
9. Escreva a nota (`TG01-130-NOTA`).

## Exemplo

Números fictícios. Unidade com ágio de R$ 100 mil, máquinas de R$ 300 mil e software de R$ 100 mil: total de R$ 500 mil. O recuperável é R$ 360 mil, e a perda, R$ 140 mil. Os primeiros R$ 100 mil zeram o ágio. Os R$ 40 mil restantes se dividem na proporção: R$ 30 mil nas máquinas e R$ 10 mil no software, respeitado o piso de cada ativo.

## Como saber que deu certo

Há registro da análise mesmo sem perda, e o valor de cada ativo não passa do recuperável.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Projeção sempre otimista | premissa sem histórico | comparar com o realizado |
| Perda some ao agrupar | unidade grande demais | usar o menor grupo com caixa independente |
| Taxa líquida de imposto com fluxo bruto | base misturada | usar taxa e fluxo antes dos impostos |

## Relacionados

- [três testes de perda](../concepts/tres-testes-de-perda.md)
