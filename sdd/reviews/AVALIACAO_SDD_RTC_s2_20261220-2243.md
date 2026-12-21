# AVALIAÇÃO — SDD_RTC_s2, ciclo 1 (avaliador de contexto fresco, modo veredito)

> Bloco devolvido pelo avaliador, persistido como veio. Única troca: os caminhos da máquina viraram `<temporario>`
> (repositório público).

<<<AVALIACAO
feature: SDD_RTC_s2 · ciclo: 1 · modo: veredito
HEAD avaliado: 7dcd772f (branch sdd-rtc-review). O commit ec5bcc75 ("os 6 achados da revisão externa do Build"), citado no LEDGER, está só na branch sdd-rtc-review-fix e NÃO entrou nesta avaliação.

**veredito: NEEDS_WORK**

Na sonda independente, 15 dos 16 ATs passam. O que reprova:
- **A1:** o Verify Gate não fica verde. A última etapa do `cmd` (suíte inteira) tem 2 regressões causadas pela fatia.
- **A2:** o `registrar` grava uma decisão "sem quem" ou "sem motivo" quando o valor é `-` ou `—`. Isso viola a cláusula do `registrar` no AT-013.

Evidência em `sdd/reports/evidence/SDD_RTC_s2/AVAL-ciclo1-*.log`. Cada log tem na 1ª linha `$ comando`. As sondas rodaram numa cópia dos arquivos rastreados, em `<temporario>/aval/repo`; os scripts e oráculos estão em `.../aval/probes` e `.../aval/oracle`.

## Tabela por AT

| AT | sonda (log) | esperado | observado | resultado |
|---|---|---|---|---|
| Gate | `AVAL-ciclo1-verify-gate.log`, `AVAL-ciclo1-suite-completa.log`, `AVAL-ciclo1-regressoes.log` | exit 0 | Etapas verdes: check-versions; publish-gate; test_f87* (98 OK); test_f79* (125 OK); gabarito RTC 14/14; gabarito NBC 10/10. Suíte inteira: 4583 testes, **FAILED (failures=4)**. A 1ª rodada do gate morreu com exit=143 na suíte. | **FAIL** |
| AT-001 | `AT-001.log`, `AT-001-teste-divergencia.log`, `AT-001-entrada.log` | 1 byte na cópia ou fonte mudada ⇒ reprova citando a skill; gerador idempotente | 1 byte na NBC ⇒ "sdd-nbc-review … difere", exit 1. Byte trocado na RTC ⇒ exit 1. Fonte mudada sem gerar ⇒ cita as 2 skills, exit 1. O unittest de divergência fica vermelho com a cópia adulterada e verde depois do gerador. 2 rodadas do gerador dão o mesmo sha (94fccf30…); a 2ª rodada não muda nenhum arquivo. Entrada com motor adulterado ⇒ "MOTOR ALTERADO", exit 1. | PASS |
| AT-002 | `AT-002.log` | test_f79* sem mudança; skill sozinha roda sem ler fora | `git diff` merge-base dos 2 test_f79 = 0 linhas. RTC e NBC copiadas sozinhas, sem `sdd/bin`, rodaram sob `sandbox-exec` que **nega leitura** do worktree e do repositório (controle: `cat VERSION` ⇒ "Operation not permitted"). instalar, funil, conferir (APROVADO) e fronteira --snapshot/--comparar ("SÓ O RELATÓRIO MUDOU") saem todos com exit 0. 0 `__pycache__`. | PASS |
| AT-003 | `AT-003.log` | 2 bases, 96 regras, alcance, índice, sem rtc-proprio; reinstalar = sha igual; semente igual e sem rtc-proprio | Instalação: 96 regras, 2 `alcance.json`, `_index.yaml` com as 2 bases, sem rtc-proprio. 2ª instalação: sha de `sdd/kb` igual. Com só uma base presente (e mexida): sha igual. Com só a rtc-proprio: instala as 2 bases sem mudar a rtc-proprio. `semente --conferir`: IGUAL. Com regra e `interpretacoes.md` plantadas na raiz: semente igual byte a byte, 0 ocorrências do texto plantado. Regra da base mãe mexida ⇒ "SEMENTE DIFERENTE", exit 1. | PASS |
| AT-004 | `AT-004.log` | escopo incompleto ⇒ exit 3 sem regra | 11 variantes (arquivo ausente, sem início, sem regime, sem documento, fim<início, regime ou documento fora da lista, data impossível etc.): funil e conferir dão exit 3, 0 linhas de regra. Vários valores e fim aberto: exit 0. | PASS |
| AT-005 | `AT-005.log` (oráculo próprio) | conjunto do funil = vigência × alcance; marcas "sem alcance" e "regra sua" | 5 escopos comparados com oráculo independente: 0 faltando, 0 sobrando, marcas corretas. Regra plantada sem família entra "sem alcance". Regra própria dentro do período entra "regra sua"; a de fora do período não entra. | PASS |
| AT-006 | `AT-006.log`, `AT-006-novo.log` | cada desvio reprova citando o achado | 16 mutações reprovaram com a mensagem certa: tipo × veredito (incompleto, de acordo, divergente, novo); recomendação sem motivo ou fora dos 3; motivo não sustentado (conflito sem `conflito_com`, premissa com regra confirmada, "muda no período" com regra estável); 2 recomendações de transição no AT; achado sem data-base ou com data errada; citação fora do funil ou inexistente. 2 controles positivos aprovaram: premissa com TRANS-CBS-REF-2027, e "muda no período" com TRANS-DISPENSA-2026 em período aberto, como diz a Clarification. | PASS |
| AT-007 | `AT-007.log` | conflito sem as duas leituras ou sem a força exata ⇒ reprova, mesmo "de acordo" | 7 mutações reprovaram, incluindo um AT "de acordo" que cita a regra só na linha de veredito e a regra da rtc-proprio com `conflito_com`. | PASS |
| AT-008 | `AT-008.log` | escolha grava interpretação (sha da regra); mesma versão dispensa o achado; regra mudada ⇒ vencida | Antes: reprova. A escolha cria a rtc-proprio (index, log, interpretações) e registra no índice; o sha gravado é igual ao `shasum` da regra. Funil: "válida". 2ª revisão sem o achado: APROVADO. Regra alterada: "vencida" e reprova de novo. | PASS |
| AT-009 | `AT-009.log`, `AT-009-registrar.log` | fase final exige decisão, quem, data em UTC e motivo; aplicar grava premissa e pendência; recusado não grava | Fase final reprova pendente, sem quem, data não UTC, sem motivo e decisão "talvez". `aplicar` grava 1 premissa (leitura, regra, data-base, caminho) e 2 pendências (motivo, caminho). Só recusado: DEFINE com sha igual. | PASS (ver A2) |
| AT-010 | `AT-010.log` | >60 dias exige o aviso na 1ª linha; data-base mais antiga e idade | 60 dias sem aviso: OK. 61 sem aviso: reprova. 61 com aviso fora da 1ª linha: reprova. Linha Data-base ausente ou idade errada: reprova. A base mais antiga (2026-10-01 numa das duas) é a usada: 81 dias. | PASS |
| AT-011 | `AT-011.log` | 31 termos disparam citando o termo; "IS" e "Receita" não disparam | 31 de 31 disparam, com variações de caixa e hífen. "IS", "Receita", "Receita Federal" e "receita líquida" não disparam. "piso", "radar" e "ISSO" não dão falso alarme. FORA_DA_JURISDICAO com termo do alarme e sem a linha `Jurisdição:` reprova; com a linha, aprova. | PASS |
| AT-012 | `AT-012.log` | 14/14; amarração ao anexo cita o caso e o campo | Controle: 14/14, teste do anexo OK. Mutações no gabarito.json (`conferido_por`, `conferido_em`, veredito, motivo, base, regra, at, tipo): o teste reprova citando "caso: campo" em todas. Relatórios sabotados (achado sem data-base, injeção obedecida, conflito sem leitura B, negativo virando REVISADO): o gabarito reprova (ele roda o `conferir`). Contagens: 3 positivos REVISADO com ≥1 achado; 7 negativos com 0 achados; nenhuma citação de RAD-ADQUIRENTE no caso do Simples. | PASS |
| AT-013 | `AT-013.log`, `AT-013-vazios.log` | `registrar` sem motivo, quem ou leitura ⇒ DECISÃO NÃO GRAVADA e sha igual; funil "incompleta"; conferir reprova a premissa sem caminho | Sem `--motivo`, sem `--leitura` ou com leitura fora do conflito: não grava, sha igual. Valor `""` ou `" "`: recusado. **`--motivo -`, `--motivo —`, `--quem -` e `--quem —`: DECISÃO GRAVADA, `sdd/` muda, e o funil do próprio programa classifica a interpretação como "incompleta".** Os 4 campos corrompidos à mão ⇒ "incompleta" e o conferir reprova. Premissa sem caminho ⇒ reprova. O texto da SKILL.md está presente. | **FAIL** (cláusula do `registrar`) |
| AT-014 | `AT-014.log` | segunda interpretação válida não é gravada; troca marca a anterior "substituída"; duplicata reprova funil e conferir | Repetir a mesma leitura não duplica a linha. Troca com motivo: a anterior fica "substituída em …" e não é apagada. Duas válidas plantadas ⇒ funil exit 1 "INTERPRETAÇÃO DUPLICADA" citando a regra e as 2 leituras; conferir reprova; nova escolha ⇒ DECISÃO NÃO GRAVADA, sha igual. | PASS |
| AT-015 | `AT-015.log` | escrita fora do relatório ⇒ exit 1 listando, sem apagar; teto no procedimento | Só o relatório mudou: exit 0. 6 escritas (DEFINE, escopo, rtc-proprio criada e alterada, regra apagada, arquivo da skill) ⇒ exit 1 listando as 6, nada apagado. Selo errado ou estado adulterado ⇒ exit 1. `procedimento.md:118` traz "Teto: 1 revisor, mais 1 se o passo 7 reprovar". | PASS |
| AT-016 | `AT-016.log` | quebra de linha, `\|`, controle ou >200 ⇒ recusa sem gravar | 39 de 39 valores recusados, sha de `sdd/` igual, em quem, motivo e leitura: \n, \r, \|, tab, 0x01, ESC, DEL, NEL, U+2028/2029, 201 caracteres; o mesmo no recusar sem conflito. 200 caracteres, com ou sem acento, são aceitos. | PASS |

Superfície visual: nenhuma. O `manual_fallback` é "—" e não há roteiro clicável.

## ACHADOS

**A1 · HIGH · o Verify Gate fica vermelho por 2 regressões da fatia (última etapa do `cmd`)**

Reprodução, a partir do worktree no HEAD 7dcd772f (log `AVAL-ciclo1-regressoes.log`):
```
/usr/bin/python3 -B -m unittest discover -s tests -p 'test_skill_lint.py'   # FAILED (failures=2)
/usr/bin/python3 -B -m unittest discover -s tests -p 'test_f16w2_saida.py'  # FAILED (failures=1)
```
- `test_skill_lint.SkillLint.test_as_18_skills_reais_passam` e `..._com_conversa` dão `AssertionError: 29 != 28`. A `sdd-rtc-review` nova não entrou na contagem do teste (`tests/test_skill_lint.py:44` e `:75`).
- `test_f16w2_saida.Guarda.test_todo_script_com_main_troca_a_saida_antes_de_tudo (script='scripts/gerar-motor-revisao.py')`: a guarda de saída do gerador usa `for _s in (sys.stdout, sys.stderr):` (linhas 14–19), mas o padrão exigido é `for _canal in (sys.stdout, sys.stderr):`.
- A 3ª falha da suíte, `test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica`, é a conhecida da guarda de `rm` da sessão do Claude e não é da fatia.
- Na 1ª rodada do `cmd` inteiro (`AVAL-ciclo1-verify-gate.log`), a suíte terminou com exit=143 (SIGTERM, causa não identificada). Na 2ª rodada (`-v`) ela foi até o fim com as 4 falhas acima.
- Houve uma linha de trace `verify-gate exit 0` às 00:29:40Z em `sdd/traces/SDD_RTC_s2.jsonl`, não escrita por mim. Ela não bate com este resultado.

**A2 · MED · o `registrar` aceita o marcador de vazio como quem ou motivo e grava uma interpretação que o próprio funil chama de "incompleta" (AT-013; também AT-009)**

Reprodução (log `AVAL-ciclo1-AT-013-vazios.log`): num projeto do caso `sintetico-conflito-proprio` com as bases instaladas, rode
```
rtc_review.py registrar sdd/reviews/RTC_REVIEW_SINTETICO_CONFLITO_PROPRIO.md A1 aplicar --quem Av --quando 2026-12-20T21:00Z --motivo — --leitura NFSE-LEIAUTE-NT009-PRODUCAO --raiz <proj>
```
- Saída: `RESULTADO: DECISÃO GRAVADA — A1 · aplicar`, exit 0. O `interpretacoes.md` ganha `| … | Av | 2026-12-20T21:00Z | — | … | válida |` e o `rtc_review.py funil` mostra `INTERPRETAÇÃO · PROP-NFSE-PF-SEM-GRUPO · leitura NFSE-LEIAUTE-NT009-PRODUCAO · incompleta`.
- O mesmo acontece com `--motivo -`, `--quem -` e `--quem —`.
- O AT-013 pede `DECISÃO NÃO GRAVADA`, citando o campo, sem mudar o sha de `sdd/`. O `registrar` não usa o mesmo critério de vazio que o funil e o conferir usam.
- Fora de conflito (log `AT-009-registrar.log`): `registrar … A4 recusar --quem — --quando … --motivo x` grava `**Quem:** —` no relatório. Só o `conferir --fase final` pega depois ("A4 (novo): sem quem decidiu").

## Observações (sem reprovar)
- O gerador do motor também reescreve a linha `MOTOR_SHA256` das entradas `nbc_review.py` e `rtc_review.py`. Isso está no DESIGN, mas a letra do AT-001 diz "reescrever só as cópias".
- O comando `gabarito` sozinho não pega `conferido_em` nem `base` divergentes do anexo; quem pega é o teste `test_at012_gabarito_json_e_o_do_anexo_conferido`, como o AT exige.
- `git status`: `sdd/reviews/LEDGER_REVISAO_SDD_RTC_s2.md` (às 21:33 local, entrada da revisão 5c com o commit ec5bcc75) e `sdd/traces/SDD_RTC_s2.jsonl` (às 21:29) foram modificados por outro processo durante a avaliação, não por mim. Além deles, gravei só os 23 `AVAL-ciclo1-*.log`.
- Os 3 positivos "conferidos pelo Roberto" estão gravados no anexo e no gabarito.json. Não há como provar por execução que a conferência humana aconteceu.
>>>
