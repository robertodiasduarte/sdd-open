# HANDOFF: F38 Ficha da frente, prioridade e esforço na fila

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F38_FICHA_DA_FRENTE |
| **Objetivo** | Dar a cada frente da fila uma ficha de uma página (objetivo, benefícios, funções, diagnóstico, decisões, perguntas e o prompt para começar) e as etiquetas prioridade e esforço; o quadro mostra só o resumo público, e abrir a frente entrega o prompt |
| **Status** | ✅ DoD fechado — `v2.38.0` publicada (ledger `s1_v2.38.0.yaml`, veredito 🟡 CONCERNS) |
| **Última sessão** | 2026-12-02 |
| **Branch / pasta** | `aprimorar-kanban` · `~/rdd-worktrees/sdd-open-aprimorar-kanban` (aterrissada por squash sobre `2b709af`) |
| **Artefatos** | `sdd/archive/F38_FICHA_DA_FRENTE/` (BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, ledger da revisão) · governança `sdd/reviews/GOVERNANCA_REVIEW_F38_FICHA_DA_FRENTE.md` · ledger `sdd/releases/F38_FICHA_DA_FRENTE/s1_v2.38.0.yaml` · evidência `sdd/reports/evidence/F38_FICHA_DA_FRENTE/` |
| **Verify Gate** | 🟢 0 em `9893df1`: 20 testes da feature, 117 da F33 e 3.432 da suíte, 8 pulados (`evidence/F38_FICHA_DA_FRENTE/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-02 · s1 · 2.38.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.38.0 no commit) · trilha completa · 30c8f6d
<!-- publicado:fim -->

## Feito

- Ficha em `sdd/frentes/<ID>.md`, 7 seções fixas, molde `sdd/templates/FICHA_FRENTE_TEMPLATE.md`; o leitor ignora o
  comentário HTML (as orientações do molde) e o arquivo fica como o aluno escreveu.
- `roadmap.sh`: chaves `prioridade` e `esforco` (aceita `esforço` e `media`), texto e JSON (`formato` 1, chaves antigas
  iguais, `ficha` só com objetivo, benefícios e funções até 600 caracteres), aviso de "alta" abaixo de "baixa", comando
  `ficha <ID> [--prompt]` e `ficha --checar`; coluna DEPOIS do texto virou NÃO INICIADO.
- `roadmap-gravar.sh`: `incluir … --prioridade --esforco --ficha`, `editar … --prioridade --esforco`, verbo `ficha <ID>
  --de`; fila e ficha num commit só; ficha mudada no remoto entre tentativas ⇒ 20.
- `sdd-roadmap` 1.2.0 (Incluir monta a ficha com perguntas curtas; "não sei" deixa vazio; aviso de dado pessoal, G14) e
  `sdd-new-session` 1.12.0 (Abrir frente entrega o Prompt de início). Docs EN e PT, starter, MANIFEST.
- 10 ATs com antes vermelho (AT-005 e AT-009, de contrato que fica, verdes); 4 sabotagens pegas.
- Revisão externa em 2 rodadas (codex + deepseek-v4-flash, US$ 0,04): R1 aplicada (o `--prompt` imprimia
  `RESULTADO: OK`), 2 achados do auditor rebatidos com evidência; loop PRONTO.

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **Fila do próprio Open:** pôr prioridade, esforço e ficha na linha da F38 (e nas frentes abertas) pelo gravador novo.
- **Plataforma RDD (APRIMORAR_KANBAN S3):** o quadro do aluno mostrar o resumo da ficha e as etiquetas; a função de
  gravar do banco aceita os campos novos com o mesmo corte das seções privadas.
- **F36S7 aberta nos mesmos arquivos:** `MANIFEST.txt` e `tests/test_f14_textos.py` (linhas vizinhas); no merge, juntar
  as duas mudanças (a versão da `sdd-release` dela e a `sdd-new-session` 1.12.0 desta). Ela também vai precisar de outra
  versão que não a 2.38.0.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os smokes pulados.
- ℹ️ Conferência do app publicado não se aplica (pacote, sem app).
- Curadoria: na fila (`sdd/curadoria/fila/F38_FICHA_DA_FRENTE/20261203T014826Z`, 7 deltas, 1 candidato).

## Veredito

- 🟡 CONCERNS: slots vazios; rótulo do quadro em texto mudou (DEPOIS → NÃO INICIADO). Nenhum WAIVED.

## Histórico de slices

### Release s1 (`v2.38.0`) — 2026-12-02

- A suíte inteira pegou 3 testes que as suítes da frente não pegavam (versão e mês da `sdd-new-session` fixados em
  testes antigos, contagem de perguntas do lint de decisões); consertados antes da revisão.

## Prompt de retomada

```text
F38_FICHA_DA_FRENTE está publicada (v2.38.0 do SDD Open, ~/rdd-public/sdd-open). Leia
sdd/handoffs/HANDOFF_F38_FICHA_DA_FRENTE.md, seção Falta. Próximo uso: trazer a v2.38.0 para a plataforma RDD
(sdd/bin/versao-nova.sh e sdd-open.sh sync) na frente APRIMORAR_KANBAN S3.
```
