# DEFINE: Prova do papel de revisor, 40 casos e recomendação (F106 s2)

> O mantenedor mede três modelos no papel de revisor contra 40 casos com gabarito provado por teste, e o placar recomenda um
> deles, ou nenhum, por uma regra fixa: formato válido, defeitos graves achados e custo. Quem troca o revisor é a pessoa.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s2 |
| **Código** | F106.1/s2 |
| **Date** | 2026-12-30 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md` (decisões 1 a 8) e `sdd/features/DEFINE_SDD_EVAL_REVIEW.md`, a s1, cujos ATs continuam valendo |

---

## Problem Statement

O piloto provou o formato dos casos e a correção, mas 10 defeitos não separam dois modelos. O mantenedor ainda não sabe se um
revisor barato acha quase tanto quanto o de hoje, nem tem uma regra escrita para decidir a troca.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Mantenedor do SDD Open | autoriza o gasto, recebe a recomendação e decide a troca | sem base técnica para julgar achado de código; precisa de uma resposta pronta, com o motivo e a incerteza |
| Agente que lê a folha | julga, às cegas, se o achado descreve o defeito | cerca de 1.000 itens não cabem numa leitura só |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | 40 casos públicos: 15 reais, 15 plantados e 10 limpos, cada um provado |
| **MUST** | fechar as duas brechas da prova dos casos achadas na última revisão da s1, antes dos casos novos |
| **MUST** | recomendar um modelo, ou nenhum, por regra fixa e com o motivo de cada eliminação |
| **MUST** | dizer se a diferença entre os modelos é comprovada ou pode ser sorte |
| **SHOULD** | dividir a folha em partes, para vários leitores |

---

## Success Criteria

Conferidos pelo Verify Gate:

- [ ] 40 de 40 casos provados; os 12 do piloto com o mesmo material (mesmo sha256)
- [ ] nas medidas de mentira, a recomendação sai certa em 100% dos cenários da regra, inclusive os de fronteira (3 e 4 defeitos a menos; 5% de falhas e acima)

Conferidos na medida real, depois do Build, com o OK do mantenedor para o gasto:

- [ ] 360 chamadas (3 modelos × 40 casos × 3) terminadas ou contadas como falha, até US$ 12 no `gpt-6.1-sol` e US$ 10 em cada um dos outros
- [ ] a leitura concorda com o programa em pelo menos 9 de cada 10 itens da amostra
- [ ] a soma dos custos bate com o consumo que o OpenRouter mostra, ou a diferença fica anotada; as respostas pagas têm cópia fora da pasta da frente, e o placar final entra no repositório

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** `casos --provar` roda no repositório, the system **shall** aprovar exatamente 40 casos (15 `real`, 15 `plantado`, 10 `limpo`), com a prova da s1 em cada um, pelo menos 20 dos 30 defeitos com gravidade `HIGH`, nenhum arquivo pontuado em mais de 3 casos e os 12 casos do piloto com o mesmo sha256 do material | test |
| AT-002 | Unwanted | **If** o nome do teste da prova não corresponde, por igualdade, a exatamente 1 teste do arquivo (nenhum, mais de um, ou só o começo do nome de outro), ou **if** um caso `limpo` traz o campo `teste` preenchido, **then** `casos` **shall** reprovar com o id do caso e o motivo, e `rodar` **shall** não chamar nenhum modelo | test |
| AT-003 | Event-driven | **When** `placar` roda numa medida completa do conjunto de 40 casos, com a folha toda respondida, the system **shall** (1) eliminar o modelo com mais de 5% de falhas nas chamadas; (2) eliminar o que achou menos da metade dos defeitos `HIGH`; (3) entre os que sobram, tomar como melhor o que achou mais dos 30 defeitos; e (4) recomendar o de menor custo entre os que acharam até 3 a menos que o melhor. Empate de custo fica com o que achou mais; persistindo, os dois são citados sem escolha. O placar **shall** dizer o motivo de cada eliminação | test |
| AT-004 | Event-driven | **When** há recomendação, `placar` **shall** mostrar, para cada modelo que concorre, quantos defeitos ele achou a menos que o melhor, quantos só um dos dois achou e se a diferença é comprovada (teste exato de McNemar, bilateral, p < 0,05) ou "pode ser sorte"; **shall** avisar quando a ordem entre dois modelos se inverte nos reais e nos plantados; e a nota por origem **shall** nunca mudar a recomendação | test |
| AT-005 | Unwanted | **If** nenhum modelo passa nos passos 1 e 2, falta chamada de algum modelo, há item sem resposta ou sem motivo, uma parte da folha não diz quem leu, a concordância da amostra é menor que 9 em 10, há menos de 2 modelos na medida, ou o conjunto não é o de 40 casos, **then** `placar` **shall** não recomendar e dizer qual foi o motivo; **if** alguma combinação de respostas para os `não sei` (cada um valendo `sim` ou `não`) muda a recomendação, **then** **shall** não recomendar e dizer quantos itens estão em dúvida; **if** há chamada cobrada sem custo informado e algum valor dela entre zero e o máximo muda o modelo recomendado (o custo máximo do escolhido passa do mínimo de outro que concorre), **then** **shall** não recomendar e dizer quantas são | test |
| AT-006 | Optional | **Where** um modelo roda por assinatura, `placar` **shall** compará-lo em falhas e defeitos, mas **shall** não o ordenar por custo: ele aparece como alternativa, com "assinatura" no lugar do custo, e nunca como US$ 0 | test |
| AT-007 | Event-driven / Unwanted | **When** `corrigir --partes N` roda, the system **shall** gravar N folhas, cada item em exatamente uma delas, os itens do mesmo defeito na mesma folha e cada folha com o próprio `Leitor:`, sem modelo, passada, origem nem chave de acesso, e com o texto de cada achado cercado e apresentado como dado, nunca como ordem para quem lê; **if** uma parte falta ou foi trocada, **then** `placar` **shall** recusar com o nome dela | test |
| AT-008 | Unwanted | **If** o gasto feito mais o máximo das chamadas em andamento e da próxima passa do teto daquele modelo, **then** `rodar` **shall** não fazer a chamada; o teto **shall** poder ser dado por modelo, o padrão continua US$ 10, e um teto para modelo que não está na medida **shall** ser recusado antes da 1ª chamada | test |
| AT-009 | State-driven / Unwanted | **While** existe recomendação, o placar **shall** dizer que nada foi mudado e que a troca é pela `sdd-configurar-revisores`; **if** quem leu a folha é da família de um modelo medido, **then** **shall** dizer isso junto da recomendação; o custo comparado **shall** incluir toda chamada paga da medida, também a refeita, em decimal exato e sem arredondar, com o preço guardado no começo da medida; e o placar **shall** mostrar os limites da regra (5%, metade, 3 a menos), o preço usado de cada modelo e a data dele | test |
| AT-010 | Non-regression | Os ATs da s1 (AT-002 a AT-011) **shall continue to** passar, `adversarial-review.sh`, `registry.tsv`, os prompts e os adaptadores **shall continue to** ficar iguais aos da main, e nenhum comando **shall** gravar `sdd/config.yaml` ou `git config` | test |

**Padrões considerados:** While no AT-009; Where no AT-006; If/Then em 5 ATs; não regressão no AT-010. O AT-001 da s1 (12 casos) é
substituído pelo AT-001 desta fatia, e a parte do AT-008 da s1 que proíbe recomendar passa a valer só fora do conjunto de 40.

---

## Clarifications

### Session 2026-12-30

- [x] (escopo) quando recomendar o mais barato? → Quando ele acha até 3 defeitos a menos que o melhor, com até 5% de falhas e pelo
  menos metade dos defeitos graves. Decidido por Roberto Dias Duarte (D2)
- [x] (escopo) quais modelos medir? → `openai/gpt-6.1-sol`, `z-ai/glm-5.3-flash` e `deepseek/deepseek-v4.1-flash`, com teto de US$ 12
  no primeiro. Decidido por Roberto Dias Duarte (D2)
- [x] (gasto) o gasto da medida real tem OK próprio, com a estimativa na tela, depois do Build. O OK de agora escolhe os modelos e o
  teto; não autoriza chamada paga
- [x] (dados) as respostas do piloto não são reaproveitadas: os 3 modelos respondem aos 40 casos na mesma medida, com o mesmo
  pedido. Custa cerca de US$ 3,40 a mais. Decidido pelo agente [auto · de rotina]
- [x] (escopo) recomendações da 1ª revisão de governança, sem ser lacuna, aceitas no texto: custo não informado que decide a escolha
  impede a recomendação (G12, no AT-005); limites, preço e data no placar (G11, no AT-009); procura da chave nas folhas (G16, no
  AT-007). Decidido pelo agente [auto · de rotina]
- [x] (dados) limite de 3 casos por arquivo e mínimo de 20 defeitos `HIGH`: o primeiro evita que um arquivo só decida a nota; o
  segundo dá base para a metade exigida. Decidido pelo agente [auto · de rotina]

### Governança

- [x] (governança) 0 lacunas, em 2 revisões frescas. A 1ª foi repetida porque um comando desta sessão gravou um trace no segundo do
  snapshot; o revisor só escreveu o relatório
- [x] (governança) 2ª camada da 2ª revisão, aceita no texto: caso misto de custo e de `não sei` (G12, AT-005); chamada refeita e preço
  da medida (G11, AT-009); consumo do provedor, cópia das respostas e placar no repositório (G12 e G15, Success Criteria).
  Decidido pelo agente [auto · de rotina]

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendidos: S07, uso sem teto (AT-008); S18, instrução escondida em conteúdo externo (AT-007, na folha; AT-003 da s1,
  no pedido); S20, agente com poder (o revisor roda sem ferramenta, em pasta vazia; o leitor abre só a folha)
- [x] (segurança) os outros itens com esse gatilho não valem: sem banco, login, página nem arquivo enviado por terceiros

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto e Python

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10; do grep -q 'def test_s2_at0'$n'_' tests/test_f106_s2_recomendacao.py || { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/bin/adversarial-review.sh sdd/bin/adapters sdd/review && python3 -B scripts/prova_revisor.py casos --provar && python3 -B scripts/testes-por-modulo.py --so test_f106_prova_revisor,test_f106_s2_recomendacao"
  pass_when: "exit 0"
  threshold: "40 de 40 casos provados"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_s2_at0<nn>_…`, que roda o programa pela linha de comando, com engines e
medidas de mentira (sem rede). A prova dos 40 casos usa o histórico do git, então roda no gate, e não na suíte do CI.

---

## Out of Scope

- prova do auditor, do desempate e do 2º revisor, e a medida do próprio leitor da folha (s3)
- skill com conversa guiada e gravação da escolha (s4)
- exigir revisor aprovado em mudança de risco (frente própria)
- trocar o revisor configurado; mudar o prompt do revisor
- casos de projeto privado; reaproveitar respostas entre medidas

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9, só biblioteca padrão; Windows com cp1252 e CRLF nos testes | o teste de McNemar é escrito com `math.comb` |
| Formato | uma linha por caso em `cases.jsonl`, como na s1 | a F90 lê os mesmos casos |
| Privacidade | repositório público: nada de projeto privado, nem número medido nele | casos só do histórico do sdd-open |
| Gasto | medida real só com o OK do mantenedor, depois da estimativa | o Build não chama modelo |
| Leitura | quem lê abre só a folha, nunca a chave nem as respostas | leitores são agentes; ao mantenedor vão só os casos de fronteira |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/prova_revisor.py`; `sdd/evals/SDD_EVAL_REVIEW/`; `tests/test_f106_s2_recomendacao.py` | ferramenta do mantenedor, como na s1 |
| **KB Domains** | nenhum | — |
| **IaC Impact** | None | só texto e Python |
| **LLM Prompts** | false | usa o prompt v2 do revisor sem mudar; nenhum prompt novo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o comportamento que muda é o da s1, descrito no DEFINE e no DESIGN dela | conferido em 2026-12-30 |
| **Governança** | GOVERNANCA_REVIEW_SDD_EVAL_REVIEW_s2.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-30 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S07, S18 e S20 já atendidos pelos ATs) | 2026-12-30 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto e Python | 2026-12-30 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-30 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-30 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o histórico público traz outros 10 defeitos reais com versão anterior recuperável, teste que falha nela e material de até 250 KB | menos reais e mais plantados, com nova decisão do mantenedor | [ ] (Design; há 63 candidatos) |
| A-002 | o custo por chamada nos 28 casos novos fica perto do medido no piloto (US$ 0,074 no gpt, US$ 0,020 no glm) | a estimativa muda; o teto segura | [ ] |
| A-003 | os 30 defeitos são independentes o bastante para a comparação | a diferença comprovada fica otimista; por isso o limite por arquivo | [ ] |

Simulação da regra (4.000 sorteios, 30 defeitos, 3 passadas): com os dois modelos achando 80%, o barato é recomendado em 87% das
vezes; com 80% contra 60%, em 24%; com 80% contra 50%, em 5%.

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido no piloto |
| Users | 3 | quem decide e quem lê |
| Goals | 3 | verificáveis |
| Success | 2 | parte só se mede na medida real |
| Scope | 3 | fatias seguintes nomeadas |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-30 | define-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_EVAL_REVIEW_s2.md` (sem tela: UX review pulado).
