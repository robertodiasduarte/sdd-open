# BUILD REPORT: SDD_DESIGN_CONFERIDO_s2, fatia 2 da F88 (DESIGN conferido)

> A fatia tem três partes.
> - **Classe do achado no ledger da revisão (D4).** A classe entra como 8ª e última coluna de
>   `sdd/reviews/LEDGER_REVISAO_<F>.md`, com os 7 nomes do revisor do DESIGN ou `—`. O lint aceita o cabeçalho antigo
>   (7 colunas) e o novo, um por trecho do arquivo. O `loop` continua lendo as 4 primeiras células, e o `eval-revisores.sh`
>   ganha a contagem por classe das rodadas `D<n>`.
> - **Seções condicionais no template do DESIGN.** Agent Assignment, Configuration e Observability são preenchidas quando
>   há consumidor, ou ficam com `N.A. — <motivo>`, sem serem removidas. A `sdd-design` passa a mandar citar o padrão que já
>   existe (`patterns/<x>.md §Esqueleto` ou `arquivo:linha`) em vez de colar.
> - **As 4 pendências da s1.** O META da revisão do DESIGN guarda o hash do DESIGN que o revisor viu, e o `loop` não
>   conclui quando ele mudou sem achado aplicado. O `seguir design` mostra as linhas 🛑 do lint. As 2 cópias antigas da
>   regex de cerca deram lugar à `sem_cerca`. O texto do template sobre o `seguir design` foi atualizado.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO_s2 |
| **Date** | 2026-12-22 |
| **Author** | build-agent (fluxo encadeado) |
| **DEFINE** | [DEFINE_SDD_DESIGN_CONFERIDO_s2.md](../features/DEFINE_SDD_DESIGN_CONFERIDO_s2.md) (1.0) |
| **DESIGN** | [DESIGN_SDD_DESIGN_CONFERIDO_s2.md](../features/DESIGN_SDD_DESIGN_CONFERIDO_s2.md) (1.4) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 19/19 (File Manifest) |
| **Files Created** | 9 novos (o teste, a fixture do DESIGN e os 7 arquivos de `sdd/fixtures/f88s2/`), 26 alterados no manifest e 9 fora dele (ver Deviations) |
| **Lines of Code** | `adversarial-review.sh` 1409 (+83 −12); `ledger-revisao-lint.sh` 356 (+36 −13); `sdd-fluxo.sh` 1180 (+31 −5); `eval-revisores.sh` 773 (+27 −3); `custo-feature.sh` 1637 (+13 −5); `test_f88_s2_classe_condicionais.py` 615 (novo) |
| **Build Time** | 1 dia (2026-12-22) |
| **Tests Passing** | 25 testes da s2; módulos vizinhos: ver Verification Results |
| **Agents Used** | (direct): o build-agent na sessão da frente |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | o teste e as 8 fixtures novas listados |
| versão das 2 skills | LM-061 | ✔ tratado | `sdd-design` 2.18.0 e `sdd-build` 2.23.0 no frontmatter, na linha de identificação, na abertura e no `web/MODO_WEB.md`; 7 testes que fixavam a versão atualizados |
| `web/MODO_WEB.md` | LM-053 | ✔ tratado | a variante web ganhou as mesmas regras; o SKILL.md que o starter gera dela ficou com 500 linhas, no limite |
| `SKILL.md` gerado ≤ 500 linhas | LM-038 | ✔ tratado | 511 na 1ª rodada; as regras novas foram reescritas em menos linhas, sem tirar nenhuma (Issues 2) |
| heredoc no Windows | — | ✔ tratado | `adversarial-review.sh` com 70060 bytes no corpo, fora da faixa de 65000 a 66000; `RaioDoHeredocNoWindows` verde |
| caminho no Windows | LM-064 | ✔ tratado | o `seguir` passa o DESIGN ao lint com `/`; a chave do hash é o caminho relativo à raiz com `/` (`chave_design`, a mesma fórmula nos 2 scripts) |
| CRLF | LM-048 | ✔ tratado | o hash troca `\r\n` por `\n`; o teste do AT-008 roda com os dois |
| script com Python embutido | LM-051 | N.A. | nenhum script novo |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Skills / starter
sup: `MODO_WEB.md` `sdd/patterns/` `gerar-starter` `500 linhas`
regra: Texto novo no `web/MODO_WEB.md` de uma skill que o starter gera passa por duas travas do gerador: não pode citar pasta que só o init cria (`sdd/patterns/`, `sdd/bin/`, `sdd/templates/`) e o SKILL.md gerado tem de caber em 500 linhas (a `sdd-design` está em 500). **Do instead:** antes de escrever no modo web, rodar `test_f17c_gerador` e `test_f17c_textos`, e escrever a regra nova na mesma linha de um item que já existe.
evidencia: sdd/reports/BUILD_REPORT_SDD_DESIGN_CONFERIDO_s2.md (Issues Encountered, item 2)
ficha: —
mordeu_antes: sdd/reports/BUILD_REPORT_SDD_DESIGN_CONFERIDO_s1.md (Issues Encountered, item 7)
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1–3 | lint, `eval-revisores.sh` e `custo-feature.sh` lendo 7 ou 8 células | (direct) | ✅ Complete | - | 700d8ffc |
| 4–5 | hash do DESIGN no META e a regra do `loop`; linhas 🛑 no `seguir`; `sem_cerca` | (direct) | ✅ Complete | - | 700d8ffc |
| 6–7 | molde do ledger e contrato `ledger_revisao` | (direct) | ✅ Complete | - | 700d8ffc |
| 8–9 | os 2 templates do DESIGN | (direct) | ✅ Complete | - | 700d8ffc |
| 10–12 | skills `sdd-design` e `sdd-build` e a variante web | (direct) | ✅ Complete | - | 700d8ffc e dab3e4b7 |
| 13–14 | `docs/adversarial-review.md` e a versão pt-BR | (direct) | ✅ Complete | - | 700d8ffc |
| 15–18 | testes e fixtures | (direct) | ✅ Complete | - | 700d8ffc e dab3e4b7 |
| 19 | `MANIFEST.txt` | (direct) | ✅ Complete | - | 700d8ffc |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 19 itens; o código fica em 5 scripts de `sdd/bin/`, o resto é texto de skill, molde e teste |
| Recomendação | default: um agente na sessão da frente; o risco está no contrato entre os leitores do ledger, que pede uma visão só |
| Decisão do usuário | o pedido da frente liga o pipeline automático (`flow.autonomous: true` local) |
| Refatorar | ligado (padrão) |

---

## Drift detectado

nenhum

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f88_s2_classe_condicionais.py` | 615 | (direct) | ✅ | AT-001 a AT-010, 25 testes |
| `sdd/fixtures/design/DESIGN_CONDICIONAIS_NA.md` | 148 | (direct) | ✅ | DESIGN válido com as 3 seções em `N.A. — <motivo>` (AT-006) |
| `sdd/fixtures/f88s2/` | 7 arquivos | (direct) | ✅ | ledgers de 8 colunas, misto, com contagem errada, classe inválida e classe no código; 2 DESIGNs com cerca falsa |
| `sdd/bin/adversarial-review.sh` | 1409 | (direct) | ✅ | alterado: `design_sha256` no META, tirado do patch congelado (`pos_imagem`) |
| `sdd/bin/ledger-revisao-lint.sh` | 356 | (direct) | ✅ | alterado: 2 cabeçalhos, `CLASSES` no bloco compartilhado com o eval |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Testes | Falhas | Causa |
|---|---|---|---|
| 1 (sessão, módulos vizinhos do ledger, do loop, do drive e das skills) | 597 | 14 | versões de skill fixadas em 7 testes; o modo web da `sdd-design` citava `sdd/patterns/` e quebrava o gerador do starter (Issues 1) |
| 2 (sessão, os 14 módulos afetados) | 240 | 1 | o SKILL.md gerado da `sdd-design` com 511 linhas (Issues 2) |
| 3 (sessão, `test_f17c_gerador`, `test_f17c_textos` e o da s2) | 48 | 0 | commit `dab3e4b7` |
| 7 (sessão, Verify Gate `--strict` sobre `7cdcbf64`, com a main da v2.69.0 e os 2 consertos da release) | 4903 | 1 (12 pulados) | só o `test_python_resolver.Limpeza` (guarda do `rm` da sessão) |
| 4 (sessão, Verify Gate completo, `0ceb8483`) | 4817 | 2 (11 pulados) | `test_ledger_revisao_lint`: a mensagem da linha curta perdeu o texto "falta a célula `dano`" (Issues 8); `test_python_resolver.Limpeza`: a guarda do `rm` da sessão do Claude, que passa no Terminal |
| 5 (sessão, os 3 módulos do lint e da F88) | 96 | 0 | a mensagem voltou a trazer o texto antigo |
| 6 (Terminal do Roberto, `4a2eebf2`, o código final) | suíte inteira | 0 | exit 0: `evidence/SDD_DESIGN_CONFERIDO_s2/GATE-terminal.txt` |
| 8 (Terminal do Roberto, `14943e28`: o código final com a main da v2.69.1) | 4905 | 0 (12 pulados) | exit 0: `evidence/SDD_DESIGN_CONFERIDO_s2/GATE-terminal.txt` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** a rodada 4 na sessão deu 2 falhas, uma consertada e outra do ambiente; a rodada 6, no Terminal do Roberto (2026-12-23, sobre `4a2eebf2`, o código final), deu exit 0; a rodada 8, no Terminal do Roberto (2026-12-23, sobre `14943e28`, o código final com a main da v2.69.1), deu 4905 testes, 0 falhas, exit 0 · trechos em `evidence/SDD_DESIGN_CONFERIDO_s2/GATE-terminal.txt`. Depois dela a main ganhou a v2.70.0 da F87 (merge `79c1d82b`, sem arquivo de código em comum; só o `MANIFEST.txt`, juntado pelo git) e a árvore juntada rodou as conferências rápidas e os módulos vizinhos na sessão; a suíte inteira dela roda na CI da release antes de publicar.

**Status:** ✅ Pass

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review (passo 5c) · 2026-12-22 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** rodada 1 REPROVADO (2 médios, 1 grave do auditor), os 3 rebatidos com evidência; rodada 2, na release, sobre o código com a main: 1 médio, aplicado; rodada 3, sobre o código final (`7cdcbf64`): o revisor não achou defeito, o auditor trouxe 1 grave, rebatido; o loop deu PRONTO nas três
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s2.md` (ledger-revisao-lint verde); a coluna `classe` das linhas do código é `—`
**Proveniência:** revisor openrouter:openai/gpt-6.1-sol (a conta do Codex está sem crédito; é o mesmo modelo), auditor
openrouter:deepseek/deepseek-v4-flash; diversidade de modelo; 2º revisor dispensado pela regra. Custo: US$ 0,52 nas 3 rodadas (mais US$ 0,17 de uma rodada 3 em que o auditor falhou). A 1ª tentativa da rodada 3 deu 402 na OpenRouter: a reserva do custo máximo passava do saldo; o Roberto pôs crédito.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1·R1 | `sdd/config.yaml` versionado com `flow.autonomous: true` | MED | REBATIDA_EVIDENCIA | `git ls-files sdd/config.yaml` vazio: é o arquivo local da pasta; entrou só no diff congelado, que leva arquivo não rastreado |
| 1·R2 | DESIGN renomeado não é achado no patch | MED | REBATIDA_EVIDENCIA | o diff é congelado com `--no-renames` (`adversarial-review.sh:424` e `:431`): a renomeação vira exclusão e criação, cada uma com `a/<chave> b/<chave>` |
| 1·N1 | `raiz_de` não definida no `loop` | HIGH | REBATIDA_EVIDENCIA | definida em `sdd-fluxo.sh:170`, no mesmo bloco Python (148 a 1073); os 7 testes `test_at008_*` passam por essa linha |
| 3·N1 | DESIGN novo não seria achado no patch (`a/dev/null`) | HIGH | REBATIDA_EVIDENCIA | o git escreve `diff --git a/<caminho> b/<caminho>` também para arquivo novo; o caso "novo sem fim de linha" do teste do AT-008 cria um DESIGN novo e passa |
| 2·R1 | `pos_imagem` cortava linha no `\r` sozinho (`bytes.splitlines`), e o git corta só no `\n`: hash errado no META e `loop` sem concluir | MED | APLICADA | `linhas_lf`; `evidence/SDD_DESIGN_CONFERIDO_s2/REVISAO-r2-R1.antes.log` vermelho, `REVISAO-r2-R1.log` verde; o auditor discordou sem razão (dano `sim`) |

A revisão do DESIGN teve 4 rodadas (D1 a D4; a D4 com o OK do Roberto para passar do teto de 3), 8 achados aplicados no
DESIGN e a conclusão `concluída: rodada=D4` com o hash da v1.4. É o primeiro uso real da coluna `classe`: 3
`contradiz-contexto`, 3 `outro` e 1 `—` (o N1 do auditor, que não traz classe).

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S20 agente com poder demais e sem teto | recusado | a fatia não dá ferramenta, credencial nem poder novo a agente; só lê e grava texto do ledger e do META, e o `loop` fica mais restritivo (recusa concluir com o DESIGN mudado); o teto de rodadas segue como está |

---

## Decidi sozinho (recibos do fluxo encadeado)

| Decisão | Como desfazer |
|---|---|
| A sabotagem do AT-002 troca `if classe not in CLASSES + (SEM_CLASSE,):`, e não o `("—",)` literal da tabela do DESIGN: o `—` ficou numa constante do bloco compartilhado com o eval | voltar o literal nas 2 cópias do bloco |
| No modo web da `sdd-design`, "quando o projeto tem `sdd/patterns/`" virou "quando o projeto tem uma pasta de padrões": o gerador do starter recusa citar pasta que só o init cria | voltar a frase e pôr a linha em `scripts/starter/lint-aceitos.tsv` |
| As regras novas do modo web foram escritas dentro das linhas existentes (Configuration e Observability no próprio rótulo da lista; os 2 itens do checklist num só) para o SKILL.md gerado caber em 500 linhas | reescrever em parágrafos e tirar texto de outro passo |
| O AT-003 da tabela de sabotagens (a `sem_cerca` no `ledger()`) é conferido pelo teste do AT-010, como o DESIGN já diz na própria linha | — |
| O teste do AT-005 copia o META completo de `sdd/fixtures/custo/reviews/` em vez de montar um à mão | trocar pela montagem à mão |
| Os 3 achados da rodada 1 do código foram rebatidos sem 2ª rodada: o `loop` deu PRONTO, e nenhum pedia mudança de código | rodar a rodada 2 |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | 14 falhas nos módulos vizinhos: 7 testes fixavam as versões antigas das 2 skills, e o modo web da `sdd-design` citava `sdd/patterns/`, que o lint do gerador do starter recusa (quebrava `test_f17c_textos` e `test_f30_textos_s2`) | versões atualizadas nos testes e no texto das skills; a frase do modo web trocada (commit `dab3e4b7`) | pequeno |
| 2 | O SKILL.md gerado da `sdd-design` saiu com 511 linhas (limite 500, `test_f17c_gerador`) | as regras novas reescritas em menos linhas, sem tirar nenhuma; 500 linhas agora, no limite | pequeno |
| 3 | A conta do Codex ficou sem crédito na D3 do DESIGN (exit 67) | o revisor passou a ser o mesmo modelo pela OpenRouter (`--reviewer openrouter:openai/gpt-6.1-sol`); a tentativa que falhou não gastou | pequeno |
| 4 | Na D3 do DESIGN, a revisão chegou ao teto de 3 rodadas com 3 achados aplicados ainda não conferidos | pergunta `[D4 · limite de tentativas]`; o Roberto escolheu mais 1 rodada, e a D4 trouxe 1 médio, aplicado | médio |
| 5 | No `adversarial-review.sh`, a variável global `chave` escondia a função `chave()` (TypeError na diversidade) | renomeada para `chave_d`/`caminho_d` | pequeno |
| 6 | O exemplo do molde do ledger usava ` · ` dentro da evidência e dava 9 células | `;` no lugar | pequeno |
| 8 | O Verify Gate pegou um consumidor do texto do lint: o `test_ledger_revisao_lint` procura "falta a célula `dano`" na mensagem da linha curta, e a s2 tinha reescrito a frase para falar dos 2 cabeçalhos | a frase voltou a começar pelo texto antigo, com o resto da regra nova depois | pequeno |
| 9 | Raio de impacto da release (4 leitores independentes: o ledger, o META, o `loop`/`seguir` e os moldes com a mensagem do lint): nenhum consumidor quebra; um ponto da INV-002, a regra nova do `loop` lia a linha APLICADA sem as linhas em cerca, e os graves do mesmo `loop` leem o ledger inteiro | a APLICADA passou a ser lida como os graves; `evidence/SDD_DESIGN_CONFERIDO_s2/RAIO-cerca.antes.log` vermelho, `RAIO-cerca.log` verde. Ficam como aviso: o texto da ação `REVISAO_DESIGN` do drive não cita a coluna `classe` (o lint acusa a linha de 7 células sob o cabeçalho de 8); o BLOQUEADO da revisão do DESIGN por DESIGN mudado não tem roteiro próprio na skill do drive (saída: `--teto` maior, LM-083) | pequeno |
| 7 | Os `[x]` do progresso foram marcados em lote, depois da suíte | registrado aqui | nenhum |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| `tests/test_f18_f20_textos.py`, `test_f27_textos.py`, `test_correcoes_w0.py`, `test_f15_slots_textos.py` e `test_contrato_build_release.py` mudaram sem estar no manifest | fixam a versão das skills, que o manifest manda subir | uma linha em cada |
| `.agents/skills/sdd-build/web/MODO_WEB.md` mudou sem estar no manifest | a linha de identificação traz a versão da skill | uma linha |
| A sabotagem do AT-002 usa `(SEM_CLASSE,)` | ver "Decidi sozinho" | nenhum |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (o projeto não tem `layers:` no `sdd/config.yaml`; tudo é `sdd/bin/`, skills, moldes e testes)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

O "Antes" de cada AT é o mesmo comando rodado numa árvore no commit 6aeeb01f (o DESIGN pronto, sem o código do Build),
com o teste e as fixtures novos copiados. O AT-003 (`shall continue to`) saiu verde; os outros 9 saíram vermelhos por
falta do comportamento novo. As 4 sabotagens da tabela do DESIGN foram pegas:
`evidence/SDD_DESIGN_CONFERIDO_s2/AT-002.sabotagem.log`, `AT-003.sabotagem.log`, `AT-005.sabotagem.log` e
`AT-008.sabotagem.log`.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o ledger da revisão tem o cabeçalho com `classe` como 8ª coluna, `ledger-revisao-lint.sh` **shall** sair 0 com as linhas de 8 células cuja classe é um dos 7 nomes do revisor do DESIGN (rodada `D<n>`) ou `—`; e **shall continue to** dar o exit de hoje a todo ledger de 7 colunas deste repositório (`sdd/reviews/` e `sdd/archive/`) e sair 0 num ledger que traz o cabeçalho antigo numa rodada e o novo na seguinte | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-001.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-001.log` |
| AT-002 | **If** uma linha do ledger tem número de células diferente do cabeçalho que vale para ela, classe fora dos 7 nomes e de `—`, ou classe diferente de `—` numa rodada numérica, **then** `ledger-revisao-lint.sh` **shall** sair 2 com `arquivo:linha` e o motivo; e a lista dos 7 nomes no lint e no `eval-revisores.sh` **shall** ser a mesma do `reviewer-design.md` (um teste compara) | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-002.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-002.log` |
| AT-003 | The system **shall continue to** dar, num ledger de 7 colunas e no mesmo ledger com a coluna `classe` acrescentada no fim de cada linha e do cabeçalho, a mesma saída e o mesmo exit no `sdd-fluxo.sh loop --ledger` (rodada numérica e `D<n>`, com e sem `--design`), no `seguir design`, no `revisao-design` da release e na leitura da linha `concluída:` | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-003.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-003.log` |
| AT-004 | **When** o `eval-revisores.sh` lê ledgers com a coluna `classe`, the system **shall** mostrar, por frente, quantos achados das rodadas `D<n>` caíram em cada classe, com `sem classe` para `—` e para as linhas de 7 células; e **shall continue to** dar os demais números do relatório iguais aos do mesmo ledger em 7 colunas | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-004.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-004.log` |
| AT-005 | The `custo-feature.sh` **shall continue to** contar as mesmas pastas de revisão, rodadas e achados com dano num ledger de 7 colunas e no mesmo ledger com a coluna `classe` (nenhuma linha de 8 células é pulada); e, **if** uma linha de dados da tabela do ledger não tem 7 nem 8 células, **then** **shall** listá-la como fora da conta, com `arquivo:linha`, e dar o custo da revisão da frente como `n/d`, como já faz com o ledger ilegível (G12 da governança) | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-005.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-005.log` |
| AT-006 | The system **shall** trazer, em `sdd/templates/DESIGN_TEMPLATE.md` e em `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md`, as seções Agent Assignment, Configuration e Observability com a regra de preencher quando há consumidor ou escrever `N.A. — <motivo>`, sem remover nenhuma, com Components e Integration Points como hoje; a nota de `## Advisor Ledger` com a conclusão no ledger da revisão (hash do DESIGN) e a nota das Landmines com o passo 4.5 da `sdd-design`; a `sdd-design` (passo 5 e `web/MODO_WEB.md`) **shall** mandar citar o padrão existente (`patterns/<x>.md §Esqueleto` ou `arquivo:linha`) em vez de colar; e um DESIGN de fixture com as 3 seções em `N.A. — <motivo>` **shall** passar no `design-lint.py`, com o `sdd-drive.sh` semeando o número do `**Total Files:**` | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-006.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-006.log` |
| AT-007 | The system **shall** fazer o molde `LEDGER_REVISAO_TEMPLATE.md`, o contrato `ledger_revisao` de `sdd/WORKFLOW_CONTRACTS.yaml` e as instruções de gravar o ledger na `sdd-build` (passo 5c e entrada) e na `sdd-design` (passo da revisão) trazerem a coluna `classe` no fim, com a regra de onde copiá-la; e o exemplo do molde **shall** passar no `ledger-revisao-lint.sh` | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-007.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-007.log` |
| AT-008 | **If** o `loop --rodada D<n> --design <DESIGN>` sairia `PRONTO`, o META da pasta da revisão tem o hash do DESIGN revisado, esse hash difere do DESIGN atual e a rodada não tem linha `APLICADA` no ledger, **then** o `loop` **shall** não gravar a linha `concluída:` e sair `CONTINUAR` (10), ou `BLOQUEADO` (20) no teto, com o motivo em palavras; **where** o META não tem o hash (revisão antiga) ou a rodada tem achado aplicado, **shall continue to** concluir como hoje; e **when** o `adversarial-review.sh` roda uma revisão do DESIGN, o META **shall** trazer o hash do DESIGN dos `--paths` (igual com LF e CRLF), e a revisão do código **shall** não trazê-lo | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-008.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-008.log` |
| AT-009 | **If** o `design-lint.py` reprova o DESIGN dentro de `seguir design <DEFINE> build`, **then** o `seguir` **shall** sair 1 mostrando as linhas 🛑 que o lint imprimiu (não só o exit), com caminhos de barra normal também no Windows | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-009.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-009.log` |
| AT-010 | **If** o DESIGN traz um `## File Manifest` ou um `## Advisor Ledger` falso dentro de bloco cercado (cerca de 4 ou mais crases com uma linha de 3 crases dentro, cerca com rótulo, ou cerca de tis), **then** o `review-design` e o `seguir design` **shall** ignorá-lo como a `sem_cerca` ignora, e **shall continue to** ler o manifest e o Advisor Ledger de fora da cerca como hoje | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-010.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s2/AT-010.log` |

**Sem prova:** os testes mostram que a coluna é gravada, lida e contada, mas não que a contagem por classe mude o que
o Design deixa passar; isso pede várias frentes com a coluna. O eval do Prompt 1 e a cronometragem manual seguem com o
mantenedor.

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida (nenhum "por raciocínio")
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` da F88 s2: a classe do achado no ledger da revisão, as seções condicionais do DESIGN e o
hash do DESIGN no META.
