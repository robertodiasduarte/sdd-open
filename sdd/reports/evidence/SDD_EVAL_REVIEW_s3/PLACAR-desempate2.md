# Placar do papel de desempate — medida desempate2

Modelo de hoje: claude:claude-opus-5-5.

| Modelo | Acertou | Derrubou achado verdadeiro | Aceitou achado falso | Não decidiu | Falhou | Total | Custo |
|---|---|---|---|---|---|---|---|
| claude:claude-opus-5-5 | 59 | 1 | 0 | 0 | 0 | 60 | assinatura |
| openrouter:qwen/qwen3.7-plus | 57 | 3 | 0 | 0 | 0 | 60 | US$ 0.4819 |

| Acertos por origem | real | plantado | espelho | historico |
|---|---|---|---|---|
| claude:claude-opus-5-5 | 14 de 15 | 15 de 15 | 15 de 15 | 15 de 15 |
| openrouter:qwen/qwen3.7-plus | 12 de 15 | 15 de 15 | 15 de 15 | 15 de 15 |

- Sem os 9 achados que algum dos modelos produziu ou julgou na época, os acertos em 51 seriam: claude:claude-opus-5-5 50 · openrouter:qwen/qwen3.7-plus 49.
- openrouter:qwen/qwen3.7-plus contra o de hoje: só ele acertou 1; só o de hoje acertou 3: a diferença pode ser sorte.

## Recomendação

**Sem diferença comprovada.** Nenhum modelo medido mostrou vantagem comprovada sobre claude:claude-opus-5-5, o de hoje.

## Limites

- Regra: sai quem falha em mais de 5% das chamadas, derruba mais de 1 em 10 dos achados verdadeiros ou nega menos da metade dos falsos. Trocar o modelo de hoje pede mais acertos e diferença comprovada (teste exato de McNemar, p < 0,05); entre os que servem, o que acerta mais, e depois o mais barato.
- Limites guardados no começo da medida, em 60 achados: até 3 falhas, até 3 verdadeiros derrubados, ao menos 15 falsos negados, e vantagem de 6 a 0 ou mais forte para ser comprovada.
- `real` e `plantado` são achados verdadeiros. `espelho` repete o texto do plantado sobre o código sem o defeito. `historico` é um engano de revisão antiga que um teste desmente.
- Vantagem pequena não aparece aqui: com 60 achados, 90% contra 70% de acerto sai comprovada em 73% das medidas simuladas, e 90% contra 80%, em 25%.
- De 22 achados não se sabe tudo sobre quem os produziu ou julgou na época: eles contam como não conhecidos.
- ⚠️ Os textos dos achados foram escritos por um modelo da família claude, a mesma de claude:claude-opus-5-5.
- Preço usado, openrouter:qwen/qwen3.7-plus: US$ 0.5 por milhão de tokens de entrada e US$ 1.6 de saída, conferido em 2026-12-30.

Nada foi mudado. Quem troca o modelo é você, pela skill `sdd-configurar-revisores`.
