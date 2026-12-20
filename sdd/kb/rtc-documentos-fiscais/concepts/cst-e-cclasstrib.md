# CST e cClassTrib: como o item diz como foi tributado

> **O que é:** os dois códigos que classificam a tributação de cada item em IBS e CBS. O CST (3 dígitos) diz a situação; o cClassTrib (6 dígitos, os 3 primeiros iguais ao CST) diz o dispositivo legal exato. Cada código carrega indicadores que mandam a SEFAZ exigir ou proibir grupos do XML.
> **Fonte:** IT 2025.002 v1.71; planilha cClassTrib v1.71 (30/10/2026) e planilha cCredPres v1.70 (01/10/2026), do Portal NF-e — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** tabelas em produção desde 2026-10-30 (cClassTrib) e 2026-10-01 (cCredPres); conferidas na data-base 2026-12-19.

## Por que isto existe

A LC 214 tem dezenas de tratamentos (reduções de 30%, 60% e 100%, isenções, suspensões, monofasia, regimes específicos). Em vez de um campo por benefício, o leiaute usa um par de códigos, e cada par aponta um artigo da LC 214 e dos regulamentos (Dec. 12.955 e Res. CGIBS 6). Os **mesmos códigos** valem para a NFS-e e para os demais documentos.

## Os 18 CSTs (planilha v1.71, aba CST)

| CST | Descrição | Exige ou permite |
|---|---|---|
| 000 | Tributação integral | gIBSCBS |
| 010 | Alíquotas uniformes | gIBSCBS |
| 011 | Alíquotas uniformes reduzidas | gIBSCBS e gRed |
| 200 | Alíquota reduzida | gIBSCBS e gRed |
| 220 | Alíquota fixa | gIBSCBS |
| 221 | Alíquota fixa proporcional | gIBSCBS |
| 222 | Redução de base de cálculo | gIBSCBS (ind_RedutorBC) |
| 400 | Isenção | nenhum grupo de valor |
| 410 | Imunidade e não incidência | nenhum grupo de valor |
| 510 | Diferimento | gIBSCBS e gDif |
| 515 | Diferimento com redução de alíquota | gIBSCBS, gRed e gDif |
| 550 | Suspensão | gIBSCBS |
| 620 | Tributação monofásica | gIBSCBSMono |
| 800 | Transferência de crédito | gTransfCred |
| 810 | Ajuste de IBS na ZFM | gCredPresIBSZFM |
| 811 | Ajustes | gAjusteCompet |
| 820 | Tributação em documento específico | nenhum grupo de valor |
| 830 | Exclusão de base de cálculo | gIBSCBS |

A tabela com os 8 indicadores (1 = exige, 0 = não permite) está em [tabelas/2026-10-30/cst-ibs-cbs.json](../tabelas/2026-10-30/cst-ibs-cbs.json).

## A tabela cClassTrib (173 códigos)

Quantos por CST: 200 tem 56; 410 tem 38; 550 tem 29; 820 tem 9; 620 tem 7; os demais, de 1 a 6. Cada linha traz:
- **Tipo de alíquota:** padrão, sem alíquota, uniforme setorial, fixa ou uniforme nacional (referência).
- **pRedIBS e pRedCBS:** o percentual de redução (0, 30, 40, 50, 60, 70, 80 ou 100). Há um código com 60% no IBS e 100% na CBS.
- **Indicadores de grupo do item:** ind_gTribRegular, ind_gCredPresOper, ind_gMonoPadrao, ind_gMonoReten, ind_gMonoRet, ind_gpBioDiferenca, ind_gEstornoCred.
- **Em qual documento pode ser usado:** indNFe, indNFCe, indCTe, indCTeOS, indBPe, indNF3e, indNFSe, indNFCom, indNFAg, indNFGas, indDERE, indDIR, indDUIMP e outros. Código com indNFCe = 0 na NFC-e dá rejeição 1025.
- **tpRBSN e tpDoacao:** como o item entra na receita bruta do Simples e se o campo de doação é exigido.
- **Vigência** (dIniVig, dFimVig) e o texto do artigo da LC 214 e dos regulamentos.

## Códigos que costumam confundir

| Código | O que é de fato |
|---|---|
| 620001 | Tributação monofásica sobre **combustíveis** (não é serviço) |
| 550023 | Hidrocarbonetos **não combustíveis**: suspensão (CST 550), não monofasia |
| 010002 | Operações do serviço financeiro (não é etanol) |
| 000006, 200055, 200056 | Fornecimento por **autônomo**; só na NFS-e (v1.70) |
| 400003, 400004 | Bagagens e remessas internacionais; só na DIR (v1.70) |
| 220001 a 220003 | **Encerrados**: início e fim de vigência em 01/01/2026 ([CCLASSTRIB-220-ENCERRADOS](../rules/CCLASSTRIB-220-ENCERRADOS.md)) |
| 410029, 410030 | Operação só com ICMS; estorno de crédito por perda (nota de débito 07) |
| 800001, 800002 | Sucessão; transferência de crédito do associado à cooperativa |
| 811001 a 811003 | Anulação de crédito; notas não processadas; desenquadramento do Simples |

## Crédito presumido (cCredPres)

São 13 códigos. A coluna que mais pesa é **Apropria via NF?**:
- **Na própria nota:** 04 (bem móvel usado), 05 e 06 (automotivo), 07 e 10 (ZFM), 11 e 13 (ALC).
- **Só por evento (211110):** 01 (produtor rural), 02 (TAC), 03 (resíduos), 08 e 09 (ZFM), 12 (ALC).

Desde a v1.61, informar na nota um código que só vai por evento é rejeitado com 1368 ([NFE-UB122-12-CCREDPRES-VIA-NF](../rules/NFE-UB122-12-CCREDPRES-VIA-NF.md)). Tabela em [tabelas/2026-10-01/ccredpres.json](../tabelas/2026-10-01/ccredpres.json).

## Versões

| Versão | Data | O que trouxe |
|---|---|---|
| v1.60 | jun/2026 | criou o indDIR; encerrou 220001 a 220003; incluiu 221002 a 221004 |
| v1.70 | out/2026 | criou 000006, 200055, 200056, 400003, 400004, 550026 a 550029; tirou "Apropria via NF" do cCredPres 01 e 03 |
| v1.71 | 30/10/2026 | textos; indDIR em 410003 e 410999 |

O Imposto Seletivo tem tabela própria (CSTIS, cClassTribIS) — ver [imposto-seletivo-no-documento.md](imposto-seletivo-no-documento.md).

## Quando isto importa na prática

Na parametrização do cadastro de produtos e serviços: o par CST e cClassTrib decide quais grupos o XML leva, qual redução se aplica e em qual documento o código vale. Tabela desatualizada no ERP é a causa mais comum das rejeições 1020, 1023, 1024 e 1025.

## Relacionados

- [grupo-ibscbs-e-totais-da-nfe.md](grupo-ibscbs-e-totais-da-nfe.md)
- [../patterns/classificar-item-cst-e-cclasstrib.md](../patterns/classificar-item-cst-e-cclasstrib.md)
