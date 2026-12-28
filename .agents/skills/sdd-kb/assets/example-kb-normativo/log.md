# Log — IBS e CBS na NF-e modelo 55, ano-teste 2026

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia. As últimas 5:
> `grep '^## \[' log.md | tail -5`. Exemplo didático da skill: a história é fictícia.

## [2026-09-27] criar | IBS e CBS na NF-e 55 — primeira escrita

- arquivos: index.md, quick-reference.md, concepts/ano-teste-2026.md, patterns/conferir-vigencia-antes-de-usar.md, rules/UB12-10-CRT3.md, rules/UB12-10-EXC1.md, RULE_MAP.md, fontes/CATALOGO.md
- fonte: NT 2025.002 v1.51 e LC 214/2025 (catalogadas com SHA-256 em fontes/CATALOGO.md)

## [2026-10-04] ingerir | Reportagens sobre as alíquotas de 2026

- arquivos: rules/ALIQ-REF-2026.md (nova), tabelas/2026-01-01/aliquotas-referencia.json (nova), index.md, RULE_MAP.md
- fonte: REPORT-2026 (degrau doutrina), comparada com a NT 2025.002 v1.51
- conflito: a reportagem dizia "cerca de 0,1% de cada"; a base adota a NT (degrau superior) e registra o conflito em "Conflitos entre fontes"

## [2026-10-04] ingerir | Acórdão fictício sobre a Exceção 1 da UB12-10

- arquivos: fontes/CATALOGO.md, fontes/fichas/ATO-FICTICIO-2026.md (nova), rules/UB12-10-EXC1.md (`apoio`), index.md, RULE_MAP.md
- fonte: ATO-FICTICIO-2026 (decisao-judicial, ato inventado para o exemplo)
- classificação de ATO-FICTICIO-2026: antes, ato novo; depois, vincula partes, situacao recorrivel, efeito interpreta; motivo: acórdão de turma, ainda cabe recurso
