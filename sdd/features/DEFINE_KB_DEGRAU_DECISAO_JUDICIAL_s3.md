# DEFINE: os revisores levam a ficha do ato e o apoio para a base do aluno (F93 s3)

> Quando o aluno decide **trazer** uma regra nova da skill, vêm junto as fontes que a regra cita e a ficha de cada ato que a
> sustenta. A ficha que mudou sozinha aparece nas novidades, para ele decidir. O que o aluno editou não é trocado sem ele mandar.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL_s3 |
| **Código** | F93.1/s3 |
| **Date** | 2026-12-28 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/anexos/F93/plano-atos-interpretativos.md` (seções 2, 3.2, 3.3, 4, 5 e 8), a ficha da frente e as decisões DEC-1 a DEC-7 da F93, não reabertas |

---

## Problem Statement

Desde a s1 uma regra pode citar fontes de `apoio` e se sustentar num ato com ficha, mas o `trazer` dos dois revisores só leva
a regra e a linha da fonte principal do catálogo. Numa sonda de 2026-12-28 com o motor da v2.74.0, uma regra trazida com apoio
e com um ato em conflito deixou a base do aluno reprovada no validador por 3 motivos: o apoio fora do catálogo, o ato do
conflito fora do catálogo e o conflito sem registro no índice. Enquanto isso não muda, nenhuma base mãe pode publicar regra
com ficha ou apoio.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Contador que usa um revisor e tem a base instalada no projeto | decide, item por item, o que entra na base dele | traz uma regra e a base passa a reprovar, sem saber o que faltou |
| Quem consulta a base do aluno depois (pessoa, skill ou software) | lê a regra e o status | não vê de onde vem a força do ato, nem que ele mudou |
| Mantenedor do SDD Open | publica as bases mãe e as sementes | não pode publicar regra com ficha ou apoio (trava de ordem da frente) |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `trazer` leva a regra e o que ela cita: as linhas do catálogo que faltam e as fichas dos atos |
| **MUST** | depois do `trazer`, a base do aluno passa no validador da `sdd-kb` |
| **MUST** | ficha ou linha do catálogo editada pelo aluno nunca é trocada pelo `trazer` de uma regra |
| **MUST** | regra sem apoio, sem conflito e sem ato: saída e arquivos idênticos aos da v2.74.0, byte a byte |
| **MUST** | toda troca de ficha ou de linha do catálogo deixa o antes, o depois, quem decidiu e quando |
| **SHOULD** | ficha que mudou sem a regra mudar aparece nas novidades, com decisão própria (trazer, recusar, adiar) |
| **SHOULD** | a pessoa vê, antes de decidir a regra, quais atos vêm junto e em que situação estão |

---

## Success Criteria

- [ ] as 3 reprovações da sonda caem para 0, nos dois revisores
- [ ] 0 bytes de diferença entre a v2.74.0 e esta versão em `instalar`, `funil`, `novidades` e `semente` com as sementes publicadas dos 2 revisores, e em `decidir` para regra sem apoio, sem conflito e sem ato
- [ ] 0 arquivos mudados em `sdd/kb/`, nas 2 sementes e em `.agents/skills/sdd-kb/`
- [ ] 0 arquivos do aluno trocados sem decisão dele, nos cenários com ficha ou linha editada

---

## Termos desta spec

| Termo | O que é |
|---|---|
| **Ato** | a linha do ato no catálogo (`fontes/CATALOGO.md`) e a ficha dele (`fontes/fichas/<id>.md`), sempre como um par; a orientação oficial não pede ficha, e o ato é só a linha |
| **Fontes da regra** | os ids do catálogo da semente citados em `fonte.id`, `apoio` e `conflito_com`, mais o `vinculada_a` das fichas desses atos |
| **Editado pelo aluno** | o texto difere do da semente e de toda versão já publicada nela; fim de linha do Windows não conta |
| **Vem junto** | entra na mesma decisão da regra, sem pergunta a mais |

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o aluno traz uma regra, o motor **shall** acrescentar ao catálogo da base dele, uma vez cada, as linhas da semente de todas as **fontes da regra** que faltam, e deixar as outras linhas do catálogo byte a byte iguais | test |
| AT-002 | Event-driven | **When** o aluno traz uma regra, o motor **shall** gravar as fichas que faltam dos atos citados, iguais às da semente, e citar cada arquivo gravado na entrada do `log.md` e em "Alterado desde a última revisão"; **When** ele recusa ou adia a regra, **shall** gravar 0 arquivos na base | test |
| AT-003 | Event-driven | **When** o `trazer` termina sobre uma base que passava, o `validate_kb.py` da `sdd-kb` **shall** sair 0 nos 4 cenários (decisão provisória que suspende a regra; solução vinculada como apoio; orientação oficial como apoio; fonte que troca de tipo e ganha ficha), nos 2 revisores | test |
| AT-004 | Event-driven | **When** a regra trazida declara conflito e o índice do aluno não a cita em "Conflitos entre fontes", o motor **shall** acrescentar ali uma linha com a regra, os ids em conflito e onde ler a explicação, sem mudar as linhas que já estão lá | test |
| AT-005 | Event-driven | **When** a regra trazida cita um ato que mudou na semente e que o aluno não editou, o motor **shall** atualizar a ficha e a linha do catálogo desse ato na mesma decisão | test |
| AT-006 | Unwanted | **If** o aluno editou a ficha ou a linha do catálogo de um ato citado, **then** o `trazer` da regra **shall** deixar esse arquivo ou essa linha como está, trazer o resto e dizer qual ato ficou para comparar | test |
| AT-007 | Event-driven | **When** um ato que o catálogo do aluno já tem difere da semente, na ficha ou na linha, ou está sem a ficha, e nenhuma regra pendente o leva junto, `novidades` **shall** mostrá-lo como item próprio, com o que muda, e `decidir` **shall** aceitar trazer, recusar (com motivo) e adiar, com 1 linha no registro; **If** trazer só o ato deixaria a base fora do que o `validate_kb.py` aceita, **then** **shall** recusar o trazer, dizer o que ele recusaria e gravar 0 arquivos | test |
| AT-008 | Event-driven | **When** `novidades` mostra uma regra que leva atos junto, a ficha da regra **shall** listar cada ato com a situação, a quem vincula e se é novo, atualizado ou editado pelo aluno; **If** o aluno tenta decidir sozinha uma ficha que vem com uma regra pendente, **then** o motor **shall** recusar e dizer qual regra decidir | test |
| AT-009 | Unwanted | **If** a gravação cai no meio do `trazer`, **then** o mesmo comando **shall** completar regra, catálogo e fichas, com 1 entrada no log e 1 linha no registro | test |
| AT-010 | Unwanted | **If** a fonte citada não está na semente, a ficha da semente tem nome fora da forma, a ficha do aluno não abre como UTF-8, ou o destino é um link para fora da base, **then** o motor **shall** dizer o que houve sem mostrar erro do Python e gravar 0 arquivos fora da base do item; texto da ficha é dado: **shall** sair sem caractere de controle e nunca mudar a decisão | test |
| AT-011 | Ubiquitous | A semente **shall** guardar o sha256 de cada versão publicada das fichas e das linhas do catálogo que mudaram, e gerá-la 2 vezes da mesma base **shall** dar o mesmo arquivo | test |
| AT-012 | Non-regression | Para regra sem apoio, sem conflito e sem ato, os 2 revisores **shall continue to** dar a mesma saída e os mesmos arquivos da v2.74.0, byte a byte; com as sementes publicadas, `instalar`, `funil`, `novidades` e `semente` **shall continue to** ser idênticos, e cada semente, a cópia da base mãe. Exceções previstas: ao trazer regra que declara conflito, a linha do AT-004, as fontes do conflito que faltam (AT-001) e o aviso do que o `validate_kb.py` recusaria; no registro novo, o texto de explicação do molde (AT-013) | test |
| AT-013 | Ubiquitous | Os textos das 2 skills **shall** explicar a ficha do ato nas novidades, mandar conferir a base com a `sdd-kb` depois da última decisão e dizer que o texto da ficha é dado; as 2 cópias do motor **shall** ser iguais à fonte, com a versão nova nos lugares que o `check-versions.py` confere | test |
| AT-014 | Unwanted | **When** o `trazer` troca uma ficha ou uma linha do catálogo que já existe na base, o motor **shall** registrar o id do ato, o SHA-256 de antes e o de depois do que mudou, quem decidiu e quando, e o texto que saiu quando o aluno o tinha editado, da ficha e da linha; **If** não puder registrar, **then** **shall** recusar a troca, dizer o motivo e gravar 0 arquivos na base; depois de uma queda, o antes registrado **shall** ser o da base original | test |

**While e Where considerados.** While: N.A., nenhum comportamento depende de um estado que dura. Where: a diferença entre os
revisores (só um tem famílias e tabelas) está coberta por rodar os cenários nos dois.

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14; do grep -qE 'def test_f93s3_at0'$n'_' tests/test_f93_trazer_ficha.py || { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb .agents/skills/sdd-kb .agents/skills/sdd-nbc-review/semente .agents/skills/sdd-rtc-review/semente && python3 scripts/gerar-motor-revisao.py --conferir && python3 -B .agents/skills/sdd-nbc-review/scripts/nbc_review.py semente . --conferir && python3 -B .agents/skills/sdd-rtc-review/scripts/rtc_review.py semente . --conferir && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/comparar-motor.py v2.74.0 && python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && python3 -B scripts/testes-por-modulo.py --paralelo 6 --so test_f93_trazer_ficha,test_f79_nbc_review,test_f79_nbc_s2,test_f87_rtc_review,test_f87_rtc_s4,test_f87_rtc_bases,test_f87_motor_comum,test_f87_revisoes_automaticas,test_check_versions"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_f93s3_at<nnn>_…` em `tests/test_f93_trazer_ficha.py`, que roda os scripts
como o aluno os roda, com base mãe fictícia. O AT-012 tem também o `comparar-motor.py`, que roda o motor da v2.74.0 e o desta
versão lado a lado, com as sementes publicadas. A suíte inteira roda à parte, antes da publicação, e no CI da tag.

---

## Out of Scope

- mudar qualquer base de `sdd/kb/`: as bases RTC e NBC são da s4, e a do IRPF é da F103, por decisão de Roberto Dias Duarte
- escolher o que entra numa base: cada item continua com uma decisão do aluno, nunca "trazer todas"
- o revisor ler a ficha durante a revisão do DEFINE: ele já pede ressalva para `premissa`
- comparar conceitos, padrões, índices e linhas do catálogo que nenhuma regra trazida cita: seguem só na contagem de outros arquivos
- levar regra citada em `conflito_com` que o aluno não tem: ela é outro item, com decisão própria
- atualizar o `sdd-starter` publicado

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9, só biblioteca padrão, sem rede; Windows com cp1252, CRLF e `\` | leitura em UTF-8, comparação sem o fim de linha, `newline` explícito |
| Uma fonte só | o motor se edita em `scripts/motor_revisao.py`, e as cópias vêm do gerador | `gerar-motor-revisao.py --conferir` no gate |
| Compatibilidade | semente antiga (sem histórico de ficha) e base de aluno antiga continuam aceitas | campo ausente é tratado como vazio, nunca como erro |
| Validador | as mensagens e as travas da `sdd-kb` não mudam | o motor se adapta ao validador da s1 |
| Repositório público | exemplos fictícios; sem nome de parte, sequência de 11 dígitos ou caminho da máquina | `publish-gate` no gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/motor_revisao.py`, as cópias e os textos em `.agents/skills/sdd-nbc-review/` e `.agents/skills/sdd-rtc-review/`, `tests/` | o motor comum e as 2 skills que o usam |
| **KB Domains** | nenhum | as bases reais só entram como prova de que nada mudou |
| **IaC Impact** | None | só Python, texto e testes |
| **LLM Prompts** | false | o motor não chama modelo; os textos das skills não são prompt de produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | recomendação do `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o plano traz o diagnóstico (seção 2, linha 6), e a sonda de 2026-12-28 mediu as 3 reprovações | conferido em 2026-12-28 |
| **Governança** | GOVERNANCA_REVIEW_KB_DEGRAU_DECISAO_JUDICIAL_s3.md · 1 aplicadas · 0 recusadas · 0 adiadas | 2026-12-28 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S17 e S18 já atendidos pelo AT-010 e pelo AT-013) | 2026-12-28 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto | 2026-12-28 |
| **Revisão NBC** | N.A. — sem termo do alarme | alarme conferido em 2026-12-28 |
| **Revisão RTC** | N.A. — sem termo do alarme | alarme conferido em 2026-12-28 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------------|------------|
| A-001 | as sementes publicadas não têm ficha nem apoio | a comparação com a v2.74.0 não daria 0 bytes | [x] contado em 2026-12-28: 0 fichas e 0 apoio nas duas |
| A-002 | a `sdd-kb` do aluno tem a mesma idade do revisor, porque o pacote é um só | tipo novo de fonte seria desconhecido no validador antigo dele | [x] plano, seção 5: skill e base se atualizam juntas |
| A-003 | a versão anterior da base mãe está na semente que o gerador lê | a linha de catálogo antiga pareceria editada pelo aluno | [x] `gerar_semente` lê a semente anterior antes de gravar |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | 3 reprovações medidas |
| Users | 3 | quem decide, quem consulta, quem publica |
| Goals | 3 | MUST medíveis |
| Success | 3 | contagens fechadas |
| Scope | 2 | a forma do item de ficha fica para o Design |
| **Total** | **14/15** | |

---

## Clarifications

### Session 2026-12-28

- [x] (dados) ficha editada pelo aluno: o `trazer` da regra não a troca; ela vira item próprio, e só um "trazer" dela a troca, com o texto antigo guardado. É a regra que já vale para regra e tabela editadas. Decidido pelo agente [auto · de rotina]
- [x] (escopo) o conflito vai ao índice como uma linha curta que aponta para a regra e a ficha, sem copiar o parágrafo da base mãe, que pode citar regra que o aluno não tem. Decidido pelo agente [auto · de rotina]
- [x] (escopo) linha do catálogo editada, com a ficha igual: também vira item próprio, porque o ato é o par ficha e linha; sem
  isso o AT-006 mandaria comparar algo que as novidades não mostram. Apontado pelo revisor de governança, fora do catálogo dele.
  Decidido pelo agente [auto · de rotina]

### Governança

Revisor fresco em 2026-12-28 (`sdd/reviews/GOVERNANCA_REVIEW_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`).

- [x] (governança) G04, trilha de auditoria → aplicada por Roberto Dias Duarte em 2026-12-28: toda troca registra o antes e o
  depois, quem decidiu e quando, guarda o texto editado que saiu e, sem registro, não grava (AT-014)

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendidos: S18, instrução escondida em conteúdo externo (o texto da ficha é dado: AT-010 e AT-013); S17,
  caractere de controle (AT-010)
- [x] (segurança) os outros itens com esse gatilho não valem: o motor não chama modelo, não usa rede e grava uma decisão por vez

---

## Open Questions

None - ready for Design.

---

## Limites conhecidos

O Roberto mandou publicar com eles em 2026-12-28: são raros, não perdem texto do aluno e não ocorrem com as bases nem com as sementes
publicadas, que não têm ficha nem linha de ato. A s4, a primeira a publicar ato, os corrige ou evita antes.

| # | Limite | AT que ele toca | O que a s4 faz |
|---|---|---|---|
| 1 | ato com cópia guardada (coluna `Arquivo`) vem sem o arquivo, e a base reprova, com aviso; na regra comum já era assim na v2.74.0 | AT-003 | levar o arquivo, ou deixar `—` na linha do ato |
| 2 | ato sem ficha, com id fora de letras sem acento, números, `.`, `_` e `-`, muda sozinho e não aparece nas novidades | AT-007 | usar ids na forma, ou avisar |
| 3 | ficha da base mãe com BOM ou espaço depois do `---` não traz a solução vinculada; o programa avisa | AT-001 | gravar a ficha sem BOM nem espaço, ou ler como a `sdd-kb` |
| 4 | caractere de controle no id de um ato sai cru no aviso de linha editada | AT-010 | limpar o id no aviso |
| 5 | regra da semente que cita ato fora do catálogo dela, e que o aluno tem, para as novidades com erro do Python; o `validate_kb.py` reprova base mãe assim | AT-010 | tratar a falta da linha |
| 6 | queda, atualização da skill e o mesmo comando de novo: a linha `atos trocados` do log guarda a impressão da versão anterior; o registro fica certo | AT-014 | refazer a linha na retomada |
| 7 | regra com id igual ao começo de outro até um ponto (`T-3.1` e `T-3.1.1`): se a seção de conflitos só cita a maior, a linha da menor não é escrita, sem aviso; o `validate_kb.py` lê igual e aprova. Nenhum par assim nas 475 regras publicadas | AT-004 | mudar a leitura do id no motor e na `sdd-kb` |

---

## Formas dos dados que o motor lê

A INV-005 pede a lista escrita das formas e um teste por forma. São 86 formas, conferidas nos 2 revisores pela classe `Formas` de
`tests/test_f93_trazer_ficha.py`. Forma nova achada depois entra aqui e no teste antes do conserto.

| Dado lido | Passa | Recusada | Teste |
|---|---|---|---|
| nome da ficha do ato | letras sem acento e números, com `.`, `_` e `-`; um caractere; começo com número | acento, espaço, começo com ponto ou hífen, vazio, subpasta, `..`, barra do Windows, quebra de linha, comando, outra base, sobra depois do `.md` | `formas_do_nome_da_ficha` |
| id da regra citado na seção de conflitos | solto, em negrito, em link, no fim da frase, entre parênteses, com ponto | id maior por número, por hífen ou com prefixo; ponto como curinga; minúsculas; seção vazia. O id maior por ponto é o limite 7 | `formas_do_id_citado_nos_conflitos` |
| título da seção de conflitos | espaços, tabulação e CRLF | nível 3, título maior, título dentro de frase | `formas_da_secao_de_conflitos` |
| fim da seção de conflitos | outro título; `---`, com espaço ou CRLF | subtítulo, `---` seguido de texto | `formas_da_secao_de_conflitos` |
| lugar da seção que falta | antes das alterações; antes do que o domínio ou a base não cobre | outro título: vai para o fim | `formas_da_secao_de_conflitos` |
| impressão (SHA-256) no histórico da semente | 64 caracteres de `0` a `9` e de `a` a `f` | 63, 65, maiúsculas, fora do hexadecimal, quebra de linha, número, nulo, texto no lugar da lista | `formas_do_historico` |
| caminho do catálogo | `<base>/fontes/CATALOGO.md` | outra base, cópia `.bak`, pasta a mais, minúsculas | `formas_do_historico` |
| recusa do validador | com e sem número de linha; número que não é de linha | aviso, `FAIL` no meio da frase, saída vazia | `formas_do_que_o_validador_diz` |
| link quebrado na recusa | simples, com espaço, apóstrofo, parênteses, acento, pasta | arquivo que não existe, outra recusa, alvo sem aspas | `formas_do_que_o_validador_diz` |
| linha `- arquivos:` do log | um ou mais arquivos de `fontes/`; CRLF | sem arquivo de `fontes/`, sem a linha, linha recuada | `formas_da_entrada_do_log` |
| cabeçalho da ficha do ato | LF, CRLF, `---` no corpo, só o cabeçalho | sem cabeçalho, cabeçalho que não fecha, ficha vazia | `formas_do_corpo_da_ficha` |

A lista não repete duas leituras cobertas por cenário inteiro: a entrada que já está em "Alterado desde a última revisão" depois de uma queda
(AT-009) e o ato já citado noutro aviso, que usa a mesma expressão do id (`ato_que_alcanca_duas_regras`, AT-003).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-28 | define-agent | Initial version (fatia s3 da F93) |
| 1.1 | 2026-12-28 | define-agent | AT-014 (governança), AT-007 com a linha do catálogo, AT-012 com a exceção do conflito |
| 1.2 | 2026-12-28 | design-agent | AT-012: o texto de explicação do molde do registro também é exceção, porque o AT-013 o muda |
| 1.3 | 2026-12-28 | build | AT-007: `[auto · de rotina]` trazer só o ato é recusado quando a base deixaria de passar no validador — porque o MUST pede base aprovada depois do `trazer` · para desfazer: tirar a frase e `choques_novos` do motor |
| 1.4 | 2026-12-28 | build | Termo Ato: a orientação oficial, sem ficha, também é ato e item das novidades (AT-007) — achado da rodada 5 da revisão; o Roberto decidiu corrigir nesta fatia |
| 1.5 | 2026-12-28 | build | AT-007: a recusa vale para a base inteira, medida pelo próprio `validate_kb.py` numa cópia, e não só para a regra atingida — avaliação do 2º ciclo; o Roberto escolheu a proteção geral |
| 1.6 | 2026-12-28 | build | AT-012: o aviso da conferência entra nas exceções da regra que declara conflito — 3º ciclo da avaliação; o Roberto mandou corrigir os achados e autorizou publicar com o que sobrar de raro, sem perda de texto e fora das bases publicadas, como limite conhecido |
| 1.7 | 2026-12-28 | build | Seção "Limites conhecidos": o que sobrou da rodada 8 da revisão e do 3º e do 4º ciclos da avaliação, pela regra de parada do Roberto |
| 1.8 | 2026-12-28 | release | Seção "Formas dos dados que o motor lê" (INV-005, que entrou na main neste dia) e limite 7; o Roberto escolheu escrever a lista e os testes sem mudar o motor |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md` (sem tela: UX review pulado)
