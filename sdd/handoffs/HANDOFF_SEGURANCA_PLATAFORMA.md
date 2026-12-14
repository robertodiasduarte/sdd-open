# HANDOFF: SEGURANCA_PLATAFORMA, a skill sdd-seguranca-plataforma (F63)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SEGURANCA_PLATAFORMA |
| **Código** | F63.1 |
| **Objetivo** | trazer para o SDD Open, como `sdd-seguranca-plataforma`, o diagnóstico de segurança da Vercel e da Cloudflare que só lê a conta (nota 0 a 10 por plataforma, roteiro e relatório local) |
| **Status** | ✅ publicada na Release v2.54.2 (2026-12-13); as tags v2.54.0 e v2.54.1 ficaram sem Release |
| **Última sessão** | 2026-12-13 |
| **Branch / pasta** | `f63-seguranca-plataforma` · `~/rdd-worktrees/sdd-open-f63-seguranca-plataforma` |
| **Artefatos** | `sdd/archive/SEGURANCA_PLATAFORMA/` (INSUMO, BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, ledger e governança da revisão) |
| **Verify Gate** | `--strict` exit 0 sobre o código publicado; suíte inteira verde (4.092 testes); CI da v2.54.2 verde (run 49174386529) |
| **Curadoria** | na fila: `sdd/curadoria/fila/SEGURANCA_PLATAFORMA/20261213T204315Z` (9 deltas) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-13 · s1 · 2.54.2 · shipado · CONCERNS · deploy release automática pelo workflow release.yml, disparada pela tag v2.54.2 de outra frente sobre a main que já continha a F63 · trilha completa · sha n/d
- 2026-12-13 · s1 · 2.54.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.54.1 no mesmo commit) · trilha completa · a8c6700
- 2026-12-13 · s1 · 2.54.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.54.0 no mesmo commit) · trilha completa · c0216cd
<!-- publicado:fim -->

## Feito

- **Decisões do Roberto no Brainstorm:** skill nova (não modo da `sdd-seguranca`); a pedido, com a linha "Nota da plataforma" no fim da release; sem cópia na Biblioteca (avançada demais para o aluno do Next); gabarito fictício com 3 projetos Vercel e 1 zona Cloudflare; código e catálogos da RDD como base, gabarito real só no privado; porte fiel em Node; a ressalva do AC-08 já nesta frente.
- **Skill no ar:** 19 arquivos em `.agents/skills/sdd-seguranca-plataforma/`, 199 provas em Node sobre `time-exemplo` e `escritorio-modelo.example`, ponte Python ligada ao Verify Gate, `seguranca-plataforma-ficha.py` na release, aviso de Node ≥ 20 no `checar.sh`, ponteiro na `sdd-seguranca`.
- **Revisão externa:** D1 e 4 rodadas do código, 44 achados (15 graves), 42 aplicados e 2 rebatidos para a S6. Os defeitos corrigidos aqui também estão na cópia da RDD.

## Falta

- 🐛 **Os 5 consertos da rodada 4 da revisão (commit eec6ff1) e o conserto do prazo (86910ff) não foram revisados de fora.** Cada um tem prova que falha no código anterior; o Roberto decidiu publicar com este registro (D4, 13/12). A 1ª tarefa da S6 é uma revisão das regras da Cloudflare.
- ✨ **S6, Ronda de segurança** (frente do Open, a próxima): leitura na `sdd-new-session`, estado entre rondas, no máximo uma por dia. Leva o relatório entre worktrees (R4@claude da rodada 1 e R2@claude da rodada 3).
- ✨ **S7, Contas e chaves** (depois da S6): MFA, chave-isca, troca de chave por serviço, chaves novas do Supabase.
- ✨ **VC-24 contar vulnerabilidades só do projeto** (backlog da revisão da RDD).
- ✨ **Conferência à mão do gabarito fictício pelo Roberto** não foi feita; o código confirmou as 4 notas calculadas à mão (8,5 · 5,0 · 3,5 · 4,9).
- ✨ **Na RDD (sessão de lá):** tirar `skills-aluno/seguranca-plataforma/` e não enviar o .zip de Downloads; a cópia de lá tem os defeitos corrigidos aqui. S2 (página no grupo Governança e segurança) fica na RDD; S5 foi descartada.
- ✨ **F61 (agente do aluno)** vem depois da F63.
- 🛡️ Nota da plataforma: nada a medir neste repositório (sem Vercel nem Cloudflare).

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Suíte inteira verde no código final
- [x] publish-gate `ci` e `port` verdes no pacote, com a lista privada
- [ ] Revisão externa sobre o código final (rodada 4 aplicada, sem 5ª rodada: decisão do Roberto)

## ⛔ Landmines desta feature

- O repositório é público: nenhuma fixture, IP, e-mail, id ou nome DNS da conta da RDD. A higiene do AT-006 e o publish-gate com `~/.config/sdd/publish-gate-privado.txt` (fora do repositório, nunca impresso) conferem.
- As chaves da revisão vêm de `~/.config/rdd-eval.env` por `grep` do nome e `export` só para o processo.
- No zsh, `$var` com lista não se divide: laço por `while read` ou array.
- Rode `scripts/check-versions.py --base <última tag>` antes da tag: sem `--base` ele não vê que a skill mudou desde a release anterior, e o CI reprova (foi o que segurou a v2.54.1).
- No Windows, `AbortSignal.timeout` não segura o processo: com uma leitura parada o Node encerra e as provas saem canceladas. Use `setTimeout` + `AbortController` (api.mjs).
- Outra frente pode publicar durante a release: confira `git merge-base --is-ancestor origin/main HEAD` antes da tag; aqui a v2.53.0 entrou no meio e esta virou v2.54.0.
- A suíte inteira leva cerca de 1 hora: rode em segundo plano, nunca com `&`, e nunca junto com o Verify Gate na mesma árvore.

## Eventos

- 2026-12-13 — Roberto: decisões do Brainstorm (acima); "execute o pipeline autonomo ate o release"; "release, incluindo push, previamente autorizado quando tudo ok".
- 2026-12-13 — revisão no teto de 3 rodadas com tudo corrigido; Roberto autorizou a 4ª e, com 3 graves nela corrigidos, decidiu publicar com o registro (D4).
- 2026-12-13 — v2.53.0 de outra frente entrou na main durante a release; rebase sem conflito, suíte refeita, versão 2.54.0.
- 2026-12-13 — v2.54.0 enviada (`c0216cd`, tag no mesmo commit); sem Release: 4 fatias do Windows com 6 provas canceladas (prazo da Cloudflare). Conserto em 86910ff, com prova que reproduz o defeito.
- 2026-12-13 — v2.54.1 enviada (`a8c6700`); sem Release: suíte e Windows verdes, `check-versions --base v2.54.0` reprovou (a skill mudou sem subir a versão).
- 2026-12-13 — a frente CODIGO_COM_FRASE publicou a v2.54.2 (`3bfe39a`) sobre a main que já continha a F63; o CI dela compara com a v2.54.1 e passou inteiro. A F63 está no ar dentro dessa Release; o aumento local para 1.0.1 foi descartado.

## Veredito

- v2.54.0 e v2.54.1: CONCERNS, tags sem Release (avisos nos ledgers).
- v2.54.2: CONCERNS, no ar (avisos no `s1_v2.54.2.yaml`).

## Prompt de retomada

```text
Frente S6 (Ronda de segurança) do SDD Open, depois da F63. Leia sdd/handoffs/HANDOFF_SEGURANCA_PLATAFORMA.md
(## Falta) e sdd/archive/SEGURANCA_PLATAFORMA/. Comece pela revisão das regras da Cloudflare (os consertos da rodada 4,
commit eec6ff1, e o do prazo, 86910ff, não foram revisados de fora) e depois /sdd-brainstorm da Ronda.
```
