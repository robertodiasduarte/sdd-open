# DESIGN: SDD_DESIGN_CONFERIDO_s2 — fatia 2, classe no ledger e seções condicionais

> A classe do achado vira a 8ª coluna do ledger da revisão, com o cabeçalho dizendo quantas células cada linha tem; o
> lint confere, o `eval-revisores.sh` conta e os outros leitores aceitam 7 ou 8 células sem mudar o que já leem. O
> META da revisão do DESIGN ganha o hash do DESIGN lido, e o `loop` recusa concluir a rodada sem achado aplicado quando
> o DESIGN mudou depois. O template do DESIGN ganha 3 seções condicionais e os textos de hoje; o `seguir design` mostra
> o que o lint reprovou; as 2 leituras antigas de cerca passam à `sem_cerca`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO_s2 (frente F88, fatia 2) |
| **Date** | 2026-12-22 |
| **Author** | design-agent (Claude Opus 5.5) |
| **DEFINE** | [DEFINE_SDD_DESIGN_CONFERIDO_s2.md](./DEFINE_SDD_DESIGN_CONFERIDO_s2.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 revisor do DESIGN ──"classe: <nome>" na prosa──▶ agente grava o ledger (sdd-build 5c / sdd-design / entrada do build)
                                                      │
                     sdd/reviews/LEDGER_REVISAO_<F>.md │  | achado | sev | veredito | rodada | evidência | dano | revisão | classe |
                                                      ▼
   ┌──────────────────────────┬────────────────────────┬──────────────────────────┬───────────────────────────┐
   │ ledger-revisao-lint.sh   │ sdd-fluxo.sh           │ eval-revisores.sh        │ custo-feature.sh          │
   │ ESTRITO: células = as do │ loop/seguir/revisao-   │ TOLERANTE: 7 ou 8;       │ TOLERANTE: 7 ou 8; outra  │
   │ cabeçalho que vale; a    │ design: lê c[0..3] por │ conta por classe as      │ contagem = fora da conta  │
   │ classe na lista fechada  │ posição (não muda)     │ linhas rodada=D<n>       │ e custo da revisão n/d    │
   └──────────────────────────┴────────────────────────┴──────────────────────────┴───────────────────────────┘
        CLASSES: uma lista só, no bloco compartilhado "linhas-especiais" (lint = eval), comparada ao reviewer-design.md

 adversarial-review.sh (revisão do DESIGN) ──META: design_sha256=<caminho>=<hash do DESIGN tirado do patch congelado>
                                                      │
 sdd-fluxo.sh loop --rodada D<n> --design ────────────┴─▶ hash do META ≠ DESIGN atual e nenhuma APLICADA na rodada
                                                           ⇒ CONTINUAR (ou BLOQUEADO no teto), sem a linha concluída:

 DESIGN_TEMPLATE.md (os 2) ── Agent Assignment · Configuration · Observability: "preencha se há consumidor, senão N.A."
 sdd-fluxo.sh seguir design ── lint vermelho ⇒ motivo com as linhas 🛑 do lint
 sdd-fluxo.sh review_design() e ledger() ── sem_cerca() no lugar da regex antiga
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `ledger-revisao-lint.sh` | conferir o ledger com 7 ou 8 colunas, pelo cabeçalho que vale para cada linha, e a classe | bash 3.2 + Python 3.9 |
| `eval-revisores.sh` | aceitar 8 células e contar as linhas `D<n>` por classe, por frente | bash 3.2 + Python 3.9 |
| `custo-feature.sh` | aceitar 8 células; linha fora dos dois formatos vai para fora da conta com custo `n/d` | bash 3.2 + Python 3.9 |
| `sdd-fluxo.sh` | regra do hash no `loop`; linhas 🛑 no `seguir design`; `sem_cerca` nas 2 leituras antigas | bash 3.2 + Python 3.9 |
| `adversarial-review.sh` | `design_sha256` no META da revisão do DESIGN | bash 3.2 + Python 3.9 |
| Templates e skills | molde do ledger, contrato, 2 templates do DESIGN, `sdd-design`, `sdd-build`, docs | Markdown, YAML |

---

## Key Decisions

### Decision 1: O cabeçalho diz quantas células a linha tem

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** O lint exige 7 células (`ledger-revisao-lint.sh:272`, `:276`) e o cabeçalho do molde (`:91`). Os ledgers
antigos continuam válidos, e um ledger que já existe ganha rodadas novas depois do upgrade: o mesmo arquivo terá os dois
formatos.

**Choice:** O lint aceita dois cabeçalhos, o de 7 (`CABECALHO`) e o de 8 (`CABECALHO + ["classe"]`). Cada cabeçalho
encontrado passa a valer para as linhas seguintes, até o próximo; antes do primeiro cabeçalho vale 7 (o comportamento de
hoje). Linha com número de células diferente do cabeçalho que vale é violação, com `arquivo:linha` e o motivo.

**Rationale:** O cabeçalho já se repete por rodada nos ledgers (`sdd/reviews/LEDGER_REVISAO_F30_QUALIDADE_CODIGO.md`
tem 21), então a rodada nova traz o cabeçalho novo sem converter as antigas; e quem lê o arquivo vê as colunas na tabela.

**Alternatives Rejected:** 1. 8ª célula opcional em qualquer linha, sem olhar o cabeçalho — rejeitada porque uma linha
de 8 sob o cabeçalho de 7 esconde a coluna de quem lê o Markdown e o lint deixaria passar célula a mais por engano. 2.
Classe como marca dentro da `evidência` — rejeitada porque é texto livre e a contagem viraria busca em prosa. 3. Arquivo
separado para as classes — rejeitada porque cria um segundo registro do mesmo achado (o que a s1 acabou de eliminar).

**Consequences:** Ganha: compatibilidade total com os ledgers antigos. Aceita: o lint passa a guardar estado (o cabeçalho
que vale) enquanto percorre o arquivo.

### Decision 2: Leitores tolerantes, lint estrito

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** O `loop` lê `c[0..3]` (`sdd-fluxo.sh:372`, `:670`) e já aceita qualquer número de células a partir de 4; o
`eval-revisores.sh` descarta linha com ≠ 7 (`:408`) e o `custo-feature.sh` a pula em silêncio (`:547`).

**Choice:** O `sdd-fluxo.sh` não muda a leitura do ledger. O `eval-revisores.sh` e o `custo-feature.sh` aceitam 7 ou 8
células sem olhar o cabeçalho (`if len(c) not in (7, 8):`); quem confere o casamento com o cabeçalho é o lint. No
`custo-feature.sh`, a linha de dados com outra contagem (não é cabeçalho nem separador) entra em `FORA` com
`arquivo:linha` e marca o custo da revisão como `n/d` (`marca_nd`), como o ledger ilegível já faz (`:577`).

**Rationale:** Os leitores contam; o lint julga (a divisão que já existe: o `eval-revisores.sh` manda rodar o lint
antes). Repetir a regra do cabeçalho em 3 lugares abriria 3 jeitos de divergir.

**Alternatives Rejected:** 1. Os 3 leitores com a regra do cabeçalho — rejeitada pelo motivo acima. 2. O
`custo-feature.sh` continuar pulando a linha estranha — rejeitada pela governança (G12, 2ª camada, aplicado no AT-005):
custo que some em silêncio parece zero.

**Consequences:** Ganha: um ledger com erro de formato ainda é medido, e o erro aparece no "fora da conta". Aceita: uma
linha de 8 sob cabeçalho de 7 é contada pelo `eval` e pelo custo (o lint a acusa).

### Decision 3: Uma lista de classes, no bloco compartilhado

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** O lint e o `eval-revisores.sh` precisam dos 7 nomes; a fonte é `sdd/review/prompts/v2/reviewer-design.md`
(`<what_to_look_for>`). Os dois scripts já compartilham o bloco `# >>> linhas-especiais` … `# <<< linhas-especiais`, e
`tests/test_f23b3_revisao.py:409` exige que ele seja idêntico nos dois.

**Choice:** `CLASSES = ("premissa-sem-prova", "at-sem-cobertura", "verificacao-nao-roda", "decisao-sem-alternativa",
"sem-recuperacao", "contradiz-contexto", "outro")` entra no bloco compartilhado. O teste novo extrai os nomes entre crases
no início dos itens de `<what_to_look_for>` do `reviewer-design.md` e compara com `CLASSES`, na ordem.

**Rationale:** O teste do bloco já garante lint = eval; o teste novo amarra os dois ao prompt sem que o script leia o
prompt em tempo de execução.

**Alternatives Rejected:** 1. Os scripts lerem o `reviewer-design.md` na hora — rejeitada porque a pasta dos prompts é
versionada (`prompts/v2`) e configurável, e o lint tem de funcionar no projeto do aluno sem ela. 2. Uma cópia em cada
script, sem teste — rejeitada porque diverge na primeira classe nova.

**Consequences:** Ganha: uma classe nova no prompt reprova o teste até entrar no bloco. Aceita: mudar a lista exige
mexer em 3 arquivos (prompt e os 2 scripts), o que o teste aponta.

### Decision 4: Onde vale a classe

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** Só o revisor do DESIGN dá classe; o auditor (`sdd/review/prompts/v2/auditor.md`) não recebe o guia; o
revisor do código também não (decisões do Roberto e do agente no Define, 22/12).

**Choice:** Sob o cabeçalho de 8: linha `rodada=D<n>` aceita um dos 7 nomes ou `—`; linha de rodada numérica aceita só
`—`. Outro valor é violação. O `eval-revisores.sh` conta como `sem classe` o `—`, valor fora da lista e a linha de 7
células, em rodada `D<n>`.

**Rationale:** Sem chute: a classe vem só do revisor que a deu; o `sem classe` mostra quanto o revisor a omitiu e quanto
veio do auditor.

**Alternatives Rejected:** 1. Exigir classe em toda linha `D<n>` — rejeitada porque o achado `N<n>` do auditor não tem de
onde tirá-la. 2. Aceitar classe na rodada do código — rejeitada pelo Roberto (as classes são de DESIGN; a contagem
ficaria suja).

**Consequences:** Ganha: a contagem só tem classe dada pelo revisor. Aceita: rodadas com muitos achados do auditor
aparecem com `sem classe` alto.

### Decision 5: O hash do DESIGN lido vai no META e o loop o confere

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** O revisor lê o diff da árvore de trabalho contra o merge-base (`adversarial-review.sh:423`), congelado em
`congelar()` antes das chamadas; o META não diz que versão do DESIGN foi lida (`:1213`). O `loop --design` grava a
conclusão com o hash do DESIGN do momento da conclusão (`sdd-fluxo.sh:755`), de propósito: as correções da rodada já
entram (s1). Uma edição sem achado que a justifique também entra.

**Choice:** O `adversarial-review.sh`, na revisão do DESIGN (`GUIA_DESIGN`), tira o hash de **cada** `DESIGN_*.md` dos
`--paths` do **próprio patch congelado**, que é o que o revisor recebe (revisão D2, R2): `pos_imagem(patch, mb, caminho)`
monta o conteúdo do DESIGN depois do diff. Arquivo novo ⇒ as linhas `+` do bloco dele; arquivo modificado ⇒ os hunks
aplicados a `git show <mb>:<caminho>`, que não muda; arquivo sem mudança contra o merge-base ⇒ `git show <mb>:<caminho>`;
`\ No newline at end of file` tira o `\n` da linha anterior. Nenhuma leitura do disco entra no hash: uma edição durante
ou depois do congelamento não descasa o hash do que o revisor leu (sai a leitura antes e depois da v1.1). DESIGN apagado,
binário, ou com caminho que o git põe entre aspas no patch ou com espaço ⇒ para com 64 (`uso`), sem pasta de revisão,
com o motivo. O hash é o SHA-256 desse conteúdo com `\r\n` trocado por `\n` (a regra do `sha_design` do
`sdd-fluxo.sh:323`). O META ganha, depois de `guia_revisor`, `design_sha256 : <caminho>=<hash>` para cada DESIGN,
separados por espaço, na ordem dos `--paths`, com o caminho relativo à raiz do repositório e `/` (revisão D2, R1: dois
DESIGNs com o mesmo nome em pastas diferentes têm chaves diferentes). A chave sai de uma fórmula só, igual nos dois
scripts (revisão D3, N1): `chave_design(caminho, raiz) = os.path.relpath(os.path.realpath(caminho),
os.path.realpath(raiz)).replace(os.sep, "/")`, com `raiz` = `git rev-parse --show-toplevel`; no
`adversarial-review.sh` o `caminho` é cada item dos `--paths` resolvido a partir da raiz, e o bloco do patch é achado
por essa chave. A leitura separa chave e hash pelo **último** `=` (`rsplit("=", 1)`), porque o hash são 64 hex
(revisão D3, R1: um caminho com `=` continua legível). A revisão do código **não ganha o campo** (o DEFINE, Hash do
DESIGN no META; revisão D3, R2), nem com `-`. No `loop`, com `--design`
numa rodada `D<n>`: o META tem o campo (não vazio e não `-`) e ou não traz o caminho do DESIGN passado (relativo à raiz, com `/`), ou traz um hash ≠
o do DESIGN atual, e nenhuma linha `| … | APLICADA | rodada=D<n> |` da rodada está no ledger ⇒ `continuar_review = True` e o motivo
`o DESIGN mudou depois da revisão (design_sha256 do META ≠ o atual) e a rodada D<n> não tem achado APLICADA: rode a
rodada D<n+1>`. A regra entra antes do cálculo do estado (`sdd-fluxo.sh:730`), então o teto converte em `BLOQUEADO`
como hoje.

**Rationale:** Rodada com achado aplicado já explica a mudança (e o HIGH aplicado já pede rodada nova, `:704`); rodada
sem nada aplicado e DESIGN diferente é edição que nenhum revisor leu (decisão do Roberto: não conclui).

**Alternatives Rejected:** 1. Hash do blob do `HEAD` — rejeitada porque o diff é da árvore de trabalho. 2. Concluir com
⚠️ — rejeitada pelo Roberto. 3. Recusar toda diferença de hash — rejeitada porque toda rodada com correção aplicada
viraria rodada extra. 4. Uma leitura só, depois do congelamento — rejeitada na revisão D1 (R1): a edição entre o
congelamento e a leitura entraria no META sem ter sido lida. 5. `-` com mais de um DESIGN — rejeitada na revisão D1 (R2):
desligava a regra justamente numa revisão nova.

**Consequences:** Ganha: o carimbo de revisado vale para o que foi lido ou para correção registrada. Aceita: um erro de
digitação corrigido depois de rodada limpa custa mais uma rodada; META anterior a esta fatia não tem o campo e segue a
regra de hoje.

### Decision 6: O `seguir design` mostra as linhas 🛑 do lint

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** `sdd-fluxo.sh:904-907` captura a saída do `design-lint.py` e para com "saiu %d".

**Choice:** Com exit ≠ 0, o motivo do `para()` traz as linhas que começam por `🛑` (stdout e stderr), as 10 primeiras
separadas por `; `, e `e mais N` acima disso; sem nenhuma, `sem linha 🛑 na saída`. O caminho passado ao lint é o do
DESIGN com `\` trocado por `/`, para a mensagem sair com barra normal no Windows (lição da s1).

**Rationale:** O aluno corrige o que vê; o `sdd-drive` repassa o motivo na ação `DESIGN`.

**Alternatives Rejected:** 1. Repassar a saída inteira — rejeitada porque traz os ⚠️ e o `RESULTADO`, que não reprovam.
2. Mandar rodar o lint à parte — é o comportamento de hoje.

**Consequences:** Ganha: a falta aparece na primeira mensagem. Aceita: motivo longo com muitas faltas (cortado em 10).

### Decision 7: As 2 leituras antigas de cerca passam à `sem_cerca`

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** `review_design()` (`sdd-fluxo.sh:264`) e `ledger()` (`:802`) tiram o bloco cercado com
`^(```|~~~).*?^\1[^\n]*$`, que fecha a cerca de 4 crases na primeira linha de 3 e não trata comentário `<!-- -->`; a
`sem_cerca` (`:335`) já faz a leitura certa (revisão do código da s1, R2).

**Choice:** As duas funções chamam `sem_cerca(texto)` no lugar da regex.

**Rationale:** Uma leitura de cerca no arquivo (INV-002).

**Alternatives Rejected:** 1. Consertar a regex — rejeitada: seria a terceira leitura.

**Consequences:** Ganha: manifest e Advisor Ledger dentro de cerca ou comentário deixam de ser lidos. Aceita: um
`## Advisor Ledger` dentro de comentário `<!-- -->`, que hoje vale, deixa de valer (é exemplo, não registro).

### Decision 8: Seções condicionais e textos do template

| **Status** | Accepted | · | **Date** | 2026-12-22 |

**Context:** Agent Assignment, Configuration e Observability não têm passo que as preencha (plano, 2.4); a nota de
Landmines fala em "Step 4.5 do `/design`" e a do Advisor Ledger descreve o `seguir` de antes da s1.

**Choice:** Cada uma das 3 seções, nos 2 templates, ganha logo abaixo do título a nota
`> Condicional: preencha quando há quem leia esta seção (<consumidor>); sem consumidor, escreva \`N.A. — <motivo>\` e
mantenha a seção.`, com o consumidor de cada uma: Agent Assignment — a fase Build, quando o harness tem agentes
especialistas; Configuration — o código que lê chave, variável ou arquivo de configuração novo; Observability — quem
acompanha log, métrica ou alerta do que a feature faz. Components e Integration Points não mudam. A nota de Landmines
cita o passo 4.5 da `sdd-design` e o `sdd/bin/playbook-lint.sh --grep`. A seção `## Advisor Ledger` diz que a revisão do
DESIGN vai no ledger da revisão, com a classe, e que o `loop --design` grava a conclusão com o hash do DESIGN, que o
`seguir design` e a release leem; a tabela no DESIGN é para o modo web e a sessão nova sem pasta de revisão. A
`sdd-design` (passo 5) e o `web/MODO_WEB.md` (passos 8, 9 e 15 e o checklist) passam a mandar citar o padrão existente
(`patterns/<x>.md §Esqueleto` ou `arquivo:linha`) e só escrever o snippet sem padrão; e tratam as 3 seções como
condicionais.

**Rationale:** Seção sem consumidor vira preenchimento de formulário; `N.A. — <motivo>` registra que alguém pensou nela.

**Alternatives Rejected:** 1. Remover as 3 seções — rejeitada pelo plano (a Build consome Agent Assignment quando há
agentes). 2. O lint exigir as seções — fora de escopo (DEFINE).

**Consequences:** Ganha: DESIGN mais curto quando não há consumidor. Aceita: o `design-lint.py` não confere as 3 seções.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/bin/ledger-revisao-lint.sh` | Modify | Decisions 1, 3 e 4: os 2 cabeçalhos, a contagem pelo cabeçalho que vale, `CLASSES` no bloco compartilhado, a classe por rodada; USO | (general) | None |
| 2 | `sdd/bin/eval-revisores.sh` | Modify | Decisions 2, 3 e 4: 7 ou 8 células, o mesmo bloco compartilhado, a tabela "Classe dos achados do DESIGN por frente"; USO | (general) | 1 |
| 3 | `sdd/bin/custo-feature.sh` | Modify | Decision 2: 7 ou 8 células em `ledger_info`; linha fora dos dois formatos em `FORA` e custo da revisão `n/d` | (general) | None |
| 4 | `sdd/bin/adversarial-review.sh` | Modify | Decision 5: `design_sha256` no META da revisão do DESIGN | (general) | None |
| 5 | `sdd/bin/sdd-fluxo.sh` | Modify | Decisions 5, 6 e 7: regra do hash no `loop`; linhas 🛑 no `seguir design`; `sem_cerca` em `review_design()` e `ledger()`; USO | (general) | 4 |
| 6 | `sdd/templates/LEDGER_REVISAO_TEMPLATE.md` | Modify | cabeçalho de 8 colunas e a regra da classe no comentário (de onde copiar, `—`, os 7 nomes) | (general) | 1 |
| 7 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | `ledger_revisao`: coluna `classe`, `classes`, cabeçalho antigo válido; consumidores com a contagem por classe | (general) | 1, 2, 3 |
| 8 | `sdd/templates/DESIGN_TEMPLATE.md` | Modify | Decision 8: 3 seções condicionais, notas de Landmines e de Advisor Ledger | (general) | None |
| 9 | `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md` | Modify | Decision 8 na variante web | (general) | 8 |
| 10 | `.agents/skills/sdd-design/SKILL.md` | Modify | passo 5 (citar o padrão), passo da revisão (a classe no ledger), seções condicionais; versão 2.18.0 | (general) | 6, 8 |
| 11 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | passos 8, 9 e 15 e checklist: citar o padrão, seções condicionais | (general) | 9 |
| 12 | `.agents/skills/sdd-build/SKILL.md` | Modify | passo 5c e a entrada (revisão do DESIGN): a classe no ledger; versão 2.23.0 | (general) | 6 |
| 13 | `docs/adversarial-review.md` | Modify | o ledger com a coluna `classe` e a tabela por classe do `eval-revisores` | (general) | 2, 6 |
| 14 | `docs/pt-BR/adversarial-review.md` | Modify | o mesmo em português | (general) | 13 |
| 15 | `tests/test_f19_textos.py` | Modify | o molde passa a ter o cabeçalho de 8 colunas (o teste fixava o de 7) | (general) | 6 |
| 16 | `sdd/fixtures/f88s2/` | Create | ledgers de 7 e 8 colunas, misto, com classe inválida, com contagem errada; pastas de revisão com META com e sem `design_sha256`; DESIGNs com cerca falsa | (general) | None |
| 17 | `sdd/fixtures/design/DESIGN_CONDICIONAIS_NA.md` | Create | DESIGN completo com as 3 seções condicionais em `N.A. — <motivo>` (AT-006) | (general) | None |
| 18 | `tests/test_f88_s2_classe_condicionais.py` | Create | um `test_at0NN_*` por AT (AT-001 a AT-010) | (general) | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16, 17 |
| 19 | `MANIFEST.txt` | Modify | os arquivos novos das linhas 16, 17 e 18 | (general) | 16, 17, 18 |

**Total Files:** 19

---

## Landmines aplicáveis

> Varredura do passo 4.5 da `sdd-design` (`sdd/bin/playbook-lint.sh --grep`), em 2026-12-22, pelos termos ledger,
> cerca, heredoc, META, custo-feature, eval-revisores, template, relpath, Windows, sdd-fluxo, design-lint, posição e
> coluna; cada entrada aberta inteira.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| O teto do `loop` compara com o número da rodada, e a fatia 2 no mesmo ledger começa bloqueada | LM-083 | N.A. | o ledger desta fatia é `LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s2.md` (o `seguir` o acha pelo nome da feature com `_s2`): as rodadas `D<n>` começam em D1 |
| `subprocess` com `text=True` sem `encoding` embaralha a saída no Windows | LM-014 | ✔ tratado | o teste novo usa `tests/apoio.py`; a chamada nova do `sdd-fluxo.sh` ao lint já passa `encoding="utf-8"` (linha 905) |
| Saída do Python no pipe do Git Bash sai em cp1252 e com `\r\n` | LM-015 | ✔ tratado | os 5 scripts já reconfiguram a saída no início do heredoc; nada novo imprime fora dele |
| Fallback silencioso esconde o caminho errado no Windows | LM-017 | ✔ tratado | o caminho do DESIGN no `seguir` vai com `/` (Decision 6), e o AT-009 roda com o `relpath` do Windows imitado |
| Teste que pergunta a plataforma com `os.name` derruba o `test_windows.Pulos` | LM-042 | ✔ tratado | o teste novo importa `WINDOWS` de `tests/apoio.py`; o `test_windows.py` roda junto antes do gate |
| Gate que só confere fiação fica verde com `if (true)` | LM-001 | ✔ tratado | os ATs de código rodam os scripts sobre fixtures dos dois lados; as sabotagens abaixo provam os testes |
| Asserção sem baseline vermelho não prova nada | LM-002 | ✔ tratado | cada `test_at0NN` roda vermelho na árvore de antes (registrado no BUILD_REPORT) |
| Review de "não commitado" revisa o vazio | LM-003 | ✔ tratado | DEFINE e DESIGN commitados antes do `adversarial-review.sh` |
| Heredoc `<<'PY'` de ~65537 a ~65660 bytes trava o bash do Git for Windows | `RaioDoHeredocNoWindows` (s1) | ✔ tratado | só o `adversarial-review.sh` (66316) está perto: a fatia acrescenta texto e código a ele, então o corpo sobe e se afasta da faixa; o Build mede os 5 corpos depois de cada mudança |

---

## Contrato de aceite

N.A. (1 camada) — a fatia é só do método (bash, Python e Markdown); o passo 1.5 da `sdd-build` decide.

---

## Agent Assignment Rationale

> Condicional: preencha quando há quem leia esta seção (a fase Build, quando o harness tem agentes especialistas);
> sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

N.A. — o harness deste repositório não tem agentes especialistas para bash ou Markdown do método; todo arquivo fica com
`(general)`.

---

## Code Patterns

**Pattern:** a leitura de cerca é a `sem_cerca` de `sdd/bin/sdd-fluxo.sh:335` — adaptações: nenhuma. O hash do DESIGN é
o `sha_design` de `sdd/bin/sdd-fluxo.sh:323` — adaptação no `adversarial-review.sh`: recebe o caminho relativo à raiz e
devolve `-` em vez de `None`. O motivo de fora da conta do custo segue `sdd/bin/custo-feature.sh:577` (`FORA.append` +
`marca_nd`).

### Pattern 1: lint pelo cabeçalho que vale (`ledger-revisao-lint.sh`)

```python
CABECALHO_8 = CABECALHO + ["classe"]
# … no laço das linhas de tabela de cada arquivo; n_cel começa em 7 a cada arquivo
        if nomes in (CABECALHO, CABECALHO_8):
            cabecalho_ruim, n_cel = False, len(nomes)
            continue
        # … (dados += 1, cabecalho_ruim) como hoje
        if len(c) != n_cel:
            acusa("a linha tem %d célula(s) e o cabeçalho que vale para ela tem %d: … " % (len(c), n_cel))
            continue
        achado, sev, veredito, rodada, evidencia, dano, pasta = c[:7]
        if n_cel == 8:
            classe = c[7]
            if classe not in CLASSES + ("—",):
                acusa("classe `%s` fora de %s ou —" % (classe, ", ".join(CLASSES)))
            elif classe != "—" and not rodada.startswith("rodada=D"):
                acusa("classe `%s` numa rodada do código: a classe vale só nas rodadas do DESIGN (rodada=D<n>); "
                      "use —" % classe)
```

A mensagem do cabeçalho fora do molde passa a citar os 2 cabeçalhos válidos.

### Pattern 2: a regra do hash no `loop` (`sdd-fluxo.sh`, antes de `if continuar_review or continuar_aval:`)

```python
    # F88 s2: o DESIGN mudou depois que o revisor o leu e a rodada não aplicou nada: a mudança não foi revisada
    if design_arg and rodada.startswith("D"):
        campo = meta.get("design_sha256", "")   # "<caminho>=<hash> …" (revisões D1 a D3); ausente na revisão do código
        hashes = dict(x.rsplit("=", 1) for x in campo.split() if "=" in x)   # último "=": o caminho pode ter "="
        d_abs = os.path.realpath(design_arg)
        chave = chave_design(d_abs, raiz_de(os.path.dirname(d_abs)))   # a mesma fórmula do adversarial-review.sh
        meta_sha = hashes.get(chave, "ausente") if campo not in ("", "-") else "-"
        aplicada_na_rodada = any(
            len(c) >= 4 and c[3] == "rodada=" + rodada and c[2] == "APLICADA"
            for c in ([x.strip() for x in re.split(r"(?<!\\)\|", ln)][1:]
                      for ln in sem_cerca(led_txt).split("\n") if re.match(r"^\s*\|", ln)))
        if meta_sha not in ("", "-") and meta_sha != sha_concl and not aplicada_na_rodada:
            continuar_review = True
            motivos.append("o DESIGN mudou depois da revisão (design_sha256 do META ≠ o atual) e a rodada %s não "
                           "tem achado APLICADA: rode a rodada %s" % (rodada, proxima_rodada(rodada)))
```

### Pattern 3: tolerância no `custo-feature.sh` (`ledger_info`)

```python
        if not c or all(SEPARADOR.match(x) for x in c) or c[0].strip("*` ").lower() == "achado":
            continue
        if len(c) not in (7, 8):
            fora.append((n, len(c)))   # revisao() põe em FORA com arquivo:linha e chama marca_nd(conta)
            continue
```

`ledger_info` passa a devolver também `fora`; `revisao()` acrescenta `("revisão", "<arquivo>:<n> fora da conta: a linha
do ledger tem <k> célula(s) (7 ou 8)")` e `marca_nd(conta)` para cada uma.

---

## Data Flow

1. A revisão do DESIGN roda; o `adversarial-review.sh` congela o diff e grava `design_sha256` no META.
2. O agente decide cada achado e grava a linha no ledger com a classe copiada da linha `classe:` do revisor (`—` sem ela).
3. `ledger-revisao-lint.sh` confere; `sdd-fluxo.sh loop --rodada D<n> --design` compara o hash do META com o DESIGN
   atual e conclui, ou pede outra rodada.
4. `seguir design` e `revisao-design` leem a linha `concluída:` como na s1; `eval-revisores.sh` conta as classes;
   `custo-feature.sh` soma o custo, com as linhas fora do formato em "fora da conta".

---

## Integration Points

| Integração | Contrato | Falha |
|---|---|---|
| META.txt ↔ `sdd-fluxo.sh loop` | chave `design_sha256 : <caminho>=<64 hex> …` (um par por DESIGN; chave = `chave_design`, a mesma fórmula nos dois scripts; lida pelo último `=`); a revisão do código não tem o campo | ausente ou `-` ⇒ a regra do hash não se aplica (META antigo, revisão do código); campo sem o caminho do DESIGN passado ⇒ conta como hash diferente |
| Ledger ↔ 4 leitores | `sdd/WORKFLOW_CONTRACTS.yaml` › `ledger_revisao` | lint 2 com `arquivo:linha`; eval e custo põem em "fora da conta" |
| `reviewer-design.md` ↔ `CLASSES` | nomes entre crases no início dos itens de `<what_to_look_for>` | o teste reprova a divergência |
| `seguir design` ↔ `design-lint.py` | linhas que começam por `🛑` | sem nenhuma: `sem linha 🛑 na saída` |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| unit (script real sobre fixture) | AT-001, AT-002: lint com 7, 8, misto, classe inválida, classe em rodada do código, contagem errada; todo ledger de `sdd/reviews/` e `sdd/archive/` com o exit gravado da `origin/main`; `CLASSES` = `reviewer-design.md` e bloco lint = eval | `unittest` + `subprocess` | os 10 ATs verdes, cada um vermelho antes |
| equivalência | AT-003: cada ledger de fixture e sua versão de 8 colunas (gerada no teste) pelo `loop` (numérico e `D<n>`, com e sem `--design`), `seguir design` e `revisao-design`; saída e exit iguais | `unittest` | igualdade byte a byte (tirando o nome do arquivo temporário) |
| unit | AT-004: `eval-revisores.sh` sobre fixture com as 7 classes e `sem classe`; demais números iguais aos da versão de 7 | `unittest` | contagem exata |
| unit | AT-005: `custo-feature.sh` com 7, 8 e linha de 5 células; pastas, rodadas e dano iguais; a de 5 em "fora da conta" e revisão `n/d` | `unittest` | |
| texto + consumidor | AT-006, AT-007: notas dos 2 templates, skill, `MODO_WEB.md`, molde, contrato e `sdd-build`; a fixture N.A. pelo `design-lint.py` e pelo `sdd-drive.sh`; o exemplo do molde pelo lint | `unittest` | |
| unit | AT-008: `loop` com META com hash igual, diferente sem APLICADA, diferente com APLICADA, sem o campo; no teto ⇒ BLOQUEADO; META de uma revisão do DESIGN e de uma do código gravado pelo `adversarial-review.sh` com o adapter simulado `sdd/fixtures/revisao/adapters/stub.sh` (sem modelo, como o `test_f88_design_conferido.py` da s1), com o DESIGN em LF e em CRLF; dois DESIGNs nos `--paths` (um par por DESIGN), inclusive dois `DESIGN_X.md` em pastas diferentes com conteúdos diferentes (chaves diferentes; o `loop` de cada um só casa o seu), e o `loop` com o DESIGN que o META não cita (conta como diferente); um DESIGN com `=` no nome (a chave inteira volta, o `loop` conclui sem rodada a mais); a chave do META igual à do `loop` com o `--paths` dado com `./` e o `loop` rodado de uma subpasta; o META da revisão do código sem a linha `design_sha256`; o hash do META igual ao do conteúdo do patch: DESIGN novo, DESIGN já no merge-base e modificado, DESIGN sem `\n` no fim; o DESIGN que muda durante o congelamento, por um `git` de mentira à frente no PATH que altera o arquivo quando roda o `diff` e chama o git real ⇒ o META traz o hash do que está no `diff.patch`, não o do disco | `unittest` | |
| unit | AT-009: `seguir design` com DESIGN sem Landmines, com o `relpath` do Windows imitado (o `sitecustomize` da s1) | `unittest` | linha 🛑 com `/` |
| unit | AT-010: `review-design` e `seguir` com manifest e Advisor Ledger falsos em cerca de 4 crases, com rótulo e de tis | `unittest` | |
| regressão | suíte inteira, `sdd-fluxo.sh --self-test`, `test_windows.py`, `RaioDoHeredocNoWindows` | `verify-gate.sh` | exit 0, sem exceção; o `test_python_resolver.Limpeza` falha só na sessão do Claude (guarda do `rm`), então a rodada que vale é a do Terminal do mantenedor ou a da CI |

**Sabotagens** (cada uma numa cópia descartável; o teste do AT tem de ficar vermelho):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-005 | `sdd/bin/custo-feature.sh` | `if len(c) not in (7, 8):` | `if len(c) != 7:` | a linha de 8 células sai do custo e a de 5 deixa de virar `n/d` com a linha "fora da conta" |
| AT-008 | `sdd/bin/sdd-fluxo.sh` | `if meta_sha not in ("", "-") and meta_sha != sha_concl and not aplicada_na_rodada:` | `if False:` | o `loop` conclui com o DESIGN mudado e grava a linha `concluída:` |
| AT-002 | `sdd/bin/ledger-revisao-lint.sh` | `if classe not in CLASSES + ("—",):` | `if False:` | a classe inventada passa no lint |
| AT-003 | `sdd/bin/sdd-fluxo.sh` | `texto = sem_cerca(texto or "")` | `texto = texto or ""` | o Advisor Ledger falso dentro da cerca de 4 crases libera o `seguir` (AT-010; o AT-003 segue verde) |

---

## Error Handling

| Caso | Comportamento |
|---|---|
| Linha com células ≠ cabeçalho que vale | lint 2 com `arquivo:linha`; eval e custo contam se 7 ou 8 |
| Linha de dados com nem 7 nem 8 células | lint 2; eval "fora da conta" (como hoje); custo "fora da conta" + revisão `n/d` |
| META sem `design_sha256` (revisão do código, META antigo) ou com `-` | o `loop` segue a regra de hoje |
| DESIGN apagado, binário, com caminho entre aspas no patch ou com espaço, no `adversarial-review.sh` | sai 64 antes de criar a pasta da revisão, com o motivo |
| DESIGN editado durante ou depois do congelamento | o hash do META é o do patch que o revisor recebeu; o `loop` vê a diferença e não conclui sem APLICADA |
| Lint sem linha 🛑 e exit ≠ 0 | motivo `sem linha 🛑 na saída` |

---

## Configuration

> Condicional: preencha quando há quem leia esta seção (o código que lê chave, variável ou arquivo de configuração
> novo); sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

N.A. — a fatia não cria chave no `sdd/config.yaml`, variável de ambiente nem arquivo de configuração.

---

## Segurança

1. Onde mora cada segredo: N.A. — nenhum segredo novo; o `adversarial-review.sh` continua lendo as credenciais das engines como hoje.
2. Quem vê e quem muda cada tabela: N.A. — sem banco.
3. Credencial de cada agente ou integração: N.A. — nenhum agente ou integração nova; o `loop` fica mais restritivo (Decision 5).
4. Cabeçalhos e CORS do host: N.A. — sem host.
5. Itens aplicados no Define: nenhum (S18 já atendido pelo AT-011 da s1 e pela lista fechada do AT-002; S20 recusado).

---

## Desempenho

N.A. — sem tabela, migration, consulta nem função de banco (linha Desempenho do DEFINE).

---

## Observability

> Condicional: preencha quando há quem leia esta seção (quem acompanha log, métrica ou alerta do que a feature faz);
> sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

N.A. — scripts de linha de comando sem log contínuo; o que a fatia mede sai no relatório do `eval-revisores.sh`.

---

## Advisor Ledger

A revisão deste DESIGN vai no ledger da revisão, `sdd/reviews/LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s2.md`, com
`rodada=D<n>` e a classe; o `loop --design` grava a conclusão com o hash.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-22 | design-agent | Versão inicial |
| 1.1 | 2026-12-22 | design-agent | Revisão D1: R1 (o hash vem do conteúdo congelado: leitura antes e depois de `congelar()`, diferença para com 64) e R2 (um hash por DESIGN no META, `<nome>=<hash>`; o nome ausente conta como diferente), ambos HIGH, aplicados na Decision 5, no Pattern 2, em Integration Points e em Error Handling |
| 1.2 | 2026-12-22 | design-agent | Revisão D2: R1 (a chave do hash é o caminho relativo à raiz, com `/`, não o nome) e R2 (o hash sai do patch congelado, `pos_imagem`, e não do disco; some a leitura antes e depois), ambos HIGH, aplicados na Decision 5, no Pattern 2, em Integration Points, em Error Handling e no AT-008 da estratégia de testes |
| 1.3 | 2026-12-22 | design-agent | Revisão D3: R1 (a leitura separa pelo último `=`), R2 (a revisão do código não ganha o campo, como diz o DEFINE) e N1 do auditor (uma fórmula só da chave, `chave_design`, nos dois scripts), os três HIGH, aplicados na Decision 5, no Pattern 2, em Integration Points, em Error Handling e no AT-008 |
| 1.4 | 2026-12-22 | design-agent | Revisão D4 (teto 4, decisão do Roberto): R1 MEDIUM, a meta de regressão volta a ser exit 0 sem exceção, como o Verify Gate do DEFINE; a rodada que vale é a do Terminal ou a da CI |
| 1.0 | 2026-12-22 | design-agent | [auto] o flag de LLM Prompts segue `false` — porque o re-check só achou o caminho `sdd/review/prompts/v2/reviewer-design.md`, citado como fonte da lista de classes e não editado, e nenhum arquivo de prompt está no manifest · para desfazer: registrar a virada do flag aqui e acrescentar a seção do inventário |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_DESIGN_CONFERIDO_s2.md`
