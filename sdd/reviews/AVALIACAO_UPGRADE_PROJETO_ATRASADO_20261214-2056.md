# AVALIACAO UPGRADE_PROJETO_ATRASADO — ciclo 2 (20261214-2056)

veredito: PASS — 9/9 ATs PASS por execução, sobre HEAD b010f933 (merge da origin/main v2.57.0); check-versions --base origin/main e publish-gate (G1–G5) com exit 0. 3 observações, nenhuma bloqueia. Evidência: sdd/reports/evidence/UPGRADE_PROJETO_ATRASADO/AVAL-c2-*.log.

Bloco do avaliador (contexto fresco, modo veredito), verbatim:

<<<AVALIACAO
FEATURE: UPGRADE_PROJETO_ATRASADO · ciclo: 2 · modo: veredito · HEAD b010f933 · 2026-12-14

veredito: PASS

Os 9 ATs passaram em sondas executadas. O motivo do NEEDS_WORK do ciclo 1 (a branch atrás da origin/main) foi resolvido. Depois de `git fetch`, a branch está 21 commits à frente e 0 atrás da origin/main, e a origin/main é ancestral da HEAD. `/usr/bin/python3 scripts/check-versions.py --base origin/main` sai 0. A `sdd-roadmap` está na 1.10.0, e a origin/main está na 1.9.0.

O publish-gate também rodou e passou, com `montar-pacote.sh` e `PUBLISH_GATE_MODE=ci` (G1 a G5, exit 0).

Os logs deste ciclo estão em `sdd/reports/evidence/UPGRADE_PROJETO_ATRASADO/AVAL-c2-*.log`: `check-versions`, `f73`, `salto`, `at003`, `pacote-atrasado`, `check-updates-config`, `na-ficha`, `receita`, `docs`, `publish-gate`, `at009-modulos`.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `salto.sh`: projeto do `git archive v2.47.2` com `init` da v2.47.2 (exit 0). Editado e commitado `.agents/skills/sdd-build/SKILL.md`. Depois, `upgrade --yes` do pacote da árvore. | Não editados iguais ao pacote; editado byte a byte igual; `.novo` e `.diff` ao lado; registro na versão do pacote; `RESULTADO: ATUALIZADO, 1 PARA MESCLAR`; 0 commits; índice vazio | exit 0 e `ATUALIZADO, 1 PARA MESCLAR`. Editado intocado (sha igual). `.novo` igual ao do pacote, `.diff` existe. Registro de `versao: v2.47.2` para `v2.57.0-30-gb010f933`. 350 instaláveis conferidos, 0 diferentes. Commits 3 antes e 3 depois; índice vazio. | PASS |
| AT-002 | O mesmo projeto, com a fila criada antes do salto pelo gravador da v2.47.2 (`criar` e `incluir` com `--push`, num remoto bare local) | `decisao` sem argumentos sai 64 com `decisao pede o <ID> da frente e --texto`; `--push` grava `sdd/decisoes/F1.md`; `--checar` sai 0 | Antes do salto: `verbo desconhecido: decisao`. Depois: exit 64 com o texto esperado, 0 ocorrências de "verbo desconhecido" ou "remoto origin". `decisao F1 --texto … --push` sai 0; `origin/main:sdd/decisoes/F1.md` tem `DEC-1 · 2026-12-14 · proposta · …`. `decisoes --checar`: `RESULTADO: OK`, exit 0. | PASS |
| AT-003 | `GITHUB_ACTIONS=true SDD_F73_TAG=v0.0.0-nao-existe`; o mesmo sem `GITHUB_ACTIONS`; `SDD_F73_TAG=v1.0.0` (init falha); grep em `publish-gate.yml` | CI sem a tag: falha. Fora do CI: pula com motivo. `init` velho ≠ 0: falha. | CI sem a tag: FAILED (failures=2), exit 1. Fora do CI: `skipped 'sem a tag … o salto real só roda no CI…'`. `init` v1.0.0 exit 127: FAIL "AT-003: o init da v1.0.0 saiu 127". `publish-gate.yml` com `fetch-depth: 0` e `unittest discover -p 'test_*.py'`. | PASS |
| AT-004 | `atrasado.sh`: remoto público local com `publicada` em v9.9.9; pacote clone e pasta de `git archive`; `upgrade --yes`, `upgrade --dry-run`, `init --yes`, `init --dry-run`; foto do projeto com `.git` | exit 64 sem mudar byte; versões; clone ⇒ `checkout publicada`; pasta ⇒ `<Releases>/tag/<v>` | Os 8 casos: 64, foto igual. Mensagem "este pacote (v2.57.0-30-gb010f933) está atrás da última versão publicada (v9.9.9)… Nada foi escrito." Clone: `git -C <pacote> fetch … checkout publicada … pull`. Pasta: `…/releases/tag/v9.9.9`. As duas trazem `SDD_OPEN_CHECK_UPDATES=0`. | PASS |
| AT-005 | Exit 20 (remoto inexistente) contra `SDD_OPEN_CHECK_UPDATES=0`, em `upgrade` e `init`. Exit 30 (`cfg30.sh`, `open.check_updates: false`, pacote atrasado diante de v9.9.9) em `upgrade --yes`, `--dry-run` e `init`. | 20: 1 linha `ℹ️  versão do pacote: não conferida — …`, mesmo exit, mesma foto. 30: mesma saída da desligada. | 20: 1 linha, exit 0, foto igual; no `upgrade`, a desligada mais essa linha. 30: `upgrade --yes` e `--dry-run` idênticos, foto igual. No `init`, foto igual e uma linha difere (O2). | PASS |
| AT-006 | `naficha.sh`: fila em `main` com F1, F2, F3; F1 com CRLF, BOM, comentário, marcadores `-` `*` `1.`, continuação, marcador só com comentário, parágrafo e cerca com `##`; F2 só com o molde; F3 sem ficha; pasta de trabalho noutra branch e suja | Itens `<ID> · <k> · <texto>` da padrão e contagem. Exits 0/10/11/64. Nada muda. | 6 itens da F1, da `main`. Comentário e marcador vazio fora. `## não corta` não cortou. Contagem `F1: 1 decisão(ões) no registro sdd/decisoes/F1.md`. F2 → 10; F3 e F9 → 11; `../x` → 64; com `--checar` → 64; sem fila → 11. Foto igual. | PASS (ver O1) |
| AT-007 | Seção "Decisões que estão nas fichas" da `sdd-roadmap`; receita executada com `decisao F1 --texto …` sem `--push` (proposta, `--por agente`, `--decidida --por Ana --data 2026-12-10`); `git ls-remote` antes e depois | Leitor; o já registrado não volta; uma por vez; linha sem `--push` antes do OK; `--por` primeiro nome ou papel; nunca editar nem apagar a ficha | Seção cobre todos os pontos. Gravador sem `--push` mostra a linha e diz "não enviado". Remoto inalterado. | PASS |
| AT-008 | `ls`, links no disco, grep dos termos, contagem do bloco ```text da seção 6 | Páginas ligadas entre si e dos dois `upgrade.md`; comandos; caso anterior à v2.55.0; pacote atrasado; texto pronto ≤ 600 | Páginas existem, links resolvem; comandos `upgrade --dry-run` e `upgrade`; v2.55.0; "Pacote atrasado" / "Package behind". Texto pronto: 512 caracteres nas duas. | PASS |
| AT-009 | Módulos `test_f22_*`, `test_f51_*`, `test_f55_*`, `test_sdd_open`, `test_f33*`, `test_f38*`, `test_f62*`; `test_f73 -v`; suíte do `DRIVE-gate-r2.log` (mesma HEAD) | Verde | 454 testes OK. `test_f73`: 10 OK. DRIVE-gate-r2: 4230 OK, `GATE VERDE`. | PASS |

ACHADOS (nenhum bloqueia o veredito)

- O1 (observação; o A2 do ciclo 1). No `--na-ficha`, as linhas da cerca de código viram item (`F1 · 5 · ``` ## não corta ````). Reprodução: `naficha.sh`. O `test_at006` espera esse item e o DEFINE só exige que a seção não seja cortada; a receita vai propor esse item e a pessoa recusa.
- O2 (observação). No `init` com `open.check_updates: false`, uma linha difere da execução com `SDD_OPEN_CHECK_UPDATES=0`: `ℹ️  versão nova: checagem desligada (SDD_OPEN_CHECK_UPDATES=0 no ambiente)` contra `(open.check_updates: false em sdd/config.yaml)`. Vem do doctor que o `init` roda no fim, anterior à F73; o `pacote_em_dia` não imprime nada. Exit e foto iguais; no `upgrade`, idêntica.
- O3 (observação, previsto). Se o arquivo editado for o próprio `sdd/bin/roadmap.sh`, ele fica na v2.47.2 depois do salto (editado intocado) e `decisoes --checar` responde `comando desconhecido: decisoes` até a pessoa mesclar o `.novo`. Fora do escopo do DEFINE.
- Nota sobre as sondas: a 1ª sonda de config em `atrasado.sh` acrescentou um 2º bloco `open:` (erro da sonda; a certa é `cfg30.sh`); um `velho.tar` criado por engano na raiz foi removido. Nenhum arquivo do projeto foi editado.
>>>
