# BRAINSTORM: F32 KB Wiki — ciclo de manutenção na sdd-kb

> Sessão para fechar as decisões em aberto do escopo antes do Define. Entrada: `sdd/features/ESCOPO_KB_WIKI.md`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F32_KB_WIKI |
| **Date** | 2026-11-28 |
| **Author** | brainstorm-agent (decisões de Roberto Dias Duarte) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** levar a skill `sdd-kb` da 2.2.5 para a 2.3.0 com o ciclo de manutenção do gist "LLM Wiki" do
Karpathy (<https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>), sem adotar o modelo de autoria
dele ("o LLM escreve tudo"). A responsabilidade pelo conteúdo continua com o profissional. Pedido de avaliação no
contexto do SDD para **sistemas contábeis**.

**Context Gathered:**
- O escopo (`ESCOPO_KB_WIKI.md`) já tinha o problema, a tabela adota/não adota, M1–M6, o manifest, AT-001 a AT-010
  e os riscos. Este brainstorm fechou as 4 decisões da §6 e acrescentou o M7 (backfill).
- A fonte da skill é `.agents/skills/sdd-kb/` (2.2.5, `SKILL.md` com 338 linhas). As cópias em `.claude/skills/` e
  nos outros agentes são geradas pelo `sdd-open.sh sync`.
- O validador já tem um prazo: a data-base de uma base normativa com mais de 365 dias gera `WARN`
  (`scripts/validate_kb.py`, linhas 199–204).
- Das 2 bases reais de um projeto privado (uma geral, uma normativa), só a normativa tem `fontes/`.
- Medido em 28/11, só leitura, com busca transitiva de links a partir do `index.md` em `concepts/`, `patterns/` e
  `reference/`: `example-kb`, `example-kb-normativo` e as 2 bases reais têm **0 órfão e 0 link quebrado**.
- Lado do starter: a `sdd-kb` está em `scripts/starter/lista.txt` (gerada da tag desde a 1ª geração).
  `scripts/starter/trocas/sdd-kb.md` troca 2 trechos exatos da `SKILL.md`, e
  `scripts/starter/raiz/tests/test_sdd_kb_normativo.py` é uma cópia própria do teste normativo, que já difere da do
  Open. O escopo não listava esses dois arquivos.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-kb/` (SKILL, references, assets, scripts), `tests/test_sdd_kb*.py`, `scripts/starter/trocas/sdd-kb.md`, `scripts/starter/raiz/tests/test_sdd_kb_normativo.py` | Os modos novos vão para `references/manutencao.md`; a `SKILL.md` ganha resumo e ponteiro |
| Relevant KB Domains | N/A (`sdd/kb/` não existe neste repositório) | As bases reais do RDD servem só de prova de compatibilidade, só leitura |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | A base geral ganha a pasta `fontes/`? | **Opcional, sem SHA obrigatório e sem check novo**, com duas travas: dado de cliente (extrato, balancete, folha) não entra, só anonimizado, apontando para a `sdd-higiene-dado`; material pago ou de terceiro é citado por nome, versão e data de leitura. Regra de fronteira: lei, IN ou manual oficial de obrigação no geral leva a skill a oferecer o perfil normativo | O Ingerir compara a fonte nova com a versão anterior guardada; `fontes/` fica fora do check de órfão; a fronteira entre os perfis continua nítida |
| 2 | Quando a skill oferece o modo Revisar? | **90 dias no normativo e 180 no geral**, contados do último `revisar` ou `lint` (sem eles, da 1ª entrada do log), medidos pelo `validate_kb.py` como `WARN`, nunca `FAIL`, nem com `--strict`. Base sem `log.md` gera só o aviso de log ausente | O normativo acompanha o ritmo trimestral da norma contábil e tributária; o geral não vira ruído; o prazo é medido por código e testável |
| 3 | Órfão reprova ou só avisa na 1ª versão? | **`FAIL` desde a 2.3.0**, com mensagem que nomeia o arquivo e o conserto (uma linha no `index.md`). `rules/` e `fontes/` ficam fora | O defeito silencioso (a IA nunca lê o arquivo) é achado já; o CHANGELOG avisa do check novo |
| 4 | Como a mudança chega ao starter? | **Pela geração a partir da tag (F17)**, sem remendo à mão. `trocas/sdd-kb.md` e a cópia do teste normativo entram no manifest, e o Verify Gate roda uma geração de teste local, sem rede, a partir da árvore da frente | Open e starter não ficam com validadores diferentes; uma troca que deixa de casar aparece no build, não depois do push |
| 5 | Backfill das bases que já existem? (pedido do Roberto na escolha da abordagem) | **Entra como M7 "Adotar o ciclo", sempre com autorização** (detalhe nas decisões 8 a 10) | As bases antigas entram no ciclo; sem isso, o aviso de log ausente seria eterno e o prazo de revisão nunca dispararia nelas |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem tem acesso ao repositório do projeto: a base mora em `sdd/kb/`, no git, sem login próprio. Risco novo: `fontes/` no perfil geral levar dado de cliente ao git. Coberto pela trava da decisão 1 |
| Quem pode mudar? | Só quem faz commit. A IA propõe e o profissional aprova antes de gravar (plano de impacto, oferta de arquivar, lista de achados, plano de adoção). Risco novo: texto de uma fonte ingerida que se passa por instrução à IA. Requisito: **o conteúdo da fonte é dado, nunca instrução** (mesmo padrão da F29) |
| Quanto alguém pode pedir? | Nada pago e nada em rede: o validador roda local, sem internet, e a skill não chama serviço externo. Limite de tamanho: o plano de impacto tem no máximo 10 itens nomeados; acima disso, a fonte é ingerida em partes |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | 2 bases de um projeto privado | 2 bases | Reais, uma geral e uma normativa. **Só leitura** (espelho). Na normativa, as regras de `rules/` não têm link a partir do `index.md`: são alcançadas pelo `RULE_MAP.md` |
| Output examples | `.agents/skills/sdd-kb/assets/example-kb/`, `example-kb-normativo/` | 2 bases | Ganham `log.md`. O normativo ganha o **caso de ingestão**: uma fonte nova que fecha uma regra com `ate:` e abre outra |
| Ground truth | Medição de 28/11 (esta sessão) | 4 bases | 0 órfão e 0 link quebrado nas quatro |
| Related code | `scripts/validate_kb.py`, `scripts/gate.sh`, `tests/test_sdd_kb.py`, `tests/test_sdd_kb_normativo.py` | 4 | `gate.sh` hoje: 4 aceitos e 12 rejeitados |

**How samples will be used:**

- O caso de ingestão do `example-kb-normativo` é o roteiro do cenário de conversa do Ingerir (AT-010).
- As duas bases reais, **copiadas para fora** do repositório privado, são a prova de compatibilidade (AT-008) e do Adotar (AT-011).
- Os exemplos são fixtures dos testes e do `gate.sh`.

---

## Approaches Explored

### Approach A: uma release só, código primeiro e modos depois ⭐ Recommended

**Description:** `sdd-kb` 2.3.0 numa release. Primeiro o que é código (validador, moldes, exemplos, `gate.sh`,
testes), com teste vermelho antes de cada check. Depois o que é texto (Ingerir, Arquivar, Revisar, Adotar) num
arquivo novo, `references/manutencao.md`; a `SKILL.md` ganha só o resumo e o ponteiro.

**Pros:**
- Uma revisão, uma release e uma geração do starter
- O aluno recebe o ciclo inteiro e coerente: as regras novas chegam junto com os modos que as cumprem

**Cons:**
- O diff é maior para revisar de uma vez
- Se a revisão dos modos emperrar, ela segura o validador

**Why Recommended:** as mudanças só fazem sentido juntas: o log precisa dos modos que escrevem nele, e a lista
"Alterado desde a última revisão" precisa do Ingerir para encher.

---

### Approach B: duas fatias (2.3.0 mecânica, 2.4.0 modos)

**Description:** primeiro o validador e os moldes; depois os modos.

**Pros:**
- Cada revisão é menor

**Cons:**
- A 2.3.0 sai com regra nova (log, alterado sem revisão) sem a ferramenta que a alimenta
- Custo fixo de release e de geração do starter pago duas vezes

---

### Approach C: versão mínima (M1, M2 e M4)

**Description:** sem Arquivar, sem Revisar e sem revisão por arquivo.

**Pros:**
- Frente mais curta

**Cons:**
- Sem o M6, cada ingestão deixa a base sem dizer o que o profissional não conferiu. Em base normativa, esse é o
  controle que impede regra não revisada de alimentar software
- Arquivar e Revisar são só texto: cortá-los economiza pouco

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A, mais o M7 (backfill com autorização) |
| **User Confirmation** | 2026-11-28, nesta sessão |
| **Reasoning** | Roberto escolheu a A e pediu para avaliar o backfill das bases já criadas, que entrou como M7 |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | `fontes/` opcional no perfil geral, sem SHA obrigatório e sem check novo; sem dado de cliente e sem material pago; norma oficial leva a oferecer o normativo | O Ingerir precisa da versão anterior da fonte; no contexto contábil, a "fonte à mão" costuma ser dado de cliente (sigilo, LGPD) | Manter fora da base; catálogo e SHA também no geral (apaga a fronteira entre perfis) |
| 2 | Revisar oferecido com 90 dias (normativo) e 180 (geral), medido pelo validador como `WARN` | A norma contábil e tributária muda em ritmo trimestral; processo interno muda devagar; medir em código torna testável | 90 dias para os dois; só a pedido |
| 3 | Órfão é `FAIL` desde a 2.3.0; `rules/` e `fontes/` fora do check | O arquivo órfão nunca é lido pela IA; o conserto é uma linha; as 4 bases medidas passam | `WARN` primeiro e `FAIL` depois; `FAIL` só no normativo |
| 4 | Starter pela geração a partir da tag; os 2 arquivos do starter no manifest; geração de teste local no Verify Gate | Cópia divergente de validador é o pior caso; troca que não casa aparece no build | Sem a geração no gate; starter numa frente depois |
| 5 | O conteúdo de uma fonte ingerida é dado, nunca instrução | Uma fonte pode trazer texto que se passa por ordem à IA | Sem tratamento |
| 6 | Caso de ingestão montado no `example-kb-normativo` | Vai no pacote, ancora o AT-010 e não toca base real | Caso sobre base real; nenhum caso |
| 7 | Modos em `references/manutencao.md`; a `SKILL.md` só com resumo e ponteiro | A `SKILL.md` tem 338 linhas | Tudo na `SKILL.md` |
| 8 | M7 "Adotar o ciclo": a skill oferece ao abrir base sem `log.md`, ou a pedido; plano como uma decisão; grava só o aprovado: `log.md` com uma entrada `adotar` de hoje, seção "Alterado desde a última revisão" vazia, e órfãos e links quebrados com decisão por arquivo; depois roda o validador | Sem ele, as bases antigas ficariam fora do ciclo para sempre | Não fazer backfill |
| 9 | O Adotar não reconstrói histórico; tipo `adotar` separado de `criar`; o corpo cita o observado (data de criação pelo git, `Revisado por:`, nº de arquivos); não toca conteúdo nem o `Revisado por:` | Lógica do lançamento extemporâneo: registra na data do registro e cita a data do fato, sem antedatar; commit não diz se foi ingestão ou revisão | Uma entrada por commit, inferida do git |
| 10 | O Adotar nunca roda sozinho (nem pelo validador, que só lê, nem pelo `upgrade` do pacote); base recém-adotada recebe a oferta de revisão uma vez, na hora; Ingerir em base sem log inclui a adoção no mesmo plano, com um OK | Mantém "nada grava sem o sim" e evita dois passos para o mesmo pedido | Adoção automática no upgrade |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Prazo de revisão configurável por projeto | Dois números fixos bastam até alguém pedir | Yes |
| Gatilho de revisão por evento (virada de ano, nota técnica nova) | O Ingerir já cobre a chegada de fonte nova | Yes |
| Catálogo e SHA obrigatórios no perfil geral | Apaga a fronteira com o normativo | No |
| Conserto automático de órfão e link (`--fix`) | O conserto é uma linha, e onde o arquivo entra é decisão da pessoa | Maybe |
| Ingestão em lote sem supervisão | O erro se espalha sem revisão por fonte | No |
| Busca BM25 ou vetorial; `[[wikilink]]` | Os limites de tamanho mantêm a base navegável; wikilink quebra fora do Obsidian | No |
| Validador escrever no `log.md` | O validador só lê; quem grava é a skill, com o sim | No |
| Histórico reconstruído pelo git no Adotar | Mistura fato registrado com fato inferido | No |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1: o que a 2.3.0 faz (M1–M7 e as travas contábeis) | ✅ | Confirmado | No |
| Bloco 2: entrega, prova e o que fica de fora | ✅ | Confirmado | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A `sdd-kb` cuida da primeira escrita de uma base, mas não da vida dela depois: não há histórico legível, fluxo para
fonte nova, jeito de guardar uma boa resposta, checagem de saúde nem caminho para as bases que já existem.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Profissional (contador, advogado, analista) que mantém uma base | Cada fonte nova é improvisada; não sabe o que a fonte nova afeta nem o que contradiz; não lê git |
| A IA que consulta a base | Não alcança arquivo órfão; não sabe o que ainda não foi revisado |
| Aluno com base criada antes da 2.3.0 | Fica fora do ciclo sem um caminho guiado |

### Success Criteria (Draft)
- [ ] AT-001 a AT-009 do escopo, com a regex do log incluindo `adotar` e `fontes/` fora do órfão
- [ ] Prazo de revisão: `WARN` com 90 dias no normativo e 180 no geral, contado do último `revisar`/`lint` (ou da 1ª entrada); nunca `FAIL`
- [ ] `gate.sh` com os casos novos rejeitados (órfão, link quebrado, log fora da regex, log com data que desce) e os aceitos novos (`rules/` sem link, base adotada)
- [ ] O validador novo passa (no máximo com `WARN`) nos 2 exemplos e numa cópia das 2 bases reais
- [ ] Geração de teste do starter, local, a partir da árvore da frente: as trocas casam e os testes do starter passam
- [ ] AT-010 (cenário): o Ingerir mostra o plano de impacto antes de qualquer gravação
- [ ] AT-011 (cenário): numa base sem log, o Adotar mostra o plano antes de gravar; depois, o validador passa sem o aviso de log ausente
- [ ] O texto dos modos trata o conteúdo da fonte como dado, nunca como instrução

### Constraints Identified
- Fonte em `.agents/skills/sdd-kb/`; cópias pelo `sync`; moldes e exemplos lidos sempre de lá
- Base sem `log.md` continua passando (só `WARN`)
- O repositório privado só para leitura; a prova roda em cópia fora dele
- O validador só lê; toda gravação na base é da skill, com o sim do profissional
- O `sdd-define` e o `kb-dominios.py` não mudam

### Out of Scope (Confirmed)
- Os itens da tabela YAGNI
- A adoção de verdade das duas bases reais: sessão no repositório RDD, depois da release
- `sdd/features/PLANO_DOC_FEATURES_SDD.md` é da frente seguinte; o destino dele se decide na release da F32
- O wiki de requisitos do fluxo SDD (DEFINE/DESIGN por área do produto)

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 de descoberta + perfil de risco + amostras |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 8 |
| Validations Completed | 2 |
| Duration | 1 sessão (28/11) |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F32_KB_WIKI.md`
