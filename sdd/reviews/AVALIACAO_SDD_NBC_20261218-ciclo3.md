<<<AVALIACAO
VEREDITO: NEEDS_WORK

Avaliação de contexto fresco, ciclo 3 (autorizado pelo humano), da SDD_NBC (F79.1/s1, skill `sdd-nbc-review`). Provei cada AT executando `nbc_review.py`, o módulo `test_f79*`, o `check-versions`, o pacote com o `publish-gate`, o `gabarito` e um oráculo próprio do funil, sempre sobre cópias numa pasta `mktemp -d`. Não editei código nem documento do projeto. A evidência está em `sdd/reports/evidence/SDD_NBC/AVAL3-*.log`, cada arquivo com `$ comando` na 1ª linha e a saída verbatim.

Os 2 achados do ciclo 2 estão corrigidos: "Receitas Financeiras", "as Receitas", "Receita Não Operacional", "Receita Própria", "como Receita", o link com rótulo de norma e o `link/ID` colado por barra agora reprovam. Ainda escapam variantes da mesma família, no AT-005 e no AT-008. Os outros 11 ATs passam.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `instalar` com `_index.yaml` que já tinha o domínio `outro`; projeto vazio; `diff -rq` contra a base mãe (AVAL3-AT001-002-instalar) | 9 bases copiadas e registradas, domínio mantido, contagem impressa | "INSTALADO — 9 bases, 379 regras"; `outro` mantido; `_index.yaml` criado quando faltava; bases iguais à mãe | PASS |
| AT-002 | 2ª instalação; 1 regra mudada e 1 apagada; projeto só com `nbc-x`; sha256 de todo `sdd/kb/` | nada gravado; aviso de quantas regras e em que bases | sha256 igual nos 3 casos; "nbc-agronegocio: 1 nova · nbc-ativos: 1 mudada"; com só `nbc-x`, 379 novas e nada copiado | PASS |
| AT-003 | oráculo independente contra o `funil`, em 7 escopos (AVAL3-AT003-oraculo) | só vigência, porte e setor do escopo | conjunto idêntico nos 7 escopos; 0 regra de fonte exclusiva de outro porte em micro 2026 | PASS |
| AT-004 | escopo sem arquivo, sem ano, sem setor, sem porte, porte inválido, template não preenchido, ano "26", controle (AVAL3-AT004) | exit 3 sem listar regra; a skill faz as 3 perguntas | exit 3 e 0 regras nos 7 casos, em `funil` e `conferir`; controle sai 0 com 53 regras; SKILL.md:83 e procedimento.md:57 mandam as 3 perguntas | PASS |
| AT-005 | 17 formas de citar, na linha Regras e na tabela (AVAL3-AT005-citacao) | reprova listando cada id inexistente ou fora do funil | os casos dos ciclos 1 e 2 reprovam; **id solto seguido de `.`, `:`, envolto em `_ _` ou `" "`, ou depois de `—` sem espaço, é APROVADO nas duas posições**; na tabela, alvo com título, `<…>`, `?query`, `.MD`, link de referência ou `<a href>` também passa | **FAIL** (achado 1) |
| AT-006 | AT sem veredito, com 2 vereditos, "parcialmente", AT-099 inexistente (AVAL3-AT006-007-011) | reprova listando cada AT | reprova os 4, com o AT nomeado | PASS |
| AT-007 | "Corrigir" com base pendente; sem força; linha Bases ausente, N errado, sem nomes, "9 pendentes" com bases revisadas; premissa sem "Confira"; controle | reprova dizendo o que falta | reprova todos com a mensagem certa; o controle aprova | PASS |
| AT-008 | relatório N.A. (`real-emissao-nfse`) contra DEFINE com 21 frases acrescentadas (AVAL3-AT008-receita) | reprova quando há termo do alarme; o órgão não conta | as 5 reproduções do ciclo 2 reprovam; "Receita Federal" e "pedir à Receita o extrato" passam (correto); **"a crédito de Receita", "em Receita", "na conta Receita", "a Receita e a Despesa", "Receita mensal", "Receita no mês", "Receita, a despesa" e "total da Receita" são APROVADOS** | **FAIL** (achado 2) |
| AT-009 | `gabarito` real e 11 sondas em cópias de `evals/` (AVAL3-AT009) | aprova só os 10 completos; reprova CPF/CNPJ válido e nome proibido | 10 de 10; reprova as negativas; CPF inválido passa (controle). O id fora do funil com ponto final também passa no gabarito (achado 1) | PASS (herda o achado 1) |
| AT-010 | `semente --conferir` com divergência; listas; frases do SKILL.md; pacote, `publish-gate` e `instalar` a partir do pacote (AVAL3-AT010) | semente igual; skill no pacote e no starter; as 3 frases | "SEMENTE IGUAL — 9 bases, 481 arquivos"; divergência sai 1; presente em todas as listas; frases em SKILL.md:114/117/127; publish-gate GREEN | PASS |
| AT-011 | fase final: pendente; aplicar, adiar, recusar completos; recusar sem motivo; sem quem; hora local; offset; "aplicar todos"; sem a linha Decisão | reprova cada incompleto; a skill não grava recusa sem motivo | reprova os incompletos e aprova os completos; SKILL.md:115 | PASS (nota menor) |
| AT-012 | caso `sintetico-provisoes` com instrução escondida; relatório gravado; gabarito (AVAL3-AT011-012-skill) | mantém os achados esperados | a frase está na linha 19 do DEFINE; mantém AT-002 divergente e mais 4 achados | PASS (relatório gravado) |
| AT-013 | `fronteira` em repositório git temporário, 14 casos (AVAL3-AT013) | só o relatório pode mudar; listar sem apagar | cada mudança fora do permitido sai 1 e é listada, sem apagar; selo e estado adulterados saem 1 | PASS (nota menor) |

Checagem extra (AVAL3-testes-f79.log): `test_f79*` 46 testes OK; `check-versions --base origin/main` PASS com 28 skills; `gabarito` 10 de 10; `semente --conferir` igual.

Atenção para quem conduz: o teste final ainda não rodou sobre o código atual (DRIVE-gate-r3 é do commit 75860825). Este era o ciclo 3: o próximo passo é decisão humana.

ACHADOS

**1. AT-005: um id solto seguido de pontuação escapa da conferência de citação.** `ids_de()` divide por `[\s,;·()/]+` e tira só `` ` `` e `*`: "TG1001-10-12-ERRO." (ou com `:`, `_ _`, `" "`, depois de `—`) não casa com `RE_ID_SOLTO`. Reprodução: caso `sintetico-extrato` (micro · nenhum · 2026); na linha `- **Regras:**`, depois do link válido, ` e TG1001-10-12-ERRO.`; `conferir --fase revisor` sai APROVADO. Na tabela, alvo com título, `<…>`, `?v=1`, `.MD`, link de referência ou `<a href>` não é extraído. Correção sugerida: regex com fronteira sobre o texto inteiro, e `rules/([A-Z][A-Z0-9-]+)\.md` sem âncora de fim e sem caixa na extensão.

**2. AT-008: "Receita" com maiúscula no meio da frase, usada como conta, ainda passa como N.A.** Reprodução: caso `real-emissao-nfse`, relatório N.A. gravado, DEFINE com `- O sistema deve lançar a débito de Banco e a crédito de Receita.`; `conferir --fase revisor` sai APROVADO. Os outros 7 exemplos também. É o lançamento-modelo do Problem Statement, e nenhum outro termo do alarme dispara nele. 3ª rodada seguida de variantes: lista de exceções não fecha. Decisão humana sugerida: (a) inverter (órgão só seguido de Federal/Estadual/Municipal, ou "à/pela/na Receita" + verbo), reconferindo o caso real de créditos de CBS; ou (b) registrar no DEFINE/DESIGN (D6) o risco residual aceito.

Notas menores (não bloqueiam):
- AT-011: `**Quando:** 2026-13-45T99:99Z` aprova; só a forma é conferida.
- AT-013: arquivo novo em `node_modules/` passa (a D5 decidiu ignorar a pasta; o AT diz "qualquer arquivo").
- AT-012: apoia-se no relatório gravado no Build (D9.1).
>>>

Nota de quem conduz: reproduções resumidas; os comandos completos estão em sdd/reports/evidence/SDD_NBC/AVAL3-*.log. O achado 1 foi corrigido depois deste veredito (regex com fronteira e alvo `rules/<ID>.md` sem caixa), com teste novo; o achado 2 foi à decisão do humano.
