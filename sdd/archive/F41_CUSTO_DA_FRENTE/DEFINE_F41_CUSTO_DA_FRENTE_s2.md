# DEFINE: F41 — Custo da frente (s2: o total fecha e sub-linha zerada não sai)

> A s1 (v2.43.0) pôs o modelo em cada linha do custo e somou a frente. No primeiro relatório real, o da própria F41,
> apareceram dois defeitos: o `**total**` ficou US$ 0,0001 abaixo da soma das fases escritas, e o `--frente` jogou a
> diferença numa linha `sem modelo` de −0.0001 com "Fora da conta: 1"; e saiu uma sub-linha `↳ modelo claude · ?`
> toda zerada. Pedido do Roberto em 05/12/2026: consertar os dois, como fatia s2 da F41. O DEFINE da s1 está em
> `sdd/archive/F41_CUSTO_DA_FRENTE/DEFINE_F41_CUSTO_DA_FRENTE.md` (AT-001 a AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s2) |
| **Date** | 2026-12-05 |
| **Author** | define-agent (pedido do Roberto em 05/12/2026; trilha completa pelo `trilha.sh`) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

1. **O total não fecha com as linhas escritas.** O `custo-feature.sh` soma as fases em decimal exato e arredonda o
   `**total**` uma vez. Cada fase também é arredondada na escrita, então a soma das fases escritas pode diferir do total
   escrito. A `↳ arredondamento` da s1 (G09) só fecha cada fase com os seus modelos, não o total com as fases. No
   relatório da F41: fases somam 23.0130, total 23.0129. O `--frente`, que soma as sub-linhas, acha 23.0130 e põe
   −0.0001 em `— · sem modelo`, linha que o DESIGN da s1 reservou para relatório anterior à F41, e conta "Fora da
   conta: 1" num relatório que não tem nada fora da conta.
2. **Sub-linha toda zerada.** Mensagem de sessão sem modelo e sem uso (ex.: mensagem sintética do agente) vira
   `↳ modelo claude · ?` com zero em tudo: uma linha que não informa nada e parece modelo desconhecido com custo.

## Target Users

- Quem lê o custo da feature e da frente: espera que as linhas somem o total sem resíduo inexplicado.
- A `sdd-release`: grava a linha da ficha e cita o "Fora da conta".

## Goals

- MUST: o `**total**` do relatório da feature fecha com as linhas escritas (fases, `sem fase`, `revisão`) pela mesma
  regra G09; o `--frente` de um relatório da s2 não tem `sem modelo` nem "Fora da conta".
- MUST: sub-linha `↳ modelo` sem token, sem dinheiro e sem `n/d` não é escrita.
- MUST NOT: mudar o valor de nenhuma linha, exit ou coluna (AT-005 da s1 continua valendo).

## Success Criteria

- O relatório da F41 regenerado tem os mesmos números, sem `claude · ?`, com `↳ arredondamento` −0.0001 sob o total;
  a frente F41 sai sem `sem modelo` e com "Fora da conta: 0".

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-011 | Unwanted | **If** as linhas escritas de fase, `sem fase` e `revisão` não somam o `**total**` escrito (pago ou nominal), **then** the system **shall** escrever logo abaixo do `**total**` uma sub-linha `↳ arredondamento` com a diferença, no mesmo molde da s1 (fora do total, `<0.000001` nunca zero, linha toda `n/d` sem resíduo), e o `--frente` desse relatório **shall** fechar sem linha `sem modelo` e com `Fora da conta: 0.` | test |
| AT-012 | Unwanted | **If** uma sub-linha `↳ modelo` não tem token, custo nem `n/d`, **then** the system **shall** omiti-la, mantendo as outras sub-linhas, a `↳ arredondamento` da linha e o aviso `⚠️ Sessão fora da pasta` (que olha as mensagens, não as sub-linhas) | test |

N.A. considerados: **While**, **Where**, **Event-driven** e **Ubiquitous** novos — a s2 só corrige a escrita de duas
sub-linhas; o resto continua no AT-005 da s1.

## Clarifications

### Session 2026-12-05

- Q: Corrigir o total (somar as linhas escritas) ou mostrar o resíduo? → A: mostrar o resíduo. O total continua o
  arredondamento da soma exata (AT-005 da s1: mesmos valores); o resíduo é a regra G09 que a s1 já usa nas fases.
- Q: O `--frente` passa a tolerar relatório antigo com a diferença? → A: não. Relatório da s1 com o defeito continua
  mostrando `sem modelo` (é honesto); o da F41 é regenerado com a s2.
- Q: Trilha? → A: completa (o `trilha.sh` contou 5 arquivos); o Roberto escolheu fatia s2 da F41.

### Segurança

Sem superfície nova: nenhuma entrada, rede, segredo ou permissão. S-checklist N.A.

### Desempenho

Uma soma a mais por relatório. N.A.

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f41_custo_da_frente.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test ! -e $P/sdd/precos && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f41_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

## Out of Scope

- Mudar o valor do `**total**` ou de qualquer linha de fase.
- Reescrever relatórios de outras features (só o da F41, que é desta frente).
- Preço do `codex · gpt-6.1-sol` (pendência da s1, depende de preço oficial publicado).

## Constraints

- Só `sdd/bin/custo-feature.sh`, o teste da F41 e a doc do custo (EN e PT). Bash 3.2 e Python 3.9 stdlib.

## Technical Context

- `linhas_modelo()` e a escrita do `**total**` em `modo_feature()`; o leitor `ler_relatorio()` do `--frente` já
  aceita `↳ arredondamento` em qualquer posição e a soma como parte (`— · arredondamento`).

## Assumptions

- A mensagem sem uso que gerou o `claude · ?` não tem custo: omitir a sub-linha não muda nenhuma soma.

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | os dois defeitos com o número real |
| Users | 3 | leitor do custo e a release |
| Goals | 3 | dois MUST e um MUST NOT |
| Success | 3 | o relatório da F41 regenerado |
| Scope | 3 | uma função e a linha do total |
| **Total** | **15/15** | |

## Open Questions

None - ready for Design.

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-05 | define-agent | s2: AT-011 e AT-012 |

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md` (s2).
