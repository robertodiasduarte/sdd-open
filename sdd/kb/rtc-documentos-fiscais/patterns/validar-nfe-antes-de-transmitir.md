# Validar uma NF-e da reforma antes de transmitir

> **Resolve:** conferir, item a item e no total, se o grupo IBS/CBS de uma NF-e ou NFC-e passa nas regras de validação (RV) da SEFAZ que valem na data de emissão — antes de mandar e tomar uma rejeição.
> **Fonte:** NT 2025.002 v1.61 (RVs UB, W, VB, YA, B25); IT 2025.002 v1.71 e planilha cClassTrib v1.71; NT 2026.005 e 2026.013 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md). Reconferido em 2026-12-19.
> **Vale para:** NF-e e NFC-e emitidas a partir de 2026-12-14 (schema PL_010 da v1.60); as etapas de 2027-03-22 e 2027-04-26 entram no passo 7.

## Quando usar

- Antes de liberar um cadastro novo de produto ou uma regra fiscal nova no ERP.
- Em homologação, antes de cada virada de etapa das RVs (22/03 e 26/04/2027).
- Na virada de ano (alíquotas de 2027).
- Para revisar um lote de notas de teste que o sistema gerou.

## Quando NÃO usar

- Para decidir se a operação tem redução ou isenção na lei: isso é o domínio `rtc-legislacao`. Aqui se confere se o XML reflete a decisão.
- Para uma rejeição que já aconteceu: use [diagnosticar-rejeicao.md](diagnosticar-rejeicao.md).
- Para validar o schema XSD linha a linha: use o validador do portal ou do próprio ERP.

## Passo a passo

1. **Data e ambiente.** Anote a data de emissão e o ambiente (produção ou homologação). Abra o [RULE_MAP.md](../RULE_MAP.md) e veja quais regras valem nessa data. Em produção, até hoje, a falta do grupo IBSCBS não é rejeitada ([NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md)), mas o preenchimento é obrigatório pela lei.
2. **Quem preenche.** CRT 3: grupo IBSCBS em cada item (exceções: devolução ou complementar de NF-e anterior a 2027; combustível monofásico da tabela ANP). CRT 1 e 2: ver [simples-nacional-no-documento.md](../concepts/simples-nacional-no-documento.md). MEI: não informa.
3. **CST e cClassTrib (por item).**
   - O CST existe na tabela vigente (1020) e o cClassTrib também (1023).
   - O cClassTrib começa pelos 3 dígitos do CST (1024).
   - O cClassTrib é permitido no modelo: indNFe = 1 para modelo 55, indNFCe = 1 para 65 (1025).
   - O cClassTrib está vigente na data (ver datas da planilha; os 220001 a 220003 nunca valeram: [CCLASSTRIB-220-ENCERRADOS](../rules/CCLASSTRIB-220-ENCERRADOS.md)).
4. **Grupos que o código exige ou proíbe.** Para o CST, leia os indicadores em [tabelas/2026-10-30/cst-ibs-cbs.json](../tabelas/2026-10-30/cst-ibs-cbs.json): ind_gIBSCBS (1021/1022), ind_gRed (1033/1074/1079), ind_gDif (1029/1030 e equivalentes), ind_gTribRegular no cClassTrib (1065/1114), crédito presumido permitido (1175).
5. **Alíquotas do ano da emissão.**
   - 2026: pIBSUF 0,1 · pIBSMun 0 · pCBS 0,9 ([NFE-ALIQ-TESTE-2026](../rules/NFE-ALIQ-TESTE-2026.md)).
   - 2027 e 2028: IBS 0,05 + 0,05; CBS "vigente conforme legislação", valor ainda não publicado na NT ([NFE-ALIQ-CBS-2027-TABELA](../rules/NFE-ALIQ-CBS-2027-TABELA.md)).
   - Com redução: pRedAliq igual ao da tabela (1034/1046/1063) e pAliqEfet = alíquota × (1 − pRedAliq/100), com **4 casas** (1035/1047/1064).
6. **Valores do item.** Para cada esfera: v = ((vBC − vRedBC) × alíquota) − vDif − vDevTrib, tolerância **0,01**. Campo ausente vale zero. vIBS = vIBSUF + vIBSMun (− vCredPres, se indDeduzCredPres = 1) (1150). Não informe gDevTrib (cashback) na nota (1187, 1111, 1112).
7. **Totais.**
   - IBSCBSTot presente sempre que algum item tiver IBSCBS (1118/1119).
   - Totais de IBS UF, IBS Mun, IBS e CBS = **soma exata** dos itens, sem tolerância (1080/1084/1085/1091).
   - Desde 26/04/2027 em produção: vItem em todo item com gIBSCBS (1137) e vNFTot = soma dos vItem (1004/1094) ([NFE-RV-ETAPA3-2027-04-26](../rules/NFE-RV-ETAPA3-2027-04-26.md)).
8. **Pagamentos.** vPag e vTroco fecham contra **vNFTot**, não contra vNF (865/866/869).
9. **Finalidade da nota.** Nota de débito ou de crédito: só IBS e CBS (1001), com o tipo preenchido (1009/1164) e sem os débitos 03 e 08 (1289). Use [emitir-nota-de-debito-credito-ou-ajuste.md](emitir-nota-de-debito-credito-ou-ajuste.md).
10. **Crédito presumido.** cCredPres só com tipo "Apropria via NF" (04, 05, 06, 07, 10, 11, 13); os outros vão por evento ([NFE-UB122-12-CCREDPRES-VIA-NF](../rules/NFE-UB122-12-CCREDPRES-VIA-NF.md), tabela [ccredpres.json](../tabelas/2026-10-01/ccredpres.json)).
11. **Imposto Seletivo.** Se o produto está na tabela NCM do IS, a partir de 02/02/2027: grupo IS com CSTIS e cClassTribIS ([imposto-seletivo-no-documento.md](../concepts/imposto-seletivo-no-documento.md)).
12. **Transmita em homologação** e só depois libere em produção.

## Como saber que deu certo

- Homologação devolve autorização (cStat 100) para cada cenário: venda normal, com redução, com diferimento, devolução, nota de débito, NFC-e.
- Nenhuma diferença de centavo entre a soma dos itens e os totais.
- O cenário com data de 2027 também passa em homologação (pIBSUF de 2027 já é aceito lá).

## Armadilhas comuns

- **Somar arredondado.** O item tolera 0,01; o total não tolera nada. Totalize os valores do item como foram gravados no XML.
- **Duas casas na alíquota efetiva.** A SEFAZ calcula com quatro.
- **Fechar pagamento contra vNF.** Com IBS e CBS por fora, vNF ≠ vNFTot.
- **Confiar que "produção aceitou".** Produção ainda não recusa a falta do grupo; aceitar não prova que o XML está certo.
- **Usar a base de setembro.** Ela listava RVs e rejeições que já saíram (UB16-10, W35-10, UB62a-10, UB63-10).

## Relacionados

- [validacao-e-rejeicao-na-rtc.md](../concepts/validacao-e-rejeicao-na-rtc.md)
- [grupo-ibscbs-e-totais-da-nfe.md](../concepts/grupo-ibscbs-e-totais-da-nfe.md)
- [cst-e-cclasstrib.md](../concepts/cst-e-cclasstrib.md)
