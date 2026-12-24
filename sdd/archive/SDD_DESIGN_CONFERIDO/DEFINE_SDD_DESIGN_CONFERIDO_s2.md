# DEFINE: SDD_DESIGN_CONFERIDO_s2 — fatia 2, classe no ledger e seções condicionais

> A s1 deu ao revisor do DESIGN 7 classes de defeito, mas a classe fica só na prosa da resposta: ninguém conta que tipo
> de defeito o Design mais deixa passar. Esta fatia põe a classe como **última** coluna do ledger da revisão, sem
> deslocar o que o `loop` lê, e faz o `eval-revisores.sh` contá-la; torna Agent Assignment, Configuration e
> Observability condicionais no template do DESIGN; manda a skill citar o padrão que já existe em vez de colá-lo; e
> fecha 4 pendências que a s1 deixou nos mesmos arquivos (texto do template sobre o `seguir design`, mensagem do lint
> no `seguir`, hash do DESIGN no META da revisão e 2 cópias antigas da regex de cerca). Escopo do plano v1.1
> (`sdd/anexos/F88/aprimoramento-sdd-design.md`, frente D4 e "Alinhamento da skill e do template", onda 2), com as 4
> decisões do Roberto de 22/12/2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO_s2 (frente F88, fatia 2) |
| **Código** | F88.1/s2 |
| **Date** | 2026-12-22 |
| **Author** | define-agent (Claude Opus 5.5), com as decisões do Roberto de 22/12/2026 |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O revisor do DESIGN escreve `classe: <nome>` em cada achado (`sdd/review/prompts/v2/reviewer-design.md:40`), mas o
ledger da revisão tem 7 colunas fixas e nenhuma é a classe (`sdd/templates/LEDGER_REVISAO_TEMPLATE.md:11`): a medida
que justificou as classes (plano, D4: "contar, frente a frente, quais defeitos o Design mais deixa passar") não existe.
Acrescentar a coluna exige cuidado com 4 leitores: o `loop` lê as 4 primeiras células por posição
(`sdd-fluxo.sh:372` e `:670`); o `ledger-revisao-lint.sh` exige exatamente 7 células e o cabeçalho do molde
(`:91`, `:272`, `:276`); o `eval-revisores.sh` descarta linha com outro número de células (`:408`); e o
`custo-feature.sh` **pula em silêncio** a linha que não tem 7 células (`:547`), o que tiraria rodadas e danos do custo
da frente sem nenhum aviso (achado do raio de impacto deste Define).

O template do DESIGN traz Agent Assignment, Configuration e Observability como seções fixas
(`sdd/templates/DESIGN_TEMPLATE.md:119`, `:230`, `:264`), sem passo na skill que as preencha (plano, seção 2.4): o
aluno preenche por obrigação ou deixa placeholder. A skill manda escrever snippet "pronto para copiar" mesmo quando o
padrão já existe no repositório (`.agents/skills/sdd-design/SKILL.md:193`).

Pendências da s1 (ledger da v2.66.0, avisos 6 e 7): o template ainda diz que o `seguir design` só olha a tabela do
Advisor Ledger (`DESIGN_TEMPLATE.md:274-278`) e que as Landmines vêm do "Step 4.5 do `/design`" (`:91`); o `seguir
design` reprova com "o DESIGN não passa no design-lint (saiu 1)" e descarta o que o lint disse (`sdd-fluxo.sh:907`); o
META da revisão não guarda qual versão do DESIGN o revisor leu (`adversarial-review.sh:1213`), então uma edição feita
entre a revisão e o `loop` sai carimbada como revisada; e 2 leituras do `sdd-fluxo.sh` ainda pulam bloco cercado com a
regex antiga (`:264`, o manifest do `review-design`; `:802`, o `## Advisor Ledger`), que fecha a cerca de 4 crases na
primeira linha de 3 e lê o que vem depois como texto do DESIGN.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| O mantenedor do método | decide o que melhorar na `sdd-design` e no revisor | não sabe que tipo de defeito o Design mais deixa passar: a classe se perde na prosa |
| Quem usa o método (aluno, com o agente) | roda `/sdd-design` e segue para o Build | preenche seções sem consumidor e cola código que já existe no repositório; quando o lint reprova no `seguir`, não vê o motivo |
| Quem retoma uma frente ou publica | roda o `seguir`, o `custo-feature` ou a `sdd-release` | uma edição do DESIGN depois da revisão passa como revisada; o custo perde linhas do ledger em silêncio |
| Quem usa a variante web (claude.ai, ChatGPT) | gera o DESIGN sem os scripts | o template web tem as mesmas seções fixas e o mesmo pedido de colar código |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | A classe do achado entra como última coluna do ledger da revisão (8ª), com os 7 nomes do revisor do DESIGN nas rodadas `D<n>` e `—` nas rodadas do código; ledgers de 7 colunas continuam válidos (D4) |
| **MUST** | O `loop`, o `seguir design`, a trava `revisao-design` da release e o `custo-feature.sh` dão o mesmo resultado num ledger antigo e no mesmo ledger com a coluna nova (aceite do plano) |
| **MUST** | O `eval-revisores.sh` conta, por frente, os achados das rodadas `D<n>` por classe (decisão do Roberto: a coluna nasce com leitor) |
| **MUST** | Agent Assignment, Configuration e Observability condicionais nos dois templates do DESIGN (preenchidas quando há consumidor, nunca removidas); Components e Integration Points sem mudança; a skill, no passo 5, manda citar o padrão que já existe |
| **MUST** | O META da revisão do DESIGN guarda o hash do DESIGN que o revisor leu, e o `loop --design` não conclui a rodada sem achado aplicado quando o DESIGN mudou depois da revisão (decisão do Roberto) |
| **MUST** | O `seguir design` mostra as linhas 🛑 do lint quando o DESIGN reprova |
| **MUST** | As 2 leituras do `sdd-fluxo.sh` com a regex antiga de cerca passam a usar a `sem_cerca` |
| **SHOULD** | Os textos do template sobre o `seguir design` (Advisor Ledger) e sobre a origem das Landmines descrevem o que o método faz hoje |
| **COULD** | — |

---

## Regras da fatia (decididas em 22/12)

**Coluna `classe` no ledger da revisão:**

- Cabeçalho novo: `| achado | sev | veredito | rodada | evidência | dano | revisão | classe |`. O cabeçalho antigo, de 7
  colunas, continua válido. Um ledger pode trazer os dois (o cabeçalho já se repete entre rodadas): cada linha de dados
  tem o número de células do cabeçalho que vale para ela.
- Valores: `premissa-sem-prova`, `at-sem-cobertura`, `verificacao-nao-roda`, `decisao-sem-alternativa`,
  `sem-recuperacao`, `contradiz-contexto`, `outro` (os 7 de `reviewer-design.md`), ou `—`.
- Linha de rodada `D<n>`: um dos 7 nomes, copiado da linha `classe:` do revisor; `—` quando o achado veio sem classe (o
  achado novo do auditor, `N<n>`, que não recebe o guia, ou o revisor que a omitiu). Linha de rodada numérica (revisão
  do código): só `—` (decisão do Roberto: a classe vale só nas rodadas do DESIGN).
- A lista dos 7 nomes tem uma fonte só; um teste compara a lista do lint e a do `eval-revisores.sh` com a do
  `reviewer-design.md`.
- Quem escreve: o agente que grava o ledger (passo 5c da `sdd-build`; passo da revisão na `sdd-design` e na entrada da
  `sdd-build`). O molde, o contrato `ledger_revisao` e as duas skills dizem como.

**Quem lê a classe:** o `eval-revisores.sh`, que passa a mostrar, por frente, quantos achados das rodadas `D<n>` caíram
em cada classe, com `sem classe` para `—` e para as linhas de 7 células. O resto do relatório não muda.

**Hash do DESIGN no META:** a revisão do DESIGN (`guia_revisor: design`) grava no META o hash do DESIGN dos `--paths`,
calculado como o `loop` calcula (o mesmo com fim de linha LF e CRLF). A revisão do código não ganha o campo. No `loop
--rodada D<n> --design`, quando a saída seria `PRONTO`, o META tem o hash, ele difere do DESIGN atual e a rodada não tem
nenhuma linha `APLICADA` no ledger, o `loop` não grava a conclusão e pede outra rodada (`CONTINUAR`, ou `BLOQUEADO` no
teto, como hoje). META sem o campo (revisão anterior a esta fatia) ou rodada com achado aplicado: como hoje.

**Template do DESIGN (os dois):** Agent Assignment, Configuration e Observability ficam no template com a regra
"preencha quando há quem leia (consumidor); sem consumidor, escreva `N.A. — <motivo>`". Components e Integration Points
não mudam. A seção `## Advisor Ledger` descreve a regra de hoje (a conclusão da revisão vai no ledger da revisão, com o
hash do DESIGN; a tabela no DESIGN fica para o modo web e a sessão nova sem pasta de revisão). A nota das Landmines
aponta o passo 4.5 da `sdd-design` e o `playbook-lint.sh --grep`. Nenhuma coluna nova no manifest.

**Skill, passo 5:** padrão que já existe é citado (`patterns/<x>.md §Esqueleto` ou `arquivo:linha`), não colado; snippet
só quando não há padrão. Vale também para `web/MODO_WEB.md` (passo 15 e o checklist, que hoje pede "copy-paste ready").

---

## Success Criteria

- [ ] Todos os ledgers de revisão deste repositório (`sdd/reviews/LEDGER_REVISAO_*.md` e
      `sdd/archive/*/LEDGER_REVISAO_*.md`) dão o mesmo exit no `ledger-revisao-lint.sh` antes e depois da mudança
- [ ] Para 4 ledgers de fixture (rodada do código com HIGH, rodada `D<n>` com HIGH aplicado, rodada `D<n>` sem achados
      com conclusão, ledger com os dois cabeçalhos), o `loop`, o `seguir design`, a `revisao-design` e o
      `custo-feature.sh` dão saída e exit iguais com 7 e com 8 colunas
- [ ] O `eval-revisores.sh` conta certo as 7 classes e o `sem classe` numa fixture com pelo menos 1 linha de cada
- [ ] 3 DESIGNs de fixture com as seções condicionais em `N.A. — <motivo>` passam no `design-lint.py`, e o `sdd-drive.sh`
      semeia o mesmo número de tarefas que o `**Total Files:**`
- [ ] 0 regressões na suíte inteira (F10, F19, F23, F23B3, F88 s1 e o `--self-test` do `sdd-fluxo.sh` em especial)
- [ ] A revisão do DESIGN desta própria fatia grava a classe na coluna nova (primeiro caso real)

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o ledger da revisão tem o cabeçalho com `classe` como 8ª coluna, `ledger-revisao-lint.sh` **shall** sair 0 com as linhas de 8 células cuja classe é um dos 7 nomes do revisor do DESIGN (rodada `D<n>`) ou `—`; e **shall continue to** dar o exit de hoje a todo ledger de 7 colunas deste repositório (`sdd/reviews/` e `sdd/archive/`) e sair 0 num ledger que traz o cabeçalho antigo numa rodada e o novo na seguinte | test |
| AT-002 | Unwanted | **If** uma linha do ledger tem número de células diferente do cabeçalho que vale para ela, classe fora dos 7 nomes e de `—`, ou classe diferente de `—` numa rodada numérica, **then** `ledger-revisao-lint.sh` **shall** sair 2 com `arquivo:linha` e o motivo; e a lista dos 7 nomes no lint e no `eval-revisores.sh` **shall** ser a mesma do `reviewer-design.md` (um teste compara) | test |
| AT-003 | Ubiquitous | The system **shall continue to** dar, num ledger de 7 colunas e no mesmo ledger com a coluna `classe` acrescentada no fim de cada linha e do cabeçalho, a mesma saída e o mesmo exit no `sdd-fluxo.sh loop --ledger` (rodada numérica e `D<n>`, com e sem `--design`), no `seguir design`, no `revisao-design` da release e na leitura da linha `concluída:` | test |
| AT-004 | Event-driven | **When** o `eval-revisores.sh` lê ledgers com a coluna `classe`, the system **shall** mostrar, por frente, quantos achados das rodadas `D<n>` caíram em cada classe, com `sem classe` para `—` e para as linhas de 7 células; e **shall continue to** dar os demais números do relatório iguais aos do mesmo ledger em 7 colunas | test |
| AT-005 | Unwanted | The `custo-feature.sh` **shall continue to** contar as mesmas pastas de revisão, rodadas e achados com dano num ledger de 7 colunas e no mesmo ledger com a coluna `classe` (nenhuma linha de 8 células é pulada); e, **if** uma linha de dados da tabela do ledger não tem 7 nem 8 células, **then** **shall** listá-la como fora da conta, com `arquivo:linha`, e dar o custo da revisão da frente como `n/d`, como já faz com o ledger ilegível (G12 da governança) | test |
| AT-006 | Ubiquitous | The system **shall** trazer, em `sdd/templates/DESIGN_TEMPLATE.md` e em `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md`, as seções Agent Assignment, Configuration e Observability com a regra de preencher quando há consumidor ou escrever `N.A. — <motivo>`, sem remover nenhuma, com Components e Integration Points como hoje; a nota de `## Advisor Ledger` com a conclusão no ledger da revisão (hash do DESIGN) e a nota das Landmines com o passo 4.5 da `sdd-design`; a `sdd-design` (passo 5 e `web/MODO_WEB.md`) **shall** mandar citar o padrão existente (`patterns/<x>.md §Esqueleto` ou `arquivo:linha`) em vez de colar; e um DESIGN de fixture com as 3 seções em `N.A. — <motivo>` **shall** passar no `design-lint.py`, com o `sdd-drive.sh` semeando o número do `**Total Files:**` | test |
| AT-007 | Ubiquitous | The system **shall** fazer o molde `LEDGER_REVISAO_TEMPLATE.md`, o contrato `ledger_revisao` de `sdd/WORKFLOW_CONTRACTS.yaml` e as instruções de gravar o ledger na `sdd-build` (passo 5c e entrada) e na `sdd-design` (passo da revisão) trazerem a coluna `classe` no fim, com a regra de onde copiá-la; e o exemplo do molde **shall** passar no `ledger-revisao-lint.sh` | test |
| AT-008 | Unwanted | **If** o `loop --rodada D<n> --design <DESIGN>` sairia `PRONTO`, o META da pasta da revisão tem o hash do DESIGN revisado, esse hash difere do DESIGN atual e a rodada não tem linha `APLICADA` no ledger, **then** o `loop` **shall** não gravar a linha `concluída:` e sair `CONTINUAR` (10), ou `BLOQUEADO` (20) no teto, com o motivo em palavras; **where** o META não tem o hash (revisão antiga) ou a rodada tem achado aplicado, **shall continue to** concluir como hoje; e **when** o `adversarial-review.sh` roda uma revisão do DESIGN, o META **shall** trazer o hash do DESIGN dos `--paths` (igual com LF e CRLF), e a revisão do código **shall** não trazê-lo | test |
| AT-009 | Unwanted | **If** o `design-lint.py` reprova o DESIGN dentro de `seguir design <DEFINE> build`, **then** o `seguir` **shall** sair 1 mostrando as linhas 🛑 que o lint imprimiu (não só o exit), com caminhos de barra normal também no Windows | test |
| AT-010 | Unwanted | **If** o DESIGN traz um `## File Manifest` ou um `## Advisor Ledger` falso dentro de bloco cercado (cerca de 4 ou mais crases com uma linha de 3 crases dentro, cerca com rótulo, ou cerca de tis), **then** o `review-design` e o `seguir design` **shall** ignorá-lo como a `sem_cerca` ignora, e **shall continue to** ler o manifest e o Advisor Ledger de fora da cerca como hoje | test |

N.A. considerados: **While** — nenhum estado contínuo (cada comando lê os arquivos e sai); **Where** — coberto no AT-008
(revisão antiga sem o hash, ou rodada com achado aplicado) e no AT-001/AT-002 (rodada `D<n>` ou numérica).

---

## Clarifications

### Session 2026-12-22

- [x] (escopo) Pendências da s1 que entram → as 4: texto do template sobre o `seguir design`, mensagem do lint no
      `seguir`, hash do DESIGN no META e as 2 cópias da regex de cerca (Roberto, pela recomendação: tocam os mesmos
      arquivos). Ficam fora o eval do Prompt 1 e a cronometragem manual (do mantenedor); integrado em Regras e AT-006,
      AT-008, AT-009, AT-010
- [x] (dados) Onde vale a classe → só nas rodadas do DESIGN (`D<n>`); as linhas da revisão do código levam `—` (Roberto,
      pela recomendação: a classe vem do próprio revisor, sem chute; contra aceito: a revisão do código fica sem a
      métrica); integrado em Regras e AT-002
- [x] (integrações) Quem lê a classe → o `eval-revisores.sh` conta por classe, por frente (Roberto, pela recomendação: a
      coluna nasce com leitor); integrado no AT-004
- [x] (edge cases) DESIGN mudou depois da revisão numa rodada sem achado aplicado → o `loop` não conclui e pede outra
      rodada (Roberto, pela recomendação; contra aceito: corrigir um erro de digitação depois da revisão custa mais uma
      rodada); integrado no AT-008
- [x] (dados) Achado novo do auditor (`N<n>`) numa rodada `D<n>` → classe `—`, porque o auditor não recebe o guia das
      classes; o revisor que omitir a classe também dá `—`, e o `eval-revisores.sh` os conta como `sem classe` (decisão
      do agente, seguindo a regra "sem chute" do Roberto; mudar o prompt do auditor ficaria fora desta fatia)
- [x] (integrações) `custo-feature.sh` entra no escopo → ele pula em silêncio a linha com ≠ 7 células
      (`custo-feature.sh:547`); sem o conserto, a coluna nova tiraria rodadas e danos do custo (decisão do agente, achado
      do raio de impacto); integrado no AT-005
- [x] (terminologia) Nome da feature → `SDD_DESIGN_CONFERIDO_s2`, com o `s` minúsculo que o `roadmap.sh codigo` lê
      (decisão do agente, como na s1)
- [x] (restrições) Linhas 274 a 278 citadas no pedido como do template web → são do `sdd/templates/DESIGN_TEMPLATE.md`
      (o web tem 199 linhas e diz só "Use only if a formal external design review occurred"); os dois templates recebem a
      nota nova (decisão do agente)

### Session 2026-12-22 (governança)

- [x] (governança) revisor fresco: REVISADO — 0 lacunas, 19 N.A., 1 na 2ª camada (G12, conciliação do custo); a 1ª tentativa falhou na fronteira por uma escrita desta sessão (o rastro do `verify-gate.sh`, rodado depois da foto de antes), e a 2ª, redespachada com os mesmos 5 campos, passou
- [x] (governança) contaminação: o revisor relatou ter recebido, além dos 5 campos, trechos da conversa do Define (as perguntas D2 e D3 e as respostas); revisou pelo arquivo do DEFINE
- [x] (governança) G12 (2ª camada) aplicado no AT-005: a linha de tabela do ledger com nem 7 nem 8 células deixa de sumir do custo em silêncio (decisão do agente: é a mesma linha de código, `custo-feature.sh:547`, que a fatia já muda)

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) S18 Instrução escondida em conteúdo externo — já atendido: o AT-011 da s1 (a cerca do material do revisor do DESIGN) segue na suíte, e a classe copiada da resposta do revisor só aceita os 7 nomes ou `—` (AT-002)
- [x] (segurança) S20 Agente com poder demais e sem teto — recusado: a fatia não dá ferramenta, credencial nem poder novo a agente nenhum; o loop fica mais restritivo (AT-008) e o teto de rodadas segue como hoje (Roberto, pela recomendação)
- [x] (segurança) S07 fora: a ficha é da stack web, e esta é bash e Python de linha de comando

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f88_s2_classe_condicionais.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && bash sdd/bin/sdd-fluxo.sh --self-test && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f88*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f88_s2_classe_condicionais.py`. O AT-001 e o
AT-002 rodam o `ledger-revisao-lint.sh` sobre ledgers de fixture e sobre todo ledger de `sdd/reviews/` e
`sdd/archive/` (o exit antes vem da `origin/main` gravada no teste); o AT-003 e o AT-005 geram, de cada ledger de
fixture, a versão de 8 colunas e comparam saída e exit do `sdd-fluxo.sh` (`loop`, `seguir design`, `revisao-design`) e
do `custo-feature.sh`; o AT-004 roda o `eval-revisores.sh` sobre uma fixture com as 7 classes e `sem classe`; o AT-006
confere os textos dos dois templates e da skill e passa a fixture de DESIGN com as seções em N.A. pelo `design-lint.py`
e pelo `sdd-drive.sh`; o AT-007 confere molde, contrato e skills e passa o exemplo do molde pelo lint; o AT-008 roda o
`loop` sobre pastas de revisão de fixture (META com e sem o hash) e monta o META de uma revisão do DESIGN sem chamar
modelo; o AT-009 roda o `seguir` com um DESIGN que o lint reprova, com o `relpath` do Windows imitado; o AT-010 roda o
`review-design` e o `seguir` sobre DESIGNs de fixture com a cerca falsa. O `test_f88_design_conferido.py` da s1, o
`RaioDoHeredocNoWindows` e as suítes F10, F19, F23 e F23B3 rodam no padrão `test_*.py`.

**Baseline vermelho:** antes do Build, `tests/test_f88_s2_classe_condicionais.py` não existe e o `cmd` sai ≠ 0 no
primeiro termo; com o arquivo e sem o código, o lint reprova a linha de 8 células (AT-001), o `custo-feature.sh` pula a
linha de 8 células e não lista a linha fora dos dois formatos (AT-005), o `eval-revisores.sh` não mostra a contagem por classe (AT-004), o `loop` conclui com o
DESIGN mudado (AT-008), o `seguir` mostra só "saiu 1" (AT-009) e a cerca de 4 crases deixa passar o Advisor Ledger falso
(AT-010).

---

## Out of Scope

- Seções novas de interfaces entre camadas, recuperação e premissas com origem (s3, frentes D5 e D6)
- Coluna nova, ou mudança de ordem, no File Manifest; remover a coluna `Agent` do manifest
- Classe nas rodadas da revisão do código; mudar os prompts do revisor do código ou do auditor para darem classe
- Mudar o `reviewer-design.md` (a lista dos 7 nomes é lida, não editada)
- O eval do Prompt 1 (revisão real do `reviewer-design` em 3 DESIGNs) e a cronometragem manual da conferência (do
  mantenedor)
- A leitura do `review_externo` com recuo livre no `adversarial-review.sh`; o aviso a mais do `eval-revisores.sh` numa
  rodada do DESIGN sem achados escrita só pela conclusão; o lint aceitar um ledger só com a conclusão (avisos da s1 que
  não estão na lista decidida)
- Converter os ledgers antigos para 8 colunas (continuam válidos como estão)
- Exigir no `design-lint.py` as seções condicionais, ou reprovar o `N.A.` nelas

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | O `loop` lê o ledger por posição (rodada na 4ª célula, `sdd-fluxo.sh:372` e `:670`): a coluna nova só no fim | AT-003 |
| Compatibilidade | Ledger de 7 colunas e DESIGN sem as seções condicionais preenchidas continuam válidos; META sem o hash continua valendo | AT-001, AT-003, AT-008 |
| Compatibilidade | A linha `concluída: rodada=D<n> design_sha256=…` da s1 continua lida pelo `seguir` e pela release | AT-003 |
| Compatibilidade | O `design-lint.py` lê o manifest pelo cabeçalho e o `sdd-drive.sh` o acha por `File`/`Arquivo`: as seções condicionais não mudam o manifest | AT-006 |
| Windows | O bash do Git for Windows trava ao gravar heredoc `<<'PY'` de ~65537 a ~65660 bytes: o `RaioDoHeredocNoWindows` reprova corpo entre 65000 e 66000. Hoje: `adversarial-review.sh` 66316, `sdd-drive.sh` 61011, `sdd-fluxo.sh` 43692, `eval-revisores.sh` 34376, `custo-feature.sh` 74966, `ledger-revisao-lint.sh` 13976. Tirar texto do `adversarial-review.sh` pode cair na faixa | Design mede cada corpo |
| Windows | Caminho em mensagem sai com `/` (o `os.path.relpath` devolve `\` no Windows); testado com o `relpath` imitado | AT-009 |
| Variante web | Toda mudança da `sdd-design` vale também para `web/MODO_WEB.md`, `web/assets/` e `web/references/` | AT-006 |
| Technical | bash 3.2 + Python 3.9 stdlib; saída UTF-8 e `\n` (LM-014, LM-015) | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/`, `sdd/bin/`, `sdd/templates/` e `sdd/WORKFLOW_CONTRACTS.yaml`; arquivo novo entra no `MANIFEST.txt` | Design lista o raio |
| Versão | `sdd-design` 2.17.0 e `sdd-build` 2.22.2 → próxima menor; versão do Open conferida com `git ls-remote --tags origin` (v2.68.0 no Define); `check-versions.py` no gate | Design lista as versões |
| Privacidade | Número medido no repositório RDD não entra em documento novo do Open | Build e notas da release |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/ledger-revisao-lint.sh`; `sdd/bin/eval-revisores.sh`; `sdd/bin/custo-feature.sh`; `sdd/bin/sdd-fluxo.sh` (`loop`, `seguir design`, `review-design`, leitura do Advisor Ledger); `sdd/bin/adversarial-review.sh` (META); `sdd/templates/LEDGER_REVISAO_TEMPLATE.md`; `sdd/templates/DESIGN_TEMPLATE.md`; `sdd/WORKFLOW_CONTRACTS.yaml`; `.agents/skills/sdd-design/` (SKILL, `web/MODO_WEB.md`, `web/assets/DESIGN_TEMPLATE.md`); `.agents/skills/sdd-build/SKILL.md`; docs do ledger (`docs/adversarial-review.md` e `docs/pt-BR/`); fixtures em `sdd/fixtures/`; `tests/test_f88_s2_classe_condicionais.py`; `MANIFEST.txt` | o Design fecha a lista pelo raio de impacto |
| **KB Domains** | nenhum | as bases de `sdd/kb/` tratam de outros domínios, nenhum deles o desta fatia |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | nenhum prompt muda: o `reviewer-design.md` é lido (a lista das 7 classes), não editado; o revisor já escreve `classe:` desde a s1, e o auditor fica como está (Out of Scope). Sinais: 1 forte (`**/prompts/**`) citado só como fonte da lista, sem edição |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` saiu `pular` |
| **Investigação** | pulada — o raio de impacto deste Define leu cada leitor e escritor do ledger com `arquivo:linha` (Problem Statement), e o diagnóstico da skill e do template está no anexo `sdd/anexos/F88/aprimoramento-sdd-design.md` (seção 2.4) | linhas conferidas contra a `origin/main` a03b002b |
| **Governança** | GOVERNANCA_REVIEW_SDD_DESIGN_CONFERIDO_s2.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-22 — 0 lacunas; G12 da 2ª camada levado ao AT-005 |
| **Segurança** | 0 aplicados · 1 recusado (S20) · 0 adiados | 2026-12-22 — gatilho ia; S18 já atendido (AT-011 da s1, AT-002) |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco | 2026-12-22 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-22 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-22 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Os 4 leitores de código do ledger são `sdd-fluxo.sh`, `ledger-revisao-lint.sh`, `eval-revisores.sh` e `custo-feature.sh` | um leitor esquecido perde linhas de 8 células em silêncio | [ ] grep de `LEDGER_REVISAO` em `sdd/bin` neste Define; o Design refaz o raio nas skills, docs, variante web e testes |
| A-002 | O revisor do DESIGN escreve `classe:` em todo achado, como o `reviewer-design.md` pede | muitas linhas `D<n>` com `—`, e a contagem fica pobre | [ ] a revisão do DESIGN desta fatia é o primeiro caso real |
| A-003 | O hash que o `adversarial-review.sh` grava no META é calculado como o do `loop` | o `loop` acusa mudança que não houve e pede rodada sem motivo | [ ] AT-008 compara os dois sobre o mesmo DESIGN com LF e CRLF |
| A-004 | Um DESIGN com as 3 seções em `N.A. — <motivo>` não esbarra na regra de placeholder do lint | o template novo ensinaria a escrever um DESIGN que o lint reprova | [ ] AT-006 passa a fixture pelo lint |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | cada leitor do ledger e cada pendência com `arquivo:linha` |
| Users | 3 | mantenedor, aluno, quem retoma ou publica, variante web |
| Goals | 3 | D4, seções condicionais e as 4 pendências com aceite em comando |
| Success | 2 | contagens verificáveis; o primeiro caso real da classe é uma medida só |
| Scope | 3 | s3 e os avisos fora da lista nomeados |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-22 | define-agent | Versão inicial, com as 4 decisões do Roberto de 22/12 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s2.md`
