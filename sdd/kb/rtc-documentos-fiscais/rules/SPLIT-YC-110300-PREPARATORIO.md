---
regra: SPLIT-YC-110300-PREPARATORIO
titulo: Grupo YC e evento 110300 (vinculação do documento ao pagamento) em produção desde 14/12/2026, sem exigência de uso
vigencia:
  de: 2026-12-14
  ate: null
fonte:
  id: NT-2026.006-V1.02
  localizador: histórico e §1, p. 3
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# SPLIT-YC-110300-PREPARATORIO — Grupo YC e evento 110300 (vinculação do documento ao pagamento) em produção desde 14/12/2026, sem exigência de uso

## O que a regra diz

O grupo YC (gPgtoVinc) e o evento 110300 estão em produção desde 14/12/2026 com caráter preparatório. Não há exigência de preenchimento ou uso em 2026 no ambiente de produção. A ativação efetiva ocorrerá quando o split payment entrar em vigência, prevista para 2027.

## Como esta base aplica

Nenhum ato lido fixa a data do split. YC vai na nota quando a transação de pagamento começa antes da emissão; o 110300 vincula a transação a nota já autorizada, uma transação por evento. O vínculo não prova pagamento. Sem vínculo, roda o split offline, com devolução do excesso em 3 dias úteis.
