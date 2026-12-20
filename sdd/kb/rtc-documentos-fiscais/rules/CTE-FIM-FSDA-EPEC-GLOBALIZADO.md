---
regra: CTE-FIM-FSDA-EPEC-GLOBALIZADO
titulo: CT-e sem contingência FS-DA (salvo MG), sem EPEC e sem CT-e Globalizado desde 14/12/2026, com contingência offline nova
vigencia:
  de: 2026-12-14
  ate: null
fonte:
  id: NT-CTE-2026.004-V1.02
  localizador: histórico, p. 3; §6 e §9
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# CTE-FIM-FSDA-EPEC-GLOBALIZADO — CT-e sem contingência FS-DA (salvo MG), sem EPEC e sem CT-e Globalizado desde 14/12/2026, com contingência offline nova

## O que a regra diz

Desde 14/12/2026, o tpEmis 5 (FS-DA) é rejeitado (928), salvo na SEFAZ MG; o evento EPEC e sua liberação não são aceitos (629); o CT-e com indicador de globalizado é rejeitado (1085). Foi criada a contingência offline (tpEmis 2); transmitida depois de 168 horas, volta com autorização fora de prazo (150).

## Como esta base aplica

A mesma NT cria o evento de apropriação de crédito presumido do tomador em CT-e de TAC ou MEI (211110) e seu estorno (211111), e o vTotDFe sem somar IBS e CBS em 2026.
