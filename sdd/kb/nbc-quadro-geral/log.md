# Log — Normas Brasileiras de Contabilidade, quadro geral

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. As últimas 5:
> `grep '^## \[' log.md | tail -5`.

## [2026-12-17] criar | Quadro geral das NBC — primeira escrita

- arquivos: index.md, quick-reference.md, 2 conceitos, 2 receitas, 19 regras, reference/correspondencia.md, fontes/CATALOGO.md, RULE_MAP.md
- fonte: pasta local CPC- Completo; listas do CFC e do CPC; CPC 51 e Revisões CPC 26 a 29
- conflitos: um ano ou dois para mudar de faixa; data de publicação da NBC TG 51; correlação da NBC TG 18 (R4)
- pendente: ler no CFC a NBC TG 51 e as Revisões NBC; ler os limites na LC 123/2006 e nas Leis 9.718/1998 e 11.638/2007

## [2026-12-17] ingerir | Decisão sobre troca de faixa e correção da retificação da NBC TG 03

- arquivos: rules/TG03-RETIFICACAO.md, index.md, RULE_MAP.md
- decisão: troca de norma por excesso de receita só após 2 anos consecutivos (Roberto Dias Duarte)
- correção: a retificação estava como confirmada e aplicável desde 2026-05-26; passa a premissa, com aplicação em 2027
- fonte: CPC 03 (R2) rev 24, item 18(b), comparado com a Revisão CPC 28

## [2026-12-17] ingerir | Ligação com a base de pequenas e microempresas

- arquivos: index.md

## [2026-12-17] ingerir | Normas recentes: NBC TG 51, Revisões NBC 23, 31 e 33

- arquivos: rules/TG51-VIGENCIA.md, rules/REV29-VIGENCIA-2026.md, rules/TG03-RETIFICACAO.md, rules/REVNBC23-TG1000.md, reference/em-consulta.md, reference/correspondencia.md, concepts/cpc-e-nbc.md, patterns/conferir-versao-vigente.md, quick-reference.md, fontes/CATALOGO.md, index.md, RULE_MAP.md
- fonte: texto do CFC da NBC TG 51; Revisões NBC 23, 31 e 33; ITG 1000, NBC TG 1001 e 1002 conferidas por SHA-256
- conflitos: data do DOU da NBC TG 51 resolvida; adoção antecipada registrada
- mudança: TG51-VIGENCIA, REV29-VIGENCIA-2026 e TG03-RETIFICACAO passam a confirmado; data-base passa a 2026-12-17; faltava a Revisão NBC 23 na correspondência

## [2026-12-17] ingerir | Ligação com a base de ativos

- arquivos: index.md, patterns/conferir-versao-vigente.md
- mudança: aviso de que o CFC mantém mais de uma cópia com a mesma sigla

## [2026-12-17] ingerir | Ligação com a base de receitas e passivos

- arquivos: index.md
- mudança: só o link

## [2026-12-17] ingerir | Ligação com a base de instrumentos financeiros

- arquivos: index.md
- mudança: só o link

## [2026-12-17] ingerir | Ligação com a base de grupos e investimentos

- arquivos: index.md
- mudança: só o link

## [2026-12-17] ingerir | Ligação com a base de entidades sem fins lucrativos

- arquivos: index.md
- mudança: só o link

## [2026-12-18] ingerir | Ligação com a base de agronegócio

- arquivos: index.md
- mudança: só o link

## [2026-12-19] ingerir | Origem pelo endereço do CFC

- arquivos: fontes/CATALOGO.md
- fonte: ITG 1000, NBC TG 1000 (R1), 1001 e 1002 baixadas do CFC em 2026-12-19
- mudança: origem trocada pelo endereço do CFC; mesmo SHA-256; nenhuma regra mudou

## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- pesquisa de 2026-12-28, com o sim de Roberto Dias Duarte: normas e orientação oficial do CFC no Diário Oficial, desde 17/12/2026, e as NBC TG 12, 36 e 40; não procurados: soluções de consulta, decisões judiciais e decisões administrativas
- arquivos: fontes/CATALOGO.md, index.md, quick-reference.md, reference/correspondencia.md, reference/em-consulta.md, rules/TG52-20-AO-OPTAR.md, rules/TG52-7-QUEM-PODE-OPTAR.md
- mudança `NBCTG52`: antes: fora do catálogo; a base a tratava como minuta (CPC 52); depois: linha nova, ato-normativo; fonte: Diário Oficial da União de 21/12/2026; data: 2026-12-28; por: Roberto Dias Duarte; motivo: a norma foi publicada
- mudança `TG52-7-QUEM-PODE-OPTAR`: antes: não existia; depois: regra nova, confirmado, de 2027-01-01; fonte: NBCTG52, itens 2, 7 e 9 a 12; data: 2026-12-28; por: Roberto Dias Duarte; motivo: o contador precisa saber quem pode optar
- mudança `TG52-20-AO-OPTAR`: antes: não existia; depois: regra nova, confirmado, de 2027-01-01; fonte: NBCTG52, itens 2, 4 a 6A, 13 a 15 e 20; data: 2026-12-28; por: Roberto Dias Duarte; motivo: o contador precisa saber o que declarar ao optar
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO

## [2026-12-30] ingerir | Acertos da F107 (s1)

- fontes relidas: Revisão NBC 31, no CFC e no Diário Oficial; NBC TG 52 e a retificação da NBC TG 51, no Diário Oficial
- arquivos: fontes/CATALOGO.md, index.md, rules/TG52-20-AO-OPTAR.md
- mudança `TG52-20-AO-OPTAR`: antes: pedia comparativo de valores e de texto a quem deixa a norma; depois: pede o dos valores, com a ressalva da norma, e o das explicações em texto só quando necessário; fonte: NBCTG52, item 15; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a base pedia mais do que a norma
- mudança `REVNBC31`: antes: origem https://www.legisweb.com.br/legislacao/?id=488309, lida em 2026-12-17, SHA-256 e0ba218e11a73f97f622dd3f16377b582ecf3efecee066301724244983f89a1e; depois: origem https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf, lida em 2026-12-30, SHA-256 9f663ae3959e35b508f85d831c00fdd0705a8ec05f8db3fb58e7dd2b09d1921c; fonte: servidor de documentos do CFC e Diário Oficial da União; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a fonte oficial substitui o site privado e entra na conferência mensal
- mudança `RETIFICACAO-NBCTG51`: antes: não lida; depois: lida; a cópia do CFC já traz as correções; fonte: Diário Oficial da União de 25/02/2026; data: 2026-12-29; por: Roberto Dias Duarte; motivo: a lacuna do catálogo tinha resposta no Diário Oficial
- conflitos abertos: nenhum novo
- data-base e revisão: não mudam; a base segue PENDENTE DE REVISÃO
