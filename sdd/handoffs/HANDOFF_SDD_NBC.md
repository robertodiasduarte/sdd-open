# HANDOFF: Revisão das NBC no DEFINE (F79, fatias 1 e 2: a skill sdd-nbc-review e a atualização periódica da base)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_NBC |
| **Código** | F79.1 |
| **Objetivo** | o aluno contador ter, depois do Define, uma revisão dos requisitos contábeis do DEFINE contra as Normas Brasileiras de Contabilidade, decidindo ele achado a achado, e as bases NBC se manterem em dia com o CFC sem tocar na base do aluno sem ele decidir |
| **Status** | ✅ fatias 1 (v2.62.0) e 2 (v2.63.0) publicadas |
| **Última sessão** | 2026-12-21 |
| **Branch / pasta** | `sdd-nbc-s2` · `~/rdd-worktrees/sdd-open-sdd-nbc-s2` |
| **Artefatos** | `sdd/archive/SDD_NBC/` (BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, ledgers de revisão e avaliações, das duas fatias) |
| **Verify Gate** | exit 0 sobre o código da s2 (4.517 testes, 11 pulados), no terminal do Roberto (`RELEASE-gate.log`); a CI do Windows, que reprovou a 1ª tentativa de publicação, passou nos 16 pedaços depois do conserto |
| **Curadoria** | na fila: `sdd/curadoria/fila/SDD_NBC/20261221T014045Z` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-20 · s2 · 2.63.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.63.0 no mesmo commit) · trilha completa · e829d86f
- 2026-12-19 · s1 · 2.62.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.62.0 no mesmo commit) · trilha completa · 5a5335b4
<!-- publicado:fim -->

A Release v2.63.0 aponta para o commit `830edd00`, o corrigido: a 1ª tentativa (`e829d86f`) foi barrada pela CI do Windows e a tag foi apagada e recriada.

## Feito

- **s1 (v2.62.0):** skill `sdd-nbc-review` 1.0.0 e as 9 bases NBC em `sdd/kb/nbc-*`; revisor fresco com um veredito por AT; `nbc_review.py` confere cada regra citada; gabarito de 10 casos, 10 de 10.
- **s2 (v2.63.0):** `sdd-nbc-review` 1.1.0. Um robô do GitHub (`nbc-cfc.yml`, todo dia 1 às 09h17 UTC, mais disparo à mão) confere no site do CFC as fontes das 9 bases (SHA-256 contra `scripts/nbc_cfc.json`, normas novas nas listas) e abre um aviso quando algo mudou, sem gravar na base nem chamar IA. A skill avisa o aluno da semente nova e ele decide regra a regra (`decidir`: trazer, recusar, adiar), com a regra antiga ganhando data final e o texto que saiu guardado. O veredito "fora da jurisdição" exige o trecho do DEFINE que nomeia o país, e a fronteira vigia a pasta da skill instalada fora do projeto. A 1ª conferência real achou 49 fontes iguais, 3 mudadas e 0 novas.

## Decidido pelo agente (sem perguntar; dizer se algum não vale)

- A trava do `decidir` no Windows usa um byte além do fim de `sdd/kb/_index.yaml` (não cria arquivo na base do aluno); sem trava possível, a skill se recusa a gravar.
- Cancelei as execuções da CI da 1ª tentativa e a execução da principal sem tag (publicaria a v2.63.1 sozinha).

## Falta

- ✨ **Atualizar as 3 normas que mudaram no CFC** (NBC TG 12 R1, NBC TG 36 R3, NBC TG 40 R3): o robô avisa todo mês até isso ser feito, e só se faz a pedido do Roberto.
- ✨ **Endurecer a lista de países** do "fora da jurisdição" e a **lista de palavras do AT-013** (4 letras); **3 caminhos cortados nos catálogos** (NBCTG03R3, NBCTG09R1, CTG07R1). Risco aceito pelo Roberto no DEFINE 1.4: nome de país como sobrenome, cidade ou marca pode passar como "fora da jurisdição"; o trecho aparece no relatório.
- ✨ **F86 (roteiro):** aviso de versão nova no SDD Starter.
- ✨ **1º disparo à mão do robô** (`workflow_dispatch`) para validar a rede do runner do GitHub.
- ✨ **Pontos que só o revisor pega:** nome de campo como `receita_bruta`, o verbo "debitar" e data impossível no escopo.
- ✨ **O mapa do caminho do guia do aluno** (`docs/pt-BR/guia-do-aluno.md`) não mostra a `sdd-nbc-review`.
- ✨ **AT-009 do caso real do Conciliador:** o gabarito aceita "de acordo" ou "incompleto"; o Roberto pode pedir só "de acordo".
- 🐛 **Código de revisão com letras de família da base (ex.: `REV-02`)** é lido como regra citada e reprova o relatório; a mensagem diz o que corrigir.
- 🐛 **`test_python_resolver` trava dentro do Claude Code** (protetor do `rm`); o Verify Gate segue rodando no terminal do Roberto.
- 🐛 **`anexar-bruto.sh` nunca funciona aqui:** o GitHub recusa anexo em Release imutável (HTTP 422); a evidência bruta fica em `sdd/reports/evidence/`.
- 🐛 **Push de main e tag juntos não é atômico:** com a principal recusada, a tag subiu sozinha; usar `git push --atomic` na próxima.

## Definition of Done

- [x] AT-001 a AT-013 da s2 verdes (125 testes das NBC), cada um com o vermelho antes gravado
- [x] Verify Gate em 0 sobre o código final no terminal do Roberto
- [x] Avaliador de contexto fresco em 3 ciclos e revisão externa em 4 rodadas (15 achados aplicados, 1 rebatido)
- [x] CI do Windows, do macOS e do Linux verdes na v2.63.0
- [x] Release v2.63.0 publicada no GitHub com pacote, somas e atestado

## ⛔ Landmines desta feature

- As bases do aluno nunca são sobrescritas pela skill; só o `decidir`, regra a regra e por decisão dele, mexe na base.
- O alarme separa o órgão da conta só por "Receita Federal/Estadual/Municipal" (decisão do Roberto, D6): não afrouxar para "a Receita".
- Conferir id de regra em todo o relatório exige filtrar pela família (TG, ITG, CTG, OTCFC, REV), senão SAF-T, UTF-8 e SHA-256 reprovam relatório válido.
- Ids da NBC TG 48 têm ponto (`TG48-3.1.1-…`).
- Teste novo não escreve `os.name`, `os.geteuid` nem `sys.platform`: usar as constantes de `tests/apoio.py` (SEM_CHMOD, SEM_SYMLINK, SEM_GH_FALSO, SEM_RECUSA_RAPIDA…), senão o `test_windows` reprova.
- Nunca deixar `__pycache__` na pasta de uma skill (use `python3 -B`): o `test_f66_abertura` reprova.
- A Release do GitHub é imutável depois de publicada.

## Eventos

- 2026-12-21 — Roberto: "pode" para enviar o conserto do Windows, apagar a tag `v2.63.0` e recriá-la no commit corrigido.
- 2026-12-20 — Roberto: "pode" para o push e a tag da v2.63.0; a CI do Windows reprovou e a Release não saiu.
- 2026-12-20 — Roberto aceitou parar a revisão externa na 4ª rodada e rodou o Verify Gate no terminal dele (a 1ª rodada saiu vermelha com 2 falhas, corrigidas).

## Veredito

- v2.63.0: CONCERNS (avisos no `s2_v2.63.0.yaml`), estado shipado.
