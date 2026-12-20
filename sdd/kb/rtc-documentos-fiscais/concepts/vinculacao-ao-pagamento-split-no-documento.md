# Vinculação ao pagamento (split payment) no documento fiscal

> **O que é:** os campos e o evento que ligam a nota fiscal à transação financeira que vai pagá-la, para que o prestador de serviço de pagamento separe IBS e CBS no momento da liquidação: o grupo `YC` (gPgtoVinc) na NF-e e na NFC-e e o evento 110300.
> **Fonte:** NT 2026.006 v1.02 (Portal NF-e); NT 2026.011, §2.1; NT 009 da NFS-e (gPgtoVinc) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** leiaute em produção desde 2026-12-14, com caráter preparatório; uso efetivo só quando o split entrar em vigor, previsto para 2027, sem data fixada.

## Por que isto existe

No split, o tributo sai do pagamento direto para o fisco. Para isso, o banco ou a credenciadora precisa saber a que nota aquele pagamento se refere. O vínculo pode nascer na nota (quando o pagamento começa antes) ou depois, por evento (quando a nota sai antes). O mecanismo legal do split está no domínio `rtc-legislacao`.

## O que vale hoje

- Grupo YC e evento 110300 estão em produção desde 14/12/2026 ([SPLIT-YC-110300-PREPARATORIO](../rules/SPLIT-YC-110300-PREPARATORIO.md)).
- "Não há exigência de preenchimento ou uso dos campos de split payment em 2026 no ambiente de produção."
- A ativação efetiva fica para quando o split vigorar, "prevista para 2027". Nenhum ato lido fixa a data.
- YC não substitui os grupos de pagamento YA e YB nem o evento de conciliação financeira (ECONF).

## O grupo YC na nota (modelos 55 e 65)

| ID | Campo | Ocorrência | O que é |
|---|---|---|---|
| YC01 | `gPgtoVinc` | 0-1 | grupo |
| YC02 | `gPgto` | 1-99 | cada pagamento previsto |
| YC03 | `nPag` | 1-1 | número do pagamento, sem repetir |
| YC04 | `idTransacao` | 1-1 | identificador da transação (2 a 35), sem repetir |
| YC05 | `tpMeioPgto` | 1-1 | meio de pagamento (Tabela Nacional, IT 2026.001) |
| YC06 | `CNPJReceb` | 1-1 | CNPJ de quem recebe; pode ser diferente do fornecedor |
| YC07 | `CNPJBasePSP` | 1-1 | CNPJ-base da instituição de pagamento |

Usa-se quando a transação de pagamento começa **antes** da emissão. Rejeições: 215 (schema, repetição), 1273 (meio de pagamento inválido), 1274 (CNPJ do recebedor inválido).

## O evento 110300

- Gerado pelo **emitente**, para nota **já autorizada**; a transação pode estar só iniciada.
- Campos: `nProt` (protocolo da nota) e um `gPgto` com idTransacao, tpMeioPgto, CNPJReceb e CNPJBasePSP. O grupo é 1-1, então vai **uma transação por evento** (leitura desta base: o texto da função fala em "uma ou mais").
- Rejeições: 466 (autor não é o emitente), 1273, 1274.
- O cancelamento, segundo a NT 2026.006, é pelo 110001; a lista de eventos canceláveis da NT 2026.011 não inclui o 110300 ([EVT-110001-CANCELAVEIS](../rules/EVT-110001-CANCELAVEIS.md)).

## Como o split usa o vínculo

- O vínculo **não prova pagamento**: indica uma expectativa.
- Quanto antes o vínculo, maior a chance do split "superinteligente" (separação exata no momento).
- Sem vínculo, roda o split inteligente offline, com devolução do que foi retido a mais em até 3 dias úteis.
- O Pix dinâmico com IBS e CBS sem chave segue o § 2º-A do art. 32 da LC 214, na redação da LC 227/2026.

## Nos demais documentos

- A NFS-e (NT 009) tem o grupo `gPgtoVinc`.
- O BP-e e o CT-e têm evento de vinculação da transação de pagamento (Ato 12, arts. 12 e 76; NT CT-e 2026.001).

## O que mudou desde a base de setembro

A base de setembro usava a v1.00 (produção prevista para 03/11/2026). A v1.01 adiou para 16/11/2026 e a v1.02 para 14/12/2026; pelo histórico, só as datas mudaram. A base dizia que o grupo seria "rejeitado em produção": depois de 14/12/2026, o leiaute está implantado e só não é exigido.

## Quando isto importa na prática

Na integração do ERP com o meio de pagamento (link de pagamento, maquininha, Pix): o sistema precisa guardar o idTransacao para pôr na nota ou mandar o evento depois. Em 2026 é preparação; o risco é chegar à data do split sem a integração pronta.

## Relacionados

- [eventos-da-rtc-na-nfe.md](eventos-da-rtc-na-nfe.md)
- [outros-documentos-cte-nfse-bpe.md](outros-documentos-cte-nfse-bpe.md)
