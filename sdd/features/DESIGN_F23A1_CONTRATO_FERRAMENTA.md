# DESIGN: F23A1 Contrato de ferramenta

> Technical design for the `Tipo=ferramenta` row of the prompt inventory and the lint that checks it

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F23A1_CONTRATO_FERRAMENTA |
| **Date** | 2026-12-06 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F23A1_CONTRATO_FERRAMENTA.md](./DEFINE_F23A1_CONTRATO_FERRAMENTA.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd-design (passo 5.5)                sdd-build (roteador por Tipo)
 preenche o inventário                 lê a linha e constrói
        │                                      │
        ▼                                      ▼
 ## LLM Prompts do DESIGN ──────────────► one-shot / loop  → sdd-prompt-builder (<tools> descreve a ferramenta)
   | # | Nome | Tipo | ...                ferramenta       → descrição (prompt-builder) + validação em código
   | 1 | classificar | one-shot            + teste "argumento recusado" + teste "irreversível sem aceite não executa"
   | 2 | fechar_mes  | ferramenta
   #### Prompt 1: ...   (campos de prompt)
   #### Ferramenta 2: ... (contrato da ferramenta; o número é o da linha)
        │
        ▼
 sdd/bin/design-lint.py  ── confere colunas, blocos e o contrato de cada linha `ferramenta`
        ▲
 sdd/templates/fragments/LLM_PROMPTS_DESIGN.md (molde)  ·  docs/llm-in-code.md (exemplo ilustrativo)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Molde do inventário | ganha o Tipo `ferramenta`, a regra do nome e o molde do bloco (dentro de cerca) | Markdown |
| `design-lint.py` | confere o contrato de cada linha `ferramenta` e a contagem de blocos por tipo | Python 3.9 stdlib |
| Regra `<tools>` e integração do prompt-builder | como se descreve a ferramenta para o modelo | Markdown |
| `sdd-design` / `sdd-build` (+ modo web) | a Design preenche o contrato; a Build escreve a descrição e a validação em código, com os 2 testes | Markdown |
| S20 e `safety_and_effects` | apontam para o contrato como o lugar do "o que a ferramenta pode fazer" | Markdown |
| Docs `llm-in-code` (en e pt-BR) | exemplo ilustrativo (fechar o mês, telefone) | Markdown |

---

## Key Decisions

### Decision 1: Bloco próprio `#### Ferramenta N:` ligado à linha pelo número do inventário

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** a linha do inventário já tem 11 colunas e o bloco `#### Prompt N:` tem campos de prompt (Autônomo?, Verification interna, Eval mínimo) que não valem para ferramenta; hoje o lint pareia linha e bloco por posição.

**Choice:** a linha `ferramenta` usa as mesmas colunas do inventário (prompt-only como `n/a`) e o contrato vai num bloco `#### Ferramenta N: <nome>`, onde N é o `#` da linha. O lint pareia os blocos `#### Prompt` com as linhas `one-shot`/`loop`, na ordem, e os `#### Ferramenta` com as linhas `ferramenta`, pelo número.

**Rationale:** nenhuma coluna nova (DESIGN antigo não muda); campos de prompt não são exigidos da ferramenta; o número deixa o pareamento explícito, com a contagem de blocos por tipo.

**Alternatives Rejected:**
1. Colunas novas na tabela do inventário - rejeitada: quebra o formato de todo DESIGN existente e aumenta a tabela já larga.
2. Reusar `#### Prompt N:` com campos de ferramenta - rejeitada: o lint teria de adivinhar o conjunto de campos pelo Tipo e a mensagem de falta ficaria confusa.

**Consequences:**
- O DESIGN com ferramenta tem dois tipos de bloco.
- DESIGN sem linha `ferramenta` segue com o mesmo exit e as mesmas mensagens (AT-006).

---

### Decision 2: Os campos do contrato e o que o lint exige de cada um

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** ESCOPO-1 lista efeito, reversibilidade, alternativa só leitura e validação por argumento; a governança (G17) acrescentou o aceite humano da irreversível.

**Choice:** seis campos, na tabela `| Atributo | Valor |` do bloco:
- **Efeito**: o que a ferramenta muda, uma frase (obrigatório);
- **Reversível?**: `sim` ou `não`, só isso (obrigatório);
- **Alternativa só leitura**: a ferramenta que mostra sem mudar (obrigatório com `não`);
- **Confirmação humana**: quem aceita antes de a ação executar e onde o código recusa a chamada sem o aceite (obrigatório com `não`);
- **Argumentos com efeito externo**: itens `` `argumento`: validação `` separados por `;`, ou `nenhum` (obrigatório);
- **Usada por**: números de linhas `one-shot` ou `loop` do inventário, separados por vírgula (obrigatório).

Campo vazio, só traço ou com chaves de molde é falta. Com `sim`, os dois campos condicionais podem ficar `n/a`.

**Rationale:** é exatamente o que a ESCOPO-1 pediu mais a G17; cada campo é conferível sem julgar o conteúdo.

**Alternatives Rejected:**
1. Exigir os dois campos condicionais sempre - rejeitada: ferramenta reversível não tem alternativa a apontar e o aluno inventaria texto.
2. Uma lista livre de "regras" - rejeitada: o lint só poderia conferir que há texto.

**Consequences:**
- O lint confere presença, forma e referência; a qualidade do texto continua sendo da revisão do DESIGN.
- Ferramenta que "lê e grava" é uma só linha `não` se algum efeito for irreversível.

---

### Decision 3: O lint não julga "nome = verbo do efeito" nem procura ferramenta sem linha

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** o DEFINE (Clarifications) deixou fora o julgamento do nome e o aviso de contrato que cita ferramenta sem linha.

**Choice:** a regra do verbo fica no molde, no `<tools>` e na integração do prompt-builder; o lint só confere que o nome da linha existe. Nenhum aviso novo.

**Rationale:** verbo de efeito em vários idiomas e em `snake_case` não se confere por regra sem falso positivo; aviso falso treina o aluno a ignorar o lint.

**Alternatives Rejected:**
1. Lista de verbos aceitos - rejeitada: lista incompleta recusaria nome bom.
2. Aviso quando o texto do contrato cita "ferramenta"/"tool" fora do inventário - rejeitada: palavra comum em prosa.

**Consequences:**
- Nome ruim passa no lint e é pego na revisão do DESIGN; pode voltar se o drift aparecer.

---

### Decision 4: Onde mora cada regra e como o texto chega ao starter

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** o inventário é lido por 7 superfícies (INVESTIGACAO I-18 a I-22) e o starter gera `sdd-design` e `sdd-build` pelo modo web, que tem outro inventário (`LP-001`).

**Choice:** a regra de descrever a ferramenta mora no `<tools>` do prompt-builder; o molde mora no fragmento; a Design e a Build só roteiam e apontam para eles. No modo web, a tabela `LP-001` ganha o Type `tool` com o mesmo contrato resumido, sem lint (o starter não roda o lint). O S20 e o `safety_and_effects` ganham 1 frase que aponta para a linha `ferramenta`. Subir a versão de `sdd-prompt-builder`, `sdd-design`, `sdd-build`, `sdd-loop-builder` e `sdd-seguranca`, e a linha de versão dos dois `web/MODO_WEB.md` (LM-053). A 10ª geração do starter não faz parte da fatia (D1, do Roberto).

**Rationale:** cada regra num lugar só; o modo web mantém a paridade de texto sem prometer lint.

**Alternatives Rejected:**
1. Repetir a regra inteira em cada skill - rejeitada: 6 cópias que divergem.
2. Deixar o modo web fora - rejeitada: o aluno do starter é o público principal e ficaria sem o contrato.

**Consequences:**
- O texto sobe junto na próxima geração do starter, pedida ao Roberto.
- Texto que cita `sdd/bin/design-lint.py` em skill do starter sai por troca (LM-035): rodar `test_gerar_starter` antes do gate.

---

### Decision 5: Exemplo ilustrativo e prova

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** ESCOPO-7: sem dados limpos do caso, usar casos ilustrativos marcados como tais.

**Choice:** `docs/llm-in-code.md` e a versão pt-BR ganham a seção "A ferramenta no inventário" com um bloco completo marcado "exemplo ilustrativo, não é dado de nenhum projeto": `fechar_mes` (irreversível, alternativa `ver_balancete`, confirmação do responsável) e um argumento `telefone` validado (só dígitos, 10 ou 11, com DDD), sem número de telefone real nem sequência de 11 dígitos (LM-012). A prova é `tests/test_design_lint.py` (nova classe `Ferramentas`, com um DESIGN de fixture que cobre cada AT) e `tests/test_f23a1_ferramenta.py` (texto por arquivo com mutante).

**Rationale:** o exemplo é o que o aluno copia; o teste de texto impede que ele suma numa edição.

**Alternatives Rejected:**
1. Fixture nova em `sdd/fixtures/design/` - rejeitada: o teste monta o DESIGN a partir da fixture existente mais o molde, como a classe `Prompts` já faz.

**Consequences:**
- Dois arquivos de teste a manter; todo arquivo novo entra no `MANIFEST.txt`.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md` | Modify | Tipo `ferramenta`, regra do nome e molde do bloco (em cerca) | (general) | None |
| 2 | `sdd/bin/design-lint.py` | Modify | conferir o contrato de cada linha `ferramenta` e a contagem de blocos por tipo | (general) | 1 |
| 3 | `tests/test_design_lint.py` | Modify | classe `Ferramentas`: uma fixture que passa e uma falta por AT-001 a AT-006 | (general) | 2 |
| 4 | `sdd/templates/DESIGN_TEMPLATE.md` | Modify | comentário com o Tipo e o bloco novo | (general) | 1 |
| 5 | `.agents/skills/sdd-prompt-builder/references/prompt-building-rules.md` | Modify | regra `<tools>` do contrato | (general) | None |
| 6 | `.agents/skills/sdd-prompt-builder/references/sdd-integration.md` | Modify | linha `ferramenta` e o bloco do contrato no roteador | (general) | 5 |
| 7 | `.agents/skills/sdd-prompt-builder/SKILL.md` | Modify | versão | (general) | 6 |
| 8 | `.agents/skills/sdd-design/SKILL.md` | Modify | passo 5.5 e versão | (general) | 1 |
| 9 | `.agents/skills/sdd-design/web/references/llm-prompts.md` | Modify | Type `tool` e contrato resumido (modo web) | (general) | 1 |
| 10 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | linha de versão (LM-053) | (general) | 8 |
| 11 | `.agents/skills/sdd-build/SKILL.md` | Modify | roteador `ferramenta` e os 2 testes; versão | (general) | 1 |
| 12 | `.agents/skills/sdd-build/web/references/llm-prompt-gate.md` | Modify | `tool` no gate do modo web | (general) | 9 |
| 13 | `.agents/skills/sdd-build/web/MODO_WEB.md` | Modify | linha de versão (LM-053) | (general) | 11 |
| 14 | `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` | Modify | S20 aponta para a linha `ferramenta`; versão da skill | (general) | 1 |
| 15 | `.agents/skills/sdd-loop-builder/references/loop-spec-rules.md` | Modify | `safety_and_effects` aponta para a linha `ferramenta`; versão | (general) | 1 |
| 16 | `docs/llm-in-code.md` | Modify | seção com o exemplo ilustrativo (en) | (general) | 1 |
| 17 | `docs/pt-BR/llm-in-code.md` | Modify | a mesma seção em português | (general) | 16 |
| 18 | `tests/test_f23a1_ferramenta.py` | Create | teste de texto das 12 superfícies, com mutante (AT-007, AT-009) | (general) | 5, 6, 8, 9, 11, 12, 14, 15, 16, 17 |
| 19 | `MANIFEST.txt` | Modify | a linha do teste novo (LM-037) | (general) | 18 |

**Total Files:** 19

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Texto novo em skill do starter que cita `sdd/bin/` derruba o gerador e ~30 testes | LM-035 | ✔ tratado | `test_gerar_starter` roda depois de editar as linhas 8 a 15 e antes do gate; texto com `design-lint.py` sai por troca em `scripts/starter/trocas/` |
| Subir a versão da skill só no `SKILL.md` derruba o gerador | LM-053 | ✔ tratado | linhas 10 e 13 trocam a linha `sdd-<skill> vX.Y.Z` dos dois `web/MODO_WEB.md` no mesmo commit do `SKILL.md` |
| Arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | linha 19, no mesmo commit do teste novo; `PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$(bash scripts/montar-pacote.sh)"` antes do gate |
| Toda `SKILL.md` tem teto de 500 linhas | LM-038 | ✔ tratado | `sdd-build` (386) e `sdd-design` (326) cabem; texto novo vai para `references/`, `wc -l` antes e `test_conversa` antes do gate |
| Asserção sem baseline vermelho; gate que só confere fiação | LM-001, LM-002 | ✔ tratado | cada teste novo roda contra a árvore antes da mudança (vermelho) e tem mutante nas sabotagens abaixo |
| Número com 11 dígitos e chave com forma de `sk-` em texto de exemplo | LM-012, LM-054 | ✔ tratado | o exemplo do telefone descreve a regra em palavras; `seguranca-varredura.sh` antes do commit |
| Frase de cenário nunca executado | LM-011 | N.A. | a fatia não tem comportamento de modelo a provar; a prova de ganho da descrição é a S2 |
| Ferramenta externa com filtro padrão não declarado | LM-060 | N.A. | nenhuma ferramenta externa é usada |

varredura rodada em 2026-12-06 (termos: design-lint, inventário, prompt-builder, starter, MANIFEST, eval, ferramenta).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 19 | sem agente especialista no projeto; o Build trata direto |

**Agent Discovery:**
- Scanned: nenhum diretório de agentes no projeto
- Matched by: —

---

## Code Patterns

Sem pattern canônico (o projeto não tem `sdd/patterns/`); `candidato a pattern: lint de DESIGN`.

### Pattern 1: Conferência do contrato de uma linha `ferramenta`

```text
# design-lint.py: depois de achar os blocos, separa por título
blocos_prompt   = títulos "#### Prompt N:"       (pareados por posição com as linhas one-shot/loop)
blocos_ferr     = títulos "#### Ferramenta N: …" (N = o # da linha do inventário)

para cada linha `ferramenta` (número n, nome):
    bloco = bloco_ferr[n]  → senão "Ferramenta n sem bloco de contrato"
    para campo em (Efeito, Reversível?, Argumentos com efeito externo, Usada por):
        valor ausente, vazio, traço ou com chaves → "<nome> sem o campo <campo>"
    reversivel = valor de Reversível? sem crases/negrito, minúsculo
    se reversivel não é "sim" nem "não" → "<nome> com Reversível? '<valor>' (esperado sim ou não)"
    se reversivel == "não":
        Alternativa só leitura e Confirmação humana vazias → "<nome> irreversível sem <campo>"
    argumentos: "nenhum" ou itens separados por ";" na forma `nome`: validação
        item fora da forma → "<nome>: argumento sem validação em código: <item>"
    Usada por: cada número deve ser linha one-shot ou loop → "<nome>: Usada por cita <n>, que não é linha de prompt"
```

### Pattern 2: Molde do bloco (dentro de cerca no fragmento)

```text
#### Ferramenta {N}: {nome}

| Atributo | Valor |
|---|---|
| **Efeito** | {o que a ferramenta muda, uma frase} |
| **Reversível?** | {sim ou não} |
| **Alternativa só leitura** | {a ferramenta que mostra sem mudar; n/a se Reversível? é sim} |
| **Confirmação humana** | {quem aceita antes de a ação executar e onde o código recusa sem o aceite; n/a se sim} |
| **Argumentos com efeito externo** | {`argumento`: validação do código; outro: validação ; ou nenhum} |
| **Usada por** | {números de linhas one-shot ou loop, separados por vírgula} |
```

### Pattern 3: Mensagens do lint (texto exato; os testes procuram estes trechos)

```text
linha %d do inventário (ferramenta '%s') sem o bloco #### Ferramenta %d
bloco #### Ferramenta %d sem linha ferramenta no inventário
Ferramenta %d (%s) sem o campo %s
Ferramenta %d (%s) com Reversível? '%s' (esperado sim ou não)
Ferramenta %d (%s) irreversível sem %s
Ferramenta %d (%s): argumento sem validação em código: %s
Ferramenta %d (%s): Usada por cita %s, que não é linha one-shot nem loop do inventário
```

Constante `FORMA_ARGUMENTO = re.compile(r"^`[^`]+`\s*:.*\w")` (a validação tem ao menos um caractere de palavra: um traço, mesmo entre crases, não vale; `-100 <= x` vale; item de `Argumentos com efeito externo`, depois de separar por `;`);
`nenhum` (qualquer caixa, com ou sem texto depois) vale sem itens. `Alternativa só leitura` e `Confirmação humana` com `n/a`, `N.A.` ou `nenhum` (com ou sem texto depois) contam como ausentes na irreversível, e com chaves de molde são falta também na reversível. Um campo só de separadores (`;`, `,`) é ausente; número repetido de linha ou de bloco `ferramenta` é falta. (Revisão do código, rodadas 1 a 3.) A condição da irreversível é exatamente `if reversivel == "não":`
e a do argumento `if not FORMA_ARGUMENTO.match(item):`, cada uma 1 vez no arquivo (as sabotagens trocam estes trechos).
O Tipo aceito passa a `one-shot`, `loop` ou `ferramenta`; a mensagem de Tipo inválido vira "(esperado one-shot, loop ou ferramenta)".

### Pattern 4: Frases canônicas por arquivo (substring exata; o teste de texto do AT-007 e do AT-009 as procura)

| # | Arquivo | Frases (todas) |
|---|---------|----------------|
| 1 | fragmento do inventário | `` `ferramenta` `` · `#### Ferramenta` · `o nome é o verbo do efeito` · `**Confirmação humana**` · `**Alternativa só leitura**` |
| 5 | `prompt-building-rules.md` | `o nome é o verbo do efeito` · `a validação em código` · `ferramenta só de leitura` · `não substitui a validação` |
| 6 | `sdd-integration.md` | `Tipo=ferramenta` · `#### Ferramenta` · `a descrição da ferramenta` |
| 8 | `sdd-design/SKILL.md` | `ferramenta` · `#### Ferramenta` · `Confirmação humana` |
| 9 | `sdd-design/web/references/llm-prompts.md` | `tool` · `Read-only alternative` · `Human confirmation` |
| 11 | `sdd-build/SKILL.md` | `Tipo=ferramenta` · `argumento recusado` · `a chamada da IA sem a confirmação humana não executa` |
| 12 | `sdd-build/web/references/llm-prompt-gate.md` | `tool` · `argumento recusado` · `a chamada da IA sem a confirmação humana não executa` (o arquivo é em português, como o do item 9) |
| 14 | `CATALOGO_SEGURANCA.md` | `Tipo=ferramenta` (na ficha S20) |
| 15 | `loop-spec-rules.md` | `Tipo=ferramenta` |
| 16 | `docs/llm-in-code.md` | `Illustrative example` · `close_month` · `view_balance` · `Human confirmation` |
| 17 | `docs/pt-BR/llm-in-code.md` | `Exemplo ilustrativo` · `fechar_mes` · `ver_balancete` · `Confirmação humana` |

A frase da linha 11 aparece 1 vez no arquivo (a sabotagem do AT-009 a troca). O exemplo ilustrativo dos docs: `fechar_mes`
(irreversível, alternativa `ver_balancete`, confirmação do responsável pelo fechamento) usada por 1 prompt `one-shot`, e o argumento
`telefone`: só dígitos, 10 ou 11, com DDD (descrito em palavras, sem número).

---

## Data Flow

```text
1. Design preenche a linha `ferramenta` e o bloco `#### Ferramenta N:`
   │
   ▼
2. design-lint.py confere o contrato (exit 1 com a falta nomeada)
   │
   ▼
3. Build: o prompt-builder escreve a descrição da ferramenta (<tools>) a partir do bloco; o código ganha a validação de cada argumento
   │
   ▼
4. Testes: um por argumento recusado; um por ferramenta irreversível "chamada da IA sem confirmação não executa"
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| nenhum | só arquivos do repositório | — |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit | contrato de ferramenta no lint (AT-001 a AT-006) | `tests/test_design_lint.py` (classe `Ferramentas`) | `python3 -B -m unittest` | cada AT com 1 caso verde e 1 vermelho nomeando a falta |
| Regressão | DESIGNs de `sdd/features/` com a seção de prompts mantêm o exit | `tests/test_design_lint.py` | idem | todos |
| Texto | frases do contrato nas 12 superfícies, com mutante (AT-007, AT-009) | `tests/test_f23a1_ferramenta.py` | idem | 1 frase por arquivo |
| Suíte | tudo, incluindo gerador do starter e teto de 500 linhas (AT-008) | `tests/` | Verify Gate | exit 0 |

**Sabotagens** (uma por AT de superfície de risco; a Build troca o trecho numa cópia descartável e espera o teste vermelho):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-003` | `sdd/bin/design-lint.py` | `if reversivel == "não":` | `if False:` | irreversível sem alternativa ou sem confirmação passa |
| `AT-004` | `sdd/bin/design-lint.py` | `if not FORMA_ARGUMENTO.match(item):` | `if False:` | argumento sem validação passa |
| `AT-009` | `.agents/skills/sdd-build/SKILL.md` | `a chamada da IA sem a confirmação humana não executa` | `a chamada da IA executa` | o teste de texto da regra falha |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Contrato incompleto | exit 1, uma linha por falta, com o nome da ferramenta e o campo | No |
| Linha `ferramenta` sem bloco ou bloco sem linha | exit 1 com as contagens | No |
| DESIGN sem linha `ferramenta` | caminho antigo, sem mudança | No |

---

## Configuration

Nenhuma chave nova.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — a fatia não toca segredo; os exemplos descrevem a forma em palavras (LM-054).
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — sem agente nem integração; a regra que o texto ensina (aceite humano da irreversível) é o G17.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum (segurança N.A.); a G17 da governança vira o campo `Confirmação humana`.

---

## Desempenho

N.A. — sem banco.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-06 | design-agent | 5 decisões, 19 arquivos |
| 1.2 | 2026-12-06 | build-agent | Pattern 4, linha 12: frases em português (o arquivo é em português) |
| 1.1 | 2026-12-06 | design-agent | Patterns 3 e 4 (mensagens do lint e frases canônicas) para a Build em tarefas independentes |

---

## Advisor Ledger

Rodada D1 (2026-12-06, `EXTERNAL_REVIEW_20261206-153058`, `--paths` DEFINE + DESIGN): codex revisa (assinatura), um modelo da OpenRouter audita (US$ 0,0008). O auditor concordou com o único achado, que é de escopo. A linha `rodada=D1` está em `sdd/reviews/LEDGER_REVISAO_F23A1_CONTRATO_FERRAMENTA.md`.

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1 | o diff tem só DEFINE e DESIGN; falta o lint, as skills e os testes | HIGH | REBATIDA_ESCOPO | a revisão era do DESIGN: a implementação é a fase Build (File Manifest, linhas 1 a 19), revisada nas rodadas de código |
