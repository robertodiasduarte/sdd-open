# Retenção mensal na fonte: a ordem do cálculo

> **O que é:** como a fonte pagadora chega ao imposto retido de uma pessoa física, e por que o cálculo de 2026 tem um passo a mais.
> **Fonte:** Lei 9.250, arts. 3º-A e 4º; Lei 11.482, art. 1º; IN 1.500, arts. 22, 52, 58, 65 e 65-A — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** pagamentos desde 2025-01-01; o redutor, só desde 2026-01-01.

## Por que isto existe

A retenção antecipa o imposto que a pessoa acertará na declaração. A maior parte dos erros de sistema está na ordem dos passos, e não nos números.

## Como funciona

1. **Somar** os rendimentos tributáveis que a mesma fonte pagou à pessoa no mês: [FONTE-SOMA-MES](../rules/FONTE-SOMA-MES.md).
2. **Deduzir** o maior entre as deduções legais ([DED-MENSAL-LISTA](../rules/DED-MENSAL-LISTA.md)) e o desconto simplificado ([DED-SIMPLIF-MENSAL-2025-JAN-ABR](../rules/DED-SIMPLIF-MENSAL-2025-JAN-ABR.md) até abril de 2025; [DED-SIMPLIF-MENSAL-2025-MAI](../rules/DED-SIMPLIF-MENSAL-2025-MAI.md) depois). A parcela isenta dos 65 anos sai antes, nos dois caminhos: [ISEN-65-ANOS](../rules/ISEN-65-ANOS.md).
3. **Aplicar a tabela** do mês do pagamento sobre a base: [TAB-MENSAL-2025-JAN-ABR](../rules/TAB-MENSAL-2025-JAN-ABR.md) até 30/04/2025; [TAB-MENSAL-2025-MAI](../rules/TAB-MENSAL-2025-MAI.md) depois.
4. **Desde 2026, abater o redutor**, medido pelo rendimento do passo 1, antes das deduções: [TAB-REDUTOR-MENSAL-2026](../rules/TAB-REDUTOR-MENSAL-2026.md).
5. **Descontar o que já foi retido** no mês e verificar a dispensa de até R$ 10,00: [FONTE-MINIMO-10](../rules/FONTE-MINIMO-10.md).
6. **Recolher** no prazo: [FONTE-PRAZO](../rules/FONTE-PRAZO.md).

O que tem cálculo separado, fora dessa soma: 13º salário ([TRAB-13](../rules/TRAB-13.md)), férias ([TRAB-FERIAS](../rules/TRAB-FERIAS.md)) e participação nos lucros ([TRAB-PLR](../rules/TRAB-PLR.md)).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| O redutor abate o **imposto** | O redutor aumenta a faixa isenta |
| O limite de R$ 5.000,00 é do rendimento bruto tributável | Limite da base de cálculo |
| O desconto simplificado troca as deduções | O desconto simplificado se soma às deduções |
| Salário de R$ 7.607,20 com base de R$ 7.000,00 não tem redutor | Redutor pela base, por ser menor que R$ 7.350,00 |
