# Instrumentos financeiros — clientes, empréstimos, perda esperada e valor justo

> **Do que trata:** como classificar, medir, baixar e divulgar créditos, dívidas, aplicações e derivativos, pelas normas completas.
> **Para quem:** profissional da contabilidade que fecha ou revisa demonstrações de empresa não financeira.
> **Data-base:** 2026-12-17
> **Última revisão:** 2026-12-17
> **Revisado por:** PENDENTE DE REVISÃO
> **Última pesquisa:** 2026-12-28 (normas: CFC e Diário Oficial desde 17/12/2026, mais NBC TG 12, 36 e 40; soluções de consulta: lacuna, não procuradas; decisões judiciais: lacuna, não procuradas; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta, CFC no Diário Oficial)

As normas foram lidas em cópias do CFC, com os limites descritos no [catálogo](fontes/CATALOGO.md).

## Comece por aqui

Para fechar o ano, comece por [calcular a perda de clientes](patterns/calcular-perda-de-clientes.md). Para uma dúvida pontual, [quick-reference.md](quick-reference.md). Para a vigência de cada regra, [RULE_MAP.md](RULE_MAP.md).

## Conceitos — para entender

| Arquivo | Do que trata |
|---|---|
| [concepts/classificacao.md](concepts/classificacao.md) | custo amortizado ou valor justo; dívida ou capital |
| [concepts/perda-esperada.md](concepts/perda-esperada.md) | os dois modelos de perda de crédito |
| [concepts/valor-justo.md](concepts/valor-justo.md) | preço de saída e os três níveis |

## Receitas — para fazer

| Arquivo | Resolve |
|---|---|
| [patterns/calcular-perda-de-clientes.md](patterns/calcular-perda-de-clientes.md) | provisão de clientes com matriz |
| [patterns/contabilizar-emprestimos.md](patterns/contabilizar-emprestimos.md) | juros efetivos, renegociação e baixa |
| [patterns/descontar-recebiveis.md](patterns/descontar-recebiveis.md) | duplicata descontada: ativo, dívida ou os dois |
| [patterns/medir-valor-justo.md](patterns/medir-valor-justo.md) | valor justo e notas |

## Regras e fontes

- [RULE_MAP.md](RULE_MAP.md) — cada regra com vigência, fonte e status (gerado; não editar à mão)
- [fontes/CATALOGO.md](fontes/CATALOGO.md) — cada documento lido, com SHA-256
- `log.md` — o histórico da base

**Como ler as vigências:** o `de` é a data de efeito da versão citada da norma. Muitas regras já valiam antes, em versões anteriores.

## Conflitos entre fontes

- **Dispensa de um ano para juros embutidos na venda.** Afeta TG48-5.1.3-CLIENTES e TG48-5.5.15-SIMPLIFICADO, com NBCTG47. Os itens 5.1.3 e 5.5.15 da NBC TG 48 citam o expediente prático do item 63 da NBC TG 47. Na NBC TG 47, esse item consta como eliminado. Esta base lê a citação como sem efeito. Venda de até um ano com financiamento relevante precisa ter os juros separados, e o modelo simplificado vira escolha de política contábil. Cabe ao profissional confirmar.

## Alterado desde a última revisão

- index.md — 2026-12-30 (ingerir)
- rules/TG40-30A-ENERGIA-DA-NATUREZA.md — 2026-12-29 (ingerir)
- fontes/CATALOGO.md — 2026-12-30 (ingerir)
- quick-reference.md — 2026-12-29 (ingerir)
- rules/TG40-25-VALOR-JUSTO.md — 2026-12-30 (ingerir)
- rules/TG40-14-GARANTIA-E-ATRASO.md — 2026-12-30 (ingerir)
- rules/TG40-19A-OPCAO-DE-VENDA.md — 2026-12-30 (ingerir)
- rules/TG40-35F-PERDA-ESPERADA.md — 2026-12-30 (ingerir)
- rules/TG40-42D-TRANSFERENCIA.md — 2026-12-30 (ingerir)
- rules/TG40-7-SIGNIFICANCIA.md — 2026-12-30 (ingerir)

## O que este domínio NÃO cobre

- NBC TG 1000, 1001 e 1002: veja [pequenas e microempresas](../nbc-pequenas-e-micro/index.md).
- Contabilidade de hedge além da visão geral, e contratos de energia, salvo a nota explicativa dos que dependem da natureza ([TG40-30A-ENERGIA-DA-NATUREZA](rules/TG40-30A-ENERGIA-DA-NATUREZA.md)).
- Bancos, seguradoras e fundos, que têm regras de regulador.
- Investimentos em controladas, coligadas e empreendimentos em conjunto, e efeito cambial: veja [grupos e investimentos](../nbc-grupos-e-investimentos/index.md).
- Arrendamentos e juros capitalizados: veja [ativos](../nbc-ativos/index.md).
- Risco sacado, circulante e não circulante: veja [demonstrações contábeis](../nbc-demonstracoes-contabeis/index.md).
- Créditos de carbono e criptoativos.
- Dedução fiscal de perdas, IOF e prescrição de dívidas.

---

> **Responsabilidade:** esta base não é aconselhamento tributário, contábil ou jurídico. A IA organiza e redige; quem responde pelo conteúdo é o profissional que revisou. Antes de um software consumir esta base, ela é revisada e validada com `validate_kb.py --strict`.
>
> **A data do arquivo e o nome não provam vigência.** Vale o que o catálogo registra: versão, data de captura e SHA-256.
