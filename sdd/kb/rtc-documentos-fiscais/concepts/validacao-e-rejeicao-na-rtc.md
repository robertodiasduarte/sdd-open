# Validação e rejeição na reforma: como a SEFAZ confere a NF-e

> **O que é:** o conjunto de regras de validação (RV) que a SEFAZ autorizadora aplica à NF-e e à NFC-e na reforma, com o código de rejeição de cada uma, e o calendário em que cada lote de regras passa a valer em homologação e em produção.
> **Fonte:** NT 2025.002 v1.61 (seção 7, p. 37 a 96; cronograma, p. 4 a 8); NT 2026.013 (IS); NT 2026.011 (eventos) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** regras vigentes em 2026-12-19 e as etapas já datadas até 2027-04-26.

## Por que isto existe

A lei diz o que informar; a RV decide se a nota sai. Na reforma, as RVs entram em lotes, primeiro em homologação (o ambiente de teste das empresas) e semanas depois em produção (o ambiente das notas com validade jurídica). Saber em que lote está uma regra evita duas falhas opostas: travar a emissão por uma regra que ainda não vale, ou emitir nota irregular porque a SEFAZ ainda não recusa.

## Como ler uma RV

- **ID:** campo do leiaute mais um sufixo. `UB12-10` é a regra 10 do campo UB12. Prefixo numérico indica consulta a banco de dados: `3BA02` (NF-e referenciada), `3VC02` (DF-e referenciado no item), `11VD03` (antecipação), `5E17` (cadastro do destinatário).
- **Modelo:** 55, 65 ou 55/65.
- **Aplicação:** `Obrig.` a SEFAZ aplica; `Facult.` pode aplicar (só W11-10 e W16-10, entre as da reforma).
- **Observações:** é nelas que vêm "implementação futura", "implementação em homologação em…" e as exceções.
- **As RVs só rodam se os campos de IBS, CBS ou IS vierem preenchidos.** Nota sem os campos não passa por elas.
- Muitas RVs dependem de tabelas externas (CST, cClassTrib, cCredPres, alíquotas). A regra é fixa; o resultado muda com a versão da tabela.

**Cuidado com o PDF.** A NT marca mudanças por cor, sem legenda: riscado em vermelho é regra removida, amarelo é da v1.60, verde da v1.61. Texto copiado do PDF sem cor mistura regra removida com regra vigente.

## O calendário

| Etapa | Homologação | Produção | O que entra |
|---|---|---|---|
| UB12-10 (grupo IBSCBS ausente) | 01/07/2026, CRT 3 | **sem data** | rejeição 1115 |
| v1.53 | imediato | imediato (out/2026) | devolução referencia no cabeçalho ou no item |
| v1.60, etapa 1 | até 07/12/2026 | **14/12/2026** | schema novo; ND 03 e 08 bloqueadas |
| v1.61 | imediato | imediato (dez/2026) | UB122-12 (1368); cashback da CBS rejeitado também na NF-e |
| v1.60, etapa 2 | 22/02/2027 | **22/03/2027** | 39 RVs: contranota, nDPI, gRedBC, dPerda, xDecPag, antecipação no item |
| IS (NT 2026.013) | 25/01/2027 | **15/03/2027** | RVs do Imposto Seletivo |
| v1.60, etapa 3 | 29/03/2027 | **26/04/2027** | 21 RVs: vItem, vNFTot, BC proibido, perda em estoque |

Regras: [NFE-UB12-10-HOMOLOGACAO-CRT3](../rules/NFE-UB12-10-HOMOLOGACAO-CRT3.md), [NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md), [NFE-SCHEMA-V160-2026-12-14](../rules/NFE-SCHEMA-V160-2026-12-14.md), [NFE-RV-ETAPA2-2027-03-22](../rules/NFE-RV-ETAPA2-2027-03-22.md), [NFE-RV-ETAPA3-2027-04-26](../rules/NFE-RV-ETAPA3-2027-04-26.md), [IS-NFE-RV-2027-03-15](../rules/IS-NFE-RV-2027-03-15.md).

## A UB12-10 e a rejeição 1115

- **Homologação:** rejeita desde 01/07/2026 a NF-e de emitente CRT 3 (regime normal) sem o grupo IBSCBS.
- **Produção:** não rejeita. A NT diz que o preenchimento "não será exigido por regra de validação, porém permanece obrigatório conforme a legislação vigente".
- **Exceções:** devolução ou complementar que referencia NF-e anterior a 2027; combustível monofásico da tabela.
- **CRT 1, 2 e 4:** a NT remete a orientação a nota técnica futura. O MEI não informa o grupo ([simples-nacional-no-documento.md](simples-nacional-no-documento.md)).

## Tolerâncias

| Onde | Tolerância |
|---|---|
| Valores do item (vIBSUF, vIBSMun, vCBS, monofásico) | 0,01 para mais ou para menos |
| Composição na compra governamental (UB82a-20) | 0,04 |
| Devolução com valor maior que o da nota devolvida (3BA02-50 a 68) | até R$ 1,00 |
| Alíquota efetiva (pAliqEfet) | 4 casas decimais, arredonda na última |
| Totais W (soma dos itens) | **nenhuma** declarada |

## O que já não vale (e ainda aparece em material antigo)

- **UB16-10 e rejeição 1104** (cálculo da base): removidas. O código 1104 não aparece na v1.61.
- **W35-10** (total da base): removida; vBCIBSCBS é facultativo.
- **UB62a-10 e UB63-10** (cashback da CBS): removidas na v1.61; a UB62-10 agora rejeita gDevTrib da CBS em NF-e e NFC-e.
- **Nota de débito 03 e 08:** bloqueadas desde 14/12/2026 (1289).
- **VC02-04, 05, 07, 10 e 14:** renumeradas para VC01-10, 20, 40, 30 e 50, com os mesmos códigos.
- **UB01-10, UB01-20, UB05-10 a UB08-10 e UB11-10** do IS: riscadas pela NT 2026.013. Os códigos 1011, 1012, 1016 e 1017 foram **reaproveitados** com outras mensagens.
- **Grupos PIS e COFINS:** Q01-20 e S01-20 não se aplicam à nota emitida a partir de 2027.

## Pontos em conflito dentro da NT

- UB12-05 (IBSCBS na nota de ajuste), 5E17-90 e 5E17-100 (contranota): têm data no cronograma, mas o texto da RV diz "implementação futura".
- VC03-20, VB01-10, VB01-20, VC02-20 e YA03-10 (modelo 55): alteradas nas etapas, ainda "implementação futura", sem data.
- Uma linha histórica da v1.51 ainda mostra a UB12-10 em produção em 03/08/2026; prevalece o texto da RV.

Estão também na seção Conflitos do [index.md](../index.md).

## Rejeições de evento

Os eventos têm rejeições próprias (NT 2026.011). As mais úteis: 1354 (evento ainda não disponível em produção: 112110 até 2027, 211170 até 2028), 1357 (IBS maior que zero em evento de combustível antes de 2029), 1347 (autor errado), 825 (mais de um evento do tipo), 1360 e 1361 (211122 em nota com mais de 5 anos ou posterior a 2026). Ver [eventos-da-rtc-na-nfe.md](eventos-da-rtc-na-nfe.md).

## Quando isto importa na prática

Ao montar o teste do ERP (use homologação, que já rejeita), ao decidir se uma rejeição é erro de cadastro ou regra nova, e ao planejar as viradas de 22/03/2027 e 26/04/2027. As 25 rejeições mais frequentes, com causa e correção, estão em [../patterns/diagnosticar-rejeicao.md](../patterns/diagnosticar-rejeicao.md).

## Relacionados

- [grupo-ibscbs-e-totais-da-nfe.md](grupo-ibscbs-e-totais-da-nfe.md)
- [../patterns/validar-nfe-antes-de-transmitir.md](../patterns/validar-nfe-antes-de-transmitir.md)
