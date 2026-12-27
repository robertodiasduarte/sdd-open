# Aluguel e carnê-leão: quem paga define o caminho

> **O que é:** como o mesmo rendimento segue a retenção na fonte ou o recolhimento mensal, conforme quem paga.
> **Fonte:** Lei 7.713, arts. 7º e 8º; Lei 7.739, art. 14; Lei 14.754; IN 1.500, arts. 22, 30 a 34 e 53 a 56 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** rendimentos recebidos desde 2025-01-01; o redutor, desde 2026-01-01.

## Por que isto existe

O imposto do mês tem dois responsáveis possíveis: a empresa que paga ou a pessoa que recebe. Um sistema que não pergunta quem paga erra o prazo, o código e o responsável.

## Como funciona

| Quem paga | Quem recolhe | Prazo | Regra |
|---|---|---|---|
| Pessoa jurídica | a empresa, por retenção | último dia útil do 2º decêndio do mês seguinte | [ALUG-PJ](../rules/ALUG-PJ.md), [FONTE-PRAZO](../rules/FONTE-PRAZO.md) |
| Pessoa física | quem recebe, pelo carnê-leão | último dia útil do mês seguinte | [ALUG-PF](../rules/ALUG-PF.md), [CLEAO-PRAZO](../rules/CLEAO-PRAZO.md) |
| Fonte no exterior | quem recebe, pelo carnê-leão | último dia útil do mês seguinte | [CLEAO-EXTERIOR](../rules/CLEAO-EXTERIOR.md) |
| Qualquer um, a não residente | o procurador, a 15% | no mesmo dia | [ALUG-NRES](../rules/ALUG-NRES.md) |

**A base do aluguel.** Primeiro saem tributos, condomínio, cobrança e sublocação pagos pelo locador ([ALUG-EXCLUSOES](../rules/ALUG-EXCLUSOES.md), [ALUG-IPTU](../rules/ALUG-IPTU.md)). Depois entram as deduções do mês ou o desconto simplificado ([CLEAO-DEDUCOES](../rules/CLEAO-DEDUCOES.md)).

**O que soma.** Multa, juros e luvas são aluguel ([ALUG-ACRESCIMOS](../rules/ALUG-ACRESCIMOS.md)). No mês, tudo o que veio de pessoa física ou do exterior é somado ([CLEAO-SOMA-MES](../rules/CLEAO-SOMA-MES.md)).

**De quem é o rendimento.** Do dono ou do usufrutuário: [ALUG-CONDOMINOS](../rules/ALUG-CONDOMINOS.md), [ALUG-CEDIDO-TERCEIROS](../rules/ALUG-CEDIDO-TERCEIROS.md), [ALUG-CESSAO-GRATUITA](../rules/ALUG-CESSAO-GRATUITA.md).

**No ano.** O imposto pago é antecipação: [CLEAO-AJUSTE](../rules/CLEAO-AJUSTE.md).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| Vale a data em que o inquilino pagou ([ALUG-DATA](../rules/ALUG-DATA.md)) | A data do repasse da imobiliária |
| Exclusão do aluguel se soma ao desconto simplificado | Uma no lugar da outra |
| Cartório recolhe pelo carnê-leão, mesmo pago por empresa ([CLEAO-CARTORIO](../rules/CLEAO-CARTORIO.md)) | Retenção pela empresa |
| Dividendo do exterior vai só para a declaração | Carnê-leão |
| Aluguel em juízo espera a liberação ([ALUG-DEPOSITO-JUDICIAL](../rules/ALUG-DEPOSITO-JUDICIAL.md)) | Imposto no mês do depósito |
