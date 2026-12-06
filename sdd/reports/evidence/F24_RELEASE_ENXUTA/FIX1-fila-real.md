# FIX1 — conferência das entradas de uma fila real (projeto consumidor)

Prova feita em um projeto consumidor real, cujo `.gitignore` barra `*.log` fora de `sdd/reports/evidence/`, com entradas
na fila da curadoria publicadas ao longo de vários lotes que as recusaram todas pelo mesmo motivo. As entradas foram
conferidas numa cópia limpa e descartável da branch padrão (`git worktree add --detach`), só leitura, com
`--conferir-entrada <entrada> sdd/playbook.md --inv sdd/invariants.md`. Repositório público: sem nomes de frente e sem os
números medidos no projeto privado (eles ficam no relatório da sessão, não aqui).

## Resultado

| Script | Entradas de nome válido | Resultado |
|---|---|---|
| antes do conserto (a `main` na época) | todas | quase todas recusadas: "N impressão(ões) a mais e 0 a menos" (a maioria) e, numa só, também impressões "a menos" |
| com o conserto, 1ª parte (arquivo citado e ausente) | todas | as recusas por log ausente somem; sobram as que dependem da sugestão |
| com o conserto completo | todas | todas conferidas, nenhuma recusada |

As entradas que já passavam antes continuam passando, uma a uma: a prova compara a saída de cada entrada nos dois
scripts. Uma pasta da fila tem nome fora do formato `<AAAAMMDDTHHMMSSZ>`: dá erro de uso (exit 64) nos dois scripts e não
é recusa de conferência. A prova foi repetida sobre a `main` de 06/12/2026 (script desta branch), com o projeto
consumidor intacto (`status`, `HEAD` e lista de worktrees iguais antes e depois).

## As duas causas

Causa 1 (a maioria das entradas): os logs `AVAL*-*.log` iam para a pasta da entrada, mas o `.gitignore` do projeto barra
`*.log` fora de `sdd/reports/evidence/`; o commit de papel saía sem eles e o lote, noutra pasta, refazia a colheita sem as
linhas que só eles provavam. Numa entrada, as linhas sem prova eram em sua maior parte sugestões, mais uma linha de outro
tipo citando o mesmo log.

Causa 2 (as demais): a linha `SUGESTAO mordeu?` sai dos termos `sup:` do playbook de agora; lição nova ou termo trocado
depois da publicação muda a sugestão de um documento que a entrada tem (um termo novo gera impressões a menos; um termo
removido, a mais).
