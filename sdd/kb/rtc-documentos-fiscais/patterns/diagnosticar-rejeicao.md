# Diagnosticar uma rejeição da NF-e na reforma

> **Resolve:** partir do código de rejeição devolvido pela SEFAZ, achar a regra de validação (RV) que disparou, a causa provável e a correção.
> **Fonte:** NT 2025.002 v1.61 (texto de cada RV, com página); a coluna "causa provável" é leitura desta base — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md). Reconferido em 2026-12-19.
> **Vale para:** rejeições recebidas a partir de 2026-12-14; códigos da NT 2026.011 (eventos) e 2026.013 (IS) indicados no passo 4.

## Quando usar

- A nota voltou com cStat de rejeição (código de 3 ou 4 dígitos e um texto curto).
- Um cliente mandou o print da rejeição e pergunta o que fazer.

## Quando NÃO usar

- Para conferir antes de transmitir: use [validar-nfe-antes-de-transmitir.md](validar-nfe-antes-de-transmitir.md).
- Para rejeição que não envolve IBS, CBS ou IS (certificado, schema geral, ICMS): fora desta base.

## Passo a passo

1. **Anote** código, texto, nItem (quando vem) e o ambiente.
2. **Ache a RV** na tabela abaixo. Se o código não estiver nela, procure-o no texto da NT 2025.002 v1.61 (busca pelo número no PDF) e confira a página.
3. **Confira se a RV vale na data e no ambiente.** Uma RV com "implementação futura para produção" não deveria disparar em produção; se disparou, a SEFAZ autorizadora pode estar adiantada ou a nota foi para homologação. O [RULE_MAP.md](../RULE_MAP.md) traz as etapas.
4. **Rejeição de evento ou de IS:** códigos 1357 (IBS de combustível antes de 2029), 1011/1012/1016/1017 (reaproveitados pelo IS) — ver [eventos-da-rtc-na-nfe.md](../concepts/eventos-da-rtc-na-nfe.md) e [imposto-seletivo-no-documento.md](../concepts/imposto-seletivo-no-documento.md). **Código reaproveitado muda de significado: leia o texto, não só o número.**
5. **Corrija na origem** (cadastro do item, regra fiscal do ERP), não no XML à mão. Retransmita em homologação se puder.
6. **Registre** o caso: código, causa real, correção. Se a causa real divergir da "provável" desta tabela, avise o revisor da base.

## Tabela das 25 rejeições que mais pesam

Código, RV e gatilho vêm da NT (confirmados). "Causa provável" é leitura desta base, não da NT.

| Código | RV (página) | O que dispara | Causa provável | Como corrigir |
|---|---|---|---|---|
| 1115 | UB12-10 (51) | Item sem IBSCBS; hoje só em homologação, CRT 3, emissão ≥ 01/07/2026 | ERP sem CST/cClassTrib no cadastro | Informar o grupo. Exceções: devolução ou complementar de NF-e anterior a 2027; combustível monofásico |
| 1020 | UB13-10 (51) | CST inexistente | Tabela de CST velha | Tabela v1.71 |
| 1023 | UB14-10 (52) | cClassTrib inexistente | Tabela velha | Planilha v1.71 |
| 1024 | UB14-20 (52) | cClassTrib incompatível com o CST | Par montado à mão | Usar par da planilha |
| 1025 | UB14-25 (52) | cClassTrib não permitido no modelo (indNFe/indNFCe = 0) | Mesmo código para 55 e 65 | Código permitido no modelo |
| 1021 / 1022 | UB13-20 / UB13-30 (51) | gIBSCBS informado com CST que não permite / ausente com CST que exige | Indicador ignorado | Seguir ind_gIBSCBS |
| 1026 | UB18-10 (54) | pIBSUF fora do ano (0,1 em 2026; 0,05 em 2027–28) | Alíquota de 2027 antecipada | Alíquota do ano da emissão |
| 1036 | UB37-10 (57) | pIBSMun fora do ano (0 em 2026; 0,05 em 2027–28) | Município com alíquota em 2026 | Idem |
| 1037 | UB56-10/20 (59–61) | pCBS ≠ 0,9 em 2026 ou ≠ vigente desde 2027 | Virada de ano | Alíquota do período (exceções: tributação regular, ZFM/ALC, indTransicao408, CRT 2 sem regime) |
| 1041 / 1052 | UB35-10 / UB54-10 | vIBSUF ou vIBSMun fora da fórmula (±0,01) | Arredondamento; alíquota cheia com gRed | Recalcular com pAliqEfet |
| 1069 | UB67-10 (65) | vCBS fora da fórmula (±0,01) | Idem | Idem |
| 1150 | UB54a-10 (59) | vIBS ≠ vIBSUF + vIBSMun (− vCredPres) | vIBS calculado à parte | Somar as esferas |
| 1033 / 1074 / 1079 | UB26-20 / UB45-20 / UB64-20 | Falta gRed (ind_gRed = 1 ou compra governamental) | Redução só no valor | Informar gRed |
| 1034 / 1046 / 1063 | UB27-10 / UB46-10 / UB65-10 | pRedAliq diferente da tabela | Percentual digitado | Percentual do cClassTrib |
| 1035 / 1047 / 1064 | UB28-10 / UB47-10 / UB66-10 | pAliqEfet fora (4 casas) | Duas casas | Quatro casas |
| 1030 / 1044 / 1061 | UB22-20 / UB40-10 / UB59-10 | Diferimento fora do indicador | gDif sem ind_gDif | Seguir ind_gDif |
| 1065 / 1114 | UB68-10 / UB68-11 (65) | gTribRegular ausente ou indevido | Regime diferenciado sem tributação regular | Seguir ind_gTribRegular |
| 1118 / 1119 | W34-10 / W34-20 (90) | IBSCBSTot sem item, ou item sem IBSCBSTot | Totalizador desligado | Informar IBSCBSTot |
| 1080 / 1084 / 1085 / 1091 | W41 / W46 / W47 / W56 (90) | Total ≠ soma dos itens (sem tolerância) | Soma de arredondados | Totalizar os valores gravados |
| 1001 / 1002 | B25-80 / B25-90 (38) | Nota de ajuste com ICMS/IPI/PIS / nota comum sem ICMS e sem ISSQN | Ajuste montado como normal | Só IBS e CBS na de ajuste, salvo exceções |
| 1009 / 1164 / 1289 | B25.1-20 / B25.2-20 / B25.1-30 | Sem tpNFDebito / sem tpNFCredito / débito 03 ou 08 | Tipo vazio; tipo bloqueado | Informar o tipo; não usar 03 nem 08 |
| 1200 / 1201 / 1202 | UB14-60/70/80 (53) | cClassTrib incompatível com o tipo de débito ou crédito | Classificação genérica | Par da UB14-60/70/80 |
| 321 / 1010 | VC01-50 / VC01-20 (85) | Devolução sem referência / com referência no cabeçalho e no item | Migração pela metade | Referenciar num nível só |
| 865 / 866 / 869 | YA03-10/20, YA09-10 (91) | Pagamento ≠ vNFTot; troco errado | Fecha contra vNF | Fechar contra vNFTot |
| 1187 | UB62-10 (62) | gDevTrib da CBS informado (55 e 65, desde a v1.61) | Cashback na nota | Não informar (vale para 1111 e 1112) |

Fora da tabela, mas comuns: **1368** (UB122-12, cCredPres que não é "via NF", v1.61), **1175** (UB120-20, crédito presumido proibido pelo cClassTrib), **1055** (UB122-10, cCredPres inexistente), **1137** e **1004/1094** (vItem e vNFTot, produção em 26/04/2027).

## Como saber que deu certo

A mesma nota, corrigida na origem, volta autorizada (cStat 100) e uma nota nova do mesmo cadastro também.

## Armadilhas comuns

- **Corrigir no XML e não no cadastro:** a próxima nota volta com a mesma rejeição.
- **Ler só o número.** O IS reaproveitou 1011, 1012, 1016 e 1017.
- **Usar a lista de setembro.** A 1104 (UB16-10) não existe mais.

## Relacionados

- [validacao-e-rejeicao-na-rtc.md](../concepts/validacao-e-rejeicao-na-rtc.md)
- [classificar-item-cst-e-cclasstrib.md](classificar-item-cst-e-cclasstrib.md)
