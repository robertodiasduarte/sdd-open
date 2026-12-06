# BUILD REPORT: F41, custo da frente (s4: fase com nome reservado e marcas no commit do custo)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s4) |
| **Date** | 2026-12-06 |
| **DEFINE** | [DEFINE_F41_CUSTO_DA_FRENTE.md](../features/DEFINE_F41_CUSTO_DA_FRENTE.md) (1.1, s4) |
| **DESIGN** | [DESIGN_F41_CUSTO_DA_FRENTE.md](../features/DESIGN_F41_CUSTO_DA_FRENTE.md) (1.0, s4) |
| **Status** | Complete |

---

## Summary

A s4 fecha as duas pendências da revisão da s3 (R1 🐛 e R2 ✨ da ficha):

- **`total` e `arredondamento` são nomes reservados.** O `marca-fase.sh` os recusa (exit 64, "nome reservado", nada
  gravado). O `custo-feature.sh` tem a mesma lista em `FASES_RESERVADAS`, e um teste confere que as duas são iguais.
  Com ela, uma marca reservada escrita à mão no trace é ignorada: o que caiu na janela dela conta onde contaria sem
  ela, e uma linha em "Fora da conta" diz qual marca foi. No `--frente`, um relatório com uma linha de topo reservada
  vai inteiro para `fora das fases`, levando o `**total**` dele com o `n/d`. A soma continua fechando, e o `--quadro` o
  aceita como `parcial` (G09). O estado "depois do `**total**`" do `ler_fases()` passou a ser um objeto sentinela, não
  a string `"total"`.
- **A ordem de commitar as marcas está na frase do custo da feature.** O Encerramento da `sdd-release` diz, antes do
  bloco da frente, que o `CUSTO_{F}.md` vai no commit de papel junto com `sdd/traces/{F}.jsonl`, por nome, com ou sem
  a fila. O bloco da frente só cita o mesmo commit. A `sdd-release` foi para a 2.28.1, e o fragmento `MARCA_FASE.md`
  diz quais são os nomes reservados.

Nada muda para trace ou relatório sem nome reservado: o `--frente` das 7 frentes reais sai igual, byte a byte, ao da
v2.44.0, e os 7 `CUSTO_FRENTE_` passam pelo `--quadro` (`AT-028.log`).

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | `tests/test_f41_s4_fase_reservada.py` entrou no `MANIFEST.txt` |
| versão de skill nos testes | LM-061 | ✔ tratado | sdd-release 2.28.1: os números fixados em 9 testes e no `MODO_INICIANTE.md` subiram junto |
| leitor de Markdown por regex | LM-062 | ✔ tratado | uma lista só de nomes reservados, conferida contra a do `marca-fase.sh` (`test_at024_uma_lista_so`) |
| `subprocess` em modo texto | LM-014 | ✔ tratado (no gate) | o teste novo rodava o `marca-fase.sh` sem `encoding`; o `test_windows` pegou no 1º gate (`GATE-s4-vermelho.log`) |

---

## Candidatos ao playbook

| Candidato | Por quê |
|---|---|
| — | nenhum novo: a lista única de nomes é a mesma lição da LM-062 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 7 itens no manifest; 2 scripts, 1 skill, 1 fragmento, 1 teste novo, 9 testes com versão fixada |
| Recomendação | default |
| Decisão do usuário | fatia s4 da F41 com as duas pendências, até o OK da release (Roberto, 06/12/2026) |
| Refatorar | ligado (o sentinela do `ler_fases()`) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | sabotagens | o DESIGN listava uma sabotagem que voltava o sentinela para `"total"`; com a recusa do nome reservado na frente dele, esse mutante não muda comportamento (o sentinela é defesa em profundidade) | trocar por uma sabotagem do texto da release (AT-027) | 5 sabotagens: AT-024, AT-025, AT-026, AT-026-G09 e AT-027 |
| 3 | raio de impacto (release, 0b) | o DESIGN não listava o item 16 da `sdd-release` (commit de papel, lista fechada, antes do Encerramento), que a frase nova contradizia | consertar antes do OK | o item 16 grava e nomeia o custo e as marcas; teste novo no AT-027, vermelho antes (`RAIO-S4.antes.log` → `RAIO-S4.log`, `RAIO-s4.md`); commit `1a70fcc` |
| 4 | preço do `gpt-6.1-sol` | durante a release, o Roberto decidiu o preço pelo pior caso (antes: fora da tabela, `n/d`) | aplicar | AT-029; `sdd/precos/` com a linha `codex`; o teste da tabela real (`test_f41_custo_da_frente`) aceita essa linha; a 3ª rodada da revisão e o gate refeitos |
| 2 | Verify Gate | o 1º gate saiu vermelho: 1 falha em 3.717 testes, no `test_windows` (LM-014), porque o teste novo chamava o `subprocess` sem `encoding` | consertar o teste | `GATE-s4-vermelho.log`; commit `cb21e8e`; gate refeito em `GATE-s4.log` (3.719 testes, 10 pulados, exit 0, sobre `5bd8f7b`) |

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f41_s4_fase_reservada.py` (9 testes) | ✅ |
| `sdd/reviews/GOVERNANCA_REVIEW_F41_CUSTO_DA_FRENTE.md` | ✅ |
| `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md` (s4) | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`; o `sdd/config.yaml` desta frente é local)
tipos: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** sobre o código final (`5bd8f7b`). Ele roda o
check-versions, o publish-gate e a conferência de que `sdd/precos` e `sdd/traces` ficam fora do pacote. Depois roda os
testes da F41 numa passada própria e a suíte inteira. Resultado em `evidence/F41_CUSTO_DA_FRENTE/GATE-s4.log`.

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e fragmento do método; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-024 | `marca-fase.sh` recusa `total` e `arredondamento` (exit 64, nada gravado); outro nome continua gravado; uma lista só | `evidence/F41_CUSTO_DA_FRENTE/AT-024.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-024.log` |
| AT-025 | marca reservada no trace ignorada, dita em "Fora da conta", nunca linha de fase | `evidence/F41_CUSTO_DA_FRENTE/AT-025.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-025.log` |
| AT-026 | relatório com linha reservada ⇒ feature inteira em `fora das fases` com o total dela; soma fecha; `--quadro` 0 com `parcial` (G09) | `evidence/F41_CUSTO_DA_FRENTE/AT-026.antes.log` (vermelho; o controle já passava) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-026.log` |
| AT-027 | ordem de commitar `sdd/traces/{F}.jsonl` no Encerramento, fora do bloco da frente | `evidence/F41_CUSTO_DA_FRENTE/AT-027.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-027.log` |
| AT-028 | continuidade: `--frente` das 7 frentes igual à v2.44.0; `--quadro` dos 7 `CUSTO_FRENTE_`; suítes | `evidence/F41_CUSTO_DA_FRENTE/AT-028.antes.log` (verde: continuidade) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-028.log` |
| AT-029 | `codex · gpt-6.1-sol` em `sdd/precos/` pela faixa cara (4.00 / 15.00; cache 0.20 / 10.00) | `evidence/F41_CUSTO_DA_FRENTE/AT-029.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-029.log` |

`Antes` = os testes da s4 rodando contra o código de `origin/main` (`43b8429`), uma classe por AT. Sabotagens:
`AT-024.sabotagem.log`, `AT-025.sabotagem.log`, `AT-026.sabotagem.log`, `AT-026-G09.sabotagem.log` (o mutante da G09:
pular a feature reservada no `## Por fase`) e `AT-027.sabotagem.log`, todas pegas.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele ficam as 5 sabotagens e a revisão externa do código.

---

## Advisor Ledger

Revisão adversarial do código da s4, ledger `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md`:

| Rodada | Achados | Decisão | Custo |
|---|---|---|---|
| 1 (`EXTERNAL_REVIEW_20261206-081535`) | R1 MED, N1 MED (auditor) | os dois sobre o `sdd/config.yaml` local, não rastreado: rebatidas com evidência; `sdd-fluxo loop` = PRONTO | US$ 0,0044 |
| 2 (`EXTERNAL_REVIEW_20261206-092637`, código depois do conserto do raio) | R1 MED | o mesmo `sdd/config.yaml` local: rebatida com evidência; `sdd-fluxo loop` = PRONTO | US$ 0,0128 |
| 3 (`EXTERNAL_REVIEW_20261206-093929`, depois do preço do `gpt-6.1-sol`) | R1 MED, N1 MED (auditor) | R1, o mesmo arquivo local; N1, número da linha do trace no AT-025 (a fixture regrava o trace a cada chamada): rebatidas com evidência; `sdd-fluxo loop` = PRONTO | US$ 0,0013 |

O revisor `codex` está incluído na assinatura. O custo é só o do auditor: US$ 0,0185 nas 3 rodadas.

---

## Segurança

N.A. (DEFINE): nenhuma entrada nova; o `marca-fase.sh` só recusa mais nomes.

---

## Final Status

Build completo: 9 testes novos (AT-024 a AT-027 e AT-029), vermelhos no código de `origin/main`, e 5 sabotagens pegas. O
`--frente` das frentes reais sai igual ao da v2.44.0. O raio de impacto da release achou o item 16 da `sdd-release` em
contradição com a frase nova, consertado antes do OK. A revisão externa fechou PRONTO nas rodadas 1 a 3.

---

## Next Step

**Ready for:** `/sdd-release F41_CUSTO_DA_FRENTE` (s4)
