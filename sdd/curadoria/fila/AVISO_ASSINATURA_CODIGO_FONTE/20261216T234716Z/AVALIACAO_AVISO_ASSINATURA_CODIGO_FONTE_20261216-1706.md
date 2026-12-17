<<<AVALIACAO
feature: AVISO_ASSINATURA_CODIGO_FONTE (F74) · ciclo: 2
veredito: NEEDS_WORK
commit avaliado: a1139fd23535c04661b88b0edd11eecc81d784ab (clones descartáveis desse commit; as mudanças não commitadas são só o JSON de progresso, o trace e o DRIVE-gate-r2.log)

Resumo: os 10 ATs passam por execução, e o achado A1 do ciclo 1 (`.git/info/grafts`) está corrigido. O NEEDS_WORK vem de uma regra escrita do DEFINE que falhou: "Não usa a rede". Num clone raso e parcial, a abertura e o `verificar` passaram a fazer `git fetch`.

## Tabela por AT

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `abertura.sh` com e sem `--inicio`, com e sem remoto, com `--raiz` de fora e num fork; foto da pasta antes e depois (conteúdo, modo, data, inclusive `.git`) | 1 linha neutra, exit 0, nada escrito | linha neutra em todos, fotos iguais | PASS |
| AT-002 | `git worktree add` dentro do meu clone; abertura e `verificar` | a mesma linha | linha neutra, foto igual | PASS |
| AT-003 | `init` real com o pacote de origin/main e com o atual; 7 estados do registro; `diff` das saídas | ⚠️ idêntico ao de hoje | `IDENTICO`; a 🔏 também não mudou | PASS |
| AT-004 | `git archive` (solto e num repositório); cópia sem `.git` (solta, commitada, dentro de outro repositório e do clone); falta de cada um dos 4 arquivos; `VERSION` expandido; objetos buscados; clone raso; subpasta | ⚠️ | ⚠️ em todas (mais de 10) | PASS |
| AT-005 | registro com lixo e com `versao:` válida; `config.yaml`; os dois como atalho quebrado; `init` real no clone | ⚠️ | ⚠️ em todos | PASS |
| AT-006 | `GIT_DIR`, `GIT_DIR` com `GIT_WORK_TREE`, `git replace --graft`, `.git/info/grafts`, `GIT_GRAFT_FILE` no ambiente, sem a biblioteca, sem git no PATH | ⚠️ | ⚠️ em todos; em `replace` e `grafts` confirmei antes que o git puro acreditava no histórico falso | PASS |
| AT-007 | `verificar` no clone, na worktree e num projeto sem registro | NÃO SE APLICA, 20, sem `upgrade` nem `doctor`, nada escrito; no projeto, NÃO CONFERIDO, 20 e o conselho de hoje | conforme; o projeto é idêntico a origin/main | PASS |
| AT-008 | `--skill sdd-define --versao 0.0.1` no clone | linha neutra e o aviso da cópia da skill | as duas linhas | PASS |
| AT-009 | `grep` no MANIFEST e nos 3 documentos; `init` instala a biblioteca | presentes | presentes | PASS |
| AT-010 | `cmd` inteiro do Verify Gate num clone, com `/bin/bash`; `git diff --stat origin/main HEAD -- tests` | exit 0, suítes sem mudança | exit 0: f74 18, f55 71, f66 41, f22_versao 40, todos OK; check-versions VERDE; publish-gate GREEN; em `tests/` só entrou o arquivo da F74 | PASS |

Sabotagens que refiz num clone: cada uma das 4 deixa o teste vermelho.
- Tirar o `merge-base`: 5 falhas.
- Tirar os sinais de instalação: 3 falhas.
- Tirar `GIT_GRAFT_FILE`: 1 falha.
- Tirar `GIT_NO_REPLACE_OBJECTS`: 1 falha.

## ACHADOS

### C2-A1 · média · a regra usa a rede e escreve no `.git` quando o clone é raso e parcial
(No cabeçalho do log `AVAL-c2-rede.log` ele aparece como "A1".)

- **Contrato violado:** DEFINE, Regras: "Não usa a rede nem o endereço do remoto"; Out of Scope: "qualquer consulta à rede". O cabeçalho do `codigo-fonte.sh` e o do `assinatura-frase.sh` também dizem que nunca usam a rede.
- **Causa:** num clone parcial (`--filter`), quando o 1º commit não está ali, o `git merge-base --is-ancestor` faz o git buscar o objeto no remoto sozinho.
- **Reprodução**, a partir de um clone completo em `fonte`:
```
git init -q --bare srv.git
git -C srv.git config uploadpack.allowFilter true
git -C srv.git config uploadpack.allowAnySHA1InWant true
git -C fonte push -q ../srv.git HEAD:refs/heads/main
git -C srv.git symbolic-ref HEAD refs/heads/main
git clone -q --depth 1 --filter=blob:none file://$PWD/srv.git rp
cd rp
ls .git/objects/pack | grep -c 'pack$'          # 2
GIT_TRACE=$PWD/../tr bash sdd/bin/abertura.sh   # sai o ⚠️, certo
ls .git/objects/pack | grep -c 'pack$'          # 3: escreveu no .git
grep -c 'built-in: git fetch' ../tr             # 1: foi ao remoto
```
- **Observado:** 1 fetch e 1 pacote novo no `.git`. O mesmo acontece com `bash bin/sdd-open.sh verificar`, que ainda imprime "nada foi escrito no projeto". Com os scripts de origin/main, no mesmo clone, há 0 fetch e 0 escrita: é regressão desta frente.
- **Efeito pior:** não há limite de tempo. Com um remoto que aceita a conexão e não responde, a abertura ficou parada 44 s, até o meu servidor de teste encerrar.
- **Alcance:** o texto impresso continua certo (⚠️), então não há falha na proteção. O clone só parcial, com o histórico inteiro, não faz fetch e dá a linha neutra. O caso exige `--depth` junto com `--filter`.
- **Conserto testado pelo ambiente, sem editar código:**
  - `GIT_NO_LAZY_FETCH=1`: 0 fetch, 0 escrita, e o clone completo segue com a linha neutra. Git antigo não conhece essa variável.
  - `GIT_ALLOW_PROTOCOL=nenhum`: nenhum contato com o remoto, 0 escrita, e o clone completo segue neutro. Deve servir também em git antigo, o que não testei.
  - Sugestão: exportar as duas dentro de `eh_codigo_fonte` e acrescentar um teste com clone raso e parcial.

## NAO_VERIFICADO
- Git Bash e Windows: só rodei em macOS, com bash 3.2 e git 2.50.1. Falta ver ali o `GIT_GRAFT_FILE=/dev/null`.
- Outras versões do git, e o C2-A1 contra o GitHub de verdade (usei servidor local).
- A suíte inteira, por instrução. O CI também não foi visto.
- Histórico fingido por um commit-graph adulterado à mão: não testado.

## Evidência
Em sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/ :
- AVAL-c2-gate.log
- AVAL-c2-sondas.log
- AVAL-c2-sab.log
- AVAL-c2-rede.log

Saída verbatim, só com os caminhos temporários trocados por `<tmp>`. Nenhum código, documento, commit ou configuração do repositório real foi alterado, e as minhas pastas temporárias foram apagadas.
>>>
