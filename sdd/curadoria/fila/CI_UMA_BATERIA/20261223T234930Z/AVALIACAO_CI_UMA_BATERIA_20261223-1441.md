# Avaliação: CI_UMA_BATERIA (ciclo 1)

<<<AVALIACAO
FEATURE: CI_UMA_BATERIA · ciclo 1 · commit avaliado 7dca0975
VEREDITO: NEEDS_WORK

Motivo: a lógica da F97 cumpre os 7 ATs nas minhas sondas. Mas o arquivo novo `scripts/bateria-da-main.py` deixa vermelho um teste que já existia (`test_f16w2_saida`), e o Verify Gate não passa. Na CI, o mesmo teste derruba o job `testes`, e nenhuma versão sai. O conserto é de poucas linhas e não mexe no DEFINE.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | Programa com `gh` real, só leitura, nos commits da v2.69.1 (execução verde) e da v2.71.1 (rodando) | `pular=sim`, aviso com tag e endereço | igual, em 1 s cada | PASS |
| AT-001 | `gh` de mentira meu, nos 6 estados aceitos; v2.10.0 contra v2.9.0 no mesmo commit | `pular=sim` pela maior tag | igual | PASS |
| AT-001 | Cadeia no parser e avaliador oficiais do GitHub (`@actions/workflow-parser` e `@actions/expressions`) | 3 testes e `release` pulados, sem job vermelho | igual | PASS |
| AT-002 | `gh` real em commit sem tag; commit só com v2.3.0-rc1 e x/v9.9.9; cadeia oficial | `pular=nao`, sem consulta; roda os 3 e publica | igual | PASS |
| AT-003 | Cadeia oficial na tag: 4 resultados da entrada × 6 saídas (24), e com todos os finais dos testes (1.536); programa com ref de tag | nunca pula teste; publica com os 3 verdes | 0 erradas | PASS |
| AT-004 | 28 dúvidas com `gh` de mentira (outro commit, outro evento, 8 finais sem verde, resposta ilegível, exit 4, sinal, sem `gh`, sem `git`, fora de repositório) | `pular=nao`, exit 0 | 28 de 28 | PASS |
| AT-004 | `gh` real: v2.70.0 (execução vermelha) e v2.62.3 (tag sem execução) | `pular=nao` | igual, em 56 s cada | PASS |
| AT-004 | Cadeia oficial na main com entrada vermelha, cancelada, pulada ou sem saída (22) | roda os 3 e publica | 0 erradas | PASS |
| AT-005 | Cadeia oficial: 3.008 combinações, mais 47 com a execução cancelada | `release` só com os 3 verdes | 0 erradas | PASS |
| AT-006 | Execução aparece na 3ª consulta; `gh` pendurado com os tempos padrão; 20.000 sorteios com relógio simulado | consulta de novo, no máximo 60 s, e depois roda tudo | 3 consultas e `sim`; 60,1 s reais; pior caso simulado 61,00 s | PASS, com o achado A2 |
| AT-007 | Comparação do YAML lido com a base eda70aad | gatilhos, fila e passos iguais; escrita só no `release` | iguais; nos jobs antigos só mudaram `needs` e `if` | PASS |
| AT-007 | Módulos `release_workflow`, `deploy_espera_testes` e `next_version`; classes da F51 e da F55 ligadas ao `release.yml` | verdes | verdes | PASS |
| Verify Gate | Módulos por partes, no piso (Python 3.9, bash 3.2) | todos verdes | `test_f16w2_saida` vermelho | **FAIL** (A1) |
| Prova real | Uma bateria e a Release na primeira publicação | — | só existe depois de publicar | NAO_VERIFICADO |

As sondas têm poder de reprovar:
- Os 6 controles da cadeia (condições sabotadas) foram todos pegos.
- Das 9 mutações que fiz numa cópia, `test_f97_uma_bateria` pegou 8. Escapou trocar `!= "branch"` por `== "tag"` no programa. A diferença só aparece com `GITHUB_REF_TYPE` vazio ou desconhecido, e o código atual acerta esse caso na minha sonda.

ACHADOS

A1 · ALTO · bloqueia · regressão na suíte
- Reprodução, na raiz do projeto: `/usr/bin/python3 -B -m unittest discover -s tests -p 'test_f16w2_saida.py'`
- Observado: `FAIL: test_todo_script_com_main_troca_a_saida_antes_de_tudo (script='scripts/bateria-da-main.py')`, com `'sys.exit(main())' != 'for _canal in (sys.stdout, sys.stderr):'`, exit 1. Na base eda70aad, o mesmo módulo passa.
- Causa: a guarda exige que todo script com `__main__` listado no MANIFEST comece o bloco `if __name__ == "__main__":` com o laço padrão da troca de saída. O programa novo faz a troca na função `saida_utf8()`, chamada dentro de `main()`.
- Conserto provado numa cópia: pôr no `__main__` o mesmo laço de `scripts/check-versions.py`, antes de `sys.exit(main())`. Com isso, `test_f16w2_saida` e `test_f97_uma_bateria` passam. A cópia manteve `saida_utf8()`, que fica redundante e pode sair; não testei sem ela.

A2 · BAIXO · não bloqueia · a espera pode passar de 60 s em até 1 s
- Causa: `limite = min(a.limite, max(1.0, fim - time.monotonic()))` dá pelo menos 1 s à última consulta, mesmo quando falta menos.
- Reprodução: `gh` de mentira que responde `[]` em 0,4 s na 1ª consulta e pendura na 2ª, com `--espera 3 --intervalo 2`. Durou 3,55 s numa rodada e 3,81 s em outra. Com os tempos padrão, o pior caso simulado foi 61,00 s.
- Por que dei PASS: a última consulta sempre começa antes dos 60 s, o passo tem limite de 3 min e o resultado é o seguro (`pular=nao`). É leitura minha. `test_at006_com_os_tempos_padrao_nunca_passa_de_60_segundos` simula um só padrão de demora e não vê a folga.

OBSERVAÇÃO PARA QUEM CONDUZ · não reprova, mas toca o item crítico 1 do Roberto
- Nas publicações recentes que consultei, houve duas em que a execução da tag não ficou verde, a da main ficou, e a Release existe: v2.55.1 (job `testes` da tag cancelado) e v2.60.0 (job do macOS da tag vermelho).
- Com a F97, a main teria parado no início, e essas versões ficariam sem Release até alguém usar "Re-run failed jobs" na execução da tag.
- O DEFINE aceita isso (tag na fila ou rodando já para a main), e o DESIGN registra a perda da "segunda chance" na Decision 2, mas sem dizer que já aconteceu duas vezes. Sugiro contar isso ao Roberto no pedido de OK para publicar.

Sobre a suposição A-004 (`actions: read` basta): as duas chamadas que o `gh run list` faz são GET em `/actions/workflows/...`. Isso apoia a suposição, mas não a prova com o token do job.

O QUE NÃO RODEI
- A suíte completa e o `verify-gate.sh`, como pedido. Pode haver outro vermelho fora dos módulos que rodei.
- `test_f51_assinatura` e `test_f55_assinatura_instalacao` inteiros: passaram do meu teto de 170 s, com outra suíte rodando na máquina, e não terminaram. Rodei só as classes ligadas ao `release.yml` (7 e 3 testes, verdes).
- Nada no Windows nem no Linux.

Também verdes: `docs`, `f26_docs_na_main`, `windows`, `testes_por_modulo`, `f21_textos`, `f74_codigo_fonte`, `f75_chave_e_data`, `f30_checar_linter`, `inventario`, `f66_abertura`, `check-versions` com base na v2.71.1 e `publish-gate` em modo ci sobre o pacote montado.

EVIDÊNCIAS (não commitadas; busquei caminho da máquina e id de 11 dígitos e não achei nenhum)
<projeto>/sdd/reports/evidence/CI_UMA_BATERIA/AVAL-test_f16w2_saida.log (A1)
<projeto>/sdd/reports/evidence/CI_UMA_BATERIA/AVAL-folga-da-espera.log (A2)
<projeto>/sdd/reports/evidence/CI_UMA_BATERIA/AVAL-real-gh.log
<projeto>/sdd/reports/evidence/CI_UMA_BATERIA/AVAL-programa.log
<projeto>/sdd/reports/evidence/CI_UMA_BATERIA/AVAL-cadeia-oficial.log
<projeto>/sdd/reports/evidence/CI_UMA_BATERIA/AVAL-estrutura.log
Não têm log próprio: as mutações na cópia, os outros módulos, o `publish-gate`, a consulta da v2.55.1 e da v2.60.0 e a prova do conserto do A1.

Nenhum código ou documento do projeto foi editado, e nada foi enviado ao GitHub. As sondas e os pacotes npm ficaram na pasta temporária.
>>>
