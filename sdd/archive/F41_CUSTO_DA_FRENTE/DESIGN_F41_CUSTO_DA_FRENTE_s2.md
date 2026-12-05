# DESIGN: F41 — Custo da frente (s2: o total fecha e sub-linha zerada não sai)

> Fatia s2 da F41. O DESIGN da s1 (Decisions 1 a 8) está em
> `sdd/archive/F41_CUSTO_DA_FRENTE/DESIGN_F41_CUSTO_DA_FRENTE.md`; esta fatia estende a Decision 2 da s1 (arredondar
> uma vez, na escrita, e mostrar o resíduo) e a escrita das sub-linhas da Decision 1.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s2) |
| **Date** | 2026-12-05 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F41_CUSTO_DA_FRENTE.md](./DEFINE_F41_CUSTO_DA_FRENTE.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
modo_feature()
  fases, sem fase, revisão ──► linha escrita + linhas_modelo()  ──► ↳ modelo … (menos as zeradas) + ↳ arredondamento
  **total** (soma exata, arredondada 1×) ──► residuo(total, [fases, sem fase, revisão]) ──► ↳ arredondamento do total
modo_frente() / ler_relatorio()   (sem mudança)
  soma ↳ modelo + todas as ↳ arredondamento  ==  **total**   ⇒  sem "sem modelo", Fora da conta: 0
```

---

## Components

| Componente | Mudança |
|---|---|
| `residuo(conta, partes)` (nova) | a regra G09 da s1, extraída de `linhas_modelo()`: a sub-linha `↳ arredondamento` quando as parcelas escritas não somam a linha escrita; linha toda `n/d` sem resíduo |
| `zerada(c)` (nova) | conta sem token, sem pago, sem nominal e sem `n/d` |
| `linhas_modelo()` | pula a sub-linha zerada; usa `residuo()` |
| `modo_feature()` | depois do `**total**`, `residuo(total, fases + [sem fase, revisão])` |

---

## Key Decisions

### Decision 1: O resíduo do total, não um total novo

**Context:** o `**total**` arredonda a soma exata; as fases escritas podem somar 0.0001 a mais ou a menos.

**Choice:** uma `↳ arredondamento` logo abaixo do `**total**`, com `total escrito − soma das linhas escritas` (fases,
`sem fase`, `revisão`; as `↳ papel` ficam fora, como já ficam do total), pela mesma função das fases.

**Rationale:** o AT-005 da s1 fixa o valor do total; a s1 já resolve o mesmo problema nas fases com o resíduo; o
`ler_relatorio()` do `--frente` já soma toda `↳ arredondamento` como parte, então a frente fecha sem mudar o leitor.

**Alternatives Rejected:**
1. Total = soma das linhas escritas — rejeitada: muda o valor do total (AT-005) e acumula erro de arredondamento.
2. O `--frente` tratar a diferença como arredondamento — rejeitada: esconderia um relatório que de fato não fecha.

**Consequences:** relatório gravado antes da s2 continua mostrando `sem modelo` no `--frente` até ser regenerado; o
da F41 é regenerado nesta fatia.

### Decision 2: Sub-linha zerada não sai

**Context:** mensagem sem modelo e sem uso vira `↳ modelo claude · ?` com zero em tudo.

**Choice:** `linhas_modelo()` não escreve a sub-linha cuja conta não tem token, pago, nominal nem `n/d`. A conta
continua em `por_modelo` (o resíduo e o aviso `⚠️ Sessão fora da pasta` não mudam).

**Rationale:** a linha não soma nada e parece modelo desconhecido com custo. Sub-linha com `n/d` ou com tokens (ex.:
`claude · ?` de modelo fora do molde, teste da s1) continua saindo.

**Alternatives Rejected:**
1. Filtrar no leitor da sessão — rejeitada: o leitor não sabe o que a linha vai mostrar, e a mensagem pode ter tempo
   ativo que conta.

**Consequences:** nenhuma soma muda.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f41_custo_da_frente.py` | Modify | classe `S2Arredondamento`: AT-011 e AT-012, escritos antes do conserto | (general) | None |
| 2 | `sdd/bin/custo-feature.sh` | Modify | Decisions 1 e 2 | (general) | 1 |
| 3 | `docs/adversarial-review.md` | Modify | uma frase: resíduo do total e sub-linha zerada | (general) | 2 |
| 4 | `docs/pt-BR/adversarial-review.md` | Modify | idem, em português | (general) | 2 |

**Total Files:** 4

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---|---|---|---|
| Leitor de Markdown por regex cresce um caso por vez | LM-062 | ✔ tratado | o leitor do `--frente` não muda: a sub-linha nova usa o rótulo `↳ arredondamento` que ele já aceita; o teste do AT-011 roda o `--frente` sobre o relatório gravado de verdade |
| Arquivo novo sem linha no `MANIFEST.txt` | LM-037 | N.A. | nenhum arquivo novo |
| Versão de skill subida quebra teste que fixa o número | LM-061 | N.A. | nenhuma skill muda |

---

## Contrato de aceite

| # | Alvo | Classe | Proposta (resumo) | Decisão | Aplicado em |
|---|------|--------|-------------------|---------|-------------|
| — | — | — | — | — | — |

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 4 | script e texto do próprio pacote |

---

## Code Patterns

candidato a pattern: nenhum.

---

## Segurança

N.A.: sem entrada, rede, segredo ou permissão nova.

## Desempenho

N.A.: uma soma a mais por relatório.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-011 e AT-012, contra o script de verdade e sessões de fixture | `tests/test_f41_custo_da_frente.py` | `python3 -B -m unittest` | vermelhos no código da v2.43.0 |
| Regressão | AT-001 a AT-010 e as suítes da F23 | `tests/test_f41_*.py`, `tests/test_f23*.py` | idem | verdes sem mudança |

Caso-chave: 1000 tokens de modelo-a a 100,05/M = 0,10005, escrito 0.1000; uma mensagem em `define` e outra em
`design` ⇒ fases 0.1000 + 0.1000, total 0.2001, resíduo do total 0.0001.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-011` | `sdd/bin/custo-feature.sh` | `linhas.extend(residuo(total, [contas[f] for f in ordem] + [sem_fase, rev]))` | `pass` | o total volta a não fechar e o `--frente` mostra `sem modelo` e "Fora da conta: 1" |
| `AT-012` | `sdd/bin/custo-feature.sh` | `        if not zerada(por_modelo[(ag, mod)]):` | `        if True:` | a sub-linha `↳ modelo claude · ?` zerada volta |

---

## Advisor Ledger

Fatia sem arquivo novo; a revisão adversarial do código é a da release (rodadas no
`sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md` da s2).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-05 | design-agent | s2: Decisions 1 e 2 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F41_CUSTO_DA_FRENTE.md` (s2).
