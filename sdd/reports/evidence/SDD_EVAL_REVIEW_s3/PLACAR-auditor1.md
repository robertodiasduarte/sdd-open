# Placar do papel de auditor — medida auditor1

Modelo de hoje: openrouter:deepseek/deepseek-v4-flash.

| Modelo | Acertou | Derrubou achado verdadeiro | Aceitou achado falso | Não decidiu | Falhou | Total | Custo |
|---|---|---|---|---|---|---|---|
| openrouter:deepseek/deepseek-v4-flash | 41 | 7 | 3 | 7 | 2 | 60 | US$ 0.1203 |
| openrouter:qwen/qwen3.7-plus | 55 | 1 | 3 | 0 | 1 | 60 | US$ 1.1929 |
| openrouter:deepseek/deepseek-v4.1-flash | 45 | 0 | 0 | 1 | 14 | 60 | US$ 2.3040 |

| Acertos por origem | real | plantado | espelho | historico |
|---|---|---|---|---|
| openrouter:deepseek/deepseek-v4-flash | 10 de 15 | 10 de 15 | 11 de 15 | 10 de 15 |
| openrouter:qwen/qwen3.7-plus | 14 de 15 | 15 de 15 | 14 de 15 | 12 de 15 |
| openrouter:deepseek/deepseek-v4.1-flash | 10 de 15 | 9 de 15 | 14 de 15 | 12 de 15 |

- Sem os 15 achados que algum dos modelos produziu ou julgou na época, os acertos em 45 seriam: openrouter:deepseek/deepseek-v4-flash 29 · openrouter:qwen/qwen3.7-plus 40 · openrouter:deepseek/deepseek-v4.1-flash 32.
- Fora da disputa: openrouter:deepseek/deepseek-v4-flash, porque derrubou 7 dos 30 achados verdadeiros, mais de 1 em 10.
- openrouter:qwen/qwen3.7-plus contra o de hoje: só ele acertou 17; só o de hoje acertou 3: diferença comprovada.
- openrouter:deepseek/deepseek-v4.1-flash contra o de hoje: só ele acertou 14; só o de hoje acertou 10: a diferença pode ser sorte.
- Fora da disputa: openrouter:deepseek/deepseek-v4.1-flash, porque falhou em 14 de 60 chamadas, acima de 5%.

## Recomendação

**Troca recomendada: openrouter:qwen/qwen3.7-plus no lugar de openrouter:deepseek/deepseek-v4-flash.** Acertou 55 de 60, contra 41, com diferença comprovada, e custou US$ 1.1929.

## Limites

- Regra: sai quem falha em mais de 5% das chamadas, derruba mais de 1 em 10 dos achados verdadeiros ou nega menos da metade dos falsos. Trocar o modelo de hoje pede mais acertos e diferença comprovada (teste exato de McNemar, p < 0,05); entre os que servem, o que acerta mais, e depois o mais barato.
- Limites guardados no começo da medida, em 60 achados: até 3 falhas, até 3 verdadeiros derrubados, ao menos 15 falsos negados, e vantagem de 6 a 0 ou mais forte para ser comprovada.
- `real` e `plantado` são achados verdadeiros. `espelho` repete o texto do plantado sobre o código sem o defeito. `historico` é um engano de revisão antiga que um teste desmente.
- Vantagem pequena não aparece aqui: com 60 achados, 90% contra 70% de acerto sai comprovada em 73% das medidas simuladas, e 90% contra 80%, em 25%.
- Aqui o auditor julgou um achado por vez; na revisão de verdade, costuma julgar cerca de 3 juntos.
- De 22 achados não se sabe tudo sobre quem os produziu ou julgou na época: eles contam como não conhecidos.
- Preço usado, openrouter:deepseek/deepseek-v4-flash: US$ 0.21 por milhão de tokens de entrada e US$ 0.56 de saída, conferido em 2026-12-30.
- Preço usado, openrouter:qwen/qwen3.7-plus: US$ 0.5 por milhão de tokens de entrada e US$ 1.6 de saída, conferido em 2026-12-30.
- Preço usado, openrouter:deepseek/deepseek-v4.1-flash: US$ 0.58 por milhão de tokens de entrada e US$ 2.4 de saída, conferido em 2026-12-30.

Nada foi mudado. Quem troca o modelo é você, pela skill `sdd-configurar-revisores`.
