# Documentos fiscais da reforma — consulta rápida

> Para quem já entende o domínio e só precisa lembrar. Data-base 19/12/2026, **pendente de revisão**. Explicação nos conceitos; passo a passo nas receitas.

## Decisão rápida

| Se você quer... | Faça |
|---|---|
| Conferir uma NF-e antes de mandar | [patterns/validar-nfe-antes-de-transmitir.md](patterns/validar-nfe-antes-de-transmitir.md) |
| Entender uma rejeição | [patterns/diagnosticar-rejeicao.md](patterns/diagnosticar-rejeicao.md) |
| Escolher CST e cClassTrib | [patterns/classificar-item-cst-e-cclasstrib.md](patterns/classificar-item-cst-e-cclasstrib.md) |
| Saber a versão vigente de uma NT | [patterns/localizar-nota-tecnica-vigente.md](patterns/localizar-nota-tecnica-vigente.md) |
| Nota de débito, crédito ou ajuste | [patterns/emitir-nota-de-debito-credito-ou-ajuste.md](patterns/emitir-nota-de-debito-credito-ou-ajuste.md) |
| Saber o que vale numa data | [RULE_MAP.md](RULE_MAP.md) |
| Regra de lei (alíquota legal, crédito, RAD) | Domínio `rtc-legislacao` (não é aqui) |

## Versões vigentes em 19/12/2026

| Documento | Versão |
|---|---|
| NT 2025.002 (leiaute NF-e e NFC-e) | v1.61 |
| IT 2025.002 e planilha cClassTrib | v1.71 (30/10/2026) |
| NT 2026.011 (eventos) · 2026.013 (IS) | v1.00 · v1.00 |
| NT 2026.006 (split) · 2026.005 (Simples) | v1.02 · v1.01 |
| NT CT-e 2026.004 · NT BP-e 2026.004 | v1.02 · v1.02 |
| NFS-e: NT 009 + Anexo VI | v1.02 + v1.04.02 (produção em 08/12/2026) |

## Datas que se esquece

| Data | O que acontece | Ambiente |
|---|---|---|
| 14/12/2026 | Schema da v1.60; débitos 03 e 08 bloqueados; YC, 110300 e campos do Simples; fim de FS-DA, EPEC e Globalizado no CT-e | produção |
| 18/01/2027 | Eventos da RTC, lote 1 (211122, 211134, 412150, 412154) | produção |
| 02/02/2027 | Campos do IS na NF-e; CSTIS | produção |
| 01/03/2027 | Simples: documentos da reforma (salvo NFS-e d a h, 01/01/2027) | — |
| 15/03/2027 | RVs do IS (premissa) | produção |
| 22/03/2027 | RVs da etapa 2 (39 regras) | produção |
| 05/04/2027 | Eventos da RTC, lote 2 | produção |
| 26/04/2027 | RVs da etapa 3: vItem, vNFTot, UB12-05 | produção |
| 01/01/2028 | Prazos de cancelamento do Ato 12; evento 112110 | — |
| 01/01/2029 | Evento 211170; nota de crédito 02 (ZFM); IBS de combustível ≠ 0 | — |

## Números do XML

| O quê | Valor |
|---|---|
| pIBSUF · pIBSMun · pCBS em 2026 | 0,1 · 0 · 0,9 |
| pIBSUF · pIBSMun em 2027 e 2028 | 0,05 · 0,05 |
| pCBS em 2027 | "vigente conforme legislação" (sem valor na NT) |
| Tolerância no item | ± 0,01 |
| Tolerância na compra governamental (UB82a-20) | ± 0,04 |
| Tolerância na devolução | até R$ 1,00 |
| Tolerância nos totais | nenhuma |
| pAliqEfet | 4 casas decimais |
| CSTs de IBS/CBS · cClassTrib | 18 · 173 |
| cCredPres "via NF" | 04, 05, 06, 07, 10, 11, 13 (os demais só por evento 211110) |
| CSTIS · cClassTribIS · NCM do IS | 5 · 39 · 149 |
| NFC-e | vedada a partir de R$ 200 mil; identificação a partir de R$ 10 mil |

## Rejeições que mais aparecem

1115 grupo ausente (só homologação) · 1020/1023 código inexistente · 1024 par incompatível · 1025 código fora do modelo · 1026/1036/1037 alíquota fora do ano · 1041/1052/1069 valor fora da fórmula · 1035/1047/1064 alíquota efetiva · 1080 a 1091 total ≠ soma · 1289 débito 03 ou 08 · 1368 cCredPres não "via NF" · 865/866 pagamento contra vNFTot.

## Armadilhas

- Produção aceitar a nota sem IBSCBS não prova que ela está certa.
- Código reaproveitado: o IS usa 1011, 1012, 1016 e 1017 com outro texto.
- Número de NT repete entre famílias (2026.006 na NF-e e no BP-e).
- Base de setembro: 17 de 23 afirmações estavam erradas ou desatualizadas.
