# Grupos e investimentos — equivalência, consolidação, compra de empresas e câmbio

> **Do que trata:** como classificar, medir e divulgar participações em outras empresas, juntar um grupo e tratar moeda estrangeira, pelas normas completas.
> **Para quem:** profissional da contabilidade que atende empresa com controlada, coligada, sócio em projeto comum ou operação no exterior.
> **Data-base:** 2026-12-17
> **Última revisão:** 2026-12-17
> **Revisado por:** PENDENTE DE REVISÃO
> **Última pesquisa:** 2026-12-28 (normas: CFC e Diário Oficial desde 17/12/2026, mais NBC TG 12, 36 e 40; soluções de consulta: lacuna, não procuradas; decisões judiciais: lacuna, não procuradas; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta, CFC no Diário Oficial)

As normas foram lidas em cópias do CFC, com os limites descritos no [catálogo](fontes/CATALOGO.md).

## Comece por aqui

Comece por [que tipo de investimento é este](concepts/tipo-de-investimento.md). A resposta define todo o resto. Para uma dúvida pontual, [quick-reference.md](quick-reference.md). Para a vigência de cada regra, [RULE_MAP.md](RULE_MAP.md).

## Conceitos — para entender

| Arquivo | Do que trata |
|---|---|
| [concepts/tipo-de-investimento.md](concepts/tipo-de-investimento.md) | controlada, coligada, negócio em conjunto ou ativo financeiro |
| [concepts/agio-e-mais-valia.md](concepts/agio-e-mais-valia.md) | as três partes do preço pago |
| [concepts/cambio.md](concepts/cambio.md) | moeda funcional e destino da variação |

## Receitas — para fazer

| Arquivo | Resolve |
|---|---|
| [patterns/aplicar-equivalencia.md](patterns/aplicar-equivalencia.md) | saldo do investimento no fechamento |
| [patterns/contabilizar-compra.md](patterns/contabilizar-compra.md) | do contrato de compra ao ágio |
| [patterns/consolidar.md](patterns/consolidar.md) | o grupo como uma empresa só |
| [patterns/converter-cambio.md](patterns/converter-cambio.md) | operações e empresas em outra moeda |

## Regras e fontes

- [RULE_MAP.md](RULE_MAP.md) — cada regra com vigência, fonte e status (gerado; não editar à mão)
- [fontes/CATALOGO.md](fontes/CATALOGO.md) — cada documento lido, com SHA-256
- `log.md` — o histórico da base

**Como ler as vigências:** o `de` é a data de efeito da versão citada da norma. Muitas regras já valiam antes, em versões anteriores. Três regras estão como `premissa`, porque a data precisa ser confirmada.

## Conflitos entre fontes

- **Diferença de datas entre balanços.** Afeta TG18-34-DATA-DO-BALANCO e TG36-B93-DATA. A NBC TG 18 (R4) admite até três meses. A NBC TG 36 admite até dois. Para controlada, as duas podem valer: a primeira no individual, a segunda no consolidado. Esta base recomenda dois meses nos dois, para que os números sejam iguais. A lei societária também trata do prazo e não foi lida. Cabe ao profissional confirmar.
- **Teste de perda do investimento em coligada.** Afeta TG18-40-PERDA-DE-VALOR e ITG09-38-COLIGADA. A NBC TG 18 (R4) pede o teste só com evidência objetiva de perda. A ITG 09 (R2) pede teste anual. Esta base recomenda testar todo ano quando há ágio. Cabe ao profissional confirmar.

## Alterado desde a última revisão

- index.md — 2026-12-30 (ingerir)
- fontes/CATALOGO.md — 2026-12-30 (ingerir)
- rules/TG36-4-DISPENSA.md — 2026-12-30 (ingerir)
- rules/TG36-31-ENTIDADE-DE-INVESTIMENTO.md — 2026-12-29 (ingerir)
- rules/TG36-20-PERIODO.md — 2026-12-30 (ingerir)
- rules/TG36-7-CONTROLE.md — 2026-12-30 (ingerir)
- rules/TG36-B35-MAIORIA.md — 2026-12-30 (ingerir)

## O que este domínio NÃO cobre

- NBC TG 1000, 1001 e 1002: veja [pequenas e microempresas](../nbc-pequenas-e-micro/index.md).
- Lei societária, regras da CVM e efeitos fiscais, como ágio dedutível, lucros no exterior e variação cambial tributada.
- Passo a passo de incorporação, fusão e cisão, e reorganização entre empresas do mesmo dono.
- Aquisição reversa e pagamento em ações na compra.
- Hiperinflação (NBC TG 42) e hedge de investimento no exterior.
- Informações por segmento e demonstrações combinadas.
- Teste anual do ágio: veja [ativos](../nbc-ativos/index.md).

---

> **Responsabilidade:** esta base não é aconselhamento tributário, contábil ou jurídico. A IA organiza e redige; quem responde pelo conteúdo é o profissional que revisou. Antes de um software consumir esta base, ela é revisada e validada com `validate_kb.py --strict`.
>
> **A data do arquivo e o nome não provam vigência.** Vale o que o catálogo registra: versão, data de captura e SHA-256.
