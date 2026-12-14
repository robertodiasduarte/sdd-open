# DEFINE: UPGRADE_PROJETO_ATRASADO — projeto atrasado chega à versão atual (F73)

> Um projeto parado na v2.47.x do SDD Open (a RDD está na v2.47.2) chega à versão atual com um `upgrade` só, sem
> perder o que a pessoa editou; a fila dele passa a ter o verbo `decisao`; o CI prova esse salto em todo push; as
> decisões que ficaram no texto das fichas ganham um leitor e uma receita para virar decisão datada, uma por vez e com
> OK; quem não roda o doctor ganha uma página e um texto pronto; e um clone atrasado do pacote para de reinstalar a
> versão velha. Escopo do prompt do pipeline (`sdd/anexos/F73/prompt-pipeline.md`, seção 2) e do BRAINSTORM.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | UPGRADE_PROJETO_ATRASADO (frente F73) |
| **Código** | F73.1 |
| **Date** | 2026-12-14 |
| **Author** | define-agent (pipeline autônomo; só decisão crítica vai ao Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Em 14/12/2026 a RDD estava na v2.47.2, e o verbo `decisao` do gravador só existe desde a v2.55.1: no projeto atrasado,
`roadmap-gravar.sh decisao` responde `verbo desconhecido: decisao` (medido no ensaio do BRAINSTORM) e a decisão vai
para o texto da ficha, sem data, autor nem conferência. A linha de abertura só existe desde a v2.55.0, então quem não
roda o doctor não recebe aviso nenhum. E o `upgrade` (e o `init`) rodado de um clone atrasado do pacote instala a
versão velha sem dizer nada.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno com projeto instalado há semanas | roda as skills, raramente o doctor | não sabe que está atrasado; skill nova fala de verbo que o script dele não tem |
| Roberto (a RDD, o projeto mais alterado) | mantém o pacote e um projeto em produção | precisa chegar à versão atual sem perder edições e sem mexer à mão |
| Quem mantém o pacote | publica versões | não sabe se a próxima versão ainda leva um projeto v2.47 até ela |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Salto v2.47.x → atual num `upgrade`: não editado trocado, editado intocado com a versão nova ao lado, registro na versão nova, nada commitado |
| **MUST** | Depois do salto, `roadmap-gravar.sh decisao` responde ao uso e `roadmap.sh decisoes --checar` sai 0 |
| **MUST** | Teste no CI com projeto montado da tag v2.47.2 (`git archive`), nunca copiado da RDD |
| **MUST** | `upgrade` e `init` de pacote atrasado avisam e param antes de escrever |
| **MUST** | `roadmap.sh decisoes --na-ficha [<ID>]` lista as decisões do texto de `## Decisões` das fichas, só lendo |
| **MUST** | Modo novo da `sdd-roadmap`: propõe gravar cada decisão listada com o verbo `decisao`, uma por vez e com OK; nunca grava sozinho, nunca apaga o texto da ficha |
| **MUST** | Página "Atualize seu SDD Open" em `docs/` e `docs/pt-BR/`, com o texto curto pronto para avisar os alunos |

---

## Regras (decididas no BRAINSTORM, DEC-2 a DEC-4 propostas na fila)

- **Salto.** De uma vez só: o `upgrade` de hoje (F22) já classifica pelo estado final do pacote contra o registro;
  o motor não muda (DEC-2).
- **Pacote atrasado.** Antes de escrever qualquer coisa, `upgrade` e `init` rodam o `sdd/bin/versao-nova.sh` **do
  pacote** com `--atual <versão do pacote>`. Exit 10 (saiu versão maior que a do pacote) ⇒ para com exit 64, sem
  escrever, dizendo a versão do pacote e a publicada, e o conserto: clone ⇒ `git -C <pacote> fetch`, `checkout
  publicada`, `pull` e o mesmo comando de novo; pasta da Release ⇒ baixar a Release da versão publicada. Exit 20 (sem
  rede, teto, recusa) ⇒ uma linha `ℹ️` e segue. Exit 30 (checagem desligada por `SDD_OPEN_CHECK_UPDATES=0` ou
  `open.check_updates: false`) ⇒ segue sem linha nova. Versão do pacote desconhecida ⇒ o comportamento de hoje.
- **Decisões das fichas.** `roadmap.sh decisoes --na-ficha [<ID>]` lê, da branch padrão (como `ficha <ID>`), a seção
  `## Decisões` de `sdd/frentes/<ID>.md` de cada frente da fila (ou só da `<ID>`) e imprime um item por parágrafo ou
  marcador não vazio: `<ID> · <k> · <texto numa linha>`, depois, por frente, `<ID>: <n> decisão(ões) no registro
  sdd/decisoes/<ID>.md` por frente com item. Exit 0 com algum item · 10 nenhum item · 11 sem fila ou sem a ficha da `<ID>` · 64 uso. Nunca grava, nunca vai à rede.
  Comentário HTML (`<!-- … -->`, o que o modelo `sdd/templates/FICHA_FRENTE_TEMPLATE.md` põe na seção) não conta
  como item.
- **Receita.** Modo "Decisões que estão nas fichas" da `sdd-roadmap`: roda o leitor, compara cada item com o
  registro da frente (o que já está gravado não é proposto de novo), e para cada um que falta mostra a linha que o
  gravador escreveria (sem `--push`), pergunta o OK e só então grava com `--push`. `--decidida --por <quem>` só quando
  o texto da ficha diz quem decidiu; `--data` só quando o texto diz a data; senão `proposta`. Nunca edita nem apaga o
  texto da ficha. Uma decisão por chamada.
- **Aviso.** `docs/update-your-sdd-open.md` e `docs/pt-BR/atualize-seu-sdd-open.md`: como saber a versão, os
  comandos, o que acontece com o que você editou, o caso "instalado antes da v2.55.0" e o texto pronto (até 600
  caracteres) para avisar os alunos. `docs/upgrade.md` e `docs/pt-BR/upgrade.md` ganham o link e a seção do pacote
  atrasado. Esta frente não envia o texto a ninguém (DEC-4).

---

## Success Criteria

- [ ] Projeto da tag v2.47.2 com 1 arquivo do pacote editado chega à versão da árvore num `upgrade`: 1 arquivo com
      `.novo` ao lado, 0 commits novos, 0 arquivos no índice, registro na versão do pacote
- [ ] No mesmo projeto: `decisao` sai 64 sem "verbo desconhecido" e um `decisao --push` num remoto local grava
      `sdd/decisoes/F1.md` que `decisoes --checar` aceita (exit 0)
- [ ] O teste roda no `publish-gate.yml` (unittest discover) e, no CI sem a tag, falha em vez de pular
- [ ] Pacote atrasado: 0 arquivos escritos no projeto, exit 64, nos 2 verbos (`upgrade`, `init`)
- [ ] Ensaio na cópia descartável da RDD feito; o relatório fica fora do repositório (pasta temporária da sessão) e vai só no resumo ao Roberto (DEC-5, decidida por Roberto)
- [ ] 0 regressões na suíte inteira

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | Non-regression (já valia antes da F73; a frente o prova a cada push, DEC-6): **When** a pessoa roda `bash <pacote atual>/bin/sdd-open.sh upgrade --yes` num projeto instalado pelo `init` da tag v2.47.2 e com um arquivo do pacote editado que o pacote mudou depois, the system **shall** trocar todo instalável não editado pela versão do pacote, deixar o editado byte a byte como estava com `sdd/upgrade/<versão>/<arquivo>.novo` e `.diff` ao lado, gravar `versao: <versão do pacote>` em `sdd/open-instalado.txt`, terminar em `RESULTADO: ATUALIZADO, 1 PARA MESCLAR` e não criar commit nem pôr arquivo no índice | test |
| AT-002 | Event-driven | Non-regression (já valia antes da F73; a frente o prova a cada push, DEC-6): **When** o salto do AT-001 termina num projeto com remoto `origin` cuja fila foi criada **antes** do upgrade pelo gravador da v2.47.2 (`criar` e `incluir`), the system **shall** responder a `roadmap-gravar.sh decisao` sem argumentos com exit 64 e o texto `decisao pede o <ID> da frente e --texto` (sem `verbo desconhecido` nem `remoto origin`), `decisao F1 --texto <t> --push` **shall** gravar `sdd/decisoes/F1.md` no remoto, e `roadmap.sh decisoes --checar` sobre esse arquivo **shall** sair 0 | test |
| AT-003 | Where | Non-regression (já valia antes da F73; a frente o prova a cada push, DEC-6): **Where** o teste roda no CI (`GITHUB_ACTIONS=true`), the system **shall** montar o projeto a partir da tag v2.47.2 do próprio clone (`git archive`) a cada execução e, **if** a tag falta ou o `init` da v2.47.2 sai ≠ 0, **then** **shall** falhar, nunca pular; fora do CI, sem a tag, **shall** pular dizendo o motivo | test |
| AT-004 | Unwanted | **If** o `versao-nova.sh` do pacote diz que saiu uma versão maior que a do pacote (exit 10), **then** `upgrade` e `init`, também com `--dry-run`, **shall** sair 64 sem mudar nenhum byte do projeto (arquivos, `.git/config`, índice), com a versão do pacote e a publicada; com o pacote na raiz de um clone, o conserto **shall** dizer `checkout publicada`; com uma pasta, **shall** dizer o endereço `<Releases>/tag/<v>` | test |
| AT-005 | Unwanted | **If** a consulta não confere (exit 20: sem rede, teto, recusa), **then** `upgrade` e `init` **shall** imprimir exatamente uma linha `ℹ️  versão do pacote: não conferida — …` e terminar com o mesmo exit e a mesma foto do projeto da execução com `SDD_OPEN_CHECK_UPDATES=0`; e, **where** a checagem está desligada (exit 30, pela variável ou por `open.check_updates: false`), **shall** dar a mesma saída dessa execução | test |
| AT-006 | Event-driven | **When** a pessoa roda `roadmap.sh decisoes --na-ficha [<ID>]`, the system **shall** imprimir `<ID> · <k> · <texto>` para cada parágrafo ou marcador não vazio de `## Decisões` das fichas da branch padrão (fora dos comentários HTML, com CRLF lido como LF, sem cortar a seção num `## ` dentro de cerca de código, sem marcador que só tinha comentário) e, por frente com item, `<ID>: <n> decisão(ões) no registro sdd/decisoes/<ID>.md`; **shall** sair 0 com item, 10 sem item, 11 sem fila ou com a `<ID>` sem ficha, e 64 com `<ID>` fora do molde; e **shall** deixar a pasta de trabalho e o git sem mudança | test |
| AT-007 | Ubiquitous | The system **shall** documentar na `sdd-roadmap` o modo "Decisões que estão nas fichas": o leitor, o que já está no registro não é proposto de novo, uma decisão por vez, a linha mostrada sem `--push` antes do OK, `--decidida --por` só quando a ficha diz quem decidiu, com o primeiro nome ou o papel (nunca o nome completo de terceiro), e nunca editar nem apagar o texto da ficha | test |
| AT-008 | Ubiquitous | The system **shall** ter `docs/update-your-sdd-open.md` e `docs/pt-BR/atualize-seu-sdd-open.md`, ligadas entre si e a partir de `upgrade.md` nos dois idiomas, com os comandos do upgrade, o caso anterior à v2.55.0, o pacote atrasado e um texto pronto para avisar os alunos de até 600 caracteres | test |
| AT-009 | Ubiquitous | The system **shall continue to** passar as suítes existentes do upgrade (`test_f22_*`, `test_f51_*`, `test_f55_*`), do init (`test_sdd_open.py`) e da fila (`test_f33*`, `test_f38*`, `test_f62*`) sem mudar o que elas conferem | test |

N.A. considerados: **While** — nenhum estado contínuo (cada comando roda e termina). **Where** — AT-003 e AT-005.

---

## Clarifications

### Session 2026-12-14

- [x] (escopo) Salto de uma vez só, sem passos por versão → BRAINSTORM, DEC-2 proposta (agente, régua `[auto · de rotina]` do prompt do pipeline)
- [x] (escopo) Decisões das fichas → receita da `sdd-roadmap` + leitor `decisoes --na-ficha`, não passo do upgrade → DEC-3 proposta (agente)
- [x] (escopo) Canal do aviso → página + texto pronto; envio fora da frente → DEC-4 proposta (agente)
- [x] (UX) Pacote atrasado também no `init` → sim, mesma checagem e mesmo texto (agente: o diagnóstico da ficha cita o clone atrasado instalando o gravador antigo)
- [x] (edge cases) Sem rede ou checagem desligada → segue como hoje; rede nunca vira requisito (agente)
- [x] (edge cases) Escapar da parada de propósito → `SDD_OPEN_CHECK_UPDATES=0` (a mesma chave de hoje); nenhuma flag nova (agente, YAGNI)
- [x] (privacidade) Relatório do ensaio da RDD fora do Open → DEC-5 (Roberto, 2026-12-14)
- [x] (dados) Versão fixa do teste de CI → v2.47.2, a da RDD e o piso da ficha (agente)
- [x] (terminologia) `decisoes --na-ficha` e não `--da-ficha`: a ficha é onde o texto está, não a origem de um formato (agente)

### Session 2026-12-14 (governança)

- [x] (governança) revisor fresco: REVISADO · 0 lacunas · 18 N.A. · 1 já coberto (G16, pela varredura do gravador, guardada pelo AT-009) · 1 na 2ª camada (G14) (`sdd/reviews/GOVERNANCA_REVIEW_UPGRADE_PROJETO_ATRASADO.md`)
- [x] (governança) G14 aplicado no AT-007: o `--por` leva o primeiro nome ou o papel; a duplicação ficha + registro é risco aceito (a regra é nunca apagar o texto da ficha; o registro é a fonte datada) (agente, pipeline delegado)

### Segurança

- [x] (segurança) N.A. — ferramenta de linha de comando local, sem login, rota pública, banco, envio de arquivo nem chamada paga; a única rede é o `git ls-remote` anônimo que o doctor já faz, sem dado do projeto

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f73_upgrade_atrasado.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f73*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f73_upgrade_atrasado.py`. AT-001 a AT-003 montam
o projeto da tag v2.47.2 (`git archive`, como `PacoteReal` da F22) com remoto local para o AT-002; AT-004 e AT-005
apontam `SDD_OPEN_REMOTO` para um repositório local com tags e ligam `SDD_OPEN_CHECK_UPDATES=1`, e fotografam o projeto
antes e depois; AT-006 roda o `roadmap.sh` sobre uma fila de teste; AT-007 e AT-008 conferem a skill e as páginas;
AT-009 é o padrão `test_*.py` do mesmo `cmd`.

**Baseline vermelho:** antes do Build, `tests/test_f73_upgrade_atrasado.py` não existe e o `cmd` sai ≠ 0 no 1º termo;
com o arquivo e sem o código, AT-004 falha (o upgrade de um pacote atrasado escreve), AT-006 sai 64 (opção
desconhecida) e AT-007/AT-008 não acham os textos. AT-001 a AT-003 já passam na árvore de hoje (o salto funciona,
medido no BRAINSTORM): eles travam o comportamento contra regressão, e o mutante do Build (registro gravado antes da
cópia, ou o verbo `decisao` removido do pacote) os derruba.

---

## Out of Scope

- Upgrade versão por versão; nova regra para arquivo editado (sobrescrever, mesclar, apagar); o upgrade commitar
- Enviar o aviso a alunos ou canais; o upgrade real da RDD (outra sessão, depois da publicação)
- Gravar decisões em lote; editar ou apagar o texto das fichas
- Mudar o formato da fila, da ficha ou de `sdd/decisoes/`
- Flag nova para aceitar pacote atrasado (a chave `SDD_OPEN_CHECK_UPDATES=0` já existe)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; zsh do agente não divide variável | sem dependência nova |
| Rede | A checagem é a do `versao-nova.sh` (anônima, 5 s, desligável); sem rede, segue | AT-005 |
| Testes | A suíte roda com `SDD_OPEN_CHECK_UPDATES=0` por padrão (`tests/apoio.py`): só o AT-004/AT-005 ligam a consulta, contra remoto local | nenhum teste vai à internet |
| Privacidade | Nada da RDD entra no repositório; o ensaio grava só contagens e nomes de arquivo do pacote | seção 4 do prompt do pipeline |
| Fonte | Edita-se em `bin/`, `sdd/bin/`, `.agents/skills/`, `docs/`; arquivo novo entra no `MANIFEST.txt` quando é instalável | Design lista o raio |
| Versão | `sdd-roadmap` 1.8.0 → 1.10.0 (a main já usava a 1.9.0); o pacote sobe uma minor (a próxima livre, conferida na hora pelo `check-versions.py`) | gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `bin/sdd-open.sh` (`upgrade`, `init`); `sdd/bin/roadmap.sh` (`decisoes --na-ficha`); `.agents/skills/sdd-roadmap/SKILL.md`; `docs/upgrade.md`, `docs/pt-BR/upgrade.md`, `docs/update-your-sdd-open.md`, `docs/pt-BR/atualize-seu-sdd-open.md`; `tests/test_f73_upgrade_atrasado.py` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill e scripts; nenhum chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o comportamento que muda (upgrade/init de pacote atrasado) foi medido no BRAINSTORM, com o ensaio v2.47.2 | — |
| **Governança** | GOVERNANCA_REVIEW_UPGRADE_PROJETO_ATRASADO.md · 1 aplicada · 0 recusadas · 0 adiadas | 2026-12-14 |
| **Segurança** | N.A. — CLI local, sem login, rota pública, banco, upload nem chamada paga | 2026-12-14 |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco | 2026-12-14 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Não há migração dependente de ordem entre a v2.47.2 e a atual | o salto precisaria de passos por versão | [x] `git diff v2.47.2 HEAD -- MANIFEST.txt` só tem acréscimos; ensaio passou |
| A-002 | O `init` da v2.47.2 roda no Linux e no macOS do CI | o teste do AT-001 não monta o projeto | [x] ensaio no macOS; Linux no CI do Build |
| A-003 | A "última publicada" do `versao-nova.sh` (tag na ponta da `publicada`) é a referência certa para "pacote atrasado" | um clone da `main` à frente da publicada pararia | [x] a branch desta frente (v2.55.1-31) sai 0 (em dia) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido: `verbo desconhecido` na v2.47.2 |
| Users | 3 | aluno, Roberto/RDD, mantenedor |
| Goals | 3 | os 6 itens da seção 2 do prompt do pipeline |
| Success | 3 | contagens verificáveis |
| Scope | 2 | fora de escopo listado; o upgrade real da RDD é outra sessão |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há interface; o texto novo são mensagens de linha de comando no padrão do `sdd-open.sh`
(`🛑 …` e `→ <conserto>`) e páginas de documentação.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-14 | define-agent | DEC-6 (Roberto): AT-001 a AT-003 reclassificados como non-regression — já passavam antes (o salto funcionava, medido no Brainstorm); o texto do que conferem não mudou. `sdd-roadmap` 1.10.0 depois do merge da v2.57.0 |
| 1.1 | 2026-12-14 | define-agent | revisão fresca do DESIGN: AT-002 (fila da v2.47.2 e o texto do uso), AT-003 (init velho que falha no CI reprova), AT-004 (dry-run, bytes, 2 consertos), AT-005 (comparado com a checagem desligada), AT-006 (bordas) |
| 1.0 | 2026-12-14 | define-agent | AT-001 a AT-009 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_UPGRADE_PROJETO_ATRASADO.md`
