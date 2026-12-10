# Ledger da revisão — ASSINATURA_INSTALACAO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), auditor openrouter deepseek-v4-flash.
Rodada D1, do DESIGN (US$ 0,0022). Os 8 achados da revisão fresca com execução estão no Advisor Ledger do DESIGN.

Rodada 1, do código (US$ 0,0041): 1 achado grave, o auditor concordou; aplicado.
Rodada 2, do código (US$ 0,0041): 1 achado grave e 1 médio, o auditor concordou; aplicados.
Rodada 3, do código (US$ 0,0045): 1 achado grave, o auditor concordou, aplicado; 1 novo do auditor, rebatido.
Rodada 4, do código (US$ 0,0049), acima do teto com o OK do Roberto: 1 achado grave aplicado e 1 médio rebatido.
Rodada 5, do código (US$ 0,0050), pedida pelo Roberto em 2026-12-09 ("mais 1 rodada"), depois dos 2 consertos do raio de impacto: aprovado, sem achados. Cobre também o conserto da rodada 4.
Rodada 6, só do conserto do apóstrofo no Windows, `f7fb733` (US$ 0,0021): aprovado pelo revisor; 1 novo do auditor, rebatido.
Correção da rodada 4, R2: a evidência citava um teste que ainda não tinha rodado no Windows. Lá ele falhou (v2.47.0, fatia 13): no Git Bash, o comando com apóstrofo não funcionava. Corrigido em `f7fb733`. O ponto do PowerShell continua rebatido.
Uma execução foi interrompida por mim, porque o teste ia mudar; a pasta dela não tem veredito.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 21 arquivos (limiar 8))
revisor2: dispensado rodada=6 — sem superfície de risco
sem achados: rodada=5 EXTERNAL_REVIEW_20261209-231900
sem resultado: rodada=2 EXTERNAL_REVIEW_20261209-211720 — interrompida antes do veredito

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | redação da Decision 4 do DESIGN: a mesma lista de instaláveis dos 2 lados; o código já nasceu assim | nao | EXTERNAL_REVIEW_20261209-165002 |
| R1 | HIGH | APLICADA | rodada=1 | teste: tests/test_f55_assinatura_instalacao.py::AT006_Reprova.test_pasta_a_mais_sem_permissao_reprova_sozinha · a pasta que não dá para abrir entra na lista e reprova | sim | EXTERNAL_REVIEW_20261209-211143 |
| R1 | HIGH | APLICADA | rodada=2 | teste: tests/test_f55_assinatura_instalacao.py::AT006_Reprova.test_nome_com_quebra_de_linha_reprova · todo nome com quebra de linha reprova | sim | EXTERNAL_REVIEW_20261209-211833 |
| R2 | MED | APLICADA | rodada=2 | a `main` do cenário fica à frente da versão nova; a sabotagem do AT-002 (fetch por status) fica vermelha | nao | EXTERNAL_REVIEW_20261209-211833 |
| R1 | HIGH | APLICADA | rodada=3 | teste: tests/test_f55_assinatura_instalacao.py::AT004_NaoAvanca.test_versao_maior_chega_entre_a_leitura_e_o_envio · o envio só vale se a ponta ainda for a lida | sim | EXTERNAL_REVIEW_20261209-212531 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | a pasta que não dá para abrir entra na lista como ela mesma e reprova (`bin/lib/assinatura.sh`, `conferiveis`); coberto por `test_pasta_a_mais_sem_permissao_reprova_sozinha` e `test_pasta_ou_arquivo_sem_permissao_nao_desliga_a_conferencia`, verdes no código revisado | nao | EXTERNAL_REVIEW_20261209-212531 |
| R1 | HIGH | APLICADA | rodada=4 | teste: tests/test_f55_assinatura_instalacao.py::AT006_Reprova.test_pacote_assinado_que_nao_abre_para · falha ao abrir o pacote assinado para com código 2 | sim | EXTERNAL_REVIEW_20261209-213105 |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=4 | o `sdd-open.sh` só roda em bash (no Windows, Git Bash ou WSL, `docs/pt-BR/quickstart.md`), e o comando é colado nesse terminal; pasta com apóstrofo coberta por `test_clone_na_main_de_antes_da_publicada_numa_pasta_com_espaco_e_acento`; o auditor não confirmou (DISAGREE_CONCERN) | nao | EXTERNAL_REVIEW_20261209-213105 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=6 | o bash remove a quebra de linha do fim em `$(...)`, e na raiz a comparação dá `true`; coberto por `tests/test_f22_versao.py::VersaoDoPacote.test_describe_so_na_raiz_de_um_clone`, verde no Mac e no Windows (`sdd/reports/evidence/ASSINATURA_INSTALACAO/WINDOWS_APOSTROFO.log`) | nao | EXTERNAL_REVIEW_20261210-064423 |
