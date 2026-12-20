# Classificar o regime de CBS e IBS de um produto ou serviço

> **Resolve:** decidir se uma operação vai pela regra geral, por redução de 30% ou 60%, por alíquota zero ou isenção, ou por um regime específico — com o artigo e o anexo que sustentam a decisão.
> **Fonte:** LC 214 arts. 125 a 307 e Anexos I a XV; Regulamentos da CBS e do IBS (arts. 199 a 240) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md). Reconferido em 2026-12-19.
> **Vale para:** operações com fato gerador desde 2026-01-01; regimes específicos com data própria conforme [concepts/regimes-especificos.md](../concepts/regimes-especificos.md).

## Quando usar

- Cadastro de produto ou serviço novo no ERP ou no emissor.
- Revisão do cadastro antes de 2027, quando a CBS passa a ser cobrada de fato.
- Pergunta de cliente: "meu serviço tem redução?".

## Quando NÃO usar

- Para escolher o código cClassTrib e o CST do documento fiscal: isso é leiaute, no domínio `rtc-documentos-fiscais`. Esta receita dá o fundamento legal que o código precisa refletir.
- Para optante do Simples que não optou pelo regime regular: o tributo vai no DAS — use [orientar-simples-nacional-regime-regular.md](orientar-simples-nacional-regime-regular.md).

## Passo a passo

1. **Identifique o código.** Mercadoria: NCM vigente. Serviço ou intangível: NBS. Não classifique pela descrição comercial.
2. **Teste os regimes específicos primeiro** (LC 214, arts. 172 a 307): combustíveis, serviços financeiros, planos de saúde, prognósticos, imóveis, cooperativas, bares e restaurantes, hotelaria e parques, transporte coletivo, agências de turismo, SAF, missões diplomáticas. Se a operação estiver num deles, pare aqui e siga a mecânica do capítulo — base e alíquota são próprias.
3. **Teste alíquota zero e isenção.** Procure o código no Anexo I (cesta básica, art. 125), no Anexo XV (hortícolas, frutas e ovos, art. 148), nos Anexos XII e XIII (dispositivos), na lista de medicamentos do art. 146 (divulgada por ato conjunto a cada 120 dias), na NCM 9619.00.00 (saúde menstrual, art. 147). Transporte coletivo urbano rodoviário e metroviário é isento (art. 157).
4. **Teste a redução de 60%** (arts. 128 a 142): procure o código no anexo do grupo (II a XI) e **confira a condição do artigo** — por exemplo, comunicação institucional só para a administração pública (art. 140), medicamentos com registro na Anvisa (art. 133), insumos com registro no MAPA quando cabível (art. 138).
5. **Teste a redução de 30%** (art. 127): a profissão está entre as 18 do artigo? Pessoa física: o serviço é da habilitação? Pessoa jurídica: cumpre os 5 requisitos do § 1º, II?
6. **Nenhum enquadramento:** regra geral, alíquota-padrão de cada ente de destino.
7. **Aplique a redução sobre a alíquota-padrão** de cada ente (art. 126, § 4º), não sobre a referência — salvo planos de saúde e prognósticos, que partem da referência.
8. **Registre a decisão** com: código, artigo, anexo, condição conferida, data da conferência e a versão da norma (LC 214 compilada de qual data).

## Como saber que deu certo

Para cada item, você tem uma linha com o artigo e o anexo que sustentam o regime, e consegue apontar no texto da LC 214 compilada a condição cumprida. Se alguém perguntar "por que 60%?", a resposta é um artigo, não "porque o sistema sugeriu".

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Serviço médico lançado com 30% | Confusão com as profissões do art. 127 | Saúde humana vai pelos 60% do art. 130, Anexo III |
| Medicamento com zero pelo Anexo XIV | Anexo revogado pela LC 227 | Use a lista do art. 146 por linha terapêutica |
| Redução calculada sobre a alíquota de referência | Leitura do caput do art. 126 | O § 4º manda aplicar sobre a alíquota-padrão |
| Alíquota zero com estorno de crédito | Regra do ICMS aplicada por hábito | Art. 52: crédito mantido |
| Restaurante com 60% por vender alimento | Regime específico ignorado | Bares e restaurantes: 40% (arts. 273 a 276) |

## Relacionados

- [concepts/regimes-diferenciados.md](../concepts/regimes-diferenciados.md)
- [concepts/regimes-especificos.md](../concepts/regimes-especificos.md)
- [rules/RED-60.md](../rules/RED-60.md), [rules/RED-30.md](../rules/RED-30.md), [rules/ZERO-CESTA-BASICA.md](../rules/ZERO-CESTA-BASICA.md)
