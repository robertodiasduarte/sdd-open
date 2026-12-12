# HANDOFF: Frase 🔏/⚠️ e comando verificar (F55, 2ª etapa)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_VERIFICAR |
| **Objetivo** | ao começar cada fase, o aluno vê se a assinatura do pacote foi conferida e tem um comando para conferir a integridade quando quiser |
| **Status** | ✅ publicada na v2.52.1 (2026-12-12); com ela a F55 tem as duas etapas no ar |
| **Última sessão** | 2026-12-12 |
| **Branch / pasta** | `f55-assinatura-na-instalacao` · `~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao` |
| **Artefatos** | `sdd/archive/ASSINATURA_VERIFICAR/BRAINSTORM_ASSINATURA_VERIFICAR.md` · `sdd/archive/ASSINATURA_VERIFICAR/DEFINE_ASSINATURA_VERIFICAR.md` (v1.2) · `sdd/archive/ASSINATURA_VERIFICAR/UX_REVIEW_ASSINATURA_VERIFICAR.md` · `sdd/archive/ASSINATURA_VERIFICAR/DESIGN_ASSINATURA_VERIFICAR.md` · `sdd/archive/ASSINATURA_VERIFICAR/BUILD_REPORT_ASSINATURA_VERIFICAR.md` · `sdd/archive/ASSINATURA_VERIFICAR/LEDGER_REVISAO_ASSINATURA_VERIFICAR.md` |
| **Verify Gate** | `--strict` exit 0 sobre `831ccfe`, o código publicado |
| **Curadoria** | na fila: `sdd/curadoria/fila/ASSINATURA_VERIFICAR/20261212T123049Z` (11 deltas, 1 candidato ao playbook) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-12 · s1 · 2.52.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.52.1 no mesmo commit) · trilha completa · dda1070
- 2026-12-12 · s1 · 2.52.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.52.0 no mesmo commit) · trilha completa · 789684c
<!-- publicado:fim -->

## Feito

- **v2.52.1 no ar** (Release em 2026-12-12T16:13:18Z, run 48988101753). A `publicada` avançou para `a64acb7`.
- **Prova depois da publicação:** clone novo por `git clone -b publicada …` e `init --vendors codex --yes` numa pasta limpa. O registro grava `versao: v2.52.1`, `assinatura: conferida` e `gravado: instalação 2026-12-12`. O `assinatura-frase.sh --inicio` mostra a linha 🔏; sem `~/sdd-open` na máquina, o comando sai com "a pasta onde você baixou o SDD Open". O `verificar` dá `RESULTADO: CONFERIDO` (328 arquivos iguais aos da v2.52.1) e regrava o registro como verificação.
- **v2.52.0 não saiu:** a tag existe sem Release. O `s1_v2.52.1.yaml` explica por quê (um teste novo chamava o subprocess sem `encoding`, e o `test_windows` reprovou).

## Falta

- ✨ **`docs/upgrade.md` não descreve a linha `gravado:`** do registro. Lacuna de texto, sem quebra.
- 🐛 **`verify-gate.sh` grava `exit: 0` quando é interrompido** (pendência da 1ª etapa). Não investigado.
- 🐛 **Comandos com `~/sdd-open` numa pasta pessoal do Windows com apóstrofo** (pendência da 1ª etapa; o `verificar` usa o mesmo caminho). Não testado.
- ✨ **Restaurar pelo `verificar`, a frase em inglês e a frase nas skills avulsas:** ficaram de fora por decisão do Roberto (tabela "Removidas" do BRAINSTORM).
- ✨ **F56:** folga do Mac no `release.yml`.
- Até a próxima versão, instalações antigas podem ver "saiu a v2.52.0", que não tem Release.
- Antes de cada push de release, rodar a suíte inteira, não só as do gate (foi o que deixou a v2.52.0 cair).

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Release v2.52.1 no ar; um clone novo grava `gravado: instalação`, mostra a frase 🔏 e o `verificar` dá CONFERIDO

## ⛔ Landmines desta feature

- As tags `v2.46.0`, `v2.47.0` e `v2.52.0` existem sem Release: nunca escolher a versão pela última tag. Não mover nem apagar tag do remoto.
- Skill mudou ⇒ versão nova e os testes que fixam o número (LM-061, que mordeu nesta frente).

## Eventos

- 2026-12-12 — Roberto respondeu as perguntas abertas: linha nova `gravado:` no registro; conferir se `~/sdd-open` existe; o `verificar` compara tudo o que o registro cobre e só regrava o registro quando tudo passa; restaurar, inglês, pendências da 1ª etapa e skills avulsas ficam de fora.
- 2026-12-12 — Roberto: "execute o pipeline autonomo ate o release" e "pode publicar, push autorizado quando tudo estiver verde".
- 2026-12-12 — A v2.52.0 falhou no `test_windows`; conserto publicado como v2.52.1. Outra sessão enviou um conserto equivalente (`780d451`); a revisão rodada 7 cobriu o código final.
- 2026-12-12 — v2.52.1 publicada às 16:13Z.

## Veredito

- v2.52.0: não publicada. v2.52.1: publicada, CONCERNS (avisos no `s1_v2.52.1.yaml`).

## Ship

- **Limpar (de fora desta pasta):** `git worktree remove ~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao` e `git branch -D f55-assinatura-na-instalacao`.

---

## Prompt de retomada

```text
A F55 do SDD Open está completa: a 1ª etapa saiu na v2.47.1 e a 2ª (ASSINATURA_VERIFICAR, frase 🔏/⚠️ e comando verificar) na v2.52.1, em 2026-12-12.
Leia sdd/handoffs/HANDOFF_ASSINATURA_VERIFICAR.md. Sobram pendências pequenas em "Falta"; a próxima frente sai de bash sdd/bin/roadmap.sh proximo.
```

---

## Histórico de slices

### Brainstorm ao Release — 2026-12-12

- Perguntas abertas, brainstorm, define, UX review, design, build e release na mesma sessão, em pipeline autônomo depois do brainstorm.
- O raio de impacto achou as versões das skills sem subir (LM-061), o teste fora do MANIFEST e o `verificar` ausente dos textos da CLI; tudo corrigido antes do push.
