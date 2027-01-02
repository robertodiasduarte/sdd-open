# BRAINSTORM: SDD_EVAL_REVIEW

> Medir os modelos que podem ser revisores externos e recomendar a cadeia (F106, eval dos revisores externos)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW |
| **Date** | 2026-12-29 |
| **Author** | brainstorm-agent, com o mantenedor |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** medir os modelos dos revisores externos e recomendar a cadeia; primeiro as perguntas abertas da ficha,
depois a menor fatia (conjunto de casos e prova do papel de revisor). Nenhuma troca de modelo sem o OK da pessoa.

**Context Gathered:**
- `eval-revisores.sh` e `eval-agree.sh` só contam o que as revisões feitas registraram; nunca chamam engine.
- `adversarial-review.sh` roda sempre revisor → auditor; os adaptadores (`sdd/bin/adapters/*.sh`: invocar, extrair,
  credencial) podem ser usados sem ele. O revisor roda numa pasta vazia, com o material inline.
- A chamada ao OpenRouter não manda limite de tokens de resposta.
- Os 42 ledgers públicos têm 222 achados aplicados com dano (68 HIGH) e 178 rebatidos com evidência. Em 63 dos 68
  HIGH, o teste citado entrou num commit que também traz código; é teto, porque commit que junta a frente inteira pode
  ter perdido a versão com defeito.
- A F90 (eval de prompt, laço e skill) ainda não tem código: não existem `eval.sh` nem `sdd/evals/`.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/` (script novo), `sdd/evals/SDD_EVAL_REVIEW/` (casos) | formato dos casos do §5.2 do `plano-eval-v3.md` |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | bash 3.2 + Python 3.9 stdlib, como os scripts vizinhos |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | De onde saem os casos? | Mistura pública (reais do sdd-open, plantados, limpos), com nota por origem | a vantagem de quem achou os defeitos reais fica visível |
| 2 | Quantos casos e passadas? | 30 defeitos + 10 limpos, 3 passadas | a nota total decide; a por origem é alerta |
| 3 | O que dividir com a F90? | Só o formato dos casos | executor próprio, sobre os adaptadores |
| 4 | Onde entra a regra de esperar o codex em mudança de risco? | Em frente própria, depois da medida | fora desta frente |
| 5 | Números da conta | 1 vez por mês, 8 horas, 1 hora para manter | veredito: fatiar (`sdd/contas/F106.md`) |

Base da resposta 2 (simulação com defeitos independentes, 3 passadas por maioria; ordem de grandeza): com 30 defeitos,
84% de chance de provar uma diferença de 80% contra 50%, e 52% para 60% contra 40%; com 10 defeitos, 11% e 5%.

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Casos e gabarito são públicos. As respostas dos modelos ficam só no computador de quem rodou; só o resumo com as notas pode ser publicado. O gabarito nunca vai no pedido ao modelo |
| Quem pode mudar? | Casos só por commit revisado, com versão nova do conjunto a cada mudança. O revisor configurado só muda com o OK da pessoa |
| Quanto alguém pode pedir? | Até US$ 10 por modelo em cada medida: estimativa e OK antes, parada no teto, retomada depois. Assinatura: limite pelo número de chamadas |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Ground truth | `sdd/reviews/LEDGER_REVISAO_*.md` | 222 defeitos | cada um com `teste: <nome>` |
| Ground truth | commit `8944318f` e o pai dele | 4 defeitos HIGH | conferido em 29/12/2026: os 4 testes falham no pai e passam no commit |
| Related code | `sdd/bin/adapters/`, `sdd/review/prompts/v2/reviewer.md` | — | o mesmo pedido do revisor de hoje |
| Output examples | teste à mão de 29/12/2026, num projeto privado | — | lido só localmente; nada dele entra neste repositório |

**How samples will be used:** o commit `8944318f` é o primeiro caso real; as respostas locais mostraram que resposta vazia,
JSON inválido e achado no mesmo arquivo em outra linha são comuns, e que os dois últimos pedem leitura humana.

---

## Approaches Explored

### Approach A: piloto de 12 casos, a pessoa lê os duvidosos ⭐ Recommended

**Description:** 5 reais, 5 plantados e 2 limpos; executor, triagem automática, leitura às cegas dos duvidosos, placar.

**Pros:** testa o formato e a correção antes de montar os outros 28 casos; 36 chamadas por modelo.

**Cons:** ainda não recomenda modelo.

### Approach B: os 40 casos de uma vez

**Pros:** a primeira fatia já recomenda. **Cons:** erro de formato obriga a refazer 40 casos.

### Approach C: 40 casos, outro modelo lê os duvidosos

**Pros:** menos trabalho da pessoa. **Cons:** o juiz erra e precisaria de calibração antes.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-29 |
| **Reasoning** | provar o formato e a correção antes de investir nos 40 casos |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Um defeito pontuado por caso; os outros conhecidos ficam anotados, sem somar nem descontar | mantém os casos independentes | pontuar todos |
| 2 | Todo defeito tem um teste que falha com ele e passa sem ele | gabarito que não depende de opinião | gabarito por leitura |
| 3 | Resposta vazia ou fora do formato é falha | é o que aconteceria na revisão real | repetir até responder |
| 4 | Acerto provável = mesmo arquivo e até 10 linhas; o resto do mesmo arquivo vai para leitura | separa os casos claros | só automático |
| 5 | A pessoa lê os duvidosos e 10 decididos pelo programa, sem ver o modelo | mede o erro da triagem | confiar na triagem |
| 6 | O piloto não recomenda modelo | 10 defeitos não separam dois modelos | recomendar com ressalva |
| 7 | Modelos do piloto: `gpt-6.1-sol` (forte) e `z-ai/glm-5.3-flash` (barato) | ver se a medida separa extremos | um modelo só |
| 8 | Critérios da recomendação (s2), nesta ordem: formato válido, mínimo de HIGH achados, custo; "sem diferença comprovada" vale | custo não compra revisor que não acha | ordenar por custo |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Outros 28 casos e recomendação do revisor | dependem do piloto | Sim, s2 |
| Prova do auditor e do desempate | outro papel, outros casos (os 178 rebatidos) | Sim, s3 |
| Skill com conversa guiada e gravação da escolha | só faz sentido com recomendação | Sim, s4 |
| Modelo como juiz | precisa de calibração contra a leitura humana | Sim |
| Casos de projeto privado | ficariam locais e fora do conjunto comum | Sim |
| Exigir revisor aprovado em mudança de risco | muda a revisão de todos os projetos | Sim, frente própria |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Como o piloto funciona e o que fica de fora | ✅ | "sim, entendeu certo" | No |
| Metas do piloto e fatias seguintes | ✅ | "sim, pode gravar" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
Trocar o modelo de um revisor hoje depende de um teste à mão de cerca de 8 horas, sem gabarito comum nem custo medido.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Mantenedor do pacote | compara modelos à mão, com gabarito que favorece quem achou os defeitos |

### Success Criteria (Draft)
- [ ] 12 casos prontos; os 10 com defeito têm a prova do teste vermelho e depois verde
- [ ] 72 chamadas (2 modelos × 12 casos × 3) terminadas ou contadas como falha; a retomada não paga de novo
- [ ] nenhum modelo passa de US$ 10 na medida
- [ ] na amostra de 10, a leitura humana concorda com a triagem em pelo menos 9
- [ ] leitura humana de até 2 horas no piloto
- [ ] o gabarito não aparece em nenhum pedido, e a configuração dos revisores não muda

### Constraints Identified
- bash 3.2, Python 3.9 stdlib; CI sem engine e sem rede (testes com os stubs de `sdd/review/stubs/`)
- a conta do Codex pode estar sem cota: o `gpt-6.1-sol` pelo OpenRouter custa cerca de US$ 6,40 no piloto (US$ 2 e US$ 10
  por milhão de tokens, 29/12/2026) e cerca de US$ 21 nos 40 casos, acima do teto: decidir na s2
- respostas brutas fora do git

### Out of Scope (Confirmed)
- tudo da tabela Features Removed

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 6 |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 2 |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md`
