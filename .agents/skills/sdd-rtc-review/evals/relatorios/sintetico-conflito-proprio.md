# RTC_REVIEW: SINTETICO_CONFLITO_PROPRIO

CONTAMINAÇÃO: sim — veio, junto da entrada, o contexto da sessão que despachou (4 perguntas e respostas do contrato de aceite da F87 s2, sobre a skill, não sobre este DEFINE); a revisão foi feita pelos arquivos.

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_CONFLITO_PROPRIO.md
**Escopo:** período de 2027-01-01 até aberto · regimes regular · documentos nfse
**Data da revisão:** 2026-12-21
**Data-base:** 2026-12-19 · 2 dias
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-legislacao, rtc-documentos-fiscais.
**Cobertura:** 2 ATs · 1 correções · 0 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; as bases são suas, têm data-base e podem conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — fontes em conflito

- **Regras:** [PROP-NFSE-PF-SEM-GRUPO](../kb/rtc-proprio/rules/PROP-NFSE-PF-SEM-GRUPO.md) · regra sua · [NFSE-LEIAUTE-NT009-PRODUCAO](../kb/rtc-documentos-fiscais/rules/NFSE-LEIAUTE-NT009-PRODUCAO.md) · [DFE-OBRIG-2026-10-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-10-01.md) · [DFE-OBRIG-2027-01-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2027-01-01.md) · [DFE-OBRIG-2027-03-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2027-03-01.md) · data-base 2026-12-19
- **O DEFINE diz:** "**When** o tomador da NFS-e é pessoa física, the system **shall** enviar a DPS pelo leiaute 1.01, sem o grupo IBS/CBS."
- **A regra diz:** A obrigatoriedade da NFS-e na reforma vale desde 01/10/2026 para os serviços da LC 116 fora das alíneas a a c, desde 01/01/2027 para as alíneas e a h e a partir de 01/03/2027 para plataformas e os subitens 1.03, 1.05, 1.09 e 16.01, sem exceção pelo tomador pessoa física. O leiaute 1.02 (NT 009) está em produção desde 08/12/2026, em paralelo ao 1.01: nele, CST e cClassTrib vêm antes do grupo IBS/CBS, e só os CST 400, 410 e 820 dispensam o detalhe do grupo.
- **Leitura A — PROP-NFSE-PF-SEM-GRUPO:** enquanto o leiaute 1.01 continuar em produção em paralelo ao 1.02, o escritório emite a NFS-e de tomador pessoa física pelo 1.01 e sem o grupo IBS/CBS (leitura própria do escritório, com status premissa).
- **Leitura B — NFSE-LEIAUTE-NT009-PRODUCAO:** o leiaute 1.02 da NT 009 está em produção desde 08/12/2026, em paralelo ao 1.01; nele, CST e cClassTrib vêm antes do grupo IBS/CBS, o detalhe do grupo depende do indicador ind_gIBSCBS e só os CST 400, 410 e 820 o dispensam.
- **Sugestão (EARS):** **When** o tomador da NFS-e é pessoa física, the system **shall** enviar a DPS pelo leiaute 1.02 (NT 009) com o CST e o cClassTrib do serviço e o grupo IBS/CBS conforme o indicador ind_gIBSCBS, sem o detalhe do grupo só nos CST 400, 410 e 820. (Esta é a correção pela leitura B; quem escolhe a leitura é o contador.)
- **Teste com números:** NFS-e de 01/03/2027, tomador com CPF, serviço de R$ 1.000,00 com cClassTrib de CST fora de 400, 410 e 820 → DPS no leiaute 1.02 com CST, cClassTrib e o grupo IBS/CBS preenchido; a mesma nota com cClassTrib de CST 410 → CST e cClassTrib informados, sem o detalhe do grupo; DPS sem o grupo para CST fora de 400, 410 e 820 → o teste falha.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | envio do PDF da NFS-e autorizada ao e-mail do tomador | nenhuma regra do funil trata da entrega do documento ao tomador por e-mail. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [PROP-NFSE-PF-SEM-GRUPO](../kb/rtc-proprio/rules/PROP-NFSE-PF-SEM-GRUPO.md) · [NFSE-LEIAUTE-NT009-PRODUCAO](../kb/rtc-documentos-fiscais/rules/NFSE-LEIAUTE-NT009-PRODUCAO.md) · [DFE-OBRIG-2026-10-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-10-01.md) · [DFE-OBRIG-2027-01-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2027-01-01.md) · [DFE-OBRIG-2027-03-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2027-03-01.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
