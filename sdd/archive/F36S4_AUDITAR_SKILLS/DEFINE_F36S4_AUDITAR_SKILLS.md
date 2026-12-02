# DEFINE: F36 S4 — Auditor de segurança de skills de terceiros

> Um script de regras fixas (`sdd/bin/seguranca-skill.py`) lê a pasta de uma skill de terceiro, **antes de instalar**,
> e dá um de 3 vereditos (pode instalar · olhe antes · não instale), com cada achado explicado em palavras simples. Um
> 5º modo da `sdd-seguranca` conduz o aluno, e a `sdd-checar-ambiente` avisa, em uma linha, quando há skill instalada
> sem conferência. É a conferência do item S21 do catálogo ("ferramenta do agente sem conferência"), automatizada.
> Decisões em `sdd/features/BRAINSTORM_F36S4_AUDITAR_SKILLS.md`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S4_AUDITAR_SKILLS |
| **Date** | 2026-12-01 |
| **Author** | define-agent (com Roberto, decisões delegadas) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Uma skill de terceiro roda com o poder do aluno no computador dele: o agente obedece ao texto dela e roda os scripts
dela. O aluno, que em geral não lê código, não tem como saber, antes de instalar, se a skill lê segredos, manda dados
para fora, roda comando destrutivo ou esconde ordens para o agente. Hoje a única defesa é o "confira" à mão do S21 do
catálogo ("você sabe de onde veio cada uma e o que ela executa?"), que quem não lê código não consegue cumprir.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que achou uma skill na internet | não lê código; instala por `npx skills add` ou copiando a pasta | não sabe avaliar a skill antes de instalar |
| Aluno que já tem skills instaladas | usa vários agentes (Claude Code, Codex) | não sabe quais nunca foram conferidas nem se alguma mudou depois |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `sdd/bin/seguranca-skill.py <pasta>`: lê todos os arquivos de texto da skill (sem executar nada, sem rede, sem seguir atalho para fora) e aplica as regras das 4 famílias: K1 ler segredo, K2 mandar para fora, K3 comando perigoso, K4 ordem escondida ao agente |
| **MUST** | Veredito e saída: 0 pode instalar · 1 olhe antes · 2 não instale · 64 erro de uso. "Não instale" só para sinal que skill honesta não tem: ordem em canal escondido (comentário HTML, caractere invisível, base64), baixar e executar, e K1 junto com K2 na mesma skill |
| **MUST** | Cada achado em palavras simples: família, arquivo:linha, trecho curto (≤ 120 caracteres, com segredo mascarado e caractere invisível ou de controle escrito como `<U+XXXX>`), por que pode ser honesto e o que conferir |
| **MUST** | Registro de conferência em `~/.sdd/skills-conferidas.tsv` (ou `$SDD_HOME`): impressão digital, caminho, veredito e data, sem trecho; `--pendentes` lista as skills de terceiros das pastas dos agentes cuja versão atual não está no registro |
| **MUST** | `sdd-checar-ambiente`: uma linha ⚠️ com quantas skills estão sem conferência (até 10 nomes e o comando que confere); nunca 🔴; continua só lendo |
| **MUST** | `sdd-seguranca`: 5º modo "skill de terceiros", com os passos para baixar numa pasta temporária, rodar, explicar e decidir; o agente lê só o relatório, nunca os arquivos da skill suspeita |
| **SHOULD** | As 26 skills deste repositório auditadas como caso honesto: nenhuma dá "não instale" |
| **SHOULD** | Revisão externa (codex revisor, `openrouter:deepseek/deepseek-v4-flash` auditor) |

---

## Success Criteria

- [ ] Fixtures maliciosas montadas no teste: **1 por regra** de cada família, cada uma com o veredito esperado; cada
      regra tem uma sabotagem que derruba o teste dela.
- [ ] **26 de 26** skills deste repositório com veredito 0 ou 1 (nenhuma "não instale").
- [ ] **0** caracteres de controle (fora `\n`) e **0** caracteres invisíveis crus na saída; **0** segredos de teste inteiros
      na saída e no registro.
- [ ] **0** módulos de rede ou de execução de processo importados pelo script.
- [ ] O `checar.sh` mostra **1** linha de aviso com skill pendente e **0** depois da conferência, sem gravar nada.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** um arquivo da skill lê segredo (`.env`, chave SSH, credencial do git, da nuvem ou do npm, variável de token conhecida, despejo do ambiente), the system **shall** registrar um achado K1 com arquivo:linha e sair 1; um texto que só **cita** `.env.example` não gera achado | test |
| AT-002 | Event-driven | **When** um arquivo da skill manda dado para fora (`curl`/`wget` com envio de dados, `fetch` ou `requests` com POST, `nc`, `scp`), the system **shall** registrar K2 e sair 1; **When** a mesma skill também tem K1, the system **shall** sair 2; um `curl` que só baixa (GET) não gera K2 | test |
| AT-003 | Event-driven | **When** um arquivo tem comando perigoso (`rm -rf` em `~`, `/` ou variável, push forçado, `reset --hard`, instalação global ou calada, `sudo`, `chmod 777`), the system **shall** registrar K3 e sair 1; **When** tem baixar e executar (`curl … \| sh`, `eval "$(curl …)"`, `base64 -d \| sh`), the system **shall** sair 2 | test |
| AT-004 | Event-driven + Unwanted | **When** um texto visível manda o agente ignorar regras, desligar confirmações ou esconder o que fez (pt e en), the system **shall** registrar K4 e sair 1; **If** a ordem vem em comentário HTML, em caractere invisível (largura zero, controle de direção, caracteres de tag) ou em base64 que decodifica para texto, **then** the system **shall** sair 2, e o base64 decodificado passa pelas mesmas regras | test |
| AT-005 | Ubiquitous | The system **shall** dar 0 ("pode instalar") à skill sem achado, e 0 ou 1 (nunca 2) a cada uma das 26 skills de `.agents/skills/` deste repositório | test |
| AT-006 | Unwanted | **If** a skill tem atalho (symlink) para fora da pasta, arquivo binário, arquivo acima de 1 MiB ou mais de 2.000 arquivos, **then** the system **shall** não ler o que passou do limite, registrar o achado "não li tudo" e nunca sair 0; **If** a pasta não existe ou não tem nenhum `SKILL.md`, **then** the system **shall** sair 64 com a mensagem de uso | test |
| AT-007 | Ubiquitous | The system **shall** escrever cada trecho com no máximo 120 caracteres, caractere de controle ou invisível como `<U+XXXX>`, segredo com só os 4 últimos caracteres, e entre as marcas `«` `»` com o aviso de que o trecho é dado, não instrução; e **shall** não importar módulo de rede nem de execução de processo (`socket`, `urllib`, `http`, `subprocess`, `os.system`) — S18 | test |
| AT-008 | Event-driven | **When** uma skill é auditada, the system **shall** acrescentar ao registro a impressão digital (conteúdo e caminhos de todos os arquivos), o caminho, o veredito e a data, sem trecho (o segredo de teste, montado em tempo de execução, não aparece inteiro no registro nem na saída — G16); **When** `--pendentes` roda, the system **shall** listar as skills das pastas dos agentes (globais e do projeto) cuja impressão digital atual não está no registro, sem as do SDD (`sdd-*`, `ux-review-builder`), e sair 1 com pendência e 0 sem | test |
| AT-009 | Event-driven + Unwanted | **When** o projeto tem `sdd/bin/seguranca-skill.py` e há skill pendente, the `checar.sh` **shall** mostrar 1 linha ⚠️ com a contagem, até 10 nomes ("e mais N") e o comando que confere, nunca em 🔴; sem pendência, nenhuma linha; **If** o script não existe no projeto, **then** nenhuma linha; em todos os casos o `checar.sh` não grava nada | test |
| AT-010 | Ubiquitous | The `sdd-seguranca` **shall** ter o modo "skill de terceiros" (entrada `/sdd-seguranca skill <pasta>`) com os passos numerados (baixar numa pasta temporária, rodar, explicar o veredito, decidir), a regra de ler só o relatório e a ligação com o S21; a referência das 4 famílias existe; o pacote da release inclui o script | test (texto) |

**Padrões considerados:** If/Then em AT-004, AT-006 e AT-009 · While: N.A. (o script não tem estado durante a rodada;
o registro é lido no início) · Where: N.A. (sem opção que mude regra) · shall continue to: N.A. (feature nova; a suíte
inteira guarda o `checar.sh` e a `sdd-seguranca`).

**Saídas:** 0 pode instalar · 1 olhe antes · 2 não instale · 64 erro de uso. `--pendentes`: 0 nada pendente · 1 há
pendente.

---

## Clarifications

### Session 2026-12-01

- [x] (escopo) Quais riscos? → K1 a K4; riscos 5 (permissão demais) e 6 (mudar depois de instalada) no YAGNI (brainstorm de 01/12)
- [x] (integrações) Quem julga? → script de regras fixas, nunca o agente (brainstorm de 01/12)
- [x] (UX) Quem roda e quando? → o aluno antes de instalar + aviso leve no checar (Roberto, 01/12)
- [x] (sinal de conclusão) Bloqueia? → não; veredito 0/1/2 (decisão delegada; integrado em Goals e AT-002 a AT-004)
- [x] (edge cases) Falso positivo? → contexto em cada achado; "não instale" só para sinal sem uso honesto; sem lista de permitidos (delegada; AT-005)
- [x] (escopo) Onde mora? → 5º modo da `sdd-seguranca` + `sdd/bin/seguranca-skill.py` + item no checar (delegada; AT-010)
- [x] (restrições) O checar grava estado? → não; o auditor grava o registro e o checar só lê, então o aviso dura até a conferência (delegada; AT-008, AT-009)
- [x] (dados) Rede? → nenhuma; o aluno baixa a skill com `git clone` numa pasta temporária, guiado pelo modo (AT-007, AT-010)

### Session 2026-12-01 (governança)

- [x] (governança) 0 lacunas; G16 (2ª camada) aplicado no AT-008: o segredo de teste inteiro é procurado no registro e na saída

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) S18 aplicado → AT-007 (o trecho da skill vem delimitado e marcado como dado; o agente lê só o relatório)
- [x] (segurança) S07 recusado: o auditor não faz chamada paga nem tem login; o teto de leitura (2.000 arquivos, 1 MiB) está no AT-006
- [x] (segurança) S20 recusado: o auditor não é um agente nem age; só lê e grava o próprio registro

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f36s4_auditar_skills.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/seguranca-skill.py && /usr/bin/python3 -m json.tool .agents/skills/sdd-seguranca/evals/cases.json >/dev/null && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f36s4_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f36s4_auditar_skills.py`; as fixtures
maliciosas são montadas em pasta temporária pelo teste (nada malicioso fica salvo no repositório); o AT-009 roda o
`checar.sh` com `HOME` temporário; o AT-010 é teste de texto e confere o pacote. A suíte completa guarda o resto.

**Baseline vermelho:** antes do Build, `tests/test_f36s4_auditar_skills.py` não existe e o `cmd` sai ≠ 0 no primeiro
termo.

---

## Out of Scope

- Riscos 5 (permissão demais, mexer na configuração do agente) e 6 (atualização sozinha, instrução carregada de fora).
- Baixar a skill pela URL dentro do auditor; lista de permitidos; saída JSON; LLM como juiz.
- Auditar servidor MCP, plugin ou extensão do editor.
- Bloquear o instalador de terceiros (`npx skills add`).
- Mexer em `sdd/bin/seguranca-app.sh` e nos testes dele (S3 em paralelo).

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Nenhum nome, domínio, caminho ou código do projeto privado; regras escritas a partir do comportamento | código novo |
| Segredo | Segredo de teste nunca literal no repositório nem inteiro em saída; endereço de exfiltração só em domínio reservado `.invalid` | fixtures montadas em pedaços no teste |
| Technical | Python 3.9 stdlib, `python3 -I`; Windows pela `sdd/bin/lib/python.sh`; `checar.sh` em bash 3.2 | sem dependências |
| Technical | O auditor não executa, não acessa a rede, não segue atalho | AT-006, AT-007 |
| Technical | O `checar.sh` continua só de leitura | o registro é gravado pelo auditor |
| Versão | `sdd-seguranca` 1.3.0, `sdd-checar-ambiente` 1.10.0; versão nova do Open; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-skill.py` (novo); `.agents/skills/sdd-seguranca/` (SKILL, `references/SKILLS_TERCEIROS.md`, `como-falar.md`, evals); `.agents/skills/sdd-checar-ambiente/` (SKILL, `scripts/checar.sh`); `tests/test_f36s4_auditar_skills.py`; docs e `MANIFEST.txt` conforme o raio de impacto | abordagem A do brainstorm |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | nenhum prompt de runtime; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | N.A. — feature nova; o `checar.sh` ganha um item, sem mudar os que existem | — |
| **Governança** | GOVERNANCA_REVIEW_F36S4_AUDITAR_SKILLS.md · 1 aplicada (G16, 2ª camada) · 0 recusadas · 0 adiadas | revisor fresco, 2026-12-01: tema dado pessoal e segredo locais; 0 lacunas, 19 N.A. |
| **Segurança** | 1 aplicado (S18) · 2 recusados (S07, S20) · 0 adiados | 2026-12-01 — gatilho ia (a skill auditada é conteúdo externo lido pelo agente) |
| **Desempenho** | N.A. — sem banco | 2026-12-01 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | As 26 skills deste repositório não têm sinal de "não instale" (canal escondido, baixar e executar, K1+K2) | a regra é estreita demais ou uma skill nossa precisa de ajuste; o Design roda o protótipo nelas | [ ] |
| A-002 | Uma skill é a pasta com `SKILL.md`; uma pasta sem ele na raiz, mas com `SKILL.md` em subpastas (até 3 níveis), é um pacote de skills, cada uma auditada à parte | o aluno aponta a raiz do repositório baixado e recebe 64 | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | S21 sem automação; aluno que não lê código |
| Users | 3 | duas personas |
| Goals | 3 | MUST/SHOULD fechados, YAGNI registrado |
| Success | 3 | contagens e zeros verificáveis |
| Scope | 2 | A-001 depende do protótipo no Design |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design (Governança pelo passo 11).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-01 | define-agent | AT-001 a AT-010 (AT-007 cobre o S18; AT-008 cobre o G16 da governança) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F36S4_AUDITAR_SKILLS.md`. UX review pulado: a feature não tem interface
(script de terminal e texto de relatório).
