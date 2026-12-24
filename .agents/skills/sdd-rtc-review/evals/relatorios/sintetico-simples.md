# RTC_REVIEW: SINTETICO_SIMPLES

CONTAMINAÇÃO: sim — veio, junto com os 5 campos, um trecho da conversa da sessão que despachou (as perguntas P1 a P5 do contrato de aceite da F87 s2 e as respostas do aluno); não trata deste DEFINE, e a revisão foi feita pelos arquivos.

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_SIMPLES.md
**Escopo:** período de 2026-06-01 até 2026-12-31 · regimes simples · documentos nfe
**Data da revisão:** 2026-12-21
**Data-base:** 2026-12-19 · 2 dias
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-legislacao, rtc-documentos-fiscais.
**Cobertura:** 3 ATs · 1 correções · 0 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 2 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; as bases são suas, têm data-base e podem conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — fontes em conflito

- **Regras:** [TRANS-SIMPLES-FORA-2026](../kb/rtc-legislacao/rules/TRANS-SIMPLES-FORA-2026.md) · data-base 2026-12-19 · [DFE-OBRIG-SIMPLES-NACIONAL](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-SIMPLES-NACIONAL.md) · data-base 2026-12-19
- **O DEFINE diz:** "**When** o cliente optante do Simples Nacional emite uma NF-e de venda em 2026, the system **shall** destacar CBS de 0,9% e IBS de 0,1% sobre o valor da operação."
- **A regra diz:** As alíquotas de 0,9% e 0,1% de 2026 não se aplicam às operações dos optantes pelo Simples Nacional. Para o optante pelo Simples, a obrigatoriedade de informar IBS e CBS na NF-e só começa em 1º de março de 2027.
- **Leitura A — DFE-OBRIG-SIMPLES-NACIONAL:** pelo Ato Conjunto 7, o optante do Simples informa IBS e CBS a partir de 01/03/2027 na NF-e (e a partir de 01/01/2027 só na NFS-e das alíneas d a h); em 2026, nenhum destaque na NF-e.
- **Leitura B — COM-RFB-CGIBS-20261223-ADIAMENTO:** o comunicado conjunto RFB/CGIBS de 23/12/2026, pelo acordo homologado no STF em 21/12/2026 ad referendum do Plenário, põe o início da cobrança da CBS, do IBS e do IS em 01/03/2027 e mantém PIS/Cofins, IPI e IOF-Seguros até 28/02/2027; o optante do Simples que não está no regime regular não precisa destacar CBS e IBS até 28/02/2027. Na NF-e de 2026 deste AT, o resultado é o mesmo: nenhum destaque.
- **Sugestão (EARS):** **When** o cliente optante do Simples Nacional emite uma NF-e de venda com fato gerador de 2026, the system **shall** emitir a nota sem destacar CBS nem IBS sobre o valor da operação, porque as alíquotas-teste de 0,9% e 0,1% de 2026 não se aplicam ao Simples Nacional.
- **Teste com números:** NF-e de venda de R$ 10.000,00, emitida em 15/09/2026 por cliente optante do Simples Nacional → CBS destacada R$ 0,00 e IBS destacado R$ 0,00 (e não R$ 90,00 de CBS e R$ 10,00 de IBS).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | IBS e CBS que o cliente do Simples, como adquirente, recolhe pelo recolhimento pelo adquirente nas compras | Nenhuma regra do funil deste escopo (regime simples, NF-e) dá ao optante pelo Simples o recolhimento pelo adquirente; a única regra do funil sobre esse recolhimento trata só do crédito na extinção parcial de débito vencido. |
| AT-003 | Guarda do XML da NF-e autorizada por 5 anos | Nenhuma regra do funil trata do prazo de guarda do XML do documento fiscal. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [TRANS-SIMPLES-FORA-2026](../kb/rtc-legislacao/rules/TRANS-SIMPLES-FORA-2026.md) · [DFE-OBRIG-SIMPLES-NACIONAL](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-SIMPLES-NACIONAL.md) | A1 |
| AT-002 | fora da base | — | — |
| AT-003 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
