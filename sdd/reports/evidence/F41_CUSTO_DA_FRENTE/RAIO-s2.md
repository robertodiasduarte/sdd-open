# Raio de impacto — F41 s2

Superfície com contrato: o formato do `sdd/reports/CUSTO_<FEATURE>.md` gravado pelo `sdd/bin/custo-feature.sh`
(nova sub-linha `↳ arredondamento` logo abaixo do `**total**`; sub-linha `↳ modelo` toda zerada deixa de sair).

| Consumidor não modificado | arquivo:linha | Efeito | Prova |
|---|---|---|---|
| leitor do `--frente` (`ler_relatorio`) | `sdd/bin/custo-feature.sh:1015` | já aceita `↳ arredondamento` em qualquer posição e o soma como `— · arredondamento`: a frente passa a fechar | `test_s2_frente_sem_sem_modelo_nem_fora_da_conta` (AT-011) |
| `tests/test_f23_custo.py` (lista fixa das linhas) | `tests/test_f23_custo.py` | ignora as sub-linhas `↳` desde a s1 | Verify Gate da s2 verde (`GATE-s2.log`) |
| `sdd/bin/eval-revisores.sh` | `sdd/bin/eval-revisores.sh:86` | lê o custo do META da revisão, não o relatório | — |
| `sdd-release` (encerramento) | `.agents/skills/sdd-release/SKILL.md:461-466` | só roda o script e grava o arquivo; lê `Modelos sem preço:`, que não mudou | — |

Invariantes (`sdd/invariants.md`): nenhuma fala de custo nem de arredondamento. Nenhum consumidor quebrado.

Segurança (0c, lista fixa): N.A. — sem entrada, rede, segredo, permissão ou dado pessoal novo; o relatório continua só
com números.
