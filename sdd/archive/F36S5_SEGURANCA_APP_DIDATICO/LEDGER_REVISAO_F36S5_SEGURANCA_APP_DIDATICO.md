# Ledger da revisão — F36S5_SEGURANCA_APP_DIDATICO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex`, 2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`. Na D1 o codex aprovou
o DESIGN sem nenhuma nota; os 6 do 2º revisor e o novo do auditor foram aplicados no DEFINE 1.1 e no DESIGN 1.1.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=D1 | DESIGN 1.1 Decision 5 (guarda_anterior); DEFINE 1.1 AT-006 | nao | EXTERNAL_REVIEW_20261202-155734 |
| R2@claude | MED | APLICADA | rodada=D1 | DESIGN 1.1 Decision 5 (data até 5 min no futuro); DEFINE 1.1 AT-007 | nao | EXTERNAL_REVIEW_20261202-155734 |
| R3@claude | MED | APLICADA | rodada=D1 | DESIGN 1.1 Decision 5 (os desta rodada primeiro, depois por relógio do arquivo) | nao | EXTERNAL_REVIEW_20261202-155734 |
| R4@claude | LOW | APLICADA | rodada=D1 | DESIGN 1.1 Decision 6 (formato antigo: só achados) | nao | EXTERNAL_REVIEW_20261202-155734 |
| R5@claude | LOW | APLICADA | rodada=D1 | DESIGN 1.1 Decision 4 alinhada ao AT-003 | nao | EXTERNAL_REVIEW_20261202-155734 |
| R6@claude | LOW | APLICADA | rodada=D1 | DEFINE 1.1 Verify Gate com "$P" | nao | EXTERNAL_REVIEW_20261202-155734 |
| N1 | MED | APLICADA | rodada=D1 | DESIGN 1.1 Decision 5 (url sem diferença de maiúsculas) | nao | EXTERNAL_REVIEW_20261202-155734 |
| R1@codex | HIGH | REBATIDA_EVIDENCIA | rodada=1 | a anterior achou a sonda: o sem-conferir dela não muda isso; a atual conferiu inteira e não achou, então é resolvido (o sem-conferir de cada lado só pesa para o lado que não tem o achado, seguranca-app.sh comparar()); AT-006 reescrito no DEFINE 1.2 e teste test_at006_achado_antes_e_conferido_agora_e_resolvido | nao | EXTERNAL_REVIEW_20261202-161358 |
| R2@codex | MED | APLICADA | rodada=1 | teste: test_r2_codex_pasta_de_evidencia_simbolica_nao_e_lida (evidence/F36S5_SEGURANCA_APP_DIDATICO/REVISAO-R1.antes.log, vermelho antes); sem_atalho() sobe até a raiz | nao | EXTERNAL_REVIEW_20261202-161358 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=1 | banco fora da lista põe as 4 sondas do banco em BANCO_NC (seguranca-app.sh, laço em banco()); exceção em cada sonda vai para NAO_CONFERIDO; Supabase que some da página resolve de fato (o auditor discordou) | nao | EXTERNAL_REVIEW_20261202-161358 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=1 | commit_publicado() grava no máximo 12 caracteres (op['--commit'][:12] ou rev-parse --short); o auditor discordou | nao | EXTERNAL_REVIEW_20261202-161358 |
| R3@claude | LOW | APLICADA | rodada=1 | DESIGN Decision 8: a seta das saídas 0 e 1 cita os rótulos novos; a palavra do RESULTADO não muda (AT-009) | nao | EXTERNAL_REVIEW_20261202-161358 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=1 | o manifest.json da sdd-seguranca não tem campo de versão (grep '"version"' vazio); a versão mora no SKILL.md (1.4.0) e o check-versions está verde | nao | EXTERNAL_REVIEW_20261202-161358 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | no formato antigo as limpezas saem dos dois lados de propósito (D1 R4@claude, DESIGN Decision 6): o antigo não registrava limpeza | nao | EXTERNAL_REVIEW_20261202-161358 |
| R1@codex | HIGH | APLICADA | rodada=2 | teste: test_r2_rodada2_saida_fora_do_projeto_nao_vale_como_anterior (REVISAO-R2.antes.log vermelho antes); --saida fora do projeto nunca vale como anterior; desempate PROCEDE | nao | EXTERNAL_REVIEW_20261202-162125 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=3 | RAIZ vem do git rev-parse --show-toplevel (caminho real) e o destino é montado a partir dela; os testes da comparação rodam em pasta temporária sob o /var simbólico do macOS e passam (test_at005_*, test_at006_*); o auditor discordou | nao | EXTERNAL_REVIEW_20261202-162545 |
| R2@claude | LOW | APLICADA | rodada=3 | test_r2_rodada2_saida_fora_do_projeto_nao_vale_como_anterior confere rc 0 e o conteúdo gravado | nao | EXTERNAL_REVIEW_20261202-162545 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=4 | o arquivo pré-criado (forjado, tests/test_f36s5_didatico.py:262-267) não contém "Primeira rodada para este endereço"; a asserção da linha 330 só passa se a rodada nova gravou pelo atalho | nao | EXTERNAL_REVIEW_20261202-163420 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=4 | o script escreve "Primeira rodada…" no relatório e "primeira rodada…" no terminal (seguranca-app.sh:1393-1394); o teste segue o código, e o DEFINE fixa o texto, não a maiúscula do relatório | nao | EXTERNAL_REVIEW_20261202-163420 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=4 | versão fixada em teste é a prática do repositório (LM-061); check-versions.py no gate obriga a atualizar junto | nao | EXTERNAL_REVIEW_20261202-163420 |

sem resultado: rodada=5 EXTERNAL_REVIEW_20261202-182322 — rasa (os dois revisores em ~20 s, trecho de 1 linha de teste); o Roberto dispensou a revisão deste trecho em 2026-12-02
