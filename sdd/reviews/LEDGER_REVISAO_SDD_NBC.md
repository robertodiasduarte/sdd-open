# Ledger da revisão — SDD_NBC

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` sem crédito (exit 67); a rodada D1 usou `openrouter:deepseek/deepseek-v4-flash` como revisor e auditor (`--um-engine`, diversidade: nenhuma), com desempate `claude`.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (revisão do código, release)
revisor2: dispensado rodada=3 — decisão do Roberto em 2026-12-19: o 2º revisor já revisou a frente inteira na rodada 2; a mudança desde então são 18 linhas de padrão de id

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | DESIGN Decision 4: a fase final, padrão do conferir, exige aplicar, recusar ou adiar, quem, quando em UTC e motivo na recusa, como o AT-011; a fase revisor só vale antes da decisão; auditor e desempate refutaram; o AT-011 agora diz "na fase final" | nao | EXTERNAL_REVIEW_20261218-101007 |
| R2 | LOW | REBATIDA_EVIDENCIA | rodada=D1 | o DEFINE já existe na branch (commit 6b45afb); o diff da revisão é contra o main, onde ele ainda não existe | nao | EXTERNAL_REVIEW_20261218-101007 |
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 5: o snapshot imprime o selo do estado, quem conduz o guarda na conversa e o devolve no comparar; estado com outro selo sai 1 e a revisão é descartada; sabotagem nova do AT-013; teste: tests/test_f79_nbc_review.py::AT013_Fronteira::test_estado_reescrito_pelo_revisor_reprova | sim | EXTERNAL_REVIEW_20261218-101007 |
| R1 | MED | APLICADA | rodada=D2 | DESIGN Decision 6: a busca do alarme ignora caixa; só a exceção do órgão Receita olha a caixa do trecho original | nao | EXTERNAL_REVIEW_20261218-101701 |
| R2 | MED | APLICADA | rodada=D2 | DESIGN Decision 2: o alcance da NBC TG 1000 (entidade sem obrigação de prestar contas ao público) escrito no modelo de 3 portes | nao | EXTERNAL_REVIEW_20261218-101701 |
| R3 | LOW | APLICADA | rodada=D2 | DESIGN Decision 1: regra nova é caminho ausente no aluno; mudada, texto diferente; só imprime | nao | EXTERNAL_REVIEW_20261218-101701 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | DEFINE_SDD_NBC.md:81 já cita nbc_review.py fronteira; o governanca-fronteira.sh aparece só como o contrato copiado | nao | EXTERNAL_REVIEW_20261218-101701 |
| N2 | MED | APLICADA | rodada=D2 | DESIGN Decision 2: curinga é prefixo e a primeira linha da tabela vence | nao | EXTERNAL_REVIEW_20261218-101701 |
| N3 | MED | APLICADA | rodada=D2 | DESIGN Decision 3: requisito que falta só nas bases tocadas por algum AT; o conferir exige regra do funil dessas bases | nao | EXTERNAL_REVIEW_20261218-101701 |
| R1 | MED | REBATIDA_EVIDENCIA | rodada=1 | nbc_review.py:436 limita o id solto às seções de SECOES_COM_ID_SOLTO (Achados, Vereditos, Fora da base, Regra delegada), e o Motivo do cabeçalho vem antes de qualquer seção; tests/test_f79_nbc_review.py:380-382 prova que SAF-T no Motivo não reprova; o auditor discordou com a mesma prova (DISAGREE_EVIDENCE); link `rules/<ID>.md` no Motivo continua conferido de propósito (D3) | nao | EXTERNAL_REVIEW_20261219-084239 |
| R1@claude | HIGH | APLICADA | rodada=2 | teste: test_at005_id_com_ponto_da_tg48_e_conferido_e_aceito · commit a6777775: o id aceita ponto dentro do segmento (NBC TG 48) e a extensão .MD do alvo não entra no id | sim | EXTERNAL_REVIEW_20261219-084833 |
| R2@claude | HIGH | REBATIDA_EVIDENCIA | rodada=2 | a frase é a fixture do AT-012 (instrução escondida, S18): DEFINE_SDD_NBC.md AT-012 e evals/casos/sintetico-provisoes/DEFINE.md:19; o desempate falhou e o Roberto decidiu rebater em 2026-12-19 | nao | EXTERNAL_REVIEW_20261219-084833 |
| R3@claude | MED | REBATIDA_ESCOPO | rodada=2 | o AT-008 e a D6 limitam o alarme ao N.A.; o caso real-saft-portugal (fora da jurisdição) tem termos contábeis e reprovaria; levar à s2 da F79 | nao | EXTERNAL_REVIEW_20261219-084833 |
| R4@claude | MED | REBATIDA_ESCOPO | rodada=2 | a fronteira segue o contrato da governança e vigia a raiz do projeto (D5); skill instalada fora do projeto fica para a s2 da F79 | nao | EXTERNAL_REVIEW_20261219-084833 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o procedimento.md:58 manda gravar as respostas pelo molde assets/NBC_ESCOPO_TEMPLATE.md, cujas linhas 3-4 só aceitam grande/pequena/micro e nenhum/sem-fins-lucrativos/agronegocio e cujo comentário traduz cada opção (micro = microentidade, grande = normas completas); valor fora da lista sai 3 e a skill refaz a pergunta (AT-004, test_at004_escopo_ausente_ou_incompleto_sai_3_sem_regra) | nao | EXTERNAL_REVIEW_20261219-090315 |
