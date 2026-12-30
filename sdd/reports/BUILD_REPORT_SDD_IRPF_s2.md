# BUILD REPORT: SDD_IRPF_s2 (F103 s2)

> A skill `sdd-irpf-review` 1.0.0 revisa o DEFINE contra o imposto de renda da pessoa física e a retenção de quem paga pessoa física. A
> `sdd-nbc-review` e a `sdd-rtc-review` (1.4.1) recebem o mesmo motor, com as telas iguais às da main.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF_s2 |
| **Date** | 2026-12-29 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_SDD_IRPF_s2.md](../features/DEFINE_SDD_IRPF_s2.md) (14 ATs) |
| **DESIGN** | [DESIGN_SDD_IRPF_s2.md](../features/DESIGN_SDD_IRPF_s2.md) (11 decisões, 44 itens) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 44/44 |
| **Files Created** | 20 itens novos e 24 alterados no manifest, mais 4 alterados fora dele |
| **Lines of Code** | `scripts/motor_revisao.py`: 1 file changed, 549 insertions(+), 84 deletions(-); `tests/test_f103_irpf_review.py`: 1343 linhas |
| **Build Time** | 1 dia (2026-12-29) |
| **Tests Passing** | Verify Gate exit 0, com 794 testes em 172 unidades; os 14 critérios verdes um a um |
| **Agents Used** | 11 revisores novos, só para os casos do gabarito |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| gate que só confere o texto passa com `if (true)` | LM-001 | ✔ tratado | os testes rodam o programa como o aluno; 24 sabotagens abaixo |
| asserção que não avalia nada sai verde | LM-002 | ✔ tratado | cada teste novo roda antes contra o motor da main e precisa falhar |
| revisão sobre diff vazio | LM-003 | ✔ tratado | commit antes de qualquer revisão externa |
| 11 dígitos seguidos barrados no pacote | LM-012 | ✔ tratado | sha em grupos de 8; nenhum CPF em arquivo; o teste monta o número |
| `subprocess` com texto sem `encoding` | LM-014 | ✔ tratado | `encoding="utf-8", errors="replace"` em todo teste |
| PATH e sinais no Windows | LM-016, LM-034 | N.A. | nenhum teste novo mexe em PATH, processo filho com teto ou sinal |
| saída graciosa que esconde o erro | LM-017 | ✔ tratado | dimensão ausente e regra sem família entram marcadas; marcadora ausente exige o aviso |
| gerador que muda todos os arquivos | LM-022 | ✔ tratado | cópia sem cabeçalho; o sha só na entrada |
| executor que esconde o cp1252 do aluno | LM-030 | ✔ tratado | o teste usa o ambiente do `Sandbox` de `tests/apoio.py` |
| arquivo novo fora do `MANIFEST.txt` | LM-037 | ✔ tratado | item 43, no mesmo commit |
| caso de gabarito ajustado até passar | LM-040 | ✔ tratado | Decision 9 |
| plataforma por `os.name` em teste | LM-042 | ✔ tratado | constantes de `tests/apoio.py` |
| CRLF em evidência | LM-048 | ✔ tratado | `sdd/reports/evidence/** -text` já existe |
| fixture com forma de chave | LM-054 | ✔ tratado | nenhum caso traz chave; a frase de injeção não tem segredo |
| regex que cresce um caso por vez | LM-062 | ✔ tratado | lista das 18 formas aceitas e 11 recusadas do CPF, um teste por forma, antes do código |
| regra nova no `design-lint` | LM-091 | N.A. | o lint não muda |
| teste que varre o repositório inteiro | LM-100 | ✔ tratado | os testes novos leem só a pasta da skill e o anexo |

No LM-040, o Roberto corrigiu um veredito esperado depois de ver o resultado: está no item 2 do drift.

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sabotagem.sh` `sdd/kb` `git archive`
regra: teste que lê `sdd/kb/` ao carregar quebra na cópia da sabotagem e no pacote, porque o `.gitattributes` tira as bases do `git archive`. **Do instead:** ler da semente da skill o que o teste precisa e deixar a pasta só para o teste que compara as duas.
evidencia: sdd/reports/evidence/SDD_IRPF_s2/AT-004.sabotagem.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 2 | `scripts/gerar-motor-revisao.py` | (direct) | ✅ Complete | - | alterado |
| 3 | `.agents/skills/sdd-irpf-review/scripts/tema.json` | (direct) | ✅ Complete | - | criado |
| 4 | `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | (direct) | ✅ Complete | - | criado |
| 5 | `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | criado |
| 6 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 7 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | (direct) | ✅ Complete | - | alterado |
| 8 | `.agents/skills/sdd-nbc-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 9 | `.agents/skills/sdd-nbc-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 10 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 11 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | (direct) | ✅ Complete | - | alterado |
| 12 | `.agents/skills/sdd-rtc-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 13 | `.agents/skills/sdd-rtc-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 14 | `.agents/skills/sdd-irpf-review/semente/irpf-kb.json` | (direct) | ✅ Complete | - | criado |
| 15 | `.agents/skills/sdd-irpf-review/assets/IRPF_ESCOPO_TEMPLATE.md` | (direct) | ✅ Complete | - | criado |
| 16 | `.agents/skills/sdd-irpf-review/assets/IRPF_REVIEW_TEMPLATE.md` | (direct) | ✅ Complete | - | criado |
| 17 | `.agents/skills/sdd-irpf-review/assets/IRPF_PROPRIO_TEMPLATE.md` | (direct) | ✅ Complete | - | criado |
| 18 | `.agents/skills/sdd-irpf-review/assets/IRPF_SEMENTE_TEMPLATE.md` | (direct) | ✅ Complete | - | criado |
| 19 | `.agents/skills/sdd-irpf-review/assets/IRPF_CPF_MANTIDO_TEMPLATE.md` | (direct) | ✅ Complete | - | criado |
| 20 | `.agents/skills/sdd-irpf-review/references/procedimento.md` | (direct) | ✅ Complete | - | criado |
| 21 | `.agents/skills/sdd-irpf-review/references/revisor.md` | (direct) | ✅ Complete | - | criado |
| 22 | `.agents/skills/sdd-irpf-review/references/como-falar.md` | (direct) | ✅ Complete | - | criado |
| 23 | `.agents/skills/sdd-irpf-review/SKILL.md` | (direct) | ✅ Complete | - | criado |
| 24 | `.agents/skills/sdd-irpf-review/manifest.json` | (direct) | ✅ Complete | - | criado |
| 25 | `.agents/skills/sdd-irpf-review/evals/cases.json` | (direct) | ✅ Complete | - | criado |
| 26 | `sdd/anexos/F103/gabarito-s2.md` | (direct) | ✅ Complete | - | alterado |
| 27 | `.agents/skills/sdd-irpf-review/evals/casos/` | (direct) | ✅ Complete | - | criado |
| 28 | `.agents/skills/sdd-irpf-review/evals/gabarito.json` | (direct) | ✅ Complete | - | criado |
| 29 | `.agents/skills/sdd-irpf-review/evals/relatorios/` | revisores novos | ✅ Complete | - | criado |
| 30 | `tests/test_f103_irpf_review.py` | (direct) | ✅ Complete | - | criado |
| 31 | `tests/test_f87_motor_comum.py` | (direct) | ✅ Complete | - | alterado |
| 32 | `tests/test_docs.py` | (direct) | ✅ Complete | - | alterado |
| 33 | `tests/test_skill_lint.py` | (direct) | ✅ Complete | - | alterado |
| 34 | `tests/test_conversa.py` | (direct) | ✅ Complete | - | alterado |
| 35 | `tests/test_codigo_com_frase.py` | (direct) | ✅ Complete | - | alterado |
| 36 | `tests/test_f21_textos.py` | (direct) | ✅ Complete | - | alterado |
| 37 | `tests/test_f27_textos.py` | (direct) | ✅ Complete | - | alterado |
| 38 | `tests/test_f63_seguranca_plataforma.py` | (direct) | ✅ Complete | - | alterado |
| 39 | `README.md` | (direct) | ✅ Complete | - | alterado |
| 40 | `README.pt-BR.md` | (direct) | ✅ Complete | - | alterado |
| 41 | `docs/pt-BR/guia-do-aluno.md` | (direct) | ✅ Complete | - | alterado |
| 42 | `AGENTS.md.tmpl` | (direct) | ✅ Complete | - | alterado |
| 43 | `MANIFEST.txt` | (direct) | ✅ Complete | - | alterado |
| 44 | `sdd/reports/evidence/SDD_IRPF_s2/caracterizacao.txt` | (direct) | ✅ Complete | - | criado |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 44 itens em sequência em torno de um motor só |
| Recomendação | default, com revisores novos só para o gabarito |
| Decisão do usuário | começar a construção (Roberto, 2026-12-29) |
| Refatorar | nenhuma refatoração: a fatia só acrescenta ao motor |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `scripts/motor_revisao.py`, reconhecimento do CPF | a forma do Design não via o número logo depois de uma pasta com nome de ano (`2026/<CPF>`), nem antes (`<CPF>/2026`) | defeito do Design, achado por um teste que falhava às vezes | a barra deixou de contar como parte de número maior; teste fixo, vermelho antes em `evidence/SDD_IRPF_s2/AT-005-pasta-do-ano.antes.log` |
| 2 | caso `sintetico-aluguel` | o gabarito esperava incompleto; dois revisores novos deram divergente | o Roberto corrigiu o esperado em 2026-12-29, depois de ver o resultado | gabarito, `cases.json` e anexo; o erro plantado, a regra e o valor não mudaram |
| 3 | `scripts/papel-sem-bateria.py` | fora do manifest: o anexo dos 10 casos é lido por um teste | exigência da F104, que chegou à main no mesmo dia | o anexo entrou em `LIDO_POR_TESTE` |
| 4 | `tests/test_decisoes_lint.py` | contagem de perguntas de 61 para 66 e de arquivos de 38 para 39 | previsto no DESIGN, se a suíte acusasse | 5 perguntas novas na `como-falar.md` |
| 5 | `evals/cases.json` da NBC e da RTC | fora do manifest | a versão 1.4.1 também está neles | versão atualizada |
| 6 | `tests/test_f103_irpf_review.py` | lia a data-base de `sdd/kb/`, que não vai na cópia da sabotagem nem no pacote | defeito do teste | lê da semente |
| 7 | `scripts/motor_revisao.py`, comentário | os exemplos de CPF com zeros reprovavam o `publish-gate` e o `sdd-starter` | defeito do Build | exemplos com letras |
| 8 | `tests/test_f103_irpf_review.py` | perguntava o sistema por `os.name`, trazia um CNPJ fictício por extenso e faltava no `MANIFEST.txt` | defeito do Build | constante do `apoio.py`, número montado na hora e linha no manifesto |
| 9 | `scripts/motor_revisao.py`, `fronteira --snapshot` | o DESIGN confiava no procedimento para manter o estado fora do projeto | achado da revisão externa do código | no tema com CPF, o programa recusa o estado dentro do projeto |
| 10 | `references/procedimento.md`, passos 5 a 7 | as repetições por relatório ausente e por reprovação podiam somar 3 revisores | achado da revisão externa do código | uma repetição só, somados os dois passos (como na NBC) |
| 11 | `scripts/motor_revisao.py`, `contexto_de` | no Windows, com o DEFINE noutra unidade, o `conferir` caía, também na NBC e na RTC | defeito do Build, achado da revisão externa do código | só o tema com CPF calcula o caminho, e ele explica o problema; provado por simulação, não num Windows |
| 12 | `scripts/motor_revisao.py`, `decidir` | o texto do aluno que sai da base ia ao registro com o CPF que ele tivesse anotado | achado da revisão do diff inteiro; o AT-005 e o AT-014 já proibiam o número em arquivo gravado pela skill | no tema com CPF, nada é gravado até ele escrever `[CPF]` no lugar do número |
| 13 | `scripts/motor_revisao.py`, `decidir`, `conferir` e `registrar` | `—` valia como nome e motivo, e dois achados podiam ter o mesmo número | achado da revisão do diff inteiro, contra o AT-013 | recurso `trilha_rigida` no `tema.json`, ligado só no IRPF para não mudar a NBC e a RTC (AT-001) |
| 14 | `scripts/motor_revisao.py`, `fronteira --comparar` e `manter-cpf` | um relatório, ou o registro, com CPF inteiro era regravado antes de a conferência o reprovar | achado da rodada 3, contra o AT-005 e o AT-014 | nada é escrito no arquivo que traz o número |
| 15 | `scripts/motor_revisao.py`, `situacao_da_ficha` | ficha sem permissão de leitura parava o `conferir` com erro bruto | achado da rodada 3, contra a tabela de erros do DESIGN | tratada como ilegível |
| 16 | `scripts/motor_revisao.py`, `conferir` | um relatório N.A. ou fora da jurisdição podia trazer achado | achado da rodada 3 | recusado com `trilha_rigida`, só no IRPF (AT-001) |
| 17 | `scripts/motor_revisao.py`, `exigir_destinos` | a decisão regravava arquivo com CPF escrito à mão (o registro da semente, o log e o índice da base, os arquivos da `irpf-proprio`) | achado da rodada 4, contra o AT-005 e o AT-014 | tudo o que vai ser gravado é conferido antes, num lugar só; com um número, nada é gravado |
| 18 | `scripts/motor_revisao.py`, `registrar`, `decidir` e `instalar` | com a base, a `irpf-proprio` ou `sdd/kb` como link, a gravação saía do projeto | achado da rodada 4 | recusado com `trilha_rigida`, só no IRPF (AT-001) |
| 19 | `scripts/motor_revisao.py`, `RE_CPF` | CPF entre vírgulas sem espaço (`Maria,<CPF>,5000.00`) não era achado | achado da rodada 4 | agora é; `0,<CPF>` e o número sem pontuação seguido de vírgula e 1 ou 2 algarismos continuam lidos como valor |
| 20 | `references/procedimento.md`, escopo | o DESIGN fala em 3 perguntas, uma por vez; a skill as faz numa mensagem só | notado por um revisor na rodada 4 | fica como está: é o mesmo formato da RTC |
| 21 | `scripts/motor_revisao.py`, `gravar` e `fronteira --snapshot` | o motivo do registro de CPF mantido, com um número escrito à mão, era copiado para o relatório | achado da rodada 5, contra o AT-014 | a função que grava recusa CPF inteiro em qualquer arquivo, fora o DEFINE em que o dono decidiu mantê-lo; a foto recusa o registro com número |

A premissa da Decision 9 (os 10 casos conferidos antes do Build) foi atendida pelo Roberto em 2026-12-29.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `scripts/motor_revisao.py` | 4680 | (direct) | ✅ | alterado |
| `scripts/gerar-motor-revisao.py` | 117 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/scripts/tema.json` | 257 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | 149 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | 4680 | (direct) | ✅ | novo |
| `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | 4680 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | 138 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/SKILL.md` | 191 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/manifest.json` | 52 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | 4680 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | 142 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/SKILL.md` | 198 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/manifest.json` | 56 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/semente/irpf-kb.json` | 1465 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/assets/IRPF_ESCOPO_TEMPLATE.md` | 22 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/assets/IRPF_REVIEW_TEMPLATE.md` | 112 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/assets/IRPF_PROPRIO_TEMPLATE.md` | 16 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/assets/IRPF_SEMENTE_TEMPLATE.md` | 37 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/assets/IRPF_CPF_MANTIDO_TEMPLATE.md` | 12 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/references/procedimento.md` | 533 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/references/revisor.md` | 152 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/references/como-falar.md` | 238 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/SKILL.md` | 218 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/manifest.json` | 61 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/evals/cases.json` | 110 | (direct) | ✅ | novo |
| `sdd/anexos/F103/gabarito-s2.md` | 41 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/evals/casos/` | 411 | (direct) | ✅ | novo, 20 arquivos |
| `.agents/skills/sdd-irpf-review/evals/gabarito.json` | 169 | (direct) | ✅ | novo |
| `.agents/skills/sdd-irpf-review/evals/relatorios/` | 588 | (direct) | ✅ | novo, 10 arquivos |
| `tests/test_f103_irpf_review.py` | 1343 | (direct) | ✅ | novo |
| `tests/test_f87_motor_comum.py` | 330 | (direct) | ✅ | alterado |
| `tests/test_docs.py` | 469 | (direct) | ✅ | alterado |
| `tests/test_skill_lint.py` | 224 | (direct) | ✅ | alterado |
| `tests/test_conversa.py` | 222 | (direct) | ✅ | alterado |
| `tests/test_codigo_com_frase.py` | 58 | (direct) | ✅ | alterado |
| `tests/test_f21_textos.py` | 335 | (direct) | ✅ | alterado |
| `tests/test_f27_textos.py` | 146 | (direct) | ✅ | alterado |
| `tests/test_f63_seguranca_plataforma.py` | 540 | (direct) | ✅ | alterado |
| `README.md` | 203 | (direct) | ✅ | alterado |
| `README.pt-BR.md` | 205 | (direct) | ✅ | alterado |
| `docs/pt-BR/guia-do-aluno.md` | 911 | (direct) | ✅ | alterado |
| `AGENTS.md.tmpl` | 67 | (direct) | ✅ | alterado |
| `MANIFEST.txt` | 1226 | (direct) | ✅ | alterado |
| `sdd/reports/evidence/SDD_IRPF_s2/caracterizacao.txt` | 70 | (direct) | ✅ | novo |
| `scripts/papel-sem-bateria.py` | 129 | (direct) | ✅ | alterado, fora do manifest |
| `tests/test_decisoes_lint.py` | 159 | (direct) | ✅ | alterado, fora do manifest |
| `.agents/skills/sdd-nbc-review/evals/cases.json` | 126 | (direct) | ✅ | alterado, fora do manifest |
| `.agents/skills/sdd-rtc-review/evals/cases.json` | 150 | (direct) | ✅ | alterado, fora do manifest |

---

## Verification Results

lint: slot vazio

Tipos, landmines, drift e smoke também estão sem comando configurado neste repositório.

### Testes

- Verify Gate sobre o código final: exit 0, 794 testes, com as correções das três rodadas da revisão externa, 10 de 10 casos no gabarito e `publish-gate` verde sobre o pacote (`evidence/SDD_IRPF_s2/GATE.log`).
- Suíte inteira: 5527 testes, 1351 das 1352 unidades verdes, com o código da rodada 2 (`evidence/SDD_IRPF_s2/SUITE.log`). A única vermelha é o `test_python_resolver.Limpeza`, que reprova só na sessão do agente, pela proteção contra apagar arquivos. Será repetida sobre a versão final antes da publicação.
- NBC e RTC: 62 comandos com o motor da main e com o novo, com a mesma saída, o mesmo código e os mesmos arquivos (`evidence/SDD_IRPF_s2/caracterizacao.txt`). O número da versão, que aparece só na tela de novidades, foi igualado dos dois lados.
- 24 sabotagens em 11 critérios, todas acusadas (`evidence/SDD_IRPF_s2/AT-nnn.sabotagem.log`). Os AT-002, AT-003 e AT-011 não têm sabotagem.
- Gabarito: 10 de 10 casos. Cada relatório veio de um revisor novo, num projeto isolado sem o gabarito, e a conferência de fronteira mostrou que ele só gravou o próprio relatório. No `sintetico-aluguel` houve um segundo revisor, com o mesmo veredito; ficou o relatório do primeiro.
- `prompt-drift-scan.sh` em cada arquivo novo da skill e no teste: nada achado.

### DEC-10 da F103: os 7 limites do motor e o trazer com ficha real

- Limites 1 a 5 e 7: nenhum caso na semente do IRPF (126 fontes, 58 fichas, 246 regras). O teste `test_at010_a_semente_nao_cai_nos_limites_do_motor` passa a conferir isso a cada mudança. O limite 6 foi corrigido no motor nesta fatia (`test_at010_retomada_*`).
- Trazer com dados reais, numa base instalada: as 58 fichas e as 39 regras com atos citados vieram uma a uma, com o `validate_kb.py` em 0 e o antes e o depois no log (`evidence/SDD_IRPF_s2/DEC-10.txt`).
- `SD-COSIT-9-2012` continua sem ficha, por decisão do Roberto de 2026-12-28, repetida em 2026-12-29. Ela só apoia `PREMIO-DESEMPENHO`, e o validador avisa.

### O que fica para depois

| Observação | Decisão |
|---|---|
| CPF colado a outro número por hífen ou ponto (`12-<CPF>`) não é reconhecido | limite conhecido, escrito no `manifest.json`; já era uma das formas recusadas no DESIGN |
| um revisor notou que a instrução não diz como preencher a linha Cobertura quando nada se aplica | candidata: os dois relatórios sem achado passaram na conferência |
| disparo automático no fim da `sdd-define` | fatia s3 |
| regras da declaração do exercício 2027 | fatia s4 |
| a `sdd-rtc-review` tem os mesmos dois defeitos de texto: o limite de revisores sem somar as repetições e o Status sem a etapa 10 | já existiam antes desta fatia; correção à parte |
| a `sdd-rtc-review` também aceita `—` como nome e motivo no `decidir`, e achado com número repetido | já existia; basta ligar `trilha_rigida` no `tema.json` dela, numa correção à parte; o mesmo vale para achado em relatório N.A. e para a gravação por link que sai do projeto |
| 13 das 58 fichas da base não são citadas por nenhuma regra. Se uma ficha nova assim entrar numa versão futura, o `novidades` não a mostra a quem já instalou | escolha da F93 s3 (AT-007 dela); não afeta quem instala agora |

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
| 1 | a saída dos testes trazia o CPF fictício, com dígito válido, e a varredura de sigilo reprovou a evidência | número trocado por um marcador nos registros | pequeno |
| 2 | as primeiras sabotagens saíram inconclusivas, pela falta de `sdd/kb/` na cópia | item 6 do drift | pequeno |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (o motor dos revisores, com os textos e os testes dele)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

A revisão externa do código está no ledger: rodada 1 em parte do diff, rodadas 2, 3 e 4 no diff inteiro, rodadas 5 e 6 no programa e nos testes.

---

## Acceptance Test Verification

O `Antes` roda os testes contra o motor da main. O AT-001 já estava verde nele: é o critério do que não pode mudar.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | A `sdd-nbc-review` e a `sdd-rtc-review` **shall continue to** passar os testes delas sem mudança nesses arquivos e dar a mesma saída em `instalar`, `funil`, `alarme`, `novidades` e `semente`, byte a byte, com o motor que filtra por qualquer campo do escopo; as 3 cópias do motor **shall** ser iguais à fonte | `evidence/SDD_IRPF_s2/AT-001.antes.log` | true | `evidence/SDD_IRPF_s2/AT-001.log` · `evidence/SDD_IRPF_s2/AT-001.sabotagem.log` |
| AT-002 | **When** `instalar` roda num projeto sem `sdd/kb/irpf-legislacao`, the system **shall** copiar a base inteira da semente (regras, fichas, catálogo, tabelas, casos e `alcance.json`), registrá-la no `_index.yaml`, deixar o `validate_kb.py` em 0 e não criar `sdd/kb/irpf-proprio`; **If** a base já existe, **then** **shall** mudar 0 arquivos de `sdd/kb/`. A semente **shall** ser igual à base mãe e não conter nada da `irpf-proprio` | `evidence/SDD_IRPF_s2/AT-002.antes.log` | true | `evidence/SDD_IRPF_s2/AT-002.log` |
| AT-003 | **While** `sdd/IRPF_ESCOPO.md` falta, ou não traz os anos-calendário (de AAAA até AAAA ou aberto), ao menos 1 residência de {residente, nao-residente, saida-definitiva} e ao menos 1 rendimento de {trabalho, aluguel, lucros-dividendos, aplicacoes, ganho-de-capital, exterior, rural, outros}, ou traz o ano final antes do inicial ou valor fora das listas, `funil` e `conferir` **shall** sair com o código de escopo ausente, sem listar regra | `evidence/SDD_IRPF_s2/AT-003.antes.log` | true | `evidence/SDD_IRPF_s2/AT-003.log` |
| AT-004 | **When** `funil` roda, the system **shall** listar só as regras cuja vigência cruza os anos-calendário (de 1º de janeiro do primeiro a 31 de dezembro do último) e cuja família vale para a residência e os rendimentos do escopo ou para todos; regra sem família e regra da `irpf-proprio` **shall** entrar com a marca do motivo, nunca sumir | `evidence/SDD_IRPF_s2/AT-004.antes.log` | true | `evidence/SDD_IRPF_s2/AT-004.log` · `evidence/SDD_IRPF_s2/AT-004.sabotagem.log` |
| AT-005 | **If** o DEFINE traz CPF com dígito verificador válido, com ou sem pontuação, **then** the system **shall** avisar antes do revisor, com a quantidade e a linha de cada um e o número mascarado, e a skill **shall** pedir a troca por dado fictício; se a pessoa mantiver, o relatório **shall** registrar quem decidiu, quando e o motivo. O CPF inteiro **shall** não aparecer na saída nem em arquivo gravado pela skill (fixture negativa) | `evidence/SDD_IRPF_s2/AT-005.antes.log` | true | `evidence/SDD_IRPF_s2/AT-005.log` · `evidence/SDD_IRPF_s2/AT-005a.sabotagem.log` · `evidence/SDD_IRPF_s2/AT-005b.sabotagem.log` · `evidence/SDD_IRPF_s2/AT-005c.sabotagem.log` |
| AT-006 | **If** o relatório traz tipo de achado que não sai do veredito, citação fora do funil, achado sem a data-base, regra `premissa` sem "Confira antes de aceitar", ou AT que cita regra com `conflito_com` sem as duas leituras, **then** `conferir` **shall** reprovar citando o achado; na regra cujo conflito é com decisão `provisoria`, a leitura **shall** dizer que ela ainda não é definitiva (fixtures negativas) | `evidence/SDD_IRPF_s2/AT-006.antes.log` | true | `evidence/SDD_IRPF_s2/AT-006.log` · `evidence/SDD_IRPF_s2/AT-006.sabotagem.log` |
| AT-007 | **If** o período do escopo passa do último ano-calendário que a base cobre por inteiro (2026) e o relatório não traz o aviso de que 2027 só tem o que já foi publicado e de que a declaração do exercício 2027 não está na base, **then** `conferir` **shall** reprovar; **If** a data-base tem mais de 60 dias, **then** **shall** exigir também o aviso de base velha | `evidence/SDD_IRPF_s2/AT-007.antes.log` | true | `evidence/SDD_IRPF_s2/AT-007.log` · `evidence/SDD_IRPF_s2/AT-007.sabotagem.log` |
| AT-008 | **If** o relatório diz que não se aplica e o DEFINE traz termo do alarme (os do imposto: IRPF, IRRF, imposto de renda, carnê-leão, tabela progressiva, ganho de capital; e os de quem costuma reter: folha de pagamento, holerite, contracheque, 13º salário, pró-labore, dividendos, distribuição de lucros, juros sobre capital próprio), **then** `conferir` **shall** reprovar citando os termos, salvo quando o motivo é "imposto da pessoa jurídica" e o DEFINE cita IRPJ ou CSLL e nenhum termo próprio da pessoa física; "Receita", "aluguel", "salário" e "dependente" sozinhos **shall** não disparar | `evidence/SDD_IRPF_s2/AT-008.antes.log` | true | `evidence/SDD_IRPF_s2/AT-008.log` · `evidence/SDD_IRPF_s2/AT-008.sabotagem.log` |
| AT-009 | **When** o aluno escolhe uma leitura num conflito, com motivo, the system **shall** gravá-la em `sdd/kb/irpf-proprio` com quem, quando, a regra, a data-base e o sha256 dela, e reusá-la nas revisões seguintes; **If** a regra mudou, **then** a escolha **shall** vencer e o conflito **shall** voltar; **If** falta motivo, **then** nada **shall** ser gravado | `evidence/SDD_IRPF_s2/AT-009.antes.log` | true | `evidence/SDD_IRPF_s2/AT-009.log` |
| AT-010 | **When** a base mãe traz item novo ou mudado, `novidades` **shall** listar regra, família, tabela e ficha, uma por uma, e `decidir` **shall** aceitar trazer, recusar (com motivo) ou adiar um item por vez, sem mudar a `irpf-proprio` | `evidence/SDD_IRPF_s2/AT-010.antes.log` | true | `evidence/SDD_IRPF_s2/AT-010.log` · `evidence/SDD_IRPF_s2/AT-010.sabotagem.log` |
| AT-011 | **When** `gabarito` roda, the system **shall** aprovar os 10 casos de `sdd/anexos/F103/gabarito-s2.md`, com o erro plantado de cada um achado, o de injeção igual ao original e os 2 sem regra de IRPF sem achado; **If** o anexo não traz quem conferiu, ou um caso difere dele, **then** o teste **shall** reprovar | `evidence/SDD_IRPF_s2/AT-011.antes.log` | true | `evidence/SDD_IRPF_s2/AT-011.log` |
| AT-012 | **If** o revisor de IA cria, altera ou apaga arquivo além do relatório, **then** `fronteira` **shall** listar cada um, a revisão **shall** ser descartada e nada **shall** ser apagado; o procedimento **shall** trazer o teto de 1 revisor, mais 1 se a conferência reprovar. **Where** a skill é copiada sozinha para um projeto sem `sdd/bin/`, todos os comandos **shall** rodar | `evidence/SDD_IRPF_s2/AT-012.antes.log` | true | `evidence/SDD_IRPF_s2/AT-012.log` · `evidence/SDD_IRPF_s2/AT-012a.sabotagem.log` · `evidence/SDD_IRPF_s2/AT-012b.sabotagem.log` |
| AT-013 | **If** uma decisão sobre achado, conflito ou novidade chega sem quem ou sem quando (UTC), uma recusa, um adiamento de achado ou a troca de uma decisão já gravada chega sem motivo, ou um só pedido traz mais de um item, ou o texto traz quebra de linha, barra vertical, caractere de controle ou mais de 200 caracteres, **then** the system **shall** recusar, dizer o que falta e mudar 0 arquivos; na troca com motivo, a decisão anterior **shall** continuar legível, com quem, quando e motivo; **if** resta achado sem decisão, **then** `conferir`, na fase final, **shall** reprovar citando o achado (fixture negativa; governança G04) | `evidence/SDD_IRPF_s2/AT-013.antes.log` | true | `evidence/SDD_IRPF_s2/AT-013.log` · `evidence/SDD_IRPF_s2/AT-013a.sabotagem.log` · `evidence/SDD_IRPF_s2/AT-013b.sabotagem.log` |
| AT-014 | **If** o DEFINE revisado traz CPF válido e falta o registro de quem o manteve, quando (UTC) e por quê, ou **if** o relatório traz um CPF válido inteiro, com ou sem pontuação, **then** `conferir` **shall** reprovar, citando a linha e só o número mascarado; a revisão descartada ou refeita **shall** não apagar esse registro (fixture negativa; governança G05) | `evidence/SDD_IRPF_s2/AT-014.antes.log` | true | `evidence/SDD_IRPF_s2/AT-014.log` · `evidence/SDD_IRPF_s2/AT-014a.sabotagem.log` · `evidence/SDD_IRPF_s2/AT-014b.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SDD_IRPF_s2/GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

- [x] Os 44 itens do manifest concluídos
- [x] Verify Gate verde
- [x] Todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Revisão externa do código, rodada 1: 5 achados, 4 aplicados e 1 rebatido (`reviews/LEDGER_REVISAO_SDD_IRPF_s2.md`)
- [x] Revisão externa do diff inteiro, rodada 2: 8 linhas no ledger, que são 4 problemas; 3 aplicados e 1 rebatido
- [x] Revisão externa do diff inteiro, rodada 3: 8 achados, 6 aplicados e 2 rebatidos
- [x] Revisão externa do diff inteiro, rodada 4: 5 linhas no ledger, que são 4 problemas; 3 aplicados e 1 rebatido
- [x] Revisão externa do programa e dos testes, rodada 5: 1 achado, aplicado
- [x] Revisão externa do programa e dos testes, rodada 6: nenhum achado do revisor; 3 do auditor, rebatidos com execução

---

## Next Step

Revisão externa do programa e dos testes e, depois, `sdd-release`: publicar a `sdd-irpf-review` 1.0.0, com a `sdd-nbc-review` e a `sdd-rtc-review` 1.4.1.
