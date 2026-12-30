# Log — Instrumentos financeiros

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. As últimas 5:
> `grep '^## \[' log.md | tail -5`.

## [2026-12-17] criar | Instrumentos financeiros — primeira escrita

- arquivos: index.md, quick-reference.md, 3 conceitos, 4 receitas, 47 regras, fontes/CATALOGO.md, RULE_MAP.md
- fonte: cópias do CFC das NBC TG 39, 40, 46, 47 e 48; Revisões NBC 31 e 33; CPC 39, 40, 46 e 48
- conflitos: item 63 da NBC TG 47, eliminado no Brasil e ainda citado na NBC TG 48
- pendente: ler a Revisão NBC 24 e localizar o texto do item B3.1.2A da NBC TG 48

## [2026-12-17] ingerir | Ligação com a base de grupos e investimentos

- arquivos: index.md
- mudança: só o link

## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- pesquisa de 2026-12-28, com o sim de Roberto Dias Duarte: normas e orientação oficial do CFC no Diário Oficial, desde 17/12/2026, e as NBC TG 12, 36 e 40; não procurados: soluções de consulta, decisões judiciais e decisões administrativas
- arquivos: fontes/CATALOGO.md, index.md, quick-reference.md, rules/TG40-25-VALOR-JUSTO.md, rules/TG40-30A-ENERGIA-DA-NATUREZA.md
- mudança `NBCTG40R3`: antes: NBC TG 40 (R3) — Instrumentos Financeiros: Evidenciação, cópia sem as Revisões NBC 13, 22 e 33, origem https://web.archive.org/web/20250526211806/https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG40(R3).pdf, lida em 2026-12-17, SHA-256 5fcae94833aac6ef4e6f091fd6ddb453a39e651f5686af1f1e64e4670eb30a39; depois: NBC TG 40 (R3) — Instrumentos Financeiros: Evidenciação, cópia com a Revisão NBC 33 e sem as Revisões NBC 13 e 22, origem https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG40(R3).pdf, lida em 2026-12-29, SHA-256 a7f406f194871ae9a64f564c58766be312facf4dea504fc514a78840ffbbbc58; fonte: servidor de documentos do CFC; data: 2026-12-28; por: Roberto Dias Duarte; motivo: a cópia antiga não tinha a Revisão NBC 33, e o robô mensal repetia o aviso
- mudança `TG40-30A-ENERGIA-DA-NATUREZA`: antes: não existia; a base dizia que o assunto não foi lido; depois: regra nova, confirmado, de 2026-01-01; fonte: NBCTG40R3, itens 5B a 5D, 30A a 30C e 44OO; data: 2026-12-28; por: Roberto Dias Duarte; motivo: exigência nova da Revisão NBC 33, em vigor em 2026
- mudança `TG40-25-VALOR-JUSTO`: antes: só citava a dispensa por aproximação razoável; depois: traz também as dispensas do item 29(c) e (d); fonte: NBCTG40R3, item 29; data: 2026-12-29; por: Roberto Dias Duarte; motivo: o contador divulgaria sem precisar o valor justo do passivo de arrendamento
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO

## [2026-12-30] ingerir | Acertos da F107 (s1)

- fontes relidas: Revisão NBC 31, no CFC e no Diário Oficial; NBC TG 26 e 40, no CFC
- arquivos: fontes/CATALOGO.md, index.md, rules/TG40-14-GARANTIA-E-ATRASO.md, rules/TG40-19A-OPCAO-DE-VENDA.md, rules/TG40-25-VALOR-JUSTO.md, rules/TG40-35F-PERDA-ESPERADA.md, rules/TG40-42D-TRANSFERENCIA.md, rules/TG40-7-SIGNIFICANCIA.md
- mudança `TG40-7-SIGNIFICANCIA`: antes: dizia que a Revisão NBC 31 reescreve os itens 8 e 20; depois: diz que muda só a frase inicial deles e que a lista do que informar não muda; fonte: REVNBC31, alteração 5, itens 8 e 20 da NBC TG 40; data: 2026-12-29; por: Roberto Dias Duarte; motivo: "reescreve" fazia parecer que a nota inteira mudaria em 2027
- mudança `TG40-25-VALOR-JUSTO`: antes: dispensava "em certos casos" o contrato com participação discricionária; depois: diz qual é o caso (valor justo sem medida confiável) e que a nota traz as informações do item 30; fonte: NBCTG40R3, itens 29(c) e 30; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a dispensa tem condição e pede outra nota no lugar
- mudança `TG40-14-GARANTIA-E-ATRASO`: antes: só tratava da dívida do item 18; depois: traz também a outra cláusula descumprida que permite cobrança antecipada; fonte: NBCTG40R3, item 19; data: 2026-12-29; por: Roberto Dias Duarte; motivo: faltava uma nota obrigatória
- mudança `TG40-35F-PERDA-ESPERADA`: antes: só falava da matriz do modelo simplificado; depois: diz que, nos demais casos, a exposição é aberta por grau de risco; fonte: NBCTG40R3, item 35M; data: 2026-12-29; por: Roberto Dias Duarte; motivo: faltava uma nota obrigatória
- mudança `TG40-42D-TRANSFERENCIA`: antes: trazia natureza, riscos, relação com o passivo e valores; depois: traz também as restrições de uso, o quadro de valor justo e o envolvimento contínuo; fonte: NBCTG40R3, itens 42A, 42B, 42D e 42E; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a nota de recebíveis cedidos ficava incompleta
- mudança `TG40-19A-OPCAO-DE-VENDA`: antes: não existia; depois: regra nova, confirmado, de 2027-01-01; fonte: REVNBC31, alteração 5, itens 19A, 19B e 44KK da NBC TG 40; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a partir de 2027 a exigência passa da NBC TG 26 para a NBC TG 40
- mudança `REVNBC31`: antes: origem https://www.legisweb.com.br/legislacao/?id=488309, lida em 2026-12-17, SHA-256 e0ba218e11a73f97f622dd3f16377b582ecf3efecee066301724244983f89a1e; depois: origem https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf, lida em 2026-12-30, SHA-256 9f663ae3959e35b508f85d831c00fdd0705a8ec05f8db3fb58e7dd2b09d1921c; fonte: servidor de documentos do CFC e Diário Oficial da União; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a fonte oficial substitui o site privado e entra na conferência mensal
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO
