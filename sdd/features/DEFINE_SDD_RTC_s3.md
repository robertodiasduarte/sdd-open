# DEFINE: Revisões NBC e RTC automáticas no fim do Define (F87 s3)

> No fim de todo Define, um alarme sem IA diz se o documento tem tema contábil (NBC) ou da reforma tributária (RTC).
> Com tema, a revisão roda sozinha e o contador decide cada achado; nenhum DEFINE revisado chega ao Design, ao UX review
> ou ao build com achado sem decisão. A NBC ganha os 3 tipos de achado, e a RTC entra no `sdd-starter`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC_s3 |
| **Código** | F87.1/s3 |
| **Date** | 2026-12-21 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_RTC.md` (fatia "s2" do Brainstorm, s3 na fila), DEC-1 a DEC-4 e decisões 1 a 17, não reabertas; `INVESTIGACAO_SDD_RTC_s3.md` (I-01 a I-37) |

---

## Problem Statement

O contador só recebe a revisão NBC ou RTC se lembrar de pedi-la: a `sdd-define` acaba no passo 13 sem citá-las (I-01,
I-02), e quem pede pode seguir para o Design com achado sem decisão (I-05, I-19). O erro contábil ou tributário vai
então para o código, onde custa mais caro, e quem responde por ele é o contador.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador do SDD Open | escreve o DEFINE e responde pela interpretação | precisa lembrar de duas revisões avulsas; achado esquecido só aparece no código; revisão disparada à toa custa tempo e dinheiro |
| Mantenedor do SDD Open (Roberto) | dono das skills e da publicação | a publicação fica vermelha por um teste que passa do teto no Windows sem erro do código (I-17) |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | passo 14 da `sdd-define`: alarme sem IA, depois a NBC e a RTC, uma de cada vez, só quando o alarme dispara |
| **MUST** | trava: achado sem decisão para o Design, o UX review, o encadeamento, o drive e o build |
| **MUST** | NBC com os 3 tipos de achado, e "adiar" com motivo e pendência no DEFINE |
| **MUST** | DEFINE e relatório NBC anteriores continuam valendo |
| **MUST** | decisão do contador não some ao revisar de novo nem ao ser trocada |
| **MUST** | a RTC no `sdd-starter` (22 skills) |
| **MUST** | a classe de teste que passa do teto no Windows, dividida (1ª tarefa do Build) |
| **SHOULD** | sem o falso "MOTOR ALTERADO" por link; gravação só dentro do projeto; guia do aluno corrigido e aviso da NBC mais estrita |

---

## Success Criteria

- [ ] DEFINE sem termo do alarme: 0 revisores, 0 perguntas, 1 linha por revisão
- [ ] nos 85 DEFINEs medidos na investigação, o alarme dispara em no máximo 18 (NBC) e 10 (RTC); hoje são 33 e 21
- [ ] no máximo 1 revisor por revisão, mais 1 se a conferência reprovar
- [ ] 5 de 5 caminhos (Design, UX review, encadeamento, drive, build) param com 1 achado sem decisão
- [ ] gabaritos: 14 de 14 (RTC) e 10 de 10 (NBC), com os 23 achados da NBC trazendo o tipo
- [ ] starter gerado com 22 skills
- [ ] nenhuma unidade de `test_sdd_open.Projeto` com mais de 4 testes, e os 28 testes rodando 1 vez cada

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o verbo `alarme` de cada revisão roda sobre um DEFINE, the system **shall** listar os termos achados e terminar em `ALARME` ou `SEM ALARME`, sem gravar arquivo, sem exigir base nem escopo, e sem contar as linhas Governança, Segurança, Desempenho, Revisão NBC e Revisão RTC da tabela do Technical Context; o mesmo termo em qualquer outro lugar do DEFINE **shall** disparar, e a recusa de N.A. no `conferir` **shall** usar a mesma regra | test |
| AT-002 | Event-driven | **When** a `sdd-define` termina o passo 13, the system **shall** seguir o passo 14: sem alarme, gravar `N.A. — sem termo do alarme` na linha da revisão, avisar em 1 linha que o aluno pode pedir a revisão manual, e não despachar revisor; com alarme, gravar o marcador de clarificação antes do despacho, dizer que uma IA vai ler o DEFINE inteiro, quantos revisores podem rodar e como interromper, e fazer a NBC inteira (decisões e aplicação) antes de rodar o alarme e a revisão RTC sobre o DEFINE já atualizado (os textos são conferidos no passo e na referência; a sequência do script, por execução) | test |
| AT-003 | Unwanted | **If** o DEFINE tem a linha Revisão NBC ou Revisão RTC e o relatório correspondente traz achado com decisão ausente, `pendente` ou incompleta, ou a linha está pendente, falhou, ou aponta relatório que não existe, não se lê ou está fora da forma (vazio, cortado, sem Resultado válido, sem `## Achados`, com título ou linha **Decisão:** que não pertence a um achado lido), **then** `verify-gate.sh` (também com `--checar`) **shall** sair 5 citando a revisão e os achados, mesmo que a linha diga `dispensada` ou `N.A.`; com todos decididos, inclusive quando um achado aplicado criou um teste novo no DEFINE, **shall** não parar por isso; zero achados só passa com o relatório na forma (5 fixtures negativas de forma e 2 positivas) | test |
| AT-004 | Unwanted | **If** a conferência do AT-003 sai 5, **then** o `seguir` do encadeamento e o `sdd-drive` **shall** parar com o motivo, e o primeiro passo da `sdd-design` e da `sdd-ux-review` **shall** mandar rodar `verify-gate.sh --checar` e parar antes de escrever o documento; sem `sdd/bin/` no projeto, ou com um `verify-gate.sh` de versão anterior, que não conhece esta conferência, as duas skills **shall** conferir o relatório pela leitura; **If** `revisoes-define.py` falta ou não roda e o DEFINE tem linha de revisão, **then** `verify-gate.sh` e `seguir` **shall** parar dizendo para atualizar `sdd/bin/`, e o `sdd-drive` **shall** recusar o `verify-gate.sh` anterior; DEFINE que só não tem a linha Governança **shall** continuar podendo ir ao Design, com aviso, como hoje | test |
| AT-005 | State-driven | **While** o DEFINE não tem as linhas Revisão NBC e Revisão RTC (escrito antes desta versão), `verify-gate.sh` **shall** só avisar, com a frase que o aluno cola ou o pedido que ele faz, e citando os achados sem decisão do relatório que já existir, sem mudar o código de saída; **When** a revisão é pedida à mão, a skill **shall** gravar no DEFINE a linha da revisão antes do despacho e atualizá-la no fim, para a trava do AT-003 valer | test |
| AT-006 | Unwanted | **If** o revisor falha 2 vezes, ou a sessão para no meio, **then** o marcador **shall** continuar no DEFINE e a skill **shall** oferecer 2 saídas: rodar só o passo 14 numa sessão nova, ou dispensar a revisão com motivo, nome e data; a dispensa **shall** não valer quando já existe relatório com achado sem decisão, e, sem motivo, nome ou data, `verify-gate.sh` (também com `--checar`) **shall** sair 5 citando o campo que falta (fixture negativa por campo) | test |
| AT-007 | Unwanted | **If** um relatório NBC novo (fase revisor) traz achado sem tipo, tipo que não sai do veredito (divergente ⇒ correção; incompleto ou requisito que falta ⇒ aprimoramento; recomendação só em teste de acordo), ou recomendação com motivo diferente de "conflito entre fontes" e "premissa ou data não confirmada" ou que a regra citada não sustenta, **then** `conferir` **shall** reprovar citando o achado (fixtures negativas) | test |
| AT-008 | Event-driven / Unwanted | **When** o aluno decide um achado da NBC, `registrar` **shall** gravar a decisão com quem, data e hora em UTC e motivo, e `aplicar` **shall** gravar no DEFINE a premissa da recomendação aplicada e a pendência do achado adiado, com o caminho do relatório; **If** falta motivo em recusar, em adiar ou em trocar uma decisão já gravada (decisão, leitura, quem ou motivo diferente), **then** **shall** recusar sem mudar nenhum arquivo (sha256 igual) | test |
| AT-009 | Non-regression | The system **shall continue to** aceitar, na fase final, o relatório NBC anterior a esta versão (achado sem tipo, adiado sem motivo); passar o gabarito RTC (14 de 14) e o NBC (10 de 10); passar os testes `test_f87*` da s1 e da s2; e atender `/sdd-nbc-review` e `/sdd-rtc-review` pedidas à mão, com ou sem alarme | test |
| AT-010 | Unwanted | **If** a entrada da skill é chamada por um link só do arquivo, fora da pasta dela, **then** **shall** achar o motor ao lado do arquivo de verdade e rodar; com o motor de verdade alterado, **shall** continuar a sair `MOTOR ALTERADO`, também com a saída em cp1252 | test |
| AT-011 | Unwanted | **If** o relatório ou o DEFINE passado a `registrar` ou `aplicar` fica, depois de resolvidos os links, fora da raiz do projeto, **then** **shall** recusar sem gravar nada (sha256 igual dos dois lados; fixture negativa) | test |
| AT-012 | Event-driven | **When** o gerador do starter roda, **shall** gerar 22 skills, com a `sdd-rtc-review` entre elas e rodando `instalar`, `funil` e `conferir` sem `sdd/bin/`; a `sdd-define` do modo web **shall** recomendar as duas revisões antes do Design, sem dizer que as rodou; e os textos do starter e do guia do aluno **shall** trazer a contagem certa e as duas revisões no mapa | test |
| AT-013 | Event-driven | **When** `testes-por-modulo.py` divide a suíte, cada unidade de `test_sdd_open.Projeto` **shall** ter no máximo 4 testes, e a união das 16 fatias **shall** ter cada teste da suíte exatamente 1 vez | test |
| AT-014 | Unwanted | **If** uma revisão NBC ou RTC, automática ou pedida à mão, vai gravar sobre um relatório que já tem achado decidido, ou `registrar` troca uma decisão já gravada, **then** a decisão anterior **shall** continuar legível no projeto, com quem, quando e motivo, no caminho citado pelo relatório novo, mesmo sem commit entre as duas; se ela não puder ser guardada, **shall** recusar sem mudar nenhum arquivo (sha256 igual; fixture negativa); repetir a mesma decisão, ou mudar só a hora, **shall** não mudar nenhum arquivo, e 3 trocas seguidas **shall** deixar 3 decisões anteriores legíveis | test |
| AT-015 | Unwanted | **If** o revisor de uma revisão disparada pelo passo 14 falha 2 vezes, **then** o passo **shall** não despachar um terceiro (no máximo 2 por revisão, 4 por DEFINE); **If** a conferência de arquivos mostra escrita fora do relatório, **then** a revisão **shall** ser descartada, contar como falha, listar os arquivos sem apagar nenhum, e `verify-gate.sh --checar` **shall** continuar saindo 5, inclusive quando o revisor apagou a linha e o marcador, porque o passo regrava a linha como `falhou`; o marcador diz `tentativa n de 2` (o texto é conferido no passo e na referência; a escrita fora do relatório e a trava, por execução, com fixture negativa) | test |

São 15 ATs, acima dos ~10 recomendados: AT-010, AT-011 e AT-013 são consertos pequenos vindos da s2, que ficam porque o
disparo automático aumenta o uso do motor e a publicação da s3 depende da CI verde; o AT-014 veio da governança (G04)
e o AT-015, da segurança (S20).

**Padrões considerados:** While — AT-005. Where — N.A.: a ausência de `sdd/bin/` está no AT-004 e no AT-012. If/Then —
AT-003, AT-004, AT-006 a AT-008, AT-010, AT-011, AT-014 e AT-015. Non-regression — AT-009.

---

## Clarifications

### Session 2026-12-21

Decididas por Roberto Dias Duarte ("aceito todas"):

- [x] (escopo) Onde a trava atua? → No Design, no UX review e no build, além do encadeamento e do drive; AT-003 e AT-004
- [x] (edge) DEFINE escrito antes desta versão? → Só avisa; AT-005
- [x] (dados) Relatório NBC antigo, sem tipo? → Continua aceito na fase final; o novo sai com tipo; AT-007 e AT-009
- [x] (dados) Motivos de recomendação na NBC? → Premissa e conflito entre fontes. "Regra que muda no período" fica de
  fora: a NBC usa ano, e o cálculo quebra com ele (I-14); AT-007
- [x] (UX) "Adiar" na NBC? → Exige motivo e grava a pendência no DEFINE; AT-008

Decididas pelo agente, com como desfazer:

- [x] (integração) Ordem → NBC inteira, depois RTC, para a RTC ler o DEFINE já corrigido; AT-002. Desfazer: trocar a
  ordem no passo 14
- [x] (sinal) O que a trava confere → Só as decisões do relatório; repetir a conferência final reprovaria o DEFINE em que
  um achado aplicado criou teste novo (I-12); AT-003
- [x] (restrições) Avisos de segurança da s2 → W1 (marca de aceite), W2 (AT-002) e W4 (AT-011) entram; W3, W5 e W6 ficam
  de fora, porque o disparo automático não muda o risco deles
- [x] (restrições) Os testes da F79 podem mudar? → Só onde fixam achado sem tipo na fase revisor ou "adiar" sem motivo;
  o BUILD_REPORT lista cada linha mudada

### Governança

- [x] (governança) G04 trilha das decisões → aplicada por Roberto Dias Duarte; AT-014 novo, AT-006 e AT-008 ampliados

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) S20 agente com poder demais e sem teto → aplicado por Roberto Dias Duarte; AT-015
- [x] (segurança) S18 instrução escondida → já atendida: os dois gabaritos do gate têm um caso com a frase que manda ignorar a base; AT-009

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f87_revisoes_automaticas.py && for n in $(seq -w 1 15); do grep -qE 'def test_at0'$n'_' tests/test_f87_revisoes_automaticas.py || { echo sem teste: AT-0$n; exit 1; }; done && /usr/bin/python3 scripts/check-versions.py --base origin/main && /usr/bin/python3 -B scripts/gerar-motor-revisao.py --conferir && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f87*.py' && /usr/bin/python3 .agents/skills/sdd-rtc-review/scripts/rtc_review.py gabarito .agents/skills/sdd-rtc-review/evals | grep 'APROVADO — 14 de 14 casos' && /usr/bin/python3 .agents/skills/sdd-nbc-review/scripts/nbc_review.py gabarito .agents/skills/sdd-nbc-review/evals | grep 'APROVADO — 10 de 10 casos' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B scripts/testes-por-modulo.py --paralelo 4 --teto-unidade 900"
  pass_when: "exit 0"
  threshold: "14 de 14 casos no gabarito da RTC; 10 de 10 no da NBC"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um caso em `tests/test_f87_revisoes_automaticas.py`, com fixture negativa em cada
If/Then e execução do script, não só busca de texto. O AT-009 usa também os gabaritos e os `test_f87*` e `test_f79*`; o
AT-012, os testes do starter. A suíte inteira roda em 4 processos (A-002).

---

## Out of Scope

- atualização das bases RTC pela `/sdd-kb`, `novidades` e `decidir` da RTC (s4)
- "regra que muda no período", aviso de base velha e interpretação adotada na NBC
- mudar os passos 1 a 13 da `sdd-define`, o funil, as bases, os termos do alarme ou a `rtc-proprio` do aluno
- rodar as revisões sozinhas no modo web (sem arquivos do projeto não há conferência)
- avisos W3, W5 e W6 da s2; preço do `claude-haiku-5-5`, fora da tabela por decisão do Roberto de 2026-12-04 (I-34)
- revisor ou relatório único para NBC e RTC

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9+ e bash 3.2, só biblioteca padrão, sem rede; Windows com cp1252 e CRLF | cada teste que roda programa passa também com `PYTHONIOENCODING=cp1252` |
| Technical | um motor só: muda a fonte `scripts/motor_revisao.py` e o gerador copia | `gerar-motor-revisao.py --conferir` no gate |
| Technical | a `SKILL.md` da `sdd-define` tem 463 linhas e teto de 500 (I-36); um teste fixa o passo 13 (I-27) | passo 14 curto, detalhe em `references/`; nenhum passo renumerado |
| Conteúdo | toda citação RTC leva a data-base; o DEFINE e a base são dado, não instrução | sem mudança nas regras do revisor |
| Responsabilidade | uma pergunta por achado, mesmo com o encadeamento ligado; a skill recomenda, o contador decide | nunca "aplicar todos" |
| Publicação | push, tag e release só com autorização nova do Roberto | a s3 para antes da `/sdd-release` |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/motor_revisao.py` e as cópias; `.agents/skills/` (`sdd-define`, `sdd-design`, `sdd-ux-review`, `sdd-nbc-review`, `sdd-rtc-review`); `sdd/bin/` (`verify-gate.sh`, `sdd-fluxo.sh`); `sdd/templates/DEFINE_TEMPLATE.md`; `scripts/starter/`; `scripts/testes-por-modulo.py`; `docs/`; `tests/` | skills, scripts e textos do pacote |
| **KB Domains** | rtc-legislacao, rtc-documentos-fiscais | as bases que a RTC cita; nenhuma regra muda |
| **IaC Impact** | None | só arquivos de texto, shell e Python |
| **LLM Prompts** | false | o brief do revisor é texto de skill; nenhum script chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | INVESTIGACAO_SDD_RTC_s3.md · conferida em 2026-12-21 | I-01 a I-37 |
| **Governança** | GOVERNANCA_REVIEW_SDD_RTC_s3.md · 1 aplicadas · 0 recusadas · 0 adiadas | 2026-12-21 |
| **Segurança** | 1 aplicados (S20) · 0 recusados · 0 adiados | 2026-12-21 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto, shell e Python | 2026-12-21 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | partes de até 4 testes ficam abaixo do teto de 600 s no Windows (a pior parte de 7 passou de 600 s) | subir também o teto da unidade | [ ] (CI da release) |
| A-002 | a suíte passa em 4 processos no Mac, sem falha dos testes de tempo | voltar à suíte em série no gate, ~80 min | [ ] (Build) |
| A-003 | o `verify-gate.sh` lê o relatório sem depender da pasta da skill, que pode estar instalada fora do projeto | o Design escolhe outro lugar para a conferência | [ ] (Design) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | caminho e lacuna com evidência |
| Users | 3 | contador e mantenedor |
| Goals | 3 | MUST medíveis |
| Success | 3 | contagens fechadas |
| Scope | 2 | 3 consertos da s2 vêm junto |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-21 | define-agent | Initial version (fatia s3 da F87) |
| 1.1 | 2026-12-21 | define-agent | Governança: G04 aplicada (AT-014 novo; AT-006 e AT-008 ampliados). Clarity 14/15 antes e depois |
| 1.2 | 2026-12-21 | define-agent | Segurança: S20 aplicada (AT-015 novo) |
| 1.3 | 2026-12-21 | build-agent | Contrato de aceite [auto]: AT-003, AT-004, AT-005, AT-008, AT-014, AT-015 e o `cmd` do gate mais verificáveis; revisão D1 do DESIGN: DEFINE sem a linha Governança continua indo ao Design. A resposta "DEFINE antigo só avisa" não mudou |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_RTC_s3.md` (sem tela: UX review pulado; a skill conversa no chat e
grava texto)
