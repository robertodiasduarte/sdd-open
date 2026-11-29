# F33 S1 — rodada no projeto privado (só leitura, só contagens)

Data: 2026-11-29. `bash sdd/bin/roadmap.sh estado|lint --raiz <privado> --fila <rascunho fora dos dois repositórios>`,
com uma fila de ensaio de uma frente só, sem feature no disco, e `corte: 2026-11-14` (a fase 4 da F15). Nenhum nome,
caminho ou domínio do privado entra aqui.

| Medida | Valor |
|---|---|
| `estado` | exit 0 · 0,37 s |
| `lint` | exit 0 · 11,0 s |
| Avisos do `lint` | 95: 60 features sem frente (a fila de ensaio não lista nenhuma) · 31 worktrees sem linha · 4 branches sem linha |
| Ignorados | 20 já na main · 26 anteriores ao corte · 4 consertos pequenos · 19 features anteriores ao corte |
| `git status --porcelain` antes e depois | 11 e 11 linhas (o que já estava sujo; nada gravado) |

Leitura: o tempo do `lint` vem de um `trilha.sh` por worktree sem linha (35); fica registrado, sem meta para o
privado (DEFINE, C7). As features do SDD antigo do privado, fora de `sdd/`, não são lidas (DESIGN, revisão R2).
