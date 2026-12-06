# Custo da frente — F33

> Gerado por `sdd/bin/custo-feature.sh --frente F33` em 2026-12-05 18:59 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| F33_ROADMAP | 491967 | 440188 | 76917469 | 702909 | 0.4545 | 27.6372 |
| F33S2_ROADMAP_LIGACAO | 1032149 | 515360 | 115093744 | 1020787 | 0.3980 + n/d | 40.1827 + n/d |
| F33S3_ROADMAP_QUADRO | 638065 | 396228 | 88257607 | 1445107 | 0.2567 | 38.8185 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 40 | 17376 | 3255815 | 116955 | 0.0000 | 1.9345 |
| ↳ modelo claude · claude-opus-5-5 | 40 | 17376 | 3255815 | 116955 | 0.0000 | 1.9345 |
| design | 70 | 78863 | 7538259 | 199161 | 0.0000 | 4.6785 |
| ↳ modelo claude · claude-opus-5-5 | 70 | 78863 | 7538259 | 199161 | 0.0000 | 4.6785 |
| build | 178 | 91347 | 26293949 | 232361 | 0.0000 | 8.9453 |
| ↳ modelo claude · claude-opus-5-5 | 178 | 91347 | 26293949 | 232361 | 0.0000 | 8.9453 |
| release | 140 | 42610 | 31817190 | 64326 | 0.0000 | 7.7308 |
| ↳ modelo claude · claude-opus-5-5 | 140 | 42610 | 31817190 | 64326 | 0.0000 | 7.7308 |
| brainstorm | 106 | 54143 | 4404753 | 29766 | 0.0000 | 2.2024 |
| ↳ modelo claude · claude-opus-5-5 | 106 | 54143 | 4404753 | 29766 | 0.0000 | 2.2024 |
| sem fase | 34 | 6645 | 3607503 | 60340 | 0.0000 | 1.3373 |
| ↳ modelo claude · claude-opus-5-5 | 34 | 6645 | 3607503 | 60340 | 0.0000 | 1.3373 |
| sem divisão por fase | 1386 | 657785 | 203344183 | 2465894 | 0.0000 | 73.5572 |
| ↳ modelo claude · claude-opus-5-5 | 1386 | 657785 | 203344183 | 2465894 | 0.0000 | 73.5572 |
| revisão | 2160227 | 403007 | 7168 | 0 | 1.1092 + n/d | 6.2525 + n/d |
| ↳ modelo — · sem modelo | 2160227 | 403007 | 7168 | 0 | 1.1092 + n/d | 6.2525 + n/d |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| **total** | 2162181 | 1351776 | 280268820 | 3168803 | 1.1092 + n/d | 106.6384 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 1954 | 948769 | 280261652 | 3168803 | 0.0000 | 100.3860 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| — | sem modelo | 2160227 | 403007 | 7168 | 0 | 1.1092 + n/d | 6.2525 + n/d |
| **total** |  | 2162181 | 1351776 | 280268820 | 3168803 | 1.1092 + n/d | 106.6384 + n/d |

Features com relatório: 3 de 3.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 3 (CUSTO_F33_ROADMAP.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo; CUSTO_F33S2_ROADMAP_LIGACAO.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo; CUSTO_F33S3_ROADMAP_QUADRO.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo).
