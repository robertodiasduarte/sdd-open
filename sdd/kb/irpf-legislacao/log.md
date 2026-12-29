# Log — Imposto sobre a Renda da Pessoa Física

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. Nada se apaga ou
> reescreve aqui; uma correção é uma entrada nova. As últimas 5: `grep '^## \[' log.md | tail -5`.

## [2026-12-27] criar | Primeiro lote: tabelas, deduções, retenção em geral e trabalho

- arquivos: index.md, quick-reference.md, 4 conceitos, 2 receitas, 40 regras, 8 tabelas, 6 casos, alcance.json, catálogo e registro de captura
- fonte: Leis 9.250, 11.482, 8.134, 7.713, 10.101, 9.532, 9.430, 11.196, 15.191 e 15.270, LC 222 e 224, IN RFB 1.500 com anexos, Perguntas e Respostas 2026 e páginas de tabelas e exemplos da Receita
- conflitos abertos: 3 com regra afetada e 4 pontos que as normas lidas não resolvem, listados no index
- decisões: vigência pelo ano-calendário do rendimento; início da cobertura em 2025-01-01; decisões judiciais esperam um degrau próprio no catálogo

## [2026-12-27] ingerir | Segundo lote: lucros, tributação mínima, aluguel e carnê-leão

- arquivos: 49 regras, 4 tabelas, 3 casos, 2 conceitos e 2 receitas novos; index.md, quick-reference.md, alcance.json, catálogo e registro de captura atualizados
- fonte: Leis 9.249, 7.739 e 14.754, LC 123 e LC 224, RIR/2018, IN SRF 208, IN RFB 1.500 e 2.180, manual da Receita sobre altas rendas (19/12/2025) e seis soluções de consulta de 2026
- conflitos abertos: 5 novos com regra afetada, 1 assunto em discussão no STF e 4 pontos sem resposta, listados no index
- decisões: a leitura da Receita sobre Simples e capitalização entra como premissa; a tributação mínima sai só do texto da lei

## [2026-12-27] ingerir | Terceiro lote: declaração, pagamento, isentos e pensão

- arquivos: 53 regras, 2 tabelas, 3 casos, 2 conceitos e 1 receita novos; index.md, quick-reference.md, alcance.json, catálogo e registro de captura atualizados
- fonte: IN RFB 2.312/2026, IN SRF 81, IN RFB 1.500, Leis 8.981, 9.250, 9.430 e 7.713, CTN com a LC 236/2026 e Perguntas e Respostas 2026
- conflitos abertos: 3 com regra afetada, listados no index
- decisões: prazos e limites do exercício 2026 valem só para o ano-calendário 2025; o exercício 2027 fica como lacuna

## [2026-12-27] ingerir | Quarto lote: aplicações, ganho de capital e exterior

- arquivos: 47 regras, 3 tabelas, 1 caso, 3 conceitos e 1 receita novos
- fonte: Leis 8.981, 9.250, 11.033, 11.196, 14.754, 15.265 e 15.588, IN SRF 84 e 599, IN RFB 1.585, 2.180, 2.291 e 2.302
- conflitos abertos: 2 com regra afetada e 1 ponto sem resposta, listados no index
- decisões: LCI, LCA, CRI, CRA e LIG a 5% desde 2027-01-01, com a transição da Lei 15.588

## [2026-12-27] ingerir | Quinto lote: rural, acumulados, prêmios, residência, não residente e saída

- arquivos: 46 regras, 2 tabelas, 2 conceitos e 1 receita novos; a base passa a ter as 21 famílias previstas
- fonte: Leis 8.023, 7.713, 9.250, 9.779 e 14.790, MP 1.394/2026, RIR/2018, IN SRF 83 e 208, IN RFB 1.500 com o Anexo IV
- conflitos abertos: 2 com regra afetada e 2 pontos sem resposta, listados no index
- decisões: apostas de 2026 como premissa, até o Congresso votar a medida provisória; redutor nos acumulados como nao-confirmado

## [2026-12-27] ingerir | Onze soluções de consulta de 2026, lidas pela ementa

- arquivos: 3 regras novas (TRAB-DEVOLVIDO, GCAP-BEM-COMUM, GCAP-PRECO-CONDICIONAL) e 9 ajustadas; catálogo, registro de captura e index.md atualizados
- fonte: Soluções de Consulta Cosit 28, 92, 96, 108, 113, 130, 157, 161, 163 e 223 de 2026 e Disit/SRRF04 4010/2026
- correções: em DED-SAUDE, o reembolso de ano posterior só é tributável se a despesa foi deduzida; em GCAP-IMOVEL-180-DIAS, quitar financiamento de construção não dá isenção

---

> **Formato de cada entrada:** `## [AAAA-MM-DD] <operação> | <título>`, com `<operação>` ∈ `criar`, `adotar`,
> `ingerir`, `arquivar`, `revisar`, `lint`; abaixo, de 1 a 5 linhas: arquivos tocados, fonte, conflitos abertos,
> decisões. O título fica numa linha só, sem quebra de linha e sem `## [` dentro dele, mesmo quando vem do título de uma
> fonte. O `validate_kb.py` confere o formato e que as datas nunca descem.

## [2026-12-27] ingerir | Onze regras deixam de se apoiar só em orientação ou em solução regional

- arquivos: 11 regras revistas e 1 nova (DAA-RETIFICAR-SEM-ANTECIPACAO); index.md, 1 conceito, RULE_MAP.md, catálogo e registro de captura
- fonte: Pareceres Normativos Cosit 1/2002 e 6/2014, IN RFB 2.043 e 2.058, Lei 10.426, Soluções de Consulta Cosit 262/2018, 93, 116 e 213/2019 e 125/2025, Solução de Divergência Cosit 9/2012
- tipo da fonte: o Perguntas e Respostas, o manual de altas rendas, as páginas de tabelas e de exemplos e o aviso da Fazenda passam de ato-tecnico a orientacao-oficial
- status: PENSAO-BENS passa de confirmado a premissa; DAA-RETIFICAR-SEM-ANTECIPACAO nasce premissa; as outras dez seguem confirmado, agora com norma ou ato da Cosit como fonte
- conteúdo que mudou: IPTU de anos anteriores pago em atraso (ALUG-IPTU); multa e juros que a fonte ainda deve (PAG-NAO-RETIDO); início do prazo de retificar (DAA-RETIFICAR-5-ANOS); prazo da EFD-Reinf (LUCRO-REINF); prêmio em bens e residente no exterior (PREMIO-DESEMPENHO); fim da vigência em 2025-12-31 (ISEN-DECLARAR)

## [2026-12-28] ingerir | Vinte e cinco fichas de soluções de consulta e correção do preço condicionado

- arquivos: 25 fichas em fontes/fichas/, rules/GCAP-PRECO-CONDICIONAL.md, index.md, RULE_MAP.md, catálogo e registro de captura
- fonte: conclusões das soluções já catalogadas e três novas da Cosit (350/2014, 82/2023 e 130/2024)
- classificação: Roberto Dias Duarte, como curador, em 2026-12-28; todas obrigam a Receita (IN RFB 2.058/2021, arts. 33 e 34), estão vigentes e interpretam a lei
- conteúdo que mudou: em GCAP-PRECO-CONDICIONAL, as parcelas do mesmo cumprimento se somam para achar a faixa, com abatimento do imposto pago; antes, a regra só falava em novo fato gerador
- sem ficha: Solução de Divergência Cosit 9/2012, só como apoio de PREMIO-DESEMPENHO

## [2026-12-28] ingerir | Dezoito fichas de decisões judiciais e atos da PGFN, e três regras novas

- arquivos: 18 fichas em fontes/fichas/, 3 regras novas, 19 regras alteradas, alcance.json, 3 conceitos, index.md, RULE_MAP.md, catálogo e registro de captura de 2026-12-28
- fonte: STF (ADI 4.927, 5.422, 5.583 e liminar nas ADIs 7912 e 7914; Temas 808 e 1174), STJ (Temas 250, 360, 361, 397, 1037, 1224 e 1226) e PGFN (Pareceres SEI 2634/2024, 3260/2024, 212/2025 e 1535/2026, Nota SEI 48/2018 e Ato Declaratório 5/2016)
- classificação: Roberto Dias Duarte, como curador, em 2026-12-28; 16 obrigam a Receita e estão vigentes, 1 é liminar provisória e 1 obriga só os tribunais
- regras novas: TRAB-ALIMENTACAO e TRAB-REINTEGRACAO (confirmado); GCAP-OPCAO-ACOES (premissa); ISEN-DOENCA-LAUDO passa de premissa a confirmado, com o Ato Declaratório PGFN 5/2016 como fonte
- conteúdo que mudou: a desapropriação sai de GCAP-FATO; as multas de 50% e 75% não se somam (PAG-MULTA-OFICIO); a contribuição extraordinária entra nos 12% (DED-PREVIDENCIA-COMPLEMENTAR); limite da estabilidade provisória (ISEN-RESCISAO); aviso da liminar em LUCRO-ATE-2025-SEM-RETENCAO, MINIMA-LUCRO-ATE-2025 e LUCRO-NRES-2026

## [2026-12-28] ingerir | Critério dos centavos

- arquivos: index.md, rules/PAG-QUOTAS.md, patterns/calcular-irrf-mensal.md, catálogo e registro de captura de 2026-12-28
- fonte: Perguntas e Respostas 2026, pergunta 639; Lei 9.069/1995, arts. 1º e 12; manual do eSocial S-1.3
- decisão: arredondar o valor final do imposto, meio centavo para cima, com a sobra na primeira quota (Roberto Dias Duarte, 2026-12-28, antes de lidas a Lei 9.069 e o manual do eSocial, que apontam para o corte); a divergência está em "Pontos que as normas lidas não resolvem", e a confirmação do critério diante dela está pendente

## [2026-12-28] lint | Conferência do que ainda pode mudar

- Liminar dos lucros de 2025: sem mudança
- Medida provisória das apostas: sem mudança
- Instrução da tributação mínima: sem mudança
- Instrução da declaração do exercício 2027: sem mudança
- fontes abertas pelo agente de IA; a pessoa que confirma cada resultado está na tabela do index.md

## [2026-12-28] ingerir | Alcance de dez regras, depois da revisão externa

- arquivos: alcance.json (9 famílias novas)
- conteúdo que mudou: regra cujo título nomeia dois rendimentos aparece para quem marca qualquer um deles; antes, a de criptoativos no País, por exemplo, ficava escondida de quem marcava só ganho de capital

## [2026-12-28] ingerir | Isenção dos 65 anos no cálculo mensal e outros acertos da revisão externa

- arquivos: rules/DED-MENSAL-LISTA.md, rules/ISEN-65-ANOS.md, rules/TRAB-PLR.md, rules/CLEAO-EXTERIOR.md e index.md
- fonte: Lei 9.250/1995, art. 4º, VI e § 2º; Lei 7.713/1988, art. 6º, XV; IN 1.500, art. 52; Perguntas e Respostas 2026, pergunta 018
- conteúdo que mudou: DED-MENSAL-LISTA dava a entender que o simplificado mensal substitui a isenção dos 65 anos, e ISEN-65-ANOS dizia o contrário; as duas agora dizem que não substitui, com a dúvida escrita no índice
- dúvida nova no índice: o redutor de 2026 na participação nos lucros, que TRAB-PLR já não aplicava

## [2026-12-28] lint | Conferências do que ainda pode mudar confirmadas pelo curador

- Liminar dos lucros de 2025: sem mudança, confirmado por Roberto Dias Duarte
- Medida provisória das apostas: sem mudança, confirmado por Roberto Dias Duarte
- Instrução da tributação mínima: sem mudança, confirmado por Roberto Dias Duarte
- Instrução da declaração do exercício 2027: sem mudança, confirmado por Roberto Dias Duarte
- como foi: o agente de IA abriu as fontes, e o curador confirmou os resultados que recebeu; as duas instruções foram procuradas pela ementa dos atos publicados de 10 a 28/12/2026
- centavos: o critério de arredondar fica mantido por Roberto Dias Duarte, depois de avisado de que a Lei 9.069/1995 e o manual do eSocial apontam para o corte

## [2026-12-28] ingerir | Quatro soluções da Cosit: multa de mora, Simples e isenção dos 180 dias

- arquivos: fontes/CATALOGO.md, quatro fichas em fontes/fichas/, rules/PAG-DENUNCIA-ESPONTANEA.md, rules/PAG-MULTA-MORA.md, rules/LUCRO-SIMPLES-2026.md, rules/LUCRO-SIMPLES-LIMITE.md, rules/GCAP-IMOVEL-180-DIAS.md, index.md e RULE_MAP.md
- fonte: primeira pesquisa de atos, de 2026-12-28, com a escolha de Roberto Dias Duarte
- fichas, todas "ato novo" → `administracao`, `vigente`, `interpreta`: SC-COSIT-244-2025, SC-COSIT-149-2026, SC-COSIT-174-2026 e SC-COSIT-192-2026; motivo: solução da Cosit obriga a Receita (IN RFB 2.058/2021, art. 33, I)
- erro corrigido: a base dizia que a denúncia espontânea só exclui a multa de mora desde 04/09/2026; a Cosit 149/2026 mostra que a exclusão já era reconhecida antes. A regra passou de `premissa` para `confirmado`, com vigência desde 2025-01-01
- regra renomeada: PAG-DENUNCIA-ESPONTANEA-2026 virou PAG-DENUNCIA-ESPONTANEA, e o arquivo antigo foi apagado com o OK do curador
- conflito fechado: denúncia espontânea e IN 1.500, art. 106; a multa vale para o imposto já declarado, e a exceção, para o não declarado
- conflito ampliado: LUCRO-SIMPLES-2026 agora declara a SC-COSIT-244-2025, e continua `premissa`
- dúvida nova no índice: o efeito da LC 236/2026 sobre o imposto já declarado e pago em atraso

## [2026-12-29] ingerir | Três soluções da Cosit e duas súmulas do CARF: pensão paga, despesa médica e 13º

- arquivos: fontes/CATALOGO.md, cinco fichas em fontes/fichas/, rules/DED-PENSAO-PAGA.md, rules/DED-SAUDE.md, rules/TRAB-13.md, rules/ISEN-RESCISAO.md, index.md e RULE_MAP.md
- fonte: primeira pesquisa de atos, de 2026-12-28, com a escolha de Roberto Dias Duarte
- fichas, todas "ato novo" → `administracao`, `vigente`, `interpreta`: SC-COSIT-131-2026, SC-COSIT-188-2026 e SC-COSIT-203-2026; motivo: solução da Cosit obriga a Receita (IN RFB 2.058/2021, art. 33, I)
- fichas, todas "ato novo" → `administracao`, `vigente`, `interpreta`: CARF-SUMULA-214 e CARF-SUMULA-221; motivo: a página do CARF as marca como vinculantes pela Portaria MF 1.785/2026, que não foi lida
- regra restringida: DED-PENSAO-PAGA dava a entender que todo acordo homologado permite deduzir; agora traz três pagamentos que não são dedutíveis e o ano da dedução dos atrasados
- casos acrescentados: despesa médica paga pelo cônjuge dependente, em DED-SAUDE; 13º sobre o aviso prévio indenizado, em TRAB-13 e ISEN-RESCISAO
- status: as quatro regras continuam `confirmado`, com a mesma `fonte`; os atos entram em `apoio`

## [2026-12-29] ingerir | Duas soluções da Cosit: multa da fonte que recolhe com atraso e imóvel rural como capital de empresa

- arquivos: fontes/CATALOGO.md, fontes/registro-captura-2026-12-29.txt, duas fichas em fontes/fichas/, rules/PAG-NAO-RETIDO.md, rules/GCAP-RURAL-TERRA-NUA.md, rules/GCAP-FATO.md, index.md e RULE_MAP.md
- fonte: segunda rodada da pesquisa de atos, curta, de 2026-12-29, com a escolha de Roberto Dias Duarte
- fichas, as duas "ato novo" → `administracao`, `vigente`, `interpreta`: SC-COSIT-120-2026 e SC-COSIT-183-2026; motivo: solução da Cosit obriga a Receita (IN RFB 2.058/2021, art. 33, I)
- casos acrescentados: recolhimento atrasado, mas inteiro, em PAG-NAO-RETIDO; imóvel rural entregue como capital, em GCAP-RURAL-TERRA-NUA; entrega de bens como capital, em GCAP-FATO, pela Lei 9.249/1995 e pela pergunta 604
- lido e não incluído: Parecer SEI 415/2024/MF, que a IN RFB 1.500/2014 já aplica
- status: as três regras continuam `confirmado`, com a mesma `fonte`

## [2026-12-29] ingerir | Previdência complementar: tabela comum e tabela regressiva

- arquivos: rules/APLIC-PREVIDENCIA-COMUM.md, rules/APLIC-PREVIDENCIA-REGRESSIVA.md, tabelas/2025-01-01/previdencia-regressiva.json, alcance.json, fontes/CATALOGO.md, fontes/registro-captura-2026-12-29.txt, quatro fichas em fontes/fichas/, concepts/aplicacoes-financeiras.md, rules/APLIC-DEFINITIVO.md, index.md e RULE_MAP.md
- fonte: segunda rodada da pesquisa de atos, curta, de 2026-12-29, com a escolha de Roberto Dias Duarte
- regras novas, as duas `confirmado`, pela Lei 11.053/2004: APLIC-PREVIDENCIA-COMUM e APLIC-PREVIDENCIA-REGRESSIVA; a base passa de 242 para 244 regras, nas mesmas 21 famílias
- fichas, as quatro "ato novo" → `administracao`, `vigente`, `interpreta`: SC-COSIT-51-2026, SC-COSIT-116-2026, SC-COSIT-156-2026 e SC-COSIT-172-2026; motivo: solução da Cosit obriga a Receita (IN RFB 2.058/2021, art. 33, I)
- alcance: família APLIC-PREVIDENCIA, para "aplicacoes" e "outros"
- lacuna fechada: a previdência complementar com tabela regressiva saiu de "O que este domínio NÃO cobre"

## [2026-12-29] lint | Conferência do que ainda pode mudar, refeita

- Liminar dos lucros de 2025: sem mudança; conferido por Roberto Dias Duarte, que abriu os dois andamentos no site do STF
- Medida provisória das apostas: sem mudança; o prazo final, 04/03/2027, entrou no resultado; confirmado por Roberto Dias Duarte
- Instrução da tributação mínima: sem mudança; confirmado por Roberto Dias Duarte
- Instrução da declaração do exercício 2027: sem mudança; confirmado por Roberto Dias Duarte
- o agente de IA abriu as outras três fontes; Roberto Dias Duarte confirmou os resultados

## [2026-12-29] ingerir | Duas regras acertadas pela revisão externa

- TRAB-VERBAS-FORA: a verba não tributada não é retida nem tributada, mas é informada na declaração como isenta; o texto antigo a deixava fora da declaração
- PAG-QUOTAS: imposto abaixo de R$ 100,00 é uma quota só; a conta do número máximo dava zero abaixo de R$ 50,00; o título dizia Selic desde a segunda quota, e ela começa na terceira

## [2026-12-29] ingerir | Releitura da base inteira, com uma regra corrigida

- NRES-PAIS-FAVORECIDO: o limite passa de 20% para 17% (Lei 9.430, art. 24, na redação da Lei 14.596/2023), com o critério do país que esconde os donos e a divergência entre as fontes no índice; decisão de Roberto Dias Duarte
- DED-MENSAL-LISTA: a previdência complementar também sai da base mensal do aposentado e do pensionista, quando a fonte a desconta e recolhe
- EXT-CAMBIO e PREMIO-BENS: apontam para a regra certa do câmbio do carnê-leão e do prêmio por desempenho
- conceitos, receitas e consulta rápida: trechos que contradiziam ou omitiam a regra, como o lucro até 2025, que precisa ser pago até 2028

## [2026-12-29] ingerir | Duas regras para períodos que estavam sem regra

- APLIC-CRIPTO-INFORMAR-ATE-2026-JUN: até junho de 2026, o limite para informar é de R$ 30.000,00 no mês (IN RFB 1.888/2019); a base só tinha a regra de julho em diante
- DED-PRONON-PRONAS-2026: a pessoa física não deduz desde 2026 (Lei 12.715, art. 4º, na redação da Lei 15.513/2026); a dúvida sai do índice
- NRES-PAIS-FAVORECIDO: a IN RFB 2.265/2025 foi lida e confirma os 17%; a regra não muda
- a base passa de 244 para 246 regras, nas mesmas 21 famílias; decisão de Roberto Dias Duarte

## [2026-12-29] ingerir | Alcance da regra de quem sai do país sem comunicar

- arquivos: alcance.json (1 família nova, dentro do prefixo SAIDA)
- SAIDA-SEM-COMUNICAR: passa a valer também para o projeto marcado só como residente, porque quem sai sem avisar segue tributado como residente por 12 meses; o texto da regra não muda
- as outras regras SAIDA continuam só para a saída definitiva; decisão de Roberto Dias Duarte
