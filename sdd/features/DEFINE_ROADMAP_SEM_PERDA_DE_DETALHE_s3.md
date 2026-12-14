# DEFINE: ROADMAP_SEM_PERDA_DE_DETALHE_s3 — fatia 3, a fatia planejada na fila

> Para a fila, uma fatia só existe depois de publicada: antes disso, a ordem e o que cada fatia entrega ficam em texto,
> repetidos à mão em vários lugares que descolam entre si; e um gravador desatualizado grava com regras velhas, sem
> aviso. Esta fatia dá ao gravador o verbo `fatia` (incluir, editar, descartar), num arquivo próprio da frente
> (`sdd/fatias/<ID>.md`), com o estado derivado do disco; o leitor mostra as fatias no estado, num comando próprio e no
> Prompt de início; e o gravador passa a recusar gravar quando a cópia dele é uma versão antiga da branch padrão.
> Escopo fechado com o Roberto em 14/12/2026 (brainstorm); o resto da frente F62 sai na fatia 4.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s3 (frente F62, fatia 3) |
| **Código** | F62.1/s3 |
| **Date** | 2026-12-14 |
| **Author** | define-agent (pipeline autônomo até a release, a pedido do Roberto; só decisão crítica vai a ele) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A fila só conhece a fatia publicada, derivada dos ledgers (I-05); a planejada cabe na linha `proxima`, texto livre de
uma linha (I-04). No caso de 13/12/2026, a ordem das fatias foi escrita à mão em 5 lugares e 1 ficou velho (I-21): a
ficha e o handoff têm donos diferentes e nenhum lê do outro (I-45). Quem abre a frente depois não sabe quais fatias vêm,
em que ordem, o que cada uma entrega e de qual depende. E o gravador não confere a própria versão (I-62): um clone 116
commits atrás gravou com regras que a branch padrão já tinha mudado, sem aviso (I-27, I-46).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem planeja a frente na sessão (aluno ou mantenedor, com o agente) | planeja no checkout principal ou numa worktree | a ordem das fatias fica em texto, em vários lugares, e um envelhece |
| Quem abre a frente depois | recebe o Prompt de início da ficha | não sabe quais fatias vêm, em que ordem, nem o que cada uma entrega |
| Quem grava a fila de uma pasta atrasada | roda o gravador de um clone ou de uma worktree antiga | grava com regras velhas, sem saber |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Verbo `fatia <ID>`: incluir (o gravador dá o código `s<m>`), editar (nome, o que entrega, de quem depende, posição) e descartar com motivo, em `sdd/fatias/<ID>.md` na `origin/<padrão>`, num commit só, de qualquer pasta, só com `--push`; sem ele, mostra a mudança |
| **MUST** | O estado da fatia é derivado (publicada, em construção, planejada); só "descartada" é escrita; nenhuma linha some |
| **MUST** | `roadmap.sh estado`, `roadmap.sh fatias <ID>` e `ficha <ID> --prompt` mostram as fatias; a próxima ação de uma frente sem `proxima:` é a primeira fatia planejada |
| **MUST** | O gravador recusa gravar quando a cópia dele (ou de um arquivo que ele roda) é uma versão antiga da branch padrão |
| **MUST** | Varredura de segredo e dado pessoal no nome, no "o que entrega" e no motivo; o quadro publicado e a fila não mudam |
| **SHOULD** | A skill `sdd-roadmap` ensina o verbo e a migração à mão; a `sdd-release` cita a lista no handoff em vez de reescrever a ordem; o guia da fila documenta tudo |

---

## Regras da fatia planejada (decididas no brainstorm de 14/12)

- **Onde.** `sdd/fatias/<ID>.md` na branch padrão. O arquivo nasce na 1ª inclusão com o cabeçalho
  `# Fatias da frente <ID>`, uma linha em branco, a linha de comentário
  `<!-- Gravado só pelo gravador (roadmap-gravar.sh fatia); a ordem das linhas é a ordem planejada. -->` e uma linha em
  branco; depois, uma linha por fatia, na ordem planejada.
- **Linha.** `- s<m> · <nome> · <o que entrega>`, seguida, se houver, de ` · depois de s<j>` e, se descartada, de
  ` · descartada AAAA-MM-DD: <motivo>`, nesta ordem.
- **Feature.** A numeração das fatias é da frente: vale o que qualquer feature da linha `features:` publicou ou
  começou (o `k` do código `F<n>.<k>/s<m>` da F59 continua o da feature do ledger). A s1 de uma feature é a dos documentos sem sufixo; a `s<m>` com m ≥ 2, a dos documentos `<FEATURE>_s<m>`.
- **Código.** Na inclusão, `<m>` = 1 + o maior entre: os `s<m>` do arquivo; os `slice_id` `s<m>` dos ledgers das features da frente
  (`sdd/releases/<FEATURE>/`); e os documentos de fase delas na padrão (`<FEATURE>` sem sufixo conta como s1,
  `<FEATURE>_s<m>` como `s<m>`). O código de uma linha nunca muda.
- **Nome.** `--nome`: uma linha, não vazio, até 80 caracteres, sem `·`.
- **O que entrega.** `--entrega`: uma linha, não vazio, até 300 caracteres; pode ter ` · `; não pode terminar como um
  sufixo da linha (`· depois de s<j>` ou `· descartada …`).
- **Depende.** `--depois-de s<j>`: `s<j>` existe (no arquivo ou publicada) e não é a própria; não fecha ciclo entre
  linhas do arquivo. `--depois-de ""` no editar tira a dependência.
- **Posição.** Na inclusão, no fim; com `--antes-de s<j>`, logo antes da linha `s<j>` do arquivo. No editar,
  `--antes-de s<j>` ou `--fim` move a linha.
- **Editar.** `fatia <ID> s<m>` com pelo menos uma de `--nome`, `--entrega`, `--depois-de`, `--antes-de`, `--fim`;
  só a linha `s<m>` muda (e, se movida, a posição dela); as outras ficam byte a byte. Linha descartada não se edita.
- **Descartar.** `fatia <ID> s<m> --descartar --motivo <t> [--data AAAA-MM-DD]`: acrescenta o sufixo de descarte à linha,
  que fica. Motivo: uma linha, não vazio, até 200 caracteres. Recusado para fatia publicada (há ledger dela) e para a
  já descartada. Data padrão hoje; data futura é recusada.
- **Estado (derivado, nunca escrito).** `descartada` (o sufixo); `publicada <rótulo>` quando há ledger `s<m>` da
  feature (o rótulo e o estado do ledger, como a linha "fatias:" de hoje); `em construção` quando há documento de fase
  da fatia (BRAINSTORM, DEFINE, DESIGN ou BUILD_REPORT) na padrão ou na branch aberta da frente; `planejada` nos demais.
- **Publicadas fora do arquivo.** Uma fatia publicada que não tem linha no arquivo (a s1 e a s2 da F62, que nasceram
  antes dele) continua aparecendo, vinda do ledger, antes das linhas do arquivo.
- **Frente.** A frente tem de estar na fila da padrão (aberta, encerrada ou descartada) e ter ao menos uma feature.
- **Varredura.** Nome, o que entrega e motivo passam pelo `docs-varredura`, como a decisão da s2 (VERMELHO recusa sem
  o trecho; NÃO CONFERIDO só com `--aceito-nao-conferido`, e as regras próprias valem mesmo assim; a dispensa
  `docs-varredura: aceito` é recusada).
- **Leitor.** `roadmap.sh fatias <ID>` lista todas as fatias da frente, uma por linha, com o estado; `roadmap.sh fatias
  --checar <arquivo>` confere o molde (0 ou 2 com a linha e o motivo). O gravador confere o arquivo novo por ele antes
  de enviar. O molde mora num módulo ao lado dos dois scripts, como o `decisoes.py`.
- **Estado da fila.** A linha `fatias:` do `roadmap.sh estado` mostra, depois das publicadas de hoje, as fatias do
  arquivo que não são publicadas nem descartadas: `s<m> em construção (<nome>)` ou `s<m> planejada (<nome>)`.
- **Próxima ação.** Frente sem `proxima:` cuja próxima ação hoje é "decidir a próxima fatia" passa a mostrar
  `s<m> <nome>`, da primeira fatia planejada do arquivo; com `proxima:`, vale a linha `proxima:`.
- **Prompt.** `roadmap.sh ficha <ID> --prompt`, depois das decisões: uma linha em branco,
  `Fatias da frente (sdd/fatias/<ID>.md):` e as fatias que não estão descartadas, uma por linha, na forma do
  `roadmap.sh fatias`. Sem arquivo, a saída é a de hoje. Linha fora do molde ⇒ uma linha
  `⚠️ sdd/fatias/<ID>.md tem <k> linha(s) fora do molde: rode roadmap.sh fatias <ID>` no fim.
- **Versão do gravador.** Depois de buscar a padrão e antes de montar o commit, em todo verbo, com e sem `--push`: para
  o gravador e cada arquivo ao lado que ele roda (`roadmap.sh`, `decisoes.py`, o módulo das fatias,
  `docs-varredura.sh`), compara o conteúdo da pasta (com os filtros do git do projeto, por causa do CRLF no Windows)
  com o `sdd/bin/<nome>` da `origin/<padrão>`: igual ⇒ segue; igual a uma versão antiga do histórico da padrão ⇒ recusa
  (exit 2), dizendo qual arquivo e como atualizar a pasta, sem enviar nada; diferente e fora do histórico ⇒ uma linha
  de aviso e segue; ausente na padrão ⇒ segue sem nada. Não há opção para gravar com a versão antiga.

---

## Success Criteria

- [ ] As fatias da F62 (s1 e s2 publicadas, s3 em construção, s4 planejada e uma descartada) gravadas num repositório de
      teste, num commit cada, e o estado, o `fatias` e o Prompt de início com os estados certos
- [ ] 1 texto com um dado pessoal de teste recusado, e 0 ocorrência do valor na saída do gravador
- [ ] 1 gravador idêntico a uma versão antiga da padrão recusado com exit 2 e 0 commit enviado; 1 diferente e fora do
      histórico grava com 1 linha de aviso
- [ ] 0 regressões na suíte inteira (F33, F38, F40, F53, F59 e as s1 e s2 da F62 em especial)
- [ ] 0 diferença no `quadro --json` e no `sdd/ROADMAP.md` de uma fila com e sem fatias planejadas

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a pessoa roda `roadmap-gravar.sh fatia <ID> --nome <n> --entrega <e> [--depois-de s<j>] [--antes-de s<j>] --push` com uma frente da fila, the system **shall** pôr a linha `- s<m> · <n> · <e>[ · depois de s<j>]` em `sdd/fatias/<ID>.md` na `origin/<padrão>` (no fim, ou antes de `s<j>`), com `<m>` = 1 + o maior entre o arquivo, os ledgers e os documentos da feature, num commit só (`roadmap: fatia <ID> s<m>`), criando o arquivo com o cabeçalho na 1ª vez, sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff e não enviar nada | test |
| AT-002 | Event-driven | **When** a pessoa roda `fatia <ID> s<m>` com `--nome`, `--entrega`, `--depois-de` (vazio tira), `--antes-de s<j>` ou `--fim`, the system **shall** mudar só a linha `s<m>` (e a posição dela, se pedida), manter as outras byte a byte e o código; e, **when** roda `fatia <ID> s<m> --descartar --motivo <t>`, **shall** acrescentar ` · descartada <data>: <t>` à linha, que fica no arquivo | test |
| AT-003 | Unwanted | **If** a frente não está na fila ou não tem feature, `s<m>` não está no arquivo (editar, descartar), a fatia é publicada (descartar) ou já descartada (editar, descartar), o `s<j>` de `--depois-de` ou `--antes-de` não existe, é a própria ou fecha ciclo, o nome está vazio, passa de 80 caracteres ou tem `·`, o "o que entrega" está vazio, passa de 300 ou termina como sufixo, o motivo está vazio ou passa de 200, ou a data está fora do molde ou no futuro, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada; e, se a mudança não muda nada, **shall** sair 10 | test |
| AT-004 | Unwanted | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido no nome, no "o que entrega" ou no motivo, inclusive com a dispensa `docs-varredura: aceito`, **then** the system **shall** recusar com exit 2 sem o trecho; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | test |
| AT-005 | Event-driven | **When** a frente tem fatias, `roadmap.sh fatias <ID>` **shall** listar as publicadas fora do arquivo (do ledger) e depois as linhas do arquivo, cada uma com o estado derivado (`publicada <rótulo>`, `em construção`, `planejada`, `descartada <data>: <motivo>`), o nome, o que entrega e a dependência; e `fatias --checar <arquivo>` **shall** sair 0 no molde e 2 com a linha e o motivo fora dele (código repetido, dependência da própria linha ou em ciclo, linha sem os campos); e, **if** uma linha depende de um código que não está no arquivo nem publicado, **then** `fatias <ID>` **shall** marcá-la com ⚠️ | test |
| AT-006 | Event-driven | **When** a frente tem fatias no arquivo, `roadmap.sh estado` **shall** acrescentar à linha `fatias:` as não publicadas e não descartadas (`s<m> em construção (<nome>)`, `s<m> planejada (<nome>)`), a próxima ação de uma frente sem `proxima:` que hoje seria "decidir a próxima fatia" **shall** ser `s<m> <nome>` da primeira planejada, e `ficha <ID> --prompt` **shall** terminar com `Fatias da frente (sdd/fatias/<ID>.md):` e as fatias não descartadas | test |
| AT-007 | Event-driven | **When** o 1º push é recusado porque outra sessão mudou `sdd/fatias/<ID>.md`, the system **shall**, na inclusão, refazer a linha sobre a padrão nova com o próximo código e dizer que o código mudou, e, no editar e no descartar, **shall** recusar com exit 20 se a linha `s<m>` mudou nesse meio; e, se a padrão já tem o resultado pedido, **shall** sair 0 dizendo que o envio tinha entrado | test |
| AT-008 | Unwanted | **If** o gravador, ou um arquivo que ele roda ao lado (`roadmap.sh`, `decisoes.py`, o módulo das fatias, `carteira.sh`, `docs-varredura.sh` e `.py`), é igual a uma versão antiga do `sdd/bin/<nome>` no histórico da `origin/<padrão>`, **then** the system **shall** recusar com exit 2, em qualquer verbo e mesmo sem `--push`, dizendo o arquivo e como atualizar a pasta, sem enviar nada; **where** ele é diferente e fora do histórico, **shall** imprimir uma linha de aviso e gravar; e, **where** a padrão não tem o arquivo, **shall** gravar sem aviso | test |
| AT-009 | Ubiquitous | The system **shall continue to** dar o mesmo `quadro`, `quadro --json`, `estado` e `ficha --prompt` sem `sdd/fatias/`, o mesmo `sdd/ROADMAP.md` depois de qualquer gravação do verbo `fatia`, e a mesma saída dos outros verbos quando o gravador é o da padrão | test |
| AT-010 | Ubiquitous | The system **shall** documentar o verbo e a conferência de versão no `-h` do gravador e do leitor, na skill `sdd-roadmap` (quando usar; o código dado pelo gravador; o OK antes do `--push`; descartar em vez de apagar; a migração à mão de uma ficha com fatias em texto; o que fazer quando o gravador recusa por versão antiga; sem dado pessoal de terceiros no nome, no que entrega e no motivo), na `sdd-release` (o handoff cita `roadmap.sh fatias <ID>` em vez de reescrever a ordem) e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`, com o caminho do pedido de eliminação de dado pessoal (G14) valendo também para `sdd/fatias/` | test |

N.A. considerados: **While** — nenhum estado contínuo (cada gravação busca a padrão e grava de uma vez); **Where** —
coberto no AT-004 (`--aceito-nao-conferido`) e no AT-008 (gravador diferente ou ausente).

---

## Clarifications

### Session 2026-12-14

- [x] (dados) Onde mora a lista → arquivo próprio da frente, `sdd/fatias/<ID>.md` (Roberto)
- [x] (integrações) Quadro publicado → não muda nesta fatia; mostrar as planejadas pede mudar a plataforma (Roberto)
- [x] (escopo) Como a fatia muda → um comando por mudança, 3 operações: incluir, editar (com a posição) e descartar; nada se apaga (Roberto, com o ajuste de 4 para 3 operações)
- [x] (escopo) Migração das fichas com fatias em texto → sem migrador; a F62 grava a s4 pelo verbo depois da release, mostrando a linha antes; o guia diz como passar à mão (Roberto)
- [x] (edge cases) Gravador mais velho que o da padrão → recusa; diferente e fora do histórico → aviso e grava; ausente na padrão → nada (Roberto)
- [x] (dados) O estado não se escreve: deriva dos documentos e dos ledgers; só "descartada" é escrita (decisão do agente, regra da fila)
- [x] (dados) A numeração das fatias é da frente, somando todas as features dela (corrigido no Release); publicadas sem linha continuam vindo do ledger (decisão do agente)
- [x] (restrições) Tetos: nome 80, o que entrega 300, motivo 200 caracteres (decisão do agente: o nome é um título; o detalhe vai para um anexo)
- [x] (edge cases) Duas sessões na mesma frente → a inclusão refaz o código; editar e descartar param com 20 se a linha mudou (decisão do agente, o padrão do `editar` da fila)
- [x] (terminologia) `fatia` é o verbo novo; a linha `proxima:` continua sendo o próximo passo, e vale sobre a fatia planejada na próxima ação (decisão do agente)

### Session 2026-12-14 (governança)

- [x] (governança) revisor fresco: REVISADO · 0 lacunas · 18 N.A. · 1 já coberto (G16, pelo AT-004) · 1 na 2ª camada (G14) (`sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md`)
- [x] (governança) G14, 2ª camada aplicada → AT-010: a skill `sdd-roadmap` pede que o nome, o que entrega e o motivo não tragam dado pessoal de terceiros, e o guia da fila aponta, para `sdd/fatias/`, o mesmo caminho do pedido de eliminação que a s2 escreveu (decisão do agente, pela recomendação do revisor, com o pipeline delegado pelo Roberto)
- [x] (governança) G14, risco aceito: a varredura não reconhece nome de pessoa; a barreira é o texto pedido pela skill e o OK da pessoa antes do envio

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S10 já atendido pelo AT-004 (segredo e dado pessoal no nome, no que entrega e no motivo recusados antes do envio, sem mostrar o trecho)
- [x] (segurança) S17 já atendido pelo AT-003 (nome, o que entrega e motivo numa linha só, com teto; o ID da frente e o código da fatia no molde; valor de opção com quebra de linha já é recusado pelo gravador)
- [x] (segurança) S04 e S12 fora: a stack é bash e Python de linha de comando, não Supabase nem web

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f62_fatia.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f62*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f62_fatia.py`. Os AT-001 a AT-004, AT-007 e
AT-008 rodam o gravador sobre um repositório temporário com remoto local, como os testes da s1 e da s2; o AT-004 roda
também com um PATH sem o gitleaks; o AT-008 semeia no histórico da padrão do repositório de teste uma versão antiga e
uma atual do gravador; o AT-005, o AT-006 e o AT-009 rodam o `roadmap.sh` sobre a mesma fila com e sem
`sdd/fatias/`, com ledgers e documentos semeados direto no repositório de teste (nunca pelo verbo novo); o AT-010
confere o `-h`, as duas skills e as duas docs. O AT-009 é guardado também pelas suítes da F33, F38, F40, F53, F59 e das
s1 e s2 da F62, que o padrão `test_*.py` roda.

**Baseline vermelho:** antes do Build, `tests/test_f62_fatia.py` não existe e o `cmd` sai ≠ 0 no primeiro termo; com
o arquivo e sem o código, o verbo `fatia` sai 64 (verbo desconhecido) e `roadmap.sh fatias` sai 64.

---

## Out of Scope

- A fatia planejada no quadro publicado (o JSON e a plataforma)
- Migrador automático das fichas; dar linha às fatias já publicadas (elas vêm do ledger)
- Opção para gravar com o gravador antigo; o leitor (`roadmap.sh`) conferir a própria versão
- Dependência entre repositórios e "em paralelo a"; escolher a feature da fatia por opção; apagar uma fatia
- Aviso de validade da investigação e oferta de publicar o quadro (D-5)
- A investigação com mais de um destino (s4)
- Mudar a `sdd-new-session` (as fatias chegam pelo Prompt de início que ela já entrega)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | D-6: ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; do quadro só saem 3 seções | o verbo segue o caminho do `decisao` |
| Compatibilidade | Um leitor antigo nunca lê `sdd/fatias/` e a fila não ganha chave nova | AT-009 |
| Privacidade | O quadro e o publicador nunca leem `sdd/fatias/` | AT-009 |
| Segurança | O gravador nunca imprime o trecho achado pela varredura | AT-004 |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8 (LM-014, LM-015); rede só no fetch e no push; a comparação de versão com os filtros do git (CRLF) | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/`, `sdd/bin/` e `sdd/templates/`; arquivo novo entra no MANIFEST.txt | Design lista o raio |
| Versão | `sdd-roadmap` 1.8.0 → 1.9.0, `sdd-release` 2.31.2 → 2.32.0 e a próxima versão livre do Open (v2.57.0 no Define), conferida na hora; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap-gravar.sh` (verbo `fatia`, conferência de versão); `sdd/bin/roadmap.sh` (`fatias`, `fatias --checar`, a linha `fatias:`, a próxima ação, o `ficha --prompt`); um módulo novo em `sdd/bin/`; `.agents/skills/sdd-roadmap/SKILL.md`; `.agents/skills/sdd-release/SKILL.md`; `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`; `tests/test_f62_fatia.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | como na s1 e na s2 |
| **Investigação** | sdd/investigacoes/F62.md · conferida em 2026-12-14 | linhas de código reconferidas contra a `origin/main` db55e79 |
| **Governança** | GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md · 1 aplicada · 0 recusadas · 0 adiadas | 2026-12-14 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S10 e S17 já atendidos: AT-004, AT-003) | 2026-12-14 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco | 2026-12-14 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Os códigos `s<m>` não se repetem entre as features de uma frente | duas features que publicaram `s1` viram uma linha só, com o ledger mais recente | [x] caiu a premissa anterior ("a última feature basta"): há frentes recentes com várias (F55, F36); o leitor e o gravador passaram a somar todas |
| A-002 | Quem roda o gravador tem o gitleaks (a mesma dependência da s1 e da s2) | sem ele, toda gravação pede `--aceito-nao-conferido` e o OK | [ ] |
| A-003 | Comparar o arquivo da pasta com o histórico da padrão distingue a cópia velha da cópia em desenvolvimento | uma cópia velha com uma mudança local só avisa | [ ] a conferir no Build com o histórico deste repositório |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | I-04, I-05, I-21, I-45, I-46 e as medições do brainstorm |
| Users | 3 | quem planeja, quem abre a frente, quem grava de uma pasta atrasada |
| Goals | 3 | 5 decisões do Roberto no brainstorm |
| Success | 3 | amostras reais, contagens verificáveis |
| Scope | 2 | YAGNI e a s4 listados |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há interface; o texto novo é o uso do gravador e do leitor, as linhas do estado e do Prompt de
início e as mensagens de recusa, no padrão das mensagens do gravador (`🛑 roadmap-gravar: …` e `→ <conserto>`).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-14 | release-agent | raio de impacto: as fatias somam todas as features da frente (antes, só a última); a conferência de versão cobre também `carteira.sh` e `docs-varredura.py` |
| 1.2 | 2026-12-14 | design-agent | AT-005: o `--checar` lê um arquivo solto e não vê as publicadas; a dependência que não existe é conferida pelo gravador (AT-003) e marcada pelo `fatias <ID>` |
| 1.1 | 2026-12-14 | define-agent | governança: G14 na 2ª camada aplicado (AT-010); segurança: S10 e S17 já atendidos |
| 1.0 | 2026-12-14 | define-agent | AT-001 a AT-010, fatia 3 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md`
