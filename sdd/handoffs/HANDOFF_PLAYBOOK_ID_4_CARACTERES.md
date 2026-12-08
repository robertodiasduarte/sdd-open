# HANDOFF: PLAYBOOK_ID_4_CARACTERES

> Ficha da feature, 1 arquivo por feature. Vive no repositório (`sdd/handoffs/HANDOFF_PLAYBOOK_ID_4_CARACTERES.md`), não na memória de nenhum agente. Frente F50 da fila.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | PLAYBOOK_ID_4_CARACTERES |
| **Objetivo** | Depois do LM-999, a lição nova ganha um ID de 4 caracteres válido e sem colisão (`LM-A000` a `LM-ZZZZ`); os IDs `LM-001` a `LM-999` nunca são renumerados. |
| **Status** | ✅ publicada em `v2.45.3` (run 48164550766 no ar, SHA `94b79be`), 2026-12-08; pacote conferido (checksum OK, AT-001 e AT-002 verdes no pacote). Falta o upgrade no projeto do RDD (item 1 de Falta). |
| **Última sessão** | 2026-12-08 |
| **Branch / pasta** | `f50-playbook-id-4-caracteres` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f50-playbook-id-4-caracteres` |
| **Artefatos** | `sdd/archive/PLAYBOOK_ID_4_CARACTERES/` (INVESTIGACAO, DEFINE, DESIGN, BUILD_REPORT, LEDGER_REVISAO) · `sdd/reports/evidence/PLAYBOOK_ID_4_CARACTERES/` · `sdd/releases/PLAYBOOK_ID_4_CARACTERES/s1_v2.45.3.yaml` |
| **Verify Gate** | 🟢 0 em `fdd4223`; os consertos do teste em `d204b9c` e `94b79be` (`--strict`; suíte inteira 3.833 testes, 10 pulados, exit 0) — `bash sdd/bin/verify-gate.sh --strict sdd/archive/PLAYBOOK_ID_4_CARACTERES/DEFINE_PLAYBOOK_ID_4_CARACTERES.md` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-08 · s1 · 2.45.3 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main ⇒ v2.45.3) · trilha completa · fdd4223
<!-- publicado:fim -->

## Feito

- Depois do `LM-999` o curador grava `LM-A000` (base 36, dígitos antes das letras: `LM-A009` → `LM-A00A`, `LM-A00Z` → `LM-A010`, `LM-AZZZ` → `LM-B000`), contando ativos e tombstones; depois de `LM-ZZZZ`, `IDs de lição esgotados` — prova: AT-001, AT-002 e AT-007 em `tests/test_playbook_id_4_caracteres.py`.
- Uma gramática só no curador, no lint, no `contexto-lint.sh`, no `patterns-lint.sh` e no `papel-medir.sh`; ID fora do formato recusado pelo nome inteiro, nunca truncado (`LM-1000` não vira `LM-100`) — prova: AT-003 a AT-006.
- Com IDs de 3 dígitos, a saída é byte a byte a de `580027f` (19 saídas de referência) — prova: AT-008.
- Base vermelha contra `580027f` (`BASE-VERMELHA.log`: 55 falhas e 1 erro) e 12 sabotagens pegas (`AT-nnn.sabotagem*.log`).

## Falta

1. ✨ **Upgrade nos projetos que usam o Open** (o do RDD chegou ao LM-999): na pasta do projeto, com o pacote na v2.45.3, `bash <pacote>/bin/sdd-open.sh upgrade --dry-run` (mostra o plano) e depois `bash <pacote>/bin/sdd-open.sh upgrade` (`--de <tag>` só no 1º upgrade; o `doctor` diz), depois `bash sdd/bin/playbook-lint.sh sdd/playbook.md`. Se o playbook já tiver algum `LM-1000` gravado pela versão antiga (a investigação não conferiu, I-26), o lint agora acusa `ID fora do formato: LM-1000`: troque esse ID à mão pelo próximo livre (`LM-A000`, depois `LM-A001`) e só então reaplique as 2 entradas da fila que foram recusadas.
2. ✨ Três checagens de texto ficam cegas para `LM-A000` (não quebram; o Open não tem ID de 4 caracteres): `sdd/bin/sdd-decisoes-lint.sh:94` (`\b(?:AT|LM)-\d+\b`), `tests/test_f22_versao.py:553` e `tests/test_f13_textos.py:322`. Trocar por `LM-(?:\d+|[A-Z][0-9A-Z]{3})\b` numa frente pequena.
3. ✨ `papel-medir.sh` ainda conta `LM-1000` (3 ou mais dígitos), enquanto os lints o recusam; só pontua saída do curador, sem efeito prático.
4. Projeto com CONTEXTO ou pattern que cite um token como `LM-0012` passa a receber `lm-morto` (pretendido).
5. Lint, landmines, drift, testes do diff e smokes foram pulados: o repositório do pacote não tem `sdd/config.yaml`; a suíte inteira rodou à parte.
6. Revisão externa: o auditor deepseek não rodou nas rodadas D1 a 3 (sem `OPENROUTER_API_KEY`); a rodada 4, depois do teto de 3 por decisão do Roberto (D4), usou uma engine só (codex revisa e audita), 0 achados, diversidade nenhuma.
7. **Curadoria: na fila** (`sdd/curadoria/fila/PLAYBOOK_ID_4_CARACTERES/20261208T191142Z`): 10 deltas, 2 promoções, 0 candidatos; o lote da `sdd-playbook` julga.

Veredito 0d: 🟡 CONCERNS (itens 2 a 6); nada WAIVED.

## Definition of Done

- [x] Verify Gate verde: 8 ATs, 29 testes da frente (vermelhos em `580027f`, exceto o `shall continue to`), 12 sabotagens pegas.
- [x] Revisão externa com ledger e `--conferir` CONFERE (DESIGN + 4 rodadas do código).
- [x] Release `v2.45.3` publicada e pacote conferido.
- [ ] Upgrade no projeto do RDD e o lint do playbook dele verde (item 1 de Falta).

## ⛔ Landmines desta feature

- O `gate-baseline.sh` leva o `sdd/bin` do build para a cópia da base: numa frente cujo código É o `sdd/bin`, ele diz "base passou" falso. Rode o teste final numa cópia de `git archive <base>`.
- Referência gravada byte a byte não pode depender do relógio (`stale(conf>180d)`) nem da ordem de array do awk, nem do alinhamento do `printf "%-Ns"` do awk (o do macOS conta bytes, o gawk do CI conta letras: "Domínio" sai com 1 espaço de diferença). Também o `wc -w` (conta `·` e `—` conforme o locale). Rode o teste num Linux (docker) e com `LC_ALL` diferentes antes do push, e leia **todos** os jobs do CI que falharam, não só o primeiro.
- Script de evidência que filtra a saída com `grep` grava o exit do `grep`; o `gate-shell-evidencia.sh` não vê o pipe dentro do script.
- O `\d` do Python aceita dígito Unicode (`１２３`); em gramática de ID, use `[0-9]`.
- A suíte inteira lê a árvore de trabalho: não edite `sdd/bin` nem `tests` enquanto ela roda.

## Casos e testes em aberto

- Nenhum teste desta frente está vermelho.

## Eventos

- 2026-12-08 — revisão rodada 2: R1 HIGH (ID inválido antes da 1ª seção passava no lint) e R2 MED (`--stats` fora da regressão), aplicados com teste.
- 2026-12-08 — revisão rodada 3: R1 MED (dígito Unicode no curador), aplicado com teste; o fluxo bateu no teto de 3 rodadas e o Roberto decidiu a 4ª com uma engine só.
- 2026-12-08 — o CI do push `fdd4223` reprovou `stats-valido` no Linux (o awk do macOS alinha a coluna por bytes, o gawk por letras; "Domínio"): nada foi publicado. Reproduzido em docker (python:3.12 + GNU Awk 5.2.1), conserto só no teste (`d204b9c`), enviado com o OK do Roberto.
- 2026-12-08 — o CI de `d204b9c` passou no Linux, mas a fatia 1 do Windows (que já tinha falhado em `fdd4223` e não foi lida na hora) reprovou `lint-valido`, `lint-colapso` e `lint-delta-ok`: o `wc -w` conta `·` e `—` como palavra conforme o locale (32 contra 28). A contagem de palavras saiu da comparação (`94b79be`), enviado com o OK do Roberto.
