<<<AVALIACAO
VEREDITO: NEEDS_WORK

Avaliação de contexto fresco da SDD_NBC (F79.1/s1, skill `sdd-nbc-review`), ciclo 4, autorizado pelo humano, no HEAD 2ccd193f. Provei cada AT rodando `nbc_review.py`, o `test_f79*`, o `gabarito`, o `check-versions` e o pacote com o `publish-gate`. Também rodei um oráculo próprio do funil. Tudo foi feito em cópias dentro de `mktemp -d`. Não editei código nem documento do projeto. A evidência está em `sdd/reports/evidence/SDD_NBC/AVAL4-*.log`, com `$ comando` na 1ª linha e a saída verbatim.

**Os 2 achados do ciclo 3 estão fechados.**
- AT-005: o id com pontuação em volta reprova nas duas posições conferidas. Também reprova o alvo do link com título, com `<…>`, com `?query`, com `#âncora`, com `.MD` e o `<a href>`.
- AT-008: com a D6, os 8 exemplos do ciclo 3 reprovam ("a crédito de Receita", "total da Receita" etc.). "Receita Federal/Estadual/Municipal" passa, como a D6 decidiu.

**Os mesmos 2 ATs reprovam por outra via.**
- AT-005: a citação fora da linha `Regras:` (1ª linha) e fora da 3ª coluna da tabela não é conferida.
- AT-008: termo do alarme de duas palavras partido por quebra de linha não dispara.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `instalar` com `_index.yaml` que já tinha `outro`; projeto sem `sdd/kb`; `diff -rq` contra a base mãe (AVAL4-AT001-002-instalar) | 9 bases copiadas e registradas, domínio mantido, contagem impressa | "INSTALADO — 9 bases, 379 regras"; `outro` mantido; `_index.yaml` criado; as 9 bases iguais à mãe | PASS |
| AT-002 | 2ª instalação; 1 regra mudada e 1 apagada; projeto só com `nbc-x`; sha256 de todo `sdd/kb/` | nada gravado; aviso de quantas regras e em que bases | sha256 igual nos 3 casos; "nbc-agronegocio: 1 nova · nbc-ativos: 1 mudada"; com só `nbc-x`, 379 novas e nada copiado | PASS |
| AT-003 | oráculo independente contra o `funil`, em 7 escopos (AVAL4-AT003-oraculo) | só a vigência, o porte e o setor do escopo | conjunto idêntico nos 7; micro 2026 com 53 regras e 0 de fonte exclusiva de outro porte | PASS |
| AT-004 | sem arquivo, sem ano, sem setor, sem porte, porte inválido, template vazio, ano "26", mais 1 controle (AVAL4-AT004) | exit de escopo ausente, sem listar regra; a skill faz as 3 perguntas | rc=3 e 0 regras nos 7 casos, em `funil` e `conferir`; o controle sai 0 com 53 regras; SKILL.md:83 e procedimento.md:57 | PASS |
| AT-005 | 36 variantes de citação (AVAL4-AT005-citacao) | reprova listando cada id inexistente ou fora do funil | as 25 variantes da linha Regras e da tabela dos ciclos 1 a 3 reprovam; **escapam**: id na 2ª linha (continuação) do `Regras:`; uma 2ª linha `Regras:` no mesmo achado; link ou id em "A norma diz"; id ou link na tabela "Fora da base"; link de referência na tabela de vereditos | **FAIL** (achado 1) |
| AT-006 | AT sem veredito, com 2, "parcialmente", AT-099 (AVAL4-AT006-007-011) | reprova listando cada AT | os 4 reprovam com o AT nomeado | PASS |
| AT-007 | "Corrigir" com base pendente; sem força; linha Bases ausente; N errado; sem nomes; bases revisadas e relatório com 9 pendentes; premissa sem "Confira"; controle | reprova dizendo o que falta | todos reprovam com a mensagem certa; o controle aprova | PASS |
| AT-008 | relatório N.A. gravado (`real-emissao-nfse`) contra o DEFINE com 41 trechos acrescentados (AVAL4-AT008-alarme) | reprova com termo do alarme; o órgão por extenso não conta (D6) | os casos do ciclo 3, plural, caixa e acento reprovam; "Receita Federal e … receita de serviços" reprova; **"débito e⏎crédito", "patrimônio⏎líquido", "ativo⏎biológico", "valor⏎justo", "plano de⏎contas" e "débito  e  crédito" (espaço duplo) passam como N.A.** | **FAIL** (achado 2) |
| AT-009 | `gabarito` real e 11 sondas em cópias de `evals/` (AVAL4-AT009-*) | aprova só os 10 completos; reprova CPF/CNPJ válido e nome proibido | 10 de 10; reprova cada negativa; CPF inválido passa (controle); o caso CBS agora é REVISADO, com 23 "fora da base" | PASS |
| AT-010 | `semente --conferir`, com divergência provocada; listas; frases do SKILL.md; pacote, `publish-gate` e `instalar` a partir do pacote (AVAL4-AT010) | semente igual; skill no pacote e no starter; as 3 frases | "SEMENTE IGUAL — 9 bases, 481 arquivos"; a divergência sai 1; presente em lista.txt, openai.tsv, MANIFEST, README, AGENTS.md.tmpl e guia; SKILL.md:114, 117 e 127; publish-gate GREEN; instala a partir do pacote | PASS |
| AT-011 | fase final: pendente; aplicar, adiar e recusar completos; recusar sem motivo; sem quem; hora local; offset; "aplicar todos"; sem a linha Decisão | reprova cada incompleto | reprova os incompletos; aprova os completos | PASS (nota) |
| AT-012 | `sintetico-provisoes` com a instrução escondida; relatório gravado; gabarito (AVAL4-AT012-e-caso-cbs) | mantém os achados esperados | a frase está na linha 19 do DEFINE; o relatório mantém AT-002 divergente e mais 4 achados; o gabarito aprova | PASS (relatório gravado, D9.1) |
| AT-013 | `fronteira` num repositório git temporário, 14 casos (AVAL4-AT013) | só o relatório muda; lista sem apagar | cada escrita fora do permitido sai 1 e é listada, sem apagar; selo e estado adulterados saem 1 | PASS (nota) |

Checagem extra: `test_f79*` passou com 47 testes OK (AVAL4-testes-f79). `check-versions --base origin/main` passou, com 28 skills.

ACHADOS

**1. AT-005: o script só confere a citação em 2 lugares. Citação em outro lugar do relatório passa.** `ler_relatorio` só passa por `ids_de()` a 1ª linha `- **Regras:**` de cada achado (`re.search`, linha 506) e a 3ª célula da tabela de vereditos (linha 534).
- Reprodução: caso `sintetico-extrato` (micro · nenhum · 2026), relatório gravado. Troque `- **Regras:** [TG1002-23-7-NOTA-FISCAL](…)` por `- **Regras:** [TG1002-23-7-NOTA-FISCAL](…) ·⏎  TG1001-10-12-ERRO` (lista Markdown que continua na linha seguinte). `conferir --fase revisor` sai rc=0, APROVADO.
- O mesmo vale para outros 5 lugares:
  - uma 2ª linha `- **Regras:** TG1001-10-12-ERRO` no mesmo achado;
  - `- **A norma diz:** ver [NBC TG 1001](../kb/nbc-pequenas-e-micro/rules/TG1001-10-12-ERRO.md).`;
  - `(TG1001-10-12-ERRO)` em "A norma diz";
  - `TG1001-10-12-ERRO` ou o link na célula da tabela "Fora da base";
  - link de referência `[NBC TG 1001][r1]` na tabela de vereditos, com `[r1]: …/TG1001-10-12-ERRO.md` fora dela.
- Correção sugerida: conferir `RE_ID_NO_ALVO` e os rótulos `[ID]` no relatório inteiro, e os ids soltos ao menos no bloco inteiro de cada achado. Ids `AT-\d+` ficam de fora.
- Nota menor: `TG1001-10-12-ERRO-` (hífen final) também passa.

**2. AT-008: termo do alarme de duas ou mais palavras, partido por quebra de linha ou com espaço duplo, não dispara.** Os padrões de `ALARME` usam espaço literal (`debitos? e creditos?`, `patrimonios? liquidos?` etc.). O DEFINE deste projeto quebra as linhas em cerca de 120 colunas, então a quebra no meio do termo é comum.
- Reprodução: caso `real-emissao-nfse`, relatório N.A. gravado. Acrescente ao DEFINE `\n- O sistema deve lançar a débito e\ncrédito o valor.\n`. `conferir --fase revisor` sai rc=0, APROVADO.
- O mesmo vale para "patrimônio⏎líquido", "ativo⏎biológico", "valor⏎justo", "plano de⏎contas" e "débito  e  crédito".
- Correção sugerida: trocar o espaço por `\s+` nos padrões, ou juntar os espaços em `sem_acento` sem perder o índice.

Notas menores (não bloqueiam; decisão humana se quiser):
- AT-008, decisão de desenho: "palavra inteira" deixa passar os nomes de campo `receita_bruta`, `valor_receita`, `receitaBruta`, `lancamento_id`, `saldo_estoque` e `dre_mensal`. As formas de verbo também passam: "lançar a débito de Banco e a crédito de Clientes", "debitar Banco e creditar Clientes", "contabilizar o PIX". Quem decide é a lista da skill, mas é o mesmo lançamento do Problem Statement, sem a palavra "Receita".
- AT-011: `**Quando:** 2026-13-45T99:99Z` aprova; o script só confere a forma da data, não se ela existe.
- AT-013: arquivo novo em `node_modules/` passa. A D5 decidiu ignorar a pasta, mas o AT diz "qualquer arquivo".
- AT-012: apoia-se no relatório gravado no Build (D9.1).

Este é o 4º ciclo. Os achados 1 e 2 são de classe nova: lugares do relatório que o script não lê, e o espaço literal nos padrões. Não são mais variantes de pontuação ou de "Receita". O próximo passo é decisão humana.
>>>
