# ESCOPO — F33 Roadmap: ordem de execução de frentes, features e fatias

> **Status:** proposta, antes do Brainstorm · **Data:** 2026-11-29 · **Base:** `origin/main` = `1ec42b5` (v2.29.1)
> **Pedido (Roberto, 29/11):** "sinto falta do controle de execução do roadmap de frentes, features, slices. O
> próprio sdd-open é um projeto grande e infinito, e às vezes me perco na ordem de execução de frentes e slices."
> **Pesquisa que sustenta este escopo:** `sdd/features/PESQUISA_F33_ROADMAP.md` (dez ferramentas, lidas na fonte).
> **Protótipo de medição:** `sdd/reports/evidence/F33_ROADMAP/prototipo-derivar.py` (só leitura, descartável).

## 1. Problema

O SDD Open controla bem o que acontece **dentro** de uma feature: documentos de fase, Verify Gate, ledger por
release, ficha com "Falta", e o `sdd-drive`, que decide a próxima ação a partir de um DEFINE. Nada controla o
nível **acima**: em que ordem as frentes andam, qual fatia vem agora, e se o plano escrito ainda bate com o
repositório.

Três perguntas ficam sem resposta por comando:

1. **O que eu faço agora?** (entre frentes, não dentro de uma)
2. **O que está aberto e esquecido?** (worktree, branch ou feature parcial sem dono na fila)
3. **O plano escrito ainda é verdade?**

## 2. O que foi medido (29/11/2026)

### 2.1 A tabela escrita à mão descolou

A fonte única das frentes é a seção *Estado das frentes* de `sdd/features/PLANO_F4_F15_CONSOLIDADO.md`, mantida à
mão. Conferida na `main`:

| Achado | Evidência |
|---|---|
| A F32 não tem linha | duas worktrees abertas (`feat/f32-kb-wiki`, `f32-publicar`) e o PR #49 aberto, com a v2.30.0 |
| A F25 não tem linha | `sdd/handoffs/HANDOFF_F25_SKILLS_DUPLICADAS.md` e `sdd/releases/F25_SKILLS_DUPLICADAS/` existem |
| A tabela não tem futuro | nenhuma linha ⬜ "só no plano"; o que vem depois está em conversa e em memória de agente |
| A F23 está 🔨 sem próximo passo | a linha lista B1, B2 e B3 publicadas; o que falta só aparece abrindo a ficha |
| O cabeçalho mente a data | "atualizado em 2026-11-19", com linhas de 25/11 |

`docs/roadmap.md` é uma terceira lista, pública, de temas (2 linhas), também à mão e sem ligação com as frentes.

### 2.2 Derivar tudo do disco também não basta

O protótipo deriva o estado de cada feature a partir de `origin/main` (documentos em `sdd/features/` e
`sdd/archive/`, relatório, ficha, prompt de sessão, ledgers) e das worktrees abertas.

| Repositório | Features | Publicadas (último ledger `shipado`) | Último ledger `parcial` | Com documento e sem ledger | Worktrees que não casam com feature |
|---|---|---|---|---|---|
| sdd-open | 42 | 11 | 3 | 27 | 2 de 2 |
| privado (o projeto que usa o Open) | 84 | 41 | 26 | 10 | 36 de 49 |

- No Open, as 27 "sem ledger" estão publicadas: o ledger só existe da F16W2 em diante.
- No privado, as 26 em `parcial` não dizem se ainda vem fatia ou se a feature foi encerrada sem o ledger final.
- O disco distingue fase e fatia publicada. Não distingue **terminada**, **abandonada** e **tem mais por vir**
  no que é anterior ao ledger, nem diz a **ordem**.

### 2.3 A hierarquia frente › feature › fatia não está escrita em lugar nenhum

Ela existe só nos nomes, em três formatos:

| Formato | Exemplo no Open | Onde aparece |
|---|---|---|
| Fatia com id próprio de feature e DEFINE próprio | `F23B2_MODELO_POR_PAPEL`, `F17B_STARTER_ETAPA2`, `F16W2_WINDOWS` | nome dos documentos e da pasta do ledger |
| `slice_id` dentro do ledger de uma feature | `F30_QUALIDADE_CODIGO`: `s1`, `s2`, `s3` | `sdd/releases/{F}/{slice}_{versão}.yaml` |
| O mesmo `slice_id` em várias versões (consertos) | `s2` da F30 em cinco ledgers (v2.27.0 a v2.27.4) | idem |

O ledger tem `feature_id` e `slice_id`, e não tem campo que ligue a feature à frente. O privado usa também o
sufixo `_S<n>` no id da feature (5 famílias com 3 a 5 membros).

### 2.4 Outros fatos que o desenho precisa respeitar

- **O status da ficha é texto livre.** No privado há mais de dez grafias para o campo `Status` ("🚢 publicado",
  "✅ ENCERRADA", "🟡 contido"…). Nenhum script lê isso com confiança. O `estado` do ledger
  (`shipado | parcial | pausa`) é o único sinal de máquina.
- **O roadmap real do privado mora na memória de um agente.** Cerca de 40 linhas de "handoffs" num arquivo de
  memória fora do git, que só aquele agente lê. Isso contraria a regra do pacote de que a verdade mora em script
  ou em arquivo do repositório, igual para os sete agentes.
- **Regra existente, `sdd-handoff`:** "Sem total autoritativo de slices ('s2 de s3' ❌): escopo muda."
- **Regra existente, `RESUMO_ETAPA.md`:** "A fonte da verdade é o filesystem. Nunca criar arquivo de estado
  paralelo." O kanban por feature já é derivado na hora.
- **Regra existente, F26:** os documentos das frentes moram na `main`; cada frente atualiza a própria linha da
  tabela na branch dela. Em 10/11, três worktrees tinham três versões sem commit do mesmo plano.
- **`sdd/traces/` está no `.gitignore`:** a marca de fase serve ao custo, não ao estado entre máquinas.
- **`sdd-archive.py` move os documentos da feature fechada** para `sdd/archive/{F}/`: a derivação tem de ler lá.

## 3. O que a pesquisa externa ensina (resumo; detalhe e fontes no documento de pesquisa)

| Desenho | Quem usa | Resultado observado nas issues |
|---|---|---|
| Um arquivo de estado escrito pelo agente | BMAD v6, Conductor, Task Master, `STATE.md` do GSD | o agente esquece de atualizar; a regeneração apaga edição manual; o último merge vence |
| Um arquivo por item, com status no frontmatter | Backlog.md, ccpm, BMAD v7 | sem conflito de merge; o número sequencial colide entre clones e worktrees |
| Estado derivado dos artefatos | OpenSpec | nada para esquecer; só enxerga o checkout atual (da `main`, as worktrees aparecem com 0%) |
| Sem roadmap | Spec Kit, Kiro, Agent OS | o Spec Kit sugere uma tabela à mão, "sem tooling especial" |

O que vale copiar:

- **GSD:** comando que compara o estado escrito com o disco e o reconstrói; depois de agentes em worktrees
  paralelas sobrescreverem o roadmap, só o orquestrador grava o arquivo compartilhado.
- **BMAD v7:** a ordem fica num arquivo que muda pouco e o status fica em cada item; `next` deriva o que está
  pronto e `status` acusa descolamento e conflito de ordem.
- **Backlog.md:** dependência desconhecida ou ambígua bloqueia (falha fechada); lê o estado das outras branches.
- **BMAD (fluxo de conserto):** em conflito, prefere o status mais baixo.

Nenhuma das dez confere o roadmap contra o que foi de fato entregue. O Open já tem essa peça: o ledger, gravado
pela release com exit code.

## 4. Decisões

### 4.1 Tomadas pelo Roberto (29/11)

| # | Decisão |
|---|---|
| R1 | O controle de roadmap entra no SDD Open, como frente própria (esta), implementada no Open e não no privado nem no starter |
| R2 | Esta frente vem antes do smoke com Playwright (anexo A): foi a que ele mandou abrir e documentar |

### 4.2 Propostas desta sessão, a confirmar no Brainstorm

| # | Proposta | Por quê |
|---|---|---|
| P1 | **Um arquivo de fila, `sdd/ROADMAP.md`**, em que a posição é a ordem. Guarda só o que uma pessoa decide: a ordem, as features de cada frente, o "depois de" quando a dependência é real, e a decisão de encerrar ou descartar | A ordem e a pertinência não existem no disco (2.2, 2.3) |
| P2 | **O arquivo não guarda status.** Fase, fatias publicadas e "em andamento" são derivados de documentos, ledgers, worktrees e branches, na hora | É a regra do `RESUMO_ETAPA.md`, e é onde as outras ferramentas mais falham (seção 3) |
| P3 | **"Acabou" é o ledger `shipado`; "tem mais por vir" é `parcial`.** Só o que não tem ledger final precisa de uma decisão escrita na fila (encerrada, descartada) | O sinal já existe e é gravado por script; evita campo novo |
| P4 | **Sem total de fatias.** A fila diz, no máximo, a próxima fatia de cada frente | Regra da `sdd-handoff` (2.4) |
| P5 | **Um escritor só: a fila é editada apenas na branch padrão.** O número da frente nasce lá, em série | Incidente de 10/11 (2.4); colisão de `max+1` no Spec Kit e no Backlog.md |
| P6 | **`sdd/bin/roadmap.sh` com `estado`, `proximo` e `lint`**, só de leitura. Lê a branch padrão, as worktrees e as branches | Responde as três perguntas da seção 1 |
| P7 | **Uma regra só para "próxima"**, usada por todo comando e toda skill | No Task Master, `list` e `next` divergem |
| P8 | **Dependência desconhecida bloqueia; na dúvida entre dois estados, vale o mais baixo** | Backlog.md e BMAD |
| P9 | **Linha de corte para o passado:** uma linha "anterior ao roadmap" cobre tudo até uma versão ou data | Evita criar 27 ledgers retroativos (2.2) |
| P10 | **Conserto pequeno fica fora da fila:** worktree cujo diff cabe na trilha curta (`sdd/bin/trilha.sh`) não precisa de linha | Sem isso, o lint nasce com 36 avisos no privado |
| P11 | **Sem `sdd/ROADMAP.md`, nada muda:** nenhum aviso, nenhuma pergunta, nenhuma parada | O aluno com uma feature não pode pagar por isso |
| P12 | **Nenhuma atualização depende de instrução em prosa para o agente.** O que a release e a `sdd-new-session` fazem com a fila é chamada de script | Queixa nº 1 nas outras ferramentas (GSD, BMAD) |

## 5. Desenho proposto

### 5.1 O arquivo de fila (rascunho; o formato fecha no Brainstorm, decisão D2)

```markdown
# Roadmap

> Posição = ordem. Edite só na branch padrão. Não escreva status: `bash sdd/bin/roadmap.sh estado` mostra.

corte: v2.30.0   <!-- tudo publicado até aqui é anterior ao roadmap -->

## F23 Economia mensurável
- features: F23_ECONOMIA_MENSURAVEL, F23B2_MODELO_POR_PAPEL, F23B3_CADEIA_REVISAO
- proxima: Grupo A

## F33 Roadmap
- features: F33_ROADMAP

## F34 Smoke com Playwright
- depois de: F33
- features: F34_SMOKE_PLAYWRIGHT

## Doc por área das features
- depois de: F32
- decisao: descartada 2026-12-01, motivo em 1 linha   <!-- só quando houver -->
```

### 5.2 O script

`bash sdd/bin/roadmap.sh <comando>`, bash 3.2 mais python3 da biblioteca padrão, como o `slot.sh`.

| Comando | O que faz | Saída |
|---|---|---|
| `estado` | Uma linha por frente da fila: fase mais alta com documento, fatias publicadas (dos ledgers), worktree ou branch aberta, bloqueio | tabela; só leitura |
| `proximo` | Uma resposta: a primeira frente da fila que não está encerrada e cujas dependências estão encerradas, com a próxima ação (a fase que falta) e o caminho do prompt de sessão ou da ficha | uma linha `PROXIMO: …` |
| `lint` | Compara a fila com o disco | lista de achados |

Códigos de saída propostos, na convenção do pacote: `0` ok · `2` reprovou · `10` nada a fazer · `11` pulado (sem
`sdd/ROADMAP.md`) · `20` bloqueado · `64` uso. Fecham no Design.

O `lint` acusa:

1. worktree ou branch aberta sem linha na fila, fora a trilha curta (P10);
2. feature com DEFINE, ficha ou ledger na branch padrão, posterior ao corte, sem linha;
3. frente com trabalho iniciado antes de a dependência estar encerrada;
4. `depois de` que aponta para frente que não existe;
5. feature listada em duas frentes;
6. `sdd/ROADMAP.md` alterado numa branch que não é a padrão (P5);
7. frente sem movimento há N dias com worktree aberta (se a D6 mantiver).

### 5.3 Ligação com o que já existe

| Onde | O que muda | Como (script, não prosa) |
|---|---|---|
| `sdd-new-session` | Antes de criar a frente, confere se ela está na fila; se não está, pergunta onde entra | chama `roadmap.sh` no checkout principal; sem o arquivo, segue calada |
| `sdd-release` | O pré-voo roda o `lint`; o relatório final termina com o `proximo` | duas chamadas; nada é gravado na fila pela release (P2, P3) |
| `sdd-handoff` | O fecho da ficha termina com o `proximo` | uma chamada |
| `sdd-checar-ambiente` | As worktrees órfãs que ela já lista ganham "sem linha no roadmap" | lê a saída do `lint` |
| skill nova `sdd-roadmap` | Conversa: incluir ideia, reordenar, encerrar, descartar, "onde estou?" | grava na fila, só na branch padrão |

### 5.4 Fatias

- **S1 (só leitura):** molde da fila, `roadmap.sh` com os três comandos, testes com fixture, documentação
  (EN e pt-BR), contrato em `sdd/WORKFLOW_CONTRACTS.yaml`. Prova: rodar no próprio Open e no privado, só leitura.
- **S2 (ligação):** skill `sdd-roadmap`, as chamadas da tabela 5.3, geração para o starter, e a troca da tabela
  *Estado das frentes* pelo `sdd/ROADMAP.md` do próprio Open (D7).

## 6. Decisões em aberto (para o Brainstorm, uma por vez)

| # | Pergunta | Opções | Recomendação |
|---|---|---|---|
| D1 | Qual a convenção de fatia daqui para a frente? | (a) fatia = `slice_id` no ledger de uma feature · (b) fatia = feature com id próprio · (c) as duas, com a fila dizendo a que frente cada feature pertence | (c): a fila resolve a pertinência sem renomear nada do passado |
| D2 | Formato da fila | (a) markdown com listas, como no rascunho · (b) YAML · (c) um arquivo por frente em `sdd/roadmap/` | (a): o aluno lê e edita; a (c) só se a D3 cair |
| D3 | Quem escreve a fila, e onde? | (a) só na branch padrão · (b) cada frente só a própria linha, na branch dela (a regra da F26 hoje) · (c) um arquivo por frente | (a). ⚠️ Em projeto com a branch padrão protegida, ou com o checkout principal só de leitura (o caso do privado), a escrita precisa de um caminho: PR de uma linha, ou a própria release |
| D4 | Linha de corte | por versão, por data, ou as duas | por versão no Open; por data onde não há versão |
| D5 | Onde fica "encerrada sem ledger" e "descartada" | na fila (linha `decisao:`) ou num ledger de encerramento | na fila: é decisão de pessoa, não release |
| D6 | Aviso de frente parada | N dias fixo, slot no `sdd/config.yaml`, ou fora da 1ª versão | fora da S1; entra se a S1 mostrar falta |
| D7 | Destino da tabela *Estado das frentes* e do `docs/roadmap.md` | a tabela congela com um ponteiro para a fila; o `docs/roadmap.md` (temas públicos) fica como está | sim, na S2; a tabela vira histórico |
| D8 | O `lint` reprova (`2`) ou só avisa na 1ª versão? | reprova tudo · avisa tudo · reprova 4, 5 e 6 e avisa o resto | a terceira: o que é erro de escrita reprova, o que é descolamento avisa até a fila estar limpa |

## 7. Rascunho de critérios de aceite (viram ATs em EARS no Define)

| # | Critério | Como provar |
|---|---|---|
| A1 | Sem `sdd/ROADMAP.md`, os três comandos saem `11` e nenhuma skill menciona roadmap | fixture sem o arquivo |
| A2 | `estado` mostra a fase pelos documentos, lendo também `sdd/archive/{F}/` | fixture com feature arquivada |
| A3 | `estado` conta as fatias pelos ledgers e trata `parcial` como aberta e `shipado` como encerrada | fixture com 3 ledgers |
| A4 | `proximo` devolve uma frente só, a primeira da fila com as dependências encerradas | fixture com 3 frentes |
| A5 | `depois de` para frente inexistente bloqueia (`20`) e nunca é tratado como satisfeito | fixture com referência quebrada |
| A6 | `lint` acusa worktree aberta sem linha e não acusa a que cabe na trilha curta | repositório temporário com 2 worktrees |
| A7 | `lint` acusa feature posterior ao corte sem linha e ignora a anterior | fixture com corte |
| A8 | `lint` reprova a fila alterada fora da branch padrão | repositório temporário com branch |
| A9 | Nenhum comando grava arquivo | foto do diretório antes e depois |
| A10 | Os mesmos casos passam no Windows | a suíte por fatias da F16W |
| A11 | No Open e no privado, `estado` e `lint` rodam até o fim e o resultado é conferido à mão contra a seção 2 | log dos dois, só leitura; do privado só entram contagens |

## 8. Riscos

- **Virar mais uma fonte da verdade.** Só não vira se a fila continuar sem status (P2). Qualquer campo de estado
  escrito à mão repete a tabela de hoje.
- **Peso para o aluno.** P11 e A1 são a defesa. O starter recebe a skill pela geração (F17), em modo iniciante.
- **Ruído na primeira execução do privado.** 26 features em `parcial` e dezenas de worktrees antigas pedem uma
  decisão por item. A D8 (avisar antes de reprovar) e o corte (P9) evitam que o gate nasça vermelho.
- **Escrita na branch padrão protegida** (D3). Sem caminho de escrita simples, a fila fica desatualizada pelo
  mesmo motivo da tabela.
- **Casar worktree com feature pelo nome é frágil.** O protótipo errou 2 de 2 no Open. A frente precisa de um
  jeito declarado (a branch ou a pasta registrada na linha, ou um arquivo na worktree), não de adivinhação.
- **A convenção de fatia (D1) decide a qualidade do `proximo`.** Sem ela, ele adivinha pelos nomes.

## 9. Fora deste escopo

- Prioridade automática, estimativa, datas e gráfico de progresso.
- Sincronizar com GitHub Issues ou Projects, ou qualquer serviço externo.
- Reescrever fichas e ledgers antigos; o passado entra pelo corte.
- O smoke com Playwright (anexo A) e a documentação por área das features (plano na worktree da F32).

## Anexo A — Smoke com Playwright como padrão (frente seguinte, para não se perder)

Discutido na mesma sessão de 29/11. Não é desta frente; fica aqui porque hoje não há fila onde registrar.

**Fatos.** O Open não cita navegador: a release tem três slots de smoke (`smoke.before_ok_cmd`,
`smoke.before_push_cmd`, `smoke.after_deploy_cmd`), rodados pelo `sdd/bin/slot.sh`, e eles vêm vazios no
`sdd/config.example.yaml`. O smoke visual foi tirado da F13 no brainstorm de 04/11 ("slot sem leitor é texto
morto") e a F15 entregou só os slots. O privado pluga neles um script próprio com Playwright e Chromium.

**Decisões do Roberto.** Playwright entra como padrão do Open, e o aluno pode trocar. A implementação usa o
Playwright do **Node** (`npx playwright`), não o do Python.

**Propostas a confirmar no Brainstorm daquela frente.**
- Um script padrão (`sdd/bin/smoke-playwright.sh` mais um `.mjs`) que segue o contrato do `slot.sh`: `before_ok`
  sai `10`; `before_push` tira o print de referência; `after_deploy` mede de novo e compara. Erro de console ou
  status HTTP ruim sai `2`; print diferente só avisa. Sem Playwright instalado, sai inconclusivo com o comando
  que instala.
- Opções no `sdd/config.yaml`: lista de URLs, `browser` (chromium, firefox, webkit) e `headless`. Lista vazia =
  nada a medir.
- Os slots vêm preenchidos com o padrão; trocar o comando inteiro continua valendo.
- `sdd-checar-ambiente` acusa a falta de Node ou do Playwright; o guia de adaptação ganha "como trocar o smoke" e
  a dica do navegador com janela quando há WAF na frente do site.
- Motivo de o Chromium ser o padrão: é o padrão do Playwright e o único que ele baixa sem pedir.

## Anexo B — Quadro Kanban e ligação com a plataforma (insumo do DEFINE da S2; adendo de 29/11)

**Contexto.** Depois do build da S1, o Roberto perguntou se o Open deve ter um quadro Kanban e se ele pode ser ligado
à plataforma de ensino (um quadro por aluno). Comparando os métodos, o que serve ao aluno é o Kanban pessoal (puxar o
próximo, trabalho em andamento visível) mais o apetite do Shape Up. O Scrum não serve: as cerimônias e a sprint de
tamanho fixo pressupõem um time e uma agenda regular, e o aluno trabalha sozinho, em horário irregular. A S1 já
entrega metade disso: o `estado` mostra a fase e o último movimento de cada frente e termina com "N frentes
abertas" (G2), e o `proximo` é o "puxar".

**Decisão de encaixe (recomendação aceita para registro, a confirmar no DEFINE da S2).** A S1 é publicada como está,
sem reabrir o DEFINE 1.1 nem o DESIGN 1.3. O que segue entra no DEFINE da S2.

| ID | O que | Regra |
|---|---|---|
| K1 | `roadmap.sh quadro`: as mesmas frentes do `estado`, agrupadas em colunas **Depois · Próximo · Em andamento · Publicado** | Só outra forma de mostrar o mesmo cálculo do `estado`: nenhuma fonte nova e nenhum status escrito à mão (P1). Sem `sdd/ROADMAP.md`, sai 11 como os outros comandos |
| K2 | `--json` no `estado` e no `quadro`, com `"formato": 1` | Vira contrato: teste de formato, e campo novo só por acréscimo. Id da frente estável (o da fila, D1); nenhum caminho absoluto nem nome de máquina na saída |
| K3 | Slot `roadmap.publicar_cmd` no `sdd/config.yaml`, vazio por padrão | Recebe o JSON pelo stdin. Vazio = nada muda (P11). Falha do comando avisa em 1 linha e nunca para a release nem a ficha. O Open não conhece nenhuma plataforma: quem preenche o slot é o projeto que usa o pacote |
| K4 | Chamada do slot no fim da `sdd-new-session`, da `sdd-release` e da `sdd-handoff`, por script com exit code (P12) | Só se o slot estiver preenchido |

**Continua fora (decisões do brainstorm mantidas: YAGNI, D6, G2).** Limite de frentes abertas e coluna "Parada" por N
dias. Só voltam se o Roberto reverter a decisão; nesse caso, como slot vazio por padrão, com o número calibrado pelo
A11.

**Fora do Open: frente própria no projeto privado, depois da F33.** Edge que recebe o JSON com o token pessoal do
aluno; tabela com RLS por dono e limite de envios; tela "Meu quadro" e a visão do mentor. Passa pela `sdd-governanca`
(dado pessoal, consentimento, apagar) e pela `sdd-seguranca`. Por padrão envia só fase, coluna, datas e o id opaco;
título só se o aluno ativar (risco de nome de cliente do contador no título). Decisões em aberto lá: quem vê o quadro
(só o aluno, o mentor do Bravo, o Roberto) e se ela vem antes ou depois da F34.

**Adendo ao Anexo B (29/11, revisão externa do ebook "Uma frente de cada vez", conferida no código):**

| ID | Achado | Conferido em `sdd/bin/roadmap.sh` | Destino |
|---|---|---|---|
| K5 | **Dependência descartada libera quem depende dela.** `decisao: descartada` deixa a frente `encerrada` (linha 566), e o `proximo` aceita como dependência satisfeita (linhas 608–618). Descartar não é entregar: o portal que depende da autenticação descartada passaria a ser indicado | confirmado | **Decidir antes da release da S1**: (a) `descartada` bloqueia quem depende (código 20 no `proximo`, aviso no `lint`), ou (b) manter e documentar. O ebook já avisa o aluno (cap. 8) |
| K6 | **O `proximo` pode recomendar abrir uma frente nova com outras abertas** (a primeira não encerrada, aberta ou não). Contradiz o limite de frentes abertas | confirmado | S2: dar preferência a retomar a frente aberta mais alta; frente nova só quando a pessoa decidir. O ebook ensina a manter as abertas no topo (cap. 5) |
| K7 | **Apetite sem chave na fila.** Chave desconhecida reprova (linha 242) | confirmado | S2: chave `apetite` opcional (horas de dedicação e data). Até lá o ebook manda escrever na linha `por que` |
| K8 | **Fronteira entre Próximo e Depois no `quadro`** | regra adotada no ebook (cap. 10): Próximo = a frente do `proximo`, se ainda não começou; Depois = as demais sem começar | Vira AT do K1 |

**Adendo 2 ao Anexo B (29/11): o que o ebook "Uma frente de cada vez" devolve à F33.** O ebook (complemento para alunos,
fora deste repositório) ensina o método sobre a fila e expôs o que ainda falta ao pacote.

| ID | O que | Quando | Regra |
|---|---|---|---|
| K9 | **Testes a partir dos cenários do ebook:** (a) frente que depende de outra descartada não é indicada pelo `proximo` (prova do K5); (b) frente sem começar posta acima de frentes abertas: o `proximo` indica retomar a aberta (prova do K6); (c) frente pausada com worktree aberta continua contando como aberta no `estado`; (d) branch de conserto pequeno sem linha na fila não gera aviso do `lint` | (a) antes da release da S1, junto com a decisão do K5; (b) a (d) na S2 | (c) e (d) já são comportamento da S1: o teste trava o que o ebook promete ao aluno |
| K10 | **Roteiro da skill `sdd-roadmap`:** modo **adoção** (lista worktrees e branches abertas, monta o rascunho da fila, pede ordem e apetite, ensaia com `--fila` antes da padrão); modo **revisão semanal** (`lint` → `estado` → disjuntor → reordenar → `proximo`); perguntas de **ordem** (valor, urgência, risco, dependência, apetite; uma decisão por vez); regra de **entrada da ideia nova** (urgente e pequena → trilha curta; urgente e grande ou arriscada → topo da fila com Define e Verify Gate; incidente → `sdd-seguranca` modo incidente; o resto → fim da fila) | DEFINE da S2 | Toda gravação da fila continua por script com exit code (P12); a skill só conduz a decisão |
| K11 | **Seção "Como usar a fila" em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`:** puxar o próximo, frentes abertas no topo, limite de frentes abertas como referência (não regra), apetite em horas e data, disjuntor, revisão semanal, descartar uma frente pede rever quem depende dela, a worktree não isola banco nem serviços externos | S2 | Mesmos termos do ebook (frente, feature, fatia, apetite, disjuntor). Repositório público: sem link para o ebook, que é conteúdo de plataforma com login |
| K12 | **Mensagens do `roadmap.sh` por código de saída**, conferidas contra o Anexo E do ebook: 11 (como criar a fila), 20 (rodar o `lint` para achar a linha), e a mensagem nova do K6 ("há frente aberta abaixo desta; retome-a ou desça esta") | Junto com o K6 (S2); 11 e 20 só conferir na S1 | Cada mensagem diz o que fazer, não só o que deu errado |

**Fora (avaliado e recusado):** métricas de fluxo, apetite vencido calculado a partir da linha `por que`, aviso de duas
frentes no mesmo banco e "publicado não é resolvido" como campo do ledger. Ou pedem dado que o Open não tem, ou repetem o
erro de ler texto livre (P1, P12). Voltam só com dado e decisão.
