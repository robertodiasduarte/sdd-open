# Emitir nota de débito, de crédito ou de ajuste

> **Resolve:** montar uma NF-e de débito (finNFe 6), de crédito (finNFe 5), complementar ou de ajuste para acertar IBS e CBS de uma operação já feita, sem tomar rejeição.
> **Fonte:** NT 2025.002 v1.61 (B25, B25.1, B25.2, UB14-60 a 80, VC01); Ato Conjunto 12, arts. 5º a 10 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md). Reconferido em 2026-12-19.
> **Vale para:** schema em produção desde 2026-12-14; aceite do débito (211134) desde 2027-01-18.

## Quando usar

- Multa e juros cobrados depois da venda.
- Desconto ou redução de valor depois da emissão.
- Perda em estoque, recusa na entrega, devolução parcial, pagamento antecipado.
- Transferência de crédito (cooperativa, sucessão).

## Quando NÃO usar

- Erro de digitação na nota original dentro do prazo de cancelamento: cancele e reemita.
- Débitos 03 (notas não processadas) e 08 (desenquadramento do Simples): estão bloqueados (1289).

## Passo a passo

1. **Escolha a finalidade** pela pergunta: quem ganha o débito ou o crédito, do lado de quem emite? Nota de débito só sai como saída; nota de crédito só como entrada.
2. **Escolha o tipo** na tabela de [notas-de-debito-credito-e-ajuste.md](../concepts/notas-de-debito-credito-e-ajuste.md) e preencha tpNFDebito ou tpNFCredito (1009, 1164).
3. **Use o cClassTrib que o tipo manda** (UB14-60/70/80; 1200 a 1202). Exemplos: débito 07 → 410029 ou 410030; débito 05 e crédito 05 → 800001; débito 02 → 811001.
4. **Referencie a nota de origem** quando o tipo exige (crédito 01 e 04, entre outros): no cabeçalho (NFref) **ou** no item (DFeReferenciado), nunca nos dois (321, 1010).
5. **Preencha só IBS e CBS**, sem ICMS, IPI, PIS e COFINS (1001). Exceções: crédito 03, 04 e 06; débito 07 e 09; débito 06 com PIS e COFINS em 2026.
6. **Datas especiais:** multa e juros e pagamento antecipado usam a data do pagamento; perda em estoque leva dPerda.
7. **Depois de autorizada:** acompanhe o evento do destinatário. O aceite do débito (211134) entra em produção em 18/01/2027; pelo Ato 12, art. 8º, § 2º, depois da Confirmação o adquirente não toma crédito acima do confirmado ([ATO12-CREDITO-REDUCAO-ACEITE](../rules/ATO12-CREDITO-REDUCAO-ACEITE.md)).

## Como saber que deu certo

- Autorizada (cStat 100) sem 1001, 1009, 1164, 1200 a 1202, 1289, 321 nem 1010.
- A apuração assistida mostra o débito ou o crédito no período certo (conferir no domínio `rtc-legislacao`).

## Armadilhas comuns

- **Crédito 02 (ZFM):** só a partir de 2029 ([NFE-TPNFCREDITO-02-ZFM-2029](../rules/NFE-TPNFCREDITO-02-ZFM-2029.md)).
- **Nota de ajuste (finNFe 3) com grupo IBSCBS:** a UB12-05 (1307) vai recusar; data de produção em conflito (texto diz futura, cronograma diz 26/04/2027).
- **Devolução de nota anterior a 2027:** não precisa do grupo IBSCBS.

## Relacionados

- [notas-de-debito-credito-e-ajuste.md](../concepts/notas-de-debito-credito-e-ajuste.md)
- [eventos-da-rtc-na-nfe.md](../concepts/eventos-da-rtc-na-nfe.md)
