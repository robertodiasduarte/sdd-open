# Avaliação: CI_UMA_BATERIA (ciclo 2)

<<<AVALIACAO
FEATURE: CI_UMA_BATERIA · ciclo 2 · commit avaliado 7c1fdaae
VEREDITO: PASS

Motivo: os 7 ATs passaram nas minhas sondas, e A1, A2 e a mutação que escapou estão resolvidos. Não achei regressão criada pelos consertos. O PASS não cobre a suíte completa nem o `verify-gate.sh`, que rodam à parte, nem a prova real no GitHub, que só existe depois de publicar.

Durante a avaliação, o HEAD da branch andou para ce8123e5. Esse commit só acrescenta 4 linhas em `sdd/reviews/LEDGER_REVISAO_CI_UMA_BATERIA.md`. O programa, o `release.yml` e o teste da F97 seguem byte a byte iguais aos de 7c1fdaae.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | Programa com `gh` real, só leitura: v2.69.1 (execução verde) e v2.71.1 (rodando) | `pular=sim`, aviso com tag e endereço | igual, 1 s cada | PASS |
| AT-001 | Git real e `gh` de mentira meu: 6 estados aceitos; v2.10.0, v2.9.0 e v3.0.0-rc1 no mesmo commit | `pular=sim` pela v2.10.0 | 8 de 8 | PASS |
| AT-001 | Cadeia de jobs no parser e avaliador oficiais do GitHub (`@actions/workflow-parser` e `@actions/expressions` 0.3.62) | 3 testes e `release` pulados, sem job vermelho | igual | PASS |
| AT-002 | `gh` real em commit sem tag; commit só com tags fora do padrão (v2.3.0-rc1, arq/v1.0.0, v1.2, 1.2.3, v1.2.3.4); cadeia oficial | `pular=nao`; roda os 3 e publica | igual; com o `gh` de mentira, nenhuma consulta feita | PASS |
| AT-003 | Cadeia oficial na tag: 24 combinações de entrada e saída, e 1.536 com todos os finais dos testes; programa com ref de tag | nunca pula teste; publica com os 3 verdes | 0 erradas; `pular=nao` sem consulta | PASS |
| AT-004 | 43 casos com `gh` de mentira: outro commit, tag ou evento; 9 finais sem verde; resposta ilegível; `gh` com erro, morto ou pendurado; sem `gh`; sem `git`; SHA inválido; `GITHUB_REF_TYPE` vazio, ausente ou desconhecido | `pular=nao`, exit 0 | 43 de 43 | PASS |
| AT-004 | `gh` real: v2.70.0 (execução vermelha) e v2.62.3 (tag sem execução) | `pular=nao` | igual, 56 s cada | PASS |
| AT-004 | Cadeia oficial na main com entrada vermelha, cancelada, pulada, sem saída ou com outro texto (23) | roda os 3 e publica | 0 erradas | PASS |
| AT-005 | Cadeia oficial: 3.072 combinações na main e na tag, e as mesmas 3.072 com a execução cancelada | `release` só com os 3 verdes; cancelada não abre job | 0 erradas | PASS |
| AT-006 | Execução aparece na 3ª consulta; 30.000 sorteios com relógio simulado e tempos padrão; `gh` pendurado em tempo real | consulta de novo, no máximo 60 s, e depois roda tudo | 3 consultas e `sim`; pior caso simulado 60,000 s; real 50,5 s | PASS |
| AT-007 | YAML lido e comparado com o da origin/main (a845a2d5) | gatilhos, fila, passos, tetos e matriz iguais; escrita só no `release` | iguais; nos jobs antigos só mudaram `needs` e `if` | PASS |
| AT-007 | `test_release_workflow` (33) e as classes da F51 e da F55 ligadas ao `release.yml` (19) | verdes | verdes | PASS |
| Prova real | Uma bateria e a Release na primeira publicação; `actions: read` basta com o token do job (A-004) | — | só existe depois de publicar | NAO_VERIFICADO |

As sondas têm poder de reprovar:
- Cadeia oficial: 9 condições sabotadas, 9 pegas.
- Estrutura do YAML: 6 sabotagens, 6 pegas.
- Tempo: o programa do ciclo 1 reprova na mesma sonda.
- Saída cp1252: o programa sem o laço da saída reprova na mesma sonda.

SITUAÇÃO DOS ACHADOS DO CICLO 1

A1 · RESOLVIDO
- `test_f16w2_saida` está verde (5 testes).
- Com a saída num pipe cp1252, o aviso sai em UTF-8 e sem `\r`.
- Tirar o laço do `__main__` na cópia volta a deixar esse módulo vermelho.

A2 · RESOLVIDO
- A mesma reprodução (`--espera 3 --intervalo 2`) agora dura de 3,05 a 3,09 s, já com a partida do Python. Com o programa do ciclo 1, durou de 3,51 a 3,75 s.
- O pior caso simulado caiu de 60,999 s para 60,000 s.

Mutação `!= "branch"` por `== "tag"` · RESOLVIDA
- `test_at004_evento_que_nao_diz_branch_roda_tudo` a derruba.
- No total, fiz 13 mutações na cópia e as 13 foram pegas: 12 por `test_f97_uma_bateria` e 1 por `test_f16w2_saida`.

ACHADOS

Nenhum bloqueia.

B1 · INFORMATIVO · não bloqueia · aviso impreciso num caso improvável
- Reprodução: `GITHUB_REF_TYPE=branch` e `GITHUB_SHA` com 40 dígitos de um commit que não existe no clone.
- Observado: o aviso diz "commit sem tag vX.Y.Z", em vez de "na dúvida". A decisão é a segura (`pular=nao`).
- Causa provável: o `git tag --points-at` não acusa erro nesse caso.
- Minha sonda exigia o texto "na dúvida" e reprovou na primeira rodada. Corrigi a sonda, porque o AT-004 pede a decisão, e não o texto.

OBSERVAÇÕES PARA QUEM CONDUZ
- O `cmd` do Verify Gate mudou depois do ciclo 1 (DEFINE v1.1): a suíte agora roda por `testes-por-modulo.py`. Conferi que as 1.067 classes de teste (4.987 testes) que o `unittest` descobre aparecem na lista desse executor. Não rodei as duas formas para comparar resultados.
- Continua valendo o aviso do ciclo 1: se a execução da tag falhar depois de a main parar, a versão espera alguém usar "Re-run failed jobs". Agora está no DESIGN (Decision 2), com os casos da v2.55.1 e da v2.60.0. Convém contar isso ao Roberto no pedido de OK para publicar.

O QUE NÃO RODEI
- A suíte completa e o `verify-gate.sh`, como pedido. Pode haver vermelho fora dos módulos que rodei.
- `test_f51_assinatura` e `test_f55_assinatura_instalacao` inteiros: só as classes ligadas ao `release.yml`.
- Nada no Windows nem no Linux. O cp1252 foi simulado no Mac.
- O workflow no GitHub: nenhuma execução foi disparada.

Também verdes, sem log próprio: `deploy_espera_testes`, `docs`, `f26_docs_na_main`, `windows`, `testes_por_modulo`, `f21_textos`, `f74_codigo_fonte`, `f75_chave_e_data`, `f30_checar_linter`, `inventario`, `next_version`, `publish_gate_patterns`, `f24_release_enxuta`, `f60_chave_secreta`, `check_versions`, `f66_abertura`, `check-versions.py --base v2.71.1` e o `publish-gate` em modo ci sobre o pacote montado da cópia.

EVIDÊNCIAS (não commitadas; busquei caminho da máquina e número de 11 dígitos e não achei nenhum)
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-cadeia-oficial.log
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-programa.log
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-real-gh.log
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-estrutura.log
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-tempo-da-espera.log (A2)
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-tempo-da-espera-controle-ciclo1.log (controle; exit 1 esperado)
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-saida-cp1252.log (A1)
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-test_f16w2_saida.log (A1)
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-mutacoes.log
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-test_f97.log
sdd/reports/evidence/CI_UMA_BATERIA/AVAL2-test_release_workflow.log
Não têm log próprio: as classes da F51 e da F55, a comparação da lista de testes, os controles da saída cp1252 e a lista de módulos acima.

Não editei código nem documento do projeto, e não enviei nada ao GitHub. As mutações, as sondas e os pacotes npm ficaram na pasta temporária. Nos pacotes npm, ajustei só a forma de importar dois arquivos JSON, para rodarem no Node 26.
>>>
