# BUILD REPORT: F41, custo da frente (s2: o total fecha e sub-linha zerada não sai)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s2) |
| **Date** | 2026-12-05 |
| **DEFINE** | [DEFINE_F41_CUSTO_DA_FRENTE.md](../features/DEFINE_F41_CUSTO_DA_FRENTE.md) (1.0, s2) |
| **DESIGN** | [DESIGN_F41_CUSTO_DA_FRENTE.md](../features/DESIGN_F41_CUSTO_DA_FRENTE.md) (1.0, s2) |
| **Status** | Complete |

---

## Summary

A s1 (v2.43.0) publicou o modelo por linha e o total da frente. O primeiro relatório real, o da própria F41, mostrou
dois defeitos, consertados aqui no `sdd/bin/custo-feature.sh`:

- **O total fecha com as linhas escritas:** o `**total**` é arredondado da soma exata e as fases são arredondadas
  cada uma; a diferença (no relatório da F41, −0.0001) agora sai numa `↳ arredondamento` logo abaixo do total, pela
  mesma regra G09 que a s1 usa nas fases. O `--frente` desse relatório fecha sem `sem modelo` e com "Fora da conta: 0".
- **Sub-linha zerada não sai:** `↳ modelo claude · ?` sem token, sem custo e sem `n/d` (mensagem sem uso) deixa de
  ser escrita.
- O relatório da F41 e o da frente F41 foram regenerados: mesmos números, sem as duas linhas.

Nenhum valor de linha, coluna ou exit mudou (AT-005 da s1).

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| leitor de Markdown por regex | LM-062 | ✔ tratado | o leitor do `--frente` não muda; o AT-011 roda o `--frente` sobre o relatório gravado de verdade |
| `MANIFEST.txt` | LM-037 | N.A. | nenhum arquivo novo |
| versão de skill nos testes | LM-061 | N.A. | nenhuma skill muda |

---

## Candidatos ao playbook

nenhum candidato nesta build

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 4 itens no manifest; 1 script, 1 teste, 2 docs |
| Recomendação | default |
| Decisão do usuário | fatia s2 da F41, trilha completa (Roberto, 05/12/2026) |
| Refatorar | ligado (a regra G09 virou a função `residuo()`, usada pelas fases e pelo total) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | evidência | o conserto nasceu como `F41S2_CUSTO_ARREDONDAMENTO` (ATs 001 e 002) antes de a trilha mandar fazer fatia s2 | revisar a evidência | evidência movida para a pasta da F41 como AT-011 e AT-012, com antes, depois e sabotagens refeitos |

---

## Files Created

| File | Verified |
|------|----------|
| — (nenhum arquivo novo) | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`; o `sdd/config.yaml` desta frente é local e só liga o fluxo autônomo)
tipos: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** exit 0 sobre o código de `82c84e4` (os commits seguintes, `91236af` e `62d7319`, só mudam documentos do SDD) — check-versions, publish-gate, `sdd/precos` fora do pacote, 27 testes da F41 em passada própria e 3.688 da suíte (10 pulados) · `evidence/F41_CUSTO_DA_FRENTE/GATE-s2.log`. Rodado pelo DEFINE da s1 arquivado (mesmo bloco Verify Gate do DEFINE da s2); uma tentativa anterior foi interrompida porque a doc mudou durante a execução e não conta.

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, testes e a doc do método; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-011 | linhas escritas que não somam o `**total**` ⇒ `↳ arredondamento` sob o total; o `--frente` fecha sem `sem modelo` e com "Fora da conta: 0" | `evidence/F41_CUSTO_DA_FRENTE/AT-011.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-011.log` |
| AT-012 | sub-linha `↳ modelo` sem token, custo nem `n/d` não sai | `evidence/F41_CUSTO_DA_FRENTE/AT-012.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-012.log` |

`Antes` = os testes da s2 rodando contra o código de `origin/main` (v2.43.0); `ANTES-s2.log` e `DEPOIS-s2.log` têm a
classe inteira. Sabotagens (`SABOTAGENS.log`, `AT-011.sabotagem.log`, `AT-012.sabotagem.log`): as 2 do DESIGN, pegas.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as 2 sabotagens e a revisão externa do código na Release.

---

## Advisor Ledger

Revisão adversarial do código da s2, 1 rodada (teto 3), ledger `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md`:

| Rodada | Achados | Decisão | Custo |
|---|---|---|---|
| 1 (`EXTERNAL_REVIEW_20261205-131412`) | — | sem resultado: o auditor falhou em 68 s (exit 67); refeita | US$ 0,0000 |
| 1 (`EXTERNAL_REVIEW_20261205-131637`, diff inteiro) | R1 MED (`sdd/config.yaml`, o mesmo R2 da s1) | rebatido com evidência; auditor DISAGREE_EVIDENCE; `sdd-fluxo loop` = PRONTO | US$ 0,0010 |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| — | N.A. | sem entrada, rede, segredo ou permissão nova |

---

## Final Status

Build completo: 3 testes novos (AT-011 e AT-012), vermelhos no código da v2.43.0; 2 sabotagens pegas; os 24 testes da
s1 e as suítes da F23 verdes. Verify Gate `--strict` verde (3.688 testes, 10 pulados).

---

## Next Step

**Ready for:** `/sdd-release F41_CUSTO_DA_FRENTE` (s2)
