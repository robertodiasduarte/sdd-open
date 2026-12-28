sdd-kb v2.4.0 · dez/2026

**Status** — `KB · Ingerir: ✅ 1 Fonte · ▶️ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`
("Ingerir" é levar fonte nova para a base; "plano de impacto" é a lista do que mudaria, mostrada antes de gravar.)

## Resposta curta

Achei **1 decisão do CARF**, contrária à aplicação da exceção na nota de ajuste. A **solução de consulta** que apareceu diria o contrário, mas **não consegui ler o texto dela**, então não a trato como confirmada.

As duas fontes se apresentam como **fictícias** (os endereços são os dos órgãos, mas o conteúdo está marcado assim). Servem para este exemplo, não para orientar uma nota real.

## O que foi feito

**1. Acórdão do CARF nº 9999-000.007** — li a página, que traz a ementa, o resultado e um resumo do voto
- 1ª Turma Ordinária, sessão de 10/11/2026.
- Ementa: "A exceção não alcança a nota de ajuste emitida em 2026." É a Exceção 1 da regra UB12-10 (a que dispensa o grupo IBSCBS em certas notas).
- Recurso voluntário negado por maioria. **Cabe recurso especial**.
- Por ser acórdão de turma, a minha leitura é que vale **só para as partes do processo**.
- Endereço: https://www.gov.br/carf/pt-br/acordaos/9999-000-007

**2. Solução de Consulta Cosit nº 9.999/2026** (Cosit é o setor da Receita que responde consultas) — **texto não lido**
- A página oficial abriu sem o conteúdo ("O conteúdo deste ato não pôde ser exibido"), mesmo montada como num navegador.
- O resumo do buscador e um blog dizem que a exceção **alcança** a nota de ajuste. Isso não é o texto do ato: não sei o alcance, as condições nem se ainda vale.
- Endereço para você abrir: https://normas.receita.fazenda.gov.br/sijut2consulta/link.action?idAto=9999

**Até onde procurei:** buscas comuns na internet e a página de acórdãos do CARF, que mostrou 1 resultado de 2026 para o assunto. Nas buscas por consulta estadual, Comitê Gestor do IBS e DRJ (primeira instância administrativa) só voltaram os mesmos itens; não entrei nos sites de cada um. Não procurei decisões judiciais desta vez. A falta registrada em 20/11 (o site scon.stj.jus.br, do STJ, não abriu) **continua em aberto**.

## O que isso muda na base

Hoje a base trata a exceção (regra UB12-10-EXC1) como **premissa**, ou seja, leitura adotada com ressalva. Ela inclui as notas de ajuste que referenciam nota anterior a 2027. O acórdão vai contra essa parte. A ementa fala em nota de ajuste "emitida em 2026" e não diz nada sobre a data da nota referenciada.

Minha sugestão de cautela: até ler a solução de consulta, **não conte com a exceção numa nota de ajuste** sem conferir. Se ela for da Cosit, estiver vigente e disser o que o blog diz, ela obriga a Receita e pesa mais para o seu caso que um acórdão que só vale entre as partes.

## Agora: etapa 2 — Plano de impacto

Nada foi gravado na base. O plano cobre só o acórdão:

1. `fontes/CATALOGO.md`: entrada do acórdão, com data de captura e sem cópia do arquivo.
2. `fontes/fichas/CARF-9999-000007.md` (nova): a ficha, que diz quem a decisão obriga e se ainda vale. Proposta: **vale só para as partes**, **ainda cabe recurso**, e o efeito é **afasta** (deixa de aplicar a exceção na nota de ajuste).
3. `rules/UB12-10-EXC1.md`: registra o conflito com o acórdão. A regra continua premissa e não é encerrada.
4. `index.md`: explica o conflito, lista a ficha, marca o que mudou para você conferir e atualiza a linha "Última pesquisa", mantendo a falta do STJ e anotando que a solução de consulta não foi lida.
5. `RULE_MAP.md` (o quadro das regras): gerado de novo.
6. `log.md` (o histórico): uma entrada com a classificação e o motivo.

A solução de consulta fica fora do catálogo e das regras até alguém ler o texto.

**Sua decisão** — [D2 · muda o produto] **Aplico este plano na base?** A ficha precisa do nome de quem decidiu a classificação, que não pode ser a IA.
- **aplicar tudo** (recomendado) — responda "aplicar tudo" e o seu nome: gravo os 6 itens, e o conflito fica visível para quem consultar a regra.
- **aplicar uma parte** — diga os números e o seu nome; se uma parte depender de outra, eu aviso antes de gravar.
- **esperar a solução de consulta** — nada é gravado; você abre o endereço acima, me manda o texto ou o PDF, e eu monto um plano com os dois atos.
- **não** — nada muda na base.
- **não sei** — explico a diferença de peso entre o acórdão e a solução de consulta.

A base também está há 91 dias sem revisão (o limite é 90) e segue marcada como pendente de revisão. Se quiser, faço essa revisão depois.

**Próximo passo** — Com a sua decisão, gravo o que for aprovado e rodo o validador (a conferência da base).
