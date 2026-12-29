---
regra: NFSE-LEIAUTE-NT009-PRODUCAO
titulo: Leiaute 1.02 da NFS-e nacional (NT 009) em produção desde 08/12/2026, em paralelo ao leiaute 1.01
vigencia:
  de: 2026-12-08
  ate: null
fonte:
  id: NFSE-PAG-DOCATUAL
  localizador: texto de abertura da página, na versão de 24/12/2026
apoio: [NFSE-NOT-20261208-REL, NFSE-NT009-V1.02, NFSE-ANEXOVI-V1.04.02]
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# NFSE-LEIAUTE-NT009-PRODUCAO — Leiaute 1.02 da NFS-e nacional (NT 009) em produção desde 08/12/2026, em paralelo ao leiaute 1.01

## O que a regra diz

Dois endpoints de produção operam em paralelo: o leiaute 1.02 (NT 009) e o 1.01 (NT 004 e NT 007). A página não dá data de desligamento do 1.01.

## Como esta base aplica

O dia 08/12/2026 vem da notícia dos releases 1, 2 e 3; a página oficial confirma os dois leiautes, sem a data. Na NT 009, CST e cClassTrib vêm antes de gIBSCBS, e o detalhamento do grupo depende do indicador ind_gIBSCBS da tabela; com CST 400, 410 e 820 o detalhe não pode ser informado (rejeição E0961).
