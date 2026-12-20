# Conferir se uma regra desta base vale na data do fato gerador

> **Resolve:** antes de usar um número, prazo ou condição desta base, saber se ele vale para a data da operação e se a norma não mudou depois da data-base.
> **Fonte:** prática desta base, apoiada no [RULE_MAP.md](../RULE_MAP.md) e no [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** qualquer consulta; a data-base desta base é 2026-12-19.

## Quando usar

- Toda resposta com alíquota, prazo, percentual ou data.
- Toda vez que a data do fato gerador for posterior a 2026-12-19.
- Quando uma notícia ou um cliente disser que "a regra mudou".

## Quando NÃO usar

- Para o conceito em si (o que é não cumulatividade, quem é o CGIBS): os conceitos mudam pouco, mas a EC 143/2026 mostrou que até o ADCT muda — na dúvida, faça os passos 4 e 5.

## Passo a passo

1. **Fixe a data do fato gerador** (data do fornecimento, LC 214 art. 10), não a data da consulta.
2. **Ache a regra** no [RULE_MAP.md](../RULE_MAP.md) e leia a coluna Vigência. A data do fato tem de estar entre `de` e `até`. Se houver duas regras para o mesmo assunto (por exemplo, [IS-INICIO-2027-EC132](../rules/IS-INICIO-2027-EC132.md) e [IS-INICIO-EFEITO-ALIQUOTAS](../rules/IS-INICIO-EFEITO-ALIQUOTAS.md)), vale a que cobre a data.
3. **Leia o status.** `confirmado`: texto normativo lido. `premissa`: leitura desta base, com o motivo escrito na regra. `nao-confirmado`: não use sem conferir.
4. **Se a data do fato for depois de 2026-12-19, confira se a fonte mudou.** Abra a origem da fonte no catálogo e verifique: a LC 214 compilada tem nota de alteração nova? O Regulamento da CBS (Decreto 12.955 compilado) tem decreto novo nas notas? O sítio do CGIBS tem resolução nova depois da 23? A MP 1.399 foi convertida em lei ou perdeu eficácia? Saiu resolução do Senado com a alíquota de referência?
5. **Confira a Constituição compilada** quando a regra for do ADCT: emenda também muda a transição (a EC 143/2026 mudou o IS e o IPI).
6. **Se algo mudou, não edite a regra antiga:** peça a atualização da base pelo modo Ingerir da skill — a regra antiga ganha data final e uma nova começa.
7. **Na resposta, diga a data-base** e o status: "pela norma conferida em 19/12/2026, confirmado no art. X".

## Como saber que deu certo

Você consegue dizer a regra, o período em que vale, o artigo e a data em que a fonte foi conferida. Se a data do fato passa da data-base, você conferiu a fonte de novo ou disse explicitamente que não conferiu.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Resposta usa "IS desde 01/01/2027" | Regra encerrada pela EC 143 | Usar a regra que cobre a data |
| Alíquota da CBS de 2027 dada como 0,9% | Confusão com o ano-teste | 2027 usa a alíquota fixada menos 0,1 ponto percentual |
| Artigo do regulamento não confere com o texto | PDF da Resolução 6 sem as Resoluções 13 e 23 | Ler as alterações |
| Regra com status premissa usada como certa | Status não lido | Ler "Como esta base aplica" da regra |

## Relacionados

- [concepts/mapa-das-normas.md](../concepts/mapa-das-normas.md)
- [concepts/cronograma-de-transicao.md](../concepts/cronograma-de-transicao.md)
