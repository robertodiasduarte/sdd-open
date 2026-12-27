# Conferir se uma regra desta base vale na data do pagamento

> **Resolve:** antes de usar um número, prazo ou condição, saber se ele vale para a data do rendimento e se a norma mudou depois da data-base.
> **Fonte:** prática desta base, apoiada no [RULE_MAP.md](../RULE_MAP.md) e no [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** qualquer consulta; a data-base é 2026-12-27.

## Quando usar

- Toda resposta com tabela, limite, percentual ou prazo.
- Todo rendimento de 2027 em diante.

## Quando NÃO usar

- Para rendimento recebido antes de 2025: a base não cobre.

## Passo a passo

1. **Fixe a data do recebimento.** É ela, e não a da consulta nem a da declaração, que escolhe a regra: [ano-calendario-e-exercicio](../concepts/ano-calendario-e-exercicio.md).
2. **Ache a regra** no [RULE_MAP.md](../RULE_MAP.md): a data tem de estar entre `de` e `ate`.
3. **Leia o status.** `confirmado` tem texto normativo lido; `premissa` é leitura desta base; `nao-confirmado` não se usa sem conferir.
4. **Para data depois de 2026-12-27, confira a fonte.** "Sem termo final" quer dizer que a norma não marca fim, e não que ela foi conferida para 2027.
5. **Se mudou, não edite a regra antiga:** ela ganha data final, e nasce outra.
6. **Na resposta, diga a data-base e o artigo.**

## Como saber que deu certo

Você consegue dizer a regra, o período, o artigo e a data em que a fonte foi conferida.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Número de 2026 usado em 2027 sem ressalva | `ate: null` lido como "vale hoje" | passo 4 |
| Tabela anual errada na declaração | trocou exercício por ano-calendário | passo 1 |
