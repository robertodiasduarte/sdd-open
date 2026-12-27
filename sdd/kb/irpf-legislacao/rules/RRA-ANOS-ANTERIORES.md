---
regra: RRA-ANOS-ANTERIORES
titulo: "Rendimentos acumulados de anos anteriores: imposto só na fonte, com a tabela multiplicada pelos meses"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: LEI7713-1988
  localizador: art. 12-A, caput e § 1º; IN 1.500, arts. 36 e 37
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# RRA-ANOS-ANTERIORES — Rendimentos acumulados de anos anteriores: imposto só na fonte, com a tabela multiplicada pelos meses

## O que a regra diz

O salário, a aposentadoria ou outro rendimento da tabela progressiva, recebido de uma vez e relativo a anos anteriores, é tributado na fonte, à parte. A tabela do mês do recebimento é multiplicada pelo número de meses a que o valor se refere.

## Como esta base aplica

O 13º salário conta como um mês. As faixas por mês estão em `tabelas/2025-05-01/rra.json` e, até abril de 2025, em `tabelas/2025-01-01/rra.json`: multiplique o limite e a parcela a deduzir pelos meses.
