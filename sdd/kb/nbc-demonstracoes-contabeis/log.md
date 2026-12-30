# Log — Demonstrações contábeis

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. As últimas 5:
> `grep '^## \[' log.md | tail -5`.

## [2026-12-17] criar | Demonstrações contábeis — primeira escrita

- arquivos: index.md, quick-reference.md, 3 conceitos, 2 receitas, 30 regras, fontes/CATALOGO.md, RULE_MAP.md
- fonte: CPC 26 (R1), 03 (R2), 09 (R1), 51, OCPC 07 (R1), Revisões CPC 28 e 29 e retificação da NBC TG 03
- conflitos: obrigatoriedade da DVA (CPC 09 × CPC 26)
- pendente: ler no CFC a NBC TG 51 e a Revisão NBC 31

## [2026-12-17] ingerir | Normas recentes: textos do CFC, Revisões NBC e orientação sobre CBS e IBS

- arquivos: rules/TG51-117-MPM.md, rules/TG51-47-CATEGORIAS.md, rules/TG51-69-SUBTOTAIS.md, rules/TG51-83-NOTA-NATUREZA.md, rules/TG51-C3-TRANSICAO.md, rules/TG03-18-METODO-2027.md, rules/TG03-34A-JUROS-2027.md, rules/TG03-44F-RISCO-SACADO.md, rules/CTG07-32-SEM-COPIA.md, rules/TG26-69-PASSIVO-CIRCULANTE.md, rules/TG26-72B-COVENANTS.md, rules/TG26-117-POLITICA-MATERIAL.md, rules/TG26-25-CONTINUIDADE.md, rules/TG09-14-TRIBUTOS.md, rules/TG09-3-OBRIGACAO.md, rules/TG23-6K-CONTINUIDADE-2027.md, rules/TG23-27A-POLITICA-2027.md, rules/OTCFC1-5-RECEITA-LIQUIDA.md, rules/OTCFC1-12-CREDITO.md, rules/OTCFC1-16-SPLIT-DFC.md, rules/OTCFC1-30-NOTA-2026.md, concepts/cbs-ibs-na-contabilidade.md, concepts/nova-dre-2027.md, concepts/circulante-e-covenants.md, patterns/preparar-2026-para-tg51.md, patterns/revisar-conjunto.md, quick-reference.md, fontes/CATALOGO.md, rules/TG03-34A-JUROS-ATE-2026.md, index.md, RULE_MAP.md
- fonte: NBC TG 51, 26 (R5), 03 (R3), 09 (R1), CTG 07 (R1), Revisões NBC 13, 19, 22, 31 e 33 e Orientação Técnica CFC 1
- conflitos: risco sacado (Revisão NBC 22 × cópia compilada da NBC TG 03)
- mudança: as 7 regras de 2027 passam a confirmado; 6 regras novas; CTG07-32-SEM-COPIA corrigida de 2023-11-03 para 2023-11-01

## [2026-12-17] ingerir | Cópia consolidada da NBC TG 26 (R5)

- arquivos: fontes/CATALOGO.md
- fonte: NBC TG 26 (R5) com as Revisões NBC 13, 16 e 19 incorporadas
- mudança: só o catálogo; nenhuma regra mudou

## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- pesquisa de 2026-12-28, com o sim de Roberto Dias Duarte: normas e orientação oficial do CFC no Diário Oficial, desde 17/12/2026, e as NBC TG 12, 36 e 40; não procurados: soluções de consulta, decisões judiciais e decisões administrativas
- arquivos: fontes/CATALOGO.md, index.md
- mudança `OTCFC1`: antes: tipo ato-tecnico; depois: tipo orientacao-oficial; fonte: OTCFC1; data: 2026-12-28; por: Roberto Dias Duarte; motivo: o próprio CFC diz que ela não é vinculante; as regras que ela sustenta já são premissa
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO

## [2026-12-30] ingerir | Acertos da F107 (s1)

- fontes relidas: Revisão NBC 31, no CFC e no Diário Oficial; as retificações de 25/02/2026, no Diário Oficial
- arquivos: fontes/CATALOGO.md, index.md
- mudança `REVNBC31`: antes: origem https://www.legisweb.com.br/legislacao/?id=488309, lida em 2026-12-17, SHA-256 e0ba218e11a73f97f622dd3f16377b582ecf3efecee066301724244983f89a1e; depois: origem https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf, lida em 2026-12-30, SHA-256 9f663ae3959e35b508f85d831c00fdd0705a8ec05f8db3fb58e7dd2b09d1921c; fonte: servidor de documentos do CFC e Diário Oficial da União; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a fonte oficial substitui o site privado e entra na conferência mensal
- mudança `RETIFICACOES-2026-02-25`: antes: não lidas; depois: lidas; as cópias do CFC já trazem as correções; fonte: Diário Oficial da União de 25/02/2026; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a lacuna do catálogo tinha resposta no Diário Oficial
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO
