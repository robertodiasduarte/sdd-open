# BUILD REPORT: HOTFIX_CPF_MANTIDO (F109.1)

> A decisão de manter um CPF no DEFINE vale só para o número autorizado, e o `verify-gate.sh` e o `gate-baseline.sh` dão o
> mesmo resultado com texto pequeno e grande.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_CPF_MANTIDO |
| **Date** | 2027-01-02 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_HOTFIX_CPF_MANTIDO.md](../features/DEFINE_HOTFIX_CPF_MANTIDO.md) (12 ATs) |
| **DESIGN** | [DESIGN_HOTFIX_CPF_MANTIDO.md](../features/DESIGN_HOTFIX_CPF_MANTIDO.md) (29 arquivos) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 29/29 |
| **Files Created** | 1 criado e 28 alterados no manifest, mais o `MANIFEST.txt` e o `tests/test_f66_abertura.py` fora dele |
| **Lines of Code** | `tests/test_f109_hotfix_cpf_mantido.py`: 583 linhas; `scripts/motor_revisao.py`: 4957 |
| **Build Time** | 1 dia (2027-01-02) |
| **Tests Passing** | 313 testes do gate, 0 falhas; 5.848 testes, 18 pulados e 1 falha conhecida (`test_python_resolver.Limpeza`, que só reprova na sessão do agente, LM-090) |
| **Agents Used** | nenhum no Build; a revisão externa usou duas engines |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| gate que só confere que o texto está lá | LM-001 | ✔ tratado | os testes rodam os programas |
| asserção sem baseline vermelho | LM-002 | ✔ tratado | 11 ATs vermelhos no código de antes; o AT-007 é de não regressão |
| "bloqueou" só pelo código de saída | LM-006 | ✔ tratado | código exato e mensagem da causa |
| sabotagem que apaga conserto | LM-009 | ✔ tratado | `sabotagem.sh`, numa cópia, depois do commit |
| 11 dígitos seguidos no pacote | LM-012 | ✔ tratado | CPF fictício montado em execução |
| versão nova em cópia gerada | LM-022 | ✔ tratado | `gerar-motor-revisao.py --conferir` no gate |
| arquivo novo sem linha no MANIFEST | LM-037 | ✔ tratado | o DESIGN não listou; drift 1 |
| teste que pergunta a plataforma | LM-042, LM-043 | ✔ tratado | constantes de `apoio.py`; `HOME` no ambiente do processo |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | o gate procura um `def test_at0nn_` por AT |
| versão só no `SKILL.md` | LM-061 | ✔ tratado | manifest, casos e modo web juntos |
| conserto que cala a sabotagem | LM-068 | ✔ tratado | as 9 rodaram de novo depois dos consertos da revisão |
| suíte com `&`; teste de limpeza na sessão do agente | LM-082, LM-090 | ✔ tratado | segundo plano da ferramenta, sob `caffeinate` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `grep -q` `pipefail` `printf` `SIGPIPE`
regra: com `pipefail`, `printf "$texto" | grep -q` falha quando o grep acha cedo e o texto passa do tamanho do pipe: a condição sai falsa com a palavra presente, e um vermelho vira verde. **Do instead:** ler o resto depois do grep (função `contem` do `verify-gate.sh`) e testar todo script que procura em saída de comando com 300 KB e o sinal no começo.
evidencia: sdd/reports/evidence/HOTFIX_CPF_MANTIDO/AT-009.antes.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `tests/test_f109_hotfix_cpf_mantido.py` | (direct) | ✅ Complete | - | criado |
| 2 | `tests/apoio.py` | (direct) | ✅ Complete | - | alterado |
| 3 | `scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 4 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 5 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 6 | `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | (direct) | ✅ Complete | - | alterado |
| 7 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | (direct) | ✅ Complete | - | alterado |
| 8 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | (direct) | ✅ Complete | - | alterado |
| 9 | `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | (direct) | ✅ Complete | - | alterado |
| 10 | `sdd/bin/verify-gate.sh` | (direct) | ✅ Complete | - | alterado |
| 11 | `sdd/bin/gate-baseline.sh` | (direct) | ✅ Complete | - | alterado |
| 12 | `.agents/skills/sdd-irpf-review/assets/IRPF_CPF_MANTIDO_TEMPLATE.md` | (direct) | ✅ Complete | - | alterado |
| 13 | `.agents/skills/sdd-irpf-review/references/procedimento.md` | (direct) | ✅ Complete | - | alterado |
| 14 | `.agents/skills/sdd-irpf-review/references/como-falar.md` | (direct) | ✅ Complete | - | alterado |
| 15 | `.agents/skills/sdd-define/references/revisoes-automaticas.md` | (direct) | ✅ Complete | - | alterado |
| 16 | `.agents/skills/sdd-irpf-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 17 | `.agents/skills/sdd-irpf-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 18 | `.agents/skills/sdd-irpf-review/evals/cases.json` | (direct) | ✅ Complete | - | alterado |
| 19 | `.agents/skills/sdd-nbc-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 20 | `.agents/skills/sdd-nbc-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 21 | `.agents/skills/sdd-nbc-review/evals/cases.json` | (direct) | ✅ Complete | - | alterado |
| 22 | `.agents/skills/sdd-rtc-review/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 23 | `.agents/skills/sdd-rtc-review/manifest.json` | (direct) | ✅ Complete | - | alterado |
| 24 | `.agents/skills/sdd-rtc-review/evals/cases.json` | (direct) | ✅ Complete | - | alterado |
| 25 | `.agents/skills/sdd-define/SKILL.md` | (direct) | ✅ Complete | - | alterado |
| 26 | `.agents/skills/sdd-define/web/MODO_WEB.md` | (direct) | ✅ Complete | - | alterado |
| 27 | `tests/test_f14_textos.py` | (direct) | ✅ Complete | - | alterado |
| 28 | `tests/test_f18_f20_textos.py` | (direct) | ✅ Complete | - | alterado |
| 29 | `tests/test_f27_textos.py` | (direct) | ✅ Complete | - | alterado |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 29 itens acoplados em torno de um motor e de dois scripts |
| Recomendação | default |
| Decisão do usuário | seguir o pipeline até a release de forma autônoma (Roberto, 2027-01-02) |
| Refatorar | ligado (padrão); nenhuma refatoração à parte |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `MANIFEST.txt` | arquivo fora do manifest do DESIGN | falta do Design | o teste novo foi declarado |
| 2 | `scripts/motor_revisao.py`, CPF com algarismos de outro alfabeto nos 9 primeiros dígitos | o reconhecedor aceita, e o cálculo do código quebraria | defeito do Build, achado na releitura | o número é normalizado antes do cálculo; teste no AT-002 |
| 3 | `sdd/bin/verify-gate.sh`, código 127 | vermelho declarado com ferramenta ausente no fim dava inconclusivo; já era assim antes da frente | achado R1 da revisão externa; o AT-009 pede vermelho | o vermelho declarado é conferido primeiro |
| 4 | `scripts/motor_revisao.py`, `guardar_impressao` | passava por cima de atalho e de arquivo estragado | achado R2 da revisão externa; o AT-005 pede recusa | recusa com o caminho do arquivo |
| 5 | `scripts/motor_revisao.py`, leitura do arquivo local | havia um limite de tamanho; num DEFINE com milhares de CPFs a decisão se perdia na conferência seguinte | achado R1 da rodada 2 | o limite saiu; teste novo |
| 6 | `scripts/motor_revisao.py`, registro que não grava | o desfazer apagava o arquivo local de uma decisão anterior igual | achado R1 da rodada 3 | o arquivo volta como estava; teste novo no AT-005 |
| 7 | `scripts/motor_revisao.py`, `citar_no_relatorio`, e os dois textos da retomada | relatório já revisado, aberto em outro computador, ficava reprovado mesmo depois da decisão nova | quebra achada no raio de impacto da release (leitura de um modelo, confirmada por teste vermelho); o 1º conserto tolerava a citação antiga, e a rodada 5 mostrou que ela podia ser de outro número | o `manter-cpf` troca a linha `CPF mantido` do relatório pela decisão que vale; testes novos no AT-004 |
| 8 | quatro testes que fixam o cabeçalho das skills (`test_f14`, `test_f18_f20`, `test_f27`, `test_f66`) | fixavam também o ano 2026; o do `test_f66_abertura.py` ficou fora do manifest e só a suíte inteira o acusou | primeira skill publicada em 2027 | o mês e o ano passam a vir juntos; no `test_f66`, do `updated` da própria skill |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f109_hotfix_cpf_mantido.py` | 583 | (direct) | ✅ | novo |
| `tests/apoio.py` | 371 | (direct) | ✅ | alterado |
| `scripts/motor_revisao.py` | 4957 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | 4957 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | 4957 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | 4957 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | 138 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | 142 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | 153 | (direct) | ✅ | alterado |
| `sdd/bin/verify-gate.sh` | 417 | (direct) | ✅ | alterado |
| `sdd/bin/gate-baseline.sh` | 148 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/assets/IRPF_CPF_MANTIDO_TEMPLATE.md` | 14 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/references/procedimento.md` | 551 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/references/como-falar.md` | 238 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-define/references/revisoes-automaticas.md` | 177 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/SKILL.md` | 219 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/manifest.json` | 61 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-irpf-review/evals/cases.json` | 110 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/SKILL.md` | 192 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/manifest.json` | 52 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-nbc-review/evals/cases.json` | 126 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/SKILL.md` | 198 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/manifest.json` | 56 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-rtc-review/evals/cases.json` | 150 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-define/SKILL.md` | 490 | (direct) | ✅ | alterado |
| `.agents/skills/sdd-define/web/MODO_WEB.md` | 411 | (direct) | ✅ | alterado |
| `tests/test_f14_textos.py` | 354 | (direct) | ✅ | alterado |
| `tests/test_f18_f20_textos.py` | 111 | (direct) | ✅ | alterado |
| `tests/test_f27_textos.py` | 146 | (direct) | ✅ | alterado |
| `MANIFEST.txt` | 1237 | (direct) | ✅ | alterado |
| `tests/test_f66_abertura.py` | 567 | (direct) | ✅ | alterado |

---

## Verification Results

lint: slot vazio

Tipos, landmines, drift e smoke também estão sem comando configurado neste repositório.

### Testes

- Verify Gate: exit 0, 313 testes do gate, 0 falhas (`evidence/HOTFIX_CPF_MANTIDO/GATE.log`).
- Suíte inteira: 5.848 testes, 18 pulados e 1 falha conhecida (`test_python_resolver.Limpeza`, que só reprova na sessão do agente, LM-090) (`evidence/HOTFIX_CPF_MANTIDO/SUITE.log`).
- 9 sabotagens em 8 critérios, todas acusadas (`evidence/HOTFIX_CPF_MANTIDO/AT-nnn.sabotagem.log`; a 2ª do AT-009 desfaz a ordem entre vermelho declarado e código 127: `evidence/HOTFIX_CPF_MANTIDO/AT-009.ordem.sabotagem.log`). Os outros 4 critérios não têm sabotagem.
- `check-versions.py` contra a v2.79.2 e contra `origin/main`: verde. Motor igual na fonte e nas 3 skills.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (c63a782). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_HOTFIX_CPF_MANTIDO.md`

Seis rodadas no código, a última sobre esta versão, aprovada pelo revisor (codex) e sem grave aberto: `EXTERNAL_REVIEW_20270102-100521`. Seis achados aplicados (R1 e R2 da 1ª, R1 da 2ª, da 3ª e da 5ª, e a quebra do raio de impacto) e três apontamentos do auditor recusados com prova (N1 da 2ª, 4ª e 6ª). Passou do teto de 3 rodadas porque a conferência da release achou uma quebra e o código mudou depois.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | — | o Define não recusou nem adiou item de segurança |

---

## O que fica para depois

| Observação | Decisão |
|---|---|
| `\| grep -q` em outros 10 scripts de `sdd/bin` | fora do escopo por decisão do Roberto; outra frente |
| `smoke` com 403 na saída e vermelho declarado dá inconclusivo | já era assim: o bloqueio de rede é conferido primeiro; não mudou |
| DEFINE com centenas de CPFs mantidos: cerca de 64 ms por número a cada conferência | limite aceito; o custo é a proteção |
| quem já roda programas na conta da pessoa lê o arquivo local e, com horas de máquina, chega ao número | limite aceito no Define (S10) |
| marca de exceção local no projeto que achou o defeito | sai depois da publicação |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (o projeto não tem `layers:` configurado)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

O `Antes` roda os mesmos testes contra o código do commit do DESIGN.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** um CPF já mantido no DEFINE é trocado por outro CPF válido com os mesmos 2 dígitos finais, **then** `cpf --exigir` **shall** sair 1 com `CPF SEM DECISÃO`, a foto de antes (`fronteira --snapshot`) **shall** ser recusada sem gravar o estado e o `conferir` **shall** reprovar, os três dizendo a linha e só os 2 dígitos finais (fixture negativa por ponto) | `evidence/HOTFIX_CPF_MANTIDO/AT-001.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-001.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-001.sabotagem.log` |
| AT-002 | **When** os mesmos CPFs já mantidos são conferidos de novo no mesmo computador, depois de editar outro trecho do DEFINE, de escrever o número com outra pontuação ou de abrir o projeto em outra pasta com o mesmo registro, the system **shall** aceitar a decisão sem nova pergunta | `evidence/HOTFIX_CPF_MANTIDO/AT-002.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-002.log` |
| AT-003 | **While** o DEFINE tem dois CPFs diferentes de mesmo final, the system **shall** aceitar os dois depois de mantidos juntos e **shall** pedir decisão nova quando qualquer um deles é trocado por um terceiro de mesmo final, ou quando um passa a aparecer no lugar do outro (duas vezes o mesmo) | `evidence/HOTFIX_CPF_MANTIDO/AT-003.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-003.log` |
| AT-004 | **If** a linha do registro não tem impressão digital neste computador (registro anterior a esta versão, outro computador ou arquivo local perdido), **then** the system **shall** pedir a decisão de novo, dizer esse motivo em 1 frase, manter a linha antiga no registro e, depois de `manter-cpf`, aceitar; os textos da skill e do passo 14 **shall** dizer quando a pergunta volta, e nenhum **shall** dizer que a decisão antiga vale para outro CPF de mesmo final | `evidence/HOTFIX_CPF_MANTIDO/AT-004.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-004.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-004.sabotagem.log` |
| AT-005 | **If** o arquivo local não pode ser lido ou gravado, está corrompido ou é um link, **then** `manter-cpf` **shall** sair 1 sem acrescentar linha ao registro, dizendo o que não conseguiu gravar, e `cpf --exigir` **shall** pedir a decisão em vez de aceitar ou de terminar em erro do Python (fixture negativa por caso) | `evidence/HOTFIX_CPF_MANTIDO/AT-005.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-005.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-005.sabotagem.log` |
| AT-006 | The system **shall** não escrever CPF inteiro em nenhum arquivo nem tela, fora o DEFINE, e **shall** não pôr no projeto nenhum código calculado do CPF; o arquivo local **shall** ficar fora do projeto, legível só pelo dono onde o sistema permite (macOS e Linux), sem o número inteiro e com um valor sorteado por decisão, de modo que o mesmo CPF em duas decisões dê códigos diferentes | `evidence/HOTFIX_CPF_MANTIDO/AT-006.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-006.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-006.sabotagem.log` |
| AT-007 | The system **shall continue to** pedir decisão nova para CPF de outro final ou repetido a mais, recusar linha sem quem, quando ou motivo, escrever no registro as mesmas 5 colunas e no relatório a mesma linha `**CPF mantido:**`, e dar as mesmas telas nas revisões NBC e RTC; os 4 `motor_revisao.py` **shall** ser idênticos | `evidence/HOTFIX_CPF_MANTIDO/AT-007.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-007.log` |
| AT-008 | **If** o DEFINE tem o marcador de revisão ou de governança que não rodou seguido de 300 KB ou mais de texto de marcador, **then** o `verify-gate.sh` **shall** sair 5 e mostrar a orientação daquele marcador, igual à do texto pequeno (fixture negativa: 1 de revisão, 1 de governança) | `evidence/HOTFIX_CPF_MANTIDO/AT-008.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-008.log` |
| AT-009 | **If** a saída do comando do gate tem 300 KB ou mais, com o sinal no começo, **then** o `verify-gate.sh` **shall** dar o mesmo código da saída pequena: 2 para vermelho declarado com código 0; 0 para `contains:` satisfeito; 3 para inconclusivo declarado, 403 inesperado em `smoke` e ferramenta ausente; e **shall** dar 2, não 3, quando há ruído de ferramenta ausente junto de vermelho declarado (fixture por caso) | `evidence/HOTFIX_CPF_MANTIDO/AT-009.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-009.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-009.sabotagem.log` |
| AT-010 | **If** o gate reprova no código anterior com a falha do teste no começo de uma saída de 300 KB ou mais, **then** o `gate-baseline.sh` **shall** sair 0 com `RESULTADO: VERDE`, e **shall continue to** sair 3 quando a saída grande não tem sinal de asserção | `evidence/HOTFIX_CPF_MANTIDO/AT-010.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-010.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-010.sabotagem.log` |
| AT-011 | **If** há impressão digital neste computador, mas a linha da decisão não está mais no registro do projeto ou traz quem, quando ou motivo diferentes dos que foram gravados, **then** `cpf --exigir`, a foto de antes (`fronteira --snapshot`) e o `conferir` **shall** recusar e pedir a decisão de novo, sem gravar nada; e **if** uma decisão nova é gravada para o mesmo DEFINE, **then** the system **shall** manter as linhas anteriores do registro sem nenhuma mudança (fixture negativa: linha apagada, e cada um dos 3 campos trocado) | `evidence/HOTFIX_CPF_MANTIDO/AT-011.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-011.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-011.sabotagem.log` |
| AT-012 | **When** `manter-cpf` guarda a impressão digital, the system **shall** calculá-la com a função lenta PBKDF2-SHA256 da biblioteca padrão, com 600 mil repetições ou mais, gravar junto o número de repetições usado e dizer na tela onde o arquivo local está e que apagá-lo é seguro, porque só faz a pergunta voltar; **if** a entrada gravada declara menos repetições que o mínimo, **then** **shall** pedir a decisão de novo (fixture negativa: entrada com 1 repetição) | `evidence/HOTFIX_CPF_MANTIDO/AT-012.antes.log` | true | `evidence/HOTFIX_CPF_MANTIDO/AT-012.log` · `evidence/HOTFIX_CPF_MANTIDO/AT-012.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/HOTFIX_CPF_MANTIDO/GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

`/sdd-release` da F109. Push, tag e release só com autorização nova do Roberto.
