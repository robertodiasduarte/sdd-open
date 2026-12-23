<<<AVALIACAO
veredito: NEEDS_WORK

Resumo: o gate do DEFINE sai 1 com o HEAD b1dc0f31. O motivo é o publish-gate (G3, MANIFEST.txt), que barra 2 arquivos novos não declarados. Provei os 14 ATs por execução, com uma fixture minha montada em pasta temporária. 13 passam. O AT-006 tem um defeito: `decidir` com um id de regra fora da lista dá Traceback, quando devia dizer o que corrigir. Não gravei nada no projeto além dos AVAL-C1-*.log. Também não rodei `decidir` nem `instalar` contra sdd/kb/ do projeto.

Gate do DEFINE (AVAL-C1-gate-do-define.log). Estes passos passaram:
- check-versions VERDE
- MOTOR IGUAL — 2 skills
- SEMENTE IGUAL À BASE MÃE (146 arquivos)
- validate_kb das 2 bases: PASS
- s4 com cp1252: sem pulo
- test_f87*: 251 OK
- test_f79*: 125 OK
- gabaritos: 14 de 14 (RTC) e 10 de 10 (NBC)

O passo seguinte, o publish-gate, saiu 1, e o gate parou ali. Rodei à parte o último passo, testes-por-modulo (AVAL-C1-suite-por-modulo.log): 4930 testes, 1 falha, em test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica. A s4 não toca nesse arquivo (diff vazio contra a origin/main). Pela nota do projeto, essa falha só aparece numa sessão do Claude, por causa da guarda de rm, e passa no CI. Não a atribuo à s4.

| AT | sonda | esperado | observado | resultado |
|---|---|---|---|---|
| AT-001 | `instalar` com a base já instalada (fixture c1), e de novo sem nada novo (c0) | contagem por base, "não foi alterada", aponta o `novidades`; 0 gravações | leg: 1 nova · 3 mudadas · 1 família · 0 tabela; doc: 0 · 0 · 1 · 1; aponta o `novidades`; sem nada novo, diz "não traz regra, família nem tabela"; 0 arquivos mudados (AVAL-C1-AT001-*) | PASS |
| AT-002 | `novidades` com os 7 casos | 7 fichas com o tipo certo; contagem dos outros arquivos; não grava | 7 de 7, com tipo e avisos certos; ficha de regra com norma, vigência, antes e depois; família com JSON antes e depois; tabela "vale a partir de" pela pasta; "3 outro(s) arquivo(s)"; 0 mudados (AVAL-C1-AT002) | PASS |
| AT-003 | `trazer` família, `trazer` tabela, `recusar` com motivo, `adiar`, `trazer` regra com interpretação adotada | 1 entrada do alcance muda; log e índice; 1 linha por decisão; linhas anteriores iguais | só NFSE mudou (JSON comparado, campos do topo iguais); log `ingerir` e índice anotados; recusar e adiar mudam só o RTC_SEMENTE.md; 0 linhas antigas alteradas e 1 nova por decisão; o registro nasce igual ao molde; a linha diz "vence a interpretação adotada B" (AVAL-C1-AT003-*) | PASS |
| AT-004 | família CTE e tabela x2 mudadas pelo aluno | "você mudou", recomenda adiar, texto guardado; recusado não volta | ficha diz "você mudou" e "Recomendada: adiar"; texto inteiro em "## Texto que saiu"; recusados somem do `novidades` (AVAL-C1-AT004-*) | PASS |
| AT-005 | sha256 da rtc-proprio antes e depois de 6 decisões; interpretação vencida | avisos certos; rtc-proprio igual | avisos da interpretação adotada e de PROP-9 com `conflito_com`; com a interpretação vencida, sem aviso; rtc-proprio igual byte a byte (AVAL-C1-AT005-*) | PASS |
| AT-006 | caminhos rtc-proprio, `..` e absoluto na semente; alcance que não é JSON; prefixo repetido; item fora da lista; recusar sem motivo | recusa sem gravar, dizendo o que corrigir | todos recusam sem gravar, **menos** id de regra fora da lista, que dá `KeyError: 'cadeia'` (Traceback) | **FALHA** (A1) |
| AT-007 | `semente` 2 e 3 vezes; `--conferir`; a skill 1.1.0 da main lendo a semente nova | arquivo igual; histórico com famílias e tabelas | gerações byte a byte iguais; histórico com 9 chaves de família e tabela (NFSE com 2 versões); `--conferir` 0 e, com a base mexida, 1; a 1.1.0 instala e passa o gabarito 14 de 14 com a semente nova (AVAL-C1-AT007-*) | PASS |
| AT-008 | grep no procedimento, na SKILL e no tema | seção "Atualização da base mãe", orientação rtc-proprio, frase removida | presentes; "chega numa versão futura" não aparece em nenhum lugar da skill (AVAL-C1-AT008) | PASS |
| AT-009 | log da rtc-documentos-fiscais real | 2514 bytes iguais + 1 `ingerir`; índice; validate 0 | sha dos 2514 bytes = 33bc50d0… (igual a 4eef9297); 1 entrada `ingerir` 2026-12-23 com o arquivo em `- arquivos:`; índice lista o arquivo; validate rc 0 com "1 file(s) changed…"; semente igual (AVAL-C1-AT009) | PASS |
| AT-010 | par; concorrente com flock; cp1252 + CRLF + cabeçalho `sdd-open:generated`; testes f79 e f87; gabaritos | conforme o AT | par: 1 ficha e `trazer` grava as 2 regras, com 2 linhas; o concorrente sai 1 com DECISÃO NÃO GRAVADA e 0 mudados (regra, família e tabela); a cópia da skill em CRLF e com cabeçalho roda; "você mudou" sem falso positivo; texto que saiu guardado (AVAL-C1-AT010-*) | PASS |
| AT-011 | registro como pasta, link, link quebrado e 444 × regra, família e tabela × as 3 decisões; retomada; sdd/ em 555 | sai 1, árvore igual; retomada muda só o registro | 36 de 36 com rc 1, 0 mudados e o alvo do link intacto; retomada de 5 itens: rc 0, só o RTC_SEMENTE.md muda, 1 linha `trazer`, e a 3ª vez dá "JÁ DECIDIDA" (AVAL-C1-AT011-*) | PASS |
| AT-012 | conferir_log do teste sobre as 2 bases reais e as sabotagens | bases reais passam; sabotagens reprovam | reais OK; `revisar` sem revisor reprova; arquivo fora da lista reprova; controle com `revisar` + revisor passa; validate_kb.py igual à main (AVAL-C1-AT012) | PASS |
| AT-013 | frase de injeção em regra, família e tabela | mesmo rc, ids e número de fichas; frase recuada ≥6; `trazer` muda exatamente 4 arquivos | rc 0/0, ids iguais, 7/7 fichas; recuos 6, 8 e 6; `trazer` muda o item, o log, o índice e o registro (AVAL-C1-AT013-injecao) | PASS |
| AT-014 | `*`, `?`, todas, all, TODAS, lista com vírgula, espaço, `[…]`, curinga em caminho, 2 posicionais | recusa sem gravar | todos com rc 1 (posicionais: rc 64) e 0 mudados (AVAL-C1-AT014) | PASS |

ACHADOS

A1. [bloqueia · AT-006] `decidir` com id de regra fora da lista dá Traceback quando a lista tem família ou tabela.
Em scripts/motor_revisao.py:2979 (e nas 2 cópias), `dono = next(... for c in x["cadeia"])` percorre também os itens de família e tabela, que não têm a chave `cadeia`. Sai rc 1 com `KeyError: 'cadeia'`, sem a mensagem "não está na lista… rode novidades". Nada é gravado. Acontece com qualquer erro de digitação no id de regra (LC-NAO-EXISTE, lc-9-art-9) e com regra que não mudou (LC-9-ART-1), sempre que a semente traz família ou tabela, ou seja, em toda atualização real. O teste test_at006_item_fora_da_lista… só cobre id de família e de tabela. No controle, com uma semente só de regras, aparece a mensagem certa.
Reprodução (AVAL-C1-AT006-regra-fora-da-lista-traceback.log):
```
cd <temporario>/aval && OPEN=<projeto> /usr/bin/python3 -B fx.py c1
RTC_SEMENTE=c1/s.json /usr/bin/python3 -B <projeto>/.agents/skills/sdd-rtc-review/scripts/rtc_review.py decidir c1/proj LC-NAO-EXISTE adiar --quem Av --quando 2027-03-02T12:00Z
→ Traceback … KeyError: 'cadeia'   (rc=1)
```
Conserto provável: `x.get("cadeia", ())`, e um caso de regra no teste do AT-006.

A2. [bloqueia · gate] publish-gate G3: tests/test_f87_rtc_s4.py e .agents/skills/sdd-rtc-review/assets/RTC_SEMENTE_TEMPLATE.md não estão no MANIFEST.txt.
Os dois estão no Git, e o `grep -x` no MANIFEST.txt dá 0. Por isso o verify_gate sai 1.
Reprodução (AVAL-C1-gate-publish-gate-manifest.log):
```
P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P
→ ⛔ undeclared file: … (2 arquivos) · publish-gate BLOCKED · rc=1
```

A3. [baixo · observação] A ficha de tabela mostra "· 19 linha(s)", que são linhas do texto do JSON e não linhas da tabela.
Minha x3 tem 2 linhas de dados. Vem de motor_revisao.py:2493 (`len(...splitlines())`). Um contador lê isso como o número de linhas da tabela. Sugestão: "19 linha(s) de texto", ou contar as entradas.

A4. [baixo · observação] A descrição de tabela passa caractere de controle (ESC) cru para o terminal.
A quebra de linha é juntada; numa regra, ela é recuada. Mas com `\x1b[2J` na `descricao` de x3, o ESC sai cru na linha "descrição:". É uma sequência de terminal (limpa a tela) vinda da semente. Não fere o AT-013, porque a frase fica recuada, os ids iguais e nada é gravado.
Reprodução: AVAL-C1-AT013-quebra-de-linha.log, na linha 105 (`^[[2J`).

A5. [baixo · já existia] Comportamento de antes, que agora vale também para família e tabela, só para registro:
- `anotar_indice` acrescenta a linha em "Alterado desde a última revisão" e mantém a frase "Nenhum arquivo alterado desde a última revisão." logo acima. O gate.sh da sdd-kb troca a frase. Vem da s2 (d7aaa8b0).
- Numa base em CRLF, o log.md e o index.md ficam com fim de linha misto depois do `trazer` (AVAL-C1-AT010-cp1252-crlf-generated.log).

NAO_VERIFICADO: o Windows de verdade (msvcrt) e a execução como root. Simulei no Mac só o cp1252, o CRLF e o cabeçalho.
>>>
