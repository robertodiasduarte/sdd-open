# Raio de impacto — F36 S2 (release v2.36.0)

Duas superfícies, um agente fresco cada (brief `.agents/skills/sdd-release/references/raio-de-impacto.md`), só leitura.

## 1. `sdd/bin/seguranca-app.sh` — relatório, linha do `--ficha`, exits e `--nomes`

- consumidor: sdd/bin/seguranca-varredura.sh:8 · ok — só cita o script em comentário
- consumidor: sdd/bin/seguranca-app.sh:380 (linha_ficha) · ok — `## Banco` só traz linhas "- "; campo()/data:/snn continuam casando; S01/S03/S04/S08 saem como "### Snn · "; A08-aberto é informativo
- consumidor: .agents/skills/sdd-release/references/seguranca.md:41 · ok — 2 para; 0/1/3/64 seguem
- consumidor: .agents/skills/sdd-release/SKILL.md:309 · ok
- consumidor: docs/cli-conventions.md:81 · ok
- consumidor: .agents/skills/sdd-seguranca/SKILL.md:79 · ok — banco e upload no vocabulário
- consumidor: .agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md:425 · ok — 5 regras novas batem com REGRAS
- consumidor: sdd/handoffs/HANDOFF_F36_SEGURANCA_APP.md:27, sdd/releases/F36_SEGURANCA_APP/s1_v2.35.0.yaml:8 · ok — registro histórico
- invariante: INV-001 · ok · INV-002 · ok
- ressalva (não quebra): banco fora de `app_dominios` deixa a nota "(parcial)" e o `--ficha` diz ℹ️ em vez de ✅; `references/seguranca.md:59` não cita o caso parcial

## 2. Linha `- [x] (segurança) gatilhos: <lista>` e gatilhos "da frente" (rota-publica, login, banco, upload)

- consumidor: sdd/bin/seguranca-app.sh:360-377 (gatilhos_do_define) · ok — mesma regex de main, restrita a `### Segurança`
- consumidor: sdd/bin/seguranca-app.sh:406 · ok
- consumidor: sdd/bin/verify-gate.sh:173-200 · ok — só lê `[NEEDS CLARIFICATION:` e a linha Governança
- consumidor: sdd/bin/sdd-fluxo.sh:735 · ok
- consumidor: sdd/bin/design-lint.py:240-248 · ok — lê a linha da tabela
- consumidor: sdd/bin/sdd-drive.sh:644 · ok — `- [x]` só no PROGRESS
- consumidor: .agents/skills/sdd-build/SKILL.md:317, sdd/templates/BUILD_REPORT_TEMPLATE.md:214 · ok — copiam só recusado/adiado
- consumidor: tests/test_f18_f20_textos.py:64, tests/test_f36_seguranca_app.py:793 · ok
- invariante: INV-001 · ok · INV-002 · ok
- ressalvas (não quebram): a linha é gravada por dois passos (sdd-define 12 e sdd-seguranca etapa 4; se divergirem, vale a primeira); `web/MODO_WEB.md:40` não diz "sem crases" nem lista os nomes exatos (o leitor diferencia maiúsculas e acento)

Resultado: nenhum consumidor quebrado, nenhuma invariante violada.
