# RTC_REVIEW: REAL_CREDITOS_CBS

CONTAMINAÇÃO: sim — veio junto do despacho o histórico da sessão que me despachou (as perguntas P1 a P5 sobre o contrato de aceite da F87 s2, com as respostas "Aceitar"); nada sobre este DEFINE. Revisei só pelos arquivos.

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_REAL_CREDITOS_CBS.md
**Escopo:** período de 2026-12-01 até aberto · regimes regular · documentos nfe, nfce
**Data da revisão:** 2026-12-21
**Data-base:** 2026-12-19 · 2 dias
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-legislacao, rtc-documentos-fiscais.
**Cobertura:** 23 ATs · 0 correções · 4 aprimoramentos · 1 recomendações · 0 de acordo sem achado · 19 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; as bases são suas, têm data-base e podem conter erro.

## Achados

### A1 · AT-005 · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [TRANS-DISPENSA-2026](../kb/rtc-legislacao/rules/TRANS-DISPENSA-2026.md) · data-base 2026-12-19
- **O DEFINE diz:** "the system **shall** mostrar (…) o aviso fixo (texto em Constraints, conferido caractere a caractere contra este DEFINE)"; o aviso: "Em 2026 a CBS está em teste: quem cumpre as obrigações acessórias não recolhe a CBS (…) (LC 214, art. 348, §1º; Decreto 12.955, art. 464, §1º)."
- **A regra diz:** A dispensa de recolher a CBS vale só para os fatos geradores de 2026 (vigência até 2026-12-31) e só para quem cumpre as obrigações acessórias; quem foi dispensado continua obrigado a PIS e Cofins. A regra localiza a dispensa na LC 214, art. 348, §§ 1º a 4º, e no Dec. 12.955, art. 583 — não no art. 464, § 1º, que o aviso cita.
- **Leitura A — TRANS-DISPENSA-2026:** a dispensa de 2026 alcança só quem cumpre as obrigações acessórias previstas na legislação (LC 214, art. 348, § 1º); é a leitura que a base adota.
- **Leitura B — RES-CGIBS-6-2026:** a Resolução CGIBS 6, art. 465, II, estende a dispensa do IBS também a quem está desobrigado de obrigações acessórias, extensão que a lei não traz.
- **Sugestão (EARS):** **While** o `pa` aberto no painel for de 2026, the system **shall** mostrar o aviso fixo de 2026, com a citação do Decreto conferida pela consultoria; **When** a equipe abre o painel de um `pa` de 2027 em diante, the system **shall** não mostrar o aviso de 2026 e mostrar "texto de <ano> ainda não revisado pela consultoria fiscal" até que o texto daquele ano, com a data de conferência, esteja gravado na constante única.
- **Teste com números:** fixture da amostra no `pa` 2026-12 (crédito a apropriar R$ 1.950,84, saldo credor R$ 0,00) → o aviso de 2026 aparece 1 vez, igual caractere a caractere; a mesma fixture gravada no `pa` 2027-01, sem texto de 2027 na constante → o aviso de 2026 aparece 0 vezes e "texto de 2027 ainda não revisado pela consultoria fiscal" aparece 1 vez, com os cartões iguais (R$ 1.950,84).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · AT-007 · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [DFE-OBRIG-2026-08-03](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-08-03.md) · [NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../kb/rtc-documentos-fiscais/rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md) · data-base 2026-12-19
- **O DEFINE diz:** "considerando em (b) só nota vigente com CBS destacado > 0 e emitida a partir da 1ª coleta da empresa"
- **A regra diz:** Informar IBS e CBS na NF-e e na NFC-e é obrigatório para os fatos geradores desde 03/08/2026. Em produção, a NF-e sem o grupo IBSCBS não é rejeitada, mas o preenchimento continua obrigatório pela legislação: a nota autorizada sem o grupo não está regular só por ter sido autorizada.
- **Leitura A — NFE-UB12-10-PRODUCAO-SEM-REJEICAO:** em produção a NF-e sem o grupo IBSCBS é autorizada (a rejeição é implementação futura); a nota de entrada sem CBS destacado de fornecedor obrigado ao destaque pode existir no lake, e a Receita não registra crédito dela. É a leitura que a base adota.
- **Leitura B — BASE-SET-2026-DFE:** a base de setembro dizia que a NF-e sem o grupo é rejeitada em produção desde 03/08/2026; por ela, essa nota não chega a existir e a lista nova fica sempre vazia.
- **Sugestão (EARS):** **When** uma coleta conclui, the system **shall** montar também a lista "a conferir" (e) com as NF-e e NFC-e de entrada vigentes, de emitente do regime normal, com fato gerador a partir de 03/08/2026 e emitidas a partir da 1ª coleta da empresa, sem CBS destacado, rotulada "nota sem CBS destacado: o crédito desta nota não aparece na Receita"; a lista (b) continua sem essas notas.
- **Teste com números:** fixture de controle `fake-` da empresa A com 4 notas de entrada: N1 de emitente do regime normal, fato gerador 10/12/2026, sem CBS → entra em (e); N2 igual a N1, mas cancelada → não entra; N3 de emitente do Simples, sem CBS → não entra; N4 do regime normal com CBS destacado de R$ 9,00 → não entra em (e). Resultado: (e) = 1 nota (N1) e (b) igual à de antes.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · AT-009 · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [TRANS-DISPENSA-2026](../kb/rtc-legislacao/rules/TRANS-DISPENSA-2026.md) · data-base 2026-12-19
- **O DEFINE diz:** "**shall** entregar a planilha e a versão para imprimir com 1 linha por nota do fornecedor, o total igual ao do painel e o rodapé de lei"; o rodapé: "Ano de teste da CBS: em 2026 o fornecedor que cumpre as obrigações acessórias está dispensado de recolher (…)"
- **A regra diz:** A dispensa de recolher a CBS vale só para os fatos geradores de 2026 (vigência até 2026-12-31) e só para quem cumpre as obrigações acessórias. O período do projeto é aberto a partir de 2026-12-01: o arquivo de um `pa` de 2027 sairia com um rodapé que a regra não sustenta.
- **Leitura A — TRANS-DISPENSA-2026:** a dispensa de 2026 alcança só quem cumpre as obrigações acessórias previstas na legislação (LC 214, art. 348, § 1º); é a leitura que a base adota.
- **Leitura B — RES-CGIBS-6-2026:** a Resolução CGIBS 6, art. 465, II, estende a dispensa do IBS também a quem está desobrigado de obrigações acessórias, extensão que a lei não traz.
- **Sugestão (EARS):** **When** a equipe exporta o arquivo por fornecedor de um `pa` de 2026, the system **shall** pôr o rodapé de 2026; **If** o `pa` for de 2027 em diante e o rodapé daquele ano não estiver gravado na constante única com a data de conferência, **then** the system **shall** recusar o arquivo informando "rodapé de <ano> ainda não revisado pela consultoria fiscal", sem entregar planilha nem versão para imprimir.
- **Teste com números:** fixture `fake-` com o fornecedor F1 de 3 notas a apropriar (R$ 100,00 + R$ 150,00 + R$ 50,00): no `pa` 2026-12 → planilha com 3 linhas, total R$ 300,00 e o rodapé de 2026; as mesmas notas no `pa` 2027-01, sem rodapé de 2027 → 0 arquivos e a mensagem de recusa.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [APUR-ASSISTIDA-PRAZOS](../kb/rtc-legislacao/rules/APUR-ASSISTIDA-PRAZOS.md) · data-base 2026-12-19
- **O DEFINE diz:** nada sobre o tema — o prazo para confirmar ou ajustar a apuração assistida de cada `pa` que as listas "a conferir" apontam.
- **A regra diz:** A apuração assistida é apresentada até o dia 20 do mês seguinte (obrigados à DeRE) ou até o dia 15 (demais), e o contribuinte pode ajustá-la até o último dia útil do mês seguinte. Sem manifestação nesse prazo, presume-se correto o saldo e considera-se constituído o crédito tributário.
- **Sugestão (EARS):** **While** houver item numa lista "a conferir" de um `pa`, the system **shall** mostrar no painel e na Carteira o prazo para ajustar a apuração assistida desse `pa` (último dia útil do mês seguinte) e quantos dias faltam; **When** o prazo passar, the system **shall** marcar o `pa` como "prazo de ajuste encerrado: saldo presumido correto".
- **Teste com números:** `pa` 2026-12 com 2 créditos na lista (a) → prazo 29/01/2027 (último dia útil de janeiro de 2027); consultado em 20/01/2027 → "faltam 9 dias"; consultado em 01/02/2027 → "prazo de ajuste encerrado: saldo presumido correto"; `pa` sem item "a conferir" → nenhum aviso de prazo.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A5 · AT-006 · de acordo · recomendação · Confira antes de aceitar — fontes em conflito

- **Motivo da recomendação:** conflito entre fontes
- **Regras:** [CRED-EXTINCAO-DEBITO](../kb/rtc-legislacao/rules/CRED-EXTINCAO-DEBITO.md) · data-base 2026-12-19
- **O DEFINE diz:** "agrupar o `aApropriar` pelo CNPJ do emitente (…) com a soma dos grupos, feita no banco, igual ao travado do mês (R$ 1.950,84 na fixture da amostra)"
- **Leitura A — CRED-EXTINCAO-DEBITO:** o crédito de IBS e CBS se apropria quando o débito da operação de aquisição é extinto (LC 214, art. 47), mas o art. 48 dispensa essa exigência enquanto o split payment e o recolhimento pelo adquirente não estiverem implementados, desde que o destaque esteja correto; nenhuma norma declarou a implementação. É a leitura que a base adota.
- **Leitura B — DEC12955-2026:** o Regulamento da CBS não reproduz o art. 48; por ele, o crédito só se apropria depois de extinto o débito do fornecedor, sem a dispensa.
- **Premissa sugerida:** "Crédito a apropriar (travado) = crédito cujo débito do fornecedor ainda não consta como extinto na Receita." Com a leitura escolhida pelo contador, o DEFINE registra se esse travado já impede a apropriação do crédito (leitura B) ou se só passa a impedir quando o split ou o recolhimento pelo adquirente forem implementados (leitura A); o aviso do AT-005, que diz que esse momento "ainda não está definido em norma", segue a mesma leitura.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-001 | Gravar cada arquivo da Receita em versões, com decimal exato | É guarda e leitura de dado; nenhuma regra do funil trata de como gravar o arquivo da apuração |
| AT-002 | Erros da API (404, 429, token) e cota de pedidos | Limite técnico da API da Receita, sem regra tributária |
| AT-003 | Segredo da credencial só no cofre | Segurança da credencial, sem regra tributária |
| AT-004 | Só administrador mexe em credencial e lista | Permissão de acesso, sem regra tributária |
| AT-008 | Alerta de empresa sem coleta há 2 dias ou com erro | Rotina de monitoramento, sem regra tributária |
| AT-010 | "Buscar agora" liberado 1 vez por hora | Limite de uso da tela, sem regra tributária |
| AT-011 | Versões imutáveis e guarda de 5 anos | O prazo de guarda (prescrição) não tem regra no funil |
| AT-012 | Trilha de quem fez o quê | Auditoria do sistema, sem regra tributária |
| AT-013 | Arquivo original imutável com SHA-256 | Integridade do arquivo, sem regra tributária |
| AT-014 | Isolamento entre empresas e `ni` divergente | Segregação de dados, sem regra tributária |
| AT-015 | Cadeia de hash da trilha | Lacre da auditoria, sem regra tributária |
| AT-016 | RLS e nada concedido a `anon`/`authenticated` | Segurança do banco, sem regra tributária |
| AT-017 | Funções só para o agendador e o `service_role` | Segurança das funções, sem regra tributária |
| AT-018 | Busca imune a injeção de SQL | Segurança da busca, sem regra tributária |
| AT-019 | Nome de fornecedor como texto literal e sem fórmula na planilha | Segurança da exportação, sem regra tributária |
| AT-020 | Original da Receita sem endereço público | Segurança do arquivo, sem regra tributária |
| AT-021 | Paginação de 100 linhas e totais no banco | Desempenho, sem regra tributária |
| AT-022 | Busca de fornecedor pelo índice (empresa, período) | Desempenho, sem regra tributária |
| AT-023 | Coleta em lotes retomáveis na madrugada | Desempenho, sem regra tributária |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | fora da base | — | — |
| AT-002 | fora da base | — | — |
| AT-003 | fora da base | — | — |
| AT-004 | fora da base | — | — |
| AT-005 | incompleto | [TRANS-DISPENSA-2026](../kb/rtc-legislacao/rules/TRANS-DISPENSA-2026.md) | A1 |
| AT-006 | de acordo | [CRED-EXTINCAO-DEBITO](../kb/rtc-legislacao/rules/CRED-EXTINCAO-DEBITO.md) | A5 |
| AT-007 | incompleto | [DFE-OBRIG-2026-08-03](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-08-03.md) · [NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../kb/rtc-documentos-fiscais/rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md) | A2 |
| AT-008 | fora da base | — | — |
| AT-009 | incompleto | [TRANS-DISPENSA-2026](../kb/rtc-legislacao/rules/TRANS-DISPENSA-2026.md) | A3 |
| AT-010 | fora da base | — | — |
| AT-011 | fora da base | — | — |
| AT-012 | fora da base | — | — |
| AT-013 | fora da base | — | — |
| AT-014 | fora da base | — | — |
| AT-015 | fora da base | — | — |
| AT-016 | fora da base | — | — |
| AT-017 | fora da base | — | — |
| AT-018 | fora da base | — | — |
| AT-019 | fora da base | — | — |
| AT-020 | fora da base | — | — |
| AT-021 | fora da base | — | — |
| AT-022 | fora da base | — | — |
| AT-023 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
