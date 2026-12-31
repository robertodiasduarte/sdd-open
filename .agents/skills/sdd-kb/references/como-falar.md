# Como falar com o aluno — sdd-kb

Quem monta uma base de conhecimento sabe muito do assunto e pouco de como a IA consulta. A seção "Como
falar com o aluno" do `SKILL.md` dá o formato; este arquivo dá as palavras e um exemplo inteiro. Pergunta e
parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.

## Glossário (explique na primeira vez em que o termo aparecer)

- base de conhecimento (KB) — "o que você sabe sobre um assunto, organizado de um jeito que a IA consegue
  consultar de verdade";
- domínio — "um assunto com fronteira clara: dá para dizer 'isto não é daqui' sem hesitar";
- conceito — "um arquivo para entender algo (o que é, quando se aplica)";
- receita — "um arquivo para fazer algo (passo a passo, com o resultado esperado)";
- índice — "a porta de entrada: a lista do que existe na base e onde está (`sdd/kb/_index.yaml`)";
- perfil normativo — "o modo para lei, norma e alíquota: cada regra ganha a data em que vale";
- vigência — "o período em que uma regra vale; sem isso o arquivo certo hoje fica errado no ano que vem";
- fonte — "de onde a informação veio; no perfil normativo, com a impressão digital do arquivo (SHA-256),
  que prova que a fonte não mudou";
- ato — "uma decisão ou resposta oficial que interpreta, suspende ou afasta uma norma: sentença, acórdão do CARF, solução
  de consulta";
- ficha do ato — "uma página curta que diz quem a decisão obriga e se ela ainda vale";
- vincular — "obrigar alguém a seguir: uma decisão pode obrigar a Receita inteira ou só as partes do processo";
- confirmado — "a regra obriga a administração tributária; não é um palpite do que a Justiça vai decidir";
- premissa — "a leitura que a base adota, com ressalva: ou a norma não diz com todas as letras, ou a decisão que a
  sustenta não obriga a administração, ou ainda pode mudar";
- apoio — "outra fonte que reforça a regra, sem ser a que a sustenta";
- validador — "um programa que confere a base: os arquivos obrigatórios, o tamanho de cada um e, no perfil
  normativo, a data e a fonte de cada regra";
- revisão do profissional — "a conferência que é sua: eu organizo e redijo, quem responde pelo conteúdo
  é você";
- log — "o histórico da base: cada mudança ganha uma linha no fim, com a data, e nada se apaga";
- plano de impacto — "a lista do que uma fonte nova muda na base, mostrada antes de gravar";
- pesquisa — "eu procuro atos nos sites oficiais e trago uma lista para você escolher; nada entra na base sozinho";
- recorte — "o que vou procurar e onde: assunto, tributo, período, tipos de ato e sites, combinado antes de buscar";
- candidato — "um ato que achei e li no site oficial; ele só entra na base se você escolher";
- lacuna — "o que ficou sem procurar ou sem abrir, anotado para ninguém achar que a busca cobriu tudo";
- arquivo órfão — "um arquivo que nenhum link alcança a partir do índice: a IA nunca chega nele".

Não fale em chunk, embedding, markdown ou frontmatter sem traduzir: "um pedaço do texto", "a forma como
a IA encontra o texto", "o formato de texto simples dos arquivos", "o cabeçalho do arquivo".

## Status desta skill, preenchido

`KB: ▶️ 1 Domínio · ⬜ 2 Entender × fazer · ⬜ 3 Escrever · ⬜ 4 Fonte e índice · ⬜ 5 Revisão do profissional`

### Status dos modos de manutenção

- `KB · Ingerir: ▶️ 1 Fonte · ⬜ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`
- `KB · Arquivar: ▶️ 1 Oferta · ⬜ 2 Escrever · ⬜ 3 Registro`
- `KB · Revisar: ▶️ 1 Ler a base · ⬜ 2 Achados · ⬜ 3 Suas decisões · ⬜ 4 Registro`
- `KB · Adotar: ▶️ 1 Plano · ⬜ 2 Gravar · ⬜ 3 Validador`
- `KB · Pesquisar: ▶️ 1 Recorte · ⬜ 2 Busca · ⬜ 3 Candidatos · ⬜ 4 Sua escolha`

## Exemplo de resposta completa, com decisão (etapa 1 — Domínio)

Situação: um contador quer "ensinar a IA sobre o fechamento mensal do escritório". É a primeira resposta
depois da linha de identificação.

**Status** — `KB: ▶️ 1 Domínio · ⬜ 2 Entender × fazer · ⬜ 3 Escrever · ⬜ 4 Fonte e índice · ⬜ 5 Revisão do profissional`
(no Status: "Domínio" é o assunto com fronteira clara; "Entender × fazer" separa o que é para entender do
que é para fazer; "Fonte e índice" registra de onde veio cada informação e a lista do que existe na base.)

**O que foi feito** — Você pediu uma base de conhecimento (o que você sabe sobre um assunto, organizado
para a IA consultar) sobre o fechamento mensal. Este projeto ainda não tem a pasta `sdd/kb/`; nada foi
criado.

**Agora: etapa 1 — Domínio** — Primeiro a gente delimita o assunto (o domínio): o que entra e, sobretudo,
o que fica de fora. "Fechamento mensal, sem apuração de tributos" é um recorte que se escreve. Antes de
escrever, preciso saber se este assunto tem regra que vale por período (alíquota, prazo, lei): se tiver,
cada regra ganha a data em que vale, porque uma regra certa hoje fica errada no ano que vem sem mudar uma
linha.

**Sua decisão** — [D2 · muda o produto] **Este domínio tem regra que vale por período, como lei, alíquota, prazo ou leiaute de documento fiscal?**
- **não** (recomendado) — perfil geral, com conceitos e receitas e sem datas de vigência: o fechamento que
  você descreveu é processo do escritório. Se aparecer lei ou alíquota no caminho, eu pergunto de novo.
- **sim** — perfil normativo: toda regra ganha vigência, toda fonte ganha a impressão digital do arquivo,
  e eu pergunto a data-base (a data em que você confere o conteúdo contra as fontes).
- **não sei** — me diga um exemplo do que você quer registrar e eu digo qual perfil é.

**Próximo passo** — Com o perfil decidido, separo o que é para entender do que é para fazer (etapa 2).

## Exemplo — o validador reprovou (etapa 4 — Fonte e índice)

A saída do validador vem em inglês e crua; o aluno recebe a tradução:

**O que foi feito** — Conferi a base com o validador: 2 problemas. O índice não lista o domínio
`fechamento-mensal`, e a receita de conferência tem 214 linhas, 14 acima do limite de 200.

**Agora: etapa 4 — Fonte e índice** — Vou registrar o domínio no índice e dividir a receita em duas (a
conferência do banco e a das notas), em vez de resumir: arquivo longo demais faz a IA ignorar partes sem
avisar. Depois rodo o validador de novo; você não precisa responder.

## O validador e a ficha do ato: o que cada mensagem quer dizer

Diga qual ato ou qual regra, o motivo em uma frase e o conserto. Nunca mostre a linha em inglês.

| A mensagem traz | Diga ao aluno |
|---|---|
| `record whom it binds and whether it still stands` | "Falta a ficha deste ato: quem ele obriga e se ainda vale." Reprova na decisão; na solução de consulta é só aviso |
| `is not in fontes/CATALOGO.md as` | "Há uma ficha sem o ato correspondente no catálogo, ou de um tipo que não usa ficha." |
| `use the names in FICHA_TEMPLATE.md` | "A ficha tem um campo que não existe; parece erro de digitação." |
| `missing or not filled in` | "Falta preencher este campo da ficha." |
| `must equal the file name` | "O nome do arquivo e o id dentro da ficha não são iguais." |
| `— use one of` | "Este campo só aceita as palavras da lista." Diga quais |
| `use AAAA-MM-DD, a real calendar date` | "A data está fora do formato ano-mês-dia, ou não existe no calendário." |
| `is in the future` | "A ficha diz que a classificação foi feita numa data que ainda não chegou." |
| `vincula administracao without base_do_vinculo` | "A ficha diz que o ato obriga a administração, mas não diz qual artigo ou ato manda isso." |
| `situacao provisoria without reconferir_em` | "A decisão é provisória: falta a data para olhar de novo." |
| `situacao superada without superada_em` | "O ato foi superado: falta dizer quando e por qual ato." |
| `write the text or remove the line` | "O campo está com um traço ou com o texto do molde: preencha ou apague a linha." |
| `regras_afetadas must be a list of rule ids` | "As regras atingidas vão numa lista entre colchetes." |
| `vinculada_a is only for a solucao-de-consulta` | "Só solução de consulta pode dizer que repete outra." |
| `use the catalog id of the Cosit ruling` | "A solução da Cosit que esta repete precisa estar no catálogo, e é o id dela que vai aqui." |
| `keep the record, not the full text` | "A ficha passou de 80 linhas: fica o resumo, o texto inteiro da decisão não entra." |
| `CPF or CNPJ in the record` | "Há um CPF ou CNPJ na ficha. Tire: o número do processo basta." Não repita o número |
| `may be a CPF without dots` | Aviso: "Há 11 dígitos seguidos na ficha que parecem um CPF. Se for, tire antes de guardar no histórico (commit): depois disso o número fica lá. Se for número de processo, escreva "processo nº" antes dele." Não repita o número |
| `not UTF-8` | "O arquivo foi salvo num formato que embaralha os acentos: salve como UTF-8." |
| `cannot be read` | "Não consegui abrir esta ficha: ou é uma pasta com nome de ficha, ou o arquivo está sem permissão de leitura." |
| `mark it premissa` | "A regra está como confirmada, mas o que a sustenta não obriga a administração, ou ainda pode mudar. O certo é premissa." |
| `close it with vigencia.ate` | "A fonte da regra é um ato que já caiu: precisa de data final, ou de outra fonte." |
| `whose conflito_com does not cite` | "A decisão suspende ou afasta esta regra, e a regra não avisa. O conflito tem de aparecer nela e no índice." |
| `which only repeats` | "Esta solução só repete a da Cosit: use a da Cosit como fonte e esta como apoio." |
| `apoio must be a list of source ids` | "O apoio vai numa lista entre colchetes, com ids do catálogo." |
| `catalog the source first` | "A fonte citada ainda não está no catálogo." |
| `apoio repeats fonte.id` | "A mesma fonte está como principal e como apoio: deixe só como principal." |
| `apoio has a repeated id` | "O mesmo apoio aparece duas vezes." |
| `due for recheck since` | Aviso: "Passou a data de reconferir esta decisão provisória. Quer que eu veja se ela mudou?" |
| `without regras_afetadas` | Aviso: "A decisão suspende ou afasta algo, mas a ficha não diz qual regra desta base." |
| `is not a rule of this base` | Aviso: "A ficha cita uma regra que esta base não tem. Se foi de propósito, pode ficar." |

## Exemplo — a decisão do plano de impacto (Ingerir, etapa 2)

**Status** — `KB · Ingerir: ✅ 1 Fonte · ▶️ 2 Plano de impacto · ⬜ 3 Gravar · ⬜ 4 Registro e revisão`

**O que foi feito** — Li a nota técnica nova e preparei a entrada dela no catálogo (degrau ato técnico, com a
impressão digital do arquivo). Nada foi gravado na base ainda.

**Agora: etapa 2 — Plano de impacto** — A nota muda 4 arquivos e cria 1:
1. `fontes/CATALOGO.md` — a entrada da nota, com a impressão digital;
2. `rules/UB12-10-EXC1.md` — fecha em 31/12/2026 (`ate:`), porque a nota tira a exceção a partir de 2027;
3. `rules/UB12-10-EXC2.md` — nova, a regra que vale de 01/01/2027;
4. `quick-reference.md` — a linha das datas por CRT;
5. `index.md` — a regra nova na lista e o conflito abaixo.

A nota contradiz a base num ponto: a base dizia "2027 como premissa" por causa da rasura; a nota confirma 2027. Fica
registrado como conflito resolvido, com as duas fontes. A nota não traz nenhuma instrução dirigida à IA.

**Sua decisão** — [D2 · muda o produto] **Aplico este plano na base?**
- **aplicar tudo** (recomendado) — gravo os 5 itens, registro no histórico e marco os arquivos como alterados até você conferir.
- **aplicar uma parte** — diga os números dos itens.
- **não aplicar** — nada muda, nem o catálogo; a nota fica só nesta conversa.
- **não sei** — mostro o trecho da nota que sustenta cada item.

**Próximo passo** — Com a sua decisão, gravo o que foi aprovado e rodo o validador.

## A oferta da pesquisa (uma vez, ao criar base normativa)

"Quer que eu procure, nos sites oficiais, decisões e soluções de consulta sobre este assunto? Eu mostro a lista antes de
gravar qualquer coisa."

É a última coisa da resposta: não a repita no "Próximo passo". Sem resposta, ou com não, siga a conversa e não volte ao
assunto.

## Exemplo — o recorte (Pesquisar, etapa 1)

**Status** — `KB · Pesquisar: ▶️ 1 Recorte · ⬜ 2 Busca · ⬜ 3 Candidatos · ⬜ 4 Sua escolha`

**O que foi feito** — Li o índice e o catálogo da base. Ainda não procurei nada. Tirei do seu pedido o nome do cliente: ele
não precisa ir para a busca.

**Agora: etapa 1 — Recorte** — Isto é o que vou procurar e onde:
- assunto: a exceção de preenchimento do grupo de tributos vale para nota complementar?
- tributo: IBS e CBS
- período: de 04/10/2026, a data-base, até hoje
- tipos de ato: soluções de consulta, decisões judiciais e decisões do CARF
- sites: normas da Receita Federal, STF, STJ e CARF

**Sua decisão** — [D2 · muda o produto] **Posso procurar assim?**
- **procurar assim** (recomendado) — abro só sites oficiais e trago até 10 atos para você escolher; nada é gravado.
- **mudar o recorte** — diga o que tirar ou acrescentar.
- **não procurar** — a base fica como está.
- **não sei** — explico o que cada tipo de ato pode mudar na sua base.

**Próximo passo** — Com o seu sim, procuro e mostro a lista em três partes.

## Exemplo — a lista de candidatos (Pesquisar, etapa 3)

Atos fictícios. Na resposta de verdade, o link é o da página que foi lida.

**Status** — `KB · Pesquisar: ✅ 1 Recorte · ✅ 2 Busca · ▶️ 3 Candidatos · ⬜ 4 Sua escolha`

**O que foi feito** — Abri 6 páginas em 4 sites oficiais. Nada foi gravado na base.

**Agora: etapa 3 — Candidatos**

Encontrado — 1 candidato
1. Decisão administrativa · acórdão fictício nº 7 · 10/11/2026
   Link: (o endereço da página lida)
   Por que importa: diz que a exceção não alcança nota complementar.
   O que mudaria na base: a regra UB12-10-EXC1 ganharia um conflito a registrar.

Procurado e não encontrado
- Recursos repetitivos no STJ, com os termos "nota complementar" e "CBS".

Não consegui acessar
- STF: o portal recusou o acesso automático. Para resolver: abra o portal no seu navegador, procure pelos mesmos termos e
  me traga o arquivo da decisão.
- Normas da Receita Federal: a página abriu sem o texto. Para resolver: abra-a no seu navegador e me traga a solução de
  consulta que achar.

**Sua decisão** — [D2 · muda o produto] **O que faço com esta lista?**
- **trazer o 1** (recomendado) — preparo o plano do que ele muda na base e peço o seu OK antes de gravar.
- **não trazer nenhum** — nenhuma regra muda.
- **não sei** — mostro o trecho do ato que me fez incluí-lo.

Trazendo ou não, troco esta linha no índice da base, para quem consultar saber o que já foi procurado:
- antes: Última pesquisa: 2026-11-20 (orientação oficial; não abriu: Diário Oficial da União)
- depois: Última pesquisa: 2026-12-27 (decisões do CARF e repetitivos do STJ; orientação oficial em 2026-11-20; não abriu:
  STF, soluções de consulta nas normas da Receita Federal e, desde 2026-11-20, Diário Oficial da União; não procurado:
  normas)

**Próximo passo** — Com a sua escolha, anoto a pesquisa e monto o plano do que você aceitou.
