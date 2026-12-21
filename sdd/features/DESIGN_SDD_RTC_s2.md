# DESIGN: Revisor `sdd-rtc-review` avulso, sobre o motor comum (F87 s2)

> Como construir o que o `DEFINE_SDD_RTC_s2.md` contratou: o motor das revisões sai do `nbc_review.py` para um
> arquivo-fonte único, copiado byte a byte para dentro das skills NBC e RTC; o que é de cada tema mora num `tema.json`
> da skill; a RTC ganha escopo por período, regime e documentos, 3 tipos de achado, conflito com as duas leituras e a
> interpretação adotada na `rtc-proprio`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC_s2 |
| **Código** | F87.1/s2 |
| **Date** | 2026-12-20 |
| **Author** | design-agent (pipeline autorizado pelo Roberto até a release) |
| **DEFINE** | [DEFINE_SDD_RTC_s2.md](./DEFINE_SDD_RTC_s2.md) |
| **Status** | Ready for Build — o Build espera a F79 s2 na main (Decision 12) |
| **Base lida** | `nbc_review.py` da branch `sdd-nbc-s2` (1.786 linhas, commit 42c53614), não o da main |

---

## Architecture Overview

```text
   repositório do SDD Open (fora da skill)                      dentro de cada skill (o que o aluno recebe)
  ┌───────────────────────────────┐   gerar-motor-revisao.py   ┌──────────────────────────────────────────────┐
  │ scripts/motor_revisao.py      │ ─── copia byte a byte ───► │ sdd-nbc-review/scripts/motor_revisao.py      │
  │ (fonte única do motor)        │ ─── e grava o sha256 ────► │ sdd-nbc-review/scripts/nbc_review.py  (entrada)│
  └───────────────────────────────┘     na linha MOTOR_SHA256  │ sdd-nbc-review/scripts/tema.json      (dados) │
               │                                               ├──────────────────────────────────────────────┤
               │ --conferir (teste de divergência, AT-001)     │ sdd-rtc-review/scripts/motor_revisao.py      │
               ▼                                               │ sdd-rtc-review/scripts/rtc_review.py  (entrada)│
        exit 1 se uma cópia ou um sha difere                   │ sdd-rtc-review/scripts/tema.json      (dados) │
                                                               └──────────────────────────────────────────────┘
  entrada (nbc_review.py / rtc_review.py):
    1. sys.dont_write_bytecode = True        (nada de __pycache__ na pasta da skill: a fronteira vigia)
    2. sha256(motor_revisao.py) == MOTOR_SHA256 ?  não ⇒ RESULTADO: MOTOR ALTERADO, exit 1
    3. carrega o motor pelo caminho (importlib), lê tema.json, motor.main(tema, argv, doc=__doc__)

  projeto do aluno (RTC):
    sdd/kb/rtc-legislacao/ ─┐  (instaladas da semente na 1ª vez; nunca sobrescritas)
    sdd/kb/rtc-documentos-fiscais/ ─┤──► funil (vigência × período, alcance.json × regime e documentos)
    sdd/kb/rtc-proprio/ ────┘        (criada no 1º "aplicar" de conflito; regras do aluno + interpretacoes.md)
    sdd/RTC_ESCOPO.md ───────────────► escopo (período de/até, regimes, documentos)
    DEFINE ──► revisor fresco (brief references/revisor.md) ──► sdd/reviews/RTC_REVIEW_<F>.md
           ──► conferir --fase revisor ──► registrar (uma decisão por achado) ──► conferir (final) ──► aplicar
                                             └─ conflito + aplicar ⇒ interpretação adotada em rtc-proprio
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Fonte do motor | tudo que as duas revisões têm de igual: leitura de regra e de relatório, funil por modo, conferência, alarme, jurisdição, fronteira, gabarito, semente, novidades/decidir (NBC), registrar/aplicar (RTC) | Python 3.9+, só biblioteca padrão |
| Gerador do motor | copia a fonte para cada skill da lista e regrava a linha `MOTOR_SHA256` da entrada; `--conferir` só compara | Python 3.9+ |
| `tema.json` (um por skill) | o que é de cada tema: nomes, bases, escopo, modo do funil, alcance, alarme, jurisdições, recursos ligados (tipos, conflito, data-base, aviso de base velha) | JSON |
| Entrada da skill | `nbc_review.py` e `rtc_review.py`: confere o motor, carrega o tema, chama o motor | Python 3.9+ |
| Skill `sdd-rtc-review` | SKILL.md, procedimento, brief do revisor, moldes, semente, 14 casos | Markdown + JSON |
| `rtc-proprio` do aluno | regras próprias (mesmo formato) e `interpretacoes.md`, a tabela das leituras adotadas | Markdown |

---

## Key Decisions

### Decision 1: Fonte única do motor copiada byte a byte por um gerador

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** o Brainstorm (decisão 8) quer um lugar só para corrigir, e cada skill tem de funcionar sozinha na própria
pasta: o gerador do `sdd-starter` copia a pasta da skill sem `sdd/bin` (AT-002).

**Choice:** a fonte é `scripts/motor_revisao.py`, no repositório do Open. `scripts/gerar-motor-revisao.py` copia os
bytes dela, sem cabeçalho nem marca, para `.agents/skills/<skill>/scripts/motor_revisao.py` das skills da lista fixa
`("sdd-nbc-review", "sdd-rtc-review")` e regrava, na entrada de cada skill, a única linha
`MOTOR_SHA256 = "<64 hex>"`. `--conferir` não grava: sai 1 listando cada skill cuja cópia difere da fonte ou cuja
linha `MOTOR_SHA256` não é o sha256 da fonte. O aviso "não edite a cópia; edite `scripts/motor_revisao.py` e rode o
gerador" fica na docstring da própria fonte, então viaja igual para as cópias.

**Rationale:** cópia idêntica é o que o teste de divergência consegue provar com um `cmp`; uma marca de origem por
cópia mudaria a cada geração (LM-022).

**Alternatives Rejected:**
1. Motor em `sdd/bin/` — quebra a cópia do starter e a skill instalada sozinha.
2. RTC importando o motor de dentro da NBC — a RTC passaria a depender da NBC instalada, e todo ajuste do motor
   obrigaria versão nova da skill contábil.
3. Cabeçalho "GERADO de…" na cópia — a cópia deixa de ser igual à fonte e o teste fica mais fraco.

**Consequences:** mudar o motor exige rodar o gerador e subir a versão das duas skills (o `check-versions` cobra);
em troca, um bug corrigido na fonte chega às duas no mesmo commit.

---

### Decision 2: O tema mora num `tema.json` declarativo; o motor conhece dois modos de funil

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** "o que é de cada tema num arquivo de dados dentro da skill" (Brainstorm, decisão 8): bases, perguntas do
escopo, alcance, termos do alarme, tipos de achado. NBC e RTC filtram de jeitos diferentes: a NBC pelo ano e pela fonte
da regra (tabela `ALCANCE`); a RTC pelo período e pela família da regra (o `alcance.json` de cada base).

**Choice:** `scripts/tema.json` em cada skill, com as chaves:

| Chave | NBC | RTC |
|---|---|---|
| `nomes` | script `nbc_review.py`, escopo `sdd/NBC_ESCOPO.md`, relatório `NBC_REVIEW`, registro `sdd/NBC_SEMENTE.md`, variável `NBC_SEMENTE`, semente `semente/nbc-kb.json`, prefixo da pasta temporária `nbc-` | `rtc_review.py`, `sdd/RTC_ESCOPO.md`, `RTC_REVIEW`, —, `RTC_SEMENTE`, `semente/rtc-kb.json`, `rtc-` |
| `bases` | `{"prefixo": "nbc-"}` | `{"lista": ["rtc-legislacao", "rtc-documentos-fiscais"], "propria": "rtc-proprio"}` |
| `escopo.campos` | Porte (lista: grande, pequena, micro) · Setor (lista: nenhum, sem-fins-lucrativos, agronegocio) · Ano (ano) | Período (período `de AAAA-MM-DD até AAAA-MM-DD\|aberto`) · Regimes (lista: regular, simples, simples-por-fora, mei) · Documentos (lista: nfe, nfce, nfse, cte, bpe, nenhum) |
| `funil.modo` | `ano-e-fonte`, com a tabela `alcance` (padrões de fonte → portes, setor) e `demais` | `periodo-e-familia` (alcance lido do `alcance.json` de cada base) |
| `alarme` | os 28 termos de hoje + `excecao_orgao` (receita + federal/estadual/municipal) | os 31 termos do AT-011, sem exceção |
| `jurisdicoes`, `homonimos`, `forma_de_pais` | as listas de hoje | as mesmas |
| `base_sempre_tocada` | `nbc-quadro-geral` | `null` |
| `recursos` | todos desligados | `tipos`, `conflito`, `data_base`, `aviso_base_velha_dias: 60`, `frase_final`, `registrar`, `aplicar` |
| `verbos` | instalar, funil, conferir, fronteira, gabarito, semente, novidades, decidir | instalar, funil, conferir, fronteira, gabarito, semente, registrar, aplicar |

Cada regex do alarme e das listas é dado (string) no JSON; o motor compila. Mensagens que citam o nome do script, do
escopo ou das perguntas do escopo saem de `nomes` e de `escopo.pergunta` (a NBC guarda o texto de hoje à letra).

**Rationale:** um terceiro tema custa um arquivo de dados e, se filtrar de outro jeito, um modo novo no motor, não uma
cópia do programa.

**Alternatives Rejected:**
1. Tema como módulo Python com ganchos — mais flexível, mas deixa código de tema fora da fonte única e do teste de
   divergência.
2. Um modo de funil genérico configurável (dimensões livres) — prepara um terceiro tema que ninguém pediu (YAGNI).

**Consequences:** o `tema.json` da NBC fica longo (a tabela `ALCANCE` e os 28 termos migram para ele); em troca, o
motor não cita NBC nem RTC em nenhum lugar (teste: `grep -ci 'nbc\|rtc'` na fonte só acha a docstring).

---

### Decision 3: A entrada carrega o motor pelo caminho, sem bytecode, e confere o sha256 antes

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** a fronteira vigia a pasta da skill instalada fora do projeto até nos `__pycache__` (F79 s2, AT-010 de
lá). Um `import` comum gravaria `motor_revisao.cpython-3x.pyc` na pasta da skill entre a foto de antes e a de depois:
alarme falso de "a revisão mexeu na própria skill". E a impressão digital que o aluno confere com `shasum` (passo 6) é
a da entrada: um motor adulterado ao lado dela passaria.

**Choice:** a entrada faz `sys.dont_write_bytecode = True`, calcula o sha256 de `motor_revisao.py` da própria pasta e,
diferente de `MOTOR_SHA256`, sai 1 com `RESULTADO: MOTOR ALTERADO` sem executar o motor; igual, carrega-o com
`importlib.util.spec_from_file_location` a partir desse caminho exato (nada vem do `sys.path`). O `skill:` da fronteira
continua o sha256 da entrada (o `test_f79_nbc_s2` confere isso), e a entrada prende o motor pelo sha.

**Rationale:** conferir a entrada com uma ferramenta do sistema passa a provar as duas peças; nenhuma escrita nova
aparece na pasta da skill.

**Alternatives Rejected:**
1. `import motor_revisao` com `sys.path` — grava bytecode e aceita um `motor_revisao.py` plantado na pasta atual.
2. `skill:` como sha das duas peças juntas — muda a impressão digital que os testes da F79 e o procedimento da NBC
   usam.

**Consequences:** a entrada muda sempre que o motor muda (a linha do sha); o gerador a regrava, e o teste de
divergência cobra.

---

### Decision 4: A NBC muda de estrutura e não de comportamento; a prova é dupla

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** AT-002: `test_f79*` sem mudança. Os testes rodam o `nbc_review.py` como subprocesso, e o gabarito de 10
casos roda direto no gate. Há saídas que nenhum teste fixa.

**Choice:** (1) o `nbc_review.py` vira entrada de ~60 linhas, com a mesma docstring (o `--help` a imprime); o motor
reproduz cada mensagem de hoje a partir do `tema.json`. (2) No Build, antes de apagar o código antigo, uma comparação
de caracterização: o `nbc_review.py` antigo e o novo rodam os mesmos 30 comandos (os 8 verbos sobre as fixtures dos
testes da F79 e os 10 casos do gabarito) e a saída e o exit têm de ser iguais byte a byte; o log fica em
`sdd/reports/evidence/SDD_RTC_s2/caracterizacao-nbc.txt`, sem caminho absoluto. (3) A versão da NBC sobe para o
próximo patch (1.1.1, se a F79 s2 chegar com 1.1.0): nada muda para o aluno.

**Rationale:** os testes fixam o que a F79 contratou; a caracterização pega a mensagem que ninguém testou.

**Alternatives Rejected:**
1. Só o `test_f79*` — passaria com uma mensagem trocada que nenhum teste lê.
2. Deixar a NBC fora do motor nesta fatia — volta a duplicar ~1.000 linhas, o que o Brainstorm recusou.

**Consequences:** a caracterização é evidência de uma vez, não teste permanente: depois dela, o `test_f79*` guarda o
contrato.

---

### Decision 5: Escopo RTC em `sdd/RTC_ESCOPO.md`, 3 campos, com mais de um valor

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** decisão 1 do Brainstorm e AT-004.

**Choice:** molde `assets/RTC_ESCOPO_TEMPLATE.md`:

```markdown
# Escopo RTC do projeto

- **Período:** de 2027-01-01 até aberto
- **Regimes:** regular, simples
- **Documentos:** nfe, nfse
```

`Período` aceita `de AAAA-MM-DD até AAAA-MM-DD` ou `de AAAA-MM-DD até aberto`; `até` antes de `de` é falta. Listas
separadas por vírgula ou ponto e vírgula, sem acento e em minúsculas; valor fora da lista é falta. Com falta, `funil` e
`conferir` saem 3 (`ESCOPO AUSENTE`) listando as faltas e "faça as 3 perguntas (período, regimes, documentos)".

**Rationale:** o mesmo formato de linha da NBC (`- **Campo:** valor`), lido pelo mesmo leitor do motor.

**Alternatives Rejected:** 1. YAML — o aluno edita à mão um Markdown que já conhece da NBC.

**Consequences:** a data é dia, não mês: um sistema que começa em março de 2027 escreve `2027-03-01`.

---

### Decision 6: Funil RTC — vigência que cruza o período, família pelo `alcance.json`, nada some em silêncio

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** AT-005 e decisões 3, 11 e 16 do Brainstorm.

**Choice:**
- **Vigência:** a regra entra quando `de <= escopo.ate` (ou fim aberto) e (`ate` nulo ou `ate >= escopo.de`).
- **Família:** a de prefixo mais longo do `alcance.json` da base que é igual ao id ou vem seguida de `-` no id (a
  regra `como_casa` que a s1 já testa). A regra entra quando `regimes` é `todos` ou cruza os do escopo, **e**
  `documentos` é `todos` ou cruza os do escopo.
- **Sem família no `alcance.json`** (regra que o aluno acrescentou numa base RTC): entra, com a marca `sem alcance`.
- **`rtc-proprio`:** toda regra cuja vigência cruza o período entra, com a marca `regra sua`; família e alcance não
  filtram.
- **Interpretações adotadas** (Decision 8) saem numa seção à parte do `funil`, uma linha por interpretação:
  `INTERPRETAÇÃO · <regra> · leitura <id> · válida|vencida|incompleta|duplicada`.

A linha de cada regra no `funil` é `id · título · status · base · data-base <AAAA-MM-DD>|regra sua · <marca>`, e a
última `RESULTADO: FUNIL — <f> de <t> regras (período … · regimes … · documentos …)`.

**Rationale:** erro de inclusão custa uma regra a mais para o revisor; erro de exclusão esconde a regra do contador
(o critério da s1 para o `alcance.json`).

**Alternatives Rejected:** 1. Copiar o funil da NBC (família desconhecida cai em "grande" e some) — é o defeito que o
Brainstorm levou à F79.

**Consequences:** num escopo estreito, a `rtc-proprio` aparece inteira; é o que o aluno escreveu, e ele quer ver.

---

### Decision 7: Relatório RTC — tipo no título do achado, motivo fechado, duas leituras e data-base em cada citação

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** AT-006, AT-007, AT-010 e as observações G05 e G20 do revisor de governança.

**Choice:** molde `assets/RTC_REVIEW_TEMPLATE.md`. O cabeçalho:

```markdown
# RTC_REVIEW: <FEATURE>

> ⚠️ Base com <n> dias: pode haver nota técnica nova depois de <data-base>. Confira as regras citadas antes de aceitar.

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_<F>.md
**Escopo:** período de 2027-01-01 até aberto · regimes regular · documentos nfe, nfse
**Data da revisão:** 2026-12-20
**Data-base:** 2026-12-19 · 1 dia
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-documentos-fiscais, rtc-legislacao.
**Cobertura:** <n> ATs · <c> correções · <a> aprimoramentos · <r> recomendações · <d> de acordo sem achado · <f> fora da base
**Motivo:** —
```

A linha do aviso só existe com mais de 60 dias, e é a 1ª linha depois do título (AT-010). A idade é contada da
`Data-base` mais antiga das duas bases RTC (o `Data-base:` do `index.md`) até a `Data da revisão`; na fase revisor, a
`Data da revisão` tem de ser o dia de hoje (UTC), que o `conferir` recebe por `--hoje AAAA-MM-DD` no teste e no
gabarito (com o dia do relatório gravado).

O achado:

```markdown
### A3 · AT-005 · de acordo · recomendação · Confira antes de aceitar — fontes em conflito

- **Motivo da recomendação:** conflito entre fontes
- **Regras:** [CRED-EXTINCAO-DEBITO](../kb/rtc-legislacao/rules/CRED-EXTINCAO-DEBITO.md) · data-base 2026-12-19
- **O que o DEFINE diz:** …
- **Leitura A — CRED-EXTINCAO-DEBITO:** …
- **Leitura B — DEC12955-2026:** …
- **Premissa sugerida:** …
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —
```

| Veredito do AT | Tipo do achado | Força |
|---|---|---|
| divergente | correção | `Corrigir` ou `Confira antes de aceitar — <motivo>` |
| incompleto, e o requisito que falta (`novo`) | aprimoramento | idem |
| de acordo | recomendação, só com `Motivo da recomendação` entre os 3: conflito entre fontes, premissa ou data não confirmada, regra que muda no período | `Confira antes de aceitar — <motivo>` |
| fora da base | nenhum achado | — |

O `conferir` (com `recursos.tipos` e `recursos.conflito` ligados) reprova também:
- motivo que a regra não sustenta: `conflito entre fontes` sem regra citada com `conflito_com`; `premissa ou data não
  confirmada` sem regra `status: premissa`; `regra que muda no período` sem regra que comece ou acabe dentro do período
  (`muda_no_periodo`, Pattern 2; com fim aberto, o `ate` preenchido também conta — decisão do Roberto, 2026-12-20);
- mais de uma recomendação `regra que muda no período` no mesmo AT (a transição agrupada: uma recomendação lista todas
  as regras `TRANS-*` do período);
- citação de regra de base RTC sem `data-base <a do index.md da base>` na linha `Regras`, ou de regra da `rtc-proprio`
  sem `regra sua`;
- AT que cita (na tabela ou num achado) regra do funil com `conflito_com` e sem interpretação adotada válida, sem um
  achado desse AT com `Leitura A — <regra>` e uma `Leitura <X> — <id>` para cada id do `conflito_com`, e força
  `Confira antes de aceitar — fontes em conflito` (AT-007);
- falta da última linha `A skill recomenda; o contador decide e responde.` (G20).

A `SKILL.md` e o `como-falar.md` dizem ao aluno, antes do despacho, que o revisor de IA lê o DEFINE inteiro e que
público ou privado é escolha dele (G05).

**Rationale:** cada regra do Brainstorm vira algo que o programa confere sem IA.

**Alternatives Rejected:** 1. Tipos no lugar dos vereditos — perde a conferência da NBC (decisão 6 do Brainstorm).

**Consequences:** o título do achado da RTC tem 5 partes; o leitor do motor aceita 4 (NBC) ou 5 (com `tipos`).

---

### Decision 8: Interpretação adotada numa tabela da `rtc-proprio`, presa ao sha256 da regra

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** AT-008, AT-013 (G04) e AT-014 (G10).

**Choice:** `sdd/kb/rtc-proprio/interpretacoes.md`, uma tabela só:

```markdown
| Regra | Versão (sha256) | Leitura adotada | Data-base | Quem | Quando (UTC) | Motivo | Relatório | Situação |
|---|---|---|---|---|---|---|---|---|
| CRED-EXTINCAO-DEBITO | 3f2a… (64 hex) | DEC12955-2026 | 2026-12-19 | Ana Souza | 2026-12-20T14:02Z | … | sdd/reviews/RTC_REVIEW_X.md | válida |
```

- **Versão** é o sha256 do arquivo da regra com fim de linha normalizado (o `sha_texto` do motor).
- **Válida** = Situação `válida`, todos os campos preenchidos e na forma (versão com 64 hex, data-base `AAAA-MM-DD`,
  quando `AAAA-MM-DDTHH:MMZ`; AT-013, revisão D1, R3) e a versão igual ao sha256 da regra hoje.
  Sha diferente ou regra que sumiu ⇒ `vencida` (calculado, nunca gravado); campo vazio ⇒ `incompleta`; duas válidas
  para a mesma regra e versão ⇒ as duas `duplicada`, e `funil` e `conferir` reprovam (AT-014).
- Só o verbo `registrar` grava nesta tabela (Decision 9). Trocar de leitura grava a linha nova e muda a Situação da
  anterior para `substituída em <quando>`; nada é apagado.
- A `rtc-proprio` nasce no 1º `registrar … aplicar --leitura`: `index.md` (do molde `assets/RTC_PROPRIO_TEMPLATE.md`,
  `Revisado por: <quem>`), `rules/` vazia, `log.md`, `interpretacoes.md`, e a entrada no `sdd/kb/_index.yaml`.
- Regra do aluno em `rtc-proprio/rules/` usa o formato das bases e pode declarar `conflito_com` (decisão 16): o
  `conflito_com` dela aceita id de regra das bases RTC ou id de fonte.

**Rationale:** o contador lê a tabela sem ferramenta; a chave natural (regra, versão) deixa o programa conferir
validade e duplicidade.

**Alternatives Rejected:**
1. Uma regra `INTERP-*.md` por interpretação — mistura decisão com regra e entra no funil como regra citável.
2. Guardar só a escolha no relatório — o relatório é de um DEFINE; a interpretação vale para o projeto.

**Consequences:** editar a tabela à mão é possível; o que ficar incompleto ou duplicado deixa de valer e o conflito
volta, que é o lado seguro.

---

### Decision 9: Dois verbos novos na RTC — `registrar` (uma decisão por achado) e `aplicar` (premissa e pendência no DEFINE)

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** na NBC, a skill (o agente) escreve a linha de decisão no relatório; o AT-016 (S17) pede que linha forjada
seja recusada e o AT-009 pede premissa e pendência no DEFINE. Isso precisa ser programa, para ser testado.

**Choice:**
- `rtc_review.py registrar <relatorio> <achado> aplicar|recusar|adiar --quem <nome> --quando <AAAA-MM-DDTHH:MMZ>
  [--motivo <t>] [--leitura <id>] [--raiz <raiz>]` — valida tudo antes de gravar (quem, motivo e leitura sem `|`, sem
  quebra de linha, sem caractere de controle, até 200 caracteres; `--quando` só na forma `AAAA-MM-DDTHH:MMZ` (o
  `quando_valido` do `decidir` da F79 s2), recusada qualquer outra (ex.: `ontem`); recusa e adiamento com motivo;
  achado de conflito com `aplicar` exige `--leitura`, um dos ids das leituras do achado, e `--motivo`); grava só a linha `Decisão` do
  achado e, no conflito aplicado, a linha da `interpretacoes.md` (criando a `rtc-proprio` se faltar). Leitura igual à
  válida ⇒ nada gravado na tabela (`JÁ ADOTADA`); leitura diferente ⇒ substitui (Decision 8). Entrada ruim ⇒ exit 1,
  `DECISÃO NÃO GRAVADA`, sha256 de `sdd/` igual antes e depois.
- `rtc_review.py aplicar <relatorio> <define> [--raiz <raiz>]` — só com o `conferir` final aprovado; grava no DEFINE,
  entre `<!-- revisao-rtc:<relatorio>:inicio -->` e `…:fim` (dentro de `## Revisão RTC — premissas e pendências`,
  criada antes de `## Out of Scope`), uma linha por recomendação aplicada
  (`- Premissa tributária (A3 · AT-005): <premissa> — regra <id> · data-base <d> · <relatorio>`) e uma por
  achado adiado (`- Pendência adiada (A2 · AT-003): <força> — motivo: <m> · <relatorio>`); rodar de novo troca o bloco
  do mesmo relatório, sem duplicar. A `<premissa>` é a `Premissa sugerida` só na recomendação sem conflito; no achado
  de conflito aplicado, é o texto da linha `Leitura <X> — <id>` cujo id é a `Leitura escolhida` da decisão, com o
  prefixo `leitura adotada <id>:`, e o `conferir` final reprova o conflito aplicado sem `Leitura escolhida` que seja um
  dos ids das leituras do achado ou sem a linha válida dessa leitura na `interpretacoes.md` (revisão D1, R2: a premissa
  gravada nunca contraria a leitura que o contador escolheu). Correção e aprimoramento aplicados continuam sendo reescritos pela skill (o
  agente), como na NBC.

**Rationale:** o que o aluno digita passa por um só lugar que valida; o DEFINE ganha linhas que o Design lê sem mudar a
`sdd-design`.

**Alternatives Rejected:** 1. O agente escreve tudo, como na NBC — o AT-016 não teria teste.

**Consequences:** a NBC não oferece estes verbos nesta fatia (fora do `verbos` do tema dela); a s3 decide.

---

### Decision 10: Gabarito RTC de 14 casos, com a conferência do Roberto gravada

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** AT-012 e o sinal de conclusão do Define: os 3 positivos são conferidos pelo Roberto, como contador, antes
do Build.

**Choice:** `evals/casos/<id>/` com `DEFINE.md` e `RTC_ESCOPO.md` (e `rtc-proprio/` no caso de conflito); os 10 DEFINEs
da NBC são copiados para dentro da RTC (cada skill sozinha). `evals/gabarito.json` no formato da NBC, com 3 campos
novos no esperado (`tipo`, `motivo`, `regra`, opcionais) e `resultado` aceitando lista; `at`, `veredito` e `regra`
também aceitam lista (basta um achado que case com qualquer valor dela), porque o motor aceita um veredito só por AT
e o revisor pode ancorar o mesmo achado em dois ATs vizinhos (avaliação do gabarito, 2026-12-20). Achado a mais não
reprova; o gabarito não tem campo para proibir achado. Cada caso positivo real traz
`conferido_por` e `conferido_em`; `gabarito` reprova caso real com esperados e `conferido_por` vazio ou
`PENDENTE DE REVISÃO`. Os esperados dos 3 positivos e dos 4 sintéticos, conferidos e aprovados pelo Roberto em 2026-12-20T19:52Z com os
ajustes da avaliação independente, estão em `sdd/anexos/F87/gabarito-positivos-s2.md`. Os 14 relatórios são gravados por revisor fresco, um por caso, com o
procedimento da skill (passos 4 a 7), no Build.

**Rationale:** o gabarito prova o que o contador conferiu, não o que o agente achou.

**Alternatives Rejected:** 1. Gabarito proposto e aceito pelo agente — o contador responde pela leitura (DEC-3).

**Consequences:** o Build não grava `gabarito.json` dos positivos antes da conferência.

---

### Decision 11: Versões e lugar nas listas

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Choice:** `sdd-rtc-review` nasce 1.0.0 (`SKILL.md`, `manifest.json`, `evals/cases.json`); a NBC sobe um patch nos
3 lugares e em todo teste que fixa o número (LM-061: `git grep -nF '<versão>' -- tests .agents/skills/sdd-nbc-review`);
o Open sobe minor na release (skill nova). A RTC entra no `MANIFEST.txt`, nos READMEs, no `AGENTS.md.tmpl` e no guia do
aluno; **não** entra no starter (s3).

**Rationale:** o `check-versions --base origin/main` cobra a versão de toda skill mexida.

**Consequences:** os testes que fixam a contagem de skills do pacote mudam de N para N+1; os do starter não.

---

### Decision 12: Ordem com a F79 s2 e base do Build

| **Status** | Accepted | · | **Date** | 2026-12-20 |

**Context:** decisões 7 e 17 do Brainstorm; a F79 s2 ainda está no Build (BUILD_REPORT gravado, fora da main).

**Choice:** o Build começa só com a F79 s2 na main: `git fetch` e `git merge --ff-only origin/main` (ou merge, se a
branch tiver commits da s2 da F87), conferir `git log origin/main --grep="F79 s2\|SDD_NBC"` e reler o diff do
`nbc_review.py` entre o commit 42c53614 da branch e a main (A-001 do DEFINE). Mudou o que é motor ⇒ este DESIGN ganha
uma revisão antes do código. Antes do Verify Gate final, a LM-081: `git diff --stat <base>..origin/main --
.agents/skills/sdd-nbc-review scripts/` e rebase se a main mexeu.

**Consequences:** a frente pode ficar parada; quem decide a ordem, se a F79 s2 demorar, é o Roberto.

**Base lida no Build (2026-12-20):** a F79 s2 entrou na main em e829d86f (`nbc_review.py` com 1.987 linhas). O diff
desde 42c53614 fica na fronteira (inventário, trava do Windows) e em `novidades`/`decidir`, dentro de funções que
migram inteiras para o motor: nenhuma decisão deste DESIGN mudou. Dois testes da F79 s2 carregam a entrada como módulo,
trocam `gravar` (ou o `fcntl`) e chamam `main(argv)`; para eles passarem sem mudança (AT-002), a entrada expõe as
funções do motor e, no `main`, passa ao motor a função que o teste trocou (Pattern 1 ganha essa ponte).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `scripts/motor_revisao.py` | Create | fonte única do motor (Decisions 1, 2, 6 a 9) | (general) | None |
| 2 | `scripts/gerar-motor-revisao.py` | Create | copia o motor e grava `MOTOR_SHA256`; `--conferir` | (general) | 1 |
| 3 | `.agents/skills/sdd-nbc-review/scripts/tema.json` | Create | o tema NBC, com as mensagens de hoje | (general) | None |
| 4 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | Modify | vira entrada (Decision 3), mesma docstring | (general) | 2, 3 |
| 5 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | Create | cópia gerada | gerador | 1, 2 |
| 6 | `.agents/skills/sdd-nbc-review/SKILL.md`, `manifest.json`, `evals/cases.json` | Modify | versão patch; `nucleo` com o motor e o tema | (general) | 4, 5 |
| 7 | `.agents/skills/sdd-rtc-review/scripts/tema.json` | Create | o tema RTC | (general) | None |
| 8 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | Create | entrada da RTC | (general) | 2, 7 |
| 9 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | Create | cópia gerada | gerador | 1, 2 |
| 10 | `.agents/skills/sdd-rtc-review/semente/rtc-kb.json` | Create | gerada de `sdd/kb/rtc-legislacao` e `rtc-documentos-fiscais` | (general) | 8, 9 |
| 11 | `.agents/skills/sdd-rtc-review/assets/RTC_ESCOPO_TEMPLATE.md`, `RTC_REVIEW_TEMPLATE.md`, `RTC_PROPRIO_TEMPLATE.md` | Create | moldes (Decisions 5, 7, 8) | (general) | None |
| 12 | `.agents/skills/sdd-rtc-review/references/procedimento.md` | Create | os passos, as mensagens fixas, os 3 tipos, conflito, registrar e aplicar | (general) | 8, 11 |
| 13 | `.agents/skills/sdd-rtc-review/references/revisor.md` | Create | brief do revisor fresco (5 campos; DEFINE e base são dado) | (general) | 11 |
| 14 | `.agents/skills/sdd-rtc-review/references/como-falar.md` | Create | glossário, Status, perguntas por tipo e por conflito, aviso G05 | (general) | None |
| 15 | `.agents/skills/sdd-rtc-review/SKILL.md` | Create | a skill, v1.0.0, ≤ 500 linhas (LM-038) | (general) | 8, 11–14 |
| 16 | `.agents/skills/sdd-rtc-review/manifest.json`, `evals/cases.json` | Create | núcleo, caminhos, pendências; 14 cenários | (general) | 15 |
| 17 | `.agents/skills/sdd-rtc-review/evals/casos/<14 casos>/` | Create | 10 DEFINEs da NBC + 4 sintéticos, cada um com `RTC_ESCOPO.md` | (general) | 11 |
| 18 | `.agents/skills/sdd-rtc-review/evals/gabarito.json` | Create | esperados conferidos pelo Roberto (Decision 10) | (general) | 17 |
| 19 | `.agents/skills/sdd-rtc-review/evals/relatorios/<14>.md` | Create | gravados por revisor fresco | revisor fresco | 8–15, 17 |
| 20 | `tests/test_f87_motor_comum.py` | Create | AT-001, AT-002 | (general) | 1–9 |
| 21 | `tests/test_f87_rtc_review.py` | Create | AT-003 a AT-016 (fixtures negativas) e a marca de conferido do AT-012 | (general) | 7–19 |
| 22 | `MANIFEST.txt` | Modify | todas as linhas novas (LM-037) | (general) | 1–21 |
| 23 | `README.md`, `README.pt-BR.md`, `AGENTS.md.tmpl`, `docs/pt-BR/guia-do-aluno.md` | Modify | a skill nova e a contagem do pacote | (general) | 15 |
| 24 | testes que fixam a contagem de skills do pacote ou a versão da NBC (o que o `git grep` e a suíte acusarem) | Modify | N → N+1; versão da NBC | (general) | 6, 23 |
| 25 | `sdd/anexos/F87/gabarito-positivos-s2.md` | Create | gabarito conferido e aprovado pelo Roberto (já neste Design) | design-agent | None |
| 26 | `sdd/reports/evidence/SDD_RTC_s2/caracterizacao-nbc.txt` | Create | NBC antiga × nova, saída e exit iguais (Decision 4) | (general) | 4, 5 |
| 27 | `sdd/kb/rtc-documentos-fiscais/rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md`, `log.md` | Modify | "Emissor Nacional (Web ou API)", como a fonte `NFSE-NOT-20261029-SN`, conferida antes de editar; linha no log (decisão do Roberto, 2026-12-20) | (general) | None (antes do 10) |

**Total Files:** 27 entradas (≈ 75 arquivos: os 14 casos têm 2 ou 3 arquivos cada e os 14 relatórios 1 cada)

---

## Landmines aplicáveis

Varredura rodada em 2026-12-20 com `playbook-lint.sh --grep` para: skill, semente, fronteira, gerador, cópia, starter,
MANIFEST, pycache, UTF-8, Windows, `_index.yaml`, subprocess, gabarito, check-versions, fim de linha, importlib,
README, contagem. Entradas abertas inteiras.

| LM | Veredito | Como |
|---|---|---|
| LM-012 (número longo no pacote) | ✔ tratado | o sha256 inteiro só aparece na `interpretacoes.md` do projeto do aluno; nos arquivos do pacote (moldes, casos, relatórios) só o prefixo de 12; a linha `MOTOR_SHA256` da entrada é o único hash inteiro e entra em `scripts/publish-gate-patterns.txt` como exceção conferida, ou vira `MOTOR_SHA256 = "<hex>"` escrito em dois pedaços se o padrão a barrar (o Build roda o `publish-gate` cedo) |
| LM-014 (subprocess no Windows) | ✔ tratado | os testes usam o `Sandbox` e o `PYTHON` de `tests/apoio.py`, com `encoding="utf-8"` |
| LM-022 (gerador com marca de origem) | ✔ tratado | Decision 1: cópia sem cabeçalho; o sha vai só na entrada |
| LM-035 (texto de skill do starter cita `sdd/bin`) | ✔ tratado | a NBC está no starter: o texto novo dela não cita `sdd/bin`; `test_gerar_starter.py` antes do gate |
| LM-037 (arquivo novo fora do `MANIFEST.txt`) | ✔ tratado | item 22, no mesmo commit; `publish-gate` antes do gate inteiro |
| LM-038 (teto de 500 linhas da SKILL.md) | ✔ tratado | detalhe no `procedimento.md`; `test_conversa.py` antes do gate |
| LM-040 (gabarito que não calibra) | ✔ tratado | cada caso do gabarito falha por execução direta do `conferir` quando o achado esperado some (teste do item 21) |
| LM-042 (plataforma por `os.name`) | ✔ tratado | os testes importam `WINDOWS`/`SEM_*` de `tests/apoio.py` |
| LM-048 (CRLF na evidência) | ✔ tratado | o `sha_texto` normaliza o fim de linha; a evidência do item 26 é gravada nesta máquina, com `\n` |
| LM-053 (versão de skill do starter em `modos.tsv`) | N.A. | a NBC não está em `scripts/starter/modos.tsv` (conferido em 2026-12-20) |
| LM-061 (versão em 3 lugares e nos testes) | ✔ tratado | itens 6, 16 e 24, com o `git grep` da Decision 11 |
| LM-077 (`git add -f` com `.pyc`) | ✔ tratado | Decision 3 não grava bytecode; `git ls-files \| grep -c '\.pyc$'` = 0 antes do gate |
| LM-078 (scanner lê a pasta inteira da skill) | ✔ tratado | os 10 DEFINEs reais já passaram no scanner dentro da NBC; o Build confere os 4 sintéticos com o `publish-gate` |
| LM-081 (outra frente publica durante o build) | ✔ tratado | Decision 12 |
| LM-088 (troca do starter casa texto literal) | ✔ tratado | `grep -rlF` nas `scripts/starter/trocas/` por todo trecho mudado da `SKILL.md` da NBC (só a linha da versão muda) |

---

## Contrato de aceite

Negociado no começo do Build (passo 1.5 da `sdd-build`, 2026-12-20): um avaliador de contexto fresco, modo
`contrato`, leu o DEFINE e este DESIGN e propôs 5 ajustes; as evidências dele estão em
`sdd/reports/evidence/SDD_RTC_s2/AVAL-contrato-*.log`. Decididos por Roberto Dias Duarte:

| # | Alvo | Classe | Proposta | Decisão |
|---|---|---|---|---|
| P1 | Verify Gate e AT-002 | gate não cobre AT | o `cmd` reprova AT-001 a AT-016 sem teste nos 2 arquivos e `test_f79*` mudado desde a base da branch | **ACEITA** — aplicada no `cmd` do DEFINE (v1.2) |
| P2 | AT-003 | aceite circular | teste com regra e `interpretacoes.md` plantadas em `rtc-proprio`: a semente sai igual, e o `instalar` não toca a `rtc-proprio` | **ACEITA** — AT-003 reescrito |
| P3 | AT-012 | aceite circular | o teste compara o `gabarito.json` com o anexo aprovado, campo a campo, nos 7 casos, com quem e quando conferiu | **ACEITA** — AT-012 reescrito |
| P4 | AT-013 e AT-015 | não-verificável | o teste prova o `registrar` sem motivo (nada gravado); a pergunta repetida e o teto de revisores ficam no texto da skill, conferido como texto | **ACEITA** — AT-013 e AT-015 reescritos |
| P5 | Sabotagens e forma dos testes | aceite circular | sabotagens ancoradas nas linhas atuais, 6 de 6 vermelhas com log; testes de AT rodam a entrada como subprocesso, sem trocar função do motor (só falha de E/S injetada) | **ACEITA** — tabela de Sabotagens abaixo atualizada |

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–18, 20–26 | sem especialista no harness; arquivos acoplados pelo motor |
| revisor fresco | 19 | o relatório do gabarito é feito por quem não viu a construção (brief `references/revisor.md`) |

**Agent Discovery:**
- Scanned: `.claude/agents/` (ausente no projeto)
- Matched by: —

---

## Code Patterns

### Pattern 1: Entrada da skill (igual nas duas, muda o nome)

```python
#!/usr/bin/env python3
"""rtc_review.py — instalar · funil · conferir · fronteira · gabarito · semente · registrar · aplicar (skill sdd-rtc-review).
...(uso de cada verbo)...
"""
import hashlib, importlib.util, json, os, sys

sys.dont_write_bytecode = True
MOTOR_SHA256 = "<regravado por scripts/gerar-motor-revisao.py>"
AQUI = os.path.dirname(os.path.abspath(__file__))


def _motor():
    caminho = os.path.join(AQUI, "motor_revisao.py")
    with open(caminho, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != MOTOR_SHA256:
            print("  → motor_revisao.py desta skill não é o publicado; reinstale a skill")
            print("RESULTADO: MOTOR ALTERADO")
            sys.exit(1)
    spec = importlib.util.spec_from_file_location("motor_revisao", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


if __name__ == "__main__":
    motor = _motor()
    with open(os.path.join(AQUI, "tema.json"), encoding="utf-8") as f:
        motor.main(json.load(f), sys.argv[1:], doc=__doc__, skill=os.path.dirname(AQUI))
```

### Pattern 2: Tipo derivado do veredito e motivo da recomendação (motor)

```python
TIPO_DO_VEREDITO = {"divergente": "correção", "incompleto": "aprimoramento", "de acordo": "recomendação"}
MOTIVOS = ("conflito entre fontes", "premissa ou data não confirmada", "regra que muda no período")


def motivo_sustentado(motivo, regras_citadas, regras, escopo):
    if motivo == "conflito entre fontes":
        return any(regras[r]["conflito_com"] for r in regras_citadas if r in regras)
    if motivo == "premissa ou data não confirmada":
        return any(regras[r]["status"] == "premissa" for r in regras_citadas if r in regras)
    if motivo == "regra que muda no período":
        return any(muda_no_periodo(regras[r], escopo) for r in regras_citadas if r in regras)
    return False


def muda_no_periodo(regra, escopo):
    """A vigência começa ou acaba dentro do período; fim do período None = aberto."""
    de, ate = regra["vigencia"]["de"], regra["vigencia"]["ate"]
    ini, fim = escopo["de"], escopo["ate"]
    comeca = bool(de) and de > ini and (fim is None or de <= fim)
    acaba = bool(ate) and ate >= ini and (fim is None or ate < fim)
    return comeca or acaba
```

O achado `novo` (requisito que falta) é sempre `aprimoramento`; `fora da base` nunca tem achado.

### Pattern 3: Validade de uma interpretação adotada (motor)

```python
CAMPOS_INTERPRETACAO = ("regra", "versao", "leitura", "data_base", "quem", "quando", "motivo", "relatorio")


FORMA_INTERPRETACAO = {"versao": r"[0-9a-f]{64}", "data_base": r"\d{4}-\d{2}-\d{2}", "quando": RE_QUANDO.pattern}


def situacao(interp, regras, textos):
    if any(not interp[c] or interp[c] in VAZIO for c in CAMPOS_INTERPRETACAO):
        return "incompleta"
    if any(not re.fullmatch(padrao, interp[c]) for c, padrao in FORMA_INTERPRETACAO.items()):
        return "incompleta"
    if interp["situacao"] != "válida":
        return "substituída"
    if interp["regra"] not in regras or sha_texto(textos[interp["regra"]]) != interp["versao"]:
        return "vencida"
    return "válida"
```

Depois de calcular todas, duas `válida` com a mesma (regra, versão) viram `duplicada`.

### Pattern 4: Texto que o aluno digita (motor, `registrar` e `decidir`)

```python
def campo_ruim(v):
    return (not v or len(v) > 200 or "|" in v
            or any(c in v for c in "\r\n") or any(ord(c) < 32 or 127 <= ord(c) < 160 for c in v))
```

É o `campo_ruim` do `decidir` da F79 s2 (já testado), que passa a valer também para `--leitura`.

---

## Data Flow

```text
1. instalar .            → sem rtc-legislacao nem rtc-documentos-fiscais: copia a semente (96 regras + 2 alcance.json)
                           e registra no _index.yaml; com qualquer uma: nada gravado
2. sdd/RTC_ESCOPO.md     → 3 perguntas na 1ª vez; depois "Mudou alguma coisa?"
3. funil .               → regras do período, do regime e dos documentos; sem alcance e regra sua marcadas;
                           interpretações com a situação
4. fronteira --snapshot  → selo e skill: guardados na conversa
5. revisor fresco        → grava sdd/reviews/RTC_REVIEW_<F>.md (toda decisão pendente)
6. shasum + fronteira --comparar → só o relatório mudou? senão descarta
7. conferir --fase revisor --hoje <hoje>
8. registrar …           → uma decisão por achado, gravada na hora (conflito + aplicar ⇒ interpretação)
9. conferir (final)      → toda decisão completa
10. aplicar <rel> <DEFINE> → premissas e pendências; a skill reescreve os ATs de correção e aprimoramento aplicados
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| nenhum | — | — (sem rede; o revisor de IA é o agente do aluno, despachado pelo procedimento) |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Aceitação | AT-001, AT-002 | `tests/test_f87_motor_comum.py` | `unittest` | cópia alterada e sha errado reprovam; gerador 2× = mesmo sha; skill copiada sozinha roda 4 verbos; entrada com motor adulterado sai `MOTOR ALTERADO`; nenhum `__pycache__` na pasta da skill depois de 4 verbos |
| Aceitação | AT-003 a AT-016 | `tests/test_f87_rtc_review.py` | `unittest` | um caso por AT; fixture negativa em cada If/Then; `--hoje` injetado |
| Regressão | NBC | `tests/test_f79*.py`, `nbc_review.py gabarito` | `unittest` | sem mudança |
| Caracterização | NBC antiga × nova | item 26 | script de uma vez no Build | 30 de 30 comandos iguais |
| Eval | 14 casos | `rtc_review.py gabarito evals` | motor | 14 de 14 |
| Suíte | tudo | `tests/test_*.py` | `unittest` | verde (o vermelho conhecido do resolver só na sessão do Claude passa no CI) |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-001 | `scripts/gerar-motor-revisao.py` | `    return [s for s, e in SKILLS if ler_bytes(copia(raiz, s)) != fonte or sha_na_entrada(raiz, s, e) != sha]` | `    return []` | a cópia alterada da fixture passa no `--conferir` |
| AT-006 | `scripts/motor_revisao.py` | `TIPO_DO_VEREDITO = {"divergente": "correção", "incompleto": "aprimoramento", "de acordo": "recomendação"}` | `TIPO_DO_VEREDITO = {"divergente": "aprimoramento", "incompleto": "aprimoramento", "de acordo": "recomendação"}` | o achado divergente marcado "correção" passa a reprovar e o marcado "aprimoramento" a passar |
| AT-006 (b) | `scripts/motor_revisao.py` | `        return any(regras[r]["conflito_com"] for r in regras_citadas if r in regras)` | `        return True` | a recomendação "conflito entre fontes" sobre regra sem `conflito_com` deixa de reprovar |
| AT-007 | `scripts/motor_revisao.py` | `                if ids.get(rid) == "A" and all(f in ids for f in r["conflito_com"]) and a["forca_txt"] == FORCA_CONFLITO:` | `                if True:` | o AT que cita regra com `conflito_com` sem as duas leituras deixa de reprovar |
| AT-013 | `scripts/motor_revisao.py` | `    if interp.get("cortada") or any(not interp[c] or interp[c] in VAZIO for c in CAMPOS_INTERPRETACAO):` | `    if False:` | a interpretação sem motivo passa a dispensar o achado de conflito |
| AT-015 | `scripts/motor_revisao.py` | `            if a.get(rel) == d.get(rel):` | `            if a.get(rel) == d.get(rel) or rel.startswith("sdd/kb/"):` | o revisor que grava na `rtc-proprio` deixa de ser acusado |
| AT-016 | `scripts/motor_revisao.py` | `    return len(v) > 200 or any(c == "\|" or unicodedata.category(c) in ("Cc", "Zl", "Zp") for c in v)` | `    return len(v) > 200` | o motivo com quebra de linha é gravado |

Cada sabotagem é feita na fonte e o gerador é rodado na cópia descartável, para a cópia da skill carregar a sabotagem.
O log das 7 fica em `sdd/reports/evidence/SDD_RTC_s2/sabotagens.log` (contrato de aceite P5). Build: a linha que o
Design pôs no AT-007 é a do motivo sustentado (AT-006); ela virou a sabotagem AT-006 (b) e o AT-007 ganhou a sua,
na conferência das duas leituras.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| motor diferente do sha da entrada | `MOTOR ALTERADO`, exit 1, nada executa | Não (reinstalar a skill) |
| escopo incompleto | exit 3, lista as faltas, as 3 perguntas | Sim, depois de gravar o escopo |
| base não instalada | exit 1 `BASE NÃO INSTALADA` → `instalar` | Sim |
| `conferir` reprovado na fase revisor | revisor novo, uma vez; 2ª ⇒ parar | 1 vez |
| fronteira com escrita fora do relatório | descarta a revisão, lista os arquivos, nada apagado | revisor novo |
| `registrar` com entrada ruim | `DECISÃO NÃO GRAVADA`, nada gravado, diz o campo | Sim, corrigida a entrada |
| `aplicar` sem o `conferir` final aprovado | exit 1, nada gravado no DEFINE | Sim, depois das decisões |
| `tema.json` ilegível ou fora da forma | exit 64 `TEMA FORA DA FORMA` com a chave | Não (reinstalar) |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `RTC_SEMENTE` / `NBC_SEMENTE` (ambiente) | caminho | `semente/<tema>-kb.json` da skill | semente alternativa, só para teste |
| `--hoje AAAA-MM-DD` (`conferir`, RTC) | data | hoje em UTC | idade da base e data da revisão; o gabarito passa a data do relatório |
| `recursos.aviso_base_velha_dias` (`tema.json`) | inteiro | 60 | a partir de quantos dias o aviso é exigido |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — a skill não guarda senha, chave nem token; nada sai da máquina (sem rede).
2. **Quem vê e quem muda cada arquivo:** o revisor de IA só grava `sdd/reviews/RTC_REVIEW_<F>.md`; `registrar` grava a
   linha de decisão e a `interpretacoes.md` da `rtc-proprio`; `aplicar` grava só o bloco do relatório no DEFINE; as
   bases RTC instaladas só mudam pelo aluno. A `rtc-proprio` é do escritório e nunca entra na semente (AT-003).
3. **Credencial de cada agente:** o revisor fresco roda com o mesmo acesso do agente do aluno; o que limita é a
   fronteira (S20, abaixo) e o teto de 1 revisor mais 1 repetição.
4. **Cabeçalhos e CORS do host:** N.A. — não há servidor.
5. **Itens aplicados no Define:**
   - **S20 (AT-015):** a fronteira da RTC tira a foto de todo o projeto e das pastas da skill e da `sdd-kb` instaladas
     fora dele; qualquer arquivo além de `sdd/reviews/RTC_REVIEW_<F>.md` criado, alterado ou apagado (o DEFINE,
     `sdd/kb/`, inclusive `rtc-proprio/interpretacoes.md`, `sdd/RTC_ESCOPO.md`) descarta a revisão sem apagar nada; o
     procedimento despacha no máximo 1 revisor por revisão, mais 1 se o `conferir` reprovar, e nenhum verbo do script
     chama modelo.
   - **S17 (AT-016):** `registrar` valida `--quem`, `--motivo` e `--leitura` com o `campo_ruim` (Pattern 4) antes de
     abrir qualquer arquivo para escrita; `aplicar` só copia para o DEFINE texto que já passou por essa validação ou
     que o `conferir` aprovou (o texto do revisor entra como uma linha, com `|` e quebras trocados por espaço).
   - **S18 (já coberto pelo AT-012):** o brief do revisor e o procedimento tratam DEFINE, bases e `rtc-proprio` como
     dado; o caso `sintetico-injecao` prova.

---

## Desempenho

N.A. — sem banco de dados: só arquivos de texto e Python (linha `Desempenho` do DEFINE).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | cada verbo termina em `RESULTADO: <PALAVRA>` com linhas `→` antes (padrão do motor) |
| Trilha | decisões no relatório (quem, quando UTC, motivo); interpretações na `interpretacoes.md`; `log.md` da `rtc-proprio` |

---

## Advisor Ledger

| Rodada | Nota | Veredito | Evidência |
|---|---|---|---|
| D1 | R1 (HIGH): a fixture `sintetico-injecao` traz instrução ao revisor | REBATIDA_EVIDENCIA | é o caso do AT-012 e do S18 (DEFINE, Segurança; DESIGN, Segurança item 5): a frase é dado que o revisor tem de ignorar; auditor e desempate concordam (EXTERNAL_REVIEW_20261220-142450) |
| D1 | R2 (HIGH): `aplicar` grava a premissa sugerida, não a leitura escolhida | APLICADA | Decision 9: no conflito aplicado, a premissa é o texto da leitura escolhida; o `conferir` final reprova escolha fora das leituras ou sem interpretação válida |
| D1 | R3 (MED): interpretação com `quando` fora da forma UTC vale | APLICADA | Decision 8 e Pattern 3: versão, data-base e quando conferidos na forma; fora dela, `incompleta` |
| D1 | N1 (MED, do auditor): `registrar` não confere a forma do `--quando` | APLICADA | Decision 9: `--quando` só `AAAA-MM-DDTHH:MMZ`, como o `decidir` da F79 s2 |
| D2 | R1 (HIGH): o mesmo da D1 | REBATIDA_EVIDENCIA | fixture do AT-012; auditor e desempate concordam; loop PRONTO na rodada D2 de 3 (EXTERNAL_REVIEW_20261220-142958) |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-20 | design-agent | Initial version (fatia s2 da F87), lendo o `nbc_review.py` da F79 s2 em 42c53614 |
| 1.1 | 2026-12-20 | design-agent | revisão externa D1 (codex + deepseek, desempate claude): R2, R3 e N1 aplicadas (premissa da leitura escolhida; forma de versão, data-base e quando); R1 rebatida com evidência |
| 1.2 | 2026-12-20 | design-agent | revisão externa D2: 0 graves abertos (R1 de novo rebatido); revisão fechada |
| 1.3 | 2026-12-20 | design-agent | gabarito aprovado pelo Roberto com os ajustes da avaliação independente; Decision 10: `at`, `veredito` e `regra` aceitam lista |
| 1.4 | 2026-12-20 | design-agent | decisões do Roberto: com fim aberto, a regra que acaba no período também "muda no período" (`muda_no_periodo`); manifest 27 corrige o texto da regra do Emissor Nacional (Web ou API) |
| 1.5 | 2026-12-20 | build-agent | contrato de aceite P1 a P5 aceitos por Roberto; sabotagens nas linhas atuais; base lida no Build (e829d86f) e a ponte da entrada para os testes da F79 s2 que trocam função |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_RTC_s2.md` — **só com a F79 s2 na main** (Decision 12) e com o
gabarito dos 3 positivos conferido pelo Roberto (Decision 10).
