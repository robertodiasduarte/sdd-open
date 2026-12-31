# Ledger da revisão — PROVA_SAIDA_WINDOWS

Conserto pequeno, sem DEFINE: a saída do `scripts/prova_revisor.py` em UTF-8 também quando outro programa o importa.
Rodada 1: revisor codex, 2º revisor claude, auditor openrouter:deepseek/deepseek-v4-flash. O codex não achou defeito; os 2 achados são do 2º
revisor, feitos sem ver o código em volta.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=1 | `tests/test_f106_s2_recomendacao.py:26`: `completo()` importa o módulo e chama `main()`; o teste novo falha no código da main (UnicodeEncodeError) e passa com o conserto | nao | EXTERNAL_REVIEW_20261231-094355 | — |
| R2@claude | LOW | REBATIDA_EVIDENCIA | rodada=1 | nenhum script do pacote importa o programa; só os testes, em processo próprio, que termina com ele | nao | EXTERNAL_REVIEW_20261231-094355 | — |

escapou: commit=385184991df80288d5fbebc08a2fed34d9cc3b13 · teste: test_todo_script_com_main_troca_a_saida_antes_de_tudo · dano=publicação — na main, depois do envio: só os testes da F106 tinham rodado antes dele
