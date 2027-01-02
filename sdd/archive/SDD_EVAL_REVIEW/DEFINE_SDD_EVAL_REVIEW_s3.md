# DEFINE: Prova de quem confere o revisor: auditor, desempate e leitor da folha (F106 s3)

> O mantenedor mede quem confere o revisor externo contra respostas já conhecidas e provadas por teste: o auditor, o desempate e o
> agente que lê a folha às cegas. Sai um placar por papel, com recomendação ou "sem diferença comprovada". Nada é trocado.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s3 |
| **Código** | F106.1/s3 |
| **Date** | 2026-12-30 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md`, `sdd/features/DEFINE_SDD_EVAL_REVIEW.md` (s1) e `sdd/features/DEFINE_SDD_EVAL_REVIEW_s2.md` (s2), cujos ATs continuam valendo |

---

## Problem Statement

A s2 mediu quem acha defeito, mas ninguém mediu quem confere: um auditor que concorda com tudo, um desempate que derruba achado grave
verdadeiro ou um leitor que responde "sim" demais estragam a revisão, e a própria medida, sem aparecer.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Mantenedor do SDD Open | autoriza o gasto, recebe os três placares e decide a troca | sem base técnica para julgar achado de código; hoje confia no auditor, no desempate e no leitor sem número |
| Agente que lê a folha | julga, às cegas, se um achado descreve o defeito do quadro | ninguém sabe quanto ele erra |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | 60 achados com resposta provada por teste, metade certos e metade errados, para o auditor e o desempate |
| **MUST** | 60 pares de quadro e achado com resposta conhecida, metade "sim" e metade "não", para o leitor da folha |
| **MUST** | contar separados os dois erros: derrubar achado verdadeiro e deixar passar achado falso |
| **MUST** | recomendar por papel, por regra fixa, ou dizer "sem diferença comprovada" |
| **MUST** | mostrar a nota por origem, e a nota sem os achados que o modelo produziu ou julgou na época |
| **SHOULD** | a frase da recomendação da s2 dizer "até" quando falta o valor cobrado de alguma chamada |

---

## Success Criteria

Conferidos pelo Verify Gate:

- [ ] 60 de 60 achados e 60 de 60 pares do leitor provados; os 40 casos da s2 com o mesmo conjunto (`4769f0e0a385`)
- [ ] nas medidas de mentira, quem concorda com tudo e quem discorda de tudo acertam 30 de 60 e nunca são recomendados

Conferidos na medida real, depois do Build, com o OK do mantenedor para o gasto:

- [ ] uma chamada por achado e por modelo, terminada ou contada como falha, dentro do teto de cada modelo
- [ ] o placar de cada papel no repositório, com os limites escritos; as respostas pagas com cópia fora da
  pasta da frente, e o `placar` rodado sobre a cópia com o mesmo resultado
- [ ] a soma dos custos bate com o consumo que o OpenRouter mostra, ou a diferença fica anotada

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** `casos --provar` roda no repositório, the system **shall** aprovar também 60 achados: 30 certos (15 `real`, 15 `plantado`) e 30 errados (15 `historico`, 15 `espelho`). No achado certo, o teste dele falha no código que o modelo lê; no errado, passa nesse código e falha quando um patch torna o achado verdadeiro | test |
| AT-002 | Unwanted | **If** a prova de um achado não vale, o texto do `espelho` difere do texto do `plantado` que ele repete, o material cita o gabarito, ou mais de 3 achados do mesmo grupo (certos ou errados) são do mesmo arquivo, **then** `casos` **shall** reprovar com o id e o motivo, e `rodar` **shall** não chamar nenhum modelo | test |
| AT-003 | Event-driven | **When** `rodar --papel auditor` ou `rodar --papel desempate` roda, the system **shall** montar o pedido com o prompt e as funções do `adversarial-review.sh`, um achado por chamada e uma passada por achado, e o pedido **shall** nunca trazer a resposta certa, a origem, o id do caso nem quem produziu o achado; a retomada **shall** não repetir chamada respondida, e a chave de acesso **shall** não aparecer em nenhum arquivo gravado | test |
| AT-004 | Event-driven | **When** `placar` roda numa medida de auditor ou de desempate, the system **shall** mostrar, por modelo, os achados verdadeiros derrubados, os falsos aceitos, os não decididos, as falhas, o custo e a nota por origem; cada achado **shall** entrar numa coluna só (acertou, derrubou, aceitou, não decidiu ou falhou), com soma 60 por modelo; "não decidido" **shall** contar como não acertado nos dois lados e nunca como achado derrubado; o placar **shall** mostrar os limites da regra, o preço usado e a data dele, guardados no começo da medida | test |
| AT-005 | Event-driven | **When** a medida de auditor ou de desempate está completa, `placar` **shall** (1) eliminar quem falha em mais de 5% das chamadas, derruba mais de 3 dos 30 verdadeiros ou nega menos de 15 dos 30 falsos, com o motivo de cada um; (2) recomendar outro modelo no lugar do de hoje só quando ele passa nos cortes, acerta mais dos 60 e a diferença é comprovada (McNemar exato bilateral, p < 0,05); havendo mais de um, o que acerta mais, depois o de menor custo, e no empate cita os dois sem escolha; (3) nos outros casos dizer "sem diferença comprovada", e, se o de hoje foi eliminado, dizer isso também. **When** `leitor --conferir` roda, **shall** aprovar o leitor com até 3 erros em 60, contando "não sei" como erro | test |
| AT-006 | Unwanted | **If** o modelo medido produziu ou julgou o achado na época, **then** `placar` **shall** mostrar também a nota sem esses achados; **if** a recomendação muda sem eles, **then** **shall** não recomendar e dizer por quê | test |
| AT-007 | Event-driven | **When** `leitor --gerar` roda, the system **shall** gravar os 60 pares, 30 "sim" e 30 "não", embaralhados em duas folhas de 30, com cada defeito uma vez só em cada folha, no formato da folha da s2 e sem a resposta; **when** `leitor --conferir` roda, **shall** somar as duas folhas e contar separados o "sim" errado, o "não" errado e o "não sei". A resposta de cada par vem de execução: consertar só o que o achado descreve faz o teste do quadro passar ("sim") ou o deixa falhando ("não") | test |
| AT-008 | Unwanted | **If** falta chamada, resposta ou motivo, a folha não diz quem leu, o conjunto ou o prompt mudou desde o começo da medida, ou um custo não informado pode mudar quem é recomendado, **then** o placar **shall** não recomendar e dizer qual foi o motivo | test |
| AT-009 | Unwanted | **If** alguma chamada do modelo recomendado foi cobrada sem valor informado, **then** a frase da recomendação **shall** dizer "custou até", como a tabela já diz | test |
| AT-010 | Non-regression | Os ATs da s1 e da s2 **shall continue to** passar; os 40 casos, `adversarial-review.sh`, `registry.tsv`, os prompts e os adaptadores **shall continue to** ficar iguais aos da main; e nenhum comando **shall** gravar `sdd/config.yaml` ou `git config` | test |

**Padrões considerados:** While, N.A. (nenhum comportamento depende de um estado que dura); Where, N.A. (nenhuma opção liga ou desliga
regra); If/Then em 5 ATs; não regressão no AT-010.

---

## Clarifications

### Session 2026-12-30

- [x] (escopo) qual regra decide a recomendação? → troca só com vantagem comprovada sobre o modelo de hoje, depois dos cortes; leitor
  aprovado com até 3 erros em 60; integrado no AT-005. Decidido por Roberto Dias Duarte (D2)
- [x] (escopo) modelos no papel de auditor? → `deepseek/deepseek-v4-flash` (o de hoje), `deepseek/deepseek-v4.1-flash` e
  `qwen/qwen3.7-plus`, pelo OpenRouter. Decidido por Roberto Dias Duarte (D2)
- [x] (escopo) modelos no desempate? → `claude`, por assinatura (o de hoje), e `qwen/qwen3.7-plus`. Decidido por Roberto Dias Duarte (D2)
- [x] (escopo) leitores da folha? → Opus 5.6 (o da s2) e Sonnet 5.6, por assinatura. Decidido por Roberto Dias Duarte (D2)
- [x] (gasto) estas respostas escolhem os modelos; a chamada paga tem OK próprio, com estimativa, teto e saldo, depois do Build

Decididas pelo agente:

- [x] (dados) de onde vem o gabarito → dos 30 defeitos da s2, que já têm teste, e de achados rebatidos no histórico refeitos por
  execução. O veredito escrito no ledger nunca vira gabarito sozinho. Recontagem de 2026-12-30: 703 aplicados e 214 rebatidos com
  evidência, em 46 ledgers. Decidido pelo agente [auto · de rotina]
- [x] (dados) achado que só se decide com algo fora do material (por exemplo, um arquivo que ficou fora do diff) não entra: nenhum
  modelo teria como acertar. Decidido pelo agente [auto · de rotina]
- [x] (privacidade) entra no repositório só o texto do achado reescrito num molde único (arquivo, linha, gravidade e cenário), sobre
  código público deste repositório. O texto completo das revisões e as respostas dos modelos ficam fora do git. Decidido pelo agente
  [auto · de rotina]
- [x] (custo) uma passada por achado, e não três: na s2, 79 das 90 combinações de defeito e modelo deram o mesmo resultado nas três
  passadas, e na simulação triplicar as chamadas quase não muda a chance de separar dois modelos. Decidido pelo agente [auto · de rotina]
- [x] (escopo) o desempate usa os mesmos 60 achados, cada um com uma refutação escrita; a mesma refutação é certa no `espelho` e errada
  no `plantado`. Decidido pelo agente [auto · de rotina]

### Governança

- [x] (governança) 0 lacunas, em 1 revisão fresca; o ambiente copiou para o revisor as respostas do mantenedor, e ele revisou pelo arquivo
- [x] (governança) 4 recomendações da 2ª camada, aceitas no texto: limites, preço e data no placar (G11, AT-004); soma 60 por modelo,
  custo incerto e consumo do provedor (G12, AT-004, AT-008 e Success Criteria); cópia testada (G15, Success Criteria); procura da chave
  nos arquivos novos (G16, AT-003). Decidido pelo agente [auto · de rotina]

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendidos: S07, uso sem teto (o teto por modelo da s2 vale para `--papel`); S18, instrução escondida em conteúdo
  externo (o pedido usa a cerca do `adversarial-review.sh`, e a folha avisa que o texto citado é dado); S20, agente com poder (os
  modelos rodam sem ferramenta, em pasta vazia; o leitor abre só a folha); S11, chave no código (AT-003)
- [x] (segurança) os outros itens com esse gatilho não valem: sem banco, login, página nem arquivo enviado por terceiros

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto e Python

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10; do grep -q 'def test_s3_at0'$n'_' tests/test_f106_s3_conferentes.py || { echo sem teste: AT-0$n; exit 1; }; done && git diff --quiet origin/main -- sdd/bin/adversarial-review.sh sdd/bin/adapters sdd/review sdd/evals/SDD_EVAL_REVIEW/cases.jsonl sdd/evals/SDD_EVAL_REVIEW/plantados && python3 -B scripts/prova_revisor.py casos --provar && python3 -B scripts/testes-por-modulo.py --so test_f106_prova_revisor,test_f106_s2_recomendacao,test_f106_s3_conferentes"
  pass_when: "exit 0"
  threshold: "60 de 60 achados e 60 de 60 pares provados"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_s3_at0<nn>_…`, que roda o programa pela linha de comando, com engines e medidas de
mentira (sem rede). A prova dos casos usa o histórico do git, então roda no gate, e não na suíte do CI.

---

## Out of Scope

- a skill com conversa guiada que grava a escolha (s4)
- a prova do 2º revisor e a regra de exigir revisor aprovado em mudança de risco (frente própria)
- trocar revisor, auditor ou desempate; mudar os prompts deles
- medir os achados novos que o auditor traz: não há gabarito para eles
- material ou número de projeto privado

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9, só biblioteca padrão; Windows com cp1252 e CRLF nos testes | o mesmo programa e o mesmo estilo da s2 |
| Formato | os 40 casos e o conjunto da s2 não mudam | os achados e os pares ficam em arquivos próprios |
| Gasto | medida real só com o OK do mantenedor, depois da estimativa, do teto e do saldo | o Build não chama modelo |
| Leitura | quem lê abre só a folha, nunca a chave nem as respostas | a prova do leitor usa agente novo, sem esta conversa |
| Independência | o auditor configurado é um dos medidos | a nota dele não aprova esta fatia |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/prova_revisor.py`; `sdd/evals/SDD_EVAL_REVIEW/`; `tests/test_f106_s3_conferentes.py` | ferramenta do mantenedor, como na s1 e na s2 |
| **KB Domains** | nenhum | — |
| **IaC Impact** | None | só texto e Python |
| **LLM Prompts** | false | usa os prompts v2 do auditor e do desempate sem mudar; nenhum prompt novo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o comportamento que muda é o da s1 e da s2, descrito nos DEFINEs e DESIGNs delas | conferido em 2026-12-30 |
| **Governança** | GOVERNANCA_REVIEW_SDD_EVAL_REVIEW_s3.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-30 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S07, S11, S18 e S20 já atendidos) | 2026-12-30 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto e Python | 2026-12-30 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-30 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-30 |
| **Revisão IRPF** | N.A. — sem termo do alarme | 2026-12-30 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o histórico público dá 15 achados rebatidos que se provam falsos por teste, com no máximo 3 por arquivo | o que faltar vira `espelho` dos defeitos reais, com a troca escrita no placar | [ ] (Design; mais de 20 candidatos já localizados, com teste que os contradiz, em perto de 15 arquivos) |
| A-002 | os 30 defeitos da s2 têm material útil também no código sem o defeito | menos pares `espelho` | [x] (o diff sem o defeito existe nos 30, com tamanho parecido) |
| A-003 | uma passada separa os modelos quase como três | mais passadas, com custo maior | [x] (respostas da s2: 20,0, 13,3 e 12,7 defeitos numa passada, contra 20, 14 e 13 em três) |

Simulação (3.000 sorteios, dificuldade variando por achado, McNemar exato com p < 0,05), chance de provar a diferença:

| Achados | Passadas | 90% contra 80% | 90% contra 70% | 80% contra 60% | 90% contra 60% |
|---|---|---|---|---|---|
| 30 | 1 | 9% | 36% | 28% | 67% |
| 30 | 3 | 8% | 36% | 34% | 74% |
| 60 | 1 | 25% | 73% | 58% | 96% |
| 60 | 3 | 24% | 76% | 68% | 98% |

Com 60 achados, diferença de 10 pontos quase sempre sai como "sem diferença comprovada". No leitor, 0 erros em 60 limita o erro real a
4,9%, e 3 erros em 60, a 12,4% (95% de confiança).

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | os três papéis e o dano de cada erro |
| Users | 3 | quem decide e quem lê |
| Goals | 3 | verificáveis |
| Success | 2 | parte só se mede na medida real |
| Scope | 3 | modelos, regra e fatias seguintes definidos |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2026-12-30 | define-agent | Rascunho, com as perguntas do mantenedor em aberto |
| 1.0 | 2026-12-30 | define-agent | Regra e modelos decididos pelo mantenedor |
| 1.1 | 2026-12-30 | define-agent | O Verify Gate compara os arquivos protegidos com a `main` de agora (revisão D1) |
| 1.2 | 2026-12-30 | define-agent | AT-007: os 60 pares saem em duas folhas, como no DESIGN (revisão D2) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_EVAL_REVIEW_s3.md` (sem tela: UX review pulado).
