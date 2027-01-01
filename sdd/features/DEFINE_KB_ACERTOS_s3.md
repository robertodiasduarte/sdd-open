# DEFINE: Starter com a sdd-kb nova e tabela de preços em dia (F107 s3)

> Quem usa o pacote inicial recebe a `sdd-kb` 2.6.0, com o exemplo corrigido, e o relatório de custo do projeto volta a
> mostrar valor em dólar para os dois modelos em uso.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s3 |
| **Código** | F107.1/s3 |
| **Date** | 2026-12-31 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |
| **Origem** | ficha da F107 (`bash sdd/bin/roadmap.sh ficha F107`) e `sdd/handoffs/HANDOFF_KB_ACERTOS.md`, seção Falta |

---

## Problem Statement

O `sdd-starter` v1.6.2, de 2026-12-31, saiu da v2.78.2 do SDD Open, uma versão antes dos acertos da `sdd-kb`: quem usa o
pacote inicial ainda copia o exemplo errado. E a tabela `sdd/precos/` não tem `claude-opus-5-6` nem `claude-sonnet-5-6`, os
modelos em uso, então 18 relatórios de custo saem com `n/d` no lugar do valor por causa de um deles.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que usa o pacote inicial | baixa a skill no `sdd-starter` e cria uma base | recebe a `sdd-kb` 2.5.0, com o exemplo que a 2.6.0 corrigiu |
| Quem mantém o SDD Open | decide o que vale o gasto | não vê quanto uma fatia custou |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `sdd-starter` gerado da v2.79.0, com a `sdd-kb` 2.6.0, e pronto para publicar |
| **MUST** | preço de `claude-opus-5-6` e `claude-sonnet-5-6` nas duas tabelas de `sdd/precos/`, copiado da página oficial |
| **SHOULD** | relatórios de custo da s1 e da s2 desta frente refeitos com os preços |

---

## Success Criteria

- [ ] 4 linhas novas em `sdd/precos/` (2 modelos em 2 tabelas), iguais à página oficial lida em 2026-12-31
- [ ] 0 `n/d` no total dos relatórios de custo da s1 e da s2, com os mesmos tokens de antes
- [ ] 1 skill diferente entre o Starter gerado e a v1.6.2 (a `sdd-kb`, 2.5.0 → 2.6.0) e 22 iguais byte a byte
- [ ] 0 versões novas do SDD Open por causa desta fatia
- [ ] Depois do OK do Roberto para publicar: Release nova do `sdd-starter`, com 23 zips, somas e atestado conferidos

---

## Mudanças decididas

### 1. Preços (US$ por milhão de tokens)

Fonte: <https://platform.claude.com/docs/en/about-claude/pricing>, lida em 2026-12-31. Linhas copiadas à letra em
`sdd/reports/evidence/KB_ACERTOS_s3/fonte-precos.md`.

| Modelo | Entrada | Saída | Cache lido | Cache criado (1 h) |
|---|---:|---:|---:|---:|
| `claude-opus-5-6` | 4 | 20 | 0.20 | 8 |
| `claude-sonnet-5-6` | 2 | 10 | 0.10 | 4 |

O preço destes dois não muda com o tamanho do prompt. O cache criado usa a coluna de 1 hora, como as linhas que já existem.

### 2. Teste que fixa a lista de modelos

`tests/test_f41_custo_da_frente.py`, `test_at006_tabela_real_deste_repositorio`: a lista exata ganha os dois modelos. A regra
do teste não muda.

### 3. Relatórios de custo

`sdd/reports/CUSTO_KB_ACERTOS_s1.md` e `sdd/reports/CUSTO_KB_ACERTOS_s2.md` refeitos por `sdd/bin/custo-feature.sh`. Ensaio de
2026-12-31, fora do projeto: total nominal de 18.9040 na s1 e ≈88.3397 na s2. Nominal é o que os tokens custariam pela tabela;
não é cobrança, porque a sessão roda numa assinatura.

### 4. Starter

`python3 scripts/gerar-starter.py --tag v2.79.0` sobre um clone do `sdd-starter` na v1.6.2, sem edição à mão. Ensaio de
2026-12-31, num clone descartável: 19 arquivos mudam, todos da `sdd-kb`, do teste dela e do `GERADO.txt`; as conferências do
próprio Starter passaram. Enviado à main do Starter, o workflow dele publica sozinho a versão seguinte (v1.6.3).

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o `custo-feature.sh` lê uma sessão com 1 milhão de tokens de cada um dos 4 tipos em `claude-opus-5-6` e outro tanto em `claude-sonnet-5-6`, com as tabelas reais de `sdd/precos/`, the system **shall** dar 32.2000 e 16.1000 de nominal e escrever `Modelos sem preço: nenhum.` | test |
| AT-002 | Ubiquitous | The system **shall** ter, nas 4 linhas novas, os números que estão em `fonte-precos.md`, o endereço oficial e a data 2026-12-31 | test |
| AT-003 | Unwanted | **If** a sessão usa `claude-haiku-5-5`, **then** the system **shall** mostrar `n/d` no nominal e citar o modelo em `Modelos sem preço` | test negativo |
| AT-004 | Non-regression | The system **shall continue to** ter, byte a byte, as 7 linhas de preço que cada tabela já tinha na v2.79.0 | test |
| AT-005 | Event-driven | **When** os relatórios de custo da s1 e da s2 são refeitos, the system **shall** trazer total nominal sem `n/d` e os mesmos totais de entrada, saída, cache lido e cache criado de antes (na s1, os da v2.79.0; na s2, os do commit `b6de63c9`) | test |
| AT-006 | Event-driven | **When** o Starter é gerado da v2.79.0, the system **shall** ter a `sdd-kb` 2.6.0, com os arquivos iguais aos de uma segunda geração feita num clone limpo, e as outras 22 skills iguais byte a byte às da v1.6.2 | test |
| AT-007 | Non-regression | The system **shall continue to** sair 0 em todas as conferências do próprio Starter, rodadas sobre o gerado (arquivos gerados, conteúdo proibido, versões contra a v1.6.2, testes, validador da `sdd-kb` e montagem), e montar 23 zips | test |
| AT-008 | Unwanted | **If** o Starter conferido tem um arquivo editado à mão ou saiu de outra tag, **then** the system **shall** reprovar com saída diferente de 0 e dizer o arquivo ou a tag | test negativo |
| AT-009 | Non-regression | The system **shall continue to** ter a v2.79.0 como última versão do SDD Open: os arquivos da fatia dão `NAO_PUBLICA` no `push-de-papel.py` | test |

**While:** N.A. — nenhum programa desta fatia guarda estado. **Where:** N.A. — nenhuma opção de configuração nova.

---

## Clarifications

### Session 2026-12-31

- [x] (escopo) O Starter publicado hoje já resolve a s3? → não: traz os revisores novos, mas a `sdd-kb` 2.5.0; integrado em Problem Statement
- [x] (escopo) O `claude-haiku-5-5` entra na tabela? → não: decisão do Roberto de 2026-12-04, porque o preço muda por faixa de tamanho; integrado em Out of Scope e AT-003
- [x] (dados) De onde vem o preço? → da página oficial, com a linha copiada à letra; integrado em Mudanças decididas
- [x] (integrações) O preço novo gera versão do SDD Open? → não: `push-de-papel.py` deu `NAO_PUBLICA` para as tabelas e o teste; integrado em AT-009

### Governança

- [x] (governança) 0 lacunas; a recomendação G11 (vigência do preço e tarifa no relatório) fica para depois: mudaria o programa de custo, fora do escopo

---

## Verify Gate

O comando roda os testes desta fatia, o módulo de custo que já existe e o conferidor do Starter. O conferidor recebe a pasta do
Starter gerado, que fica fora deste repositório; sem a pasta, sai diferente de 0.

```yaml
verify_gate:
  kind: test
  cmd: "bash sdd/reports/evidence/KB_ACERTOS_s3/gate.sh"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

O `gate.sh` imprime uma linha por AT, que começa pelo id, com PASS e FAIL. A pasta do Starter vem da variável `SDD_STARTER_CLONE`;
sem ela, vale `$HOME/rdd-worktrees/sdd-starter-f107`. Ele fica na pasta de evidências, e não em `sdd/bin/gates/`, porque mudar
`sdd/bin/` geraria uma versão nova do SDD Open.

---

## Out of Scope

- `claude-haiku-5-5` em `sdd/precos/` (decisão do Roberto de 2026-12-04)
- Relatórios de custo das outras frentes, que seguem com `n/d` até cada uma refazer o seu
- Relatório somado da frente: o `custo-feature.sh --frente F107` não acha os relatórios por fatia; mudar isso mexe em `sdd/bin/`
- Mudança de texto em skill, base ou gerador, e versão nova do SDD Open
- Preços dos revisores externos em `sdd/review/precos.tsv` (F108) e em `sdd/evals/` (F106)
- As outras sobras da ficha da F107
- Período de vigência de cada preço e a tarifa escrita no relatório (governança, 2ª camada, G11): o histórico do git guarda a tabela de cada data

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | O Starter não se edita à mão: a CI dele recusa | todo ajuste de texto é feito aqui e sai na próxima geração |
| Technical | O envio à main do Starter publica sozinho | o envio só acontece com o OK do Roberto, no fim |
| Process | Se sair outra versão do SDD Open antes do envio, parar e perguntar de qual tag gerar | evita publicar um Starter que já nasce atrasado |
| Process | Repositório público | relatórios só com números, sem caminho da máquina nem texto de sessão |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/precos/`, `tests/`, `sdd/reports/` e o repositório `sdd-starter` | nada em `.agents/skills/`, `sdd/bin/` ou `scripts/` |
| **KB Domains** | nenhum | preço de modelo e empacotamento não têm base |
| **IaC Impact** | None | só arquivos |
| **LLM Prompts** | false | os nomes de modelo são linhas de uma tabela de preços; nenhum prompt muda |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | conferido em 2026-12-31 |
| **Investigação** | N.A. — o levantamento está em "Mudanças decididas", com o ensaio de cada parte | conferido em 2026-12-31 |
| **Governança** | GOVERNANCA_REVIEW_KB_ACERTOS_s3.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-31 |
| **Segurança** | N.A. — sem login, rota pública, dado de terceiros, envio de arquivo, IA nem banco: tabela de preços, relatórios só com números e pacote gerado | 2026-12-31 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto | 2026-12-31 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-31 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-31 |
| **Revisão IRPF** | N.A. — sem termo do alarme | 2026-12-31 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | As sessões usam o modo padrão; o modo rápido custa o dobro e o registro não o separa | o nominal sairia abaixo do real | [ ] |
| A-002 | O cache criado é quase todo de 1 hora, como medido em 2026-12-04 | com 5 minutos, o nominal sairia acima do real | [ ] |
| A-003 | O workflow do Starter segue publicando sozinho depois do envio à main | a publicação pararia, sem efeito no SDD Open | [x] v1.6.2 publicada por ele em 2026-12-31 |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | versões e modelos nomeados |
| Users | 3 | quem baixa e quem mantém |
| Goals | 3 | três, em ordem |
| Success | 3 | todos com número |
| Scope | 3 | fora de escopo com motivo |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-31 | define-agent | Versão inicial |
| 1.1 | 2026-12-31 | define-agent | Governança sem lacunas; Roberto Dias Duarte autorizou construir e seguir até o fim |
| 1.2 | 2026-12-31 | build-agent | AT-007 classificado como não regressão: o Starter v1.6.2 já passava nas mesmas conferências; a exigência não mudou |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_KB_ACERTOS_s3.md`
