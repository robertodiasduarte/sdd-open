# Grupo IBSCBS do item e totais da NF-e

> **O que é:** onde o IBS e a CBS moram no XML da NF-e e da NFC-e: o grupo `IBSCBS` (UB12) em cada item, os subgrupos condicionados por CST e cClassTrib, o total `IBSCBSTot` (W34) e os novos `vItem` (VB01) e `vNFTot` (W60).
> **Fonte:** NT 2025.002 v1.61 (leiaute, p. 22 a 37; regras de cálculo, p. 54 a 91) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** schema da v1.60 em produção desde 2026-12-14; vItem e vNFTot exigidos a partir de 2027-04-26.

## Por que isto existe

IBS e CBS são tributos "por fora": não estão no preço, somam-se a ele. Cada item precisa dizer como foi tributado (CST e cClassTrib) e quanto deu em cada esfera (UF, Município, União), porque é isso que alimenta a apuração assistida do comprador e do vendedor.

## O grupo do item (UB12 `IBSCBS`, 0-1)

| Campo ou grupo | O que leva | Depende de |
|---|---|---|
| `CST` (UB13, 3 dígitos) | situação tributária | tabela de CST |
| `cClassTrib` (UB14, 6 dígitos) | classificação; os 3 primeiros = CST | tabela cClassTrib |
| `indDoacao` (UB14a) | doação ou amostra grátis | tpDoacao do cClassTrib |
| `gRedBC` (UB16a) | redução da base: venda de bem de capital usado (arts. 406 e 407) | indBemMovelUsado 2 ou 3 |
| `gIBSCBS` (UB15) | base, alíquotas e valores por esfera | `ind_gIBSCBS` do CST |
| `gDif` | diferimento | `ind_gDif` do CST |
| `gDevTrib` | devolução de tributo (cashback) | **rejeitado** hoje (UB24-10, UB43-10, UB62-10) |
| `gRed` | redução de **alíquota** (pRedAliq, pAliqEfet) | `ind_gRed` do CST; obrigatório em compra governamental |
| `indTransicao408` (UB56a) | fornecimento ainda pelo PIS/Cofins (art. 408) | permite pCBS zero |
| `gTribRegular` (UB68) | como seria a tributação sem a condição | `ind_gTribRegular` do cClassTrib |
| `gTribCompraGov` (UB82a) | composição na compra governamental | gCompraGov no cabeçalho |
| `gIBSCBSMono` (UB84) | monofasia de combustíveis | `ind_gIBSCBSMono` do CST |
| `gTransfCred` (UB106) | transferência de crédito, com competApur | `ind_gTransfCred` do CST |
| `gAjusteCompet` (UB112) | ajuste de competência | `ind_gAjusteCompet` do CST |
| `gEstornoCred` (UB116) | estorno de crédito, com dPerda | `ind_gEstornoCred` do cClassTrib ou ND 07 |
| `gCredPresOper` (UB120) | crédito presumido da operação | `ind_gCredPresOper`; proibido na NFC-e |
| `gCredPresIBSZFM` (UB131) | crédito presumido de IBS na ZFM | só NC 02, a partir de 2029 |
| `gTribSN` (UB115a) | IBS e CBS do Simples Nacional | ver [simples-nacional-no-documento.md](simples-nacional-no-documento.md) |

`gRed` é redução de **alíquota**; redução de **base** é só `gRedBC`. A base de setembro confundia os dois. `tpEnteGov` e `pRedutor` ficam em `gCompraGov` (BB01, cabeçalho), não no item.

## As contas do item

- `vIBSUF = ((vBC − vRedBCIBS) × pIBSUF/100) − vDif − vDevTrib` (UB35-10). O IBS municipal e a CBS seguem a mesma forma (UB54-10, UB67-10).
- Com `gRed`, usa-se `pAliqEfet`, calculada com 4 casas decimais e arredondada na última.
- `vIBS = vIBSUF + vIBSMun`, menos o crédito presumido quando `indDeduzCredPres = 1` (UB54a).
- Campo ausente na fórmula entra como zero.
- Tolerância de 0,01 para mais ou para menos nos valores do item.

## Alíquotas que a SEFAZ valida

| Ano de emissão | pIBSUF | pIBSMun | pCBS |
|---|---|---|---|
| 2026 | 0,1% | 0% | 0,9% |
| 2027 e 2028 | 0,05% | 0,05% | a vigente pela legislação (a NT não fixa) |

Regras: [NFE-ALIQ-TESTE-2026](../rules/NFE-ALIQ-TESTE-2026.md), [NFE-ALIQ-IBS-2027-2028](../rules/NFE-ALIQ-IBS-2027-2028.md), [NFE-ALIQ-CBS-2027-TABELA](../rules/NFE-ALIQ-CBS-2027-TABELA.md). Em homologação, em 2026, as de 2027 também passam.

## Totais (W03 `IBSCBSTot`)

- `IBSCBSTot` existe sempre que algum item tem `IBSCBS`, e só nesse caso (W34-10 e W34-20, rejeições 1118 e 1119).
- Cada total é a soma exata do campo nos itens (W38 a W59g). A NT **não** dá tolerância nos totais.
- `vBCIBSCBS` (W35) ficou facultativo desde 14/12/2026; a regra W35-10 saiu.
- `vItem` (VB01): valor do item na nota. A soma dos vItem dá o total. Obrigatório com gIBSCBS a partir de 26/04/2027 (VB01-05).
- `vNFTot` (W60): total com IBS, CBS e IS; obrigatório com IBSCBSTot e igual à soma dos vItem a partir de 26/04/2027 (W60-05 e W60-10).
- Pagamentos (`vPag`, `vTroco`) já são comparados com `vNFTot` desde 14/12/2026 (YA03 e YA09).

Regra: [NFE-RV-ETAPA3-2027-04-26](../rules/NFE-RV-ETAPA3-2027-04-26.md).

## Ponto não fechado

A regra do vItem (VB01-10, ainda "implementação futura") diz que `vProd` "contém vIBS, vCBS e vIS", enquanto a observação dos totais diz que IBS e CBS são "por fora" e se somam ao total. A forma exata de somar depende de a NT 2026.008 ser lida, o que não foi feito. Marcado como não confirmado.

## Quando isto importa na prática

No cadastro do item do ERP (CST e cClassTrib definem quais subgrupos vão), no arredondamento (4 casas na alíquota efetiva, 2 nos valores) e na virada de abril de 2027, quando vItem e vNFTot passam a ser exigidos.

## Relacionados

- [cst-e-cclasstrib.md](cst-e-cclasstrib.md)
- [validacao-e-rejeicao-na-rtc.md](validacao-e-rejeicao-na-rtc.md)
- [notas-de-debito-credito-e-ajuste.md](notas-de-debito-credito-e-ajuste.md)
