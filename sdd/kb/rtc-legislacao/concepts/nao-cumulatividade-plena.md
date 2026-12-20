# Não cumulatividade plena: o crédito de CBS e IBS

> **O que é:** o direito de abater do débito de CBS e IBS o que foi cobrado nas aquisições, com exceção só do uso ou consumo pessoal — condicionado, em regra, à extinção do débito do fornecedor.
> **Fonte:** CF art. 156-A, § 1º, VIII, e § 5º, II; LC 214 arts. 27, 39, 47 a 57; Regulamentos da CBS e do IBS (arts. 26, 39, 47, 63, com redação de 02/12/2026) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** desde 2026-01-01; mudanças do Decreto 13.194 e da Resolução CGIBS 23 desde 2026-12-02.

## Por que isto existe

O ICMS e o PIS/Cofins têm crédito restrito (o "crédito físico", as listas de insumo), e a disputa sobre o que dá crédito é a maior fonte de litígio dos tributos atuais. O IVA dual troca a lista do que dá crédito pela lista do que **não** dá: tudo gera crédito, salvo o uso ou consumo pessoal.

## Como funciona

**A regra-mestra (LC 214, art. 47).** O contribuinte do regime regular apropria crédito quando o débito da operação em que foi adquirente é **extinto** por uma das modalidades do art. 27: compensação, pagamento, split payment, recolhimento pelo adquirente ou pagamento pelo responsável. O valor do crédito é o destacado no documento fiscal eletrônico idôneo e efetivamente extinto (§§ 1º e 2º). Regra datada: [CRED-EXTINCAO-DEBITO](../rules/CRED-EXTINCAO-DEBITO.md).

**A ponte enquanto o split não chega (art. 48).** Se não estiver implementado nem o split payment nem o recolhimento pelo adquirente, fica dispensado o requisito de extinção, desde que o destaque esteja correto. Esse artigo não aparece reproduzido nos regulamentos — ver Conflitos no index.

**O que não dá crédito.**
- Uso ou consumo pessoal (art. 57): joias, obras de arte, bebidas alcoólicas, tabaco, armas, bens recreativos e estéticos e, desde a LC 227, a manutenção deles; bens dados de graça ou abaixo do mercado a sócios, empregados e parentes. Fica fora da vedação o que é usado preponderantemente na atividade: uniforme, EPI, refeição no estabelecimento, plano de saúde por acordo coletivo, vale-transporte e vale-alimentação (§ 3º).
- Aquisição imune, isenta, com alíquota zero, diferimento ou suspensão (art. 49) — mas o fornecedor que vende com alíquota zero mantém os créditos anteriores (art. 52).
- Compra de fornecedor do Simples: o crédito é o valor recolhido no DAS, não a alíquota cheia ([SIMPLES-CREDITO-ADQUIRENTE](../rules/SIMPLES-CREDITO-ADQUIRENTE.md)).
- Split payment simplificado: não gera crédito ao adquirente (art. 33, § 7º, II).

**Estorno.** O crédito é estornado se o bem perecer, deteriorar ou for roubado, furtado ou extraviado; no ativo imobilizado, proporcionalmente à vida útil (art. 47, §§ 6º e 7º).

**Uso do crédito e ressarcimento.** Pela ordem: débitos vencidos, débitos do período, períodos seguintes ou ressarcimento (art. 53), sem correção monetária. O direito caduca em 5 anos (art. 54). O fisco analisa o ressarcimento em até 30 dias (programa de conformidade), 60 dias (ativo imobilizado ou pedido até 150% da média) ou 180 dias nos demais casos; sem resposta, paga em 15 dias (art. 39). Os regulamentos acrescentam o prazo para pedir: até o último dia útil do mês seguinte ao do saldo (art. 39 dos dois regulamentos).

**O que mudou em 02/12/2026 (Decreto 13.194 e Resolução CGIBS 23).** A ordem de extinção dos débitos passou a seguir a recepção do documento pelo sistema, e não a autorização; débitos que vencem antes são extintos antes; no split e no RAD, o crédito é o valor integral recolhido ([EXT-DEBITOS-RECEPCAO-DFE](../rules/EXT-DEBITOS-RECEPCAO-DFE.md)). No uso pessoal, veículo, informática e telefone de empregado deixam de exigir uso "estritamente" vinculado às funções (art. 63, § 2º, II e III).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| Uso e consumo da empresa dá crédito; só o uso **pessoal** é vedado | "Uso e consumo não dá crédito", como no ICMS |
| Crédito nasce da extinção do débito do fornecedor | Crédito pelo simples destaque na nota (salvo a ponte do art. 48) |
| Crédito de compra do Simples = o que o fornecedor pagou no DAS | Crédito pela alíquota cheia |
| Créditos sem correção monetária, válidos por 5 anos | Créditos corrigidos pela Selic enquanto parados |

## Quando isto importa na prática

Na escolha de fornecedor (Simples ou regime regular), na decisão de usar o RAD para garantir o crédito, e na gestão de caixa: crédito só vira dinheiro depois de o débito do fornecedor estar extinto e, no ressarcimento, depois do prazo de análise.

## Relacionados

- [split-payment.md](split-payment.md) — modalidades de extinção na liquidação
- [apuracao-assistida-e-rad.md](apuracao-assistida-e-rad.md) — como a Receita mostra crédito apropriado e não apropriado
- [patterns/orientar-simples-nacional-regime-regular.md](../patterns/orientar-simples-nacional-regime-regular.md)
