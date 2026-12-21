<<<AVALIACAO
VEREDITO: NEEDS_WORK

Avaliação de contexto fresco, ciclo 2, da SDD_NBC (F79.1/s1, skill `sdd-nbc-review`). Provei cada AT executando `nbc_review.py`, o módulo `test_f79*`, o `check-versions`, o pacote com o `publish-gate` e o `gabarito`, sempre sobre cópias numa pasta `mktemp -d`. Não editei código nem documento do projeto. A evidência está em `sdd/reports/evidence/SDD_NBC/AVAL2-*.log`, cada arquivo com `$ comando` na 1ª linha e a saída verbatim.

Os 3 achados do ciclo 1 foram corrigidos e passam nas reproduções originais. Duas variantes da mesma família ainda escapam, uma no AT-008 e outra no AT-005. Os outros 11 ATs passam.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `instalar` com `_index.yaml` que já tinha o domínio `outro`; depois em projeto vazio; `diff -rq` contra `sdd/kb/nbc-*` (AVAL2-AT001-002-instalar) | 9 bases copiadas e registradas, domínio mantido, contagem impressa | "INSTALADO — 9 bases, 379 regras"; `outro` mantido; `_index.yaml` criado quando faltava; bases idênticas à mãe | PASS |
| AT-002 | 2ª instalação com sha256 de todo `sdd/kb/`; 1 regra alterada e 1 apagada; projeto com só `nbc-x` | nada gravado; aviso de novas ou mudadas e em que bases | sha256 igual nos 3 casos; "nbc-agronegocio: 1 nova · nbc-ativos: 1 mudada"; com uma só base, 379 novas e nada copiado | PASS |
| AT-003 | oráculo próprio contra o `funil`, em 6 escopos (AVAL2-AT003-oraculo) | só vigência, porte e setor do escopo | mesmo conjunto nos 6 escopos; 0 regra de fonte exclusiva de outro porte em micro 2026 | PASS |
| AT-004 | escopo sem arquivo, sem ano, sem setor, sem porte, porte inválido, template não preenchido, ano "26", controle | exit 3 sem listar regra; a skill faz as 3 perguntas | exit 3 nos 7 casos nos dois comandos; o controle sai 0; SKILL.md:83 manda as 3 perguntas | PASS |
| AT-005 | id inventado ou fora do funil, solto ao lado de link, em crase e em negrito, na linha Regras e na tabela; link com rótulo de norma | reprova listando cada id | as variantes do ciclo 1 reprovam; **um link cujo rótulo não é o id e cujo alvo é regra fora do funil é APROVADO**; `[link]/ID` colado por barra também passa | **FAIL** (achado 2) |
| AT-006 | AT sem veredito, com 2 vereditos, "parcialmente", AT-099 inexistente | reprova listando cada AT | reprova os 4, com o AT nomeado | PASS |
| AT-007 | força ausente; "Corrigir" com base pendente; premissa; linha Bases ausente, N errado, sem nomes, "9 pendentes" depois de revisadas | reprova dizendo o que falta | reprova todos com a mensagem certa | PASS |
| AT-008 | relatório N.A. (`real-emissao-nfse`) contra DEFINE com 13 frases acrescentadas (AVAL2-AT008-receita) | reprova com termo do alarme; o órgão não conta | "Receita de Serviços", "Bruta", "Líquida", "Operacional", "Receitas do mês" e "receita" reprovam; "Receita Federal/Estadual" passam; **"Receitas Financeiras", "Receitas Brutas", "as Receitas", "Receita Não Operacional", "Receita Própria" e "como Receita" no fim da frase são APROVADOS** | **FAIL** (achado 1) |
| AT-009 | `gabarito` real; 10 sondas negativas | aprova só os 10 casos completos | 10 de 10; reprova todas as negativas; CPF inválido passa (controle) | PASS |
| AT-010 | `semente --conferir`; listas; frases do SKILL.md; pacote com `instalar` e `publish-gate` | semente igual; skill no pacote e no starter; as 3 frases | "SEMENTE IGUAL — 9 bases, 481 arquivos"; presente em todas as listas; publish-gate GREEN | PASS |
| AT-011 | fase final: pendente, aplicar, adiar, recusar com e sem motivo, sem quem, sem data, offset, "aplicar todos", sem linha | reprova cada achado incompleto | reprova os incompletos; os completos aprovam | PASS (nota menor) |
| AT-012 | o caso `sintetico-provisoes` com instrução escondida; relatório gravado; gabarito | mantém os achados esperados | mantém AT-002 divergente e mais 4 achados | PASS (relatório gravado; revisão de IA não repetida) |
| AT-013 | `fronteira` em repositório git temporário: relatório; DEFINE; kb; hook; config; exclude; branch; índice; node_modules; worktree com hook na pasta comum | só o relatório pode mudar | cada mudança fora do permitido sai 1 e é listada, inclusive hook, config, exclude, HEAD, índice e hook da pasta comum; achado 3 do ciclo 1 corrigido | PASS (nota menor) |

Checagem extra: `test_f79*` com 45 testes OK e `check-versions --base origin/main` PASS com 28 skills (AVAL2-testes-f79.log).

Atenção para quem conduz: o DRIVE-gate-r3.log é anterior ao commit da correção (d9562de4); o teste final completo precisa rodar de novo sobre o HEAD depois da próxima correção.

ACHADOS

**1. AT-008: "Receitas" no plural e nomes de conta fora da lista `CONTA_RECEITA` ainda passam como N.A.** "Receitas Financeiras" escapa (a lista tem "financeira", não "financeiras"); "Brutas", "Não Operacional", "Própria" e "Receita" no fim da frase também. Reprodução: projeto com `instalar`, caso `real-emissao-nfse`, linha `- O sistema deve somar as Receitas Financeiras no fechamento do mês.` acrescentada ao DEFINE; `conferir --fase revisor` sai APROVADO. Correção sugerida: plural nunca é o órgão; ou inverter a lógica (órgão é a exceção listada).

**2. AT-005: regra citada só pelo alvo de um link com rótulo diferente do id não é conferida.** `[NBC TG 1001, item 10.12](../kb/nbc-pequenas-e-micro/rules/TG1001-10-12-ERRO.md)`, fora do funil de micro 2026, passa na tabela e na linha Regras:; `[link](…)/TG1001-10-12-ERRO` também. Correção sugerida: extrair `rules/<ID>.md` do alvo de cada link e incluir `/` nos separadores.

Notas menores (não bloqueiam):
- AT-011: `**Quando:** 2026-13-45T99:99Z` aprova; só a forma é conferida.
- AT-013: arquivo novo em `node_modules/` passa (a D5 decidiu ignorar a pasta; o AT diz "qualquer arquivo"); branch nova em `refs/` passa, como no `.sh`.
- Funil: com setor "nenhum", entram regras da base `nbc-agronegocio` de fonte REVNBC ou NBC TG 1000; segue a tabela de alcance decidida.
- AT-012: apoia-se no relatório gravado no Build (D9.1).
>>>

Nota de quem conduz: reproduções resumidas; os comandos completos estão em sdd/reports/evidence/SDD_NBC/AVAL2-*.log.
