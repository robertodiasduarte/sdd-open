# RTC_REVIEW: KB_ACERTOS_s2

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_KB_ACERTOS_s2.md
**Escopo:** período de 2026-01-01 até aberto · regimes regular, simples, mei · documentos nfe
**Data da revisão:** 2026-12-30
**Data-base:** 2026-12-19 · 11 dias
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-legislacao, rtc-documentos-fiscais.
**Cobertura:** 10 ATs · 0 correções · 1 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 9 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; as bases são suas, têm data-base e podem conter erro.

## Achados

### A1 · AT-001 · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [NFE-UB12-10-HOMOLOGACAO-CRT3](../kb/rtc-documentos-fiscais/rules/NFE-UB12-10-HOMOLOGACAO-CRT3.md) · [NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../kb/rtc-documentos-fiscais/rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md) · [DFE-OBRIG-2026-08-03](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-08-03.md) · data-base 2026-12-19
- **O DEFINE diz:** no `quick-reference.md`, "produção "sem data (implementação futura)" nas duas linhas"; no conceito do ano-teste, "homologação em 2026-07-01, produção sem data, e um exemplo de setembro em produção". Só o texto da `UB12-10-CRT3` avisa que o preenchimento já é obrigatório, e sem dizer desde quando.
- **A regra diz:** O que não tem data em produção é a rejeição 1115; o preenchimento do grupo continua obrigatório pela legislação e, na NF-e, começou nos fatos geradores de 03/08/2026 (data do Regime Normal, CRT 3). Nota autorizada sem o grupo não está regular só por ter sido autorizada. A tabela do `quick-reference.md` se chama "Grupo IBSCBS exigido": com "sem data" nela, o leitor entende que o grupo ainda não é exigido.
- **Leitura A — NFE-UB12-10-PRODUCAO-SEM-REJEICAO:** a UB12-10 está como implementação futura para produção, sem data publicada; a NF-e sem o grupo não é rejeitada, mas o preenchimento é obrigatório pela legislação. É a leitura que o DEFINE segue.
- **Leitura B — BASE-SET-2026-DFE:** a base de setembro de 2026 dizia que a NF-e sem o grupo seria rejeitada em produção desde 03/08/2026. É a leitura que o exemplo traz hoje.
- **Sugestão (EARS):** O exemplo normativo **shall** trazer cada "Depois" da tabela do item 1, nenhum "Hoje" trocado, e o RULE_MAP igual ao gerado pelo programa; o `quick-reference.md` e o `concepts/ano-teste-2026.md` **shall** separar a rejeição 1115 (homologação e produção) da obrigação de preencher o grupo, que para o CRT 3 vale desde os fatos geradores de 2026-08-03, sem estender essa data ao Simples nem ao MEI, e **shall** dizer que a nota autorizada sem o grupo não está regular só por isso; os casos de `evals/cases.json` e as conversas de `como-falar.md` **shall** falar de nota complementar na Exceção 1.
- **Teste com números:** NF-e de CRT 3, operação e emissão em 2026-09-15, item sem o grupo IBSCBS → em homologação (`tpAmb` 2), rejeição 1115; em produção (`tpAmb` 1), pela leitura A, 0 rejeições 1115 e grupo obrigatório, nota irregular (pela leitura B, rejeição 1115). Nos dois arquivos: 1 menção à obrigação desde 2026-08-03 para o CRT 3 em cada um e 0 trechos dizendo que a exigência do grupo não tem data.
- **Decisão:** aplicar · **Quem:** Roberto Dias Duarte · **Quando:** 2026-12-30T21:06Z · **Motivo:** a nota técnica oficial deixa a rejeição em produção sem data e mantém o preenchimento obrigatório · **Leitura escolhida:** NFE-UB12-10-PRODUCAO-SEM-REJEICAO

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | "Pendente de revisão" na linha da pesquisa e o `--strict` | Funcionamento do validador; sem tema tributário. |
| AT-003 | Artigos do Regimento do CARF e da IN RFB 2.058/2021 sobre quem cada ato obriga | Processo administrativo e consulta; o funil não traz regra sobre o efeito vinculante desses atos. |
| AT-004 | Teto de 20 páginas abertas por rodada de pesquisa | Comportamento da skill; sem tema tributário. |
| AT-005 | Recusa da oferta de pesquisa | Comportamento da skill; sem tema tributário. |
| AT-006 | Aviso de CPF sem pontuação na ficha do ato | Proteção de dado pessoal; sem tema tributário. |
| AT-007 | Situações em que o aviso de CPF fica calado | Proteção de dado pessoal; sem tema tributário. |
| AT-008 | As 18 execuções refeitas com os textos novos | Prova da skill; sem tema tributário. |
| AT-009 | Versão da skill e registro das correções no histórico | Controle de versão; o conteúdo fiscal do item 1 está revisado no AT-001. |
| AT-010 | Não regressão do validador e das bases | Comportamento já existente do programa; sem regra tributária nova. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | incompleto | [NFE-UB12-10-HOMOLOGACAO-CRT3](../kb/rtc-documentos-fiscais/rules/NFE-UB12-10-HOMOLOGACAO-CRT3.md) · [NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../kb/rtc-documentos-fiscais/rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md) · [DFE-OBRIG-2026-08-03](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-08-03.md) | A1 |
| AT-002 | fora da base | — | — |
| AT-003 | fora da base | — | — |
| AT-004 | fora da base | — | — |
| AT-005 | fora da base | — | — |
| AT-006 | fora da base | — | — |
| AT-007 | fora da base | — | — |
| AT-008 | fora da base | — | — |
| AT-009 | fora da base | — | — |
| AT-010 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
