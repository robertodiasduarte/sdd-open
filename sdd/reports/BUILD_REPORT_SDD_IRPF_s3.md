# BUILD REPORT: SDD_IRPF_s3 (F103 s3)

> A revisão do IRPF passa a rodar sozinha no fim da `sdd-define`, depois da NBC e da RTC, e o Design não começa com achado sem decisão.
> A pergunta sobre CPF vem uma vez, antes do primeiro revisor. A `sdd-rtc-review` ganha as recusas que a do IRPF já tinha.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF_s3 |
| **Date** | 2026-12-30 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_SDD_IRPF_s3.md](../features/DEFINE_SDD_IRPF_s3.md) (12 ATs) |
| **DESIGN** | [DESIGN_SDD_IRPF_s3.md](../features/DESIGN_SDD_IRPF_s3.md) (59 itens) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 59/59 (o item 47 não precisou de mudança) |
| **Files Created** | 1 criado e 57 alterados no manifest, mais 9 alterados fora dele |
| **Lines of Code** | `scripts/motor_revisao.py`: 1 file changed, 78 insertions(+), 17 deletions(-); `tests/test_f103_revisao_automatica.py`: 765 linhas |
| **Build Time** | 1 dia (2026-12-30) |
| **Tests Passing** | Verify Gate 799/799 (1 pulado); suíte completa 5669 de 5671, com 1 falha corrigida depois e 1 só do ambiente |
| **Agents Used** | um leitor independente, só leitura, para o raio de impacto |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| gate que só confere fiação | LM-001 | ✔ tratado | os ATs executam os programas, com o caso que passa e o que falha |
| asserção sem baseline vermelho | LM-002 | ✔ tratado | o arquivo 1 nasce primeiro e roda vermelho |
| commit antes de revisão externa | LM-003 | ✔ tratado | DEFINE, DESIGN e código commitados antes de cada rodada |
| script que só roda num repositório git | LM-006 | ✔ tratado | os projetos fictícios não têm `.git`; os negativos conferem saída e motivo |
| sabotagem que apaga conserto | LM-009 | ✔ tratado | sabotagem numa cópia, depois do commit |
| 11 dígitos seguidos no pacote | LM-012 | ✔ tratado | o CPF fictício dos testes é montado em execução |
| `subprocess` sem encoding e saída em cp1252 | LM-014, LM-030 | ✔ tratado | os testes usam o `Sandbox` de `apoio.py`; um caso com `PYTHONIOENCODING=cp1252` |
| saída graciosa que esconde a falha | LM-017 | ✔ tratado | trava antiga ou ausente com a linha IRPF é exit 5, não aviso |
| versão nova em cópia gerada | LM-022 | ✔ tratado | o motor segue copiado byte a byte |
| texto com `sdd/bin/` em skill do starter | LM-035 | ✔ tratado | `test_gerar_starter` antes do gate |
| arquivo novo sem linha no MANIFEST | LM-037 | ✔ tratado | arquivo 51 |
| `SKILL.md` com teto de 500 linhas | LM-038 | ✔ tratado | Decision 5 |
| teste que pergunta a plataforma | LM-042 | ✔ tratado | constantes de `apoio.py` |
| gate roda sem os documentos do checkout | LM-050 | ✔ tratado | a suíte roda também no checkout inteiro |
| versão só no `SKILL.md` | LM-053, LM-061 | ✔ tratado | arquivos 19, 21, 25, 26, 29, 30, 33, 34 e 55 a 58 |
| log de evidência pela metade | LM-056 | ✔ tratado | log longo fora de `evidence/`, copiado depois do fim |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | o gate procura um `def test_at0nn_` por AT |
| revisão só por leitura | LM-065, LM-066 | ✔ tratado | os trechos deste DESIGN rodam contra o código de hoje antes do Build |
| conserto que cala a sabotagem | LM-068 | ✔ tratado | as sabotagens rodam de novo depois de cada conserto |
| conserto que fura outro AT | LM-071 | ✔ tratado | cada conserto é conferido contra os 12 ATs |
| arquivo local na revisão externa | LM-076 | ✔ tratado | árvore limpa antes de cada rodada |
| `git add -f` leva `.pyc` | LM-077 | ✔ tratado | evidência por caminho exato |
| teste que se pula sem histórico do git | LM-080 | ✔ tratado | a trava da v2.77.0 vira fixture montada no teste, sem ler o git |
| main que anda durante o build | LM-081 | ✔ tratado | `git fetch` antes do gate final |
| suíte com `&` ignora o SIGINT | LM-082 | ✔ tratado | segundo plano da ferramenta, sob `caffeinate` |
| teto de rodadas por fatia | LM-083 | ✔ tratado | ledger próprio da s3 |
| versão anterior que ignora a opção nova | LM-085 | ✔ tratado | Decisions 1 e 4: a recusa conta como falha |
| troca do starter casa texto literal | LM-088 | ✔ tratado | procurar o trecho antigo em `scripts/starter/trocas/` |
| teste de limpeza na sessão do agente | LM-090 | ✔ tratado | falha conhecida; vale o resultado do GitHub |
| `skipped` lido como verde | LM-099 | ✔ tratado | depois do push, conferir o job do gate |
| evidência com CRLF; selo da vitrine; import na sabotagem | LM-048, LM-078, LM-089 | N.A. | sem evidência do Windows, sem CHANGELOG de selo; a sabotagem roda por `discover` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sdd-drive.sh` `confere_vizinhos` `--self-test`
regra: programa que passa a exigir um vizinho em `sdd/bin/` quebra o próprio autoteste e toda montagem de teste que copia só alguns scripts. **Do instead:** ao pôr um arquivo novo na conferência de vizinhos, procurar no mesmo passo as listas de cópia (`grep "design-lint.py"` no script e em `tests/`) e rodar o `--self-test`.
evidencia: sdd/reports/evidence/SDD_IRPF_s3/SUITE.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `tests/test_f103_revisao_automatica.py` | (direct) | ✅ Complete | - | criado |
| 2 | `scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 3 | `.agents/skills/sdd-nbc-review/scripts/tema.json` | (direct) | ✅ Complete | - | alterado |
| 4 | `.agents/skills/sdd-rtc-review/scripts/tema.json` | (direct) | ✅ Complete | - | alterado |
| 5 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 6 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 7 | `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 8 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | (direct) | ✅ Complete | - | alterado |
| 9 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | (direct) | ✅ Complete | - | alterado |
| 10 | `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | (direct) | ✅ Complete | - | alterado |
| 11 | `sdd/bin/revisoes-define.py` | (direct) | ✅ Complete | - | alterado |
| 12 | `sdd/bin/verify-gate.sh` | (direct) | ✅ Complete | - | alterado |
| 13 | `sdd/bin/sdd-fluxo.sh` | (direct) | ✅ Complete | - | alterado |
| 14 | `sdd/bin/sdd-drive.sh` | (direct) | ✅ Complete | - | alterado |
| 15 | `sdd/bin/gate-baseline.sh` | (direct) | ✅ Complete | - | alterado |
| 16 | `.agents/skills/sdd-define/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 17 | `.agents/skills/sdd-define/references/revisoes-automaticas.md` | (direct) | ✅ Complete | - | alterado |
| 18 | `.agents/skills/sdd-define/references/como-falar.md` | (direct) | ✅ Complete | - | alterado |
| 19 | `.agents/skills/sdd-define/web/MODO_WEB.md` | (direct) | ✅ Complete | - | alterado |
| 20 | `.agents/skills/sdd-design/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 21 | `.agents/skills/sdd-design/web/MODO_WEB.md` | (direct) | ✅ Complete | - | alterado |
| 22 | `.agents/skills/sdd-ux-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 23 | `.agents/skills/sdd-nbc-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 24 | `.agents/skills/sdd-nbc-review/references/procedimento.md` | (direct) | ✅ Complete | - | alterado |
| 25 | `.agents/skills/sdd-nbc-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 26 | `.agents/skills/sdd-nbc-review/evals/cases.json` | (direct) | ✅ Complete | - | alterado |
| 27 | `.agents/skills/sdd-rtc-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 28 | `.agents/skills/sdd-rtc-review/references/procedimento.md` | (direct) | ✅ Complete | - | alterado |
| 29 | `.agents/skills/sdd-rtc-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 30 | `.agents/skills/sdd-rtc-review/evals/cases.json` | (direct) | ✅ Complete | - | alterado |
| 31 | `.agents/skills/sdd-irpf-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 32 | `.agents/skills/sdd-irpf-review/references/procedimento.md` | (direct) | ✅ Complete | - | alterado |
| 33 | `.agents/skills/sdd-irpf-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 34 | `.agents/skills/sdd-irpf-review/evals/cases.json` | (direct) | ✅ Complete | - | alterado |
| 35 | `sdd/templates/DEFINE_TEMPLATE.md` | (direct) | ✅ Complete | - | alterado |
| 36 | `sdd/templates/fragments/VERIFY_GATE.md` | (direct) | ✅ Complete | - | alterado |
| 37 | `sdd/WORKFLOW_CONTRACTS.yaml` | (direct) | ✅ Complete | - | alterado |
| 38 | `AGENTS.md.tmpl` | (direct) | ✅ Complete | - | alterado |
| 39 | `docs/cli-conventions.md` | (direct) | ✅ Complete | - | alterado |
| 40 | `docs/verify-gate-contract.md` | (direct) | ✅ Complete | - | alterado |
| 41 | `docs/pt-BR/verify-gate-contract.md` | (direct) | ✅ Complete | - | alterado |
| 42 | `docs/sdd-drive.md` | (direct) | ✅ Complete | - | alterado |
| 43 | `docs/pt-BR/sdd-drive.md` | (direct) | ✅ Complete | - | alterado |
| 44 | `docs/pt-BR/guia-do-aluno.md` | (direct) | ✅ Complete | - | alterado |
| 45 | `scripts/starter/lista.txt` | (direct) | ✅ Complete | - | alterado |
| 46 | `scripts/starter/openai.tsv` | (direct) | ✅ Complete | - | alterado |
| 47 | `scripts/starter/lint-aceitos.tsv` | (direct) | ✅ Complete | - | sem mudança: o lint do starter não pediu |
| 48 | `scripts/starter/raiz/README.md` | (direct) | ✅ Complete | - | alterado |
| 49 | `scripts/starter/raiz/docs/quickstart.md` | (direct) | ✅ Complete | - | alterado |
| 50 | `scripts/starter/raiz/docs/quickstart.pt-BR.md` | (direct) | ✅ Complete | - | alterado |
| 51 | `MANIFEST.txt` | (direct) | ✅ Complete | - | alterado |
| 52 | `tests/test_f87_revisoes_automaticas.py` | (direct) | ✅ Complete | - | alterado |
| 53 | `tests/test_gerar_starter.py` | (direct) | ✅ Complete | - | alterado |
| 54 | `tests/test_f26_marca_starter.py` | (direct) | ✅ Complete | - | alterado |
| 55 | `tests/test_f27_textos.py` | (direct) | ✅ Complete | - | alterado |
| 56 | `tests/test_f14_textos.py` | (direct) | ✅ Complete | - | alterado |
| 57 | `tests/test_f18_f20_textos.py` | (direct) | ✅ Complete | - | alterado |
| 58 | `tests/test_contrato_build_release.py` | (direct) | ✅ Complete | - | alterado |
| 59 | `tests/test_drive.py` | (direct) | ✅ Complete | - | alterado |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 59 itens em sequência, em torno de um motor e de uma trava |
| Recomendação | default |
| Decisão do usuário | executar o pipeline até a publicação (Roberto, 2026-12-30) |
| Refatorar | nenhuma refatoração |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `scripts/motor_revisao.py`, `achar_raiz` | sem base e sem escopo, `manter-cpf` tomava a pasta atual como raiz do projeto | defeito do Design, achado pelo teste do projeto sem base (AT-012) | a raiz passa a ser a pasta mais próxima com `sdd/` |
| 2 | `scripts/motor_revisao.py`, trava fora do Windows | num lugar sem `sdd/`, a trava terminava em erro bruto | defeito do Design | recusa com o motivo |
| 3 | `sdd/bin/sdd-drive.sh`, `--self-test` | o autoteste montava o projeto sem o `revisoes-define.py`, que o drive passou a exigir, e reprovava | defeito do Build, achado pelos testes antigos | o arquivo entrou nas duas listas do autoteste |
| 4 | `tests/test_drive.py` e três testes da F88 | a mesma falta, na montagem do projeto fictício | mesma causa do item 3 | o arquivo entrou na montagem; o `test_drive` confere também o vizinho novo |
| 5 | `scripts/starter/lint-aceitos.tsv` | item 47 do manifest | o DESIGN o previa só se o lint pedisse | sem mudança |
| 6 | sabotagem do AT-012 | o DESIGN a declara em `scripts/motor_revisao.py`, com um trecho que aparece 4 vezes; o teste roda a cópia da skill | erro da declaração | feita na cópia da `sdd-irpf-review`, com o trecho estendido até ficar único |
| 7 | `scripts/motor_revisao.py`, `sem_linhas_de_revisao` | o marcador "revisão IRPF não rodou", que o passo 14 grava, contava como termo do alarme: recusava o "não se aplica" do imposto da empresa e chamava a revisão de novo na retomada | defeito do Design, achado pelo leitor independente | o alarme ignora o marcador, fora de cerca; teste novo no AT-006 e a sabotagem AT-006b |
| 8 | `sdd-new-session`, `copiar-docs.sh` | a frente nova não levava os relatórios `NBC_REVIEW`, `RTC_REVIEW` e `IRPF_REVIEW`, e a trava nova pararia nela | fora do manifest, achado pelo leitor independente | os três prefixos entraram; versão 1.16.3 |
| 9 | `sdd/templates/DEFINE_TEMPLATE.md` | o nome das revisões na explicação da tabela disparava o alarme em todo DEFINE novo | defeito do Build | o texto diz "Revisões do passo 14"; o AT-006 roda os três alarmes no molde |
| 10 | `sdd/WORKFLOW_CONTRACTS.yaml` | dizia 4 revisores por DEFINE | defeito do Build | 6, com teste no AT-007 |
| 11 | `sdd-define/references/revisoes-automaticas.md` | a pergunta do CPF aceitava "não sei" sem dizer o que fazer | achado da revisão externa (N2) | explica e repete a pergunta |
| 12 | `scripts/motor_revisao.py`, `achar_raiz` | num projeto dentro de outro, o registro do CPF ia para o de fora | achado da revisão externa (R1) | vale o projeto do próprio DEFINE |
| 13 | versão da `sdd-nbc-review` | o DESIGN previa 1.4.2, que saiu na v2.77.1 com outro conteúdo | a main andou durante o Build | 1.4.3 |

### Linhas mudadas nos testes antigos (AT-008)

| Teste | O que mudou |
|---|---|
| `test_f87_revisoes_automaticas.py` | título do passo 14 com as três revisões; teto de 4 para 6 revisores por DEFINE; 22 para 23 skills (nome do teste, contagem e textos do starter); mensagem "revisões NBC, RTC e IRPF não conferidas" |
| `test_gerar_starter.py`, `test_f26_marca_starter.py` | 22 para 23 skills |
| `test_f27_textos.py` | versões da `sdd-define` e da `sdd-design`; Status com "10 Revisões NBC, RTC e IRPF" |
| `test_f14_textos.py`, `test_f18_f20_textos.py`, `test_contrato_build_release.py` | versões da `sdd-define` (2.15.0) e da `sdd-design` (2.20.0) |
| `test_f14_textos.py`, `test_f16_textos.py`, `test_matriz_new_session.py` | versão da `sdd-new-session` (1.16.3) |
| `test_f87_rtc_review.py` | frase do teto de revisores, a nova |
| `test_copiar_docs.py` | mais três relatórios copiados: de 5 para 8 |
| `test_drive.py` | frase da parada com a IRPF; `revisoes-define.py` na montagem e na conferência de vizinhos |
| `test_f88_design_conferido.py`, `test_f88_s2_classe_condicionais.py`, `test_f88_s3_interfaces_recuperacao.py` | `revisoes-define.py` na montagem do projeto do drive |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f103_revisao_automatica.py` | 765 | (direct) | ✅ | novo |
| `scripts/motor_revisao.py` | 4796 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/tema.json` | 340 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/tema.json` | 292 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | 4796 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | 4796 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | 4796 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | 138 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | 142 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | 151 | (direct) | ✅ | alterado |
| `sdd/bin/revisoes-define.py` | 302 | (direct) | ✅ | alterado |
| `sdd/bin/verify-gate.sh` | 408 | (direct) | ✅ | alterado |
| `sdd/bin/sdd-fluxo.sh` | 1188 | (direct) | ✅ | alterado |
| `sdd/bin/sdd-drive.sh` | 1383 | (direct) | ✅ | alterado |
| `sdd/bin/gate-baseline.sh` | 140 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-define/SKILL.md` | 490 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-define/references/revisoes-automaticas.md` | 173 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-define/references/como-falar.md` | 65 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-define/web/MODO_WEB.md` | 411 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-design/SKILL.md` | 406 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-design/web/MODO_WEB.md` | 484 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-ux-review/SKILL.md` | 229 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/SKILL.md` | 192 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/references/procedimento.md` | 477 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/manifest.json` | 52 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/evals/cases.json` | 126 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/SKILL.md` | 198 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/references/procedimento.md` | 469 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/manifest.json` | 56 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/evals/cases.json` | 150 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/SKILL.md` | 219 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/references/procedimento.md` | 542 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/manifest.json` | 61 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/evals/cases.json` | 110 | (direct) | ✅ | alterado |
| `sdd/templates/DEFINE_TEMPLATE.md` | 247 | (direct) | ✅ | alterado |
| `sdd/templates/fragments/VERIFY_GATE.md` | 108 | (direct) | ✅ | alterado |
| `sdd/WORKFLOW_CONTRACTS.yaml` | 436 | (direct) | ✅ | alterado |
| `AGENTS.md.tmpl` | 67 | (direct) | ✅ | alterado |
| `docs/cli-conventions.md` | 155 | (direct) | ✅ | alterado |
| `docs/verify-gate-contract.md` | 135 | (direct) | ✅ | alterado |
| `docs/pt-BR/verify-gate-contract.md` | 136 | (direct) | ✅ | alterado |
| `docs/sdd-drive.md` | 109 | (direct) | ✅ | alterado |
| `docs/pt-BR/sdd-drive.md` | 108 | (direct) | ✅ | alterado |
| `docs/pt-BR/guia-do-aluno.md` | 911 | (direct) | ✅ | alterado |
| `scripts/starter/lista.txt` | 25 | (direct) | ✅ | alterado |
| `scripts/starter/openai.tsv` | 24 | (direct) | ✅ | alterado |
| `scripts/starter/raiz/README.md` | 224 | (direct) | ✅ | alterado |
| `scripts/starter/raiz/docs/quickstart.md` | 122 | (direct) | ✅ | alterado |
| `scripts/starter/raiz/docs/quickstart.pt-BR.md` | 122 | (direct) | ✅ | alterado |
| `MANIFEST.txt` | 1230 | (direct) | ✅ | alterado |
| `tests/test_f87_revisoes_automaticas.py` | 1187 | (direct) | ✅ | alterado |
| `tests/test_gerar_starter.py` | 599 | (direct) | ✅ | alterado |
| `tests/test_f26_marca_starter.py` | 189 | (direct) | ✅ | alterado |
| `tests/test_f27_textos.py` | 146 | (direct) | ✅ | alterado |
| `tests/test_f14_textos.py` | 353 | (direct) | ✅ | alterado |
| `tests/test_f18_f20_textos.py` | 111 | (direct) | ✅ | alterado |
| `tests/test_contrato_build_release.py` | 283 | (direct) | ✅ | alterado |
| `tests/test_drive.py` | 1658 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-new-session/SKILL.md` | 467 | (direct) | ✅ | alterado, fora do manifest |
| `.agents/skills/sdd-new-session/scripts/copiar-docs.sh` | 170 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_copiar_docs.py` | 274 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_f16_textos.py` | 158 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_f87_rtc_review.py` | 1256 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_f88_design_conferido.py` | 941 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_f88_s2_classe_condicionais.py` | 625 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_f88_s3_interfaces_recuperacao.py` | 591 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_matriz_new_session.py` | 140 | (direct) | ✅ | alterado, fora do manifest |

---

## Verification Results

lint: slot vazio

Tipos, landmines, drift e smoke também estão sem comando configurado neste repositório.

### Testes

- Verify Gate: exit 0, com 799 testes e 1 pulado (`evidence/SDD_IRPF_s3/GATE.log`).
- Suíte inteira: 5671 testes no commit `7815460f`, 18 pulados e 2 falhas (`evidence/SDD_IRPF_s3/SUITE.log`). `test_f87_rtc_review.Fronteira` fixava a frase antiga do teto de revisores: foi atualizado e passa no Verify Gate. `test_python_resolver.Limpeza` falha só na sessão do agente, pela proteção contra apagar arquivos. A suíte inteira não foi repetida: depois dela mudaram só esse teste e documentos.
- NBC e RTC: 62 comandos com o programa da v2.77.1 e com o novo, com a mesma saída, o mesmo código e os mesmos arquivos (`evidence/SDD_IRPF_s3/caracterizacao.txt`). O número da versão, que aparece só na tela de novidades, foi igualado dos dois lados.
- 8 sabotagens em 5 critérios, todas acusadas (`evidence/SDD_IRPF_s3/AT-nnn.sabotagem.log`). Os outros 7 critérios não têm sabotagem.
- `check-versions.py --base v2.77.1`: verde. Motor igual nas três skills.

### O que fica para depois

| Observação | Decisão |
|---|---|
| a IA que escreve o DEFINE e o revisor de governança leem o texto antes da pergunta sobre o CPF | limite conhecido, escrito no DEFINE |
| a NBC e a RTC pedidas à mão continuam sem a pergunta | limite conhecido, escrito no DEFINE |
| dois CPFs com os mesmos 2 dígitos finais se confundem no registro (1 em 100) | limite conhecido: o registro guarda só o final, por sigilo |
| a trava do registro no Windows foi provada por simulação do `msvcrt` | vale o resultado do GitHub, que roda no Windows |
| base e escopo do IRPF na pasta de cima e DEFINE num subprojeto com `sdd/` próprio: sem `--raiz`, a revisão diz `ESCOPO AUSENTE` (a 1.0.0 subia até achar a base) | limite conhecido: usar `--raiz` com a pasta da base |
| `sdd-build` e `sdd-iterate` explicam o exit 5 sem citar as revisões; o `sdd-archive.py` não conhece os relatórios das três revisões | já era assim com a NBC e a RTC; fica para outra frente |
| regras da declaração do exercício 2027 | fatia s4 |

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | — | o Define não recusou nem adiou item de segurança |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o `test_drive` reprovou em bloco | itens 3 e 4 do drift | pequeno |
| 2 | a trava do pacote reprovou um CPF de zeros escrito num teste | o teste usa `[CPF]` | a suíte foi parada e recomeçada no código final |
| 4 | o comando do Verify Gate, escrito no DEFINE, tinha aspas escapadas e reprovava com os gabaritos certos | aspas simples; o comando exige o mesmo | pequeno |
| 3 | a main recebeu a v2.77.1 durante o Build | merge sem conflito, item 13 do drift e nova comparação de telas | pequeno |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (o motor e a trava dos revisores, com os textos e os testes deles)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

O `Antes` roda os mesmos testes contra o código da v2.77.0.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a `sdd-define` chega ao passo 14, the system **shall** fazer a NBC inteira, depois a RTC inteira, depois rodar o alarme da IRPF sobre o DEFINE já atualizado pelas duas; sem alarme, **shall** gravar `N.A. — sem termo do alarme` na linha `Revisão IRPF`, avisar em 1 linha que a revisão pode ser pedida à mão e não despachar revisor; com alarme, **shall** gravar a linha `pendente — tentativa 1 de 2` e o marcador da revisão IRPF antes do despacho, e avisar que uma IA vai ler o DEFINE inteiro, quantos revisores podem rodar e como interromper (textos conferidos no passo e na referência; a sequência dos programas, por execução) | `evidence/SDD_IRPF_s3/AT-001.antes.log` | true | `evidence/SDD_IRPF_s3/AT-001.log` |
| AT-002 | **If** o DEFINE tem CPF válido que ninguém decidiu manter e o alarme de qualquer das três revisões disparou, **then** nenhum revisor do passo 14 **shall** ser despachado: a pergunta de trocar ou manter o número **shall** vir uma vez, antes do aviso do primeiro despacho, e `verify-gate.sh --checar` **shall** sair 5 até a revisão terminar ou ser dispensada; na IRPF, a foto de antes **shall** recusar também; o CPF inteiro **shall** não aparecer na linha, no marcador nem na mensagem (fixture negativa com CPF fictício, uma por revisão) | `evidence/SDD_IRPF_s3/AT-002.antes.log` | true | `evidence/SDD_IRPF_s3/AT-002.log` |
| AT-003 | **If** o DEFINE tem a linha `Revisão IRPF` e `IRPF_REVIEW_<F>.md` traz achado com decisão ausente, `pendente` ou incompleta, ou a linha está pendente, falhou, ou aponta relatório que não existe, não é o deste DEFINE ou está fora da forma, **then** `revisoes-define.py`, `verify-gate.sh` (também com `--checar`), o `seguir` do encadeamento e o `sdd-drive` **shall** parar citando a revisão IRPF e os achados, mesmo que a linha diga `N.A.` ou `dispensada`; com todos decididos, **shall** não parar por isso (fixture negativa por motivo; 1 positiva por caminho) | `evidence/SDD_IRPF_s3/AT-003.antes.log` | true | `evidence/SDD_IRPF_s3/AT-003.log` · `evidence/SDD_IRPF_s3/AT-003.sabotagem.log` |
| AT-004 | **While** o DEFINE não tem a linha `Revisão IRPF` (escrito antes desta versão), com ou sem as linhas NBC e RTC, a trava **shall** só avisar, com o pedido que o aluno pode fazer e citando os achados sem decisão do relatório IRPF que já existir, sem mudar o código de saída | `evidence/SDD_IRPF_s3/AT-004.antes.log` | true | `evidence/SDD_IRPF_s3/AT-004.log` |
| AT-005 | **If** o DEFINE tem a linha `Revisão IRPF` e o `revisoes-define.py` do projeto é de versão anterior, que não a conhece, **then** o primeiro passo da `sdd-design` e da `sdd-ux-review` **shall** conferir a linha e o relatório pela leitura, o `sdd-drive` **shall** recusar dizendo para atualizar `sdd/bin/`, e o passo 14 **shall** avisar o aluno para atualizar; **If** o script falta ou não roda, **then** `verify-gate.sh` e `seguir` **shall** parar, também quando a `Revisão IRPF` é a única linha de revisão (fixture negativa com o script da v2.77.0) | `evidence/SDD_IRPF_s3/AT-005.antes.log` | true | `evidence/SDD_IRPF_s3/AT-005.log` · `evidence/SDD_IRPF_s3/AT-005a.sabotagem.log` · `evidence/SDD_IRPF_s3/AT-005b.sabotagem.log` |
| AT-006 | **If** termos do alarme aparecem só nas linhas Governança, Segurança, Desempenho, Revisão NBC, Revisão RTC ou Revisão IRPF da tabela do Technical Context, **then** o alarme de nenhuma das três revisões **shall** disparar; o mesmo termo em qualquer outro lugar **shall** disparar a revisão a que ele pertence (fixture negativa: hoje a linha `Revisão IRPF` dispara a NBC e a RTC) | `evidence/SDD_IRPF_s3/AT-006.antes.log` | true | `evidence/SDD_IRPF_s3/AT-006.log` · `evidence/SDD_IRPF_s3/AT-006a.sabotagem.log` · `evidence/SDD_IRPF_s3/AT-006b.sabotagem.log` |
| AT-007 | **If** o revisor da IRPF falha 2 vezes, escreve fora do relatório ou o alarme não responde, **then** o passo **shall** não despachar outro (no máximo 2 por revisão, 6 por DEFINE), regravar a linha como `falhou — <motivo>` e o marcador, não desfazer a NBC nem a RTC já fechadas e oferecer as 2 saídas (só o passo 14 numa sessão nova, ou dispensa com motivo, nome e data); dispensa sem um dos três, ou com relatório que tem achado sem decisão, **shall** manter a saída 5 (fixture negativa por campo) | `evidence/SDD_IRPF_s3/AT-007.antes.log` | true | `evidence/SDD_IRPF_s3/AT-007.log` |
| AT-008 | The system **shall continue to** dar as mesmas telas nas revisões NBC e RTC (as 62 comparações da s2, fora a versão e as recusas do AT-011), passar os três gabaritos e atender as três revisões pedidas à mão, com ou sem alarme; os testes `test_f87*` **shall** mudar só onde fixam duas revisões ou 22 skills, e o BUILD_REPORT **shall** listar cada linha mudada | `evidence/SDD_IRPF_s3/AT-008.antes.log` | true | `evidence/SDD_IRPF_s3/AT-008.log` |
| AT-009 | **When** o gerador do starter roda, **shall** gerar 23 skills, com a `sdd-irpf-review` rodando `instalar`, `funil` e `conferir` sem `sdd/bin/`; a `sdd-define` do modo web **shall** recomendar as três revisões antes do Design, sem dizer que as rodou; e os textos do starter, do guia do aluno e do contrato do gate **shall** trazer a contagem certa e as três revisões | `evidence/SDD_IRPF_s3/AT-009.antes.log` | true | `evidence/SDD_IRPF_s3/AT-009.log` |
| AT-010 | The system **shall** dizer, nas três skills de revisão, qual revisão cobre o quê (regra contábil: NBC; tributo sobre o consumo e documento fiscal: RTC; imposto de renda da pessoa física e a retenção de quem paga a ela: IRPF), e nenhum texto do pacote **shall** dizer que a revisão IRPF só roda pedida à mão | `evidence/SDD_IRPF_s3/AT-010.antes.log` | true | `evidence/SDD_IRPF_s3/AT-010.log` |
| AT-011 | **If** um relatório da RTC com resultado `N.A.` ou fora da jurisdição traz achado, dois achados têm o mesmo id, quem decide é só um traço (`—`), ou um destino de gravação sai do projeto por link, **then** o programa da RTC **shall** recusar com o motivo e não gravar nada, como a IRPF já faz; **If** o relatório não saiu ou foi reprovado, **then** o procedimento das três skills **shall** permitir uma repetição só, somando os dois casos; e a linha de Status da RTC **shall** mostrar as 10 etapas em todos os textos (fixture negativa por recusa; os 14 casos da RTC continuam aprovados) | `evidence/SDD_IRPF_s3/AT-011.antes.log` | true | `evidence/SDD_IRPF_s3/AT-011.log` · `evidence/SDD_IRPF_s3/AT-011.sabotagem.log` |
| AT-012 | **If** o DEFINE tem CPF válido mantido e o registro da decisão não existe, não cobre todos os números ou está sem quem, quando (UTC) ou motivo, ou a conferência de CPF não responde, **then** o passo 14 **shall** não despachar revisor de nenhuma das três revisões, dizer o que falta e não gravar registro incompleto; com o registro completo, **shall** guardá-lo fora dos relatórios, só com os 2 dígitos finais do número, e não perguntar de novo pelos mesmos números nas revisões seguintes; o registro **shall** funcionar em projeto sem a base `irpf-legislacao` instalada (fixture negativa por campo, uma com um segundo CPF acrescentado depois e uma sem a base) | `evidence/SDD_IRPF_s3/AT-012.antes.log` | true | `evidence/SDD_IRPF_s3/AT-012.log` · `evidence/SDD_IRPF_s3/AT-012a.sabotagem.log` · `evidence/SDD_IRPF_s3/AT-012b.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SDD_IRPF_s3/GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

- [x] Os 59 itens do manifest concluídos (o 47 sem mudança)
- [x] Verify Gate verde
- [x] Todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Revisão externa: 5 rodadas do código, a última na versão final e sem achado (`sdd/reviews/LEDGER_REVISAO_SDD_IRPF_s3.md`)

---

## Next Step

`sdd-release`: publicar a revisão automática do IRPF, com o OK do Roberto.
