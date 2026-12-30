# DESIGN: acertos das bases NBC (F107 s1)

> A fatia é de conteúdo: 6 bases NBC e o índice geral mudam, e nenhum programa muda. O texto inteiro está num anexo, já ensaiado
> numa cópia do repositório. O Build só começa depois de publicada a s2 da F103.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s1 |
| **Código** | F107.1/s1 |
| **Date** | 2026-12-29 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_KB_ACERTOS_s1.md](./DEFINE_KB_ACERTOS_s1.md) |
| **Protótipo** | [s1-prototipo.patch](../anexos/F107/s1-prototipo.patch): o texto completo das bases e dos testes; ficam fora a semente, a versão da skill e a conferência, feitas no Build |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 texto oficial                    sdd/kb/                                   sdd-nbc-review          base do aluno
 ┌─────────────────┐   ┌──────────────────────────────────────┐  semente  ┌─────────────┐ decidir ┌────────────┐
 │ CFC: Revisão 31,│──▶│ rules/      13 alteradas + 1 nova    │──────────▶│ nbc-kb.json │────────▶│ 14 itens,  │
 │ TG 12 25 26 36 40│  │ CATALOGO    Revisão 31 no CFC (6)    │           │ 383 regras  │um por um│ cada um com│
 │ DOU: TG 52 e    │   │ index.md    lista de alterados       │           └─────────────┘         │ a decisão  │
 │ 2 retificações  │   │ log.md      antes · depois · motivo  │                                   │ dele       │
 └─────────────────┘   │ _index.yaml 7 datas                  │                                   └────────────┘
          │            └──────────────────────────────────────┘
          └──▶ conferência das 14 regras em contexto fresco ──▶ evidência com a impressão de cada texto
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| 6 bases `sdd/kb/nbc-*` | 13 regras alteradas, 1 nova, a fonte da Revisão NBC 31, as retificações lidas | Markdown |
| `sdd/kb/_index.yaml` | a data de 7 bases | YAML |
| `tests/test_f107_bases_s1.py` | 25 testes, AT-001 a AT-005 e AT-007 a AT-010; instala a base da v2.76.0 e roda o revisor | unittest, stdlib |
| semente da `sdd-nbc-review` | gerada pelo comando `semente` do revisor | JSON |
| conferência das 14 regras | o que um agente em contexto fresco leu no texto oficial | JSON |

---

## Key Decisions

### Decision 1: O conteúdo entra por anexo, com a data do Build posta na hora

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o Build espera outra frente, sem dia marcado. A data do `log.md`, do índice, do catálogo e do `_index.yaml` tem de ser a
do dia em que a base mudar.

**Premissas:**
- o anexo aplica pasta por pasta e com outra data — origem: dados `ensaio em cópia, com 2026-12-29 e com 2027-01-08` · estado: conferida
- os arquivos do CFC seguem iguais (A-001 do DEFINE) — origem: dados `curl e shasum -a 256 de cada arquivo` · estado: pendente, tarefa 1
- a s2 da F103 não muda as bases NBC (A-002 do DEFINE) — origem: dados `git diff v2.76.0 origin/main -- sdd/kb/nbc-*` · estado: pendente, tarefa 1

**Choice:** o anexo traz a marca `DIA-DO-BUILD` no lugar da data. O Build a troca pela data do dia e aplica o trecho de cada pasta. A
data da decisão do Roberto (2026-12-29) é fixa.

**Rationale:** entra o texto que foi ensaiado, sem reescrita e com a data certa.

**Alternatives Rejected:**
1. O executor redige os textos - perderia o ensaio e poderia sair da lista decidida.
2. Gravar 2026-12-29 em tudo - seria falso se o Build cair em outro dia.

**Consequences:**
- marca esquecida na base reprova os testes da fonte, do índice e do log.

---

### Decision 2: A regra nova e as alteradas citam as outras pelo código, sem link

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o aluno decide item por item. Na F93 s4, um link entre duas regras novas reprovou a base de quem trouxe só uma.

**Premissas:** nenhuma

**Choice:** `TG12-11-FORA` e `TG36-B74-AGENTE-DE-FATO` são citadas pelo código, em texto. As duas já existem na v2.76.0.

**Rationale:** a base do aluno passa no validador depois de cada decisão, em qualquer ordem (AT-008).

**Alternatives Rejected:**
1. Link para o arquivo - quebra se o aluno não tiver a outra regra.

**Consequences:**
- quem lê procura a outra regra pelo código, no `RULE_MAP.md`.

---

### Decision 3: O teste das oito ordens da F93 passa a aceitar itens a mais

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o ensaio reprovou `test_f93s4_at008_oito_ordens_nas_bases_nbc`. Ele só se pula quando todas as bases NBC da F93 mudaram
depois dela, e `nbc-pequenas-e-micro` não muda aqui. Com isso, exigia a lista exata de itens de 29/12.

**Premissas:** nenhuma

**Choice:** `[auto]` quando outra fatia já mudou alguma base do tema, o teste exige os itens da F93 e aceita outros. Sem fatia
posterior, a lista continua exata.

**Rationale:** ele segue rodando as 8 ordens, e agora prova também quem pula da v2.75.0 direto para esta versão.

**Alternatives Rejected:**
1. Pular o teste - perderia essa prova.
2. Pôr as 11 regras desta fatia na lista dele - quebraria de novo na próxima fatia.

**Consequences:**
- a mudança vale também para o teste gêmeo das bases RTC, que teria o mesmo problema.

---

### Decision 4: As provas de conteúdo valem enquanto a s1 é a última a mexer na base

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** curadoria e outras frentes vão mudar estas bases. Texto fixado em teste reprovaria a mudança legítima de amanhã.

**Premissas:** nenhuma

**Choice:** a base que ganhar entrada posterior no `log.md` deixa de ter o texto cobrado. Seguem valendo o log que só cresce, a
entrada da s1 e a semente igual às bases. É a regra que a F93 s4 já usa.

**Rationale:** a prova da fatia não vira trava das próximas.

**Alternatives Rejected:**
1. Apagar o teste depois da release - perderia o que é permanente.

**Consequences:**
- sem a tag v2.76.0 na cópia local, a comparação é pulada; na CI, a falta da tag reprova.

---

### Decision 5: A versão da skill sobe a partir da que a F103 deixar

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** a `sdd-nbc-review` está em 1.4.0, e a s2 da F103 a leva para 1.4.1.

**Premissas:**
- a s2 da F103 publica a 1.4.1 — origem: informado `ficha da F103, 2026-12-29` · estado: pendente, tarefa 1

**Choice:** `[auto]` o Build sobe o último número (de 1.4.1 para 1.4.2, se nada mudar) e gera a semente sobre o que estiver na main.

**Rationale:** só o conteúdo muda; os comandos da skill são os mesmos.

**Alternatives Rejected:**
1. Reservar o número agora - as duas frentes disputariam os mesmos arquivos.

**Consequences:**
- a semente nunca vai no anexo: é gerada no Build.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f107_bases_s1.py` | Create | 25 testes, AT-001 a AT-005 e AT-007 a AT-010 | (general) | None |
| 2 | `tests/test_f93_bases_s4.py` | Modify | Decision 3 | (general) | None |
| 3 | `sdd/kb/nbc-instrumentos-financeiros/` | Modify | itens 01, 02, 04, 05, 16, 18 e 19 | (general) | 1 |
| 4 | `sdd/kb/nbc-grupos-e-investimentos/` | Modify | itens 05, 11, 13, 14 e 15 | (general) | 1 |
| 5 | `sdd/kb/nbc-receitas-e-passivos/` | Modify | itens 05, 08, 09 e 10 | (general) | 1 |
| 6 | `sdd/kb/nbc-quadro-geral/` | Modify | itens 03, 05 e 06 | (general) | 1 |
| 7 | `sdd/kb/nbc-demonstracoes-contabeis/` | Modify | itens 05 e 06 | (general) | 1 |
| 8 | `sdd/kb/nbc-ativos/` | Modify | item 05 | (general) | 1 |
| 9 | `sdd/kb/_index.yaml` | Modify | item 07 | (general) | 3, 4, 5, 6, 7, 8 |
| 10 | `sdd/reports/evidence/KB_ACERTOS_s1/conferencia-14-regras.json` | Create | AT-007, em contexto fresco | (general) | 3, 4, 5, 6 |
| 11 | `.agents/skills/sdd-nbc-review/` | Modify | semente gerada, versão nova e "383 regras" no exemplo de `references/como-falar.md` | (general) | 9, 10 |
| 12 | `MANIFEST.txt` | Modify | o teste novo no pacote | (general) | 1 |

**Total Files:** 12

## Como fazer e como conferir cada tarefa

**Antes da tarefa 1**, e parando para avisar o Roberto se algo divergir:

1. `bash sdd/bin/roadmap.sh fatias F103` mostra a s2 publicada (AT-006; sem isso o Verify Gate reprova); trazer a main com `git fetch origin` e `git merge origin/main`.
2. `git diff --stat v2.76.0 origin/main -- 'sdd/kb/nbc-*'` sai vazio (A-002).
3. Baixar de novo a Revisão NBC 31 e as NBC TG 12, 25, 26, 36 e 40 no CFC, e as páginas da NBC TG 52 e das 2 retificações no Diário
   Oficial (A-001). A Revisão 31 tem de começar por `9f663ae3959e35b5`; as NBC TG 12, 36 e 40, ter o SHA-256 do catálogo.

**Aplicar**, da raiz, com `$TMP` numa pasta temporária fora do repositório:

```bash
sed "s/DIA-DO-BUILD/$(date +%F)/g" sdd/anexos/F107/s1-prototipo.patch > "$TMP/s1.patch"
git apply --include='<caminho da tarefa>*' "$TMP/s1.patch"
```

O Build que atravessar a meia-noite usa o mesmo `s1.patch` até o fim: a data é uma só.

| Tarefa | Está pronta quando |
|---|---|
| 1 | os testes rodam e reprovam por conteúdo que ainda não existe: é o vermelho esperado |
| 2 | `test_f93_bases_s4.py` verde |
| 3 a 8 | `validate_kb.py <base>` sem `FAIL`, `kb_normativo.py rule-map --check <base>` verde, e verdes os testes `item_<NN>` da linha; o `item_05` só fecha na 8 e o `item_06`, na 7 |
| 9 | `item_07` verde |
| 10 | `at007` verde; a regra que divergir volta ao Roberto, porque o texto é decisão dele |
| 11 | `nbc_review.py semente .`, depois `semente . --conferir`; `check-versions.py --base <última tag>`; os 25 testes verdes |
| 12 | `publish-gate` verde sobre o pacote montado, com tudo commitado |

Se o anexo não encaixar no `MANIFEST.txt` por causa da F103, a linha `tests/test_f107_bases_s1.py` entra à mão depois de
`tests/test_f104_papel_sem_bateria.py`. Em `sdd/kb/`, anexo que não encaixa é sinal de que a base mudou: pare.

**Conferência da tarefa 10.** Um agente que não viu a conversa recebe as 14 regras e os arquivos oficiais, sem este DESIGN. Para cada
regra, ele abre os itens do localizador, compara frase a frase e grava `regra`, `texto_sha` (16 primeiros do SHA-256), `itens` e
`resultado` (`confere` ou o que diverge), dentro da lista `regras`.

---

## Recuperação

| # | Efeito | Como desfazer | Reversível? |
|---|---|---|---|
| 3 | bases mãe com textos novos (vale igual para as linhas 4 a 9) | `git revert` do commit da tarefa e semente gerada de novo | sim |
| 11 | semente publicada numa versão | versão nova com o texto anterior; a base do aluno só muda com a decisão dele | sim |
| 11 | regra que o aluno já trouxe | o texto que saiu fica guardado no projeto dele, e o git guarda a versão anterior | sim |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | o validador e o revisor rodam como na máquina do aluno (AT-008); o sentido é conferido por agente fresco (AT-007); as sabotagens estão em Testing Strategy |
| Asserção que não avalia nada | LM-002 | ✔ tratado | vermelho medido antes da mudança: os testes das 13 regras, da regra nova, da fonte, das datas e do log reprovam na árvore de hoje |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | o teste guarda só o começo do SHA-256; `publish-gate` na tarefa 12 |
| Módulos ao mesmo tempo derrubam teste de tempo | LM-031 | ✔ tratado | o gate roda 3 por vez só estes 6 módulos, que passaram assim no ensaio; a suíte inteira roda à parte, em série |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | tarefa 12, com o commit antes do gate |
| Versão em lugar esquecido | LM-061 | ✔ tratado | `git grep -nF` da versão atual na skill e nos testes; hoje são `SKILL.md` (3 vezes), `evals/cases.json` e `manifest.json`; nenhum teste a fixa |
| Editar com a suíte rodando | LM-070 | ✔ tratado | nada é editado enquanto o gate roda |

Varredura em 2026-12-29 por semente, versão, `log.md`, `RULE_MAP`, `MANIFEST`, catálogo, `xargs`, teste e conferência.

---

## Contrato de aceite

N.A. — uma camada só: textos das bases, a semente gerada deles e os testes.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 12 | Markdown, YAML, JSON e Python stdlib; nenhum agente especialista do projeto cobre as bases |

---

## Code Patterns

O que os testes leem e não pode mudar de forma. No `log.md`:

```text
## [AAAA-MM-DD] ingerir | Acertos da F107 (s1)

- mudança `<ID>`: antes: <…>; depois: <…>; fonte: <…>; data: AAAA-MM-DD; por: <quem>; motivo: <…>
```

No `fontes/CATALOGO.md`:

```text
- `REVNBC31`: método: <como a soma foi feita>; lida em AAAA-MM-DD; cópia permanente: <https://… ou não existe …>
```

O título da entrada do log é a marca que os testes procuram.

---

## Data Flow

```text
1. fontes baixadas de novo → iguais às de 2026-12-29
   │
2. anexo com a data do dia → 6 bases e índice geral
   │
3. agente fresco confere as 14 regras → evidência com a impressão de cada texto
   │
4. bases → semente → versão nova da skill
   │
5. aluno: novidades → decide 14 itens → a base dele passa no validador depois de cada um
```

A fonte nova da Revisão NBC 31, as retificações e as datas do índice não têm decisão por item: só chegam a quem instala a base agora. A
release diz isso.

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| CFC e Diário Oficial da União | leitura antes da tarefa 1; nenhum teste usa a internet | nenhuma |
| robô mensal do CFC (`scripts/nbc_cfc.py`) | lê os catálogos novos e passa a ver a Revisão NBC 31, sem mudança no robô | nenhuma |

---

## Interfaces entre camadas

N.A. — uma camada só.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Conteúdo | cada item decidido, contra a v2.76.0 | `tests/test_f107_bases_s1.py` | unittest | 17 itens, um teste por item |
| Caminho do aluno | instala a v2.76.0 e traz os 14 itens em 8 ordens | o mesmo | revisor e validador reais | 0 reprovações, 0 sobras |
| Regressão | os 5 módulos que já cobrem bases e revisor | os do Verify Gate | unittest, 3 por vez | tudo verde |

**Ensaio de 2026-12-29**, em cópias do repositório, com a conferência da tarefa 10 simulada só para o teste rodar: os 25 testes verdes
com duas datas, os outros 5 módulos verdes, 12 bases aprovadas e semente igual às bases. O ensaio achou a quebra da Decision 3. **A conferência real
das 14 regras ainda não foi feita:** é a tarefa 10.

O comando `nbc_cfc.py vigencias` do gate hoje responde "0 par(es) conferido(s)": não reprova, mas também não prova nada desta fatia.

**Sabotagens** (o Build repete cada linha numa cópia descartável; no ensaio, todas foram acusadas):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/kb/nbc-instrumentos-financeiros/rules/TG40-35F-PERDA-ESPERADA.md` | `status: confirmado` | `status: premissa` | o status mudou junto |
| `AT-001` | `sdd/kb/nbc-receitas-e-passivos/rules/TG25-45-VALOR-PRESENTE.md` | `[NBCTG12R1]` | `[]` | o conflito registrado sumiu |
| `AT-002` | `sdd/kb/nbc-instrumentos-financeiros/rules/TG40-19A-OPCAO-DE-VENDA.md` | `Até 2026, a exigência` | `A exigência` | o aviso da NBC TG 26 sumiu |
| `AT-007` | `sdd/kb/nbc-grupos-e-investimentos/rules/TG36-B35-MAIORIA.md` | `tem 60%` | `tem 61%` | a regra mudou depois da conferência |
| `AT-009` | `sdd/kb/nbc-grupos-e-investimentos/log.md` | `; motivo: evita contar opção sem efeito` | (nada) | mudança sem motivo |
| `AT-009` | `sdd/kb/nbc-grupos-e-investimentos/log.md` | `4 receitas, 64 regras` | `4 receitas, 65 regras` | entrada antiga reescrita |
| `AT-010` | `sdd/kb/nbc-instrumentos-financeiros/rules/TG40-31-RISCOS.md` | `severidade: null` | `severidade: alta` | regra recusada foi mexida |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| arquivo do CFC mudou desde 2026-12-29 | parar, comparar o texto e levar a diferença ao Roberto | No |
| CFC ou Diário Oficial fora do ar | tentar mais tarde; sem a releitura, a data de leitura não é gravada | Yes |
| a conferência diverge do texto decidido | parar e levar as duas redações ao Roberto | No |
| anexo não encaixa numa base | a base mudou: ver o que entrou e refazer o anexo antes de seguir | No |

---

## Configuration

N.A. — nenhuma chave ou variável nova.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — não há segredo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — as fontes são páginas públicas, lidas sem login.
4. **Cabeçalhos e CORS do host:** N.A. — sem página nem servidor.
5. **Itens aplicados no Define:** nenhum novo. S18 (instrução escondida em conteúdo externo) já está atendido: o texto baixado é dado,
   resumido na regra; o agente da tarefa 10 recebe a ordem de não seguir instrução que apareça nele.

---

## Desempenho

N.A. — sem banco de dados: só arquivos de texto.

---

## Observability

N.A. — nada roda em servidor; o robô mensal do CFC já avisa quando um arquivo do CFC muda.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-29 | design-agent | Initial version, com o anexo ensaiado |
| 1.1 | 2026-12-30 | build-agent | `TG12-26-QUANDO`, `TG25-45-VALOR-PRESENTE` e `TG36-4-DISPENSA` saíram diferentes do anexo, por decisão do Roberto depois da conferência; valem os textos das bases |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_KB_ACERTOS_s1.md`, depois de publicada a s2 da F103 e com o OK do Roberto
