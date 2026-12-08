# INVESTIGAÇÃO: PLAYBOOK_ID_4_CARACTERES

Conferido em: 2026-12-08 · Commit: 580027f · Vale até: o início do Build (código: até um arquivo citado mudar; dados: 7 dias)
Pergunta de partida: O playbook chegou ao LM-999; uma lição LM-1000 é lida como LM-100 e colide. Onde o ID está fixo em 3 dígitos?

## O que descobrimos

- O `--aplicar` do curador grava `LM-1000` depois do LM-999, o lint recusa esse cabeçalho e uma segunda aplicação grava outro `LM-1000`: o curador não enxerga o bullet que ele mesmo gravou (I-01, I-02, I-03).
- O `contexto-lint.sh` e o `patterns-lint.sh` extraem `LM-[0-9]{3}`: num texto que cita `LM-1000`, leem `LM-100` (I-07, I-08).
- O ID está fixo em 3 dígitos em 4 scripts: o lint, o curador (17 regex e 2 formatadores), o contexto-lint e o patterns-lint (I-04 a I-12).
- As invariantes (INV) não têm o limite: já aceitam 3 dígitos ou mais e numeram `INV-1000` depois do INV-999; só a `origem=` delas fixa o ID da lição em 3 dígitos (I-13, I-14).
- O `papel-medir.sh` já aceita `LM-\d{3,}`, mas `\d` não casa letra: muda junto se o formato novo tiver letra (I-15).

## 1. Como funciona hoje

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | O próximo ID é o maior número entre ativos e tombstones + 1, lido como inteiro dos caracteres depois de `LM-` | sdd/bin/playbook-curator.sh:283 |
| I-02 | codigo | O `--aplicar` formata a lição nova com `LM-%03d`: depois de 999 sai `LM-1000`, com 4 dígitos | sdd/bin/playbook-curator.sh:857 |
| I-03 | codigo | O curador só lê bullet `^- \[(LM-\d{3})\]`: o `LM-1000` gravado por ele não é lido, e o próximo `--aplicar` gera outro `LM-1000` (reproduzido em 2026-12-08 com a fixture válida renomeada para LM-999) | sdd/bin/playbook-curator.sh:115 |
| I-04 | codigo | O lint só aceita cabeçalho e tombstone com `LM-[0-9]{3}` (HDR_RE e TOMB_RE): `- [LM-1000]` sai "cabeçalho fora da gramática" | sdd/bin/playbook-lint.sh:74 |
| I-05 | codigo | O parser do lint (base do `--grep`, `--grep-all`, `--anti-collapse`, `--check-fichas`, `--stats` e da unicidade) só reconhece `\[LM-[0-9][0-9][0-9]\]` | sdd/bin/playbook-lint.sh:56 |
| I-06 | codigo | O candidato da colheita recebe o ID por `LM-%03d` sobre `self.proximo` | sdd/bin/playbook-curator.sh:660 |

## 2. Quantos casos reais

O SDD Open não tem banco; o dado é o próprio playbook. Os números do projeto que usa o Open ficam lá (só o fato informado).

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-16 | codigo | O playbook do próprio Open vai até LM-076: o pacote não é afetado hoje, só o projeto que o usa | sdd/playbook.md:92 |
| I-17 | informado | Num projeto que usa o Open, o playbook chegou ao LM-999 no lote de 2026-12-08 e 2 entradas de lição nova foram recusadas | Roberto, 2026-12-08 |

## 3. Todas as variantes

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-18 | codigo | O ID aparece em 4 formas no playbook: bullet ativo, tombstone (`☠`), descarte nas invariantes (`- [LM-nnn] descartado`) e `origem=` da invariante | sdd/bin/playbook-curator.sh:120 |
| I-19 | codigo | E em 5 formas de linha de delta: contador, `promovido_para=`, `TOMBSTONE`, `REFINE` e `REMOVER LM-nnn` | sdd/bin/playbook-curator.sh:287 |
| I-20 | codigo | E nas linhas da colheita (`DELTA`, `SUGESTAO mordeu?`, `PROMOVER?`, `IGNORADO`, `INV_PENDENTE`, `CANDIDATO #n → LM-nnn`), relidas pelo `--conferir-bloco` | sdd/bin/playbook-curator.sh:1405 |

## 4. Todos os caminhos

Varredura: LM-[0-9]{3}, LM-\d{3}, LM-\d{3,}, LM-[0-9][0-9][0-9], LM-%03d, INV-\d{3,}, INV-%03d, [3:], [4:], LM-nnn, LM-[0-9]+

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-07 | codigo | lê: o contexto-lint extrai `LM-[0-9]{3}` sem fronteira e confere no playbook; `LM-1000` vira `LM-100` | sdd/bin/contexto-lint.sh:203 |
| I-08 | codigo | lê: o patterns-lint tem a mesma extração, com o mesmo corte | sdd/bin/patterns-lint.sh:155 |
| I-09 | codigo | lê: `RE_LM` acha ID em texto livre da colheita com fronteira à esquerda e `(?!\d)` à direita: `LM-1000` não é truncado, só ignorado | sdd/bin/playbook-curator.sh:112 |
| I-10 | codigo | lê: as 4 formas de delta (contador, promoção, TOMBSTONE, REFINE) usadas pelo `--aplicar`, `--conferir-entrada`, `--cruzar` e `--conferir-bloco` | sdd/bin/playbook-curator.sh:287 |
| I-11 | codigo | lê: o `--conferir-bloco` relê a colheita com `LM-\d{3}` em 7 padrões, sem fronteira à direita | sdd/bin/playbook-curator.sh:1400 |
| I-12 | codigo | lê: `REMOVER` aceita `INV-\d{3,}` mas só `LM-\d{3}` (no `--aplicar-inv` e no `--conferir-bloco`) | sdd/bin/playbook-curator.sh:1249 |
| I-21 | codigo | lê: o `--conferir-bloco` compara a colheita guardada com a refeita pelo ID das linhas DELTA e SUGESTAO, com `LM-\d{3}` | sdd/bin/playbook-curator.sh:2052 |
| I-22 | codigo | lê: a `--colher --inv` relê os próprios `INV_PENDENTE LM-\d{3}` | sdd/bin/playbook-curator.sh:1009 |
| I-23 | codigo | lê: o hook pre-commit (H4) chama o `--anti-collapse` do lint: herda o parser de I-05 | sdd/hooks/pre-commit:223 |
| I-24 | codigo | lê: um teste do pacote proíbe `\bLM-[0-9]{3}\b` em skills; não lê playbook, não muda | tests/test_f22_versao.py:553 |
| I-25 | codigo | Skills, templates e docs citam o ID só como `LM-nnn` (marcador); a gramática documentada é a de docs/playbook-curation.md | docs/playbook-curation.md:103 |

Quem grava o ID é só o curador (`--aplicar` I-02 e a colheita I-06); o lint e o hook só leem. Não há outro caminho que
crie ID: a skill manda propor e o lote aplicar pelo curador.

## 5. O que já existe parecido

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-13 | codigo | As invariantes já aceitam `INV-\d{3,}` e numeram por `max(int(id[4:])) + 1` com `INV-%03d`: depois do INV-999 sai INV-1000, que o próprio `RE_INV` lê | sdd/bin/playbook-curator.sh:1010 |
| I-15 | codigo | O `papel-medir.sh` lê `LM-\d{3,}`: aceita 4 dígitos, mas não letra | sdd/bin/papel-medir.sh:65 |

## 6. Dados faltantes ou sujos

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-26 | nao_verificado | Se o playbook do projeto já tem algum `LM-1000` gravado por uma aplicação anterior (o lote recusou as 2 entradas, então o esperado é que não) | falta: rodar o lint no playbook do projeto, fora do Open |

## 7. Decisões, perguntas abertas e fora do escopo

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-14 | codigo | A `origem=` da invariante e o descarte fixam o ID da lição em 3 dígitos | sdd/bin/playbook-curator.sh:122 |
| I-27 | inferido | Um formato só de dígitos (LM-1000) colide visualmente e por prefixo com LM-100 em todo `grep` sem fronteira; um formato que começa por letra não tem prefixo numérico comum | de I-07, I-08 |

- D-1: o ID novo começa por letra, para nunca ter prefixo comum com um ID de 3 dígitos (base: I-27, I-07).
- D-2: as invariantes não mudam de formato; só a `origem=`, o descarte e o `REMOVER` passam a aceitar o ID novo (base: I-13, I-14, I-12).
- D-3: uma função só define o formato, a ordem e o próximo ID no curador; o lint usa a mesma regex (base: I-01, I-04, I-05).
- D-4: fora do escopo: renumerar, reescrever o playbook ou mudar o marcador `LM-nnn` dos documentos (base: I-25).
