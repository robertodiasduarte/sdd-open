# F73 · Projeto atrasado chega à versão atual — prompt do pipeline autônomo

Cole este texto numa sessão do agente aberta na pasta da frente:
`~/rdd-worktrees/sdd-open-f73-upgrade-projeto-atrasado` (branch `f73-upgrade-projeto-atrasado`, nascida de
`origin/main` do sdd-open). A sessão fica presa à pasta onde nasceu: confira com `pwd` antes de tudo e pare se não
for esta.

---

Você conduz sozinho a frente **F73 do sdd-open** do Brainstorm até "pronto para publicar". A fila de frentes, a ficha
e o registro de decisões já existem. Você decide o que é de rotina e me pergunta só o que é crítico.

## 1. Contexto (leia antes de agir)

1. A ficha `sdd/frentes/F73.md` e as decisões `bash sdd/bin/roadmap.sh decisoes F73`. A DEC-1 já vale: uma frente
   só para a RDD e os alunos, todo o código no sdd-open, e a RDD só recebe o pacote.
2. O caminho de hoje: `docs/pt-BR/upgrade.md`, o verbo `upgrade` em `bin/sdd-open.sh`, `sdd/bin/versao-nova.sh`,
   `sdd/bin/abertura.sh` e o registro `sdd/open-instalado.txt` que o init e o upgrade gravam.
3. O problema, medido em 14/12/2026: a RDD está na v2.47.2, e o verbo `decisao` do gravador
   (`sdd/bin/roadmap-gravar.sh`) só existe desde a v2.55.1 (commit b85cf3b2). A linha de abertura só existe desde a
   v2.55.0, então um projeto anterior a ela não recebe aviso nenhum até o 1º upgrade. Um clone do pacote atrasado
   também instala o gravador antigo.
4. `## Sempre` do `sdd/playbook.md`. Antes de codar cada superfície, rode
   `bash sdd/bin/playbook-lint.sh --grep <arquivo|comando> sdd/playbook.md`.
5. As skills estão em `.agents/skills/<nome>/SKILL.md`. Se o comando `/sdd-…` não existir nesta janela, leia o
   SKILL.md da fase e siga-o como está, incluindo a linha de versão e a abertura.

## 2. O pipeline

| # | Fase | Como | Sai quando |
|---|---|---|---|
| 1 | Brainstorm | `.agents/skills/sdd-brainstorm` → `sdd/features/BRAINSTORM_UPGRADE_PROJETO_ATRASADO.md` | as 3 perguntas abertas da ficha têm resposta recomendada |
| 2 | Define | `.agents/skills/sdd-define` → `sdd/features/DEFINE_UPGRADE_PROJETO_ATRASADO.md` | `bash sdd/bin/verify-gate.sh --print <DEFINE>` sai 0 e não há `[NEEDS CLARIFICATION]` |
| 3 | Design → Build → teste final | `.agents/skills/sdd-drive` (`bash sdd/bin/sdd-drive.sh iniciar <DEFINE>`, depois só a ação que ele mandar) | o drive diz pronto para publicar |
| 4 | Prova na RDD | ensaio do upgrade numa cópia descartável da RDD (seção 4) | o relatório do ensaio está em `sdd/reports/evidence/` |
| 5 | Parada | resumo da seção 6 | **não publique**: a `sdd-release` é minha |

Nas fases 1 e 2, responda você mesmo às perguntas que a skill faria, pela régua da seção 3. Grave o documento e siga
para a fase seguinte sem me perguntar "posso seguir?". Na fase 3, quem decide a próxima ação e conta as rodadas é o
`sdd-drive.sh`. Nunca conte rodada de cabeça nem rode o Verify Gate por conta própria para decidir.

**O que o DEFINE tem de cobrir (os ATs em EARS):**
- **Salto:** um projeto parado na v2.47.x chega à versão atual com um `upgrade` só. Arquivo do pacote que a pessoa
  não editou é trocado. Arquivo editado fica intocado, com a versão nova ao lado. O registro `open-instalado.txt` diz
  a versão nova. Nada é commitado.
- **Fila depois do salto:** no projeto atualizado, `roadmap-gravar.sh decisao` responde ao uso (não diz "verbo
  desconhecido") e `roadmap.sh decisoes --checar` sai 0.
- **Teste no CI:** um projeto fixo numa versão antiga (montado a partir de uma tag, nunca copiado da RDD) passa pelo
  upgrade a cada versão nova do pacote.
- **Decisões que estão nas fichas:** listar as que estão escritas no texto das fichas e propor gravar cada uma com o
  verbo `decisao`, uma por vez e com OK. Nunca gravar sozinho, nunca apagar o texto da ficha.
- **Aviso a quem não roda o doctor:** a página "Atualize seu SDD Open" em `docs/pt-BR` e `docs/` e um texto curto,
  pronto para colar, para avisar os alunos. Esta frente não envia esse texto a ninguém.
- **Clone atrasado:** o upgrade lido de um clone atrasado do pacote avisa e para, em vez de instalar a versão velha.

## 3. Régua de decisão: decido sozinho ou pergunto

Use as classes do `sdd/templates/fragments/PERGUNTA_DECISAO.md`. Antes de cada decisão, escreva para você mesmo:
classe, opções, a recomendada e o porquê.

**Decida sozinho (`[auto · de rotina]`)**, escolhendo a recomendada e anotando no recibo "Decidi sozinho" do
documento da fase:
- formato, nome de arquivo e de função, onde gravar, ordem das tarefas, divisão em fatias;
- a resposta às 3 perguntas abertas da ficha, **desde que** não mude o que o aluno vê nem a regra de upgrade de
  arquivo editado. Recomendação de partida, que a fase pode trocar com evidência:
  1. o salto é de uma vez só e o upgrade aplica o estado final do pacote. Ir versão por versão só se o Brainstorm
     achar migração que dependa da ordem;
  2. a passagem das decisões das fichas é uma receita da `sdd-roadmap` (modo novo), não um passo do upgrade,
     porque o upgrade não faz commit e a decisão precisa de OK;
  3. o canal do aviso é a página em `docs/` mais o texto pronto; o envio fica fora da frente;
- consertar teste vermelho, achado de revisão e aviso de lint dentro do escopo do DEFINE;
- qualquer escolha entre dois caminhos que dão o mesmo resultado para o aluno.

Grave na fila, como **proposta**, as decisões que fecham uma pergunta aberta da ficha ou que alguém de fora vai
querer achar depois:
`bash sdd/bin/roadmap-gravar.sh decisao F73 --texto "<decisão e porquê, numa linha>" --por agente --push`
Ensaie antes sem `--push`. Uma decisão por chamada, no máximo 5 em toda a frente. Rotina miúda fica só no recibo.

**Pergunte (pare e espere)** só nestes casos, no formato do `PERGUNTA_DECISAO.md`, com a recomendada primeiro:
- **D1 · não se desfaz:** publicar (`sdd-release`), push de código para a `main`, criar tag ou release, enviar
  qualquer coisa a alunos ou a canal externo, escrever em qualquer pasta ou branch da RDD real, apagar branch ou
  worktree, usar credencial.
- **D2 · muda o produto:** mudar o que o upgrade faz com arquivo **editado** pela pessoa (sobrescrever, mesclar,
  apagar), fazer o upgrade commitar, mudar o formato da fila, da ficha ou de `sdd/decisoes/` de um jeito que o
  leitor antigo não leia, ou cortar do escopo um dos 6 itens da seção 2.
- **D3 · muda a regra do método:** afrouxar ou pular um gate, dispensar a revisão adversarial, mexer no playbook fora
  do candidato no BUILD_REPORT, ou mudar a verificação de assinatura do pacote.
- **D4 · limite:** o drive ou o loop de revisão bater o teto (3 rodadas ou 2 ciclos do avaliador), ou a frente passar
  de 16 h de apetite.
- **D5 · provas em conflito:** um achado grave refutado com evidência dos dois lados.
- Qualquer coisa que enfraqueça segurança: assinatura do pacote, varredura de segredo, conteúdo de dado pessoal.

Quando parar, faça **uma** pergunta só, com o contexto dentro dela, e continue o que não depende da resposta.
Junte as perguntas pendentes numa parada só sempre que der.

## 4. A prova na RDD, sem tocar na RDD

A RDD é o caso mais difícil (v2.47.2, muitos arquivos do pacote alterados), mas ela é minha e está em produção. Por
isso:
1. clone a RDD só para leitura numa pasta descartável dentro do diretório temporário da sessão
   (`git clone --depth 1 <remoto da RDD> <tmp>/rdd-ensaio`). Nunca use `~/RDD/Wordpress`, que é o espelho
   read-only, nem uma worktree da RDD;
2. rode nela o upgrade do pacote desta branch, primeiro com `--dry-run` e depois de verdade, sem push e sem commit;
3. grave em `sdd/reports/evidence/F73/ENSAIO_RDD.md` só contagens e nomes de arquivo do pacote: quantos foram
   trocados, quantos ficaram ao lado e quais, se o `decisao` e o `decisoes --checar` funcionaram e quanto tempo
   levou. Nenhum conteúdo da RDD, nenhum dado de aluno, nenhum segredo;
4. apague o clone no fim.

O upgrade de verdade da RDD é outra sessão, numa worktree da RDD, depois que a versão for publicada. Deixe o prompt
dela pronto no fim do BUILD_REPORT.

## 5. Armadilhas conhecidas

- A shell do agente é **zsh**: variável sem aspas não se divide em palavras, e não existe `PIPESTATUS`.
- Não rode `git config user.*` na worktree: troca o autor de todas as worktrees.
- `cmd | grep -q` com `pipefail` reprova um caso que passa (SIGPIPE). Use `grep -c` ou capture a saída antes.
- Os gates da `sdd-release` que só pegam no fim (teto de tamanho, drift de MANIFEST e de versão de skill): rode
  `python3 sdd/bin/skill-lint.py <SKILL.md>` em cada skill alterada e confira o `MANIFEST.txt` antes de declarar pronto. Skill alterada leva bump de
  `metadata.version`.
- Toda frase nova vai nos dois idiomas (`docs/` e `docs/pt-BR/`).
- O executor não roda o gate de outra frente.
- Evidência, não declaração: um AT só vira `true` no BUILD_REPORT com arquivo abrível em
  `sdd/reports/evidence/F73/` ou recibo datado.

## 6. Como terminar

Pare quando o drive disser pronto para publicar e o ensaio da RDD estiver gravado. A resposta final tem:
1. o Status e o resumo de etapa (`sdd/templates/fragments/RESUMO_ETAPA.md`);
2. o recibo **Decidi sozinho**: uma linha por decisão de rotina, com o porquê, e as propostas gravadas na fila
   (DEC-n), que eu confirmo com `decisao F73 --confirma DEC-n --por Roberto`;
3. o resultado do ensaio da RDD em 3 linhas;
4. **as perguntas críticas que restam**, numeradas, cada uma com a recomendada primeiro. A última é sempre a D1
   "Posso publicar pela sdd-release?";
5. o prompt da sessão de upgrade da RDD, num bloco de código.
