# Documentos fiscais eletrônicos na reforma tributária do consumo

> **Do que trata:** como IBS, CBS e Imposto Seletivo entram nos documentos fiscais eletrônicos. Cobre o leiaute da NF-e e da NFC-e (NT 2025.002 v1.61), as tabelas de CST, cClassTrib e crédito presumido (IT 2025.002 v1.71), as regras de validação e os códigos de rejeição com as datas de cada etapa, os eventos (NT 2026.011), o Imposto Seletivo no documento (NT 2026.013), a vinculação ao pagamento (NT 2026.006), o Simples Nacional (NT 2026.005), o cronograma por modelo (Atos Conjuntos 4 e 7), as regras de emissão do Ato Conjunto 12, o CT-e, o BP-e e a NFS-e nacional (só o confirmado).
> **Para quem:** contador, consultor fiscal ou responsável pelo ERP que precisa validar, emitir ou corrigir um documento fiscal da reforma e saber qual regra vale em uma data.
> **Data-base:** 2026-12-19
> **Última revisão:** 2026-12-19
> **Revisado por:** PENDENTE DE REVISÃO
> **Última pesquisa:** 2026-12-28 (normas: lacuna, só a Resolução CGSN 191 foi lida; soluções de consulta: Diário Oficial, nada sobre CBS; lacuna: IBS no CGIBS e site de normas da Receita; decisões judiciais: lacuna, o STF não abriu, ADIs 8.053 e 8.071; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta)
> **Curadoria:** as regras desta base são a interpretação primária de uma curadoria prévia das fontes oficiais, feita para o SDD Open; não são revisão de um contador nem aconselhamento tributário. Quem usa a base é o contador: revise cada regra, ajuste-a à sua interpretação (as suas leituras ficam na rtc-proprio) e troque PENDENTE DE REVISÃO pelo seu nome.

> ⚠️ **Alerta de vigência (2026-12-23).** O comunicado conjunto RFB/CGIBS de 23/12/2026 cumpre o acordo de composição judicial nas ações diretas de inconstitucionalidade sobre o início da reforma, homologado pelo ministro relator com eficácia imediata e submetido a referendo do Plenário do STF. Pelo comunicado: a incidência e a cobrança da CBS, do IBS e do IS começam em **01/03/2027**; PIS/Cofins, IPI e IOF-Seguros seguem até 28/02/2027; o cronograma de emissão de documentos fiscais fica mantido (Ato Conjunto 4, com os Atos 7 e 27); a partir de 01/01/2027, os documentos destacam as alíquotas reais (CBS 10,4% e IBS 0,1%, aplicando-se eventuais redutores) como teste, sem incidência ou recolhimento, até 28/02/2027; o Simples Nacional não optante pelo regime regular da CBS e do IBS não precisa destacar CBS e IBS até 28/02/2027; o destaque do IS só é obrigatório a partir de 01/03/2027; e o Programa de Conformidade de 2026 (Ato Conjunto 5) vai até 28/02/2027, sem responsabilização por erros, desde que cumpridos os seus requisitos. Os atos normativos e técnicos serão ajustados "nos próximos dias". As datas de 2027 desta base seguem as fontes normativas até esses atos saírem; as regras afetadas estão em Conflitos entre fontes. Fonte: COM-RFB-CGIBS-20261223-ADIAMENTO. O número das ações (ADIs 8.053 e 8.071), a data da homologação (21/12/2026) e os efeitos (eficácia imediata, alcance nacional e efeitos vinculantes) não estão no comunicado: estão na notícia da AGU, que também dá 01/03/2027 como data excepcional e improrrogável. Fonte: AGU-NOT-20261221.
>
> **Atualização (2026-12-24).** O referendo do Plenário saiu do plenário virtual: com o placar em 3 a 0 para confirmar o acordo, o ministro Flávio Dino pediu destaque, e o julgamento vai ao plenário presencial, sem data marcada. Segundo as notícias, a homologação continua valendo até lá, mas o Plenário ainda pode mudá-la. O placar e o destaque vêm de fonte secundária (notícias de 22 e 23/12/2026); a decisão não foi lida: o sítio do STF não abriu em 28/12/2026.

## Comece por aqui

Para validar uma nota antes de mandar, siga [patterns/validar-nfe-antes-de-transmitir.md](patterns/validar-nfe-antes-de-transmitir.md). Para uma rejeição que já voltou, [patterns/diagnosticar-rejeicao.md](patterns/diagnosticar-rejeicao.md). Para saber o que vale numa data, o [RULE_MAP.md](RULE_MAP.md). Para um número rápido, a [quick-reference.md](quick-reference.md). A lei que está por trás de cada campo fica no domínio `rtc-legislacao`.

## Conceitos — para entender

| Arquivo | Do que trata |
|---|---|
| [concepts/cronograma-de-obrigatoriedade-por-documento.md](concepts/cronograma-de-obrigatoriedade-por-documento.md) | Desde quando cada modelo de documento exige IBS e CBS (Atos 4, 7 e 8) |
| [concepts/grupo-ibscbs-e-totais-da-nfe.md](concepts/grupo-ibscbs-e-totais-da-nfe.md) | O grupo IBSCBS do item, os totais, vItem e vNFTot |
| [concepts/cst-e-cclasstrib.md](concepts/cst-e-cclasstrib.md) | Os dois códigos de classificação e os indicadores que mandam no XML |
| [concepts/validacao-e-rejeicao-na-rtc.md](concepts/validacao-e-rejeicao-na-rtc.md) | **Destaque:** como as regras de validação entram por etapa; tolerâncias; a 1115 |
| [concepts/eventos-da-rtc-na-nfe.md](concepts/eventos-da-rtc-na-nfe.md) | Os eventos de IBS e CBS na NF-e, em 2 lotes (2027) e os de 2028 e 2029 |
| [concepts/notas-de-debito-credito-e-ajuste.md](concepts/notas-de-debito-credito-e-ajuste.md) | finNFe 5 e 6, os tipos de débito e de crédito, devolução |
| [concepts/imposto-seletivo-no-documento.md](concepts/imposto-seletivo-no-documento.md) | O grupo IS na NF-e a partir de 02/02/2027 |
| [concepts/vinculacao-ao-pagamento-split-no-documento.md](concepts/vinculacao-ao-pagamento-split-no-documento.md) | **Destaque:** grupo YC e evento 110300, preparatórios para o split |
| [concepts/simples-nacional-no-documento.md](concepts/simples-nacional-no-documento.md) | tpRegimeIBSCBS, cAtivSN e gTribSN; datas do Simples |
| [concepts/outros-documentos-cte-nfse-bpe.md](concepts/outros-documentos-cte-nfse-bpe.md) | CT-e, BP-e, NFS-e, prazos de cancelamento do Ato 12 |

## Receitas — para fazer

| Arquivo | Resolve |
|---|---|
| [patterns/validar-nfe-antes-de-transmitir.md](patterns/validar-nfe-antes-de-transmitir.md) | **Destaque:** conferir a nota contra as regras de validação da data |
| [patterns/diagnosticar-rejeicao.md](patterns/diagnosticar-rejeicao.md) | **Destaque:** do código de rejeição à causa e à correção (25 códigos) |
| [patterns/classificar-item-cst-e-cclasstrib.md](patterns/classificar-item-cst-e-cclasstrib.md) | Escolher CST e cClassTrib de um item |
| [patterns/localizar-nota-tecnica-vigente.md](patterns/localizar-nota-tecnica-vigente.md) | Saber a versão vigente de cada NT e conferir uma versão nova |
| [patterns/emitir-nota-de-debito-credito-ou-ajuste.md](patterns/emitir-nota-de-debito-credito-ou-ajuste.md) | Montar nota de débito, de crédito ou de ajuste sem rejeição |

## Regras, fontes, tabelas e casos

- [RULE_MAP.md](RULE_MAP.md) — cada regra com vigência, fonte, status, implementação e teste (gerado; não editar à mão)
- [fontes/CATALOGO.md](fontes/CATALOGO.md) — cada documento citado, com degrau, versão, data de captura e SHA-256
- `tabelas/2026-10-30/cst-ibs-cbs.json` (18 CSTs com indicadores), `tabelas/2026-10-01/ccredpres.json` (13 códigos de crédito presumido), `tabelas/2027-02-02/cst-is.json` (CSTs do IS)
- `casos/` ainda não tem conteúdo
- `log.md` — o histórico da base, só de acréscimo

## Conflitos entre fontes

Cada linha diz o que as fontes dizem, qual regra é afetada e o que esta base adota até a próxima revisão.

**Com regra afetada**
- **Adiamento para 01/03/2027 (comunicado RFB/CGIBS de 23/12/2026).** O comunicado COM-RFB-CGIBS-20261223-ADIAMENTO mantém o cronograma de emissão (Ato 4, com os Atos 7 e 27); manda destacar a partir de 01/01/2027 as alíquotas reais (CBS 10,4% e IBS 0,1%, aplicando-se eventuais redutores) como teste, sem incidência ou recolhimento, até 28/02/2027; diz que o Simples Nacional não optante pelo regime regular da CBS e do IBS não precisa destacar CBS e IBS até 28/02/2027, que o destaque do IS só é obrigatório a partir de 01/03/2027 (até lá, só o IPI é destacado e recolhido), que PIS/Cofins e IPI seguem até 28/02/2027 e que o Programa de Conformidade de 2026 (Ato Conjunto 5) vai até 28/02/2027, sem responsabilização por erros, desde que cumpridos os seus requisitos, em especial o aumento contínuo e progressivo de documentos com o destaque correto de CBS e IBS. As fontes das regras afetadas (NTs, o Ato Conjunto 7 e a Lei 15.588) dão outras datas. Regras afetadas: [NFE-PISCOFINS-DISPENSADO-2027](rules/NFE-PISCOFINS-DISPENSADO-2027.md), [IS-NFE-CAMPOS-2027-02-02](rules/IS-NFE-CAMPOS-2027-02-02.md), [IS-FUMIGENOS-BASE-15-VAREJO](rules/IS-FUMIGENOS-BASE-15-VAREJO.md) e [DFE-OBRIG-SIMPLES-NACIONAL](rules/DFE-OBRIG-SIMPLES-NACIONAL.md). Esta base mantém a data das fontes e registra as duas até as NTs ajustadas e o Ato Conjunto 27.
- **Falta do grupo IBSCBS em produção (1115).** A base de setembro dizia que a NF-e sem o grupo seria rejeitada em produção desde 03/08/2026, e o cronograma da NT ainda tem essa linha da v1.51. O texto vigente da UB12-10 e o detalhamento do cronograma dizem "implementação futura para produção" e que o preenchimento "não será exigido por regra de validação". Regra [NFE-UB12-10-PRODUCAO-SEM-REJEICAO](rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md). Esta base adota o texto vigente da RV.
- **Eventos canceláveis pelo 110001.** A NT 2026.011 lista os eventos que o 110001 cancela e não inclui o 110300 (vinculação ao pagamento) nem o 412140 (Simples). A NT 2026.006 manda cancelar o 110300 pelo 110001, e a NT 2026.005 trata o 412140 como evento do fisco. Regra [EVT-110001-CANCELAVEIS](rules/EVT-110001-CANCELAVEIS.md), status premissa. Esta base registra as duas leituras e não fecha a lista.
- **Homologação do Imposto Seletivo.** A NT 2026.013 dá homologação em 25/01/2027; o IT 2026.004 diz 21/01/2027. Produção é 02/02/2027 nos dois. Regra [IS-NFE-CAMPOS-2027-02-02](rules/IS-NFE-CAMPOS-2027-02-02.md). Esta base adota a NT para a homologação e registra a do IT.
- **NFS-e sem IBS/CBS.** O comunicado do CGNFS-e de 29/10/2026 diz que o Ambiente Nacional não rejeita a NFS-e sem o grupo; as perguntas frequentes do portal (NFSE-FAQ-20261124) dizem o mesmo até 31/12/2026, com aviso de desconformidade e sanção; a planilha de regras do Anexo VI v1.04.02 traz a E0855, que o exige a partir da competência 10/2026. Regra [NFSE-SEM-REJEICAO-IBSCBS-ADN](rules/NFSE-SEM-REJEICAO-IBSCBS-ADN.md), status premissa. Esta base adota o comunicado e recomenda testar em homologação.

**Sem regra própria**
- **UB12-05 (1307, grupo IBSCBS em nota de ajuste).** O texto da RV diz "implementação futura para produção"; o cronograma põe a regra na etapa de 26/04/2027. Esta base trata como data prevista, não confirmada.
- **Regras de validação do IS.** A leitura das cores do PDF da NT 2026.013 indica que as RVs de cálculo estão riscadas (removidas); a outra leitura as dá como ativas em 15/03/2027. Regra [IS-NFE-RV-2027-03-15](rules/IS-NFE-RV-2027-03-15.md), status premissa.
- **BP-e: Confirmação do Embarque.** A NT BP-e 2026.006 cria os eventos 110130 e 110131, que não estão no rol de eventos do BP-e do Ato Conjunto 12 (art. 76).
- **O número 2026.006** é vinculação ao pagamento na NF-e e Confirmação do Embarque no BP-e. Esta base sempre cita a família junto do número.
- **"Ato Conjunto 7" e "Ato Técnico Conjunto 7":** são documentos diferentes. Aqui, Ato Conjunto 7 é o ato RFB/CGIBS de 13/11/2026 que mudou as datas do Simples.
- **vItem (VB01-10).** A NT diz que vProd "contém vIBS, vCBS e vIS" e, em outro ponto, trata IBS e CBS como "por fora" em 2026. Esta base registra a fórmula como está na NT, sem interpretar.
- **NFS-e "até 31/12/2026".** A data está nas perguntas frequentes do portal (NFSE-FAQ-20261124, 15.1), de 24/11/2026: até lá, a falta do grupo não rejeita a nota, mas há desconformidade e sanção. É orientação, anterior ao comunicado de 23/12/2026; confira de novo a partir de 01/01/2027.
- **Leitura de cor.** Onde uma regra depende de texto riscado ou destacado no PDF, o registro de captura explica o método. Erro de leitura é possível.

## Alterado desde a última revisão

- rules/NFE-PISCOFINS-DISPENSADO-2027.md — 2026-12-23 (ingerir)
- rules/IS-NFE-CAMPOS-2027-02-02.md — 2026-12-23 (ingerir)
- rules/IS-FUMIGENOS-BASE-15-VAREJO.md — 2026-12-23 (ingerir)
- rules/DFE-OBRIG-SIMPLES-NACIONAL.md — 2026-12-23 (ingerir)
- index.md — 2026-12-29 (ingerir)
- fontes/CATALOGO.md — 2026-12-29 (ingerir)
- rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md — 2026-12-29 (ingerir)
- rules/NFSE-LEIAUTE-NT009-PRODUCAO.md — 2026-12-29 (ingerir)
- rules/NFSE-SEM-REJEICAO-IBSCBS-ADN.md — 2026-12-29 (ingerir)
- rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md — 2026-12-29 (ingerir)
- concepts/cronograma-de-obrigatoriedade-por-documento.md — 2026-12-29 (ingerir)
- concepts/outros-documentos-cte-nfse-bpe.md — 2026-12-29 (ingerir)
- patterns/localizar-nota-tecnica-vigente.md — 2026-12-29 (ingerir)
- fontes/registro-captura-2026-12-29.txt — 2026-12-29 (ingerir)

## O que este domínio NÃO cobre

- **A lei:** fato gerador, base, alíquota de lei, regimes, crédito, apuração assistida, RAD e split no mérito. Vão para o domínio `rtc-legislacao`.
- O schema XSD linha a linha (confere-se no portal e no validador do ERP).
- Configuração de um ERP específico.
- Valor da CBS de 2027 na nota: a NT diz "vigente conforme legislação" e o IT, "aguardar legislação".
- Documentos não lidos nesta data-base: NT 2026.008 e 2026.009 da NF-e, IT 2026.001 (meios de pagamento), NT CT-e 2025.001 v1.14b, 2026.001, 2026.002 e 2026.005, NT BP-e 2025.001 v1.14a, NT do DANFE, NT 008 v1.03 e Anexo VII v1.03.00 da NFS-e. Publicados em 23/12/2026 e ainda não lidos: NT 2026.007 v1.12, NT 2026.012 v1.00 e IT 2025.002 v1.80 da NF-e e NT 2026.005 v1.02 do CT-e.
- Vigência da NFS-e Digi (NT 011), ainda a definir.
- MDF-e, NF3e, NFCom, NFGas, NFAg, GTV-e e DC-e em detalhe: entram só datas e prazos de cancelamento.

## Base anterior

A base de setembro de 2026 (`nfe-leiautes-codigos-cbs-ibs`, fonte BASE-SET-2026-DFE, prática própria) foi usada como roteiro. Das 23 afirmações conferidas, 17 estavam erradas ou desatualizadas. As principais:
- A rejeição 1115 não vale em produção (só em homologação, CRT 3).
- A UB16-10 (1104), a W35-10, a UB62a-10 e a UB63-10 foram removidas.
- 620001 é combustível monofásico; 550023 é suspensão; 010002 é serviço financeiro.
- A vinculação ao pagamento entrou em produção em 14/12/2026, preparatória (não em 03/11/2026).
- O Simples passou a 01/03/2027 (Ato 7), salvo NFS-e d a h em 01/01/2027.
- Os cClassTrib 220001 a 220003 foram encerrados pelo IT v1.60.

---

> **Responsabilidade:** esta base não é aconselhamento tributário, contábil ou jurídico. A IA organiza e redige; quem responde pelo conteúdo — leiaute, regra de validação, prazo, código — é o profissional que revisou. Antes de um software consumir esta base, ela é revisada e validada com `validate_kb.py --strict`.
>
> **A data do arquivo e o nome não provam vigência.** Vale o que o catálogo registra: versão, data de captura e SHA-256 conferidos na fonte oficial.
