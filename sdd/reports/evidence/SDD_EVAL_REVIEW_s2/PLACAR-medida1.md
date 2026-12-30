# Placar — medida medida1

| Modelo | Reais achados | Plantados achados | Total | Achados nos limpos | Fora do gabarito | Falhas | Custo |
|---|---|---|---|---|---|---|---|
| openrouter:openai/gpt-6.1-sol | 6 de 15 | 14 de 15 | 20 de 30 | 61 | 1 | 0 de 120 | US$ 7.9968 |
| openrouter:z-ai/glm-5.3-flash | 2 de 15 | 11 de 15 | 13 de 30 | 73 | 18 | 14 de 120 | US$ 3.5695 |
| openrouter:deepseek/deepseek-v4.1-flash | 2 de 15 | 12 de 15 | 14 de 30 | 68 | 14 | 1 de 120 | US$ 3.3203 |

- Defeito achado: aparece em 2 das 3 passadas ou mais. Falha: resposta vazia, fora do formato ou além do tempo; conta como passada que não achou.
- Fora do gabarito: achado em outro arquivo, num caso com defeito. Pode ser verdadeiro; não vale nota nem é alarme falso.
- Leitura: agente claude-opus-5-6, leitura às cegas da parte 1; agente claude-opus-5-6, leitura às cegas da parte 2; agente claude-opus-5-6, leitura às cegas da parte 3; agente claude-opus-5-6, leitura às cegas da parte 4; agente claude-opus-5-6, leitura às cegas da parte 5; agente claude-opus-5-6, leitura às cegas da parte 6; agente claude-opus-5-6, leitura às cegas da parte 7; agente claude-opus-5-6, leitura às cegas da parte 8, sem ver o modelo, a passada nem a origem. Ponto só com `sim` na leitura: o programa não dá ponto sozinho.
- Dos 205 achados a até 10 linhas do defeito, a leitura confirmou 128.
- Leitura e programa concordam em 10 de 10 da amostra (achados de outro arquivo, que o programa descarta sozinho).

## Recomendação

**Modelo recomendado: openrouter:openai/gpt-6.1-sol.** Achou 20 defeitos e custou US$ 7.9968.

- Eliminado: openrouter:z-ai/glm-5.3-flash, porque falhou em 14 de 120 chamadas, acima de 5%.
- Eliminado: openrouter:deepseek/deepseek-v4.1-flash, porque achou 12 dos 26 defeitos graves, menos da metade.
- Quem mais achou: openrouter:openai/gpt-6.1-sol, com 20 defeitos.
- Regra: até 5% de falhas; pelo menos metade dos 26 defeitos graves; até 3 defeitos a menos que o melhor; entre esses, o menor custo. Os achados nos casos limpos não entram na conta.
- Preço usado, openrouter:openai/gpt-6.1-sol: US$ 2.5 por milhão de tokens de entrada e US$ 10 de saída, conferido em 2026-12-30.
- Preço usado, openrouter:z-ai/glm-5.3-flash: US$ 0.4 por milhão de tokens de entrada e US$ 1.3 de saída, conferido em 2026-12-30.
- Preço usado, openrouter:deepseek/deepseek-v4.1-flash: US$ 0.58 por milhão de tokens de entrada e US$ 2.4 de saída, conferido em 2026-12-30.

Nada foi mudado. Quem troca o revisor é você, pela skill `sdd-configurar-revisores`.
