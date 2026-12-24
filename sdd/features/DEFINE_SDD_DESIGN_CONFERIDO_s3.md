# DEFINE: SDD_DESIGN_CONFERIDO_s3 — fatia 3, interfaces entre camadas, recuperação e premissas

> Nenhum DESIGN diz como desfazer uma migration, uma edge ou um cron, e o template só descreve integração com sistema
> externo, não a fronteira entre as camadas do próprio projeto. Esta fatia, a última da F88, cria no template do DESIGN
> as seções `## Interfaces entre camadas` e `## Recuperação` (tabela separada do manifest, ligada pelo `#`), faz o
> `design-lint.py` reprovar a falta delas quando há efeito persistente ou fronteira entre camadas, e põe as premissas
> das decisões com origem e estado, só no texto. A skill oferece uma sondagem só leitura para a premissa pendente, com
> as travas da S20. Fecha também os 5 pontos ✨ que a s2 deixou nos mesmos arquivos. Escopo do plano v1.1
> (`sdd/anexos/F88/aprimoramento-sdd-design.md`, frentes D5 e D6, onda 3), com as 4 decisões do Roberto de 23/12/2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO_s3 (frente F88, fatia 3 de 3) |
| **Código** | F88.1/s3 |
| **Date** | 2026-12-23 |
| **Author** | define-agent (Claude Opus 5.5), com as decisões do Roberto de 23/12/2026 |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O template do DESIGN (`sdd/templates/DESIGN_TEMPLATE.md` e `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md`)
não tem lugar para dizer como desfazer um efeito persistente: a migration, a edge function e o cron entram no manifest
como qualquer arquivo, e o playbook registra landmines de migration e de deploy fora de ordem (plano, D5). Também não
tem lugar para a fronteira entre as camadas do projeto (`layers:` do `sdd/config.yaml`): `## Integration Points` trata
só de sistema externo, então a assinatura e o formato da resposta entre `api` e `ui`, por exemplo, ficam espalhados no
Context das decisões. O revisor do DESIGN já procura as duas faltas (classe `sem-recuperacao`,
`sdd/review/prompts/v2/reviewer-design.md:22`), mas nada no lint as exige.

A premissa de uma decisão ("a RPC já devolve X") fica misturada no Context, sem a origem nem se foi conferida. É o
defeito mais frequente no paper 2611.05094 (plano, D6), e o revisor do DESIGN o acusa como `premissa-sem-prova`
(`reviewer-design.md:18`). A `sdd-investigar` já tem o vocabulário (classes `codigo`, `dados`, `documentado`,
`informado`, com a evidência de cada uma, `.agents/skills/sdd-investigar/SKILL.md:161-168`), e o template web já tem o
campo `Source` na decisão (`web/assets/DESIGN_TEMPLATE.md:44`).

Medido neste Define: dos 91 DESIGNs do repositório (`sdd/features/` e `sdd/archive/`), **nenhum** tem no manifest um
caminho de migration ou de edge (`supabase/migrations/`, `supabase/functions/`, `.sql` ou pasta `migrations/`) e o
repositório não declara `layers:`. A regra nova não reprova nenhum DESIGN daqui, e a lista de 9 exceções do teste de
acervo (`tests/test_f88_design_conferido.py:34`) não cresce.

Pendências da s2 (ledger da v2.71.0, aviso 2; ficha, itens ✨ 2 a 6): o texto da ação `REVISAO_DESIGN` do `sdd-drive`
não cita a coluna `classe` (`sdd/bin/sdd-drive.sh:116`, `.agents/skills/sdd-drive/SKILL.md:82`); o BLOQUEADO da
revisão do DESIGN por DESIGN mudado não tem roteiro na skill do drive (a saída é um `--teto` maior, LM-083); a linha de
7 células sob o cabeçalho de 8 recebe "falta a célula `dano`" (`sdd/bin/ledger-revisao-lint.sh:287`); a nota do
Advisor Ledger no template web cita `sdd/reviews` e o `sdd-fluxo.sh`, que o starter não tem; e o `loop` diz "≠ o atual"
quando o META não tem a chave deste DESIGN (`sdd/bin/sdd-fluxo.sh:743`). O `design-lint.py` ainda pula bloco cercado
com a regex antiga (`design-lint.py:46`), que fecha a cerca de 4 crases na primeira linha de 3: a tabela nova dentro de
um exemplo cercado seria lida como a do DESIGN (INV-002).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem usa o método (aluno, com o agente) | roda `/sdd-design` e segue para o Build | escreve uma migration sem saber como desfazê-la; a fronteira entre camadas fica implícita, e o Build descobre o formato da resposta no meio |
| Quem publica ou opera o app do aluno | roda a migration ou a edge em produção | quando algo dá errado, não há plano de volta escrito nem a estratégia da operação irreversível |
| O mantenedor do método | decide o que melhorar na `sdd-design` e no revisor | `sem-recuperacao` e `premissa-sem-prova` só aparecem na revisão, tarde; nada no lint as previne |
| Quem retoma uma frente (`sdd-drive`) | roda a revisão do DESIGN pelo drive | o texto da ação não cita a `classe`, e o BLOQUEADO por DESIGN mudado não diz o que fazer |
| Quem usa a variante web (claude.ai, ChatGPT) | gera o DESIGN sem os scripts | o template web cita pastas e scripts que o starter não tem |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `## Interfaces entre camadas` e `## Recuperação` nos 2 templates do DESIGN, com as tabelas do plano e a regra de quando cada uma é exigida; nenhuma coluna nova no manifest (D5) |
| **MUST** | O `design-lint.py` reprova migration ou edge no manifest sem a linha correspondente em `## Recuperação`, com qualquer número de camadas, e 2 ou mais camadas sem `## Interfaces entre camadas`; passa o DESIGN de 1 camada sem efeito persistente sem nenhuma das duas (aceite do plano; decisão do Roberto: reprova sempre) |
| **MUST** | As premissas das decisões com origem (`codigo`, `dados`, `documentado`, `informado`, com a evidência de cada uma) e estado (`conferida` ou `pendente`), só no texto do template e da skill, sem lint (D6; decisão do Roberto) |
| **MUST** | A `sdd-design`, nas 2 variantes, pede as seções novas e as premissas, e oferece a sondagem só leitura para a premissa pendente em decisão de superfície de risco, com as travas da S20 (decisão do Roberto) |
| **MUST** | O `sdd-drive.sh`, o `design-lint.py` e o `report-lint.py` continuam lendo o mesmo manifest com as tabelas novas (que também têm `#`), e tabela dentro de bloco cercado não conta em nenhum deles |
| **MUST** | Os 5 pontos ✨ da s2: texto da ação `REVISAO_DESIGN` com a `classe`, roteiro do BLOQUEADO por DESIGN mudado na skill do drive, mensagem do lint do ledger com a célula que falta, nota do Advisor Ledger no template web sem `sdd/reviews` nem `sdd-fluxo.sh`, frase do `loop` quando falta a chave do DESIGN no META (decisão do Roberto) |
| **SHOULD** | O `reviewer-design.md` continua como está: as classes `sem-recuperacao` e `premissa-sem-prova` já cobrem as seções novas |
| **COULD** | — |

---

## Regras da fatia (decididas em 23/12)

**`## Interfaces entre camadas`** (os 2 templates): tabela
`| Interface | Assinatura | Formato da resposta | Quem chama | Criada em (# do manifest) |`. Exigida quando o manifest
toca 2 ou mais camadas de `layers:` do `sdd/config.yaml` do projeto (os globs com valor, casados contra o caminho de
cada linha do manifest, como o `report-lint.py` conta as camadas para o avaliador, `report-lint.py:472`). Sem
`layers:` preenchido, ou com 1 camada, a seção é opcional (`N.A. — <motivo>`). `Criada em` cita um `#` que existe no
manifest, ou diz `existente` (interface que já existia e a frente só usa).

**`## Recuperação`** (os 2 templates): tabela **separada** do manifest e ligada a ele pelo `#`:
`| # | Efeito | Como desfazer | Reversível? |`. Exigida **por efeito**, não pelo número de camadas: toda linha do
manifest em `supabase/migrations/`, em `supabase/functions/` ou que casa o glob `layers: sql:`, todo cron e toda escrita
em dado de produção. O lint confere só o que o caminho mostra (migration e edge); o cron e a escrita em dado de produção
ficam com a skill e com o revisor (`sem-recuperacao`). `Reversível?` é `sim` ou `não`; operação irreversível é aceita
com a estratégia escrita em `Como desfazer` (backup antes, com a restauração conferida; publicação em duas etapas; janela) (G15). Sem efeito persistente,
a seção é opcional (`N.A. — <motivo>`).

**Premissas** (D6, só texto): no bloco de cada decisão que depende de comportamento externo ou de dado, uma lista
`**Premissas:**` separada do Context, uma premissa por linha, com a origem e a evidência que a `sdd-investigar` exige
(`codigo` → `arquivo:linha`; `dados` → a consulta; `documentado` → o link ou `documento §seção`; `informado` → quem
e a data) e o estado (`conferida` ou `pendente`). No template web, o campo `Source` da decisão continua; as premissas
ficam ao lado dele. Nenhum lint novo; nenhum vínculo decisão → arquivos (decisão do Roberto: aviso no lint fica para
depois).

**Sondagem só leitura (S20 aplicada):** premissa `pendente` numa decisão de superfície de risco (migration, edge, cron,
escrita em dado de produção, login, dinheiro ou dado de terceiros) ⇒ a skill **oferece**, antes de gravar o DESIGN,
uma sondagem que confere a premissa: mostra a consulta antes de rodar, pede o OK da pessoa, roda só leitura (nunca
grava, apaga nem altera esquema; uma consulta por premissa), devolve só contagem ou formato (nunca o valor de um
registro, como a `sdd-investigar`), nunca escreve a credencial de conexão no DESIGN, na consulta mostrada nem no trace (G16)
e, recusada ou sem acesso, a premissa fica `pendente`. Sem banco ou sem terminal,
a sondagem vira a consulta pronta para a pessoa rodar.

**Pendências ✨ da s2:**

- A ação `REVISAO_DESIGN` (`sdd-drive.sh` e a skill `sdd-drive`) diz que cada nota vai ao ledger com a `classe` do
  revisor na 8ª coluna.
- A skill `sdd-drive` traz o roteiro do BLOQUEADO da revisão do DESIGN por DESIGN mudado: o que a pessoa vê e a
  pergunta `[D4 · limite de tentativas]` sobre mais uma rodada com `--teto` maior.
- A linha com menos células que o cabeçalho recebe a célula que falta de fato: `classe` (7 sob o cabeçalho de 8) ou
  `dano` (menos de 7). A mensagem continua começando por "falta a célula", que o `test_ledger_revisao_lint` procura.
- A nota do Advisor Ledger no template web descreve o registro do modo web sem citar `sdd/reviews` nem o `sdd-fluxo.sh`.
- Quando o META não tem a chave deste DESIGN, o `loop` diz que a chave falta, em vez de "≠ o atual".

---

## Success Criteria

- [ ] Os 91 DESIGNs do repositório dão o mesmo exit no `design-lint.py` antes e depois da mudança, e a lista de
      exceções do teste de acervo continua com 9
- [ ] 6 DESIGNs de fixture (migration sem Recuperação, edge sem Recuperação, 2 camadas sem Interfaces, Recuperação com
      `#` inexistente, irreversível sem estratégia, Recuperação só dentro de cerca de 4 crases) saem 1 no lint, cada
      um com a frase do motivo; 3 (1 camada sem efeito, migration com Recuperação, 2 camadas com Interfaces) saem 0
- [ ] Nas fixtures com as tabelas novas, o `sdd-drive.sh` semeia o mesmo número de tarefas que o `**Total Files:**`
      e o `report-lint.py` conta as mesmas camadas
- [ ] Os 5 pontos ✨ têm cada um 1 teste que falha antes e passa depois
- [ ] 0 regressões na suíte inteira (F10, F19, F23, F88 s1 e s2 e o `--self-test` do `sdd-fluxo.sh` em especial)
- [ ] O `SKILL.md` gerado da `sdd-design` fica com até 500 linhas e a variante web não cita `sdd/patterns/`

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Ubiquitous | The system **shall** trazer, em `sdd/templates/DESIGN_TEMPLATE.md` e em `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md`, a seção `## Interfaces entre camadas` com a tabela `\| Interface \| Assinatura \| Formato da resposta \| Quem chama \| Criada em (# do manifest) \|`, a seção `## Recuperação` com a tabela `\| # \| Efeito \| Como desfazer \| Reversível? \|`, cada uma com a regra de quando é exigida e o `N.A. — <motivo>` (na Recuperação, com o backup como estratégia, a restauração conferida), e a lista `**Premissas:**` no bloco da decisão, com as 4 origens e os 2 estados; e **shall continue to** trazer o manifest com as mesmas colunas de hoje | test |
| AT-002 | Unwanted | **If** uma linha do manifest tem o arquivo em `supabase/migrations/`, em `supabase/functions/` ou casando o glob `layers: sql:`, e `## Recuperação` não tem linha com o mesmo `#`, **then** o `design-lint.py` **shall** sair 1 com o `#` e o caminho de cada linha sem recuperação, com qualquer número de camadas (inclusive sem `sdd/config.yaml`) | test |
| AT-003 | Unwanted | **If** uma linha de `## Recuperação` cita um `#` que não existe no manifest, tem `Reversível?` diferente de `sim` e de `não`, ou tem `Como desfazer` vazio, só traço ou com chaves de molde (também na operação irreversível, que precisa da estratégia escrita), **then** o `design-lint.py` **shall** sair 1 com o `#` e o motivo | test |
| AT-004 | Unwanted | **If** o manifest toca 2 ou mais camadas de `layers:` do `sdd/config.yaml` do projeto do DESIGN e `## Interfaces entre camadas` falta, não tem linha de dados ou tem `Criada em` que não é `#` do manifest nem `existente`, **then** o `design-lint.py` **shall** sair 1 nomeando as camadas tocadas | test |
| AT-005 | Ubiquitous | The system **shall continue to** aprovar no `design-lint.py` o DESIGN de 1 camada sem efeito persistente sem nenhuma das 2 seções, e o de 2 camadas quando o projeto não tem `layers:` preenchido; dar a cada um dos 91 DESIGNs do repositório o exit de antes, com a lista de exceções do teste de acervo sem crescer; e, com as tabelas novas (que também têm `#`) logo depois do manifest, o `sdd-drive.sh` **shall continue to** semear o número do `**Total Files:**` e o `report-lint.py` a contar as mesmas camadas | test |
| AT-006 | Unwanted | **If** `## Recuperação`, `## Interfaces entre camadas` ou a linha de migration aparecem só dentro de bloco cercado (cerca de 4 ou mais crases com uma linha de 3 crases dentro, cerca com rótulo, ou cerca de tis), **then** o `design-lint.py` **shall** ignorá-los como a `sem_cerca` do `sdd-fluxo.sh` ignora: a seção cercada não atende a regra, e a migration cercada não a dispara | test |
| AT-007 | Ubiquitous | The system **shall** fazer a `sdd-design` (passos e checklist do `SKILL.md`, `web/MODO_WEB.md` e o que de `web/references/` trata das seções) pedir as 2 seções novas com as regras de quando são exigidas e as premissas com origem e estado, com o vocabulário da `sdd-investigar`; e **shall continue to** gerar o `SKILL.md` da `sdd-design` com até 500 linhas, sem citar `sdd/patterns/` na variante web | test |
| AT-008 | Unwanted | **If** uma premissa `pendente` está numa decisão de superfície de risco, **then** a `sdd-design` (nas 2 variantes) **shall** oferecer, antes de gravar o DESIGN, a sondagem só leitura com: a consulta mostrada antes de rodar, o OK da pessoa, nenhuma escrita (nem grava, nem apaga, nem altera esquema), uma consulta por premissa, resultado só em contagem ou formato (nunca o valor de um registro), a credencial de conexão fora do DESIGN, da consulta mostrada e do trace, e a premissa mantida `pendente` quando a pessoa recusa ou não há acesso (S20) | test |
| AT-009 | Ubiquitous | The system **shall** fazer o texto da ação `REVISAO_DESIGN` do `sdd-drive.sh` e da skill `sdd-drive` dizer que cada nota vai ao ledger da revisão com a `classe` do revisor na 8ª coluna; e a skill `sdd-drive` **shall** trazer o roteiro do BLOQUEADO da revisão do DESIGN por DESIGN mudado, com a pergunta `[D4 · limite de tentativas]` sobre mais uma rodada com `--teto` maior | test |
| AT-010 | Unwanted | **If** a linha do ledger tem 7 células sob o cabeçalho de 8, **then** o `ledger-revisao-lint.sh` **shall** dizer "falta a célula `classe`" (e **shall continue to** dizer "falta a célula `dano`" com menos de 7); **if** o META da revisão não tem a chave deste DESIGN, **then** o `loop` **shall** dizer que a chave falta, não "≠ o atual"; e a nota do Advisor Ledger no template web **shall** descrever o registro sem citar `sdd/reviews` nem o `sdd-fluxo.sh` | test |

N.A. considerados: **While** — nenhum estado contínuo (o lint e o `loop` leem os arquivos e saem); **Where** — coberto
no AT-004 e no AT-005 (projeto com ou sem `layers:` preenchido) e no AT-008 (com ou sem acesso ao banco).

---

## Clarifications

### Session 2026-12-23

- [x] (escopo) Pendências ✨ da s2 que entram → as 5: texto da ação `REVISAO_DESIGN` com a `classe`, roteiro do
      BLOQUEADO por DESIGN mudado, mensagem do lint do ledger com a célula que falta, nota do Advisor Ledger no
      template web, frase do `loop` sem a chave do DESIGN no META (Roberto, pela recomendação: tocam os mesmos
      arquivos). Ficam fora o eval do Prompt 1 e a cronometragem manual (do mantenedor); integrado em Regras, AT-009 e
      AT-010
- [x] (restrições) A regra da D5 reprova ou avisa → **reprova sempre**, também nos DESIGNs antigos (Roberto, pela
      recomendação). Medido neste Define: 0 dos 91 DESIGNs do repositório reprovariam e a lista de 9 exceções não
      cresce; contra aceito: quem retoma uma frente antiga com migration escreve a Recuperação antes de seguir;
      integrado no AT-002, AT-004 e AT-005
- [x] (escopo) D6 com aviso no lint ou só texto → **só texto** (Roberto, pela recomendação): o vínculo
      `**Arquivos:** #n` cresceria a fatia em cerca de 25% (1 AT, ~70 linhas de lint, ~6 testes, um campo novo nos 2
      templates e na skill, que está no limite de 500 linhas); integrado em Regras e AT-001
- [x] (dados) O que o lint chama de efeito persistente → os caminhos que o manifest mostra: `supabase/migrations/`,
      `supabase/functions/` e o glob `layers: sql:`; o cron e a escrita em dado de produção não se reconhecem pelo
      caminho e ficam com a skill e o revisor (decisão do agente: o plano lista os 4 efeitos, e só os 2 primeiros são
      verificáveis pelo caminho; `.sql` solto e pasta `migrations/` qualquer ficam fora porque a prova de governança
      `sdd/tests/governanca/<F>_<Gnn>.sql` entra no manifest e não é efeito persistente)
- [x] (terminologia) "2 camadas" → as camadas de `layers:` do `sdd/config.yaml` que algum caminho do manifest casa,
      contadas como o `report-lint.py` conta para o avaliador (decisão do agente, INV-002: o mesmo manifest dá o mesmo
      número de camadas nos 2 leitores)
- [x] (edge cases) Interface que já existia e a frente só usa → `Criada em` = `existente` (decisão do agente: a coluna
      liga ao manifest a interface nova; a usada não tem linha no manifest)
- [x] (integrações) A cerca do `design-lint.py` → passa a usar o mesmo critério da `sem_cerca` do `sdd-fluxo.sh`
      (decisão do agente: a regex antiga, `design-lint.py:46`, fecha a cerca de 4 crases na linha de 3, e a tabela nova
      dentro de um exemplo seria lida como a do DESIGN); integrado no AT-006
- [x] (terminologia) Nome da feature → `SDD_DESIGN_CONFERIDO_s3`, com o `s` minúsculo que o `roadmap.sh codigo` lê
      (decisão do agente, como na s1 e na s2)

### Session 2026-12-23 (governança)

- [x] (governança) revisor fresco: REVISADO — 0 lacunas, 18 N.A., 2 na 2ª camada (G15, backup com restauração testada; G16, segredos); fronteira limpa na 1ª tentativa
- [x] (governança) contaminação: o revisor relatou ter recebido, além dos 5 campos, trechos da conversa do Define (escopo, reprova sempre, S20 e S05); essas decisões estão também no próprio DEFINE, e ele revisou pelo arquivo
- [x] (governança) G15 (2ª camada) aplicado no AT-001: com "backup antes" como estratégia, a linha de `## Recuperação` diz como a restauração foi conferida (decisão do agente: é uma frase na regra do template que a fatia já escreve)
- [x] (governança) G16 (2ª camada) aplicado no AT-008: a credencial da sondagem não aparece no DESIGN, na consulta mostrada nem no trace (decisão do agente: é uma trava a mais na regra da sondagem que a fatia já escreve)

### Segurança

- [x] (segurança) gatilhos: ia, banco
- [x] (segurança) S18 Instrução escondida em conteúdo externo — já atendido: o AT-011 da s1 (a cerca do material do revisor do DESIGN) segue na suíte, e esta fatia não muda o prompt do revisor
- [x] (segurança) S20 Agente com poder demais e sem teto — aplicado no AT-008: a sondagem só leitura dá a um agente acesso ao banco do aluno, então só lê, mostra a consulta, pede o OK, faz uma consulta por premissa e devolve só contagem ou formato (Roberto, pela recomendação)
- [x] (segurança) S05 Texto do usuário montado dentro de SQL — recusado: a fatia não tem campo de usuário nem monta SQL com texto de terceiros; a única consulta é a da sondagem, que o agente escreve e a pessoa aprova antes, sob as travas do AT-008 (Roberto, pela recomendação)

### Desempenho

- [x] (desempenho) N.A. — a fatia não cria tabela, migration, consulta nem função de banco do produto; a sondagem é 1 consulta de contagem por premissa, com o OK da pessoa

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f88_s3_interfaces_recuperacao.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && bash sdd/bin/sdd-fluxo.sh --self-test && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f88*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f88_s3_interfaces_recuperacao.py`. O AT-001
confere os 2 templates (seções, colunas, regras, premissas) e compara as colunas do manifest com as da `origin/main`
gravada no teste; o AT-002, o AT-003 e o AT-004 rodam o `design-lint.py` sobre DESIGNs de fixture, com um
`sdd/config.yaml` de teste ao lado quando a regra lê `layers:`; o AT-005 roda o lint sobre a fixture de 1 camada e sobre
o acervo (o teste de acervo da s1 segue no padrão `test_f88*.py`) e passa as fixtures com as tabelas novas pelo
`sdd-drive.sh` e pela contagem de camadas do `report-lint.py`; o AT-006 roda o lint sobre as fixtures com a cerca falsa;
o AT-007 e o AT-008 conferem os textos da `sdd-design` nas 2 variantes e rodam o gerador do `SKILL.md`; o AT-009 confere
o texto do `sdd-drive.sh` e da skill `sdd-drive`; o AT-010 roda o `ledger-revisao-lint.sh` e o `loop` sobre fixtures e
confere a nota do template web. O `test_f88_design_conferido.py`, o `test_f88_s2_classe_condicionais.py`, o
`RaioDoHeredocNoWindows` e o `test_f17c_gerador` rodam no padrão `test_*.py`.

**Baseline vermelho:** antes do Build, `tests/test_f88_s3_interfaces_recuperacao.py` não existe e o `cmd` sai ≠ 0 no
primeiro termo; com o arquivo e sem o código, os templates não têm as seções (AT-001), o lint aprova a migration sem
Recuperação e as 2 camadas sem Interfaces (AT-002 a AT-004), a cerca de 4 crases deixa passar a Recuperação falsa
(AT-006), a skill não fala de premissa nem de sondagem (AT-007, AT-008), o texto do drive não cita a `classe` (AT-009) e
o lint do ledger diz "`dano`" na linha de 7 células (AT-010).

---

## Out of Scope

- Coluna nova, ou mudança de ordem, no File Manifest (o plano proíbe: dois scripts leem o formato)
- Manifest em JSON e meta de tamanho do DESIGN (plano, seção 7)
- Aviso de premissa no lint e o vínculo decisão → arquivos (`**Arquivos:** #n`) (decisão do Roberto: começar pelo texto)
- Reconhecer cron e escrita em dado de produção pelo caminho, no lint (ficam com a skill e o revisor)
- Mudar o `reviewer-design.md` ou o prompt do auditor (as classes `sem-recuperacao` e `premissa-sem-prova` já existem)
- O eval do Prompt 1 (revisão real do `reviewer-design` em 3 DESIGNs) e a cronometragem manual da conferência (do
  mantenedor)
- Reescrever os DESIGNs antigos com as seções novas (nenhum do repositório é alcançado pela regra)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | O `sdd-drive.sh` acha o manifest pelo cabeçalho `File`/`Arquivo` e lê só a 1ª tabela; o `design-lint.py` lê o manifest pelo cabeçalho; o `report-lint.py` conta camadas pelo manifest. A tabela de Recuperação também tem `#` e não pode ser lida como manifest | AT-005 |
| Compatibilidade | O `loop` lê o ledger por posição (as 4 primeiras células); o lint do ledger exige a `classe` sob o cabeçalho de 8 e aceita o de 7 | AT-010 |
| Compatibilidade | O `test_ledger_revisao_lint` procura "falta a célula `dano`" na fixture `sem-dano.md`: a mensagem nova mantém o começo | AT-010 |
| Compatibilidade | Campos de ADR incompletos continuam sendo aviso; as seções condicionais da s2 continuam como estão | AT-005 |
| INV-002 | O mesmo documento é lido do mesmo jeito em todo leitor: a cerca do lint segue a `sem_cerca` do `sdd-fluxo.sh`, e as camadas seguem a contagem do `report-lint.py` | AT-004, AT-006 |
| Windows | Caminho passado ao git nos testes vai com `.as_posix()`; caminho em mensagem sai com `/` (testado com o `relpath` imitado); heredoc `<<'PY'` de `sdd/bin` fora de 65000 a 66000 bytes (`RaioDoHeredocNoWindows`) | Build |
| Variante web | Toda mudança da `sdd-design` vale para `web/MODO_WEB.md`, `web/assets/` e `web/references/`; o `SKILL.md` gerado está com 500 linhas (limite do `test_f17c_gerador`): texto novo exige tirar texto; a variante web não cita `sdd/patterns/` | AT-007 |
| Technical | bash 3.2 + Python 3.9 stdlib; saída UTF-8 e `\n` (LM-014, LM-015) | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/`, `sdd/bin/` e `sdd/templates/`; arquivo novo entra no `MANIFEST.txt` | Design lista o raio |
| Versão | `sdd-design`, `sdd-drive` e o que mais o raio alcançar → próxima menor; versão do Open conferida com `git ls-remote --tags origin`; `check-versions.py` no gate, e todo teste que fixa a versão da skill acompanha | Design lista as versões |
| Privacidade | Número medido no repositório RDD não entra em documento do Open | Build e notas da release |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/templates/DESIGN_TEMPLATE.md`; `.agents/skills/sdd-design/` (`SKILL.md` e a fonte do gerador, `web/MODO_WEB.md`, `web/assets/DESIGN_TEMPLATE.md`, `web/references/`); `sdd/bin/design-lint.py`; `sdd/bin/sdd-drive.sh`; `.agents/skills/sdd-drive/SKILL.md`; `sdd/bin/ledger-revisao-lint.sh`; `sdd/bin/sdd-fluxo.sh` (`loop`); fixtures em `sdd/fixtures/`; `tests/test_f88_s3_interfaces_recuperacao.py`; `MANIFEST.txt` | o Design fecha a lista pelo raio de impacto |
| **KB Domains** | nenhum | as bases de `sdd/kb/` tratam de outros domínios, nenhum deles o desta fatia |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | nenhum prompt muda: o `reviewer-design.md` já tem as classes `sem-recuperacao` e `premissa-sem-prova` e é lido, não editado. Sinais: 1 forte (`**/prompts/**`) citado só como fonte, sem edição |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` saiu `pular` |
| **Investigação** | pulada — o Define mediu o acervo (91 DESIGNs) e leu cada leitor do manifest e do ledger com `arquivo:linha` (Problem Statement); o diagnóstico está no anexo `sdd/anexos/F88/aprimoramento-sdd-design.md` (D5, D6) | linhas conferidas contra a `origin/main` 825697c2 |
| **Governança** | GOVERNANCA_REVIEW_SDD_DESIGN_CONFERIDO_s3.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-23 — 0 lacunas; G15 e G16 da 2ª camada levados ao AT-001 e ao AT-008 |
| **Segurança** | 1 aplicado (S20) · 1 recusado (S05) · 0 adiados | 2026-12-23 — gatilhos ia, banco; S18 já atendido (AT-011 da s1) |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco do produto | 2026-12-23 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-23 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-23 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Os leitores de código do manifest do DESIGN são o `design-lint.py`, o `sdd-drive.sh`, o `report-lint.py` (camadas e migrations) e o `sdd-fluxo.sh` (`review-design`) | um leitor esquecido lê a tabela de Recuperação como manifest | [ ] o Design refaz o raio nas skills, docs, variante web, gerador do starter e testes |
| A-002 | Nenhum DESIGN do repositório tem migration ou edge no manifest | a regra reprovaria DESIGN antigo e a lista de exceções cresceria | [x] medido neste Define: 0 de 91 |
| A-003 | O `SKILL.md` da `sdd-design` cabe nas 500 linhas com o texto novo, tirando texto equivalente | o `test_f17c_gerador` reprova | [ ] Design mede |
| A-004 | Os `#` da tabela de Recuperação não colidem com a leitura do `sdd-fluxo.sh review-design` (manifest do DESIGN) | o `review-design` exige ou dispensa a revisão pela tabela errada | [ ] AT-005 e o raio do Design |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | cada lacuna com `arquivo:linha` e o acervo medido |
| Users | 3 | aluno, quem opera, mantenedor, quem retoma, variante web |
| Goals | 3 | D5, D6 só texto, S20 e os 5 pontos ✨ com aceite em comando |
| Success | 2 | contagens verificáveis; a queda de `premissa-sem-prova` na revisão (aceite da D6 no plano) só se mede depois |
| Scope | 3 | fora do escopo nomeado, com as decisões do Roberto |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-23 | define-agent | Versão inicial, com as 4 decisões do Roberto de 23/12 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s3.md`
