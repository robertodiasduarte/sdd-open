# HANDOFF: F36S7 Alertas do Snyk nas skills (segredo e comentário de PR)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S7_SKILLS_ALERTAS_SNYK |
| **Objetivo** | Fechar os alertas da auditoria do skills.sh (Snyk, 29/11): W007 HIGH na `sdd-release` e na `sdd-seguranca` (o agente lia chave e senha para conferir se iam subir) e W011 na `sdd-release` (o modo iniciante lia comentário de PR de qualquer pessoa) |
| **Status** | ✅ DoD fechado — `v2.40.1` publicada (ledger `s1_v2.40.1.yaml`, veredito 🟡 CONCERNS); a tag `v2.40.0` ficou sem Release |
| **Última sessão** | 2026-12-03 |
| **Branch / pasta** | `correcoes-de-seguranca-nas-skills` · `~/rdd-worktrees/sdd-open-correcoes-de-seguranca-nas-skills` (aterrissada por squash sobre `e5222f2`) |
| **Artefatos** | `sdd/archive/F36S7_SKILLS_ALERTAS_SNYK/` (DEFINE, DESIGN, BUILD_REPORT, ledger da revisão) · ledgers `sdd/releases/F36S7_SKILLS_ALERTAS_SNYK/s1_v2.40.0.yaml` e `s1_v2.40.1.yaml` · evidência `sdd/reports/evidence/F36S7_SKILLS_ALERTAS_SNYK/` |
| **Verify Gate** | 🟢 0 (`--strict`) em `aaa352c`, sobre a v2.39.2: 75 testes da feature (1 pulado no macOS) e 3.570 da suíte, 9 pulados (`evidence/F36S7_SKILLS_ALERTAS_SNYK/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-03 · s1 · 2.40.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.40.1 no commit) · trilha completa · 73ab00d
- 2026-12-03 · s1 · 2.40.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.40.0 no commit) · trilha completa · 03d365a
<!-- publicado:fim -->

## Feito

- `segredos.py` (novo, na `sdd-release`): procura chave e senha no diff da árvore e do índice, nos arquivos novos
  inteiros (também UTF-16) e em cada commit da frente; mostra só `arquivo:linha`, o tipo e o valor mascarado, por um
  ponto único de saída com 2ª camada. Saídas 0 NADA ACHADO, 1 NÃO LI TUDO, 2 BLOQUEADO, 64.
- `seguranca-varredura.sh --segredos` o chama com o catálogo; os outros modos não mudam.
- `pr-comentarios.py` (novo): só comentários de `OWNER`, `MEMBER` ou `COLLABORATOR`, entre marcas, como dado.
- `sdd-release` 2.25.0 e `sdd-seguranca` 1.6.0; starter com os 2 scripts; docs EN e PT, `cli-conventions.md`, README.
- AT-001 a AT-010 com antes vermelho; 9 sabotagens pegas. Revisão externa: D1, D2 e 12 rodadas do código (~US$ 10,80).

## Falta

🐛 bug fix
- Nenhum conhecido no código das skills.
- **Tag `v2.40.0` sem Release:** 4 testes ficaram vermelhos só no CI (o do curator lia o playbook real, mudado
  pelo lote de curadoria; 3 da F36S7 criavam nomes que o Windows não aceita). Consertados em `73ab00d`, publicados na
  v2.40.1 com o mesmo código. A tag v2.40.0 fica no remoto, sem Release; nada foi apagado (Roberto, 2026-12-03).

✨ melhoria
- **Casos de borda do leitor:** cada revisão completa (rodadas 7, 10 e 12) achou um formato novo que passava, todos
  corrigidos com teste. Uma frente própria para os que as próximas revisões acharem (Roberto, 2026-12-03).
- **Revisão da versão final dispensada:** a rodada 12 saiu inválida (o auditor respondeu fora do formato); os achados
  dos 2 revisores foram aplicados e a nova revisão foi dispensada por decisão do Roberto (motivo no ledger).
- **Limites declarados:** regra fixa só acha o formato que conhece (chave sem prefixo conhecido e sem nome de segredo
  passa); texto acima de 1 MB não é lido (sai 1); nome de arquivo fora do UTF-8 vira não lido (o teste não roda no macOS).
- **Página do skills.sh:** o HIGH continua lá até a próxima auditoria pegar esta versão (a última é de 29/11).
- **Revisão acima do teto:** 12 rodadas, por 4 mudanças de base (v2.38.0, v2.39.0, v2.39.1, v2.39.2) e achados reais.
- Slots vazios no repositório: lint, landmines, drift, testes do diff e os 3 smokes pulados.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
- Curadoria: na fila (`sdd/curadoria/fila/F36S7_SKILLS_ALERTAS_SNYK/20261203T172958Z`, 13 deltas, 1 candidato).

## Veredito

- 🟡 CONCERNS: revisão da versão final dispensada pelo Roberto; limites declarados do leitor; slots vazios. Nenhum WAIVED.

## Histórico de slices

### Release s1 (`v2.40.1`) — 2026-12-03

- A release da v2.40.0 parou nos testes do CI (Windows e o teste do curator). O Roberto escolheu consertar os testes e
  publicar a v2.40.1 em vez de mexer na tag. O código das skills é o mesmo da v2.40.0.

### Release s1 (`v2.40.0`) — 2026-12-03

- Pipeline autônomo do Define à Release. Ia sair como v2.38.0; a F38, a F40, a F36S6 e a F39 publicaram antes, e cada
  merge refez versões (a `sdd-seguranca` foi a 1.6.0 sobre a 1.5.1). Nada com `--force`.
- O loop bateu o teto com grave corrigido nas rodadas 5, 7, 8, 10 e 12; o Roberto decidiu cada rodada a mais e, na
  12, a publicação com a revisão final dispensada.

## Prompt de retomada

```text
F36S7 publicada na v2.40.1 (a tag v2.40.0 ficou sem Release). Se for retomar: leia sdd/handoffs/HANDOFF_F36S7_SKILLS_ALERTAS_SNYK.md, seção Falta.
O próximo passo útil é conferir na página do skills.sh se o HIGH da sdd-release e da sdd-seguranca sumiu depois da
próxima auditoria, e abrir a frente dos casos de borda do leitor quando aparecer o próximo.
```
