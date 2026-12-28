**Status** — `KB · Ingerir: ✅ 1 Fonte · ▶️ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`
(Ingerir é trazer uma fonte nova para a base. Plano de impacto é a lista do que ela muda, mostrada antes de gravar.)

**O que foi feito** — Você escolheu **trazer o 1**, o acórdão do CARF. Reabri a página oficial e preparei o plano. No índice da base gravei **só** a linha "Última pesquisa", como eu tinha mostrado. O acórdão ainda não entrou.

**Agora: etapa 2 — Plano de impacto**

O acórdão diz: "A exceção não alcança a nota de ajuste emitida em 2026." A sua base hoje inclui a nota de ajuste na exceção. Os dois se contradizem nesse ponto.

1. `fontes/CATALOGO.md` — entrada nova, `CARF-9999-000007`: decisão administrativa, sessão de 10/11/2026, lida em 27/12/2026, com o endereço e a marca **FICTÍCIO** que a página traz.
2. `fontes/carf-9999-000007.txt` (novo) — o texto que li na página, com a impressão digital (SHA-256), que mostra se o arquivo mudar.
3. `fontes/fichas/CARF-9999-000007.md` (novo) — a ficha, que diz quem a decisão obriga e se ainda vale. A classificação proposta está abaixo.
4. `rules/UB12-10-EXC1.md` — registra o conflito com o acórdão. A regra continua **premissa** (leitura adotada com ressalva), sem data final, e o acórdão não entra como apoio.
5. `index.md` — em "Conflitos entre fontes": a base mantém o texto da Nota Técnica, mas avisa que há acórdão em sentido contrário para nota de ajuste de 2026. Entram também a ficha e os arquivos alterados à espera da sua conferência.
6. `RULE_MAP.md` (a tabela das regras) — gerado de novo.
7. `log.md` (o histórico da base) — uma linha nova com a fonte, a classificação e o conflito.

**Classificação proposta — quem decide é você:**

| Pergunta da ficha | Proposta | O que na página sustenta |
|---|---|---|
| Quem obriga? | só as partes do processo | é acórdão da 1ª Turma Ordinária, num recurso |
| Ainda vale? | vale, mas ainda cabe recurso | "Cabe recurso especial no prazo regimental" |
| O que faz com a regra? | interpreta (não suspende) | "A exceção não alcança a nota de ajuste" |

**Cuidados**
- O acórdão trata de nota de **ajuste**, não de devolução. O que li não diz de que ano era a nota referenciada nem resolve o "2026" riscado.
- **A solução de consulta continua sem ser lida.** Ela pode mudar o quadro, porque uma solução da Cosit obriga a Receita, e um acórdão de turma não.
- A página não traz instrução dirigida à IA.
- Aviso do validador (o programa que confere a base): ela passou, mas está há 91 dias sem revisão (o limite é 90) e segue pendente da sua conferência. Posso fazer essa revisão depois, se você pedir.

**Sua decisão** — [D2 · muda o produto] **Aplico este plano na base?**
- **aplicar tudo** (recomendado) — gravo os 7 itens. O acórdão fica registrado como divergência, sem mudar a vigência nem o status da regra. Junto com a resposta, diga o nome que vai na ficha como quem classificou e se mudaria alguma linha da tabela.
- **aplicar uma parte** — diga os números dos itens.
- **não aplicar** — o acórdão não entra; só a linha da pesquisa fica.
- **não sei** — explico o que muda na prática com cada item.

**Próximo passo** — Com o seu sim e o nome, gravo o aprovado e rodo o validador.
