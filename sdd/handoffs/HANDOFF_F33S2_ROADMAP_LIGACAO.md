# HANDOFF: F33 S2 — a fila de frentes ligada ao fluxo

> Ficha da fatia S2 da frente F33 (feature com id próprio). A ficha da frente é `sdd/handoffs/HANDOFF_F33_ROADMAP.md`,
> que aponta para cá: o `ficha-publicado.py` lê os ledgers de uma feature só.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S2_ROADMAP_LIGACAO (frente F33, `slice_id: s2`) |
| **Objetivo** | Ligar a fila de frentes ao fluxo: o gravador `sdd/bin/roadmap-gravar.sh` (só na branch padrão, com OK de push), K5 e K6 no `roadmap.sh`, a skill `sdd-roadmap` e as chamadas condicionais na `sdd-new-session`, `sdd-release`, `sdd-handoff` e `sdd-checar-ambiente` |
| **Status** | 🚢 publicada na **`v2.32.0`** (2026-11-29, `3a831c2`; Release conferida: `shasum -c` OK, `VERSION` = `v2.32.0`; CI verde, as 16 fatias do Windows na 1ª tentativa); falta a E7 (fila real do Open) e a S3 |
| **Última sessão** | 2026-11-29 |
| **Branch / pasta** | `f33-s2-roadmap` em `~/rdd-worktrees/sdd-open-f33-s2-roadmap` (publicada por commit único na `main`) |
| **Artefatos** | `sdd/features/` ESCOPO, BRAINSTORM, DEFINE (1.1), DESIGN (1.2) · `sdd/reports/BUILD_REPORT_F33S2_ROADMAP_LIGACAO.md` · `sdd/reviews/LEDGER_REVISAO_F33S2_ROADMAP_LIGACAO.md` · `sdd/releases/F33S2_ROADMAP_LIGACAO/s2_v2.32.0.yaml` · evidência em `sdd/reports/evidence/F33S2_ROADMAP_LIGACAO/` |
| **Verify Gate** | 🟢 0 com `--strict` em `9aa1508` (3.128 testes, 6 pulados; `GATE.log`); a 1ª passada saiu 1 (`GATE-1-vermelho.log`) |
| **Veredito da release** | 🟡 CONCERNS (avisos em "Falta") |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-11-29 · s2 · 2.32.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.32.0 posta à mão no commit) · trilha completa · 3a831c2
<!-- publicado:fim -->

## Falta

1. ✅ **E7, fila real do Open** (29/11, `b7b39db`, com o OK do Roberto; `E7_gravar.log`, 3,3 s; `roadmap.sh lint` sai 0 no Open, `OPEN_lint.log`): a F34 do plano é a Investigação da frente (outra sessão, 29/11), e o Smoke com Playwright virou **F35**. Era: gravar `sdd/ROADMAP.md` pelo `roadmap-gravar.sh criar` (corte `v2.31.1`; frentes F33,
   F34 Smoke com Playwright, F23 em espera), com o OK do push do Roberto, e congelar a tabela *Estado das frentes* e o
   *Cronograma recomendado* do `PLANO_F4_F15_CONSOLIDADO.md` com o ponteiro para a fila (critério B9).
2. ✨ **S3** (Anexo B do `ESCOPO_F33_ROADMAP.md`): `roadmap.sh quadro` (K1, K8), `--json` (K2), slot
   `roadmap.publicar_cmd` e as chamadas (K3, K4), chave `apetite` (K7, muda o leitor estrito).
3. ⚠️ Revisão externa rasa: o par deepseek/qwen deu 1 achado fora de foco no DESIGN e 2 rebatidos no código; o auditor
   qwen passou do teto de 15 min duas vezes; a rodada conferida (7) usou o auditor `claude`, o mesmo vendor da sessão. A
   leitura de verdade veio das revisões em contexto fresco (DESIGN: 11 achados; código: 8 defeitos provados), todas
   aplicadas com teste.
4. ⚠️ Avaliador N.A. (1 camada); lint, drift, landmines, smoke e test-baseline pulados (o Open não tem
   `sdd/config.yaml`); complexidade e duplicação não medidas (`lizard` e `jscpd` ausentes).
5. 🐛 `test_checar.TestRemoto.test_rede_pendurada_inteira_api_e_remoto` instável por tempo (12,10 s no 1º gate, teto
   12 s; passou isolado 3 vezes). Não é da F33; vale uma frente própria se repetir (a fatia 13 do CI do Windows já caiu
   assim na `v2.31.1`).
6. ⚠️ O commit da `v2.32.0` saiu sem 3 logs e um ajuste de 1 linha no BUILD_REPORT (a evidência do AT-010): documentos
   fora do pacote, levados no commit de papel.
7. 🧹 A fila de curadoria passou de 5 publicações: rodar o lote da `sdd-playbook` quando quiser.
8. Custo das revisões: US$ 0,46 na OpenRouter (saldo de US$ 0,56 para US$ 0,08; recarregar antes da S3) e o auditor
   `claude` pela assinatura (US$ 1,20 nominal).

Curadoria: na fila (`sdd/curadoria/fila/F33S2_ROADMAP_LIGACAO/20261129T221210Z`).

## Eventos

- 2026-11-29 — Abertura: linha da S2 na tabela *Estado das frentes*; o Anexo B (K1 a K12) chegou num commit à parte.
- 2026-11-29 — Brainstorm: o Roberto decidiu K5 (dependência descartada bloqueia) e K6 (o `proximo` prefere retomar a
  frente aberta); o resto pela evidência: S2-D1 gravador próprio, S2-D2 push só com `--push`, S2-D3 fora do starter,
  S2-D4 medido (o gerador copia a pasta inteira da skill: frase condicional + troca, como F22 e F28), S2-D5 fim da fila,
  S2-D6 corte `v2.31.1`; plumbing do git no lugar do checkout temporário; o Anexo B dividido (S3 para K1–K4, K7, K8).
- 2026-11-29 — Define: 10 ATs; governança N.A. (revisor fresco); segurança e desempenho N.A.
- 2026-11-29 — Design: revisão D1 rasa; D2 fresca com 11 achados (identidade inventada pelo git, CRLF em modo texto,
  K5+K6, reaplicar seguro, manifest de 25 para 38 itens), todos tratados.
- 2026-11-29 — Build: 36 testes novos antes do código, 4 sabotagens pegas; revisão fresca do código com 8 defeitos
  provados (mover concorrente, K5 com worktree aberta, UTF-8, validações, resíduo no starter, textos), consertados com
  teste; rodadas pagas 1 a 7 (2 achados rebatidos, o N1 da rodada 3 aplicado, 2 rodadas sem resultado por tempo);
  1º Verify Gate vermelho (2 versões fixadas em testes, 1 teste por tempo), 2º verde.
- 2026-11-29 — Release: `v2.32.0` (minor), commit único e tag no mesmo push atômico, com o OK do Roberto.

## Prompt de retomada

```text
F33 S2 publicada na v2.32.0 (sdd-open). Leia sdd/handoffs/HANDOFF_F33S2_ROADMAP_LIGACAO.md (Falta) e
sdd/handoffs/HANDOFF_F33_ROADMAP.md. Próximo: a E7 (fila real do Open), na main e fora de release:
1. rascunho fora do git com formato: 1, corte: v2.31.1 e as frentes F33 (features F33_ROADMAP, F33S2_ROADMAP_LIGACAO;
   proxima: S3), F34 Smoke com Playwright (depois de: F33) e F23 Economia mensurável (Grupo A em espera);
2. bash sdd/bin/roadmap.sh lint --fila <rascunho> até sair 0;
3. bash sdd/bin/roadmap-gravar.sh criar --de <rascunho> (sem --push), mostrar ao Roberto, pedir o OK e repetir com --push;
4. congelar a tabela "Estado das frentes" e o "Cronograma recomendado" do PLANO_F4_F15_CONSOLIDADO.md com o ponteiro.
Depois, a S3 (Anexo B do ESCOPO_F33_ROADMAP.md) numa frente nova pela sdd-new-session.
```
