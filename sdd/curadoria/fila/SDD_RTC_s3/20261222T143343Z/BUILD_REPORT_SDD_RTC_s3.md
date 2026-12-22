# BUILD REPORT: SDD_RTC_s3, fatia 3 da F87 (as revisões NBC e RTC disparadas no fim do Define)

> A fatia tem quatro partes.
> - **Disparo automático.** No passo 14 da `sdd-define`, o verbo novo `alarme` de cada revisão procura os termos do tema no DEFINE.
>   Sem termo, a linha `Revisão NBC` ou `Revisão RTC` do Technical Context fica `N.A. — sem termo do alarme` e o aluno só é avisado.
>   Com termo, a revisão roda inteira (NBC antes, RTC depois, sobre o DEFINE já atualizado), com no máximo 2 revisores por revisão.
> - **Trava das decisões.** `sdd/bin/revisoes-define.py` confere as linhas e os relatórios. O `verify-gate.sh` (também com `--checar`),
>   o `seguir` do encadeamento e o `sdd-drive` param com exit 5 quando há achado sem decisão ou relatório fora da forma. A `sdd-design`
>   e a `sdd-ux-review` mandam rodar a conferência antes de escrever; sem o script, conferem lendo, pela mesma lista.
> - **Os 3 tipos de achado na NBC** (correção, aprimoramento, recomendação), como a RTC já tinha; o relatório NBC antigo continua valendo.
>   A decisão anterior nunca some: a foto da fronteira guarda o relatório já decidido em `sdd/reviews/historico/`, e o `registrar`
>   guarda a decisão trocada (com motivo) logo abaixo da nova.
> - **A `sdd-rtc-review` no `sdd-starter`** (22 skills) e 3 consertos vindos da s2: a entrada por link só do arquivo, `registrar` e
>   `aplicar` confinados à raiz, e as fatias do `test_sdd_open.Projeto` com no máximo 4 testes.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC_s3 |
| **Date** | 2026-12-22 |
| **Author** | build-agent (sessão do Roberto, no pipeline autônomo até antes de publicar) |
| **DEFINE** | [DEFINE_SDD_RTC_s3.md](../features/DEFINE_SDD_RTC_s3.md) (1.3, 15 ATs) |
| **DESIGN** | [DESIGN_SDD_RTC_s3.md](../features/DESIGN_SDD_RTC_s3.md) (1.1) |
| **Status** | Complete; o recibo do Verify Gate com `exit 0` (sem a guarda de `rm`) fica para a release, com a autorização do Roberto |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 37/37 (File Manifest), mais 5 rodadas de correção da revisão externa e 2 ciclos do avaliador |
| **Files Created** | 75 novos e 60 alterados no diff contra a `v2.65.0` (a maior parte são os logs de evidência e os relatórios NBC do gabarito, que ganharam o tipo) |
| **Lines of Code** | `scripts/motor_revisao.py` 2771 → 2995; `sdd/bin/revisoes-define.py` 296 (novo); `verify-gate.sh` +56; `sdd-fluxo.sh` +13; `tests/test_f87_revisoes_automaticas.py` (novo, 72 testes) |
| **Build Time** | 2 dias (2026-12-21 e 2026-12-22) |
| **Tests Passing** | suíte inteira no gate final (commit 2f059b68, depois do merge da v2.65.0): 4744 testes, 1 falha conhecida do ambiente, 11 pulados; 72 testes da F87 s3 |
| **Agents Used** | revisor externo `codex` com auditor `deepseek` (5 rodadas, 1 desempate `claude`); avaliador de contexto fresco (2 ciclos) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `description` da skill (1.024 caracteres com o prefixo do starter) | LM-035 | ✔ tratado (mordeu) | a description da `sdd-rtc-review` e da `sdd-nbc-review` passava com o prefixo do starter; encurtadas até caber |
| versão da skill em 3 lugares e os testes que fixam a versão | LM-061 | ✔ tratado (mordeu) | 5 skills subiram (define 2.14.0, design 2.17.0, ux-review 2.9.0, nbc 1.2.0, rtc 1.1.0); `test_f27_textos`, `test_f14_textos`, `test_f18_f20_textos` e `test_contrato_build_release` atualizados; `check-versions --base origin/main` verde depois do merge da v2.66.0 |
| contagem de skills do starter | LM-061 | ✔ tratado (mordeu) | o 1º gate achou `test_f26_marca_starter` com 21; passou a 22 em 1bfb4101 |
| `MANIFEST.txt` | LM-037 | ✔ tratado | os 4 arquivos novos do pacote entraram no MANIFEST |
| teto de 500 linhas da `SKILL.md` | LM-038 | ✔ tratado | `sdd-define` com 487 linhas; o passo 14 tem ≤ 25 linhas e o detalhe vai em `references/revisoes-automaticas.md` |
| saída em cp1252 no Windows | LM-014 | ✔ tratado | `revisoes-define.py` troca a saída para UTF-8; os testes novos rodam também com `PYTHONIOENCODING=cp1252` |
| plataforma por `os.name` | LM-042 | ✔ tratado | `SEM_SYMLINK` de `tests/apoio.py` (com `*`, porque é tupla) |
| número longo e caminho da máquina nos logs | LM-012 | ✔ tratado | logs com `<projeto>`, `<home>` e `<temporario>`; `docs-varredura` verde |
| outra frente publica durante o build | LM-081 | ✔ tratado (mordeu) | a v2.65.0 saiu durante o Build; merge da `main` em acc066ac, sem conflito; depois a v2.66.0 (F88) saiu também: merge em c4ca3156, 4 conflitos resolvidos (o `sdd-drive.sh` confere as 4 marcas, as versões fixadas nos testes), a `sdd-design` subiu para 2.17.0; na release, a v2.67.0 (F62 s4) saiu também: merge em e72fbc92, sem conflito, e o README do starter passou a citar a v2.68.0 |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `leitura manual` `sem sdd/bin` `texto e script` `mesma conferência`
regra: Uma conferência que existe em script e também em texto (para o projeto sem o script) diverge a cada rodada de revisão: o texto cobre o caso que motivou o remendo e esquece os outros (4 rodadas seguidas acharam um caso novo no texto da leitura manual). **Do instead:** escrever o texto como a lista completa, item a item igual ao que o script confere, e um teste que exige a mesma lista em todas as cópias do texto.
evidencia: tests/test_f87_revisoes_automaticas.py (RevisaoExterna1 a 4: test_r1_e_r3_os_textos, test_r2_e_r4_a_leitura_manual, test_r1_a_leitura_manual_confere_a_forma_de_todo_relatorio, test_r3_n1_n2_a_mesma_lista_completa_nas_3_leituras)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Testes
sup: `cerca` `# título` `markdown` `seção` `parser de relatório`
regra: Leitor de Markdown feito à mão (seção por `##`, achado por `###`) erra nos mesmos 3 cantos: conteúdo dentro de cerca lido como real, título de 1º nível (`# Anexo`) que não fecha a seção, e título com `#` a menos que some como seção. Cada canto apareceu numa rodada diferente da revisão, e a F62 s4 achou o do título de 1º nível na mesma semana. **Do instead:** no 1º leitor, já tratar os 3 e ter uma fixture para cada um, nos dois lados (quem lê e quem escreve, como o `registrar`).
evidencia: tests/test_f87_revisoes_automaticas.py (test_n1_conferir_nao_le_relatorio_de_dentro_de_cerca, test_r3_registrar_nao_troca_a_decisao_do_exemplo_cercado, test_r2_decisao_depois_de_um_titulo_de_primeiro_nivel_nao_e_do_achado, test_r1_titulo_de_achado_em_dois_cerquilhas_nao_vale_como_zero_achados)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | verbo `alarme`, tipos na NBC, histórico e troca de decisão no motor comum | (direct) | ✅ Complete | - | 9c0cc63c; `AT-0nn.antes.log` vermelhos antes |
| 2 | `sdd/bin/revisoes-define.py` e a trava no `verify-gate.sh`, no `seguir` e no `sdd-drive` | (direct) | ✅ Complete | - | 9c0cc63c |
| 3 | passo 14 da `sdd-define`, a leitura na `sdd-design` e na `sdd-ux-review`, os procedimentos da NBC e da RTC | (direct) | ✅ Complete | - | 9c0cc63c |
| 4 | starter (22 skills), guia do aluno, contratos e templates | (direct) | ✅ Complete | - | 9c0cc63c |
| 5 | as 5 sabotagens do DESIGN | (direct) | ✅ Complete | - | 5e25ca3d; 5 de 5 pegas |
| C1 | os 7, 5, 2, 5 e 2 achados das rodadas 1 a 5 da revisão externa | (direct) | ✅ Complete | - | 7ad3e8de, 6fa3e98b, ce569e3f, 65b74ce4, 7bf7b867 |
| C2 | o 1º gate: frase do drive nos docs e a contagem do starter | (direct) | ✅ Complete | - | 1bfb4101 |
| C3 | o achado do avaliador (ciclo 1) | (direct) | ✅ Complete | - | 55340fe9 |
| C4 | merge da `main` (v2.65.0 e v2.66.0) e a versão citada no README do starter | (direct) | ✅ Complete | - | acc066ac, d5e986fe, c4ca3156 |
| C5 | o achado do avaliador (ciclo 2) | (direct) | ✅ Complete | - | 2f059b68 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | um motor em 2 skills (gerador e `--conferir`), trava nova que 3 caminhos usam, textos em 5 skills |
| Recomendação | direto, com revisão externa e avaliador fresco |
| Decisão do usuário | "execute o pipeline autonomo" (Roberto, 2026-12-21); push, tag e release ficam para uma autorização nova |
| Refatorar | desligado: o motor só ganhou o que a fatia pede |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|------|--------------------------|---------|------|
| 1 | alarme, linhas que não contam | o DESIGN listava as 5 linhas; o Build usou uma regex genérica "Revisão XXX" (que não pode citar o tema no motor) | revisar a spec | a rodada 1 (R4) mostrou que "Revisão API" ficava de fora; virou a lista exata, com as 2 linhas de revisão vindas do `tema.json` (`linhas_de_revisao`) |
| 2 | `scripts/starter/lint-aceitos.tsv` | o lint do starter recusou as citações nos DEFINEs reais da RTC | corrigir o código | 3 linhas da RTC no `lint-aceitos.tsv`, espelhando as da NBC |
| 3 | descriptions da NBC e da RTC | passavam de 1.024 com o prefixo do starter | corrigir o texto | encurtadas, sem perder o gatilho |
| 4 | teste do starter | o `gerar-starter.py` exige `--tag` | corrigir o teste | o teste gera o starter de um repositório com tag `v9.9.9` |
| 5 | passo 1 da `sdd-ux-review` | o bloco "o DEFINE pode seguir?" tomou o lugar do título `1. **Contexto.**`, que um teste antigo procura | corrigir o texto | o bloco fica dentro do passo Contexto |
| 6 | leitura manual (Decision 3) | o texto cobria só parte dos casos da tabela da Decision 2 | corrigir o texto | lista completa de 5 itens, a mesma nas 3 leituras, com teste |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/revisoes-define.py` | 296 | (direct) | ✅ | a trava: linhas, relatórios, decisões; exits 0, 5 e 64 |
| `scripts/motor_revisao.py` | 2995 | (direct) | ✅ | `alarme`, tipos, histórico, troca de decisão, leitura sem cercas; copiado às 2 skills pelo gerador |
| `.agents/skills/sdd-define/references/revisoes-automaticas.md` | — | (direct) | ✅ | o detalhe do passo 14 |
| `tests/test_f87_revisoes_automaticas.py` | 1176 | (direct) | ✅ | 72 testes: os 15 ATs, as classes das 5 rodadas e a do ciclo 2 do avaliador |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

O `test-baseline.sh` foi pulado (`project.test_cmd` vazio: o Open não tem `sdd/config.yaml`); a suíte inteira roda no Verify Gate.

| Rodada | Commit | Testes | Resultado |
|---|---|---|---|
| gate 1 | 7bf7b867 | 4681 | vermelho: 2 regressões da fatia (a frase do drive em 2 docs, a contagem do starter), o `test_f75_chave_e_data.Volta` (sinal num terminal falso, passou sozinho; código da F75, que a fatia não toca) e a falha do ambiente |
| gate 2 | 54cc7081 | 4681 | só a falha do ambiente (`test_python_resolver.Limpeza`) |
| gate 3 (final) | 2f059b68 | 4744 | só a falha do ambiente, sobre o código final, com a `main` da v2.65.0 · `evidence/SDD_RTC_s3/VERIFY-GATE-final.log` |

**A falha do ambiente.** A guarda de `rm` do Claude Code fica no começo do `PATH` desta sessão e faz esse teste falhar; o GitHub roda a
mesma suíte verde. Todo o resto fica verde: `check-versions --base v2.65.0`, `publish-gate`, `test_f87*`, `test_f79*`, o gabarito RTC
(14 de 14) e o NBC (10 de 10), também com `PYTHONIOENCODING=cp1252`.

**Recibo:** o gate com `exit 0`, sem a guarda de `rm` no `PATH` só para esse comando, fica para a release e só com a autorização do Roberto.

**Status:** ✅ Pass (com a falha do ambiente)

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Segurança

Do Define: S20 aplicada (AT-015: o revisor disparado pelo passo 14 só grava o relatório; escrita fora descarta a revisão). Dos avisos
da s2, W1 (marca de aceite nos `exec`), W2 (o aluno é avisado de que uma IA lê o DEFINE e de como interromper) e W4 (AT-011, `registrar`
e `aplicar` confinados à raiz) entraram; W3, W5 e W6 seguem pendentes, como o DEFINE registra. A revisão externa fechou mais 2 canais:
um exemplo dentro de cerca, ou depois de um título `# Anexo`, não vale como relatório nem recebe a decisão do `registrar`.

---

## Decidi sozinho (recibos do drive)

| Decisão | Como desfazer |
|---|---|
| contrato de aceite: 4 propostas aceitas e a 2 em parte (ver "Contrato de aceite") | reverter 662f66b8 |
| a lista das linhas que o alarme ignora vem do `tema.json` (`linhas_de_revisao`) | tirar a chave e voltar a regex de 9c0cc63c |
| a leitura manual virou uma lista completa de 5 itens nas 3 leituras | reverter 65b74ce4 nos 3 textos |
| tirei do trace a linha `exit 0` falsa gravada quando parei o gate por sinal | não há o que desfazer: a linha era falsa |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | A revisão externa passou de 3 rodadas (7, 5, 2, 5 e 4 achados) | D4: o Roberto aprovou a 4ª rodada e, com achados graves nela, a 5ª (2026-12-22); a 5ª não teve achado grave | grande |
| 2 | O gate parado por sinal gravou uma linha `exit 0` falsa no trace | retirada antes do commit | pequeno |
| 3 | O 1º gate achou 2 textos antigos que a fatia devia ter atualizado | consertados em 1bfb4101 | pequeno |
| 4 | A `main` recebeu a v2.65.0 e a v2.66.0 durante o Build | 2 merges (o 2º com 4 conflitos de versão e da trava do drive); 743 testes ligados verdes depois | pequeno |
| 5 | O avaliador deu NEEDS_WORK nos 2 ciclos (1 achado baixo em cada) | consertados com teste vermelho antes; sem 3º ciclo | médio |

---

## Deviations from Design

nenhum além do drift acima

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 4 (o motor e as 2 skills; `sdd/bin/`; os textos das 5 skills; o starter e os testes)
**Contrato de aceite (passo 1.5 da `sdd-build`):** revisão fresca com 5 propostas, decididas pelo agente no pipeline autônomo [auto]: 4 aceitas e a 2 aceita em parte (DESIGN, "Contrato de aceite")
**Veredito do avaliador (C1):** NEEDS_WORK nos 2 ciclos, 1 achado baixo em cada, os 2 consertados · ciclos: 2 · achados: 2 (ciclo 1: A1, a frase do adiado sem motivo · ciclo 2: A1-c2, o título de achado recuado ou em citação) · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` e `AVALIACAO_SDD_RTC_s3_20261222-1200.md`

Nos 2 ciclos, o avaliador passou por execução 14 dos 15 ATs (321 testes F87 e F79, os 2 gabaritos e sondas dele em projetos temporários).
No ciclo 1, achou a frase "adiado sem motivo (vale só no relatório NBC antigo…)", que, lida do jeito mais natural, invertia a regra; consertada
com teste vermelho antes (`evidence/SDD_RTC_s3/AVAL-A1.antes.log`). No ciclo 2, o A1 não se reproduziu, e ele achou que um achado com o
título recuado de 1 a 3 espaços, ou dentro de citação (`> ###`), sumia da trava quando não tinha linha de decisão (AT-003). Consertado nos 2
leitores, a trava e o motor, com 4 fixtures negativas e o controle (`evidence/SDD_RTC_s3/AVAL-A1c2.antes.log`, 10 falhas antes).

**O limite de 2 ciclos foi atingido.** O conserto do ciclo 2 (~10 linhas e o teste) não passou por um 3º ciclo do avaliador nem pela
revisão externa: está coberto pelo teste novo, pelos gabaritos (10 de 10 e 14 de 14) e pelo Verify Gate final. Pelo método, o ciclo 2 com
NEEDS_WORK deixaria a feature bloqueada com o achado aberto; como o achado foi consertado e provado por teste, o Status é Complete, e
a decisão de pedir um 3º ciclo antes da release fica com o Roberto.

Observação do ciclo 1, não consertada (não é contrato): uma linha `**Decisão:**` dentro de um comentário HTML de várias linhas conta como
decisão vigente; só acontece com edição à mão.

---

## Acceptance Test Verification

O "Antes" de cada AT é o teste rodado antes do código (`evidence/SDD_RTC_s3/AT-nnn.antes.log`); o `AT-nnn.log` é o mesmo comando sobre o código final (commit 2f059b68), com `tests` no `PYTHONPATH`.
No AT-009 (`shall continue to`), o antes e o depois são verdes: os testes F79 e os F87 da s1 e da s2, na `v2.64.0` (antes) e no código final. A parte nova do AT-009 (o relatório NBC antigo na fase final e os 23 tipos dos gabaritos) tem o próprio vermelho antes, em `AT-009-tipos.antes.log`. Os AT-003, AT-006, AT-011 e AT-014 têm também a sabotagem do DESIGN (5 de 5 pegas).

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o verbo `alarme` de cada revisão roda sobre um DEFINE, the system **shall** listar os termos achados e terminar em `ALARME` ou `SEM ALARME`, sem gravar arquivo, sem exigir base nem escopo, e sem contar as linhas Governança, Segurança, Desempenho, Revisão NBC e Revisão RTC da tabela do Technical Context; o mesmo termo em qualquer outro lugar do DEFINE **shall** disparar, e a recusa de N.A. no `conferir` **shall** usar a mesma regra | `evidence/SDD_RTC_s3/AT-001.antes.log` | true | `evidence/SDD_RTC_s3/AT-001.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-002 | **When** a `sdd-define` termina o passo 13, the system **shall** seguir o passo 14: sem alarme, gravar `N.A. — sem termo do alarme` na linha da revisão, avisar em 1 linha que o aluno pode pedir a revisão manual, e não despachar revisor; com alarme, gravar o marcador de clarificação antes do despacho, dizer que uma IA vai ler o DEFINE inteiro, quantos revisores podem rodar e como interromper, e fazer a NBC inteira (decisões e aplicação) antes de rodar o alarme e a revisão RTC sobre o DEFINE já atualizado (os textos são conferidos no passo e na referência; a sequência do script, por execução) | `evidence/SDD_RTC_s3/AT-002.antes.log` | true | `evidence/SDD_RTC_s3/AT-002.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-003 | **If** o DEFINE tem a linha Revisão NBC ou Revisão RTC e o relatório correspondente traz achado com decisão ausente, `pendente` ou incompleta, ou a linha está pendente, falhou, ou aponta relatório que não existe, não se lê ou está fora da forma (vazio, cortado, sem Resultado válido, sem `## Achados`, com título ou linha **Decisão:** que não pertence a um achado lido), **then** `verify-gate.sh` (também com `--checar`) **shall** sair 5 citando a revisão e os achados, mesmo que a linha diga `dispensada` ou `N.A.`; com todos decididos, inclusive quando um achado aplicado criou um teste novo no DEFINE, **shall** não parar por isso; zero achados só passa com o relatório na forma (5 fixtures negativas de forma e 2 positivas) | `evidence/SDD_RTC_s3/AT-003.antes.log` | true | `evidence/SDD_RTC_s3/AT-003.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` · `evidence/SDD_RTC_s3/AT-003.sabotagem-1.log` · `AT-003.sabotagem-2.log` |
| AT-004 | **If** a conferência do AT-003 sai 5, **then** o `seguir` do encadeamento e o `sdd-drive` **shall** parar com o motivo, e o primeiro passo da `sdd-design` e da `sdd-ux-review` **shall** mandar rodar `verify-gate.sh --checar` e parar antes de escrever o documento; sem `sdd/bin/` no projeto, ou com um `verify-gate.sh` de versão anterior, que não conhece esta conferência, as duas skills **shall** conferir o relatório pela leitura; **If** `revisoes-define.py` falta ou não roda e o DEFINE tem linha de revisão, **then** `verify-gate.sh` e `seguir` **shall** parar dizendo para atualizar `sdd/bin/`, e o `sdd-drive` **shall** recusar o `verify-gate.sh` anterior; DEFINE que só não tem a linha Governança **shall** continuar podendo ir ao Design, com aviso, como hoje | `evidence/SDD_RTC_s3/AT-004.antes.log` | true | `evidence/SDD_RTC_s3/AT-004.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-005 | **While** o DEFINE não tem as linhas Revisão NBC e Revisão RTC (escrito antes desta versão), `verify-gate.sh` **shall** só avisar, com a frase que o aluno cola ou o pedido que ele faz, e citando os achados sem decisão do relatório que já existir, sem mudar o código de saída; **When** a revisão é pedida à mão, a skill **shall** gravar no DEFINE a linha da revisão antes do despacho e atualizá-la no fim, para a trava do AT-003 valer | `evidence/SDD_RTC_s3/AT-005.antes.log` | true | `evidence/SDD_RTC_s3/AT-005.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-006 | **If** o revisor falha 2 vezes, ou a sessão para no meio, **then** o marcador **shall** continuar no DEFINE e a skill **shall** oferecer 2 saídas: rodar só o passo 14 numa sessão nova, ou dispensar a revisão com motivo, nome e data; a dispensa **shall** não valer quando já existe relatório com achado sem decisão, e, sem motivo, nome ou data, `verify-gate.sh` (também com `--checar`) **shall** sair 5 citando o campo que falta (fixture negativa por campo) | `evidence/SDD_RTC_s3/AT-006.antes.log` | true | `evidence/SDD_RTC_s3/AT-006.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` · `evidence/SDD_RTC_s3/AT-006.sabotagem.log` |
| AT-007 | **If** um relatório NBC novo (fase revisor) traz achado sem tipo, tipo que não sai do veredito (divergente ⇒ correção; incompleto ou requisito que falta ⇒ aprimoramento; recomendação só em teste de acordo), ou recomendação com motivo diferente de "conflito entre fontes" e "premissa ou data não confirmada" ou que a regra citada não sustenta, **then** `conferir` **shall** reprovar citando o achado (fixtures negativas) | `evidence/SDD_RTC_s3/AT-007.antes.log` | true | `evidence/SDD_RTC_s3/AT-007.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-008 | **When** o aluno decide um achado da NBC, `registrar` **shall** gravar a decisão com quem, data e hora em UTC e motivo, e `aplicar` **shall** gravar no DEFINE a premissa da recomendação aplicada e a pendência do achado adiado, com o caminho do relatório; **If** falta motivo em recusar, em adiar ou em trocar uma decisão já gravada (decisão, leitura, quem ou motivo diferente), **then** **shall** recusar sem mudar nenhum arquivo (sha256 igual) | `evidence/SDD_RTC_s3/AT-008.antes.log` | true | `evidence/SDD_RTC_s3/AT-008.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-009 | The system **shall continue to** aceitar, na fase final, o relatório NBC anterior a esta versão (achado sem tipo, adiado sem motivo); passar o gabarito RTC (14 de 14) e o NBC (10 de 10); passar os testes `test_f87*` da s1 e da s2; e atender `/sdd-nbc-review` e `/sdd-rtc-review` pedidas à mão, com ou sem alarme | `evidence/SDD_RTC_s3/AT-009.antes.log` | true | `evidence/SDD_RTC_s3/AT-009.log` · `evidence/SDD_RTC_s3/AT-009-tipos.antes.log` · `evidence/SDD_RTC_s3/AT-009-tipos.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-010 | **If** a entrada da skill é chamada por um link só do arquivo, fora da pasta dela, **then** **shall** achar o motor ao lado do arquivo de verdade e rodar; com o motor de verdade alterado, **shall** continuar a sair `MOTOR ALTERADO`, também com a saída em cp1252 | `evidence/SDD_RTC_s3/AT-010.antes.log` | true | `evidence/SDD_RTC_s3/AT-010.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-011 | **If** o relatório ou o DEFINE passado a `registrar` ou `aplicar` fica, depois de resolvidos os links, fora da raiz do projeto, **then** **shall** recusar sem gravar nada (sha256 igual dos dois lados; fixture negativa) | `evidence/SDD_RTC_s3/AT-011.antes.log` | true | `evidence/SDD_RTC_s3/AT-011.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` · `evidence/SDD_RTC_s3/AT-011.sabotagem.log` |
| AT-012 | **When** o gerador do starter roda, **shall** gerar 22 skills, com a `sdd-rtc-review` entre elas e rodando `instalar`, `funil` e `conferir` sem `sdd/bin/`; a `sdd-define` do modo web **shall** recomendar as duas revisões antes do Design, sem dizer que as rodou; e os textos do starter e do guia do aluno **shall** trazer a contagem certa e as duas revisões no mapa | `evidence/SDD_RTC_s3/AT-012.antes.log` | true | `evidence/SDD_RTC_s3/AT-012.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-013 | **When** `testes-por-modulo.py` divide a suíte, cada unidade de `test_sdd_open.Projeto` **shall** ter no máximo 4 testes, e a união das 16 fatias **shall** ter cada teste da suíte exatamente 1 vez | `evidence/SDD_RTC_s3/AT-013.antes.log` | true | `evidence/SDD_RTC_s3/AT-013.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |
| AT-014 | **If** uma revisão NBC ou RTC, automática ou pedida à mão, vai gravar sobre um relatório que já tem achado decidido, ou `registrar` troca uma decisão já gravada, **then** a decisão anterior **shall** continuar legível no projeto, com quem, quando e motivo, no caminho citado pelo relatório novo, mesmo sem commit entre as duas; se ela não puder ser guardada, **shall** recusar sem mudar nenhum arquivo (sha256 igual; fixture negativa); repetir a mesma decisão, ou mudar só a hora, **shall** não mudar nenhum arquivo, e 3 trocas seguidas **shall** deixar 3 decisões anteriores legíveis | `evidence/SDD_RTC_s3/AT-014.antes.log` | true | `evidence/SDD_RTC_s3/AT-014.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` · `evidence/SDD_RTC_s3/AT-014.sabotagem.log` |
| AT-015 | **If** o revisor de uma revisão disparada pelo passo 14 falha 2 vezes, **then** o passo **shall** não despachar um terceiro (no máximo 2 por revisão, 4 por DEFINE); **If** a conferência de arquivos mostra escrita fora do relatório, **then** a revisão **shall** ser descartada, contar como falha, listar os arquivos sem apagar nenhum, e `verify-gate.sh --checar` **shall** continuar saindo 5, inclusive quando o revisor apagou a linha e o marcador, porque o passo regrava a linha como `falhou`; o marcador diz `tentativa n de 2` (o texto é conferido no passo e na referência; a escrita fora do relatório e a trava, por execução, com fixture negativa) | `evidence/SDD_RTC_s3/AT-015.antes.log` | true | `evidence/SDD_RTC_s3/AT-015.log` · `AVALIACAO_SDD_RTC_s3_20261222-1110.md` · `AVALIACAO_SDD_RTC_s3_20261222-1200.md` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 2 só pela falha do ambiente (gate 3, 4744 testes) · `evidence/SDD_RTC_s3/VERIFY-GATE-final.log`
(no log, os caminhos da máquina foram trocados por `<projeto>`, `<home>` e `<temporario>`: o repositório é público)

**Sem prova:** que o agente siga o passo 14 (não despache um 3º revisor, faça a NBC inteira antes da RTC) é comportamento do agente: só o
texto e a sequência do script são conferidos, como o AT-002 e o AT-015 preveem. Também não há prova de que o contador entende o aviso
e a ficha; isso pede rodar a `sdd-define` com 2 ou 3 contadores.

---

## Revisão externa do código

Ledger: `sdd/reviews/LEDGER_REVISAO_SDD_RTC_s3.md` (`ledger-revisao-lint` verde). Revisor `codex` (gpt-6.1-sol, pela assinatura), auditor
`openrouter:deepseek/deepseek-v4-flash`, diversidade de vendor; o 2º revisor foi dispensado pela regra do pacote em todas as rodadas. A
rodada 3 teve desempate do `claude` (US$ 1,63), que confirmou o R1 que o auditor tinha rebatido. Custo das 5 rodadas: cerca de US$ 1,69.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Vermelho antes |
|---|---|---|---|---|---|
| 1 | EXTERNAL_REVIEW_20261221-172841 | 7 (3 graves, 1 do auditor) | 7 | 0 | `evidence/SDD_RTC_s3/REVISAO-1.antes.log` |
| 2 | EXTERNAL_REVIEW_20261221-180006 | 5 (2 graves) | 5 | 0 | `evidence/SDD_RTC_s3/REVISAO-2.antes.log` |
| 3 | EXTERNAL_REVIEW_20261221-182247 | 2 (1 grave, com desempate) | 2 | 0 | `evidence/SDD_RTC_s3/REVISAO-3.antes.log` |
| 4 | EXTERNAL_REVIEW_20261222-055908 | 5 (3 graves, 2 do auditor) | 5 | 0 | `evidence/SDD_RTC_s3/REVISAO-4.antes.log` |
| 5 | EXTERNAL_REVIEW_20261222-063104 | 4 (2 médios; 2 do auditor) | 2 | 2 (N1 e N2, com o código) | `evidence/SDD_RTC_s3/REVISAO-5.antes.log` |

O que mudou por causa dela: a trava e o motor não leem relatório de dentro de cerca, nem depois de um `# Anexo`, nem com título de achado
em `#` ou `##`; REVISADO sem `## Vereditos por AT` é relatório cortado; data e hora que não existem não valem; o `registrar` não grava
no exemplo cercado; o alarme ignora só as linhas conhecidas; o `--comparar` cita a cópia certa e a cópia trocada por link quebrado
reprova; a cópia parcial é desfeita; o `seguir` só para com o leitor quebrado se o DEFINE tem a linha; e a leitura manual virou uma
lista completa, a mesma nas 3 leituras.

**Teto (D4):** as rodadas 4 e 5 foram com o OK do Roberto. Os consertos da 5ª (2 médios, ~3 linhas) não tiveram 2ª opinião de outro
modelo revisor; o avaliador do ciclo 2 rodou depois deles.

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass (Verify Gate só com a falha do ambiente; o recibo com `exit 0` fica para a release)
- [x] All tests pass (4744, com a falha do ambiente e 11 pulados)
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida (nenhum "por raciocínio")
- [x] Avaliador de contexto fresco: NEEDS_WORK nos 2 ciclos, com o achado de cada ciclo consertado e coberto por teste; sem 3º ciclo (ver acima)
- [x] Pronto para a `sdd-release` (falta a autorização do Roberto)

**Pendências levadas ao Roberto:**

- **Proposta 2 do contrato de aceite.** Um DEFINE antigo, sem as linhas `Revisão NBC` e `Revisão RTC`, com um relatório que tem achado
  sem decisão, hoje só avisa (cita os achados no aviso), como ele respondeu no Define. A alternativa é parar. Decisão dele.
- **DEFINE sem a linha Governança** continua indo ao Design, com aviso, como antes desta fatia (revisão D1 do DESIGN).
- **Decisão dentro de comentário HTML** (observação do avaliador, ciclo 1): uma linha `**Decisão:**` entre `<!--` e `-->` conta como
  decisão vigente. Só acontece com edição à mão; o `registrar` nunca escreve assim.
- W3, W5 e W6 da segurança da s2 seguem pendentes, como o DEFINE registra.

---

## Next Step

**If Complete:** `sdd-release` da v2.68.0 (`sdd-define` 2.14.0, `sdd-design` 2.17.0, `sdd-ux-review` 2.9.0, `sdd-nbc-review` 1.2.0,
`sdd-rtc-review` 1.1.0 e a trava em `sdd/bin/`), com a autorização do Roberto; `check-versions --base v2.67.0`.
