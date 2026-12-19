# Contabilizar convênio, doação com finalidade, voluntário e gratuidade

> **Resolve:** registrar recursos com restrição do recebimento até a prestação de contas, e o que a entidade recebe ou dá sem dinheiro.
> **Fonte:** ITG2002R1, itens 9 a 19; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades sem finalidade de lucros; exercícios iniciados a partir de 2012-01-01, com as mudanças de 2015 e de 2024

## Quando usar

- Ao receber recurso de convênio, termo de fomento, edital ou doação com destino definido.
- No fechamento mensal de entidade com voluntários ou gratuidades.

## Quando NÃO usar

- Doação livre: é receita direta (ITG2002-8-COMPETENCIA).
- Dotação inicial de fundação: vai ao patrimônio social (ITG2002-18-DOTACAO-INICIAL).
- Empresa com fins lucrativos que recebe subvenção: use a base de [receitas e passivos](../../nbc-receitas-e-passivos/index.md).

## Passo a passo

1. Leia o termo: objeto, prazo, quem fica com o rendimento da aplicação e o que se devolve.
2. Abra conta bancária e contas contábeis próprias, separadas por atividade (`ITG2002-12-RECURSO-VINCULADO`, `ITG2002-10-SEGREGAR-ATIVIDADE`).
3. Ao receber, débito no banco do projeto e crédito no passivo "Recursos de convênios em execução" (`ITG2002-11-PASSIVO-ATE-CUMPRIR`).
4. Se o termo diz que o rendimento pertence ao projeto, ele também vai ao passivo.
5. Ao gastar no objeto, registre a despesa do programa. No mesmo valor, baixe o passivo contra a receita "com restrição" (`ITG2002-9-SUBVENCAO`).
6. Se comprou bem com o recurso, a receita acompanha a depreciação.
7. Sobra a devolver fica no passivo até ser paga.
8. No fim do mês, confira: saldo do passivo igual ao saldo do banco do projeto, salvo despesas a pagar.

### Voluntário e gratuidade

9. Calcule o voluntário: horas × valor de mercado da função. Registre receita e despesa iguais (`ITG2002-19-VOLUNTARIO`).
10. Calcule a gratuidade pelo preço praticado (`ITG2002-16-GRATUIDADE-VALOR`) e lance em conta própria (`ITG2002-13-GRATUIDADE-SEGREGADA`).

## Exemplo

Números fictícios. A Associação Beta recebe R$ 120.000 de um convênio para um projeto de 12 meses. O termo diz que o rendimento fica no projeto. No ano, a aplicação rende R$ 1.800 e o projeto gasta R$ 90.000.

| Movimento | Banco do projeto | Passivo do convênio | Receita com restrição | Despesa do programa |
|---|---|---|---|---|
| Recebimento | 120.000 | 120.000 | — | — |
| Rendimento | 1.800 | 1.800 | — | — |
| Gastos | (90.000) | (90.000) | 90.000 | 90.000 |
| **Saldo** | **31.800** | **31.800** | **90.000** | **90.000** |

O projeto não gera superávit. O passivo mostra o que ainda deve ser aplicado.

Três voluntários trabalham 20 horas por mês cada, durante 12 meses. O valor de mercado é R$ 50 por hora. O registro é de 3 × 20 × 12 × 50 = R$ 36.000, em receita e em despesa.

## Como saber que deu certo

- Passivo do convênio igual ao banco do projeto.
- Receita com restrição igual à despesa do programa no ano.
- Voluntário: receita igual à despesa, com memória de cálculo guardada.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Superávit alto no ano do repasse | recurso lançado como receita ao receber | levar ao passivo (passo 3) |
| Déficit no fim do convênio | receita não baixada junto com o gasto | refazer o passo 5 |
| Passivo maior que o banco | rendimento ou devolução esquecida | conferir passo 4 e passo 7 |
| Imunidade lançada como receita | confusão com subvenção | estornar (`ITG2002-9B-IMUNIDADE`) |

## Relacionados

- [recursos com e sem restrição](../concepts/recursos-com-e-sem-restricao.md)
- [gratuidade, voluntário e renúncia](../concepts/gratuidade-voluntario-e-renuncia.md)
