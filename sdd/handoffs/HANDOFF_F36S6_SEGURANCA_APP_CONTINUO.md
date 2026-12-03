# HANDOFF: F36S6 Conferência semanal do app publicado

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S6_SEGURANCA_APP_CONTINUO |
| **Objetivo** | Fazer a conferência do app publicado rodar sozinha uma vez por semana, numa Action do GitHub que o aluno instala com um comando, e avisar por uma issue curta só quando a segurança piora; a decisão sai por regra fixa e nada lido do app vai para a issue |
| **Status** | ✅ DoD fechado — `v2.39.1` publicada (ledger `s6_v2.39.1.yaml`, veredito 🟡 CONCERNS) |
| **Última sessão** | 2026-12-03 |
| **Branch / pasta** | `f36s6-seguranca-app-continuo` · `~/rdd-worktrees/sdd-open-f36s6-seguranca-app-continuo` (aterrissada por squash sobre `c55365c`) |
| **Artefatos** | `sdd/archive/F36S6_SEGURANCA_APP_CONTINUO/` (BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, ledger da revisão) · ledger `sdd/releases/F36S6_SEGURANCA_APP_CONTINUO/s6_v2.39.1.yaml` · evidência `sdd/reports/evidence/F36S6_SEGURANCA_APP_CONTINUO/` |
| **Verify Gate** | 🟢 0 em `26aa982`, no piso (Python 3.9.6, bash 3.2): 17 testes da feature e 3.449 da suíte, 8 pulados (`evidence/F36S6_SEGURANCA_APP_CONTINUO/GATE.log`); depois de aterrissar sobre a F39 e a F40, 579 testes ligados (F36, F39, F40, textos, manifest, starter, Windows) verdes no piso |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-03 · s6 · 2.39.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.39.1 no commit) · trilha completa · sha n/d
<!-- publicado:fim -->

## Feito

- `sdd/bin/seguranca-semanal.sh` 1.0.0, novo:
  - `rodada` sai 10 (AVISO) quando a nota cai, aparece achado novo, é a primeira rodada com achado ou há chave
    exposta; senão 0 (SEM AVISO, DESLIGADA, INCONCLUSIVO); 64 no erro.
  - Escreve título e corpo de issue sem nome de tabela, rota, URL ou valor lido, com uma marca para não repetir. Só
    conta a issue aberta pela conta da Action (S17).
  - `--publico` acrescenta a linha de repositório público; `instalar` copia o modelo sem sobrescrever e recusa atalho.
- `sdd/templates/workflows/seguranca-semanal.yml`: toda segunda-feira e à mão; só `contents: read` e `issues: write`;
  actions presas por SHA; nenhum `${{` em `run:`; relatório anexado por 90 dias.
- `seguranca-app.sh` 1.4.0: só a linha nova `comparacao:`; sem anterior, todo achado conta como novo.
- `sdd-seguranca` 1.5.0 (passo 4: oferecer a rodada semanal numa linha, com OK; glossário "rodada semanal" e "issue"),
  `sdd-release` 2.24.3, docs EN e PT com o limite dos 60 dias dos repositórios públicos, starter.
- 17 testes, cada AT vermelho no código anterior; 4 sabotagens pegas.
- Revisão externa: DESIGN (D1) e 3 rodadas do código, loop PRONTO na 3; 3 defeitos reais na rodada 1 (versão fixada
  em tupla, `--publico` pulado nas saídas antecipadas, primeira rodada sem contagens), cada um com teste. US$ 1,80.

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **C6 — execução real:** nenhuma Action rodou de verdade no GitHub. O modelo foi conferido por texto e a rodada com o
  `gh` simulado; a primeira execução real acontece num projeto que instalar o modelo. Vale conferir a primeira issue.
- **S07 ativo e consultas a terceiros:** ficaram de fora por escolha do brainstorm; o teste ativo segue à mão.
- **Ledger da release fora do commit da release:** esquecido no squash, entrou no commit de papel.
- **Versão fixada em tupla (LM-061):** o grep por texto corrido não pegou `("sdd-seguranca", "1.4.0")`; procurar também
  pelo nome da skill em `tests/`.
- **Gate lento com outras frentes:** a suíte no piso levou ~62 min com 3 outras frentes rodando suítes ao mesmo tempo.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes
  pulados.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
- Curadoria: na fila (`sdd/curadoria/fila/F36S6_SEGURANCA_APP_CONTINUO/20261203T135127Z`, 9 deltas, 2 candidatos,
  LM-001 mordeu: invariante pendente de julgamento no lote).

## Veredito

- 🟡 CONCERNS: sem execução real da Action (C6); slots vazios. Nenhum WAIVED.

## Histórico de slices

### Release s6 (`v2.39.1`) — 2026-12-03

- A `main` andou durante o gate (F39 em v2.38.0 e F40 em v2.39.0): a aterrissagem por squash sobre `c55365c` juntou
  o `MANIFEST.txt` sem conflito, e a versão passou de 2.37.4 para 2.39.1; nada com `--force`.
