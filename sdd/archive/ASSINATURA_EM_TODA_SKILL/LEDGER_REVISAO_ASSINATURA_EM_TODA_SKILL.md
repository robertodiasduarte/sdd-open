# Ledger da revisão — ASSINATURA_EM_TODA_SKILL

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), 2º revisor claude (claude-opus-5-5), auditor openrouter deepseek-v4-flash.

Rodada D1, do DEFINE e do DESIGN (US$ 0,4596): o codex saiu em 28 s sem achados (não conta como revisão); o 2º
revisor achou 2 leves e o auditor 1 novo. A 1ª tentativa (EXTERNAL_REVIEW_20261213-211625) parou sem o auditor, por
falta da chave no ambiente; os 5 achados do 2º revisor nela foram tratados antes da D1 (commit 79c6af2: gate com o
`test_gerar_starter`, texto do AT-006, Status, A-002 conferida em `bin/sdd-open.sh:771-772`, epoch no futuro).

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261213-211625 — o auditor parou por falta da chave no ambiente; achados tratados no commit 79c6af2

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | LOW | APLICADA | rodada=D1 | DEFINE: Out of Scope e AT-010 dizem que o aviso de versão da sdd-new-session e da sdd-release deixa de se repetir na mesma resposta (escopo da frente: abertura e aviso de versão) | nao | EXTERNAL_REVIEW_20261213-211848 |
| R2@claude | LOW | REBATIDA_EVIDENCIA | rodada=D1 | sdd/bin/abertura.sh, `versao_de`: o sed só devolve `version: "X.Y.Z"` com dígitos; fora disso, vazio e nenhum aviso | nao | EXTERNAL_REVIEW_20261213-211848 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | sdd/bin/abertura.sh, `versao_de`: arquivo ausente ⇒ vazio ⇒ sem aviso; teste: `test_skill_fora_do_projeto_nao_avisa` | nao | EXTERNAL_REVIEW_20261213-211848 |
| R1@codex | MED | APLICADA | rodada=1 | sdd-checar-ambiente: o contrato da resposta diz que as linhas da abertura vêm logo depois da linha ✅ (onde sai a versão); teste: `test_lista_completa_de_pastas` | nao | EXTERNAL_REVIEW_20261213-213947 |
| R2@codex | MED | APLICADA | rodada=1 | sdd/bin/abertura.sh: cache que cai dentro do projeto não é gravado, conferido pelo ancestral que já existe antes de criar pasta; teste: `test_cache_dentro_do_projeto_nao_e_gravado` | nao | EXTERNAL_REVIEW_20261213-213947 |
| R3@codex | MED | APLICADA | rodada=1 | sdd/bin/abertura.sh: `$((agora - 10#${ep}))`; teste: `test_epoch_com_zero_a_esquerda_nao_derruba_a_linha` | nao | EXTERNAL_REVIEW_20261213-213947 |
| R1@claude | MED | APLICADA | rodada=1 | o mesmo conserto do R1@codex; teste: `test_lista_completa_de_pastas` | nao | EXTERNAL_REVIEW_20261213-213947 |
| R2@claude | LOW | APLICADA | rodada=1 | sobra da instrução antiga tirada da sdd-seguranca-plataforma; teste: `test_lista_completa_de_pastas` (linha em branco logo depois da instrução, em toda skill) | nao | EXTERNAL_REVIEW_20261213-213947 |
| R3@claude | LOW | APLICADA | rodada=1 | matriz 3 × 4 × 2 com o pior caso de 3 linhas; teste: `test_matriz_dos_24_estados` | nao | EXTERNAL_REVIEW_20261213-213947 |
| R4@claude | LOW | REBATIDA_EVIDENCIA | rodada=1 | a leitura de `open.check_updates` no abertura.sh é a mesma, sed e case, de sdd/bin/versao-nova.sh:51-58; os dois aceitam os mesmos valores | nao | EXTERNAL_REVIEW_20261213-213947 |
| R5@claude | LOW | APLICADA | rodada=1 | o mesmo conserto do R3@codex; teste: `test_epoch_com_zero_a_esquerda_nao_derruba_a_linha` | nao | EXTERNAL_REVIEW_20261213-213947 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | sair 0 sempre é o contrato (AT-008); o único caminho achado que abortava antes da assinatura era o epoch octal (R3, aplicado); a linha 1 sai nos 24 estados e nos 7 casos de falha; teste: `test_matriz_dos_24_estados` | nao | EXTERNAL_REVIEW_20261213-213947 |
| N2 | MED | APLICADA | rodada=1 | opção sem valor (a seguinte começa com --) não engole a próxima; teste: `test_opcao_sem_valor_nao_engole_a_seguinte` | nao | EXTERNAL_REVIEW_20261213-213947 |
| R1@codex | HIGH | APLICADA | rodada=2 | sdd/bin/abertura.sh: destino do cache que é atalho é tirado antes do mv, e pasta não é gravada; teste: `test_destino_do_cache_que_e_atalho_ou_pasta` | nao | EXTERNAL_REVIEW_20261213-215752 |
| R2@codex | HIGH | APLICADA | rodada=2 | sdd/bin/abertura.sh: caminho do cache com .. não é gravado; teste: `test_cache_com_ponto_ponto_que_cai_no_projeto` | nao | EXTERNAL_REVIEW_20261213-215752 |
| R3@codex | MED | REBATIDA_ESCOPO | rodada=2 | duas aberturas no mesmo instante fazem no máximo uma consulta anônima a mais (teto de 5 s cada), sem dado do projeto; o AT-007 trata chamadas seguidas, e um trinco entre processos traria arquivo de trava que pode ficar preso | nao | EXTERNAL_REVIEW_20261213-215752 |
| R4@codex | MED | APLICADA | rodada=2 | sdd-checar-ambiente: a regra da resposta saudável e o exemplo passam a incluir as linhas da abertura logo abaixo da ✅; teste: `test_lista_completa_de_pastas` | nao | EXTERNAL_REVIEW_20261213-215752 |
| R1@claude | MED | APLICADA | rodada=2 | o mesmo conserto do R4@codex; teste: `test_lista_completa_de_pastas` | nao | EXTERNAL_REVIEW_20261213-215752 |
| R2@claude | LOW | APLICADA | rodada=2 | pacote baixado em ~/sdd-open sem .git: endereço da Release, extrair por cima de ~/sdd-open e o upgrade dela; DEFINE 1.5 (AT-004); teste: `test_pacote_baixado_em_sdd_open_sem_git` | nao | EXTERNAL_REVIEW_20261213-215752 |
| R3@claude | LOW | APLICADA | rodada=2 | o mesmo conserto do R1@codex; teste: `test_destino_do_cache_que_e_atalho_ou_pasta` | nao | EXTERNAL_REVIEW_20261213-215752 |
| R1@claude | LOW | REBATIDA_EVIDENCIA | rodada=3 | toda chamada é `bash sdd/bin/abertura.sh` (as 27 skills e os testes); o `sdd/bin/versao-nova.sh` também é 100644 no git e roda assim desde a F22 | nao | EXTERNAL_REVIEW_20261213-221202 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=4 | a conferência nunca compara o texto cru: o projeto e o ancestral do cache passam os dois por `cd … && pwd -P` (sdd/bin/abertura.sh), que no Git Bash devolve a mesma forma /c/...; `test_cache_dentro_do_projeto_nao_e_gravado` roda no CI do Windows com o caminho do Windows dentro do projeto | nao | EXTERNAL_REVIEW_20261214-045315 |
