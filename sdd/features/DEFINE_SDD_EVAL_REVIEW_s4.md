# DEFINE: Roteiro para medir e escolher os modelos da revisão (F106 s4)

> O mantenedor pede "medir os revisores", e o agente conduz a medida por um roteiro curto, com uma pergunta por vez, até a recomendação
> virar sugestão para os alunos e troca neste computador, cada uma com o seu OK. O programa passa a acusar a medida que misturou modelos.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s4 |
| **Código** | F106.1/s4 |
| **Date** | 2027-01-02 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md` e os DEFINEs da s1, da s2 e da s3, cujos ATs continuam valendo |

---

## Problem Statement

O programa mede e recomenda, mas o resto depende de quem conduz lembrar: pôr o preço, abrir leitores às cegas, guardar a cópia das
respostas pagas, levar a recomendação à tabela de sugestões. E a medida pode misturar dois modelos sem aviso: na `desempate1`, 7
respostas foram de um modelo e 53 de outro.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Mantenedor do SDD Open | autoriza o gasto e decide a troca | não quer decorar comandos nem julgar achado de código |
| Agente que conduz a medida | segue o roteiro numa sessão aberta neste repositório | hoje junta os passos de um README de 172 linhas, da ficha e das landmines |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | um roteiro de uma página, do pedido à recomendação, com um OK separado para gastar, para mudar a tabela e para trocar neste computador |
| **MUST** | parar o modelo cujo nome informado mudou no meio da medida, e não recomendar com medida misturada |
| **MUST** | prova com valor de outro tipo acusada pelo id do item e pelo campo, sem erro interno e sem culpar outro item |
| **SHOULD** | avisar, já na estimativa, que um nome genérico como `claude` não fixa o modelo |

---

## Success Criteria

- [ ] as 12 provas com `teste` de outro tipo (123, lista, objeto e verdadeiro, em cada um dos 3 arquivos) saem com código 2, com o id certo
  e o nome do campo; em 2027-01-02, 8 delas erravam
- [ ] o placar refeito sobre a cópia da `desempate1` não recomenda e mostra 7 e 53; sobre as cópias de `medida1`, `auditor1` e
  `desempate2`, a recomendação continua a mesma
- [ ] o roteiro tem até 120 linhas, e todos os comandos dele são aceitos pelo programa de hoje
- [ ] nenhum arquivo desta fatia dispara a publicação de versão nova

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** uma resposta informa um modelo diferente do que as anteriores do mesmo nome informaram na medida, inclusive depois de uma retomada, **then** `rodar` **shall** não começar outra chamada desse nome, guardar as respostas que já vieram, dizer os dois modelos e a saída (medida nova, com o nome inteiro) e terminar com o código 4; os outros modelos da medida **shall** seguir até o fim | test |
| AT-002 | Unwanted | **If** as respostas guardadas de um mesmo nome vieram de mais de um modelo, **then** `placar`, nos papéis de revisor, auditor e desempate, **shall** não recomendar ninguém e dizer o nome e quantas respostas vieram de cada modelo | test |
| AT-003 | Unwanted | **If** só o provedor muda (`x/y via A` e `x/y via B`), ou a resposta não informa o modelo, **then** `rodar` e `placar` **shall** não tratar isso como troca de modelo; o placar **shall** dizer quantas respostas não informaram o modelo, e a soma delas com as de cada modelo **shall** ser o total de respostas daquele nome | test |
| AT-004 | Event-driven | **When** `rodar` recebe um nome sem o modelo, como `claude`, the system **shall** avisar na estimativa, antes do OK do gasto, que o modelo pode mudar no meio, e mostrar a forma com o nome inteiro | test |
| AT-005 | Unwanted | **If** um campo da prova (`modulo`, `teste`, `sem`, `patch` ou `testes_de`) de um caso, achado ou par tem valor que não é texto, **then** `casos` **shall** terminar com o código 2, dizer o id desse item e o nome do campo, não acusar nenhum item certo e não mostrar erro interno; `rodar` **shall** não chamar nenhum modelo | test |
| AT-006 | Ubiquitous | O roteiro **shall** levar os três papéis do pedido à recomendação, uma pergunta por vez, e todo comando do programa citado nele **shall** ser aceito pelo programa; o comando com `--ok-gasto` **shall** vir só depois da pergunta com a estimativa, o teto e o saldo, e a cópia das respostas pagas para fora da pasta da frente, com o `placar` rodado sobre ela e o mesmo resultado, antes de qualquer troca; o saldo **shall** ser o crédito da conta, e não o limite da chave, anotado antes e depois da medida; e nenhum comando **shall** mostrar a chave, gravá-la em arquivo ou passá-la como argumento | test |
| AT-007 | Event-driven | **When** a recomendação de revisor ou de auditor é um modelo do OpenRouter e o mantenedor aceita levá-la aos alunos, o roteiro **shall** dar a linha de `sdd/review/sugestoes.tsv` e a de `sdd/review/precos.tsv`, numa forma que o `diagnosticar.sh` da `sdd-configurar-revisores` lê e passa a sugerir, com o preço da lista pública do OpenRouter, em US$ por milhão de tokens, a fonte e a data da consulta, e nunca o da tabela da medida, que é o mais alto entre os provedores; para desempate ou modelo por assinatura, **shall** só mostrar o resultado | test |
| AT-008 | Event-driven | **When** o mantenedor aceita a troca neste computador, o roteiro **shall** usar só o `diagnosticar.sh --gravar`, mostrar antes o par atual e o comando que desfaz, e nunca propor o mesmo modelo nos dois papéis, nem por caminhos diferentes (o codex e o modelo que ele usa, pago no OpenRouter) | test |
| AT-009 | Ubiquitous | O roteiro **shall** ficar fora do pacote dos alunos e fora dos caminhos que publicam versão nova, e a skill `sdd-configurar-revisores` **shall** ficar igual à da main | test |
| AT-010 | Non-regression | Os ATs da s1, da s2 e da s3 **shall continue to** passar; os 40 casos, os 60 achados e os 60 pares **shall continue to** ter os mesmos conjuntos; e nenhum comando do programa **shall** gravar `sdd/config.yaml`, `git config`, `sugestoes.tsv` ou `sdd/review/precos.tsv` | test |

**Padrões considerados:** While, N.A. (a retomada, único estado que dura, está no AT-001); Where, N.A. (nenhuma opção liga ou desliga
regra); If/Then em 4 ATs; não regressão no AT-010.

---

## Clarifications

### Session 2027-01-02

- [x] (escopo) para quem é a conversa guiada? → só para quem mantém o pacote; fica em `sdd/evals/SDD_EVAL_REVIEW/`. Decidido por Roberto
  Dias Duarte (D2)
- [x] (escopo) o que construir além dos dois consertos? → um roteiro curto, e não uma skill com script próprio. Conta refeita, com números
  estimados pelo agente (1 medida por mês, 60 minutos por vez): roteiro, 3 h de trabalho, paga em cerca de 4 meses; skill, 24 h, em
  cerca de 4 anos. Decidido por Roberto Dias Duarte (D2)
- [x] (escopo) o que fazer com uma recomendação nova? → mostrar, preparar a tabela e oferecer a troca neste computador, com um OK para cada
  uma; integrado nos AT-007 e AT-008. Decidido por Roberto Dias Duarte (D2)

Decididas pelo agente:

- [x] (comportamento) modelo que mudou no meio só avisa ou para? → para aquele nome: a nota já não vale, e cada chamada a mais seria gasto
  perdido. Decidido pelo agente [auto · de rotina]
- [x] (dados) o provedor do OpenRouter não conta como troca: nas medidas guardadas, o mesmo modelo veio por até 13 provedores. Decidido pelo
  agente [auto · de rotina]
- [x] (escopo) o desempate não tem linha na tabela de sugestões, e a fatia não cria uma. Decidido pelo agente [auto · de rotina]

### Governança

- [x] (governança) 0 lacunas, em 1 revisão fresca; o ambiente copiou para o revisor as respostas do mantenedor, e ele revisou pelo arquivo
- [x] (governança) 4 recomendações da 2ª camada, aceitas no texto: fonte, unidade e data do preço (G11, AT-007); soma das respostas e saldo
  antes e depois (G12, AT-003 e AT-006); cópia testada (G15, AT-006); chave fora dos comandos (G16, AT-006). Decidido pelo agente
  [auto · de rotina]

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendidos: S07, uso sem teto (teto por modelo desde a s1, e o OK do gasto vem antes no roteiro, AT-006); S11, chave no
  código (a chave vem só do ambiente, e o programa nunca a lê); S18, instrução escondida em conteúdo externo (a folha avisa que o texto
  citado é dado); S20, agente com poder (os modelos medidos rodam sem ferramenta, e cada troca pede um OK, AT-007 e AT-008)
- [x] (segurança) os outros itens com esse gatilho não valem: sem banco, login, página nem arquivo enviado por terceiros

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto e Python

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10; do grep -q 'def test_s4_at0'$n'_' tests/test_f106_s4_roteiro.py || { echo sem teste: AT-0$n; exit 1; }; done && git diff --quiet origin/main -- sdd/bin/adversarial-review.sh sdd/bin/adapters sdd/review .agents/skills/sdd-configurar-revisores sdd/evals/SDD_EVAL_REVIEW/cases.jsonl sdd/evals/SDD_EVAL_REVIEW/achados.jsonl sdd/evals/SDD_EVAL_REVIEW/pares.jsonl sdd/evals/SDD_EVAL_REVIEW/plantados sdd/evals/SDD_EVAL_REVIEW/achados sdd/evals/SDD_EVAL_REVIEW/pares && python3 -B scripts/prova_revisor.py casos --provar && python3 -B scripts/testes-por-modulo.py --so test_f106_prova_revisor,test_f106_s2_recomendacao,test_f106_s3_conferentes,test_f106_s4_roteiro"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_s4_at0<nn>_…`. Os do programa rodam pela linha de comando, com engines de mentira e sem
rede. Os do roteiro tiram do texto os comandos e as linhas de tabela e os executam numa cópia; não basta a palavra estar escrita. O que
nenhum teste prova é se o agente segue o texto: isso se vê na primeira medida conduzida por ele.

---

## Out of Scope

- skill em `.agents/skills/`, para os alunos ou para o mantenedor
- mudar a `sdd-configurar-revisores`, a tabela de sugestões ou os revisores deste computador nesta fatia
- medida paga: nenhuma é necessária para construir nem para provar a fatia
- linha de desempate na tabela de sugestões
- exigir revisor aprovado em mudança de risco (frente própria)
- material ou número de projeto privado

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9, só biblioteca padrão; Windows com cp1252 e CRLF nos testes | o mesmo programa e o mesmo estilo da s3 |
| Formato | os conjuntos da s2 e da s3 não mudam | as medidas guardadas continuam valendo |
| Gasto | o Build não chama modelo pago | engines de mentira nos testes |
| Independência | auditor diferente do revisor, sempre | o roteiro nunca propõe o mesmo modelo nos dois papéis |
| Pacote | teste novo entra no `MANIFEST.txt` no mesmo commit | sem isso a main reprova |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/prova_revisor.py`; `scripts/prova_conferentes.py`; `sdd/evals/SDD_EVAL_REVIEW/`; `tests/test_f106_s4_roteiro.py` | ferramenta do mantenedor, como nas fatias anteriores |
| **KB Domains** | nenhum | — |
| **IaC Impact** | None | só texto e Python |
| **LLM Prompts** | false | o roteiro é instrução para o agente da sessão; nenhum prompt de produção muda |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o comportamento que muda é o da s1 à s3; os tipos errados foram provocados em cópia | 76 provas alteradas, 8 com o defeito |
| **Governança** | GOVERNANCA_REVIEW_SDD_EVAL_REVIEW_s4.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2027-01-02 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S07, S11, S18 e S20 já atendidos) | 2027-01-02 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto e Python | 2027-01-02 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão IRPF** | N.A. — sem termo do alarme | 2027-01-02 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o nome informado do OpenRouter é `modelo via provedor`, e o do Claude é o nome inteiro | o aviso dispararia à toa | [x] (todas as respostas das 5 medidas guardadas) |
| A-002 | cada medida toma cerca de 1 hora do mantenedor, uma vez por mês | com 1 medida a cada 3 meses, a conta do roteiro dá estacionar | [ ] (estimativa; ver na primeira medida conduzida pelo roteiro) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | os passos manuais e a medida misturada, com números |
| Users | 3 | quem decide e quem conduz |
| Goals | 3 | verificáveis |
| Success | 2 | se o agente segue o roteiro só se vê no uso |
| Scope | 3 | decidido em três respostas |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | define-agent | Primeira versão, com as três decisões do mantenedor |
| 1.1 | 2027-01-02 | define-agent | AT-003, AT-006 e AT-007 com as 4 recomendações da revisão de governança |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_EVAL_REVIEW_s4.md` (sem tela: UX review pulado).
