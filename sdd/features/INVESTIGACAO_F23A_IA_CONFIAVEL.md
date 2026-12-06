# INVESTIGAÇÃO: F23A_IA_CONFIAVEL

Conferido em: 2026-12-06 · Commit: e33e5a0 · Vale até: o início do Build (código: até um arquivo citado mudar; dados: 7 dias)
Pergunta de partida: "Retomar a F23 pelo Grupo A: o que já existe hoje de cada A1–A4, o que mudou nas superfícies e o que sobra de fato para fazer."

## O que descobrimos

Nada do Grupo A nasceu depois de 15/11: o inventário só aceita `one-shot` e `loop` (I-01, I-02), a regra `<tools>` do
prompt-builder continua com duas linhas (I-03), a conferência humana ainda é proibida em execução autônoma (I-04) e o
gate `eval` só diz "limiar no comando" (I-06). O mais parecido é a S20 da `sdd-seguranca` e o `NEEDS_APPROVAL` do
loop-builder, que cobrem o agente e o laço, não cada ferramenta (I-13, I-14). O starter lê o inventário por outro molde
(modo web, I-09): sem mexer nele, o aluno do starter fica de fora. As 4 lições continuam no escopo.

<!-- Cada afirmação é uma linha de tabela: | I-nn | classe | afirmação | evidência | -->

## 1. Como funciona hoje

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | O inventário de prompts do DESIGN tem o roteador com dois Tipos, `one-shot` e `loop`; não há linha para ferramenta | sdd/templates/fragments/LLM_PROMPTS_DESIGN.md:15 |
| I-02 | codigo | O `design-lint.py` reprova Tipo diferente de `one-shot` ou `loop` e exige Autônomo?, Verification interna e Eval mínimo pré-ship em cada bloco | sdd/bin/design-lint.py:144 |
| I-03 | codigo | A seção `<tools>` do prompt-builder diz só "descrever apenas o que afeta a execução" e mandar mencionar de forma breve o que a API resolve | .agents/skills/sdd-prompt-builder/references/prompt-building-rules.md:112 |
| I-04 | codigo | `<missing_context_rules>` manda, em execução autônoma, não fazer perguntas ao usuário; não há saída prevista "preciso que o responsável confira" | .agents/skills/sdd-prompt-builder/references/prompt-building-rules.md:73 |
| I-05 | codigo | O contrato por prompt tem "Autônomo?" e "Eval mínimo pré-ship" com o molde "comando e amostras; 5 de 5 no contrato", sem gabarito por caso nem meta de erro grave | sdd/templates/fragments/LLM_PROMPTS_DESIGN.md:49 |
| I-06 | codigo | O gate `eval` da `sdd-define` diz só "limiar embutido no comando" | .agents/skills/sdd-define/SKILL.md:220 |
| I-07 | codigo | O `VERIFY_GATE.md` descreve `eval` com `threshold` informativo e um runner de exemplo; não há protocolo de custo × acerto | sdd/templates/fragments/VERIFY_GATE.md:52 |

## 2. Quantos casos reais

N.A. — sem dado guardado: a mudança é no método (moldes, lint, skills), não num sistema com banco. O caso que originou
a F23 é de um repositório de terceiros e não tem dado bruto limpo disponível (I-17).

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-08 | codigo | O `tests/test_design_lint.py` tem 35 testes; nenhum com linha de ferramenta | tests/test_design_lint.py:1 |

## 3. Todas as variantes

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-09 | codigo | O modo web da `sdd-design` (a que o starter gera) usa outro inventário, `LP-001 · Path · Type · Consumer · Output Shape`, com Type `one-shot / loop` | .agents/skills/sdd-design/web/references/llm-prompts.md:42 |
| I-10 | codigo | O modo web da `sdd-build` lê o Type do inventário e só sabe tratar `one-shot` e `loop` | .agents/skills/sdd-build/web/references/llm-prompt-gate.md:1 |
| I-11 | codigo | O `DESIGN_TEMPLATE.md` repete a lista de colunas e campos do inventário num comentário | sdd/templates/DESIGN_TEMPLATE.md:170 |
| I-12 | codigo | O starter gera 20 skills; entre elas `sdd-prompt-builder`, `sdd-loop-builder`, `sdd-seguranca`, `sdd-define`, `sdd-design` e `sdd-build` (estas três pelo modo web) | scripts/starter/lista.txt:1 |

## 4. Todos os caminhos

Varredura: Tipo=loop, LLM_PROMPTS_DESIGN, Eval mínimo pré-ship, Autônomo?, Provedor/Modelo, one-shot, NEEDS_APPROVAL, missing_context_rules

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-18 | codigo | Lê o inventário: a `sdd-design` (passo que preenche 1 linha por prompt) | .agents/skills/sdd-design/SKILL.md:176 |
| I-19 | codigo | Lê o inventário: a `sdd-build` (roteador por Tipo, triagem `one-shot` × `loop`) | .agents/skills/sdd-build/SKILL.md:167 |
| I-20 | codigo | Lê o contrato: a integração do prompt-builder com o SDD (campos do bloco e o roteador) | .agents/skills/sdd-prompt-builder/references/sdd-integration.md:27 |
| I-21 | codigo | Documentam o inventário: `docs/llm-in-code.md` e `docs/pt-BR/llm-in-code.md` (seção "O inventário no Design") | docs/pt-BR/llm-in-code.md:29 |
| I-22 | codigo | Conferem os textos: `tests/test_f13_textos.py` (frases do roteador e do contrato) e `tests/test_design_lint.py` | tests/test_f13_textos.py:1 |
| I-23 | inferido | Uma linha `Tipo=ferramenta` nova não altera nenhum DESIGN antigo: o lint só conferiria as linhas com esse Tipo; um DESIGN sem ferramenta segue igual (não é preciso decidir "aviso × recusa" para projeto antigo) | de I-02, I-08 |
| I-24 | inferido | Quem chega à ação errada sem passar pelo contrato: um prompt `one-shot` que chama ferramenta sem linha própria; a trava possível é o lint avisar quando um contrato cita ferramenta e o inventário não tem a linha dela | de I-01, I-02 |

## 5. O que já existe parecido

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-13 | codigo | A S20 "Agente com poder demais e sem teto" pede credencial mínima, teto e confirmação humana para apagar, pagar ou enviar, por agente; não pede contrato nem validação por argumento de ferramenta | .agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md:319 |
| I-14 | codigo | A `sdd-loop-builder` classifica cada ação (local reversível, local irreversível, externa) e exige `NEEDS_APPROVAL` em toda irreversível no perfil `high-risk`; vale só para `Tipo=loop` | .agents/skills/sdd-loop-builder/references/loop-spec-rules.md:62 |
| I-15 | codigo | O `papel-medir.sh` da B2 já aponta "o mais barato que bate a meta" por gabarito e repetições, mas só para papéis do próprio Open (curador, avaliador); serve de molde, não de script do aluno | sdd/bin/papel-medir.sh:1 |
| I-16 | codigo | O starter tem um exemplo só, `baixar-nfse`, sem prompt de modelo nem planilha de medição | scripts/starter/raiz/exemplos/baixar-nfse/README.md:1 |

## 6. Dados faltantes ou sujos

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-17 | documentado | Os dados brutos do caso (casos e execuções, com os dados do escritório limpos) não chegaram; pela ESCOPO-7, o exemplo usa 3 casos ilustrativos marcados como tal | sdd/handoffs/HANDOFF_F23_ECONOMIA_MENSURAVEL.md §Decisões tomadas |

## 7. Decisões, perguntas abertas e fora do escopo

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-25 | documentado | ESCOPO-1, 2, 6 e 7 já decididos pelo Roberto; lições 1, 2 e 5 fora | sdd/handoffs/HANDOFF_F23_ECONOMIA_MENSURAVEL.md §Decisões tomadas |

- D-1: Nenhum item de A1–A4 sai do escopo: nenhum está coberto hoje (base: I-01, I-03, I-04, I-06, I-13, I-14).
- D-2: Fatiamento mantido como recomendado: S1 = A1+A2 (linha `Tipo=ferramenta`, lint, `<tools>`, ponte com a
  segurança e o loop-builder); S2 = A3+A4 (saída `conferir`, gabarito por caso, protocolo e script, gate `eval`,
  planilha-molde). A S1 não depende da S2 (base: I-01, I-02, I-05).
- D-3: A S1 também leva o contrato de ferramenta ao modo web da `sdd-design` e da `sdd-build` (o que o starter gera),
  sem lint lá; a 10ª geração do starter fica para o Roberto decidir (D1 do prompt da sessão) (base: I-09, I-10, I-12).
- D-4: Projeto antigo não quebra: o lint só confere linhas `Tipo=ferramenta`; o aviso de "contrato cita ferramenta sem
  linha própria" é só aviso, sem mudar o exit (base: I-23, I-24).
- D-5: Script do A4 é novo e só conta (padrão do `eval-revisores.sh` e do `papel-medir.sh`), não chama modelo; fica
  para a S2 (base: I-15).
- Fora do escopo: pendências das fatias B (meta do avaliador, preço do codex, `test_checar`): nenhuma bloqueia o Grupo A.
