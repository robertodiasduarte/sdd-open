# ESCOPO — sdd-kb com o ciclo de manutenção do LLM Wiki

> **Status:** proposta, antes do Brainstorm · **Data:** 2026-11-28 · **Skill-alvo:** `sdd-kb` 2.2.5 → 2.3.0
> **Fonte da ideia:** gist "LLM Wiki" de Andrej Karpathy (04/04/2026),
> <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>
> **Fora deste escopo:** o wiki de requisitos do fluxo SDD (DEFINE/DESIGN por área do produto) é outra frente.

## 1. Problema

A `sdd-kb` cuida bem da **primeira escrita** de um domínio: recorte, entender × fazer, limites de tamanho,
fonte, registro no índice, revisão do profissional e o perfil normativo (vigência, degrau, SHA-256, conflitos).
A **vida da base depois disso** fica em uma linha só ("Já existe KB deste domínio: expandir o existente").
Faltam quatro coisas que o LLM Wiki resolve:

| Lacuna | Sintoma | O que o LLM Wiki faz |
|---|---|---|
| Sem histórico legível | Só o git mostra o que mudou e quando, e o aluno não lê git | `log.md` só de acréscimo, com prefixo filtrável |
| Sem fluxo para fonte nova | Cada expansão é improvisada: não se sabe quais arquivos a fonte nova afeta nem o que ela contradiz | **Ingest**: uma fonte nova atualiza todas as páginas afetadas e registra os conflitos |
| Uma boa resposta se perde | Uma análise feita numa consulta morre no chat | **Arquivar resposta**: ela vira página da base |
| Só lint estrutural | O `validate_kb.py` confere tamanho, placeholder, registro e SHA, mas não acha arquivo órfão, link quebrado nem contradição entre arquivos | **Lint** de saúde: órfãos, links faltando, contradições, afirmações vencidas |

## 2. Princípio: o que se adota e o que não se adota

Do LLM Wiki se adota **o ciclo de manutenção** (ingerir, arquivar, revisar, registrar). Não se adota o
**modelo de autoria**, em que o LLM escreve tudo e o humano raramente entra. A regra da skill continua a mesma:
a IA organiza e redige, e o profissional responde pelo conteúdo.

| Do gist | Decisão | Por quê |
|---|---|---|
| Wiki persistente que acumula conhecimento | ✅ adota | É o que a skill já é. Falta só o ciclo de manutenção |
| `index.md` como porta de entrada | ✅ já existe | `index.md` por domínio e `_index.yaml` do projeto |
| `log.md` só de acréscimo | ✅ adota (M1) | Barato. Dá ao aluno e à IA a linha do tempo da base |
| Ingest de fonte nova | ✅ adota com OK antes de gravar (M2) | O gist prefere uma fonte por vez, com supervisão, e é esse o modo que se adota |
| Resposta boa vira página | ✅ adota como oferta, nunca automática (M3) | Mesmas regras de classificação, tamanho e fonte |
| Lint de saúde | ✅ adota em duas partes (M4 mecânico, M5 semântico) | O mecânico vira exit code e o semântico vira lista para decidir |
| "O LLM escreve tudo" | ❌ não adota | A base é consultada quando a pessoa não sabe. Erro sem revisão se repete com confiança |
| Ingest em lote sem supervisão | ❌ não adota | Mesmo motivo |
| Resumir as fontes brutas em páginas | ❌ não adota | A skill guarda o que **você aprendeu**, não a cópia da documentação. No normativo, a fonte fica em `fontes/` com SHA |
| Busca BM25/vetor (qmd) | ❌ não adota | Os limites de tamanho mantêm a base navegável pelo índice |
| Dependência de Obsidian | ➖ compatível, não exigido | Links markdown relativos já abrem no Obsidian. Não se adota `[[wikilink]]`, que quebra fora dele |

## 3. Mudanças propostas

### M1 — `log.md`: histórico só de acréscimo

- Arquivo novo e opcional por domínio: `sdd/kb/<slug>/log.md`, a partir de `assets/LOG_TEMPLATE.md`.
- Cada entrada começa com `## [AAAA-MM-DD] <operação> | <título>`, com `<operação>` ∈ {`criar`, `ingerir`,
  `arquivar`, `revisar`, `lint`}. Abaixo vêm 1 a 5 linhas: arquivos tocados, fonte, conflitos abertos.
- Consulta: `grep '^## \[' sdd/kb/<slug>/log.md | tail -5` mostra as últimas 5 entradas.
- Sem limite de linhas (como `reference/`): ninguém lê o log inteiro, só o fim.
- **Validador:** se `log.md` existir, toda linha `## [` segue a regex
  `^## \[\d{4}-\d{2}-\d{2}\] (criar|ingerir|arquivar|revisar|lint) \| .+$` e as datas não descem
  (só acréscimo). Log ausente vira `WARN`, não `FAIL`, para não quebrar as bases que já existem.
- A skill acrescenta uma entrada em toda operação que grava (M2, M3, M5 e a primeira escrita, passo 8).

### M2 — Modo **Ingerir fonte nova**

Entra no lugar da exceção "Já existe KB deste domínio". Passos:

1. Ler a fonte. No perfil normativo, catalogar primeiro (`fontes/CATALOGO.md`, degrau, SHA-256).
2. Montar o **plano de impacto**, sem gravar nada:
   - arquivos que mudam (`concepts/`, `patterns/`, `quick-reference.md`, `rules/`), com uma linha cada;
   - arquivos novos e a classificação de cada um (entender × fazer);
   - o que a fonte **contradiz** na base (vira conflito registrado, nunca troca silenciosa);
   - no normativo, as regras que fecham com `ate:` e as que nascem.
3. Mostrar o plano como **uma decisão**: aplicar tudo, aplicar uma parte ou não aplicar.
4. Gravar o que foi aprovado, respeitando os limites. Arquivo que estoura é dividido, não resumido.
5. Registrar no `log.md` e atualizar o `index.md` (arquivos novos entram na tabela).
6. Marcar os arquivos tocados em **"Alterado desde a última revisão"** no `index.md` (ver M6).
7. Rodar o `validate_kb.py` e, no normativo, regerar o `RULE_MAP.md`.

### M3 — Modo **Arquivar resposta**

Quando uma consulta à base produz uma análise reutilizável (comparação, tabela de decisão, conexão nova),
a skill **oferece uma vez**, em uma linha: "Quer guardar isto na base como conceito/receita?".

- Classificação entender × fazer, os mesmos limites e o molde do tipo.
- Fonte declarada como `síntese de: <arquivos da base usados>`, e o que veio de fora da base vai marcado
  como não verificado.
- Entra no `index.md`, no `log.md` (`arquivar`) e em "Alterado desde a última revisão".
- Nunca grava sem o sim. Se a resposta passa do limite, não é um arquivo só.

### M4 — Lint mecânico (no `validate_kb.py`, com exit code)

| Check | Regra | Severidade |
|---|---|---|
| Órfão | Arquivo de `concepts/`, `patterns/` ou `reference/` que não se alcança por link a partir do `index.md` (busca transitiva) | `FAIL` |
| Link quebrado | Link markdown relativo (`](x.md)`) para arquivo que não existe | `FAIL` |
| Log malformado | M1: prefixo fora da regex ou data que desce | `FAIL` |
| Alterado sem revisão | Seção "Alterado desde a última revisão" do `index.md` não vazia | `WARN` (com `--strict`, `FAIL` no normativo) |

**`rules/` fica fora do check de órfão.** Chega-se às regras pelo `RULE_MAP.md`, pelo ID, não por link, e
o validador já confere a deriva do RULE_MAP. Medido em 28/11 nas 2 bases reais de um projeto privado: na geral,
todos os arquivos são alcançáveis; na normativa, as regras não têm link a partir do
`index.md` e estão todas no RULE_MAP. Incluir `rules/` reprovaria uma base correta. As duas bases têm 0 link quebrado.

### M5 — Modo **Revisar a base** (lint semântico, feito pelo LLM)

Disparado a pedido ("revisa a base", "a base está em dia?") ou oferecido quando o `log.md` não tem
`revisar` nem `lint` há mais de 90 dias. Procura:

1. contradições entre arquivos da mesma base;
2. afirmações que uma fonte mais nova do catálogo superou;
3. termo que aparece em 3 ou mais arquivos e não tem conceito próprio;
4. receita que cita passo ou ferramenta que outro arquivo diz estar aposentado;
5. data-base vencida no normativo (hoje o aviso já existe; aqui ele vira item da lista);
6. marcas de "não verificado" que alguma fonte do catálogo já permite confirmar.

Saída: uma **lista de achados**, cada um com arquivo, trecho, por que preocupa e uma decisão (corrigir,
registrar conflito, deixar como está). **Nada é alterado sem o sim do profissional.** Os achados aceitos
passam pelo M2 (mesmo plano de impacto). Entrada no `log.md` como `lint`, com a contagem de achados e
decididos.

### M6 — Revisão por arquivo, não só pela base inteira

Hoje a revisão é do domínio inteiro (`Revisado por:` no `index.md`). Com M2 e M3, uma base revisada recebe
conteúdo novo, e marcar a base inteira como `PENDENTE DE REVISÃO` jogaria fora a revisão do resto.

- O `INDEX_TEMPLATE.md` e o `INDEX_NORMATIVO_TEMPLATE.md` ganham a seção
  `## Alterado desde a última revisão`, com uma linha por arquivo tocado e a data.
- O profissional revisa esses arquivos, a lista esvazia e o `log.md` recebe `revisar`.
- Com `--strict`, uma base normativa com essa lista cheia reprova, como já reprova `PENDENTE DE REVISÃO`:
  uma base com regra não conferida não alimenta software.

## 4. Arquivos afetados

| Arquivo | Mudança |
|---|---|
| `.agents/skills/sdd-kb/SKILL.md` | Modos M2, M3 e M5 no procedimento; a exceção "Já existe KB" aponta para o M2; o passo 8 registra no `log.md`; checklist |
| `.agents/skills/sdd-kb/references/kb-protocol.md` | Seção nova "Manutenção da base" (ciclo, log, órfão, revisão por arquivo) e tipo `log` na tabela de apoio |
| `.agents/skills/sdd-kb/references/como-falar.md` | Status dos modos (ex.: `KB · Ingerir: ✅ 1 Fonte · ▶️ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`) e exemplo da decisão do plano de impacto |
| `.agents/skills/sdd-kb/assets/LOG_TEMPLATE.md` | Novo |
| `.agents/skills/sdd-kb/assets/INDEX_TEMPLATE.md`, `INDEX_NORMATIVO_TEMPLATE.md` | Seção "Alterado desde a última revisão" |
| `.agents/skills/sdd-kb/assets/example-kb/`, `example-kb-normativo/` | `log.md` de exemplo; o normativo com uma ingestão que fecha regra com `ate:` |
| `.agents/skills/sdd-kb/scripts/validate_kb.py` | Checks do M4 |
| `.agents/skills/sdd-kb/scripts/gate.sh` | Casos novos rejeitados: órfão, link quebrado, log fora da regex, log com data que desce (12 → 16). Caso aceito: base com `rules/` sem link a partir do index |
| `tests/test_sdd_kb.py`, `tests/test_sdd_kb_normativo.py` | Testes de cada check e da compatibilidade (base sem `log.md` passa com `WARN`) |
| `.agents/skills/sdd-kb/CHANGELOG.md` | Entrada 2.3.0 |

O `sdd-define` e o `kb-dominios.py` **não mudam**: o campo "KB Domains" continua lendo `ls sdd/kb/`.

## 5. Critérios de aceite (rascunho para o DEFINE, em EARS)

| ID | Critério |
|---|---|
| AT-001 | **When** `log.md` existir e uma linha `## [` fugir da regex do M1, `validate_kb.py` **shall** sair com 2 e nomear a linha |
| AT-002 | **When** duas entradas do `log.md` tiverem data decrescente, `validate_kb.py` **shall** sair com 2 |
| AT-003 | **While** `log.md` estiver ausente, `validate_kb.py` **shall** emitir `WARN` e manter o exit code das outras regras |
| AT-004 | **When** um arquivo de `concepts/`, `patterns/` ou `reference/` não for alcançável por link a partir do `index.md`, `validate_kb.py` **shall** sair com 2 e nomear o arquivo |
| AT-005 | **When** um arquivo de `rules/` não tiver link a partir do `index.md` mas o ID constar do `RULE_MAP.md`, `validate_kb.py` **shall** passar (sem `FAIL` de órfão) |
| AT-006 | **When** um link markdown relativo apontar para arquivo que não existe, `validate_kb.py` **shall** sair com 2 |
| AT-007 | **While** a seção "Alterado desde a última revisão" tiver linhas, `validate_kb.py` **shall** emitir `WARN`; com `--strict` num domínio normativo, **shall** sair com 2 |
| AT-008 | `validate_kb.py` **shall continue to** passar com 0 nos exemplos `example-kb/` e `example-kb-normativo/` atualizados e nas bases que já existem sem `log.md` |
| AT-009 | `bash scripts/gate.sh` **shall** terminar com `RESULTADO: VERDE`, rejeitando cada caso novo pelo motivo certo |
| AT-010 | **When** o modo Ingerir rodar, a skill **shall** mostrar o plano de impacto antes de qualquer gravação (cenário de conversa, verificado como os cenários do modo Define das outras skills) |

AT-010 é o único que não sai de um script. O jeito de provar isso fica para o Design.

## 6. Decisões em aberto (para o Brainstorm)

1. **Fontes brutas no perfil geral.** O gist tem a camada `raw/`, que não se altera. A skill só tem
   `fontes/` no normativo. Abrir `fontes/` (sem SHA obrigatório) no perfil geral, ou manter as fontes fora
   da base e citadas por nome?
2. **Gatilho do modo Revisar.** 90 dias sem `revisar`/`lint` é um número inventado. Vale um valor por
   perfil (normativo mais curto)?
3. **Órfão como `FAIL` ou `WARN`** na primeira versão. `FAIL` pega o problema dos "4 domínios invisíveis"
   dentro do domínio. `WARN` é mais gentil com bases que já existem fora deste projeto.
4. **Starter.** A mudança chega ao aluno pela geração do starter a partir da tag (F17), sem remendo à mão.

## 7. Riscos

| Risco | Mitigação |
|---|---|
| A base cresce sem limite com ingestões e respostas arquivadas | Os limites por arquivo continuam valendo; o M5 sugere separar; arquivar é sempre oferta |
| Revisão por arquivo vira desculpa para nunca revisar a base | `WARN` sempre visível, `FAIL` no `--strict` normativo, item do M5 |
| O plano de impacto fica longo e o aluno aprova sem ler | Plano com no máximo 10 itens nomeados e "e mais N"; acima disso, ingerir em partes |
| Check de órfão reprova base que já existe | `rules/` fora (medido); AT-008 roda nas bases reais antes de publicar |
