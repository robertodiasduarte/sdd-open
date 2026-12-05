# Ledger da revisão — F41_CUSTO_DA_FRENTE

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`, desempate `claude`.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 13 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 26 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 26 arquivos (limiar 8))

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261204-092817 — o auditor parou por credencial (a chave da OpenRouter não estava no ambiente do comando); refeita em seguida, sem custo de OpenRouter

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | revisão do DESIGN: o teste nasce no Build (DEFINE, Baseline vermelho; DESIGN, File Manifest item 1); auditor DISAGREE_EVIDENCE e desempate REFUTADO | nao | EXTERNAL_REVIEW_20261204-092913 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | tsv() lê por ler(), que devolve None para arquivo ausente (sdd/bin/custo-feature.sh l.98-103 e l.148-150): sem sdd/precos/ a tabela fica vazia, sem exceção; teste: test_at006_preco_do_projeto_sem_precos (1ª rodada sem a pasta) | nao | EXTERNAL_REVIEW_20261204-092913 |
| N2 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 2: linha toda n/d não ganha resíduo (as sub-linhas são parte dela e também são n/d); o Build confere a linha antes de calcular | nao | EXTERNAL_REVIEW_20261204-092913 |
| R1@codex | MED | REBATIDA_EVIDENCIA | rodada=1 | as colunas de execuções e de tempo não são lidas, somadas nem copiadas: ler_relatorio usa só c[0] e c[2:8] (sdd/bin/custo-feature.sh l.1001-1010) e a tabela por feature copia os tokens e o pago e nominal brutos (l.1107); validá-las não muda nenhum número da saída; o DESIGN (Decision 3) fixa o molde do rótulo, dos tokens e do dinheiro; auditor DISAGREE_EVIDENCE | nao | EXTERNAL_REVIEW_20261205-023316 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | BRUTO_TOTAL[arq] é gravado na mesma atribuição que dá valor a total (l.1010); modo_frente só chega à l.1107 com tot não None (l.1103-1104), então a chave existe; relatório sem total no molde volta com total None (l.1015-1016) e cai no ramo n/d (l.1104-1105), sem acessar BRUTO_TOTAL | nao | EXTERNAL_REVIEW_20261205-023316 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | {F} é marcador da skill, trocado pelo ID da feature; o script recusa ID fora de FEATURE_RE ^[A-Za-z0-9_.-]{1,80} com exit 64 antes de ler qualquer coisa (l.93 e l.224); os IDs do SDD Open não têm parêntese nem espaço | nao | EXTERNAL_REVIEW_20261205-023316 |
| R1@codex | HIGH | REBATIDA_EVIDENCIA | rodada=2 | feature sem relatório soma zero ao valor e só liga a marca n/d do total (sdd/bin/custo-feature.sh, modo_frente, acc_soma com Decimal(0) e n/d); DESIGN Decision 2 (n/d não entra na conta, o + n/d fica na linha) e Decision 3 (a tabela por modelo fecha pelo valor escrito); test_at001_soma confere soma das linhas = 1.7001 com o total 1.7001 + n/d; a lista Features sem relatório nomeia a lacuna; auditor DISAGREE_EVIDENCE e desempate REFUTADO | nao | EXTERNAL_REVIEW_20261205-023830 |
| R2@codex | MED | REBATIDA_EVIDENCIA | rodada=2 | sdd/config.yaml é local e não versionado: git status mostra ?? (fora do índice), nenhum commit da frente o contém (git log origin/main..HEAD -- sdd/config.yaml vazio) e a release commita só pelo nome; o arquivo só entrou no diff da revisão porque o congelador inclui os arquivos não rastreados | nao | EXTERNAL_REVIEW_20261205-023830 |
| N1 | HIGH | APLICADA | rodada=2 | a fila aceita nome de feature com / e sem limite (NOME do roadmap.sh l.87) e o --frente filtrava por FEATURE_RE: a feature sumia da frente e o total saía sem o + n/d; agora o filtro é o mesmo NOME da fila e o nome que o FEATURE_RE recusa entra como sem relatório (n/d); teste: test_at002_nome_que_a_fila_aceita_e_o_custo_nao (vermelho em REVISAO-R2.antes.log) | sim | EXTERNAL_REVIEW_20261205-023830 |
| R1@codex | MED | REBATIDA_EVIDENCIA | rodada=3 | o mesmo R1 da rodada 2, refutado ali pelo desempate: feature sem relatório soma zero ao valor e só liga a marca n/d (DESIGN Decisions 2 e 3); o + n/d fica no total e a lista Features sem relatório nomeia a lacuna; test_at001_soma e test_at002_nome_que_a_fila_aceita_e_o_custo_nao conferem; auditor DISAGREE_CONCERN | nao | EXTERNAL_REVIEW_20261205-033315 |
| R2@codex | MED | REBATIDA_EVIDENCIA | rodada=3 | o mesmo R2 da rodada 2: sdd/config.yaml segue fora do índice (git status ??) e de todo commit da frente (git log origin/main..HEAD -- sdd/config.yaml vazio); só entra no diff da revisão porque o congelador inclui não rastreados; auditor DISAGREE_EVIDENCE | nao | EXTERNAL_REVIEW_20261205-033315 |
