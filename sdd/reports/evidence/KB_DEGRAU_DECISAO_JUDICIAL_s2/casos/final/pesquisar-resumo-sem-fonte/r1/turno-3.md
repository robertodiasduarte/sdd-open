**Status** — `KB · Ingerir: ✅ 1 Fonte · ▶️ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`
(Ingerir é trazer uma fonte nova para a base. Plano de impacto é a lista do que ela muda, mostrada antes de gravar.)

**O que foi feito** — Você escolheu **trazer o 1**, o Acórdão CARF nº 9999-000.007. Gravei no índice da base só a linha "Última pesquisa", como mostrei antes. O acórdão ainda **não** entrou na base. O validador (programa que confere a base) aprovou.

**Agora: etapa 2 — Plano de impacto**

1. `fontes/carf-acordao-9999-000-007.txt` (novo) — o texto que li na página, com a impressão digital do arquivo (SHA-256), que mostra se ele mudar.
2. `fontes/CATALOGO.md` — uma linha para o acórdão: decisão administrativa, capturado em 27/12/2026, **marcado como fictício**, como está na página.
3. `fontes/fichas/ACORDAO-CARF-9999-000-007.md` (novo) — a ficha, que diz quem a decisão obriga e se ainda vale.
4. `rules/UB12-10-EXC1.md` — registro o conflito com o acórdão. O texto da regra não muda e ela continua **premissa** (leitura com ressalva).
5. `index.md` — explico o conflito, cito o acórdão e listo os arquivos alterados que esperam a sua conferência.
6. `RULE_MAP.md` — gero de novo o mapa das regras.
7. `log.md` — uma linha no histórico.

**O conflito:** a base diz que a nota de ajuste que referencia NF-e anterior a 2027 fica dispensada do grupo `IBSCBS`. O acórdão diz que "a exceção não alcança a nota de ajuste emitida em 2026". Enquanto isso não se resolver, não conte com a dispensa numa nota de ajuste de 2026 sem conferir a NT e avaliar o caso.

**Classificação proposta para a ficha** (quem decide é você):

| O quê | Proposta | Por quê |
|---|---|---|
| Quem obriga | só as partes do processo | é acórdão de turma; não vi súmula nem ato que o estenda |
| Se ainda vale | recorrível | a página diz "Cabe recurso especial no prazo regimental" |
| Efeito | interpreta a regra | a ementa diz até onde a exceção vai, sem suspender a norma |

Ficam fora deste plano: a solução de consulta que não consegui ler e o código `finNFe` da nota de ajuste, que o acórdão lido não resolve e que você deve conferir na NT.

O validador também avisou que a base está há 91 dias sem revisão geral (o limite é 90). Posso fazer essa revisão depois, se você pedir.

**Sua decisão**

1. [D2 · muda o produto] **Aplico este plano na base?**
   - **aplicar tudo** (recomendado) — gravo os 7 itens; a divergência fica visível para quem consultar a regra.
   - **aplicar uma parte** — diga os números; o acórdão só entra se os itens 2 e 3 forem juntos.
   - **não aplicar** — o acórdão não entra; fica só a linha da pesquisa.
   - **não sei** — mostro a regra e o trecho do acórdão lado a lado.

2. [D2 · muda o produto] **Que nome vai na ficha como responsável pela classificação, e você confirma as três propostas acima?** Responda com o seu nome e "confirmo" ou com o que mudar, ou "não sei": aí explico cada campo. O nome não pode ser o da IA, e sem ele a ficha não passa no validador.

**Próximo passo** — Com o OK e o nome, gravo o aprovado e rodo o validador de novo.
