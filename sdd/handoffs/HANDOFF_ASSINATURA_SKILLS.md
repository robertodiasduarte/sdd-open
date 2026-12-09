# HANDOFF: ASSINATURA_SKILLS

> Ficha da feature, 1 arquivo por feature. Vive no repositório (`sdd/handoffs/HANDOFF_ASSINATURA_SKILLS.md`), não na memória de nenhum agente. Frente F51 da fila.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS |
| **Objetivo** | Toda Release do sdd-open e do Starter sai com um atestado de origem (Sigstore, sem chave guardada); o `upgrade` confere o pacote antes de escrever; o aluno aprende no README a conferir um arquivo baixado. |
| **Status** | ✅ publicada em `v2.46.1` (run 48340210898 no ar, SHA `9e1d385`) e no Starter `v1.6.0` (`483795e`), 2026-12-09; assinatura conferida nas 2 Releases reais, sem login. A `v2.46.0` ficou sem Release (Eventos). Release imutável ligada no sdd-open e no Starter em 2026-12-09. |
| **Última sessão** | 2026-12-09 |
| **Branch / pasta** | `f51-assinatura-skills` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f51-assinatura-skills` |
| **Artefatos** | `sdd/archive/ASSINATURA_SKILLS/` (DEFINE, DESIGN, UX_REVIEW, BUILD_REPORT, LEDGER_REVISAO) · `sdd/investigacoes/F51.md` · `sdd/reports/evidence/ASSINATURA_SKILLS/` · `sdd/releases/ASSINATURA_SKILLS/` |
| **Verify Gate** | 🟢 0 em `878e570` (`--strict`; suíte inteira 3.856 testes, 10 pulados, exit 0) — `bash sdd/bin/verify-gate.sh --strict sdd/archive/ASSINATURA_SKILLS/DEFINE_ASSINATURA_SKILLS.md` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-09 · s1 · 2.46.1 · shipado · CONCERNS · deploy release pelo workflow release.yml com a tag v2.46.1 em 9e1d385 (run 48340210898, no ar); o Starter regenerado com gerar-starter.py --tag v2.46.1 e publicado como v1.6.0 (483795e, release.yml verde) · trilha completa · 0517475
- 2026-12-09 · s1 · 2.46.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.46.0 no mesmo commit ⇒ v2.46.0); depois, o Starter regenerado com gerar-starter.py --tag v2.46.0 · trilha completa · 878e570
<!-- publicado:fim -->

## Feito

- As Releases do sdd-open (`release.yml`) e do Starter (`release.yml` e `auto-release.yml`) criam o atestado sobre cada arquivo do `SHA256SUMS.txt` antes da Release e publicam `atestado.sigstore.json` e notas com 1 comando por arquivo — prova: AT-001, AT-002, AT-003 e AT-009; na Release real, v2.46.1 e v1.6.0 com o atestado e as notas.
- 1 byte alterado reprova e o original passa, sem login no GitHub — prova: AT-007 (repositório de teste) e a conferência manual nas Releases reais (`s1_v2.46.1.yaml`, avisos).
- O `upgrade` baixa o pacote e o atestado da Release, confere e compara com a pasta; reprovou ⇒ exit 2 e nada escrito; não deu para conferir ⇒ ⚠️ e segue; registro com `assinatura:` — prova: AT-004, AT-005, AT-006; real: v2.45.3 → v2.46.1 em 8,1 s com `assinatura: conferida`, pasta alterada ⇒ exit 2.
- Seção "🔏 Conferir a assinatura" (texto aprovado na UX review) nos 3 READMEs, com comando, resposta esperada, falsos alarmes e o limite do que a assinatura prova — prova: AT-008.

## Falta

1. ✅ **Release imutável no sdd-open: ligada em 2026-12-09** (OK do Roberto; `enabled: true`). Vale para as Releases criadas daqui em diante: a v2.46.1 e as anteriores continuam mutáveis. ✅ **No Starter, ligada em 2026-12-09** (outro OK do Roberto): a v1.6.0 e as anteriores continuam mutáveis.
2. ✅ **Repositório de teste arquivado em 2026-12-09** (`robertodiasduarte/teste-f51-assinatura`, OK do Roberto). As Releases dele continuam baixáveis: o AT-007 rodou verde depois do arquivamento.
3. ✨ A tag `v2.46.0` existe no remoto sem Release; quem tiver o clone nela recebe `⚠️ assinatura: não conferida — … não tem Release` no `upgrade`. Apagar a tag remota fica a critério do Roberto (`git push origin :refs/tags/v2.46.0`).
4. O ledger `s1_v2.46.0.yaml` diz `estado: shipado`, mas a v2.46.0 não foi publicada (o ledger é só de acréscimo; o `s1_v2.46.1.yaml` registra o que saiu).
5. Lint, landmines, drift, testes do diff e smokes foram pulados: o repositório do pacote não tem `sdd/config.yaml`; a suíte inteira rodou à parte.
6. Revisão externa: D1 com N1 e N2 (HIGH) aplicados; rodada 1 do código com R1 (MED) rebatido por evidência ("saída" no AT-008 é o jeito de sair do falso alarme). Diversidade de vendor (codex e deepseek).
7. **Curadoria: na fila** (`sdd/curadoria/fila/ASSINATURA_SKILLS/20261209T170203Z`): 7 deltas, 2 promoções, 0 candidatos; o lote da `sdd-playbook` julga.
8. A F54 (assinatura das skills by RDD) segue na fila, logo depois desta.

Veredito 0d: 🟡 CONCERNS (itens 3 a 6); nada WAIVED.

## Definition of Done

- [x] Verify Gate verde: 10 ATs, 23 testes da frente (vermelhos em `070e182`), 3 sabotagens pegas.
- [x] Revisão externa com ledger e `--conferir` CONFERE.
- [x] Release do sdd-open (`v2.46.1`) e do Starter (`v1.6.0`) publicadas e conferidas com `gh attestation verify`, sem login.
- [x] Release imutável ligada no sdd-open (OK do Roberto, 2026-12-09).

## ⛔ Landmines desta feature

- Teste que monta um PATH sem um programa precisa comparar nomes sem caixa e excluir o programa com extensão (`gh.exe`): no Windows, dois diretórios do PATH com `License.txt` colidiram e derrubaram a v2.46.0.
- Push que só toca `tests/` não dispara o `release.yml` (filtro de `paths`): para publicar um conserto de teste, empurre a tag `vX.Y.Z`. E o `deploy-do-sha.sh` de um run de tag recebe `--branch <tag>`, não `main`.
- Log de evidência gravado com filtro grava o exit do filtro (`[exit=0]` com `FAILED`); grave pelo script (`evidence/ASSINATURA_SKILLS/base-vermelha.sh`) e com o mesmo comando na 1ª linha do antes e do depois.
- O registro `sdd/open-instalado.txt` ganhou uma linha no cabeçalho: leia as impressões pela forma (`^[0-9a-f]{64}  `), nunca por posição.

## Casos e testes em aberto

- Nenhum teste desta frente está vermelho.

## Eventos

- 2026-12-09 — revisão do código rodada 1: R1 MED (faltaria a mensagem do `gh` de cada falso alarme) rebatido por evidência; o DEFINE passou a dizer "o que fazer em cada um".
- 2026-12-09 — a suíte inteira pegou o `notas-assinatura.py` sem a guarda UTF-8 do Windows (`7bdf32d`).
- 2026-12-09 — o push `878e570` com a tag `v2.46.0` reprovou na fatia 9/16 do Windows (AT006 `test_sem_gh`): nada foi publicado. Conserto só no teste (`9e1d385`), publicado com a tag `v2.46.1` (o push só de `tests/` não dispara o workflow). A tag `v2.46.0` ficou sem Release: apagar tag remota não estava na autorização.
- 2026-12-09 — Starter gerado da `v2.46.1` (22ª geração) e publicado como `v1.6.0` por tag manual (nenhuma skill mudou, o auto-release não dispara).
- 2026-12-09 — com o OK do Roberto, Release imutável ligada no sdd-open (`PUT repos/robertodiasduarte/sdd-open/immutable-releases`); o Starter fica para outro OK.
- 2026-12-09 — com o OK do Roberto, o repositório de teste foi arquivado; o AT-007 continua verde.
- 2026-12-09 — com o OK do Roberto, Release imutável ligada no `sdd-starter` (`enabled: true`); vale da próxima Release em diante.
