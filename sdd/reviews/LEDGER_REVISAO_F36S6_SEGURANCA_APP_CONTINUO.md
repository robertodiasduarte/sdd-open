# Ledger da revisão — F36S6_SEGURANCA_APP_CONTINUO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex`, 2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | MED | REBATIDA_EVIDENCIA | rodada=D1 | verify-gate.sh --print lê o cmd inteiro (o leitor não é parser YAML); a mesma forma rodou verde no gate da S5 (DEFINE_F36S5, Verify Gate) | nao | EXTERNAL_REVIEW_20261203-083745 |
| R1@claude | MED | APLICADA | rodada=D1 | DESIGN 1.1 Decision 2 regra 4 (nota-anterior=- só conta os novos); teste test_at001_regra_fixa_nas_combinacoes | nao | EXTERNAL_REVIEW_20261203-083745 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=D1 | o mesmo de R1@codex: verify-gate.sh --print mostra o cmd completo | nao | EXTERNAL_REVIEW_20261203-083745 |
| R3@claude | LOW | APLICADA | rodada=D1 | DESIGN 1.1 Decision 4: só app/github-actions e github-actions[bot]; teste test_at005_nao_repete_so_pela_conta_da_action | nao | EXTERNAL_REVIEW_20261203-083745 |
| R4@claude | LOW | APLICADA | rodada=D1 | modelo: público salvo private == true | nao | EXTERNAL_REVIEW_20261203-083745 |
| R5@claude | LOW | APLICADA | rodada=D1 | DESIGN 1.1 diagrama com --title "$(cat …)" | nao | EXTERNAL_REVIEW_20261203-083745 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | .github/workflows/publish-gate.yml anexa com upload-artifact tendo só contents: read (linhas 15-16 e 286), e os envios do Open passam; o anexo usa o token do runner | nao | EXTERNAL_REVIEW_20261203-083745 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=D1 | a expressão da linha nota: captura só a letra (DESIGN Decision 1; seguranca-semanal.sh RE_NOTA); caso parcial=True no teste test_at001_regra_fixa_nas_combinacoes | nao | EXTERNAL_REVIEW_20261203-083745 |
| R1@codex | HIGH | APLICADA | rodada=1 | tests/test_f18_f20_textos.py:19 com sdd-seguranca 1.5.0 (o grep de LM-061 não pegou a forma em tupla); módulo verde | nao | EXTERNAL_REVIEW_20261203-084950 |
| R2@codex | MED | APLICADA | rodada=1 | seguranca-semanal.sh: --publico acrescenta a linha logo depois de ler o resultado, antes das saídas de desligada e inconclusiva; teste test_at006_repositorio_publico (subTest DESLIGADA e INCONCLUSIVO) | nao | EXTERNAL_REVIEW_20261203-084950 |
| R3@codex | MED | APLICADA | rodada=1 | seguranca-app.sh linha_comparacao: sem anterior, todo achado conta como novo; a issue traz as contagens sempre que há novo (DEFINE 1.1 AT-009); test_at002_sem_anterior_avisa_so_com_achado | nao | EXTERNAL_REVIEW_20261203-084950 |
| R1@claude | MED | APLICADA | rodada=1 | o mesmo de R1@codex | nao | EXTERNAL_REVIEW_20261203-084950 |
| R2@claude | LOW | APLICADA | rodada=1 | o mesmo de R2@codex | nao | EXTERNAL_REVIEW_20261203-084950 |
| R1@codex | LOW | APLICADA | rodada=2 | seguranca-semanal.sh corpo_issue: a linha "Problemas novos" sai sempre, também com 0; test_at002_chave_exposta_sempre_avisa | nao | EXTERNAL_REVIEW_20261203-090826 |
| R1@claude | LOW | REBATIDA_ESCOPO | rodada=2 | o AT-004 restringe a issue e a saída da rodada com aviso (10); no erro (64) o motivo vem do relatório, não do terminal, e a URL já está no sdd/config.yaml versionado do mesmo repositório; o auditor discordou | nao | EXTERNAL_REVIEW_20261203-090826 |
| R2@claude | LOW | REBATIDA_EVIDENCIA | rodada=2 | nota() indexa a mesma gravidade antes (seguranca-app.sh:1167) e a ordenação usa GRAV (linha 75): gravidade fora de alta/media/baixa já parava o script antes desta frente; não é regressão | nao | EXTERNAL_REVIEW_20261203-090826 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | o modelo mora no pacote do Open (sdd/templates/workflows/); quem consegue trocá-lo por um atalho já tem escrita no repositório e pode commitar qualquer workflow; o destino é criado com O_EXCL e atalho no destino é recusado (test_at008_atalho_nao_e_seguido) | nao | EXTERNAL_REVIEW_20261203-090826 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=2 | ACHADOS_IDS só tem ids de SONDAS (achados = sondas do catálogo lido), e a ficha de cada sonda é conferida na leitura do catálogo (64 antes de qualquer pedido, AT-002 da S5); o mesmo acesso já existe em nota() | nao | EXTERNAL_REVIEW_20261203-090826 |
| R1@claude | LOW | REBATIDA_EVIDENCIA | rodada=3 | a linha exata do --ficha e as saídas seguem fixadas pelos testes da F36 e da S3 que a suíte inteira do gate roda (tests/test_f36s3_consertos.py:272 com a linha inteira; test_f36_seguranca_app.py:548 test_at010_linha_da_ficha_pelo_gatilho_do_define); o teste da S6 só confere que a linha nova não a mudou | nao | EXTERNAL_REVIEW_20261203-092033 |
