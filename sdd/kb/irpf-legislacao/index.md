# Imposto sobre a Renda da Pessoa Física

> **Do que trata:** a legislação do imposto de renda da pessoa física e a retenção feita por quem paga a ela, nos anos-calendário 2025 e 2026, e em 2027 só no que já foi publicado.
> **Para quem:** contador ou consultor que precisa saber qual regra vale em uma data, com o artigo, antes de orientar um cliente ou especificar um sistema.
> **Data-base:** 2026-12-27
> **Última revisão:** 2026-12-27
> **Última pesquisa:** 2026-12-29 (soluções de consulta e decisões administrativas; lacunas: normas, Planalto sem responder; decisões judiciais, STF recusou e STJ sem os temas 1423 a 1445; orientação oficial, só pelo buscador)
> **Revisado por:** PENDENTE DE REVISÃO
> **Curadoria:** as regras desta base são a interpretação primária de uma curadoria prévia das fontes oficiais, feita para o SDD Open; não são revisão de um contador nem aconselhamento tributário. Quem usa a base é o contador: revise cada regra, ajuste-a à sua interpretação e troque PENDENTE DE REVISÃO pelo seu nome.

> **O que está escrito:** 246 regras em 21 famílias. Servem a todos: `TAB`, `DED`, `DAA`, `PAG`, `FONTE`, `CLEAO`, `ISEN`, `MINIMA`. Por residência: `RESID`, `NRES`, `SAIDA`. Por rendimento: `TRAB`, `ALUG`, `LUCRO`, `APLIC`, `GCAP`, `EXT`, `RURAL`, `PENSAO`, `RRA`, `PREMIO`. A falta de uma regra não quer dizer que não haja norma.

## Comece por aqui

Leia primeiro [concepts/ano-calendario-e-exercicio.md](concepts/ano-calendario-e-exercicio.md): a vigência desta base segue o ano do rendimento. Para o cálculo do mês, vá a [concepts/retencao-mensal.md](concepts/retencao-mensal.md); para o acerto do ano, a [concepts/declaracao-e-pagamento.md](concepts/declaracao-e-pagamento.md). Para saber o que vale em uma data, use o [RULE_MAP.md](RULE_MAP.md); para lembrar um número, a [quick-reference.md](quick-reference.md).

## Conceitos — para entender

| Arquivo | Do que trata |
|---|---|
| [concepts/ano-calendario-e-exercicio.md](concepts/ano-calendario-e-exercicio.md) | Ano-calendário, exercício e como esta base conta a vigência |
| [concepts/retencao-mensal.md](concepts/retencao-mensal.md) | A ordem do cálculo da retenção e o redutor de 2026 |
| [concepts/deducoes.md](concepts/deducoes.md) | O que abate a base mensal, a anual e o imposto |
| [concepts/verbas-do-trabalho.md](concepts/verbas-do-trabalho.md) | Qual cálculo cada rubrica de folha segue |
| [concepts/lucros-e-tributacao-minima.md](concepts/lucros-e-tributacao-minima.md) | A retenção do mês, a tributação mínima do ano e o lucro antigo |
| [concepts/aluguel-e-carne-leao.md](concepts/aluguel-e-carne-leao.md) | Quem recolhe o imposto do mês, conforme quem paga |
| [concepts/declaracao-e-pagamento.md](concepts/declaracao-e-pagamento.md) | A declaração anual, o saldo, as quotas e as multas |
| [concepts/isento-exclusivo-ou-ajuste.md](concepts/isento-exclusivo-ou-ajuste.md) | Isentos, prêmios, acumulados e pensão: o destino de cada rendimento |
| [concepts/aplicacoes-financeiras.md](concepts/aplicacoes-financeiras.md) | Renda fixa, fundos, bolsa e criptoativos no País, e o que muda em 2027 |
| [concepts/ganho-de-capital.md](concepts/ganho-de-capital.md) | A venda de imóveis e outros bens, e as isenções |
| [concepts/renda-no-exterior.md](concepts/renda-no-exterior.md) | Aplicações, empresas, bens e trabalho no exterior |
| [concepts/residencia-e-saida.md](concepts/residencia-e-saida.md) | Residente, não residente e saída definitiva |
| [concepts/atividade-rural.md](concepts/atividade-rural.md) | O resultado do produtor rural pessoa física |

## Receitas — para fazer

| Arquivo | Resolve |
|---|---|
| [patterns/calcular-irrf-mensal.md](patterns/calcular-irrf-mensal.md) | Conferir um requisito que calcula a retenção mensal |
| [patterns/conferir-distribuicao-de-lucros.md](patterns/conferir-distribuicao-de-lucros.md) | Conferir um requisito que distribui lucros ao sócio |
| [patterns/conferir-aluguel-e-carne-leao.md](patterns/conferir-aluguel-e-carne-leao.md) | Conferir um requisito de aluguel ou de carnê-leão |
| [patterns/conferir-declaracao-anual.md](patterns/conferir-declaracao-anual.md) | Conferir um requisito que prepara a declaração anual |
| [patterns/conferir-ganho-de-capital.md](patterns/conferir-ganho-de-capital.md) | Conferir um requisito de venda de bens, ações ou criptoativos |
| [patterns/conferir-mudanca-de-residencia.md](patterns/conferir-mudanca-de-residencia.md) | Conferir um requisito que trata quem sai do Brasil ou chega |
| [patterns/conferir-vigencia-da-regra.md](patterns/conferir-vigencia-da-regra.md) | Saber se uma regra vale na data do pagamento |

## Regras, fontes, tabelas e casos

- [RULE_MAP.md](RULE_MAP.md) — cada regra com vigência, fonte, status, implementação e teste (gerado; não editar à mão)
- [fontes/CATALOGO.md](fontes/CATALOGO.md) — cada documento citado, com degrau normativo, versão, data de captura e SHA-256
- `fontes/fichas/` — uma ficha por solução de consulta, decisão judicial ou ato da Procuradoria (PGFN): o que decidiu, quem obriga e se ainda vale
- `tabelas/` — valores por vigência (uma pasta por data de início) · `casos/` — exemplos numéricos da Receita, com entrada e resultado
- `log.md` — o histórico da base, só de acréscimo (o que mudou, quando e por qual fonte)

## Conflitos entre fontes

Cada linha diz o que as fontes dizem, qual regra é afetada e o que esta base adota até a próxima revisão.

**Com regra afetada**
- **Prazo do imposto retido do empregado doméstico.** A Lei 11.196, art. 70, I, d, dá o dia 20 do mês seguinte. A IN 1.500, art. 105, I, dá a todo trabalho assalariado o último dia útil do segundo decêndio. Regra [FONTE-PRAZO-DOMESTICO](rules/FONTE-PRAZO-DOMESTICO.md). Esta base adota a lei.
- **Dependente com deficiência capacitado para o trabalho.** A Lei 9.250, art. 35, III e V, fala em incapacitado. A IN 1.500, art. 90, § 1º, II, aceita também o capacitado, se a remuneração não passar da soma das deduções, e o STF mandou ler a lei dessa forma (ADI 5583). Regra [DED-DEPENDENTE-QUEM](rules/DED-DEPENDENTE-QUEM.md). Esta base adota a IN e a decisão.
- **Limite das doações e incentivos.** A Lei 9.250, art. 12, § 1º, diz 12% do imposto; a Lei 9.532, art. 22, posterior, diz 6%. Para projetos de reciclagem, a LC 222/2025, art. 22, mantém a dedução dentro dos 6%, e a IN 1.500, na redação de 17/12/2025, deixou de citá-la no limite conjunto. Regra [DED-INCENTIVOS-LIMITE](rules/DED-INCENTIVOS-LIMITE.md). Esta base adota a Lei 9.532 e a LC 222.
- **Lucros pagos por empresa do Simples.** A LC 123/2006, art. 14, diz que são isentos na fonte e na declaração, e não foi alterada. O manual da Receita (pergunta 10) diz que a isenção deixou de se aplicar acima de R$ 50.000,00 no mês. A Solução de Consulta Cosit 244/2025 diz que o lucro provado pela contabilidade não sofre retenção, mas não menciona a Lei 15.270. Regra [LUCRO-SIMPLES-2026](rules/LUCRO-SIMPLES-2026.md), com status `premissa`. Esta base adota a leitura da Receita.
- **Lucro incorporado ao capital.** O manual da Receita (pergunta 12) trata a capitalização como "emprego" e aplica a retenção. A IN 1.500, art. 8º, III, continua a listar o aumento de capital com lucros entre os isentos. Regra [LUCRO-CAPITALIZACAO-2026](rules/LUCRO-CAPITALIZACAO-2026.md), com status `premissa`. Esta base adota o manual.
- **Prazo de pagamento do lucro apurado até 2025.** Para a retenção, a lei só exige que o pagamento siga o ato de aprovação. O manual (perguntas 7 e 8) acrescenta o limite de 2028. Regra [LUCRO-ATE-2025-SEM-RETENCAO](rules/LUCRO-ATE-2025-SEM-RETENCAO.md). Esta base adota 2028, por prudência.
- **Lucros a não residente.** A Lei 9.249, art. 10, § 4º, tributa a 10% desde 2026. A IN 1.500, art. 8º, § 2º, ainda estende a isenção ao não residente. Regra [LUCRO-NRES-2026](rules/LUCRO-NRES-2026.md). Esta base adota a lei.
- **Dividendos do exterior e carnê-leão.** A Lei 14.754 manda tributá-los só na declaração. A IN 1.500, art. 53, II, ainda os cita no carnê-leão, embora o art. 78-A siga a lei. Regra [CLEAO-EXTERIOR](rules/CLEAO-EXTERIOR.md). Esta base adota a lei.
- **Pensão alimentícia recebida.** O regulamento, arts. 118, II, e 744, I, ainda a lista como tributável. A IN 1.500, art. 11, XVI, a trata como não tributada, por decisão do STF (ADI 5.422). Regra [PENSAO-ALIMENTICIA](rules/PENSAO-ALIMENTICIA.md). Esta base adota a IN e a decisão.
- **Prazo de validade do laudo de doença grave.** A Lei 9.250, art. 30, § 1º, manda fixar prazo para doença controlável, e a IN 1.500, art. 6º, ainda o pede. O Ato Declaratório PGFN 5/2016, que obriga a Receita, o dispensa, e o Perguntas e Respostas (pergunta 237) o segue. Regra [ISEN-DOENCA-LAUDO](rules/ISEN-DOENCA-LAUDO.md). Esta base adota a dispensa.
- **Fundo imobiliário: número mínimo de cotistas.** A Lei 11.033, na redação de 2023, exige 100; a IN 1.500 ainda diz 50. Regra [APLIC-FII-RENDIMENTO](rules/APLIC-FII-RENDIMENTO.md). Esta base adota a lei.
- **Alíquota do ganho de capital.** A Lei 8.981, art. 21, tem faixas de 15% a 22,5%; a IN 84 e a IN 208 ainda dizem 15%. Regras [GCAP-ALIQUOTAS](rules/GCAP-ALIQUOTAS.md) e [NRES-GANHO-CAPITAL](rules/NRES-GANHO-CAPITAL.md). Esta base adota a lei.
- **País com tributação favorecida.** A Lei 9.430, art. 24, na redação da Lei 14.596/2023, diz alíquota máxima abaixo de 17%, e o guia da Receita a segue (Perguntas e Respostas 2026, perguntas 129 e 136). A Lei 9.779, art. 8º, a IN 208, art. 43, e o regulamento, art. 254, ainda dizem 20%. Regra [NRES-PAIS-FAVORECIDO](rules/NRES-PAIS-FAVORECIDO.md). Esta base adota os 17%. Para pagamento de 1º de janeiro a 12 de maio de 2025, o sistema avisa, porque o guia conta o limite desde 13/05/2025.
- **Aposentadoria e pensão de não residente.** A Lei 9.779, art. 7º, e o regulamento, art. 746, dizem 25%. A IN 1.500, art. 19, parágrafo único, II, na redação de 17/12/2025, manda usar a tabela progressiva, porque o STF derrubou os 25% (Tema 1174). Regra [NRES-APOSENTADORIA](rules/NRES-APOSENTADORIA.md). Esta base adota a IN e a decisão.
- **Apostas de quota fixa em 2026.** A MP 1.394/2026 revogou o artigo que tributava o prêmio a 15%, mas ressalva os fatos do período das autorizações; a IN 1.500 continua a prever os 15%. Regra [PREMIO-APOSTAS-2026](rules/PREMIO-APOSTAS-2026.md), com status `premissa`. Esta base mantém os 15% para 2026. A medida ainda não foi votada pelo Congresso.
- **Desapropriação.** A Lei 7.713, art. 3º, § 3º, e a IN SRF 84, art. 3º, listam a desapropriação entre as operações com ganho de capital. O STJ decidiu que a indenização não é ganho (Tema 397), e a Receita está vinculada. Regra [GCAP-FATO](rules/GCAP-FATO.md). Esta base adota a decisão.
- **Multa isolada e multa de ofício.** O Parecer SEI 1535/2026/MF, da PGFN, proíbe somar as duas. A Súmula CARF 147, ainda na lista de jurisprudência da Receita, admite a de 50% junto com a de 75%. Regra [PAG-MULTA-OFICIO](rules/PAG-MULTA-OFICIO.md). Esta base adota o parecer, que é o mais recente.

**Em discussão no STF**
- **Data-limite de aprovação dos lucros de 2025.** A lei fixa 31/12/2025. Uma liminar nas ADIs 7912 e 7914, de 26/12/2025, prorrogou o prazo para 31/01/2026. O referendo teve dois votos a favor no plenário virtual e foi levado ao plenário presencial, sem julgamento final na consulta de 28/12/2026. Esta base mantém a data da lei e avisa nas três regras: quem aprovou lucros em janeiro de 2026 depende da liminar. Conferir o andamento até 01/03/2027. Afeta [LUCRO-ATE-2025-SEM-RETENCAO](rules/LUCRO-ATE-2025-SEM-RETENCAO.md), [MINIMA-LUCRO-ATE-2025](rules/MINIMA-LUCRO-ATE-2025.md) e [LUCRO-NRES-2026](rules/LUCRO-NRES-2026.md).
- **Lucros de empresa do Simples.** A ADI 7917 contesta a retenção. A liminar foi negada em 26/12/2025, e há novo pedido de 23/11/2026, sem decisão na consulta de 28/12/2026. Afeta [LUCRO-SIMPLES-2026](rules/LUCRO-SIMPLES-2026.md).
- **Outras ações.** As ADIs 7934 e 7954 correm com o mesmo relator, e o conteúdo delas não foi lido.

**Pontos que as normas lidas não resolvem**
- **Redutor de 2026 nas férias.** As férias têm cálculo separado, e nenhum texto lido diz se o redutor mede só as férias ou a soma do mês. Afeta [TRAB-FERIAS](rules/TRAB-FERIAS.md).
- **Redutor de 2026 quando a fonte assume o imposto.** A fórmula do reajuste é anterior ao redutor. Afeta [FONTE-REAJUSTE](rules/FONTE-REAJUSTE.md).
- **Redutor de 2026 na participação nos lucros.** A lei o prevê para a incidência mensal e para o 13º, e não cita a participação nos lucros, que tem tabela própria. A base não o aplica. Afeta [TRAB-PLR](rules/TRAB-PLR.md).
- **Isenção dos 65 anos e desconto simplificado mensal.** A Lei 9.250/1995, art. 4º, e a IN 1.500, art. 52, listam a parcela isenta entre as deduções que o simplificado substitui. A Lei 7.713/1988, art. 6º, XV, trata a mesma parcela como isenção, e a Receita responde que o simplificado não a substitui, mas falando da declaração anual (Perguntas e Respostas 2026, pergunta 018). A base mantém a isenção e o simplificado juntos também no mês. Afeta [ISEN-65-ANOS](rules/ISEN-65-ANOS.md) e [DED-MENSAL-LISTA](rules/DED-MENSAL-LISTA.md).
- **Participação nos lucros em duas parcelas de 2025, uma até abril e outra depois.** A IN manda recalcular sobre o total, sem dizer com qual das duas tabelas. Afeta [TRAB-PLR](rules/TRAB-PLR.md).
- **Criptoativos operados em junho de 2026.** O prazo para informar cai em julho, com a IN 1.888 já revogada, e nenhum texto lido diz qual limite usar. A base usa o do mês da operação, R$ 30.000,00. Afeta [APLIC-CRIPTO-INFORMAR-ATE-2026-JUN](rules/APLIC-CRIPTO-INFORMAR-ATE-2026-JUN.md).
- **Tributação mínima sem instrução.** A lei vale para 2026, mas a instrução que a detalha não havia saído até a data-base. A consulta pública da minuta terminou em 13/12/2026, e minuta não sustenta regra. Afeta toda a família `MINIMA`, [LUCRO-NRES-CREDITO](rules/LUCRO-NRES-CREDITO.md) e [LUCRO-AJUSTE-2026](rules/LUCRO-AJUSTE-2026.md).
- **Redutor de 2026 em duas rendas.** A fonte e o carnê-leão medem o redutor cada um pela sua renda, e a declaração o recalcula. Nenhum texto lido manda juntar as rendas no mês. Afeta [CLEAO-REDUTOR-2026](rules/CLEAO-REDUTOR-2026.md).
- **Redutor anual nos limites.** Os coeficientes da lei deixam sobra de arredondamento em R$ 60.000,00 e em R$ 88.200,00. Afeta [TAB-REDUTOR-ANUAL-2026](rules/TAB-REDUTOR-ANUAL-2026.md).
- **Aluguel de não residente em país de tributação favorecida.** A IN 208, art. 42, § 3º, prevê 25%; o Perguntas e Respostas só cita 15%. Afeta [ALUG-NRES](rules/ALUG-NRES.md).
- **Redutor de 2026 nos rendimentos acumulados.** A IN manda observar a tabela de redução, sem dizer se os limites são multiplicados pelos meses. Afeta [RRA-REDUTOR-2026](rules/RRA-REDUTOR-2026.md), com status `nao-confirmado`.
- **LCI, LCA, CRI, CRA e LIG em 2027.** A lei não diz se os 5% são definitivos para a pessoa física, e não foi achada instrução da Receita. Afeta [APLIC-LCI-LCA-2027-DEFINITIVO](rules/APLIC-LCI-LCA-2027-DEFINITIVO.md).
- **Redutor anual de 2026 na Declaração de Saída.** A IN 208 só fala na tabela mensal multiplicada pelos meses. Afeta [SAIDA-CALCULO](rules/SAIDA-CALCULO.md).
- **Preço condicionado e preço inicial fixo.** As soluções lidas mandam somar a antecipação e as parcelas do mesmo cumprimento, mas não dizem se um preço inicial fixo, já recebido com as faixas em vigor, também se soma. Afeta [GCAP-PRECO-CONDICIONAL](rules/GCAP-PRECO-CONDICIONAL.md).
- **Multa de mora no imposto já declarado, desde a LC 236/2026.** Desde 04/09/2026, o CTN, art. 138, cita a multa de mora entre as que a denúncia espontânea exclui. As soluções lidas não mencionam essa mudança e mantêm a multa para o imposto declarado e só pago em atraso. Esta base segue as soluções. Afeta [PAG-DENUNCIA-ESPONTANEA](rules/PAG-DENUNCIA-ESPONTANEA.md) e [PAG-MULTA-MORA](rules/PAG-MULTA-MORA.md).
- **Centavos.** Nenhuma norma lida diz como levar o imposto da pessoa física ao centavo, e as fontes divergem. O guia da Receita arredonda (Perguntas e Respostas 2026, pergunta 639: nas seis contas em que os dois jeitos diferem, o imposto está arredondado). A Lei 9.069/1995, art. 1º, § 5º, e art. 12, § 1º, no capítulo da conversão para o Real, manda desprezar a fração menor que um centavo, e o eSocial corta os centavos nos cálculos dos próprios totalizadores, inclusive o do imposto retido (manual S-1.3, evento S-5012, item 1.5). Esta base adota o guia: arredonda o valor final do imposto, com meio centavo para cima, e põe na primeira quota o centavo que sobra da divisão. Na folha, o total do eSocial pode ficar um centavo abaixo. Afeta toda regra que calcula imposto e [PAG-QUOTAS](rules/PAG-QUOTAS.md).
- **Soluções de consulta.** O catálogo tem 39: 29 de 2026 e 10 anteriores, só as que sustentam regras; as demais não foram procuradas. Trinta e oito têm ficha em `fontes/fichas/`, que diz quem o ato obriga e se ainda vale: todas obrigam a Receita e estavam vigentes na data da captura. As Soluções Disit/SRRF03 3033/2026 e Disit/SRRF01 1006/2026 foram lidas só pela ementa. A Solução de Divergência Cosit 9/2012 fica sem ficha, só como apoio de [PREMIO-DESEMPENHO](rules/PREMIO-DESEMPENHO.md): é anterior a 17/09/2013, data desde a qual a IN RFB 2.058/2021, art. 34, § 2º, aceita vinculação.
- **Decisões judiciais, atos da PGFN e súmulas do CARF.** São 20, cada um com ficha: 18 obrigam a Receita, 1 é liminar que ainda pode cair e 1 ([GCAP-OPCAO-ACOES](rules/GCAP-OPCAO-ACOES.md)) obriga só os tribunais. Saíram das listas da Receita (10/11/2026) e da PGFN (06/11/2026) e da página de súmulas do CARF. A Portaria MF 1.785/2026, que torna vinculantes as Súmulas CARF 214 e 221, não foi lida: a página do CARF a cita. Dos acórdãos foram lidos a ementa, a tese e trechos do voto, não o texto inteiro.

## O que ainda pode mudar

Cada linha é uma conferência na fonte. Antes de publicar a base, todas são refeitas: nenhuma pode ter mais de 7 dias. As anteriores ficam no [log.md](log.md).

| Assunto | Conferido em | Quem conferiu | Fonte consultada | Resultado |
|---|---|---|---|---|
| Liminar dos lucros de 2025 | 2026-12-29 | Roberto Dias Duarte | https://portal.stf.jus.br/processos/detalhe.asp?incidente=7466925 e https://portal.stf.jus.br/processos/detalhe.asp?incidente=7471784 | sem mudança: sem julgamento final; com o relator desde 21/10/2026 (ADI 7912) e 25/11/2026 (ADI 7914) |
| Medida provisória das apostas | 2026-12-29 | Roberto Dias Duarte | https://legis.senado.leg.br/dadosabertos/processo/9110686.json | sem mudança: em tramitação, aguardando a instalação da comissão; prazo final em 04/03/2027 |
| Instrução da tributação mínima | 2026-12-29 | Roberto Dias Duarte | https://normas.receita.fazenda.gov.br/ | sem mudança: nenhuma instrução sobre o assunto entre os atos publicados até 29/12/2026 |
| Instrução da declaração do exercício 2027 | 2026-12-29 | Roberto Dias Duarte | https://normas.receita.fazenda.gov.br/ | sem mudança: nenhuma instrução sobre o assunto entre os atos publicados até 29/12/2026 |

## Alterado desde a última revisão

A base ainda não teve a primeira revisão de um profissional: tudo nela está por revisar. O que mudou depois de escrita, com a data e o motivo, está no [log.md](log.md).

## O que este domínio NÃO cobre

- **Regras citadas e não detalhadas:** aplicações financeiras de não residente, lista de países com tributação favorecida, multas do livro-caixa digital e aumentos e reduções da multa de ofício.
- **Declaração do exercício 2027:** a Receita não havia publicado a instrução nem o guia até a data-base. Os prazos de 2026 não valem para 2027.
- **Outras decisões judiciais:** ficaram fora casos antigos ou raros, como a previdência de 1989 a 1995 e os técnicos da ONU, e o que a IN 1.500 já resolve, como férias indenizadas e demissão voluntária.
- Programa da Receita, arquivo da declaração e transmissão.
- IRPJ, CSLL, cálculo da contribuição ao INSS e retenção entre empresas. A redução linear de incentivos da LC 224/2025 não lista o imposto da pessoa física (art. 4º, § 1º).
- Rendimentos recebidos até 2024, acordos internacionais país a país, risco de malha fina e planejamento tributário.

---

> **Responsabilidade:** esta base não é aconselhamento tributário, contábil ou jurídico. A IA organiza e redige; quem responde pelo conteúdo — lei, norma, alíquota, prazo — é o profissional que revisou. Antes de um software consumir esta base, ela é revisada e validada com `validate_kb.py --strict`.
>
> **A data do arquivo e o nome não provam vigência.** Vale o que o catálogo registra: versão, data de captura e SHA-256 conferidos na fonte oficial.
