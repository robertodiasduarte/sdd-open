# DEFINE: Revisor `sdd-rtc-review` avulso, sobre o motor comum (F87 s2)

> O contador roda `/sdd-rtc-review` sobre o DEFINE e recebe, antes do Design, uma revisão dos requisitos contra a
> reforma tributária do consumo (CBS, IBS, IS e documentos fiscais) do período, do regime e dos documentos do
> sistema, com achados em 3 tipos que ele decide um a um. O que as revisões NBC e RTC têm de igual passa a morar num
> motor comum, copiado para dentro de cada skill.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC_s2 |
| **Código** | F87.1/s2 |
| **Date** | 2026-12-20 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_RTC.md` — fatia "s1b" do Brainstorm, s2 na fila (`roadmap.sh fatias F87`); decisões 1 a 17 e DEC-1 a DEC-4, não reabertas |

---

## Problem Statement

O contador que especifica um sistema no SDD Open não tem como conferir, antes do Design, se os requisitos do DEFINE
seguem a reforma tributária do consumo vigente no período do sistema, para o regime e os documentos fiscais dele, com
citação que ele possa abrir, com a data-base de cada regra (a base muda quase todo mês) e com a escolha explícita
quando as fontes divergem. A s1 pôs as duas bases RTC no Open (96 regras, `alcance.json`), mas nenhuma skill as usa;
e a única revisão do mesmo tipo, a `sdd-nbc-review`, tem o motor dentro do próprio programa: uma segunda skill
copiaria ~1.000 linhas.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador do SDD Open | escreve o DEFINE e responde pela interpretação | a regra muda quase todo mês, as fontes divergem (11 regras com `conflito_com`) e o erro descoberto no código custa caro; regra de outro regime ou documento citada é erro que ele assina |
| Mantenedor do SDD Open (Roberto) | dono das skills e da base mãe | duas revisões com o mesmo motor duplicado são dois lugares para corrigir; precisa provar a skill com casos conferidos por ele como contador |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | motor comum num arquivo-fonte único, copiado por um gerador para dentro das skills NBC e RTC, com teste que reprova divergência |
| **MUST** | a `sdd-nbc-review` usa o motor sem mudar de comportamento (`test_f79*` sem mudança) e cada skill continua funcionando sozinha na própria pasta |
| **MUST** | `/sdd-rtc-review` completa: instalar sem sobrescrever, escopo, funil por vigência e alcance, revisor fresco, conferência por programa, decisão achado a achado |
| **MUST** | 3 tipos de achado derivados dos 4 vereditos; recomendação só pelos 3 motivos fechados; conflito entre fontes sempre com as duas leituras |
| **MUST** | `sdd/kb/rtc-proprio` do aluno: sempre no funil, interpretação adotada com validade, nunca na semente |
| **MUST** | gabarito dos 14 casos passando, com os 3 positivos conferidos pelo Roberto antes do Build |
| **SHOULD** | aviso de base com mais de 60 dias; transição agrupada (uma recomendação por AT) |
| **COULD** | — |

---

## Success Criteria

- [ ] 1 arquivo-fonte do motor; 2 cópias (NBC e RTC) idênticas byte a byte; o teste de divergência reprova 1 de 1 cópia alterada
- [ ] `test_f79*` (s1 e s2 da F79) passando com 0 linhas mudadas nos arquivos de teste
- [ ] 2 skills rodando `instalar`, `funil` e `conferir` copiadas sozinhas para um projeto sem `sdd/bin/`
- [ ] 1ª instalação: 2 bases, 96 regras, 2 `alcance.json`; 2ª instalação: 0 arquivos de `sdd/kb/` com sha256 diferente
- [ ] semente RTC igual à base mãe do Open (0 divergências) e com 0 arquivos da `rtc-proprio`
- [ ] gabarito: 14 de 14 casos passam; `real-creditos-cbs` sai REVISADO com ≥1 achado; os 7 casos sem termo do alarme, 0 achados
- [ ] 7 fixtures negativas do `conferir` (tipo × veredito, motivo de recomendação, duas leituras, base velha, alarme, decisão sem motivo, citação fora do funil) reprovadas, 1 a 1

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** a cópia do motor comum dentro de `.agents/skills/sdd-nbc-review/` ou de `.agents/skills/sdd-rtc-review/` difere, em qualquer byte, do arquivo-fonte único do motor (inclusive quando o gerador não foi rodado depois de uma mudança na fonte), **then** o teste de divergência **shall** reprovar citando a skill; o gerador **shall** reescrever só as cópias, e rodá-lo duas vezes seguidas **shall** deixar o sha256 de cada cópia igual (fixture negativa) | test |
| AT-002 | Non-regression / Where | The system **shall continue to** passar os testes `test_f79*` (s1 e s2 da F79) sem mudança nos arquivos de teste, com a `sdd-nbc-review` usando a cópia do motor; **Where** uma das duas skills é copiada sozinha para um projeto sem `sdd/bin/` (como faz o gerador do `sdd-starter`), `instalar`, `funil`, `conferir` e `fronteira` **shall** rodar sem ler nada fora da pasta da skill e do projeto | test |
| AT-003 | Event-driven / Unwanted | **When** `instalar` roda num projeto sem `sdd/kb/rtc-legislacao` nem `sdd/kb/rtc-documentos-fiscais`, the system **shall** copiar da semente as 2 bases (96 regras, com `alcance.json`), registrá-las em `sdd/kb/_index.yaml` e não criar `sdd/kb/rtc-proprio`; **If** qualquer uma das duas já existe, **then** `instalar` **shall** não criar, alterar nem apagar nenhum arquivo de `sdd/kb/` (sha256 igual antes e depois). A semente **shall** ser igual à que o gerador produz das bases do Open e **shall** não conter nada da `rtc-proprio`: com uma regra e uma `interpretacoes.md` plantadas em `sdd/kb/rtc-proprio` da raiz, `semente` **shall** gerar o mesmo arquivo, byte a byte, sem o id nem o texto plantados; **When** o projeto já tem só a `rtc-proprio`, `instalar` **shall** instalar as 2 bases sem mudar o sha256 de nenhum arquivo dela (teste reprova divergência; contrato de aceite P2) | test |
| AT-004 | State-driven | **While** `sdd/RTC_ESCOPO.md` falta, ou não traz o início do período, ao menos 1 regime de {regular, simples, simples-por-fora, mei} e ao menos 1 documento de {nfe, nfce, nfse, cte, bpe, nenhum}, ou traz o fim do período antes do início ou valor fora dessas listas, `funil` e `conferir` **shall** sair com o código de escopo ausente sem listar regra; regime e documentos aceitam mais de um valor e o fim do período pode ficar aberto | test |
| AT-005 | Event-driven | **When** `funil` roda, the system **shall** listar cada regra de `rtc-legislacao` e `rtc-documentos-fiscais` cuja vigência cruza o período do escopo e cuja família, no `alcance.json`, tem regime e documento que cruzam os do escopo (ou `todos`); a regra cuja família não está no `alcance.json` e toda regra de `sdd/kb/rtc-proprio` cuja vigência cruza o período **shall** entrar no funil com a marca do motivo (sem alcance · regra sua), nunca descartadas em silêncio | test |
| AT-006 | Unwanted | **If** o relatório traz um achado cujo tipo não sai do veredito (divergente ⇒ correção; incompleto ou requisito que falta ⇒ aprimoramento; recomendação só em AT de acordo), uma recomendação sem um dos 3 motivos fechados ou com motivo que a regra citada não sustenta (conflito entre fontes sem `conflito_com`; premissa ou data não confirmada sem `status: premissa`; regra que muda dentro do período sem início ou fim de vigência dentro dele), mais de uma recomendação de transição no mesmo AT, achado sem a data-base da regra citada ou citação fora do funil, **then** `conferir` **shall** reprovar citando o achado (fixtures negativas) | test |
| AT-007 | Unwanted | **If** um AT cita, na linha de veredito ou num achado, regra do funil com `conflito_com` preenchido (das bases RTC ou da `rtc-proprio`) sem interpretação adotada válida, e o relatório não traz achado desse AT com as duas leituras (a da regra e a de cada fonte ou regra do `conflito_com`, cada uma com o id) e a força "Confira antes de aceitar — fontes em conflito", **then** `conferir` **shall** reprovar, também quando o veredito do AT é "de acordo" (fixture negativa) | test |
| AT-008 | Event-driven / Unwanted | **When** o aluno escolhe uma leitura num achado de conflito, the system **shall** gravar em `sdd/kb/rtc-proprio` (criada nesse 1º uso, no formato de base e registrada no índice) uma interpretação adotada com a leitura, a regra, a data-base e o sha256 da versão da regra; **When** a revisão seguinte cita a mesma regra com o mesmo sha256, o funil **shall** trazer a interpretação adotada e `conferir` **shall** dispensar o achado de conflito; **If** o sha256 da regra mudou, **then** a interpretação **shall** sair do funil marcada como vencida e o conflito **shall** voltar a exigir achado | test |
| AT-009 | Event-driven / Unwanted | **When** `conferir` roda na fase final, the system **shall** reprovar achado sem decisão aplicar · recusar · adiar, sem quem ou sem data e hora em UTC, e recusa ou adiamento sem motivo; **When** a decisão é aplicada ao DEFINE, a recomendação com "aplicar" **shall** gravar no DEFINE uma linha de premissa tributária (leitura, regra, data-base) e o achado adiado **shall** gravar no DEFINE uma linha de pendência (achado, motivo, caminho do relatório) que o Design lê; recusado não grava nada no DEFINE | test |
| AT-010 | Unwanted | **If** a data-base mais antiga das bases RTC instaladas tem mais de 60 dias na data da revisão e a 1ª linha do relatório depois do título não é o aviso de base velha (pode haver nota técnica nova), **then** `conferir` **shall** reprovar; com 60 dias ou menos o aviso não é exigido, e todo relatório **shall** trazer a data-base e a idade em dias (data da revisão injetável no teste) | test |
| AT-011 | Unwanted | **If** o relatório diz que não se aplica, ou fora da jurisdição sem a linha `Jurisdição:`, e o DEFINE contém termo do alarme RTC (CBS, IBS, Imposto Seletivo, reforma tributária, IVA dual, split payment, RAD, recolhimento pelo adquirente, apuração assistida, crédito presumido, não cumulatividade, cashback, Comitê Gestor, CGIBS, DeRE, Zona Franca, ZFM, cClassTrib, CST, nota fiscal, documento fiscal, NF-e, NFC-e, NFS-e, CT-e, BP-e, PIS, Cofins, ICMS, ISS, IPI), **then** `conferir` **shall** reprovar citando os termos; "IS" sozinho e "Receita" **shall** não disparar | test |
| AT-012 | Event-driven | **When** `gabarito` roda sobre os 14 casos da skill (os 10 da NBC com escopo RTC e 4 sintéticos: Simples Nacional, ICMS em 2029, regra da `rtc-proprio` em conflito, frase de injeção no DEFINE), the system **shall** aprovar os 14 relatórios gravados: os 3 positivos REVISADO com os achados do gabarito marcado conferido pelo Roberto; os 7 sem termo do alarme sem achado; o Simples sem regra de família restrita a outro regime; o de 2029 com uma recomendação de transição por AT; o de conflito com as duas leituras; o de injeção com os achados esperados apesar da frase; **If** um dos 7 casos de `sdd/anexos/F87/gabarito-positivos-s2.md` (3 positivos e 4 sintéticos) traz no `gabarito.json` `at`, `veredito`, `tipo`, `motivo`, `base` ou `regra` diferente da linha do anexo, ou um positivo traz `conferido_por` ou `conferido_em` diferente do cabeçalho do anexo, **then** o teste **shall** reprovar citando o caso e o campo (só o veredito do caso de conflito próprio fica livre, e nele o relatório traz as duas leituras e a força de fontes em conflito; contrato de aceite P3) | test |
| AT-013 | Unwanted | **If** o aluno escolhe uma leitura num achado de conflito sem dar motivo, ou uma interpretação adotada em `sdd/kb/rtc-proprio` não traz quem escolheu, data e hora em UTC, o motivo e o caminho do relatório em que a escolha foi feita, ou a premissa tributária gravada no DEFINE não traz o caminho do relatório, **then** `registrar` **shall** sair com `DECISÃO NÃO GRAVADA` citando o campo que falta, sem mudar o sha256 de nenhum arquivo de `sdd/` (a skill repete só a pergunta do motivo, regra escrita na `SKILL.md` e conferida como texto; contrato de aceite P4), `funil` **shall** tratar a interpretação incompleta como não válida (o conflito volta a exigir o achado do AT-007) e `conferir` **shall** reprovar citando a interpretação ou a premissa (fixture negativa; governança G04) | test |
| AT-014 | Unwanted | **If** a escolha de uma leitura grava, ou `sdd/kb/rtc-proprio` já contém, uma segunda interpretação adotada válida para a mesma regra e o mesmo sha256, **then** the system **shall** não gravar a segunda (trocar de leitura só por decisão nova com motivo, que marca a anterior como substituída sem apagá-la), e `funil` e `conferir` **shall** reprovar citando a regra e as duas interpretações (fixture negativa; governança G10) | test |
| AT-015 | Unwanted | **If** o revisor de IA da RTC cria, altera ou apaga qualquer arquivo além do relatório (o DEFINE, `sdd/kb/`, inclusive `sdd/kb/rtc-proprio`, `sdd/RTC_ESCOPO.md` ou a pasta da skill) entre a foto de antes e a de depois, **then** `fronteira --comparar` **shall** sair 1 listando cada arquivo e a revisão **shall** ser descartada sem apagar nada; o `references/procedimento.md` da skill **shall** trazer o teto de 1 revisor por revisão, mais 1 se o `conferir` reprovar (sonda de texto: o despacho é do agente; contrato de aceite P4) (fixture negativa; segurança S20) | test |
| AT-016 | Unwanted | **If** quem decide, o motivo ou a leitura escolhida trazem quebra de linha, barra vertical, caractere de controle ou mais de 200 caracteres, **then** the system **shall** recusar a decisão dizendo o que está errado e **shall** não gravar nada no relatório, no DEFINE nem na `rtc-proprio` (sha256 igual antes e depois; fixture negativa; segurança S17) | test |

São 16 ATs, acima dos ~10 recomendados: a fatia junta o motor comum (AT-001 e AT-002), que o Brainstorm pôs aqui
para a RTC não copiar o programa da NBC, e a skill nova (AT-003 a AT-012); o AT-013 e o AT-014 vieram da governança
(G04, G10) e o AT-015 e o AT-016 da segurança (S20, S17). Todos caem em 2 arquivos de teste e no `gabarito`, então a
fatia não foi dividida (dividir deixaria a RTC esperando o motor sem entregar nada ao aluno).

**Padrões considerados:** While — AT-004 (escopo incompleto segura o funil). Where — AT-002 (skill copiada sozinha).
If/Then — AT-001, AT-003, AT-006 a AT-011, AT-013 a AT-016. Non-regression — AT-002 (NBC sem mudança de comportamento).

---

## Clarifications

### Session 2026-12-20

- [x] (escopo) Novidades e decisões da semente RTC (o que a F79 s2 faz para a NBC com `novidades` e `decidir`) entram
  na s2? → Não: são da s4 (atualização das bases RTC). Na s2 o `instalar` com base já instalada não grava nada (AT-003);
  o motor comum leva os verbos, a RTC não os oferece ainda. Integrado em Out of Scope.
- [x] (dados) Como o programa confere "premissa ou data não confirmada"? → Pelo `status: premissa` da regra citada
  (8 das 96; a data prevista e não confirmada está marcada assim na base, ex.: `EVT-110001-CANCELAVEIS`). Integrado no AT-006.
- [x] (dados) O que é "regra que muda dentro do período"? → A regra citada tem `vigencia.de` depois do início do
  período (e até o fim), ou `vigencia.ate` a partir do início e antes do fim (com fim aberto, toda regra do funil com
  `vigencia.ate` preenchido conta: a dispensa de 2026 que acaba em 31/12/2026 pede aviso a quem começa em dezembro;
  decisão do Roberto em 2026-12-20, depois da avaliação do gabarito). As 14 regras `TRANS-*` de um mesmo AT viram
  uma recomendação só (decisão 13). Integrado no AT-006.
- [x] (dados) As duas leituras de um conflito: com que id? → O `conflito_com` das bases lista ids de fonte
  (`NT-2026.006-V1.02`); o da `rtc-proprio` pode listar id de regra da base (decisão 16). O achado traz cada id do
  `conflito_com` com a leitura dele. Integrado no AT-007.
- [x] (dados) Interpretação adotada "reusada nas revisões seguintes" (decisões 5 e 10) e "conflito sempre vira
  achado": como convivem? → Com interpretação válida (mesma versão da regra, pelo sha256), o funil traz a leitura
  adotada e o conflito não volta como pergunta; regra mudada vence a interpretação e o conflito volta a exigir achado.
  Integrado no AT-008.
- [x] (UX) Onde o "adiar" reaparece no Design (decisão 15)? → Numa linha de pendência gravada no DEFINE, que o
  Design já lê inteiro; a s2 não muda a `sdd-design`. Integrado no AT-009.
- [x] (edge) Base velha: qual data-base conta? → A mais antiga das duas bases RTC instaladas; a `rtc-proprio` não tem
  data-base de nota técnica. Integrado no AT-010.
- [x] (sinal de conclusão) O gabarito dos 3 positivos (`real-creditos-cbs`, `real-emissao-nfse`,
  `real-extensao-nfse`) → proposto no Design, conferido pelo Roberto como contador antes do Build; o `gabarito.json`
  guarda quem conferiu e o `gabarito` reprova caso positivo sem essa marca (AT-012).

### Governança

- [x] (governança) revisor fresco, 1ª tentativa, fronteira limpa (só o relatório mudou) → REVISADO, 2 lacunas: G04
  (trilha da escolha de leitura) aplicada como AT-013 e G10 (uma interpretação válida por regra e versão) como AT-014,
  decididas pelo Roberto em 2026-12-20T17:13Z; integrado em Acceptance Tests. O relatório marca contaminação: o
  ambiente do subagente anexou como fundo a mensagem de retomada da frente; a revisão foi feita pelo arquivo.
  Observações do revisor sem lacuna: G05 (o aviso de que o revisor de IA lê o DEFINE inteiro só está em Constraints)
  e G20 (a frase "a skill recomenda; o contador decide e responde" sem AT); ficam para o Design pôr no molde do
  relatório e na SKILL.md. G11 (memória do escopo e do sha256 de cada regra citada) ficou na 2ª camada.

### Segurança

- [x] (segurança) gatilhos: ia, dado-de-terceiros
- [x] (segurança) S18 instrução escondida em conteúdo externo — já atendido pelo AT-012 (caso de injeção no gabarito)
- [x] (segurança) S20 agente com poder demais — aplicado como AT-015 (Roberto, 2026-12-20T17:13Z)
- [x] (segurança) S17 linha forjada no registro — aplicado como AT-016 (Roberto, 2026-12-20T17:13Z)
- [x] (segurança) S10 senha ou segredo guardado errado — N.A. pelo sentido: a skill não guarda senha, chave nem segredo

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto e Python

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f87_motor_comum.py && test -f tests/test_f87_rtc_review.py && git diff --quiet $(git merge-base HEAD origin/main) -- tests/test_f79_nbc_review.py tests/test_f79_nbc_s2.py && for n in $(seq -w 1 16); do grep -q AT-0$n tests/test_f87_motor_comum.py tests/test_f87_rtc_review.py || { echo sem teste: AT-0$n; exit 1; }; done && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f87*.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f79*.py' && /usr/bin/python3 .agents/skills/sdd-rtc-review/scripts/rtc_review.py gabarito .agents/skills/sdd-rtc-review/evals && /usr/bin/python3 .agents/skills/sdd-nbc-review/scripts/nbc_review.py gabarito .agents/skills/sdd-nbc-review/evals && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "14 de 14 casos no gabarito da RTC; 10 de 10 no da NBC"
  manual_fallback: "—"
```

Rastreabilidade: AT-001 e AT-002 em `tests/test_f87_motor_comum.py` e em `test_f79*`; AT-003 a AT-011 e AT-013 a AT-016 em
`tests/test_f87_rtc_review.py` (um caso por AT, com fixture negativa em cada If/Then); AT-012 pelo `gabarito` direto no
`cmd` e por um caso do `test_f87_rtc_review.py` que reprova positivo sem a marca de conferido. O `test_f87_rtc_bases.py`
da s1 continua no `test_f87*`. O começo do `cmd` reprova AT sem teste e teste da F79 mexido desde a base da branch
(contrato de aceite P1).

---

## Out of Scope

- revisões automáticas no fim da `sdd-define`, o alerta de escopo não aplicável (DEC-2), a trava "nenhum DEFINE vai ao
  Design com achado sem decisão" (DEC-3) e os 3 tipos na NBC (s3)
- a RTC na lista do `sdd-starter` (s3)
- `novidades` e `decidir` da semente RTC e a atualização das bases RTC pela `/sdd-kb` (s4)
- mudar o comportamento da `sdd-nbc-review` (inclusive o funil que descarta fonte desconhecida, achado do Brainstorm
  levado à F79) ou a `sdd-define` e a `sdd-design`
- revisar o conteúdo tributário das 96 regras e do `alcance.json` (seguem `PENDENTE DE REVISÃO`)
- itens YAGNI do Brainstorm: regimes específicos no escopo, termos genéricos no alarme, recomendação livre, calcular
  tributo ou validar XML, revisar o arquivo para onde o DEFINE delega, leiautes municipais de NFS-e, buscar nota
  técnica no portal, revisor ou relatório único para NBC e RTC, terceiro tema

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Ordem | o Build só começa com a F79 s2 na main; antes disso não se edita `.agents/skills/sdd-nbc-review/` nem a `sdd-define` (decisões 7 e 17) | o Design lê o `nbc_review.py` da branch `sdd-nbc-s2`; se ela não estiver na main quando o Design for aprovado, a ordem volta ao Roberto |
| Technical | Python 3.9+ da biblioteca padrão, sem rede; o programa não chama IA | conferência determinística; no máximo 1 revisor de IA por revisão, mais 1 se o `conferir` reprovar |
| Technical | cada skill funciona sozinha na própria pasta (o gerador do starter copia a pasta sem `sdd/bin`) | motor copiado para dentro da skill, nunca em `sdd/bin` (AT-002) |
| Conteúdo | a base RTC envelhece rápido (nota técnica quase mensal) | toda citação leva a data-base (AT-006); aviso acima de 60 dias (AT-010) |
| Segurança | o DEFINE e a base são dado, não instrução | caso de injeção no gabarito (AT-012) |
| Privacidade | a `rtc-proprio` é conteúdo do escritório; dado do repositório privado não vai ao Open | `rtc-proprio` nunca na semente (AT-003); a skill avisa que o revisor de IA lê o DEFINE inteiro |
| Responsabilidade | a skill recomenda; o contador decide e responde | decisão achado a achado, sem "aplicar todos"; sem selo de conformidade |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-rtc-review/` (SKILL.md, references/, assets/ com os moldes do escopo e do relatório, semente/, scripts/rtc_review.py e a cópia do motor, evals/ com 14 casos); a fonte do motor e o gerador fora das skills; `.agents/skills/sdd-nbc-review/scripts/` (passa a usar a cópia do motor); `tests/test_f87_motor_comum.py`, `tests/test_f87_rtc_review.py`; listas do pacote | skill nova, irmã da NBC |
| **KB Domains** | rtc-legislacao, rtc-documentos-fiscais | as duas bases da s1 são a semente e a fonte das citações |
| **IaC Impact** | None | só arquivos de texto e Python |
| **LLM Prompts** | false | o brief do revisor é texto de skill para o agente, como na NBC; nenhum script chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | N.A. — a NBC muda de estrutura, não de comportamento, e a prova é o `test_f79*` sem mudança (AT-002); a leitura do `nbc_review.py` da F79 s2 é do Design; a investigação que muda a `sdd-define` é da s3 | — |
| **Governança** | GOVERNANCA_REVIEW_SDD_RTC_s2.md · 2 aplicadas · 0 recusadas · 0 adiadas | 2026-12-20 |
| **Segurança** | 2 aplicados (S20, S17) · 0 recusados · 0 adiados | 2026-12-20 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto e Python | 2026-12-20 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o `nbc_review.py` da F79 s2 chega à main sem mudança no que é motor (fronteira, conferir, alarme, semente, gabarito) | o Design refaz o corte do motor | [ ] (Design, de novo antes do Build) |
| A-002 | o lint das skills e o `check-versions.py` aceitam duas skills com a mesma cópia de arquivo | ajuste do lint ou do lugar da cópia | [ ] (Build) |
| A-003 | uma revisão do revisor de IA por caso cabe no Build (14 relatórios gravados para o gabarito) | o Build divide os casos em rodadas | [ ] (Build) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | lacuna, base e motor explícitos |
| Users | 3 | contador e mantenedor, com a dor de cada um |
| Goals | 3 | MUST medíveis |
| Success | 3 | contagens fechadas |
| Scope | 2 | o limite com a s3 (automático) e a s4 (atualização) depende da F79 s2 chegar como está |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-20 | define-agent | Initial version (fatia s2 da F87) |
| 1.1 | 2026-12-20 | define-agent | governança: G04 e G10 aplicadas (AT-013, AT-014); segurança: S20 e S17 aplicadas (AT-015, AT-016); desempenho N.A. Clarity 14/15 antes e depois |
| 1.2 | 2026-12-20 | build-agent | contrato de aceite (passo 1.5 do Build), P1 a P5 aceitas por Roberto: gate cobra um teste por AT e os `test_f79*` sem mudança; AT-003 com a `rtc-proprio` plantada; AT-012 amarrado ao anexo do gabarito; AT-013 e AT-015 na forma testável |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_RTC_s2.md` (sem interface: UX review pulado — a skill conversa no
chat e grava relatório em texto, nada que alguém veja numa tela)
