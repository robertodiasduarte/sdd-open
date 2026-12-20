# Classificar um item: CST e cClassTrib

> **Resolve:** escolher o CST e o cClassTrib de IBS e CBS de um produto ou serviço no cadastro do ERP, e saber quais grupos do XML essa escolha obriga.
> **Fonte:** planilha de Classificação Tributária do IBS e CBS v1.71 (abas CST e cClassTrib), IT 2025.002 v1.71, NT 2025.002 v1.61 (UB13 e UB14) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md). Reconferido em 2026-12-19.
> **Vale para:** tabela publicada em 2026-10-30; confira a versão no portal antes de cada uso (passo 1).

## Quando usar

- Cadastro de produto ou serviço novo.
- Revisão do cadastro antes de 2027.
- Rejeição 1020, 1023, 1024 ou 1025.

## Quando NÃO usar

- Para decidir **se** a operação tem redução, isenção ou regime específico: faça antes a receita de classificação do regime no domínio `rtc-legislacao`. O código aqui só traduz essa decisão.
- Para o Imposto Seletivo: a tabela é outra (CSTIS e cClassTribIS) — ver [imposto-seletivo-no-documento.md](../concepts/imposto-seletivo-no-documento.md).

## Passo a passo

1. **Confira a versão da tabela.** No Portal NF-e, em Informes Técnicos, veja se ainda é a v1.71 (30/10/2026). Se houver mais nova, use-a e avise o revisor desta base.
2. **Parta da decisão legal.** Tenha em mãos: regra geral, redução (30% ou 60%), alíquota zero, isenção, diferimento, suspensão, monofasia, regime específico — e o artigo da LC 214 que sustenta.
3. **Escolha o CST** (3 dígitos) pela situação, na aba CST: por exemplo 000 tributação integral, 200 alíquota reduzida, 410 imunidade e não incidência, 510 diferimento, 550 suspensão, 620 tributação monofásica. A lista completa (18 códigos) está em [tabelas/2026-10-30/cst-ibs-cbs.json](../tabelas/2026-10-30/cst-ibs-cbs.json).
4. **Escolha o cClassTrib** (6 dígitos) dentro do CST, na aba cClassTrib: os 3 primeiros dígitos são o CST, e a descrição cita o dispositivo legal. Confira:
   - o artigo citado bate com o da decisão do passo 2;
   - a coluna do modelo de documento está marcada (NF-e, NFC-e, NFS-e, CT-e…);
   - a vigência cobre a data da operação;
   - o percentual de redução da tabela.
5. **Leia os indicadores** do CST e do cClassTrib e anote os grupos que o XML vai precisar: gIBSCBS, gRed, gDif, gTribRegular, crédito presumido, monofasia, estorno de crédito.
6. **Teste com um caso:** emita em homologação uma nota com o item e confira os valores (receita [validar-nfe-antes-de-transmitir.md](validar-nfe-antes-de-transmitir.md)).
7. **Registre no cadastro** a versão da tabela e a data da conferência.

## Como saber que deu certo

- Nota de teste autorizada em homologação sem 1020, 1023, 1024, 1025, 1021/1022 nem 1033/1034.
- O artigo da descrição do cClassTrib é o mesmo da decisão legal.

## Armadilhas comuns

- **Erros da base de setembro:** 620001 é combustível monofásico; 550023 é suspensão de hidrocarbonetos não combustíveis (não monofasia); 010002 é serviço financeiro.
- **CST 220 (alíquota fixa):** os cClassTrib 220001 a 220003 foram encerrados no próprio início da vigência ([CCLASSTRIB-220-ENCERRADOS](../rules/CCLASSTRIB-220-ENCERRADOS.md)).
- **Mesmo código para NF-e e NFC-e:** nem todo cClassTrib é permitido nos dois.
- **Classificar pela descrição comercial:** a decisão parte do NCM ou NBS e do artigo.

## Relacionados

- [cst-e-cclasstrib.md](../concepts/cst-e-cclasstrib.md)
- [diagnosticar-rejeicao.md](diagnosticar-rejeicao.md)
