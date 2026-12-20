# Simples Nacional no documento fiscal

> **O que é:** como a empresa do Simples Nacional preenche IBS e CBS na NF-e e na NFC-e: o regime escolhido (`tpRegimeIBSCBS`), a atividade de cada item (`cAtivSN`) e o grupo `gTribSN`, além das datas próprias de obrigatoriedade e do Emissor Nacional da NFS-e.
> **Fonte:** NT 2026.005 v1.01; Ato Conjunto 4 com redação do Ato 7, art. 1º, § 1º; comunicado do CGNFS-e de 29/10/2026 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** campos em produção desde 2026-12-14; obrigatoriedade a partir de 2027-01-01 (NFS-e d a h) e 2027-03-01 (demais).

## Por que isto existe

A partir de 2027 a empresa do Simples pode recolher IBS e CBS dentro do DAS ou optar pelo regime regular. O documento precisa dizer qual das duas, porque disso depende o crédito do comprador. A NT 2026.005 também prepara a apuração assistida do Simples, que calcula receita bruta, IBS e CBS a partir do item. A opção em si está no domínio `rtc-legislacao`.

## Quando é obrigatório

- NFS-e das alíneas d a h: **01/01/2027**.
- NF-e, NFC-e, CT-e, BP-e e NFS-e das alíneas a a c: **01/03/2027**.
- O Ato 4 original dizia 01/01/2027 para tudo; o Ato 7 mudou em 13/11/2026 ([DFE-OBRIG-SIMPLES-NACIONAL](../rules/DFE-OBRIG-SIMPLES-NACIONAL.md)).
- NFS-e: ME e EPP do Simples emitem só pelo Emissor Nacional desde a competência 11/2026 ([NFSE-SIMPLES-EMISSOR-NACIONAL](../rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md)).

## Quem preenche o quê

| Emitente | tpRegimeIBSCBS | Grupos do item |
|---|---|---|
| CRT 1, sem regime regular | não informa | só `gTribSN` (gIBSSN e gCBSSN) |
| CRT 2 (excesso de sublimite), sem regime regular | não informa | gIBSUF e gIBSMun, gCBS **com alíquota zerada** e, no gTribSN, só gCBSSN |
| CRT 1 ou 2 que optou pelo regime regular | **1** | grupos normais (gIBSCBS); **sem** gTribSN |
| CRT 3 com opção pendente pelo CRT 1 | **2** | gIBSCBS e gTribSN |
| CRT 3 com opção pendente pelo CRT 2 | **3** | gIBSCBS e gTribSN |
| CRT 3 com opção pendente pelo Simples, com regime regular | **4** | só gIBSCBS |
| **MEI (CRT 4)** | — | **não informa o grupo IBSCBS** |

Regra: [NFE-SIMPLES-CAMPOS-2026-12-14](../rules/NFE-SIMPLES-CAMPOS-2026-12-14.md). Quem está no regime regular é tratado "para todos os fins" (crédito, devolução, apuração) como regime regular. O texto vem logo depois da lista dos valores 2, 3 e 4, e não está claro se vale só para o 4 (não confirmado).

## cAtivSN (cada item)

01 revenda e industrializados (Anexo I) · 02 demais bens sem ICMS (Anexo I) · 03 industrializados com incentivo na ZFM (Anexo II) · 04 demais bens com incentivo na ZFM, sem ICMS (Anexo II) · 90 não tributáveis. Vale para CRT 1 e 2 e para CRT 3 com tpRegimeIBSCBS 2, 3 ou 4.

## gTribSN

- `gIBSSN` (0-1): `pIBSSN` (alíquota efetiva) e `vIBSSN`.
- `gCBSSN` (1-1): `pCBSSN` e `vCBSSN`.
- Totais W59h a W59j.
- Compra governamental da União em 2027 e 2028: pIBSSN = 0 e pCBSSN = soma das alíquotas efetivas de IBS e CBS.
- Monofásico (CST 620): preenche gIBSCBSMono e não preenche gTribSN.
- Devolução e retorno por recusa repetem o IBSCBS da nota de fornecimento.

## O que a SEFAZ confere

Só os totais: W59h-10 (1275), W59h-20 (1276), W59i-10 (1277), W59j-10 (1284). Não há RV que obrigue tpRegimeIBSCBS ou cAtivSN. A UB12-10 (grupo ausente) só fala do CRT 3; para CRT 1, 2 e 4 a orientação fica para nota técnica futura.

## O evento 412140

Gerado pelo fisco, de forma automática, a partir das notas emitidas e recebidas pela empresa do Simples. Serve para receita bruta, confissão de dívida e crédito de IBS e CBS do art. 23 da LC 123. Data: "implementação futura". Os códigos de receita bruta (`tpRBSN`: 0 não é receita, 1 interna, 2 interna sem cálculo, 3 exportação direta, 4 exportação indireta, 5 interna e exportação, 9 incompatível com o Simples) estão também na tabela cClassTrib.

## Quando isto importa na prática

Na emissão do cliente do Simples a partir de 2027: o ERP precisa saber o regime escolhido, a atividade de cada item e se é MEI. Para o comprador do regime regular, o campo tpRegimeIBSCBS mostra se a nota dá crédito cheio.

## Relacionados

- [cronograma-de-obrigatoriedade-por-documento.md](cronograma-de-obrigatoriedade-por-documento.md)
- [grupo-ibscbs-e-totais-da-nfe.md](grupo-ibscbs-e-totais-da-nfe.md)
