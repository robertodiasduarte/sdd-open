# DEFINE: F41 — Custo da frente (s4: fase com nome reservado e marcas no commit do custo)

> A s3 (v2.44.0) pôs o custo da frente no quadro, por fase e por modelo. A passada 5 da revisão dela deixou dois
> achados médios, que viraram pendência na ficha (`sdd/handoffs/HANDOFF_F41_CUSTO_DA_FRENTE.md`, R1 🐛 e R2 ✨). Decisão
> do Roberto em 06/12/2026: as duas viram a s4. Os DEFINEs da s1 a s3 (AT-001 a AT-023) estão em
> `sdd/archive/F41_CUSTO_DA_FRENTE/`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s4) |
| **Date** | 2026-12-06 |
| **Author** | define-agent (escopo decidido pelo Roberto em 06/12/2026: as duas pendências da s3) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

1. **Uma fase com o nome de uma linha fixa do relatório se mistura com ela (R1 🐛).** O `marca-fase.sh` aceita qualquer
   nome `^[a-z][a-z0-9-]{0,39}$` (`sdd/bin/marca-fase.sh:43`), e dois desses nomes são rótulos que o `custo-feature.sh`
   escreve por conta própria:
   - `total`: o `ler_fases()` guarda o estado "depois do `**total**`" na mesma variável que guarda o nome da fase
     (`atual = "total"`, `sdd/bin/custo-feature.sh:1197`). As `↳ modelo` de uma fase chamada `total` viram resíduo do total
     (l.1207), e a fase seguinte faz a feature inteira cair em `fora das fases` (l.1214).
   - `arredondamento`: no `--frente`, o `por_fase()` soma a fase `arredondamento` de um relatório na mesma linha
     `arredondamento` que guarda o que as fases não fecham (l.1277). As duas se misturam, e o `--quadro` passa a recusar
     a linha (`sdd/bin/custo-feature.sh:1556`).

   Nenhuma skill do método usa esses nomes; quem os usar à mão perde a divisão por fase sem nenhum aviso.
2. **A ordem de guardar as marcas está no lugar errado (R2 ✨).** O Encerramento da `sdd-release` diz para pôr
   `sdd/traces/{F}.jsonl` no commit do `CUSTO_{F}.md` só dentro do bloco **Custo da frente (F41)**
   (`.agents/skills/sdd-release/SKILL.md:465`), que vale só para projeto com a fila de frentes. Num projeto sem a fila, a
   ordem está só no fragmento `sdd/templates/fragments/MARCA_FASE.md`, citado de passagem. Um agente que segue só o
   SKILL.md deixa as marcas fora do git, e elas somem com a pasta da frente: o relatório não se refaz mais por fase.

## Target Users

- **Quem conduz uma frente e marca fases à mão:** precisa de recusa na hora, com o motivo, e não de um relatório
  que perde a divisão por fase sem dizer por quê.
- **Projeto sem a fila de frentes (aluno que ainda não usa o `sdd/ROADMAP.md`):** precisa que a `sdd-release` guarde as
  marcas do mesmo jeito.
- **A `sdd-release`:** grava o custo e commita as marcas.

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `marca-fase.sh` recusa as fases `total` e `arredondamento` (exit 64, nada gravado), com o motivo |
| **MUST** | `custo-feature.sh` nunca mistura uma fase de nome reservado com o total ou com o arredondamento: a marca vinda de um trace escrito à mão é ignorada, com uma linha em "Fora da conta"; o relatório que tiver uma linha de fase com esses nomes vai para `fora das fases` no `--frente` |
| **MUST** | O Encerramento da `sdd-release` diz, fora do bloco da frente, que `sdd/traces/{F}.jsonl` vai no commit do `CUSTO_{F}.md`, por nome, com ou sem a fila |
| **MUST NOT** | Mudar o relatório de uma feature sem marca de nome reservado, o `--frente`, o `--quadro` ou o JSON do quadro de hoje |

## Success Criteria

- `marca-fase.sh inicio total F` e `marca-fase.sh inicio arredondamento F` saem 64, e o trace não ganha linha.
- Um trace com uma marca `total` (escrita à mão) produz o mesmo relatório que o trace sem ela, mais a linha em
  "Fora da conta".
- Os 7 `CUSTO_FRENTE_<ID>.md` e os `CUSTO_<F>.md` do repositório saem iguais aos de hoje.
- Nas linhas do Encerramento da `sdd-release` anteriores ao bloco **Custo da frente (F41)**, o texto nomeia
  `sdd/traces/{F}.jsonl`.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-024 | Unwanted | **If** `marca-fase.sh inicio\|fim <fase> <F>` recebe a fase `total` ou `arredondamento`, **then** the system **shall** sair `64` com a mensagem "nome reservado" e não gravar nada no trace; qualquer outro nome no padrão de hoje continua gravado | test |
| AT-025 | Unwanted | **If** o trace de `<F>` tem uma marca de fase `total` ou `arredondamento` (escrita sem o `marca-fase.sh`), **then** `custo-feature.sh <F>` **shall** ignorar essa marca (o que caiu na janela dela conta onde contaria sem ela), escrever uma linha em "Fora da conta" com o número da linha do trace e o nome, e nunca escrever uma linha de fase com esse nome | test |
| AT-026 | Unwanted | **If** um `CUSTO_<F>.md` lido pelo `--frente` tem uma linha de topo `total` ou `arredondamento` (sem os asteriscos), **then** the system **shall** pôr a feature inteira em `fora das fases`, com a linha em "Fora da conta": a linha `fora das fases` leva exatamente o `**total**` daquela feature (pago e nominal, `n/d` e `<0.000001` mantidos, nunca zero), nada dela vai para o resíduo do total nem para a linha `arredondamento`, as linhas de fase mais a `arredondamento` somam exatamente o `**total**` do `## Por fase`, que é igual ao do `## Por modelo`, e o `--quadro` sobre esse `CUSTO_FRENTE_<ID>.md` sai `0` com `parcial: true` (G09) | test |
| AT-027 | Ubiquitous | **The system shall** dizer no Encerramento da `sdd-release`, antes do bloco **Custo da frente (F41)**, que `sdd/traces/{F}.jsonl` vai no commit do `CUSTO_{F}.md`, por nome, e que fora do git as marcas somem com a pasta da frente | test |
| AT-028 | Ubiquitous (continuidade) | **The system shall continue to** produzir os mesmos `CUSTO_<F>.md`, `CUSTO_FRENTE_<ID>.md`, `--quadro` e JSON do quadro que a v2.44.0 para traces e relatórios sem nome reservado (suítes da F23, F33 e F41 verdes; os `CUSTO_FRENTE_` do repositório passam pelo `--quadro` como hoje) | test |
| AT-029 | Ubiquitous | **The system shall** ter em `sdd/precos/` o `codex · gpt-6.1-sol` pelo preço da faixa mais cara da página oficial da OpenAI (entrada 4.00, saída 15.00, cache lido 0.20, cache gravado 10.00 por milhão de tokens), com o motivo "pior caso" no comentário da tabela, para o custo sair igual ou acima do real, nunca abaixo | test |

## Clarifications

### Session 2026-12-06

- Q (Roberto): as duas pendências viram fatia s4 ou ficam para outra frente? → A: "abra a s4 da F41 com as duas
  pendências".
- Q: renomear o rótulo `arredondamento` do relatório em vez de reservar o nome? → A: não; o rótulo já está nos
  `CUSTO_FRENTE_` publicados e no JSON do quadro (contrato da plataforma); reservar o nome muda só a entrada.
  Decisão desta sessão, pela regra MUST NOT acima.
- Q: o `custo-feature.sh` recusa o trace inteiro quando acha uma marca reservada? → A: não; ignora só a marca, como já
  faz com a marca fora do padrão, e diz em "Fora da conta". Recusar o trace apagaria a divisão das outras fases.
- Q (Roberto, 06/12/2026, durante a release): o preço do `gpt-6.1-sol`? → A: a página oficial publica 2.00 / 10.00, com
  faixa acima de 272 mil tokens (entrada e cache x2, saída x1,5); "mantenha o preço no pior cenário. melhor ter orçamento
  mais pessimista". Daí o AT-029: a faixa cara vale para todo pedido. Troca a decisão de 04/12 só para este modelo.
- Achado durante o Define: o `arredondamento` também colide (não só o `total` da revisão); entra no mesmo AT, porque
  é a mesma classe (nome de fase igual a um rótulo fixo do relatório).

### Session 2026-12-06 (governança)

- Revisor fresco (agente novo, só os 5 campos): REVISADO, 1 lacuna (G09), 1 já coberto (G12), 16 N.A., 2 na 2ª camada.
- G09 aplicada (Roberto): AT-026 reescrito (a feature de nome reservado fecha inteira em `fora das fases`, e o `--quadro` a aceita com `parcial: true`).
- Fronteira: só o relatório do revisor mudou.

### Segurança

- N.A. — nenhuma entrada nova: o `marca-fase.sh` passa a recusar mais nomes, e o `custo-feature.sh` passa a ignorar
  mais marcas; nada sai do computador que já não saía.

### Desempenho

N.A. — sem banco.

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f41_s4_fase_reservada.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test ! -e $P/sdd/precos && test ! -e $P/sdd/traces && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f41_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

AT-024 a AT-027 e AT-029 em `tests/test_f41_s4_fase_reservada.py`; AT-028 nas suítes existentes (`test_f23_*`, `test_f33_*`,
`test_f41_*`), todas no `discover` final.

## Out of Scope

- Renomear os rótulos do relatório (`**total**`, `arredondamento`, `sem fase`…).
- Preço por faixa de tamanho do prompt na tabela (mudaria o formato que os scripts da revisão leem); o `claude-haiku-5-5` segue fora.
- Os avisos de slot vazio da release (lint, landmines, drift, smokes).

## Constraints

- Bash 3.2 e Python 3.9 stdlib.
- Uma lista só de nomes reservados no `custo-feature.sh`, usada pelo leitor do trace e pelo `ler_fases()`; o
  `marca-fase.sh` (sem Python) repete os dois nomes, e um teste confere que as duas listas são iguais.

## Technical Context

| Attribute | Value | Notes |
|-----------|-------|-------|
| **Deployment Location** | `sdd/bin/marca-fase.sh`; `sdd/bin/custo-feature.sh`; `.agents/skills/sdd-release/SKILL.md` e `references/MODO_INICIANTE.md`; `sdd/templates/fragments/MARCA_FASE.md`; `tests/test_f41_s4_fase_reservada.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente seguir, sem prompt de runtime |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`; o domínio foi lido na s1 a s3) | — |
| **Investigação** | pulada — o comportamento que muda está citado com arquivo e linha no Problem Statement | — |
| **Governança** | GOVERNANCA_REVIEW_F41_CUSTO_DA_FRENTE.md · 1 aplicada · 0 recusadas · 0 adiadas | 2026-12-06 |
| **Segurança** | N.A. — nenhuma entrada nova; só recusa e ignora mais nomes | 2026-12-06 |
| **Desempenho** | N.A. — sem banco | 2026-12-06 |

## Assumptions

- Nenhum trace nem relatório do repositório usa as fases `total` ou `arredondamento` (conferido no Build com `grep`).

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | linhas citadas, dois nomes |
| Users | 3 | quem marca à mão, projeto sem fila, release |
| Goals | 3 | 3 MUST, 1 MUST NOT |
| Success | 3 | saídas e exits verificáveis |
| Scope | 3 | fora de escopo explícito |
| **Total** | **15/15** | |

## Open Questions

None - ready for Design.

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-06 | define-agent | s4: AT-024 a AT-028 |
| 1.1 | 2026-12-06 | define-agent | governança: G09 aplicada (AT-026 reescrito) |
| 1.2 | 2026-12-06 | define-agent | AT-029: preço do `gpt-6.1-sol` pelo pior caso (decisão do Roberto na release) |

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md` (s4).
