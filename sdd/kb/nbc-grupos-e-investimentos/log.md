# Log — Grupos e investimentos

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. As últimas 5:
> `grep '^## \[' log.md | tail -5`.

## [2026-12-17] criar | Grupos e investimentos — primeira escrita

- arquivos: index.md, quick-reference.md, 3 conceitos, 4 receitas, 64 regras, fontes/CATALOGO.md, RULE_MAP.md
- fonte: cópias do CFC das NBC TG 02, 15, 18, 19, 35, 36 e 45 e da ITG 09; Revisões NBC 31 e 33; CPCs correspondentes
- conflitos: prazo entre balanços (NBC TG 18 e 36) e teste de perda em coligada (NBC TG 18 e ITG 09)
- pendente: ler a Revisão NBC 24 e a NBC TG 43; confirmar as datas de efeito das Revisões NBC 04 e 26

## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- pesquisa de 2026-12-28, com o sim de Roberto Dias Duarte: normas e orientação oficial do CFC no Diário Oficial, desde 17/12/2026, e as NBC TG 12, 36 e 40; não procurados: soluções de consulta, decisões judiciais e decisões administrativas
- arquivos: fontes/CATALOGO.md, index.md, rules/TG36-31-ENTIDADE-DE-INVESTIMENTO.md, rules/TG36-4-DISPENSA.md
- mudança `NBCTG36R3`: antes: NBC TG 36 (R3) — Demonstrações Consolidadas, cópia sem a Revisão NBC 33, origem https://web.archive.org/web/20250620054406/https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG36(R3).pdf, lida em 2026-12-17, SHA-256 64367e603fbf90ac94c5e52f9f1080e5bd6933691264e81806134220772cfd37; depois: NBC TG 36 (R3) — Demonstrações Consolidadas, cópia com a Revisão NBC 33, origem https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG36(R3).pdf, lida em 2026-12-29, SHA-256 fea88706e977b9330a84b22bc9ac44aeb524a63ba4c83ef56caf090a5121729e; fonte: servidor de documentos do CFC; data: 2026-12-28; por: Roberto Dias Duarte; motivo: a cópia antiga não tinha a Revisão NBC 33, e o robô mensal repetia o aviso
- mudança `TG36-4-DISPENSA`: antes: faltavam a exceção da entidade de investimento, a permissão legal, a condição do registro em regulador e a controladora acima que mede as controladas ao valor justo, e os sócios eram "avisados"; depois: traz as quatro, e os sócios são "consultados"; fonte: NBCTG36R3, itens 4(a) e 4B a 4D; data: 2026-12-29; por: Roberto Dias Duarte; motivo: empresa em registro para oferta pública pareceria dispensada, e quem tem acima uma entidade de investimento pareceria obrigado a consolidar
- mudança `TG36-31-ENTIDADE-DE-INVESTIMENTO`: antes: a exceção valia para toda controlada prestadora de serviços; depois: só para a que não é entidade de investimento; fonte: NBCTG36R3, itens 32 e B85E; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a redação seguia o texto de 2014, já alterado
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO

## [2026-12-30] ingerir | Acertos da F107 (s1)

- fontes relidas: Revisão NBC 31, no CFC e no Diário Oficial; NBC TG 36, no CFC
- arquivos: fontes/CATALOGO.md, index.md, rules/TG36-20-PERIODO.md, rules/TG36-4-DISPENSA.md, rules/TG36-7-CONTROLE.md, rules/TG36-B35-MAIORIA.md
- mudança `TG36-20-PERIODO`: antes: o exemplo dizia "comprou em outubro"; depois: o exemplo dá o dia do controle e o fim do exercício; fonte: NBCTG36R3, itens 20 e B88; data: 2026-12-29; por: Roberto Dias Duarte; motivo: o que vale é a data do controle, e só com o dia 1º o trimestre fecha
- mudança `TG36-4-DISPENSA`: antes: dizia "que mede todas as controladas" e "consolidadas em IFRS", e não citava os planos de benefícios a empregados; depois: diz "obrigada a medir" e "como editadas pelo IASB", e avisa que a norma não se aplica a esses planos; fonte: NBCTG36R3, itens 4(a), 4A e 4B; data: 2026-12-30; por: Roberto Dias Duarte; motivo: a exceção é da entidade obrigada a medir, não da que escolhe, e o item 4A tira os planos
- mudança `TG36-7-CONTROLE`: antes: dizia que o agente não controla, sem dizer como saber; depois: traz os 4 fatores do item B60 e o agente de fato; fonte: NBCTG36R3, itens B58 e B60; data: 2026-12-29; por: Roberto Dias Duarte; motivo: evita conclusão apressada
- mudança `TG36-B35-MAIORIA`: antes: citava votos potenciais sem condição; depois: só os que possam ser exercidos de fato; fonte: NBCTG36R3, item B47; data: 2026-12-29; por: Roberto Dias Duarte; motivo: evita contar opção sem efeito
- mudança `REVNBC31`: antes: origem https://www.legisweb.com.br/legislacao/?id=488309, lida em 2026-12-17, SHA-256 e0ba218e11a73f97f622dd3f16377b582ecf3efecee066301724244983f89a1e; depois: origem https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf, lida em 2026-12-30, SHA-256 9f663ae3959e35b508f85d831c00fdd0705a8ec05f8db3fb58e7dd2b09d1921c; fonte: servidor de documentos do CFC e Diário Oficial da União; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a fonte oficial substitui o site privado e entra na conferência mensal
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO
