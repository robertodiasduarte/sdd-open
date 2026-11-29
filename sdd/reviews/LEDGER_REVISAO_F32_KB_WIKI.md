# Ledger da revisão — F32_KB_WIKI

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Critério da coluna `dano`:
> `sdd/review/CRITERIO_DANO.md`.

Revisão do DESIGN, rodada D1 (`030273e`, `--paths` DEFINE e DESIGN): revisor `codex` (`gpt-6.1-sol`), auditor `claude`
(`claude-opus-5-5`); `diversidade: vendor`; US$ 0,55 (+ codex sem custo conhecido). Engines passadas por flag, como na
F31: nenhum revisor gravado no `git config` deste computador. O revisor terminou em 22 s sem achados (o script avisa que
isso não conta como revisão); o achado veio do auditor.

revisor2: dispensado rodada=D1 — gemini sem credencial neste computador (exit 65); DESIGN de texto de skill e validador local, sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | APLICADA | rodada=D1 | Decision 2 e Pattern 1 passam a seguir a definição de link de referência (`[id]: alvo`), no órfão e no link quebrado; caso no teste do AT-004 e do AT-005 | nao | EXTERNAL_REVIEW_20261128-194459 |

Revisão do DESIGN, rodada D2 (depois do N1 da D1): revisor `codex` (`gpt-6.1-sol`), auditor `claude` (`claude-opus-5-5`);
`diversidade: vendor`; US$ 0,50. O revisor de novo terminou em 22 s sem achados; o achado veio do auditor.

revisor2: dispensado rodada=D2 — gemini sem credencial neste computador (exit 65); DESIGN de texto de skill e validador local, sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | APLICADA | rodada=D2 | `REFERENCIA` com `(?!\^)` e a linha terminando no alvo; conferido: `[r1]: concepts/rateio.md` casa, `[^1]: Lei 14.754/2023, art. 3º` e `[Atenção]: confirmar com o fiscal` não | nao | EXTERNAL_REVIEW_20261128-194652 |

Revisão do DESIGN, rodada D3 (papéis trocados porque o `codex` saiu raso nas D1 e D2): revisor `claude`
(`claude-opus-5-5`), auditor `codex` (`gpt-6.1-sol`); `diversidade: vendor`; US$ 0,80.

revisor2: dispensado rodada=D3 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=D3 | `REFERENCIA` só com alvo de cara de caminho (`/` ou extensão): `[Vigência]: 2026-01-01` não é link | nao | EXTERNAL_REVIEW_20261128-194816 |
| R2 | MED | APLICADA | rodada=D3 | leitura por parágrafo no Pattern 1; caso de link em duas linhas no teste do AT-004 | nao | EXTERNAL_REVIEW_20261128-194816 |
| R3 | MED | APLICADA | rodada=D3 | `urllib.parse.unquote` e a forma `<…>`; casos no teste do AT-005 | nao | EXTERNAL_REVIEW_20261128-194816 |
| R4 | MED | APLICADA | rodada=D3 | lista `- * + 1. 1)` na Decision 6; caso `1.` no teste do AT-006 | nao | EXTERNAL_REVIEW_20261128-194816 |
| R5 | MED | REBATIDA_EVIDENCIA | rodada=D3 | tamanho e placeholder só leem index, quick-reference, concepts e patterns (`validate_kb.py:428-454`); o "parece normativo" varre tudo, mas só emite `WARN` (`validate_kb.py:118-127`) | nao | EXTERNAL_REVIEW_20261128-194816 |
| R6 | LOW | APLICADA | rodada=D3 | identidade `st_dev`/`st_ino` no Pattern 2 | nao | EXTERNAL_REVIEW_20261128-194816 |
| N1 | MED | APLICADA | rodada=D3 | cerca fecha só com o mesmo caractere e comprimento ≥; caso de 4 crases no teste do AT-005 | nao | EXTERNAL_REVIEW_20261128-194816 |

Revisão do código, rodada 1 (`42610c2`, base `origin/main`): revisor `claude` (`claude-opus-5-5`), auditor `codex`
(`gpt-6.1-sol`); `diversidade: vendor`; US$ 0,79.

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=1 | `CAMINHO` só aceita alvo terminado em `/` ou em extensão que começa por letra; `[Vigência]: 01/01/2026`, `[Versão]: 1.51` e `[Prazo]: 20/05` passam; teste: `test_o_que_nao_e_link_relativo_passa` (vermelho antes do conserto) | nao | EXTERNAL_REVIEW_20261128-202632 |
| R2 | LOW | APLICADA | rodada=1 | regra 6 de `manutencao.md` e resumo da `SKILL.md`: só Ingerir e Arquivar põem itens em "Alterado…"; teste: `test_adotar_revisar_e_lint_nao_enchem_a_lista_de_alterados` | nao | EXTERNAL_REVIEW_20261128-202632 |
| N1 | MED | APLICADA | rodada=1 | âncora e consulta saem antes do `unquote`; teste: `test_cerquilha_codificada_no_nome_do_arquivo_passa` (vermelho antes) | nao | EXTERNAL_REVIEW_20261128-202632 |

Revisão do código, rodada 2 (`c726834`, depois dos consertos da rodada 1): revisor `claude` (`claude-opus-5-5`), auditor
`codex` (`gpt-6.1-sol`); `diversidade: vendor`; US$ 0,93.

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=2 | os 2 moldes e os 2 exemplos citam `log.md` em código, não por link; o `gate.sh` (`sem-log`) e os testes só apagam o `log.md`; teste: `test_exemplo_normativo_sem_log_so_avisa` e `test_sem_log_avisa_e_aponta_o_adotar` (vermelhos antes) | nao | EXTERNAL_REVIEW_20261128-203027 |
| R2 | MED | APLICADA | rodada=2 | Ingerir prepara a entrada do catálogo sem gravar; a gravação é o 1º item do plano (`manutencao.md`, exemplo do `como-falar.md`, caso (a) do `cases.json`); teste: `test_ingerir_prepara_o_catalogo_sem_gravar_antes_do_plano` | nao | EXTERNAL_REVIEW_20261128-203027 |
| N1 | MED | APLICADA | rodada=2 | `LINK` aceita parênteses balanceados no alvo; teste: `test_parenteses_no_nome_do_arquivo_passam` (vermelho antes) | nao | EXTERNAL_REVIEW_20261128-203027 |

Revisão do código, rodada 3 (`8235c3a`, depois dos consertos da rodada 2; a última dentro do teto): revisor `claude`
(`claude-opus-5-5`), auditor `codex` (`gpt-6.1-sol`); `diversidade: vendor`; US$ 0,89.

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | LOW | APLICADA | rodada=3 | a comparação passa a ser com a maior data vista (o auditor rebateu pelo texto da Decision 4, mas a 2ª entrada que desce ficava sem nome); teste: `test_data_que_desce_depois_de_outra_que_desceu_tambem_e_nomeada` (vermelho antes) | nao | EXTERNAL_REVIEW_20261128-203554 |
| R2 | LOW | APLICADA | rodada=3 | `LINK` aceita um nível de colchetes no texto; teste: `test_colchetes_no_texto_do_link_alcancam` (vermelho antes) | nao | EXTERNAL_REVIEW_20261128-203554 |
| R3 | LOW | APLICADA | rodada=3 | definição de referência com `@` ou começando por `www.` não é link; casos `[Contato]: fulano@example.com` e `[Site]: www.…` em `test_o_que_nao_e_link_relativo_passa` (vermelho antes) | nao | EXTERNAL_REVIEW_20261128-203554 |
| N1 | MED | APLICADA | rodada=3 | "não aplicar" no exemplo do `como-falar.md`: nada muda, nem o catálogo; asserção em `test_ingerir_prepara_o_catalogo_sem_gravar_antes_do_plano` | nao | EXTERNAL_REVIEW_20261128-203554 |

Revisão do código, rodada 4 (`49834c8`, depois do ajuste do e-mail de exemplo e da contagem de perguntas; **além do
teto**, por decisão do Roberto na release, 2026-11-29): revisor `claude` (`claude-opus-5-5`), auditor `codex`
(`gpt-6.1-sol`); `diversidade: vendor`; US$ 0,98.

revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 21 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | LOW | APLICADA | rodada=4 | o caso `alterado-strict` do gate procura a frase que só o FAIL imprime (`refuses a normative KB with unreviewed changes`); o auditor discordou em parte (falta outro FAIL que dê o exit 2), mas a frase do WARN não prova o --strict | nao | EXTERNAL_REVIEW_20261129-053524 |
| R2 | LOW | APLICADA | rodada=4 | log com todas as entradas fora do formato não ganha também "has no entry"; teste: `test_entradas_todas_fora_do_formato_nao_dizem_que_o_log_esta_vazio` (vermelho antes) | nao | EXTERNAL_REVIEW_20261129-053524 |
| N1 | MED | APLICADA | rodada=4 | `LINK` aceita dois níveis de parênteses no alvo; teste: `test_dois_niveis_de_parenteses_no_nome_do_arquivo_passam` (vermelho antes) | nao | EXTERNAL_REVIEW_20261129-053524 |

Revisão do código, rodada 5 (`b640d90`, depois dos consertos da rodada 4; além do teto, por decisão do Roberto
na release, 2026-11-29): revisor `claude` (`claude-opus-5-5`), auditor `codex` (`gpt-6.1-sol`); `diversidade: vendor`;
US$ 0,84.

revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 21 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=5 | o `log.md` fica fora do check de link quebrado (é só de acréscimo; o arquivo que saiu da base não se conserta nele); AT-005 reescrito (DEFINE 1.4); teste: `test_link_antigo_no_log_nao_reprova` (vermelho antes) | nao | EXTERNAL_REVIEW_20261129-054338 |
| N1 | MED | APLICADA | rodada=5 | cerca dentro de citação (`> ~~~` e a de crases) é código; teste: `test_cerca_dentro_de_citacao_esconde_o_link_de_exemplo` (vermelho antes), e `test_link_quebrado_em_citacao_fora_de_cerca_reprova` guarda o outro lado | nao | EXTERNAL_REVIEW_20261129-054338 |
