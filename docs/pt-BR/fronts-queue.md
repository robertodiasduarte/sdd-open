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

## Os três comandos

Os três leem a fila de `origin/<branch padrão>` (ou da branch local, sem o remoto), nunca gravam, nunca vão à rede e
saem `11` sem aviso quando a fila não existe.

| Comando | Responde | Exit codes |
|---|---|---|
| `bash sdd/bin/roadmap.sh estado` | a fila na ordem: estado, fase, fatias, onde está, último movimento, quantas abertas | `0` · `2` fila malformada · `10` vazia |
| `bash sdd/bin/roadmap.sh proximo` | uma frente: a primeira não encerrada com as dependências encerradas, com a próxima ação e o comando que a começa | `0` · `10` nada a fazer · `20` bloqueado (`depois de` desconhecido, `corte` que não resolve, só frentes que dependem de uma descartada) · `2` |
| `bash sdd/bin/roadmap.sh lint` | erros de escrita na fila (reprova) e descolamento do disco (avisa) | `0` · `2` |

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

## Gravar a fila: `roadmap-gravar.sh`

A fila só muda por `bash sdd/bin/roadmap-gravar.sh <verbo> … [--push]`: ele busca a `origin/<branch padrão>`, aplica a
mudança em memória, valida com `roadmap.sh lint --so-fila` e monta um commit de uma linha sobre a branch buscada, sem
tocar em pasta de trabalho, índice nem branch local. Sem `--push`, mostra a mudança e não envia nada; com `--push`,
envia e, se o envio for recusado, busca de novo, reaplica o verbo sobre a fila nova e tenta mais uma vez (se outra
sessão mudou a mesma frente nesse meio-tempo, ele para). Nunca força.

| Verbo | Faz |
|---|---|
| `criar --de <arquivo>` | cria a fila (só quando ela não existe) |
| `incluir <ID> --nome … --features A,B [--depois-de …] [--branch …] [--proxima …] [--por-que …] [--antes-de <ID>]` | frente nova (sem posição: no fim) |
| `feature <ID> <FEATURE>` | acrescenta uma feature à frente |
| `mover <ID> (--antes-de <ID> \| --topo \| --fim)` | muda a posição |
| `editar <ID> [--nome\|--branch\|--depois-de\|--proxima\|--por-que <valor>]` | muda uma chave (`""` apaga) |
| `encerrar\|descartar <ID> --motivo … [--data AAAA-MM-DD]` | grava a decisão (a data: hoje, salvo a passada) |

Exit codes: `0` OK · `2` a fila ficaria inválida (também frente que não existe, id repetido, segunda decisão) · `10`
nada muda · `11` sem fila (use `criar`) · `20` a busca falhou ou o envio foi recusado duas vezes · `64` uso (sem
`origin`, sem identidade do git). A skill `sdd-roadmap` conduz a conversa e pede um OK antes do `--push`; a
`sdd-new-session` grava o `branch:` ao abrir a frente, a `sdd-release` e a `sdd-handoff` terminam com a linha do
`proximo`, e a `sdd-checar-ambiente` marca a worktree aberta sem linha. Sem a fila, nenhuma delas muda.

## Como usar a fila

- **Puxe a próxima.** Comece a frente que o `proximo` indica; deixe as abertas no topo, para terminar antes de começar.
- **Poucas frentes abertas.** O `estado` termina com a contagem de abertas. Não há limite fixo; duas ou três é uma boa
  referência para uma pessoa.
- **Apetite.** Decida antes quantas horas e até que data a frente vale (por enquanto, no `por que`). Acabou o apetite,
  pare e decida: cortar escopo, descer na fila ou descartar (o disjuntor).
- **Revisão semanal.** `lint` → `estado` → reordenar → `proximo`, uma decisão por vez.
- **Descartar uma frente** pede rever quem depende dela: essas ficam bloqueadas até alguém tirar o `depois de`.
- **A worktree isola arquivos, não o banco nem os serviços externos:** duas frentes abertas no mesmo banco ainda podem
  se atropelar.
