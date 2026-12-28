<<<AVALIACAO
feature: KB_DEGRAU_DECISAO_JUDICIAL_s3 · ciclo: 4 · commit avaliado: 02044995
**veredito: NEEDS_WORK (pela letra)**

**Resumo**
- O Verify Gate passou: exit 0, 563 testes, 0 falhas.
- Todos os cenários descritos no DEFINE passaram nas minhas sondas, nos 2 revisores.
- Quatro casos raros (A1 a A4) ainda contrariam a letra de um AT ou de um MUST.
- Nenhum dos quatro perde texto do aluno nem ocorre nas bases ou sementes publicadas.
- A linha 1.6 do DEFINE diz que o Roberto autorizou publicar com "o que sobrar de raro, sem perda de texto e fora das bases publicadas, como limite conhecido". Os quatro atendem às duas últimas condições. Se são "raros" o bastante, cabe a quem conduz ou ao Roberto dizer; o A1 é o que mais merece essa pergunta.

CONTAMINAÇÃO:
- Não abri BUILD_REPORT, DRIVE_REPORT, PROGRESS, ledger, pareceres anteriores nem logs AVAL-*, AVAL2-* e AVAL3-*.
- O contexto inicial trouxe um resumo de três defeitos do 3º ciclo (conflito nulo, link quebrado e link para outra base), e li o diff do conserto (536b4e4f) e as linhas de revisão do DEFINE e do DESIGN. Re-sondei esses três pontos com casos meus, e passaram.
- As sondas reaproveitam a montagem de base fictícia de `tests/test_f93_trazer_ficha.py`; os cenários e as verificações são meus.

## Tabela por AT (NBC e RTC, dados fictícios)

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | regra com fonte nova, apoio que repete outra solução, conflito com ato e regra; catálogo CRLF com linha própria do aluno | cada linha que falta entra 1 vez; as outras iguais em bytes | igual ao esperado | PASS no cenário; **FALHA** no caso raro A3 |
| 002 | trazer, adiar e recusar | fichas iguais à semente, citadas no log e no índice; recusar e adiar não mudam a base | igual ao esperado | PASS |
| 003 | os 4 cenários juntos; par que substitui; ato de duas regras; 7 formas de link para fora da base; regras reais com conflito | `validate_kb` 0, sem alerta falso | igual ao esperado; o ato de duas regras avisa da outra e termina em 0 | PASS nos 4 cenários; variante A1 reprova a base |
| 004 | conflito novo; índice que cita só R-10 e R-1-A; seção em tabela; `null`, `~`, vazio, `[]`, `[ ]` | 1 linha nova, linhas antigas iguais; nulo não gera linha | igual ao esperado | PASS |
| 005 | aluno na v1 e semente na v3; base toda em CRLF | ficha e linha atualizadas, sem "você mudou" | igual ao esperado | PASS |
| 006 | aluno editou a ficha, a linha ou as duas; tipo muda com ficha editada | o editado fica, o resto vem, o aviso cita o ato | igual ao esperado | PASS |
| 007 | ato sozinho: trazer, recusar, adiar; 4 travas; A→B→A→B; recusa e volta; data que volta no log; arquivo e pasta sem leitura; link quebrado | item próprio, 1 linha no registro; trava com exit 1 e 0 arquivos | igual ao esperado | PASS nesses cenários; **FALHA** no caso raro A2 |
| 008 | regra com 4 atos; decidir a ficha sozinha; regra adiada | 4 linhas `Ato:`; exit 1 com "decida R-1" | igual ao esperado | PASS |
| 009 | queda em cada arquivo gravado (regra e ato), retomada no dia seguinte; queda no 2º trazer do mesmo ato | completa, 1 entrada no log e 1 no registro, base aprovada | igual ao esperado | PASS |
| 010 | 8 destinos que são link para fora; latin-1; link quebrado; ESC e BEL na ficha; fonte inexistente | 0 arquivos fora da base, sem Traceback, sem caractere de controle | igual ao esperado | PASS; resíduo A4, no id do catálogo |
| 011 | 2 versões; gerar 2 vezes; ato que sai da base mãe | sha das versões, bytes iguais, histórico mantido | igual ao esperado | PASS |
| 012 | `comparar-motor.py v2.74.0`; regra sem ato com apoio e conflito nulos, v2.74.0 × agora; sementes publicadas | 0 diferenças | 0 diferenças | PASS |
| 013 | textos das 2 skills, cópias, versões 1.3.0, `check-versions` | textos presentes, cópias iguais | igual ao esperado | PASS |
| 014 | sha de antes e depois; texto editado guardado; 3 arquivos só leitura; ficha editada com queda em 5 pontos | trilha completa; sem registro, 0 arquivos | igual ao esperado; o texto do aluno nunca faltou no registro | PASS |

**Bases reais**
- Instalei as sementes RTC da v2.64.0 e da v2.70.0 e trouxe os 14 itens da semente de hoje. Com o motor da v2.74.0 a base termina reprovada; com o desta versão termina aprovada, sem alerta falso.
- Tirei da base do aluno 18 regras NBC e 21 RTC com `conflito_com` e as trouxe de volta. As bases terminam aprovadas. Os avisos no meio do caminho eram verdadeiros.

**Outros resultados**
- `sdd/kb/`, `sdd-kb` e as 2 sementes têm 0 arquivos mudados.
- As sondas principais também passaram no Python 3.9.6 (144 verificações).
- Não há superfície visual.

## ACHADOS

**A1 · média · o ato com cópia guardada em `fontes/` deixa a base reprovada**
- **Reprodução:** instale a v1. Na v2, a R-1 ganha `apoio: [SC-2]`, com SC-2 `vinculada_a: SC-1`. A linha da SC-1 traz `Arquivo` = `sc1.txt` e o SHA-256 certo, e o arquivo está em `fontes/` da base mãe. Rode `decidir <raiz> R-1 trazer`.
- **Observado:** exit 0, a linha entra e o `sc1.txt` não. O `validate_kb` sai 2: `SC-1: file listed in CATALOGO not found: fontes/sc1.txt`. O programa avisa. Trazer só esse ato é recusado, com 0 arquivos.
- **Causa provável:** o `trazer` não leva o arquivo da coluna `Arquivo`, embora a semente guarde os arquivos de texto de `fontes/`.
- **Bloqueia AT?** Não os 4 cenários do AT-003 como descritos. Contraria o MUST "depois do `trazer`, a base do aluno passa no validador".
- **Base do aluno aprovada:** sim. **Base mãe aprovada:** sim.
- **Bases e sementes publicadas:** não. Só a linha CAPTURA-2026-12-19 usa essa coluna, e nenhuma regra a cita.
- **Perde texto do aluno?** Não.
- **Já existia:** a regra comum cuja fonte tem `Arquivo` reprova igual na v2.74.0, lá e aqui sem aviso.
- **Contorno para a s4:** deixar `—` em `Arquivo` nas linhas de ato.

**A2 · baixa a média · ato sem ficha, com id fora de `[A-Za-z0-9._-]`, muda sozinho e ninguém avisa**
- **Reprodução:** a base mãe e a do aluno têm `| PERGUNTÃO-1 | … | orientacao-oficial | …`, citada em `apoio` da R-1. Só o Documento dessa linha muda na semente. Rode `novidades <raiz>`.
- **Observado:** `SEM NOVIDADES`, sem aviso no NBC; no RTC, só a contagem geral de "outros arquivos". O mesmo ocorre com `PERG 2026`, `PR/2026` e com a solução de consulta sem ficha `SC-COSIT-4/2026`.
- **Efeito extra:** se o aluno editou a linha e traz a regra, o aviso manda "decida o ato em novidades", e o ato não aparece lá.
- **Com a regra junto:** a linha é atualizada normalmente.
- **Causa provável:** em `fichas_de`, o id que não casa com `T.re_ficha` é pulado; o aviso só existe quando há arquivo de ficha na semente.
- **Bloqueia AT?** AT-007, pela letra.
- **Base do aluno aprovada:** sim. **Base mãe aprovada:** sim; o validador não limita a forma do id.
- **Bases e sementes publicadas:** não. Não há linha com esses tipos de ato, nem id com acento.
- **Perde texto do aluno?** Não.

**A3 · baixa · ficha da base mãe com BOM, ou com espaço depois do `---` de fechamento, não traz a solução vinculada**
- **Reprodução:** no cenário SC-2 → SC-1, grave a ficha SC-2 da base mãe com BOM, ou troque o segundo `---` por `--- `. O `validate_kb` da base mãe sai 0. Rode `decidir <raiz> R-1 trazer`.
- **Observado:** a SC-1 não entra no catálogo, a base sai reprovada (`vinculada_a 'SC-1'`) e o programa avisa. Com BOM, a linha `Ato:` mostra "— · obriga —".
- **Causa provável:** `campos_do_topo` é mais rígido que o leitor da `sdd-kb`.
- **Bloqueia AT?** AT-001, pela letra (as fontes da regra incluem a `vinculada_a`).
- **Base do aluno aprovada:** sim. **Base mãe aprovada:** sim.
- **Bases e sementes publicadas:** não, têm 0 fichas.
- **Perde texto do aluno?** Não.

**A4 · baixa · ESC no id de um ato chega cru ao terminal**
- **Reprodução:** o id do catálogo é `PR-<ESC>[31m9`, do tipo `orientacao-oficial`. O aluno muda a linha, e a R-1 nova cita o ato. Rode `decidir <raiz> R-1 trazer`.
- **Observado:** o aviso `⚠️ <id>: você mudou a linha dele…` sai com o ESC.
- **Causa provável:** `levar_fontes` usa o `fid` sem `sem_controle`.
- **Bloqueia AT?** Não. O AT-010 fala do texto da ficha, que sai limpo; aqui é o id do catálogo.
- **Base mãe aprovada:** sim. **Base do aluno aprovada:** não medi essa base; o validador aceita esse id na base mãe.
- **Bases e sementes publicadas:** não.
- **Perde texto do aluno?** Não.

**Observações, sem AT ferido**
- Ficha do aluno regravada com BOM, ou catálogo com as colunas realinhadas pelo editor, aparece como "Editada por você: sim". É o que a definição do DEFINE manda.
- Com o último registro do `log.md` em data posterior ao `--quando`, `novidades` não mostra a trava, mas o `decidir` recusa certo, com 0 arquivos.

NAO_VERIFICADO:
- Windows de verdade: só simulei CRLF.
- A suíte inteira, que o DEFINE deixa fora do gate.

EVIDÊNCIA: 18 arquivos novos, `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/AVAL4-*.log`
- `AVAL4-AT-001.log` a `AVAL4-AT-014.log`, `AVAL4-gate.log`, `AVAL4-python39.log` e `AVAL4-observacoes.log`.
- `AVAL4-sondas.log` traz o código das sondas. A1 é `ext3.py: s_a_arquivo_apoio`. A2 é `ext.py: s_a_id_acento` e `ext2.py: s_b_solucao_sem_ficha_id_barra` e `s_c_editado_id`. A3 é `ext.py: s_c_bom_mae` e `s_d_fecho_espaco`. A4 é `ext.py: s_m_linhaesc`.
- Os logs não têm caminho da máquina nem número de 11 dígitos, e nenhum padrão do `publish-gate-patterns.txt` casou.
- Não editei código nem documento do projeto e não fiz commit. Os logs estão sem commit.
AVALIACAO>>>
