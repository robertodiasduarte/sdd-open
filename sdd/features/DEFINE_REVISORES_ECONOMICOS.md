# DEFINE: REVISORES_ECONOMICOS

> A skill de revisores passa a sugerir só modelos aprovados na medição e a oferecer "a sua assinatura revisa, um modelo barato audita"

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | REVISORES_ECONOMICOS |
| **Código** | F108.1 |
| **Date** | 2026-12-31 |
| **Author** | define-agent, com o mantenedor |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A `sdd-configurar-revisores` sugere, a quem vai usar o OpenRouter, o auditor que a medição da F106 eliminou (41 de 60 acertos) e
um revisor que ela não mediu. Quem tem um agente só não vê a combinação mais econômica (a assinatura revisa, o OpenRouter
audita), e a estimativa "até ≈ US$" é passada por mudanças grandes.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem tem um agente por assinatura | aluno | a skill manda pagar os dois papéis, e não diz que o agente revisa o que ele mesmo construiu |
| Quem não tem agente da lista e usa o OpenRouter | aluno | recebe um auditor reprovado |
| Quem tem dois ou mais agentes | aluno | o agente que constrói é sugerido como revisor |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Sugerir só modelo aprovado na medição para aquele papel |
| **MUST** | Oferecer primeiro, a quem tem um agente só, "a assinatura revisa, o OpenRouter audita" |
| **MUST** | Avisar, ao configurar, quando o agente que constrói também revisa, e dizer a saída |
| **SHOULD** | Estimativa com o custo comum, sem prometer teto |
| **SHOULD** | Recomendar limite de US$ 5 por mês na chave, com renovação mensal |

---

## Success Criteria

- [ ] Nos 3 cenários (0, 1 e 2 agentes), o par sugerido é o dos ATs 001 a 003
- [ ] A estimativa de uma mudança comum fica a no máximo 25% da mediana medida em dezembro de 2026 (US$ 0,03 só auditoria; US$ 0,23
  com o par do OpenRouter)
- [ ] 0 chamadas de modelo nos testes
- [ ] `sdd/bin/adversarial-review.sh`, os adaptadores e o registry sem nenhuma linha mudada

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o diagnóstico roda sem revisor configurado e com 1 agente disponível, the system **shall** sugerir esse agente como revisor e `openrouter:qwen/qwen3.7-plus` como auditor, e estimar só o custo do auditor | test |
| AT-002 | Event-driven | **When** o diagnóstico roda sem revisor configurado e sem agente disponível, the system **shall** sugerir `openrouter:openai/gpt-6.1-sol` como revisor e `openrouter:qwen/qwen3.7-plus` como auditor | test |
| AT-003 | Event-driven | **When** o diagnóstico roda sem revisor configurado, com 2 ou mais agentes disponíveis e o nome do agente que constrói, the system **shall** sugerir como revisor um agente diferente do que constrói, e como auditor outro agente diferente do revisor | test |
| AT-004 | State-driven | **While** não há revisor configurado e o único agente disponível é o que constrói, the system **shall** imprimir um aviso com 2 pontos: a revisão pode repetir os pontos cegos da construção, e mudança de segurança fica sem 2º revisor; com revisores configurados, o aviso não sai | test |
| AT-005 | Unwanted | **If** a tabela de sugestões falta, está ilegível ou não traz um papel, **then** the system **shall** dizer que não há modelo sugerido e mandar atualizar o pacote, sem sugerir outro modelo no lugar | test |
| AT-006 | Unwanted | **If** o único agente é o codex, ou o codex está no par, **then** the system **shall** nunca juntar o codex e `openai/gpt-6.1-sol` no mesmo par sugerido | test |
| AT-007 | Event-driven | **When** há preço para o par sugerido, the system **shall** mostrar o custo de uma mudança comum e avisar que mudança muito grande pode passar de 10 vezes esse valor, sem a palavra "até" | test |
| AT-008 | Ubiquitous | O passo a passo da chave **shall** recomendar limite de US$ 5 com renovação mensal, e a pergunta do caminho **shall** pôr "a sua assinatura revisa, o OpenRouter audita" como primeira opção para quem tem um agente só | test |
| AT-009 | Unwanted | **If** o nome passado em `--agente` não é um agente da lista, **then** the system **shall** tratá-lo como "outro", sem erro e sem aviso de mesmo agente | test |
| AT-010 | Non-regression | The system **shall continue to** só ler no diagnóstico, recusar revisor e auditor iguais no `--gravar`, não mudar a escolha já gravada, nunca imprimir a chave e nunca chamar um modelo | test |
| AT-011 | Unwanted | **If** falta na tabela de preços, ou está ilegível, o preço de um modelo do OpenRouter que está no par sugerido, **then** the system **shall** dizer qual modelo está sem preço e não mostrar estimativa nenhuma; com todos os preços, **shall** contar em decimal exato e arredondar uma vez, no total, para o centavo mais próximo, com "menos de US$ 0,01" abaixo de um centavo | test |

**Padrões considerados:** While no AT-004; If/Then em 4 ATs; Where, N.A. (nenhuma opção liga ou desliga regra).

---

## Clarifications

### Session 2026-12-31

- [x] (escopo) o que entra? → só o conserto; a trava, a reserva paga e o resto ficam guardados no BRAINSTORM. Decidido pelo mantenedor (D2)
- [x] (escopo) aviso de mesmo agente? → uma vez, ao configurar, com a saída. Decidido pelo mantenedor (D2)
- [x] (gasto) limite sugerido? → US$ 5 por mês. Decidido pelo mantenedor (D2)

Decididas pelo agente:

- [x] (dados) preços: a tabela do pacote bate com a lista pública de 2026-12-31 nos 2 modelos dela; entra só o `gpt-6.1-sol`, e os outros
  recebem a data nova. O BRAINSTORM foi corrigido. Decidido pelo agente [auto · de rotina]
- [x] (dados) preço de entrada do `gpt-6.1-sol`: o da gravação de cache (US$ 2,50 por milhão), que é o que se paga; com o de lista
  (US$ 2,00), o custo real de 36 revisões saiu 1,2 vez a conta. Decidido pelo agente [auto · de rotina]
- [x] (dados) mudança comum: 60 mil tokens de entrada e 4 mil de saída no revisor; 55 mil e 12 mil no auditor (medianas de 36 e 11
  revisões deste repositório). Decidido pelo agente [auto · de rotina]
- [x] (UX) com 2 ou mais agentes, o auditor sugerido sai das assinaturas antes de sair de um agente com cobrança desconhecida, mesmo que
  seja o que constrói. Decidido pelo agente [auto · de rotina]
- [x] (escopo) quem já gravou o auditor reprovado: a escolha não muda e o diagnóstico não a comenta; as notas da versão dizem como
  trocar. Um aviso no diagnóstico fica como pergunta ao mantenedor, porque amplia o combinado. Decidido pelo agente [auto · de rotina]
- [x] (interface) sem tela: a conversa da skill é texto; o UX review não se aplica. Decidido pelo agente [auto · de rotina]

- [x] (governança) G09, conta exata do custo → aplicada no AT-011. Decidido pelo agente [auto · de rotina]: só endurece o que já estava pedido
- [x] (governança) G11, mostrar de onde o valor saiu → fica para depois: a revisão a deu como recomendada, não obrigatória

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendidos: S07, uso sem teto (AT-008, limite mensal na chave); S11, chave no código (AT-010); S18, instrução
  escondida em conteúdo externo (nenhum texto da resposta do OpenRouter é impresso, AT-010); S20, agente com poder (nenhuma ferramenta nova)
- [x] (segurança) os outros itens com esse gatilho não valem: sem banco, login, página nem arquivo enviado por terceiros

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto, bash e Python

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10 11; do grep -q 'def test_at0'$n'_' tests/test_f108_revisores_economicos.py || { echo sem teste: AT-0$n; exit 1; }; done && git diff --quiet origin/main -- sdd/bin/adversarial-review.sh sdd/bin/adapters sdd/review/registry.tsv && python3 -B scripts/testes-por-modulo.py --so test_f108_revisores_economicos,test_f28_revisores,test_f28_revisao_slots,test_revisao"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_at0<nn>_…`, que roda o `diagnosticar.sh` num projeto temporário, com agentes falsos e
sem rede.

---

## Out of Scope

- a trava de gasto, a reserva paga, o 2º revisor pago, contar o codex e o `gpt-6.1-sol` como o mesmo modelo na revisão, e a origem no META
- mudar `sdd/bin/adversarial-review.sh`, os adaptadores ou o registry
- medir modelos, ou mudar a escolha de quem já configurou
- avisar quem já gravou o auditor reprovado

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2, Python 3.9 só com a biblioteca padrão, Windows com Git Bash | o mesmo estilo do `diagnosticar.sh` |
| Método | auditor diferente do revisor | a regra e o teste dela não mudam |
| Texto | nome de modelo e preço nunca nos textos da skill: só no que o script imprime | teste que já existe em `test_f28_revisores.py` |
| Estados | a tabela do SKILL.md e o script têm os mesmos estados | nenhum estado novo |
| Gasto | nenhuma chamada paga | testes com agentes e servidor falsos |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-configurar-revisores/`; `sdd/review/`; `tests/` | a sugestão mora na skill e nas tabelas do pacote |
| **KB Domains** | nenhum | — |
| **IaC Impact** | None | só texto, bash e Python |
| **LLM Prompts** | false | nomes de modelo são dado de uma tabela; nenhum prompt de produção muda |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | pulada — o código que muda foi lido no Brainstorm (`diagnosticar.sh`, `adversarial-review.sh`), e os planos foram simulados com `--dry-run` | 2026-12-31 |
| **Governança** | GOVERNANCA_REVIEW_REVISORES_ECONOMICOS.md · 1 aplicadas · 0 recusadas · 0 adiadas | revisor fresco, 2026-12-31 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S07, S11, S18 e S20 já atendidos) | 2026-12-31 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto, bash e Python | 2026-12-31 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-31 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-31 |
| **Revisão IRPF** | N.A. — sem termo do alarme | 2026-12-31 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o agente que roda a skill sabe o próprio nome e o passa em `--agente` | sem o nome, o script não sabe quem constrói: o aviso sai condicional | [x] (a skill já pede "o agente que roda esta skill") |
| A-002 | o agente que roda a skill é o que constrói | quem alterna entre agentes não é avisado de novo | [x] (aceito pelo mantenedor no Brainstorm) |
| A-003 | medianas de um repositório servem de "mudança comum" | a estimativa erra em projeto muito menor ou maior | [ ] (o texto diz que é estimativa) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido na F106 e lido no código |
| Users | 3 | três perfis, com o que cada um recebe hoje |
| Goals | 3 | verificáveis |
| Success | 2 | a estimativa parte de um repositório só |
| Scope | 3 | o que fica guardado está escrito |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-31 | define-agent | Initial version |
| 1.1 | 2026-12-31 | define-agent | AT-011, da revisão de governança |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_REVISORES_ECONOMICOS.md`
