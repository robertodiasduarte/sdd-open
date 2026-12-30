# DEFINE: Revisão IRPF automática no fim do Define (F103 s3)

> No fim de todo Define, depois das revisões NBC e RTC, um alarme sem IA diz se o documento trata do imposto de renda da
> pessoa física. Com tema, a revisão IRPF roda sozinha e o contador decide cada achado; nenhum DEFINE com achado de IRPF
> sem decisão chega ao Design, ao UX review ou ao build.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF_s3 |
| **Código** | F103.1/s3 |
| **Date** | 2026-12-30 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_IRPF.md`, fatia s3; DEC-1 a DEC-11 da F103, não reabertas; molde: `DEFINE_SDD_RTC_s3.md` (F87 s3) |

---

## Problem Statement

O contador só recebe a revisão IRPF se lembrar de pedi-la, e a trava antes do Design não a conhece: um DEFINE com a linha
`Revisão IRPF` e dois achados sem decisão sai hoje como `REVISÕES FECHADAS`. O erro de retenção ou de tabela vai então
para o código, e quem responde por ele é o contador.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador do SDD Open | escreve o DEFINE e responde pela interpretação | precisa lembrar da revisão; achado esquecido só aparece no código; revisor chamado à toa custa tempo e dinheiro |
| Mantenedor do SDD Open (Roberto) | dono das skills e da publicação | três revisões com regras de disparo diferentes seriam três lugares para corrigir |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | passo 14 da `sdd-define`: NBC, depois RTC, depois IRPF, uma de cada vez, cada uma só quando o alarme dela dispara |
| **MUST** | trava: achado de IRPF sem decisão para o Design, o UX review, o encadeamento, o drive e o build |
| **MUST** | no passo 14, CPF no DEFINE perguntado uma vez, antes do primeiro revisor de qualquer das três revisões, com registro completo de quem o mantém (estende a DEC-9) |
| **MUST** | a linha de uma revisão não dispara o alarme de outra |
| **MUST** | o limite de 2 revisores por revisão escrito sem ambiguidade nas três skills, e a RTC com as três recusas que hoje só a IRPF faz |
| **MUST** | NBC e RTC sem mudança de comportamento fora das duas linhas acima e do texto de fronteira |
| **MUST** | a `sdd-irpf-review` no `sdd-starter` (23 skills) |
| **SHOULD** | a fronteira entre as três revisões escrita nas três skills (DEC-4) |

---

## Success Criteria

- [ ] DEFINE sem termo do alarme: 0 revisores, 0 perguntas, 1 linha por revisão
- [ ] nos 101 DEFINEs do repositório em 2026-12-30, o alarme dispara em no máximo 5 (IRPF), 23 (NBC) e 16 (RTC), os números de hoje
- [ ] no máximo 2 revisores de IA por revisão e 6 por DEFINE
- [ ] 5 de 5 caminhos (Design, UX review, encadeamento, drive, build) param com 1 achado de IRPF sem decisão
- [ ] gabaritos: 10 de 10 (IRPF), 14 de 14 (RTC) e 10 de 10 (NBC)
- [ ] starter gerado com 23 skills

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a `sdd-define` chega ao passo 14, the system **shall** fazer a NBC inteira, depois a RTC inteira, depois rodar o alarme da IRPF sobre o DEFINE já atualizado pelas duas; sem alarme, **shall** gravar `N.A. — sem termo do alarme` na linha `Revisão IRPF`, avisar em 1 linha que a revisão pode ser pedida à mão e não despachar revisor; com alarme, **shall** gravar a linha `pendente — tentativa 1 de 2` e o marcador da revisão IRPF antes do despacho, e avisar que uma IA vai ler o DEFINE inteiro, quantos revisores podem rodar e como interromper (textos conferidos no passo e na referência; a sequência dos programas, por execução) | test |
| AT-002 | Unwanted | **If** o DEFINE tem CPF válido que ninguém decidiu manter e o alarme de qualquer das três revisões disparou, **then** nenhum revisor do passo 14 **shall** ser despachado: a pergunta de trocar ou manter o número **shall** vir uma vez, antes do aviso do primeiro despacho, e `verify-gate.sh --checar` **shall** sair 5 até a revisão terminar ou ser dispensada; na IRPF, a foto de antes **shall** recusar também; o CPF inteiro **shall** não aparecer na linha, no marcador nem na mensagem (fixture negativa com CPF fictício, uma por revisão) | test |
| AT-003 | Unwanted | **If** o DEFINE tem a linha `Revisão IRPF` e `IRPF_REVIEW_<F>.md` traz achado com decisão ausente, `pendente` ou incompleta, ou a linha está pendente, falhou, ou aponta relatório que não existe, não é o deste DEFINE ou está fora da forma, **then** `revisoes-define.py`, `verify-gate.sh` (também com `--checar`), o `seguir` do encadeamento e o `sdd-drive` **shall** parar citando a revisão IRPF e os achados, mesmo que a linha diga `N.A.` ou `dispensada`; com todos decididos, **shall** não parar por isso (fixture negativa por motivo; 1 positiva por caminho) | test |
| AT-004 | State-driven | **While** o DEFINE não tem a linha `Revisão IRPF` (escrito antes desta versão), com ou sem as linhas NBC e RTC, a trava **shall** só avisar, com o pedido que o aluno pode fazer e citando os achados sem decisão do relatório IRPF que já existir, sem mudar o código de saída | test |
| AT-005 | Unwanted | **If** o DEFINE tem a linha `Revisão IRPF` e o `revisoes-define.py` do projeto é de versão anterior, que não a conhece, **then** o primeiro passo da `sdd-design` e da `sdd-ux-review` **shall** conferir a linha e o relatório pela leitura, o `sdd-drive` **shall** recusar dizendo para atualizar `sdd/bin/`, e o passo 14 **shall** avisar o aluno para atualizar; **If** o script falta ou não roda, **then** `verify-gate.sh` e `seguir` **shall** parar, também quando a `Revisão IRPF` é a única linha de revisão (fixture negativa com o script da v2.77.0) | test |
| AT-006 | Unwanted | **If** termos do alarme aparecem só nas linhas Governança, Segurança, Desempenho, Revisão NBC, Revisão RTC ou Revisão IRPF da tabela do Technical Context, **then** o alarme de nenhuma das três revisões **shall** disparar; o mesmo termo em qualquer outro lugar **shall** disparar a revisão a que ele pertence (fixture negativa: hoje a linha `Revisão IRPF` dispara a NBC e a RTC) | test |
| AT-007 | Unwanted | **If** o revisor da IRPF falha 2 vezes, escreve fora do relatório ou o alarme não responde, **then** o passo **shall** não despachar outro (no máximo 2 por revisão, 6 por DEFINE), regravar a linha como `falhou — <motivo>` e o marcador, não desfazer a NBC nem a RTC já fechadas e oferecer as 2 saídas (só o passo 14 numa sessão nova, ou dispensa com motivo, nome e data); dispensa sem um dos três, ou com relatório que tem achado sem decisão, **shall** manter a saída 5 (fixture negativa por campo) | test |
| AT-008 | Non-regression | The system **shall continue to** dar as mesmas telas nas revisões NBC e RTC (as 62 comparações da s2, fora a versão e as recusas do AT-011), passar os três gabaritos e atender as três revisões pedidas à mão, com ou sem alarme; os testes `test_f87*` **shall** mudar só onde fixam duas revisões ou 22 skills, e o BUILD_REPORT **shall** listar cada linha mudada | test |
| AT-009 | Event-driven | **When** o gerador do starter roda, **shall** gerar 23 skills, com a `sdd-irpf-review` rodando `instalar`, `funil` e `conferir` sem `sdd/bin/`; a `sdd-define` do modo web **shall** recomendar as três revisões antes do Design, sem dizer que as rodou; e os textos do starter, do guia do aluno e do contrato do gate **shall** trazer a contagem certa e as três revisões | test |
| AT-010 | Ubiquitous | The system **shall** dizer, nas três skills de revisão, qual revisão cobre o quê (regra contábil: NBC; tributo sobre o consumo e documento fiscal: RTC; imposto de renda da pessoa física e a retenção de quem paga a ela: IRPF), e nenhum texto do pacote **shall** dizer que a revisão IRPF só roda pedida à mão | test |
| AT-011 | Unwanted | **If** um relatório da RTC com resultado `N.A.` ou fora da jurisdição traz achado, dois achados têm o mesmo id, quem decide é só um traço (`—`), ou um destino de gravação sai do projeto por link, **then** o programa da RTC **shall** recusar com o motivo e não gravar nada, como a IRPF já faz; **If** o relatório não saiu ou foi reprovado, **then** o procedimento das três skills **shall** permitir uma repetição só, somando os dois casos; e a linha de Status da RTC **shall** mostrar as 10 etapas em todos os textos (fixture negativa por recusa; os 14 casos da RTC continuam aprovados) | test |
| AT-012 | Unwanted | **If** o DEFINE tem CPF válido mantido e o registro da decisão não existe, não cobre todos os números ou está sem quem, quando (UTC) ou motivo, ou a conferência de CPF não responde, **then** o passo 14 **shall** não despachar revisor de nenhuma das três revisões, dizer o que falta e não gravar registro incompleto; com o registro completo, **shall** guardá-lo fora dos relatórios, só com os 2 dígitos finais do número, e não perguntar de novo pelos mesmos números nas revisões seguintes; o registro **shall** funcionar em projeto sem a base `irpf-legislacao` instalada (fixture negativa por campo, uma com um segundo CPF acrescentado depois e uma sem a base) | test |

**Padrões considerados:** While — AT-004. Where — N.A.: a falta de `sdd/bin/` está no AT-005 e no AT-009. If/Then —
AT-002, AT-003, AT-005 a AT-007, AT-011, AT-012. Non-regression — AT-008.

---

## Clarifications

### Session 2026-12-30

Decididas pelo agente, com como desfazer:

- [x] (integração) Ordem → NBC, RTC, IRPF: cada alarme lê o DEFINE já corrigido pela anterior; AT-001. Desfazer: trocar a
  ordem no passo 14
- [x] (edge) DEFINE antigo, sem a linha → só avisa, como o Roberto decidiu na F87 s3; AT-004
- [x] (edge) CPF no fluxo automático → a DEC-9 vale e, pela governança (abaixo), passa a cobrir as três revisões; AT-002 e AT-012
- [x] (dados) Trava de versão anterior → é o caso de quem atualizou as skills e não o `sdd/bin/`; hoje ela deixa passar
  em silêncio; AT-005
- [x] (escopo) Starter → já estava na fatia s3 do Brainstorm; AT-009

Decidida pelo Roberto:

- [x] (escopo) As correções anotadas na `sdd-rtc-review` → entram nesta fatia: os dois textos e as três recusas; AT-011

Consequência conferida no texto:

- [x] (escopo) A `sdd-nbc-review` tem a mesma ambiguidade no limite de revisores (repete no passo 6 e de novo no 7) → só
  esse texto muda nela, pelo critério de no máximo 2 por revisão; AT-011

### Governança 2026-12-30

- [x] (governança) G05, registro de quem manteve o CPF → aplicada pelo Roberto, com a pergunta antes da primeira revisão que
  for rodar, e não só antes da IRPF; AT-012 novo e AT-002 reescrito
- [x] (governança) limite conhecido: a IA que escreve o DEFINE e o revisor de governança (passo 11) leem o texto antes da
  pergunta; a NBC e a RTC pedidas à mão continuam sem ela
- [x] (governança) achado ao aplicar: hoje `manter-cpf` sai `BASE NÃO INSTALADA` sem a base do IRPF, o que travaria um projeto
  que só dispara a NBC ou a RTC; o Design resolve; AT-012

### Segurança

- [x] (segurança) gatilhos: ia, dado-de-terceiros
- [x] (segurança) já atendidos: S18, instrução escondida no DEFINE (AT-008, casos de injeção dos gabaritos); S20 e S07, agente
  com poder ou uso sem teto (AT-007); S17, linha forjada no registro (AT-011 e AT-012)
- [x] (segurança) os outros itens com esses gatilhos não valem: sem banco, login, senha, arquivo com link nem página

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto, shell e Python

### Revisões NBC e RTC

- [x] (NBC) sem termo do alarme
- [x] (RTC) dispensada pelo Roberto: a spec não cria nem aplica regra da reforma tributária

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10 11 12; do grep -q 'def test_at0'$n'_' tests/test_f103_revisao_automatica.py || { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- .agents/skills/sdd-nbc-review/semente .agents/skills/sdd-rtc-review/semente .agents/skills/sdd-irpf-review/semente sdd/kb && python3 scripts/gerar-motor-revisao.py --conferir && for t in nbc:10 rtc:14 irpf:10; do s=${t%%:*}; q=${t##*:}; python3 -B .agents/skills/sdd-$s-review/scripts/${s}_review.py gabarito .agents/skills/sdd-$s-review/evals | grep -q 'APROVADO — '$q' de '$q' casos' || { echo gabarito: $s; exit 1; }; done && python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && python3 -B scripts/testes-por-modulo.py --paralelo 6 --so test_f103_revisao_automatica,test_f103_irpf_review,test_f79_nbc_review,test_f79_nbc_s2,test_f87_rtc_review,test_f87_rtc_s4,test_f87_motor_comum,test_f87_revisoes_automaticas,test_f27_textos,test_gerar_starter,test_f26_marca_starter,test_docs,test_drive,test_check_versions"
  pass_when: "exit 0"
  threshold: "10 de 10 (IRPF), 14 de 14 (RTC) e 10 de 10 (NBC)"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_at0<nn>_…` em `tests/test_f103_revisao_automatica.py`, com fixture
negativa em cada If/Then e execução do programa, não só busca de texto. O AT-008 usa também os gabaritos e os testes da
F79 e da F87. O gate reprova se a base ou a semente mudar: por isso as 4 conferências da base não entram nele. A suíte
inteira roda à parte, antes da publicação e no CI.

---

## Out of Scope

- mudar regra da base `irpf-legislacao`, a semente, o funil ou os termos do alarme
- a declaração do exercício 2027 (s4)
- rodar as revisões sozinhas no modo web (sem os arquivos do projeto não há conferência)
- revisor ou relatório único para as três revisões
- mudar os passos 1 a 13 da `sdd-define`
- perguntar sobre CPF na NBC e na RTC pedidas à mão, ou antes do revisor de governança
- levar as três recusas do AT-011 à `sdd-nbc-review`, e outra mudança no método da NBC ou da RTC

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9+ e bash 3.2, só biblioteca padrão, sem rede; Windows com cp1252 e CRLF | os testes que rodam programa passam também com `PYTHONIOENCODING=cp1252` |
| Technical | um motor só: muda a fonte `scripts/motor_revisao.py` e o gerador copia | `gerar-motor-revisao.py --conferir` no gate |
| Technical | a `SKILL.md` da `sdd-define` tem 487 linhas e teto de 500 | o detalhe da IRPF vai em `references/revisoes-automaticas.md` |
| Responsabilidade | uma pergunta por achado; a skill recomenda, o contador decide | nunca "aplicar todos" |
| Privacidade | exemplos sempre fictícios; o CPF inteiro nunca é gravado fora do DEFINE | AT-002 |
| Publicação | push, tag e release só com autorização nova do Roberto | a s3 para antes da `/sdd-release` |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/` (`revisoes-define.py`, `verify-gate.sh`, `sdd-fluxo.sh`, `sdd-drive.sh`); `.agents/skills/` (`sdd-define`, `sdd-design`, `sdd-ux-review` e as três revisões); `sdd/templates/DEFINE_TEMPLATE.md`; `scripts/starter/`; `docs/`; `AGENTS.md.tmpl`; `tests/` | os lugares que hoje citam só NBC e RTC |
| **KB Domains** | irpf-legislacao | nenhuma regra muda |
| **IaC Impact** | None | só texto, shell e Python |
| **LLM Prompts** | false | o brief do revisor já existe e não muda; nenhum programa chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | recomendação do `contexto-lint.sh --sugerir` |
| **Investigação** | pulada — o caminho já foi investigado em `INVESTIGACAO_SDD_RTC_s3.md`; os pontos que mudam foram relidos e os 2 furos, reproduzidos em 2026-12-30 | trava que ignora a IRPF e linha que dispara a NBC e a RTC |
| **Governança** | GOVERNANCA_REVIEW_SDD_IRPF_s3.md · 1 aplicadas · 0 recusadas · 0 adiadas | 2026-12-30 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S07, S17, S18 e S20 já atendidos pelos ATs) | 2026-12-30 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto, shell e Python | 2026-12-30 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-30 |
| **Revisão RTC** | dispensada — a spec não cria nem aplica regra da reforma tributária | Roberto Dias Duarte, 2026-12-30 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | acrescentar `Revisão IRPF` à lista de linhas ignoradas da NBC e da RTC não muda nenhuma outra tela | o Design separa a mudança | [ ] (Build, pelas 62 comparações) |
| A-002 | o passo 14 com três revisões cabe na `SKILL.md` da `sdd-define` sem passar de 500 linhas | mais texto vai para a referência | [ ] (Design) |
| A-003 | as três recusas não reprovam relatório da RTC que hoje é válido | a recusa que atrapalhar fica fora | [x] em parte: numa cópia com elas ligadas, 14 de 14 casos em 2026-12-30; os testes da F87 rodam no Build |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | os 2 furos reproduzidos |
| Users | 3 | contador e mantenedor |
| Goals | 3 | MUST medíveis |
| Success | 3 | contagens fechadas |
| Scope | 3 | correções da RTC decididas; o que fica fora está listado |
| **Total** | **15/15** | |

---

## Open Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-30 | define-agent | Initial version (fatia s3 da F103) |
| 1.1 | 2026-12-30 | define-agent | Correções da RTC dentro da fatia, decisão do Roberto: AT-011 |
| 1.2 | 2026-12-30 | define-agent | Governança: G05 aplicada (AT-012 novo, AT-002 reescrito); Clarity 15 antes e depois; segurança e desempenho registrados |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_IRPF_s3.md`. O UX review foi pulado: não há tela, só textos de conversa e
programas de terminal.
