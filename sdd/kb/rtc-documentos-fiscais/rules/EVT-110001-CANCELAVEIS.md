---
regra: EVT-110001-CANCELAVEIS
titulo: O evento de cancelamento 110001 só cancela os 13 eventos listados na RV P23-10, sem o 110300 e o 412140
vigencia:
  de: 2027-04-05
  ate: null
fonte:
  id: NT-2026.011-V1.00
  localizador: RV P23-10, p. 53; §2.32
status: premissa
conflito_com: [NT-2026.006-V1.02, NT-2026.005-V1.01]
implementacao: null
teste: null
severidade: null
codigo: null
---

# EVT-110001-CANCELAVEIS — O evento de cancelamento 110001 só cancela os 13 eventos listados na RV P23-10, sem o 110300 e o 412140

## O que a regra diz

O 110001 é rejeitado se o evento a cancelar difere de 112120, 112124, 112130, 112140, 112160, 211122, 211124, 211130, 211158, 211170, 211190, 412150 e 412154. O 211122 se cancela só no Ambiente Nacional; os demais, só na SVRS.

## Como esta base aplica

A NT 2026.006 manda cancelar o 110300 (vinculação do pagamento) pelo 110001, e a NT 2026.005 faz o mesmo com o 412140 (Simples Nacional). Nenhum dos dois está na lista — ver Conflitos no index. A data de início é premissa: a atualização do 110001 está no lote de 05/04/2027.
