# INVESTIGAÇÃO: SDD_RTC_s3

Conferido em: 2026-12-21 · Commit: 4b2121f8 · Vale até: o início do Build (código: até um arquivo citado mudar; dados: 7 dias)
Pergunta de partida: o que a sdd-define e a revisão NBC precisam mudar para as duas revisões rodarem no fim do Define.

## O que descobrimos

- Hoje nada obriga a revisão: a `sdd-define` termina no passo 13 e não cita NBC nem RTC (I-01, I-02), e o Design começa sem conferir nada do DEFINE (I-05). A trava da governança (marcador no DEFINE) já para o gate, o encadeamento e o drive (I-04, I-06), mas não quem chama `/sdd-design` à mão (I-19).
- O alarme dispara demais: a frase de N.A. da própria linha Governança ("sem dinheiro, lançamento, nota fiscal…") responde por 15 dos 33 disparos NBC e 11 dos 21 RTC nos DEFINEs deste repositório (I-10, I-11). Sem tratar isso, o projeto paga revisor à toa.
- A conferência final não serve de trava: depois que um achado aplicado cria um teste novo, ela reprova o próprio relatório (I-08, I-12). A trava precisa olhar só as decisões.
- Ligar os 3 tipos na NBC não é só trocar uma chave: o cálculo de "regra que muda no período" quebra com o escopo por ano (I-14), e os 23 achados já gravados no gabarito ficam fora da forma nova (I-13).
- O teste que passou do teto no Windows não tem folga: a mesma parte levou 456, 571 e mais de 600 s em 3 execuções do mesmo código (I-17).

<!-- Cada afirmação é uma linha de tabela: | I-nn | classe | afirmação | evidência | -->

## 1. Como funciona hoje

A `sdd-define` grava o DEFINE no passo 9 e roda governança (11), segurança (12) e desempenho (13); os três podem acrescentar testes de aceitação. As revisões NBC e RTC são skills avulsas, que o aluno chama depois. As duas usam o mesmo motor, com a diferença de cada tema no `tema.json`.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | O passo 13 (desempenho) é o último antes do encerramento; o próximo passo já é o UX review ou o Design. | .agents/skills/sdd-define/SKILL.md:378 |
| I-02 | codigo | O encadeamento do fim do Define vai direto a ux-review ou design; a frase de fecho cita só governança, segurança e desempenho. | .agents/skills/sdd-define/SKILL.md:458 |
| I-03 | codigo | O alarme por termos é uma função interna do motor; nenhum verbo o oferece, então a sdd-define não tem como perguntar "dispara?" sem despachar o revisor. | scripts/motor_revisao.py:898 |
| I-04 | codigo | O `verify-gate.sh` sai 5 com qualquer marcador NEEDS CLARIFICATION ativo no DEFINE, fora de cerca. | sdd/bin/verify-gate.sh:173 |
| I-05 | codigo | O passo 1 do Design lê o DEFINE sem rodar o `verify-gate.sh`; nenhuma linha da skill o cita. | .agents/skills/sdd-design/SKILL.md:81 |
| I-06 | codigo | O encadeamento (`seguir`) para quando o DEFINE tem marcador ativo. | sdd/bin/sdd-fluxo.sh:735 |
| I-07 | codigo | Na NBC, "adiar" não pede motivo e nada entra no DEFINE; na RTC, o motor exige o motivo. | .agents/skills/sdd-nbc-review/references/procedimento.md:254 |
| I-08 | codigo | A conferência exige um veredito para cada teste de aceitação do DEFINE, nas fases revisor e final. | scripts/motor_revisao.py:1064 |

## 2. Quantos casos reais

Sem banco. Os dados são os DEFINEs deste repositório (85, em `sdd/features` e `sdd/archive`), os casos do gabarito e os tempos do CI.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-09 | dados | Nos 10 casos do gabarito NBC, o alarme NBC dispara em 8 e o RTC em 3; nos 14 da RTC, 8 e 7. Em 2 casos disparam os dois. | Q-01 · 2026-12-21 · rodada por Claude |
| I-10 | dados | Nos 85 DEFINEs deste repositório (de método, quase nenhum contábil), o alarme NBC dispara em 33 e o RTC em 21. | Q-01 · 2026-12-21 · rodada por Claude |
| I-11 | dados | Sem as linhas Governança, Segurança e Desempenho, os disparos caem para 18 (NBC) e 10 (RTC). | Q-02 · 2026-12-21 · rodada por Claude |
| I-12 | dados | Relatório RTC com todos os achados decididos: a conferência final aprova; com um teste novo no DEFINE, o mesmo relatório reprova ("AT-099 sem veredito"). | Q-03 · 2026-12-21 · rodada por Claude |
| I-13 | dados | Com os tipos ligados, os 23 achados dos relatórios do gabarito NBC ficam fora da forma. | Q-04 · 2026-12-21 · rodada por Claude |
| I-14 | dados | Com o escopo da NBC (ano), a função que diz se a regra muda no período falha com erro de chave ausente. | Q-04 · 2026-12-21 · rodada por Claude |
| I-15 | dados | Das 379 regras NBC, 12 são premissa e 18 têm conflito entre fontes; das 96 RTC, 8 e 11. As 9 bases NBC e as 2 RTC estão pendentes de revisão. | Q-04 · 2026-12-21 · rodada por Claude |
| I-16 | nao_verificado | Quantos projetos de alunos têm relatório NBC no formato atual, sem tipo. | falta: acesso aos projetos dos alunos |
| I-17 | dados | No Windows, a parte 4 da classe Projeto levou 455,9 s, 571,1 s e passou de 600 s em 3 execuções do mesmo código; as partes 1 e 3 já chegaram a 435,5 s e 474,0 s. | Q-05 · 2026-12-21 · rodada por Claude |

## 3. Todas as variantes

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-18 | codigo | A NBC não liga nenhum recurso (tipos, conflito, data-base, aviso de base velha). | .agents/skills/sdd-nbc-review/scripts/tema.json:304 |
| I-19 | inferido | Quem chama `/sdd-design` à mão passa com achado sem decisão, mesmo com marcador no DEFINE: só o build pararia. | de I-04, I-05 |
| I-20 | codigo | O modo web da `sdd-define` só recomenda, em texto, as skills complementares de governança e segurança; não despacha revisor. | .agents/skills/sdd-define/web/MODO_WEB.md:38 |
| I-21 | codigo | O título do achado tem 4 campos sem tipos (NBC) e 5 com tipos (RTC). | scripts/motor_revisao.py:840 |
| I-22 | inferido | O DEFINE pode cair em 4 situações: nenhum alarme, só NBC, só RTC, os dois; nos dois, são até 2 revisores, 6 perguntas de escopo na 1ª vez e 1 pergunta por achado. | de I-09 |

## 4. Todos os caminhos

Um DEFINE chega ao Design por 4 caminhos: à mão, pelo encadeamento, pelo UX review e pelo drive (que começa no Build). O relatório só é gravado pelo revisor e pela skill da revisão.

Varredura: nbc-review, rtc-review, nbc_review, rtc_review, NBC_REVIEW, RTC_REVIEW, Governança, NEEDS CLARIFICATION, verify-gate, --checar, passo 11, passo 13, alarme, tipos, adiar, lista.txt, 21 skills

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-23 | codigo | lê: o drive confere marcador e governança com `verify-gate.sh --checar` antes de começar, sem rodar o comando do gate. | sdd/bin/sdd-drive.sh:281 |
| I-24 | codigo | lê: o UX review lê o DEFINE e não confere marcador; é um caminho até o Design sem passar pela trava. | .agents/skills/sdd-ux-review/SKILL.md:92 |
| I-25 | codigo | grava: `registrar` grava a decisão no relatório que recebe, sem conferir se ele está dentro do projeto. | scripts/motor_revisao.py:2540 |
| I-26 | codigo | grava: `aplicar` grava no DEFINE que recebe, sem conferir se ele está dentro do projeto. | scripts/motor_revisao.py:2677 |
| I-27 | codigo | lê: um teste fixa o passo 13 e o Status da sdd-define; passo novo entra depois, sem renumerar os atuais. | tests/test_f27_textos.py:41 |
| I-28 | codigo | lê: o teste do starter fixa 21 skills na lista e nos textos. | tests/test_gerar_starter.py:115 |

## 5. O que já existe parecido

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-29 | codigo | O passo 11 (governança) é o modelo: grava o marcador antes do despacho, faz a foto antes e depois, uma pergunta por lacuna, e só então tira o marcador. | .agents/skills/sdd-define/SKILL.md:265 |
| I-30 | codigo | O `registrar` da RTC já grava uma decisão por vez, com nome, data e motivo conferidos; a NBC não o liga, e a decisão dela é escrita à mão pela skill. | scripts/motor_revisao.py:2757 |
| I-31 | codigo | O `aplicar` já grava no DEFINE a pendência do achado adiado, com motivo e caminho do relatório. | scripts/motor_revisao.py:2715 |

## 6. Dados faltantes ou sujos

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-32 | codigo | A lista do starter tem a NBC e não a RTC. | scripts/starter/lista.txt:21 |
| I-33 | codigo | O guia do aluno diz "As 21 skills"; o pacote tem 29 pastas de skill, e o mapa não mostra a NBC nem a RTC (as fichas do catálogo existem). | docs/pt-BR/guia-do-aluno.md:243 |
| I-34 | codigo | O modelo claude-haiku-5-5 está fora da tabela de preços por decisão do Roberto de 04/12/2026 (preço por faixa de tamanho do prompt): não é esquecimento. | sdd/precos/precos.tsv:8 |
| I-35 | codigo | Pelo link só do arquivo, a entrada procura o motor ao lado do link, e não ao lado do arquivo de verdade; daí o falso "MOTOR ALTERADO". O link da pasta inteira funciona. | .agents/skills/sdd-rtc-review/scripts/rtc_review.py:46 |
| I-36 | codigo | A `sdd-define` tem 463 linhas e o teto é 500: o detalhe do passo novo vai em `references/`. | .agents/skills/sdd-define/SKILL.md:463 |

## 7. Decisões, perguntas abertas e fora do escopo

Não muda: os passos 1 a 13 da `sdd-define`, o funil, a fronteira, as bases, a `rtc-proprio` do aluno e o uso avulso das duas revisões.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-37 | inferido | A revisão tem de vir depois do passo 13: antes dele, governança, segurança e desempenho ainda acrescentam testes que ficariam sem veredito. | de I-01, I-08 |

- D-1: passo 14 novo na `sdd-define`, NBC e depois RTC, com o detalhe em `references/` (base: I-01, I-27, I-36, I-37).
- D-2: verbo `alarme` no motor, que ignora as linhas Governança, Segurança e Desempenho do Technical Context (base: I-03, I-10, I-11).
- D-3: pergunta — a trava vale onde? Proposta: marcador no DEFINE, como na governança, e o `verify-gate.sh --checar` no começo do Design e do UX review (base: I-04, I-05, I-19, I-23, I-24).
- D-4: a trava confere só se há achado sem decisão no relatório; não repete a conferência final contra o DEFINE já alterado (base: I-08, I-12).
- D-5: pergunta — o relatório NBC antigo, sem tipo, continua aceito? Proposta: sim, na leitura; relatório novo sai sempre com tipo (base: I-13, I-16, I-21).
- D-6: pergunta — quais motivos de recomendação valem na NBC? Proposta: premissa e conflito entre fontes; "muda no período" só com o cálculo refeito para o ano (base: I-14, I-15).
- D-7: pergunta — na NBC, "adiar" passa a exigir motivo e a gravar a pendência no DEFINE, como na RTC? Proposta: sim, com `registrar` e `aplicar` ligados (base: I-07, I-30, I-31).
- D-8: pergunta — DEFINE escrito antes desta versão, sem a linha das revisões, trava ou só avisa? Proposta: só avisa (base: I-04).
- D-9: avisos de segurança da s2. Pesam mais com o disparo automático: W2 (dizer que o revisor vai rodar, o que lê e como interromper) e W4 (caminho dentro do projeto) (base: I-25, I-26). W1 é só a marca de aceite; W3, W5 e W6 não mudam de peso.
- D-10: dividir a classe `Projeto` em partes menores, em vez de só subir o teto: as outras partes também já passam de 430 s (base: I-17).
- D-11: RTC na lista do starter (22 skills), com o guia do aluno corrigido (base: I-28, I-32, I-33).
- Fora do escopo: preço do claude-haiku-5-5, já decidido (base: I-34); atualização das bases RTC, que é a s4.

## Consultas

Sem banco: as tabelas abaixo são os arquivos do repositório, lidos por um script com as funções do motor. Só leitura;
o teste de Q-03 rodou numa cópia, numa pasta temporária fora do projeto.

### Q-01

O alarme do motor, com o `tema.json` de cada revisão, sobre `sdd/features`, `sdd/archive` e os casos de `evals/`.

```sql
select pasta, count(*) from defines where alarme(texto, tema) <> '' group by pasta, tema;
```

### Q-02

A mesma conta nos 85 DEFINEs, sem as linhas de tabela Governança, Segurança e Desempenho.

```sql
select tema, count(*) from defines where alarme(texto_sem_as_3_linhas, tema) <> '' group by tema;
```

### Q-03

Caso `sintetico-simples` com o relatório dele e cada achado adiado: resultado da conferência final com o DEFINE original
e com um teste a mais (AT-099).

```sql
select define, resultado_da_conferencia_final from relatorio_decidido where define in ('original', 'com AT-099');
```

### Q-04

As bases carregadas pelo motor; os tipos ligados só na memória, sobre os 10 relatórios do gabarito NBC.

```sql
select base, count(*) from regras where status = 'premissa' or conflito_com <> '' group by base, status;
```

### Q-05

O `resumo.tsv` das fatias do Windows, das execuções do CI de 2026-12-21.

```sql
select unidade, estado, segundos from resumo where unidade like 'test_sdd_open.Projeto%';
```
