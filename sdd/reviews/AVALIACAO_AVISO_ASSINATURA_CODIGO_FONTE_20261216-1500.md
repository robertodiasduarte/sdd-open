<<<AVALIACAO
feature: AVISO_ASSINATURA_CODIGO_FONTE · ciclo: 1 · commit avaliado: 4c903de9
veredito: PASS
(os 10 ATs passam pela letra do DEFINE; há 1 achado fora da letra do AT-006, com correção de uma linha que recomendo antes de publicar)

Método: sondas próprias num clone, numa worktree, no pacote e em projetos reais do `init`, mais o verify gate inteiro. Nada lido só por diff. Não há superfície visual, então não há roteiro clicável.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `abertura.sh` num clone limpo: com e sem `--inicio`, com e sem `origin`, com `--raiz` de fora, com commit próprio e HEAD solto. Soma de todos os arquivos (inclusive `.git`) antes e depois de abertura e `verificar` | só a ℹ️, exit 0, nada escrito | só a ℹ️ em todas; exit 0; soma e contagem (13113 entradas) iguais. A soma cobre as rodadas com `origin`; sem `origin`, quem confere é o teste da frente | PASS |
| AT-002 | `git worktree add`, abertura com e sem `--inicio`, `verificar` | mesma linha | mesma linha; `NÃO SE APLICA`, 20 | PASS |
| AT-003 | Projeto do `init` com scripts da origin/main x do HEAD, em 7 estados do registro (como instalado, inválido, quase conferido, não conferida, conferida, sem registro, sem registro nem config) | texto de hoje | `diff` das duas saídas: idêntico | PASS |
| AT-004 | 13 imitações: `git archive` solto; pacote do `montar-pacote.sh` dentro de um git; cópia sem `.git` solta, commitada noutro repositório e em subpasta dele; objetos buscados sem ser ancestrais; subpasta do clone; falta de cada um dos 4 arquivos; `VERSION` expandido; clone raso | ⚠️ | ⚠️ em todas | PASS |
| AT-005 | No clone: `open-instalado.txt` inválido, só com versão, como pasta e como atalho quebrado; `config.yaml` normal e como atalho quebrado | ⚠️ | ⚠️ em todas; `verificar` diz `NÃO CONFERIDO` | PASS |
| AT-006 | `GIT_DIR` e `GIT_WORK_TREE` apontando para o clone; `git replace --graft` (confirmado que o git acredita nele); biblioteca ausente; git fora do PATH | ⚠️ | ⚠️ em todas | PASS (ver A1) |
| AT-007 | `verificar` na raiz e em `docs/` do clone; `verificar` em projeto sem registro | `NÃO SE APLICA`, 20, sem `upgrade`/`doctor`, nada escrito; projeto como hoje | conforme; no projeto, `NÃO CONFERIDO`, 20 e o mesmo conselho | PASS |
| AT-008 | `--skill sdd-define --versao 0.0.1` no clone | aviso da skill divergente continua | ℹ️ mais o ⚠️ da skill | PASS |
| AT-009 | `grep` no MANIFEST e nos 3 documentos; `ls` num projeto do `init` | presentes | presentes; o `init` instala a biblioteca | PASS |
| AT-010 | Verify gate completo; `git diff origin/main HEAD -- tests` | verde, suítes sem mudança | exit 0: F74 17 testes, F55 71, F66 41, F22 versão 40; em `tests/` só entrou o arquivo da F74 | PASS |

ACHADOS
A1 · menor, recomendo corrigir · `sdd/bin/lib/codigo-fonte.sh`
O arquivo `.git/info/grafts` finge o histórico e cala o ⚠️. A biblioteca neutraliza o `git replace`, mas não o mecanismo antigo do git com o mesmo efeito: ela só faz `unset GIT_GRAFT_FILE`, e o git volta a ler o `.git/info/grafts` do repositório.
- Por que não reprova: o AT-006 cita só `git replace`, e o DESIGN aceita como limite quem junta os históricos de propósito. Mas contraria a regra 4 e o objetivo "imitar parte dos sinais não cala o ⚠️".
- Risco real baixo: exige editar o `.git` local à mão, e clone não transmite esse arquivo.
- Reprodução (CLONE = um clone completo do SDD Open):
  mkdir proj && (cd CLONE && tar cf - --exclude ./.git .) | tar xf - -C proj
  cd proj && git init -q && git add -A && git commit -qm meu && git fetch -q CLONE HEAD
  bash sdd/bin/abertura.sh      # ⚠️ (certo)
  echo "$(git rev-parse HEAD) 4669ca4290890ca1a21ccfde1659179b9ffedab2" > .git/info/grafts
  bash sdd/bin/abertura.sh      # ℹ️ Código-fonte… (errado)
  bash bin/sdd-open.sh verificar  # NÃO SE APLICA (errado)
- Correção testada numa cópia temporária: `export GIT_NO_REPLACE_OBJECTS=1 GIT_GRAFT_FILE=/dev/null`. O ⚠️ volta no projeto e o clone continua com a ℹ️. Vale um caso novo no teste do AT-006.

NAO_VERIFICADO
- Git Bash/Windows e Linux: só rodei em macOS, com /bin/bash 3.2.
- Suíte inteira: não rodei. O DEFINE a deixa para antes do "pronto para publicar".
- Sabotagens do DESIGN: não as repeti.

EVIDÊNCIA (em sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/, ainda sem commit)
- AVAL-c1-sondas.log: AT-001 a AT-008 e o A1
- AVAL-c1-sondas2.log: A1 mínimo com a correção, AT-009 e AT-010. O 1º bloco, do pacote, falhou por erro da minha sonda (rodei o `montar-pacote.sh` fora de um git); a versão válida está no log seguinte
- AVAL-c1-pacote.log: pacote real dentro de um git
- AVAL-c1-gate.log: verify gate, exit 0
Nenhum código nem documento do projeto foi editado.
>>>
