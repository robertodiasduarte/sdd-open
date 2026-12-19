# Encerrar imobilizado e intangível

> **Resolve:** revisar adições, baixas, vida útil e notas no fechamento.
> **Fonte:** NBCTG27R4, NBCTG04R4, NBCTG20R2, NBCTG28R4 e NBCTG31R4; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2022-01-01

## Quando usar

- Fechamento anual, ou revisão de um controle patrimonial herdado.

## Quando NÃO usar

- Contratos de aluguel: veja [contabilizar arrendamento](contabilizar-arrendamento.md).
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Concilie o controle por bem com a contabilidade, por classe.
2. Revise as adições: manutenção vai para despesa (`TG27-12-MANUTENCAO`), e o custo segue `TG27-16-CUSTO`. Compra parcelada entra pelo preço à vista (`TG27-23-A-PRAZO`), e terreno e partes relevantes ficam separados (`TG27-43-COMPONENTES`).
3. Em obra longa com empréstimo, calcule os juros do ativo (`TG20-8-JUROS`, `TG20-17-INICIO-E-FIM`).
4. Revise obras em andamento: o que está pronto já se deprecia (`TG27-55-DEPRECIACAO`).
5. Em projeto de software, separe pesquisa e desenvolvimento e confira os seis pontos (`TG04-54-PESQUISA`, `TG04-57-DESENVOLVIMENTO`). Treinamento e pré-operacional são despesa (`TG04-69-DESPESAS`).
6. Revise vida útil, valor residual e método, com registro da análise (`TG27-51-VIDA-UTIL`, `TG04-88-VIDA-UTIL`).
7. Procure baixas não lançadas: vendidos, sucateados e partes substituídas (`TG27-67-BAIXA`).
8. Separe imóvel de renda (`TG28-8-CLASSIFICAR`) e bens à venda (`TG31-7-CLASSIFICAR`, `TG31-15-MENSURAR`). Transferência exige mudança de uso (`TG28-57-TRANSFERENCIA`).
9. Analise indícios de perda: siga [testar a perda de valor](testar-perda-de-valor.md).
10. Monte as notas (`TG27-73-NOTA`, `TG04-118-NOTA`).

## Como saber que deu certo

Cada classe concilia saldo inicial, adições, baixas, depreciação e saldo final, e há documento que sustente a vida útil.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Muitos bens zerados ainda em uso | taxa fiscal usada como vida útil | rever a vida útil; avaliar se houve erro em anos anteriores |
| Obra em andamento antiga | bem pronto sem transferência | transferir e depreciar; avaliar erro |
| Marca própria no ativo | laudo usado como base | baixar (`TG04-63-MARCA-INTERNA`) |
| Imóvel com valor de laudo | reavaliação não permitida | voltar ao custo (`TG27-29-SEM-REAVALIACAO`) |

## Relacionados

- [o que entra no custo](../concepts/o-que-entra-no-custo.md)
- [onde classificar o bem](../concepts/classificar-o-ativo.md)
