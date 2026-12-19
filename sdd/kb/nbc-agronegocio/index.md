# Agronegócio — ativo biológico e produto agrícola

> **Do que trata:** como classificar e medir gado, lavouras, florestas e o produto colhido, e o que divulgar, pela NBC TG 29 e pelas regras de cada porte.
> **Para quem:** profissional da contabilidade que atende empresa rural ou agroindústria.
> **Data-base:** 2026-12-18
> **Última revisão:** 2026-12-18
> **Revisado por:** PENDENTE DE REVISÃO

A NBC TG 29 (R2) foi lida na cópia do CFC. A mudança de 2021 no item 22 foi lida na Revisão NBC 12 e conferida com o CPC 29 da pasta local. Os limites estão no [catálogo](fontes/CATALOGO.md).

## Comece por aqui

Comece por [o que é ativo biológico](concepts/o-que-e-ativo-biologico.md). Para uma dúvida pontual, [quick-reference.md](quick-reference.md). Para a vigência de cada regra, [RULE_MAP.md](RULE_MAP.md).

## Conceitos — para entender

| Arquivo | Do que trata |
|---|---|
| [concepts/o-que-e-ativo-biologico.md](concepts/o-que-e-ativo-biologico.md) | ativo biológico, planta portadora, produto colhido e processado |
| [concepts/valor-justo-menos-despesa-de-venda.md](concepts/valor-justo-menos-despesa-de-venda.md) | a medida, o que entra e o que muda o valor |
| [concepts/qual-norma-por-porte.md](concepts/qual-norma-por-porte.md) | normas completas, NBC TG 1000, 1001 e 1002 |

## Receitas — para fazer

| Arquivo | Resolve |
|---|---|
| [patterns/mensurar-rebanho.md](patterns/mensurar-rebanho.md) | valor do gado e separação entre físico e preço |
| [patterns/da-lavoura-ao-estoque.md](patterns/da-lavoura-ao-estoque.md) | registro da colheita |
| [patterns/fechar-e-divulgar.md](patterns/fechar-e-divulgar.md) | fechamento e nota |

## Regras e fontes

- [RULE_MAP.md](RULE_MAP.md) — cada regra com vigência, fonte e status (gerado; não editar à mão)
- [fontes/CATALOGO.md](fontes/CATALOGO.md) — cada documento lido, com SHA-256
- `log.md` — o histórico da base

**Como ler as vigências:** o `de` é a data desde quando o texto lido vale. Para a NBC TG 29, é 01/01/2016, data da versão (R2). O item 22 tem duas regras: uma até 2021 e outra desde 2022. Uma regra está como `premissa`.

## Conflitos entre fontes

- **Item 22: tributos no fluxo de caixa.** Afeta TG29-22-FLUXO-CAIXA. O CPC 29 tirou a palavra "tributos" do item 22 em 2021. A cópia lida da Revisão NBC 12 perdeu a marcação de texto riscado e mostra o item igual ao antigo. Esta base segue o CPC 29, porque a própria Revisão diz que alterou o item 22 e a única mudança possível é essa. Cabe ao profissional confirmar no DOU de 28/10/2021.

## Pontos de atenção

- **Cana-de-açúcar.** A norma não diz se a soqueira é planta portadora. Veja [o que é ativo biológico](concepts/o-que-e-ativo-biologico.md).
- **Tributo na venda como despesa de venda.** Esta base o inclui, por ser incremental e não ser tributo sobre o lucro. É leitura a confirmar.
- **NBC TG 1001 e 1002.** Elas não têm regra de valor justo para ativo biológico. Esta base trata gado de corte e lavoura como estoque. É leitura a confirmar.
- **NBC TG 51 em 2027.** O item 53 cita a NBC TG 26, que a NBC TG 51 substitui.

## Alterado desde a última revisão

Nenhum arquivo alterado desde a última revisão.

## O que este domínio NÃO cobre

- Terra, máquinas e benfeitorias: veja [ativos](../nbc-ativos/index.md).
- Técnica de valor justo e derivativos de proteção de preço: veja [instrumentos financeiros](../nbc-instrumentos-financeiros/index.md).
- Receita de venda e subvenção pela NBC TG 07: veja [receitas e passivos](../nbc-receitas-e-passivos/index.md).
- Produtor rural pessoa física, livro-caixa e tributos rurais (Funrural, ITR).
- Cooperativas agropecuárias (ITG 2004).
- Pesca extrativa e extração de mata nativa: não são atividade agrícola.

---

> **Responsabilidade:** esta base não é aconselhamento tributário, contábil ou jurídico. A IA organiza e redige; quem responde pelo conteúdo é o profissional que revisou. Antes de um software consumir esta base, ela é revisada e validada com `validate_kb.py --strict`.
>
> **A data do arquivo e o nome não provam vigência.** Vale o que o catálogo registra: versão, data de captura e SHA-256.
