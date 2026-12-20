---
regra: NFE-SIMPLES-CAMPOS-2026-12-14
titulo: Campos do Simples Nacional na NF-e (tpRegimeIBSCBS, cAtivSN e gTribSN) em produção desde 14/12/2026; o MEI não informa o grupo IBSCBS
vigencia:
  de: 2026-12-14
  ate: null
fonte:
  id: NT-2026.005-V1.01
  localizador: histórico, p. 3; §2.1 a §2.3, p. 5 a 9
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# NFE-SIMPLES-CAMPOS-2026-12-14 — Campos do Simples Nacional na NF-e (tpRegimeIBSCBS, cAtivSN e gTribSN) em produção desde 14/12/2026; o MEI não informa o grupo IBSCBS

## O que a regra diz

Entram em produção em 14/12/2026 o tpRegimeIBSCBS (C21a), o cAtivSN do item (I17d), o grupo gTribSN (UB115a) e os totais W59h a W59j. Valem para CRT 1 e 2 e para CRT 3 com opção pendente pelo Simples. O MEI (CRT 4) não deve informar o grupo IBSCBS. Quem é do Simples e optou pelo regime regular informa tpRegimeIBSCBS = 1, preenche os grupos normais e não preenche gTribSN.

## Como esta base aplica

A NT só traz RVs dos totais (1275, 1276, 1277, 1284); não há RV que obrigue tpRegimeIBSCBS ou cAtivSN. A obrigatoriedade do Simples segue [DFE-OBRIG-SIMPLES-NACIONAL](DFE-OBRIG-SIMPLES-NACIONAL.md). O evento 412140 (tributação do Simples, gerado pelo fisco) está sem data.
