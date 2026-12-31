# BRAINSTORM: REVISORES_ECONOMICOS

> Corrigir o que a skill de revisores sugere e oferecer o caminho mais econômico; guardar a trava e a reserva (F108, revisores econômicos)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | REVISORES_ECONOMICOS |
| **Date** | 2026-12-31 |
| **Author** | brainstorm-agent, com o mantenedor |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** ficha `sdd/frentes/F108.md`: gastar menos com os revisores externos sem enfraquecer a revisão. Começar pelas
perguntas abertas e propor a menor fatia. A regra de auditor diferente do revisor não pode afrouxar.

**Context Gathered:**
- A F106 (a medição dos modelos) já deu o resultado esperado. Revisor: `openai/gpt-6.1-sol` (20 de 30 defeitos).
  Auditor: `qwen/qwen3.7-plus` (55 de 60); o `deepseek/deepseek-v4-flash` foi eliminado (41 de 60). Desempate: sem
  diferença comprovada, manter o `claude`.
- `par_sugerido()` do `diagnosticar.sh` devolve o modelo do registry como revisor (qwen, não medido nesse papel) e o
  primeiro outro modelo do `precos.tsv` como auditor (deepseek-v4-flash, o eliminado).
- `sdd/review/precos.tsv` (2026-11-18) ainda bate com a lista pública de 2026-12-31 para os 2 modelos dela; falta o
  `gpt-6.1-sol`. Os valores maiores da F106 são, de propósito, os do provedor mais caro. (Corrigido no Define: a primeira
  leitura dizia que os preços estavam velhos.)
- `mede_par()` supõe `context_max_kb` + 60 KB de entrada e escreve "até ≈ US$": 19 de 59 revisões pagas de dezembro
  passaram dessa entrada.
- Com um agente só e a chave presente, a skill sugere o OpenRouter nos dois papéis; a combinação "assinatura revisa,
  OpenRouter audita" não aparece, embora o `--gravar` já a aceite.
- No caminho das CLIs, a skill sugere como revisor o agente que a roda, que é também quem constrói.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-configurar-revisores/` (SKILL.md, `scripts/diagnosticar.sh`, `references/`) e `sdd/review/precos.tsv` | `sdd/bin/adversarial-review.sh` não muda |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | bash 3.2 + Python 3.9 stdlib; testes em `tests/test_f28_revisores.py` |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Assinatura sem cota: o que a revisão faz? | Usa a reserva paga só se a pessoa já aceitou; sem aceite, para | guardado; resolve também a execução sem ninguém na tela |
| 2 | A trava vale para quais papéis? | Todos | guardado; hoje o 2º revisor e o desempate podem cair num modelo pago sem escolha |
| 3 | Como saber que a assinatura voltou? | Tentar a assinatura primeiro em toda revisão | guardado; dispensa teste e prazo de validade |
| 4 | Aviso de mesmo agente construindo e revisando? | Uma vez, ao configurar, com uma saída concreta | entra |
| 5 | Atalho no comando para usar o pago na hora? | Não | guardado; um texto de retomada copiaria a confirmação |
| 6 | Números da conta | 1 vez por mês, 30 minutos, meia hora para manter | veredito "não fazer"; a frente foi cortada para o conserto |

**Conta** (`carteira.sh conta`, formiga ou girafa): "Não fazer: o custo de manter (0,5 horas por mês) é maior ou igual ao que
ela devolve (0,5 horas)". Mede só o tempo do mantenedor; o de quem usa o pacote não foi estimado. O que entra é conserto
de algo já publicado. A conta ainda não foi gravada em `sdd/contas/`.

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | O modelo que revisa recebe a mudança do código e os documentos da frente. No OpenRouter, só provedores que não guardam nem treinam com o conteúdo, como hoje. A chave fica fora da conversa e do projeto |
| Quem pode mudar? | Só a pessoa, no computador dela, com o OK. Modelo pago no `sdd/config.yaml` da equipe não vale como aceite de cada um (vale para a trava, guardada) |
| Quanto alguém pode pedir? | Sugerir limite de US$ 5 por mês na chave do OpenRouter, com renovação mensal |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Registros de revisão | `sdd/reports/reviews/EXTERNAL_REVIEW_*/META.txt` das worktrees (fora do git) | 156 | quem revisou, segundos e custo |
| Ground truth | `sdd/reports/evidence/SDD_EVAL_REVIEW_s2/` e `_s3/` (`PLACAR-*.md`) | 5 placares | modelo recomendado por papel |
| Texto que mandava usar o revisor pago | commit `7eec7cb4`, retirado no `9e078944` | 1 | não está provado que causou as revisões pagas seguintes |
| Planos simulados | `adversarial-review.sh --dry-run`, com chave fictícia | 4 | nenhum modelo chamado |

**Medido nos registros (dezembro de 2026):**
- 59 revisões completas com revisor pago, US$ 20,60 só de revisor. Nenhuma entrou como reserva.
- De 23 a 30/12, 45 revisões começaram num modelo pago, sem tentar o codex (US$ 18,37). O META não diz se a escolha veio do
  comando ou da configuração.
- `gpt-6.1-sol` como revisor, 36 revisões: mediana de US$ 0,20, máximo de US$ 2,50.
- `qwen3.7-plus` como auditor, 11 revisões: mediana de US$ 0,03, máximo de US$ 0,90.
- Codex sem cota: recusou em 3 a 7 segundos, nas 5 vezes.

**How samples will be used:** os custos medidos corrigem a estimativa; os planos simulados viram casos de teste.

---

## Approaches Explored

### Approach A: só o conserto, e o resto guardado ⭐ Recommended

**Description:** corrigir a sugestão, completar os preços e corrigir a estimativa; oferecer "assinatura revisa, qwen audita"; aviso e limite.

**Pros:** conserta o que os alunos recebem hoje; não toca no programa da revisão.

**Cons:** um comando ainda pode usar modelo pago sem tentar a assinatura.

### Approach B: o conserto e depois a trava com a reserva

**Pros:** fecha a brecha. **Cons:** mexe no programa de que todas as revisões dependem; a conta não se paga.

### Approach C: só trocar o par e os preços

**Pros:** menor trabalho. **Cons:** quem tem um agente só continua sem ver a combinação mais econômica.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-31 |
| **Reasoning** | a conta não sustenta a trava e a reserva; o conserto corrige algo já publicado |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Um agente e o OpenRouter: a assinatura revisa e o `qwen3.7-plus` audita; é a recomendada nesse caso | usa a assinatura já paga; auditor aprovado na medição | OpenRouter nos dois papéis |
| 2 | Só o OpenRouter: `gpt-6.1-sol` revisa e `qwen3.7-plus` audita | os dois recomendados pela medição; custa mais que o par atual | manter o par com o auditor eliminado |
| 3 | Aviso de mesmo agente, uma vez, ao configurar | chega quando dá para agir | avisar em toda revisão |
| 4 | Com outra assinatura no computador, sugerir que ela revise; sem ela, dizer que falta o 2º revisor em mudança de segurança | dá uma saída concreta | revisor = o agente que constrói |
| 5 | Limite de US$ 5 por mês, renovado: umas 21 revisões comuns com o par pago, ou umas 160 só de auditoria | freio que não depende do programa | limite total único |
| 6 | Estimativa mostra o custo comum e diz que mudança grande custa mais | "até" não se cumpre | manter o teto suposto |
| 7 | A F108 cuida do que a skill sugere; a F106 s4 (conversa guiada para medir e escolher), de como medir | as duas mexem em assunto vizinho | juntar as frentes |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Trava: modelo pago só entra se aceito, em todos os papéis; assinatura tentada primeiro, mesmo com `--reviewer`; sem atalho | a conta não a sustenta | Sim |
| Reserva paga por papel, com um aceite por pessoa, gravado no computador dela, e aviso com preço a cada uso | depende da trava | Sim |
| 2º revisor pago só para mudança de segurança | depende do aceite | Sim |
| Contar o codex e o `gpt-6.1-sol` do OpenRouter como o mesmo modelo | muda o programa da revisão; até lá, a skill não sugere os dois juntos | Sim |
| Registrar no META se o modelo veio do comando ou da configuração | muda o programa da revisão | Sim |
| Teste separado para saber se a assinatura voltou | tentar a assinatura a cada revisão já responde | Não |

**Quando retomar:** novo gasto sem aviso, ou cuidar dos revisores passar a tomar 3 ou mais vezes por mês.

**Notas para a retomada:**
- 2º revisor e desempate sem modelo aceito: pular, sem parar a revisão.
- O que a pessoa já gravou no `git config` dela conta como aceito.
- Reserva igual ao auditor: hoje o revisor é pago e a revisão para sem auditoria (exit 67). O `--gravar` tem de recusar.
- `classe()` trata erro desconhecido e tempo esgotado como motivo para passar ao próximo da lista. Decidir se a reserva
  paga entra nesses casos ou só por falta de cota.

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| O que entra (5 itens) e como saber que ficou pronto | ✅ | "sim" | No |
| O que fica guardado, o que foi descartado e a divisão com a F106 | ✅ | "sim" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A skill de revisores sugere um auditor reprovado na medição, com estimativa que não se cumpre, e não mostra a
quem tem um agente só a combinação mais econômica.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem tem um agente só por assinatura | não vê que ele pode revisar e um modelo barato auditar |
| Quem usa só o OpenRouter | recebe um auditor eliminado e um revisor não medido |
| Quem tem dois agentes | o que constrói é sugerido também como revisor, sem aviso |

### Success Criteria (Draft)
- [ ] Um agente e nenhum revisor configurado: a primeira opção é "assinatura revisa, `qwen3.7-plus` audita"
- [ ] Só o OpenRouter: o par sugerido é `gpt-6.1-sol` e `qwen3.7-plus`; o `deepseek-v4-flash` não é sugerido em caso nenhum
- [ ] Dois agentes: o revisor sugerido não é o agente que roda a skill
- [ ] O aviso de mesmo agente aparece uma vez na configuração, só quando se aplica
- [ ] Nenhuma sugestão junta o codex e o `gpt-6.1-sol` do OpenRouter
- [ ] O passo a passo recomenda US$ 5 por mês, com renovação mensal
- [ ] Preço do `gpt-6.1-sol` incluído e os outros reconferidos, com fonte e data; a estimativa não usa "até"
- [ ] Nenhum teste chama modelo pago

### Constraints Identified
- Regra de auditor diferente do revisor intacta; `sdd/bin/adversarial-review.sh` sem mudança
- A configuração de revisores de quem já usa o pacote não muda sozinha
- Tabela de estados do SKILL.md e o script têm teste de paridade
- Preço só da fonte pública, com data; nunca de memória
- Mudança de skill gera versão nova do pacote: publicação só com o OK

### Out of Scope (Confirmed)
- Tudo da tabela Features Removed
- Medir modelos (F106)

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 6, mais o perfil de risco e as amostras |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 2 |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_REVISORES_ECONOMICOS.md`
