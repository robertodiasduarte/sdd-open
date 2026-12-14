# DEFINE: Assinatura e versão à vista em toda skill (F66)

> Toda skill do SDD Open abre com a mesma linha: se a assinatura do pacote foi conferida, a versão do projeto e, quando
> há o que fazer, o aviso de projeto desatualizado ou de cópia de skill antiga, com o comando para resolver.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_EM_TODA_SKILL |
| **Date** | 2026-12-13 |
| **Author** | define-agent (sessão autônoma pedida pelo Roberto) |
| **Status** | Ready for Build |
| **Clarity Score** | 14/15 |
| **Entrada** | `sdd/features/BRAINSTORM_ASSINATURA_EM_TODA_SKILL.md` |

---

## Problem Statement

Só 7 das 27 skills do SDD Open mostram a linha da assinatura, e só a `sdd-new-session` e a `sdd-release` avisam de
versão nova. No caso de origem, um projeto na v2.47.2, com a v2.54.2 publicada, rodou a `sdd-roadmap` v1.3.0 (a do
pacote é a v1.7.1) três vezes numa sessão sem nenhum aviso de atraso nem de cópia velha.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno (em geral nunca usou terminal) | chama qualquer skill, muitas vezes fora do começo da frente | não vê se o pacote é o publicado, se o projeto está atrasado, nem que a skill carregada é uma cópia velha |
| Roberto (mentor e quem publica) | responde dúvidas de alunos | gasta tempo com problemas que vêm de projeto desatualizado |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Um script só, `sdd/bin/abertura.sh`, monta a abertura: a linha da assinatura, o aviso de atraso e o aviso de cópia velha. Nunca bloqueia, nunca pergunta, sempre sai 0 e nunca escreve no projeto. |
| **MUST** | Todas as skills do pacote (27 hoje, lidas da lista de pastas de `.agents/skills/`) abrem com a mesma instrução, com o nome e a versão da própria skill; a `sdd-brainstorm` com `--inicio`, a `sdd-define` com `--inicio` quando a frente não tem BRAINSTORM. |
| **MUST** | A consulta de versão continua a do `versao-nova.sh` (anônima, teto de 5 s, desligável); o resultado do dia fica guardado fora do projeto, e uma falha por 1 hora. |
| **MUST** | Os textos da F55 (`🔏 … Para verificar a integridade agora` e `⚠️ … Para conferir agora`) não mudam; o estado "conferida" ganha uma forma curta, sem o comando, fora do `--inicio`. |
| **MUST** | Só repete valores em formato fixo: versão `vX.Y.Z`, data, lugar de lista fixa, nome de skill do pacote. |
| **SHOULD** | Sem `abertura.sh` no projeto, a instrução usa o `versao-nova.sh` (presente desde a v2.17.0) e repete só a linha do exit 10 (plano B para a skill mais nova que o projeto). |
| **SHOULD** | O guia do aluno, o README (pt-BR e inglês) e o guia de atualização (pt-BR e inglês) descrevem a linha e o que fazer com cada aviso. |

---

## Success Criteria

- [ ] 27 de 27 skills com a instrução, conferido contra a lista de pastas, com o nome e a versão do frontmatter de cada uma.
- [ ] Nos 3 estados do registro × 4 estados da versão (em dia, atrasada, sem resposta, desligada) × 2 da cópia (igual, diferente), o `abertura.sh` sai 0 e imprime as linhas esperadas: 24 combinações, 0 divergências.
- [ ] 2 chamadas no mesmo dia fazem 1 consulta ao repositório; com a consulta desligada, 0.
- [ ] Sem resposta do repositório, a chamada termina em até 7 s e a seguinte, na mesma hora, em menos de 2 s.
- [ ] No estado normal, 1 linha de até 120 caracteres; no pior caso, 3 linhas.
- [ ] O auditor de skills dá a mesma nota ou melhor a cada uma das 27 skills (linha de base: 19 com 0, 8 com 1).
- [ ] A `/sdd-ux-review` termina sem achado bloqueante aberto.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Ubiquitous | Every `SKILL.md` em `.agents/skills/*/` **shall** ter, logo depois da linha da versão, a instrução de abertura que roda `bash sdd/bin/abertura.sh --skill <nome> --versao <versão>` com o `name:` e a `version:` do próprio frontmatter (a `sdd-brainstorm` com `--inicio`; a `sdd-define` com `--inicio` quando não há BRAINSTORM da frente) e o plano B pelo `versao-nova.sh`; o teste parte da lista de pastas e falha se qualquer uma ficar sem. | test |
| AT-002 | Event-driven | **When** o `abertura.sh` roda num projeto com `assinatura: conferida` e versão em dia, the script **shall** imprimir uma linha `🔏 SDD Open vX.Y.Z · Assinatura RDD conferida <lugar> em <dd/mm/aaaa> · em dia` (textos de cada estado na UX review); com `--inicio`, a linha 🔏 da F55 como ela é hoje. | test |
| AT-003 | State-driven | **While** o registro não tem `assinatura: conferida` (não conferida, sem a linha, ou sem registro), the script **shall** imprimir a linha ⚠️ da F55, sem mudança, em toda chamada. | test |
| AT-004 | Event-driven | **When** a última versão publicada é maior que a do registro, the script **shall** imprimir uma linha ⚠️ com a versão do projeto, a última publicada e o comando de atualização (os passos do clone e o `upgrade` quando `~/sdd-open` é o clone do guia, com `bin/sdd-open.sh` e `.git`; senão, o endereço da Release e o `upgrade` da pasta baixada, que é `~/sdd-open` quando ela tem o `bin/sdd-open.sh` sem `.git`). | test |
| AT-005 | Unwanted | **If** a versão passada em `--versao` difere da `version:` de `.agents/skills/<nome>/SKILL.md` do projeto, **then** the script **shall** imprimir uma linha ⚠️ com as duas versões e o caminho para usar a do projeto: o `sync` quando uma cópia gerada do projeto tem a versão carregada; senão, a `/sdd-checar-ambiente`. | test |
| AT-006 | Optional feature | **Where** a consulta está desligada (`open.check_updates: false` ou `SDD_OPEN_CHECK_UPDATES=0`), the script **shall** não consultar a rede nem o cache e dizer "aviso de versão desligado" na linha curta. | test |
| AT-007 | Event-driven | **When** o script roda de novo no mesmo dia, the script **shall** usar o resultado guardado (fora do projeto) sem consultar o repositório; uma falha guardada vale 1 hora; um cache com conteúdo fora do formato é ignorado. | test |
| AT-008 | Unwanted | **If** falta rede, o repositório não responde, o cache não grava, o registro está corrompido ou os argumentos vêm errados, **then** the script **shall** sair 0, sem pergunta, em até 7 s, sem escrever no projeto e sem repetir valor fora do formato. | test (matriz) |
| AT-009 | Ubiquitous | The guia do aluno, o README (pt-BR e inglês) e o guia de atualização (pt-BR e inglês) **shall** descrever a linha e cada aviso, e nenhum texto novo **shall** dizer que a linha prova a assinatura ou a integridade. | test |
| AT-010 | Non-regression | The `assinatura-frase.sh`, o `versao-nova.sh`, o doctor, a `sdd-new-session` e a `sdd-release` **shall continue to** funcionar como na v2.54.2 (só sem repetir o aviso de atraso que a abertura já deu na mesma resposta); as suítes existentes passam sem afrouxar asserção e o auditor de skills não piora a nota de nenhuma skill. | test |

**Padrões considerados:** While — AT-003 (estado do registro). If/Then — AT-005 e AT-008. Where — AT-006 (consulta desligada).

---

## Clarifications

### Session 2026-12-13

- [x] (1-escopo) Frequência da linha → em toda chamada, curta no normal; avisos só quando há o que fazer (BRAINSTORM, decisão 1); integrado em AT-002.
- [x] (4-NFR) Rede → cache do dia fora do projeto, falha por 1 hora (BRAINSTORM, decisão 2); integrado em AT-007.
- [x] (6-edge cases) Projeto atrasado sem o script novo → não há caminho nas skills antigas; plano B pelo `versao-nova.sh` e limite em Out of Scope (BRAINSTORM, decisão 4).
- [x] (3-UX) Uma linha ou várias → uma no normal, uma por aviso, no máximo 3; integrado em AT-002, AT-004 e AT-005.
- [x] (9-conclusão) Versões das skills → todas numa release, patch cada uma (BRAINSTORM, decisão 6).

### Decidi sozinho

- [x] (9-conclusão) Pipeline autônomo do brainstorm à release, pedido pelo Roberto em 2026-12-13.
- [x] (1.5-contexto) Cartógrafo pulado: o `contexto-lint.sh --sugerir` recomendou `pular` (sem `sdd/patterns/dominio.md`).
- [x] (2-dados) Cache em `${SDD_OPEN_CACHE:-${XDG_CACHE_HOME:-~/.cache}/sdd-open}` → fora do projeto, por usuário; desfazer: apagar a pasta.
- [x] (6-edge cases) `--versao` fora do formato ou skill fora da lista → sem aviso de cópia, sem erro → nunca bloquear.
- [x] (3-UX) Com `--inicio`, a linha 🔏 da F55 sem o "em dia" → o comando verificar fica no fim da linha, como hoje.
- [x] (4-NFR) Teto de 7 s por chamada (5 s da consulta + folga) → mesmo teto do `versao-nova.sh`; não muda o dele.

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f66_abertura.py && python3 -B -m unittest discover -s tests -p 'test_f66_abertura.py' && python3 -B -m unittest discover -s tests -p 'test_f55_assinatura_verificar.py' && python3 -B -m unittest discover -s tests -p 'test_f22_versao.py' && python3 -B -m unittest discover -s tests -p 'test_conversa.py' && python3 -B -m unittest discover -s tests -p 'test_check_versions.py' && python3 -B -m unittest discover -s tests -p 'test_docs.py' && python3 -B -m unittest discover -s tests -p 'test_f36s4_auditar_skills.py' && python3 -B -m unittest discover -s tests -p 'test_gerar_starter.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001 a AT-009: `tests/test_f66_abertura.py` (novo), uma classe por AT; nasce vermelho contra `57f54ae` (sem `abertura.sh`, sem a instrução).
- AT-002 a AT-008 rodam o `abertura.sh` de verdade com `HOME`, cache e `SDD_OPEN_REMOTO` trocados (repositório local com tags, como no `test_f22_versao.py`); a contagem de consultas vem de um `git` de mentira no `PATH` que anota cada chamada e repassa ao git real.
- AT-010: as suítes da F55, da F22, de conversa, de versões, de docs, do auditor e do gerador do starter (o DESIGN muda o `gerar-starter.py`, LM-035); e, no `test_f66_abertura.py`, a nota do auditor de cada skill contra a linha de base gravada no teste.

---

## Out of Scope

- Avisar projetos anteriores a esta versão que ainda não atualizaram: o texto das skills deles é o antigo, e nada no projeto do aluno muda sem o `upgrade`. O 1º aviso deles continua vindo da `sdd-new-session`, da `sdd-release` e do doctor (F22).
- Comparar com o clone `~/sdd-open` quando não há rede.
- Procurar cópias globais da skill (a `/sdd-checar-ambiente`, F25, faz).
- Contar quantas versões de atraso.
- Mudar o comportamento de qualquer skill além da abertura e do aviso de versão (a `sdd-new-session` e a `sdd-release` deixam de repetir o aviso que a abertura já deu na mesma resposta); mudar o `versao-nova.sh`; mudar os textos da F55.
- A tese (`sdd/TESE.md`) e a fila fora do gravador.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 (Mac) e Git Bash; sem `date` do GNU | `date +%Y-%m-%d` e `date +%s` só |
| Technical | Teto de 500 linhas por `SKILL.md` (LM-038); a `sdd-release` está em 493 | a instrução troca a linha "Assinatura." onde ela existe e cabe em 1 linha |
| Technical | Testes fixam versões de skill (LM-061) | `grep -rnF` de cada versão antiga em `tests/` antes do gate |
| Technical | Editar só `.agents/skills/`; cópias pelo sync | nada em `.claude/skills/` à mão |
| Security | A linha é lembrete, não prova; quem confere é o `verificar` | nenhum texto diz que a linha prova algo |
| Security | Consulta anônima, sem mandar nada do projeto, desligável | o `abertura.sh` chama o `versao-nova.sh` como ele é |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/abertura.sh` (novo), `sdd/bin/assinatura-frase.sh` (forma curta), `.agents/skills/*/SKILL.md`, `docs/upgrade.md`, `docs/pt-BR/upgrade.md`, `docs/pt-BR/guia-do-aluno.md`, `README.md`, `README.pt-BR.md`, `MANIFEST.txt`, `tests/` | onde cada parte do aceite mora |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/`; a `sdd-kb` cria uma base |
| **IaC Impact** | None | nada de workflow |
| **LLM Prompts** | false | muda instrução de skill, sem prompt em produção (0 sinais fortes, 0 fracos) |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | recomendação `pular` do `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — a investigação inicial da frente (`sdd/investigacoes/F66.md`, da fila) cumpre esse papel; lida em 2026-12-13 | lida no origin/main e653ce6; nada mudou nos dois scripts até 57f54ae |
| **Código** | F66.1 | `roadmap.sh codigo ASSINATURA_EM_TODA_SKILL` |
| **Governança** | N.A. — o DEFINE trata a linha de abertura das skills (assinatura, versão e cópia velha), com a mesma consulta anônima do versao-nova.sh e cache só de versão e data, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-12-13 |
| **Segurança** | N.A. — linha de comando sem login, rota pública, dado de terceiros, envio de arquivo, IA ou banco; a consulta continua a anônima e desligável do versao-nova.sh, e o script só repete valores no formato (AT-008) | 2026-12-13 |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration ou consulta | 2026-12-13 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Projetos desde a v2.17.0 têm `sdd/bin/versao-nova.sh` | o plano B não vale para eles | [x] `git tag --contains d1eda3e` → v2.17.0 |
| A-002 | As cópias geradas das skills ficam em `.claude/skills` e `.cursor/skills`, as únicas que o `sync` regenera | o aviso apontaria o `sync` errado | [x] `bin/sdd-open.sh:771-772` e `:882-889` (o Codex e o Gemini leem `.agents/skills/` direto) |
| A-003 | Acrescentar a instrução não muda a nota do auditor de skills | condição de parada 6 da frente | [ ] medir no Build contra `auditor-antes` |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | caso de origem com versões |
| Users | 3 | 2 públicos, com a dor |
| Goals | 3 | uma meta por decisão do brainstorm |
| Success | 3 | números em cada critério |
| Scope | 2 | o limite do projeto antigo é real e fica fora |
| **Total** | **14/15** | |

---

## Open Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-13 | define-agent | Versão inicial, a partir do BRAINSTORM |
| 1.1 | 2026-12-13 | define-agent | Governança (revisor fresco), segurança e desempenho N.A. |
| 1.2 | 2026-12-13 | ux-review-agent | AT-002 com o texto da UX review |
| 1.4 | 2026-12-13 | design-agent | Revisão do DESIGN D1: escopo do aviso sem repetição em Out of Scope e AT-010 |
| 1.5 | 2026-12-13 | build-agent | AT-004: o pacote baixado em `~/sdd-open` sem `.git` recebe o endereço da Release e o `upgrade` de `~/sdd-open` (rodada 2 da revisão do código, R2@claude) |
| 1.3 | 2026-12-13 | design-agent | Revisão do DESIGN: AT-006 com o texto da UX review; gate com o `test_gerar_starter`; A-002 conferida; Status |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ASSINATURA_EM_TODA_SKILL.md` (UX review e DESIGN feitos)
