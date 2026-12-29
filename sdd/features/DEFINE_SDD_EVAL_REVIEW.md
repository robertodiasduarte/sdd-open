# DEFINE: Prova do papel de revisor, piloto de 12 casos (F106 s1)

> O mantenedor mede dois modelos no papel de revisor contra 12 casos com gabarito provado por teste, lê às cegas os achados
> duvidosos e recebe um placar por origem e no total, sem recomendação.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW |
| **Código** | F106.1 |
| **Date** | 2026-12-29 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md`; decisões 1 a 8 não reabertas |

---

## Problem Statement

Trocar o modelo de um revisor externo hoje depende de um teste à mão de cerca de 8 horas, com um gabarito que favorece os
modelos que acharam os defeitos. Sem casos fixos, correção repetível e custo medido, a escolha é por impressão.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Mantenedor do SDD Open | monta os casos, autoriza o gasto, lê os duvidosos | compara modelos à mão e não sabe quanto a própria correção erra |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | 12 casos públicos (5 reais, 5 plantados, 2 limpos), cada defeito provado por teste |
| **MUST** | executar 3 passadas por caso, com o pedido que o revisor recebe hoje, teto de gasto e retomada |
| **MUST** | corrigir às cegas: programa separa, pessoa lê os duvidosos e uma amostra dos decididos |
| **MUST** | placar por origem e no total, sem recomendar modelo |

---

## Success Criteria

Conferidos pelo Verify Gate:

- [ ] 12 de 12 casos válidos; 10 de 10 defeitos com teste que falha com o defeito e passa sem ele
- [ ] 0 chamadas repetidas numa retomada; 0 chamadas depois do teto; 0 linhas do gabarito no pedido

Conferidos na medida real, depois do Build, com o OK do mantenedor para o gasto:

- [ ] 72 chamadas (2 modelos × 12 casos × 3) terminadas ou contadas como falha, até US$ 10 por modelo
- [ ] a leitura humana concorda com o programa em pelo menos 9 de 10 da amostra
- [ ] leitura humana de até 2 horas

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** `casos --provar` roda no repositório, the system **shall** aprovar exatamente 12 casos (5 `real`, 5 `plantado`, 2 `limpo`), mostrando que o teste de cada um dos 10 com defeito falha com o defeito e passa sem ele, e que o dos 2 limpos passa | test |
| AT-002 | Unwanted | **If** um caso não tem prova, tem teste que passa com o defeito, teste que nem carrega, material com sha256 diferente do gravado, mais de um defeito pontuado, ou o gabarito citado no material, **then** `casos` **shall** reprovar com o id do caso e o motivo, e `rodar` **shall** não chamar nenhum modelo | test |
| AT-003 | Event-driven | **When** `rodar` chama um modelo, the system **shall** enviar o mesmo pedido que `adversarial-review.sh` monta para o revisor (prompt v2, contexto e diff cercados pela marca), uma vez por passada, 3 passadas por caso, e gravar cada resposta com modelo, tokens, custo e segundos, sem nenhum campo do gabarito nem a origem do caso no pedido | test |
| AT-004 | Unwanted | **If** falta o OK explícito do gasto, **then** `rodar` **shall** mostrar a estimativa e sair sem chamar modelo; **if** o gasto feito mais o custo máximo da próxima chamada passa do teto (padrão US$ 10 por modelo e medida), **then** **shall** parar antes dela, guardar o que já fez e dizer quantas faltam; chamada cobrada sem custo informado **shall** contar pelo custo máximo | test |
| AT-005 | State-driven | **While** uma medida está incompleta, `rodar` **shall** fazer só as chamadas que faltam: a já respondida, inclusive a contada como falha do modelo, não se repete; falha de rede ou limite passageiro volta a ser tentada; credencial recusada ou falta de crédito para a medida e não conta como falha do modelo | test |
| AT-006 | Unwanted | **If** a resposta vem vazia, sem o bloco de vereditos ou com linha do bloco inválida, **then** the system **shall** contá-la como falha do modelo, sem nova chamada, e o placar **shall** mantê-la no denominador | test |
| AT-007 | Event-driven | **When** `corrigir` roda, the system **shall** marcar cada achado como provável (mesmo arquivo do gabarito, até 10 linhas da região), conhecido (outro defeito anotado do caso), duvidoso (mesmo arquivo, mais longe ou sem linha, ou perto do defeito pontuado e de um conhecido) ou fora (outro arquivo, ou caso limpo), e gravar uma folha de leitura, agrupada por defeito e em ordem sorteada, com todo duvidoso que pode mudar o resultado da passada (a que não tem provável, ou cujo provável está na amostra e pode ser negado) e 10 dos decididos pelo programa, sem modelo, passada, origem nem a marca do programa, dizendo quantos duvidosos ficaram fora por não mudarem o resultado | test |
| AT-008 | Event-driven / Unwanted | **When** a folha está respondida, `placar` **shall** mostrar, por modelo, por origem e no total, defeitos achados (em 2 de 3 passadas ou mais), achados nos casos limpos, falhas, custo e a concordância na amostra, com a frase de que 10 defeitos não separam dois modelos; **if** há item sem resposta, **then** **shall** sair como parcial, com a contagem; **if** a concordância é menor que 9 em 10, **then** **shall** dizer que a regra de correção precisa mudar. O placar **shall** nunca citar um modelo como recomendado | test |
| AT-009 | Optional | **Where** o modelo roda por assinatura, `rodar` **shall** limitar a medida pelo número de chamadas em vez de dólares e mostrar o custo como assinatura, nunca como zero | test |
| AT-010 | Non-regression / Unwanted | A revisão adversarial **shall continue to** funcionar sem mudança: `adversarial-review.sh`, `registry.tsv`, os prompts e os adaptadores ficam iguais aos da main, e nenhum comando grava `sdd/config.yaml` ou `git config`; **if** a pasta das respostas não é ignorada pelo git, **then** `rodar` **shall** recusar gravar | test |
| AT-011 | Unwanted | **If** um custo, o custo máximo ou o teto não é decimal válido, finito e não negativo, **then** the system **shall** recusar o número: teto inválido impede a medida antes da 1ª chamada, e custo inválido de chamada feita conta pelo custo máximo; soma, estimativa e comparação com o teto **shall** usar só decimal exato (gasto igual ao teto cabe), sem arredondar o valor gravado; ao mostrar, 4 casas, metade para cima, e custo maior que zero **shall** nunca aparecer como zero (governança G09) | test |

**Padrões considerados:** While no AT-005; Where no AT-009; If/Then em 7 ATs. São 11 ATs, 1 acima dos cerca de 10 recomendados, pela lacuna de governança; não regressão no AT-010.

---

## Clarifications

### Session 2026-12-29

- [x] (escopo) origem, quantidade, F90, regra de risco, conta e segurança: respondidas pelo mantenedor no Brainstorm
- [x] (dados) o material de cada caso deixa de fora os testes da mudança, para o teste que prova o defeito não entregar a
  resposta. Decidido pelo agente [auto · de rotina]
- [x] (escopo) achado em outro arquivo, num caso com defeito, é contado à parte ("fora do gabarito"), não como alarme falso:
  só os casos limpos medem alarme falso, porque uma mudança real pode ter defeito ainda não conhecido. Decidido pelo agente
  [auto · de rotina]
- [x] (restrições) o programa fica em `scripts/`, fora do pacote do aluno, nesta fatia: quem usa o piloto é o mantenedor.
  Decidido pelo agente [auto · de rotina]
- [x] (gasto) a medida real do piloto pode rodar depois do Build, pelo OpenRouter? → Sim, até US$ 8 no total; estimativa
  acima disso pede novo OK. Decidido por Roberto Dias Duarte

- [x] (escopo) a folha leva só os duvidosos que podem mudar o resultado: com um provável na mesma passada, o defeito já conta como
  achado, e ler o resto passaria das 2 horas combinadas; o provável é conferido pela amostra. Decidido pelo agente no Design
  [auto · de rotina]

### Governança

- [x] (governança) G09, aritmética exata → aplicada por Roberto Dias Duarte em 2026-12-29 como AT-011
- [x] (governança) 2ª camada, recomendações sem AT: G11 (gravar o preço usado), G12 (conferir com o consumo do provedor),
  G15 (cópia das respostas pagas), G16 (teste de que a chave não vaza)

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendidos: S07, uso sem teto (AT-004 e AT-009); S18, instrução escondida no diff (AT-003: material
  cercado pela marca, como na revisão de hoje); S20, agente com poder (o revisor roda sem ferramenta, em pasta vazia)
- [x] (segurança) os outros itens com esse gatilho não valem: sem banco, login, página nem arquivo enviado por terceiros

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto e Python

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10 11; do grep -q 'def test_at0'$n'_' tests/test_f106_prova_revisor.py || { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/bin/adversarial-review.sh sdd/bin/adapters sdd/review && python3 -B scripts/prova_revisor.py casos --provar && python3 -B scripts/testes-por-modulo.py --so test_f106_prova_revisor"
  pass_when: "exit 0"
  threshold: "12 de 12 casos provados"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_at0<nn>_…`, que roda o programa pela linha de comando com engines de
mentira (sem rede). A prova dos casos usa o histórico do git, então roda no gate, e não na suíte do CI.

---

## Out of Scope

- os outros 28 casos e qualquer recomendação de modelo (s2)
- prova do auditor, do desempate e do 2º revisor (s3)
- skill com conversa guiada e gravação da escolha (s4)
- modelo como juiz; casos de projeto privado
- exigir revisor aprovado em mudança de risco (frente própria)
- mudar o prompt do revisor ou pôr limite de tokens na revisão real

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9, só biblioteca padrão; Windows com cp1252 e CRLF nos testes | sem dependência nova |
| Formato | uma linha por caso em `cases.jsonl`, com os campos do §5.2 do `plano-eval-v3.md` | a F90 lê os mesmos casos |
| Privacidade | repositório público: nada de projeto privado, nem número medido nele | casos só do histórico do sdd-open |
| Gasto | medida real só com o OK do mantenedor, depois da estimativa | o Build não chama modelo |
| Chave | `OPENROUTER_API_KEY` só no ambiente; nunca em arquivo, saída ou argumento | como no adaptador |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/prova_revisor.py`; `sdd/evals/SDD_EVAL_REVIEW/`; `tests/test_f106_prova_revisor.py`; `.gitignore` | ferramenta do mantenedor: declarada no `MANIFEST.txt`, e o `init` não a copia |
| **KB Domains** | nenhum | — |
| **IaC Impact** | None | só texto e Python |
| **LLM Prompts** | false | usa o prompt v2 do revisor sem mudar; nenhum prompt novo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | recomendação do `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — não muda comportamento existente; só lê a revisão atual (AT-010) | conferido em 2026-12-29 |
| **Governança** | GOVERNANCA_REVIEW_SDD_EVAL_REVIEW.md · 1 aplicadas · 0 recusadas · 0 adiadas | 2026-12-29 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S07, S18 e S20 já atendidos pelos ATs) | 2026-12-29 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto e Python | 2026-12-29 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-29 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-29 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | há 5 defeitos reais no histórico com versão anterior recuperável, teste que falha nela e material de até 250 KB | trocar de casos | [ ] (Design; 1 já provado, commit `8944318f`) |
| A-002 | tirar os testes do material não muda a dificuldade a ponto de invalidar a comparação entre modelos | os dois modelos recebem o mesmo material, então a comparação segue justa | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido no teste à mão |
| Users | 3 | um usuário só |
| Goals | 3 | verificáveis |
| Success | 2 | tempo de leitura só se mede na medida real |
| Scope | 3 | fatias seguintes nomeadas |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-29 | define-agent | Initial version |
| 1.1 | 2026-12-29 | define-agent | governança: G09 aplicada (AT-011); OK do gasto do piloto |
| 1.2 | 2026-12-29 | design-agent | AT-007: a folha leva os duvidosos que podem mudar o resultado, agrupados por defeito |
| 1.3 | 2026-12-29 | design-agent | AT-007: entram também os duvidosos da passada cujo provável está na amostra (revisão D2) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_EVAL_REVIEW.md` (sem tela: UX review pulado).
