<<<AVALIACAO
**Veredito: PASS** (ciclo 3)
**Commit avaliado:** 8784a9994e64c40dc16baafb7810bcdcb74a69dc, em clones limpos. Na pasta do projeto, `bin`, `sdd/bin`, `scripts`, `docs`, `MANIFEST.txt` e `tests` são iguais a esse commit.
**C2-A1 (a regra ia à rede em clone raso e parcial): corrigido, provado por execução.**

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `abertura.sh` num clone, com e sem `--inicio`, com e sem `origin`, com `--raiz` de fora, e num fork com commit próprio; soma de todos os arquivos, inclusive o `.git`, antes e depois | só a linha neutra, exit 0, nada escrito | linha neutra como única linha, exit 0, soma e contagem iguais (conferidas no clone, com e sem `origin`) | PASS |
| AT-002 | o mesmo numa worktree desse clone | linha neutra | linha neutra, nada escrito | PASS |
| AT-003 | projeto do `init`, 7 estados do registro, com os scripts da base (50a1ca7a) e os da frente, comparados com `diff` | texto de hoje | saída idêntica nos 7 estados e no `verificar` | PASS |
| AT-004 | pacote do `git archive`, solto e num git; cópia solta, noutro repositório, dentro de outro e dentro do clone; objetos buscados sem serem ancestrais; falta de cada um dos 4 arquivos; `VERSION` expandido; raso (1 e 3 commits); subpasta | ⚠️ em todos | ⚠️ em todos | PASS |
| AT-004 (rede) | raso e parcial (`blob:none`): rastro do git, soma do `.git`, servidor que aceita e não responde. Também `tree:0`, só com ⚠️ e soma | ⚠️, sem rede, sem gravar no `.git` | ⚠️; 0 fetch no rastro; `.git` intacto; 0 conexões; 0 s em cada comando (44 s no ciclo 2) | PASS |
| AT-005 | registro com lixo, vazio e só com a versão; `config.yaml`; os dois como atalho quebrado; `init` de verdade no clone | ⚠️ | ⚠️ nos 7 | PASS |
| AT-006 | `GIT_DIR`, com e sem `GIT_WORK_TREE`; `git replace`; `.git/info/grafts`; `GIT_GRAFT_FILE`; sem a biblioteca; sem git no PATH. Além do AT: `core.worktree` por ambiente, `GIT_COMMON_DIR` e `GIT_OBJECT_DIRECTORY` | ⚠️ | ⚠️ em todos; no replace e nos enxertos, o git sem a guarda acreditava no histórico falso | PASS |
| AT-007 | `verificar` no clone, na worktree e no parcial com histórico inteiro; e num projeto sem registro | `NÃO SE APLICA`, 20, sem citar `upgrade` nem `doctor`, nada escrito; no projeto, `NÃO CONFERIDO` e 20 | como esperado; no projeto, igual à base | PASS |
| AT-008 | `--skill sdd-define --versao 0.0.1`, e depois a versão certa | aviso só na errada | linha neutra e aviso na errada; só a neutra na certa | PASS |
| AT-009 | busca nos documentos e no `MANIFEST.txt`; biblioteca no projeto do `init` | tudo presente | tudo presente | PASS |
| AT-010 | `verify_gate.cmd` completo; `git diff` dos testes contra a base | verde, sem mudança | F55 71 OK, F66 41 OK, versão 40 OK; só o `test_f74` é novo. F74 com 19 OK, check-versions e publish-gate verdes, exit 0 | PASS |

**Controles da rede:** sem a linha da guarda, a abertura busca objetos (2 → 3 pacotes), então a sonda detecta o defeito. Só com `GIT_ALLOW_PROTOCOL=nenhum`, simulando um git antigo, ela também não busca, mesmo com `protocol.allow=always`.

**ACHADOS**

- **C3-A1 (baixo, não bloqueia): `CDPATH` exportado com `--raiz` relativo cala o ⚠️ numa cópia sem histórico.** O `cd "${1:-.}"` de `eh_codigo_fonte` segue o `CDPATH` e examina outra pasta.
  - Reprodução: `<tmp>/cdp/projeto` é a cópia sem `.git` e `<tmp>/alvo/projeto` é um clone. Rode `cd <tmp>/cdp; CDPATH=<tmp>/alvo bash <tmp>/cdp/projeto/sdd/bin/abertura.sh --raiz projeto`. Sai a linha neutra; sem o `CDPATH`, sai o ⚠️.
  - Por que não bloqueia: exige `CDPATH` exportado, `--raiz` relativo sem `./` e um clone de mesmo nome naquele caminho. Nenhuma skill ou script do repositório passa `--raiz` relativo, e o DEFINE não lista esse caso. Ele toca, porém, a restrição "nunca pode calar o ⚠️ num projeto comum".
  - Conserto provável, não testado: `unset CDPATH` no começo da função.
- **C3-A2 (baixo, anterior à F74): com `CDPATH=.` exportado, a abertura não imprime nada**, no código-fonte e em projeto.
  - Reprodução: `CDPATH=. bash sdd/bin/abertura.sh`. O resultado é o mesmo na base 50a1ca7a. Fica fora desta frente.

**NAO_VERIFICADO**

- Git Bash no Windows e Linux: só rodei no Mac, com bash 3.2 e git 2.50.1.
- Git antigo de verdade: só simulei, tirando o `GIT_NO_LAZY_FETCH`.
- Suíte inteira: não rodei, como pedido. O `SUITE.log` registra erros em `test_f16w2_processos` e `test_python_resolver`, iguais na base, e os atribui a um `rm` de proteção desta máquina. Não conferi essa causa.
- Cada sabotagem do DESIGN: refiz só a da rede.
- `origin/main` tem 5 commits só de roadmap que não estão na branch. O merge simulado saiu sem conflito, mas não testei a árvore mesclada.

**Evidência** (em `sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/`): `AVAL-c3-sondas.log`, `AVAL-c3-rede.log`, `AVAL-c3-gate.log`. Foram os únicos arquivos que gravei no projeto; ainda estão sem commit.

**Observação:** uma sonda do AT-005 (registro só com `versao: v2.58.0`) fez o `verificar` baixar a Release pública, só leitura, que é o comportamento normal dele. As pastas temporárias das sondas ficaram no diretório temporário do sistema.
>>>
