# Ledger da revisão — SDD_IRPF_s3

Revisão do DESIGN (rodadas D) e do código da revisão IRPF automática. Auditor `openrouter:deepseek/deepseek-v4-flash`. Revisor
`openrouter:openai/gpt-6.1-sol` até a rodada 1; `codex` desde a rodada 2, por escolha do Roberto em 2026-12-30.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco
revisor2: dispensado rodada=2 — sem superfície de risco
revisor2: dispensado rodada=3 — sem superfície de risco
revisor2: dispensado rodada=4 — sem superfície de risco
revisor2: dispensado rodada=5 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | o AT-012 do `DEFINE_SDD_IRPF_s3.md` manda guardar só os 2 dígitos finais, e a Decision 5 do `DESIGN_SDD_IRPF_s2.md` já aceitou o limite (1 chance em 100) e proibiu código calculado do número. Uma troca por CPF de outro final pede nova decisão. O limite ficou escrito na Decision 2 | nao | EXTERNAL_REVIEW_20261230-140600 | contradiz-contexto |
| R2 | HIGH | APLICADA | rodada=D1 | `DESIGN_SDD_IRPF_s3.md`, Decision 2 e Pattern 3: a trava do Windows era por DEFINE; agora é uma por projeto, na pasta temporária. O caso de dois DEFINEs entrou na Testing Strategy | nao | EXTERNAL_REVIEW_20261230-140600 | outro |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | achado só do auditor. Quem exclui não é a criação do arquivo, e sim `msvcrt.locking(LK_NBLCK)`, que `travar_sdd` já aplica ao arquivo que o Pattern 3 devolve; `O_EXCL` faria a 2ª gravação falhar para sempre, porque o arquivo fica. O teste `test_at012_no_windows_a_trava_do_registro_e_uma_por_projeto` recusa a segunda gravação | nao | EXTERNAL_REVIEW_20261230-141102 | outro |
| R1 | MED | APLICADA | rodada=1 | teste: `tests/test_f103_revisao_automatica.py::test_at012_projeto_dentro_de_outro_guarda_o_registro_no_proprio`; `achar_raiz` subia até achar uma base e gravava no projeto de fora o registro do CPF. No tema com CPF vale a primeira pasta com `sdd/`; a NBC e a RTC voltam à busca da v2.77.0 | nao | EXTERNAL_REVIEW_20261230-142507 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | achado só do auditor. `achar_raiz` nunca devolve `None`: sem `sdd/` em lugar nenhum, devolve a pasta atual. Executado num lugar sem `sdd/`: `cpf --exigir` sai 1 com `CPF SEM DECISÃO`, e `manter-cpf` sai 1 com o motivo, sem gravar nada | nao | EXTERNAL_REVIEW_20261230-143219 | — |
| N2 | MED | APLICADA | rodada=2 | teste: `tests/test_f103_revisao_automatica.py::test_at012_toda_resposta_da_pergunta_tem_o_que_fazer`; achado só do auditor. A pergunta do CPF oferecia "não sei" sem dizer o que fazer com a resposta | nao | EXTERNAL_REVIEW_20261230-143219 | — |

sem achados: rodada=3 EXTERNAL_REVIEW_20261230-143729
sem achados: rodada=4 EXTERNAL_REVIEW_20261230-150749
sem achados: rodada=5 EXTERNAL_REVIEW_20261230-152953

As rodadas 4 e 5 passam do teto de 3 só para casar com a versão final. Antes da 4 entraram as quatro correções do leitor
independente e a v2.77.1 da main; antes da 5, um teste antigo que a suíte completa acusou. Nenhuma trouxe achado.
concluída: rodada=D2 design_sha256=aaef940aedd862d9e2638a337c2f76a197f6b1699b1f397b21371860a98ef033 EXTERNAL_REVIEW_20261230-141102
