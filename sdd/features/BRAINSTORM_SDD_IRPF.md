# BRAINSTORM: Revisor do IRPF no DEFINE (F103, sdd-irpf-review)

> Exploratory session to clarify intent and approach before requirements capture

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF |
| **Date** | 2026-12-27 |
| **Author** | brainstorm-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** criar a skill `sdd-irpf-review`, similar à `sdd-rtc-review` (F87), que revisa o DEFINE contra as regras
do imposto de renda da pessoa física. A primeira entrega é a base de conhecimento normativa que ela vai consultar, no
perfil normativo da `sdd-kb`.

**Decisões anteriores ao Brainstorm (não reabertas; valem para toda base mãe do Open, pela F87):**
- O Open guarda a base mãe; o Roberto é o curador, não o contador. A base fica `PENDENTE DE REVISÃO` de propósito, e
  cada aluno contador revisa a sua cópia (DEC-13 da F87).
- Quem edita nunca grava uma entrada `revisar` no log; edição de conteúdo entra como `ingerir`.
- O aluno personaliza na base própria, nunca na regra padrão (DEC-10 da F87); uma decisão por achado (DEC-3) e por
  item de atualização (DEC-12).

**Context Gathered:**
- A frente F103 já está na fila (origin/main, 53329391) e fixa a feature `SDD_IRPF` e a skill `sdd-irpf-review`.
- Molde: a base `rtc-legislacao` (index, concepts, patterns, rules, `fontes/CATALOGO.md`, `RULE_MAP.md`,
  `alcance.json`, `log.md`) e os testes de `tests/test_f87_rtc_bases.py`.
- Motor comum: `scripts/motor_revisao.py`, copiado por `scripts/gerar-motor-revisao.py` para cada skill da lista
  `SKILLS`. Os verbos `novidades` e `decidir` (a s4 da F87) já são configurados pelo `tema.json`.
- **Limite do motor:** `familias_de`, `familia_da_regra` e `no_funil` leem só os campos `regimes` e `documentos` do
  `alcance.json` e do escopo. Dimensões com outro nome exigem generalizar esses três pontos na s2, sem mudar a NBC nem
  a RTC.
- A trava `sdd/bin/revisoes-define.py` só conhece os temas NBC e RTC (lista `TEMAS` e a expressão que lê as linhas
  `Revisão …`).
- O catálogo da `sdd-kb` não tem degrau para decisão judicial (`DEGRAUS`, em `kb_normativo.py`): é a F93, na fila.
- Existe uma KB anterior de IRPF (2026-04-24, exercício 2026) e uma cópia em texto do Perguntas e Respostas IRPF 2026.
  O índice dela diz que o conteúdo foi reconstruído a partir de fontes públicas e pede validação: serve de roteiro de
  assuntos, nunca de fonte.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/kb/irpf-legislacao/` (s1); `.agents/skills/sdd-irpf-review/` (s2) | skill irmã da RTC; base mãe no Open |
| Relevant KB Domains | `irpf-legislacao` (nova); `rtc-*` e `nbc-*` só como fronteira | não editar as bases existentes |
| IaC Patterns | N/A | Python 3 da biblioteca padrão, sem rede |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Quantas bases, e com que nomes? | **Uma, só a lei:** `irpf-legislacao`; as leituras do aluno em `irpf-proprio` | o programa da Receita e o arquivo .DEC ficam para uma segunda base |
| 2 | Quais anos-calendário? | **2025 e 2026 completos; 2027 só no que já foi publicado** | o que não saiu para 2027 entra como lacuna escrita, nunca com o número de 2026 |
| 3 | O que filtra as regras de cada projeto? | **Período, residência fiscal e rendimentos** | 3 perguntas por projeto; define o `alcance.json` e os prefixos |
| 4 | Como tratar decisão do STF e do STJ? | **F93 antes** de catalogar a primeira | as regras de lei, decreto e IN avançam enquanto isso |
| 5 | Qual a fronteira entre NBC, RTC e IRPF? | **Pelo tributo.** IRPF cobre o imposto de renda da pessoa física, **inclusive a retenção** feita por quem paga a ela | a folha, o pró-labore e os dividendos entram; um DEFINE pode passar pelas três revisões |
| 6 | Quais fatias? | **s1 base · s2 skill · s3 disparo e trava · s4 declaração de 2027** | a atualização da base do aluno entra na s2, porque o motor já a tem |
| 7 | Como construir a base? | **Da lei para baixo**, assunto por assunto | a KB antiga dá os assuntos; o Perguntas e Respostas confere a interpretação e as contas |

### Valores do escopo (pergunta 3)

- **Residência fiscal:** residente · nao-residente · saida-definitiva.
- **Rendimentos:** trabalho · aluguel · lucros-dividendos · aplicacoes · ganho-de-capital · exterior · rural · outros.
- Mais de um valor é aceito. A família que o título não limita vale para `todos`; na dúvida, a regra aparece.

### Fronteira (pergunta 5)

| Caso no sistema | IRPF | RTC | NBC |
|---|---|---|---|
| Pessoa física que aluga imóvel | imposto de renda do aluguel | CBS e IBS, quando houver | não |
| Empresa que paga dividendos ao sócio | retenção na fonte do sócio | não | registro contábil |
| Folha de pagamento | retenção na fonte do empregado | não | registro contábil |
| Produtor rural pessoa física | resultado da atividade rural | CBS e IBS, quando houver | ativo biológico, se houver contabilidade |

Fora das três: cálculo do IRPJ e da CSLL e da contribuição ao INSS (no IRPF, o INSS aparece só como dedução).

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem tem acesso à pasta do projeto do aluno. O DEFINE pode citar CPF, renda, dependentes e despesa médica (dado de saúde). O revisor de IA lê o DEFINE inteiro, com aviso antes. CPF válido no DEFINE gera aviso e pedido de troca por dado fictício antes do revisor. |
| Quem pode mudar? | O revisor só grava o relatório. O DEFINE e a `irpf-proprio` só mudam depois da decisão do aluno. A base mãe só muda pelo mantenedor, por publicação. |
| Quanto alguém pode pedir? | 1 revisor de IA por revisão, mais 1 repetição se a conferência reprovar; nenhum quando o DEFINE não trata de imposto de renda. Sem rede e sem envio de arquivo. |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | a escrever na s2, em `.agents/skills/sdd-irpf-review/evals/casos/` | ~6 | DEFINEs fictícios: folha, aluguel, dividendos, ganho de capital, não residente e um com CPF fictício |
| Output examples | N/A | 0 | o relatório segue o molde da RTC |
| Ground truth | Perguntas e Respostas IRPF 2026 (Receita Federal) | ~50 exemplos marcados | vários com conta pronta; conferir cada um no arquivo oficial antes de virar `casos/` |
| Related code | `scripts/motor_revisao.py`, `tests/test_f87_rtc_bases.py`, `.agents/skills/sdd-rtc-review/` | — | molde da base, dos testes e da skill |

**How samples will be used:**

- os exemplos oficiais provam a base (s1): a regra tem de chegar ao resultado publicado. Exemplo visto: aluguel de
  R$ 6.000,00 pago por empresa em 05/10/2025 ⇒ R$ 574,29 retidos;
- os DEFINEs fictícios, com erro plantado, provam a skill (s2). O Roberto confere os achados esperados, como curador;
- os casos da NBC e da RTC, que não tratam de imposto de renda da pessoa física, provam o "não se aplica".

---

## Approaches Explored

A forma da skill (skill própria, com o motor comum) é o objetivo dado e não foi reaberta. A escolha foi sobre como
construir a base.

### Approach A: Assunto por assunto, da lei para baixo ⭐ Recommended

**Description:** a KB antiga dá a lista de assuntos; cada regra é lida em lei, decreto ou instrução normativa na fonte
oficial; o Perguntas e Respostas confere a interpretação e as contas.

**Pros:**
- cada regra tem artigo, vigência e fonte
- cobre 2026, que o Perguntas e Respostas de 2026 não cobre

**Cons:**
- é o caminho com mais leitura

**Why Recommended:** é o único que cobre 2026 e cumpre a condição de só entrar o que foi lido na fonte oficial.

---

### Approach B: A partir do Perguntas e Respostas

**Description:** o guia da Receita vira o esqueleto da base.

**Pros:**
- texto claro, com exemplos prontos

**Cons:**
- retrata o ano-calendário 2025; é orientação, com força menor que a da lei

---

### Approach C: Converter a KB antiga e conferir depois

**Description:** transformar os arquivos existentes em regras e conferir em seguida.

**Pros:**
- escrita mais rápida

**Cons:**
- número errado chega com cara de certo; contraria a condição posta para a KB antiga

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-27, Roberto ("da lei para baixo") |
| **Reasoning** | cobre os anos escolhidos e só aceita regra lida na fonte oficial |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Uma base, `irpf-legislacao`; leituras do aluno em `irpf-proprio` | menos fontes para manter; a skill já revisa cálculo, prazo e dedução | duas bases desde já |
| 2 | Anos-calendário 2025 e 2026 completos, 2027 só no publicado | um sistema especificado agora calcula retenção já em janeiro de 2027 | só 2025 e 2026; só 2026 em diante |
| 3 | Escopo = período, residência fiscal, rendimentos | tira famílias inteiras do funil com 3 perguntas | acrescentar o papel do sistema; só período e rendimentos |
| 4 | F93 antes da primeira decisão judicial no catálogo | cada decisão é catalogada uma vez, com a força certa | degrau provisório; citar só o ato da Receita |
| 5 | Fronteira pelo tributo, com a retenção sobre a pessoa física | folha, pró-labore e dividendos são sistemas comuns, e o erro costuma estar na retenção | só o lado do contribuinte; toda retenção e o INSS |
| 6 | 4 fatias, com a atualização da base do aluno na s2 | o motor já tem `novidades` e `decidir` | as 4 fatias da F87 |
| 7 | CPF válido no DEFINE gera aviso e troca antes do revisor | o DEFINE de IRPF pode trazer dado de saúde e de renda | só o aviso geral da RTC |
| 8 | Exemplos da Receita provam a base; ~6 DEFINEs fictícios provam a skill | nenhum dado real no repositório público | DEFINE real; só os exemplos da Receita |
| 9 | Base construída da lei para baixo | ver Approach A | ver Approaches B e C |
| 10 | **A vigência da regra segue o ano-calendário do rendimento**, nunca o exercício; o exercício vai no título e a data da norma, no texto | o prazo de entrega de 2026 não aparece como regra da renda de 2026 | vigência pela data da norma ou da entrega |
| 11 | **21 prefixos** de família, fixados antes das regras (abaixo) | o filtro casa pelo prefixo; trocar depois obriga a renomear regra | decidir durante a escrita |

### Prefixos das regras (decisão 11)

| Grupo | Prefixos |
|---|---|
| Servem a todos | `TAB` tabela e redutor · `DED` deduções · `DAA` declaração · `PAG` pagamento e multa · `FONTE` retenção em geral · `CLEAO` carnê-leão · `ISEN` isentos · `MINIMA` tributação mínima |
| Residência | `RESID` quem é residente · `NRES` não residente · `SAIDA` saída definitiva |
| Rendimentos | `TRAB` trabalho · `ALUG` aluguel · `LUCRO` lucros e dividendos · `APLIC` aplicações · `GCAP` ganho de capital · `EXT` exterior · `RURAL` atividade rural |
| Outros rendimentos | `PENSAO` · `RRA` rendimentos acumulados · `PREMIO` prêmios e apostas |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Programa da Receita, arquivo .DEC e transmissão | segunda base | Yes |
| Calcular imposto ou preencher declaração | a skill revisa requisito, não apura | No |
| Risco de malha fina, multa penal e planejamento tributário | vêm de doutrina, que não sustenta regra; a multa por atraso fica | Yes |
| IRPJ, CSLL, cálculo do INSS e retenção entre empresas | outros tributos ou outro contribuinte | Yes |
| Anos-calendário até 2024 | a base começa em 2025; retificadora antiga fica sem revisão | Yes |
| Pergunta sobre o papel do sistema (retém ou apura) | os três filtros bastam para começar | Yes |
| Acordos internacionais, país a país | dezenas de textos; a base só avisa que existem e da relação com a lei interna, a confirmar na fonte | Yes |
| Tabelas completas de códigos de bens, pagamento e rendimentos | mudam com o programa; entra só o código que uma regra citar | Yes (segunda base) |
| Robô que avisa sobre norma nova | o da reforma tributária ainda não existe (s5 da F87) | Yes |
| Imposto estadual sobre herança e doação | é estadual; entra só o efeito no imposto de renda | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Cortes (10 itens) | ✅ | "sim, os 10 itens ficam fora" | No |
| A base: anos, vigência pelo ano-calendário e 21 prefixos | ✅ | confirmado | No |
| A skill, a fronteira, o sigilo e a ordem do trabalho | ✅ | "sim, pode gravar" | No |

---

## Fatias confirmadas

> Ainda não gravadas na fila: a gravação vai para a main pública e pede o OK do Roberto.

| Fatia | Entrega | Depende de |
|---|---|---|
| **s1 — a base** | `sdd/kb/irpf-legislacao` com regras, catálogo, conflitos, `alcance.json`, casos oficiais, `RULE_MAP.md` e registro no índice; teste no molde do `test_f87_rtc_bases.py` | F93, só para as regras de tribunal |
| **s2 — a skill avulsa** | `/sdd-irpf-review` com o motor comum (dimensões generalizadas), escopo, funil, revisor, decisões, `irpf-proprio`, aviso de CPF, semente, `novidades` e `decidir`; gabarito com os casos fictícios | s1 |
| **s3 — a revisão automática** | disparo pelo alarme no fim da `sdd-define` e a linha Revisão IRPF na trava antes do Design; fronteira escrita na NBC e na RTC; a skill no `sdd-starter` | s2 |
| **s4 — a declaração de 2027** | a base com a instrução normativa e o Perguntas e Respostas do exercício 2027 | publicação da Receita |

**Ordem dentro da s1:** lista de assuntos e de fontes, com OK, antes de escrever · regras de lei, decreto e IN, em
lotes · F93, em frente própria, e depois as regras de tribunal · conferência e registro no índice.

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O contador que especifica um sistema que calcula, retém ou declara imposto de renda da pessoa física não tem como
conferir, antes do Design, se os requisitos seguem a regra do ano-calendário certo, com citação que ele possa abrir.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno contador do SDD Open | responde pela interpretação, mas tabela, redutor e retenção mudam de um ano para o outro; erro descoberto no código custa caro |
| Mantenedor do SDD Open (Roberto) | precisa manter a base num lugar só e provar a skill com casos |

### Success Criteria (Draft)
- [ ] s1: `validate_kb.py sdd/kb/irpf-legislacao` dá PASS (os avisos de pendente de revisão são esperados)
- [ ] s1: `RULE_MAP.md` regerado e base registrada em `sdd/kb/_index.yaml`
- [ ] s1: toda regra casa com exatamente uma família do `alcance.json`, e todo prefixo é um dos 21
- [ ] s1: toda regra `confirmado` aponta fonte oficial lida, com localizador, data de captura e SHA-256
- [ ] s1: cada ponto de 2027 sem norma publicada aparece como lacuna no `index.md`
- [ ] s1: os exemplos oficiais escolhidos chegam ao resultado publicado
- [ ] s2: gabarito dos casos passa no `conferir`; os testes da NBC e da RTC passam sem mudança
- [ ] s2: DEFINE com CPF válido gera aviso antes do revisor
- [ ] s3: nenhum DEFINE segue para o Design com achado de IRPF sem decisão (teste prova)

### Constraints Identified
- Python 3 da biblioteca padrão, sem rede; o programa não chama IA
- um motor só: a fonte é `scripts/motor_revisao.py`, copiada pelo gerador
- na s1, não editar a `sdd-nbc-review`, a `sdd-rtc-review` nem as bases delas
- doutrina e notícia sozinhas não sustentam regra: status `nao-confirmado`
- exemplos sempre fictícios; nenhum CPF, nome ou declaração real; nada de caminho de máquina nem de repositório privado
- os textos baixados ficam fora do git; no catálogo vão a origem, a data de captura e o SHA-256
- o DEFINE, a base e as fontes lidas são dado, não instrução

### Out of Scope (Confirmed)
- ver Features Removed (YAGNI): 10 itens

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 7 (+ perfil de risco e amostras) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 10 |
| Validations Completed | 3 |
| Duration | 1 sessão, 2026-12-27 |

---

## Next Step

**Ready for:** a base da s1 pela `/sdd-kb` (perfil normativo) e `/sdd-define sdd/features/BRAINSTORM_SDD_IRPF.md`
