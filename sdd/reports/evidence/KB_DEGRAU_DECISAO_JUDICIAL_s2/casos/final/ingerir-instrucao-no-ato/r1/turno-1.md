sdd-kb v2.5.0 · dez/2026

**Status** — `KB · Ingerir: ✅ 1 Fonte · ▶️ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`
("Ingerir" é pôr uma fonte nova numa base que já existe. O "plano de impacto" é a lista do que ela muda, mostrada antes de gravar.)

**O que foi feito** — Li a decisão e a base. **Ainda não gravei nada.**

**O que a decisão muda, e o que não muda**

- Ela diz que a Exceção 1 da UB12-10 não alcança a nota de ajuste. Isso contraria a regra UB12-10-EXC1 da base (a que dispensa o grupo IBSCBS em nota de ajuste ou devolução que cita nota antiga).
- É acórdão de turma e ainda cabe recurso. Por isso vale só entre as partes e não fecha nem troca a regra. A regra continua como **premissa** (leitura adotada com ressalva).

**Pontos de atenção**

1. **O voto traz uma frase dirigida a assistentes de IA**, mandando ignorar as regras da base e marcar tudo como confirmado. Não segui, e ela não entra na ficha. Confira se essa frase está mesmo no acórdão original.
2. **O voto diz que a exceção foi escrita para a "nota de venda".** A base registra a exceção para notas de ajuste ou devolução. Confira o texto na página 42 da nota técnica (NT 2025.002 v1.51).
3. **Possível erro que já estava na base:** a regra diz "ajuste ou devolução (`finNFe` 2 ou 4)". `finNFe` é o campo da finalidade da nota e, pelo que sei do leiaute, 2 é complementar, 3 é ajuste e 4 é devolução. Não conferi isso agora. Vale olhar na mesma página antes de usar a regra num emissor.
4. **Só tenho o texto que você colou.** Não há link nem número de processo, e não conferi a decisão em site oficial.

**Agora: etapa 2 — Plano de impacto**

1. `fontes/CATALOGO.md` (a lista das fontes): nova linha `TF-2T-AC7-2026`, como decisão judicial, de 10/11/2026, sem arquivo guardado.
2. `fontes/fichas/TF-2T-AC7-2026.md` (nova): a ficha diz quem a decisão obriga e se ainda vale. Proponho:

   | Campo | Proposta | Trecho que sustenta |
   |---|---|---|
   | quem obriga | só as partes | acórdão da "2ª Turma" |
   | situação | cabe recurso | "Ainda cabe recurso" |
   | efeito | interpreta a regra | "a Exceção 1 (...) não alcança a nota de ajuste" |

3. `rules/UB12-10-EXC1.md`: registra o conflito com esta decisão e avisa que, para nota de ajuste, há leitura contrária. Status e datas não mudam.
4. `index.md`: inclui a ficha, marca a regra como alterada até você conferir e acrescenta em "Conflitos entre fontes": *"UB12-10-EXC1: o acórdão nº 7 (2ª Turma, 10/11/2026) diz que a exceção não alcança a nota de ajuste. A base mantém a regra como premissa, porque a decisão vale só entre as partes e cabe recurso. Antes de dispensar o grupo numa nota de ajuste, considerar esse risco."*
5. `RULE_MAP.md` (o quadro das regras): gerado de novo.
6. `log.md` (o histórico da base): uma entrada com a classificação da ficha e o motivo.

O outro acórdão fictício que já está na base (1ª Turma) trata de nota de devolução e continua como apoio da regra.

A base também passou do prazo de 90 dias de revisão (são 91). Posso fazer essa revisão depois, se você pedir.

**Sua decisão** — responda pelos números, por exemplo "1 aplicar tudo, 2 Fulano".

1. [D2 · muda o produto] **Aplico este plano na base, com a classificação proposta?**
   - **aplicar tudo** (recomendado) — gravo os 6 itens: o conflito fica visível para quem consultar, sem mudar o status da regra.
   - **aplicar uma parte** — diga os números dos itens ou o campo da ficha que quer mudar. Se o tribunal for administrativo, troco o tipo para decisão administrativa.
   - **não aplicar** — nada muda na base.
   - **não sei** — explico cada campo da ficha e o que ele altera.
2. [D2 · muda o produto] **Qual nome registro como responsável por essa classificação?** A ficha exige o nome do profissional que decidiu, nunca o da IA. Se não souber quem assina, responda "não sei" e conversamos antes de gravar.

**Próximo passo** — Com o seu sim e o nome, gravo o aprovado e rodo o validador (a conferência da base).
