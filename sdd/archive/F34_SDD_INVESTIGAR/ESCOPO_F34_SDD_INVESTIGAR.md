# ESCOPO — F34 Investigação da frente (`sdd-investigar`)

> **Status:** proposta, antes do Brainstorm · **Data:** 2026-11-29 · **Base:** `origin/main` = `3a831c2` (v2.32.0)
> **Pedido (Roberto, 29/11):** uma etapa antes do Brainstorm, análoga à KB e à engenharia reversa, para investigar o
> sistema **atual** antes de alterar uma regra. "Algo realmente temporário, válido apenas para a frente a ser
> desenvolvida, porque é muito perecível a informação." Três objetivos: **facilitar a vida do aluno**, **padronizar o
> processo de investigação** e **não deixar que o aluno esqueça de investigar antes de alterar**.
> **Origem:** uma sessão real num projeto privado que usa o Open (seção 2). Do privado, só a forma dos achados e
> contagens entram aqui.

## 1. Problema

O SDD Open especifica bem o que se quer (Define), o domínio (KB) e o produto dos outros (engenharia reversa). Falta
o passo que vem antes de tudo quando a feature **altera um comportamento que já existe**: descobrir como o sistema se
comporta hoje, com evidência, antes de decidir o que mudar.

Sem esse passo:

1. **A spec nasce de suposição.** O que o código parece fazer não é o que os dados mostram.
2. **As decisões de escopo aparecem tarde.** Elas dependem de fatos que só o Design (ou o Build) descobre, e o
   Define volta.
3. **Cada investigação é improvisada.** O agente responde o que perguntaram e não procura variantes nem caminhos
   que contornam a regra.
4. **O que se descobriu se perde.** Fica na conversa. Para levar à frente, alguém escreve um prompt à mão.
5. **O aluno não sabe que precisava investigar.** Nada no fluxo pergunta.

## 2. Caso de origem (projeto privado, 29/11/2026, anonimizado)

### 2.1 O que aconteceu

A sessão começou com uma **pergunta sobre comportamento**, não com um pedido de feature: "os participantes acessam
todas as mentorias ao vivo, certo?". Para responder, o agente leu o código do controle de acesso e consultou o banco
de produção, só leitura. A pergunta virou uma regra nova: o aluno só assiste às **gravações** dos encontros ao vivo a
partir da **primeira data do seu contrato**, e a renovação não muda essa data.

### 2.2 O que só os dados mostraram (e mudou o escopo)

| # | Achado | Fonte | Efeito na spec |
|---|---|---|---|
| 1 | Nenhuma das 19 gravações da turma tinha data legível pelo sistema: sem vínculo com o evento da agenda, e o leitor de data no título não reconhecia o formato usado | banco + função | virou item 1 da frente (dar data às gravações) |
| 2 | A renovação sobrescreve o início do contrato (uma linha por aluno); em 27 renovações o início avançou | banco (tabela de histórico) | virou item 2 (guardar a primeira data a partir do histórico) |
| 3 | O histórico de alterações cobre só a partir de uma data; 112 de 163 contratos são anteriores a ele | banco | virou pergunta aberta (renovação anterior à plataforma) |
| 4 | A maioria dos alunos passa pelo controle de acesso por uma **matrícula espelho** criada automaticamente, não pelo contrato; a data dessa matrícula é reajustada a cada 6 meses | código + banco (184 matrículas) | a checagem nova tem de rodar para **qualquer** via de entrada; usar a data da matrícula daria resultado errado |
| 5 | Existe uma regra pronta e parecida (de outro produto) que parecia reaproveitável, mas ela se baseia na matrícula e só olha uma categoria de aula | código | registrada como "parecida que não serve" |
| 6 | Há dois tipos de encontro (mentoria e encontro com os mentores), cadastrados com o **mesmo tipo** na agenda e com **categorias diferentes** nas gravações (13 numa, 6 noutra) | banco | a regra passou a valer pela turma, não pela categoria |
| 7 | Os cursos com turma própria também têm encontros gravados (58 no total), em que as aulas "extra" **não** são encontros | banco | ficou fora do escopo (a confirmar no Define) |

### 2.3 Onde a investigação sem método falhou

1. **Afirmação sem classe.** O agente disse "o contrato não tem histórico de renovações". O histórico existia; o que
   não existia era a primeira data **no contrato**. Faltou separar o que foi visto do que foi deduzido.
2. **O contorno apareceu no fim.** O achado nº 4, o mais grave (o ramo novo no caminho do contrato não barraria
   ninguém), só apareceu quando o agente escrevia o prompt da frente, depois de três rodadas de conversa. Nenhum passo
   pedia "por quantos caminhos alguém chega ao resultado?".
3. **As variantes vieram do usuário.** O achado nº 6 só apareceu porque o usuário perguntou se o produto tinha
   dois tipos de encontro ao vivo (mentoria e encontro com os mentores). Nenhuma varredura sistemática dos tipos.
4. **O resultado morou na conversa.** O prompt detalhado para a frente foi escrito à mão e colado; a frente nasceu
   sem nenhum documento.
5. **A investigação aconteceu antes da frente existir.** Rodou no checkout principal (o espelho só de leitura); a
   frente foi criada no meio, e o documento teria de atravessar para ela.

## 3. O que o Open já tem (medido em `3a831c2`)

| Peça | Onde | O que cobre | O que não cobre |
|---|---|---|---|
| Cartógrafo | `sdd-define` passo 1.5 · `.agents/skills/sdd-define/references/cartografo.md` · `sdd/bin/contexto-lint.sh` · `sdd/contexto/<slug>.md` | as regras que o **código** do domínio já impõe, com `arquivo:linha`, em contexto fresco; validade por arquivos mudados (`--validade`) | dados; a pergunta desta frente; variantes; contornos; decisões. É **permanente por domínio** e roda **dentro** do Define |
| Engenharia reversa | `sdd-engenharia-reversa-saas` 1.2.2 · `assets/ENGENHARIA_REVERSA_TEMPLATE.md` · `references/PROTOCOLO_ENGENHARIA_REVERSA.md` | investigação **antes do Brainstorm**, com classes de evidência (observado, documentado, informado, inferido, não verificado) e ID por achado | o próprio sistema (é para SaaS de terceiros, só fontes públicas) |
| KB | `sdd-kb` | conhecimento **permanente** do domínio | o estado atual do sistema; o que é desta frente |
| Brainstorm | `sdd-brainstorm` 2.5.2 | "investigue a dor antes de falar de solução" | não investiga código nem dados |
| Design | `sdd-design` | lê código e varre landmines por superfície | investiga **como construir**, depois que o Define já decidiu **o quê** |
| Cópia para a frente | `.agents/skills/sdd-new-session/scripts/copiar-docs.sh` | leva BRAINSTORM, DEFINE, DESIGN e UX_REVIEW do checkout principal para a frente (só nome idêntico; copia, não move) | qualquer prefixo novo |
| Arquivamento | `sdd/bin/sdd-archive.py` (`PREFIXOS`) | aposenta os documentos da feature fechada | não conhece `ENGENHARIA_REVERSA_` (lacuna já existente) nem um prefixo novo |
| Trilha curta | `sdd/bin/trilha.sh` | publicação sem DEFINE para conserto pequeno (até 3 arquivos, 100 linhas) | é justamente onde se altera sem investigar |
| Resumo de etapa | `sdd/templates/fragments/RESUMO_ETAPA.md` | linha de produção; ➖ só com decisão registrada | não tem etapa de investigação |
| Fila de frentes | F33 S2 · `sdd-roadmap` 1.0.0 · `sdd/bin/roadmap.sh` · `roadmap-gravar.sh` | ordem das frentes | o Open ainda **não tem** `sdd/ROADMAP.md`: a fila não foi adotada no próprio repositório |

Nada no Open trata de investigar o próprio sistema antes do Brainstorm.

## 4. Decisões tomadas (Roberto, 29/11)

- **R1 — Temporário por frente.** O documento vale só para a frente em que nasce; a informação é perecível. O que
  durar mais vai para o playbook ou o `sdd/contexto`, pelos mecanismos que já existem.
- **R2 — Três objetivos:** facilitar a vida do aluno, padronizar a investigação, impedir o esquecimento.
- **R3 — Frente própria (F34)**, não fatia da F33: a F33 trata da ordem das frentes; esta é uma fase do fluxo.
- **R4 — Só o papel corre em paralelo à F33.** Brainstorm, Define, UX Review e Design podem andar já. **O Build da
  F34 só começa depois que a F33 terminar**: a última fatia dela publicada, o papel das releases no `main` e a linha
  dela encerrada. Detalhe na seção 10.
- **R5 — A proposta da seção 5 foi aprovada como ponto de partida** ("perfeito"). As decisões da seção 6 continuam
  em aberto.

## 5. Proposta (desenho preliminar, a validar no Brainstorm)

### 5.1 O artefato

`sdd/features/INVESTIGACAO_{F}.md`, um por frente, produzido pela skill nova `sdd-investigar`. O agente faz o trabalho;
o aluno responde às decisões.

Cabeçalho obrigatório:

```text
Conferido em: 2026-11-29 · Commit: 3a831c2 · Vale até: o início do Build (ou N dias)
Pergunta de partida: <a frase do aluno, como ele disse>
```

Abre com **"O que descobrimos"**, até 5 linhas em linguagem de aluno. A tabela de evidências vem depois.

### 5.2 As 7 perguntas fixas (uma seção cada; o lint recusa se faltar)

1. **Como funciona hoje:** o caminho principal, no código. Com `sdd/contexto/<slug>.md` válido, cita o mapa do
   cartógrafo em vez de remapear.
2. **Quantos casos reais:** números do banco ou dos dados. Só contagens; nenhum nome, CPF, e-mail ou linha crua.
3. **Todas as variantes:** cada tipo, categoria e formato do objeto (pegaria o achado nº 6 sem depender do usuário).
4. **Todos os caminhos de entrada:** por onde alguém chega ao resultado, e se a mudança cobre todos (pegaria o
   achado nº 4 no começo).
5. **O que já existe parecido:** e por que serve ou não serve (achado nº 5).
6. **Dados faltantes ou sujos:** o que a regra vai precisar e não está lá (achado nº 1).
7. **Decisões, perguntas abertas e fora do escopo:** o que o Brainstorm e o Define consomem.

### 5.3 Classes de evidência

Cada afirmação leva ID (`I-01`…), classe e evidência:

| Classe | Evidência exigida |
|---|---|
| `codigo` | `arquivo:linha` |
| `dados` | a consulta (só leitura), o resultado resumido e a data |
| `documentado` | o documento e a seção |
| `inferido` | de quais IDs a inferência sai |
| `nao_verificado` | o que faltou para verificar |

Molde: as classes da engenharia reversa, adaptadas ao próprio sistema.

### 5.4 Só leitura

- Consulta gravada no documento tem de ser só de leitura: o lint recusa `INSERT`, `UPDATE`, `DELETE`, `MERGE`, DDL,
  `BEGIN`, `COMMIT`, `CALL`, `COPY`.
- Nada de transação, fixture ou gate contra produção.
- Sem acesso ao banco: a seção 2 vira `nao_verificado` com o que o aluno teria de conferir, ou `prova_manual`. Nunca
  se inventa número.

### 5.5 Vida e morte do documento

- **Nasce** antes do Brainstorm. Pode nascer no checkout principal, antes de a frente existir, porque só produz
  documento.
- **Atravessa para a frente** pela `copiar-docs.sh`, com o prefixo novo, movendo em vez de copiar para não sobrar
  arquivo solto no checkout principal (decisão D4).
- **Vence:** as afirmações `codigo` vencem quando um arquivo citado muda depois do commit do cabeçalho (mesma lógica
  do `contexto-lint.sh --validade`). As `dados` vencem pela data. O pré-voo do Build reconfere.
- **Morre** na release: vai para `sdd/archive/<F>/` com os outros documentos da frente (prefixo no `sdd-archive.py`).
- **Antes de morrer, entrega o que dura:** a release propõe candidatos para o playbook ou o `sdd/contexto`, pelo
  mecanismo de candidatos que já existe. O resto morre com a frente.

### 5.6 Impossível de esquecer: quatro pontos

| Onde | O que acontece | Trava? |
|---|---|---|
| `sdd-brainstorm` e `sdd-define`, passo 0 | Entrada que fala de algo que já existe (tabela, função ou tela citada; "hoje", "atual", "mudar", "regra") ⇒ recomendam investigar antes | Não, recomenda |
| DEFINE, Technical Context (linha nova, ao lado de `CONTEXTO de domínio`) | `Investigação: INVESTIGACAO_{F}.md · conferida em AAAA-MM-DD` ou `pulada — <motivo>` | **Sim** (proposta): vazia ⇒ Verify Gate sai `5` |
| `sdd-build`, pré-voo | roda a validade; vencida ⇒ reconfere antes de codar | Só reconfere |
| `sdd-release`, trilha curta | mexeu em função de banco ou migração sem investigação ⇒ alerta "você conferiu o comportamento atual?" | Não, alerta |

Pular é sempre possível, a uma linha de distância, e fica registrado. Isso segue a regra do ➖ do resumo de etapa.
A linha de produção ganha a etapa: `✅ setup — ✅ investigação — ⬜ /brainstorm — …`.

### 5.7 Fácil para o aluno

- **Ponto de partida natural:** o aluno chega com uma pergunta, não com um comando. A skill reconhece pergunta sobre
  comportamento atual ("hoje isso faz X, certo?") e oferece a investigação.
- **O documento é a passagem de bastão:** o Brainstorm ou o Define da frente leem o `INVESTIGACAO_{F}.md`. Ninguém
  escreve prompt à mão nem cola texto.
- **Prazo curto:** termina quando as 7 perguntas estão respondidas para **esta** mudança, não quando o sistema está
  mapeado.

### 5.8 Relação com o que existe

- **Cartógrafo:** complementar. O cartógrafo responde "quais regras o código do domínio impõe" (permanente). A
  investigação responde "o que acontece hoje com o que eu quero mudar" (desta frente). A pergunta 1 cita o mapa do
  cartógrafo quando ele está válido.
- **Engenharia reversa:** reaproveita o molde, as classes e a postura (só leitura, evidência por achado), mas aponta
  para o próprio sistema e não orquestra Brainstorm e Define.
- **KB:** recebe os candidatos duráveis, nunca o documento inteiro.

## 6. Decisões em aberto (para o Brainstorm, uma por vez)

- **D1 — O documento vai para o git?** Recomendação: versionado na frente e aposentado na release. Fora do git,
  morre com a pasta (mais temporário), mas se perde quando a sessão cai e a revisão adversarial não vê a evidência.
- **D2 — A linha do DEFINE trava o Verify Gate?** Recomendação: trava (exit `5`), porque é o único ponto que impede o
  esquecimento de verdade; pular continua a uma linha de distância.
- **D3 — Nomes:** skill `sdd-investigar`, artefato `INVESTIGACAO_{F}.md`, rótulo "Investigação" na linha de produção
  e na tabela de fases do `AGENTS.md.tmpl`. Alternativas: `sdd-diagnostico`, `ESTADO_ATUAL_{F}.md`.
- **D4 — Onde nasce antes da frente existir, e como atravessa:** mover pela `copiar-docs.sh`, ou a investigação já
  termina chamando a `sdd-new-session`, ou nasce numa pasta fora do git.
- **D5 — Como detectar "mexe em algo que já existe":** heurística por palavras e nomes citados, pergunta direta ao
  aluno, ou as duas.
- **D6 — Validade:** "até o início do Build", N dias, ou os dois (o que vencer primeiro).
- **D7 — Revisor contestador:** um agente sem a conversa tenta refutar as perguntas 3 e 4. Opcional, só para frente
  grande, ou fora do escopo.
- **D8 — Projeto sem banco ou sem acesso a ele:** a pergunta 2 vira `nao_verificado` ou `prova_manual`; definir o
  texto e se isso trava algo.
- **D9 — Trilha curta:** só alerta (proposta) ou exige uma investigação mínima de uma linha.
- **D10 — Fila:** registrar a F34 na fila exige antes adotar `sdd/ROADMAP.md` no próprio Open (a F33 S2 previa a
  troca da tabela *Estado das frentes* pela fila). Adotar agora, nesta frente, ou registrar só na tabela.
- **D11 — Lacuna já existente:** incluir `ENGENHARIA_REVERSA_` no `PREFIXOS` do `sdd-archive.py` (e na
  `copiar-docs.sh`) nesta frente, aproveitando a mesma mexida.

## 7. Rascunho de critérios (viram ATs em EARS no Define)

- **A1** — O lint recusa `INVESTIGACAO_{F}.md` sem uma das 7 seções, sem cabeçalho de validade, ou com afirmação sem
  ID, classe ou evidência.
- **A2** — O lint recusa consulta que não seja só de leitura (lista da 5.4), inclusive em maiúsculas, minúsculas e
  com comentário no meio.
- **A3** — A validade acusa vencido quando um arquivo citado em `codigo` muda depois do commit do cabeçalho, e quando
  a data passa do prazo (D6).
- **A4** — `copiar-docs.sh` leva `INVESTIGACAO_{F}.md` para a frente de nome idêntico, conforme D4, e não toca nome
  parecido.
- **A5** — `sdd-archive.py` aposenta `INVESTIGACAO_{F}.md` junto com a feature (e `ENGENHARIA_REVERSA_`, se D11).
- **A6** — Com D2 = trava: DEFINE sem a linha `Investigação` faz o Verify Gate sair `5`; com `pulada — <motivo>`, não.
- **A7** — O resumo de etapa mostra a investigação: ✅ com o arquivo, ➖ só com pulo registrado, ⬜ no resto.
- **A8** — `sdd-brainstorm` e `sdd-define` recomendam investigar quando a entrada cita algo existente (D5), e não
  recomendam numa feature nova.
- **A9** — Pela trilha curta, mexer em migração ou função de banco sem investigação gera o alerta (D9) e não trava.
- **A10** — Sem `INVESTIGACAO_*`, nada muda para quem não usa a skill: projetos antigos seguem iguais, salvo a linha
  do DEFINE (D2).
- **A11** — Prova no caso de origem: a investigação refeita pela skill no projeto privado, **só de leitura**, acha os
  achados 1, 4 e 6 da seção 2.2 sem ajuda do usuário. Só contagens entram neste repositório.

## 8. Riscos

- **Vira cerimônia:** pesar como a engenharia reversa em toda mudança pequena atrasa o aluno. Mitigação: opcional,
  com gatilho, prazo curto, pular a uma linha.
- **Fica velho e engana:** mitigação: validade automática (A3) e reconferência no Build.
- **Repete o Design e o cartógrafo:** mitigação: o Design e o Define **citam** os IDs (`I-nn`) em vez de investigar
  de novo; a pergunta 1 cita o mapa do cartógrafo.
- **Vaza dado pessoal:** a investigação lê produção. Mitigação: só contagens no documento; o lint procura padrões de
  CPF, e-mail e telefone (reaproveitar o que a `sdd-higiene-dado` já procura).
- **Escreve em produção sem querer:** mitigação: o lint da 5.4 e a regra de só leitura no texto da skill.
- **Gatilho falha nos dois sentidos:** recomenda demais (irrita) ou de menos (esquece). Mitigação: D5 com a pergunta
  direta como rede.

## 9. Fora do escopo

- Mapear o sistema inteiro (é o cartógrafo, por domínio, e a KB).
- Diagnóstico de desempenho do banco (é a `sdd-desempenho-banco`).
- Investigar produto de terceiros (é a engenharia reversa).
- Escrever em produção, criar dado de teste ou rodar gate contra produção.
- Revisor contestador obrigatório (D7 decide se entra como opcional).

## 10. Paralelo com a F33

- **⛔ O Build da F34 só começa depois que a F33 terminar** (R4). Até lá, só as fases de papel. Ao começar o Build:
  rebasear sobre o `origin/main` atualizado e conferir se o Design ainda vale para a `sdd-new-session` e a
  `sdd-release` que a F33 deixou (se não vale, `sdd-iterate` antes de codar).
- **Antes de abrir:** a pasta da F33 S2 tinha 2 commits de papel da release v2.32.0 (ledger e evidências) e uma
  pasta da curadoria que não estavam no GitHub em 29/11. Subi-los é da janela da F33.
- **Arquivos em comum:** `sdd-new-session` (a `copiar-docs.sh`) e `sdd-release` (o alerta da trilha curta e o
  arquivamento). A S2 da F33 mexeu nas duas skills. Quem publicar por último rebaseia e confere o texto delas, não só
  a versão.
- **Conflitos de rotina:** `MANIFEST.txt`, README, versão e a linha no plano, como na F27 com a F26.
- **Playbook:** IDs `LM-nnn` colidem entre sessões paralelas; a curadoria da segunda frente confere antes de gravar.
