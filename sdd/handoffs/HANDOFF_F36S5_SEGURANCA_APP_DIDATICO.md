# HANDOFF: F36S5 Relatório do app publicado que o aluno entende

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S5_SEGURANCA_APP_DIDATICO |
| **Objetivo** | Fazer o aluno, que não é técnico, entender o resultado da conferência do app publicado e saber o que fazer: achado em 4 linhas do catálogo, verde enganoso, o porquê da nota, comparação com a rodada anterior e o que sobra à mão; tudo por regra fixa, o agente nunca escreve o texto nem decide a nota |
| **Status** | ✅ DoD fechado — `v2.37.3` publicada (ledger `s5_v2.37.3.yaml`, veredito 🟡 CONCERNS) |
| **Última sessão** | 2026-12-02 |
| **Branch / pasta** | `f36s5-seguranca-app-didatico` · `~/rdd-worktrees/sdd-open-f36s5-seguranca-app-didatico` (aterrissada por squash sobre `2a9b882`) |
| **Artefatos** | `sdd/archive/F36S5_SEGURANCA_APP_DIDATICO/` (BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, ledger da revisão) · ledger `sdd/releases/F36S5_SEGURANCA_APP_DIDATICO/s5_v2.37.3.yaml` · evidência `sdd/reports/evidence/F36S5_SEGURANCA_APP_DIDATICO/` |
| **Verify Gate** | 🟢 0 em `220e4e6`, no piso (Python 3.9.6, bash 3.2): 22 testes da feature e 3.412 da suíte, 8 pulados (`evidence/F36S5_SEGURANCA_APP_DIDATICO/GATE.log`); CI da `v2.37.3` verde em Linux, piso do macOS e as 16 fatias do Windows |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-02 · s5 · 2.37.3 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.37.3 no commit) · trilha completa · 54dbed2
<!-- publicado:fim -->

## Feito

- `sdd/bin/seguranca-app.sh` 1.3.0: cada achado em 4 linhas (O que é, Por que importa, Como confirmar, O que fazer),
  "Verde enganoso" logo depois da nota (o que ficou sem conferir, o que a conferência nunca olha, o que um verificador
  por presença aprovaria), "por que esta nota" (escada igual à da 1.2.1), comparação com a rodada anterior da mesma URL
  (novo, resolvido, continua, sem comparação) e "O que sobra à mão" em passos numerados.
- O relatório anterior é dado de terceiro (S17, S12): só ids conhecidos, data e commit validados; não vale o que é
  atalho, fica sob pasta-atalho, está fora do projeto, passa do teto ou tem data no futuro. Uma rodada sem nota guarda o
  anterior em `APP_PUBLICADO.anterior.md`.
- Catálogo: 2 colunas para leigo nas 24 sondas e as seções `## Limites da conferência` e `## Passos à mão`; catálogo
  incompleto ⇒ saída 64 antes de qualquer requisição.
- `sdd-seguranca` 1.4.0 (glossário: verde enganoso, rodada anterior, sem comparação), `sdd-release` 2.24.2, docs EN e
  PT, starter. Notas, saídas, requisições e `--ficha` iguais aos da 1.2.1 nas 8 fixtures.
- 22 testes, cada AT vermelho no código anterior (o AT-009, de contrato que fica, verde); 5 sabotagens pegas.
- Revisão externa: DESIGN (D1, 7 aplicadas) e 5 rodadas do código; 2 defeitos reais (pasta-atalho acima do anterior,
  `--saida` fora do projeto), cada um com teste que falha antes. US$ 3,07.
- A ficha da S3 pedia que a próxima frente que mexesse no `seguranca-app.sh` revisasse os consertos da rodada 4 dela;
  as rodadas 1 a 4 desta frente revisaram o script inteiro.

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **S6 (contínuo):** rodada periódica do site, S07 ativo opcional, consultas a terceiros opcionais; a comparação desta
  fatia já serve, a S6 só precisa gravar o relatório numa pasta `sdd/reports/evidence/*/`.
- **Revisão do último trecho dispensada:** depois da rodada 4 só entrou a versão 1.4.0 num teste da S4 e uma linha do
  roadmap; a revisão desse trecho saiu rasa e o Roberto a dispensou (motivo no ledger).
- **Codex rápido demais:** nas rodadas 4 e 5 o codex terminou em menos de 30 s sem achados; a 4 valeu pelo 2º revisor e
  pelo auditor.
- **Versão fixada em teste antigo de novo (LM-061):** `test_f36s4_auditar_skills` esperava a `sdd-seguranca` 1.3.0 e só
  a suíte inteira pegou; vale procurar a versão antiga em todo `tests/` ao subir uma skill.
- **Duas suítes na mesma pasta:** o gate e o piso rodados juntos deram vermelho sem dizer onde (o log guardava só o
  fim); rode um de cada vez e guarde o resumo do unittest.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes
  pulados.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
- Curadoria: na fila (`sdd/curadoria/fila/F36S5_SEGURANCA_APP_DIDATICO/20261202T222150Z`, 9 deltas, 2 candidatos, LM-001 mordeu: invariante
  pendente de julgamento no lote).

## Veredito

- 🟡 CONCERNS: revisão do último trecho dispensada; codex sem achados em 2 rodadas; slots vazios. Nenhum WAIVED.

## Histórico de slices

### Release s5 (`v2.37.3`) — 2026-12-02

- A `main` andou duas vezes durante a frente (custo da S4 e roadmap): a primeira entrou por merge na branch, a segunda
  ficou de fora da branch e a aterrissagem por squash a manteve; nada com `--force`. O AT-004 foi reescrito no DEFINE
  1.3 para não começar por "shall continue to" (o relatório exige antes verde nesse caso e o AT tinha parte nova).
