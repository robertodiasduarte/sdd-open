# DEFINE: CARTEIRA_DE_FRENTES — fatia 2, a tese do projeto

> A conta da fatia 1 só vê o que vira hora: uma frente que se paga rápido mas contraria o que o aplicativo quer ser
> recebe "fazer agora". Nesta fatia, uma vez por aplicativo, a `sdd-roadmap` faz 3 perguntas (o problema e para quem;
> o que muda para a equipe ou o cliente; como o escritório quer ser conhecido) e grava a tese em `sdd/TESE.md`. A cada
> frente, nenhuma pergunta a mais: o agente só alerta quando cita, palavra por palavra, o trecho da tese que a frente
> contraria; o script confere o trecho e põe teto em "estacionar". O texto da tese nunca sai no quadro. Escopo fechado
> com o Roberto em 11/12/2026; as duas decisões de produto desta fatia, em 12/12/2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES_s2 (frente F53, fatia 2) |
| **Código** | F53.1/s2 |
| **Date** | 2026-12-12 |
| **Author** | define-agent, com o Roberto (2 decisões de produto, uma por vez; o resto decidido pelo agente e registrado) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A conta da fatia 1 (`sdd/bin/carteira.sh`) mede só horas devolvidas e custo de manter. O teste em papel mostrou o
limite (`sdd/investigacoes/F53.md` §8): o payback não enxerga experiência do cliente nem reforço da marca, e uma
frente que contraria o posicionamento do escritório sai "fazer agora" se devolver horas. As 4 lentes que o Roberto
pediu (problema, conveniência, experiência, marca) são perguntas sobre o aplicativo, não sobre cada frente: feitas a
cada inclusão, viram o formulário que a primeira proposta já descartou (§4).

Hoje não existe lugar para a tese (I-30), e nada impede que um texto do aluno saia no quadro publicado se for gravado
num campo que o `quadro --json` lê (I-16, I-17).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador | inclui frentes na fila do próprio aplicativo | escolhe pela hora poupada e esquece o que o aplicativo quer ser |
| Aluno com pressa | quer incluir a frente e começar | não quer 3 perguntas a mais a cada frente |
| Quem ensina (Roberto) | acompanha os alunos pelo quadro | aluno constrói o que contraria a própria proposta, e o texto da tese não pode vazar no quadro |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Sem `sdd/TESE.md` na branch padrão, a inclusão de uma frente pede as 3 perguntas da tese, uma por vez, antes da conta; com a tese gravada, nenhuma pergunta da tese. A ausência é conferida por script, nunca pela memória do agente |
| **MUST** | "Depois" não bloqueia: a frente entra só com a conta, e a revisão semanal (`carteira.sh lista`) lembra da tese que falta |
| **MUST** | A tese nasce no mesmo commit da inclusão em que foi respondida; depois, só muda pelo verbo próprio do gravador, com o OK do aluno. O agente nunca a reescreve sozinho |
| **MUST** | Frente que contradiz a tese recebe o alerta só com o trecho literal da tese e o porquê; o script confere o trecho e aplica o teto: fazer agora e fatiar viram estacionar |
| **MUST** | O aluno decide: seguir outro caminho exige o motivo, gravado na conta (a regra da fatia 1) |
| **MUST** | O texto da tese não sai no `quadro` nem no `quadro --json`, e o conjunto de chaves por frente não muda |
| **SHOULD** | Um leitor só da tese (`carteira.sh`), usado pelo agente, pelo gravador e pelo `lista` (landmine da fatia 1: dois leitores divergem) |

---

## Regras da tese (decididas em 12/12)

- **Arquivo.** `sdd/TESE.md` na branch padrão, molde `sdd/templates/TESE_TEMPLATE.md`: um título, comentários e uma
  seção `## <nome do aplicativo>` por aplicativo, com uma chave por linha (`- chave: valor`, como a conta):
  `problema` (que problema resolve e para quem), `muda` (o que muda para a equipe ou para o cliente), `marca` (como o
  escritório quer ser conhecido) e `data` (AAAA-MM-DD). "nao sei" vale numa resposta; a tese conta como gravada e a
  revisão semanal diz o que falta.
- **Leitor único.** `carteira.sh` lê e confere a tese (molde, chaves, uma linha por valor, até 300 caracteres, nome de
  seção sem repetir). O gravador e o `lista` chamam o mesmo leitor.
- **Situação da tese.** `carteira.sh tese` lê `sdd/TESE.md` da branch padrão (a mesma ref da fila) e sai 0 com a tese
  gravada (os aplicativos e o que falta), 10 sem a tese, 2 fora do molde, 11 sem fila.
- **Contradição** (Roberto, 12/12): o agente só alerta quando cita, palavra por palavra, um trecho de uma resposta da
  tese (`problema`, `muda` ou `marca`) que a frente contraria, e diz por quê em uma frase. A conta grava
  `tese_trecho` e `tese_porque`. O trecho vale quando, com os espaços em sequência reduzidos a um, está contido numa
  resposta da tese, tem ao menos 3 palavras e não é "nao sei". Sem alerta, nenhuma chave nova na conta.
- **Teto** (Roberto, 12/12): com `tese_trecho`, o veredito calculado passa por um teto em "estacionar": fazer agora e
  fatiar viram estacionar; estacionar, não fazer, sem conta e obrigatória ficam. O teto vem depois da regra do melhor
  caso da fatia 1 (o "sem conta" por falta do custo de manter fica "sem conta"). A obrigatória não passa pela tese.
- **Saída da conta.** O bloco do resultado ganha uma linha de alerta com o trecho, o porquê, o veredito sem a tese e
  "a decisão é sua"; o `--json` ganha `tese` (trecho e porquê) e `veredito_sem_tese`. O `conferir` exige o veredito
  com teto, como exige o calculado na fatia 1.

---

## Success Criteria

- [ ] Um caso por ramo do teto (fazer agora, fatiar, estacionar, não fazer, melhor caso, sem conta) no arquivo de
      casos, passando
- [ ] 0 ocorrência do texto de uma tese gravada no `quadro` e no `quadro --json`, e o mesmo conjunto de chaves por
      frente com e sem a tese
- [ ] Os 22 casos da fatia 1 passam sem mudar uma linha deles
- [ ] 0 regressões na suíte inteira (F33, F38, F40 e a fatia 1 em especial)
- [ ] A inclusão sem tese faz as 3 perguntas da tese uma vez, antes das 5 da conta; com a tese, nenhuma a mais

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a skill `sdd-roadmap` inclui uma frente e `carteira.sh tese` sai 10 (sem a tese), the system **shall** fazer as 3 perguntas da tese (o problema e para quem; o que muda para a equipe ou o cliente; como o escritório quer ser conhecido), uma por vez, antes da conta, com a saída "depois"; e, com a tese gravada (saída 0), **shall** seguir direto para a conta, sem pergunta da tese | test |
| AT-002 | Ubiquitous | The system **shall** ter um leitor único da tese no `carteira.sh`: `tese` lê `sdd/TESE.md` da branch padrão e sai 0 (gravada, com os aplicativos e as respostas "nao sei"), 10 (sem a tese), 2 (fora do molde) ou 11 (sem fila); `conferir-tese <arquivo>` confere o molde | test |
| AT-003 | Event-driven | **When** o aluno responde as 3 perguntas na inclusão, the system **shall** gravar a fila, a conta e `sdd/TESE.md` num commit só (`incluir … --tese <arquivo>`); a troca posterior **shall** ser só pelo verbo `tese <arquivo>` do gravador, e o `incluir --tese` **shall** ser recusado quando a tese já existe na padrão | test |
| AT-004 | Unwanted | **If** o aluno responde "depois", **then** the system **shall** incluir a frente só com a conta, sem `sdd/TESE.md`, e o `carteira.sh lista` **shall** mostrar que falta a tese, com as 3 perguntas | test |
| AT-005 | Event-driven | **When** a conta traz `tese_trecho` e `tese_porque`, the system **shall** aplicar o teto (fazer agora e fatiar ⇒ estacionar; estacionar, não fazer, sem conta e obrigatória ficam) e mostrar o alerta com o trecho, o porquê, o veredito sem a tese e "a decisão é sua", com um caso por ramo no arquivo de casos | test |
| AT-006 | Unwanted | **If** o `tese_trecho` não está numa resposta da tese palavra por palavra (espaços em sequência à parte), tem menos de 3 palavras, é "nao sei", vem sem `tese_porque`, ou não há tese gravada, **then** o gravador **shall** recusar a conta com o conserto, sem gravar a conta nem a fila | test |
| AT-007 | Event-driven | **When** o aluno segue outro caminho que não o veredito com teto, the system **shall** exigir o motivo e gravá-lo na conta, e recusar a conta contrariada sem motivo | test |
| AT-008 | Unwanted | **If** um valor da tese traz quebra de linha ou caractere de controle, passa de 300 caracteres, falta uma das 3 respostas ou repete o nome de um aplicativo, **then** o gravador **shall** recusar a gravação com o conserto, sem gravar a tese, a conta nem a fila; e a 1ª pergunta da tese **shall** orientar a responder com o tipo de cliente, não com o nome de pessoas | test |
| AT-009 | Ubiquitous | The system **shall continue to** sair do `roadmap.sh quadro` e do `quadro --json` sem nenhum trecho da tese, com `sdd/TESE.md` na branch padrão, e com o mesmo conjunto de chaves por frente que sem ela | test |
| AT-010 | Ubiquitous | The system **shall continue to** dar o mesmo resultado para as contas sem `tese_trecho` (os 22 casos da fatia 1), para filas sem tese, para o `incluir` sem `--tese` e para o `conta <ID> --de` | test |

N.A. considerados: **While** — nenhum estado contínuo (a tese é lida na hora, a cada chamada); **Where** — a
obrigatória não passa pela tese, coberto pelo AT-005 (a obrigatória fica).

---

## Clarifications

### Session 2026-12-12

- [x] (escopo) Como a contradição é detectada → o agente só alerta citando, palavra por palavra, o trecho da tese que a frente contraria, e o porquê numa frase; o script confere o trecho e grava na conta (Roberto). Contra aceito: o agente pode deixar passar uma contradição; erra por omissão, não por invenção
- [x] (escopo) O efeito no veredito → teto em estacionar: fazer agora e fatiar viram estacionar; estacionar e não fazer ficam (Roberto). Contra aceito: sinal mais fraco que "não fazer"; um alarme falso custa pouco
- [x] (dados) Se a tese entra no mesmo commit da 1ª frente → sim, `incluir --tese`, como a ficha e a conta; a troca depois é pelo verbo `tese`, com o OK (decisão do agente: o precedente da fatia 1 e da F38 é um commit por inclusão; um commit à parte deixaria a tese órfã se o envio da frente falhasse)
- [x] (dados) Formato do `sdd/TESE.md` e quem o confere → uma seção `## <aplicativo>` com `problema`, `muda`, `marca` e `data`, uma chave por linha como a conta; conferido pelo `carteira.sh`, o único leitor (decisão do agente: o mesmo formato da conta deixa um leitor só e evita a divergência que a revisão achou 3 vezes na fatia 1)
- [x] (UX) O que a revisão semanal mostra quando falta a tese → a 1ª linha do `carteira.sh lista`: "falta a tese do projeto", com as 3 perguntas; com "nao sei" numa resposta, qual falta (decisão do agente)
- [x] (edge cases) Trecho mínimo de 3 palavras → impede citar "o cliente" e chamar isso de contradição (decisão do agente)
- [x] (edge cases) A tese trocada depois não reabre as contas antigas: o trecho é conferido na gravação da conta; o `lista` não refaz a conferência (decisão do agente: a conta é o registro do que se decidiu com a tese daquele dia)
- [x] (terminologia) "Aplicativo" é a seção da tese; uma fila com um aplicativo só (o caso comum) tem uma seção. Uma 2ª seção entra pelo verbo `tese`, quando o aluno diz que a frente é de outro aplicativo (decisão do agente)
- [x] (UX) UX review (U-01 a U-10) → a inclusão anuncia as 3 perguntas como "uma vez só", com o "depois" desde a 1ª; "depois" no meio guarda o respondido e o que falta vira "nao sei"; o veredito com teto mostra a origem na 1ª linha e o trecho citado na 2ª (decisão do agente, pela recomendação, com o pipeline delegado)
- [x] (restrições) Versão da fórmula → continua `formula: 1`: as contas sem `tese_trecho` dão o mesmo resultado; o teto é uma regra sobre o veredito, gravada junto do trecho (decisão do agente; a G11 da fatia 1 pede a versão para o orçado × realizado, fatia 3)

### Session 2026-12-12 (governança)

- [x] (governança) revisor fresco: 0 lacunas · 18 N.A. · 2 na 2ª camada (G11: a versão do teto vai com a fatia 3, junto da versão da fórmula; G14: o AT-008 já pede o tipo de cliente, não nomes)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S17 aplicado → AT-008 (valor da tese com quebra de linha recusado; o tipo de cliente no lugar do nome) (decisão do agente, pela recomendação, com o pipeline delegado pelo Roberto)
- [x] (segurança) S10 não se aplica: a tese não guarda senha nem segredo
- [x] (segurança) ia não é gatilho: o agente lê a tese do próprio aluno, no repositório dele, não conteúdo externo (S18, S20 fora)

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f53s2_tese.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/templates/TESE_TEMPLATE.md && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f53*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f53s2_tese.py`. O AT-001 confere o texto da
skill e as saídas do `carteira.sh tese`; o AT-002 roda o leitor sobre filas temporárias; o AT-005 roda o script
contra os casos novos de `tests/fixtures/carteira/casos.json`; o AT-003, o AT-004, o AT-006 a AT-009 rodam o gravador
e o `roadmap.sh` sobre um repositório temporário com remoto local, como os testes da fatia 1; o AT-010 é guardado
também pela suíte da fatia 1 (`tests/test_f53_carteira_de_frentes.py`), que o padrão `test_f53*.py` roda junto.

**Baseline vermelho:** antes do Build, `tests/test_f53s2_tese.py` e `sdd/templates/TESE_TEMPLATE.md` não existem, e
o `cmd` sai ≠ 0 no primeiro termo.

---

## Out of Scope

- O orçado × realizado (fatia 3)
- Categoria aposta, horas empatadas, campos novos no quadro, a tela da plataforma
- Uma pergunta a mais por frente; pontuação de alinhamento com a tese
- O agente reescrever ou "melhorar" a tese sem o aluno pedir
- Refazer a conferência do trecho nas contas antigas quando a tese muda
- Mudar a `sdd-brainstorm`, a `sdd-define` ou a `sdd-new-session`

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | Nenhuma chave nova na fila nem no `quadro --json`; as contas da fatia 1 continuam válidas (I-03, I-15, I-25) | a tese vai para `sdd/TESE.md`; o teto, para chaves opcionais da conta |
| Privacidade | O quadro e o publicador nunca leem `sdd/TESE.md` (I-16, I-17) | AT-009 |
| Leitura | Um leitor só da tese, no `carteira.sh` (landmine da fatia 1) | o gravador chama o `conferir-tese` |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8 (LM-014, LM-015) | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/` e `sdd/bin/`; arquivo novo entra no MANIFEST.txt | Design lista o raio |
| Versão | `sdd-roadmap` 1.5.0 → 1.6.0 e a próxima versão livre do Open, conferida na hora; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/carteira.sh` (`tese`, `conferir-tese`, o teto na conta, a tese no `lista`); `sdd/bin/roadmap-gravar.sh` (`--tese` no incluir, verbo `tese`, o trecho conferido com a conta); `sdd/templates/TESE_TEMPLATE.md` (novo) e o molde da conta; `tests/fixtures/carteira/casos.json`; `.agents/skills/sdd-roadmap/SKILL.md` e `references/como-falar.md`; `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`; `tests/test_f53s2_tese.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` = PULAR |
| **Investigação** | INVESTIGACAO_CARTEIRA_DE_FRENTES.md · conferida em 2026-12-11 | a da fatia 1 cobre os mesmos leitores (I-15 a I-17, I-25, I-28, I-30, D-5) |
| **Governança** | GOVERNANCA_REVIEW_CARTEIRA_DE_FRENTES_s2.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-12 |
| **Segurança** | 1 aplicado (S17) · 0 recusados · 0 adiados | 2026-12-12 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem banco | 2026-12-12 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O aluno típico tem um aplicativo por repositório | a tese com várias seções é rara; o verbo `tese` cobre a 2ª | [ ] |
| A-002 | O agente cita o trecho sem mudar palavra | a recusa do AT-006 devolve o conserto e o agente copia de novo | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | limite do payback provado no teste em papel |
| Users | 3 | contador, com pressa, quem ensina |
| Goals | 3 | 2 decisões do Roberto e o escopo da ficha |
| Success | 3 | casos e zeros verificáveis |
| Scope | 2 | "aplicativo" com várias seções fica pelo verbo `tese`, sem fluxo próprio |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for UX Review.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-12 | build-agent | AT-009 reescrito como não-regressão (`shall continue to`): o quadro nunca leu a tese, e o teste passa antes do código; o critério não muda |
| 1.1 | 2026-12-12 | define-agent | UX review aplicado; Ready for Design |
| 1.0 | 2026-12-12 | define-agent | AT-001 a AT-010, fatia 2; S17 aplicado (AT-008) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CARTEIRA_DE_FRENTES_s2.md` (UX review em
`sdd/reviews/UX_REVIEW_CARTEIRA_DE_FRENTES_s2.md`, Ready for Design).
