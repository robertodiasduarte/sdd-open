# Conferir o requisito que trata mudança de residência fiscal

> **Resolve:** saber se folha, aluguel ou cadastro muda o cálculo na data certa quando a pessoa sai ou chega.
> **Fonte:** as regras citadas em cada passo.
> **Vale para:** mudanças de condição desde 2025-01-01.

## Quando usar

- O sistema paga ou administra renda de quem mora, passou a morar ou deixou de morar no Brasil.

## Quando NÃO usar

- Residente com renda no exterior: [renda-no-exterior](../concepts/renda-no-exterior.md).

## Passo a passo

1. **Guarda a condição com data, e não só um sim ou não?** [RESID-QUEM](../rules/RESID-QUEM.md), [RESID-VISTO-TEMPORARIO](../rules/RESID-VISTO-TEMPORARIO.md).
2. **Distingue saída definitiva de ausência temporária?** [RESID-AUSENCIA](../rules/RESID-AUSENCIA.md).
3. **Registra a Comunicação e a data em que quem paga foi avisado?** [SAIDA-COMUNICACAO](../rules/SAIDA-COMUNICACAO.md), [SAIDA-FONTE-PAGADORA](../rules/SAIDA-FONTE-PAGADORA.md).
4. **Muda a retenção desde a data, por tipo de rendimento?** [NRES-REGRA-GERAL](../rules/NRES-REGRA-GERAL.md), [NRES-TRABALHO](../rules/NRES-TRABALHO.md), [NRES-APOSENTADORIA](../rules/NRES-APOSENTADORIA.md), [ALUG-NRES](../rules/ALUG-NRES.md).
5. **Pergunta o país?** Tributação favorecida e acordo mudam a alíquota: [NRES-PAIS-FAVORECIDO](../rules/NRES-PAIS-FAVORECIDO.md), [NRES-ACORDO](../rules/NRES-ACORDO.md).
6. **Calcula a Declaração de Saída pelos meses como residente?** [SAIDA-CALCULO](../rules/SAIDA-CALCULO.md).
7. **Controla os dois prazos e a quota única?** [SAIDA-DECLARACAO](../rules/SAIDA-DECLARACAO.md), [SAIDA-MULTA](../rules/SAIDA-MULTA.md).

## Como saber que deu certo

Empregado que sai de vez em 10 de agosto e comunica: o salário pago até a saída segue a tabela; o pago depois tem 25%. A Declaração de Saída usa a tabela mensal vezes os meses como residente.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Retenção de residente meses depois da saída | falta a data ou o aviso | passos 1 e 3 |
| Aposentadoria no exterior a 25% | regra antiga | passo 4 |
| Imposto da saída em oito quotas | copiou a declaração comum | passo 7 |
