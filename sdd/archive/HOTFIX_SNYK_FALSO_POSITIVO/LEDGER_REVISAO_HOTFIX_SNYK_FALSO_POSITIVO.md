# Ledger da revisão — HOTFIX_SNYK_FALSO_POSITIVO

Revisor 1: codex (gpt-6.1-sol). 2º revisor: claude (claude-opus-5-5), acionado na rodada 1 porque o revisor 1 saiu raso
(24 s, 0 achados). Auditor `openrouter:deepseek/deepseek-v4-flash` não rodou em nenhuma rodada: exit 65, sem
`OPENROUTER_API_KEY` no ambiente desta sessão (diversidade da auditoria: nenhuma).

sem achados: rodada=D1 EXTERNAL_REVIEW_20261207-121058

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=1 | teste: `test_caminho_de_dados_pela_ferramenta_do_aluno_ou_consulta_pronta` · SKILL.md volta a "nunca peça nem guarde acesso ao banco" (7a86b40); sabotagem em `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-001.sabotagem-R1.log` | sim | EXTERNAL_REVIEW_20261207-121727 |
| R2@claude | MED | APLICADA | rodada=1 | teste: `test_sem_usuario_do_agente_nem_credencial_em_arquivo_nenhum_da_pasta` · CHANGELOG reescrito sem o vocabulário; o teste varre todo .md/.json da pasta (7a86b40); sabotagem em `AT-001.sabotagem-R2.log` | nao | EXTERNAL_REVIEW_20261207-121727 |

sem achados: rodada=2 EXTERNAL_REVIEW_20261207-122031
sem achados: rodada=3 EXTERNAL_REVIEW_20261207-122436
sem achados: rodada=4 EXTERNAL_REVIEW_20261207-124303
