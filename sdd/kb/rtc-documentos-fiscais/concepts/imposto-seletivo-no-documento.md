# Imposto Seletivo no documento fiscal

> **O que é:** como o Imposto Seletivo aparece na NF-e e na NFC-e: o grupo `IS` do item, as tabelas próprias de CST, classificação e NCM, a base especial dos fumígenos e as regras de validação.
> **Fonte:** NT 2026.013 v1.00; IT 2026.004 v1.00 e planilhas cClassTribIS e NCMIS (18/12/2026); Lei 15.588/2026, art. 22 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** campos em produção a partir de 2027-02-02; regras de validação a partir de 2027-03-15.

## Por que isto existe

O IS começa a ser cobrado em 02/02/2027 (Lei 15.588; a lei em si está no domínio `rtc-legislacao`). O documento precisa dizer se o produto está sujeito, com qual classificação e com que base. A NT 2026.013 passou a reger o IS no documento "integralmente", no lugar da NT 2025.002.

## Datas

| O quê | Teste | Produção |
|---|---|---|
| Campos novos | 25/01/2027 (NT) ou 21/01/2027 (IT) | **02/02/2027** |
| Regras de validação | 25/01/2027 | **15/03/2027** |

Regras: [IS-NFE-CAMPOS-2027-02-02](../rules/IS-NFE-CAMPOS-2027-02-02.md), [IS-NFE-RV-2027-03-15](../rules/IS-NFE-RV-2027-03-15.md). A divergência de 4 dias na data de teste está nos Conflitos do [index.md](../index.md).

## O grupo IS do item (UB01)

| Campo | O que leva |
|---|---|
| `CSTIS` (3) | situação do IS |
| `cClassTribIS` (6, os 3 primeiros = CSTIS) | classificação |
| `gIS` | exigido ou vedado pelo `ind_gIS` do CSTIS |
| `vBCIS` | base de cálculo |
| `gInfAlcool` (`pAlcool`, `vTotalAlcoolFornecido`) | teor alcoólico; os litros do ano anterior **declaram** pequeno produtor |
| `pIS` | alíquota ad valorem |
| `adRemIS`, `uTrib` (vintena), `qTrib` | alíquota específica, só cigarros e cigarrilhas |
| `gRed` (`pRedAliqIS`, `pAliqEfetIS`) | redução, que atinge só a parcela ad valorem |
| `vIS` | `(vBCIS × pIS/100) + (adRemIS × qTrib)` |
| `gTribRegular` | tributação sem a condição (ex.: loja franca) |

Total: `ISTot/vIS`, igual à soma dos itens (W31-10, W31-20, W33-10). O IS, como IBS e CBS, é "por fora" e entra no vNFTot.

## As tabelas (planilhas de 18/12/2026)

**CSTIS, a partir de 02/02/2027** ([tabelas/2027-02-02/cst-is.json](../tabelas/2027-02-02/cst-is.json))
| CST | Descrição | gIS | gRed |
|---|---|---|---|
| 000 | Tributação integral | exige | não permite |
| 200 | Alíquota reduzida | exige | exige |
| 400 | Isenção | não permite | não permite |
| 410 | Imunidade e não incidência | não permite | não permite |
| 550 | Suspensão | exige | não permite |

**cClassTribIS (39 códigos):** 7 de tributação integral (primeiro fornecimento, arremate em leilão, transferência não onerosa, imobilização ou consumo pelo fabricante, importação, e concursos de prognósticos e fantasy sport com 0,5%); 15 de redução (veículos de taxista e de pessoa com deficiência, veículos, embarcações e aeronaves sustentáveis, bens minerais, bebida de pequeno produtor e outros); 2 de isenção; 11 de imunidade ou não incidência (exportação, caminhão, bem já tributado pelo IS, bem com redução de 60% no IBS e na CBS e outros); 4 de suspensão.

**NCMIS:** a lista de NCM e EX-TIPI sujeitos ao IS, com a alíquota, a regra de base e os indicadores de alíquota específica e de teor alcoólico.

## Base especial

- **Fumígenos até 31/12/2027:** com preço tabelado no varejo, a base é **15% do preço de venda a varejo**, sem acréscimos e decréscimos da operação; sem tabela, o valor líquido da primeira operação entre partes não relacionadas ([IS-FUMIGENOS-BASE-15-VAREJO](../rules/IS-FUMIGENOS-BASE-15-VAREJO.md)).
- **Alíquota específica zero** até 31/12/2027 para bebidas e fumígenos, salvo cigarros e cigarrilhas (Lei 15.588, art. 22, II).
- **Pequeno produtor de bebidas** (cClassTribIS 200013 a 200015): redução de 40% até 50 mil litros de álcool, 20% até 125 mil, 10% até 250 mil.
- **Precedência:** com VALOR-OPERACAO ou VR-DECLARADO vale a regra do produto; com VALOR-ADUANEIRO-II, o maior dos dois; com VALOR-ARREMATE ou VALOR-CONTABIL, a do cClassTribIS.

## Regras de validação vigentes

UB01-25 (IS para NCM fora da NCMIS, 1011); UB01-30 (NCM sujeito sem grupo IS, só modelo 55, 1013); UB02-10, 15 e 20 (CSTIS inexistente, fora de vigência ou diferente do início do cClassTribIS: 1014, 1012, 1016); UB03-10 e 20 (cClassTribIS inexistente ou fora de vigência: 1015, 1017); totais W31 e W33.

A UB01-30 não se aplica a MEI, produtor rural, entrada do importador, certos tipos de nota de crédito e de débito e notas que referenciam emissão anterior a fevereiro de 2027.

## Cuidados

- **Códigos reaproveitados:** 1011, 1012, 1016 e 1017 tinham outra mensagem nas versões anteriores. Tabela de rejeições antiga no ERP vai mostrar texto errado.
- **Erros da própria NT:** as RVs riscadas citam a tag `pISEspec`, que não existe (o leiaute usa `adRemIS`).
- **Leitura de cor:** sem a cor do PDF, as RVs de cálculo do IS parecem vigentes com "implementação futura"; com a cor, estão riscadas. Esta base segue a leitura por cor (premissa).

## Quando isto importa na prática

Para quem fabrica, importa ou faz o primeiro fornecimento de bebidas, fumígenos, veículos, embarcações, aeronaves, bens minerais e bebidas açucaradas. O cadastro do produto precisa do NCM conferido contra a NCMIS e do par CSTIS e cClassTribIS antes de 02/02/2027.

## Relacionados

- [cst-e-cclasstrib.md](cst-e-cclasstrib.md)
- [validacao-e-rejeicao-na-rtc.md](validacao-e-rejeicao-na-rtc.md)
