# DEFINE: CHAVE_SEM_ECO_E_TESTES_DE_DATA — chave fora da tela e testes que não quebram na virada do dia (F75, com a F48)

> Os dois scripts que pedem um segredo desligam a exibição do terminal antes de pedir e a religam em qualquer saída; os
> testes de data da F62 passam mesmo quando a suíte atravessa a meia-noite.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SEM_ECO_E_TESTES_DE_DATA (frente F75; inclui a F48, o teste do token sem corrida) |
| **Código** | F75.1 |
| **Date** | 2026-12-17 |
| **Author** | define-agent |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

`guardar-chave.sh` (linhas 61 e 62) e `quadro-token.sh` (linhas 130 e 131) mostram "Cole a chave/o token" e só depois o
`read -rs` desliga a exibição: o que for colado nesse intervalo aparece na tela. E 12 testes da F62 guardam a data ao
carregar o módulo: quando a suíte atravessa a meia-noite, reprovam e seguram a Release (v2.59.0).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno | cola a chave do OpenRouter ou o token do quadro no terminal | o segredo pode sair num print ou numa gravação de aula |
| Quem publica o SDD Open | envia a tag e espera os testes do GitHub | falha intermitente no Mac e reprovação certa na virada do dia |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O segredo digitado assim que a frase aparece nunca sai na tela, nos dois scripts |
| **MUST** | A exibição volta em toda saída: Enter, valor recusado, Ctrl-C, SIGTERM, SIGHUP |
| **MUST** | Os 12 testes de data passam com a data virando entre a carga do módulo e o teste |
| **MUST** | O `assertNotIn` que confere o segredo na saída continua como está |
| **SHOULD** | Nenhum módulo de teste volta a guardar a data do dia ao carregar |

---

## Medido antes da mudança (2026-12-17)

| O quê | bash 3.2 (macOS) | bash 5.2 (Linux, contêiner) |
|---|---|---|
| Segredo digitado ao ver a frase, com 1 s entre a frase e o `read` | aparece | aparece |
| Exibição depois de Ctrl-C, SIGTERM ou SIGHUP no pedido | **fica desligada** | volta |
| Exibição depois de Enter, com ou sem valor | volta | volta |

Testes da F62 com o dia virando depois da carga dos módulos: 82 rodados, 12 reprovados, o mesmo número da v2.59.0.

---

## Success Criteria

- [ ] 0 ocorrências do segredo na saída, com 1 s de pausa forçada entre a frase e o `read`, nos 2 scripts
- [ ] Exibição ligada no fim em 6 saídas por script: valor bom, vazio, recusado, Ctrl-C, SIGTERM e SIGHUP
- [ ] 0 reprovados nos 82 testes da F62 com o dia virando (hoje: 12)
- [ ] 0 módulos de `tests/` com a data do dia calculada na carga (hoje: 2)
- [ ] 0 `assertNotIn` de segredo removidos ou afrouxados

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a chave do OpenRouter é digitada assim que a frase "Cole a chave" aparece, mesmo com 1 s entre a frase e a leitura, `guardar-chave.sh` **shall** já estar com a exibição desligada, não mostrar a chave em nenhum ponto da saída e gravá-la | test |
| AT-002 | Event-driven | **When** o token do quadro é digitado assim que a frase "Cole o token" aparece, mesmo com 1 s entre a frase e a leitura, `quadro-token.sh` **shall** já estar com a exibição desligada, não mostrar o token em nenhum ponto da saída e gravá-lo | test |
| AT-003 | Unwanted | **If** o pedido é interrompido por Ctrl-C, SIGTERM ou SIGHUP, **then** cada um dos dois scripts **shall** terminar pelo sinal, deixar a exibição ligada e não gravar nada | test |
| AT-004 | Non-regression | Depois de um valor aceito, vazio ou recusado, cada um dos dois scripts **shall continue to** deixar a exibição ligada e sair com o código de hoje (0, 1 e 1) | test |
| AT-005 | Unwanted | **If** o terminal não deixa ler o estado ou desligar a exibição (`stty` falha), **then** cada um dos dois scripts **shall** sair 1, dizer "Nada foi gravado" e não pedir o segredo | test |
| AT-006 | State-driven | **While** a exibição do terminal está ligada, o ajudante de terminal dos testes **shall** esperar antes de digitar, e reprovar com o motivo se ela não desligar no prazo | test |
| AT-007 | State-driven | **While** o dia vira entre a carga do módulo e a execução, os testes de `test_f62_decisao.py` e `test_f62_fatia.py` que usam a data **shall** passar | test |
| AT-008 | Ubiquitous | Nenhum módulo de `tests/` **shall** calcular a data do dia na carga | test |
| AT-009 | Non-regression | As suítes da F28, da F42 e da F62 **shall continue to** passar no bash 3.2, com os `assertNotIn` do segredo presentes | test |
| AT-010 | Ubiquitous | O pacote **shall** ter os arquivos novos no `MANIFEST.txt` e a skill alterada com versão nova | test |

N.A. considerado: **Where** — não há opção nova de configuração.

---

## Clarifications

### Session 2026-12-17

- [x] (escopo) A F48 entra nesta frente? → **F48 incluída na F75** (Roberto, 2026-12-17). Na release, a F48 é encerrada junto com a F75
- [x] (escopo) Que outros scripts pedem um segredo depois de mostrar a frase? → nenhum: a busca por `read` com `-s`, `stty`, `getpass` e `Read-Host` em todo o pacote acha só estes dois. A `sdd-seguranca-plataforma` (`references/token-cloudflare.md` e `scripts/lib/cloudflare/token.mjs`) ensina a pessoa a digitar `read -s VARIAVEL` no próprio terminal: ali não há frase antes da leitura, então não é este defeito
- [x] (edge cases) E se o terminal não deixar desligar a exibição? → o script não pede o segredo e sai 1: pedir assim mesmo seria mostrar (agente)
- [x] (restrições) Um ajudante só para os dois scripts? → não: `guardar-chave.sh` vive dentro de uma skill, que se copia sozinha, sem `sdd/bin/`. O mesmo padrão nos dois scripts; nos testes, um ajudante só, em `tests/apoio.py` (agente)

### Session 2026-12-17 (governança)

- [x] (governança) revisor fresco: N.A. — só a exibição do terminal e testes de data; ele recebeu também o pedido original da frente, copiado pelo ambiente, e diz ter feito a triagem só pelo DEFINE

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f75_chave_e_data.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f75*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f28_revisores.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f42*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f62*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** AT-001 a AT-008 têm um método `test_at00N_*` em `tests/test_f75_chave_e_data.py`; o AT-009 são as
suítes do `cmd` mais um método que confere os `assertNotIn`; o AT-010 é o `check-versions` e o `publish-gate` do `cmd`.

**Baseline vermelho:** sem a mudança, falham AT-001, AT-002, AT-003 (no bash 3.2), AT-005, AT-006, AT-007 e AT-008. O
AT-004 e o AT-009 já passam: quem prova que o AT-004 avalia algo é a sabotagem do Build (tirar a volta da exibição).

A suíte inteira roda à parte, antes do "pronto para publicar", e o resultado vai ao relatório.

---

## Out of Scope

- O que for digitado antes de a frase aparecer: o script ainda não começou a pedir
- Suspender o pedido com Ctrl-Z e voltar com `fg`: continua como hoje
- `tests/test_desempenho_diagnostico.py` e `tests/test_patterns_lint.py`: calculam a data dentro do teste, segundos antes de usá-la
- Mudar o relógio do `roadmap-gravar.sh`: o produto continua usando a data do computador
- Envio ao GitHub: a frente para em "pronto para publicar"

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 e Git Bash; sem dependência nova | só `stty` e `trap` |
| Segurança | Nenhum teste grava o segredo em log, e o `assertNotIn` não é afrouxado | chave e token falsos, montados em pedaços |
| Publicação | Até o AT-007 estar na `main`, nenhuma tag entre 19h e 21h de Brasília | vale para a release desta frente |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-configurar-revisores/`; `sdd/bin/quadro-token.sh`; `tests/` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | scripts e testes |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | N.A. — diagnóstico na ficha da F75, reproduzido na seção "Medido antes da mudança" | 2026-12-17 |
| **Governança** | N.A. — exibição do terminal e testes de data, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-12-17 |
| **Segurança** | N.A. — comando local, sem login, rota pública, banco, envio de arquivo nem chamada paga; o segredo na tela é o próprio objeto dos ATs | 2026-12-17 |
| **Desempenho** | N.A. — sem tabela, migration nem consulta de banco | 2026-12-17 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O `trap … EXIT` do bash roda quando o script morre por SIGINT, SIGTERM ou SIGHUP | a exibição ficaria desligada | [x] medido no bash 3.2 e no 5.2 |
| A-002 | O lado mestre do pty lê o estado da exibição | o ajudante não saberia quando digitar | [x] medido no macOS e no Linux |
| A-003 | O gravador da fila usa o Python do PATH e respeita `PYTHONPATH` | o relógio fixo não chegaria nele | [x] 12 de 82 caíram com a data trocada por ali |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | os dois defeitos reproduzidos |
| Users | 3 | aluno e quem publica |
| Goals | 3 | do pedido do Roberto |
| Success | 3 | contagens |
| Scope | 3 | F48 incluída; exclusões listadas |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há tela; muda a ordem entre a frase e a exibição, mais uma mensagem de erro.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-17 | define-agent | AT-001 a AT-010 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md`
