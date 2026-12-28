# DESIGN: os revisores levam a ficha do ato e o apoio para a base do aluno (F93 s3)

> O `trazer` passa a olhar tudo o que a regra cita, e não só a fonte principal. O ato (a linha do catálogo e a ficha) anda como
> um par: vem com a regra, ou vira um item próprio quando muda sozinho. Toda troca deixa o antes e o depois. O validador não muda.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL_s3 |
| **Código** | F93.1/s3 |
| **Date** | 2026-12-28 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md](./DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md) |
| **Protótipo** | [s3-prototipo.patch](../anexos/F93/s3-prototipo.patch), o texto completo de cada mudança |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 semente da skill                                   base do aluno
 ┌───────────────────────────┐                      ┌──────────────────────────────────────┐
 │ regra ── fonte.id         │   decidir … trazer   │ log.md     1º: arquivos, antes/depois │
 │       ├─ apoio            │ ───────────────────▶ │ rules/     a regra                    │
 │       └─ conflito_com     │   fontes_da_regra    │ CATALOGO   linha nova ou trocada      │
 │ ato = linha do catálogo   │   levar_fontes       │ fichas/    ficha nova ou trocada      │
 │     + fontes/fichas/<id>  │                      │ RULE_MAP, index.md (e o conflito)     │
 │        └─ vinculada_a     │                      └──────────────────────────────────────┘
 │ historico: sha publicados │                        sdd/*_SEMENTE.md: texto que saiu antes de
 └───────────────────────────┘                        tudo; a linha da decisão, por último
              │
              └── ato que mudou sem regra pendente ──▶ novidades: item "ficha" ──▶ decidir (trazer · recusar · adiar)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `scripts/motor_revisao.py` | fonte única: fontes da regra, estado do ato, troca com antes e depois, item de ficha, conflito no índice, histórico na semente | Python 3.9+, stdlib |
| cópias do motor e `MOTOR_SHA256` | geradas por `scripts/gerar-motor-revisao.py` nas 2 skills | gerador já existente |
| `procedimento.md`, `como-falar.md`, `SKILL.md`, molde do registro | explicam o ato, as falas e a conferência no fim | Markdown |
| `tests/test_f93_trazer_ficha.py` | 37 testes, cada um nos 2 revisores (74 execuções) | unittest |
| `comparar-motor.py`, na pasta de evidências | roda a v2.74.0 e esta versão lado a lado e compara saída e arquivos | Python 3.9+, stdlib |

---

## Key Decisions

### Decision 1: O ato é um par, com um estado só

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** a força do ato está em dois lugares: o tipo, na linha do catálogo, e a situação, na ficha. Trocar um sem o outro deixa
a base incoerente ou reprovada no validador.

**Premissas:**
- as sementes publicadas têm 0 fichas e 0 apoio — origem: dados, contagem de 2026-12-28 nas 2 sementes · estado: conferida
- o validador pede no catálogo a fonte, cada apoio, o que `conflito_com` cita e a `vinculada_a` da ficha — origem: codigo `tests/test_f93_trazer_ficha.py` (`test_f93s3_at003_solucao_vinculada_como_apoio`) · estado: conferida

**Choice:** `estado_do_ato` compara a ficha e a linha com a semente e com o histórico, e diz se cada uma foi editada. O item próprio
leva o caminho da ficha como id e, como versão, um sha256 do par; assim, uma decisão vale até a ficha ou a linha mudar.

**Rationale:** a pessoa decide sobre o ato, não sobre dois arquivos.

**Alternatives Rejected:**
1. Só a ficha como item - a linha editada nunca apareceria para comparar.
2. Dois itens por ato - duas perguntas sobre a mesma coisa, e a ordem errada reprovaria a base.

**Consequences:**
- no registro, o sha256 do ato é do par; o de cada parte fica na linha `- atos trocados:` do `log.md`.

---

### Decision 2: O ato vem com a regra; sozinho, só quando nenhuma regra pendente o leva

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** uma regra trazida sem o ato reprova; um ato trazido sem a regra muda a força de uma regra que o aluno ainda não viu.

**Choice:** a ficha da regra lista os atos (situação, a quem obriga, novo, atualizado ou mudado por ele), e trazer a regra os leva. O
`decidir` de um ato com regra pendente, mesmo adiada, recusa e diz qual regra decidir. Recusada a regra, o ato vira item se a base do
aluno já o cita. Ato que a base dele não cita só entra com uma regra. O ato
trazido sozinho leva a solução que ele repete (`vinculada_a`) só se ela falta na base; a que já está lá espera a própria decisão.

**Rationale:** a decisão fica com o texto que a explica.

**Alternatives Rejected:**
1. Perguntar ato por ato dentro da regra - até quatro perguntas por regra, e uma resposta "não" reprovaria a base.

**Consequences:**
- o ato que o aluno recusou sozinho volta a ser oferecido, à vista, se uma regra nova o citar.
- trazer só o ato é recusado, com 0 arquivos, quando a ficha nova deixaria uma regra da base fora do que a `sdd-kb` aceita: o ato
  suspende regra que não o cita em conflito, foi superado com a regra aberta, não sustenta mais `confirmado` ou só repete outro.
- além dessa conferência, que diz qual regra decidir, o `validate_kb.py` da `sdd-kb` roda numa cópia temporária da base, antes e
  depois do que seria gravado (`recusas_novas`): o que ele passaria a reprovar recusa o ato sozinho e vira aviso no trazer de regra
  com ato, apoio ou conflito. Só conta o que é novo, e link para fora da base
  que existe no projeto não conta. O `decidir` confere com tudo o que vai gravar, inclusive o log. Link quebrado ou arquivo que não
  se lê fica fora da cópia, sem parar a conferência. Sem a `sdd-kb` ao lado, ou se ela não roda, a decisão segue e a saída diz que
  a base não foi conferida. Regra sem ato, apoio nem conflito não passa por ela (AT-012).
- o ato que vem com uma regra e alcança outra entra, com aviso de qual decidir ou acertar em seguida: recusar travaria duas
  regras pendentes do mesmo ato.
- regra adiada segura o ato dela até ser decidida.
- a decisão sobre um ato só o tira da lista enquanto a base é a que ela deixou (`ato_decidido`): se uma decisão posterior trocou o
  ato e a semente volta ao texto antigo, ele é item de novo. Regra, família e tabela seguem como na v2.74.0.

---

### Decision 3: O que o aluno editou só sai por ordem dele, e o texto fica guardado

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** é a regra que já vale para regra, família e tabela. O catálogo, porém, é um arquivo só, com linhas de origens diferentes.

**Choice:** a edição é medida por linha: o sha256 da linha do aluno é comparado com os publicados. No trazer da regra, o que está
editado fica, com aviso. No trazer do próprio ato, sai, e a ficha e a linha vão inteiras para "Texto que saiu" antes de a base mudar.
A ficha não entra quando a linha que ficou no catálogo tem outro tipo, porque o validador reprovaria.

**Rationale:** o resto do catálogo do aluno fica byte a byte igual.

**Alternatives Rejected:**
1. Comparar o catálogo inteiro - qualquer linha do aluno bloquearia toda atualização.

**Consequences:**
- a linha de lei ou norma, sem ficha, fica como está, como na v2.74.0 (AT-012); a de orientação oficial, que é ato sem ficha
  obrigatória, é atualizada com a regra e, quando muda sozinha, vira item próprio, com o mesmo formato de id.
- quando a semente traz o ato sem ficha e o aluno tem a dele, a ficha dele fica, e só a linha muda. Se a linha nova tem outro tipo,
  ela também fica (`presa`), com aviso, e trazer só o ato recusa: não há o que gravar.
- a conferência de antes de trazer olha também a linha: tipo novo que não sustenta `confirmado` recusa ou avisa, como a ficha.

---

### Decision 4: O histórico guarda a linha do catálogo só quando ela muda

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** para saber se o aluno editou, o motor precisa das versões publicadas; guardar todas as linhas mudaria as sementes de hoje.

**Premissas:**
- o gerador lê a semente anterior antes de gravar a nova — origem: codigo `scripts/motor_revisao.py` (`gerar_semente`) · estado: conferida

**Choice:** a ficha entra sempre no `historico`, como a regra; a linha entra com a chave `<base>/fontes/CATALOGO.md:<id>` na primeira vez
em que muda, já com a versão anterior. O que sai da base mãe guarda o histórico.

**Rationale:** as sementes publicadas continuam byte a byte iguais, e a mudança de tipo prevista para a s4 é reconhecida.

**Alternatives Rejected:**
1. Histórico de todas as linhas - semente maior e diferente, sem ganho.

**Consequences:**
- a semente tem de ser regerada a partir da publicada, como já é hoje.

---

### Decision 5: O log vem primeiro e diz tudo; a retomada o lê

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** a governança (G04, aplicada por Roberto Dias Duarte) pede o antes e o depois de toda troca, e nenhuma troca sem registro.

**Choice:** a entrada do `log.md`, gravada antes da base, ganha a linha `- atos trocados: <id> (ficha <sha> → <sha>; linha do catálogo
<sha> → <sha>)`. Log ou registro sem permissão recusa tudo. Se a gravação cai, o mesmo comando não repete a entrada: completa o que
falta e anota no índice, no dia da 1ª tentativa, os arquivos que ela anunciou.

**Rationale:** usa a ordem e a retomada que o motor já tinha; a operação do log continua `ingerir`, que todo validador aceita.

**Alternatives Rejected:**
1. Um arquivo só para a trilha dos atos - mais um arquivo para perder.
2. Operação nova no log - a `sdd-kb` instalada recusaria a entrada.

**Consequences:**
- a retomada deixa de repetir, com outra data, as entradas que a 1ª tentativa já tinha posto no índice.

---

### Decision 6: O conflito entra no índice como uma linha que aponta para a regra

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** o validador reprova regra com conflito que a seção "Conflitos entre fontes" não cita.

**Choice:** uma linha gerada, com os ids e onde ler, no fim da seção, só se ela ainda não cita a regra.

**Rationale:** o parágrafo da base mãe pode citar regra que o aluno recusou.

**Alternatives Rejected:**
1. Copiar o parágrafo da base mãe - traria texto que não vale para a base dele.

**Consequences:**
- vale também para regra com conflito sem ficha; é a exceção prevista no AT-012.

---

### Decision 7: O protótipo completo vai num anexo, e cada tarefa aplica o seu trecho

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** o código foi escrito e testado antes deste DESIGN, numa cópia do repositório.

**Choice:** `git apply --include='<arquivo>' sdd/anexos/F93/s3-prototipo.patch`, depois de revisar o trecho contra o DEFINE. As cópias do
motor saem do gerador, nunca do anexo. Defeito achado na construção: pare e relate.

**Rationale:** o mesmo caminho da s1 e da s2.

**Alternatives Rejected:**
1. Reescrever na construção - perderia a prova já feita.

**Consequences:**
- mudança pedida na revisão deste DESIGN é feita no anexo.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f93_trazer_ficha.py` | Create | 37 testes, AT-001 a AT-014. **Vermelho esperado**, ver "Verificação por tarefa" | (general) | None |
| 2 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/comparar-motor.py` | Create | a comparação com a v2.74.0 | (general) | None |
| 3 | `scripts/motor_revisao.py` | Modify | o motor: Decisions 1 a 6 | (general) | 1, 2 |
| 4 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | Modify | ajuda do script e `MOTOR_SHA256` | (general) | 3 |
| 5 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | Modify | ajuda do script e `MOTOR_SHA256` | (general) | 3 |
| 6 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | Modify | cópia gerada | (general) | 4, 5 |
| 7 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | Modify | cópia gerada | (general) | 6 |
| 8 | `.agents/skills/sdd-nbc-review/references/procedimento.md` | Modify | a ficha do ato e a conferência no fim | (general) | 7 |
| 9 | `.agents/skills/sdd-rtc-review/references/procedimento.md` | Modify | a ficha do ato e a conferência no fim | (general) | 7 |
| 10 | `.agents/skills/sdd-nbc-review/references/como-falar.md` | Modify | glossário e 3 falas | (general) | 8 |
| 11 | `.agents/skills/sdd-rtc-review/references/como-falar.md` | Modify | glossário e 3 falas | (general) | 9 |
| 12 | `.agents/skills/sdd-nbc-review/assets/NBC_SEMENTE_TEMPLATE.md` | Modify | como ler a linha de um ato | (general) | 8 |
| 13 | `.agents/skills/sdd-rtc-review/assets/RTC_SEMENTE_TEMPLATE.md` | Modify | como ler a linha de um ato | (general) | 9 |
| 14 | `.agents/skills/sdd-nbc-review/SKILL.md` | Modify | versão 1.3.0 e a etapa 10 | (general) | 10, 12 |
| 15 | `.agents/skills/sdd-rtc-review/SKILL.md` | Modify | versão 1.3.0 e a etapa 10 | (general) | 11, 13 |
| 16 | `.agents/skills/sdd-nbc-review/evals/cases.json` | Modify | versão | (general) | 14 |
| 17 | `.agents/skills/sdd-rtc-review/evals/cases.json` | Modify | versão | (general) | 15 |
| 18 | `.agents/skills/sdd-nbc-review/manifest.json` | Modify | versão e o que o decidir grava | (general) | 14 |
| 19 | `.agents/skills/sdd-rtc-review/manifest.json` | Modify | versão e o que o decidir grava | (general) | 15 |
| 20 | `MANIFEST.txt` | Modify | o teste novo no pacote | (general) | 1 |

**Total Files:** 20

## Verificação por tarefa

Comando: `python3 -B -m unittest discover -s tests -p 'test_f93_trazer_ficha.py' -k <teste>`, da raiz.

| Tarefa | Está pronta quando |
|---|---|
| 1 | 37 testes por revisor; no código atual, 7 passam (não regressão e recusas) e 30 falham. O vermelho é o esperado: marque e escreva a contagem no commit |
| 2 | `comparar-motor.py v2.74.0` diz `RESULTADO: IGUAL` (o motor ainda é o antigo) |
| 3 | o arquivo compila; os testes rodam as cópias, então só mudam na 7 |
| 4, 5 | o trecho do anexo aplicado; o `MOTOR_SHA256` quem grava é o gerador, na 6 |
| 6, 7 | `gerar-motor-revisao.py` e, depois, `--conferir`; verdes todos os testes menos o `at013`; `comparar-motor.py` igual |
| 8 a 13 | o trecho aplicado |
| 14, 15 | verde: `at013`; `test_check_versions` fica vermelho até a 19 |
| 16 a 19 | verde: `test_check_versions` na 19 |
| 20 | `publish-gate` verde sobre o pacote montado do commit |

---

## Recuperação

| # | Efeito | Como desfazer | Reversível? |
|---|---|---|---|
| 1 | versão nova das 2 skills publicada | `git revert` do commit da release e versão nova; o validador e as bases não mudam | sim |
| 2 | base do aluno que já trouxe fichas | continua válida no motor antigo, que as ignora; o git do projeto dele guarda a versão anterior, e a trilha está no `log.md` e no registro | sim |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | os testes rodam os scripts como o aluno e perguntam ao `validate_kb.py`; 14 sabotagens acusadas |
| Revisão lê a árvore sem commit | LM-003 | ✔ tratado | DESIGN, anexo e código commitados antes de cada rodada |
| Cenário escrito e nunca executado | LM-011 | ✔ tratado | tudo rodou no protótipo antes do DESIGN |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | os sha256 dos testes são calculados; o `MOTOR_SHA256` continua em grupos de 8 |
| `sdd/bin` em texto que vai ao starter | LM-035 | ✔ tratado | nenhum texto novo cita `sdd/bin/`; `test_gerar_starter` na suíte inteira |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | tarefa 20 |
| Versão em lugar esquecido | LM-061 | ✔ tratado | `check-versions.py` e a procura por `1.2.2` nas 2 skills, nos testes e no starter |

---

## Contrato de aceite

N.A. — uma camada só: um programa de linha de comando, os textos que o usam e os testes.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 20 | Python stdlib, Markdown e JSON; nenhum agente especialista do projeto cobre os revisores |

---

## Code Patterns

O código inteiro está no anexo. O que não pode mudar de forma, porque a retomada e os testes leem:

```text
## [AAAA-MM-DD] ingerir | Regra da semente <skill> <versão>: <regra>
## [AAAA-MM-DD] ingerir | Ficha do ato da semente <skill> <versão>: <base>/fontes/fichas/<id>.md

- arquivos: <lista separada por vírgula>
- antes: <id> <sha256>
- atos trocados: <id> (ficha <sha256> → <sha256>; linha do catálogo <sha256> → <sha256>)
- decisão do aluno: trazer (<quem>, <quando>)
```

A linha `- atos trocados:` só existe quando algo que já estava na base foi trocado.

---

## Data Flow

```text
1. novidades: itens de regra (como hoje) e, para cada um, os atos que vêm junto
   │
2. fichas sem regra pendente, de ato que o catálogo do aluno já tem, viram itens no fim da lista
   │
3. decidir trazer: calcula tudo na memória → confere destino e permissão → texto que saiu no registro →
   log → regra, catálogo, fichas, mapa, índice → linha da decisão no registro
   │
4. no fim das decisões, a skill manda conferir cada base mudada com o validate_kb.py
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| `sdd-kb` instalada ao lado | regera o `RULE_MAP.md` pela função já usada; sem ela, o aviso de hoje | N.A. |
| `validate_kb.py` | rodado pela skill no fim; o motor não o chama | N.A. |

---

## Segurança

| Item | Decisão do DEFINE | Como o DESIGN atende |
|---|---|---|
| S18, instrução escondida em conteúdo externo | já atendido (AT-010, AT-013) | o texto da ficha sai recuado e sem caractere de controle; a recomendação sai do estado, nunca do texto |
| S17, caractere de controle | já atendido (AT-010) | `sem_controle` em cada campo, linha e corpo mostrados |
| gravação fora da base | AT-010 | nome da ficha só na forma `[A-Za-z0-9][A-Za-z0-9._-]*`; destino que resolve para fora da base recusa a decisão inteira |

---

## Desempenho

N.A. — sem banco de dados.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Comportamento | AT-001 a AT-011, AT-014 | `tests/test_f93_trazer_ficha.py` | unittest; os scripts por subprocess, o validador como juiz | 2 revisores |
| Queda no meio | AT-009, AT-014 | idem | cópia da skill em que gravar um arquivo dá erro de disco, um arquivo por vez | 6 pontos na regra, 4 no ato |
| Não regressão | AT-012 | `comparar-motor.py` | a v2.74.0 e esta versão, 13 passos por revisor | 0 diferenças |
| Textos e cópias | AT-013 | o teste e o `gerar-motor-revisao.py --conferir` | unittest | 2 skills |
| Testes que já existiam | revisores, robô do CFC, revisões automáticas | 7 módulos, no Verify Gate | unittest | 387 testes verdes |

**Sabotagens** (rodadas no protótipo em 2026-12-28, todas acusadas; cada trecho aparece 1 vez em `scripts/motor_revisao.py`):

| AT | Trocar | Por | O que o teste acusa |
|---|---|---|---|
| `AT-001` | `fila + [x for x in regra.get("conflito_com") or [] if x in cat]` | `fila` | fonte do conflito fora do catálogo |
| `AT-002` | `escritas.update(v["fichas"])`, no trazer da regra | nada | ficha anunciada e não gravada |
| `AT-003` | `fila.append(uma_linha(sem_controle(mae)))` | `pass` | solução vinculada fora do catálogo |
| `AT-004` | `anotar_conflitos(ler(idx_cam), xs)` | `ler(idx_cam)` | conflito fora do índice |
| `AT-005` | `if sha_linha(dele) in publicadas or fid in mandou:` | `if fid in mandou:` | linha publicada tratada como edição |
| `AT-006` | `elif x["ficha_editada"] and fid not in mandou:` | `elif False:` | ficha do aluno trocada sem ordem |
| `AT-007` | `"igual" if ficha_igual and linha_igual else` | `"igual" if ficha_igual else` | linha mudada que não aparece |
| `AT-008` | o `dono.setdefault(…)` de `fichas_de` | `pass` | ato decidido sem a regra |
| `AT-009` | a união com `ja_anunciados`, na retomada da regra | `pass` | arquivo gravado fora do índice |
| `AT-010` | `if not dentro(d, pasta):` | `if False:` | gravação por link fora da base |
| `AT-011` | `if len(shas) > 1:` | `if True:` | semente de hoje mudaria |
| `AT-012` | o `if trocados else ""` de `linha_dos_trocados` | sem ele | linha vazia no log de regra comum |
| `AT-014` | o `v["sairam"].append(…)` da linha do catálogo | `pass` | texto do aluno perdido |
| `AT-014` | o `trocou.insert(0, f"ficha …")` | `pass` | troca sem antes e depois |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| fonte, apoio ou solução vinculada que nem a semente tem | traz o resto e avisa para acrescentar com a `sdd-kb` | N.A. |
| ficha do aluno que não abre como texto | fica como está, com aviso; o item não é oferecido até ele corrigir | Depois de corrigir |
| destino que é link para fora da base | `DECISÃO NÃO GRAVADA`, 0 arquivos | Depois de trocar o link |
| log, registro ou outro destino sem permissão | `DECISÃO NÃO GRAVADA`, 0 arquivos | Depois de liberar |
| o validador da `sdd-kb` recusaria a base | ato sozinho: `DECISÃO NÃO GRAVADA`, 0 arquivos, com a linha dele; regra: traz e avisa | Depois de decidir ou acertar o que ele aponta |
| disco cheio no meio | `DECISÃO INTERROMPIDA`; o mesmo comando completa | Sim |

---

## Configuration

N.A. — nenhuma chave nova.

---

## Observability

N.A. — a trilha é o `log.md` da base e o registro `sdd/*_SEMENTE.md`, que o git do aluno versiona.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| — | revisão externa do DESIGN: ver `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s3.md` | — | — | — |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-28 | design-agent | Initial version. `[auto]` o sha256 do item é do par, e linha sem ficha também é atualizada com a regra — porque o tipo do ato mora no catálogo · para desfazer: `sha_do_ato` e o ramo das trocas em `levar_fontes` |
| 1.1 | 2026-12-28 | design-agent | Revisão externa D1: o ato trazido sozinho não atualiza a solução vinculada que pertence a outra regra (R1); a vinculada que nem a semente tem é avisada (R2) |
| 1.2 | 2026-12-28 | build | Avaliação em contexto fresco e raio de impacto: `[auto]` o trazer só do ato recusa quando a base deixaria de passar no validador (Decision 2) · para desfazer: `choques_novos`; a linha de lei deixa de ser trocada (Decision 3, desfaz o `[auto]` da 1.0); a pasta de regras que é link para fora também recusa |
| 1.3 | 2026-12-28 | build | Rodada 5 da revisão: ato sem ficha vira item (`ato_sem_ficha`), e a troca de tipo da linha entra na conferência (`choques_novos`) |
| 1.4 | 2026-12-28 | build | Avaliação do 2º ciclo: ficha que só o aluno tem deixa de esconder a mudança da linha (`ficha_dele`, `presa`); o validador da `sdd-kb` roda numa cópia antes de gravar (`recusas_novas`), proteção que o Roberto escolheu |
| 1.5 | 2026-12-28 | build | Avaliação do 3º ciclo: a conferência roda com o log e apesar de link quebrado, não acusa link que existe e diz quando não rodou; ato que volta a um texto já trazido é item (`ato_decidido`); `conflito_com` nulo não é conflito; ato sem linha na semente não diz que trouxe |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`
