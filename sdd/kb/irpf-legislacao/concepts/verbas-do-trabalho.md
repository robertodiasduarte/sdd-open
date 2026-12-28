# Verbas do trabalho: qual cálculo cada uma segue

> **O que é:** a classificação das rubricas de folha pelo tipo de tributação.
> **Fonte:** IN 1.500, arts. 13, 17, 22, 29 e 62; Lei 10.101, art. 3º — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** pagamentos desde 2025-01-01.

## Por que isto existe

Um sistema de folha recebe dezenas de rubricas. O imposto só sai certo se cada uma cair no cálculo que lhe cabe.

## Como funciona

| Rubrica | Cálculo na fonte | Na declaração | Regra |
|---|---|---|---|
| Salário, horas extras, pró-labore | soma do mês, tabela mensal | rendimento tributável | [FONTE-SOMA-MES](../rules/FONTE-SOMA-MES.md), [TRAB-PRO-LABORE](../rules/TRAB-PRO-LABORE.md) |
| 13º salário | separado, na quitação | tributação exclusiva, não soma | [TRAB-13](../rules/TRAB-13.md), [TRAB-13-REDUTOR-2026](../rules/TRAB-13-REDUTOR-2026.md) |
| Férias gozadas e o terço | separado, no pagamento | soma aos demais | [TRAB-FERIAS](../rules/TRAB-FERIAS.md) |
| Férias indenizadas e abono pecuniário | sem retenção | não tributado | [TRAB-FERIAS-INDENIZADAS](../rules/TRAB-FERIAS-INDENIZADAS.md) |
| Participação nos lucros do empregado | tabela anual própria | tributação exclusiva, não soma | [TRAB-PLR](../rules/TRAB-PLR.md) |
| Participação no resultado de sócio ou administrador | tabela mensal | rendimento tributável | [TRAB-PRO-LABORE](../rules/TRAB-PRO-LABORE.md) |
| Transporte por autônomo | tabela mensal sobre 10% ou 60% | rendimento tributável, no percentual | [TRAB-TRANSPORTE](../rules/TRAB-TRANSPORTE.md) |
| Auxílio-alimentação, mesmo em dinheiro | sem retenção | não tributado | [TRAB-ALIMENTACAO](../rules/TRAB-ALIMENTACAO.md) |
| Salários da reintegração por ordem judicial | tabela mensal ou acumulados | rendimento tributável | [TRAB-REINTEGRACAO](../rules/TRAB-REINTEGRACAO.md) |
| Demissão voluntária, auxílio-creche, dano moral e outras | sem retenção | não tributado | [TRAB-VERBAS-FORA](../rules/TRAB-VERBAS-FORA.md) |

As tabelas da participação nos lucros: [TRAB-PLR-TABELA-2025-JAN-ABR](../rules/TRAB-PLR-TABELA-2025-JAN-ABR.md) e [TRAB-PLR-TABELA-2025-MAI](../rules/TRAB-PLR-TABELA-2025-MAI.md).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| O adiantamento do 13º não tem retenção | Reter em novembro e em dezembro |
| Abono pecuniário não é tributado | Tratar como férias gozadas |
| Vale quinzenal soma no mês ([FONTE-ADIANTAMENTO](../rules/FONTE-ADIANTAMENTO.md)) | Cada vale com a sua própria isenção |
