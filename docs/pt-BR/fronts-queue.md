<!-- Idioma: **Português** · [English](../fronts-queue.md) -->

# A fila de frentes: `sdd/ROADMAP.md` e `roadmap.sh`

As fases (Define, Design, Build, Release) controlam o que acontece **dentro** de uma feature. Quando o projeto tem
várias frentes ao mesmo tempo, três perguntas ficam sem comando: *o que eu faço agora?*, *o que está aberto e
esquecido?* e *o plano escrito ainda é verdade?* A fila de frentes responde.

## A fila guarda só o que uma pessoa decide

`sdd/ROADMAP.md` mora na branch padrão. Para começar, copie [o molde](../../sdd/templates/ROADMAP_TEMPLATE.md).

```markdown
formato: 1
corte: v2.30.0

## F33 Roadmap
- features: F33_ROADMAP
- branch: feat/f33-roadmap
- por que: uma linha com o motivo desta posição

## F34 Smoke
- depois de: F33
- features: F34_SMOKE
```

- **A posição é a ordem.** Uma frente "em espera" fica mais abaixo na fila.
- **Chaves:** `features` (as features da frente: uma fatia com id próprio, ou uma feature cujo ledger tem `s1`, `s2`…),
  `depois de` (só quando a dependência é real), `branch`, `proxima` (a próxima fatia, nunca "2 de 3"), `por que` e
  `decisao: encerrada|descartada AAAA-MM-DD, motivo`, para a frente encerrada ou descartada sem ledger final.
- **Sem status.** Fase, fatias publicadas e "em andamento" são derivados a cada chamada, dos documentos, dos ledgers da
  release, das worktrees e das branches. Uma chave de status é recusada.
- **`corte`** (tag ou data) marca o passado: o que foi publicado até ali não pede linha.
- **Um escritor só:** a fila só muda na branch padrão.

## Os comandos

Todos leem a fila de `origin/<branch padrão>` (ou da branch local, sem o remoto), nunca gravam, nunca vão à rede e
saem `11` sem aviso quando a fila não existe.

| Comando | Responde | Exit codes |
|---|---|---|
| `bash sdd/bin/roadmap.sh estado` | a fila na ordem: estado, fase, fatias, onde está, último movimento, quantas abertas | `0` · `2` fila malformada · `10` vazia |
| `bash sdd/bin/roadmap.sh quadro` | as mesmas frentes do `estado`, nas colunas do quadro NÃO INICIADO (sem começar) · PRÓXIMO (a frente do `proximo`, se ainda não começou) · EM ANDAMENTO (abertas) · PUBLICADO (encerradas); as descartadas ficam fora das colunas | os mesmos do `estado` |
| `bash sdd/bin/roadmap.sh proximo` | uma frente: a primeira não encerrada com as dependências encerradas, com a próxima ação e o comando que a começa | `0` · `10` nada a fazer · `20` bloqueado (`depois de` desconhecido, `corte` que não resolve, só frentes que dependem de uma descartada) · `2` |
| `bash sdd/bin/roadmap.sh lint` | erros de escrita na fila (reprova) e descolamento do disco (avisa) | `0` · `2` |
| `bash sdd/bin/roadmap.sh codigo <FEATURE>` | o código de catálogo da feature, `CODIGO: F<n>.<k>` (veja abaixo); `<FEATURE>_s<m>` dá `CODIGO: F<n>.<k>/s<m>` | `0` · `10` sem código · `2` · `64` |

**O cartão de retomada: `cartao.sh`.** O `estado` mostra a fila inteira; quem volta de uma interrupção quer só o
trabalho da pasta em que está. `bash sdd/bin/cartao.sh` responde em até 8 linhas: a frente, para quê, a fatia, a fase,
a tarefa em andamento e como ver a fila. Na conversa, peça "onde estou?" ou "voltei". Ele também aparece sozinho, menor, ao
abrir cada fase (Brainstorm, Define, Revisão de UX, Design, Build e Release) e, no Build, antes de cada tarefa.

| Comando | Responde | Exit codes |
|---|---|---|
| `bash sdd/bin/cartao.sh --abrindo <fase>` | o cartão da abertura, em lista de até 5 itens, com essa fase em andamento; mais de uma feature aberta: um item com os nomes. Quem o chama é o `abertura.sh`, que fica calado fora do `0` | `0` · `10` · `64` |
| `bash sdd/bin/cartao.sh --tarefa [--feature <FEATURE>]` | a tarefa do Build em andamento, em até 2 itens: "Tarefa N de M" e "Pronto quando" | `0` · `10` também sem a lista de tarefas · `20` · `64` |
| `bash sdd/bin/cartao.sh [--feature <FEATURE>] [--raiz <pasta>]` | o cartão da branch desta pasta | `0` · `10` fora de uma frente (branch padrão, HEAD solto, nada começado) · `20` mais de uma feature aberta: escolha com `--feature` · `64` |

- **De onde vem.** A frente, da fila (a da branch desta pasta); o "Para quê", do Objetivo da ficha; a fatia, do
  `roadmap.sh fatias`; a fase, dos documentos que a branch mudou e da última marca de fase; a tarefa, da primeira
  `- [ ]` de `sdd/reports/progress/PROGRESS_<FEATURE>.md`, que a `sdd-build` grava em todo build.
- **Em palavras simples.** Cada texto tem um lugar para a versão que qualquer pessoa entende, até 160 caracteres, e o cartão
  a mostra primeiro: o 1º parágrafo do Objetivo da ficha; o `--simples` da fatia; a frase "Em palavras simples" do topo do
  DEFINE, que vale mais que a da fatia; e a seção "Tarefas em palavras simples" do DESIGN. Nos documentos novos, a conferência
  (`simples.py define`, `design-lint.py` e o gravador) recusa o texto vazio ou longo; o documento antigo continua válido, e o
  cartão mostra o texto técnico.
- **Frente encerrada e arquivo ilegível.** Com `decisao:` na fila, o cartão diz "frente encerrada" (ou "descartada") e nada a
  fazer. Com a fila, a ficha ou as fatias fora do formato, uma linha Aviso diz qual.
- **O que não está registrado é dito**, nunca deduzido: "tarefa não registrada", "sem descrição registrada". O que
  espera por você só existe na conversa.
- **Sem a fila**, ou numa branch sem frente, sai o cartão menor: feature, para quê, fase e tarefa.
- Só lê e não vai à rede. O cartão sai no stdout; o `RESULTADO:`, no stderr. Cada texto do projeto vira uma linha, até
  160 caracteres, sem caractere de controle.

**Uma frente está encerrada** quando tem `decisao:`, ou o último ledger de cada uma das suas features é `shipado`, e
nenhuma worktree nem branch dela está aberta. Na dúvida, vale o estado mais baixo: um ledger `pausa` ou uma worktree
aberta a mantêm aberta.

**O `lint` reprova** chave ou formato desconhecidos, `decisao` fora do molde, feature em duas frentes, frente sem
`features`, nome fora do molde, `depois de` para frente que não está na fila, `corte` que não resolve e a fila
alterada numa branch que não é a padrão. **Ele avisa** worktree ou branch sem linha (o conserto pequeno da trilha
curta, sem documento de fase, fica de fora), feature posterior ao corte sem frente, trabalho começado antes de a
dependência estar encerrada e `decisao` com a worktree ainda aberta.

`--fila <arquivo>` lê a fila de um rascunho em vez da branch padrão, para ensaiar uma fila antes de commitá-la.

**Regras da próxima.** Uma frente descartada (`decisao: descartada`) não libera as que dependem dela: elas nunca são a
próxima, o `estado` mostra `espera <ID> (descartada)`, o `lint` avisa e, sem nenhuma outra, o `proximo` sai `20`
nomeando a linha do `depois de`. Quando a primeira candidata não começou e há uma candidata aberta abaixo dela, o
`proximo` devolve a aberta, com a linha "há frente aberta abaixo de <ID>: retome-a, ou desça <ID> na fila."

`lint --so-fila` confere só o texto da fila e o corte, sem ler o disco (o gravador valida assim).

**Fatia aberta.** Quando a frente está aberta numa branch com commits fora da padrão e nascida depois do último ledger
da frente (ainda `parcial` ou `pausa`), a fase vem dos documentos de fase que essa branch acrescentou ou mudou; sem
nenhum, a próxima ação é o Brainstorm. Até o 1º commit da worktree nova, aparece a próxima ação de antes.

**`--json`** (no `estado` e no `quadro`): o stdout é só um documento JSON, o mesmo nos dois comandos (o `"comando"`
diz qual), com `"formato": 1`; as mensagens e a linha `RESULTADO:` vão para o stderr, e fora do exit `0` o stdout fica
vazio. No topo: `formato`, `comando`, `fila` (`ref`, `commit`, `data`, `ensaio`), `corte`, `proximo` (`id`, `acao`,
`nota`), `referencias_quebradas`, `resumo` (`abertas`, `sem_comecar`, `encerradas`), `frentes`. Cada frente: `id`,
`nome`, `posicao`, `estado`, `coluna` (`depois`, `proximo`, `em_andamento`, `publicado`, `descartada`), `fase`,
`features`, `depois_de`, `espera`, `branch`, `onde` (`tipo`, `remota`), `ultimo_movimento`, `fatias`, `proxima`,
`por_que`, `decisao`, `apetite` (`horas`, `ate`), `prioridade` (`alta`, `media`, `baixa` ou `null`), `esforco`
(`formiga`, `girafa`, `elefante` ou `null`) e `ficha` (`null`, ou `objetivo`, `beneficios` e `funcoes`, até 600
caracteres cada; o resto da ficha nunca entra), `cadastro` (`AAAA-MM-DD` do commit que pôs a frente na fila; renomear
não muda), `conclusao` (só na frente encerrada: a data da `decisao`, ou a do ledger `shipado` mais recente; senão
`null`) e `investigacao` (`{"data": "AAAA-MM-DD"}` do commit que criou `sdd/investigacoes/<ID>.md`, ou `null`; nunca o
caminho nem o conteúdo). Desde a `v2.50.0`, cada frente traz também `codigos` (`{"<feature>": "F<n>.<k>", …}`
na ordem de `features`, ou `null` na frente de ID em texto) e cada item de `fatias` traz `codigo` (`F<n>.<k>/s<m>`, ou
`null` sem código ou com `slice_id` fora de `s<m>`). Chave só entra, nunca muda de nome nem sai. Nenhum caminho, comando,
nome de máquina ou de pessoa entra nele; os textos da fila entram (nome da frente, `por que`, `proxima`, o motivo da
decisão): cuidado com o que escreve neles se o quadro sair do computador.

## Gravar a fila: `roadmap-gravar.sh`

A fila só muda por `bash sdd/bin/roadmap-gravar.sh <verbo> … [--push]`: ele busca a `origin/<branch padrão>`, aplica a
mudança em memória, valida com `roadmap.sh lint --so-fila` e monta um commit de uma linha sobre a branch buscada, sem
tocar em pasta de trabalho, índice nem branch local. Sem `--push`, mostra a mudança e não envia nada; com `--push`,
envia e, se o envio for recusado, busca de novo, reaplica o verbo sobre a fila nova e tenta mais uma vez (se outra
sessão mudou a mesma frente nesse meio-tempo, ele para). Nunca força.

| Verbo | Faz |
|---|---|
| `criar --de <arquivo>` | cria a fila (só quando ela não existe) |
| `incluir --nome … --features A,B [--depois-de …] [--branch …] [--proxima …] [--por-que …] [--apetite …] [--antes-de <ID>] [--prioridade …] [--esforco …] [--ficha <arquivo>] [--investigacao <arquivo>]` | frente nova (sem posição: no fim), com o código dado pelo gravador (veja abaixo); com `--ficha`, a fila e `sdd/frentes/F<n>.md` no mesmo commit; com `--investigacao`, também `sdd/investigacoes/F<n>.md` |
| `ficha <ID> --de <arquivo>` | grava ou troca a ficha da frente (um commit só com ela) |
| `investigacao <ID> --de <arquivo> [--nome <nome>]` | grava ou troca a investigação inicial da frente (um commit só com ela; texto em UTF-8, não vazio, até 100 KB); com `--nome`, uma investigação extra em `sdd/investigacoes/<ID>/<nome>.md` (nome reduzido a `[a-z0-9-]`, até 60) |
| `apontamento <ID> --para <caminho> --texto <frase>` · `apontamento <ID> --para <caminho> --retirar` | aponta, da frente `<ID>`, a investigação ou o anexo de outra frente em `sdd/apontamentos/<ID>.md` (um commit só com ele; veja abaixo) |
| `decisao <ID> --texto <texto> [--decidida] [--por <quem>] [--substitui DEC-<n>]` · `decisao <ID> --confirma DEC-<n> --por <quem>` | acrescenta uma decisão datada a `sdd/decisoes/<ID>.md` (um commit só com ele; veja abaixo) |
| `fatia <ID> --nome <nome> --entrega <texto> --simples <texto> [--depois-de s<j>] [--antes-de s<j>]` · `fatia <ID> s<m> [--nome …] [--entrega …] [--simples …] [--depois-de s<j>\|""] [--antes-de s<j> \| --fim]` · `fatia <ID> s<m> --descartar --motivo <texto>` | inclui, edita ou descarta uma fatia planejada em `sdd/fatias/<ID>.md` (um commit só com ele; veja abaixo) |
| `anexo <ID> --de <arquivo> [--nome <nome>] [--aceito-nao-conferido]` | grava ou troca um documento de apoio da frente em `sdd/anexos/<ID>/<nome>.<ext>` (um commit só com ele; nome reduzido a `[a-z0-9-]`, até 60; `md`, `txt`, `csv`, `json`, `yaml` ou `yml`; até 100 KB) |
| `feature <ID> <FEATURE>` | acrescenta uma feature à frente |
| `mover <ID> (--antes-de <ID> \| --topo \| --fim)` | muda a posição |
| `editar <ID> [--nome\|--branch\|--depois-de\|--proxima\|--por-que\|--apetite\|--prioridade\|--esforco <valor>]` | muda uma chave (`""` apaga) |
| `encerrar\|descartar <ID> --motivo … [--data AAAA-MM-DD]` | grava a decisão (a data: hoje, salvo a passada) |
| `conta <ID> --de <arquivo>` | grava ou troca a conta da frente (`incluir … --conta <arquivo>` para a frente nova) |

**O código da frente.** O `incluir` não recebe ID: o gravador dá o código `F<n>`, com n = 1 + o maior número entre os
IDs `F<n>` da fila e as fichas e investigações `F<n>.md` da branch padrão buscada (`F1` numa fila sem nenhum; sem zeros
à esquerda). Se o envio é recusado porque outra sessão incluiu uma frente, o número é recalculado na 2ª tentativa
("o código mudou: F60 → F61"). A saída diz o código na linha `CODIGO: F<n>`; sem `--push`, `CODIGO PROVISÓRIO: F<n>`,
que pode mudar no envio. Na ficha e na investigação, escreva `{{CODIGO}}` no título e onde citaria o número: o gravador
o troca pelo código (nos verbos `ficha <ID>` e `investigacao <ID>`, pelo `<ID>` dado). Um título de ficha com código
escrito à mão é recusado (`2`); `incluir` com ID é erro de uso (`64`). Frentes antigas com ID em texto continuam
valendo; o `lint` avisa frente em texto cadastrada depois da primeira `F<n>` (veio de uma pasta com pacote mais velho
que `v2.48.0`) e ID com zero à esquerda (`F059`).

**O código da feature e da fatia** (`v2.50.0`). O código da feature é `F<n>.<k>`: `k` é a posição dela, a partir de 1,
na linha `features` da frente `F<n>` (o gravador só acrescenta no fim, então o código não anda); o da fatia é
`F<n>.<k>/s<m>`. `bash sdd/bin/roadmap.sh codigo <FEATURE>` imprime `CODIGO: F59.1`, e `codigo CODIGO_DE_CATALOGO_s2`
(o nome do DEFINE próprio de uma fatia) imprime `CODIGO: F59.1/s2` (a feature cujo nome inteiro termina em `_s<m>`
vale primeiro). Fora da fila, ou numa frente de ID em texto, sai `10` sem a linha `CODIGO:`. As skills de fase terminam
a linha de Status com o código, o DEFINE ganha a linha `Código` e o ledger da release o campo `feature_codigo`; sem
código, ficam de fora, e DEFINE e ledger antigos continuam valendo. Quando o código gravado difere da posição (alguém
reordenou a linha `features` à mão), o `lint` avisa `código gravado diferente da posição`, citando o arquivo, o gravado
e o da posição; o ledger não se edita.

Exit codes: `0` OK · `2` a fila ficaria inválida (também frente que não existe, id repetido, segunda decisão) · `10`
nada muda · `11` sem fila (use `criar`) · `20` a busca falhou ou o envio foi recusado duas vezes · `64` uso (sem
`origin`, sem identidade do git). A skill `sdd-roadmap` conduz a conversa e pede um OK antes do `--push`; a
`sdd-new-session` grava o `branch:` ao abrir a frente, a `sdd-release` e a `sdd-handoff` terminam com a linha do
`proximo`, e a `sdd-checar-ambiente` marca a worktree aberta sem linha. Sem a fila, nenhuma delas muda.

## Como usar a fila

- **Puxe a próxima.** Comece a frente que o `proximo` indica; deixe as abertas no topo, para terminar antes de começar.
- **Poucas frentes abertas.** O `estado` termina com a contagem de abertas. Não há limite fixo; duas ou três é uma boa
  referência para uma pessoa.
- **Apetite.** Decida antes quantas horas e até que data a frente vale: `- apetite: 20 h`, `- apetite: até 2026-12-15`
  ou os dois (`20 h até 2026-12-15`). O `estado`, o `quadro` e o JSON mostram; nada é calculado a partir dele. Acabou o
  apetite, pare e decida: cortar escopo, descer na fila ou descartar (o disjuntor). Fila com `apetite` pede o pacote
  `v2.33.0` ou mais novo em todas as worktrees: um `roadmap.sh` mais velho recusa a chave até a worktree ser atualizada.
- **Prioridade e esforço.** `- prioridade: alta` (ou `média`, `baixa`) é etiqueta: não muda a ordem, e o `lint` avisa
  quando uma "alta" está abaixo de uma "baixa". `- esforco: girafa` diz o tamanho: `formiga` até 1 dia, `girafa` de 2 a
  5 dias, `elefante` mais de 1 semana. Convive com o `apetite` (o teto que você aceita gastar). Pede o pacote `v2.38.0`
  ou mais novo em todas as worktrees.
- **Ficha da frente.** `sdd/frentes/<ID>.md` (molde `sdd/templates/FICHA_FRENTE_TEMPLATE.md`), com 7 seções fixas:
  Objetivo, Benefícios, Principais funções, Diagnóstico, Decisões, Perguntas abertas e Prompt de início. Só muda pelo
  gravador; não conta como documento de fase (a frente só com ficha continua sem começar). `roadmap.sh ficha <ID>`
  mostra a ficha, `--prompt` só o Prompt de início (a `sdd-new-session` o entrega ao abrir a frente), e
  `roadmap.sh ficha --checar <arquivo>` confere um rascunho. Só Objetivo, Benefícios e Principais funções saem no
  JSON; não escreva dado pessoal de terceiros na ficha: ela fica no histórico do git.
- **Investigação inicial.** `sdd/investigacoes/<ID>.md`: o que se pesquisou **antes** de começar a frente (como o
  sistema funciona hoje, quantos casos, o que já existe). É permanente: ao contrário do `INVESTIGACAO_<F>.md` da
  `sdd-investigar`, não sai na release. Só muda pelo gravador (`incluir … --investigacao` ou `investigacao <ID> --de`),
  não conta como documento de fase, e o JSON leva só a data em que ela entrou; o `lint` avisa a investigação sem
  frente na fila. Sem dado pessoal de terceiros: ela fica no histórico do git. Pede o pacote `v2.39.0` ou mais novo.
- **Anexos.** `sdd/anexos/<ID>/`: os documentos de apoio da frente (insumo, pesquisa com as fontes, avaliação, desenho
  de uma fatia), vários por frente, gravados de qualquer pasta pelo verbo `anexo`. O `ficha <ID> --prompt` termina com
  a linha `Anexos da frente (sdd/anexos/<ID>/): …`; o quadro e o JSON não os mostram. Antes do envio, o anexo e a
  investigação passam pelo `docs-varredura.sh`: segredo, e-mail de pessoa, CPF/CNPJ válido, certificado, chave privada
  ou compactado recusam, sem mostrar o trecho. Sem o gitleaks a varredura sai não conferida e o gravador recusa;
  `--aceito-nao-conferido`, com o OK da pessoa, grava com as outras regras valendo. Pede o pacote `v2.53.0` ou mais novo.
- **Decisões datadas.** `sdd/decisoes/<ID>.md`: uma linha por decisão, só por acréscimo, gravada pelo verbo `decisao` —
  `- DEC-<n> · AAAA-MM-DD · <estado> · <texto>[ · substitui DEC-<m>]`, estado `decidida por <quem>`,
  `proposta por <quem>` ou `proposta`. O gravador dá o código; sem `--decidida` a linha é proposta; `--decidida` exige
  `--por`. `--substitui DEC-<m>` faz a linha nova substituir uma que ainda vale; `--confirma DEC-<m> --por <quem>`
  transforma uma proposta em decisão, copiando o texto dela. Texto numa linha, até 500 caracteres; `--por` até 60, sem
  `·`; `--data` é hoje por padrão e nunca no futuro. Texto e `--por` passam pelo `docs-varredura`, e a dispensa
  `docs-varredura: aceito` é recusada aqui. O `ficha <ID> --prompt` termina com as decididas e depois as propostas que
  valem; `roadmap.sh decisoes <ID>` lista todas, com `vale` ou `substituída por DEC-<m>`, e
  `roadmap.sh decisoes --checar <arquivo>` confere o molde. `roadmap.sh decisoes --na-ficha [<ID>]` lista, só lendo,
  o texto de `## Decisões` das fichas da branch padrão (`<ID> · <k> · <texto>`, com a contagem do registro da frente),
  para a `sdd-roadmap` propor gravar cada uma com `decisao`, uma por vez e com OK. Não é a chave `decisao:` da fila
  (encerrada ou descartada). Dois limites: o gravador não sabe quem decidiu de verdade (o `--por` é o que o agente digita; a barreira
  é o OK da pessoa na linha inteira); e um clone desatualizado, com o `roadmap.sh` antigo, mostra o Prompt de início
  sem as decisões. Pede o pacote `v2.56.0` ou mais novo.
- **Fatias planejadas.** `sdd/fatias/<ID>.md`: uma linha por fatia, na ordem planejada, gravada só pelo verbo `fatia` —
  `- s<m> · <nome> · <o que entrega>[ · em palavras simples: <texto>][ · depois de s<j>][ · descartada AAAA-MM-DD: <motivo>]`. O gravador dá o código
  (1 + o maior do arquivo, dos ledgers e dos documentos de fase de todas as features da frente). Editar muda só a linha
  `s<m>` (e a posição, com `--antes-de` ou `--fim`); descartar deixa a linha, com a data e o motivo, e a publicada não se
  descarta. Nome até 80 caracteres, sem `·`; o que entrega até 300; o texto simples até 160, sem `·`; motivo até 200; os quatro passam pelo
  `docs-varredura`, sem a dispensa `docs-varredura: aceito`. O estado não se escreve: `roadmap.sh fatias <ID>` o deriva
  (`publicada <rótulo>` pelo ledger, `em construção` quando há documento de fase da fatia na padrão ou na branch aberta
  da frente, `planejada`, ou o `descartada` escrito) e marca com ⚠️ a dependência que não existe; o `estado` acrescenta
  as não publicadas à linha `fatias:`, o `proximo` diz `s<m> <nome>` da primeira planejada em vez de "decidir a próxima
  fatia" (só sem `proxima:`) e o `ficha <ID> --prompt` termina com a lista. `roadmap.sh fatias --checar <arquivo>`
  confere o molde. O `quadro` e o `--json` nunca leem `sdd/fatias/`. Frente com as fatias em texto na ficha passa-as à
  mão, uma por chamada. Pede o pacote `v2.57.0` ou mais novo.
- **Investigações e apontamentos.** A frente pode ter investigações extras, `sdd/investigacoes/<ID>/<nome>.md`,
  gravadas por `investigacao <ID> --de <arquivo> --nome <nome>` (a principal não muda). Quando a frente precisa da
  investigação ou do anexo de outra frente, ela guarda um apontamento em vez de uma cópia: `sdd/apontamentos/<ID>.md`,
  uma linha por alvo, `- <caminho do alvo> · <frase>`, gravada só por `apontamento <ID> --para <caminho> --texto
  <frase>`. O alvo é `sdd/investigacoes/<ID2>.md`, `sdd/investigacoes/<ID2>/<nome>.md` ou `sdd/anexos/<ID2>/<arquivo>`,
  de outra frente, existindo na padrão; o mesmo alvo de novo troca a frase no lugar, e `--retirar` tira a linha. Frase
  numa linha, até 300 caracteres, pelo `docs-varredura`, sem a dispensa. Sem `--push`, o gravador mostra o diff e um
  aviso: a varredura não reconhece nome de cliente nem outro dado pessoal em texto livre; leia antes de enviar.
  `roadmap.sh investigacoes <ID>` (e o `ficha <ID> --prompt`, depois do prompt e antes dos anexos) mostra as
  investigações, cada uma com `conferida em AAAA-MM-DD` (do cabeçalho `Conferido em:`) ou `gravada em AAAA-MM-DD` (o
  último commit), e os apontamentos, com ⚠️ quando o alvo não existe mais; `0` OK, `11` nada, `2` arquivo de
  apontamentos fora do molde. Para levar uma descoberta a **outro repositório**, `bash sdd/bin/investigacao-resumo.sh
  <arquivo> --listar`, depois `--itens I-01,I-03` e/ou `--secoes 2,5` `--para <arquivo novo fora de repositório git>`:
  só os itens (com o cabeçalho da tabela) ou as seções escolhidas, um cabeçalho com a frente, a data e a versão do
  código (nunca o nome do repositório nem o do arquivo), pelo `docs-varredura`; a pessoa o lê inteiro antes de
  anexá-lo no destino. O `quadro` e o `--json` nunca leem esses arquivos; um `roadmap.sh` antigo avisa no `lint` sobre
  as investigações extras, sem reprovar. Pede o pacote `v2.67.0` ou mais novo.
- **Versão do gravador.** Em todo verbo, com e sem `--push`, o gravador e os vizinhos que ele roda (`roadmap.sh`,
  `decisoes.py`, `fatias.py`, `simples.py`, `apontamentos.py`, `carteira.sh`, `docs-varredura.sh` e `.py`) são comparados com o `sdd/bin/<nome>` da `origin/<padrão>`: igual a
  uma versão antiga do histórico dela ⇒ 2, nada enviado (atualize a pasta: `git pull`, ou `git merge origin/<padrão>`
  numa frente); diferente e fora do histórico ⇒ uma linha de aviso, e grava; ausente na padrão ⇒ nada.
- **Tirar um dado pessoal que entrou.** Anexo, investigação (também a extra), decisão, fatia planejada (`sdd/fatias/`) e
  apontamento (`sdd/apontamentos/`) ficam no histórico do git: regravar o arquivo, ou `apontamento … --retirar`,
  não apaga a versão antiga. Se um dado pessoal entrou, tirá-lo é decisão do dono do repositório: reescrever o
  histórico com `git filter-repo` (por exemplo, `git filter-repo --replace-text <arquivo>`), enviar a branch padrão
  com força e pedir a quem tem clone ou fork que clone de novo; até lá, eles guardam uma cópia. A varredura antes do
  envio continua sendo a barreira.
- **Revisão semanal.** `lint` → `estado` → `carteira.sh lista` (alguma frente "sem conta" ganhou os números?) →
  reordenar → `proximo`, uma decisão por vez.
- **Descartar uma frente** pede rever quem depende dela: essas ficam bloqueadas até alguém tirar o `depois de`.
- **A worktree isola arquivos, não o banco nem os serviços externos:** duas frentes abertas no mesmo banco ainda podem
  se atropelar.

## A conta da frente: `carteira.sh`

Antes de uma frente entrar na fila, a `sdd-roadmap` (1.5.0) pergunta o esforço e **4 perguntas, uma por vez**: quem
faz hoje e como (o cargo, nunca o nome da pessoa); quantas vezes por mês e quanto tempo cada vez (ou quanto dinheiro
entra ou deixa de sair); quanto vale a hora de quem faz (`nao sei` vale quando tudo vem em horas); e quanto a frente
custa por mês para manter (ferramenta ou IA, gente revisando, exceções). Os números vêm do script, nunca da conta de
cabeça:

| Comando | Faz | Exit codes |
|---|---|---|
| `carteira.sh conta --de <arquivo> [--json]` | o resultado: o payback (já descontado o custo de manter), o ponto de equilíbrio em vezes por mês para se pagar em 12 meses, o custo por unidade hoje e com a solução, e um veredito | `0` · `2` conta inválida · `64` uso |
| `carteira.sh conferir <arquivo>` | confere o arquivo da conta: chaves, números, o veredito gravado igual ao calculado, o motivo de quem contraria o veredito | `0` · `2` · `64` |
| `carteira.sh lista [--raiz <pasta>]` | as frentes "não fazer" com as horas poupadas e o total, e as "sem conta" com o que falta | `0` · `11` sem fila · `64` |

- **Fórmula.** Ganho = vezes × minutos ÷ 60 (ou vezes × reais ÷ valor da hora); manter = reais para manter ÷ valor da
  hora + horas para manter; payback = horas de implantação ÷ (ganho − manter). Horas de implantação: o número que o
  aluno disser, ou formiga 8, girafa 24, elefante 60. Frações exatas; os vereditos comparam o valor exato antes de
  arredondar.
- **Vereditos.** Líquido ≤ 0 ou payback acima de 36 meses ⇒ **não fazer** ("nunca se paga" quando o líquido ≤ 0);
  elefante (ou mais de 40 h) ⇒ **fatiar**; payback até 12 meses ⇒ **fazer agora**; senão **estacionar**. Frente
  obrigatória (lei, segurança ou defeito em algo já publicado) entra sem conta, com um teto de horas. Faltou um número
  ⇒ **sem conta**; faltou o custo de manter ⇒ o melhor caso, em que só os vereditos ruins valem. A conta é de ordem de
  grandeza: separa 5 semanas de 30 anos, não 5 de 6 meses.
- **O arquivo da conta.** `sdd/contas/<ID>.md` (molde `sdd/templates/CONTA_FRENTE_TEMPLATE.md`), uma linha
  `- chave: valor` por resposta, mais `veredito`, `escolha` e `motivo`. Só muda pelo gravador (`incluir … --conta` ou
  `conta <ID> --de`), no mesmo commit da linha da fila, depois do `carteira.sh conferir`; linha com quebra ou caractere
  de controle é recusada. O quadro nunca o lê, mas ele fica no git: num repositório público, qualquer pessoa vê o
  valor da hora, e por isso a skill oferece responder em horas.
- **"Não fazer".** Aceito, grava a frente já descartada: `decisao: descartada <data>, não fazer: <motivo>; poupa
  <N> h`. O `carteira.sh lista` soma as horas poupadas. Contrariar um veredito grava o motivo na conta.
- **Nenhum real no quadro.** O gravador recusa `R$` seguido de número em `--nome`, `--por-que`, `--proxima`,
  `--motivo` e no motivo do "não fazer", e o `roadmap.sh ficha --checar` recusa nas 3 seções públicas da ficha. O
  `quadro --json` mascara como `R$ …` todo `R$ <número>` já gravado, com as mesmas chaves. Pede o pacote `v2.49.0` ou
  mais novo.

### A tese do projeto: `sdd/TESE.md`

Uma vez por aplicativo, antes da primeira conta, a `sdd-roadmap` (1.6.0) faz **3 perguntas, uma por vez**: que
problema o aplicativo resolve e para quem (o tipo de cliente, nunca nomes); o que muda para a equipe ou para o cliente;
como o escritório quer ser conhecido. Quem decide se pergunta é o script, não a memória do agente:

| Comando | Faz | Exit codes |
|---|---|---|
| `carteira.sh tese [--raiz <pasta>]` | a tese lida da ref da fila (`roadmap.sh ref`): os aplicativos e as respostas `nao sei` | `0` gravada · `2` fora do molde · `10` sem a tese · `11` sem fila · `64` |
| `carteira.sh conferir-tese <arquivo>` | confere a tese: uma seção `## <aplicativo>` com `problema`, `muda`, `marca` e `data`, uma linha por resposta, até 300 caracteres, sem caractere de controle | `0` · `2` · `64` |
| `carteira.sh conferir <conta> --tese <arquivo>` | a conta que cita a tese: o trecho tem de estar nela | `0` · `2` · `64` |
| `roadmap.sh ref [--raiz <pasta>]` | `REF: <nome>`, a ref de onde a fila (e a tese) são lidas, também com a fila vazia | `0` · `11` sem fila · `64` |

- **Uma vez só.** Sem `sdd/TESE.md` na padrão, a inclusão faz as 3 perguntas antes da conta; com ela, nenhuma.
  "Depois" não bloqueia: a frente entra só com a conta, e a 1ª linha do `carteira.sh lista` lembra ("📝 Falta a tese
  do projeto"). A tese nasce no mesmo commit da frente (`incluir … --tese <arquivo>`; recusado se ela já existe) e só
  muda pelo `roadmap-gravar.sh tese --de <arquivo>`, quando o aluno pede. O agente nunca a reescreve sozinho.
- **Nenhuma pergunta a mais por frente.** O agente confere a frente contra a tese e só alerta quando copia, palavra por
  palavra, um trecho de uma resposta (3 palavras ou mais, nunca `nao sei`) que a frente contraria. A conta grava
  `tese_trecho` e `tese_porque`, e o veredito ganha um teto: **fazer agora** e **fatiar** viram **estacionar**; o
  resto fica. Seguir outro caminho pede o motivo, como em qualquer veredito. O gravador confere o trecho contra a tese
  que estará na padrão depois do envio e recusa o que não está nela.
- **Nada no quadro.** O quadro e o `quadro --json` nunca leem `sdd/TESE.md`: as chaves de cada frente não mudam. A
  tese fica no git; num repositório público, qualquer pessoa a vê. Pede o pacote `v2.51.0` ou mais novo.

## Publicar o quadro: `roadmap-publicar.sh`

Para mostrar o quadro em outro lugar (uma plataforma de ensino, uma página do time), ponha um comando seu no slot
`roadmap.publicar_cmd` do `sdd/config.yaml`. O `bash sdd/bin/roadmap-publicar.sh` o roda no fim da `sdd-new-session`,
da `sdd-release` e da `sdd-handoff`, por `bash -c` na raiz do repositório, com o documento do `quadro --json` no stdin
e teto de 60 s. O SDD Open não conhece plataforma nenhuma: o comando decide o que envia e para onde.

| Exit | Significa |
|---|---|
| `0` | o comando saiu `0` (uma linha: "publicado") |
| `11` | nada a fazer: slot vazio, sem `sdd/config.yaml`, sem fila, ou fila sem frentes; nada roda |
| `20` | não publicado: o comando falhou, não foi encontrado, passou do teto (é interrompido), o slot tem aspas sem fechar, ou a fila não pôde ser lida; uma linha de aviso |
| `64` | uso |

Ele nunca para a skill que o chama e nunca mostra o comando nem a saída dele, para um token não vazar no terminal nem
no relatório. A skill que o chama repete a linha de aviso no resumo final: quadro não publicado fica velho até alguém
fazer o conserto que a linha diz. Para ver o que o comando recebe: `bash sdd/bin/roadmap.sh quadro --json`.

**Custo das frentes (F41 s3).** Desligado por padrão: quem vê o quadro veria quanto o projeto gastou, e quem decide é
você. `roadmap.publicar_custo: sim` (ou `git config sdd.quadro-publicar-custo sim`) acrescenta a cada frente a chave
`custo`: `null` sem `sdd/reports/CUSTO_FRENTE_<ID>.md` no commit de onde veio a fila (ou com linha fora do molde);
senão `gerado`, `features` (`com_relatorio`, `total`), `parcial` (feature sem relatório, `sem divisão por fase`,
`sem modelo` ou `n/d` no total), `total`, `fases` (cada uma com `modelos`) e `modelos`, com tokens (`entrada`, `saida`,
`cache_lido`, `cache_criado`) e `pago` e `nominal` como `{"texto", "valor", "nd"}` (`valor` `null` quando a célula é só
`n/d`: nunca zero). Vazio ou ausente: o envio é o mesmo do `quadro --json`, byte a byte, e sai a linha `ℹ️  custo:`, que
as skills repetem para você decidir; `nao`: o mesmo envio, sem a linha. Outro valor: sem custo e uma linha de aviso.
O `roadmap.sh quadro --json` não muda: o custo é acrescentado só no envio.

### Guardar o token: `quadro-token.sh`

O token nunca vai no `sdd/config.yaml` (ele vai para o git), e um `export` no perfil do terminal não chega a toda sessão
do agente (sessão aberta antes, app de janela, Windows) e faz a IA mexer no valor. Guarde-o num arquivo seu, gravado por
você:

1. Numa janela de terminal **sua** (nunca pelo agente): `bash sdd/bin/quadro-token.sh guardar <nome>`, em que `<nome>`
   é o apelido do projeto na plataforma (`a-z`, `0-9`, `-`). Cole o token: ele não aparece. Ele fica em
   `${XDG_CONFIG_HOME:-~/.config}/sdd/quadro/<nome>`, pasta `700`, arquivo `600`. Sem terminal, sai `64`.
2. No `sdd/config.yaml`, na seção `roadmap:`, acrescente `publicar_token: "<nome>"`.
3. No comando, use `$SDD_QUADRO_TOKEN`: o publicador lê o arquivo e entrega o valor só ao comando, nessa variável.
   Exemplo: `publicar_cmd: 'curl -sf --max-time 20 -X POST -H "Authorization: Bearer $SDD_QUADRO_TOKEN"
   -H "Content-Type: application/json" --data-binary @- https://<plataforma>/publicar'`.

`bash sdd/bin/quadro-token.sh conferir <nome>` diz se o token está guardado (`0`), não guardado (`1`) ou legível por
outros usuários (`2`: `chmod 600 <arquivo>`, ou `chmod 700` na pasta `sdd` ou `quadro`), sem nunca mostrá-lo. No Windows (Git Bash) a permissão não é conferida.

**Sem o `sdd/config.yaml` no git** (cada pasta de frente nasceria sem o slot), use o git config local do repositório,
que todas as worktrees enxergam e nada commita: `git config sdd.quadro-publicar-cmd '<comando>'` e
`git config sdd.quadro-token <nome>`. O valor do `sdd/config.yaml` vence quando os dois existem.

O jeito antigo, um comando que lê uma variável de ambiente sua, continua funcionando igual.

| Aviso (exit `20`) | Conserto |
|---|---|
| o token do quadro não está guardado neste computador (o aviso nunca mostra o apelido: ele pode ser o próprio token posto ali por engano) | `bash sdd/bin/quadro-token.sh guardar <apelido>`, num terminal seu |
| o arquivo do token pode ser lido por outros usuários | `chmod 600 <arquivo>` |
| a pasta do token (`sdd` ou `quadro`) pode ser lida ou alterada por outros usuários | `chmod 700 <pasta>` |
| o arquivo do token é um atalho para outro arquivo, ou a pasta é um atalho para outra pasta | apague o atalho e guarde de novo |
| o caminho do token não é um arquivo comum, o arquivo passa de 4096 bytes, ou o token tem espaço, quebra de linha ou outro caractere que um token não tem | guarde de novo |
| o nome do token em `publicar_token` não é válido (o valor não é mostrado: pode ser o próprio token) | ponha ali o apelido, não o token |
| a fila não pôde ser lida (`roadmap.sh` saiu 2): ela tem erro, ou o SDD Open desta pasta é mais velho que ela | `bash sdd/bin/roadmap.sh lint`; com "chave desconhecida", atualize o SDD Open desta pasta (`bin/sdd-open.sh upgrade`) |
| o comando saiu 22 (com `curl -f`, a plataforma recusou o envio: token errado, vencido ou de outro projeto) | guarde o token de novo, ou confira o comando |
