# DESIGN: Revisões NBC e RTC automáticas no fim do Define (F87 s3)

> Como construir o que o `DEFINE_SDD_RTC_s3.md` contratou: um verbo `alarme` no motor, o passo 14 da `sdd-define`, uma
> conferência das decisões que todo caminho até o Design e o build usa, os 3 tipos de achado na NBC, a decisão antiga
> que não some e a RTC no `sdd-starter`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC_s3 |
| **Código** | F87.1/s3 |
| **Date** | 2026-12-21 |
| **Author** | design-agent (pipeline pedido pelo Roberto em 2026-12-21, até antes de publicar) |
| **DEFINE** | [DEFINE_SDD_RTC_s3.md](./DEFINE_SDD_RTC_s3.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd-define, passo 14 (uma vez para a NBC, depois uma vez para a RTC)
 ┌──────────────────────────────────────────────────────────────────────────────────────────────┐
 │ <tema>_review.py alarme <DEFINE>                                                             │
 │   ├─ SEM ALARME ─► linha "Revisão <TEMA>" = N.A. — sem termo do alarme                       │
 │   └─ ALARME ─► marcador no DEFINE ─► passos 1 a 9 da skill da revisão ─► linha com as contas │
 │                  fronteira --snapshot … <relatorio>  (guarda a versão já decidida)            │
 │                  revisor fresco (no máximo 2 por revisão)                                    │
 │                  fronteira --comparar …              (cita a versão guardada)                 │
 │                  registrar (troca pede motivo, a anterior fica) ─► conferir ─► aplicar        │
 └──────────────────────────────────────────────────────────────────────────────────────────────┘
                                             │ grava
                                             ▼
        DEFINE (linhas Revisão NBC / RTC)  +  sdd/reviews/<TEMA>_REVIEW_<F>.md  +  sdd/reviews/historico/
                                             │ lê (só as decisões; não precisa da pasta da skill)
                                             ▼
                              sdd/bin/revisoes-define.py  ── 0 · 5
                               ▲                        ▲
        verify-gate.sh [--checar]                sdd-fluxo.sh seguir
         ▲       ▲        ▲      ▲                      ▲
      build    drive  sdd-design  sdd-ux-review    encadeamento
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Motor das revisões | verbo `alarme`; tipos e motivos por tema; relatório antigo na fase final; versão decidida guardada; troca de decisão com motivo; gravação só dentro da raiz | Python 3.9+, biblioteca padrão |
| `sdd/bin/revisoes-define.py` | lê as linhas Revisão NBC/RTC do DEFINE e as decisões do relatório; 0, ou 5 com a revisão e os achados | Python 3.9+, biblioteca padrão |
| `verify-gate.sh` e `sdd-fluxo.sh seguir` | chamam a conferência e param | bash 3.2 |
| Passo 14 da `sdd-define` | conduz as duas revisões, uma de cada vez | Markdown |
| Gerador do starter | 22 skills, com a `sdd-rtc-review` | tabelas de `scripts/starter/` |
| `testes-por-modulo.py` | divide `test_sdd_open.Projeto` em unidades de até 4 testes | Python 3.9+ |

---

## Key Decisions

### Decision 1: O alarme é um verbo do motor, com a mesma função que recusa o N.A.

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-001. A função `alarme()` já existe, mas nenhum verbo a oferece; e ela responde pela frase de N.A. que os
próprios passos 11 a 13 escrevem (I-10, I-11).

**Choice:** `alarme <define>` imprime `→ termo: <rótulo>` por termo e termina em `RESULTADO: ALARME — <n> termo(s)` ou
`RESULTADO: SEM ALARME`, sempre com exit 0; arquivo ausente ou ilegível sai 64. Não lê base nem escopo e não grava. A
limpeza das 5 linhas (Governança, Segurança, Desempenho, Revisão NBC, Revisão RTC) fica **dentro** de `alarme()`:
só linha de tabela da seção `## Technical Context`, fora de cerca, cuja 1ª célula é um dos 5 nomes. Assim o verbo, o
N.A. e o "fora da jurisdição" usam a mesma regra.

**Rationale:** uma regra só; o passo 14 nunca despacha por um termo que o `conferir` ignoraria, nem o contrário.

**Alternatives Rejected:**
1. Exit 10 para `ALARME` — um erro do interpretador poderia ser lido como "sem alarme" ou "com alarme"; a palavra final
   é inequívoca, e a ausência dela é falha.
2. Tirar também as sessões `### Governança` e `### Segurança` das clarificações — o AT-001 manda disparar em qualquer
   outro lugar.

**Consequences:** o passo 14 lê a última linha, não o exit; saída sem uma das duas palavras conta como falha.

---

### Decision 2: A trava é um script de `sdd/bin/` que lê só as decisões

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-003 a AT-006 e a premissa A-003. A skill da revisão pode estar em `~/.claude/skills`; o `verify-gate.sh`
não sabe onde. E repetir o `conferir` final reprovaria o DEFINE em que um achado aplicado criou teste novo (I-12).

**Choice:** `sdd/bin/revisoes-define.py <DEFINE> [--raiz <raiz>]`, sem importar o motor. Para cada tema (NBC, RTC):

| Linha do Technical Context | Relatório `sdd/reviews/<TEMA>_REVIEW_<F>.md` | Resultado |
|---|---|---|
| ausente | qualquer | aviso com a frase pronta, citando os achados sem decisão, se houver; não muda o exit |
| `N.A. — <motivo>` | não existe, ou todo achado decidido | ok |
| `dispensada — <motivo>`, com `<nome>, <data>` na 3ª célula | não existe, ou todo achado decidido | ok |
| `dispensada` sem motivo, nome ou data | — | 5, citando o campo |
| `<TEMA>_REVIEW_<F>.md · …` | existe, legível, todo achado decidido | ok |
| `<TEMA>_REVIEW_…` | não existe, não se lê, ou é de outra feature | 5 |
| qualquer valor | existe, mas fora da forma | 5, citando o que falta |
| `pendente…`, `falhou…`, vazia ou outra coisa | — | 5 |
| qualquer valor | algum achado sem decisão completa | 5, citando os achados |

Na forma: Resultado com valor aceito, seção `## Achados`, todo título com `A<n>` lido como achado e nenhuma linha
`**Decisão:**` solta. A âncora é exata: `**Decisão anterior:**` nunca é lida como decisão vigente.

Decisão completa: aplicar, recusar ou adiar; quem; data e hora em UTC; motivo na recusa e no adiamento. Só o relatório
NBC de forma antiga (nenhum achado com tipo) é aceito com adiamento sem motivo (AT-009). Conflito aplicado pede a
`Leitura escolhida`. Dentro de cerca, linha não conta. Data aceita: `AAAA-MM-DD` ou `DD/MM/AAAA` válida.

`verify-gate.sh` chama o script depois do marcador e **antes** da linha Governança, também em `--checar` e nunca em
`--print` (assim, parar pela Governança prova que as revisões passaram); 5 vira
`CLARIFICAR` com a mensagem própria. `sdd-fluxo.sh seguir` chama o mesmo script, depois da conferência do marcador, em
todo par de fases. O drive e a release já usam o `verify-gate.sh`. Sem Python utilizável (`lib/python.sh`), ou sem o
`revisoes-define.py` ao lado, e com uma das linhas no DEFINE, os dois param dizendo o que instalar ou atualizar; sem as
linhas, só avisam. Aí a linha é achada em bash só por bytes ASCII (`LC_ALL=C`, `Revis` seguido de `NBC` ou `RTC` numa
linha de tabela): na dúvida, para. O `confere_vizinhos` do drive passa a exigir a marca `revisoes-define` no
`verify-gate.sh`.

**Rationale:** um leitor pequeno, junto do gate, funciona com a skill instalada em qualquer lugar.

**Alternatives Rejected:**
1. Chamar `nbc_review.py`/`rtc_review.py` a partir do gate — depende da pasta da skill, da base e do escopo.
2. `awk` dentro do `verify-gate.sh` — dois formatos de título e acentos em bytes, sem teste por função.
3. Conferir só o marcador — o AT-003 pede parar mesmo com a linha dispensada ou N.A.

**Consequences:** a forma da linha Decisão passa a ter dois leitores; um teste passa os mesmos relatórios pelos dois e
exige a mesma resposta sobre cada achado, com as 5 fixtures fora da forma e com `**Decisão anterior:**`.

---

### Decision 3: O Design e o UX review param pelo `--checar`, e só pelo exit 5

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-004 e I-19, I-24: as duas skills, chamadas à mão, não conferem nada.

**Choice:** o passo 1 das duas começa por `bash sdd/bin/verify-gate.sh --checar <DEFINE>`: 5 ⇒ parar antes de escrever,
com o motivo em palavras, salvo quando o motivo é só `GOVERNANÇA NÃO REVISADA` com a linha ausente (aí avisa e segue, como
hoje; o build continua parando); 64 ⇒ avisar que o DEFINE não tem gate válido e voltar ao Define; 0 ⇒ seguir. Sem `sdd/bin/`,
ou quando o `verify-gate.sh` do projeto não contém `revisoes-define` (versão anterior), a skill abre o DEFINE e os
relatórios e para nos mesmos casos da tabela da Decision 2: linha pendente, falhou ou dispensa sem campo; achado sem
decisão, quem, data e hora ou motivo. O modo web da `sdd-design`
ganha a mesma leitura, porque é o caminho do projeto sem o `init`.

**Rationale:** a mesma conferência para todos os caminhos.

**Alternatives Rejected:** 1. Chamar o `revisoes-define.py` direto — deixaria passar o marcador e a governança.

**Consequences:** um DEFINE sem a linha Governança (anterior à v2.4.0) segue indo ao Design com aviso, e para no build,
como hoje.

---

### Decision 4: A NBC liga os tipos e o registro, sem ligar o recurso de conflito

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-007 e AT-008. `recursos.conflito` da RTC traz junto as duas leituras obrigatórias e a interpretação
adotada, que estão fora do escopo na NBC.

**Choice:** no `tema.json` da NBC: `tipos: true`, `motivos` com os 2 aceitos, `adiar_com_motivo: true` e
`aceita_sem_tipo: true`, mais os verbos `alarme`, `registrar` e `aplicar`. No motor: `T.motivos` (padrão: os 3), e
`T.adiar_com_motivo` (padrão: o valor de `conflito`). O `registrar` só escreve `Leitura escolhida` com `conflito`; o
`aplicar` só escreve `data-base` com `data_base`. Os rótulos ("Premissa contábil", "Premissa tributária") saem dos
textos do tema.

**Relatório antigo:** com `aceita_sem_tipo`, o título de 4 campos cuja força é uma das duas conhecidas é lido como
"sem tipo". Na fase revisor, reprova. Na final, é aceito só quando **nenhum** achado tem tipo; misturado reprova.

**Rationale:** a recomendação por "regra que muda no período" quebraria com o escopo por ano (I-14); assim ela não tem
como ser pedida.

**Alternatives Rejected:** 1. Ligar `conflito` na NBC — exigiria base própria e tabela de interpretações.

**Consequences:** os 10 relatórios do gabarito NBC ganham o tipo, pelo veredito; nenhum veredito muda.

---

### Decision 5: A versão já decidida é guardada pela própria foto da fronteira

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-014 (G04). O revisor regrava o relatório com tudo `pendente`; um passo a mais no procedimento seria
esquecido.

**Choice:** `fronteira --snapshot <raiz> <estado> [<relatorio>]`. Se o relatório existe e tem achado decidido, o motor
grava antes da foto uma cópia fiel em `sdd/reviews/historico/<nome>--<AAAAMMDDTHHMMSSZ>-<8 do sha256>.md`, confere os
bytes e segue; a cópia com o mesmo sha não se repete. Sem conseguir guardar, sai 1 (`DECISÃO ANTERIOR NÃO GUARDADA`) e
não grava a foto. Sem o 3º argumento, a própria foto guarda todo relatório do tema já
decidido em `sdd/reviews/`: a cópia existe sempre antes de o revisor começar. Aprovado o `--comparar`, o motor escreve no relatório novo a linha
`**Revisão anterior:** <caminho da cópia mais recente>`; o `conferir` final reprova o relatório que tem cópia guardada
e não a cita, ou cita arquivo que não existe.

**Troca de decisão:** no `registrar`, decisão, leitura, quem ou motivo diferente do já gravado exige `--motivo`, e a
linha antiga inteira fica logo abaixo, como `- **Decisão anterior:** …`, sem apagar as anteriores a ela. Nada diferente,
ou só a hora, não muda nenhum arquivo.

**Rationale:** a foto é obrigatória (sem o selo dela não há comparação), então ninguém precisa lembrar.

**Alternatives Rejected:**
1. Um verbo `guardar` separado — depende de a sessão lembrar.
2. Confiar no git — o aluno pode não ter feito commit entre as revisões.

**Consequences:** `sdd/reviews/historico/` cresce uma cópia por revisão refeita; a cópia guardada cita a anterior a ela.

---

### Decision 6: A gravação fica dentro da raiz do projeto

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-011 (aviso W4 da s2).

**Choice:** `registrar` e `aplicar` resolvem os links (`canon`) do relatório e do DEFINE e recusam, antes de ler o
conteúdo, o que não está dentro da raiz (`--raiz`, ou a que `achar_raiz` acha a partir do relatório). A raiz sai do
caminho como foi chamado, sem resolver o link (`os.path.abspath`), e a contenção compara o caminho resolvido: um link
para outro projeto fica fora.

**Rationale:** a conferência já existe para a fronteira (`dentro()`).

**Alternatives Rejected:** 1. Recusar qualquer link — quebraria quem tem o projeto inteiro atrás de um link.

**Consequences:** quem usa um relatório fora do projeto precisa trazê-lo para dentro.

---

### Decision 7: A entrada segue o link só quando o arquivo é o link

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-010 e I-35.

**Choice:** nas duas entradas, `AQUI` continua a pasta do caminho chamado; só se o próprio arquivo é um link, passa a
ser a pasta do arquivo de verdade.

**Rationale:** com link da pasta inteira, nada muda, inclusive a `sdd-kb` irmã que a fronteira vigia.

**Alternatives Rejected:** 1. `realpath` sempre — trocaria a pasta irmã vigiada quando a pasta da skill é um link.

**Consequences:** um `motor_revisao.py` posto ao lado do link nunca é usado.

---

### Decision 8: Passo 14 curto na SKILL, detalhe na referência; no máximo 2 revisores

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-002, AT-006, AT-015 e o teto de 500 linhas da SKILL (I-36).

**Choice:** `### 14. Revisões NBC e RTC` com até 25 linhas e `references/revisoes-automaticas.md` com o detalhe: os
textos, os marcadores, a retomada e as 2 saídas. Ordem fixa: NBC inteira, com decisões e `aplicar`, depois o alarme da
RTC sobre o DEFINE já atualizado. Falha é: revisor sem relatório, `conferir --fase revisor` reprovado ou escrita fora
do relatório. As duas primeiras permitem 1 redespacho; a escrita fora encerra a revisão na hora, porque a pessoa precisa
olhar os arquivos. Nos dois casos, a sessão regrava no DEFINE a linha `falhou — <motivo>` e o marcador, mesmo que o revisor
os tenha apagado. O marcador diz `tentativa n de 2`, para o teto valer também depois de uma sessão interrompida. A
revisão pedida à mão grava a mesma linha antes do despacho e a atualiza no fim.

**Rationale:** 2 é o teto que as skills já usam; a escrita fora do relatório não se resolve tentando de novo.

**Alternatives Rejected:** 1. Duplicar os 9 passos da revisão na `sdd-define` — duas cópias do mesmo procedimento.

**Consequences:** para dispensar depois de uma revisão descartada, a pessoa apaga o relatório descartado antes: com
achado `pendente` no disco, a dispensa não vale (AT-006). A mensagem diz isso.

---

### Decision 9: Dividir a classe lenta por nome, sem mudar o resto da suíte

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-013 e I-17.

**Choice:** `GRUPO_DA_CLASSE = {"test_sdd_open.Projeto": 4}`, com `GRUPO` (8) para as outras.

**Rationale:** a parte de 7 testes passou de 600 s; com 4, a média cai para ~340 s.

**Alternatives Rejected:**
1. `GRUPO = 4` para todas — dobra os processos da suíte sem motivo.
2. Só subir o teto — uma classe pendurada demoraria mais para aparecer.

**Consequences:** se a A-001 não se confirmar na CI, o número muda num lugar só.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f87_revisoes_automaticas.py` | Create | os 15 ATs, com execução e fixtures negativas; nasce vermelho | (general) | None |
| 2 | `scripts/testes-por-modulo.py` | Modify | Decision 9 | (general) | 1 |
| 3 | `scripts/motor_revisao.py` | Modify | Decisions 1, 4, 5 e 6 | (general) | 1 |
| 4 | `.agents/skills/sdd-nbc-review/scripts/tema.json` | Modify | tipos, motivos, verbos e textos | (general) | 3 |
| 5 | `.agents/skills/sdd-rtc-review/scripts/tema.json` | Modify | verbo `alarme` e rótulo da premissa | (general) | 3 |
| 6 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | Modify | Decision 7, sha do motor, `--help`, marca de aceite S16 | (general) | 3 |
| 7 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | Modify | idem | (general) | 3 |
| 8 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 3 |
| 9 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 3 |
| 10 | `.agents/skills/sdd-nbc-review/evals/relatorios/*.md` | Modify | os 23 achados ganham o tipo | (general) | 4 |
| 11 | `sdd/bin/revisoes-define.py` | Create | Decision 2 | (general) | 1 |
| 12 | `sdd/bin/verify-gate.sh` | Modify | chama o 11; mensagem e exit 5 | (general) | 11 |
| 13 | `sdd/bin/sdd-fluxo.sh` | Modify | o `seguir` chama o 11 | (general) | 11 |
| 43 | `sdd/bin/sdd-drive.sh` | Modify | `confere_vizinhos` exige a marca `revisoes-define` | (general) | 12 |
| 44 | `tests/test_drive.py` | Modify | a marca nova na lista de vizinhos | (general) | 43 |
| 14 | `.agents/skills/sdd-define/SKILL.md` | Modify | passo 14, quality gate, fecho, versão | (general) | 3, 11 |
| 15 | `.agents/skills/sdd-define/references/revisoes-automaticas.md` | Create | o detalhe do passo 14 | (general) | 3, 11 |
| 16 | `.agents/skills/sdd-define/references/como-falar.md` | Modify | a etapa das revisões | (general) | 14 |
| 17 | `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | recomenda as duas revisões; versão | (general) | 14 |
| 18 | `.agents/skills/sdd-design/SKILL.md` | Modify | Decision 3; versão | (general) | 12 |
| 19 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | leitura do relatório; versão | (general) | 18 |
| 20 | `.agents/skills/sdd-ux-review/SKILL.md` | Modify | Decision 3; versão | (general) | 12 |
| 21 | `.agents/skills/sdd-nbc-review/SKILL.md` | Modify | tipos, registrar, aplicar; versão | (general) | 4 |
| 22 | `.agents/skills/sdd-nbc-review/references/procedimento.md` | Modify | passos 4, 5, 7, 8, 9, aplicação e a linha no DEFINE da revisão pedida à mão | (general) | 4 |
| 23 | `.agents/skills/sdd-nbc-review/references/revisor.md` | Modify | tipos e recomendação no brief | (general) | 4 |
| 24 | `.agents/skills/sdd-nbc-review/references/como-falar.md` | Modify | mensagens dos tipos e do adiar | (general) | 22 |
| 25 | `.agents/skills/sdd-nbc-review/assets/NBC_REVIEW_TEMPLATE.md` | Modify | título com tipo e a recomendação | (general) | 4 |
| 26 | `.agents/skills/sdd-rtc-review/SKILL.md` | Modify | alarme, histórico; versão | (general) | 5 |
| 27 | `.agents/skills/sdd-rtc-review/references/procedimento.md` | Modify | passos 4, 6 e 8 (histórico, troca e a linha no DEFINE da revisão pedida à mão) | (general) | 5 |
| 28 | `sdd/templates/DEFINE_TEMPLATE.md` | Modify | as duas linhas no Technical Context | (general) | 11 |
| 29 | `sdd/templates/fragments/VERIFY_GATE.md` | Modify | o exit 5 das revisões | (general) | 12 |
| 30 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | o contrato do script novo | (general) | 11 |
| 31 | `scripts/starter/lista.txt` | Modify | 22 skills | (general) | 26 |
| 32 | `scripts/starter/openai.tsv` | Modify | a linha da RTC | (general) | 31 |
| 33 | `scripts/starter/lint-aceitos.tsv` | Modify | casos de aluno da RTC, se o lint pedir | (general) | 31 |
| 34 | `scripts/starter/raiz/README.md` | Modify | tabela e contagem, em português e inglês | (general) | 31 |
| 35 | `scripts/starter/raiz/docs/quickstart.md` | Modify | contagem | (general) | 31 |
| 36 | `scripts/starter/raiz/docs/quickstart.pt-BR.md` | Modify | contagem | (general) | 31 |
| 37 | `docs/pt-BR/guia-do-aluno.md` | Modify | contagem, mapa com as duas revisões, exit 5 | (general) | 14 |
| 38 | `docs/cli-conventions.md` | Modify | o script novo e os exits | (general) | 11 |
| 39 | `MANIFEST.txt` | Modify | os arquivos novos do pacote | (general) | 1, 11, 15 |
| 40 | `tests/test_f79_nbc_s2.py` | Modify | só onde fixa achado sem tipo na fase revisor ou adiar sem motivo | (general) | 4 |
| 41 | `tests/test_gerar_starter.py` | Modify | 22 skills | (general) | 31 |
| 42 | `tests/test_f27_textos.py` | Modify | o Status com o passo novo, se fixado | (general) | 14 |

**Total Files:** 44

Outros testes que fixem versão de skill ou contagem entram no Build como ajuste de número e são listados no BUILD_REPORT.

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| gate que só confere fiação | LM-001 | ✔ tratado | os ATs executam os scripts, com o caso que passa e o que falha; sabotagens abaixo |
| asserção sem baseline vermelho | LM-002 | ✔ tratado | o arquivo 1 nasce primeiro e roda vermelho |
| commit antes de revisão externa | LM-003 | ✔ tratado | DEFINE e DESIGN commitados antes da revisão; código idem |
| script que só roda num repositório git | LM-006 | ✔ tratado | `revisoes-define.py` recebe a raiz e não chama git; os negativos conferem exit e motivo |
| 11 dígitos seguidos no pacote | LM-012 | ✔ tratado | nome da cópia com `T` entre data e hora e só 8 do sha |
| `subprocess` sem encoding no Windows | LM-014 | ✔ tratado | `encoding="utf-8", errors="replace"` nos testes; saída do script reconfigurada |
| saída do Python em cp1252 | LM-015 | ✔ tratado | `revisoes-define.py` reconfigura os canais antes da 1ª linha; teste com `PYTHONIOENCODING=cp1252` |
| saída graciosa que esconde a falha | LM-017 | ✔ tratado | sem Python e com as linhas no DEFINE, exit 5, não aviso |
| marca de origem em cópia gerada | LM-022 | ✔ tratado | o motor segue copiado byte a byte |
| texto com `sdd/bin/` em skill do starter | LM-035 | ✔ tratado | o texto da `sdd-define` e da `sdd-design` vai no modo web sem `sdd/bin/`; `test_gerar_starter` antes do gate |
| arquivo novo sem linha no MANIFEST | LM-037 | ✔ tratado | arquivo 39 |
| SKILL.md com teto de 500 linhas | LM-038 | ✔ tratado | passo 14 com até 25 linhas; detalhe na referência |
| versão só no SKILL.md | LM-053, LM-061 | ✔ tratado | SKILL, modo web e as linhas da versão no mesmo commit |
| `grep` com emoji no Git Bash | LM-059 | ✔ tratado | a leitura das linhas é do Python |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | `test -f` e um grep por AT no `cmd` |
| suíte com `&` ignora o SIGINT | LM-082 | ✔ tratado | segundo plano da ferramenta, sob `caffeinate` |
| troca do starter casa texto literal | LM-088 | ✔ tratado | `grep` do trecho antigo em `scripts/starter/trocas/` antes de mudar |
| caso de gabarito tirado do histórico | LM-040 | N.A. | nenhum caso novo; só o tipo nos relatórios gravados |

---

## Contrato de aceite

Revisor em contexto fresco, 2026-12-21; 5 propostas. No pipeline autônomo pedido pelo Roberto, decididas pelo agente
[auto]; só entrou o que torna o critério mais verificável. Evidência: `sdd/reports/evidence/SDD_RTC_s3/AVAL-0*.log`.

| # | Alvo | Decisão | Como ficou |
|---|---|---|---|
| 1 | AT-003: relatório ilegível contava como 0 achados | ACEITA | "fora da forma" sai 5; 5 fixtures negativas e 2 positivas |
| 2 | AT-005: DEFINE sem a linha e com achado pendente só avisa | ACEITA em parte | a revisão pedida à mão e a descartada gravam a linha, e a trava vale. RECUSADO mudar o exit sem a linha: contraria a resposta do Roberto ("só avisa"); o aviso cita os achados. Levar a ele no fim do Build |
| 3 | AT-014 e AT-008: mesma decisão com outra pessoa ou motivo | ACEITA | Decision 5, "Troca de decisão" |
| 4 | AT-004: `sdd/bin/` atualizado pela metade | ACEITA | Decisions 2 e 3; `sdd-drive.sh` no manifest |
| 5 | Verify Gate: comentário e gabarito encolhido passavam | ACEITA | `def test_at0nn_` por AT e o total exato dos 2 gabaritos |

Observações também acolhidas: lista fixa dos 85 DEFINEs na medida do alarme (aceita `features/` ou `archive/`), sabotagem
da dispensa, contador de tentativa no marcador, e a união das fatias comparada com a lista do `unittest`.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | todos | motor, trava e textos dependem dos mesmos nomes e formatos |

---

## Code Patterns

Sem pattern canônico em `sdd/patterns/` para estas camadas. `candidato a pattern: conferência de sdd/bin em Python`.

### Pattern 1: as linhas que o alarme não conta

```python
LINHAS_DE_REVISAO = ("Governança", "Segurança", "Desempenho", "Revisão NBC", "Revisão RTC")

def sem_linhas_de_revisao(texto):
    """O DEFINE sem as linhas que os passos 11 a 14 escrevem na tabela do Technical Context (fora de cerca)."""
    out, cerca, secao = [], False, False
    for l in texto.splitlines(keepends=True):
        if re.match(r"\s*(```|~~~)", l):
            cerca = not cerca
        elif not cerca and re.match(r"##\s", l):
            secao = bool(re.match(r"##\s+Technical Context\b", l))
        elif not cerca and secao and l.lstrip().startswith("|"):
            nome = l.strip().strip("|").split("|")[0].strip().strip("*").strip()
            if nome in LINHAS_DE_REVISAO:
                continue
        out.append(l)
    return "".join(out)
```

### Pattern 2: a decisão completa, na trava

```python
def falta_na_decisao(a, antigo):
    dec = a["decisao"]
    if dec["decisao"] not in ("aplicar", "recusar", "adiar"):
        return "sem decisão"
    if vazio(dec["quem"]):
        return "sem quem decidiu"
    if not RE_QUANDO.fullmatch(dec["quando"]):
        return "sem data e hora em UTC"
    if vazio(dec["motivo"]) and (dec["decisao"] == "recusar" or (dec["decisao"] == "adiar" and not antigo)):
        return "sem motivo"
    if dec["decisao"] == "aplicar" and a["leituras"] and vazio(dec["leitura"]):
        return "sem a leitura escolhida"
    return None
```

### Pattern 3: a entrada chamada por um link do arquivo

```python
AQUI = os.path.dirname(os.path.abspath(__file__))
if os.path.islink(os.path.abspath(__file__)):   # link só do arquivo: o motor fica ao lado do arquivo de verdade
    AQUI = os.path.dirname(os.path.realpath(__file__))
```

### Pattern 4: a gravação dentro da raiz

```python
def exigir_dentro(raiz, resultado, *caminhos):
    fora = [c for c in caminhos if not dentro(c, raiz)]
    if fora:
        sair(EXIT_REPROVADO, resultado, [f"fora da raiz do projeto: {c}" for c in fora] + ["nada foi gravado"])
```

---

## Data Flow

```text
1. sdd-define fecha o passo 13
   ▼
2. alarme NBC ─ SEM ALARME ─► linha N.A. ─────────────────────────┐
   │ ALARME                                                       │
   ▼                                                              │
3. marcador + aviso (a IA lê o DEFINE inteiro; até 2 revisores)   │
   ▼                                                              │
4. foto (guarda a versão decidida) → revisor → foto → conferir    │
   ▼                                                              │
5. uma pergunta por achado → registrar → conferir final → aplicar │
   ▼                                                              ▼
6. linha com as contas, marcador sai ───────────────► repete de 2 a 6 com a RTC
   ▼
7. Design, UX review, encadeamento, drive e build conferem as decisões
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| nenhum | só arquivos do projeto; nenhum script usa rede | — |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — a feature não usa segredo.
2. **Quem vê e quem muda cada tabela:** N.A. — não há banco.
3. **Credencial de cada agente:** o revisor é subagente da sessão do aluno, sem credencial própria. Só grava o
   relatório; a fronteira prova isso.
4. **Cabeçalhos e CORS:** N.A. — não há página nem API.
5. **Itens aplicados no Define:** S20 (agente com poder demais e sem teto). O revisor NBC e o RTC podem ler o projeto e
   gravar só `sdd/reviews/<TEMA>_REVIEW_<F>.md`; teto de 2 por revisão e 4 por DEFINE; quem desliga é a pessoa,
   interrompendo a sessão (o marcador fica) ou dispensando com motivo, nome e data. Escrita fora do relatório descarta a
   revisão sem apagar nada. Os 3 `exec` do motor recebem a marca `sdd-seguranca: aceito S16`, com o motivo: o texto
   executado é o que teve o sha256 conferido.

---

## Desempenho

N.A. — sem banco de dados. O script novo lê no máximo 3 arquivos de texto.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Execução dos scripts | AT-001, AT-003 a AT-011, AT-014, AT-015 | `tests/test_f87_revisoes_automaticas.py` | unittest + `apoio.py` | caso que passa e caso que falha em cada If/Then |
| Texto das skills | AT-002, AT-004, AT-006, AT-012, AT-015 | idem | unittest | cada frase contratada, no passo e na referência |
| Starter gerado | AT-012 | idem e `tests/test_gerar_starter.py` | unittest | 22 skills; a RTC roda sem `sdd/bin/` |
| Divisão da suíte | AT-013 | idem | unittest | unidades de até 4; união das 16 fatias sem falta nem repetição |
| Não-regressão | AT-009 | `test_f87*`, `test_f79*`, 2 gabaritos | unittest | tudo verde; relatório antigo aceito só na fase final |
| Windows | saída em cp1252 e CRLF | idem | `PYTHONIOENCODING=cp1252` | cada script novo ou mudado |
| Medida do alarme | critério de sucesso | idem | unittest | até 18 (NBC) e 10 (RTC) nos 85 DEFINEs medidos, por lista fixa de nomes |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-003 | `sdd/bin/revisoes-define.py` | `return "sem decisão"` | `return None` | achado `pendente` deixa de parar o gate |
| AT-003 | `sdd/bin/revisoes-define.py` | `return "sem quem decidiu"` | `return None` | decisão sem nome passa |
| AT-006 | `sdd/bin/revisoes-define.py` | `return "dispensa sem nome"` | `return None` | dispensa sem nome passa |
| AT-011 | `scripts/motor_revisao.py` | `if not dentro(c, raiz)]` | `if False]` | o `registrar` grava fora da raiz |
| AT-014 | `scripts/motor_revisao.py` | `- **Decisão anterior:**` | `- **Descartada:**` | a decisão trocada deixa de ficar legível |

A sabotagem no motor passa pelo gerador antes do teste, porque a entrada confere o sha.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| skill da revisão ausente ou `MOTOR ALTERADO` | linha `falhou — <motivo>`, marcador fica, 2 saídas | não |
| revisor sem relatório ou reprovado | 1 redespacho com foto nova | 1 vez |
| escrita fora do relatório | descarta, lista os arquivos, para | não |
| cópia da versão decidida não gravada | exit 1 antes da foto; nada muda | depois de liberar a escrita |
| sessão interrompida | o marcador já está no DEFINE; retomada pelo passo 14 | sessão nova |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Onde |
|---|---|---|---|---|
| R1@claude | Design passa a parar DEFINE sem a linha Governança | MED | APLICADA | Decisions 2 e 3 |
| R2@claude | raiz achada a partir do próprio relatório | MED | REBATIDA_EVIDENCIA | `scripts/motor_revisao.py:1275` usa `abspath`, não o link resolvido; Decision 6 diz isso e ganha teste |
| R3@claude | cópia só depois de o revisor sobrescrever | MED | APLICADA | Decision 5: a foto guarda antes |
| R4@claude | leitura sem `sdd/bin/` mais fraca | LOW | APLICADA | Decision 3 |
| R5@claude | achar a linha com acento em bash | LOW | APLICADA | Decision 2: só bytes ASCII; na dúvida, para |
| R6@claude | `Decisão anterior` lida como vigente | LOW | APLICADA | Decision 2: âncora exata, com teste nos dois leitores |
| N1 | passo 14 e o teto de 500 linhas | MED | REBATIDA_EVIDENCIA | 463 + 25 = 488; `tests/test_conversa.py:86` reprova acima de 500; LM-038 acima |

O codex terminou em 24 s sem achados, o que não conta como revisão; os 6 achados são do 2º revisor (claude).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-21 | design-agent | Initial version |
| 1.1 | 2026-12-21 | design-agent | Revisão D1 (5 aplicadas, 2 rebatidas) e contrato de aceite |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_RTC_s3.md`
