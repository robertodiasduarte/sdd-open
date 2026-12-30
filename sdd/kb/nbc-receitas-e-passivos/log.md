# Log — Receitas e passivos

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. As últimas 5:
> `grep '^## \[' log.md | tail -5`.

## [2026-12-17] criar | Receitas e passivos — primeira escrita

- arquivos: index.md, quick-reference.md, 3 conceitos, 4 receitas, 55 regras, fontes/CATALOGO.md, RULE_MAP.md
- fonte: cópias do CFC das NBC TG 07, 12, 25, 32, 33 e 47 e da ITG 22; Revisões NBC 13, 22, 31 e 33; CPC 25
- conflitos: taxa de desconto da provisão (NBC TG 25, 47 × NBC TG 12, 32)
- pendente: texto da Revisão NBC 12 (item 68A da NBC TG 25)

## [2026-12-17] ingerir | Ligação com a base de instrumentos financeiros

- arquivos: index.md
- mudança: só o link

## [2026-12-18] ingerir | Ligação com a base de agronegócio

- arquivos: patterns/contabilizar-subvencao.md
- mudança: só o link

## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- pesquisa de 2026-12-28, com o sim de Roberto Dias Duarte: normas e orientação oficial do CFC no Diário Oficial, desde 17/12/2026, e as NBC TG 12, 36 e 40; não procurados: soluções de consulta, decisões judiciais e decisões administrativas
- arquivos: fontes/CATALOGO.md, index.md
- mudança `NBCTG12R1`: antes: NBC TG 12 (R1) — Ajuste a Valor Presente, origem https://web.archive.org/web/20250610043311/https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG12(R1).pdf, lida em 2026-12-17, SHA-256 e25088401d6abd4a0c7b41bea8929f86a6427c9d519a3fe8b53182bf6e92bb05; depois: mesmo nome, origem https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG12(R1).pdf, lida em 2026-12-29, SHA-256 c7820c70bb5133230c55c81f5ddcc46ef84383d3853f564c28fe927523aa4805; fonte: servidor de documentos do CFC; data: 2026-12-28; por: Roberto Dias Duarte; motivo: a cópia antiga não tinha a Revisão NBC 33, e o robô mensal repetia o aviso
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO

## [2026-12-30] ingerir | Acertos da F107 (s1)

- fontes relidas: Revisão NBC 31, no CFC e no Diário Oficial; NBC TG 12 e 25, no CFC
- arquivos: fontes/CATALOGO.md, index.md, rules/TG12-13-REVERSAO.md, rules/TG12-26-QUANDO.md, rules/TG25-45-VALOR-PRESENTE.md
- mudança `TG12-13-REVERSAO`: antes: valia para toda compra ou venda a prazo e dizia só que o registro fiscal continua pelo valor do documento; depois: vale para a operação com financiamento embutido e diz em que contas ficam o valor da nota e os juros; fonte: NBCTG12R1, itens 13 a 15; data: 2026-12-29; por: Roberto Dias Duarte; motivo: sem financiamento embutido não há juros a separar, e o item 14 diz como registrar
- mudança `TG12-26-QUANDO`: antes: não citava exceção; depois: cita o tributo diferido, certos financiamentos subsidiados e o adiantamento por bens e serviços, com os itens 10 a 12 no localizador; fonte: NBCTG12R1, itens 10 a 12; data: 2026-12-30; por: Roberto Dias Duarte; motivo: quem lê só esta regra ajustaria o que a norma deixa de fora
- mudança `TG25-45-VALOR-PRESENTE`: antes: o título só falava em provisão de longo prazo, e o texto mostrava o conflito das duas normas sem dizer qual a NBC TG 12 prefere; depois: o título vale para toda provisão com efeito material, e o texto diz que o item 4 da NBC TG 12 dá preferência à norma específica; o conflito continua registrado; fonte: NBCTG25R2, itens 45 e 46, e NBCTG12R1, item 4; data: 2026-12-30; por: Roberto Dias Duarte; motivo: a NBC TG 25 não limita o desconto ao longo prazo, e a preferência ajuda a escolher a taxa
- mudança `REVNBC31`: antes: origem https://www.legisweb.com.br/legislacao/?id=488309, lida em 2026-12-17, SHA-256 e0ba218e11a73f97f622dd3f16377b582ecf3efecee066301724244983f89a1e; depois: origem https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf, lida em 2026-12-30, SHA-256 9f663ae3959e35b508f85d831c00fdd0705a8ec05f8db3fb58e7dd2b09d1921c; fonte: servidor de documentos do CFC e Diário Oficial da União; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a fonte oficial substitui o site privado e entra na conferência mensal
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO
