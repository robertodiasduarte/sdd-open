# HANDOFF: AVISO_ASSINATURA_CODIGO_FONTE

> Ficha da feature, 1 arquivo por feature. Frente F74 da fila (aviso de assinatura no código-fonte do SDD Open).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | AVISO_ASSINATURA_CODIGO_FONTE |
| **Objetivo** | No código-fonte do SDD Open, a abertura das skills diz que a assinatura não se aplica ali, em vez de mostrar o ⚠️; no projeto que instalou o pacote, nada muda. |
| **Status** | ✅ publicada em `v2.59.0` (SHA `cf2707b4`); Release no ar em 2026-12-17, com os testes do GitHub verdes em Linux, Mac e Windows. |
| **Última sessão** | 2026-12-17 |
| **Branch / pasta** | `aviso-assinatura-codigo-fonte` · `~/rdd-worktrees/sdd-open-aviso-assinatura-codigo-fonte` |
| **Artefatos** | `sdd/archive/AVISO_ASSINATURA_CODIGO_FONTE/` · `sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/` · `sdd/releases/AVISO_ASSINATURA_CODIGO_FONTE/s1_v2.59.0.yaml` |
| **Verify Gate** | 🟢 0 (`--strict`, na branch já junta com a main) — `sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/GATE.log` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-16 · s1 · 2.59.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.59.0 no mesmo commit) · trilha completa · cf2707b4
<!-- publicado:fim -->

## Feito

- `sdd/bin/lib/codigo-fonte.sh` reconhece o código-fonte pelos arquivos da origem e pelo 1º commit do SDD Open no histórico, sem usar a rede. Na dúvida, o ⚠️ continua.
- A abertura das skills mostra uma linha ℹ️ no lugar do ⚠️, e o `verificar` responde `NÃO SE APLICA` (exit 20), sem sugerir upgrade.
- Documentação nos dois idiomas (`docs/upgrade.md` e `docs/pt-BR/upgrade.md`).

## Falta

1. 🐛 **A chave do OpenRouter pode aparecer na tela** se for colada no instante em que a frase surge: `.agents/skills/sdd-configurar-revisores/scripts/guardar-chave.sh:61-62` escreve "Cole a chave" antes de o `read -rs` desligar a exibição. Causa provável, lida no código e não reproduzida; `test_f28_revisores.GuardarChave` falhou por isso 1 vez em 6 execuções no Mac. Conserto provável: desligar a exibição antes da frase. Anterior à F74.
2. 🐛 **12 testes reprovam quando a suíte atravessa a meia-noite (UTC no GitHub, 21h em Brasília):** `tests/test_f62_decisao.py:22` e `tests/test_f62_fatia.py:26` guardam a data ao carregar. Foi o que atrasou esta Release. Calcular a data na hora da conferência, ou fixá-la no comando.
3. 🐛 **`CDPATH` exportado com `--raiz` relativo pode calar o ⚠️ numa cópia do código-fonte** (achado C3-A1); nenhuma skill chama assim. Conserto provável, não testado: `unset CDPATH` no começo de `eh_codigo_fonte`.
4. 🐛 **Com `CDPATH=.` exportado, a abertura não imprime nada** (achado C3-A2, anterior à F74).
5. ✨ No código-fonte, o `doctor` ainda sugere rodar `init`; a documentação avisa para não rodar.
6. ✨ `docs/cli-conventions.md` diz que a ℹ️ vem "nunca no lugar de um ⚠️": rever a redação, porque aqui ela substitui um aviso que não se aplicava. Os READMEs não citam a linha nova.
7. Lint, landmines, drift, testes do diff e os 3 smokes pulados: o repositório do pacote não tem `sdd/config.yaml`.
8. **Curadoria: na fila** (`sdd/curadoria/fila/AVISO_ASSINATURA_CODIGO_FONTE/20261216T234716Z`): 7 deltas, 1 candidato, 2 promoções; o lote da `sdd-playbook` julga.

Veredito 0d: 🟡 CONCERNS (itens 3 a 7; os itens 1 e 2 apareceram ou pesaram durante a publicação); nada WAIVED.

## ⛔ Landmines desta feature

- Antes de enviar uma tag, olhe o relógio: com o item 2 aberto, envio entre cerca de 19h e 21h de Brasília atravessa a meia-noite UTC e segura a Release.
- O 1º commit do SDD Open está fixo em `sdd/bin/lib/codigo-fonte.sh`: se o histórico for reescrito, o ⚠️ volta a aparecer no código-fonte.

## Prompt de retomada

```text
A F74 está publicada (v2.59.0). Leia sdd/handoffs/HANDOFF_AVISO_ASSINATURA_CODIGO_FONTE.md. O que falta são os itens 1 a 6 de
"Falta"; comece pelo 1 (exibição da chave) e pelo 2 (testes de data), cada um com um teste que falha antes do conserto.
```

## Eventos

- 2026-12-16 — avaliador, ciclo 2: NEEDS_WORK (a regra ia à rede em clone raso e parcial); corrigido com OK do Roberto; ciclo 3: PASS.
- 2026-12-16 — Roberto autorizou tratar AT-004 e AT-006 como testes de não regressão.
- 2026-12-16 — código e tag na `main`; testes do GitHub vermelhos: a suíte atravessou a meia-noite UTC, 1 falha da exibição da chave no Mac e 1 erro 504 num download no Windows.
- 2026-12-17 — 2ª tentativa: nenhum teste reprovado, mas o Linux foi cortado no limite de 45 min; 3ª tentativa, com OK do Roberto: verde, Release no ar.
- 2026-12-17 — a F60 subiu o limite do Linux para 90 min (`aaec5c60`).
