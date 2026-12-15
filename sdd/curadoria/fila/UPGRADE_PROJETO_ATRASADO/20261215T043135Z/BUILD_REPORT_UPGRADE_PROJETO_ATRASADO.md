# BUILD REPORT: UPGRADE_PROJETO_ATRASADO — F73, projeto atrasado chega à versão atual

> O projeto instalado numa versão antiga do pacote (a RDD está na v2.47.2) chega à versão atual num `upgrade` só,
> e a prova roda a cada push: o teste monta um projeto pela tag v2.47.2 e salta. O `upgrade` e o `init` param antes de
> escrever quando o pacote está atrás da última publicada, com o conserto para clone e para pasta baixada.
> `roadmap.sh decisoes --na-ficha` lista as decisões escritas nas fichas, e a `sdd-roadmap` (1.10.0) ganha a receita
> para gravá-las no registro, uma por vez e com OK. Páginas "Atualize seu SDD Open" nos dois idiomas, com o texto
> pronto para os alunos (o envio fica com o Roberto).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | UPGRADE_PROJETO_ATRASADO |
| **Date** | 2026-12-14 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_UPGRADE_PROJETO_ATRASADO.md](../features/DEFINE_UPGRADE_PROJETO_ATRASADO.md) |
| **DESIGN** | [DESIGN_UPGRADE_PROJETO_ATRASADO.md](../features/DESIGN_UPGRADE_PROJETO_ATRASADO.md) |
| **Status** | Complete |

revisão do DESIGN: 1 rodada, revisor de contexto fresco (modo `contrato`): 11 notas, 9 aplicadas, 2 rebatidas por escopo.

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 11/11 |
| **Files Created** | 3 (`tests/test_f73_upgrade_atrasado.py`, `docs/pt-BR/atualize-seu-sdd-open.md`, `docs/update-your-sdd-open.md`), mais 8 alterados |
| **Lines of Code** | 714 inserções e 13 remoções em código, testes, skill e docs |
| **Build Time** | 1 sessão (2026-12-14), drive em 2 rodadas de teste final |
| **Tests Passing** | 12 da F73; regressão do upgrade, do init e da fila no AT-009; suíte inteira (4230, 11 pulados) no gate da rodada 2 |
| **Agents Used** | 11 executores (1 por arquivo), 1 revisor de governança, 1 revisor do DESIGN, 2 avaliadores |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | as 2 páginas e o teste novos no `MANIFEST.txt` (commit `17f6bdc8`), antes do gate |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-061 | ✔ tratado | `grep -rnF '1.9.0' tests`: só o pin do próprio `test_f73`; versão, linha de versão e **Abertura** em 1.10.0 (a main já tinha a 1.9.0 da F62 s3); `check-versions.py --base origin/main` VERDE |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-038 | ✔ tratado | 357 linhas (teto 500); `skill-lint.py` válido |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-044 / LM-063 | ✔ tratado | nenhuma pergunta `**…?**` nova; `test_decisoes_lint` OK |
| `tests/test_f73_upgrade_atrasado.py` | LM-001 / LM-002 | ✔ tratado | antes e depois de cada AT com o mesmo comando; 3 sabotagens do DESIGN deixaram o teste vermelho |
| `tests/test_f73_upgrade_atrasado.py` | LM-029 | ✔ tratado | `BASH` do `tests/apoio.py`, nunca `"bash"` solto |
| `tests/test_f73_upgrade_atrasado.py` | LM-073 | ✔ tratado | o AT-001 confere o sha do editado e o conteúdo do `.novo` contra o pacote |
| suíte | LM-031 / LM-070 | ✔ tratado | gate em série, sem editar durante a execução, sob `caffeinate` |
| shell | LM-018 | ✔ tratado | evidência com `[exit=$rc]` por `bash`, nunca `PIPESTATUS` no zsh |

---

## Candidatos ao playbook

nenhum

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `bin/sdd-open.sh`: `pacote_em_dia` no `upgrade` e no `init` | executor-drive | ✅ Complete | - | reusa `versao-nova.sh`; 20 e 30 seguem como hoje |
| 2 | `sdd/bin/roadmap.sh`: `decisoes --na-ficha [<ID>]` | executor-drive | ✅ Complete | - | só lê a branch padrão; exits 0/10/11/64 |
| 3 | `sdd-roadmap`: modo "Decisões que estão nas fichas" | executor-drive + (direct) | ✅ Complete | - | o executor caiu por rede depois de editar; diff revisado e verificado à mão |
| 4 | `docs/pt-BR/fronts-queue.md` | executor-drive | ✅ Complete | - | a frase do `--na-ficha` |
| 5 | `docs/fronts-queue.md` | executor-drive | ✅ Complete | - | idem em inglês |
| 6 | `docs/pt-BR/atualize-seu-sdd-open.md` | executor-drive | ✅ Complete | - | texto pronto de 512 caracteres |
| 7 | `docs/update-your-sdd-open.md` | executor-drive | ✅ Complete | - | idem em inglês |
| 8 | `docs/pt-BR/upgrade.md` | executor-drive | ✅ Complete | - | "Pacote atrasado" e o link da página nova |
| 9 | `docs/upgrade.md` | executor-drive | ✅ Complete | - | "Package behind" |
| 10 | `tests/test_f73_upgrade_atrasado.py` | executor-drive | ✅ Complete | - | AT-001 a AT-008; costura `SDD_F73_TAG` |
| 11 | `MANIFEST.txt` | executor-drive | ✅ Complete | - | 3 linhas novas |
| 12 | merge da `origin/main` (v2.57.0) | (direct) | ✅ Complete | - | achado A1 do avaliador, ciclo 1; `sdd-roadmap` 1.10.0 |
| 13 | revisão externa do código, 3 rodadas | (direct) | ✅ Complete | - | 3 achados aplicados com teste, 3 rebatidos com prova |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 11 arquivos em 4 superfícies (instalador, leitor da fila, skill, docs) |
| Recomendação | drive — um executor novo por linha do manifest |
| Decisão do usuário | pipeline autônomo pedido pelo Roberto, 2026-12-14 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `.agents/skills/sdd-roadmap/SKILL.md` | versão 1.10.0 em vez de 1.9.0: a `origin/main` avançou para a v2.57.0 com a `sdd-roadmap` 1.9.0 da F62 s3 | desvio aprovado (achado A1 do avaliador) | merge `b010f933`; `check-versions --base origin/main` VERDE |
| 3 | `sdd/bin/roadmap.sh` | o leitor do `--na-ficha` tira o comentário só fora de cerca e fecha a cerca pelo mesmo caractere e tamanho (revisão, rodadas 1 e 2) | desvio aprovado | AT-006, 2 testes novos |
| 2 | `sdd/bin/roadmap.sh` | o merge juntou `--na-ficha` e o `fatias` da F62 s3 no uso, no parser e na mensagem de opção | desvio aprovado | AT-006 e `test_f62_fatia` verdes |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f73_upgrade_atrasado.py` | 405 | executor-drive | ✅ | AT-001 a AT-008 |
| `docs/pt-BR/atualize-seu-sdd-open.md` | 68 | executor-drive | ✅ | página para os alunos |
| `docs/update-your-sdd-open.md` | 70 | executor-drive | ✅ | a mesma em inglês |
| `sdd/reports/evidence/UPGRADE_PROJETO_ATRASADO/` | - | (direct) e avaliadores | ✅ | antes e depois de cada AT, gates e sondas dos 2 ciclos |

---

## Verification Results

### Lint

lint: slot vazio

```text
N/A - project.lint_cmd e project.typecheck_cmd vazios (o repositório do pacote não tem sdd/config.yaml)
```

**Status:** ⏭️ Skipped

### Typecheck

```text
N/A - não configurado
```

**Status:** ⏭️ Skipped

### Testes

```text
F73: 12 testes OK (2 da revisão externa). AT-009 (upgrade, init e fila): 13 módulos verdes antes e depois (exit 0). Suíte inteira no gate da rodada 2:
4230 testes OK, 11 pulados (evidence/UPGRADE_PROJETO_ATRASADO/DRIVE-gate-r2.log). check-versions --base origin/main e
publish-gate (G1 a G5) verdes.
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Advisor Ledger

**Consulta:** revisão do DESIGN em contexto fresco (modo `contrato`) · 2026-12-14
**VERDICT do advisor:** 11 notas; 9 APLICADA, 2 REBATIDA_ESCOPO (DESIGN 1.1)
**Ledger:** a tabela completa está no Advisor Ledger do [DESIGN](../features/DESIGN_UPGRADE_PROJETO_ATRASADO.md)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1 | AT-002 passava com "sem remoto origin" e a fila não vinha da v2.47 | HIGH | APLICADA | AT-002 com origin e fila do gravador da v2.47.2 |
| 2 | AT-003: o ramo "falha no CI" nunca rodava; init velho que falha virava skip | MEDIUM | APLICADA | costura `SDD_F73_TAG`; `AVAL-c2-at003.log` |
| 3 | AT-004 sem critério para os consertos; âncora da sabotagem repetida | MEDIUM | APLICADA | AT-004 com dry-run, bytes e os 2 consertos |
| 4 | AT-005 sem base de comparação | MEDIUM | APLICADA | igual à execução desligada, mais 1 linha |
| 5 | AT-006: CRLF, cerca, marcador só com comentário, `<ID>` sem ficha | LOW | APLICADA | `AVAL-c2-na-ficha.log` |
| 6 | 2º bloco bash de atualizar no `upgrade.md` reprova o `test_f55` | MEDIUM | APLICADA | conserto em texto corrido |
| 7 | ensaio da RDD grava número do privado no Open | MEDIUM | REBATIDA_ESCOPO | perguntado ao Roberto: DEC-5, relatório fora do Open |
| 8 | `doctor_versao` usa `.git` | LOW | REBATIDA_ESCOPO | o doctor não muda nesta frente |
| 9 | contagem do registro por linhas cruas | LOW | APLICADA | `dec.ler` |
| 10 | contagem "por frente" × "por frente com item" | LOW | APLICADA | DEFINE alinhado |
| 11 | âncora inglesa do link | LOW | APLICADA | `#the-commands` |

**Revisão externa do código:** `sdd/bin/adversarial-review.sh`, revisor `codex` (gpt-6.1-sol), auditor
`openrouter:deepseek/deepseek-v4-flash`, 3 rodadas; 2º revisor dispensado nas 3 (sem superfície de risco). Ledger:
`sdd/reviews/LEDGER_REVISAO_UPGRADE_PROJETO_ATRASADO.md`. Última rodada sobre o código final: `EXTERNAL_REVIEW_20261214-190150`
(`--conferir`: CONFERE).

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1 | R1: "## " em comentário de várias linhas acabava a seção do `--na-ficha` | MED | APLICADA | `test_at006_titulo_em_comentario_e_cerca_maior_nao_cortam_a_secao`, vermelho antes (`REVISAO-R1-R2.antes.log`) |
| 1 | R2: cerca de 4 crases fechava com 3 | MED | APLICADA | o mesmo teste |
| 2 | R1: no `init`, a linha do doctor difere entre a desligada pelo config e pela variável | MED | REBATIDA_EVIDENCIA | a linha é do doctor, anterior à F73; o `pacote_em_dia` é calado nos dois; o auditor discordou |
| 2 | N1 (auditor): comentário dentro de bloco de código saía do item | MED | APLICADA | `test_at006_comentario_dentro_da_cerca_fica_no_item`, vermelho antes (`REVISAO-R2-N1.antes.log`) |
| 3 | N1 (auditor): o clone do teste sem `origin` viraria pasta | HIGH | REBATIDA_EVIDENCIA | `raiz_de_clone` não olha o `origin`; `AT-004.log` exit 0 |
| 3 | N2 (auditor): a variável em 1 passaria por cima do config | MED | REBATIDA_EVIDENCIA | `versao-nova.sh:48` só desliga com 0; `AT-005.log` exit 0 |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| G14 (dado pessoal no `--por`) | aplicado | a receita pede o primeiro nome ou o papel (AT-007) |
| dado do privado | aplicado | DEC-5: o ensaio da RDD ficou fora do repositório; nenhum conteúdo, dado de aluno ou número da RDD no Open |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | avaliador, ciclo 1: NEEDS_WORK porque a `origin/main` avançou para a v2.57.0 durante o build (conflitos em `roadmap.sh` e `fronts-queue.md` pt-BR; `sdd-roadmap` 1.9.0 já usada) | merge, `sdd-roadmap` 1.10.0, gate de novo; ciclo 2 PASS | 1 gate a mais |
| 2 | o executor da tarefa 3 caiu por erro de rede depois de editar | diff revisado, lint e 199 testes da fila rodados à mão, commit | pequeno |
| 3 | AT-001 a AT-003 já passavam antes da frente: o salto da v2.47.2 já funcionava (medido no Brainstorm); o `report-lint` os acusou como comportamento novo sem vermelho antes | DEC-6 (Roberto): reclassificados como non-regression no DEFINE 1.2, sem mudar o que conferem; o antes verde é exigido e está gravado | pergunta ao Roberto |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| `sdd-roadmap` 1.10.0 em vez de 1.9.0 | a main já usava a 1.9.0 | nenhum além da versão |
| AT-001 a AT-003 como non-regression (DEFINE 1.2) | DEC-6: já valiam antes | a prova a cada push é a entrega |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto é o próprio pacote: scripts, skills e docs)
**Contrato de aceite:** revisão do DESIGN em contexto fresco, modo `contrato` (Advisor Ledger acima)
**Veredito do avaliador (C1):** ciclo 1 NEEDS_WORK (base atrasada, `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-1615.md`); ciclo 2 **PASS**, 9/9 ATs, 3 observações sem bloqueio (`sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md`)

avaliador: PASS (ciclo 2) · sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md · 3 achados (observações)

Observações abertas (não bloqueiam): O1, linha de cerca de código vira item no `--na-ficha` e a pessoa recusa na
receita; O2, no `init` com `open.check_updates: false` a linha do doctor diz a origem da desligada; O3, se o
editado for o próprio `roadmap.sh`, o `decisoes` só existe depois de mesclar o `.novo`.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | Non-regression (já valia antes da F73; a frente o prova a cada push, DEC-6): **When** a pessoa roda `bash <pacote atual>/bin/sdd-open.sh upgrade --yes` num projeto instalado pelo `init` da tag v2.47.2 e com um arquivo do pacote editado que o pacote mudou depois, the system **shall** trocar todo instalável não editado pela versão do pacote, deixar o editado byte a byte como estava com `sdd/upgrade/<versão>/<arquivo>.novo` e `.diff` ao lado, gravar `versao: <versão do pacote>` em `sdd/open-instalado.txt`, terminar em `RESULTADO: ATUALIZADO, 1 PARA MESCLAR` e não criar commit nem pôr arquivo no índice | `evidence/UPGRADE_PROJETO_ATRASADO/AT-001.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-001.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-002 | Non-regression (já valia antes da F73; a frente o prova a cada push, DEC-6): **When** o salto do AT-001 termina num projeto com remoto `origin` cuja fila foi criada **antes** do upgrade pelo gravador da v2.47.2 (`criar` e `incluir`), the system **shall** responder a `roadmap-gravar.sh decisao` sem argumentos com exit 64 e o texto `decisao pede o <ID> da frente e --texto` (sem `verbo desconhecido` nem `remoto origin`), `decisao F1 --texto <t> --push` **shall** gravar `sdd/decisoes/F1.md` no remoto, e `roadmap.sh decisoes --checar` sobre esse arquivo **shall** sair 0 | `evidence/UPGRADE_PROJETO_ATRASADO/AT-002.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-002.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-003 | Non-regression (já valia antes da F73; a frente o prova a cada push, DEC-6): **Where** o teste roda no CI (`GITHUB_ACTIONS=true`), the system **shall** montar o projeto a partir da tag v2.47.2 do próprio clone (`git archive`) a cada execução e, **if** a tag falta ou o `init` da v2.47.2 sai ≠ 0, **then** **shall** falhar, nunca pular; fora do CI, sem a tag, **shall** pular dizendo o motivo | `evidence/UPGRADE_PROJETO_ATRASADO/AT-003.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-003.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-004 | **If** o `versao-nova.sh` do pacote diz que saiu uma versão maior que a do pacote (exit 10), **then** `upgrade` e `init`, também com `--dry-run`, **shall** sair 64 sem mudar nenhum byte do projeto (arquivos, `.git/config`, índice), com a versão do pacote e a publicada; com o pacote na raiz de um clone, o conserto **shall** dizer `checkout publicada`; com uma pasta, **shall** dizer o endereço `<Releases>/tag/<v>` | `evidence/UPGRADE_PROJETO_ATRASADO/AT-004.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-004.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-005 | **If** a consulta não confere (exit 20: sem rede, teto, recusa), **then** `upgrade` e `init` **shall** imprimir exatamente uma linha `ℹ️  versão do pacote: não conferida — …` e terminar com o mesmo exit e a mesma foto do projeto da execução com `SDD_OPEN_CHECK_UPDATES=0`; e, **where** a checagem está desligada (exit 30, pela variável ou por `open.check_updates: false`), **shall** dar a mesma saída dessa execução | `evidence/UPGRADE_PROJETO_ATRASADO/AT-005.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-005.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-006 | **When** a pessoa roda `roadmap.sh decisoes --na-ficha [<ID>]`, the system **shall** imprimir `<ID> · <k> · <texto>` para cada parágrafo ou marcador não vazio de `## Decisões` das fichas da branch padrão (fora dos comentários HTML, com CRLF lido como LF, sem cortar a seção num `## ` dentro de cerca de código, sem marcador que só tinha comentário) e, por frente com item, `<ID>: <n> decisão(ões) no registro sdd/decisoes/<ID>.md`; **shall** sair 0 com item, 10 sem item, 11 sem fila ou com a `<ID>` sem ficha, e 64 com `<ID>` fora do molde; e **shall** deixar a pasta de trabalho e o git sem mudança | `evidence/UPGRADE_PROJETO_ATRASADO/AT-006.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-006.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-007 | The system **shall** documentar na `sdd-roadmap` o modo "Decisões que estão nas fichas": o leitor, o que já está no registro não é proposto de novo, uma decisão por vez, a linha mostrada sem `--push` antes do OK, `--decidida --por` só quando a ficha diz quem decidiu, com o primeiro nome ou o papel (nunca o nome completo de terceiro), e nunca editar nem apagar o texto da ficha | `evidence/UPGRADE_PROJETO_ATRASADO/AT-007.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-007.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-008 | The system **shall** ter `docs/update-your-sdd-open.md` e `docs/pt-BR/atualize-seu-sdd-open.md`, ligadas entre si e a partir de `upgrade.md` nos dois idiomas, com os comandos do upgrade, o caso anterior à v2.55.0, o pacote atrasado e um texto pronto para avisar os alunos de até 600 caracteres | `evidence/UPGRADE_PROJETO_ATRASADO/AT-008.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-008.log` · `sdd/reviews/AVALIACAO_UPGRADE_PROJETO_ATRASADO_20261214-2056.md` |
| AT-009 | The system **shall continue to** passar as suítes existentes do upgrade (`test_f22_*`, `test_f51_*`, `test_f55_*`), do init (`test_sdd_open.py`) e da fila (`test_f33*`, `test_f38*`, `test_f62*`) sem mudar o que elas conferem | `evidence/UPGRADE_PROJETO_ATRASADO/AT-009.antes.log` | true | `evidence/UPGRADE_PROJETO_ATRASADO/AT-009.log` · `evidence/UPGRADE_PROJETO_ATRASADO/DRIVE-gate-r2.log` |

**Verify Gate (`sdd-drive.sh verificar`):** GATE VERDE na rodada 2, sobre `b010f933` · `evidence/UPGRADE_PROJETO_ATRASADO/DRIVE-gate-r2.log`
**Verify Gate da release (`verify-gate.sh --strict`, código final):** exit 0, 4232 testes, 11 pulados, sobre `5f4ae85c` · `evidence/UPGRADE_PROJETO_ATRASADO/GATE.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| desempenho | N.A. (o DEFINE marca N.A.) | a consulta de versão tem teto de 5 s, já do `versao-nova.sh` | ✅ |

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: PASS no ciclo 2
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` — F73, projeto atrasado chega à versão atual. Depois da publicação, o upgrade de verdade
da RDD é outra sessão, numa worktree da RDD, com o prompt abaixo.

### Prompt da sessão de upgrade da RDD

```text
Sessão de upgrade da RDD para a versão atual do SDD Open (F73). Abra numa worktree nova da RDD, nunca no espelho
read-only ~/RDD/Wordpress.

1. Atualize o clone do pacote: git -C <pasta do sdd-open> fetch --tags && git -C <pasta do sdd-open> checkout publicada
   && git -C <pasta do sdd-open> pull. Confira que a versão é a publicada depois da F73.
2. Na worktree da RDD, rode bash <pasta do sdd-open>/bin/sdd-open.sh upgrade --dry-run e leia o plano: quantos trocados,
   quantos ficam ao lado (editados por nós) e se há algo para mesclar.
3. Rode o upgrade de verdade (sem --dry-run). Ele não faz commit. Se algum arquivo ficou ao lado
   (sdd/upgrade/<versão>/*.novo e .diff), mescle um por um com a pessoa, mostrando o diff.
4. Confira: bash sdd/bin/roadmap-gravar.sh decisao (sem argumentos) tem de mostrar o uso, não "verbo desconhecido";
   bash sdd/bin/roadmap.sh decisoes --checar sobre um registro existente sai 0.
5. Rode bash sdd/bin/roadmap.sh decisoes --na-ficha e siga a receita "Decisões que estão nas fichas" da sdd-roadmap:
   uma decisão por vez, a linha sem --push primeiro, e o OK da pessoa antes de gravar com --push. Em --por, só o
   primeiro nome ou o papel. Linhas que não são decisão (cerca de código, por exemplo) são recusadas, não gravadas.
6. Rode a suíte/CI da RDD. Commit do upgrade numa branch, com a lista de arquivos trocados; a pessoa decide o merge.
Nada de push para a main, tag ou envio aos alunos sem o OK da pessoa.
```
