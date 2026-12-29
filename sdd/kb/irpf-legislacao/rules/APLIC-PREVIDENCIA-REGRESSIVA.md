---
regra: APLIC-PREVIDENCIA-REGRESSIVA
titulo: "Aplicações em previdência complementar com opção pela tabela regressiva: de 35% a 10%, só na fonte"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: LEI11053-2004
  localizador: arts. 1º e 2º; IN SRF 588, arts. 11-A, 13 a 16; IN Conjunta 524, arts. 3º e 4º
apoio: [IN588-2005, INCONJ524-2005, RFB-PR-IRPF-2026, SC-COSIT-51-2026, SC-COSIT-116-2026, SC-COSIT-156-2026, SC-COSIT-172-2026]
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# APLIC-PREVIDENCIA-REGRESSIVA — Aplicações em previdência complementar com opção pela tabela regressiva: de 35% a 10%, só na fonte

## O que a regra diz

Quem opta paga o imposto só na fonte, em definitivo, com alíquota que cai conforme o prazo de acumulação, que é o tempo entre o aporte e o pagamento: 35% até 2 anos, 30% até 4, 25% até 6, 20% até 8, 15% até 10 e 10% acima de 10 anos. O valor não entra no ajuste anual.

## Como esta base aplica

As faixas estão em `tabelas/2025-01-01/previdencia-regressiva.json`. Só vale para plano de contribuição definida ou variável, Fapi e seguro com cobertura por sobrevivência. A base é a mesma da regra comum: valor inteiro no plano, só o rendimento no VGBL.

- **Opção:** desde 11/01/2024, pode ser feita até o primeiro benefício ou o primeiro resgate, por Termo de Opção ou manifestação assinada, e não tem volta (Solução de Consulta Cosit 156/2026). Quem tinha optado até 10/01/2024 ainda pode passar para a tabela comum até esse mesmo momento, se não recebe benefício (IN SRF 588, art. 11-A).
- **Quem já recebe e nunca optou:** também pode optar. Vale para os pagamentos seguintes, e o prazo é contado como se a opção existisse desde o primeiro benefício (Solução de Consulta Cosit 116/2026).
- **Contagem:** o resgate, e o benefício fora do regime atuarial, consomem primeiro os aportes mais antigos. No benefício em regime atuarial, vale o prazo médio ponderado, que continua a contar depois do primeiro pagamento.
- **Troca de plano:** o tempo no plano anterior só conta se a pessoa já era optante nele. Se não era, ou se veio de plano de benefício definido, o prazo começa na data da troca (Soluções de Consulta Cosit 51 e 172/2026).
- **Benefício não programado**, como o de invalidez ou morte antes da aposentadoria: 25% até 6 anos de prazo; acima disso, as faixas (IN SRF 588, art. 16).

Exemplo fictício: resgate de R$ 10.000,00 de um PGBL, com aportes de 5 anos, tem R$ 2.500,00 retidos, e nada vai para o ajuste. O sistema precisa guardar a data e o valor de cada aporte, a opção e a data dela.
