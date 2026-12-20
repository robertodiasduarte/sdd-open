# Transição 2026–2033 e além

> **O que é:** o calendário em que CBS e IBS entram e PIS, Cofins, IPI, ICMS e ISS saem, com as alíquotas de cada fase e os marcos que passam de 2033.
> **Fonte:** ADCT arts. 124 a 135 (CF compilada, com a EC 143/2026); LC 214 arts. 342 a 372, 378 a 384, 454, 501, 508, 542 a 544; Regulamentos da CBS (arts. 582 a 613) e do IBS (arts. 465, 466, 596 a 598) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** 2026-01-01 a 2033-12-31, com marcos até 2077; cada valor tem a sua regra datada em `rules/`.

## Por que isto existe

Trocar cinco tributos por três de uma vez mexeria na arrecadação de todos os entes e no preço de tudo. A transição testa o sistema com alíquota baixa, troca primeiro os tributos federais e depois, em quatro degraus, os estaduais e municipais.

## Como funciona

| Fase | O que acontece | Regras |
|---|---|---|
| 2026 — ano-teste | CBS 0,9% e IBS 0,1% (só estadual). Quem cumpre as obrigações acessórias fica dispensado de recolher, mas paga PIS e Cofins por inteiro. Não se aplica ao Simples | [TRANS-CBS-2026](../rules/TRANS-CBS-2026.md), [TRANS-IBS-2026](../rules/TRANS-IBS-2026.md), [TRANS-DISPENSA-2026](../rules/TRANS-DISPENSA-2026.md), [TRANS-SIMPLES-FORA-2026](../rules/TRANS-SIMPLES-FORA-2026.md) |
| 2027–2028 | CBS cobrada (alíquota fixada menos 0,1 ponto percentual); PIS e Cofins extintos; IPI a zero, salvo ZFM e bens do IS; IBS 0,05% estadual mais 0,05% municipal | [TRANS-CBS-2027](../rules/TRANS-CBS-2027.md), [TRANS-CBS-REF-2027](../rules/TRANS-CBS-REF-2027.md), [RECOLHIMENTO-TRANSITORIO-2027](../rules/RECOLHIMENTO-TRANSITORIO-2027.md), [TRANS-PISCOFINS-EXT-2027](../rules/TRANS-PISCOFINS-EXT-2027.md), [TRANS-IPI-ZERO-2027](../rules/TRANS-IPI-ZERO-2027.md), [TRANS-IBS-2027](../rules/TRANS-IBS-2027.md) |
| IS | Começa quando produzirem efeito as alíquotas da lei ordinária (EC 143); a Lei 15.588/2026 dá efeito em 02/02/2027 | [IS-INICIO-EFEITO-ALIQUOTAS](../rules/IS-INICIO-EFEITO-ALIQUOTAS.md), [IS-ALIQ-2027-LEI15588](../rules/IS-ALIQ-2027-LEI15588.md) |
| 2029–2032 | ICMS e ISS em 9/10, 8/10, 7/10 e 6/10 das alíquotas de 31/12/2028, benefícios na mesma proporção; IBS pela referência do Senado | [TRANS-ICMS-ISS-2029](../rules/TRANS-ICMS-ISS-2029.md) a [TRANS-ICMS-ISS-2032](../rules/TRANS-ICMS-ISS-2032.md) |
| 2033 | ICMS e ISS extintos; IBS e CBS integrais | [TRANS-ICMS-ISS-EXT-2033](../rules/TRANS-ICMS-ISS-EXT-2033.md) |

**Alíquotas de referência.** O Senado fixa, por resolução, a referência da CBS para cada ano de 2027 a 2033 e as do IBS estadual e municipal de 2029 a 2033 (LC 214, art. 349). O ciclo: propostas ao TCU até 31/07, cálculo do TCU até 15/09, fixação pelo Senado até 31/10 do ano anterior; em 2026 esses prazos foram prorrogados em 45 dias (art. 353, § 2º). Se a fixação passar de 22/12, vale o número do TCU até a do Senado vigorar (art. 349, § 2º). Para 2027, a Resolução do Senado 61/2026 fixa a referência da CBS em **10,5%**, e o redutor das compras públicas em 39,7%. A CBS cobrada fica em 10,4% (menos 0,1 ponto percentual). O texto foi lido em cópia do DOU, por isso o status é **premissa**.

**Recolhimento em 2027 (Ato Conjunto 15).** Para os períodos de janeiro a outubro de 2027 os vencimentos são transitórios: IBS de janeiro a março até o fim de abril; depois, o último dia útil ou o dia 15 do segundo mês seguinte. No mês seguinte ao período, paga-se um saldo estimado — ver [apuracao-assistida-e-rad.md](apuracao-assistida-e-rad.md).

**Créditos de PIS e Cofins contra a CBS.** A LC 239/2026 exclui essa compensação da redução de compensações que ela autoriza. O pedido de uso desses créditos (IN RFB 2.355/2026) só foi visto em fonte secundária e não está conferido.

**Travas de carga.** Se a receita da União com CBS e IS em 2027–2028 passar do Teto de Referência da União, a referência da CBS cai a partir de 2030 (art. 368). Se a receita total de 2029–2033 passar do Teto de Referência Total, as referências caem em 2035 (art. 369). Em 2031, se a soma das referências estimada para 2033 passar de 26,5%, o Executivo envia projeto de lei complementar para reduzi-la (art. 475, §§ 9º a 11).

**Marcos que passam de 2033.** Crédito presumido de CBS sobre o estoque em 01/01/2027, apurado até 30/06/2027 (art. 381). Créditos de PIS e Cofins continuam válidos depois da extinção (arts. 378 a 383). Saldos credores de ICMS em 31/12/2032: pedido de homologação em até 5 anos a partir de 2033 e compensação com o IBS em até 240 parcelas (LC 227, arts. 132 a 139). Distribuição do IBS pela receita histórica até 2077 (ADCT art. 131).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| 2026: CBS 0,9% e IBS 0,1% estadual | "0,1% de cada", como dizia a base de setembro |
| Valor recolhido em 2026 compensa PIS **e** Cofins | Compensa só a Cofins |
| 2027–2028: CBS = fixada menos 0,1 ponto percentual (10,4% em 2027, premissa) | "CBS plena" já em 2027 |
| ICMS e ISS caem sobre as alíquotas de 31/12/2028 | 10% a menos sobre o ano anterior, ano a ano |
| IBS existe desde 2026 | IBS só em 2033 |
| IS começa com o efeito das alíquotas (EC 143) | IS em 01/01/2027 |

## Quando isto importa na prática

Toda resposta com número precisa da data do fato gerador: a mesma pergunta ("qual a alíquota da CBS?") tem respostas diferentes em 2026, 2027 e 2033. Use o [RULE_MAP.md](../RULE_MAP.md) pela coluna Vigência e a receita [conferir-vigencia-da-regra.md](../patterns/conferir-vigencia-da-regra.md).

## Relacionados

- [arcabouco-constitucional-ec132.md](arcabouco-constitucional-ec132.md)
- [imposto-seletivo.md](imposto-seletivo.md)
