# Ledger da revisão — SDD_RTC_s4

Revisão do código do Build da s4 (a atualização das bases RTC: `novidades` e `decidir` com famílias e tabelas). A
revisão do DESIGN foi dispensada pelo `sdd-fluxo review-design` (2 arquivos novos, sem superfície de segurança no
manifest).

A 1ª tentativa, com `openrouter:openai/gpt-6.1-sol`, parou no revisor: a OpenRouter recusou o pedido com HTTP 402
("maximum cost exceeds your available credits"; o saldo da chave estava perto do fim). A rodada 1 rodou com
`openrouter:openai/gpt-6.1-terra` (o irmão menor, da mesma OpenAI), auditor `openrouter:deepseek/deepseek-v4-flash` e
desempate `claude`, com os mesmos `--paths`. O auditor concordou com R5 e R6 e trouxe N1 e N2; o desempate julgou o R1
procedente pelo material, que não trazia as cópias do motor (o `--paths` da revisão não as inclui). Consertos com os
testes da classe `RevisaoExterna1`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s4/REVISAO-1.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | as cópias do motor e o sha das 2 entradas estão no commit b1e3cd97, fora do `--paths` da revisão; `python3 -B scripts/gerar-motor-revisao.py --conferir` dá `MOTOR IGUAL — 2 skills` | nao | EXTERNAL_REVIEW_20261223-070838 |
| R2 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | a semente regerada está no commit b1e3cd97, fora do `--paths`; `rtc_review.py semente . --conferir` dá `SEMENTE IGUAL À BASE MÃE — 2 bases, 146 arquivos` (`AT-007.depois.log`) | nao | EXTERNAL_REVIEW_20261223-070838 |
| R3 | HIGH | APLICADA | rodada=1 | teste: `test_r3_pasta_de_tabela_que_e_link_para_a_rtc_proprio_recusa` · a guarda da `rtc-proprio` compara o caminho com `realpath`, que resolve o link | sim | EXTERNAL_REVIEW_20261223-070838 |
| R4 | HIGH | APLICADA | rodada=1 | teste: `test_r4_prefixo_com_quebra_de_linha_nao_sai_da_ficha` · `ler_alcance` recusa prefixo fora de `[A-Za-z0-9][A-Za-z0-9._-]*`; a família fica de fora com aviso | sim | EXTERNAL_REVIEW_20261223-070838 |
| R5 | HIGH | APLICADA | rodada=1 | teste: `test_r5_retomada_depois_de_falhar_no_indice_anota_o_indice` · a retomada de família e de tabela anota o índice que faltou, sem repetir entrada | sim | EXTERNAL_REVIEW_20261223-070838 |
| R6 | HIGH | APLICADA | rodada=1 | teste: `test_r6_alcance_invalido_da_base_recusa_tambem_tabela_e_regra` · todo `decidir` confere o `alcance.json` da base do item, como pede o AT-006 | sim | EXTERNAL_REVIEW_20261223-070838 |
| R7 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `assets/RTC_SEMENTE_TEMPLATE.md`: "`—` quando o item não existia na sua base ou a decisão não o gravou"; a NBC grava igual (`linha(item["regra"], "—", "—")` no `cmd_decidir`), e o AT-003 pede só a linha por decisão | nao | EXTERNAL_REVIEW_20261223-070838 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `scripts/motor_revisao.py`, `pendente_extra`: só há retomada quando o `log.md` já tem a entrada do trazer, que é gravada antes da base; a retomada nunca fica sem a entrada do log | nao | EXTERNAL_REVIEW_20261223-070838 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `gravar_decisao` lista todo destino dentro da `rtc-proprio` (cita o 1º na mensagem); caminho fora das bases RTC é recusado antes por `exigir_semente_na_forma` (`test_at006_semente_com_caminho_fora_das_bases_rtc_recusa`) | nao | EXTERNAL_REVIEW_20261223-070838 |
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))
