# Log — Reforma tributária do consumo: CBS, IBS e Imposto Seletivo

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. Nada se apaga ou
> reescreve aqui; uma correção é uma entrada nova. As últimas 5: `grep '^## \[' log.md | tail -5`.

## [2026-12-19] criar | Reforma tributária do consumo — primeira escrita, reconferida contra as fontes oficiais

- arquivos: index.md, quick-reference.md, 14 conceitos, 4 receitas, 47 regras em rules/, fontes/CATALOGO.md, fontes/registro-captura-2026-12-19.txt, RULE_MAP.md
- fonte: EC 132, EC 143, CF compilada, LC 214 compilada, LC 227, MP 1.399, Dec. 12.955 e 13.194, Res. CGIBS 6, 13 e 23, páginas e manual da Receita sobre Plataforma CBS e RAD; base de setembro de 2026 usada só como roteiro
- conflitos abertos: 7 com regra afetada e 13 sem regra própria, listados no index
- decisões: dois domínios (este, da lei, e rtc-documentos-fiscais, a seguir); destaque pedido para apuração assistida, RAD, split payment, compliance e regimes especiais; base pendente de revisão do profissional

## [2026-12-19] ingerir | Atualizações publicadas até 19/12/2026, achadas na internet e conferidas no texto oficial

- fonte: Lei 15.588/2026 (IS, reproduz a MP 1.399), LC 239 e 242/2026, Dec. 13.075 e 13.133/2026, Res. do Senado 61/2026 (cópia do DOU), Atos Conjuntos RFB/CGIBS 4, 6, 7, 8, 10, 12, 15, 17 e 18, página de resoluções do CGIBS, NT 2026.006
- regras novas: IS-ALIQ-2027-LEI15588, TRANS-CBS-REF-2027, RECOLHIMENTO-TRANSITORIO-2027, DISPENSA-CNPJ-NANO-PRODUTOR-TAC-2028, AEREO-ALIQ-EMISSAO-BILHETE, RESIDUOS-CRED-PRES-CBS-2027; IS-ALIQ-2027-MP1399 encerrada em 2026-12-15
- arquivos: imposto-seletivo, cronograma-de-transicao, mapa-das-normas, apuracao-assistida-e-rad, compliance, regimes (específicos, diferenciados, especiais), ZFM, split-payment, receita do Simples, index, quick-reference, catálogo e registro de captura
- decisões: datas de publicação das Res. CGIBS 6, 13 e 23 confirmadas na página oficial; notas técnicas novas ficam para o domínio rtc-documentos-fiscais

---

> **Formato de cada entrada:** `## [AAAA-MM-DD] <operação> | <título>`, com `<operação>` ∈ `criar`, `adotar`,
> `ingerir`, `arquivar`, `revisar`, `lint`; abaixo, de 1 a 5 linhas: arquivos tocados, fonte, conflitos abertos,
> decisões. O título fica numa linha só, sem quebra de linha e sem `## [` dentro dele, mesmo quando vem do título de uma
> fonte. O `validate_kb.py` confere o formato e que as datas nunca descem.

## [2026-12-20] adotar | Base trazida para o SDD Open, que passa a ser a base mãe (F87 s1)

- fonte: a mesma base da plataforma RDD no commit b98450404, data-base 2026-12-19, sem mudança de conteúdo tributário
- arquivos: todos; alcance.json novo (família de regra por prefixo do id → regimes e documentos, com o motivo de cada restrição)
- decisões: o domínio da lei passou a se chamar rtc-legislacao; o nome antigo foi trocado em todo o texto, inclusive nas entradas anteriores deste log, menos em fontes/registro-captura-2026-12-19.txt, que fica idêntico ao original porque o catálogo confere o SHA-256 dele; base continua pendente de revisão do profissional

## [2026-12-23] ingerir | Alerta do adiamento para 01/03/2027 (comunicado RFB/CGIBS de 23/12/2026)

- fonte: COM-RFB-CGIBS-20261223-ADIAMENTO (comunicado, catalogado como ato-tecnico, como as notícias oficiais da NFS-e)
- arquivos: fontes/CATALOGO.md, fontes/registro-captura-2026-12-23.txt (novo), index.md (alerta no topo e conflito), rules/TRANS-CBS-2027.md, rules/TRANS-CBS-REF-2027.md, rules/TRANS-IBS-2027.md, rules/TRANS-PISCOFINS-EXT-2027.md, rules/TRANS-IPI-ZERO-2027.md, rules/IS-ALIQ-2027-LEI15588.md, rules/IS-INICIO-EFEITO-ALIQUOTAS.md, rules/CASHBACK-CBS-2027.md, rules/RECOLHIMENTO-TRANSITORIO-2027.md (só conflito_com e uma nota de alerta; vigência, título e status não mudam)
- conflitos abertos: 1 novo (adiamento para 01/03/2027 × as datas das fontes normativas), com 9 regras afetadas
- decisões: o comunicado entra como alerta, sem trocar datas; a base espera o Ato Conjunto 27, os atos ajustados e o referendo do Plenário para retomar a atualização; decisão de Roberto Dias Duarte, 2026-12-23

## [2026-12-24] ingerir | Alerta do adiamento: o referendo do STF foi para o plenário presencial

- fonte: notícias de 22 e 23/12/2026 (STF Notícias sobre a sessão extraordinária; CNN Brasil, Assertif e outras sobre o destaque); fonte secundária, sem entrada no catálogo; a decisão não foi lida em fonte primária
- arquivos: index.md (uma linha no alerta de vigência)
- conflitos abertos: nenhum novo; o conflito do adiamento continua aberto
- decisões: acrescentar ao alerta que o referendo foi ao plenário presencial, sem data, e seguir esperando as NTs ajustadas e a decisão do STF; decisão de Roberto Dias Duarte, 2026-12-24

## [2026-12-24] ingerir | Ajustes do alerta do adiamento pela revisão externa por modelo

- fonte: COM-RFB-CGIBS-20261223-ADIAMENTO (o mesmo texto, SHA-256 do texto já catalogado); as listas do portal da NF-e e do CT-e de 24/12/2026, só para os documentos pendentes
- revisão externa por modelo: Codex CLI com openai/gpt-6.1-sol pela OpenRouter, em 24/12/2026, sobre o diff desde a v2.71.2 e o texto do comunicado; veredito "aprovar com ajustes", 12 achados; é revisão de fidelidade às fontes, não revisão de contador: a base mãe segue PENDENTE DE REVISÃO, e cada contador que a usa revisa a sua cópia e a ajusta à sua interpretação
- arquivos: index.md (alerta do topo, conflito e a linha Curadoria: a base é interpretação primária de curadoria prévia, e o contador que a usa a ajusta), fontes/CATALOGO.md, fontes/registro-captura-2026-12-23.txt, rules/DFE-PF-NANO-TAC-2027.md (marca nova), as notas "Alerta (2026-12-23)" das 10 regras afetadas
- conflitos abertos: nenhum novo; o do adiamento passa a ter 10 regras
- decisões: o alerta diz "incidência e cobrança", o teste sem incidência ou recolhimento, os redutores, o Simples "puro", o destaque do IS só a partir de 01/03/2027 e o Programa de Conformidade; o número das ações e a data da homologação saem da atribuição ao comunicado (vêm das notícias); a origem da data de 02/02/2027 do IS é a Lei 15.588, art. 40, III, e as regras afetadas têm fontes legais, normativas e técnicas, não só NTs (corrige a entrada de 2026-12-23); decisão de Roberto Dias Duarte, 2026-12-24

## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- pesquisa de 2026-12-28, com o sim de Roberto Dias Duarte: normas (só a Resolução CGSN 191), soluções de consulta no Diário Oficial e orientação oficial; não abriram: STF (ADIs 8.053 e 8.071) e o sítio de normas da Receita; não procurados: IBS no CGIBS e decisões administrativas
- arquivos: concepts/apuracao-assistida-e-rad.md, fontes/CATALOGO.md, fontes/registro-captura-2026-12-29.txt, index.md, patterns/orientar-simples-nacional-regime-regular.md, rules/SIMPLES-OPCAO-REGULAR.md
- mudança `COM-RFB-CGIBS-20261223-ADIAMENTO`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: COM-RFB-CGIBS-20261223-ADIAMENTO; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `RFB-NOTICIA-RAD-2026-11`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: RFB-NOTICIA-RAD-2026-11; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `MF-NOTICIA-RAD-2026-11`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: MF-NOTICIA-RAD-2026-11; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `RFB-NOTICIA-APIS-2026-11`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: RFB-NOTICIA-APIS-2026-11; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `RFB-NOTICIA-APIS-2026-12`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: RFB-NOTICIA-APIS-2026-12; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `AGU-NOT-20261221`: antes: fora do catálogo; depois: linha nova, orientacao-oficial; fonte: sítio da AGU; data: 2026-12-28; por: Roberto Dias Duarte; motivo: dá o número das ações, a data e os efeitos da homologação, antes só na imprensa
- mudança `RFB-MANUAL-SN-REGULAR-20260901`: antes: fora do catálogo; depois: linha nova, ato-tecnico (é manual); fonte: Portal do Simples Nacional; data: 2026-12-28; por: Roberto Dias Duarte; motivo: traz os prazos de opção e de cancelamento de 2026
- mudança `SIMPLES-OPCAO-REGULAR`: antes: confirmado, dizia que o prazo de 2026 não foi conferido; depois: confirmado, com os dois prazos, o apoio no manual e o aviso de que ele é anterior ao adiamento; fonte: RFB-MANUAL-SN-REGULAR-20260901; data: 2026-12-28; por: Roberto Dias Duarte; motivo: o manual oficial traz os prazos
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO
