# Notas de débito, de crédito e de ajuste

> **O que é:** as NF-e que não registram um fornecimento, mas mexem no débito ou no crédito de IBS e CBS de uma operação já feita: complementar, ajuste, devolução, nota de crédito (finNFe 5) e nota de débito (finNFe 6), cada uma com seus tipos.
> **Fonte:** NT 2025.002 v1.61 (B25, B25.1, B25.2, UB14-60 a 80, VC01 a VC04); Ato Conjunto 12, arts. 5º a 10 e 198 a 202; NT 009 da NFS-e — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** schema em produção desde 2026-12-14; Ato 12 publicado em 2026-12-14.

## Por que isto existe

Com crédito amplo e apuração assistida, todo acerto depois da venda tem de virar documento, senão a apuração do comprador e a do vendedor não batem. Débito e crédito são vistos **do lado do emitente**: a nota de débito aumenta o débito de quem emite; a de crédito, o crédito.

## finNFe

1 normal · 2 complementar · 3 ajuste · 4 devolução · 5 nota de crédito · 6 nota de débito. Complementar e ajuste são casos especiais de débito. A nota de crédito só sai como entrada; a de débito, só como saída. Nota de débito ou de crédito leva só IBS e CBS (B25-80, 1001), com exceções (crédito 03, 04 e 06; débito 07 e 09; débito 06 com PIS e COFINS em 2026).

## Nota de débito (tpNFDebito)

| Tipo | Uso | cClassTrib | Situação |
|---|---|---|---|
| 01 | Transferência de créditos para cooperativas | 800002 | ativo |
| 02 | Anulação de crédito por saídas imunes ou isentas | 811001 | ativo |
| 03 | Débitos de notas não processadas na apuração | 811002 | **bloqueado** (1289) |
| 04 | Multa e juros (data = data do pagamento) | livre | ativo |
| 05 | Transferência de crédito na sucessão | 800001 | ativo |
| 06 | Pagamento antecipado (data = data do pagamento) | livre | ativo |
| 07 | Perda em estoque (perecimento, perda, furto, roubo) | 410029 ou 410030 | ativo; dPerda e indRefPerda |
| 08 | Desenquadramento do Simples | 811003 | **bloqueado** (1289) |
| 09 | Retorno por recusa parcial na entrega (emitida pelo destinatário) | livre | novo em 14/12/2026; aceite 211134 só em 18/01/2027 |

Regra: [NFE-TPNFDEBITO-03-08-BLOQUEADOS](../rules/NFE-TPNFDEBITO-03-08-BLOQUEADOS.md).

## Nota de crédito (tpNFCredito)

| Tipo | Uso | cClassTrib | Situação |
|---|---|---|---|
| 01 | Multa e juros (alternativa do adquirente se o fornecedor não emite a de débito) | livre | exige nota referenciada |
| 02 | Crédito presumido de IBS sobre saldo devedor na ZFM | 810001 | **só a partir de 2029** |
| 03 | Retorno por recusa total ou destinatário não localizado | livre | |
| 04 | Redução de valores ou quantidades | livre | exige nota referenciada; aceite do adquirente |
| 05 | Transferência de crédito na sucessão | 800001 | |
| 06 | Retorno por recusa parcial na entrega | livre | referência no item |

Regra: [NFE-TPNFCREDITO-02-ZFM-2029](../rules/NFE-TPNFCREDITO-02-ZFM-2029.md).

## O que o Ato 12 acrescenta

- **NF-e de débito (art. 6º):** perda de bem do estoque que gerou crédito, ou roubo e furto do imobilizado (o adquirente é emitente **e** destinatário; no imobilizado, débito proporcional à vida útil restante); devolução registrada pelo adquirente; ajustes de débito.
- **NF-e de crédito (art. 7º):** cancelamento da operação; devolução quando o adquirente não emite NF-e; crédito presumido da ZFM; redução de valores; ajuste de crédito.
- **Vedação:** sem NF-e de crédito por cancelamento depois que o destinatário registrou a Confirmação da Operação (art. 8º, § 2º).
- **Aceite:** na redução de valores que reduz tributo creditado, o crédito do fornecedor depende do Aceite de Débito do adquirente (art. 10) ([ATO12-CREDITO-REDUCAO-ACEITE](../rules/ATO12-CREDITO-REDUCAO-ACEITE.md)).
- **Complementar (art. 5º):** acréscimo de valor ou de tributo.
- **Ajustes (arts. 198 a 202), por NF-e ou NFS-e:** anulação de crédito por imune ou isenta (até o último dia útil do mês seguinte, emitente e destinatário iguais); sucessão (emitente = sucedida); cooperativa (emitente = cooperado); crédito da sucessora quando a sucedida está baixada ou inapta.
- **Dívida ativa (art. 204):** depois da inscrição, nada se cancela, substitui ou complementa ([ATO12-SEM-CANCELAR-APOS-DIVIDA-ATIVA](../rules/ATO12-SEM-CANCELAR-APOS-DIVIDA-ATIVA.md)).

## Referência à nota original

- **Cabeçalho (NFref):** exigido na complementar e nas notas de crédito 01, 03 e 04; uma ocorrência só.
- **Item (DFeReferenciado, VC01):** exigido nas notas de débito 03, 04 e 09, na de crédito 06, na saída de bem móvel usado e no estorno de crédito. Mais de uma ocorrência só na ND 07.
- **Devolução:** no cabeçalho **ou** no item, nunca nos dois ([NFE-DEVOLUCAO-REFERENCIA](../rules/NFE-DEVOLUCAO-REFERENCIA.md)).
- A partir de 26/04/2027, devolução não pode referenciar nota cancelada, de devolução, de crédito ou de débito (3VC02-20, 1344).

## Nota de ajuste (finNFe 3)

Não pode trazer o grupo IBSCBS (UB12-05, 1307). A regra está na etapa de 26/04/2027, mas o texto ainda diz "implementação futura para produção" — ver Conflitos no [index.md](../index.md).

## Na NFS-e

A NT 009 cria as notas de ajuste com `finNFSe`, os tipos `tpNFSeDebito` 01 a 06 (mesmos significados dos tipos 01 a 06 da NF-e) e `tpNFSeCredito` 01 e 05. A própria NT avisa que essas regras "ainda estão em evolução".

## Quando isto importa na prática

Na devolução e na recusa de mercadoria, na perda de estoque, na multa e nos juros cobrados à parte, no pagamento antecipado e nas reorganizações societárias. O cClassTrib de cada tipo é obrigatório (UB14-60 a 80); usar classificação genérica dá rejeição 1200, 1201 ou 1202.

## Relacionados

- [../patterns/emitir-nota-de-debito-credito-ou-ajuste.md](../patterns/emitir-nota-de-debito-credito-ou-ajuste.md)
- [eventos-da-rtc-na-nfe.md](eventos-da-rtc-na-nfe.md)
