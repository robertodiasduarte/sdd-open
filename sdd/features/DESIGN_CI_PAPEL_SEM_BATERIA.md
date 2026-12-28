# DESIGN: CI_PAPEL_SEM_BATERIA

> Um job curto de entrada no `publish-gate.yml` lê o push inteiro e decide se ele é só papel da fila. A varredura dos
> documentos vira um job próprio, que roda sempre. Os três jobs de teste só são pulados com entrada verde e `sim`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_PAPEL_SEM_BATERIA |
| **Date** | 2026-12-28 |
| **Author** | design-agent (frente F104, pipeline autônomo) |
| **DEFINE** | [DEFINE_CI_PAPEL_SEM_BATERIA.md](./DEFINE_CI_PAPEL_SEM_BATERIA.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 push na main · pull_request · workflow_dispatch
   ├─► documentos: docs-varredura.sh .            (sempre, sem needs e sem if)
   └─► entrada: scripts/papel-sem-bateria.py
          evento é push?                      não ► pular=nao
          before é commit e ancestral?        não ► pular=nao
          todos os commits de before..sha
          só criam ou alteram papel da lista? não ► pular=nao
                                              sim ► pular=sim + aviso
             ▼
       gate · testes-macos · testes-windows (16)
          rodam, salvo push com entrada verde e pular == 'sim'
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Job `entrada` | roda o programa e expõe `pular`; só `contents: read` | GitHub Actions |
| `scripts/papel-sem-bateria.py` | lista os arquivos de cada commit do push e decide; na dúvida, `pular=nao` | Python 3.9 stdlib, `git` |
| Job `documentos` | a varredura que hoje é um passo do job `gate` | `sdd/bin/docs-varredura.sh`, gitleaks |
| `tests/test_f104_papel_sem_bateria.py` | executa o programa e a varredura, e simula a cadeia de jobs | `unittest` + `tests/apoio.py` |

---

## Key Decisions

### Decision 1: Job de entrada, no molde da F97

| **Status** | Accepted | · | **Date** | 2026-12-28 |

**Context:** A decisão precisa sair antes de as 18 máquinas serem pedidas, e nunca pode pular por engano.

**Premissas:** - um job vermelho ou pulado faz pular quem depende dele, salvo `if` com função de status — origem: documentado `sdd/archive/CI_UMA_BATERIA/DEFINE_CI_UMA_BATERIA.md` §Assumptions A-002 · estado: conferida

**Choice:** `gate`, `testes-macos` e `testes-windows` ganham `needs: entrada` e
`if: ${{ !cancelled() && (github.event_name != 'push' || needs.entrada.result != 'success' || needs.entrada.outputs.pular != 'sim') }}`.

**Rationale:** Só `sim`, de uma entrada verde, num push, pula. O `github.event_name != 'push'` está na condição, e não só
no programa: um defeito nele não alcança o pull request nem o disparo manual.

**Alternatives Rejected:** 1. `paths-ignore` — a varredura dos documentos deixaria de rodar. · 2. `cancel-in-progress` —
um push de papel cancelaria a bateria de um commit de código. · 3. Um passo em cada job — pediria as 18 máquinas para
depois parar. · 4. Outro workflow só para o papel — duas listas de caminhos para manter iguais.

**Consequences:** Todo push ganha um job curto. Um defeito no próprio programa pode pular a bateria do push que o traz:
quem o segura é o Verify Gate, antes do push, e as sabotagens dos testes.

### Decision 2: Todos os commits do push, um a um

| **Status** | Accepted | · | **Date** | 2026-12-28 |

**Context:** O push pode trazer vários commits, e a diferença entre as pontas esconde código que um commit põe e outro tira.

**Premissas:** - `github.event.before` é a ponta anterior da branch — origem: documentado `https://docs.github.com/webhooks/webhook-events-and-payloads#push` · estado: pendente (prova real no encerramento; errada, cai na dúvida)

**Choice:** `git merge-base --is-ancestor <before> <sha>`; depois `git rev-list <before>..<sha>` alimenta
`git diff-tree --stdin -r -m --root --no-commit-id --no-renames
--ignore-submodules=none --raw -z`. Todo registro precisa ser `A` ou `M`, com modo
novo `100644` e caminho da lista. Nenhum registro, ou qualquer falha, é dúvida.

**Rationale:** São comandos de base do git: não seguem a configuração de quem roda, e o `-z` aguenta qualquer nome. Sem
detecção de renomeação, código renomeado para papel aparece como apagado e criado. O ancestral barra o push forçado
mesmo quando o commit antigo ainda está no clone. Com `-m`, um merge mostra a diferença para cada pai.

**Alternatives Rejected:** 1. `git diff before..sha` — não vê o que foi posto e tirado. · 2. A lista de arquivos do evento
— vem cortada em push grande. · 3. A API do GitHub — rede e permissão a mais, sem ganho.

**Consequences:** Merge de uma branch antiga só de papel roda a bateria, porque o segundo pai mostra o código da main. O
gravador faz commit linear sobre a main e não cai nisso.

### Decision 3: Lista de permissão pequena, com a exceção escrita

| **Status** | Accepted | · | **Date** | 2026-12-28 |

**Context:** Papel só é neutro se nenhum teste o lê e se ele não vai no pacote.

**Premissas:** - fora as exceções, o `test_f17_textos.py` e o `test_seguranca_catalogo.py`, nenhum teste depende do texto da lista — origem: dados: suíte inteira num clone com os papéis trocados e as leituras registradas, `sdd/reports/evidence/CI_PAPEL_SEM_BATERIA/MEDIDA-A002.log` · estado: conferida

**Choice:** `sdd/ROADMAP.md`, `sdd/TESE.md` e `sdd/(frentes|contas|fatias|decisoes|apontamentos|investigacoes|anexos)/**.md`,
menos, em qualquer caixa, `sdd/anexos/F87/gabarito-positivos-s2.md` e todo `DEFINE_*.md`, que o `test_f87_revisoes_automaticas.py` mede em
qualquer pasta de `sdd/`. O `test_f17_textos.py` e o `test_seguranca_catalogo.py` liam o repositório inteiro e passam a ler
só o que está no `MANIFEST.txt`, que é o que eles prometem (o pacote).

**Rationale:** São os lugares que o `roadmap-gravar.sh` escreve. Um teste confere que nenhum caminho da lista vai no
pacote (`git check-attr export-ignore` e `MANIFEST.txt`) e que nenhum teste cita papel da lista pela raiz do repositório.

**Alternatives Rejected:** 1. Tudo o que tem `export-ignore` — há testes que leem DEFINE, DESIGN, relatórios e preços. ·
2. Tirar da lista a pasta `sdd/anexos/F87/` inteira — só um arquivo dela é lido, e o teste acusa outro que apareça.

**Consequences:** Um teste novo que leia papel por varredura de pasta, sem citar o caminho, escapa da conferência. O
prejuízo é limitado: o teste novo é código, roda contra o papel do dia, e o push de código seguinte o roda de novo.

### Decision 4: A varredura num job próprio

| **Status** | Accepted | · | **Date** | 2026-12-28 |

**Context:** Ela é a única conferência do CI sobre o papel, e hoje é um passo do job que será pulado.

**Premissas:** nenhuma

**Choice:** O job `documentos`, sem `needs` e sem `if`, com checkout, gitleaks e o mesmo comando. O passo sai do `gate`.

**Rationale:** Vermelha, ela não pode mudar a decisão da entrada, e a entrada vermelha não pode pulá-la.

**Alternatives Rejected:** 1. Dentro da `entrada` — um documento reprovado deixaria a entrada vermelha e abriria a bateria
à toa. · 2. Deixar também no `gate` — a mesma conferência duas vezes.

**Consequences:** Push de código passa de 18 para 20 jobs; os 2 a mais levam menos de um minuto cada.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `scripts/papel-sem-bateria.py` | Create | decide `pular` | (geral) | None |
| 2 | `.github/workflows/publish-gate.yml` | Modify | jobs `entrada` e `documentos`, condições e cabeçalho | (geral) | 1 |
| 3 | `tests/test_f17_textos.py` | Modify | lê só os arquivos do pacote | (geral) | None |
| 4 | `tests/test_release_workflow.py` | Modify | desconta as linhas da entrada de cada workflow | (geral) | 2 |
| 5 | `tests/test_f97_uma_bateria.py` | Modify | a mesma comparação do job Windows | (geral) | 4 |
| 6 | `tests/test_f104_papel_sem_bateria.py` | Create | AT-001 a AT-008 | (geral) | 1, 2, 3, 4 |
| 7 | `MANIFEST.txt` | Modify | declara os arquivos 1 e 6 | (geral) | 1, 6 |
| 8 | `tests/test_seguranca_catalogo.py` | Modify | lê só os arquivos do pacote | (geral) | None |

**Total Files:** 8

---

## Recuperação

N.A. — sem migration, cron nem escrita em dado de produção. Desfazer é reverter o commit: o `publish-gate.yml` volta a
rodar tudo em todo push.

---

## Landmines aplicáveis

Varredura em 2026-12-28 por `publish-gate`, `release.yml`, `before`, `needs`, `export-ignore`, `MANIFEST`, `sabotagem`,
`symlink`, `CRLF`, `cp1252`, `gitleaks` e `diff-tree`.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | os testes executam o programa, a varredura e as condições |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | teste rodado antes da mudança; sabotagem por AT |
| Sabotagem que apaga conserto não commitado | LM-009 | ✔ tratado | `sabotagem.sh` trabalha em cópia, depois do commit |
| Número de 11 dígitos no pacote | LM-012 | ✔ tratado | CPF montado em pedaços; nenhum id de execução nos arquivos |
| Arquivo novo fora do MANIFEST | LM-037 | ✔ tratado | item 7 |
| `export-ignore` sem a linha da pasta | LM-045 | ✔ tratado | a conferência usa o `.gitattributes` real num repositório de teste |
| `--cmd` da sabotagem na raiz e sem `.git` | LM-089, LM-080 | ✔ tratado | `cd tests && python3 -B -m unittest …`; nenhum teste depende do `.git` da raiz |
| Arquivo gravado pelo próprio script e relido | LM-072 | N.A. | o programa não relê nada que grava |

---

## Contrato de aceite

N.A. (1 camada: CI)

---

## Agent Assignment Rationale

N.A. — sem agentes especialistas neste projeto.

---

## Code Patterns

- Programa da entrada, com `Duvida`, `roda`, saída em `GITHUB_OUTPUT` e aviso: `scripts/bateria-da-main.py`. Adaptação: só
  `git`, sem `gh` nem espera; a saída do `diff-tree` é lida em bytes.
- Avaliação do `if` e leitura do `needs`: `tests/test_f97_uma_bateria.py` (`avalia`, `precisa`, `condicao`).
- Leitura de um job como texto: `tests/test_release_workflow.py` (`job`, `sem_comentarios`).
- CPF e chave montados em pedaços, e `SEM_GITLEAKS`: `tests/test_f26_docs_na_main.py`.

---

## Data Flow

1. O push chega; `documentos` e `entrada` começam juntos.
2. `entrada` faz checkout com `fetch-depth: 0` e recebe o `before` pela variável de ambiente `ANTES`.
3. O programa grava `pular=sim` ou `pular=nao` e imprime o motivo num aviso.
4. Com `sim`, os três jobs de teste são pulados e a execução termina com o resultado da varredura.
5. Com `nao`, entrada vermelha ou outro evento, os três jobs rodam como hoje.

---

## Integration Points

| Sistema | Uso | Falha |
|---------|-----|-------|
| Evento do GitHub | `github.event.before`, por `env` | ausente, zerado ou desconhecido: bateria inteira |
| `git` do runner | `merge-base`, `rev-list`, `diff-tree` | erro ou demora: bateria inteira |

---

## Interfaces entre camadas

N.A. — 1 camada.

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Execução | AT-001, AT-003, AT-004, AT-006, AT-007: programa num repositório git real | `unittest` | cada caso da decisão |
| Execução | AT-002: o comando do job `documentos`, como está no workflow, com CPF válido e com segredo | `unittest`, gitleaks | vermelho nos dois, verde sem eles |
| Simulação | AT-001, AT-004, AT-005: `needs` e `if` do `publish-gate.yml` em todas as combinações | `unittest` | 0 combinação errada |
| Não-regressão | AT-008: `release.yml` sem mudança, passos do `gate`, permissões, sem `concurrency` | `unittest`, testes da F97 | verdes |
| Medida | A-002: suíte inteira num clone com o papel trocado | `testes-por-modulo.py` | nenhuma leitura fora da exceção |
| Prova real | push desta mudança e gravação da fila do encerramento | `gh run view` | bateria inteira; 2 jobs |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|----|---------|--------|-----|---------------------------|
| AT-001 | `scripts/papel-sem-bateria.py` | a gravação de `pular` | sempre `nao` | papel rodaria a bateria |
| AT-002 | `.github/workflows/publish-gate.yml` | `run: bash sdd/bin/docs-varredura.sh .` | `run: bash sdd/bin/docs-varredura.sh --help` | documento com CPF passaria |
| AT-003 | `scripts/papel-sem-bateria.py` | o intervalo `before..sha` | só o último commit | código no 1º commit seria pulado |
| AT-004 | `scripts/papel-sem-bateria.py` | a conferência do ancestral | ignorada | push forçado seria pulado |
| AT-005 | `.github/workflows/publish-gate.yml` | `github.event_name != 'push' \|\| ` do job `gate` | vazio | pull request poderia pular |
| AT-006 | `scripts/papel-sem-bateria.py` | `fullmatch` da lista | `match` | `sdd/ROADMAP.md.sh` contaria como papel |
| AT-007 | `scripts/papel-sem-bateria.py` | a exceção da F87 | vazia | papel lido por teste seria neutro |
| AT-008 | `.github/workflows/publish-gate.yml` | `permissions:` só leitura | escrita | permissão além da leitura |

---

## Error Handling

| Erro | Tratamento |
|------|------------|
| `git` ausente, com erro ou lento | dúvida: `pular=nao` |
| Registro do `diff-tree` em formato inesperado | dúvida |
| Programa ou checkout quebrado, ou acima do tempo limite | job vermelho; a bateria roda mesmo assim |
| Varredura reprova ou não consegue conferir | job `documentos` vermelho; a execução fica vermelha |

---

## Configuration

N.A. — sem chave nem opção nova.

---

## Segurança

1. **Segredos:** nenhum novo; o job não usa token além do checkout.
2. **Tabelas:** N.A. — sem banco.
3. **Credencial por integração:** `contents: read` para o workflow inteiro, como hoje.
4. **Cabeçalhos e CORS:** N.A. — sem site.
5. **Itens aplicados no Define:** nenhum. O `before` entra por `env` e precisa ser um SHA de 40 dígitos hexadecimais; nome
   de arquivo é impresso escapado, para não forjar comando do Actions no log.

---

## Desempenho

N.A. — sem banco.

---

## Observability

O aviso `::notice::` diz quantos arquivos e commits de papel vieram, ou o motivo de rodar tudo, com o primeiro arquivo
que não é papel.

---

## Advisor Ledger

A revisão externa fica em `sdd/reviews/LEDGER_REVISAO_CI_PAPEL_SEM_BATERIA.md`.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-28 | design-agent | Versão inicial |
| 1.1 | 2026-12-28 | build-agent | Decision 3: `DEFINE_*.md` é código e o `test_seguranca_catalogo.py` lê só o pacote; Decision 2: `--ignore-submodules=none` |
| 1.2 | 2026-12-28 | build-agent | Decision 3: premissa conferida pela medida; a exceção não olha a caixa das letras |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CI_PAPEL_SEM_BATERIA.md`
