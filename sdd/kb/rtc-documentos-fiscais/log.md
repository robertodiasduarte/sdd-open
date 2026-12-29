# Log — Documentos fiscais eletrônicos na reforma tributária do consumo

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. Nada se apaga ou
> reescreve aqui; uma correção é uma entrada nova. As últimas 5: `grep '^## \[' log.md | tail -5`.

## [2026-12-19] criar | Documentos fiscais da reforma — primeira escrita, a partir das NTs e tabelas oficiais vigentes

- arquivos: index.md, quick-reference.md, 10 conceitos, 5 receitas, 43 regras em rules/, 3 tabelas em tabelas/, fontes/CATALOGO.md, fontes/registro-captura-2026-12-19.txt, RULE_MAP.md
- fonte: NT 2025.002 v1.61, IT 2025.002 v1.71 e planilhas cClassTrib e cCredPres, NT 2026.011, 2026.013, 2026.006 e 2026.005, IT 2026.004 e tabelas do IS, NT CT-e 2026.004, NT BP-e 2026.004 e 2026.006, NT 009, Anexo VI e NT 011 da NFS-e com os comunicados do CGNFS-e, Atos Conjuntos 4, 7, 8 e 12, Lei 15.588 e Dec. 12.955
- conflitos abertos: 4 com regra afetada e 8 sem regra própria, listados no index
- decisões: domínio separado da lei (rtc-legislacao); lista inteira; NFS-e só com o confirmado na fonte oficial; base de setembro usada só como roteiro; destaque para validação e rejeição; base pendente de revisão do profissional

---

## [2026-12-20] adotar | Base trazida para o SDD Open, que passa a ser a base mãe (F87 s1)

- fonte: a mesma base da plataforma RDD no commit b98450404, data-base 2026-12-19, sem mudança de conteúdo tributário
- arquivos: todos; alcance.json novo (família de regra por prefixo do id → regimes e documentos, com o motivo de cada restrição)
- decisões: o domínio da lei passou a se chamar rtc-legislacao; o nome antigo foi trocado em todo o texto, inclusive nas entradas anteriores deste log, menos em fontes/registro-captura-2026-12-19.txt, que fica idêntico ao original porque o catálogo confere o SHA-256 dele; base continua pendente de revisão do profissional

## [2026-12-20] revisar | NFSE-SIMPLES-EMISSOR-NACIONAL: "Emissor Nacional (Web ou API)" (F87 s2)

- fonte: NFSE-NOT-20261029-SN, relida em 2026-12-20: "devem emitir a NFS-e exclusivamente pelo Emissor Nacional (Web ou API)."
- arquivos: rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md (só o texto de "O que a regra diz")
- decisões: sem "(Web ou API)", a regra lia como se a emissão pela API do Ambiente Nacional ficasse de fora e a revisão acusaria divergência em todo DEFINE que emite por API; decisão de Roberto Dias Duarte, 2026-12-20; vigência, título e status não mudam

## [2026-12-23] ingerir | NFSE-SIMPLES-EMISSOR-NACIONAL: correção do verbo da entrada de 2026-12-20 (F87 s4)

- fonte: a mesma da entrada de 2026-12-20 (NFSE-NOT-20261029-SN); nenhum texto de regra mudou nesta entrada
- arquivos: rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md
- decisões: a entrada de 2026-12-20 registrou como `revisar` uma edição do texto da regra; pelo protocolo da sdd-kb, editar é `ingerir`, e `revisar` fica para a revisão do profissional. A entrada antiga fica como está (o log só cresce) e esta a corrige: a regra volta para "Alterado desde a última revisão" até a revisão do contador, na primeira atualização real depois da s4; decisão de Roberto Dias Duarte, 2026-12-23

## [2026-12-23] ingerir | Alerta do adiamento para 01/03/2027 e catálogo das fontes da NF-e lidas em 23/12

- fonte: COM-RFB-CGIBS-20261223-ADIAMENTO (comunicado RFB/CGIBS de 23/12/2026); NT-2026.007-V1.11, NT-2026.008-V1.02, NT-2026.009-V1.00, NT-2026.010-V1.10, IT-2026.001-V1.01, IT-2026.002-V1.00, TAB-ALIQCBS-V1.00 e IT-2026.003-V1.00 (só catalogadas)
- arquivos: fontes/CATALOGO.md, fontes/registro-captura-2026-12-23.txt (novo), index.md (alerta no topo e conflito), rules/NFE-PISCOFINS-DISPENSADO-2027.md, rules/IS-NFE-CAMPOS-2027-02-02.md, rules/IS-FUMIGENOS-BASE-15-VAREJO.md, rules/DFE-OBRIG-SIMPLES-NACIONAL.md (só conflito_com e uma nota de alerta; vigência, título e status não mudam)
- conflitos abertos: 1 novo (adiamento para 01/03/2027 × as datas das NTs), com 4 regras afetadas
- decisões: o lote da NF-e (plano em sdd/reports/ATUALIZACAO_BASES_RTC_2026-12-23/PLANO.md) parou depois do catálogo: as NTs serão ajustadas "nos próximos dias", segundo o comunicado; nenhuma regra nova foi gravada; decisão de Roberto Dias Duarte, 2026-12-23

## [2026-12-24] ingerir | Alerta do adiamento: o referendo do STF foi para o plenário presencial

- fonte: notícias de 22 e 23/12/2026 (STF Notícias sobre a sessão extraordinária; CNN Brasil, Assertif e outras sobre o destaque); fonte secundária, sem entrada no catálogo; a decisão não foi lida em fonte primária
- arquivos: index.md (uma linha no alerta de vigência)
- conflitos abertos: nenhum novo; o conflito do adiamento continua aberto
- decisões: acrescentar ao alerta que o referendo foi ao plenário presencial, sem data, e seguir esperando as NTs ajustadas e a decisão do STF; decisão de Roberto Dias Duarte, 2026-12-24

## [2026-12-24] ingerir | Ajustes do alerta do adiamento pela revisão externa por modelo

- fonte: COM-RFB-CGIBS-20261223-ADIAMENTO (o mesmo texto, SHA-256 do texto já catalogado); as listas do portal da NF-e e do CT-e de 24/12/2026, só para os documentos pendentes
- revisão externa por modelo: Codex CLI com openai/gpt-6.1-sol pela OpenRouter, em 24/12/2026, sobre o diff desde a v2.71.2 e o texto do comunicado; veredito "aprovar com ajustes", 12 achados; é revisão de fidelidade às fontes, não revisão de contador: a base mãe segue PENDENTE DE REVISÃO, e cada contador que a usa revisa a sua cópia e a ajusta à sua interpretação
- arquivos: index.md (alerta do topo, conflito e a linha Curadoria: a base é interpretação primária de curadoria prévia, e o contador que a usa a ajusta), fontes/CATALOGO.md, fontes/registro-captura-2026-12-23.txt, as notas "Alerta (2026-12-23)" das 4 regras afetadas
- conflitos abertos: nenhum novo; o do adiamento passa a ter 4 regras
- decisões: o alerta diz "incidência e cobrança", o teste sem incidência ou recolhimento, os redutores, o Simples "puro", o destaque do IS só a partir de 01/03/2027 e o Programa de Conformidade; o número das ações e a data da homologação saem da atribuição ao comunicado (vêm das notícias); a origem da data de 02/02/2027 do IS é a Lei 15.588, art. 40, III, e as regras afetadas têm fontes legais, normativas e técnicas, não só NTs (corrige a entrada de 2026-12-23); decisão de Roberto Dias Duarte, 2026-12-24

## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- pesquisa de 2026-12-28, com o sim de Roberto Dias Duarte: normas (só a Resolução CGSN 191), soluções de consulta no Diário Oficial e orientação oficial; não abriram: STF (ADIs 8.053 e 8.071) e o sítio de normas da Receita; não procurados: IBS no CGIBS e decisões administrativas
- arquivos: concepts/cronograma-de-obrigatoriedade-por-documento.md, concepts/outros-documentos-cte-nfse-bpe.md, fontes/CATALOGO.md, fontes/registro-captura-2026-12-29.txt, index.md, patterns/localizar-nota-tecnica-vigente.md, rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md, rules/NFSE-LEIAUTE-NT009-PRODUCAO.md, rules/NFSE-SEM-REJEICAO-IBSCBS-ADN.md, rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md
- mudança `NFSE-NOT-20261029-LEIAUTE`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: NFSE-NOT-20261029-LEIAUTE; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `NFSE-NOT-20261029-SN`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: NFSE-NOT-20261029-SN; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `NFSE-NOT-20261208-REL`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: NFSE-NOT-20261208-REL; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `COM-RFB-CGIBS-20261223-ADIAMENTO`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: COM-RFB-CGIBS-20261223-ADIAMENTO; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é notícia ou comunicado de órgão público, não documento técnico (sustenta no máximo premissa)
- mudança `NFSE-PAG-DOCATUAL`: antes: modificada em 18/12/2026, origem https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/documentacao-atual, lida em 2026-12-19, SHA-256 b45d0ea438f85bb014a9b1f8b8a26133cec0d8f72d80e4af1e9ac8ffe4a72fb2; depois: modificada em 24/12/2026, origem a mesma, lida em 2026-12-29, SHA-256 369c965cbedcc443da09557a4f26b3190c4332638f5562c73ea17e6524b6beaf; fonte: NFSE-PAG-DOCATUAL; data: 2026-12-29; por: agente de IA, para cumprir a escolha de Roberto Dias Duarte de usar a página oficial; motivo: a regra do leiaute passa a se apoiar no texto desta versão
- mudança `RES-CGSN-191-2026`: antes: fora do catálogo; depois: linha nova, ato-normativo; fonte: Diário Oficial da União de 10/08/2026; data: 2026-12-28; por: Roberto Dias Duarte; motivo: é a norma que obriga o Emissor Nacional
- mudança `NFSE-FAQ-20261124`: antes: fora do catálogo; depois: linha nova, orientacao-oficial; fonte: portal da NFS-e; data: 2026-12-28; por: Roberto Dias Duarte; motivo: traz a data de 31/12/2026, que a base dizia não ter fonte oficial
- mudança `RFB-CGIBS-20260806-VALIDACOES`: antes: fora do catálogo; depois: linha nova, orientacao-oficial; fonte: sítio do CGIBS; data: 2026-12-28; por: Roberto Dias Duarte; motivo: explica, em texto simples, o adiamento das validações da NF-e
- mudança `AGU-NOT-20261221`: antes: fora do catálogo; depois: linha nova, orientacao-oficial; fonte: sítio da AGU; data: 2026-12-28; por: Roberto Dias Duarte; motivo: dá o número das ações, a data e os efeitos da homologação, antes só na imprensa
- mudança `NFSE-SIMPLES-EMISSOR-NACIONAL`: antes: confirmado, fonte NFSE-NOT-20261029-SN; depois: confirmado, fonte RES-CGSN-191-2026, com 3 apoios e a vedação para operação só com ICMS; fonte: RES-CGSN-191-2026, art. 1º e art. 3º, I; data: 2026-12-28; por: Roberto Dias Duarte; motivo: regra confirmada se apoiava só em notícia, e a norma existe
- mudança `NFSE-LEIAUTE-NT009-PRODUCAO`: antes: confirmado, fonte NFSE-NOT-20261208-REL; depois: confirmado, fonte NFSE-PAG-DOCATUAL, apoio na notícia, que dá o dia; fonte: NFSE-PAG-DOCATUAL, texto de abertura; data: 2026-12-28; por: Roberto Dias Duarte; motivo: regra confirmada se apoiava só em notícia, e a página oficial confirma os dois leiautes
- mudança `NFSE-SEM-REJEICAO-IBSCBS-ADN`: antes: premissa, negava fonte oficial para 31/12/2026; depois: premissa, com a data, a desconformidade, a sanção e nova conferência em 01/01/2027; fonte: NFSE-FAQ-20261124, pergunta 15.1; data: 2026-12-28; por: Roberto Dias Duarte; motivo: a data está em fonte oficial
- mudança `NFE-UB12-10-PRODUCAO-SEM-REJEICAO`: antes: confirmado, sem apoio; depois: confirmado, com o apoio RFB-CGIBS-20260806-VALIDACOES e o alcance (Regime Normal); fonte: RFB-CGIBS-20260806-VALIDACOES; NT-2025.002-V1.61, p. 8; data: 2026-12-29; por: Roberto Dias Duarte; motivo: o aluno ganha a explicação conjunta dos dois órgãos, e o Simples tem outra data
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO
