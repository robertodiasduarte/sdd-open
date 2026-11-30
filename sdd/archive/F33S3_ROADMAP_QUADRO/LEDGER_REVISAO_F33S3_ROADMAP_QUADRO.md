# Ledger da revisão — F33S3_ROADMAP_QUADRO

Rodada D1 (DESIGN 1.0): revisor `openrouter:deepseek/deepseek-v4-pro`, auditor `claude` (pela assinatura; diversidade:
vendor; US$ 0,04 na OpenRouter, saldo US$ 10,08 antes). O revisor não achou nada; o auditor achou 2 (N1, N2), os dois
aplicados no build com teste. Rodada D2 (DESIGN 1.0): revisor em contexto fresco (subagente sem a conversa, que montou
repositórios temporários e rodou casos; diversidade nenhuma), sem pasta EXTERNAL_REVIEW: 13 achados, no Advisor Ledger
do DESIGN (1.1).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | a branch que mexe num ledger da frente não é fatia nova (`fatia_aberta`, guarda "Release" no diff); `AT009_FatiaAberta.test_branch_que_mexe_num_ledger_da_frente_nao_e_fatia_nova` | nao | EXTERNAL_REVIEW_20261129-210132 |
| N2 | MED | APLICADA | rodada=D1 | `roadmap-publicar.sh`: exit 10 do leitor (fila sem frentes) ⇒ 11; `AT005_NuncaPara.test_fila_sem_frentes_sai_11_sem_aviso` | nao | EXTERNAL_REVIEW_20261129-210132 |

revisor2: dispensado rodada=D1 — sem superfície de risco

Rodada 1 (código, `8987708`): mesmo par, US$ 0,03 na OpenRouter e o auditor `claude` pela assinatura (US$ 0,86
nominal). O revisor não achou nada; o auditor achou 1 (N1).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | APLICADA | rodada=1 | `%cs` (git >= 2.25) trocado por `%ci[:10]` no `roadmap.sh`, também no ponto da S1 (`resolver_corte`); `AT002_Json.test_datas_sem_placeholder_do_git_novo` | nao | EXTERNAL_REVIEW_20261129-211859 |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 28 arquivos (limiar 8))

Revisão do código em contexto fresco (subagente sem a conversa, que rodou casos em repositórios temporários;
diversidade nenhuma; sem pasta EXTERNAL_REVIEW): 6 defeitos, todos consertados com teste (C1 a C6 no BUILD_REPORT);
os testes novos falham contra `8987708` (`REVISAO-CODIGO.antes.log`), fora o do teto, provado por sabotagem
(`AT-005.teto.sabotagem.log`).

Rodada 2 (código com os consertos da rodada 1 e da revisão fresca, `ac15672`): mesmo par, US$ 0,09 na OpenRouter e o
auditor `claude` pela assinatura (US$ 0,90 nominal). Sem achados do revisor nem do auditor.

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 28 arquivos (limiar 8))

O 1º Verify Gate (`ac15672`) saiu vermelho por 1 teste de estilo da suíte (`test_windows.Pulos`: pulo de plataforma
só pelas constantes de `tests/apoio.py`; o teste do teto usava `os.name`), consertado com `SEM_SINAL`
(`GATE-1-vermelho.log`). A mudança de teste pede a rodada 3.

Rodada 3 (código final, `ba0a0ae`): mesmo par, US$ 0,09 na OpenRouter, o auditor `claude` (US$ 0,87 nominal) e o
desempate `codex` (assinatura). Um achado do revisor, refutado pelo auditor e pelo desempate.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | a validação do apetite é do leitor (`roadmap.sh`, ramo `apetite` do `ler_fila`), chamado pelo gravador via `lint --so-fila` (DESIGN, Decision 3); `AT008_GravarApetite.test_fora_do_molde_sai_2_sem_push` prova exit 2 sem push | nao | EXTERNAL_REVIEW_20261129-221131 |

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 28 arquivos (limiar 8))

O CI do Windows da `v2.33.0` (fatia 13/16) reprovou `AT004_Publica.test_entrega_o_json_do_quadro_no_stdin_uma_vez_na_raiz`
(i=6): o teste comparava `D:\d\a\…` (o `pwd` do Git Bash passado ao `realpath` do Windows) com `D:\a\…`; o produto rodou
na raiz certa. A tag ficou sem Release (`CI-v2.33.0-windows13.log`). Conserto só no teste (`lugar()`, com o
`caminho_neutro` de `tests/apoio.py`), publicado na `v2.33.1`; gate verde de novo (`GATE-v2.33.1.log`).

Rodada 4 (o conserto, `10daba9`): mesmo par, US$ 0,09 na OpenRouter e o auditor `claude` (US$ 0,96 nominal). Um achado
do revisor, refutado pelo auditor.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=4 | a chamada ao publicador está na `sdd-new-session` (item 5), o ponto da Decision 6; a `sdd-roadmap` não o chama (`grep roadmap-publicar .agents/skills/sdd-roadmap/SKILL.md` vazio): não há dupla execução | nao | EXTERNAL_REVIEW_20261129-234037 |

revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 34 arquivos (limiar 8))
