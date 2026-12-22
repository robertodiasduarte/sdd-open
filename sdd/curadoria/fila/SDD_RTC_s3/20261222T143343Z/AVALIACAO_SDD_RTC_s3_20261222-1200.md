<<<AVALIACAO
veredito: NEEDS_WORK (1 achado, severidade baixa; o A1 do ciclo 1 está consertado)

Ciclo 2 · SDD_RTC_s3 · HEAD d5e986fe. Não editei código nem documento. Gravei só os logs AVAL-30 a AVAL-36, em sdd/reports/evidence/SDD_RTC_s3/. Os caminhos foram trocados por <projeto>, <home> e <temporario>; nenhum log tem número de 11 dígitos. O sdd/reports/BUILD_REPORT_SDD_RTC_s3.md, que aparece sem commit, não é meu.

| AT | sonda | esperado | observado | resultado |
|---|---|---|---|---|
| AT-001 | `nbc_review.py`/`rtc_review.py alarme` sobre DEFINE com termos só nas 5 linhas excluídas e com o mesmo termo numa outra linha (AVAL-33); test_at001 (AVAL-36) | SEM ALARME / ALARME, nada gravado | sem.md: SEM ALARME nos dois; com.md: ALARME (balancete; CBS); a pasta continua só com os 2 arquivos | PASS |
| AT-002 | test_at002 (AVAL-36) | passo 14: sequência NBC→RTC, linha N.A., marcador | OK (parte de 321 testes OK) | PASS |
| AT-003 | p_titulo.py: revisoes-define + verify-gate.sh --checar (AVAL-30); test_at003 (AVAL-36) | todo achado sem decisão ⇒ exit 5 | título normal ⇒ 5; **título recuado (1 a 3 espaços) ou dentro de citação, sem linha Decisão ⇒ 0** | FALHA (ver A1-c2) |
| AT-004 | test_at004 (AVAL-36); texto da leitura manual (AVAL-34) | seguir, drive, design e ux param; leitura manual completa | testes OK; a lista "pare se:" tem a forma, o relatório cortado, a data válida e a leitura escolhida | PASS |
| AT-005 / AT-006 | test_at005/006 (AVAL-36) | só avisa; dispensa com motivo, nome e data | OK | PASS |
| AT-007 | test_at007 (AVAL-36); os 2 gabaritos (AVAL-31) | tipo do achado da NBC conferido | OK | PASS |
| AT-008 | p_decisoes.py (AVAL-32) | sem motivo ⇒ recusa sem mudar arquivo; aplicar grava a pendência | adiar, recusar ou trocar sem motivo ⇒ rc=1, nada mudou; data 2026-02-30 e hora 25:70 recusadas; aplicar grava "Pendência adiada (A1 · AT-003) … motivo … · sdd/reviews/NBC_REVIEW_X.md" | PASS |
| AT-009 | os 2 gabaritos (AVAL-31); NBC antigo, adiado sem motivo (AVAL-34); módulos f87 e f79 (AVAL-36) | 14/14, 10/10, antigo aceito | "APROVADO — 14 de 14", "APROVADO — 10 de 10"; antigo ⇒ 0, novo ⇒ 5 "A1 sem motivo"; 321 testes OK | PASS |
| AT-010 | test_at010 (AVAL-36); `gerar-motor-revisao.py --conferir` (AVAL-31) | motor achado pelo link; MOTOR ALTERADO | OK; "MOTOR IGUAL — 2 skills" | PASS |
| AT-011 | p_decisoes.py (AVAL-32) | fora da raiz ⇒ recusa, sha igual | registrar num link para fora: rc=1; aplicar com DEFINE fora e por link que resolve fora: rc=1 "DEFINE NÃO ALTERADO"; sha do lado de fora igual | PASS |
| AT-012 | test_at012 (gera o starter de fato, com a v9.9.9 de teste); check-versions --base origin/main (AVAL-31) | 22 skills; rtc roda sem sdd/bin | OK; "29 skills com versão coerente" VERDE | PASS |
| AT-013 | `testes-por-modulo.py --fatia i/16 --lista` (AVAL-35) | Projeto com no máximo 4 por unidade; cada teste 1 vez | 1179 unidades, 0 repetidas; Projeto: 28 testes em 7 partes (4 cada) | PASS |
| AT-014 | p_decisoes.py (AVAL-32); test_at014 (AVAL-36) | anteriores legíveis; repetir não muda nada | só mudar a hora ⇒ "DECISÃO JÁ GRAVADA", nada mudou; 3 trocas ⇒ 3 linhas "Decisão anterior" com quem, quando e motivo | PASS |
| AT-015 | test_at015 (AVAL-36) | escrita fora do relatório ⇒ descartada, gate sai 5 | OK | PASS |

Sobre AT-002, AT-004 (seguir e drive), AT-005, AT-006, AT-007, AT-010, AT-012 e AT-015: a prova é a execução dos testes do módulo, que rodam os scripts. Não escrevi sonda própria para eles.

Ficaram de fora o `cmd` inteiro do Verify Gate (montar-pacote e publish-gate) e a suíte inteira, por causa da regra do ambiente. O recibo continua sendo o VERIFY-GATE-final.log que já existe.

Reverificação do achado do ciclo 1:
- **A1 (baixa) — não se reproduz.** sdd-design/SKILL.md:102-103, sdd-ux-review/SKILL.md:113-114 e sdd-design/web/MODO_WEB.md:154 dizem agora "adiado sem motivo (exceto no relatório NBC antigo, de títulos sem o tipo)". O script se comporta igual ao texto: NBC novo adiado sem motivo ⇒ exit 5 "A1 sem motivo"; NBC antigo, sem tipo ⇒ exit 0 (AVAL-34). O teste `RevisaoExterna2.test_r2_e_r4_a_leitura_manual`, que falhava no AVAL-A1.antes.log, passa no AVAL-36.

ACHADOS

**A1-c2 (baixa) · AT-003 — achado cujo título está recuado de 1 a 3 espaços, ou dentro de citação (`> ###`), some do relatório, e a trava passa com ele sem decisão.**

No Markdown, `   ### A2 · …` (até 3 espaços antes) é um título de verdade. `sdd/bin/revisoes-define.py` só reconhece títulos a partir da coluna 0:
- `re.match(r"#{3,6}\s+(.*)", l)` em `ler_relatorio`;
- o mesmo vale para `#{1,2}\s+A\d+` e `#\s`.

Por isso o achado não é lido, não vira "título fora da forma" e não conta como "sem decisão". O AT-003 pede exit 5 também com "título … que não pertence a um achado lido".

O furo só aparece quando as duas coisas juntas acontecem: o título recuado e nenhuma linha `**Decisão:**` sob ele. Se houver a linha `pendente`, ela cai no achado anterior e a trava já reprova por "duas no mesmo". A leitura manual não tem o furo, porque quem lê vê o título.

Reprodução (AVAL-30; a sonda está em <temporario>/probes/p_titulo.py):
1. Projeto temporário com `sdd/bin` copiado e `git init`. O DEFINE tem `| **Governança** | N.A. — teste | … |`, `| **Revisão NBC** | N.A. — sem termo do alarme | … |` e `| **Revisão RTC** | RTC_REVIEW_X.md · 1 achado | … |`, mais um Verify Gate com `cmd: "true"`.
2. `sdd/reviews/RTC_REVIEW_X.md` = `.agents/skills/sdd-rtc-review/evals/relatorios/sintetico-simples.md`, com o A1 decidido (`**Decisão:** aplicar · **Quem:** Contadora Exemplo · **Quando:** 2026-12-21T10:00Z · …`). Antes de `## Fora da base`, insira um `### A2 · AT-002 · divergente · correção · Corrigir` com 1 espaço antes de `###`, e as linhas `- **O DEFINE diz:** x` e `- **A regra diz:** y`.
3. `python3 sdd/bin/revisoes-define.py sdd/features/DEFINE_X.md` ⇒ `RESULTADO: REVISÕES FECHADAS`, exit 0. `bash sdd/bin/verify-gate.sh --checar sdd/features/DEFINE_X.md` ⇒ exit 0.

O resultado é o mesmo com 3 espaços e com `> ### A2 …`. O controle, com o mesmo A2 sem recuo, sai 5 "A2 sem decisão".

Conserto sugerido: tratar 0 a 3 espaços (e `>`) antes de `#` como título, também em `#{1,2}\s+A\d+` e `#\s`. Ou recusar como "título de achado fora da forma" qualquer linha que, sem o recuo e sem o `>`, case com `#{1,6}\s+A\d+`. Acompanhar com uma fixture negativa por variante.

Observação, não é achado: o AVAL-11 do ciclo 1 já registrava que uma decisão escondida num comentário HTML de várias linhas passa como decidida. É o inverso deste caso, e o DEFINE não fala de comentário.
>>>
