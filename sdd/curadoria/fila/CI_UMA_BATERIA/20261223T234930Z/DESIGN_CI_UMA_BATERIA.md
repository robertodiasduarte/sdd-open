# DESIGN: CI_UMA_BATERIA

> Um job curto de entrada no `release.yml` decide se a execução da main testa ou se deixa isso para a execução da tag.
> Os três jobs de teste e o `release` ganham condições explícitas, para que a falha da entrada nunca pule uma versão.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_UMA_BATERIA |
| **Date** | 2026-12-23 |
| **Author** | design-agent (frente F97, pipeline autônomo) |
| **DEFINE** | [DEFINE_CI_UMA_BATERIA.md](./DEFINE_CI_UMA_BATERIA.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 push atômico: main + vX.Y.Z (mesmo commit)
   ├─► execução da main                                  ├─► execução da tag
   │     entrada: scripts/bateria-da-main.py             │     entrada: "é tag" (pular=nao)
   │       maior tag do commit?  não ► pular=nao         │         │ qualquer resultado
   │       execução da tag na fila, rodando              │         ▼
   │       ou verde?             não ► pular=nao         │     testes · testes-macos · testes-windows (16)
   │                             sim ► pular=sim + aviso │         │ os três com result == success
   │         ▼                                           │         ▼
   │     testes* e release pulados ► execução verde      │     release: versão ► atestado ► Release ► publicada
   └─ pular diferente de sim, ou entrada vermelha ► testes* ► release (como hoje)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Job `entrada` | roda o programa e expõe a saída `pular`; só leitura (`contents: read`, `actions: read`) | GitHub Actions |
| `scripts/bateria-da-main.py` | acha a maior tag do commit e confere a execução dela; na dúvida, `pular=nao` | Python 3.9 stdlib, `git`, `gh` |
| Condições `if` | ligam a decisão aos jobs de teste e os testes ao `release` | expressões do GitHub Actions |
| `tests/test_f97_uma_bateria.py` | executa o programa com `gh` de mentira e simula a cadeia de jobs com as condições lidas do YAML | `unittest` + `tests/apoio.py` |

---

## Key Decisions

### Decision 1: Um job de entrada e uma condição em cada job de teste

| **Status** | Accepted | · | **Date** | 2026-12-23 |

**Context:** A decisão precisa sair antes de as 18 máquinas serem pedidas.

**Choice:** O job `entrada` expõe `pular`. Cada job de teste ganha `needs: entrada` e
`if: ${{ !cancelled() && (github.ref_type == 'tag' || needs.entrada.result != 'success' || needs.entrada.outputs.pular != 'sim') }}`.

**Rationale:** Só o valor exato `sim`, de uma entrada verde, pula, e só fora de tag. Entrada vermelha, sem saída ou com outro texto roda tudo.
O `github.ref_type == 'tag'` está na condição, e não só no programa: um defeito no programa não alcança a tag.

**Alternatives Rejected:** 1. Tirar a main do gatilho — a main sem tag deixaria de publicar o próximo patch. ·
2. Um passo em cada job de teste — pediria as 18 máquinas para depois parar. · 3. A tag aproveitar o resultado da main
— descartada na ficha: as duas começam juntas. · 4. `always()` no lugar de `!cancelled()` — uma execução cancelada por
uma pessoa continuaria abrindo máquinas.

**Consequences:** Toda execução ganha um job curto. O `testes-windows` do `release.yml` deixa de ser idêntico ao do
`publish-gate.yml` por essas duas linhas; o teste de igualdade passa a descontá-las, e só elas.

### Decision 2: A prova é a execução da tag, não a tag

| **Status** | Accepted | · | **Date** | 2026-12-23 |

**Context:** Há tag sem execução: mais de três tags no mesmo push, ou tag criada pelo job `release` com o GITHUB_TOKEN.

**Choice:** `gh run list` do `release.yml` por tag, evento `push` e commit, com os três campos conferidos de novo no
programa. Só pula com a execução na fila, rodando ou verde. Sem ela, consulta de novo até 60 s e depois roda tudo.

**Rationale:** É a única informação que responde "alguém vai publicar esta versão?". O push atômico cria as duas
execuções no mesmo segundo, então a consulta costuma achar na 1ª vez.

**Alternatives Rejected:** 1. Parar ao ver a tag — deixaria a versão sem Release nos dois casos acima. · 2. Olhar se a
Release já existe — no começo da execução ela nunca existe.

**Consequences:** Se a execução da tag falhar depois, a versão espera alguém repetir os jobs que falharam nela
(`Re-run failed jobs`), sem a segunda chance que a bateria repetida dava. Isso já aconteceu duas
vezes: na v2.55.1 e na v2.60.0 a execução da tag não ficou verde e quem publicou foi a da main (achado do avaliador).
Repetir é seguro: a execução da tag publica sempre a
própria tag.

### Decision 3: O `release` exige os três testes verdes por escrito

| **Status** | Accepted | · | **Date** | 2026-12-23 |

**Context:** Sem `if`, o GitHub aplica `success()` à cadeia inteira: a entrada vermelha pularia o `release` mesmo com os
três testes verdes, e a tag ficaria sem Release.

**Choice:** `needs` continua `[testes, testes-macos, testes-windows]`, e o `if` é `cancelled() == false` com
`needs.<job>.result == 'success'` para cada um dos três.

**Rationale:** Pulado, cancelado e vermelho são todos diferentes de `success`: publicar sem a bateria completa fica
impossível, e a entrada não decide nada sobre a publicação.

**Alternatives Rejected:** 1. `!cancelled()` sozinho — publicaria com teste vermelho. · 2. `!failure()` — job pulado não
é falha: a main que parou publicaria sem teste.

**Por que não `!cancelled()`:** achado do build. O `deploy-espera-testes.py` (skill `sdd-release`) trata esse texto no job
que publica como "publica com teste vermelho", sem ler o resto da condição, e responderia NÃO. As duas formas valem o
mesmo no GitHub. Quem prova que o teste vermelho segura a Release é o AT-005, em todas as combinações, e não o detector.
Ensinar o detector a ler `needs.<job>.result` muda a skill do pacote: fica como sugestão de frente.

**Consequences:** Um quarto job de teste no futuro precisa entrar no `needs` e no `if`; o teste confere que as duas
listas são iguais.

### Decision 4: Programa em arquivo próprio, com tempo limite em cada passo

| **Status** | Accepted | · | **Date** | 2026-12-23 |

**Context:** A decisão tem mais de dez casos, e o playbook pede teste que execute, não que procure texto.

**Choice:** `scripts/bateria-da-main.py`, que escreve ele mesmo em `GITHUB_OUTPUT` e sai 0 nos dois sentidos. O checkout
tem limite de 5 min e o programa, de 3: um passo que passa do limite deixa o job vermelho, e a main roda tudo.

**Rationale:** Python já é exigido pelo repositório, lê JSON sem `jq` e roda igual nos três sistemas dos testes.

**Alternatives Rejected:** 1. Shell dentro do YAML — difícil de executar em teste. · 2. `gh --jq` — a parte que decide
ficaria dentro do `gh`, que o teste troca por um de mentira.

**Consequences:** Um arquivo a mais no pacote, declarado no `MANIFEST.txt`.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `scripts/bateria-da-main.py` | Create | decide `pular` | (geral) | None |
| 2 | `.github/workflows/release.yml` | Modify | job `entrada`, condições e cabeçalho | (geral) | 1 |
| 3 | `tests/test_f97_uma_bateria.py` | Create | AT-001 a AT-007 | (geral) | 1, 2 |
| 4 | `tests/test_release_workflow.py` | Modify | desconta as duas linhas novas nas comparações | (geral) | 2 |
| 5 | `MANIFEST.txt` | Modify | declara os arquivos 1 e 3 | (geral) | 1, 3 |

**Total Files:** 5

---

## Landmines aplicáveis

Varredura em 2026-12-23 por `release`, `tag`, `CI`, `Windows`, `cp1252`, `timeout`, `MANIFEST`, `needs`, `gh` e
`publicada`.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | o teste executa o programa e avalia as condições |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | teste escrito antes; sabotagem para os ATs que já passam |
| Sabotagem que apaga conserto não commitado | LM-009 | ✔ tratado | sabotagem depois do commit, em cópia |
| Número de 11 dígitos no pacote | LM-012 | ✔ tratado | nenhum id de execução nos arquivos |
| Saída lida em cp1252 | LM-014 | ✔ tratado | `encoding="utf-8"` no programa e no `apoio.py` |
| Teto por grupo de processos no Windows | LM-016 | ✔ tratado | tempo limite do `subprocess`; no Actions o programa roda no Ubuntu |
| `PIPESTATUS` no zsh | LM-018 | ✔ tratado | evidência gravada por `bash`, com `rc=$?` |
| PATH de links simbólicos no Windows | LM-034 | ✔ tratado | o `gh` de mentira entra na frente do PATH, com `gh.bat` |
| Arquivo novo fora do MANIFEST | LM-037 | ✔ tratado | item 5, no mesmo commit |
| Plataforma por `os.name` no teste | LM-042 | ✔ tratado | constante `WINDOWS` do `apoio.py` |
| `--cmd` da sabotagem na raiz | LM-089 | ✔ tratado | `cd tests && python3 -B -m unittest …` |
| Main que anda durante o build | LM-081 | ✔ tratado | fetch e merge antes do gate final e do push |
| Teto de 500 linhas e nome de engine nas skills | LM-038, LM-055 | N.A. | nenhuma skill muda |

---

## Contrato de aceite

N.A. (1 camada: publicação)

---

## Agent Assignment Rationale

N.A. — sem agentes especialistas neste projeto.

---

## Code Patterns

- `gh` de mentira com `gh.bat` no Windows: `tests/test_deploy_do_sha.py` (`GH` e `Base.setUp`) — adaptação: a resposta
  vem de um arquivo de cenário com uma lista de respostas, uma por consulta.
- Leitura de um job do YAML como texto: `tests/test_release_workflow.py` (`job`, `sem_comentarios`).
- Mutantes dentro do teste: `tests/test_f55_assinatura_instalacao.py` (`MUTANTES`).

---

## Data Flow

1. O push cria a execução da main e a da tag.
2. Na main, `entrada` lê as tags do commit no checkout completo e consulta a execução da maior.
3. `pular=sim`: os três jobs de teste são pulados, o `release` também, e a execução termina verde com o aviso.
4. `pular=nao`, outra saída ou entrada vermelha: os testes rodam, e o `release` depende deles.
5. Na tag, a entrada responde `nao` sem consultar nada, e a condição nem olha a resposta.

---

## Integration Points

| Sistema | Uso | Falha |
|---------|-----|-------|
| GitHub Actions, por `gh run list` | leitura das execuções do `release.yml`, com `actions: read` | dúvida: a main roda tudo |
| `deploy-do-sha.sh` | quem confere a publicação passa `--branch vX.Y.Z` quando houve tag | main verde não prova Release; escrito no cabeçalho do `release.yml` |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Execução | AT-001, AT-002, AT-004 e AT-006: programa com git real e `gh` de mentira | `unittest` | cada caso da decisão |
| Simulação | AT-001 a AT-005: cadeia de jobs com `needs`, `if` e o pulo em cadeia do GitHub, em todas as combinações de resultado | `unittest` | 0 combinação errada |
| Não-regressão | AT-007: permissões, fila, passos do `release` e jobs de teste | `unittest` e os testes da F51 e da F55 | verdes |
| Prova real | primeira publicação com o `release.yml` novo | `gh run list` | uma bateria e a Release no ar |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|----|---------|--------|-----|---------------------------|
| AT-001 | `scripts/bateria-da-main.py` | `f.write("pular=%s\n" % ("sim" if pular else "nao"))` | `f.write("pular=nao\n")` | a main com tag testaria de novo |
| AT-002 | `scripts/bateria-da-main.py` | `VERSAO.fullmatch` | `VERSAO.match` | tag rc contaria como versão |
| AT-003 | `.github/workflows/release.yml` | a condição de `testes` sem `github.ref_type == 'tag' \|\|` | — | a tag poderia pular os testes |
| AT-004 | `scripts/bateria-da-main.py` | `(sha, tag, "push")]` | `(r.get("headSha"), tag, "push")]` | execução de outro commit faria a main parar |
| AT-005 | `.github/workflows/release.yml` | ` && needs.testes-macos.result == 'success'` | vazio | publicaria com o Mac vermelho |
| AT-006 | `scripts/bateria-da-main.py` | `if time.monotonic() + a.intervalo >= fim:` | `if True:` | não consultaria de novo |
| AT-007 | `.github/workflows/release.yml` | `actions: read` | `actions: write` | permissão além da leitura |

---

## Error Handling

| Erro | Tratamento |
|------|------------|
| `git` ou `gh` ausente, com erro ou lento | dúvida: nova consulta dentro dos 60 s (só o `gh`) e depois `pular=nao` |
| JSON ilegível ou em outro formato | dúvida |
| Programa ou checkout quebrado, ou acima do tempo limite | job vermelho; testes e `release` rodam mesmo assim |
| Execução da tag falha depois de a main parar | repetir os jobs que falharam na execução da tag |

---

## Configuration

N.A. — os tempos são opções do programa com valor padrão; o workflow não passa nenhuma.

---

## Segurança

1. **Segredos:** nenhum novo; o `gh` usa o token do próprio job.
2. **Tabelas:** N.A. — sem banco.
3. **Credencial por integração:** `entrada` com `contents: read` e `actions: read`; escrita segue só no `release`.
4. **Cabeçalhos e CORS:** N.A. — sem site.
5. **Itens aplicados no Define:** nenhum. Os nomes de tag chegam por `git` e são filtrados por `vX.Y.Z` antes do `gh`,
   que é chamado sem shell; nenhum `${{ }}` dentro de `run:`.

---

## Desempenho

N.A. — sem banco.

---

## Observability

O aviso `::notice::` da execução da main diz a tag e o endereço da execução a acompanhar, ou o motivo de rodar tudo.

---

## Advisor Ledger

A revisão externa fica em `sdd/reviews/LEDGER_REVISAO_CI_UMA_BATERIA.md`.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-23 | design-agent | Versão inicial |
| 1.1 | 2026-12-23 | build-agent | `cancelled() == false` no `release` (Decision 3); a segunda chance já usada (Decision 2) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CI_UMA_BATERIA.md`
