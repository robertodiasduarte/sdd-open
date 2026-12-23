<<<AVALIACAO
veredito: NEEDS_WORK

## Resumo

Avaliei o HEAD 6587a61e, ciclo 2. A1 a A4 estão consertados, e provei por execução. Para A1 e A4, também sabotei o conserto num clone descartável, e o teste novo ficou vermelho. A5 continua como estava (é baixo e já existia).

O veredito é NEEDS_WORK por dois motivos.

1. **O Verify Gate do DEFINE, como está escrito, sai 1 agora.** O passo `check-versions --base origin/main` reprova porque a branch está atrás da origin/main: a release v2.69.1 da sdd-compartilhar (477413c8) entrou depois que a branch saiu. A s4 não tem culpa disso. Num clone em `<temporario>`, fiz o merge da origin/main, que entra sem conflito, e ali o check-versions sai VERDE. O conserto é o "fetch e merge da main" que as Constraints já pedem antes do push.
2. **Achado novo A6, que bloqueia pelo AT-006.** Quando o `alcance.json` ou uma tabela do aluno não está em UTF-8, `novidades` e `decidir` dão Traceback em vez de "não é JSON válido… corrija". O caso típico é um arquivo salvo em cp1252 com acento.

Rodei o gate inteiro trocando só `--base origin/main` pelo merge-base, 7bc760d0 (AVAL-C2-gate-com-base-no-merge-base.log). Resultado dos passos:
- check-versions: VERDE
- MOTOR IGUAL — 2 skills
- SEMENTE IGUAL À BASE MÃE (146 arquivos)
- validate_kb das 2 bases: PASS
- s4 com cp1252: sem pulo
- test_f87*: 256 testes, OK
- test_f79*: 125 testes, OK
- gabaritos: 14 de 14 (RTC) e 10 de 10 (NBC)
- publish-gate: GREEN
- testes-por-modulo: 4937 testes, com 1 falha, em `test_python_resolver.Limpeza`. A s4 não mexe nesse arquivo (diff contra a origin/main: 0 linhas). É a falha conhecida da guarda de `rm` dentro da sessão do Claude, e não a atribuo à s4.

Não gravei nada no projeto além dos `AVAL-C2-*.log`. Não rodei `decidir` nem `instalar` contra `sdd/kb/`. Não fiz commit, push nem stash.

## Achados do ciclo 1

| Achado | Situação | Prova |
|---|---|---|
| A1 | **RESOLVIDO** | `decidir` com LC-NAO-EXISTE, lc-1-art-5, LC-1-ART-1 (regra que não mudou), caminho de regra e id vazio, com a semente trazendo família e tabela: todos dão rc 1, "não está na lista… rode novidades" e 0 mudados (AVAL-C2-A1-regra-fora-da-lista.log). O ramo do par também funciona: LC-1-ART-1 responde "vem junto com LC-1-ART-6… decida LC-1-ART-6" (AVAL-C2-A1-AT010-par-com-familia-e-tabela.log). Voltei o `x["cadeia"]` no clone e regerei o motor: `test_at006_item_fora…` falha com `KeyError: 'cadeia'` (AVAL-C2-A1-A4-sabotagem-no-clone.log). |
| A2 | **RESOLVIDO** | Os 2 arquivos estão no MANIFEST.txt (linhas 228 e 1136), e o publish-gate sai GREEN, com G3 "tree and manifest match" (AVAL-C2-A2-publish-gate-manifest.log). |
| A3 | **RESOLVIDO** | A ficha agora diz "19 linha(s) de texto". |
| A4 | **RESOLVIDO para a descrição** | ESC e BEL da `descricao` viram espaço. Sabotado no clone, o teste `Avaliador1` falha (AVAL-C2-A3-A4-controle-e-linhas.log). O que restou está em A7. |
| A5 | **NÃO MUDOU** (baixo, já existia) | O índice mantém "Nenhum arquivo alterado desde a última revisão." acima da linha nova. Numa base em CRLF, depois do `trazer` o index.md fica com 16 CRLF e 2 LF e o log.md com 5 CRLF e 6 LF (AVAL-C2-A5-indice-frase-e-crlf.log). |

## Tabela por AT

Todas as sondas usam fixtures sintéticas em `<temporario>`, montadas com a própria `Base` de tests/test_f87_rtc_s4.py (base mãe v1→v2, os 7 casos).

| AT | sonda | esperado | observado | resultado |
|---|---|---|---|---|
| AT-001 | `instalar` com a base instalada (fixture c1) e sem nada novo (c-v1) | contagem por base, "não foi alterada", aponta o `novidades`; 0 gravações | leg 1·3·1·0 e doc 0·0·1·1; aponta o `novidades`; sem nada novo, diz "não traz regra, família nem tabela"; 0 mudados nos 2 | PASS |
| AT-002 | `novidades` com os 7 casos | 7 fichas com tipo e aviso; contagem dos outros arquivos; não grava | 7 de 7, com tipo e avisos certos (PROP-1, leitura B, você mudou); tabela "vale a partir de 02/02/2027"; "2 outro(s) arquivo(s)"; 0 mudados | PASS |
| AT-003 | `trazer` da família NFE e da tabela t3, `recusar` LC-2 com motivo, `adiar`, `trazer` LC-1-ART-4 | 1 entrada muda (JSON comparado); log e índice; 1 linha por decisão; linhas anteriores iguais | campos do topo iguais, só NFE mudou e as outras ficaram iguais; recusar e adiar mudam só o registro; +1 linha por decisão e as anteriores idênticas; registro = molde + 5 linhas; a linha diz "vence a interpretação adotada B" | PASS |
| AT-004 | o aluno muda NFSE e t1 (fixture c-mudou) | "você mudou" e "adiar"; texto guardado; recusado não volta | os dois avisos aparecem; o texto inteiro vai para "## Texto que saiu"; a NFSE recusada some do `novidades` | PASS |
| AT-005 | sha da rtc-proprio depois do `novidades` e de 7 decisões; links que apontam para a rtc-proprio | avisos certos; rtc-proprio igual | o hash da rtc-proprio fica igual o tempo todo; uma pasta de tabelas ou uma regra que é link para a rtc-proprio é recusada ("gravaria em rtc-proprio"), com 0 mudados | PASS |
| AT-006 | 10 caminhos ruins na semente (rtc-proprio, `..`, absoluto, `\`, RTC-PROPRIO, rtc-Proprio, `C:/`…); alcance truncado; prefixo repetido; item fora da lista; recusar sem motivo ou com motivo em branco | recusa sem gravar, dizendo o que corrigir | todos recusam com 0 mudados e mensagem; **mas** um alcance.json em cp1252 dá Traceback (A6) | **FALHA** (A6) |
| AT-007 | `semente` 2 vezes, nova e sobre a anterior; `--conferir` no Open | arquivo igual; histórico com famílias e tabelas | `cmp` igual nos 2 casos; histórico com 8 chaves de família e tabela (NFE com 2 versões); `--conferir` diz IGUAL | PASS |
| AT-008 | grep no procedimento, na SKILL e no tema | seção, linha `revisado por`, orientação rtc-proprio, frase antiga fora | procedimento.md:408 tem a seção, com os 4 passos e `- revisado por: <nome>, <AAAA-MM-DD>`; SKILL.md:142 tem a orientação; "chega numa versão futura" aparece 0 vezes | PASS |
| AT-009 | log e índice reais da rtc-documentos-fiscais (só leitura) | 2514 bytes iguais + 1 `ingerir`; índice; validate 0 | sha 33bc50d0… igual ao de 4eef9297; exatamente 1 entrada `ingerir` 2026-12-23 com o arquivo em `- arquivos:`; o índice lista o arquivo; validate rc 0 com "1 file(s) changed" | PASS |
| AT-010 | par; concorrente com flock (regra, família e tabela); skill copiada com CRLF e cabeçalho gerado + cp1252 + base em CRLF | conforme o AT | o par traz as 2 regras, iguais à semente, com 2 linhas; o concorrente dá rc 1, DECISÃO NÃO GRAVADA e 0 mudados ×3; com cp1252, CRLF e cabeçalho, roda sem MOTOR ALTERADO, a regra editada é a única marcada e o texto que saiu fica guardado | PASS |
| AT-011 | registro como pasta, link, link quebrado e 444 × regra, família e tabela × trazer, recusar e adiar; queda na gravação do registro (5 itens); queda depois do "texto que saiu" | rc 1 e árvore igual; a retomada muda só o registro e deixa 1 linha | 36 de 36 corretos e o alvo do link intacto; a retomada dá rc 0, muda só o RTC_SEMENTE.md, deixa 1 linha e a 3ª vez diz "JÁ DECIDIDA"; com a queda depois do texto que saiu fica 1 bloco só, e a linha sai igual à do trazer sem queda | PASS |
| AT-012 | `conferir_log` do teste sobre as 2 bases reais e as sabotagens | bases reais passam; as sabotagens reprovam | bases reais OK; `revisar` sem revisor reprova; arquivo tirado da lista reprova; `revisado por` com nome vazio reprova; o controle com revisor passa; diff do validate_kb.py contra a main: 0 linhas | PASS |
| AT-013 | fixture com a frase de injeção (regra, família, tabela) | mesmo rc, ids e número de fichas; recuo de 6 ou mais; `trazer` muda os 4 arquivos | rc 0 nas duas; mesmos 7 ids; recuos 6, 8 e 6; cada `trazer` muda exatamente o item, o log, o índice e o registro; SKILL e procedimento dizem "dado, nunca instrução" | PASS |
| AT-014 | 16 formas (`*`, `?`, todas, ALL, Todas, tudo, `,`, `;`, espaço, `[…]`, curinga em caminho e em `alcance.json:*`) e 2 posicionais | recusa sem gravar | todas dão rc 1, "uma decisão por item" e 0 mudados; os 2 posicionais dão rc 64 com "uma decisão por item" | PASS |

## Achados

**G1. [bloqueia o gate · fora do código da s4] `check-versions --base origin/main` reprova porque a branch está atrás da main.**
A origin/main ganhou 477413c8, a release v2.69.1 da sdd-compartilhar, depois do merge-base 7bc760d0. Por isso o gate vê a sdd-compartilhar da branch como "mudou e a versão não subiu (1.0.1 -> 1.0.0)".
Reprodução, na raiz:
```
/usr/bin/python3 scripts/check-versions.py --base origin/main   → FAIL sdd-compartilhar … rc 1
```
Com `--base $(git merge-base HEAD origin/main)` sai VERDE. `git merge-tree --write-tree HEAD origin/main` mostra que o merge entra sem conflito. Num clone com o merge feito, o check-versions sai VERDE (AVAL-C2-gate-check-versions-atras-da-main.log e AVAL-C2-gate-check-versions-apos-merge-num-clone.log).
Conserto: `git fetch && git merge origin/main` na branch, e rodar o gate de novo.

**A6. [bloqueia · AT-006, mesmo critério do A1] Arquivo do aluno fora de UTF-8 dá Traceback em vez de "não é JSON válido… corrija".**
`ler()` (scripts/motor_revisao.py:169) abre o arquivo em UTF-8 estrito, fora do `try` de `ler_alcance`. Isso acontece nas linhas 2354, 2783 e 2821. Com o alcance.json da base salvo em cp1252 com acento, `decidir` e `novidades` saem com rc 1 e `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe7`. O `novidades` inteiro cai, e o aluno não vê nenhuma ficha. Nada é gravado (0 mudados). A tabela do aluno em cp1252 tem o mesmo efeito. O DEFINE põe "Windows com cp1252" nas Constraints, e JSON fora de UTF-8 não é JSON válido (RFC 8259 §8.1).
Reprodução (AVAL-C2-achado-arquivo-do-aluno-fora-de-utf8.log e AVAL-C2-achado-tabela-e-regra-do-aluno-fora-de-utf8.log):
```
cd <temporario>/aval && OPEN=<projeto> /usr/bin/python3 -B fx.py c1    # a fixture Base do teste da s4
/usr/bin/python3 -c "p='c1/proj/sdd/kb/rtc-legislacao/alcance.json';t=open(p,encoding='utf-8').read().replace('\"motivo\": \"exemplo\"','\"motivo\": \"exceção do escritório\"',1);open(p,'w',encoding='cp1252').write(t)"
RTC_SEMENTE=c1/semente.json /usr/bin/python3 -B <projeto>/.agents/skills/sdd-rtc-review/scripts/rtc_review.py decidir c1/proj rtc-legislacao/alcance.json:LC-2 trazer --quem Av --quando 2027-03-02T12:00Z
→ Traceback … UnicodeDecodeError (rc 1); o mesmo com `novidades c1/proj`
```
Conserto provável: ler o alcance.json e a tabela do aluno dentro do `try`, já que `UnicodeDecodeError` é um `ValueError`, e dizer "não está em UTF-8: salve como UTF-8". Também vale um caso no `test_at006_alcance_do_aluno_invalido…`.
O mesmo vale para o `sdd/RTC_SEMENTE.md` e para as regras do aluno fora de UTF-8, mas isso já existia: `ler()` era igual na main, e a NBC também é afetada. Para esses, baixo.

**A7. [baixo · resto do A4 e do AT-013] O título da regra sai cru no cabeçalho da ficha.**
O `titulo:` do frontmatter vai sem `sem_controle` e sem recuo para a linha `regra i de n · base · id — <título>`:
- Com `titulo: "Regra \x1b[31mVERMELHA\x1b[0m"` na semente, o ESC sai cru (linha 42 do log, `<1B>[31m`).
- Com a frase de injeção no título, ela sai na coluna 0.

O AT-013 só fixa texto, motivo e descrição, então isso não o reprova, mas é a mesma classe do A4. Além disso, o `sem_controle` deixa passar o C1 U+009B (CSI de 8 bits): `<9B>2J` na descrição.
Reprodução: AVAL-C2-A3-A4-controle-e-linhas.log (mut4.py sobre a semente de c1) e AVAL-C2-AT013-frase-no-titulo.log.

**A8. [baixo · observação] Mensagens menores.**
- "→ →" duplicado nas linhas de correção.
- `decidir` com id vazio diz "  não está na lista".
- O `conferir_log` do teste aceita `## [..] Revisar | …` com maiúscula sem revisor, porque compara o verbo exato.

## NAO_VERIFICADO

- Windows de verdade (msvcrt) e a execução como root. No Mac, simulei cp1252, CRLF e o cabeçalho.
- O gate exatamente como escrito, com `--base origin/main`, depois do merge da main na branch. Só provei o check-versions num clone com o merge. Os outros passos passaram com o merge-base.

## Arquivos

Logs gravados: `<projeto>/sdd/reports/evidence/SDD_RTC_s4/AVAL-C2-*.log`, 35 arquivos. Os caminhos estão trocados por `<projeto>` e `<temporario>`. Num deles, um prefixo de sha com 11 dígitos virou `<sha256 encurtado>`.

Ferramentas da avaliação, fora do projeto: `<temporario>/aval/` (fx.py, pr.py, log.sh e o clone com o merge).
>>>
