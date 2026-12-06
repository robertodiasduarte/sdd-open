# Raio de impacto — F41 s3

Superfícies com contrato no diff da s3, e os consumidores **não modificados** de cada uma.

## 1. Comando `sdd/bin/custo-feature.sh` (flag `--regenerar`, opção `--quadro`; seção `## Por fase` no `CUSTO_FRENTE_<ID>.md`)

| Consumidor não modificado | arquivo:linha | Efeito | Prova |
|---|---|---|---|
| `sdd/bin/papel-serie.sh` | `sdd/bin/papel-serie.sh:328` | usa só `--execucao`, que não mudou | Verify Gate (suíte inteira) |
| `sdd/bin/marca-fase.sh` | `sdd/bin/marca-fase.sh:64` | só grava a marca; o `--regenerar` lê o mesmo `sdd/traces/<F>.jsonl` | AT-013 |
| `sdd/bin/eval-revisores.sh` | `sdd/bin/eval-revisores.sh:131` | partilha a função nominal-estimado, que não mudou (um teste compara as duas) | Verify Gate |
| leitor do `--frente` (`ler_relatorio`) | `sdd/bin/custo-feature.sh:1122` | lê os `CUSTO_<F>.md` regenerados, com `sem divisão por fase` e `revisão` copiada | AT-013, AT-015; os 7 `CUSTO_FRENTE_` reais passam pelo `--quadro` |
| `tests/test_f23_custo.py`, `test_f23b2_papeis.py`, `test_f23b3_revisao.py` | — | modos antigos sem mudança | AT-022 (62 testes) e Verify Gate |

## 2. Envio do publicador (`sdd/bin/roadmap-publicar.sh`)

| Consumidor não modificado | arquivo:linha | Efeito | Prova |
|---|---|---|---|
| contrato do publicador | `sdd/WORKFLOW_CONTRACTS.yaml:240-250` | "campos só por acréscimo": o `custo` só entra com `publicar_custo: sim`; sem o slot, o envio sai igual, byte a byte; exits iguais | AT-019, AT-020 |
| `sdd/bin/quadro-token.sh`, `tests/test_f33s3_roadmap_quadro.py`, `tests/test_f42_quadro_token_arquivo.py` | — | o token e o comando continuam iguais; o envio sem o slot também | Verify Gate |
| página que recebe o quadro | fora do repositório | só recebe o `custo` se o projeto ligar o slot; campo novo, nenhum campo antigo mudou | — (não localizado no repositório) |

## 3. Texto das skills (linha ℹ️ do custo na sdd-handoff e na sdd-new-session; versão da sdd-release)

| Consumidor não modificado | arquivo:linha | Efeito | Prova |
|---|---|---|---|
| troca do starter da sdd-handoff | `scripts/starter/trocas/sdd-handoff.md:95` | **quebrava**: o trecho `antes` tinha o texto anterior e não casava mais | consertado; `RAIO-TROCAS.antes.log` (26 falhas) → `RAIO-TROCAS.log` (verde) |
| troca do starter da sdd-new-session | `scripts/starter/trocas/sdd-new-session.md:15` | **quebrava**: mesmo motivo | idem |
| modo iniciante da sdd-release | `.agents/skills/sdd-release/references/MODO_INICIANTE.md:9` | **quebrava**: a linha de versão ainda era `v2.27.0` | consertado; idem |

## 4. `.gitignore` sem `sdd/traces/`

| Consumidor não modificado | arquivo:linha | Efeito | Prova |
|---|---|---|---|
| pacote | `.gitattributes:17` (`sdd/** export-ignore`) | as marcas continuam fora do pacote | o gate confere `test ! -e $P/sdd/traces` |
| `sdd/bin/adversarial-review.sh` | `sdd/bin/adversarial-review.sh:83` | `sdd/traces` já está nas pastas do SDD excluídas do diff revisado | — |
| `sdd/bin/avaliador-guard.sh` | `sdd/bin/avaliador-guard.sh:29` | `sdd/traces/` sempre permitido | — |
| `sdd/bin/sdd-drive.sh` | `sdd/bin/sdd-drive.sh:125` | já trata `sdd/traces/` como documento | — |

Invariantes (`sdd/invariants.md`): nenhuma fala de custo, de marcas de fase, do quadro nem do `.gitignore`.

Resultado: três consumidores quebrados, todos no texto que o starter copia das skills. Os três foram consertados antes
do OK (commit `fix … raio de impacto`).

Segurança (0c, lista fixa): S17 aplicado no Define (o `CUSTO_FRENTE` lido do git é conferido pelo `--quadro` antes de
entrar no envio). Nenhuma credencial, permissão ou dado pessoal novo: o `custo` só tem números e nomes de modelo, e
nenhum caminho, nome de pasta ou texto de sessão entra nele (AT-021).
