# DEFINE: Chave secreta barrada no commit e antes de publicar

> O alarme de commit e a verificação antes de publicar recusam as mesmas chaves secretas, deixam passar as chaves
> públicas, e quem já vazou uma chave recebe o roteiro de troca.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SECRETA_NO_COMMIT |
| **Código** | F60.1 |
| **Date** | 2026-12-16 |
| **Author** | define-agent |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Uma chave secreta colada no código, como a `sb_secret_` do Supabase, entra no commit sem nenhum aviso e, solta no código,
passa também pela verificação antes de publicar. A chave pública, que pode aparecer, às vezes é barrada por engano
(medição de 16/12 no `BRAINSTORM_CHAVE_SECRETA_NO_COMMIT.md`).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que publica app feito com IA | dono do projeto, sem hábito de git | a chave vai para o histórico sem ele saber, e cada push a leva junto |
| Quem já vazou uma chave | dono da conta no serviço | apaga o arquivo e acha que resolveu; não sabe conferir que a chave antiga parou |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O commit recusa as chaves secretas da lista em todo projeto com os hooks do SDD Open, sem Python nem gitleaks |
| **MUST** | A verificação antes de publicar recusa a mesma lista |
| **MUST** | `anon` e `sb_publishable_` passam nas duas, com ou sem gitleaks |
| **MUST** | O valor da chave nunca é impresso |
| **MUST** | Roteiro de troca: geral, com as duas chaves do Supabase detalhadas |
| **SHOULD** | A mesma dispensa na linha vale em todos os pontos |

**A lista** (os tipos de `VALOR_SECRETO` em `sdd/bin/seguranca-motor.py`):

| Tipo | Formato |
|---|---|
| Supabase, chave nova | `sb_secret_` |
| Supabase, chave antiga | JWT com o papel `service_role`, solto ou em variável |
| OpenAI, Anthropic, OpenRouter | `sk-`, `sk-proj-`, `sk-ant-…`, `sk-or-…` |
| Stripe | `sk_live_`, `rk_live_` |
| GitHub | `ghp_`, `gho_`, `ghs_`, `ghu_`, `github_pat_` |
| AWS | `AKIA`, `ASIA` |
| Chave privada | cabeçalho PEM seguido do corpo |

---

## Success Criteria

- [ ] 100% dos formatos da lista recusados no commit e no `segredos.py`, soltos no código e em variável
- [ ] 0 recusa para `anon` e `sb_publishable_` em 3 posições: soltas, em variável `…ANON_KEY` e em variável `…API_KEY`
- [ ] 0 ocorrência do valor completo da chave na saída; no máximo os 4 últimos caracteres
- [ ] 1 expressão, com as cópias iguais conferidas por teste
- [ ] 0 chave com forma real gravada no repositório: os testes as montam em tempo de execução

---

## Acceptance Tests

"Alarme" é a busca por chave no commit: roda no dispatcher (`sdd/hooks/pre-commit`) de todo projeto com os hooks do SDD
Open, mesmo com `sdd.higieneDado` desligado, e também no `pre-commit.sh` da `sdd-higiene-dado` copiado em `.git/hooks`; "publicação" é
o que a `sdd-release` roda antes do OK: a varredura padrão **e** `seguranca-varredura.sh --segredos`. Hoje o modo
completo roda só a primeira, que não vê os commits da frente nem a chave em variável.

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** uma linha adicionada ao commit contém uma chave de qualquer formato da lista, solta ou em variável, the alarme **shall** recusar o commit (exit 1) e mostrar arquivo, linha e tipo, uma vez por achado, com `sdd.higieneDado` ligado ou desligado | test |
| AT-002 | State-driven | **While** o alarme está desligado ou foi pulado, the publicação **shall** bloquear (exit 2) cada formato da lista, no diff, em arquivo novo e num commit já feito da frente, mesmo que outro commit tenha tirado a chave, nos modos completo e iniciante da `sdd-release` | test |
| AT-003 | Unwanted | **If** o conteúdo só tem chave pública (`anon` ou `sb_publishable_`), solta, em variável `…ANON_KEY` ou em variável `…API_KEY`, **then** the alarme e a publicação **shall** sair 0 | test |
| AT-004 | Optional feature | **Where** o gitleaks está instalado e o projeto não tem `.gitleaks.toml`, the dispatcher **shall** recusar `sb_secret_` e `service_role` e aceitar `anon` e `sb_publishable_` | test |
| AT-005 | Event-driven | **When** a linha da chave, ou a de cima, tem `sdd-seguranca: aceito S11 — <motivo>`, the alarme, o dispatcher (com gitleaks) e a publicação **shall** liberar só aquela linha; sem motivo, ou com a dispensa em outra linha, a recusa continua | test |
| AT-006 | Unwanted | **If** uma chave é recusada ou liberada, **then** the saída do alarme, do dispatcher e da publicação **shall** não conter o valor dela, só o tipo e a máscara com no máximo os 4 últimos caracteres | test |
| AT-007 | Unwanted | **If** o computador não tem Python nem gitleaks, ou o alarme roda copiado em `.git/hooks` sem achar o catálogo, **then** the alarme **shall** recusar os mesmos formatos da AT-001; se a cópia em `.git/hooks` é de versão anterior, o `alarme.sh verificar` diz isso e o comando que atualiza | test |
| AT-008 | Ubiquitous | The expressão do `segredos.py` **shall** ser igual à da ficha S11, a do alarme **shall** ser a tradução mecânica dela para o `awk`, e cada formato da tabela "A lista" **shall** ser recusado por ela; uma cópia alterada reprova o teste | test |
| AT-009 | Event-driven | **When** uma chave é recusada, the mensagem do alarme e a da publicação **shall** apontar o roteiro de troca, e o roteiro **shall** trazer, nesta ordem, revogar ou trocar, atualizar a variável, publicar de novo e conferir que a antiga parou, com uma seção para a `sb_secret_` e outra para a `service_role`, que avisa que desligá-la desliga também a `anon` | test |
| AT-010 | Non-regression | The alarme e a publicação **shall continue to** recusar CPF, CNPJ, `.env`, certificado e planilha como hoje (só com `sdd.higieneDado` ligado), aceitar classe CSS que começa por `sk-` sem dígito e cabeçalho PEM sem corpo, e aceitar o commit que só remove uma chave | test |

O roteiro do AT-009 não manda colar a chave na conversa, e a conferência "a antiga parou" é feita pela pessoa.

---

## Clarifications

### Session 2026-12-16

- [x] (escopo) o alarme recusa ou só avisa? → recusa; AT-001
- [x] (escopo) quais chaves? → as que o motor de segurança já conhece; tabela "A lista"
- [x] (integrações) onde se confere o que vai ao ar? → no `seguranca-app.sh`, que já lê a ficha S11; a pasta de build não é lida antes de publicar
- [x] (edge cases) como liberar chave falsa? → dispensa na linha; AT-005
- [x] (escopo) até onde vai o roteiro? → geral, com o Supabase detalhado; AT-009
- [x] (restrições) como o alarme usa a lista? → cópia conferida por teste; AT-007 e AT-008
- [x] (integrações) projeto com `.gitleaks.toml` próprio → vale o do projeto, como no motor em rodada local `[auto · de rotina]`; AT-004
- [x] (UX) interface visual? → não há tela; o `/sdd-ux-review` não se aplica

- [x] (escopo) a busca por chave depende do alarme opcional? → não: roda em todo projeto com os hooks do SDD Open; CPF, CNPJ e planilha seguem opcionais (Roberto, 16/12); AT-001

### Governança

- [x] (governança) revisor fresco em 2026-12-16: 20 itens, 1 já coberto (G16, segredos fora do código), 0 lacunas, 19 N.A.

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f60_chave_secreta.py && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f60*.py' && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem ao menos um método `test_at0NN_*` em `tests/test_f60_chave_secreta.py`. AT-001 a AT-009 nascem
vermelhos contra a árvore de antes da mudança, e o resultado fica em `sdd/reports/evidence/CHAVE_SECRETA_NO_COMMIT/`.
O AT-010 é não-regressão e já passa antes. O AT-004 roda o gitleaks real quando ele está instalado e, sem ele, um
substituto que confere a configuração recebida; o BUILD_REPORT diz qual dos dois rodou. O caso pedido na abertura da
frente (`sb_secret_` e `service_role` barradas, `anon` e `sb_publishable_` não) está nos AT-001 a AT-003.

---

## Out of Scope

- Chaves do Google (`AIza`) e do Slack
- Passo a passo de troca dos outros serviços (F68, contas e chaves essenciais)
- Ler a pasta de build (`dist`) antes de publicar
- Apagar chave do histórico do git
- Testar se uma chave funciona
- Dispensa dentro de JSON, que não aceita comentário: a mensagem orienta a usar valor de exemplo ou variável
- Chave `sk-` com menos de 32 caracteres ou sem dígito, que o motor reconhece a partir de 20: barrá-la recusaria nome de classe CSS
- Conferir commit feito sem hook nenhum instalado: quem cobre é a publicação

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2, Git Bash e awk sem recursos do gawk; sem Python e sem rede no alarme | a expressão não pode usar lookahead; a exigência de um dígito no `sk-` precisa de outro meio |
| Technical | o alarme é copiado para `.git/hooks` | leva a expressão dentro dele |
| Technical | a ficha S11 também é lida por `seguranca-app.sh` e pela varredura | mudar a expressão muda os três; os testes deles entram no gate |
| Legal | CyberStrike é AGPL-3.0 e o SDD Open é MIT | só ideias; nenhum código ou texto dele entra |
| Security | repositório público | nenhuma chave literal, nem falsa, em teste, documento ou evidência |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-higiene-dado/`, `.agents/skills/sdd-seguranca/references/`, `.agents/skills/sdd-release/` (SKILL, `references/seguranca.md`, `scripts/segredos.py`), `sdd/hooks/pre-commit`, `tests/` | onde as verificações já moram |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/`; a skill sdd-kb cria uma base |
| **IaC Impact** | None | só arquivos do pacote |
| **LLM Prompts** | false | nomes de provedor aparecem só como formato de chave |
| **CONTEXTO de domínio** | nenhum (pulado: sem sdd/patterns/dominio.md) | recomendação do contexto-lint.sh |
| **Investigação** | pulada — o diagnóstico da ficha F60 foi conferido no código e medido no Brainstorm em 2026-12-16 | a investigação de origem está na RDD |
| **Governança** | GOVERNANCA_REVIEW_CHAVE_SECRETA_NO_COMMIT.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-16 |
| **Segurança** | N.A. — verificação local em arquivos do projeto, sem login, rota pública, banco, upload nem chamada paga | 2026-12-16 |
| **Desempenho** | N.A. — sem banco | 2026-12-16 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | a expressão sem lookahead funciona em `grep -E` e `awk` do Mac | o alarme precisaria de outro meio | [x] ensaio de 16/12 |
| A-002 | ela funciona também no Git Bash e no mawk do Linux | ajuste no alarme | [x] mawk 1.3.4, busybox e gawk em 16/12; Git Bash real fica para o CI |
| A-003 | os passos de troca das chaves no painel do Supabase seguem a documentação oficial atual | o roteiro ensinaria um caminho errado | [x] documentação oficial lida em 16/12 (DESIGN, Decision 7) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido com chaves falsas |
| Users | 2 | descritos pela ficha, sem entrevista com aluno |
| Goals | 3 | lista fechada de formatos |
| Success | 3 | contagens e exit codes |
| Scope | 3 | confirmado em dois blocos |
| **Total** | **14/15** | |

---

## Open Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-16 | define-agent | Initial version |
| 1.1 | 2026-12-16 | define-agent | avaliação do Brainstorm: AT-002 cobre o modo completo da release e os commits da frente; AT-007 cobre o alarme copiado de versão anterior; dois limites registrados |
| 1.2 | 2026-12-16 | define-agent | a busca por chave roda no dispatcher, sem depender de `sdd.higieneDado` (decisão do Roberto) |
| 1.3 | 2026-12-16 | design-agent | AT-008: a cópia do alarme é tradução mecânica, porque o `awk` não tem lookahead; AT-009: aviso da `anon` |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CHAVE_SECRETA_NO_COMMIT.md`
