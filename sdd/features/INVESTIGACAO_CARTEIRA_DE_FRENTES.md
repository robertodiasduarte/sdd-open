# INVESTIGAÇÃO: CARTEIRA_DE_FRENTES

Conferido em: 2026-12-11 · Commit: 06982c9 · Vale até: o início do Build (código: até um arquivo citado mudar; dados: 7 dias)
Pergunta de partida: como a sdd-roadmap, o roadmap.sh, o roadmap-gravar.sh e o lint leem e gravam prioridade, esforço e apetite hoje, e todo lugar que quebra com um dado novo.

## O que descobrimos

- A fila e a ficha são fechadas: chave nova na fila (I-03) e seção nova na ficha (I-05) reprovam, inclusive numa cópia do aluno com versão mais velha. A seção Decisões da ficha aceita a conta sem mudar nenhum leitor (I-06).
- O JSON do quadro tem as chaves de cada frente fixadas por teste (I-15): já é a trava do aceite 8. Mas 5 textos livres saem nele: objetivo, benefícios, funções, por que, próxima e o motivo da decisão (I-16). "R$ 1.600" escrito num deles vaza hoje.
- A ficha, a fila, a investigação e o `sdd/config.yaml` vão para o git (I-18): num repositório público, o valor da hora fica visível para qualquer pessoa.
- "Não fazer" cabe no `descartar` que já existe, com motivo e data (I-10). Mas descartar pressupõe a frente na fila, e o motivo sai no quadro (I-16).
- Esforço é só rótulo (até 1 dia, 2 a 5 dias, mais de 1 semana), sem horas (I-02). Apetite já aceita horas (I-04) e serve de teto para a obrigatória.

<!-- Cada afirmação é uma linha de tabela: | I-nn | classe | afirmação | evidência | -->

## 1. Como funciona hoje

A fila (`sdd/ROADMAP.md`) é lida pelo `roadmap.sh` da branch padrão e gravada só pelo `roadmap-gravar.sh`, num commit sobre `origin/<padrão>`. Prioridade, esforço e apetite são chaves opcionais da linha da frente. A ficha (`sdd/frentes/<ID>.md`) tem 7 seções fixas, e só 3 saem no quadro.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | A lista de chaves da fila é fixa: features, depois de, branch, proxima, por que, apetite, prioridade, esforco, decisao. | sdd/bin/roadmap.sh:74 |
| I-02 | codigo | Esforço aceita só formiga, girafa ou elefante e guarda o rótulo de prazo, sem número de horas. | sdd/bin/roadmap.sh:78 |
| I-03 | codigo | Chave fora da lista é erro do lint (reprova), com a dica de atualizar o pacote. | sdd/bin/roadmap.sh:393 |
| I-04 | codigo | Apetite aceita "20 h", "até AAAA-MM-DD" ou os dois; guarda (horas, data). | sdd/bin/roadmap.sh:439 |
| I-05 | codigo | A ficha tem 7 seções fixas, nesta ordem; seção desconhecida, repetida ou fora de ordem é erro. | sdd/bin/roadmap.sh:152 |
| I-06 | codigo | Só Objetivo, Benefícios e Principais funções saem no quadro, até 600 caracteres cada; Decisões e as outras nunca são lidas para o JSON. | sdd/bin/roadmap.sh:83 |
| I-07 | codigo | Prioridade aceita alta, média ou baixa; o único uso é o aviso do lint quando uma alta está abaixo de uma baixa. | sdd/bin/roadmap.sh:1335 |
| I-08 | codigo | O gravador escreve as chaves na mesma ordem fixa da leitura. | sdd/bin/roadmap-gravar.sh:78 |
| I-09 | codigo | O gravador conhece só os verbos criar, incluir, feature, mover, editar, encerrar, descartar, ficha e investigacao. | sdd/bin/roadmap-gravar.sh:141 |
| I-10 | codigo | Descartar grava "decisao: descartada AAAA-MM-DD, motivo"; o leitor confere esse molde. | sdd/bin/roadmap-gravar.sh:463 |
| I-11 | codigo | A ficha nova passa por `roadmap.sh ficha --checar` antes do commit. | sdd/bin/roadmap-gravar.sh:499 |

## 2. Quantos casos reais

Sem banco. Os dados são a fila deste repositório.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-12 | nao_verificado | Quantas fichas de alunos têm a seção Decisões preenchida, e quantos repositórios de alunos são públicos. | falta: acesso aos repositórios dos alunos |

## 3. Todas as variantes

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-13 | codigo | A decisão de uma frente tem 2 tipos, encerrada e descartada; descartada não libera quem depende dela. | sdd/bin/roadmap.sh:917 |
| I-14 | codigo | O molde da fila mostra prioridade e esforço como opcionais. | sdd/templates/ROADMAP_TEMPLATE.md:20 |

## 4. Todos os caminhos

Quem lê ou grava prioridade, esforço, apetite e decisão: o leitor (estado, quadro, lint, ficha), o gravador (incluir, editar, descartar), a skill (inclusão, revisão semanal, ideia nova), o publicador (envia o JSON à plataforma), o molde, os documentos e 3 testes. `seguranca-motor.py` e `duplicadas.sh` usam a palavra "prioridade" para outra coisa.

Varredura: prioridade, esforco, esforço, apetite, decisao, descartada, CHAVES, SECOES, PUBLICAS, FRENTE, publicar_cmd, config.yaml

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-15 | codigo | lê: o teste fixa o conjunto exato de chaves de cada frente no JSON; chave nova reprova o teste. | tests/test_f33s3_roadmap_quadro.py:29 |
| I-16 | codigo | lê: o JSON leva por_que, proxima e decisao com o motivo em texto livre. | sdd/bin/roadmap.sh:1093 |
| I-17 | codigo | lê: o publicador manda o JSON do quadro ao comando do projeto, no fim da sdd-new-session, da sdd-release e da sdd-handoff. | sdd/bin/roadmap-publicar.sh:2 |
| I-18 | documentado | grava: o `sdd/config.yaml` vai para o git (por isso o token não vai nele). | docs/pt-BR/fronts-queue.md §Guardar o token |
| I-19 | codigo | grava: a skill monta a ficha com 5 perguntas, a 4ª e a 5ª são prioridade e esforço; "não sei" deixa vazio. | .agents/skills/sdd-roadmap/SKILL.md:129 |
| I-20 | codigo | lê: a revisão semanal confere apetite estourado e frente parada. | .agents/skills/sdd-roadmap/SKILL.md:184 |
| I-21 | codigo | lê: "Ideia nova" faz as perguntas de ordem (valor, urgência, risco, dependência, apetite), sem medir valor. | .agents/skills/sdd-roadmap/SKILL.md:190 |
| I-22 | codigo | lê: o teste da F38 confere que só objetivo, benefícios e funções saem da ficha. | tests/test_f38_ficha_da_frente.py:171 |
| I-23 | codigo | lê: o teste da F40 confere que os documentos citam as chaves do JSON. | tests/test_f40_quadro_datas_investigacao.py:249 |
| I-24 | inferido | Contorno: um valor em reais escrito pelo aluno no objetivo, nos benefícios, no por que, na próxima ou no motivo do descarte sai no quadro; nenhuma trava confere isso hoje. | de I-06, I-16 |
| I-25 | inferido | Contorno: a fila é lida da branch padrão; uma chave nova gravada por uma versão nova reprova o lint numa pasta do aluno que ainda está na versão velha. | de I-01, I-03 |

## 5. O que já existe parecido

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-26 | codigo | A F41 acrescenta o custo ao JSON só no envio, ligado por slot do projeto, sem mudar o `quadro --json`: modelo para dado que não deve sair por padrão. | sdd/bin/roadmap-publicar.sh:22 |
| I-27 | codigo | O token do quadro mora fora do git, num arquivo do usuário em ~/.config/sdd: modelo para dado sensível que não vai ao repositório. | sdd/bin/roadmap-publicar.sh:14 |
| I-28 | codigo | A investigação inicial já vive num arquivo próprio por frente (`sdd/investigacoes/<ID>.md`), gravado pelo mesmo commit da inclusão; o quadro mostra só a data. | .agents/skills/sdd-roadmap/SKILL.md:144 |

## 6. Dados faltantes ou sujos

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-29 | inferido | Não há horas por esforço: a conta precisa de um número por rótulo (decisão em aberto na ficha). | de I-02 |
| I-30 | inferido | Não há lugar para o valor da hora, o uso, o custo de manter nem a tese; todo lugar dentro do repositório vai para o git. | de I-18, I-28 |
| I-31 | inferido | Não há lista de "não fazer": descartadas aparecem no `estado` e fora das colunas do quadro, sem as horas poupadas. | de I-10, I-13 |

## 7. Decisões, perguntas abertas e fora do escopo

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-32 | informado | Fora desta rodada: campos novos no quadro, a tela da plataforma, categoria aposta e horas empatadas. | Roberto, 2026-12-11 |

- D-1: a conta mora na seção Decisões da ficha (ou num arquivo próprio por frente, como a investigação), não numa chave nova da fila: nenhum leitor muda e nada sai no quadro (base: I-03, I-06, I-25, I-28).
- D-2: aceite 8 precisa de uma trava nova: o leitor (ou o gravador) recusa "R$" nos textos que saem no quadro; o teste de chaves fixas já cobre o campo novo (base: I-15, I-24).
- D-3: "não fazer" usa `descartar` com motivo e horas, sem reais; a frente entra e sai no mesmo commit, ou um verbo novo grava as duas linhas de uma vez (base: I-10, I-31).
- D-4: o valor da hora vai para o git em qualquer lugar do repositório; perguntar ao Roberto se basta o aviso de repositório público ou se ele mora fora do git, como o token (base: I-18, I-27).
- D-5: a tese mora num arquivo próprio (por exemplo `sdd/TESE.md`), conferido por script; o quadro não o lê (base: I-06, I-28).
- D-6: obrigatória usa o apetite em horas que já existe como teto (base: I-04).
- D-7: mudar SKILL.md, molde, `docs/fronts-queue.md` (as 2 línguas) e MANIFEST.txt junto; o teste da F40 confere os documentos (base: I-23).
