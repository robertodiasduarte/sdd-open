# DESIGN: SDD_DESIGN_CONFERIDO_s1 — fatia 1, contratos e prompt do revisor

> Como construir o que o `DEFINE_SDD_DESIGN_CONFERIDO_s1.md` contratou: o `design-lint.py` confere o obrigatório e lê o
> manifest como o `sdd-drive.sh`; o `sdd-fluxo.sh loop` grava a conclusão da revisão do DESIGN e o `seguir` a lê; um
> verbo novo do `sdd-fluxo.sh` confere a revisão do DESIGN no ledger da release (DEC-1); o revisor do DESIGN ganha um
> guia por classes; e os produtores passam a escrever o formato que os consumidores leem.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO_s1 (frente F88, fatia 1) |
| **Código** | F88.1/s1 |
| **Date** | 2026-12-21 |
| **Author** | design-agent (Claude Opus 5.5), com a decisão do Roberto de 21/12 sobre a release |
| **DEFINE** | `sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s1.md` |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 quem escreve                          o contrato                            quem lê
 ───────────────────────────────────  ─────────────────────────────────────  ──────────────────────────────
 sdd-design (skill e modo web) ─────▶ DESIGN_<F>.md ───────────────────────▶ design-lint.py (D1: reprova e avisa)
                                        │  1ª tabela do File Manifest ───────▶ sdd-drive.sh (tarefas) = Total Files
                                        │
 adversarial-review.sh ──(D3: guia)──▶ EXTERNAL_REVIEW_<t>/  (vereditos)
   + reviewer.md + reviewer-design.md   │
                                        ▼
 sdd-fluxo.sh loop --rodada D<n> ────▶ LEDGER_REVISAO_<F>.md
   --design DESIGN_<F>.md                 linhas de achado (7 células, rodada na 4ª)
   (PRONTO ⇒ grava a conclusão)            "concluída: rodada=D<n> design_sha256=<hash> EXTERNAL_REVIEW_<t>"
                                        │       │
                                        │       ├──▶ ledger-revisao-lint.sh (aceita a linha)
                                        │       ├──▶ sdd-fluxo.sh seguir design → build (hash = DESIGN atual)
                                        │       └──▶ sdd-fluxo.sh revisao-design (DEC-1) ──▶ sdd-release
                                        │                                                    (0a item 8, passo 4)
 ADVISOR_CONSULT.md / web advisor ───▶ ## Advisor Ledger no DESIGN (transição e modo web) ──▶ seguir (sem conclusão)
```

A fatia não cria formato novo de tabela: a conclusão é uma linha fora da tabela do ledger, como `sem achados:`, e o
manifest e o ledger mantêm as colunas e a ordem (o template fica para a s2).

---

## Key Decisions

### Decision 1: O lint reprova o obrigatório pela forma, não pelo título só

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** o lint aprova DESIGN sem Landmines, sem Testing Strategy e sem o inventário de prompts exigido
(plano, seção 2.2). Uma seção com só o título também não prova nada: a skill diz que "0 aplicáveis" escrito prova
que a varredura rodou.

**Choice:** reprovar (exit 1) quando falta `## Landmines aplicáveis` com ao menos uma linha de dados de tabela ou o
texto `0 aplicáveis`; quando falta `## Testing Strategy` com ao menos uma linha de dados; quando o Status da tabela
de `## Metadata` não começa por `Ready for Build` (as linhas Status das decisões não contam); e quando o flag efetivo
de prompts é `true` sem `## LLM Prompts`. Flag efetivo: o da linha `**LLM Prompts**` do DEFINE ao lado, trocado pela
última linha do `## Revision History` que registra a virada na forma canônica `LLM Prompts: true → false` (ou
`false → true`; `->` também vale). Linha de dados é a linha de tabela depois da linha separadora (`|---|`).

**Rationale:** a forma é o que o Build e a revisão usam; o título vazio passaria e a falta só apareceria depois. A
forma canônica da virada é o que a skill passa a escrever no passo 1, e uma regex sobre ela não depende de prosa.

**Alternatives Rejected:** 1. Exigir só o título — rejeitada porque a seção vazia é o mesmo que a ausente. ·
2. Reprovar Status `Draft` só com uma opção `--isolado` — rejeitada porque os 83 DESIGNs daqui começam por
`Ready for Build` e a skill grava o Status antes do lint (passo 7): a opção seria regra a mais sem caso. ·
3. Ler a virada do flag em qualquer prosa do DESIGN — rejeitada porque "LLM Prompts" aparece no texto por outros
motivos.

**Consequences:** DESIGN de teste montado à mão sem Metadata, Landmines ou Testing Strategy passa a reprovar: as
fixtures e os testes que esperam verde ganham as seções (linhas do manifest). Ganha-se a falta achada antes do Build.

### Decision 2: O lint lê o manifest como o sdd-drive

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** o lint conta toda linha `| N |` da seção e lê a última coluna como Dependencies (`design-lint.py:321`);
o `sdd-drive.sh` conta as linhas de dados da 1ª tabela cujo cabeçalho tem `File`/`Arquivo` (`sdd-drive.sh:607`). `#`
repetido sobrescreve no lint e vira duas tarefas no drive.

**Choice:** o lint passa a ler só a 1ª tabela de `## File Manifest`, com a mesma regra do drive: cabeçalho com
`File` ou `Arquivo` (sem crases, asteriscos e caixa), linhas de dados depois do separador. Cada linha de dados tem `#`
inteiro e único; `**Total Files:**` é comparado com o número de linhas de dados; Dependencies é a coluna
`Dependencies` ou `Dependências` do cabeçalho e, sem ela, a última (o de hoje).

**Rationale:** concordância por construção: as duas leituras contam a mesma coisa, e o teste de concordância do
AT-002 só confirma. Ler a coluna pelo nome tira o risco do achado 3 da revisão do plano (coluna nova escondendo ciclo).

**Alternatives Rejected:** 1. O lint chamar o parser do drive — rejeitada porque o parser mora num heredoc do bash e
o lint é Python puro chamado pelo `seguir`; acoplar os dois só para contar linhas cria dependência sem ganho. ·
2. Mudar o drive para ler como o lint — rejeitada porque o drive já está certo (só a 1ª tabela) e é o que executa.

**Consequences:** um DESIGN com uma 2ª tabela numerada dentro da seção deixa de somar ao Total: o teste do acervo
(AT-004) mostra se algum dos 83 muda; quem mudar vira exceção listada. Ganha-se Total que é o número de tarefas.

### Decision 3: Os avisos saem pelo mesmo canal do aviso de segurança

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** o lint já tem um aviso que não muda o exit (`aviso_seguranca`, impresso em stdout com ⚠️). Os novos são
três: AT não citado, campo de ADR faltando e documento acima de 800 linhas.

**Choice:** uma função `avisos(caminho, texto) -> list` que devolve as frases, impressas como `⚠️ <arquivo>: <frase>`
em stdout, antes dos erros, com o exit decidido só pelos erros. ATs do DEFINE: ids `AT-NNN` da 1ª coluna das linhas da
tabela de `## Acceptance Tests`. ATs citados no DESIGN: todo `AT-NNN` do texto, mais os intervalos
`AT-001 a AT-010`, `AT-001 até AT-010`, `AT-001…AT-010`, `AT-001–AT-010` e `AT-001..AT-010`. Campos do ADR: em cada
bloco `### Decision N:`, os rótulos `**Context:**`, `**Choice:**`, `**Rationale:**` e `**Alternatives Rejected:**` com
texto na mesma linha ou no parágrafo seguinte; um aviso por decisão, com os campos que faltam. Tamanho: mais de 800
linhas no arquivo.

**Rationale:** reprovar campos de ADR quebraria entre 38 e 50 das 612 decisões do acervo RDD (decisão do Define); o
canal de aviso já existe e é lido por quem roda o lint.

**Alternatives Rejected:** 1. Uma opção `--estrito` que vira os avisos em erro — rejeitada porque ninguém a pediu e
ela dividiria o contrato em dois. · 2. Contar ATs citados só nas tabelas — rejeitada porque o DESIGN cita AT em
decisão, teste e sabotagem.

**Consequences:** o hífen simples não vale como intervalo (`AT-001-AT-010` seria lido como dois ids), para não ler
"AT-003 - ver nota" como faixa. Ganha-se o aviso que hoje só a revisão acharia.

### Decision 4: O loop grava a conclusão da revisão do DESIGN, com o hash do momento

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** decisão do Roberto no Define: quem grava é o `loop`, que é quem sabe que a revisão acabou (PRONTO). O
hash tem de ser o do DESIGN depois das correções da rodada: as notas MED e LOW aplicadas mudam o arquivo sem pedir nova
rodada, e um hash do DESIGN revisado faria o `seguir` parar sempre que uma nota menor fosse aplicada.

**Choice:** `loop --rodada D<n> --design <DESIGN.md> --ledger <arquivo>`. `--design` só com rodada `D<n>` e com
`--ledger`; o nome da pasta de `--review` tem de ser `EXTERNAL_REVIEW_<AAAAMMDD-HHMMSS>` (com `-<k>` opcional); senão,
64 de uso. Com `--design`, ledger ausente é ledger vazio (sem o 64 de "ledger ilegível"). Ao sair `PRONTO`, o loop
acrescenta `concluída: rodada=D<n> design_sha256=<64 hex> EXTERNAL_REVIEW_<…>` ao ledger, criando o arquivo com
`# Ledger da revisão — <F>` e uma linha em branco quando ele não existe, sem repetir uma linha igual que já esteja lá,
e imprime `conclusão: <linha>` antes do `RESULTADO:`. Hash: SHA-256 dos bytes do DESIGN com `\r\n` trocado por `\n`.
Falha ao gravar: 64, com o motivo, e o estado não é `PRONTO`.

**Rationale:** uma linha fora da tabela não desloca as células que o loop lê (LM-083, posição) e segue o molde de
`sem achados:`, que o `ledger-revisao-lint.sh` e o `eval-revisores.sh` já tratam como texto conferido. O hash por
bytes normalizados dá o mesmo valor no checkout do Windows (LM-064, LM-048).

**Alternatives Rejected:** 1. Linha de tabela com o hash na 5ª célula (plano v1.1) — rejeitada porque o
`ledger-revisao-lint.sh` confere toda linha de tabela como achado de 7 células e o `eval-revisores.sh` a contaria como
achado. · 2. O `adversarial-review.sh` grava — rejeitada pelo Roberto no Define: ele não sabe se os HIGH foram
resolvidos. · 3. Verbo próprio `concluir-design` — rejeitada pelo Roberto: um passo a mais para esquecer.

**Consequences:** a seta do `CONTINUAR` numa rodada `D<n>` passa a dizer `--rodada D<n+1>` (hoje diz `--rodada <n+1>`,
visto na rodada D1 desta fatia). O loop, que só lia, passa a escrever; a escrita só acontece com `--design`, e a rodada numérica não
muda (AT-007). A revisão por sessão nova do agente, sem pasta `EXTERNAL_REVIEW_`, não grava conclusão: continua no
`## Advisor Ledger` do DESIGN.

### Decision 5: O seguir decide pela conclusão; sem ela, pelo Advisor Ledger

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** o `seguir design` só lê o `## Advisor Ledger` do DESIGN (`sdd-fluxo.sh:742`). DESIGNs antigos e o modo web
continuam registrando lá; o caminho com scripts passa a registrar no ledger da revisão.

**Choice:** uma função `revisao_do_design(raiz, feat, design)` lê `sdd/reviews/LEDGER_REVISAO_<feat>.md` (o `feat` é o
nome do DEFINE) e devolve a última linha `concluída:` fora de bloco cercado. Com conclusão: o `seguir` segue quando o
hash dela é o do DESIGN atual e toda linha de achado `HIGH` com a rodada dela tem veredito `REBATIDA_EVIDENCIA` ou
`REBATIDA_ESCOPO` (HIGH `APLICADA`, sem veredito ou com outro valor para); senão, para
com `DRIVE_ACAO: REVISAO_DESIGN` sob `--drive` e o motivo ("a revisão concluída na rodada D1 é de outra versão do
DESIGN: rode a rodada D2"; "HIGH aplicada ou sem veredito na rodada D1 exige nova rodada"). Sem conclusão: a regra de hoje, com as
mesmas frases (os testes e o self-test as conferem), e a frase de "não registrada" ganha no fim o caminho do ledger.

**Rationale:** uma fonte decide por vez, sem somar as duas: a conclusão é mais nova e presa à versão; o Advisor Ledger é
a transição (AT-007) e o registro do modo web.

**Alternatives Rejected:** 1. Aceitar a conclusão velha quando o Advisor Ledger está preenchido — rejeitada porque o
DESIGN mudou depois da revisão e o Advisor Ledger não tem versão. · 2. Procurar o ledger por frente (sem `_s<m>`) —
rejeitada porque o ledger desta fatia, como o da F62 s2 e s3, leva o nome do DEFINE.

**Consequences:** quem usa um ledger por frente para várias fatias passa o caminho desta fatia ao loop; o `seguir`
procura pelo nome do DEFINE (premissa A-002, conferida: `custo-feature.sh:898` e a skill usam o mesmo nome).

### Decision 6: A release confere a revisão do DESIGN por um verbo do sdd-fluxo (DEC-1)

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** DEC-1 (Roberto): a release exige a revisão do DESIGN quando exigida, ou dispensa com motivo. Decisão do
Roberto de 21/12 no Design: na release, vale a conclusão de qualquer versão do DESIGN, e o bloco do OK avisa quando ele
mudou depois dela (o hash já foi cobrado na entrada do Build, e o Build costuma editar o DESIGN).

**Choice:** verbo `sdd-fluxo.sh revisao-design <DEFINE.md> [--ledger <release.yaml>]`, com o DESIGN ao lado do
DEFINE pelo nome. Sem `--ledger`, imprime a linha para o ledger da release e sai 0, ou sai 2: `revisao_design: sem
DESIGN` · `revisao_design: dispensável — <motivo do review-design>` · `revisao_design: concluída rodada=D<n>
design_sha256=<hash da conclusão>` (com `⚠️ o DESIGN mudou depois da revisão (rodada D<n>)` quando o hash não é o atual)
· `revisao_design: advisor-ledger` (sem conclusão e com o Advisor Ledger que o `seguir` aceita: é o registro da
transição, do modo web e da revisão por sessão nova, AT-007) · exit 2 "revisão do
DESIGN exigida e não registrada", com o conserto. Com `--ledger`: sem a linha `revisao_design:` ⇒ 2; `dispensada —
<motivo>` com 3 caracteres ou mais ⇒ 0; outro valor ⇒ 0 só se for igual ao que o verbo imprimiria agora, senão 2. 64:
uso, ledger ilegível. HIGH `APLICADA` ou sem veredito na rodada da conclusão também é 2 aqui.

**Rationale:** espelha o `adversarial-review.sh --ledger` do `review_externo` (0, 2, 64), que a release já sabe
tratar; morar no `sdd-fluxo.sh` reaproveita a função da Decision 5.

**Alternatives Rejected:** 1. Pôr a conferência no `adversarial-review.sh` — rejeitada porque ele não lê o ledger da
revisão nem o `review-design`. · 2. Exigir o hash atual na release — rejeitada pelo Roberto (21/12): viraria rodada
paga ou dispensa de rotina a cada edição do Build.

**Consequences:** a `sdd-release` (no teto de 500 linhas, LM-038) ganha uma frase no 0a item 8 e no passo 4; o
detalhe vai para `references/ledger.md` e a pergunta D3 para `references/como-falar.md`.

### Decision 7: O guia do revisor do DESIGN é um prompt novo, anexado só na revisão do DESIGN

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** a revisão do DESIGN pelo `adversarial-review.sh` usa o `reviewer.md` v2 da revisão do código, que já
aceita zero achados, usa `HIGH`/`MED`/`LOW` e cerca o material com a regra contra instrução escondida (S18). Falta o que
procurar num DESIGN. Prompt em uso não se edita: refator cria versão nova (fragmento `LLM_PROMPTS_DESIGN.md`).

**Choice:** arquivo novo `sdd/review/prompts/v2/reviewer-design.md`, anexado depois do texto do `reviewer.md` e antes
do material, quando todo caminho de `--paths` é `DEFINE_*.md` ou `DESIGN_*.md` (com pasta) e ao menos um é
`DESIGN_*.md`. O META ganha `guia_revisor: design` (ou `-`). O guia traz as 7 classes com `outro`, a severidade pelo
dano (`CRITERIO_DANO.md`) sem rebaixamento, "estilo não é achado" e "sem achado bloqueante é válido", e pede a classe de
cada achado na parte 3 (prosa), sem mexer no bloco de vereditos. O `ADVISOR_CONSULT.md` e o `advisor-review.md` da web
trocam "1 a 3" por "0 a 3" e trazem as mesmas classes.

**Rationale:** o `reviewer.md` fica intacto para a revisão do código (AT-009, lado "shall continue to"), e a cerca e a
regra S18 continuam valendo porque vêm do `reviewer.md` (AT-011). A classe no bloco JSON é a s2 (D4).

**Alternatives Rejected:** 1. Criar `v3/` com um `reviewer.md` que muda por tipo de material — rejeitada porque
mudaria o prompt da revisão do código. · 2. Classe como chave do JSON — rejeitada porque o contrato do bloco é lido
pelo loop e pelo auditor, e a métrica por classe é a s2.

**Consequences:** o auditor não recebe o guia (ele audita os achados, não o DESIGN). Ganha-se a revisão do DESIGN
guiada sem risco para a do código.

### Decision 8: Os produtores escrevem o formato do consumidor, com o exemplo testado

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** `ADVISOR_CONSULT.md:51` escreve `### Advisor Ledger`; a web escreve a coluna `Decision` e
`APPLIED/REBUTTED`, e o inventário em inglês; `sdd-drive.sh:116`, a `sdd-drive`, a `sdd-build`, o `FLUXO_ENCADEADO.md`,
o `LEDGER_REVISAO_TEMPLATE.md:36` e os `chained-flow.md` mandam registrar nos dois lugares. O template web não tem
`## Landmines aplicáveis`, e o template não muda nesta fatia.

**Choice:** cada produtor passa a mostrar o formato que o consumidor lê, e o teste extrai o exemplo de cada um e o
passa pelo consumidor: o `## Advisor Ledger` de `ADVISOR_CONSULT.md` e de `advisor-review.md` com
`| # | Nota | Severidade | Veredito | Evidência |`, os 3 vereditos e `HIGH`/`MED`/`LOW` (o `ledger()` do `seguir` lê);
o inventário de `llm-prompts.md` com `### Inventário`, as colunas do fragmento e os blocos `#### Prompt N:` (o lint
aprova). O caminho com scripts registra só no ledger da revisão e o `loop --design` conclui; o Advisor Ledger fica para
o modo web e a sessão nova sem pasta de revisão. O `MODO_WEB.md` manda escrever `## Landmines aplicáveis`, com a
varredura do playbook quando a pessoa o cola, ou uma linha
`| — | N.A. | modo web sem o playbook: a varredura roda quando o DESIGN entra no projeto |`.

**Rationale:** o exemplo testado não descola do consumidor; a linha N.A. da web passa no lint sem afirmar uma
varredura que não rodou.

**Alternatives Rejected:** 1. Mudar o template web para ter a seção — rejeitada porque o template é a s2 (pedido do
Roberto). · 2. Aceitar no lint a seção ausente quando o DESIGN vem da web — rejeitada porque o lint não sabe de onde o
DESIGN veio.

**Consequences:** a nota do template do DESIGN sobre o `seguir` e o Advisor Ledger fica desatualizada até a s2 (o texto
da skill manda). Ganha-se um registro só no caminho com scripts.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/bin/design-lint.py` | Modify | Decisions 1, 2 e 3: reprovações, manifest como o drive, avisos | (general) | None |
| 2 | `sdd/fixtures/design/DESIGN_VALIDO.md` | Modify | ganha `## Landmines aplicáveis` com uma linha | (general) | None |
| 3 | `sdd/review/prompts/v2/reviewer-design.md` | Create | Decision 7: o guia do revisor do DESIGN (Prompt 1) | (general) | None |
| 4 | `sdd/bin/adversarial-review.sh` | Modify | Decision 7: anexa o guia na revisão do DESIGN; `guia_revisor` no META | (general) | 3 |
| 5 | `sdd/bin/sdd-fluxo.sh` | Modify | Decisions 4, 5 e 6: `loop --design`, `seguir`, verbo `revisao-design`, self-test | (general) | 1 |
| 6 | `sdd/fixtures/fluxo/DESIGN_pronto.md` | Modify | ganha Landmines e Testing Strategy (o self-test espera verde) | (general) | None |
| 7 | `sdd/fixtures/fluxo/DESIGN_ledger_vazio.md` | Modify | idem | (general) | None |
| 8 | `sdd/bin/ledger-revisao-lint.sh` | Modify | Decision 4: a linha `concluída:` conta como conteúdo; forma errada é acusada | (general) | None |
| 9 | `sdd/bin/sdd-drive.sh` | Modify | ação `REVISAO_DESIGN`: um registro só, conclusão pelo `loop --design` | (general) | 5 |
| 10 | `sdd/templates/fragments/ADVISOR_CONSULT.md` | Modify | Decision 7 e 8: 0 a 3, classes, `## Advisor Ledger` (Prompt 2) | (general) | None |
| 11 | `sdd/templates/LEDGER_REVISAO_TEMPLATE.md` | Modify | a linha `concluída:`; a revisão do DESIGN sem o registro duplo | (general) | 5 |
| 12 | `sdd/templates/fragments/FLUXO_ENCADEADO.md` | Modify | o `seguir design` pela conclusão, com o Advisor Ledger como transição | (general) | 5 |
| 13 | `.agents/skills/sdd-design/SKILL.md` | Modify | passo 1 (virada canônica do flag), tabela de etapas, passo 8, revisão com `--design`; 2.16.0 | (general) | 1, 5 |
| 14 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | Landmines no modo web, vereditos em português, 0 a 3 | (general) | 15, 16 |
| 15 | `.agents/skills/sdd-design/web/references/advisor-review.md` | Modify | Decision 7 e 8: colunas e vereditos, classes (Prompt 3) | (general) | None |
| 16 | `.agents/skills/sdd-design/web/references/llm-prompts.md` | Modify | Decision 8: inventário no formato do fragmento | (general) | None |
| 17 | `.agents/skills/sdd-release/SKILL.md` | Modify | Decision 6: 0a item 8 e passo 4; 2.34.0; dentro de 500 linhas | (general) | 5 |
| 18 | `.agents/skills/sdd-release/references/ledger.md` | Modify | o campo `revisao_design` e os valores | (general) | 5 |
| 19 | `.agents/skills/sdd-release/references/como-falar.md` | Modify | a pergunta D3 da revisão do DESIGN | (general) | None |
| 20 | `.agents/skills/sdd-build/SKILL.md` | Modify | tabela do `review-design` e passo da revisão: um registro só; 2.22.1 | (general) | 5 |
| 21 | `.agents/skills/sdd-drive/SKILL.md` | Modify | ação `REVISAO_DESIGN`: conclusão pelo `loop --design`; 1.0.4 | (general) | 9 |
| 22 | `docs/chained-flow.md` | Modify | o `seguir design` pela conclusão | (general) | 5 |
| 23 | `docs/pt-BR/chained-flow.md` | Modify | idem | (general) | 5 |
| 24 | `tests/test_f88_design_conferido.py` | Create | um método `test_at0NN_*` por AT | (general) | 1, 4, 5, 8, 9, 10, 15, 16, 17 |
| 25 | `tests/test_drive.py` | Modify | `design()` com Landmines e Testing Strategy | (general) | 1 |
| 26 | `tests/test_f16w2_saida.py` | Modify | o DESIGN do teste com Metadata, Landmines e Testing Strategy | (general) | 1 |
| 27 | `tests/test_fluxo.py` | Modify | frase nova de "não registrada"; verbo `revisao-design` no teste do PATH sem python | (general) | 5 |
| 28 | `tests/test_contrato_build_release.py` | Modify | versões novas (LM-061) | (general) | 13, 17 |
| 29 | `tests/test_correcoes_w0.py` | Modify | versões novas, se fixar alguma das 4 | (general) | 13, 17, 20, 21 |
| 30 | `tests/test_f14_drive_textos.py` | Modify | versões novas da `sdd-release` e da `sdd-drive` | (general) | 17, 21 |
| 31 | `tests/test_f14_textos.py` | Modify | versão nova da `sdd-release` | (general) | 17 |
| 32 | `tests/test_f15_slots_textos.py` | Modify | versão nova da `sdd-release` | (general) | 17 |
| 33 | `tests/test_f18_f20_textos.py` | Modify | versões novas da `sdd-design`, `sdd-build` e `sdd-release` | (general) | 13, 17, 20 |
| 34 | `tests/test_f19_textos.py` | Modify | versão nova da `sdd-release` | (general) | 17 |
| 35 | `tests/test_f27_textos.py` | Modify | versões novas, se fixar alguma das 4 | (general) | 13, 17, 20, 21 |
| 36 | `tests/test_f33_roadmap.py` | Modify | idem | (general) | 13, 17, 20, 21 |
| 37 | `tests/test_f33s3_roadmap_quadro.py` | Modify | idem | (general) | 13, 17, 20, 21 |
| 38 | `tests/test_f36s5_didatico.py` | Modify | idem | (general) | 13, 17, 20, 21 |
| 39 | `tests/test_f36s6_continuo.py` | Modify | idem | (general) | 13, 17, 20, 21 |
| 40 | `MANIFEST.txt` | Modify | `reviewer-design.md` e o teste novo (LM-037) | (general) | 3, 24 |

**Total Files:** 40

As linhas 29 e 35 a 39 vieram de `grep` pelos números de versão: o Build confere em cada uma se o número é de uma das
4 skills e, se não for, deixa o arquivo como está (a linha fica, com a nota no BUILD_REPORT).

---

## Landmines aplicáveis

Varredura rodada em 2026-12-21 (`playbook-lint.sh --grep` por: design-lint, sdd-fluxo, ledger, seguir,
adversarial-review, prompt, sdd-drive, manifest, release, modo web, CRLF, Windows, hash, fixture, self-test,
check-versions, MANIFEST), entradas abertas inteiras.

| LM | Superfície | Veredito |
|---|---|---|
| `LM-012` | hash SHA-256 inteiro | ✔ tratado: nenhum hash escrito em arquivo do pacote; testes e self-test calculam o hash na hora; os exemplos usam `<64 hex>` |
| `LM-037` | arquivo novo no pacote | ✔ tratado: linha 40 (MANIFEST com `reviewer-design.md` e o teste) |
| `LM-038` | `sdd-release` no teto de 500 linhas (494 hoje) | ✔ tratado: linha 17 com uma frase por lugar; o detalhe nas linhas 18 e 19 |
| `LM-061` | versão da skill fixada em testes | ✔ tratado: linhas 28 a 39; nenhuma das 4 skills tem `evals/cases.json` nem `manifest.json` |
| `LM-064` | CRLF ao ler e regravar | ✔ tratado: o hash lê bytes e troca `\r\n` por `\n` (Decision 4); o loop acrescenta em modo binário |
| `LM-048` | CRLF muda o blob | ✔ tratado: o hash não é de blob do git, é do conteúdo normalizado |
| `LM-014` | `subprocess` com `text=True` sem `encoding` | ✔ tratado: toda chamada nova com `encoding="utf-8", errors="replace"`, como as de hoje |
| `LM-042` | plataforma no teste | ✔ tratado: o teste do hash em CRLF não pergunta a plataforma; grava os dois arquivos e compara |
| `LM-006` | self-test e gate sem `.git` | ✔ tratado: os cenários novos do self-test rodam no repositório temporário que ele já cria |
| `LM-083` | ledger por frente e numeração de rodadas | ✔ tratado: o `seguir` lê o ledger pelo nome do DEFINE e usa a última conclusão (Decision 5) |
| `LM-066` | revisão rasa com 0 achados | N.A.: o critério de raso não muda; a revisão rasa continua dando CONTINUAR, e o loop só grava em PRONTO |
| `LM-055` | nome de engine nas seções de revisão das skills | ✔ tratado: os textos novos das skills não nomeiam engine nem provedor |
| `LM-054` | forma de chave em fixture | ✔ tratado: as fixtures novas não têm `sk-` |
| `LM-081` | outra frente publica durante o build | ✔ tratado: `git fetch` e merge da `origin/main` antes do Build e da release; versões conferidas na hora |
| `LM-016`, `LM-017`, `LM-022`, `LM-030`, `LM-034` | Windows, gerador, executor | N.A.: a fatia não usa grupo de processos, caminho do Windows no `$0`, gerador com tag, `PYTHONIOENCODING` no executor nem PATH restrito novo |

---

## Contrato de aceite

N.A. (1 camada): o projeto não tem `sdd/config.yaml` com `layers:`; tudo é `sdd/bin/`, skills e testes.

---

## Code Patterns

**Linhas de dados de uma tabela** (lint, Decisions 1 e 2; candidato a pattern: python-stdlib):

```python
def tabelas(corpo: list) -> list:
    """Cada tabela como (cabeçalho, linhas de dados): blocos de linhas seguidas que começam por '|'."""
    saida, bloco = [], []
    for ln in corpo + [""]:
        if ln.lstrip().startswith("|"):
            bloco.append(ln)
            continue
        if bloco:
            sep = next((k for k, x in enumerate(bloco) if re.fullmatch(r"[\s|:-]+", x.strip())), None)
            if sep is not None and sep > 0:
                saida.append((celulas(bloco[sep - 1]), [celulas(x) for x in bloco[sep + 1:]]))
            bloco = []
    return saida
```

**Hash do DESIGN** (sdd-fluxo, Decisions 4, 5 e 6):

```python
def sha_design(caminho):
    with open(caminho, "rb") as h:
        return hashlib.sha256(h.read().replace(b"\r\n", b"\n")).hexdigest()
```

**Linha de conclusão** (o mesmo texto da regex no `sdd-fluxo.sh` e no `ledger-revisao-lint.sh`):

```python
PASTA = r"EXTERNAL_REVIEW_\d{8}-\d{6}(?:-\d+)?"
CONCLUIDA_RE = re.compile(r"^\s*concluída:\s*rodada=(D\d+)\s+design_sha256=([0-9a-f]{64})\s+(" + PASTA + r")\s*$")
```

**Flag efetivo** (lint, Decision 1):

```python
VIRADA = re.compile(r"LLM Prompts[^|\n]*?\b(true|false)\b\s*(?:→|->)\s*(true|false)\b", re.I)
flag = linha_do_define                          # "true" | "false" | None
for ln in secao(linhas, "Revision History") or []:
    for m in VIRADA.finditer(ln):
        flag = m.group(2).lower()                 # a última virada vale
```

**Material do revisor do DESIGN** (adversarial-review, Decision 7):

```python
DOC_SDD = re.compile(r"(?:^|/)(?:DEFINE|DESIGN)_[^/]+\.md$")
def eh_revisao_de_design(paths):
    ps = (paths or "").split()
    return bool(ps) and all(DOC_SDD.search(p) for p in ps) and any("DESIGN_" in p.rsplit("/", 1)[-1] for p in ps)
# no montar("reviewer"): prompt_de("reviewer") + ("\n\n" + prompt_de("reviewer-design") if guia else "") + material(...)
```

---

## LLM Prompts

> Inventário dos prompts de produção desta feature: o que o método manda a um modelo revisor. Os três são one-shot
> (uma chamada; o laço de rodadas é do `loop`, que é código).

### Inventário

| # | Nome | Tipo | Arquivo de destino | Versão | Provedor/Modelo | Origem da entrada | Consumidor da saída | Material de referência | Completeness | Refator de? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | guia do revisor do DESIGN | one-shot | `sdd/review/prompts/v2/reviewer-design.md` | v2 | qualquer engine do registry (escolha do projeto) | DEFINE e DESIGN cercados pela marca, depois do `reviewer.md` | o autor do DESIGN (prosa) e o `sdd-fluxo.sh loop` (bloco VERDICTS) | 7 classes; `sdd/review/CRITERIO_DANO.md` | 7 classes · 3 severidades · 4 partes da resposta | novo |
| 2 | consulta plan-review | one-shot | `sdd/templates/fragments/ADVISOR_CONSULT.md` | v2 (seção 2 e 3) | o que a pessoa escolher para consultar | o material colado na consulta | quem decide o DESIGN, pelo `## Advisor Ledger` | 7 classes; os 3 vereditos | 4 blocos · 0 a 3 riscos · 3 vereditos | v1 (1 a 3 riscos) |
| 3 | revisão do DESIGN no modo web | one-shot | `.agents/skills/sdd-design/web/references/advisor-review.md` | v2 | o que a pessoa escolher | o DESIGN colado | quem decide o DESIGN, pelo `## Advisor Ledger` | o mesmo do Prompt 2 | 4 blocos · 0 a 3 riscos · 3 vereditos | v1 (TOP RISKS máximo 3, APPLIED/REBUTTED) |

### Contrato por prompt

#### Prompt 1: guia do revisor do DESIGN

| Atributo | Valor |
|---|---|
| **Tom/audiência** | revisor sênior para o autor do DESIGN, em português do Brasil, como o `reviewer.md` |
| **Tipo de saída** | a mesma do `reviewer.md` (Markdown em 4 partes e o bloco VERDICTS); a parte 3 traz `classe: <uma das 7>` em cada achado |
| **Fallback aprovado** | sem achado bloqueante: a parte 3 diz isso e o bloco fica vazio (o `reviewer.md` já define) |
| **Autônomo?** | sim, não pode pedir nada de volta (chamada única, sem ferramenta) |
| **Verification interna** | sim: antes de responder, cada achado tem classe da lista, severidade pelo dano e nenhum é estilo |
| **Eval mínimo pré-ship** | revisão real em 3 DESIGNs deste repositório (este incluído, numa rodada depois do Build): 3 de 3 com o bloco válido e lido pelo `loop`, todo achado com classe da lista, e o de zero achados chegando a PRONTO; registro no BUILD_REPORT |

**Material de referência a injetar** (cópia literal; não só o ponteiro):
- as classes: `premissa-sem-prova` (afirmação sobre código, dado ou serviço sem a fonte), `at-sem-cobertura` (AT do DEFINE sem decisão, arquivo ou teste), `verificacao-nao-roda` (teste ou comando que não roda como está escrito), `decisao-sem-alternativa` (decisão sem alternativa rejeitada ou consequência), `sem-recuperacao` (efeito persistente sem como desfazer), `contradiz-contexto` (contraria o DEFINE, o CONTEXTO ou o código citado), `outro`
- a severidade pelo dano: o critério de `sdd/review/CRITERIO_DANO.md` (dado, dinheiro, acesso, publicação, disponibilidade), copiado
- "a classe orienta o que procurar; ela nunca decide a severidade nem rebaixa um achado"

**Decisões já fechadas** (não reabrir na fase Build):
- anexado depois do `reviewer.md`, sem repetir as regras de cerca dele
- a classe vai na prosa, não no JSON (a classe no ledger é a s2)

#### Prompt 2: consulta plan-review

| Atributo | Valor |
|---|---|
| **Tom/audiência** | o revisor externo consultado, em português, como o fragmento de hoje |
| **Tipo de saída** | Markdown com VERDICT, TOP RISKS (0 a 3, com classe e severidade), SPECIFIC FIXES, WHAT TO IGNORE |
| **Fallback aprovado** | "sem achado bloqueante" em TOP RISKS, com o VERDICT de uma linha |
| **Autônomo?** | sim, não pode pedir nada de volta |
| **Verification interna** | sim: no máximo 3 riscos, cada um com classe e severidade `HIGH`/`MED`/`LOW` |
| **Eval mínimo pré-ship** | o teste do AT-009 confere o texto; o AT-010 passa o `## Advisor Ledger` do exemplo pelo `ledger()` do `seguir` |

**Material de referência a injetar** (cópia literal; não só o ponteiro):
- as 7 classes com a frase de cada uma, iguais às do Prompt 1
- a tabela `| # | Nota | Severidade | Veredito | Evidência |` com os 3 vereditos

**Decisões já fechadas** (não reabrir na fase Build):
- o título do registro é `## Advisor Ledger` (o `seguir` lê o nível 2)
- `MED`, não `MEDIUM`

#### Prompt 3: revisão do DESIGN no modo web

| Atributo | Valor |
|---|---|
| **Tom/audiência** | o mesmo do Prompt 2, para quem usa a skill sem os scripts |
| **Tipo de saída** | a mesma do Prompt 2 |
| **Fallback aprovado** | o mesmo do Prompt 2 |
| **Autônomo?** | sim, não pode pedir nada de volta |
| **Verification interna** | sim: a mesma do Prompt 2 |
| **Eval mínimo pré-ship** | o AT-009 confere o texto; o AT-010 passa o exemplo do `## Advisor Ledger` pelo `ledger()` do `seguir` |

**Material de referência a injetar** (cópia literal; não só o ponteiro):
- o mesmo do Prompt 2 (a web não lê `sdd/templates/`: o texto vai inteiro no arquivo)

**Decisões já fechadas** (não reabrir na fase Build):
- vereditos `APLICADA`, `REBATIDA_EVIDENCIA`, `REBATIDA_ESCOPO`; nada de `APPLIED/REBUTTED`

---

## Data Flow

```text
1. /sdd-design grava o DESIGN (Status Ready for Build) → design-lint.py: 🛑 reprova · ⚠️ avisa · ✅
2. review-design 0/64 → adversarial-review.sh --feature F --paths "DEFINE DESIGN"
      → guia_revisor: design no META; reviewer.md + reviewer-design.md + material cercado
3. a sessão registra cada achado no LEDGER_REVISAO_F.md (rodada=D<n>) e aplica as notas no DESIGN
4. sdd-fluxo.sh loop --review EXTERNAL_REVIEW_t --ledger LEDGER_REVISAO_F.md --rodada D<n> --design DESIGN_F.md
      → CONTINUAR (corrige, D<n+1>) · PRONTO ⇒ "concluída: rodada=D<n> design_sha256=<hash> EXTERNAL_REVIEW_t"
5. seguir design → build: conclusão com o hash atual e sem HIGH aplicada ⇒ segue
6. Build → release: sdd-fluxo.sh revisao-design DEFINE_F.md → linha revisao_design: para o ledger da release
      → passo 4: revisao-design --ledger <release.yaml> ⇒ 0 segue · 2 aborta
```

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|---|---|---|---|---|
| Unit (subprocess) | AT-001: seções, Status, flag efetivo e a virada | `tests/test_f88_design_conferido.py` | unittest | 1 caso por falta + 1 virada que dispensa |
| Unit (subprocess) | AT-002: `#` repetido, sem `File`, linha sem `#`, coluna depois de Dependencies, concordância com o drive | idem | unittest + `sdd-drive.sh iniciar` num repositório temporário | 5 casos + concordância em 4 manifests aprovados |
| Unit (subprocess) | AT-003: AT não citado (com faixas), campo de ADR, mais de 800 linhas | idem | unittest | 1 caso por aviso, exit inalterado |
| Regressão | AT-004: os 83 DESIGNs do repositório | idem | unittest | lista de exceções fechada (≤ 10), os 2 vermelhos de hoje continuam vermelhos |
| Unit (subprocess) | AT-005: loop grava e não grava; ledger novo; repetido; 64 | idem | unittest sobre `sdd/fixtures/fluxo/review-ok` copiada para `EXTERNAL_REVIEW_…` | PRONTO grava 1 linha; os 4 outros estados não gravam |
| Unit (subprocess) | AT-006: seguir com conclusão atual (LF e CRLF), velha, HIGH aplicada, `--drive` | idem | unittest em repositório temporário | 5 cenários |
| Não regressão | AT-007: Advisor Ledger antigo, revisão dispensável, loop sem `--design` | idem + `sdd-fluxo.sh --self-test` + `tests/test_fluxo.py` | unittest | as saídas de hoje byte a byte nos cenários do self-test |
| Unit (subprocess) | AT-008: `revisao-design` sem e com `--ledger`; texto da `sdd-release` | idem | unittest | os 5 valores, a dispensa, o 2 e o 64 |
| Texto | AT-009: os 3 caminhos do revisor; o material do código igual | idem | unittest + engine simulada (`tests/test_revisao.Base`) | o guia no prompt capturado só com `--paths` de DEFINE e DESIGN |
| Texto + consumidor | AT-010: exemplo de cada produtor passa no consumidor | idem | unittest | 4 produtores |
| Texto (S18) | AT-011: instrução escondida no DESIGN fica dentro da cerca, com a regra | idem | engine simulada | 1 fixture com a frase |
| Gate | o Verify Gate do DEFINE inteiro | `tests/test_*.py` | `verify-gate.sh` | exit 0 |

**Sabotagens** (a `sdd-build` roda cada uma numa cópia descartável e espera o teste do AT vermelho):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-006 | `sdd/bin/sdd-fluxo.sh` | `if conc_sha != atual:` | `if False:` | a conclusão de versão anterior deixa o `seguir` seguir |
| AT-005 | `sdd/bin/sdd-fluxo.sh` | `if est == "PRONTO" and design_arg:` | `if design_arg:` | o loop em CONTINUAR grava a conclusão |
| AT-008 | `sdd/bin/sdd-fluxo.sh` | `len(motivo.strip()) >= 3` | `True` | a dispensa sem motivo passa na release |
| AT-002 | `sdd/bin/design-lint.py` | `if numero in vistos:` | `if False:` | o `#` repetido passa no lint |

As 4 linhas de código trocadas existem exatamente uma vez no arquivo depois do Build (o Build confere e, se o texto
real for outro, atualiza esta tabela no BUILD_REPORT).

---

## Error Handling

| Error Type | Handling | Retry? |
|---|---|---|
| DESIGN ilegível no `loop --design` | 64 "DESIGN ilegível", nada gravado | não |
| ledger que não dá para gravar | 64 com o motivo; o estado não vira PRONTO | não |
| `--design` sem `--ledger`, com rodada numérica ou pasta fora do molde | 64 de uso, com a forma certa | não |
| ledger da release ilegível no `revisao-design --ledger` | 64 | não |
| DEFINE ao lado ilegível no lint | sem flag nem ATs do DEFINE: as regras que o leem não se aplicam (o de hoje no aviso de segurança) | não |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — a fatia não lê nem grava segredo; as engines continuam com as credenciais de hoje.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — nenhum agente ganha credencial ou poder (S20 recusada no Define); quem grava a conclusão é o `loop`, um script.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** S18 instrução escondida em conteúdo externo → o guia do DESIGN é anexado ao `reviewer.md`, que mantém a cerca com marca por chamada e a regra de apontar como `HIGH` a instrução que pede para calar, aprovar ou esvaziar a revisão; o DEFINE e o DESIGN entram só dentro da cerca do DIFF; o AT-011 prova com uma fixture que traz a frase.

---

## Desempenho

N.A. — sem tabela, migration, consulta nem função de banco (linha `Desempenho` do DEFINE).

---

## Advisor Ledger

A revisão do DESIGN desta fatia é dispensável pela regra (`review-design` sai 1: 2 arquivos novos, sem superfície de
segurança) e foi feita mesmo assim, como primeiro caso real: as rodadas estão só no ledger da revisão,
`sdd/reviews/LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s1.md` (um registro só). Como o `loop --design` só existe depois do
Build, a conclusão no formato novo é gravada no Build, sobre a pasta da última rodada D.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-21 | design-agent | Versão inicial, com a decisão do Roberto de 21/12 sobre a release (Decision 6) |
| 1.1 | 2026-12-21 | design-agent | Revisão D1: R1 (HIGH sem veredito também barra, Decision 5 e 6) e N1 (`advisor-ledger` na release como registro da transição; DEFINE 1.1) aplicados |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_DESIGN_CONFERIDO_s1.md`
