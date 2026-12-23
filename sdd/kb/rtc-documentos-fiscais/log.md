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
