# Ledger da revisão — F34_SDD_INVESTIGAR

Rodada D1 (DESIGN): revisor `openrouter:deepseek/deepseek-v4-pro`, auditor `openrouter:qwen/qwen3.7-plus`: não rodou
(exit 65, `OPENROUTER_API_KEY` ausente no terminal; pasta `EXTERNAL_REVIEW_20261130-064004` sem resposta). Rodada D2
(DESIGN): revisor em contexto fresco (subagente sem a conversa; diversidade nenhuma), sem pasta EXTERNAL_REVIEW: os 12
achados (3 altos, 6 médios, 3 baixos) estão no Advisor Ledger do DESIGN, todos APLICADOS na versão 1.1.

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261130-064004 — OPENROUTER_API_KEY ausente no terminal (exit 65); a revisão D2, em contexto fresco e sem pasta, está no Advisor Ledger do DESIGN

Revisão do código em contexto fresco (sem número de rodada): revisor (subagente sem a conversa, executando casos em pasta temporária;
diversidade nenhuma; sem pasta EXTERNAL_REVIEW, porque a OpenRouter não está no terminal). 10 achados (6 MED, 4 LOW),
todos APLICADOS com teste que falha no código anterior (`REVISAO-CODIGO.antes.log`, classes `RevisaoCodigo*` de
`tests/test_f34_sdd_investigar.py`); o resumo está no Advisor Ledger do BUILD_REPORT.

Rodada 1 (código, externa): revisor `openrouter:deepseek/deepseek-v4-pro`, auditor `openrouter:qwen/qwen3.7-plus`
(diversidade: modelo; US$ 0,16). R1 e R2 aplicados com teste (`RevisaoExterna1`, `REVISAO-EXTERNA-1.antes.log`
vermelho e `REVISAO-EXTERNA-1.log` verde); R3 rebatido com evidência.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | LOW | APLICADA | rodada=1 | `AGENTS.md.tmpl`: a regra nova passou a 8 (havia duas regras 7); `RevisaoExterna1.test_r1_regras_do_agents_sem_numero_repetido` | nao | EXTERNAL_REVIEW_20261130-155307 |
| R2 | MED | APLICADA | rodada=1 | `investigacao_lint.py`: o título da seção precisa da palavra-chave (`CHAVE_DA_SECAO`), não só do número; `RevisaoExterna1.test_r2_secao_com_o_numero_certo_e_o_titulo_errado_reprova` | nao | EXTERNAL_REVIEW_20261130-155307 |
| R3 | MED | REBATIDA_EVIDENCIA | rodada=1 | `sdd/bin/trilha.sh:88-98` conta o que não está no git (`ls-files --others`); o AT-008 ficou vermelho antes do código (`AT-008.antes.log`) e verde depois (`AT-008.log`) | nao | EXTERNAL_REVIEW_20261130-155307 |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 54 arquivos (limiar 8))

Rodada 2 (código, externa, depois dos consertos da rodada 1): mesmo par, US$ 0,07.

sem achados: rodada=2 EXTERNAL_REVIEW_20261130-160456
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 55 arquivos (limiar 8))
