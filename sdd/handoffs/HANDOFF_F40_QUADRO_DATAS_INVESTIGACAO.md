# HANDOFF: F40 Datas da frente e investigação inicial no quadro

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F40_QUADRO_DATAS_INVESTIGACAO |
| **Objetivo** | Mostrar no quadro quando cada frente entrou na fila e quando terminou, e se tem uma investigação inicial registrada (só a data; nunca o caminho nem o conteúdo) |
| **Status** | ✅ DoD fechado — `v2.39.0` publicada (ledger `s1_v2.39.0.yaml`, veredito 🟡 CONCERNS) |
| **Última sessão** | 2026-12-03 |
| **Branch / pasta** | `f40-quadro-datas` · `~/rdd-worktrees/sdd-open-f40-quadro-datas` (aterrissada por squash sobre `090261d`) |
| **Artefatos** | `sdd/archive/F40_QUADRO_DATAS_INVESTIGACAO/` (BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, governança, ledger da revisão) · ledger `sdd/releases/F40_QUADRO_DATAS_INVESTIGACAO/s1_v2.39.0.yaml` · evidência `sdd/reports/evidence/F40_QUADRO_DATAS_INVESTIGACAO/` |
| **Verify Gate** | 🟢 0 em `020ecaf` (`verify-gate.sh`): 22 testes da feature, 20 da F38, 117 da F33 e 3.454 da suíte, 8 pulados (`GATE-oficial.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-03 · s1 · 2.39.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.39.0 no commit) · trilha completa · c55365c
<!-- publicado:fim -->

## Feito

- `roadmap.sh estado|quadro --json`: 3 chaves por frente, sempre presentes, `formato` 1 (só acréscimo): `cadastro`
  (1º commit que pôs a frente na fila), `conclusao` (encerrada ou descartada: data da decisão, senão o ledger shipado mais
  recente; aberta: null) e `investigacao` (`{"data": …}` da criação de `sdd/investigacoes/<ID>.md`, ou null).
- `roadmap-gravar.sh`: `incluir … --investigacao <arquivo>` e o verbo `investigacao <ID> --de <arquivo>` (texto UTF-8,
  não vazio, até 100 KB; conflito no remoto ⇒ 20; repetir ⇒ 10). Lint avisa a investigação sem frente.
- `sdd-roadmap` 1.3.0 (Incluir pergunta pela investigação e avisa sobre dado pessoal e repositório público); docs EN e PT.
- 9 ATs com antes vermelho (AT-008, compatibilidade, verde nos dois lados); 5 sabotagens pegas.
- Revisão externa (codex + deepseek-v4-flash, US$ 0,0064): revisor sem achados, 1 achado do auditor rebatido com
  evidência; loop PRONTO.

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **Cadastro em fila adotada depois:** numa fila adotada depois das frentes, o `cadastro` é a data da adoção e sai depois
  da `conclusao` (ex.: cadastro 02/12, conclusão 01/12). Certo pelo contrato, mas na tela parece erro. Proposta para a
  próxima versão: `cadastro` = a data mais antiga entre a entrada na fila e o primeiro documento ou ledger das features
  da frente (achado do avaliador de um projeto que usa o Open).
- As datas saem só no JSON; o texto do `estado` e do `quadro` não mudou (YAGNI).
- Dois testes antigos ampliados para as chaves novas: `tests/test_f33s3_roadmap_quadro.py` e `tests/test_f38_ficha_da_frente.py`.
- O `cmd` do Verify Gate com aspas escapadas (`\"`) quebra o `verify-gate.sh` em silêncio até rodar (`--checar` dá
  verde): candidato a aviso no `--checar`.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os smokes pulados.
- ℹ️ Conferência do app publicado não se aplica (pacote, sem app).
- Curadoria: na fila (`sdd/curadoria/fila/F40_QUADRO_DATAS_INVESTIGACAO/20261203T133220Z`, 3 deltas, 1 candidato).

## Veredito

- 🟡 CONCERNS: slots vazios; cadastro depois da conclusão em fila adotada depois. Nenhum WAIVED.

## Histórico de slices

### Release s1 (`v2.39.0`) — 2026-12-03

- A suíte inteira levava SIGTERM (143) quando rodada a partir da ferramenta do agente; rodou numa sessão própria
  (`start_new_session`).

## Prompt de retomada

```text
F40_QUADRO_DATAS_INVESTIGACAO está publicada (v2.39.0 do SDD Open, ~/rdd-public/sdd-open). Leia
sdd/handoffs/HANDOFF_F40_QUADRO_DATAS_INVESTIGACAO.md, seção Falta. Próximo uso: trazer a v2.39.0 para a plataforma
RDD (sdd/bin/versao-nova.sh e sdd-open.sh sync) e mostrar cadastro, conclusão e investigação no quadro do aluno.
```
