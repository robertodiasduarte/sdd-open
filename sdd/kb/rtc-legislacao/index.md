# Reforma tributária do consumo: CBS, IBS e Imposto Seletivo

> **Do que trata:** a legislação da reforma tributária do consumo. Cobre a EC 132/2023 e a EC 143/2026, a LC 214/2025 e as LCs 227, 235, 239 e 242 de 2026, a Lei 15.588/2026 (Imposto Seletivo, que reproduz a MP 1.399), a Resolução do Senado 61/2026, os Regulamentos da CBS (Dec. 12.955, 13.075, 13.133 e 13.194) e do IBS (Res. CGIBS 6, 13 e 23), os Atos Conjuntos RFB/CGIBS e os atos técnicos da Receita sobre apuração e RAD. Inclui a transição de 2026 a 2033.
> **Para quem:** contador ou consultor que precisa saber qual regra vale em uma data, com o artigo, antes de orientar um cliente ou especificar um sistema.
> **Data-base:** 2026-12-19
> **Última revisão:** 2026-12-19
> **Revisado por:** PENDENTE DE REVISÃO
> **Última pesquisa:** 2026-12-28 (normas: lacuna, só a Resolução CGSN 191 foi lida; soluções de consulta: Diário Oficial, nada sobre CBS; lacuna: IBS no CGIBS e site de normas da Receita; decisões judiciais: lacuna, o STF não abriu, ADIs 8.053 e 8.071; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta)
> **Curadoria:** as regras desta base são a interpretação primária de uma curadoria prévia das fontes oficiais, feita para o SDD Open; não são revisão de um contador nem aconselhamento tributário. Quem usa a base é o contador: revise cada regra, ajuste-a à sua interpretação (as suas leituras ficam na rtc-proprio) e troque PENDENTE DE REVISÃO pelo seu nome.

> ⚠️ **Alerta de vigência (2026-12-23).** O comunicado conjunto RFB/CGIBS de 23/12/2026 cumpre o acordo de composição judicial nas ações diretas de inconstitucionalidade sobre o início da reforma, homologado pelo ministro relator com eficácia imediata e submetido a referendo do Plenário do STF. Pelo comunicado: a incidência e a cobrança da CBS, do IBS e do IS começam em **01/03/2027**; PIS/Cofins, IPI e IOF-Seguros seguem até 28/02/2027; o cronograma de emissão de documentos fiscais fica mantido (Ato Conjunto 4, com os Atos 7 e 27); a partir de 01/01/2027, os documentos destacam as alíquotas reais (CBS 10,4% e IBS 0,1%, aplicando-se eventuais redutores) como teste, sem incidência ou recolhimento, até 28/02/2027; o Simples Nacional não optante pelo regime regular da CBS e do IBS não precisa destacar CBS e IBS até 28/02/2027; o destaque do IS só é obrigatório a partir de 01/03/2027; e o Programa de Conformidade de 2026 (Ato Conjunto 5) vai até 28/02/2027, sem responsabilização por erros, desde que cumpridos os seus requisitos. Os atos normativos e técnicos serão ajustados "nos próximos dias". As datas de 2027 desta base seguem as fontes normativas até esses atos saírem; as regras afetadas estão em Conflitos entre fontes. Fonte: COM-RFB-CGIBS-20261223-ADIAMENTO. O número das ações (ADIs 8.053 e 8.071), a data da homologação (21/12/2026) e os efeitos (eficácia imediata, alcance nacional e efeitos vinculantes) não estão no comunicado: estão na notícia da AGU, que também dá 01/03/2027 como data excepcional e improrrogável. Fonte: AGU-NOT-20261221.
>
> **Atualização (2026-12-24).** O referendo do Plenário saiu do plenário virtual: com o placar em 3 a 0 para confirmar o acordo, o ministro Flávio Dino pediu destaque, e o julgamento vai ao plenário presencial, sem data marcada. Segundo as notícias, a homologação continua valendo até lá, mas o Plenário ainda pode mudá-la. O placar e o destaque vêm de fonte secundária (notícias de 22 e 23/12/2026); a decisão não foi lida: o sítio do STF não abriu em 28/12/2026.

## Comece por aqui

Para entender o desenho, leia [concepts/iva-dual-cbs-ibs.md](concepts/iva-dual-cbs-ibs.md) e depois [concepts/cronograma-de-transicao.md](concepts/cronograma-de-transicao.md). Para saber o que vale em uma data, vá ao [RULE_MAP.md](RULE_MAP.md) e siga [patterns/conferir-vigencia-da-regra.md](patterns/conferir-vigencia-da-regra.md). Para lembrar um número, use a [quick-reference.md](quick-reference.md).

## Conceitos — para entender

| Arquivo | Do que trata |
|---|---|
| [concepts/arcabouco-constitucional-ec132.md](concepts/arcabouco-constitucional-ec132.md) | O que a EC 132 pôs na Constituição e o que a EC 143/2026 mudou |
| [concepts/iva-dual-cbs-ibs.md](concepts/iva-dual-cbs-ibs.md) | CBS federal e IBS subnacional: mesma base, mesmas regras, destino |
| [concepts/nao-cumulatividade-plena.md](concepts/nao-cumulatividade-plena.md) | Crédito amplo, condicionado à extinção do débito; uso e consumo pessoal |
| [concepts/cronograma-de-transicao.md](concepts/cronograma-de-transicao.md) | 2026 a 2033 ano a ano: alíquotas-teste, extinção de PIS/Cofins e IPI, ICMS e ISS caindo |
| [concepts/regimes-diferenciados.md](concepts/regimes-diferenciados.md) | Reduções de 60% e 30%, alíquota zero, cesta básica |
| [concepts/regimes-especificos.md](concepts/regimes-especificos.md) | Combustíveis, serviços financeiros, imóveis, saúde, cooperativas e outros |
| [concepts/regimes-especiais-aduaneiros-zfm.md](concepts/regimes-especiais-aduaneiros-zfm.md) | **Destaque:** importação, exportação, regimes aduaneiros, ZPE, Reporto, Reidi, Renaval |
| [concepts/zona-franca-de-manaus-e-alc.md](concepts/zona-franca-de-manaus-e-alc.md) | **Destaque:** ZFM e ALC: suspensões, alíquotas zero, créditos presumidos de 2026, 2027 e 2029 |
| [concepts/imposto-seletivo.md](concepts/imposto-seletivo.md) | O IS: o que alcança, quando começa (EC 143) e as alíquotas da MP 1.399 |
| [concepts/comite-gestor-do-ibs.md](concepts/comite-gestor-do-ibs.md) | O CGIBS provisório (LC 214) e o definitivo (LC 227) |
| [concepts/split-payment.md](concepts/split-payment.md) | **Destaque:** o tributo separado no pagamento; procedimento padrão e simplificado; sem data |
| [concepts/apuracao-assistida-e-rad.md](concepts/apuracao-assistida-e-rad.md) | **Destaque:** a apuração montada pelo Fisco, prazos, e o RAD (recolhimento pelo adquirente) |
| [concepts/compliance-obrigacoes-acessorias-e-dfe.md](concepts/compliance-obrigacoes-acessorias-e-dfe.md) | **Destaque:** quem emite documento fiscal e desde quando, cadastro, DeRE, multas, PNCT |
| [concepts/mapa-das-normas.md](concepts/mapa-das-normas.md) | Qual norma trata de quê, e onde achar o texto oficial |

## Receitas — para fazer

| Arquivo | Resolve |
|---|---|
| [patterns/classificar-regime-aplicavel.md](patterns/classificar-regime-aplicavel.md) | Enquadrar uma atividade ou produto: padrão, reduzido, zero, específico ou suspensão |
| [patterns/orientar-simples-nacional-regime-regular.md](patterns/orientar-simples-nacional-regime-regular.md) | Empresa do Simples: ficar no Simples ou apurar CBS e IBS por fora |
| [patterns/conferir-conformidade-de-uma-operacao.md](patterns/conferir-conformidade-de-uma-operacao.md) | Conferir cadastro, documento, pagamento, crédito e apuração de uma operação |
| [patterns/conferir-vigencia-da-regra.md](patterns/conferir-vigencia-da-regra.md) | Saber se uma regra vale na data do fato gerador |

## Regras, fontes, tabelas e casos

- [RULE_MAP.md](RULE_MAP.md) — cada regra com vigência, fonte, status, implementação e teste (gerado; não editar à mão)
- [fontes/CATALOGO.md](fontes/CATALOGO.md) — cada documento citado, com degrau normativo, versão, data de captura e SHA-256
- `tabelas/` e `casos/` ainda não têm conteúdo
- `log.md` — o histórico da base, só de acréscimo (o que mudou, quando e por qual fonte)

## Conflitos entre fontes

Cada linha diz o que as fontes dizem, qual regra é afetada e o que esta base adota até a próxima revisão.

**Com regra afetada**
- **Adiamento para 01/03/2027 (comunicado RFB/CGIBS de 23/12/2026).** As fontes legais e normativas desta base dão 01/01/2027 (e 02/02/2027 para o início das alíquotas do IS, pela Lei 15.588, art. 40, III). O comunicado COM-RFB-CGIBS-20261223-ADIAMENTO, em cumprimento ao acordo homologado pelo ministro relator no STF e submetido a referendo do Plenário, diz que a incidência e a cobrança da CBS, do IBS e do IS começam em 01/03/2027 e que PIS/Cofins, IPI e IOF-Seguros seguem até 28/02/2027; que o crédito de PIS/Cofins apurado em janeiro e fevereiro de 2027 poderá ser apropriado no cálculo da CBS devida a partir de março de 2027, e que a Receita Federal ajustará a instrução normativa correspondente; que as famílias inscritas no CadÚnico que preenchem os requisitos terão o cashback das compras e serviços realizados a partir de março de 2027; e que os sistemas do cadastro (CNPJ Técnico) ficam abertos para a regularização até 28/02/2027, evitando penalidades. Regras afetadas: [TRANS-CBS-2027](rules/TRANS-CBS-2027.md), [TRANS-CBS-REF-2027](rules/TRANS-CBS-REF-2027.md), [TRANS-IBS-2027](rules/TRANS-IBS-2027.md), [TRANS-PISCOFINS-EXT-2027](rules/TRANS-PISCOFINS-EXT-2027.md), [TRANS-IPI-ZERO-2027](rules/TRANS-IPI-ZERO-2027.md), [IS-ALIQ-2027-LEI15588](rules/IS-ALIQ-2027-LEI15588.md), [IS-INICIO-EFEITO-ALIQUOTAS](rules/IS-INICIO-EFEITO-ALIQUOTAS.md), [CASHBACK-CBS-2027](rules/CASHBACK-CBS-2027.md), [RECOLHIMENTO-TRANSITORIO-2027](rules/RECOLHIMENTO-TRANSITORIO-2027.md) e [DFE-PF-NANO-TAC-2027](rules/DFE-PF-NANO-TAC-2027.md) (só a parte do cadastro; o cronograma de emissão foi mantido). Esta base mantém a data da fonte normativa e registra as duas até os atos ajustados, o Ato Conjunto 27 (no sítio do CGIBS desde 23/12/2026, ainda não lido) e o referendo do Plenário.
- **Dispensa de 2026 no IBS.** A LC 214 art. 348, § 1º, dispensa só quem cumpre as obrigações acessórias. A Res. CGIBS 6 art. 465, II, estende a dispensa a quem está desobrigado delas. Regra [TRANS-DISPENSA-2026](rules/TRANS-DISPENSA-2026.md). Esta base adota a LC e registra a extensão como infralegal.
- **Redução da CBS em 2027 e 2028.** A LC 214 art. 347 e o ADCT dizem 0,1 ponto percentual; o Dec. 12.955 art. 585 escreve "0,1 (um décimo por cento)". Regra [TRANS-CBS-2027](rules/TRANS-CBS-2027.md). Esta base adota ponto percentual.
- **Imposto Seletivo em 2027.** A LC 227 põe o IS na base do ICMS a partir de 01/01/2027; a Lei 15.588 dá efeito às alíquotas em 02/02/2027. Em janeiro de 2027 não há IS a incluir. Regra [IS-ALIQ-2027-LEI15588](rules/IS-ALIQ-2027-LEI15588.md). Esta base adota 02/02/2027 como início do IS.
- **MP 1.399 e Lei 15.588.** A lei reproduz o texto da MP, com os mesmos números nos anexos, mas não se declara conversão nem revoga a MP. A regra da MP foi encerrada em 15/12/2026, com status premissa: [IS-ALIQ-2027-MP1399](rules/IS-ALIQ-2027-MP1399.md).
- **Crédito sem extinção (art. 48).** A LC dispensa a extinção do débito enquanto split e RAD não estiverem implementados; os regulamentos não reproduzem o art. 48, e nenhuma norma declarou a implementação. Regra [CRED-EXTINCAO-DEBITO](rules/CRED-EXTINCAO-DEBITO.md). Esta base adota a LC.
- **Excedente do RAD.** A LC 214 art. 36, § 3º, II, transfere o excedente "ao contribuinte"; os regulamentos dizem "ao fornecedor", contados do pagamento. Regra [RAD-ADQUIRENTE-OPCAO](rules/RAD-ADQUIRENTE-OPCAO.md). Esta base lê "contribuinte" como o fornecedor, devedor do débito, seguindo o regulamento.
- **Produtor rural PJ não contribuinte.** Na CBS só a pessoa física foi adiada para 2027 (Dec. 12.955 art. 115, § 3º). No IBS, a Res. 13 adia a alínea "a" do art. 115, VI, sem restringir à pessoa física. Regra [DFE-PF-NANO-TAC-2027](rules/DFE-PF-NANO-TAC-2027.md). Esta base registra o descompasso e recomenda conferir caso a caso.
- **Suspensão na importação da ZFM e das ALC.** A LC 214 art. 544 e a Res. 6 dão 2026 para a ZFM e 2027 para as ALC; o Dec. 12.955 art. 619 inverte na CBS. Além disso, a Res. 6 mantém no IBS o prazo de 48 meses para o consumo do bem, que a LC não traz e o Dec. 13.194 tirou da CBS a partir de 2027. Regra [ZFM-ALC-SUSP-IMPORT](rules/ZFM-ALC-SUSP-IMPORT.md). Esta base adota a LC.

**Sem regra própria (afetam conceitos)**
- **CF compilada sem o art. 195, §§ 17 e 18.** O texto compilado do Planalto não traz esses parágrafos; usa-se o texto da EC 132.
- **Res. CGIBS 6 não consolidada.** O PDF é o texto original; as mudanças das Res. 13 e 23 foram lidas à parte.
- **Datas de publicação das Res. CGIBS 6, 13 e 23.** Não constam do texto das resoluções. Esta base usa a página oficial de resoluções do CGIBS: 30/04, 22/07 e 02/12/2026.
- **Resolução do Senado 61/2026** (CBS de referência de 10,5% em 2027). Foi lida só em fac-símile do DOU obtido em sítio secundário. Regra [TRANS-CBS-REF-2027](rules/TRANS-CBS-REF-2027.md), status premissa até a conferência no in.gov.br.
- **LC 242/2026** (aéreo e resíduos, desde 01/01/2027). Ainda não foi incorporada ao texto compilado da LC 214 no Planalto. As regras citam a própria LC 242.
- **Feriado distrital.** O Dec. 13.194 inclui feriados distritais na contagem do dia útil; a Res. 23 não menciona.
- **Lubrificantes.** Estão no regime de combustíveis pela CF, mas não estão na lista do art. 172 da LC.
- **Cooperativas.** A janela de opção foi estendida em 02/12/2026, depois de a janela de 2026 já ter fechado.
- **Simples Nacional.** A janela para optar pelo regime regular no 1º semestre de 2027 foi de 01/09 a 30/10/2026, segundo o manual do CGSN: cai antes do efeito em 01/01/2027 e vai além do mês de setembro que está na lei. Produtor rural PJ no Simples tem condição no regulamento que a LC não traz.
- **ZFM e ALC, créditos presumidos de IBS.** A Res. 6 conta a caducidade do internamento (a LC conta da apropriação) e nega o crédito em transferências entre estabelecimentos, restrição que a LC não traz.
- **Exportação.** O regulamento exige que o documento do serviço vinculado referencie o da exportação, e que a comercial exportadora tenha regularidade em todos os entes onde tem estabelecimento. A LC só pede a regularidade no domicílio.
- **Anexos de bens de capital** têm numeração diferente na CBS e no IBS. O **pagamento posterior de OEA e RTS** depende de ato conjunto.
- **Apuração assistida.** A LC diz que o Fisco "poderá" apresentar; os regulamentos dizem que apresentará e que o uso é obrigatório. O manual da Receita fala em ajuste até o dia 25 e em ordenação a cada 10 minutos pela emissão; vale o regulamento.
- **API do RAD.** A Fazenda noticiou a disponibilização em 17/11/2026; a Receita disse que só a documentação saiu. Esta base adota liberação em 11/12/2026.
- **Bons antecedentes.** A LC 214 art. 341-H dá redução maior de multa também por bons antecedentes; os regulamentos só repetem o PNCT. A lei continua aplicável.

## Alterado desde a última revisão

- rules/TRANS-CBS-2027.md — 2026-12-23 (ingerir)
- rules/TRANS-CBS-REF-2027.md — 2026-12-23 (ingerir)
- rules/TRANS-IBS-2027.md — 2026-12-23 (ingerir)
- rules/TRANS-PISCOFINS-EXT-2027.md — 2026-12-23 (ingerir)
- rules/TRANS-IPI-ZERO-2027.md — 2026-12-23 (ingerir)
- rules/IS-ALIQ-2027-LEI15588.md — 2026-12-23 (ingerir)
- rules/IS-INICIO-EFEITO-ALIQUOTAS.md — 2026-12-23 (ingerir)
- rules/CASHBACK-CBS-2027.md — 2026-12-23 (ingerir)
- rules/RECOLHIMENTO-TRANSITORIO-2027.md — 2026-12-23 (ingerir)
- rules/DFE-PF-NANO-TAC-2027.md — 2026-12-24 (ingerir)
- index.md — 2026-12-29 (ingerir)
- fontes/CATALOGO.md — 2026-12-29 (ingerir)
- rules/SIMPLES-OPCAO-REGULAR.md — 2026-12-29 (ingerir)
- patterns/orientar-simples-nacional-regime-regular.md — 2026-12-29 (ingerir)
- concepts/apuracao-assistida-e-rad.md — 2026-12-29 (ingerir)
- fontes/registro-captura-2026-12-29.txt — 2026-12-29 (ingerir)

## O que este domínio NÃO cobre

- **Documentos fiscais em detalhe técnico:** leiautes, grupos IBS/CBS/IS do XML, CST e cClassTrib, regras de validação e rejeição, eventos, cronograma por modelo e notas técnicas. Vão para o domínio `rtc-documentos-fiscais`.
- Reforma da tributação da renda.
- Detalhe de PIS/Cofins, ICMS, ISS e IPI fora do que toca a transição.
- ITCMD, IPVA e demais mudanças da EC 132 fora do consumo.
- Valores que dependem de ato ainda não publicado nesta data-base: data de início do split payment, alíquotas do IS a partir de 2028 e alíquotas da CBS sobre combustíveis em 2027 (ato do Ministro da Fazenda não conferido).
- Normas vistas só em fonte secundária: IN RFB 2.355/2026 (uso de créditos de PIS/Cofins contra a CBS) e Resolução CGSN 194/2026.

## Base anterior

A base de setembro de 2026 (fonte BASE-SET-2026, prática própria) foi usada como roteiro e reconferida item por item. As correções principais foram estas:
- "0,1% de cada tributo em 2026" virou CBS 0,9% e IBS 0,1%.
- O CGIBS não foi criado só pela LC 227: o provisório veio pela LC 214.
- Agrotóxicos não estão no IS.
- Medicamentos não estão na redução de 30%.
- O IS deixou de ter início fixo em 2027 (EC 143).

---

> **Responsabilidade:** esta base não é aconselhamento tributário, contábil ou jurídico. A IA organiza e redige; quem responde pelo conteúdo — lei, norma, alíquota, prazo, leiaute — é o profissional que revisou. Antes de um software consumir esta base, ela é revisada e validada com `validate_kb.py --strict`.
>
> **A data do arquivo e o nome não provam vigência.** Vale o que o catálogo registra: versão, data de captura e SHA-256 conferidos na fonte oficial.
