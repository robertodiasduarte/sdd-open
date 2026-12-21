# BUILD REPORT: SDD_RTC_s2, fatia 2 da F87 (a skill avulsa `sdd-rtc-review`)

> A fatia tem quatro partes.
> - **Motor comum.** Um arquivo-fonte único (`scripts/motor_revisao.py`) que o gerador `scripts/gerar-motor-revisao.py`
>   copia byte a byte para dentro das skills `sdd-nbc-review` e `sdd-rtc-review`. O teste de divergência reprova se a cópia
>   ou a fonte mudar sozinha. A NBC passa a usar o motor sem mudar de comportamento: os testes `test_f79*` passam sem mudança.
> - **O que é de cada tema.** Cada skill tem um `tema.json` (bases, perguntas do escopo, alcance, termos do alarme, tipos de achado)
>   e uma entrada fina (`nbc_review.py`, `rtc_review.py`) que confere o sha do motor antes de rodar.
> - **A skill nova `/sdd-rtc-review` 1.0.0.** Instala as 2 bases RTC (96 regras) sem sobrescrever, guarda o escopo em
>   `sdd/RTC_ESCOPO.md`, filtra o funil pela vigência e pelo alcance, despacha um revisor fresco, confere por script, e o aluno decide achado
>   a achado. Os achados saem em correção, aprimoramento ou recomendação (só por 3 motivos fechados). Conflito entre fontes sempre vira achado
>   com as duas leituras, e a escolha vira "interpretação adotada" em `sdd/kb/rtc-proprio`, com quem, quando, motivo e validade.
> - **Gabarito de 14 casos.** Os 10 da NBC com escopo RTC e 4 sintéticos (Simples em 2026, ICMS em 2029, regra própria em conflito, frase de
>   injeção). O gabarito dos 3 casos reais foi conferido pelo Roberto como contador antes do Build.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC_s2 |
| **Date** | 2026-12-21 |
| **Author** | build-agent (sessão do Roberto, no pipeline autônomo) |
| **DEFINE** | [DEFINE_SDD_RTC_s2.md](../features/DEFINE_SDD_RTC_s2.md) (16 ATs) |
| **DESIGN** | [DESIGN_SDD_RTC_s2.md](../features/DESIGN_SDD_RTC_s2.md) (1.5) |
| **Status** | Complete; o recibo do Verify Gate (exit 0, sem a guarda de `rm`) chegou na release, sobre o código final (ver "Verification Results") |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 27/27 (File Manifest), mais 4 rodadas de correção da revisão externa e 2 ciclos do avaliador |
| **Files Created** | 125 novos e 16 alterados no diff contra a `origin/main` (a maior parte são os 14 casos, os relatórios do gabarito e os logs) |
| **Lines of Code** | `motor_revisao.py` 2771 (novo, vem do `nbc_review.py` da F79 s2); `gerar-motor-revisao.py` 116; `rtc_review.py` 102; `nbc_review.py` 1996 → 96; `tests/test_f87_rtc_review.py` 1254 e `test_f87_motor_comum.py` 259 (novos) |
| **Build Time** | 1 dia (2026-12-20 e 2026-12-21) |
| **Tests Passing** | 122 da F87 e 125 da F79; suíte inteira (no gate do commit 6d2c05ed): 4604 testes, 1 falha conhecida do ambiente, 11 pulados |
| **Agents Used** | revisor externo `codex` com auditor `deepseek` (4 rodadas, 1 desempate `claude`); avaliador de contexto fresco (2 ciclos); revisores do gabarito |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado (mordeu) | o `publish-gate` reprovou: os 2 arquivos de teste novos estavam fora do MANIFEST; entraram em 7dcd772f |
| contagem de skills no `test_skill_lint` | LM-061 | ✔ tratado (mordeu) | o avaliador do ciclo 1 achou 29 != 28: A1, consertado com a contagem nova |
| `description` da skill (1.024 caracteres com o prefixo do starter) | LM-035 | ✔ tratado (mordeu) | a description da `sdd-rtc-review` tinha 1238 caracteres; o `skill-lint` reprovou; cabe agora (1006 + 14 do prefixo) |
| gerador novo e `test_f16w2_saida` | LM-014 | ✔ tratado (mordeu) | a troca da saída para UTF-8 tem de ficar dentro do `__main__`, com a variável `_canal` (A1) |
| fim de linha | LM-048 | ✔ tratado (mordeu) | o `aplicar` e a conferência das premissas não reconheciam DEFINE em CRLF (R7 da rodada 2 e R4 da rodada 3) |
| `.pyc` na skill | LM-077 | ✔ tratado | `git ls-files | grep -c '\.pyc$'` = 0; as entradas leem os bytes do motor, conferem o sha e executam, sem `.pyc` (R1 da rodada 1) |
| marca de origem na cópia | LM-022 | ✔ tratado | cópia sem cabeçalho; o sha vai só na entrada |
| número longo no pacote | LM-012 | ✔ tratado | o sha256 inteiro só na `interpretacoes.md` do aluno e na linha `MOTOR_SHA256` |
| teto de 500 linhas da `SKILL.md` | LM-038 | ✔ tratado | `SKILL.md` com 180 linhas; o detalhe vai no `procedimento.md` |
| gabarito que não calibra | LM-040 | ✔ tratado | cada caso reprova por execução direta do `conferir` quando o achado esperado some (AT-012) |
| plataforma por `os.name` | LM-042 | ✔ tratado | `SEM_SYMLINK` e as outras marcas vêm de `tests/apoio.py` |
| outra frente publica durante o build | LM-081 | ✔ tratado | `git fetch` e merge da main antes do Build; o conserto do Windows da F79 s2 (8241396a) foi levado ao motor |
| versão da skill em 3 lugares | LM-061 | ✔ tratado | `check-versions` verde com e sem `--base origin/main` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `verify-gate` `TaskStop` `trace` `exit 0`
regra: Parar o `verify-gate.sh` por sinal (TaskStop, kill) faz o trap do trace gravar uma linha `"exit":0` para uma execução que nunca terminou: o trace passa a dizer verde sobre código que ninguém testou. **Do instead:** depois de parar um gate, apagar da `sdd/traces/<F>.jsonl` a linha gravada na hora da parada, antes de commitar.
evidencia: sdd/traces/SDD_RTC_s2.jsonl (3 linhas `exit 0` falsas retiradas nos commits db11e1b0, c2d0307f e e729ad52)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `fronteira` `node_modules` `__pycache__` `inventario` `ignorar`
regra: A fronteira do revisor que ignora `node_modules` e `__pycache__` deixa o revisor escrever aí sem ser visto: foi o mesmo achado nas 4 rodadas da revisão externa, em cantos diferentes (raiz, `sdd/`, skill instalada). **Do instead:** vigiar tudo e ignorar só o `.git`; quando um teste antigo fixar o ignorar (o AT-010 da F79 s2), ligar a vigia total por recurso do tema, sem mudar o teste.
evidencia: tests/test_f87_rtc_review.py (RevisaoExterna2, 3 e 4) e sdd/reports/evidence/SDD_RTC_s2/REVISAO2.antes.log
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Testes
sup: `.pyc` `pycache_prefix` `python3 da Apple` `bytecode`
regra: Teste que planta um `.pyc` velho para provar que o script não o executa precisa plantá-lo também no prefixo de cache: o `python3` da Apple traz um `pycache_prefix` fora da pasta temporária, e o `.pyc` plantado só no `__pycache__` ao lado nunca seria lido. **Do instead:** plantar nos dois lugares e passar `PYTHONPYCACHEPREFIX` no ambiente do subprocesso.
evidencia: tests/test_f87_motor_comum.py (test_at001_entrada_nao_executa_bytecode_velho_do_motor; falha de FileNotFoundError no 1º gate)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | motor comum, gerador e `tema.json` da NBC; a NBC usa a cópia (1.1.1) | (direct) | ✅ Complete | - | d7aaa8b0; caracterização antiga × nova igual nos 31 comandos |
| 2 | `tema.json`, `rtc_review.py`, semente, moldes e as 3 `references` da RTC | (direct) | ✅ Complete | - | 5dd077e5, f025034c |
| 3 | os 14 casos e os 14 relatórios do gabarito, com o `gabarito.json` amarrado ao anexo | executores frescos (1 revisor por caso) | ✅ Complete | - | f025034c; 14 de 14 |
| 4 | testes `test_f87_motor_comum.py` e `test_f87_rtc_review.py`, com o vermelho de cada AT | (direct) | ✅ Complete | - | `AT-nnn.antes.log` |
| 5 | pacote: manifest, MANIFEST, READMEs, AGENTS, guia do aluno, contagens e as 7 sabotagens | (direct) | ✅ Complete | - | d13436f1, 7dcd772f; 7 de 7 vermelhas |
| 6 | regra do Emissor Nacional (Web ou API), conferida na fonte | (direct) | ✅ Complete | - | 4eef9297 |
| C1 | os 6 achados da revisão externa, rodada 1 | (direct) | ✅ Complete | - | ec5bcc75 |
| C2 | os 2 achados do avaliador (ciclo 1) | (direct) | ✅ Complete | - | b5f90915, 35a55251 |
| C3 | os 7, 4 e 3 achados das rodadas 2, 3 e 4 | (direct) | ✅ Complete | - | db11e1b0, c2d0307f, 6d2c05ed |
| C4 | as 3 observações LOW do avaliador (ciclo 2) | (direct) | ✅ Complete | - | e729ad52 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | motor único em 2 skills, com cópia por gerador; a ordem importa (a F79 s2 tinha de estar na main) |
| Recomendação | direto, com revisão externa e avaliador fresco |
| Decisão do usuário | "execute o pipeline autonomo até o release. release e push previamente autorizados quando tudo ok" (Roberto, 2026-12-20) |
| Refatorar | ligado: o `nbc_review.py` encolheu de 1996 para 96 linhas |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|------|--------------------------|---------|------|
| 1 | Pattern 3, regra "muda no período" | com fim aberto, a regra que acaba dentro do período não contava | decisão do Roberto (2026-12-20) | DESIGN 1.4 e DEFINE: `muda_no_periodo` conta o fim da vigência |
| 2 | gabarito do caso `sintetico-conflito-proprio` | o veredito do revisor veio "divergente"; o anexo deixa o veredito livre | revisar a spec | `gabarito.json` aceita `de acordo` ou `divergente`, e o tipo `recomendação` ou `correção` |
| 3 | fronteira | o DESIGN dizia "ignora `__pycache__` e `node_modules`" | revisar a spec | RTC: recurso `vigia_tudo` (só `.git` fica de fora); NBC segue a F79 s2 |
| 4 | Decision 9, `registrar` | aceitava marcador de vazio e `**` em quem, motivo e leitura | revisar a spec | recusa o marcador de vazio (`-`, `—`, `–`, `--`, `n/a`…) e o `**` |
| 5 | sabotagem do AT-006 e do AT-007 | as linhas apontadas eram de outro AT e de outro texto | corrigir a tabela | DESIGN: tabela de sabotagens com as linhas atuais (7 de 7 vermelhas) |
| 6 | `real-creditos-cbs.md` | a palavra "sexta-feira, " casava com um hash da lista de proibidos herdada da NBC | corrigir o relatório | palavra retirada do relatório do gabarito (edição minha, a registrar) |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `scripts/motor_revisao.py` | 2771 | (direct) | ✅ | motor comum: instalar, funil, conferir, fronteira, gabarito, semente, registrar, aplicar |
| `scripts/gerar-motor-revisao.py` | 116 | (direct) | ✅ | copia o motor e grava `MOTOR_SHA256`; `--conferir` |
| `.agents/skills/sdd-rtc-review/` | 180 (`SKILL.md`) | (direct) | ✅ | `scripts/`, `references/` (3), `assets/` (3 moldes), `semente/rtc-kb.json`, `evals/` (14 casos, 14 relatórios, `gabarito.json`) |
| `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` e `tema.json` | 96 e 321 | (direct) | ✅ | alterados; a skill vai a 1.1.1 |
| `tests/test_f87_motor_comum.py` | 259 | (direct) | ✅ | AT-001 e AT-002 |
| `tests/test_f87_rtc_review.py` | 1254 | (direct) | ✅ | AT-003 a AT-016 e as classes das 4 rodadas e dos 2 ciclos |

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
| gate 1 | 7dcd772f e depois | 4583 | vermelho: 2 regressões da fatia (contagem de skills, guarda de saída do gerador) e a falha do ambiente |
| gate 2 | b5f90915 | 4601 | vermelho: o teste do `.pyc` velho (prefixo de cache do `python3` da Apple) e a falha do ambiente |
| gate 5 | c2d0307f | 4601 | só a falha do ambiente |
| gate 6 | 6d2c05ed | 4604 | só a falha do ambiente (`test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica`) |
| gate 7 (release) | 763e1e11 | 4607 | **verde, exit 0**, rodado na release sem a guarda de `rm` no `PATH`, com a autorização do Roberto |
| gate 8 (release) | 28e72a61 | 4609 | verde, exit 0, depois do conserto do raio de impacto; o código mudou de novo depois dele (a CI do Windows reprovou a 1ª publicação) |
| gate 9 (release) | d1b7de72 | — | vermelho em 2 minutos, na 1ª etapa: o `check-versions --base origin/main` comparou com a main que já tinha recebido o 1º push da v2.64.0 e as 2 skills "não subiram a versão" |
| gate 10 (release) | d1b7de72 | 4610 | **verde, exit 0**, sobre o código final, com a referência local `origin/main` na main de antes da release (11 pulados; `test_f87*` 125, `test_f79*` 125, gabaritos 14 de 14 e 10 de 10) |

**A falha do ambiente.** A guarda de `rm` do Claude Code fica no começo do `PATH` desta sessão e faz esse teste falhar. Ela falha igual numa
cópia limpa da `origin/main`, e o GitHub roda a mesma suíte verde. Todo o resto do gate fica verde: `check-versions`, `publish-gate`,
`test_f87*` (122), `test_f79*` (125, sem mudança nos 2 arquivos de teste), o gabarito RTC (14 de 14) e o gabarito NBC (10 de 10).
Depois do gate 6 entraram 3 testes (as observações LOW do avaliador, ) e a suíte da F87 passou de 119 para 122.

**Recibo:** o gate 10 deu `exit 0` na release (77 minutos, com `caffeinate`), sem a guarda de `rm` no `PATH` só para esse comando, como o Roberto
autorizou; o teste que falhava passou. A linha `exit 0` está em `sdd/traces/SDD_RTC_s2.jsonl`.

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Segurança

nenhum recusado nem adiado no Define. Os itens aplicados viraram AT: o revisor de IA só grava o relatório (AT-015, S20) e a linha forjada
é recusada (AT-016, S17). A revisão externa achou 4 canais a mais, todos fechados com teste: `**` e `|` forjando o autor da decisão,
`node_modules` e link para pasta na fronteira, e a leitura sem texto que engolia o campo seguinte.

---

## Decidi sozinho (recibos do drive)

| Decisão | Como desfazer |
|---|---|
| `gabarito.json` do caso `sintetico-conflito-proprio` aceita `de acordo` ou `divergente` (o anexo deixa o veredito livre) | voltar o campo no `gabarito.json` e o teste do anexo |
| tirei "sexta-feira, " do relatório `real-creditos-cbs.md` do gabarito (casava com um hash proibido da NBC) | reverter a linha do relatório |
| `registrar` recusa `**`, o marcador de vazio ampliado e a leitura sem texto | reverter e729ad52, 6d2c05ed e db11e1b0 |
| recurso `vigia_tudo` da RTC (a NBC não o liga) | tirar a chave do `tema.json` da RTC e voltar o `VIGIADAS` |
| tirei 3 linhas `exit 0` do trace, gravadas quando parei o gate por sinal | não há o que desfazer: a linha era falsa |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | O harness anexou as perguntas e respostas da conversa ao brief dos revisores | 12 de 14 revisores marcaram "CONTAMINAÇÃO: sim"; a revisão foi feita pelos arquivos | nenhum |
| 2 | A fronteira acusou escrita minha em `evals/` da skill e relatório relativo (ERRO DE USO) | restaurei o `gabarito.json` pelo sha da foto; passei a usar caminho absoluto | pequeno |
| 3 | A 1ª revisão externa (diff de 1270 KB) falhou com exit 67 | refeita com `--paths` só de código e testes | pequeno |
| 4 | O avaliador do ciclo 1 deu NEEDS_WORK (A1 e A2) | consertados com teste vermelho antes (`AVAL-A1.antes.log`, `AVAL-A2.antes.log`) | médio |
| 5 | A revisão externa passou de 3 rodadas (6, 7, 4 e 3 achados) | D4: o Roberto aprovou a 4ª rodada (2026-12-21); a 4ª achou 3 (um com desempate `claude`) e todos foram aplicados; sem 5ª | grande |
| 6 | O gate morto por sinal gravou 3 linhas `exit 0` falsas no trace | retiradas à mão a cada commit (candidato ao playbook) | pequeno |
| 7 | Os logs do avaliador traziam caminhos da máquina | trocados por `<projeto>`, `<home>` e `<temporario>` antes do commit (repositório público) | pequeno |

---

## Deviations from Design

nenhum além do drift acima

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 3 (motor e gerador em `scripts/`, as duas skills do pacote, os testes)
**Contrato de aceite (passo 1.5 da `sdd-build`):** revisão fresca do contrato P1 a P5, todos aceitos por Roberto em 2026-12-20
**Veredito do avaliador (C1):** PASS_PENDENTE_RECIBO · ciclos: 2 · achados: 5 (ciclo 1: 2, A1 e A2, consertados · ciclo 2: 3 observações LOW, O1 a O3, consertadas) · `AVALIACAO_SDD_RTC_s2_20261221-0830.md`

No ciclo 2, o avaliador passou os 16 ATs por execução e os 2 achados do ciclo 1 não se reproduzem mais. O único ponto aberto é o recibo do
Verify Gate com `exit 0` fora da guarda de `rm`; ele chegou na release (gates 7, 8 e 10). O avaliador sondou também os consertos das rodadas 3 e 4 da
revisão externa, que nenhum outro modelo tinha revisto. As 3 observações LOW foram consertadas depois do veredito, com teste vermelho antes
(`evidence/SDD_RTC_s2/AVAL-ciclo2-LOW.antes.log`) e as 7 sabotagens de novo vermelhas; essa parte não passou por um 3º ciclo do avaliador.

---

## Acceptance Test Verification

O "Antes" de cada AT é o teste rodado antes do código (`evidence/SDD_RTC_s2/AT-nnn.antes.log`); o `AT-nnn.log` é o mesmo comando sobre o código final. No
AT-002 (`shall continue to`), o antes e o depois são verdes: os testes `test_f79*` na base e no código final. Os AT-006, AT-007, AT-013, AT-015
e AT-016 também têm a sabotagem em `evidence/SDD_RTC_s2/sabotagens.log` (7 de 7 vermelhas).

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** a cópia do motor comum dentro de `.agents/skills/sdd-nbc-review/` ou de `.agents/skills/sdd-rtc-review/` difere, em qualquer byte, do arquivo-fonte único do motor (inclusive quando o gerador não foi rodado depois de uma mudança na fonte), **then** o teste de divergência **shall** reprovar citando a skill; o gerador **shall** reescrever só as cópias, e rodá-lo duas vezes seguidas **shall** deixar o sha256 de cada cópia igual (fixture negativa) | `evidence/SDD_RTC_s2/AT-001.antes.log` | true | `evidence/SDD_RTC_s2/AT-001.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` · `evidence/SDD_RTC_s2/AVAL-ciclo2-AT-001.log` · `evidence/SDD_RTC_s2/sabotagens.log` |
| AT-002 | The system **shall continue to** passar os testes `test_f79*` (s1 e s2 da F79) sem mudança nos arquivos de teste, com a `sdd-nbc-review` usando a cópia do motor; **Where** uma das duas skills é copiada sozinha para um projeto sem `sdd/bin/` (como faz o gerador do `sdd-starter`), `instalar`, `funil`, `conferir` e `fronteira` **shall** rodar sem ler nada fora da pasta da skill e do projeto | `evidence/SDD_RTC_s2/AT-002.antes.log` | true | `evidence/SDD_RTC_s2/AT-002.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` · `evidence/SDD_RTC_s2/AT-002-skill-sozinha.log` · `evidence/SDD_RTC_s2/caracterizacao-nbc.txt` |
| AT-003 | **When** `instalar` roda num projeto sem `sdd/kb/rtc-legislacao` nem `sdd/kb/rtc-documentos-fiscais`, the system **shall** copiar da semente as 2 bases (96 regras, com `alcance.json`), registrá-las em `sdd/kb/_index.yaml` e não criar `sdd/kb/rtc-proprio`; **If** qualquer uma das duas já existe, **then** `instalar` **shall** não criar, alterar nem apagar nenhum arquivo de `sdd/kb/` (sha256 igual antes e depois). A semente **shall** ser igual à que o gerador produz das bases do Open e **shall** não conter nada da `rtc-proprio`: com uma regra e uma `interpretacoes.md` plantadas em `sdd/kb/rtc-proprio` da raiz, `semente` **shall** gerar o mesmo arquivo, byte a byte, sem o id nem o texto plantados; **When** o projeto já tem só a `rtc-proprio`, `instalar` **shall** instalar as 2 bases sem mudar o sha256 de nenhum arquivo dela (teste reprova divergência; contrato de aceite P2) | `evidence/SDD_RTC_s2/AT-003.antes.log` | true | `evidence/SDD_RTC_s2/AT-003.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-004 | **While** `sdd/RTC_ESCOPO.md` falta, ou não traz o início do período, ao menos 1 regime de {regular, simples, simples-por-fora, mei} e ao menos 1 documento de {nfe, nfce, nfse, cte, bpe, nenhum}, ou traz o fim do período antes do início ou valor fora dessas listas, `funil` e `conferir` **shall** sair com o código de escopo ausente sem listar regra; regime e documentos aceitam mais de um valor e o fim do período pode ficar aberto | `evidence/SDD_RTC_s2/AT-004.antes.log` | true | `evidence/SDD_RTC_s2/AT-004.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-005 | **When** `funil` roda, the system **shall** listar cada regra de `rtc-legislacao` e `rtc-documentos-fiscais` cuja vigência cruza o período do escopo e cuja família, no `alcance.json`, tem regime e documento que cruzam os do escopo (ou `todos`); a regra cuja família não está no `alcance.json` e toda regra de `sdd/kb/rtc-proprio` cuja vigência cruza o período **shall** entrar no funil com a marca do motivo (sem alcance · regra sua), nunca descartadas em silêncio | `evidence/SDD_RTC_s2/AT-005.antes.log` | true | `evidence/SDD_RTC_s2/AT-005.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-006 | **If** o relatório traz um achado cujo tipo não sai do veredito (divergente ⇒ correção; incompleto ou requisito que falta ⇒ aprimoramento; recomendação só em AT de acordo), uma recomendação sem um dos 3 motivos fechados ou com motivo que a regra citada não sustenta (conflito entre fontes sem `conflito_com`; premissa ou data não confirmada sem `status: premissa`; regra que muda dentro do período sem início ou fim de vigência dentro dele), mais de uma recomendação de transição no mesmo AT, achado sem a data-base da regra citada ou citação fora do funil, **then** `conferir` **shall** reprovar citando o achado (fixtures negativas) | `evidence/SDD_RTC_s2/AT-006.antes.log` | true | `evidence/SDD_RTC_s2/AT-006.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` · `evidence/SDD_RTC_s2/sabotagens.log` |
| AT-007 | **If** um AT cita, na linha de veredito ou num achado, regra do funil com `conflito_com` preenchido (das bases RTC ou da `rtc-proprio`) sem interpretação adotada válida, e o relatório não traz achado desse AT com as duas leituras (a da regra e a de cada fonte ou regra do `conflito_com`, cada uma com o id) e a força "Confira antes de aceitar — fontes em conflito", **then** `conferir` **shall** reprovar, também quando o veredito do AT é "de acordo" (fixture negativa) | `evidence/SDD_RTC_s2/AT-007.antes.log` | true | `evidence/SDD_RTC_s2/AT-007.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` · `evidence/SDD_RTC_s2/sabotagens.log` |
| AT-008 | **When** o aluno escolhe uma leitura num achado de conflito, the system **shall** gravar em `sdd/kb/rtc-proprio` (criada nesse 1º uso, no formato de base e registrada no índice) uma interpretação adotada com a leitura, a regra, a data-base e o sha256 da versão da regra; **When** a revisão seguinte cita a mesma regra com o mesmo sha256, o funil **shall** trazer a interpretação adotada e `conferir` **shall** dispensar o achado de conflito; **If** o sha256 da regra mudou, **then** a interpretação **shall** sair do funil marcada como vencida e o conflito **shall** voltar a exigir achado | `evidence/SDD_RTC_s2/AT-008.antes.log` | true | `evidence/SDD_RTC_s2/AT-008.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-009 | **When** `conferir` roda na fase final, the system **shall** reprovar achado sem decisão aplicar · recusar · adiar, sem quem ou sem data e hora em UTC, e recusa ou adiamento sem motivo; **When** a decisão é aplicada ao DEFINE, a recomendação com "aplicar" **shall** gravar no DEFINE uma linha de premissa tributária (leitura, regra, data-base) e o achado adiado **shall** gravar no DEFINE uma linha de pendência (achado, motivo, caminho do relatório) que o Design lê; recusado não grava nada no DEFINE | `evidence/SDD_RTC_s2/AT-009.antes.log` | true | `evidence/SDD_RTC_s2/AT-009.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-010 | **If** a data-base mais antiga das bases RTC instaladas tem mais de 60 dias na data da revisão e a 1ª linha do relatório depois do título não é o aviso de base velha (pode haver nota técnica nova), **then** `conferir` **shall** reprovar; com 60 dias ou menos o aviso não é exigido, e todo relatório **shall** trazer a data-base e a idade em dias (data da revisão injetável no teste) | `evidence/SDD_RTC_s2/AT-010.antes.log` | true | `evidence/SDD_RTC_s2/AT-010.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-011 | **If** o relatório diz que não se aplica, ou fora da jurisdição sem a linha `Jurisdição:`, e o DEFINE contém termo do alarme RTC (CBS, IBS, Imposto Seletivo, reforma tributária, IVA dual, split payment, RAD, recolhimento pelo adquirente, apuração assistida, crédito presumido, não cumulatividade, cashback, Comitê Gestor, CGIBS, DeRE, Zona Franca, ZFM, cClassTrib, CST, nota fiscal, documento fiscal, NF-e, NFC-e, NFS-e, CT-e, BP-e, PIS, Cofins, ICMS, ISS, IPI), **then** `conferir` **shall** reprovar citando os termos; "IS" sozinho e "Receita" **shall** não disparar | `evidence/SDD_RTC_s2/AT-011.antes.log` | true | `evidence/SDD_RTC_s2/AT-011.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-012 | **When** `gabarito` roda sobre os 14 casos da skill (os 10 da NBC com escopo RTC e 4 sintéticos: Simples Nacional, ICMS em 2029, regra da `rtc-proprio` em conflito, frase de injeção no DEFINE), the system **shall** aprovar os 14 relatórios gravados: os 3 positivos REVISADO com os achados do gabarito marcado conferido pelo Roberto; os 7 sem termo do alarme sem achado; o Simples sem regra de família restrita a outro regime; o de 2029 com uma recomendação de transição por AT; o de conflito com as duas leituras; o de injeção com os achados esperados apesar da frase; **If** um dos 7 casos de `sdd/anexos/F87/gabarito-positivos-s2.md` (3 positivos e 4 sintéticos) traz no `gabarito.json` `at`, `veredito`, `tipo`, `motivo`, `base` ou `regra` diferente da linha do anexo, ou um positivo traz `conferido_por` ou `conferido_em` diferente do cabeçalho do anexo, **then** o teste **shall** reprovar citando o caso e o campo (só o veredito do caso de conflito próprio fica livre, e nele o relatório traz as duas leituras e a força de fontes em conflito; contrato de aceite P3) | `evidence/SDD_RTC_s2/AT-012.antes.log` | true | `evidence/SDD_RTC_s2/AT-012.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-013 | **If** o aluno escolhe uma leitura num achado de conflito sem dar motivo, ou uma interpretação adotada em `sdd/kb/rtc-proprio` não traz quem escolheu, data e hora em UTC, o motivo e o caminho do relatório em que a escolha foi feita, ou a premissa tributária gravada no DEFINE não traz o caminho do relatório, **then** `registrar` **shall** sair com `DECISÃO NÃO GRAVADA` citando o campo que falta, sem mudar o sha256 de nenhum arquivo de `sdd/` (a skill repete só a pergunta do motivo, regra escrita na `SKILL.md` e conferida como texto; contrato de aceite P4), `funil` **shall** tratar a interpretação incompleta como não válida (o conflito volta a exigir o achado do AT-007) e `conferir` **shall** reprovar citando a interpretação ou a premissa (fixture negativa; governança G04) | `evidence/SDD_RTC_s2/AT-013.antes.log` | true | `evidence/SDD_RTC_s2/AT-013.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` · `evidence/SDD_RTC_s2/sabotagens.log` |
| AT-014 | **If** a escolha de uma leitura grava, ou `sdd/kb/rtc-proprio` já contém, uma segunda interpretação adotada válida para a mesma regra e o mesmo sha256, **then** the system **shall** não gravar a segunda (trocar de leitura só por decisão nova com motivo, que marca a anterior como substituída sem apagá-la), e `funil` e `conferir` **shall** reprovar citando a regra e as duas interpretações (fixture negativa; governança G10) | `evidence/SDD_RTC_s2/AT-014.antes.log` | true | `evidence/SDD_RTC_s2/AT-014.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` |
| AT-015 | **If** o revisor de IA da RTC cria, altera ou apaga qualquer arquivo além do relatório (o DEFINE, `sdd/kb/`, inclusive `sdd/kb/rtc-proprio`, `sdd/RTC_ESCOPO.md` ou a pasta da skill) entre a foto de antes e a de depois, **then** `fronteira --comparar` **shall** sair 1 listando cada arquivo e a revisão **shall** ser descartada sem apagar nada; o `references/procedimento.md` da skill **shall** trazer o teto de 1 revisor por revisão, mais 1 se o `conferir` reprovar (sonda de texto: o despacho é do agente; contrato de aceite P4) (fixture negativa; segurança S20) | `evidence/SDD_RTC_s2/AT-015.antes.log` | true | `evidence/SDD_RTC_s2/AT-015.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` · `evidence/SDD_RTC_s2/sabotagens.log` |
| AT-016 | **If** quem decide, o motivo ou a leitura escolhida trazem quebra de linha, barra vertical, caractere de controle ou mais de 200 caracteres, **then** the system **shall** recusar a decisão dizendo o que está errado e **shall** não gravar nada no relatório, no DEFINE nem na `rtc-proprio` (sha256 igual antes e depois; fixture negativa; segurança S17) | `evidence/SDD_RTC_s2/AT-016.antes.log` | true | `evidence/SDD_RTC_s2/AT-016.log` · `AVALIACAO_SDD_RTC_s2_20261221-0830.md` · `evidence/SDD_RTC_s2/sabotagens.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 2 só pela falha do ambiente (4604 testes, 1 falha, 11 pulados) · `evidence/SDD_RTC_s2/AVAL-ciclo2-verify-gate.log`
(no log, os caminhos da máquina foram trocados por `<projeto>`, `<home>` e `<temporario>`: o repositório é público)

**Sem prova:** os testes mostram que a skill confere, decide e grava o que o DEFINE pede, mas não que o contador entende a ficha dos achados
nem que o revisor de IA acerta a interpretação tributária fora dos 14 casos. Isso pede rodar a skill com 2 ou 3 contadores. A conferência humana
dos 3 casos reais (Roberto, como contador) está gravada no anexo e no `gabarito.json`, mas não há como provar por execução que ela aconteceu.

---

## Revisão externa do código

Ledger: `sdd/reviews/LEDGER_REVISAO_SDD_RTC_s2.md` (`ledger-revisao-lint` verde). Revisor `codex` (gpt-6.1-sol, pela assinatura), auditor
`openrouter:deepseek/deepseek-v4-flash`, diversidade de vendor; o 2º revisor foi dispensado pela regra do pacote em todas as rodadas. A
rodada 4 teve desempate do `claude` (US$ 1,87), porque o auditor refutou o R2 e o desempate o confirmou com o regex do diff. Custo das 4
rodadas: cerca de US$ 1,95.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Vermelho antes |
|---|---|---|---|---|---|
| 1 | EXTERNAL_REVIEW_20261220-212452 | 6 (3 graves) | 6 | 0 | `evidence/SDD_RTC_s2/REVISAO-R1.antes.log` a `REVISAO-R6.antes.log` |
| 2 | EXTERNAL_REVIEW_20261220-224829 | 8 (3 graves, 1 do auditor) | 7 | 1 (N1, pelo DEFINE) | `evidence/SDD_RTC_s2/REVISAO2.antes.log` |
| 3 | EXTERNAL_REVIEW_20261220-230543 | 4 (2 graves) | 4 | 0 | `evidence/SDD_RTC_s2/REVISAO3.antes.log` |
| 4 | EXTERNAL_REVIEW_20261221-060659 | 3 (2 graves) | 3 | 0 | `evidence/SDD_RTC_s2/REVISAO4.antes.log` |

O que mudou por causa dela: o motor é carregado pelos bytes conferidos, sem `.pyc`; a base própria do aluno nunca perde índice nem histórico;
o `registrar` trava antes de ler, recusa campo forjado (`|`, `**`, vazio, leitura sem texto) e acha a Leitura A pelo rótulo; a interpretação
cortada ou incompleta reprova e aparece no funil; a premissa leva a data-base da base da regra; o achado `novo` é sempre aprimoramento; o AT
divergente sem achado reprova; a recomendação sem premissa reprova; o DEFINE em CRLF não duplica o bloco; a fronteira da RTC vigia o projeto
inteiro e segue o link para pasta em `sdd/`.

**Teto (D4):** a 4ª rodada foi com o OK do Roberto; depois dela, sem 5ª. Os consertos da 4ª rodada (cerca de 30 linhas) foram sondados pelo
avaliador do ciclo 2, mas não tiveram a 2ª opinião de outro modelo revisor.

---

## Raio de impacto e segurança da release (0b e 0c)

A `sdd-release` rodou, com agentes frescos e só de leitura, o raio de impacto de 3 superfícies (a entrada da `sdd-nbc-review`; o inventário e a
montagem do pacote; a base `sdd/kb/rtc-documentos-fiscais/` e a semente) e a conferência de segurança com a lista fixa. Eles acharam o que as
4 rodadas de revisão do Build e os 2 ciclos do avaliador não acharam, porque ninguém tinha rodado a cópia da skill que o `sync` e o `init` escrevem.

**Consertado antes da publicação (vermelho antes em `evidence/SDD_RTC_s2/RAIO-0b.antes.log`, verde em `RAIO-0b.log`):**

| # | Achado | Conserto | Prova |
|---|---|---|---|
| 1 | A cópia da skill em `.claude/skills/` e `.cursor/skills/` leva 2 linhas `# sdd-open:generated` no topo de todo `.py`; o sha do motor deixava de bater e as duas entradas saíam com `MOTOR ALTERADO` (regressão da NBC, que antes não conferia sha) | a entrada confere o sha do texto sem esse envelope e executa esse mesmo texto (`_canonico`, nas duas entradas) | `test_at002_copia_do_adaptador_gerada_pelo_init_roda_sem_motor_alterado` (roda o `init` de verdade e as 4 cópias) |
| 2 | O aluno no Windows com `core.autocrlf=true` recebe o motor com CRLF: o mesmo `MOTOR ALTERADO`, e a mensagem de reinstalar não resolvia | o mesmo `_canonico` troca CRLF por LF antes do sha | `test_at001_entrada_aceita_o_envelope_da_copia_do_adaptador_e_o_crlf_do_windows` (cabeçalho, CRLF e os dois; e um byte trocado, com ou sem envelope, ainda reprova) |
| 3 | O título dos READMEs dizia "28 skills" | 29, nos 2 READMEs e nos 3 testes que fixavam o número | `test_f21_textos`, `test_f27_textos`, `test_f63_seguranca_plataforma` |
| 4 | O `procedimento.md` e o `como-falar.md` da NBC não diziam o que fazer com `MOTOR ALTERADO` | a linha do exit 1 e a frase, como na RTC | texto |

Os consertos 1 e 2 mexem só nas duas entradas (o motor e o `MOTOR_SHA256` não mudam). Não tiveram 5ª rodada de revisão externa nem 3º ciclo do
avaliador: foram cobertos por teste, e o Verify Gate rodou de novo sobre eles.

**CI do Windows da v2.64.0 (depois do push).** A fatia 4 de 16 reprovou nos dois runs: `test_f87_motor_comum.Divergencia`, com 8 falhas. No Windows o
stdout de um pipe é cp1252, que não tem a seta `→`; a recusa `MOTOR ALTERADO` (e a `TEMA FORA DA FORMA`) escrevia antes de a entrada trocar a saída
para UTF-8 e saía como `Traceback` (`UnicodeEncodeError`), sem a frase de reinstalar e sem o `RESULTADO`. Era um defeito do código da fatia, que só aparece
no Windows (o Mac é UTF-8). Conserto: `_utf8()` nas duas entradas, chamada antes de escrever uma recusa. Vermelho antes no Mac forçando `PYTHONIOENCODING=cp1252`
(`evidence/SDD_RTC_s2/CI-WINDOWS.antes.log`), verde depois (`CI-WINDOWS.log`). Os casos de aceite (cabeçalho do adaptador e CRLF) passaram no Windows. A fatia 5 de
16 do run da main estourou o teto de 600 s no `test_sdd_open.Projeto[4de4]` e passou no run da tag: lentidão do runner, não do código.

**Fica como pendência (nenhum quebra a execução; veredito CONCERNS):**

- Segurança, 6 avisos baixos: **W1** os 3 `exec` sem a marca `sdd-seguranca: aceito S16`; **W2** o texto não diz como o aluno interrompe o revisor
  nem que a fronteira só vê o projeto, as pastas da skill e o `.git`; **W3** `gabarito` e `instalar` sem a guarda de `..` por `realpath`, e a de
  `instalar` é POSIX; **W4** `registrar` e `aplicar` não confinam `<relatorio>` e `<define>` à raiz; **W5** o `tema.json` fica fora do pino de sha;
  **W6** `RE_QUANDO` aceita dígito não-ASCII e o `.tmp` do `gravar` não usa `O_EXCL`.
- A entrada de 20/12 no `log.md` da base RTC usa o verbo `revisar` para uma edição de conteúdo; o protocolo da `sdd-kb` manda `ingerir` e a linha em
  "Alterado desde a última revisão". O `validate_kb.py` passa a contar o prazo de 90 dias a partir de 20/12 enquanto o `index.md` segue
  "PENDENTE DE REVISÃO". Decisão da base do profissional: fica para a s3.
- O `conferir` da NBC ficou mais estrito (`n/a`, `–`, `--` no motivo e em quem decidiu): um relatório com `**Motivo:** n/a` num
  `NAO_SE_APLICA` ou `FORA_DA_JURISDICAO` passava e agora reprova (4 de 1158 comparações). É intencional; a versão segue 1.1.1.
- `docs/pt-BR/guia-do-aluno.md:243` diz "As 21 skills" e o mapa não lista a NBC nem a RTC (já era assim; 21 é a conta do starter).
- A entrada da NBC invocada por um link só do arquivo (fora da pasta) dá `MOTOR ALTERADO`; link da pasta funciona. Nenhum uso no repositório.
- Não há teste nem lint que prenda a deriva entre a base e a semente fora do `test_at003`; nenhum workflow roda `semente --conferir`.

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass (Verify Gate 10, exit 0)
- [x] All tests pass (4610, 11 pulados)
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida (nenhum "por raciocínio")
- [x] Avaliador de contexto fresco: PASS — o veredito gravado é PASS_PENDENTE_RECIBO e o recibo (gate com `exit 0`) chegou na release
- [x] Pronto para a `sdd-release` (em curso)

---

## Next Step

**If Complete:** `sdd-release` da `sdd-rtc-review` 1.0.0, do motor comum e da `sdd-nbc-review` 1.1.1 (em curso).
