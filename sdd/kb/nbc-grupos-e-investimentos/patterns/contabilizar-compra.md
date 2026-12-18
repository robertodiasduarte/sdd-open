# Contabilizar a compra de uma empresa

> **Resolve:** sair do contrato de compra e chegar ao ágio, ao investimento e à nota.
> **Fonte:** NBCTG15R4, ITG09R2 e NBCTG36R3; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2025-01-01

## Quando usar

- Compra que dá o controle de um negócio, à vista, a prazo, com ações ou em etapas.

## Quando NÃO usar

- Compra de coligada: veja [aplicar a equivalência](aplicar-equivalencia.md).
- Compra de mais cotas de quem já é controlada (`TG36-23-COMPRA-DE-MINORITARIO`).
- Reorganização entre empresas do mesmo dono (`ITG09-77-CONTROLE-COMUM`).
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Confirme que é um negócio (`TG15-3-E-NEGOCIO`). Se quiser, use o teste simples (`TG15-B7B-CONCENTRACAO`).
2. Defina o adquirente e a data do controle (`TG15-5-AQUISICAO`).
3. Some o preço a valor justo, com a parcela variável (`TG15-37-PRECO`).
4. Separe o que não é preço e lance os honorários como despesa (`TG15-53-CUSTOS-DA-COMPRA`).
5. Se já havia participação, meça-a a valor justo (`TG15-42-EM-ETAPAS`).
6. Liste ativos e passivos, com os que não estavam no balanço (`TG15-10-O-QUE-RECONHECER`, `TG15-23-CONTINGENTE`).
7. Meça a valor justo e calcule o tributo diferido (`TG15-18-VALOR-JUSTO`).
8. Escolha como medir os não controladores (`TG15-19-NAO-CONTROLADORES`).
9. Calcule o ágio (`TG15-32-AGIO`). Se der negativo, revise (`TG15-34-COMPRA-VANTAJOSA`).
10. No individual, separe as três partes (`ITG09-23-TRES-PARTES`).
11. Se faltar informação, marque os valores como provisórios (`TG15-45-UM-ANO`).
12. Depois, acompanhe a parcela variável (`TG15-58-PRECO-VARIAVEL`).
13. Monte a nota (`TG15-59-NOTA`).

## Exemplo

Números fictícios. A Alfa compra 80% da Beta por R$ 2.000.000. A alíquota usada no diferido é 34%.

| Item | R$ |
|---|---|
| Patrimônio contábil da Beta | 1.500.000 |
| Imóvel: valor justo acima do contábil | 300.000 |
| Marca que não estava no balanço | 200.000 |
| Tributo diferido (34% de 500.000) | (170.000) |
| **Ativos líquidos a valor justo** | **1.830.000** |

Não controladores pela proporção: 20% de R$ 1.830.000 = R$ 366.000.

Ágio: 2.000.000 + 366.000 − 1.830.000 = **R$ 536.000**.

No individual da Alfa:

| Parte do investimento | R$ |
|---|---|
| 80% do patrimônio contábil | 1.200.000 |
| 80% da mais-valia líquida (330.000) | 264.000 |
| Ágio | 536.000 |
| **Total** | **2.000.000** |

## Como saber que deu certo

As três partes somam o preço pago mais o valor justo da participação antiga. Cada intangível tem um motivo escrito para estar, ou não estar, na lista.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Tudo virou ágio | intangíveis não procurados | refazer o passo 6 |
| Mais-valia sem tributo diferido | passo esquecido | refazer o passo 7 |
| Honorários no investimento | regra antiga | levar à despesa |
| Ágio mudou no segundo ano | ajuste fora do prazo ou por fato novo | rever os passos 11 e 12 |

## Relacionados

- [ágio e mais-valia](../concepts/agio-e-mais-valia.md)
- [medir valor justo](../../nbc-instrumentos-financeiros/patterns/medir-valor-justo.md)
