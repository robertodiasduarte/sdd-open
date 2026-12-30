# DESIGN: Revisão IRPF automática no fim do Define (F103 s3)

> Como construir o que o `DEFINE_SDD_IRPF_s3.md` contratou: a terceira revisão no passo 14 da `sdd-define`, a trava que
> passa a conhecê-la, a pergunta sobre CPF antes do primeiro revisor, as correções da RTC e a IRPF no `sdd-starter`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF_s3 |
| **Código** | F103.1/s3 |
| **Date** | 2026-12-30 |
| **Author** | design-agent (pipeline pedido pelo Roberto em 2026-12-30, até antes de publicar) |
| **DEFINE** | [DEFINE_SDD_IRPF_s3.md](./DEFINE_SDD_IRPF_s3.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd-define, passo 14: NBC ─► RTC ─► IRPF (cada uma inteira, sobre o DEFINE já atualizado pela anterior)
 ┌───────────────────────────────────────────────────────────────────────────────────────────────┐
 │ <tema>_review.py alarme <DEFINE>                                                              │
 │   ├─ SEM ALARME ─► linha "Revisão <TEMA>" = N.A. — sem termo do alarme                        │
 │   └─ ALARME ─► irpf_review.py cpf <DEFINE> --exigir   (vale para as três)                     │
 │        ├─ saiu 0 (SEM CPF ou CPF DECIDIDO) ─► marcador + aviso ─► revisor ─► decisões ─► linha │
 │        ├─ CPF SEM DECISÃO / CPF NO REGISTRO ─► linha "pendente — CPF sem decisão" + marcador   │
 │        │     ─► uma pergunta: trocar ou manter (manter-cpf) ─► repete a conferência            │
 │        └─ não respondeu ─► nenhum revisor; "falhou — a conferência de CPF não respondeu"       │
 └───────────────────────────────────────────────────────────────────────────────────────────────┘
                                             │ grava
                                             ▼
   DEFINE (3 linhas) + sdd/reviews/<TEMA>_REVIEW_<F>.md + sdd/IRPF_CPF_MANTIDO.md (só os 2 dígitos finais)
                                             │ lê
                                             ▼
   revisoes-define.py (NBC, RTC, IRPF) ◄─ verify-gate.sh ◄─ sdd-design, sdd-ux-review, build, release
                                       ◄─ sdd-fluxo.sh seguir        ◄─ sdd-drive.sh (recusa vizinho antigo)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `scripts/motor_revisao.py` | `cpf --exigir`; `manter-cpf` sem base instalada | Python 3.9+, biblioteca padrão |
| `tema.json` das três revisões | `Revisão IRPF` nas linhas que o alarme ignora; `trilha_rigida` na RTC | JSON |
| `sdd/bin/revisoes-define.py` | a trava passa a ler a linha e o relatório da IRPF | Python 3.9+ |
| `verify-gate.sh`, `sdd-fluxo.sh`, `sdd-drive.sh` | param com a IRPF aberta e com a trava de versão anterior | bash 3.2 e Python |
| Passo 14 da `sdd-define` e a referência dele | ordem, CPF, teto, falha e retomada para três revisões | Markdown |
| `scripts/starter/` | a 23ª skill | tabelas e Markdown |

---

## Key Decisions

### Decision 1: A conferência de CPF é uma opção do verbo `cpf`, que responde pelo código de saída

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** hoje `irpf_review.py cpf` sai 0 tanto com CPF decidido quanto sem decisão; só o texto distingue. O passo 14
precisa de uma resposta que não dependa de interpretar frase (AT-002, AT-012).

**Premissas:** a `sdd-irpf-review` vem no mesmo pacote que a `sdd-nbc-review` e a `sdd-rtc-review`, no Open e no starter.

**Choice:** `irpf_review.py cpf <define> --exigir [--raiz <raiz>]`:

| Situação | Última linha | Saída |
|---|---|---|
| nenhum CPF válido | `RESULTADO: SEM CPF` | 0 |
| todos os números cobertos por um registro completo | `RESULTADO: CPF DECIDIDO — <n>` | 0 |
| sem registro, registro que não cobre todos, ou sem quem, quando ou motivo | `RESULTADO: CPF SEM DECISÃO — <n>` | 1 |
| CPF inteiro escrito à mão no registro | `RESULTADO: CPF NO REGISTRO` | 1 |

Sem `--exigir`, o verbo fica igual ao de hoje. O passo só segue com **saída 0 e uma das duas primeiras linhas**. Qualquer
outra coisa, inclusive o `64` de uma skill anterior que não conhece `--exigir`, é "não respondeu", e nenhum revisor roda.

**Rationale:** a regra de cobertura já existe em `registro_que_cobre`, que a foto da fronteira também usa; a opção nova só a
expõe. Uma skill antiga recusa a opção em vez de liberar em silêncio (LM-085).

**Alternatives Rejected:**
1. Mudar a saída do `cpf` sem opção — quebraria o passo 4 da `sdd-irpf-review` 1.0.0, que lê o texto com saída 0.
2. Levar o recurso `cpf` para os temas da NBC e da RTC — três registros da mesma decisão, e três perguntas.
3. Um script novo em `sdd/bin/` — o starter não tem `sdd/bin/`, e haveria dois validadores de CPF.

**Consequences:** projeto sem a `sdd-irpf-review` não roda a NBC nem a RTC automáticas quando o alarme dispara. A mensagem
diz para atualizar as skills; a dispensa com motivo e a revisão pedida à mão continuam valendo.

---

### Decision 2: `manter-cpf` funciona sem a base do IRPF

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** `manter-cpf` chama `exigir_bases` e sai `BASE NÃO INSTALADA`; num projeto que só dispara a NBC, a pergunta não
teria como ser respondida (AT-012).

**Premissas:** o registro não usa regra nenhuma da base: guarda o DEFINE, os 2 dígitos finais, quem, quando e motivo.

**Choice:** tirar `exigir_bases` do `manter-cpf`. A trava de gravação simultânea do Windows usava o `index.md` de uma base do
tema. O `manter-cpf` passa a usar, com ou sem base, um arquivo vazio na pasta temporária do computador, com o nome calculado
do caminho do projeto: duas sessões no mesmo projeto disputam a mesma trava, mesmo com DEFINEs diferentes, e nada novo
aparece no projeto. No macOS e no Linux a trava já é a da pasta `sdd/`, e o arquivo nem é criado.

**Rationale:** instalar 246 regras num projeto que não trata de IRPF, só para registrar uma decisão, seria pior para o aluno.

**Alternatives Rejected:**
1. Instalar a base antes da pergunta — grava centenas de arquivos que o projeto não usa.
2. Sem trava quando não há base — duas gravações juntas perderiam uma à outra.
3. Travar o DEFINE — dois DEFINEs do mesmo projeto não disputariam nada, e o registro é um só (revisão D1, R2).
4. Travar o próprio registro — no Windows, o arquivo aberto não pode ser trocado no fim da gravação.

**Consequences:** a decisão tomada antes da instalação continua valendo depois dela: o registro é o mesmo arquivo. O
registro continua só com os 2 dígitos finais, como o AT-012 pede, e por isso não distingue dois CPFs de mesmo final: numa
troca posterior, 1 chance em 100 de a decisão antiga valer para o número novo. É o limite aceito na s2 (Decision 5 do
`DESIGN_SDD_IRPF_s2.md`): um código calculado do número inteiro, guardado no projeto, deixaria descobri-lo por tentativa.

---

### Decision 3: CPF sem decisão não gasta tentativa

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** a linha `pendente — tentativa 1 de 2` conta como tentativa usada quando a sessão para no meio. Se ela fosse
gravada antes da pergunta do CPF, quem saísse para pensar perderia uma das duas.

**Premissas:** o `verify-gate.sh` sai 5 com qualquer linha `pendente` e com qualquer marcador aberto.

**Choice:** com `CPF SEM DECISÃO`, o passo grava a linha `pendente — CPF sem decisão` e o marcador
`revisão <TEMA> não rodou — CPF sem decisão`, faz a pergunta e só troca para `tentativa 1 de 2` depois da resposta. A pergunta
mostra a linha do DEFINE e os 2 dígitos finais, nunca o número, e tem três respostas: trocar por um número fictício
(recomendada), manter com quem, quando e motivo, ou parar. Antes de cada despacho das revisões seguintes a conferência roda
de novo; com os mesmos números, ela sai 0 e não há segunda pergunta.

**Rationale:** a sessão que para na pergunta deixa o DEFINE travado, sem gastar tentativa.

**Alternatives Rejected:**
1. Perguntar no começo do passo, antes de qualquer alarme — perguntaria também quando nenhuma revisão vai rodar.
2. Perguntar só antes da IRPF — recusada pelo Roberto na governança.

**Consequences:** a retomada ganha um caso. A `sdd-irpf-review` confere de novo no passo 4 dela, sem nova pergunta.

---

### Decision 4: A trava lê os temas de uma lista só, e trava antiga não vale para a IRPF

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o `init` não troca script que já existe em `sdd/bin/`. Quem atualiza as skills pode ficar com o
`revisoes-define.py` da v2.77.0, que responde `REVISÕES FECHADAS` com achado de IRPF sem decisão (AT-005).

**Premissas:** a palavra `IRPF` não aparece em nenhum `revisoes-define.py` publicado até a v2.77.0.

**Choice:**
- `revisoes-define.py`: `TEMAS` ganha `("IRPF", "/sdd-irpf-review")`, e a expressão que acha as linhas nasce de `TEMAS`;
- `verify-gate.sh` e `seguir`: com linha `Revisão IRPF` no DEFINE e um `revisoes-define.py` ao lado sem `IRPF`, param como
  "revisão não conferida" e mandam atualizar `sdd/bin/`; sem o script ou sem Python, a linha IRPF sozinha já basta para parar;
- `sdd-drive.sh`: `confere_vizinhos` exige `IRPF` no `revisoes-define.py`;
- `sdd-design` e `sdd-ux-review`: conferem lendo quando `grep -c revisoes-define sdd/bin/verify-gate.sh` **ou**
  `grep -c IRPF sdd/bin/revisoes-define.py` dá 0 ou não acha o arquivo. As duas perguntas são necessárias: o `init` põe o
  script que falta ao lado de um `verify-gate.sh` antigo;
- passo 14: a mesma segunda pergunta, uma vez, com aviso ao aluno para atualizar.

**Rationale:** cada caminho até o Design falha fechado, sem depender de o aluno lembrar de atualizar.

**Alternatives Rejected:**
1. Número de versão no script — mais um número a manter; a marca pelo conteúdo já é o padrão do `sdd-drive.sh`.
2. `init` trocar o script — muda o contrato de nunca sobrescrever arquivo do aluno.

**Consequences:** DEFINE sem a linha IRPF segue só com aviso, em qualquer versão (AT-004).

---

### Decision 5: Passo 14 reescrito no mesmo tamanho; o detalhe fica na referência

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** a `SKILL.md` da `sdd-define` tem 487 linhas, com teto de 500, e o passo 14 tem teto de 25 por teste.

**Premissas:** o agente lê `references/revisoes-automaticas.md` antes de começar o passo, como a SKILL já manda.

**Choice:** o passo passa a falar de `<tema>` (nbc, rtc, irpf), em vez de repetir a frase por revisão, e ganha um item curto
para o CPF. Na referência entram as mensagens da IRPF, a seção do CPF, o aviso da trava antiga, o teto de 6 por DEFINE e o
caso novo da retomada. O título e o Status passam a `Revisões NBC, RTC e IRPF`.

**Rationale:** os textos que mudam entre as revisões são poucos: skill, script, relatório e mensagem de N.A.

**Alternatives Rejected:**
1. Passo 15 só para a IRPF — duas cópias da trava, da falha e da retomada.
2. Referência separada para a IRPF — o agente leria um arquivo a mais, com a mesma regra.

**Consequences:** os testes da F87 que fixam "Revisões NBC e RTC" e "4 por DEFINE" mudam; cada linha vai no BUILD_REPORT.

---

### Decision 6: As recusas da RTC são as que a IRPF já tem, por configuração

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o motor recusa, com `trilha_rigida`, achado em relatório `N.A.`, id repetido, quem decide só com traço e
destino que sai do projeto por link. Só a IRPF liga essa chave (AT-011).

**Premissas:** com a chave ligada numa cópia, os 14 casos da RTC continuam aprovados (medido em 2026-12-30).

**Choice:** `recursos.trilha_rigida: true` no `tema.json` da RTC. Nos três `procedimento.md`, uma repetição só, somando
relatório que não saiu e relatório reprovado. Na RTC, o Status com 10 etapas em todos os textos. A NBC muda só nesse texto,
na lista de linhas ignoradas e na frase da fronteira.

**Rationale:** nenhum código novo para a RTC, e a NBC fica como está, porque as recusas novas não foram pedidas para ela.

**Alternatives Rejected:**
1. Ligar a chave também na NBC — fora do escopo do DEFINE.
2. Deixar o limite de revisores só na referência do passo 14 — o procedimento da skill diria o contrário.

**Consequences:** um relatório da RTC já gravado com um desses defeitos passa a ser recusado pelo `conferir`; o motivo sai
na mensagem. O `revisoes-define.py`, que é a trava do gate, não muda de regra para ele.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f103_revisao_automatica.py` | Create | os 12 ATs, por execução e com fixtures negativas; nasce vermelho | (general) | None |
| 2 | `scripts/motor_revisao.py` | Modify | Decisions 1 e 2 | (general) | 1 |
| 3 | `.agents/skills/sdd-nbc-review/scripts/tema.json` | Modify | `Revisão IRPF` nas linhas ignoradas | (general) | 2 |
| 4 | `.agents/skills/sdd-rtc-review/scripts/tema.json` | Modify | idem e `trilha_rigida` | (general) | 2 |
| 5 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 2 |
| 6 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 2 |
| 7 | `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 2 |
| 8 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | Modify | sha do motor, pelo gerador | (general) | 2 |
| 9 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | Modify | sha do motor, pelo gerador | (general) | 2 |
| 10 | `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | Modify | sha do motor e a opção no `--help` | (general) | 2 |
| 11 | `sdd/bin/revisoes-define.py` | Modify | Decision 4 | (general) | 1 |
| 12 | `sdd/bin/verify-gate.sh` | Modify | Decision 4 e mensagens | (general) | 11 |
| 13 | `sdd/bin/sdd-fluxo.sh` | Modify | Decision 4 no `seguir` | (general) | 11 |
| 14 | `sdd/bin/sdd-drive.sh` | Modify | vizinho antigo e a frase da parada | (general) | 11 |
| 15 | `sdd/bin/gate-baseline.sh` | Modify | mensagem com as três revisões | (general) | 12 |
| 16 | `.agents/skills/sdd-define/SKILL.md` | Modify | passo 14, Status, quality gate, fecho, versão | (general) | 2, 11 |
| 17 | `.agents/skills/sdd-define/references/revisoes-automaticas.md` | Modify | Decisions 1, 3 e 5 | (general) | 2, 11 |
| 18 | `.agents/skills/sdd-define/references/como-falar.md` | Modify | a etapa com as três revisões | (general) | 16 |
| 19 | `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | recomenda as três revisões; versão | (general) | 16 |
| 20 | `.agents/skills/sdd-design/SKILL.md` | Modify | Decision 4 na leitura; versão | (general) | 12 |
| 21 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | a mesma lista; versão | (general) | 20 |
| 22 | `.agents/skills/sdd-ux-review/SKILL.md` | Modify | a mesma lista; versão | (general) | 12 |
| 23 | `.agents/skills/sdd-nbc-review/SKILL.md` | Modify | fronteira; versão | (general) | 3 |
| 24 | `.agents/skills/sdd-nbc-review/references/procedimento.md` | Modify | uma repetição só | (general) | 3 |
| 25 | `.agents/skills/sdd-nbc-review/manifest.json` | Modify | versão | (general) | 23 |
| 26 | `.agents/skills/sdd-nbc-review/evals/cases.json` | Modify | versão | (general) | 23 |
| 27 | `.agents/skills/sdd-rtc-review/SKILL.md` | Modify | fronteira; Status; versão | (general) | 4 |
| 28 | `.agents/skills/sdd-rtc-review/references/procedimento.md` | Modify | uma repetição só; Status com 10 etapas | (general) | 4 |
| 29 | `.agents/skills/sdd-rtc-review/manifest.json` | Modify | versão | (general) | 27 |
| 30 | `.agents/skills/sdd-rtc-review/evals/cases.json` | Modify | versão | (general) | 27 |
| 31 | `.agents/skills/sdd-irpf-review/SKILL.md` | Modify | chamada pelo Define; verbo novo; versão | (general) | 2 |
| 32 | `.agents/skills/sdd-irpf-review/references/procedimento.md` | Modify | a linha no DEFINE e o passo do CPF | (general) | 2 |
| 33 | `.agents/skills/sdd-irpf-review/manifest.json` | Modify | versão e a descrição do uso | (general) | 31 |
| 34 | `.agents/skills/sdd-irpf-review/evals/cases.json` | Modify | versão | (general) | 31 |
| 35 | `sdd/templates/DEFINE_TEMPLATE.md` | Modify | a linha `Revisão IRPF` | (general) | 11 |
| 36 | `sdd/templates/fragments/VERIFY_GATE.md` | Modify | o exit 5 das três revisões | (general) | 12 |
| 37 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | o contrato do passo 14 | (general) | 11 |
| 38 | `AGENTS.md.tmpl` | Modify | a IRPF deixa de ser só pedida à mão | (general) | 16 |
| 39 | `docs/cli-conventions.md` | Modify | exit 5 | (general) | 12 |
| 40 | `docs/verify-gate-contract.md` | Modify | exit 5 | (general) | 12 |
| 41 | `docs/pt-BR/verify-gate-contract.md` | Modify | exit 5 | (general) | 12 |
| 42 | `docs/sdd-drive.md` | Modify | a frase da parada | (general) | 14 |
| 43 | `docs/pt-BR/sdd-drive.md` | Modify | a frase da parada | (general) | 14 |
| 44 | `docs/pt-BR/guia-do-aluno.md` | Modify | mapa, exit 5 e a ficha da skill | (general) | 16 |
| 45 | `scripts/starter/lista.txt` | Modify | 23 skills | (general) | 31 |
| 46 | `scripts/starter/openai.tsv` | Modify | a linha da IRPF | (general) | 45 |
| 47 | `scripts/starter/lint-aceitos.tsv` | Modify | citações aceitas da IRPF, se o lint pedir | (general) | 45 |
| 48 | `scripts/starter/raiz/README.md` | Modify | tabela e contagem, nas duas línguas | (general) | 45 |
| 49 | `scripts/starter/raiz/docs/quickstart.md` | Modify | contagem | (general) | 45 |
| 50 | `scripts/starter/raiz/docs/quickstart.pt-BR.md` | Modify | contagem | (general) | 45 |
| 51 | `MANIFEST.txt` | Modify | o teste novo | (general) | 1 |
| 52 | `tests/test_f87_revisoes_automaticas.py` | Modify | só onde fixa duas revisões, 4 por DEFINE ou 22 skills | (general) | 16, 17, 45 |
| 53 | `tests/test_gerar_starter.py` | Modify | 23 skills | (general) | 45 |
| 54 | `tests/test_f26_marca_starter.py` | Modify | 23 skills | (general) | 45 |
| 55 | `tests/test_f27_textos.py` | Modify | Status do passo e versões | (general) | 16, 20 |
| 56 | `tests/test_f14_textos.py` | Modify | versão da `sdd-define` | (general) | 16 |
| 57 | `tests/test_f18_f20_textos.py` | Modify | versões | (general) | 16, 20 |
| 58 | `tests/test_contrato_build_release.py` | Modify | versão da `sdd-design` | (general) | 20 |
| 59 | `tests/test_drive.py` | Modify | a frase da parada e o vizinho novo | (general) | 14 |

**Total Files:** 59

Outro teste que fixe número ou frase daqui entra no Build como ajuste, com a linha citada no BUILD_REPORT.

---

## Recuperação

A mudança é de texto e de programas sem estado. Para voltar: reverter o commit da fatia e publicar um patch. DEFINE que já
tenha a linha `Revisão IRPF` continua válido na versão anterior, que ignora a linha. O registro `sdd/IRPF_CPF_MANTIDO.md`
gravado sem a base é lido pela `sdd-irpf-review` 1.0.0, porque o formato não muda. Nada do aluno é apagado nem convertido.

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| gate que só confere fiação | LM-001 | ✔ tratado | os ATs executam os programas, com o caso que passa e o que falha |
| asserção sem baseline vermelho | LM-002 | ✔ tratado | o arquivo 1 nasce primeiro e roda vermelho |
| commit antes de revisão externa | LM-003 | ✔ tratado | DEFINE, DESIGN e código commitados antes de cada rodada |
| script que só roda num repositório git | LM-006 | ✔ tratado | os projetos fictícios não têm `.git`; os negativos conferem saída e motivo |
| sabotagem que apaga conserto | LM-009 | ✔ tratado | sabotagem numa cópia, depois do commit |
| 11 dígitos seguidos no pacote | LM-012 | ✔ tratado | o CPF fictício dos testes é montado em execução |
| `subprocess` sem encoding e saída em cp1252 | LM-014, LM-030 | ✔ tratado | os testes usam o `Sandbox` de `apoio.py`; um caso com `PYTHONIOENCODING=cp1252` |
| saída graciosa que esconde a falha | LM-017 | ✔ tratado | trava antiga ou ausente com a linha IRPF é exit 5, não aviso |
| versão nova em cópia gerada | LM-022 | ✔ tratado | o motor segue copiado byte a byte |
| texto com `sdd/bin/` em skill do starter | LM-035 | ✔ tratado | `test_gerar_starter` antes do gate |
| arquivo novo sem linha no MANIFEST | LM-037 | ✔ tratado | arquivo 51 |
| `SKILL.md` com teto de 500 linhas | LM-038 | ✔ tratado | Decision 5 |
| teste que pergunta a plataforma | LM-042 | ✔ tratado | constantes de `apoio.py` |
| gate roda sem os documentos do checkout | LM-050 | ✔ tratado | a suíte roda também no checkout inteiro |
| versão só no `SKILL.md` | LM-053, LM-061 | ✔ tratado | arquivos 19, 21, 25, 26, 29, 30, 33, 34 e 55 a 58 |
| log de evidência pela metade | LM-056 | ✔ tratado | log longo fora de `evidence/`, copiado depois do fim |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | o gate procura um `def test_at0nn_` por AT |
| revisão só por leitura | LM-065, LM-066 | ✔ tratado | os trechos deste DESIGN rodam contra o código de hoje antes do Build |
| conserto que cala a sabotagem | LM-068 | ✔ tratado | as sabotagens rodam de novo depois de cada conserto |
| conserto que fura outro AT | LM-071 | ✔ tratado | cada conserto é conferido contra os 12 ATs |
| arquivo local na revisão externa | LM-076 | ✔ tratado | árvore limpa antes de cada rodada |
| `git add -f` leva `.pyc` | LM-077 | ✔ tratado | evidência por caminho exato |
| teste que se pula sem histórico do git | LM-080 | ✔ tratado | a trava da v2.77.0 vira fixture montada no teste, sem ler o git |
| main que anda durante o build | LM-081 | ✔ tratado | `git fetch` antes do gate final |
| suíte com `&` ignora o SIGINT | LM-082 | ✔ tratado | segundo plano da ferramenta, sob `caffeinate` |
| teto de rodadas por fatia | LM-083 | ✔ tratado | ledger próprio da s3 |
| versão anterior que ignora a opção nova | LM-085 | ✔ tratado | Decisions 1 e 4: a recusa conta como falha |
| troca do starter casa texto literal | LM-088 | ✔ tratado | procurar o trecho antigo em `scripts/starter/trocas/` |
| teste de limpeza na sessão do agente | LM-090 | ✔ tratado | falha conhecida; vale o resultado do GitHub |
| `skipped` lido como verde | LM-099 | ✔ tratado | depois do push, conferir o job do gate |
| evidência com CRLF; selo da vitrine; import na sabotagem | LM-048, LM-078, LM-089 | N.A. | sem evidência do Windows, sem CHANGELOG de selo; a sabotagem roda por `discover` |

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | todos | motor, trava e textos dependem dos mesmos nomes e formatos |

---

## Code Patterns

Sem pattern canônico em `sdd/patterns/` para estas camadas.

### Pattern 1: a conferência que responde pela saída

```python
def exigir_registro_do_cpf(raiz, define_rel, achados):
    """Sai 1 se algum CPF do DEFINE não tem registro completo que o cubra, dizendo o que falta; senão, devolve o registro."""
    no_registro = cpfs_do_arquivo(caminho_cpf_mantido(raiz))
    if no_registro:
        sair(EXIT_REPROVADO, "CPF NO REGISTRO", [f"{T.registro_cpf} traz um CPF inteiro, escrito à mão"]
             + linhas_dos_cpfs(no_registro) + ["→ apague o número desse arquivo e rode de novo; não despache o revisor"])
    if not achados:
        return None
    r = registro_que_cobre(raiz, define_rel, achados)
    if r is None:
        sair(EXIT_REPROVADO, f"CPF SEM DECISÃO — {len(achados)}", linhas_dos_cpfs(achados)
             + faltas_do_registro(raiz, define_rel, achados) + [como_manter(), "não despache o revisor"])
    return r
```

### Pattern 2: o que falta em cada registro do DEFINE

```python
def faltas_do_registro(raiz, define_rel, achados):
    out = []
    for r in ler_cpf_mantido(raiz):
        if r["define"] != define_rel:
            continue
        if r["faltam"]:
            out.append(f"{T.registro_cpf}: uma linha deste DEFINE não vale: falta {', '.join(r['faltam'])}")
        elif Counter(m for _, m in achados) - Counter(r["mascaras"]):
            out.append(f"{T.registro_cpf}: a decisão de {r['quando']} não cobre todos os números de agora")
    return out
```

### Pattern 3: a trava de gravação do registro, no Windows

```python
def trava_no_temporario(raiz):
    """Um arquivo vazio por projeto, fora dele: todo `manter-cpf` do projeto disputa o mesmo."""
    nome = hashlib.sha256(os.path.normcase(canon(raiz)).encode("utf-8", "surrogatepass")).hexdigest()[:12]
    caminho = os.path.join(tempfile.gettempdir(), f"sdd-cpf-{nome}.lock")
    os.close(os.open(caminho, os.O_RDWR | os.O_CREAT, 0o600))
    return caminho
```

`manter-cpf` chama `travar_sdd(raiz, lambda: trava_no_temporario(raiz))`; `travar_sdd` só chama a função no ramo do Windows, e
o erro de criar o arquivo cai na recusa que já existe. O `registrar` fica como está.

### Pattern 4: a trava antiga, no `verify-gate.sh`

```bash
tem_linha_irpf() { LC_ALL=C grep -Eq '^[[:space:]]*\|[[:space:]*]*Revis[^|]*IRPF' "${DEFINE_ABS}"; }
confere_revisoes() { # 0 fechadas · 5 aberta · 90 sem o script · 91 sem Python · 92 script que não conhece a IRPF
  [ -f "${BIN_ABS}/revisoes-define.py" ] || return 90
  if tem_linha_irpf && ! LC_ALL=C grep -q 'IRPF' "${BIN_ABS}/revisoes-define.py"; then return 92; fi
  …
}
```

---

## Data Flow

```text
1. sdd-define fecha o passo 13; o passo 14 confere uma vez se sdd/bin/revisoes-define.py conhece a IRPF
   ▼
2. alarme do tema ─ SEM ALARME ─► linha N.A. ──────────────────────────────────┐
   │ ALARME                                                                    │
   ▼                                                                           │
3. cpf --exigir ─ sem decisão ─► linha e marcador do CPF ─► pergunta ─► volta a 3│
   │ saiu 0                                                                    │
   ▼                                                                           │
4. linha "tentativa 1 de 2" + marcador + aviso ─► skill da revisão ─► decisões  │
   ▼                                                                           ▼
5. linha final, marcador sai ───────────────────────► repete de 2 a 5: NBC, RTC, IRPF
   ▼
6. Design, UX review, encadeamento, drive, build e release conferem as três linhas
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| nenhum | só arquivos do projeto; nenhum programa usa rede | — |

---

## Interfaces entre camadas

| De | Para | Contrato |
|---|---|---|
| passo 14 | `irpf_review.py cpf --exigir` | saída 0 com `SEM CPF` ou `CPF DECIDIDO`; o resto não despacha |
| passo 14 | DEFINE | linha `Revisão IRPF` com os mesmos valores das outras duas, e o marcador `revisão IRPF não rodou` |
| `verify-gate.sh`, `seguir` | `revisoes-define.py` | saída 0 fechadas, 5 aberta; linhas `🛑` com o motivo; sem `IRPF` no texto, versão anterior |
| skills de Design e UX | DEFINE e `sdd/reviews/` | a mesma lista de cinco motivos nas três leituras, com `IRPF_REVIEW_<F>.md` |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Execução dos programas | AT-002 a AT-007, AT-011, AT-012 | `tests/test_f103_revisao_automatica.py` | unittest + `apoio.py` | caso que passa e caso que falha em cada If/Then |
| Texto das skills e sequência | AT-001, AT-002, AT-005, AT-007, AT-010, AT-011 | idem | unittest | cada frase contratada, no passo e na referência |
| Starter gerado | AT-009 | idem e `tests/test_gerar_starter.py` | unittest | 23 skills; a IRPF roda sem `sdd/bin/` |
| Não-regressão | AT-008 | `test_f79*`, `test_f87*`, `test_f103_irpf_review`, 3 gabaritos, 62 telas NBC e RTC | unittest e comparação antes/depois | telas iguais, salvo a versão e as recusas do AT-011 |
| Trava antiga | AT-005 | idem | texto da v2.77.0 refeito no teste, conferido pelo comportamento | libera hoje, para com o gate novo |
| Windows | saída em cp1252, CRLF e trava do registro | idem | `PYTHONIOENCODING=cp1252`; `msvcrt` simulado | cada programa mudado; dois DEFINEs do mesmo projeto disputam a mesma trava |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-003 | `sdd/bin/revisoes-define.py` | `("IRPF", "/sdd-irpf-review")` | `("XRPF", "/sdd-irpf-review")` | achado de IRPF sem decisão deixa de parar |
| AT-005 | `sdd/bin/verify-gate.sh` | `then return 92; fi` | `then :; fi` | a trava antiga volta a liberar |
| AT-005 | `sdd/bin/sdd-drive.sh` | `("revisoes-define.py", "IRPF")` | `("revisoes-define.py", "NBC")` | o drive aceita a trava antiga |
| AT-006 | `.agents/skills/sdd-nbc-review/scripts/tema.json` | `"Revisão IRPF"` | `"Revisão XRPF"` | a linha da IRPF dispara a NBC |
| AT-011 | `.agents/skills/sdd-rtc-review/scripts/tema.json` | `"trilha_rigida": true` | `"trilha_rigida": false` | traço no lugar do nome passa |
| AT-012 | `scripts/motor_revisao.py` | `if r is None:` | `if False:` | CPF sem registro libera o despacho |

A sabotagem no motor passa pelo gerador antes do teste, porque a entrada confere o sha.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| conferência de CPF não responde | linha `falhou — a conferência de CPF não respondeu`, marcador e as duas saídas | não |
| CPF sem decisão | linha `pendente — CPF sem decisão`, marcador e a pergunta | depois da resposta |
| relatório ausente ou reprovado | uma repetição só, somando os dois casos | uma vez |
| escrita fora do relatório | encerra a revisão; lista os arquivos, sem apagar | não |
| trava antiga ou ausente | exit 5 com a linha IRPF; aviso sem ela | depois de atualizar |

---

## Configuration

N.A. — nenhuma configuração nova; o recurso da RTC mora no `tema.json` da skill.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — a feature não usa segredo.
2. **Quem vê e quem muda cada tabela:** N.A. — não há banco.
3. **Credencial de cada agente:** o revisor é subagente da sessão do aluno, sem credencial própria. Só grava o relatório; a
   fronteira prova isso.
4. **Cabeçalhos e CORS:** N.A. — não há página nem API.
5. **Itens aplicados no Define:** nenhum novo. Já atendidos: S18 pelos casos com ordem escondida dos gabaritos; S20 e S07
   pelo teto de 2 por revisão e 6 por DEFINE; S17 pela recusa de barra vertical e quebra de linha no registro. O CPF inteiro
   fica só no DEFINE em que a pessoa decidiu mantê-lo: linha, marcador, pergunta e registro levam os 2 dígitos finais.

---

## Desempenho

N.A. — sem banco de dados. A trava lê no máximo quatro arquivos de texto.

---

## Observability

N.A. — programas de terminal; o motivo sai na tela, e o `verify-gate.sh` já grava a saída no trace da feature.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-30 | design-agent | Versão inicial |
| 1.1 | 2026-12-30 | design-agent | Revisão D1: a trava do registro no Windows vale para o projeto inteiro (R2); o limite das máscaras, já aceito na s2, fica escrito (R1) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_IRPF_s3.md`
