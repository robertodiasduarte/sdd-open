# DEFINE: F33 S3 — o quadro e a ligação com fora

> A fila de frentes ganha uma visão de quadro (Depois · Próximo · Em andamento · Publicado), uma saída em JSON que
> outro programa lê, um slot para o projeto mandar esse JSON para fora no fim de três skills e a chave `apetite`.
> De quebra, a fatia aberta numa worktree nova deixa de aparecer como "Release" e passa a pedir o Brainstorm.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S3_ROADMAP_QUADRO (frente F33, `slice_id: s3`) |
| **Date** | 2026-11-29 |
| **Author** | Roberto Dias Duarte, com a `sdd-define` v2.9.1 (modo autônomo, pedido do Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Fatia** | S3, a última do Anexo B do `ESCOPO_F33_ROADMAP.md`; com ela a frente F33 encerra |

Entrada: `sdd/features/BRAINSTORM_F33S3_ROADMAP_QUADRO.md`, sobre o Anexo B (K1 a K4, K7, K8) de
`sdd/features/ESCOPO_F33_ROADMAP.md`. Valem sem reabrir D1–D9, G1–G4, M1–M3, V1, P1–P12 da F33 e K5, K6, S2-D1 a
S2-D6 da S2.

---

## Problem Statement

A fila de frentes só aparece como lista, só para quem está no terminal: não há visão de quadro, nenhuma saída que
outro programa leia, nenhum jeito de o projeto mandar o quadro para fora (a plataforma de ensino, frente própria no
privado) e o apetite (quanto tempo se aceita gastar numa frente) não cabe na fila. Além disso, a fatia aberta numa
worktree nova aparece como `Release` e o `proximo` manda rodar a `/sdd-new-session`, que abriria a worktree que já
existe.

### O que foi medido (2026-11-29)

- `roadmap.sh estado` no Open: 0,58 s (4 frentes). `tests/test_f33_roadmap.py` 42 testes, `test_f33s2_…` 37.
- O leitor recusa chave desconhecida (`CHAVES`, 6 chaves); o `proxima_acao()` monta `git worktree remove <caminho
  absoluto>`; o `estado --fila` imprime o caminho do arquivo de ensaio.
- `sdd-new-session` 449 linhas, `sdd-release` 463, `sdd-handoff` 197, `sdd-roadmap` 174 (teto 500).
- Achado da abertura: nesta worktree, antes de a feature da S3 entrar na fila (`6c989f7`), o `proximo` dizia
  "próxima ação: S3 (…) · na worktree f33-s3-roadmap → /sdd-new-session".

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Roberto, no Open e no privado | Mantenedor; dono da plataforma de ensino | Quer o quadro e um JSON estável para a plataforma, sem o Open conhecer a plataforma |
| Aluno com várias frentes | Usuário do pacote | Aprende Kanban pessoal e apetite pelo ebook; a ferramenta não mostra nenhum dos dois |
| Aluno com uma feature | Usuário do pacote | Não pode pagar nada: sem fila e sem slot, nada muda (P11) |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `roadmap.sh quadro`, o mesmo cálculo do `estado` em 4 colunas, com a fronteira do K8 |
| **MUST** | `--json` no `estado` e no `quadro`: um documento só, `"formato": 1`, sem caminho nem nome de máquina |
| **MUST** | `sdd/bin/roadmap-publicar.sh` e o slot `roadmap.publicar_cmd` (vazio por padrão), chamado no fim da `sdd-new-session`, da `sdd-release` e da `sdd-handoff`, sem nunca parar quem chama |
| **MUST** | Chave `apetite` na fila (leitor, gravador, saídas), no formato 1 (decisão do Roberto) |
| **MUST** | A fatia aberta sem documento dá Brainstorm, nos dois jeitos de fatia (D1) |
| **SHOULD** | Docs EN e pt-BR (`fronts-queue.md`), contrato no `WORKFLOW_CONTRACTS.yaml`, `config.example.yaml`, convenções de saída |

---

## Success Criteria

- [ ] No Open, `roadmap.sh quadro` e `quadro --json` saem `0` em menos de 2 s cada, e o JSON passa por
      `python3 -m json.tool` (evidência em `sdd/reports/evidence/F33S3_ROADMAP_QUADRO/`).
- [ ] O `roadmap-publicar.sh` com um comando que nunca termina volta em no máximo 65 s, com uma linha de aviso.
- [ ] Suíte inteira verde no Python 3.9 e no CI (macOS, Linux, Windows) e o publish-gate sobre o pacote montado.

---

## Acceptance Tests

> **Termos.** *Leitor* = `bash sdd/bin/roadmap.sh`; *publicador* = `bash sdd/bin/roadmap-publicar.sh`; *gravador* =
> `bash sdd/bin/roadmap-gravar.sh`. *Padrão*, *fila*, *candidata* e os estados (`aberta`, `sem começar`,
> `encerrada`) como na S1 e na S2. *Colunas*: **Depois** = frentes sem começar que não são a do `proximo`;
> **Próximo** = a frente do `proximo`, se ela ainda não começou (K8); **Em andamento** = abertas; **Publicado** =
> encerradas e não descartadas; descartadas ficam fora das colunas. *Apetite* = `- apetite: <N> h`,
> `- apetite: até AAAA-MM-DD` ou `- apetite: <N> h até AAAA-MM-DD`, com N inteiro de 1 a 9999. Exit codes: `0` ok ·
> `2` reprovou · `10` nada a fazer · `11` pulado · `20` bloqueado (no publicador: não publicado) · `64` uso.

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o leitor roda `quadro`, ele **shall** imprimir as seções DEPOIS, PRÓXIMO, EM ANDAMENTO e PUBLICADO nessa ordem, cada uma com a contagem e as frentes na ordem da fila, nas colunas dos Termos, com ▶ na frente do `proximo`, as descartadas numa linha "Descartadas:" e cada frente no estado que o `estado` dá a ela; com fila sem frentes, malformada ou ausente, **shall** sair como o `estado` (`10`, `2`, `11`) (K1, K8) | test |
| AT-002 | Event-driven | **When** o leitor roda `estado --json` ou `quadro --json`, o stdout **shall** ser só um documento JSON com `"formato": 1`, o `"comando"`, a fila lida (ref, commit, data), o corte, o `proximo` (id, ação, nota) e, por frente na ordem da fila, id, nome, posição, estado, coluna, fase, features, dependências, espera, branch, onde, último movimento (data ISO), fatias, próxima, por que, decisão e apetite; os dois documentos **shall** ser iguais fora o `"comando"`, e a linha `RESULTADO:` **shall** ir para o stderr (K2) | test |
| AT-003 | Unwanted | **If** a fila está ausente, malformada ou é de ensaio (`--fila`), ou o repositório está numa pasta com o nome da pessoa, **then** o JSON **shall not** conter caminho absoluto, a pasta pessoal, o nome da máquina, o `user.name`/`user.email` do git nem comando montado; sem fila ou com fila malformada, o stdout **shall** ficar vazio e o exit **shall** ser o mesmo do texto (`11`, `2`); um teste de formato **shall** fixar o conjunto de campos, que só cresce (K2) | test |
| AT-004 | Where | **Where** o `sdd/config.yaml` tem `roadmap.publicar_cmd` preenchido e a fila existe, o publicador **shall** rodar o comando uma vez, por `bash -c` na raiz do repositório, com o JSON do `quadro` no stdin, e sair `0` com uma linha "publicado" quando o comando sai `0`; a saída do comando não é repetida (K3) | test |
| AT-005 | Unwanted | **If** o slot está vazio, ausente ou sem `sdd/config.yaml`, ou o projeto não tem fila ou a fila não tem frentes, **then** o publicador **shall** sair `11` sem rodar nada e sem frase além do `RESULTADO:`; **if** o comando sai diferente de `0`, não existe, passa de 60 s ou a fila está malformada, **then** o publicador **shall** imprimir uma só linha de aviso, que **shall not** repetir o texto do comando nem a saída dele (onde um token apareceria), e sair `20`, matando o comando que passou do teto (K3, G16) | test |
| AT-006 | Where | **Where** o projeto tem `sdd/bin/roadmap-publicar.sh`, a `sdd-new-session` (depois do Abrir frente), a `sdd-release` (item 18, depois do `proximo`) e a `sdd-handoff` (3b, pulando quando chamada pela release) **shall** chamá-lo, com `11` ⇒ nada e `20` ⇒ a linha de aviso, nunca parando; a `sdd-roadmap` **shall** gravar a feature nova junto com o `branch:` ao abrir frente existente; o starter gerado **shall not** citar o publicador nem o roadmap (K4, P11) | test |
| AT-007 | Event-driven | **When** uma frente tem `- apetite:` no molde dos Termos, o `estado` e o `quadro` **shall** mostrá-lo na linha da frente e o JSON **shall** trazer horas e data separadas; **if** o valor está fora do molde (N zero, data que não existe, texto livre) ou repetido, **then** o leitor **shall** reprovar com a linha e o conserto; a chave desconhecida **shall** dizer que a fila pode ser de uma versão mais nova do pacote (K7) | test |
| AT-008 | Event-driven | **When** o gravador roda `incluir … --apetite <valor>` ou `editar <ID> --apetite <valor>`, a fila **shall** ganhar a linha `- apetite:` (no `incluir`, na ordem das chaves; no `editar`, trocada no lugar ou acrescentada no fim do bloco, como as outras chaves), `--apetite ""` **shall** apagá-la, e valor fora do molde **shall** sair `2` pelo leitor, sem push (K7) | test |
| AT-009 | State-driven | **While** uma frente está aberta numa branch com commits fora da padrão e nascida depois do último ledger da frente (o ledger existe na base comum com a padrão), o leitor **shall** tomar a fase do documento de fase mais avançado que a branch acrescentou ou mudou desde a base, entre as features da frente; sem nenhum, o `proximo` **shall** dar a ação Brainstorm com `/sdd-brainstorm`; a branch que produziu o último ledger (ledger ausente na base) **shall continue to** dar a ação de antes, nos dois jeitos de fatia (achado da abertura) | test |
| AT-010 | Non-regression | The system **shall continue to** passar os testes da S1 e da S2 (`tests/test_f33_roadmap.py`, `tests/test_f33s2_roadmap_ligacao.py`), a suíte inteira, o `test_gerar_starter`, o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado, que **shall** conter `sdd/bin/roadmap-publicar.sh` e **shall not** conter `sdd/ROADMAP.md` | test |

**Padrões considerados:**
- **While:** AT-009 (fatia aberta numa branch nascida depois do último ledger).
- **If–Then:** AT-003 (dado do computador no JSON), AT-005 (slot vazio, comando que falha ou trava), AT-007 (apetite fora do molde).
- **Where:** AT-004 (slot preenchido), AT-006 (projeto com o publicador).

---

## Clarifications

### Session 2026-11-29

Roberto decidiu K7 (chave `apetite` no formato 1), mandou gravar a feature da S3 na fila (`6c989f7`) e vai
recarregar a OpenRouter. O resto foi resolvido pela evidência (BRAINSTORM, perguntas 1 a 8):

- [x] C1 (UX) Colunas lado a lado? → não: seções verticais na ordem do Kanban (largura do terminal, leitor de tela).
      Integrado no AT-001.
- [x] C2 (terminologia) Descartada vai para Publicado? → não: fora das colunas, na linha "Descartadas:"; no JSON,
      `"coluna": "descartada"`. Integrado nos Termos.
- [x] C3 (dados) O JSON leva o comando da próxima ação? → não: o de fechar worktree tem o caminho absoluto; vai só a
      ação em palavras. Integrado no AT-003.
- [x] C4 (integrações) O slot pelo `slot.sh`? → não: script próprio (contrato de smoke lá; "só leitura, sem rede"
      no leitor). Integrado no AT-004.
- [x] C5 (NFR) Teto do comando do slot? → 60 s; ao passar, o processo é morto e o aviso sai (critério de sucesso).
- [x] C6 (edge cases) Fila malformada na hora de publicar? → aviso e `20`, sem rodar o comando. Integrado no AT-005.
- [x] C7 (dados) Apetite com horas e data: molde fechado (`N h`, `até AAAA-MM-DD`, os dois); "ate" sem acento também
      vale (teclado sem acento); nada é calculado (sem "vencido", adendo 2). Integrado no AT-007.
- [x] C8 (escopo) O achado (e) é desta fatia? → sim, no leitor (cobre os dois jeitos de fatia) e no texto do Abrir
      frente da `sdd-roadmap`. Integrado no AT-009 e no AT-006.
- [x] C9 (sinal de conclusão) Encerrar a F33 é AT? → não: depois da Release conferida, com OK de push próprio.

### Session 2026-11-29 (governança)

- [x] (governança) revisor fresco: REVISADO, 0 lacunas, 19 N.A.; G16 (segredos) na 2ª camada — aplicado por esta sessão
      como regra barata: a linha do publicador nunca repete o comando nem a saída dele, e o doc manda o token vir de
      variável de ambiente, nunca escrito no `sdd/config.yaml` (AT-004, AT-005)

### Segurança

- S1 aplicado (o mesmo do G16): segredo no comando do slot não aparece na saída do publicador (AT-005). Sem login,
  rota pública, upload, IA nem banco; o Open não traz endereço nem comando; o comando roda por `bash -c` com o
  texto do `sdd/config.yaml` do próprio projeto, como os slots de smoke.

### Desempenho

- N.A. — sem banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f33s3_roadmap_quadro.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/roadmap-publicar.sh && test ! -e $P/sdd/ROADMAP.md && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f33*.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_gerar_starter*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

AT-001 a AT-009 ficam em `tests/test_f33s3_roadmap_quadro.py` (repositórios git e bare temporários como fixture,
contagem por AT, F31); a S3 muda o `roadmap.sh` e o `roadmap-gravar.sh`, e os testes da S1 e da S2 rodam junto
(AT-010). O `test -f` vem antes do `discover` (LM-058). O pacote vem do `HEAD`: o gate roda depois do commit.

---

## Out of Scope

- A plataforma (edge que recebe o JSON, tabela, tela "Meu quadro", visão do mentor): frente própria no privado.
- Filtro de campos no publicador; carimbo de hora no JSON; quadro em HTML; publicar a cada gravação da fila.
- Apetite vencido ou alerta por data; limite de frentes abertas; coluna "Parada" (G2, D6, adendo 2).
- O YAGNI da F33; a F34 e a F35.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 + python3 stdlib; suíte no Windows; `print` de teste só com cp1252 | molde do `roadmap.sh` |
| Technical | O `roadmap.sh` continua só leitura e sem rede (contrato e AT-009 da S1) | o publicador é outro script |
| Technical | Teto de 500 linhas por `SKILL.md` (LM-038); skills do starter não citam `sdd/bin/` (LM-035) | uma frase por skill; trocas da S2 estendidas |
| Technical | Versão de cada skill tocada sobe; script novo no `MANIFEST.txt` (LM-037) | mesmo commit |
| Technical | Caminho entre crases no `WORKFLOW_CONTRACTS.yaml` existe no repositório (test_f12_textos) | contrato novo |
| Data | Repositório público; do privado só contagens | evidência do privado fora do git |
| Process | Versão minor `v2.33.0` (comando e script novos), tag no push atômico | release |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap.sh` (quadro, `--json`, apetite, achado e), `sdd/bin/roadmap-gravar.sh` (`--apetite`), `sdd/bin/roadmap-publicar.sh` (novo), skills `sdd-new-session`, `sdd-release`, `sdd-handoff`, `sdd-roadmap`, `scripts/starter/trocas/`, `sdd/config.example.yaml`, `docs/fronts-queue.md` (EN e pt-BR), `docs/cli-conventions.md`, `sdd/WORKFLOW_CONTRACTS.yaml`, `sdd/templates/ROADMAP_TEMPLATE.md`, `MANIFEST.txt`, testes | Pacote do método |
| **KB Domains** | nenhum | O repositório não tem `sdd/kb/` (a `sdd-kb` cria uma base) |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | Scripts e skills do método; nenhum prompt de produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir`, 2026-11-29 |
| **Governança** | GOVERNANCA_REVIEW_F33S3_ROADMAP_QUADRO.md · 0 aplicadas · 0 recusadas · 0 adiadas (G16 da 2ª camada aplicado no AT-005) | revisor fresco, 2026-11-29 |
| **Segurança** | 1 aplicado (S1: segredo do slot fora da saída, AT-005) · 0 recusados · 0 adiados | 2026-11-29 |
| **Desempenho** | N.A. — sem banco | 2026-11-29 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Matar o grupo de processos do comando que passou do teto funciona no Git Bash do Windows | o publicador pode deixar um processo órfão só no Windows | [ ] CI Windows |
| A-002 | Quem consome o JSON tolera campo novo (contrato "só acréscimo") | consumidor estrito quebra numa versão futura | [x] escrito no contrato e no doc |
| A-003 | Ninguém lê a fila do Open com o pacote anterior à `v2.33.0` depois que ela ganhar `apetite` | a worktree velha reprova a fila até ser atualizada | [ ] — (a mensagem nova diz o conserto) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Medido, com o achado reproduzido |
| Users | 2 | Plataforma ainda não existe (frente do privado) |
| Goals | 3 | Priorizados |
| Success | 3 | Tempos e JSON válido |
| Scope | 3 | Plataforma fora |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-11-29 | build | AT-005: fila sem frentes também sai 11 (revisão D1, N2) |
| 1.0 | 2026-11-29 | sdd-define | Versão inicial, a partir do brainstorm; fatia S3 |

---

## Next Step

`/sdd-design sdd/features/DEFINE_F33S3_ROADMAP_QUADRO.md`
(UX review não se aplica: saída de terminal e texto de skill, sem interface visual.)
