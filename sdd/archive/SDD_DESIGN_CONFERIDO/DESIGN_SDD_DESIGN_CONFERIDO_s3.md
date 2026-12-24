# DESIGN: SDD_DESIGN_CONFERIDO_s3 — fatia 3, interfaces entre camadas, recuperação e premissas

> O template do DESIGN ganha `## Recuperação` (logo depois do manifest, ligada a ele pelo `#`) e `## Interfaces entre
> camadas` (logo depois de Integration Points), e cada decisão ganha a lista `**Premissas:**` com origem e estado. O
> `design-lint.py` passa a reprovar migration ou edge sem linha de recuperação e 2 camadas sem interfaces, contando as
> camadas pela mesma função do `report-lint.py` e pulando cerca e comentário pela mesma leitura da `sem_cerca`. A
> `sdd-design` pede as seções e oferece a sondagem só leitura com as travas da S20. Os 5 pontos ✨ da s2 fecham nos
> arquivos em que nasceram.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO_s3 (frente F88, fatia 3 de 3) |
| **Date** | 2026-12-23 |
| **Author** | design-agent (Claude Opus 5.5) |
| **DEFINE** | [DEFINE_SDD_DESIGN_CONFERIDO_s3.md](./DEFINE_SDD_DESIGN_CONFERIDO_s3.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 DESIGN_<F>.md
   ## File Manifest      | # | File | Action | Purpose | Agent | Dependencies |   (colunas de hoje, sem mudança)
   ## Recuperação        | # | Efeito | Como desfazer | Reversível? |        (nova, ligada pelo #)
   ## Interfaces entre camadas | Interface | Assinatura | Formato da resposta | Quem chama | Criada em (# do manifest) |
   ### Decision N … **Premissas:** - <afirmação> — origem: codigo `a.py:12` · estado: conferida   (só texto)
        │
        ▼  sem_cerca (cópia da do sdd-fluxo.sh: cerca de crases ou tis e comentário <!-- --> viram linha vazia)
 design-lint.py
   manifest_como_o_drive ──▶ caminhos por #  ──┬─▶ efeito(caminho): supabase/migrations/ · supabase/functions/ · layers.sql
                                               │      └─▶ cada # de efeito precisa de linha em ## Recuperação
                                               └─▶ report-lint.camadas_dos_caminhos(raiz, caminhos)   (uma função, 2 leitores)
                                                      └─▶ ≥ 2 camadas ⇒ ## Interfaces entre camadas com linha de dados
   raiz = 1º ancestral do DESIGN com sdd/config.yaml (sem ⇒ sem layers:, só a regra de migration e edge vale;
   achado e ilegível ⇒ 🛑, nunca "sem camadas")

 sdd-drive.sh · sdd-fluxo.sh review-design · cartao.sh · report-lint.py: leem só a seção ## File Manifest até o
 próximo "## " ⇒ a tabela de Recuperação, que é outra seção, nunca é lida como manifest (AT-005 prova)

 ✨ s2: sdd-drive.sh (texto REVISAO_DESIGN) · sdd-drive/SKILL.md (texto + roteiro do BLOQUEADO) ·
        ledger-revisao-lint.sh (a célula que falta) · sdd-fluxo.sh loop (chave ausente no META) · template web (nota)
```

---

## Components

| Componente | Papel | Muda como |
|---|---|---|
| `sdd/bin/design-lint.py` | confere o DESIGN | regras de Recuperação e de Interfaces; `sem_cerca` no lugar da regex `CERCA`; raiz pelo `sdd/config.yaml` |
| `sdd/bin/report-lint.py` | confere o BUILD_REPORT e conta camadas | `camadas_dos_caminhos(raiz, caminhos)` extraída de `camadas_do_design`, sem mudar o que ela devolve |
| 2 templates do DESIGN | molde do documento | 2 seções novas e a lista `**Premissas:**` na decisão; nota do Advisor Ledger no web |
| `sdd-design` (SKILL, `web/MODO_WEB.md`, `web/references/design-protocol.md`) | conduz o Design | pede as seções e as premissas; oferece a sondagem só leitura |
| `sdd-drive` (script e skill) | conduz a frente | texto da `REVISAO_DESIGN` com a `classe`; roteiro do BLOQUEADO por DESIGN mudado |
| `ledger-revisao-lint.sh` | confere o ledger | a mensagem da linha curta diz a célula que falta |
| `sdd-fluxo.sh loop` | conclui a revisão | a frase da chave ausente no META |

---

## Key Decisions

### Decision 1: As camadas vêm de uma função só, no `report-lint.py`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** o `report-lint.py` já conta as camadas de `layers:` tocadas pelo manifest para exigir o avaliador
(`report-lint.py:472`); o lint do DESIGN precisa do mesmo número para exigir as Interfaces. Duas contagens escritas em
dois lugares divergem no primeiro ajuste (INV-002).

**Premissas:**
- `camadas_do_design` lê os globs com valor de `layers:` por `ler_mapa(root, "layers")` e casa cada caminho com
  `fnmatch.fnmatchcase`, tirando `./` e as crases — origem: codigo `sdd/bin/report-lint.py:474-499` · estado: conferida
- o `report-lint.py` só roda o `main` sob `if __name__ == "__main__"` — origem: codigo `sdd/bin/report-lint.py:982` ·
  estado: conferida

**Choice:** extrair de `camadas_do_design` a função `camadas_dos_caminhos(root, caminhos) -> set` (os globs, o `./`
tirado, o `fnmatchcase`); `camadas_do_design` passa a chamá-la com os caminhos que já extrai (2ª célula, crases), sem
mudar o que devolve. Os caminhos de cada célula saem de `caminhos_da_celula(celula)`, também no `report-lint.py`: os de
dentro de crases, ou a célula inteira, com `\` trocada por `/` e normalizados por `posixpath.normpath` (o `./` no começo
e no meio sai: `.\supabase\migrations\1.sql` e `./supabase/./migrations/1.sql` viram `supabase/migrations/1.sql`). O
`design-lint.py` carrega o `report-lint.py` da mesma pasta (lido e compilado, sem `__pycache__` e sem rodar o `main`) e
chama as 2 funções com a célula da coluna `File`/`Arquivo` do manifest. A raiz
é o 1º ancestral do DESIGN (caminho resolvido) em que `sdd/config.yaml` existe (o `os.stat` acha; um erro que não seja
"não existe" também conta como achado); sem ele, não há camadas nem glob `sql`. Achado mas ilegível (sem permissão, ou
uma pasta com esse nome), o lint reprova com "não consegui ler sdd/config.yaml": tratar a falha de leitura como "sem
`layers:`" dispensaria as 2 regras num projeto que declara camadas (D2, R1).

**Rationale:** um ajuste na contagem vale para os dois leitores; carregar o script pelo caminho não exige transformá-lo
em pacote.

**Alternatives Rejected:**
1. Copiar a contagem no lint — rejeitada: são 2 cópias a manter iguais à mão, o que a INV-002 proíbe.
2. Raiz pelo diretório atual, como o `report-lint` — rejeitada: o lint recebe o DESIGN como argumento e é chamado de
   qualquer pasta (o `sdd-drive.sh`, os testes com `cwd` na raiz do Open e o DESIGN numa pasta temporária); o
   ancestral do próprio DESIGN acha o projeto dele.

**Consequences:**
- o lint depende do `report-lint.py` ao lado; os dois vão juntos em `sdd/bin/` desde a F10
- um projeto sem `sdd/config.yaml` acima do DESIGN não conta camadas: a regra de Interfaces não vale (AT-005)
- um `sdd/config.yaml` achado e ilegível reprova o DESIGN (AT-002): a pessoa conserta a permissão antes de seguir

---

### Decision 2: Efeito persistente reconhecido pelo caminho, e só ele no lint

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** o plano exige recuperação para migration, edge, cron e escrita em dado de produção (D5). Só os 2
primeiros têm caminho fixo; a prova de governança `.sql` (`sdd/tests/governanca/<F>_<Gnn>.sql`) entra no manifest e
não é efeito persistente, então `.sql` solto não serve de critério (DEFINE, Clarifications).

**Premissas:**
- nenhum dos 91 DESIGNs do repositório tem caminho de migration ou edge no manifest — origem: dados (medição do Define,
  `design-lint.secao` + `manifest_como_o_drive` sobre `sdd/features/` e `sdd/archive/`) · estado: conferida
- o Supabase guarda migration em `supabase/migrations/` e edge em `supabase/functions/` — origem: documentado
  (`.agents/skills/sdd-build/references/aplicar-migration.md`) · estado: conferida

**Choice:** `efeito(caminho)` é verdadeiro quando o caminho normalizado (Decision 1) começa por
`supabase/migrations/` ou `supabase/functions/`, ou casa o glob `layers: sql:` da raiz (Decision 1). O lint lista cada
`#` de efeito sem linha em `## Recuperação` com o caminho: `linha 3 do manifest (supabase/migrations/…sql) mexe em
migration ou edge e ## Recuperação não tem linha com o # 3 (como desfazer, ou a estratégia da operação irreversível)`.
Cron e escrita em dado de produção ficam com a skill e com o revisor (`sem-recuperacao`).

**Rationale:** reprovar só o que o caminho prova evita falso positivo num lint que reprova sempre (decisão do Roberto).

**Alternatives Rejected:**
1. O `e_migration` do `report-lint.py` (`.sql` ou qualquer pasta `migrations/`) — rejeitada: pega a prova de governança
   e pastas de fixture.
2. Procurar "cron" no propósito da linha — rejeitada: texto livre, falso positivo e falso negativo.

**Consequences:**
- um cron fora de `supabase/functions/` não é cobrado pelo lint; a skill o pede e o revisor o acusa

---

### Decision 3: `## Recuperação` é uma seção própria, lida pelo cabeçalho

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** o plano proíbe coluna nova no manifest; 4 leitores leem a seção `## File Manifest` até o próximo `## `
(`sdd-drive.sh:601`, `sdd-fluxo.sh:265`, `cartao.sh:311`, `report-lint.py:83`) e o `sdd-drive.sh` e o lint pegam a 1ª
tabela dela. A tabela nova também tem `#`.

**Choice:** a tabela fica numa seção `## Recuperação` própria, logo depois do manifest no template. O lint lê a 1ª
tabela da seção cujo cabeçalho tem `#` e `Reversível?`, pelas colunas do cabeçalho (`#`, `Efeito`, `Como desfazer`,
`Reversível?`). Cada linha de dados: `#` inteiro que existe no manifest; `Reversível?` igual a `sim` ou `não` (sem
crases, asteriscos e caixa); `Como desfazer` não vazio, não só traço e sem chave de molde (`vazio_ou_molde`, que o
lint já tem). Linha com `#` que não é de efeito vale (cron, escrita em dado à mão). Sem efeito no manifest, a seção pode
faltar ou dizer `N.A. — <motivo>`; com a seção presente e com tabela, as linhas são conferidas sempre.

**Rationale:** seção própria não muda nenhum dos 4 leitores do manifest; a leitura pelo cabeçalho segue a do manifest
(F88 s1).

**Alternatives Rejected:**
1. `### Recuperação` dentro do manifest — rejeitada: o `sdd-fluxo.sh` e o `cartao.sh` leem a seção inteira e veriam
   linhas `| 1 |` a mais.
2. Exigir estratégia por palavra-chave na operação irreversível ("backup", "duas etapas") — rejeitada: o texto é do
   aluno; o lint confere que há texto, o revisor confere o conteúdo.

**Consequences:**
- "irreversível sem estratégia" no lint é `Como desfazer` vazio: o mínimo verificável (AT-003)

---

### Decision 4: `## Interfaces entre camadas` exigida com 2 ou mais camadas

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** o aceite do plano reprova "2 camadas sem Interfaces". O número vem da Decision 1.

**Choice:** com `len(camadas) >= 2`, o lint exige a seção `## Interfaces entre camadas` com ao menos 1 linha de dados na
1ª tabela que tem a coluna `Criada em…`; sem ela: `o manifest toca 2 camadas de layers: (api, ui) e falta ## Interfaces
entre camadas com uma linha por fronteira`. Com a tabela presente (com qualquer número de camadas), `Criada em` tem de
ser `existente` ou citar só `#` do manifest (`3`, `#3`, `3, 5`). A seção sem tabela (só `N.A. — <motivo>`) com menos de
2 camadas passa.

**Rationale:** `existente` cobre a interface que a frente só usa; o `#` liga a nova ao arquivo que a cria.

**Alternatives Rejected:**
1. Exigir uma linha por par de camadas — rejeitada: o lint não sabe quais pares conversam; o revisor sabe.

**Consequences:**
- projeto com `layers:` vazio nunca é cobrado; o template diz como preencher `layers:`

---

### Decision 5: O lint pula cerca e comentário como a `sem_cerca`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** a regex `CERCA` do lint (`design-lint.py:46`) fecha a cerca de 4 crases na 1ª linha de 3 crases, e a
seção nova dentro de um exemplo seria lida como a do DESIGN; a `sem_cerca` do `sdd-fluxo.sh:341` já trata isso e o
comentário `<!-- -->`, e o `skill-lint.py:129` tem outra cópia.

**Premissas:**
- trocar a regex pela `sem_cerca` não muda o resultado do lint em nenhum dos 105 DESIGNs e fixtures do repositório —
  origem: dados (medição deste Design: `lint` com as 2 leituras sobre `sdd/features`, `sdd/archive`, `sdd/fixtures` e
  `scripts/starter`) · estado: conferida

**Choice:** o lint ganha uma cópia da `sem_cerca` (com `ABRE_CERCA`) e a usa onde hoje usa `CERCA.sub` (as 4
leituras: `lint`, `aviso_seguranca`, `avisos` e a busca de placeholder, que mantém o número das linhas porque a
`sem_cerca` troca a linha por linha vazia). Um teste carrega a função do `sdd-fluxo.sh` e a do lint e compara as saídas
sobre textos com cerca de 4 crases com 3 dentro, cerca com rótulo, cerca de tis, código em linha de 3 crases,
comentário de 1 e de várias linhas e cerca sem fechamento.

**Rationale:** a mesma leitura em todo leitor (INV-002); o teste de igualdade impede as cópias de divergirem.

**Alternatives Rejected:**
1. Importar a `sem_cerca` do `sdd-fluxo.sh` — rejeitada: ela vive num heredoc de bash, não num módulo.

**Consequences:**
- uma 3ª cópia da função, presa às outras pelo teste

---

### Decision 6: Premissas só no texto; a sondagem com as travas da S20 e da G16

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** o Roberto decidiu começar a D6 pelo texto, sem lint (DEFINE). A S20 foi aplicada: a sondagem dá a um agente
acesso ao banco do aluno. A G16 (2ª camada) pede a credencial fora dos documentos.

**Choice:** no bloco da decisão dos 2 templates, depois do `**Context:**`, a lista `**Premissas:**` (`nenhuma` quando a
decisão não depende de comportamento externo nem de dado), uma por linha: `- <afirmação> — origem: <codigo|dados|
documentado|informado> <evidência> · estado: <conferida|pendente>`, com a evidência da `sdd-investigar` (`codigo` →
`arquivo:linha`; `dados` → a consulta; `documentado` → link ou `documento §seção`; `informado` → quem e a data). No web, o
campo `Source` fica. A `sdd-design` (passo 3 no Open, passo 7 no web, com o detalhe em
`web/references/design-protocol.md`, "Gate de decisão") diz: premissa `pendente` numa decisão de superfície de risco
(migration, edge, cron, escrita em dado de produção, login, dinheiro, dado de terceiros) ⇒ ofereça, antes de gravar,
a sondagem só leitura: mostre a consulta antes de rodar, peça o OK da pessoa (`[D1 · não se desfaz]`: usa a credencial do banco), rode só leitura
(nunca grava, apaga nem altera esquema; uma consulta por premissa), devolva só contagem ou formato (nunca o valor de um
registro), nunca escreva a credencial de conexão no DESIGN, na consulta mostrada nem no trace; recusada ou sem acesso, a
premissa fica `pendente`. Sem banco ou sem terminal, entregue a consulta pronta para a pessoa rodar.

**Rationale:** o texto antes do lint deixa medir o formato (o plano: a classe `premissa-sem-prova` cai nos DESIGNs que
o usam) sem mais um campo que o lint teria de vincular a arquivos.

**Alternatives Rejected:**
1. Aviso no lint com `**Arquivos:** #n` — rejeitada pelo Roberto nesta fatia (cresceria cerca de 25%).

**Consequences:**
- a premissa errada continua dependendo do revisor; a sondagem é oferta, nunca passo obrigatório

---

### Decision 7: Os 5 pontos ✨ da s2, cada um no arquivo em que nasceu

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** os 5 avisos da v2.71.0 (DEFINE, Problem Statement).

**Premissas:**
- o `test_ledger_revisao_lint` procura "falta a célula `dano`" na fixture `sem-dano.md`, de cabeçalho de 7 —
  origem: codigo `tests/test_ledger_revisao_lint.py:13` e `sdd/fixtures/revisao/ledger/sem-dano.md` (5 células) · estado: conferida
- o META da revisão do DESIGN guarda `design_sha256=<caminho>=<hash> …` e o `loop` usa `"ausente"` quando a chave do
  DESIGN não está lá — origem: codigo `sdd/bin/sdd-fluxo.sh:733-737` · estado: conferida

**Choice:**
1. `sdd-drive.sh:116` e a linha `REVISAO_DESIGN` da skill `sdd-drive`: "registre cada nota no ledger da revisão com
   rodada=D<n> e, na 8ª coluna, a classe do revisor (`—` sem ela)".
2. Skill `sdd-drive`, na tabela de motivos do exit 20: "BLOQUEADO na revisão do DESIGN por DESIGN mudado (`o DESIGN mudou
   depois da revisão` no motivo): mostre o motivo e pergunte `[D4 · limite de tentativas]` se roda mais uma rodada
   `D<n+1>` com `--teto <n+1>` (LM-083) ou volta o DESIGN ao que foi revisado".
3. `ledger-revisao-lint.sh:287`: com o cabeçalho de 8 e 7 células, "falta a célula `classe`"; com menos de 7, "falta a
   célula `dano` (e a pasta da revisão[, ou a `classe`])", como hoje. O começo "falta a célula" fica.
4. Nota do `## Advisor Ledger` do template web: "Com os scripts de revisão do método, a revisão vai no ledger da
   revisão da frente, com a rodada `D<n>` e a classe; esta seção é o registro sem eles" — sem `sdd/reviews` nem
   `sdd-fluxo.sh`.
5. `sdd-fluxo.sh:743`: com `meta_sha == "ausente"`, o motivo diz "o META da revisão não tem a chave deste DESIGN
   (`<chave>`): a revisão leu outro arquivo; rode a rodada …"; com hash diferente, a frase de hoje.

**Rationale:** cada conserto é 1 a 3 linhas no arquivo que a s3 já abre ou num vizinho dele.

**Alternatives Rejected:**
1. Deixar para depois da F88 — rejeitada pelo Roberto: a frente se encerra e ninguém os pega.

**Consequences:**
- o comportamento do `loop` não muda (a chave ausente continua pedindo rodada); muda a frase

---

### Decision 8: O texto novo da skill cabe nas 500 linhas

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-23 |

**Context:** o `SKILL.md` do starter sai do `web/MODO_WEB.md` (`scripts/starter/modos.tsv:5`) e está com 500 linhas, o
teto do `test_f17c_gerador` e do `test_conversa` (LM-038). O `SKILL.md` do Open tem 380.

**Choice:** no `MODO_WEB.md`, só 1 linha por regra nova (passos 7, 8 e 12 e 2 itens do checklist), apontando para
`references/design-protocol.md`, que recebe o detalhe (Gate de decisão: premissas e sondagem; Gate do File Manifest:
Recuperação; Gate de operabilidade: Interfaces). Para compensar, condensar as listas de 1 palavra por linha dos passos
7 e 8 (rótulos da decisão e colunas do manifest) numa linha cada. O web não cita `sdd/patterns/`. Meta: o `SKILL.md`
gerado com até 500 linhas, medido no Build pelo gerador.

**Rationale:** o detalhe na referência não pesa no teto; o passo aponta para ela.

**Alternatives Rejected:**
1. Pedir para subir o teto — rejeitada: o teto vem da recomendação de Agent Skills (`test_f17c_gerador.py:69`).

**Consequences:**
- quem lê o modo web abre a referência para os detalhes, como já faz no LLM Prompts

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/bin/report-lint.py` | Modify | Decision 1: `camadas_dos_caminhos(root, caminhos)` extraída de `camadas_do_design` | (general) | None |
| 2 | `sdd/bin/design-lint.py` | Modify | Decisions 1 a 5: raiz pelo `sdd/config.yaml`, efeito pelo caminho, `## Recuperação`, `## Interfaces entre camadas`, `sem_cerca`; docstring | (general) | 1 |
| 3 | `sdd/templates/DESIGN_TEMPLATE.md` | Modify | AT-001: `## Recuperação` depois do manifest, `## Interfaces entre camadas` depois de Integration Points, `**Premissas:**` na decisão | (general) | None |
| 4 | `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md` | Modify | AT-001 no web; nota do Advisor Ledger sem `sdd/reviews` nem `sdd-fluxo.sh` (AT-010) | (general) | 3 |
| 5 | `.agents/skills/sdd-design/SKILL.md` | Modify | AT-007, AT-008: passos 3 e 4, passo 8 (as regras novas do lint), Quality Gate; versão 2.19.0 | (general) | 2, 3 |
| 6 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | AT-007, AT-008: passos 7, 8 e 12 e checklist, uma linha por regra; versão 2.19.0 (LM-053) | (general) | 4, 7 |
| 7 | `.agents/skills/sdd-design/web/references/design-protocol.md` | Modify | Decision 8: o detalhe das premissas, da sondagem, da Recuperação e das Interfaces | (general) | 4 |
| 8 | `sdd/bin/sdd-drive.sh` | Modify | AT-009: o texto da ação `REVISAO_DESIGN` com a `classe` | (general) | None |
| 9 | `.agents/skills/sdd-drive/SKILL.md` | Modify | AT-009: a linha `REVISAO_DESIGN` e o roteiro do BLOQUEADO por DESIGN mudado; versão 1.1.0 | (general) | 8 |
| 10 | `sdd/bin/ledger-revisao-lint.sh` | Modify | AT-010: a célula que falta de fato | (general) | None |
| 11 | `sdd/bin/sdd-fluxo.sh` | Modify | AT-010: a frase da chave ausente no META | (general) | None |
| 12 | `sdd/fixtures/f88s3/projeto/sdd/config.yaml` | Create | `layers:` com `api`, `ui` e `sql` para as fixtures de 2 camadas | (general) | None |
| 13 | `sdd/fixtures/f88s3/projeto/sdd/features/DESIGN_DUAS_CAMADAS.md` | Create | 2 camadas com Interfaces e uma migration pelo glob `sql` com Recuperação: passa | (general) | 12 |
| 14 | `sdd/fixtures/f88s3/projeto/sdd/features/DESIGN_DUAS_CAMADAS_SEM_INTERFACES.md` | Create | 2 camadas sem Interfaces: reprova (AT-004) | (general) | 12 |
| 15 | `sdd/fixtures/f88s3/DESIGN_MIGRATION_COM_RECUPERACAO.md` | Create | migration e edge com Recuperação, uma irreversível com estratégia: passa | (general) | None |
| 16 | `sdd/fixtures/f88s3/DESIGN_MIGRATION_SEM_RECUPERACAO.md` | Create | migration e edge sem a linha em Recuperação: reprova (AT-002) | (general) | None |
| 17 | `tests/test_f88_s3_interfaces_recuperacao.py` | Create | um `test_at0NN_*` por AT (AT-001 a AT-010) e a igualdade das `sem_cerca` | (general) | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 |
| 18 | `tests/test_contrato_build_release.py` | Modify | versão da `sdd-design` 2.19.0 (LM-061) | (general) | 5 |
| 19 | `tests/test_f18_f20_textos.py` | Modify | versão da `sdd-design` 2.19.0 | (general) | 5 |
| 20 | `tests/test_f27_textos.py` | Modify | versão da `sdd-design` 2.19.0 | (general) | 5 |
| 21 | `tests/test_f14_drive_textos.py` | Modify | versão da `sdd-drive` 1.1.0 | (general) | 9 |
| 22 | `MANIFEST.txt` | Modify | os arquivos novos das linhas 12 a 17 (LM-037) | (general) | 12, 13, 14, 15, 16, 17 |

**Total Files:** 22

---

## Recuperação

N.A. — nenhuma linha do manifest é migration, edge, cron ou escrita em dado de produção: a fatia muda scripts,
templates, skills e testes do método.

---

## Landmines aplicáveis

> Varredura do passo 4.5 da `sdd-design` (`sdd/bin/playbook-lint.sh --grep`), em 2026-12-23, pelos termos
> design-lint, report-lint, sdd-drive, manifest, heredoc, relpath, as_posix, MODO_WEB, gerador, 500 linhas, ledger,
> cerca, layers, migration, check-versions e MANIFEST.txt; cada entrada aberta inteira.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Regra nova no `design-lint.py` reprova DESIGN montado à mão em teste, self-test ou exemplo do starter | LM-091 | ✔ tratado | as regras só disparam com caminho de migration ou edge, ou com `layers:` de 2 camadas; a troca da cerca não mudou nenhum dos 105 DESIGNs medidos (Decision 5); o Build roda `git grep -lF '## File Manifest' -- tests scripts sdd/bin .agents` e o lint sobre cada molde achado |
| `shall continue to` exige o antes verde; o teste do AT que confere algo novo é recusado | LM-092 | ✔ tratado | o `test_at005` confere só o que já valia (DESIGN de 1 camada, acervo, drive e camadas do `report-lint`); o que é novo fica nos outros ATs |
| O ledger da revisão é um só por frente, e a rodada da fatia nova continua a numeração | LM-083 | N.A. | o ledger desta fatia é `LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s3.md`, novo: as rodadas começam em D1; a LM entra no roteiro do drive (Decision 7, item 2) |
| Versão subida só no `SKILL.md` derruba o gerador do starter | LM-053 | ✔ tratado | `sdd-design` 2.19.0 no `SKILL.md` e no `web/MODO_WEB.md` no mesmo commit (linhas 5 e 6); `test_gerar_starter` antes do gate |
| `SKILL.md` com mais de 500 linhas derruba o gate | LM-038 | ✔ tratado | Decision 8; o Build roda o gerador e o `test_conversa` |
| Versão subida sem os testes que a fixam | LM-061 | ✔ tratado | `git grep` das versões feito neste Design: linhas 18 a 21; nenhuma das 2 skills tem `evals/` |
| Arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | linha 22; build commitado antes do `publish-gate` |

---

## Contrato de aceite

N.A. (1 camada) — a fatia é só do método (bash, Python e Markdown); o passo 1.5 da `sdd-build` decide.

---

## Agent Assignment Rationale

N.A. — o harness deste repositório não tem agentes especialistas para bash ou Markdown do método; todo arquivo fica com
`(general)`.

---

## Code Patterns

**Pattern:** a leitura de cerca é a `sem_cerca` de `sdd/bin/sdd-fluxo.sh:341` — adaptações: nenhuma (cópia com
`ABRE_CERCA`). `vazio_ou_molde` e `celulas` de `sdd/bin/design-lint.py` servem às tabelas novas sem mudança. A leitura de
`layers:` é o `ler_mapa` de `sdd/bin/report-lint.py:256`.

### Pattern 1: efeito e recuperação (`design-lint.py`, depois do manifest em `lint`)

```python
EFEITO_PREFIXOS = ("supabase/migrations/", "supabase/functions/")

# manifest_como_o_drive passa a devolver também {numero: célula do arquivo}; rl = o report-lint.py carregado
caminhos = {n: rl["caminhos_da_celula"](cel) for n, cel in arquivos.items()}   # já com / e normpath (Decision 1)
for n in sorted(arquivos):
    efeitos = [p for p in caminhos[n] if p.startswith(EFEITO_PREFIXOS)
               or (glob_sql and fnmatch.fnmatchcase(p, glob_sql))]
    if efeitos and n not in recuperacao:
        erros.append("linha %d do manifest (%s) mexe em migration ou edge e ## Recuperação não tem linha com o # %d "
                     "(como desfazer, ou a estratégia da operação irreversível)" % (n, efeitos[0], n))
```

### Pattern 2: a função de camadas compartilhada (`report-lint.py`)

```python
def caminhos_da_celula(celula):
    """Os caminhos de uma célula do manifest: os de crase, ou a célula inteira; com / e normalizados (R1 e N1 da D1)."""
    saida = []
    for p in re.findall(r"`([^`]+)`", celula) or [celula]:
        p = p.strip().replace("\\", "/")
        saida.append(posixpath.normpath(p) if p else p)
    return saida

def camadas_dos_caminhos(root, caminhos):
    """{camada} de `layers:` que algum caminho casa (globs com valor; ./ tirado). Usada pelo design-lint (INV-002)."""
    globs = dict((k, v) for k, v in ler_mapa(root, "layers").items() if v)
    achadas = set()
    for p in caminhos:
        p = p.strip()
        if p.startswith("./"):
            p = p[2:]
        achadas.update(c for c, g in globs.items() if fnmatch.fnmatchcase(p, g))
    return achadas
```

---

## Data Flow

1. `design-lint.py <DESIGN>` lê o texto e aplica a `sem_cerca`.
2. Acha a raiz (ancestral com `sdd/config.yaml`), carrega o `report-lint.py` e lê `layers:`.
3. Lê o manifest como o drive (`#` → célula do arquivo), as tabelas de `## Recuperação` e de `## Interfaces entre camadas`.
4. Confere efeito → recuperação, as linhas da recuperação, as camadas → interfaces e o `Criada em`; imprime 🛑 por falta.

---

## Integration Points

| Sistema | Integração | Falha |
|---|---|---|
| `report-lint.py` (mesma pasta) | `importlib` de `camadas_dos_caminhos` e `ler_mapa` | arquivo ausente ou erro no carregamento ⇒ 🛑 `não consegui carregar sdd/bin/report-lint.py` e exit 1 (nunca passa em silêncio sem contar camadas) |

---

## Interfaces entre camadas

N.A. — o projeto não declara `layers:` e a fatia é toda do método (1 camada).

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| texto | AT-001: as 2 seções, as colunas, as regras, `**Premissas:**` com as 4 origens e os 2 estados, nos 2 templates; colunas do manifest iguais às da `origin/main` gravada; Components e Integration Points iguais (o AT-006 da s2 segue) | `unittest` | os 10 ATs verdes, cada um vermelho antes |
| unit (script real) | AT-002: as fixtures 15 e 16; variações geradas no teste (só migration, só edge, glob `sql` com o projeto 12, DESIGN numa pasta sem `sdd/config.yaml`, `sdd/config.yaml` que é uma pasta (ilegível: reprova com "não consegui ler"), o caminho escrito `.\supabase\migrations\1.sql`, `./supabase/./migrations/1.sql` e `supabase/migrations/../migrations/1.sql`); mensagem com o `#` e o caminho com `/`; `camadas_do_design` do `report-lint.py` conta o caminho `./src/./api/x.py` na camada `api` | `unittest` | |
| unit | AT-003: `#` inexistente, `Reversível?` = `talvez`, `Como desfazer` vazio, `—` e com chaves, irreversível sem estratégia | `unittest` | |
| unit | AT-004: fixture 14 (reprova, nomeia `api, ui`), fixture 13 (passa), `Criada em` = `9` inexistente e `talvez` (reprova), `existente` e `#3` (passa) | `unittest` | |
| regressão | AT-005: `DESIGN_VALIDO.md` passa; a fixture 13 sem `layers:` (copiada para pasta sem config) passa sem Interfaces; o acervo (todo DESIGN de `sdd/features` e `sdd/archive` com o exit da `origin/main`); `sdd-drive.sh` semeia o `**Total Files:**` da fixture 15 com a Recuperação logo depois do manifest; `camadas_do_design` dá o mesmo número antes e depois sobre a fixture 13 | `unittest` | antes verde (LM-092) |
| unit | AT-006: Recuperação e Interfaces só dentro de cerca de 4 crases com 3 dentro, com rótulo e de tis (a regra continua reprovando); migration só dentro da cerca (não dispara); igualdade da `sem_cerca` do lint e do `sdd-fluxo.sh` sobre 8 textos | `unittest` | |
| texto + gerador | AT-007, AT-008: os termos da skill e do modo web (as seções, as 4 origens, a sondagem com as 6 travas); `gerar-starter.py` numa pasta temporária, `SKILL.md` da `sdd-design` com até 500 linhas e sem `sdd/patterns/` | `unittest` | |
| texto | AT-009: `ACOES["REVISAO_DESIGN"]` do `sdd-drive.sh` e a linha da skill com `classe`; o roteiro do BLOQUEADO com `[D4 · limite de tentativas]` e `--teto` | `unittest` | |
| unit | AT-010: o `ledger-revisao-lint.sh` com 7 sob 8 (`classe`) e 6 sob 7 (`dano`); o `loop --design` com um META que cita outro DESIGN (frase da chave ausente) e com hash diferente (frase de hoje); a nota do template web | `unittest` | |
| regressão | suíte inteira, `sdd-fluxo.sh --self-test`, `test_windows.py`, `RaioDoHeredocNoWindows`, `test_gerar_starter`, `test_conversa` | `verify-gate.sh` | exit 0; o `test_python_resolver.Limpeza` falha só na sessão do Claude (guarda do `rm`), então a rodada que vale é a do Terminal ou a da CI |

**Sabotagens** (cada uma numa cópia descartável; o teste do AT tem de ficar vermelho):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-002 | `sdd/bin/design-lint.py` | `if efeitos and n not in com_recuperacao:` | `if False:` | a migration sem Recuperação passa |
| AT-004 | `sdd/bin/design-lint.py` | `if len(camadas) >= 2` | `if len(camadas) >= 3` | o DESIGN de 2 camadas sem Interfaces passa |
| AT-003 | `sdd/bin/design-lint.py` | `if reversivel not in ("sim", "não"):` | `if False:` | o `Reversível?` = `talvez` passa |
| AT-006 | `sdd/bin/design-lint.py` | `cerca = m.group(1)` | `cerca = None` | a Recuperação dentro da cerca de 4 crases atende a regra |

---

## Error Handling

| Caso | Comportamento |
|---|---|
| `report-lint.py` ausente ou que não carrega | 🛑 com o motivo, exit 1 |
| `sdd/config.yaml` ausente, ou sem `layers:` | sem camadas: só a regra de migration e edge vale |
| `sdd/config.yaml` achado e ilegível (sem permissão, pasta com esse nome) | 🛑 `não consegui ler sdd/config.yaml …`, exit 1 |
| Linha do manifest sem `#` numérico | como hoje (erro do manifest); não entra na conferência de efeito |
| `## Recuperação` sem tabela e sem efeito | passa |
| Tabela de Recuperação sem a coluna `Reversível?` ou `Como desfazer` | 🛑 `## Recuperação sem a coluna …` |

---

## Configuration

N.A. — a fatia lê `layers:` do `sdd/config.yaml`, que já existe, e não cria chave nova.

---

## Segurança

1. Onde mora cada segredo: N.A. — nenhum segredo novo nos scripts; na sondagem da skill, a credencial de conexão nunca
   vai ao DESIGN, à consulta mostrada nem ao trace (G16, Decision 6).
2. Quem vê e quem muda cada tabela: N.A. — sem banco no método; a sondagem só lê.
3. Credencial de cada agente ou integração: o agente da sondagem usa só leitura, uma consulta por premissa, com o OK da
   pessoa antes; recusa ou falta de acesso deixa a premissa `pendente` (Decision 6).
4. Cabeçalhos e CORS do host: N.A. — sem host.
5. Itens aplicados no Define: S20 → as 6 travas da sondagem escritas nas 2 variantes da skill, conferidas pelo AT-008;
   S05 recusada (sem campo de usuário); S18 já atendida (AT-011 da s1).

---

## Desempenho

N.A. — sem tabela, migration, consulta nem função de banco do produto (linha Desempenho do DEFINE).

---

## Observability

N.A. — scripts de linha de comando sem log contínuo.

---

## Advisor Ledger

A revisão deste DESIGN vai no ledger da revisão, `sdd/reviews/LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s3.md`, com
`rodada=D<n>` e a classe; o `loop --design` grava a conclusão com o hash.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-23 | design-agent | Versão inicial |
| 1.1 | 2026-12-23 | design-agent | Revisão D1: R1 (o `.\` do Windows escapava da regra) e N1 do auditor (o `./` no meio escapava), ambos HIGH e o mesmo ponto, aplicados na Decision 1, na Decision 2, nos Patterns 1 e 2 e no AT-002 da estratégia de testes: a normalização (`\` → `/` e `posixpath.normpath`) fica em `caminhos_da_celula`, a função dos 2 leitores |
| 1.2 | 2026-12-23 | design-agent | Revisão D2: R1 HIGH (o `sdd/config.yaml` ilegível era tratado como "sem `layers:`" e dispensava as 2 regras) aplicado na Decision 1, no Error Handling, na Architecture e no AT-002 da estratégia: achado e ilegível ⇒ 🛑. Junto: a marca da sondagem na Decision 6 passa a `[D1 · não se desfaz]` (a `[D3 · custo ou risco]` não existe no `PERGUNTA_DECISAO.md`) e a sabotagem do AT-002 cita `com_recuperacao`, o nome do código |
| 1.0 | 2026-12-23 | design-agent | [auto] o flag de LLM Prompts segue `false` — porque o re-check só achou `sdd/review/prompts/v2/reviewer-design.md`, citado e não editado · para desfazer: registrar a virada do flag aqui e acrescentar a seção do inventário |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_DESIGN_CONFERIDO_s3.md`
