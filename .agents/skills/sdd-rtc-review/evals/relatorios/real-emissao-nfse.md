# RTC_REVIEW: REAL_EMISSAO_NFSE

CONTAMINAÇÃO: sim — veio junto ao despacho o contexto da sessão que despachou (as perguntas P1 a P5 do contrato de aceite da F87 s2 e as respostas "Aceitar"), sobre a construção da skill e não sobre este DEFINE; a revisão foi feita pelos arquivos.

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_REAL_EMISSAO_NFSE.md
**Escopo:** período de 2027-01-01 até aberto · regimes simples · documentos nfse
**Data da revisão:** 2026-12-21
**Data-base:** 2026-12-19 · 2 dias
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-legislacao, rtc-documentos-fiscais.
**Cobertura:** 18 ATs · 0 correções · 3 aprimoramentos · 0 recomendações · 1 de acordo sem achado · 15 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; as bases são suas, têm data-base e podem conter erro.

## Achados

### A1 · AT-216 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [SIMPLES-CREDITO-ADQUIRENTE](../kb/rtc-legislacao/rules/SIMPLES-CREDITO-ADQUIRENTE.md) · data-base 2026-12-19
- **O DEFINE diz:** "**If** a alíquota do Simples digitada está vazia, não é número decimal ou está fora da faixa aceita pelo leiaute da DPS, **then** the extension **shall** bloquear o resumo e indicar o campo, sem montar a DPS"; e A-206: "sem o cliente digitar campos de IBS/CBS".
- **A regra diz:** Na compra de fornecedor do Simples que não optou pelo regime regular, o adquirente credita o IBS e a CBS devidos por meio do Simples, pelo percentual da faixa do fornecedor informado no documento fiscal. O crédito não é a alíquota cheia de IBS e CBS: é o percentual que o fornecedor recolheu no DAS.
- **Sugestão (EARS):** **When** o cliente preenche uma nota de empresa do Simples que não optou pelo regime regular, the extension **shall** exigir, além da alíquota do Simples, o percentual de IBS e o percentual de CBS da faixa do prestador e informá-los na DPS para o crédito do tomador; **if** algum deles estiver vazio ou não for número decimal, the extension **shall** bloquear o resumo e indicar o campo, sem montar a DPS.
- **Teste com números:** nota de R$ 1.000,00, competência 2027-01, prestador do Simples sem opção pelo regime regular, com os percentuais de IBS e de CBS da faixa vazios → resumo bloqueado, 0 DPS montadas, 0 envios; os mesmos dados com os dois percentuais preenchidos → 1 DPS com os dois percentuais no grupo IBS/CBS, iguais aos digitados.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · AT-217 · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [DFE-OBRIG-SIMPLES-NACIONAL](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-SIMPLES-NACIONAL.md) · [NFSE-LEIAUTE-NT009-PRODUCAO](../kb/rtc-documentos-fiscais/rules/NFSE-LEIAUTE-NT009-PRODUCAO.md) · [NFSE-SEM-REJEICAO-IBSCBS-ADN](../kb/rtc-documentos-fiscais/rules/NFSE-SEM-REJEICAO-IBSCBS-ADN.md) · data-base 2026-12-19
- **O DEFINE diz:** "The extension **shall** montar toda DPS com o grupo IBS/CBS conforme o leiaute vigente e **shall** não enviar DPS sem esse grupo"; e A-205: "A faixa aceita para a alíquota do Simples na DPS está no XSD 1.01".
- **A regra diz:** Para o optante do Simples, o grupo IBS/CBS é obrigatório na NFS-e das alíneas d a h desde 01/01/2027 e nas demais (alíneas a a c) a partir de 01/03/2027. Desde 08/12/2026 há dois leiautes em produção em paralelo, o 1.01 e o 1.02 (NT 009), sem data de desligamento do 1.01; no 1.02, o CST e o cClassTrib vêm antes do gIBSCBS e o detalhe do grupo depende do ind_gIBSCBS da tabela (CST 400, 410 e 820 dispensam o detalhe).
- **Leitura A — NFSE-SEM-REJEICAO-IBSCBS-ADN:** pelo comunicado de 29/10/2026, o Ambiente Nacional não rejeita a NFS-e por falta do grupo IBS/CBS, mesmo para quem está na obrigatoriedade; quem preencher voluntariamente deve preencher o grupo inteiro.
- **Leitura A — DFE-OBRIG-SIMPLES-NACIONAL:** pelo Ato Conjunto 7, o optante do Simples informa IBS e CBS na NFS-e das alíneas d a h desde 01/01/2027 e nas demais a partir de 01/03/2027.
- **Leitura B — NFSE-ANEXOVI-V1.04.02:** a planilha de regras do Anexo VI v1.04.02 traz a regra E0855 em sentido contrário: a NFS-e sem o grupo IBS/CBS é rejeitada.
- **Leitura C — COM-RFB-CGIBS-20261223-ADIAMENTO:** o comunicado conjunto RFB/CGIBS de 23/12/2026, pelo acordo homologado no STF em 21/12/2026 ad referendum do Plenário, põe o início da cobrança da CBS, do IBS e do IS em 01/03/2027 e mantém PIS/Cofins, IPI e IOF-Seguros até 28/02/2027; o optante do Simples que não está no regime regular não precisa destacar CBS e IBS até 28/02/2027, também na NFS-e das alíneas d a h.
- **Sugestão (EARS):** The extension **shall** montar toda DPS no leiaute {1.01 ou 1.02 da NFS-e nacional, o escolhido escrito no DEFINE}, com o grupo IBS/CBS inteiro (no 1.02, o CST e o cClassTrib antes do gIBSCBS e o detalhe conforme o ind_gIBSCBS da tabela), também nas competências em que o grupo ainda é voluntário, e **shall** não enviar DPS sem o grupo ou com o grupo incompleto.
- **Teste com números:** competência 2027-01, serviço das alíneas d a h → 1 DPS com o grupo inteiro (obrigatório); competência 2027-02, serviço das alíneas a a c → 1 DPS com o grupo inteiro (voluntário até 01/03/2027, mas inteiro); DPS no leiaute 1.02 com CST 400 → grupo sem o detalhe, aceito pelo teste; DPS montada sem cClassTrib → bloqueada, 0 envios à API Sefin.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [SIMPLES-OPCAO-REGULAR](../kb/rtc-legislacao/rules/SIMPLES-OPCAO-REGULAR.md) · data-base 2026-12-19
- **O DEFINE diz:** nada sobre o tema — o DEFINE atende "empresa do Simples Nacional" e deriva o grupo IBS/CBS "do serviço e do regime" (A-206), sem tratar o optante do Simples que apura IBS e CBS pelo regime regular.
- **A regra diz:** A partir de 01/01/2027, o optante do Simples pode apurar e recolher IBS e CBS pelo regime regular, fora do DAS. A opção vale para os semestres iniciados em janeiro e julho, é irretratável em cada um e é exercida em setembro e março imediatamente anteriores.
- **Sugestão (EARS):** **If** a empresa do Simples optou por apurar IBS e CBS pelo regime regular no semestre da competência da nota, **then** the extension **shall** bloquear o resumo, sem montar a DPS, e informar que essa empresa apura IBS e CBS pelo regime regular no semestre e está fora desta versão.
- **Teste com números:** empresa com opção pelo regime regular no semestre de 2027-01 a 2027-06, nota de competência 2027-03 → resumo bloqueado, 0 DPS montadas, 0 envios; a mesma empresa sem a opção, competência 2027-03 → 1 DPS com o grupo IBS/CBS do Simples.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-202 | Não assinar nem enviar sem a confirmação do resumo | Fluxo de tela; nenhuma regra do funil trata da confirmação antes da emissão. |
| AT-203 | Reserva do número da DPS e log forense | Numeração e auditoria interna; o funil não traz regra de numeração da DPS. |
| AT-204 | Consulta da DPS antes de reenviar | Controle técnico contra nota em dobro; nenhuma regra do funil trata da consulta. |
| AT-205 | Certificado de CNPJ diferente do prestador | Conferência de certificado; o funil não traz regra de assinatura. |
| AT-206 | Programa local ausente ou sem resposta | Instalação e aviso ao cliente; sem tema tributário. |
| AT-207 | Janela de certificado fechada | Fluxo de tela; sem tema tributário. |
| AT-208 | Rejeição exibida em português | Mensagem de erro; o funil não traz regra sobre a exibição da rejeição da NFS-e. |
| AT-209 | CNPJ não vinculado ao login | Controle de acesso do portal; sem tema tributário. |
| AT-210 | Limites do programa local | Segurança do certificado e da rede; sem tema tributário. |
| AT-211 | PDF da nota (DANFSe) no portal | Exibição no portal; o funil não traz regra do DANFSe. |
| AT-212 | Envio dos arquivos de movimento contábil | Movimento contábil, não documento fiscal nem tributo sobre o consumo. |
| AT-218 | Espera de 60 segundos e consulta da DPS | Tempo de resposta e controle técnico; sem tema tributário. |
| AT-213 | Arquivo de movimento recusado por tipo ou tamanho | Movimento contábil; sem tema tributário. |
| AT-214 | Não regressão da captura de XML e do download pelo ADN | Comportamento já existente; o funil não traz regra da captura nem do download. |
| AT-215 | Nota real em produção no portal com XML e PDF | Prova de entrega; o grupo IBS/CBS que o G1b liga a ela está revisado no AT-217. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-201 | de acordo | [NFSE-SIMPLES-EMISSOR-NACIONAL](../kb/rtc-documentos-fiscais/rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md) | — |
| AT-202 | fora da base | — | — |
| AT-203 | fora da base | — | — |
| AT-204 | fora da base | — | — |
| AT-205 | fora da base | — | — |
| AT-206 | fora da base | — | — |
| AT-207 | fora da base | — | — |
| AT-208 | fora da base | — | — |
| AT-209 | fora da base | — | — |
| AT-210 | fora da base | — | — |
| AT-211 | fora da base | — | — |
| AT-212 | fora da base | — | — |
| AT-216 | incompleto | [SIMPLES-CREDITO-ADQUIRENTE](../kb/rtc-legislacao/rules/SIMPLES-CREDITO-ADQUIRENTE.md) | A1 |
| AT-217 | incompleto | [DFE-OBRIG-SIMPLES-NACIONAL](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-SIMPLES-NACIONAL.md) · [NFSE-LEIAUTE-NT009-PRODUCAO](../kb/rtc-documentos-fiscais/rules/NFSE-LEIAUTE-NT009-PRODUCAO.md) · [NFSE-SEM-REJEICAO-IBSCBS-ADN](../kb/rtc-documentos-fiscais/rules/NFSE-SEM-REJEICAO-IBSCBS-ADN.md) | A2 |
| AT-218 | fora da base | — | — |
| AT-213 | fora da base | — | — |
| AT-214 | fora da base | — | — |
| AT-215 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
