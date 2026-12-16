#!/usr/bin/env bash
# codigo-fonte.sh — esta pasta é o código-fonte do SDD Open, e não um projeto que o instalou? (F74)
# Carregado pelo assinatura-frase.sh e pelo sdd-open.sh (verificar). Só lê, nunca usa a rede.
#
# No código-fonte (clone, worktree ou fork) não há instalação para conferir: o aviso da assinatura não se aplica. A
# resposta "sim" cala um aviso de segurança; por isso tudo abaixo vale junto, e qualquer dúvida ou erro é "não":
#   1. nenhum sinal de instalação: sdd/open-instalado.txt e sdd/config.yaml não existem, nem como atalho quebrado;
#   2. os arquivos que só a origem e o pacote têm, e o VERSION com o marcador $Format (o git archive o expande no pacote);
#   3. a pasta é a raiz de uma árvore de trabalho do git;
#   4. o 1º commit do SDD Open é ancestral do HEAD. É a prova: copiar a pasta, ou buscar os objetos, não põe esse commit
#      no histórico de outro projeto. Clone raso não o tem, e continua com o aviso.
# O endereço do remoto não conta: fork e clone sem remoto são código-fonte, e qualquer projeto pode apontar para ele.
# Histórico público reescrito ⇒ troque SDD_COMMIT_ORIGEM (tests/test_f74_codigo_fonte.py acusa).
#
# ⚠️ bash 3.2 (Mac) e Git Bash.

SDD_COMMIT_ORIGEM=4669ca4290890ca1a21ccfde1659179b9ffedab2

# eh_codigo_fonte PASTA → 0 sim · 1 não ou não deu para saber. Num subshell: o cd e o unset não vazam para quem chama.
eh_codigo_fonte() (
  cd "${1:-.}" >/dev/null 2>&1 || exit 1
  for f in sdd/open-instalado.txt sdd/config.yaml; do
    if [ -e "${f}" ] || [ -L "${f}" ]; then exit 1; fi
  done
  for f in MANIFEST.txt VERSION bin/sdd-open.sh scripts/publish-gate.sh; do
    [ -f "${f}" ] || exit 1
  done
  v=""; IFS= read -r v < VERSION || :
  case "${v}" in '$Format:'*) ;; *) exit 1 ;; esac
  # o git desta pasta, e não o que o ambiente aponta; e o histórico de verdade, sem o que um git replace ou o .git/info/grafts fingem
  unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_INDEX_FILE \
        GIT_NAMESPACE GIT_SHALLOW_FILE GIT_REPLACE_REF_BASE
  export GIT_NO_REPLACE_OBJECTS=1
  export GIT_GRAFT_FILE=/dev/null
  # clone parcial sem o 1º commit: o git iria ao remoto buscá-lo. O 1º freio é do git novo; o 2º, nenhum protocolo
  # com esse nome existe, vale também no antigo
  export GIT_NO_LAZY_FETCH=1 GIT_ALLOW_PROTOCOL=nenhum
  [ "$(git rev-parse --is-inside-work-tree --show-cdup 2>/dev/null)" = true ] || exit 1
  git merge-base --is-ancestor "${SDD_COMMIT_ORIGEM}" HEAD >/dev/null 2>&1 || exit 1
)
