# HANDOFF: F39 Consertos do auditor de skills e da conferência do app

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F39_CONSERTOS_SEGURANCA |
| **Objetivo** | Fechar os defeitos do `seguranca-skill.py` e do `seguranca-app.sh` achados na revisão do upgrade para a v2.38.0: o auditor de skills não conta como lido o que não leu e continua avisando a skill reprovada; a conferência do app acha a rodada anterior do mesmo endereço sem confundir páginas |
| **Status** | ✅ DoD fechado — `v2.39.2` publicada (ledger `s1_v2.39.2.yaml`, veredito 🟡 CONCERNS) |
| **Última sessão** | 2026-12-03 |
| **Branch / pasta** | `f39-consertos-seguranca` · `~/rdd-worktrees/sdd-open-f39-consertos-seguranca` (aterrissada por squash sobre `1458bcc`) |
| **Artefatos** | `sdd/archive/F39_CONSERTOS_SEGURANCA/` (DEFINE, DESIGN, BUILD_REPORT, ledger da revisão) · ledger `sdd/releases/F39_CONSERTOS_SEGURANCA/s1_v2.39.2.yaml` · evidência `sdd/reports/evidence/F39_CONSERTOS_SEGURANCA/` |
| **Verify Gate** | 🟢 0 (`--strict`) em `51249dd`, sobre a v2.39.1: 24 testes da feature e 3.495 da suíte, 8 pulados (`evidence/F39_CONSERTOS_SEGURANCA/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-03 · s1 · 2.39.2 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.39.2 no commit) · trilha completa · 122ab6b
<!-- publicado:fim -->

## Feito

- `seguranca-skill.py` 1.0.1: mídia só com a assinatura do formato (sem ela, `K0-midia`); todo arquivo que não é
  UTF-8 passa pelas regras visíveis; pasta que não lista vira `K0-pasta` e entra na impressão digital; arquivo que
  não se consulta vira `K0-ilegivel`.
- `--pendentes`: skill em subpasta, pelo nome instalado; linha própria da skill reprovada ainda instalada; registro
  com a versão do auditor, e o "pode instalar" e o "olhe antes" da 1.0.0 voltam como "reconferir".
- `seguranca-app.sh` 1.4.1: o anterior é o do mesmo endereço com esquema e host sem diferença de maiúsculas.
- `sdd-seguranca` 1.5.1, `sdd-checar-ambiente` 1.10.2, docs EN e PT, `cli-conventions.md`, trocas do starter.
- Defeito 5 (comparação entre rodadas): o código já estava certo; o texto do "sem comparação" foi corrigido.
- AT-001 a AT-008; 11 sabotagens pegas. Revisão externa: D1 e 8 rodadas do código (~US$ 5).

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **Defeito 7 (chave publicável também como Bearer):** registrado e fechado por decisão do Roberto; medido só num
  Supabase local descartável, onde a leitura não mudou. O Supabase hospedado não foi medido.
- **Canais escondidos na mídia:** mídia com assinatura passa só pelas regras visíveis (DESIGN Decision 2); examinar
  comentário HTML, invisível e base64 nela, com limiar de falso positivo.
- **Registro do computador entre versões:** um projeto ainda com o auditor 1.0.0 grava linha sem a versão, que o
  1.0.1 mostra como "reconferir"; o aviso pode ir e voltar até todos atualizarem (erra para o lado de avisar).
- **`%2f` e `%2F`** no caminho contam como endereços diferentes: a rodada sai sem comparação, nunca "resolvido".
- **Revisão acima do teto:** 8 rodadas, por duas mudanças de base (a F36S6 mexeu nos mesmos arquivos) e achados reais
  nas rodadas 4, 6 e 7. Frentes paralelas no mesmo script: combinar a ordem antes do gate.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes
  pulados.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
- Curadoria: na fila (`sdd/curadoria/fila/F39_CONSERTOS_SEGURANCA/20261203T160041Z`, 12 deltas, 0 candidatos).

## Veredito

- 🟡 CONCERNS: defeito 7 sem medida no Supabase hospedado; slots vazios. Nenhum WAIVED.

## Histórico de slices

### Release s1 (`v2.39.2`) — 2026-12-03

- Esperou a v2.39.0 (F40) e, no meio do gate, a v2.39.1 (F36S6) entrou com `seguranca-app.sh` 1.4.0 e
  `sdd-seguranca` 1.5.0: dois rebases, versões refeitas para 1.4.1 e 1.5.1; nada com `--force`.

## Prompt de retomada

```text
F39 publicada na v2.39.2. Se for retomar: leia sdd/handoffs/HANDOFF_F39_CONSERTOS_SEGURANCA.md, seção Falta.
O próximo passo útil é medir o defeito 7 num projeto Supabase hospedado de teste (nunca o da plataforma) ou
abrir uma frente para os canais escondidos na mídia.
```
