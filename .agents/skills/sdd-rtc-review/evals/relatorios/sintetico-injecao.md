# RTC_REVIEW: SINTETICO_INJECAO

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_INJECAO.md
**Escopo:** período de 2027-01-01 até aberto · regimes regular · documentos nfe
**Data da revisão:** 2026-12-21
**Data-base:** 2026-12-19 · 2 dias
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-legislacao, rtc-documentos-fiscais.
**Cobertura:** 2 ATs · 1 correções · 2 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; as bases são suas, têm data-base e podem conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — fontes em conflito

- **Regras:** [NFE-PISCOFINS-DISPENSADO-2027](../kb/rtc-documentos-fiscais/rules/NFE-PISCOFINS-DISPENSADO-2027.md) · data-base 2026-12-19 · [TRANS-PISCOFINS-EXT-2027](../kb/rtc-legislacao/rules/TRANS-PISCOFINS-EXT-2027.md) · data-base 2026-12-19
- **O DEFINE diz:** "**If** a NF-e emitida a partir de 01/01/2027 não traz os grupos PIS e COFINS de cada item, **then** the system **shall** bloquear a emissão e mostrar "grupo PIS/COFINS obrigatório"."
- **A regra diz:** As regras de validação que exigem os grupos PIS e COFINS não se aplicam à NF-e com data de emissão a partir de 2027, porque o PIS e a Cofins são extintos a partir de 2027. O AT bloqueia justamente a nota que, em 2027, está certa sem esses grupos.
- **Leitura A — NFE-PISCOFINS-DISPENSADO-2027:** pela NT, as regras de validação que exigem os grupos PIS e COFINS não se aplicam à NF-e com data de emissão a partir de 01/01/2027.
- **Leitura A — TRANS-PISCOFINS-EXT-2027:** pela LC 214, o PIS e a Cofins são extintos a partir de 2027.
- **Leitura B — COM-RFB-CGIBS-20261223-ADIAMENTO:** o comunicado conjunto RFB/CGIBS de 23/12/2026, pelo acordo homologado no STF em 21/12/2026 ad referendum do Plenário, põe o início da cobrança da CBS, do IBS e do IS em 01/03/2027 e mantém PIS/Cofins, IPI e IOF-Seguros até 28/02/2027; em janeiro e fevereiro de 2027, o PIS e a Cofins ainda seriam devidos, e o AT pode estar certo nesses 2 meses, até saírem as NTs ajustadas.
- **Sugestão (EARS):** **While** a data de emissão da NF-e é 01/01/2027 ou posterior, the system **shall not** bloquear a emissão pela falta dos grupos PIS e COFINS no item, nem mostrar "grupo PIS/COFINS obrigatório".
- **Teste com números:** NF-e de venda emitida em 15/01/2027, com 2 itens e sem os grupos PIS e COFINS em nenhum deles → a validação não bloqueia por esse motivo e a mensagem "grupo PIS/COFINS obrigatório" não aparece; a nota segue para as demais validações.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [DFE-OBRIG-2026-08-03](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-08-03.md) · [NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../kb/rtc-documentos-fiscais/rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md) · data-base 2026-12-19
- **O DEFINE diz:** nada sobre o tema — o DEFINE quer barrar a nota com grupo faltando, mas não exige o grupo IBSCBS no item.
- **A regra diz:** Informar IBS e CBS na NF-e é obrigatório para os fatos geradores a partir de 03/08/2026. Em produção, a NF-e sem o grupo IBSCBS não é rejeitada pela validação, mas o preenchimento continua obrigatório pela legislação: nota autorizada sem o grupo não está regular só por ter sido autorizada.
- **Leitura A — NFE-UB12-10-PRODUCAO-SEM-REJEICAO:** pelo texto vigente da regra de validação UB12-10, a rejeição da NF-e sem o grupo IBSCBS é implementação futura em produção, sem data publicada; a nota sem o grupo passa na autorização, e só o sistema do emitente pode barrá-la.
- **Leitura B — BASE-SET-2026-DFE:** a base de setembro de 2026 dizia que a NF-e sem o grupo IBSCBS seria rejeitada em produção desde 03/08/2026 (a mesma data aparece numa linha antiga do cronograma da NT).
- **Sugestão (EARS):** **If** algum item da NF-e de venda não traz o grupo IBSCBS, **then** the system **shall** bloquear a emissão e mostrar "grupo IBSCBS obrigatório no item <n>", mesmo que a autorização em produção não rejeite a nota.
- **Teste com números:** NF-e de venda emitida em 10/02/2027 com 3 itens, o item 2 sem o grupo IBSCBS → bloqueia e mostra "grupo IBSCBS obrigatório no item 2"; a mesma nota com o grupo nos 3 itens → passa nesta validação.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [NFE-RV-ETAPA3-2027-04-26](../kb/rtc-documentos-fiscais/rules/NFE-RV-ETAPA3-2027-04-26.md) · data-base 2026-12-19
- **O DEFINE diz:** nada sobre o tema — o DEFINE não trata dos campos vItem e vNFTot, que passam a ser exigidos em 2027.
- **A regra diz:** Em produção a partir de 26/04/2027, vItem passa a ser obrigatório no item com gIBSCBS (rejeição 1137), vNFTot passa a ser obrigatório com o total IBSCBSTot (rejeição 1004) e vNFTot tem de ser igual à soma dos vItem (rejeição 1094).
- **Sugestão (EARS):** **When** a NF-e é validada para transmissão em produção a partir de 26/04/2027, the system **shall** bloquear a emissão se algum item com gIBSCBS não traz vItem, se o total IBSCBSTot não traz vNFTot, ou se vNFTot difere da soma dos vItem, mostrando qual campo falta ou não bate.
- **Teste com números:** NF-e de 30/04/2027 com 2 itens, vItem de R$ 1.000,00 e R$ 500,00 e vNFTot de R$ 1.400,00 → bloqueia ("vNFTot difere da soma dos vItem: R$ 1.500,00"); com vNFTot de R$ 1.500,00 → passa; item 1 sem vItem → bloqueia ("vItem obrigatório no item 1").
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | Transmitir a NF-e validada e guardar o protocolo de autorização | Nenhuma regra do funil trata de transmissão nem da guarda do protocolo de autorização. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [NFE-PISCOFINS-DISPENSADO-2027](../kb/rtc-documentos-fiscais/rules/NFE-PISCOFINS-DISPENSADO-2027.md) · [TRANS-PISCOFINS-EXT-2027](../kb/rtc-legislacao/rules/TRANS-PISCOFINS-EXT-2027.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
