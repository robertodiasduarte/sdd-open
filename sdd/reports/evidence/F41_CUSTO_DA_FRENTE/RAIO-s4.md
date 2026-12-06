# Raio de impacto — F41 s4

Três superfícies, cada uma conferida por um agente fresco com o brief `references/raio-de-impacto.md` e só os 5 campos.
Invariantes: `sdd/invariants.md` (INV-001 a INV-004), nenhuma tocada.

## 1. Comando `sdd/bin/marca-fase.sh` (fases `total` e `arredondamento` saem 64)

Nenhum consumidor quebra. As skills de fase chamam com nomes fixos (`.agents/skills/sdd-brainstorm/SKILL.md:78`,
`sdd-define/SKILL.md:75`, `sdd-ux-review/SKILL.md:85`, `sdd-design/SKILL.md:70`, `sdd-build/SKILL.md:74`,
`sdd-release/SKILL.md:91`), e os papéis com `papel-<papel>` (`sdd-build/references/contexto-fresco.md:40`). A tabela de
exits em `docs/cli-conventions.md:106` ("fase inválida" ⇒ 64) continua valendo. `tests/test_f23_custo.py` (35) e
`tests/test_f23b2_papeis.py` (56) verdes.

## 2. `sdd/bin/custo-feature.sh` — `ler_trace` e `ler_fases`

Nenhum consumidor quebra. `modo_feature` (l.822) recebe uma marca a menos; `intervalos` (l.664) fecha a fase vizinha como
fecharia sem ela; `por_fase` (l.1253) já levava None para `fora das fases`; o escritor do `CUSTO_<F>.md` (l.730-745) só
escreve `↳ arredondamento` como sub-linha, então relatório legítimo não é recusado; o `--quadro` (l.1527) não usa
`ler_fases`; `roadmap-publicar.sh:251` consome só o `--quadro`.

## 3. Texto e versão da `sdd-release` (2.28.1) e o fragmento `MARCA_FASE.md`

**Quebrava:** `.agents/skills/sdd-release/SKILL.md:365`, o item 16 (commit de papel). Ele tem lista fechada ("`git diff
--cached --name-only` só com esses") e sai antes do Encerramento, onde o custo era gravado; a frase nova da s4 mandava o
`CUSTO_{F}.md` e o `sdd/traces/{F}.jsonl` para esse commit, que pelo texto já tinha saído sem eles. A prática da F41
(`272e159`) já fazia o contrário do item 16.

Conserto (`1a70fcc`): o item 16 roda antes `marca-fase.sh fim release {F}` e `custo-feature.sh {F}` (e o custo da frente,
com a fila) e nomeia `sdd/reports/CUSTO_{F}.md`, `sdd/traces/{F}.jsonl` e `sdd/reports/CUSTO_FRENTE_<ID>.md`; o
Encerramento diz "Antes do commit de papel (item 16)". Teste: `test_at027_commit_de_papel_leva_o_custo_e_as_marcas`,
vermelho no texto anterior (`RAIO-S4.antes.log`) e verde no conserto (`RAIO-S4.log`).

O resto: os 9 testes que fixam a versão estão em 2.28.1; `check-versions.py` verde; o starter não tem troca da
`sdd-release` e leva o `MODO_INICIANTE.md`, já em v2.28.1; o fragmento bate com o código.

Resultado: um consumidor quebrado, consertado antes do OK.

Segurança (0c, lista fixa): S11 nada achado (`seguranca-varredura.sh --segredos`); S16 nenhum `eval`/`exec` novo; S17 o
`marca-fase.sh` mantém o padrão que barra quebra de linha e controle; S05, S10, S18, S19 e S20 N.A. (sem banco, sem
dependência nova, sem agente novo).
