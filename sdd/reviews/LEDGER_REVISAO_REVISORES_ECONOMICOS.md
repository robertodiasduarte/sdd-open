# Ledger da revisão — REVISORES_ECONOMICOS

Revisão do código da F108 s1. A do DESIGN foi dispensada pelo `sdd-fluxo review-design` (2 arquivos novos, sem superfície de
segurança no manifest). Revisor `codex` e auditor `claude`, os dois por assinatura: o auditor configurado neste computador é pago por uso,
e o mantenedor pediu nenhuma chamada paga; a troca foi só pela flag `--auditor`. O gemini, com cobrança desconhecida, ficou fora do alcance do
comando: por isso não havia 2º revisor nem desempate disponíveis, e nenhum dos dois foi acionado nas rodadas que valem (1, 2, 3 e 5). A rodada 4 leu só a linha do `MANIFEST.txt`, foi rasa e
não conta como revisão; a rodada 5 refez a leitura sobre o conserto inteiro (`--base c0b398d3`).

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=1 | teste: `test_at010_o_par_misto_ja_gravado_continua_com_estimativa`; o par gravado chega inteiro ao `mede_par`, sem trocar a CLI por None | nao | EXTERNAL_REVIEW_20261231-202556 | — |
| R1 | MED | REBATIDA_EVIDENCIA | rodada=2 | `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh:514`: com um papel só escolhido, o script sai no R10 antes de chegar à consulta; provado em `test_at005_com_um_papel_escolhido_o_testar_para_antes_de_consultar`, que passa no código revisado | nao | EXTERNAL_REVIEW_20261231-202938 | — |
| N1 | MED | APLICADA | rodada=2 | teste: `test_at006_o_codex_nunca_com_o_modelo_da_mesma_empresa`; com o codex instalado, o par alternativo não é sugerido, e a saída diz por quê | nao | EXTERNAL_REVIEW_20261231-202938 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | `MANIFEST.txt:902`: a tabela já estava declarada, e o recorte revisado só mostrava a linha nova; provado com `init` a partir do pacote montado, que instala `sdd/review/sugestoes.tsv` | nao | EXTERNAL_REVIEW_20270101-113422 | — |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 14 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 14 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 14 arquivos (limiar 8))
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 15 arquivos (limiar 8))
sem achados: rodada=3 EXTERNAL_REVIEW_20261231-203648
sem achados: rodada=5 EXTERNAL_REVIEW_20270101-114507
