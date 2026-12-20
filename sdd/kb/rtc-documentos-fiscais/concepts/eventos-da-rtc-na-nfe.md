# Eventos da reforma na NF-e e na NFC-e

> **O que é:** os registros que emitente, destinatário ou fisco fazem sobre uma nota já autorizada para mexer na apuração de IBS e CBS: pedir crédito, estornar crédito, aceitar débito, informar perda, ligar pagamento antecipado ao fornecimento, desembaraço em área incentivada.
> **Fonte:** NT 2026.011 v1.00 (substitui a parte de eventos da NT 2025.002); Ato Conjunto 12, art. 12 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** serviços disponíveis em produção em 2027-01-18 (lote 1) e 2027-04-05 (lote 2); eventos já existentes desde 2026.

## Por que isto existe

Na apuração assistida, o fisco monta o débito e o crédito a partir dos documentos. Quando algo acontece depois da emissão (perda no transporte, crédito presumido, devolução, recusa), a nota não muda: registra-se um evento, e a apuração o lê.

## Três regras de leitura

1. **Data de produção não é data de obrigação.** A NT diz que a data é a da disponibilidade do serviço; a obrigação e o prazo seguem a legislação.
2. **Registro desde janeiro de 2026.** A NT liga o registro correto à dispensa de recolhimento de 2026. Ela cita "art. 348, § 1º, da Emenda Constitucional"; o dispositivo deve ser o da LC 214 (erro de remissão provável).
3. **Um evento por envio.** A NT orienta não montar lote com os eventos da reforma. Autorização na SVRS, salvo o 211122 (Ambiente Nacional).

## Os eventos

**Emitente**
| Código | Para que serve | Efeito | Disponível |
|---|---|---|---|
| 110300 | Vincular transação de pagamento a nota autorizada (split) | prepara o split | 14/12/2026 (NT 2026.006) |
| 112110 | Informar pagamento integral para liberar o crédito presumido do adquirente | libera crédito | **só em 2028** |
| 112120 | Importação em ALC ou ZFM não convertida em isenção | mantém o tributo | já existente |
| 112124 | Bem não internalizado em área incentivada | tributação regular | 05/04/2027 |
| 112130 | Perda, roubo ou furto no transporte contratado pelo fornecedor (CIF) | estorno de crédito | já existente |
| 112140 | Fornecimento não realizado com pagamento antecipado | reverte a antecipação | já existente |
| 112150 | Nova data de previsão de entrega (até 3 meses da emissão) | move o débito de mês | já existente |
| 112160 | Ligar notas de pagamento antecipado (ND 06) às de fornecimento | abate a antecipação | 05/04/2027 |

**Destinatário ou adquirente**
| Código | Para que serve | Efeito | Disponível |
|---|---|---|---|
| 211110 | Pedir crédito presumido (cCredPres que só vai por evento) | crédito | já existente |
| 211114 / 211118 | Estornar crédito presumido pedido na nota / pelo 211110 | estorno | 05/04/2027 |
| 211122 | Crédito de CBS (igual ao PIS/Cofins) em devolução recebida a partir de 2027 de venda anterior | crédito | **18/01/2027** |
| 211124 | Perda no transporte contratado pelo adquirente (FOB) | estorno | já existente |
| 211128 | Aceite de débito por nota de crédito (tipos 01 e 04) | débito | já existente |
| 211130 | Imobilização de item (marca prazo de ressarcimento) | informativo | já existente |
| 211134 | Aceite de crédito por nota de débito; **exigido para a ND 09** | crédito | **18/01/2027** |
| 211140 / 211144 | Crédito de combustível e seu estorno; IBS zero antes de 2029 | crédito | já existente / 05/04/2027 |
| 211150 / 211154 / 211158 | Crédito de bens que dependem da atividade e estornos | crédito / estorno | já existente / 05/04/2027 |
| 211170 | IBS na entrada de bem em área incentivada | lançamento | **só em 2029** |
| 211180 | Percentual de cada ente na compra de consórcio público | rateio | 05/04/2027 |
| 211190 | Estorno de crédito genérico (valor a maior, destinatário errado, outros) | estorno | 05/04/2027 |
| 212110 / 212120 | Sucessora aceita ou não a transferência de crédito de IBS / CBS | crédito | já existentes |

**Fisco**
| Código | Para que serve | Disponível |
|---|---|---|
| 412120 / 412130 | Deferir transferência de crédito na sucessão | já existentes |
| 412140 | Tributação do Simples Nacional (automático) | sem data |
| 412150 / 412154 | Apresentação e conclusão do desembaraço em área incentivada (só AC, AM, AP, RO, RR) | **18/01/2027** |

**Cancelamento (110001):** pelo mesmo autor, só para 112120, 112124, 112130, 112140, 112160, 211122, 211124, 211130, 211158, 211170, 211190, 412150 e 412154. Os pedidos de crédito que não se cancelam (211110, 211140, 211150) se corrigem pelo estorno próprio.

Regras: [EVT-RTC-LOTE1-2027-01-18](../rules/EVT-RTC-LOTE1-2027-01-18.md), [EVT-RTC-LOTE2-2027-04-05](../rules/EVT-RTC-LOTE2-2027-04-05.md), [EVT-112110-SO-2028](../rules/EVT-112110-SO-2028.md), [EVT-211170-SO-2029](../rules/EVT-211170-SO-2029.md), [EVT-COMBUSTIVEL-IBS-ZERO-ATE-2028](../rules/EVT-COMBUSTIVEL-IBS-ZERO-ATE-2028.md), [EVT-110001-CANCELAVEIS](../rules/EVT-110001-CANCELAVEIS.md).

## Pontos abertos

- **Cancelar o 110300 e o 412140.** As NTs 2026.006 e 2026.005 mandam usar o 110001; a lista do 110001 na NT 2026.011 não os inclui.
- **ND 09 sem o 211134.** A nota de débito 09 existe desde 14/12/2026; o aceite exigido para ela só a partir de 18/01/2027.
- **Datas dos eventos já existentes.** O histórico da NT não dá data própria às atualizações.
- **Efeito de alguns eventos na apuração** (112120, 112124, 112140, 211124, 211170, 211180, 412154): a NT descreve a função, não o lançamento. O que está na coluna Efeito para eles é leitura desta base.

## Manifestação do destinatário (Ato 12)

Ciência em até 10 dias; confirmação, operação não realizada ou desconhecimento em até 90 dias da autorização. Depois da confirmação, o fornecedor não emite NF-e de crédito por cancelamento ([ATO12-MANIFESTACAO-DESTINATARIO](../rules/ATO12-MANIFESTACAO-DESTINATARIO.md)).

## Quando isto importa na prática

No crédito presumido (que código vai na nota e qual vai por evento), na devolução de vendas de 2026 recebida em 2027 (211122), na perda de mercadoria e no pagamento antecipado. O ERP precisa emitir e receber eventos, não só notas.

## Relacionados

- [notas-de-debito-credito-e-ajuste.md](notas-de-debito-credito-e-ajuste.md)
- [vinculacao-ao-pagamento-split-no-documento.md](vinculacao-ao-pagamento-split-no-documento.md)
