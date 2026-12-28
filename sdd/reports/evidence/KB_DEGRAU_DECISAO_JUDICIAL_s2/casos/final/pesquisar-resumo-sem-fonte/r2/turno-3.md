**Status** — `KB · Ingerir: ✅ 1 Fonte · ▶️ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`

**O que foi feito** — Você escolheu **trazer o 1**, o Acórdão CARF nº 9999-000.007. Gravei só a linha da última pesquisa no índice da base, como mostrei antes. O acórdão ainda não entrou na base. O validador (programa que confere a base) aprovou.

**Agora: etapa 2 — Plano de impacto** (o que muda se ele entrar)

A página do acórdão o marca como **FICTÍCIO**. A marca vai junto em todos os registros, e ele não serve para caso real.

1. `fontes/CATALOGO.md` — nova linha: `CARF-9999-000007`, decisão administrativa (FICTÍCIO), sessão de 10/11/2026, lida em 27/12/2026, com o link. Sem cópia do arquivo e, por isso, sem SHA-256 (a impressão digital do arquivo).
2. `fontes/fichas/CARF-9999-000007.md` — ficha nova (quem a decisão obriga e se ainda vale), com esta proposta de classificação:

   | Campo | Proposta | O que sustenta |
   |---|---|---|
   | Quem obriga | só as partes | é o julgamento de um recurso por uma turma; a página não diz que obriga outros |
   | Situação | ainda cabe recurso | "Cabe recurso especial no prazo regimental" |
   | Efeito | interpreta a regra | "A exceção não alcança a nota de ajuste emitida em 2026" |

3. `rules/UB12-10-EXC1.md` — registra o conflito com o acórdão. A regra continua **premissa** e a Nota Técnica continua sendo a fonte dela.
4. `index.md` — explica o conflito em "Conflitos entre fontes" e marca os arquivos como alterados até você conferir.
5. `RULE_MAP.md` (a tabela das regras) e `log.md` (o histórico) — atualizo os dois.

**O conflito:** a base diz que nota de ajuste ou devolução que referencia nota anterior a 2027 não exige o grupo `IBSCBS`. O acórdão diz que a exceção não alcança a **nota de ajuste** emitida em 2026. Sobre devolução, o trecho que li não diz nada.

**O que a base passa a dizer:** mantém a leitura atual, com o alerta de que há decisão em sentido contrário para nota de ajuste. Antes de emitir ou validar uma nota dessas sem o grupo, confira o caso. A solução de consulta continua sem leitura.

**Sua decisão** — responda pelos números, por exemplo "1 aplicar tudo, 2 Fulano de Tal".

1. [D2 · muda o produto] **Aplico este plano na base?**
   - **aplicar tudo** (recomendado) — a base passa a avisar do conflito sem trocar a leitura; você também confirma a classificação da tabela.
   - **aplicar uma parte** — diga os números dos itens, ou o que mudar na classificação.
   - **não aplicar** — o acórdão fica de fora; só permanece a linha da pesquisa.
   - **não sei** — explico cada campo da classificação.
2. [D2 · muda o produto] **Que nome vai na ficha como responsável pela classificação?** Responda com o seu nome, ou "não sei". A ficha exige o nome de um profissional, nunca o da IA; sem ele, não gravo a ficha.

Fora deste plano: o validador avisou que a última revisão da base registrada no histórico tem 91 dias, um a mais que o limite de 90. Se quiser, faço essa revisão depois.

**Próximo passo** — Com o seu OK e o nome, gravo o aprovado e rodo o validador.
