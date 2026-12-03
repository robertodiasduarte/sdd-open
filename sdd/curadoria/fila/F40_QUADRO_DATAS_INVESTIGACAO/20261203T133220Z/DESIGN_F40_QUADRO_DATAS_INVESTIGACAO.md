# DESIGN: F40 — Datas da frente e investigação inicial no quadro

> Entrada: `sdd/features/DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.md` (AT-001 a AT-009). Tudo derivado do git na hora,
> como o resto do `roadmap.sh` (a fila não guarda status).

## Decisions

### Decision 1 — `cadastro` pelo `git log -G` sobre a fila

- **Escolha:** `git log --reverse --format=%ci <REF> -G '^## <ID>( |$)' -- sdd/ROADMAP.md`, primeira linha, 10
  caracteres. O pickaxe `-G` do git compila com `REG_EXTENDED | REG_NEWLINE`: `^` casa no começo de cada linha do
  diff e `( |$)` separa `F3` de `F30`.
- **Por quê:** o commit mais antigo cuja mudança toca um título da frente é o que a pôs na fila; renomear a frente é
  um commit posterior e não muda a data. O id só tem `[A-Za-z0-9_]` (o leitor estrito já garante), então entra na
  expressão sem escape.
- **Rejeitada:** guardar a data na fila (descola; a F33 proíbe status escrito); `--diff-filter=A` no arquivo da fila
  (a fila é criada uma vez; as frentes entram depois).

### Decision 2 — `conclusao` só na frente encerrada

- **Escolha:** estado derivado `encerrada` ⇒ a data da `decisao` (`DECISAO` já reconhece `encerrada|descartada
  AAAA-MM-DD, motivo`); sem decisão ⇒ o maior `chave[0]` (a data de dentro do ledger, senão a do nome) entre os
  ledgers `shipado` da frente. Qualquer outro estado ⇒ `null`.
- **Por quê:** "encerrada" já é a regra do `roadmap.sh` (decisão ou todo ledger final `shipado`, sem worktree aberta);
  a data acompanha a mesma regra, então uma frente reaberta perde a data sozinha.

### Decision 3 — Investigação inicial: arquivo próprio, só a data no JSON

- **Escolha:** `sdd/investigacoes/<ID>.md` na padrão; `investigacao = {"data": <%ci do commit --diff-filter=A>}`.
  O JSON não leva o caminho (K2 da F33S3) nem o conteúdo: a plataforma monta o caminho pela convenção.
- **Lint:** arquivo cujo nome não é o id de uma frente da fila ⇒ aviso (como a ficha solta da F38).
- **Não é fase:** a derivação do estado não lê essa pasta.

### Decision 4 — Gravador: a investigação como segundo documento da frente

- **Escolha:** o mesmo caminho da ficha da F38, generalizado: `INVEST_NOVA` lida de `--investigacao` (incluir) ou
  `--de` (verbo `investigacao`), normalizada (CRLF → LF, `\n` no fim), conferida antes da rede (`validar_investigacao`:
  não vazia, sem byte nulo, até `TETO_INVESTIGACAO = 100 KB`; fora de UTF-8 é erro de uso, 64, como a ficha), e posta no
  mesmo commit por índice temporário. Conflito entre tentativas: a 4ª posição de `primeiro` guarda a investigação lida
  na 1ª; diferente na 2ª ⇒ 20. `incluir` com investigação que já existe ⇒ 2 com o comando de troca.
- **Rejeitada:** passar a investigação pelo leitor (não tem molde; a conferência é de tamanho e texto).

### Decision 5 — Contrato do JSON

- 3 chaves novas por frente, sempre presentes; `formato` 1; topo inalterado. Testes que fixam a lista de chaves
  (`tests/test_f33s3_roadmap_quadro.py`, `FRENTE`; `tests/test_f38_ficha_da_frente.py`, AT-009) passam a aceitar as 3.

## Manifest

| # | Arquivo | Ação | AT |
|---|---|---|---|
| 1 | `sdd/bin/roadmap.sh` | `INVESTIGACOES`, `data_valida`, `primeiro_commit`, `cadastro`, `investigacoes_da_padrao`, `conclusao`, as 3 chaves no `documento()`, aviso de investigação solta, uso | 001–003, 007, 008 |
| 2 | `sdd/bin/roadmap-gravar.sh` | verbo `investigacao`, `--investigacao` no `incluir`, `validar_investigacao`, `doc_em`, conflito e diff | 004–006 |
| 3 | `.agents/skills/sdd-roadmap/SKILL.md` | 1.3.0; pergunta da investigação inicial, comandos, aviso de dado pessoal e de repositório público | 009 |
| 4 | `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md` | as 3 chaves, o verbo, a convenção | 009 |
| 5 | `tests/test_f40_quadro_datas_investigacao.py` | AT-001 a AT-009 | todos |
| 6 | `tests/test_f33s3_roadmap_quadro.py`, `tests/test_f38_ficha_da_frente.py` | lista de chaves aceita as 3 novas | 008 |

## Landmines

- `%cs` não existe no git 2.20 (teste da F33S3 proíbe o texto no script): usar `%ci` e cortar.
- Fixtures com data fixa: `GIT_COMMITTER_DATE` com `-0300`; `%ci` devolve no fuso do commit.

## Testing Strategy

Remoto temporário da F38 (`Base` com `no_semente`, `com_fila`, `quando`); antes vermelho contra `origin/main` por
classe; 5 sabotagens (caminho no JSON, prefixo do id, sem conferência, decisão ignorada, conclusão em aberta).
