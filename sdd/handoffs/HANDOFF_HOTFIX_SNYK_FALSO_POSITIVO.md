# HANDOFF: HOTFIX_SNYK_FALSO_POSITIVO

> Ficha da feature, 1 arquivo por feature. Vive no repositório (`sdd/handoffs/HANDOFF_HOTFIX_SNYK_FALSO_POSITIVO.md`), não na memória de nenhum agente. Frente F47 da fila.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_SNYK_FALSO_POSITIVO |
| **Objetivo** | Tirar o Snyk FAIL/HIGH (W007, "insecure credential handling") da `sdd-investigar` no skills.sh, sem afrouxar nenhuma regra: o agente deixa de segurar acesso ao banco e a skill ganha a regra da senha colada. |
| **Status** | ✅ publicada em `v2.45.2` (`main` = `92e96ff`), 2026-12-07. O recibo externo (a página Snyk em Warn ou Pass) ainda não existe: depende de gerar o starter. |
| **Última sessão** | 2026-12-07 |
| **Branch / pasta** | `hotfix-snyk-falso-positivo` · `/Users/robertoduarte/rdd-worktrees/sdd-open-hotfix-snyk-falso-positivo` |
| **Artefatos** | `sdd/archive/HOTFIX_SNYK_FALSO_POSITIVO/` (BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, GOVERNANCA_REVIEW, LEDGER_REVISAO) · `sdd/reports/evidence/HOTFIX_SNYK_FALSO_POSITIVO/` · `sdd/releases/HOTFIX_SNYK_FALSO_POSITIVO/s1_v2.45.2.yaml` |
| **Verify Gate** | 🟢 0 em `92e96ff` (`--strict`; suíte inteira 3.804 testes, 15 pulados, exit 0) — `bash sdd/bin/verify-gate.sh --strict sdd/archive/HOTFIX_SNYK_FALSO_POSITIVO/DEFINE_HOTFIX_SNYK_FALSO_POSITIVO.md` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-07 · s1 · 2.45.2 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main ⇒ v2.45.2) · trilha completa · 92e96ff
<!-- publicado:fim -->

## Feito

- A `sdd-investigar` 1.0.2 consulta o banco só pela ferramenta de leitura que o aluno já abriu, ou entrega a consulta pronta; nunca pede nem guarda acesso — prova: `tests/test_hotfix_snyk_falso_positivo.py` (AT-001, AT-002) e as sabotagens em `evidence/…/AT-001.sabotagem*.log`.
- Regra nova "Senha colada não fica" — prova: AT-003 e `AT-003.sabotagem.log`.
- Nenhuma proibição saiu e o lint não mudou — prova: `test_f34_sdd_investigar.py` (75) e `AT-004.log`.
- Pacote publicado conferido: checksum OK, `sdd-investigar` 1.0.2, sem a frase antiga.

## Falta

1. ✨ **Recibo do Snyk (humano, é o aceite da frente).** Gerar o sdd-starter (`gerar-starter.py`, decisão do Roberto) e, depois da nova auditoria do skills.sh, abrir `https://skills.sh/robertodiasduarte/sdd-starter/sdd-investigar/security/snyk`: **Warn ou Pass** fecha a frente; **Fail** refuta a hipótese A-001 e abre a abordagem 3 do BRAINSTORM (nota de falso positivo e pedido de revisão à Snyk), sem reescrever o texto às cegas. Não está documentado se o skills.sh reaudita sozinho: se a data "Audited on" não mudar em 7 dias, pedir por issue em `vercel-labs/skills`.
2. ✨ Scan local opcional antes de gerar o starter: `uvx snyk-agent-scan@latest .agents/skills/sdd-investigar` (exige `SNYK_TOKEN`; envia o texto da skill à Snyk; v0.6+ diz `insecure_credential_handling`, não "W007"). Sinal extra, não prova.
3. 🐛 `test_f42_quadro_token_arquivo` (AT001_Guardar) tem uma corrida: digita o token ao ler o pedido, antes de o `read -s` desligar o eco, e derrubou o job do piso (macOS) no CI da v2.45.2 (passou na reexecução). Fila: **F48**.
4. Lint, landmines, drift, testes do diff e smokes foram pulados: o repositório do pacote não tem `sdd/config.yaml`; a suíte inteira rodou à parte.
5. Revisão externa: as rodadas 2 e 3 ficaram sem auditor (sem `OPENROUTER_API_KEY` no ambiente); a rodada 4 saiu completa, com auditor de outro fornecedor e 0 achados.
6. **Curadoria: na fila** (`sdd/curadoria/fila/HOTFIX_SNYK_FALSO_POSITIVO/20261207T195236Z`): 7 deltas, 2 candidatos (o CHANGELOG na pasta da skill é lido pelo scanner; dois-pontos no `compatibility` quebra o YAML); o lote da `sdd-playbook` julga.

## Definition of Done

- [x] Verify Gate verde: 6 ATs, 7 testes novos (5 vermelhos antes), 8 sabotagens pegas.
- [x] Revisão externa com ledger e `--conferir` CONFERE (4 rodadas).
- [x] Release `v2.45.2` publicada e pacote conferido.
- [ ] Recibo externo: a página Snyk da `sdd-investigar` em Warn ou Pass (item 1 de Falta).

## ⛔ Landmines desta feature

- O scanner de uma vitrine lê a **pasta inteira** da skill: um CHANGELOG que conta o conserto com as palavras tiradas devolve o gatilho. Teste a ausência em todo `.md` e `.json` da pasta.
- `compatibility` com "Rótulo: texto" sem aspas é YAML inválido; o `skill-lint.py` reprova, o teste de texto não.
- A marca de início de papel (`marca-fase.sh inicio papel-…`) grava o trace: faça **antes** do snapshot da fronteira, senão ela acusa `FORA:`.
- `tail` na captura de uma suíte engole o "Ran N tests" e deixa o `[exit=]` vazio: guarde a saída inteira e o exit real.

## Casos e testes em aberto

- O teste da F42 do item 3 de Falta. Nenhum teste desta frente está vermelho.

## Eventos

- 2026-12-07 — a revisão pós-build da rodada 1 achou 2 problemas MED (a proibição de pedir e guardar acesso tinha caído do texto; o CHANGELOG devolvia o vocabulário do alerta); ambos aplicados com teste.
- 2026-12-07 — o job do macOS do CI da v2.45.2 falhou por uma corrida do teste da F42; reexecutado só ele, passou, e a tag saiu.
