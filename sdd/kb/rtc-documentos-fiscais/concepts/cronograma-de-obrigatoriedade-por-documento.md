# Cronograma de obrigatoriedade: desde quando cada documento fiscal informa IBS e CBS

> **O que é:** as datas, por modelo de documento e por tipo de contribuinte, a partir das quais o documento fiscal eletrônico tem de trazer IBS e CBS. São três camadas que não se confundem: a obrigação legal, a disponibilidade do leiaute e a rejeição técnica pela SEFAZ.
> **Fonte:** Ato Conjunto RFB/CGIBS 4/2026, com a redação do Ato Conjunto 7/2026; Dec. 12.955 art. 112 e art. 115, § 3º; NT 2025.002 v1.61 (cronograma) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** fatos geradores a partir de 2026-08-03; datas conferidas na data-base 2026-12-19.

## Por que isto existe

O Regulamento da CBS (art. 112) e o do IBS mandam emitir documento fiscal, mas deixam a data de cada modelo para ato conjunto da Receita e do CGIBS. O Ato 4, de julho de 2026, fixou as datas; o Ato 7, de novembro, adiou várias delas. Material produzido entre agosto e novembro de 2026 ainda cita as datas antigas.

## As três camadas

| Camada | Pergunta | Onde está |
|---|---|---|
| Obrigação legal | O contribuinte tem de informar IBS e CBS? | Atos Conjuntos 4 e 7, por **fato gerador** |
| Leiaute | O XML aceita os campos? | Notas técnicas de cada documento (schema) |
| Rejeição técnica | A SEFAZ recusa a nota sem os campos? | Regras de validação (na NF-e, a UB12-10) |

Na NF-e de 2026 em produção, a primeira camada existe e a terceira não: a nota sem o grupo IBS/CBS é autorizada, mas está irregular ([NFE-UB12-10-PRODUCAO-SEM-REJEICAO](../rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md)).

## Datas por modelo (redação vigente)

| Documento | Início | O que mudou |
|---|---|---|
| NF-e (55), NFC-e (65), CT-e (57), CT-e OS (67), MDF-e (58), GTV-e (64), NF3e (66), DC-e (99), NFS-e Via | **03/08/2026** | não mudou |
| BP-e (63) dos demais modais | **03/08/2026** | não mudou |
| NFS-e dos serviços da LC 116 fora das alíneas a a c | **01/10/2026** | não mudou |
| NFCom (62), DIR, eventos de tabela da DeRE | **01/10/2026** | não mudou |
| NF-e de quem não é contribuinte do ICMS | **01/12/2026** | não mudou |
| NFS-e de bens imateriais, condomínio, locações e residual (alíneas e a h) | **01/01/2027** | era 01/12/2026 |
| NFGas (76), NFAg (75) | **01/01/2027** | era 01/12/2026 |
| Duimp e NF-e de importação de bens | **01/01/2027** | não mudou |
| NF-e com fornecimento monofásico | **01/01/2027** | não mudou |
| DeRE: eventos transacionais | **01/01/2027** | novo |
| NFS-e de plataformas e subitens 1.03, 1.05, 1.09 e 16.01 (alíneas a a c) | **01/03/2027** | era 01/12/2026 |
| BP-e metropolitano e aéreo | **01/03/2027** | era 01/12/2026 |
| NF-e ABI (77) | **01/03/2027** | era 01/12/2026 |

Regras: [DFE-OBRIG-2026-08-03](../rules/DFE-OBRIG-2026-08-03.md), [DFE-OBRIG-2026-10-01](../rules/DFE-OBRIG-2026-10-01.md), [DFE-OBRIG-NFE-NAO-CONTRIB-ICMS](../rules/DFE-OBRIG-NFE-NAO-CONTRIB-ICMS.md), [DFE-OBRIG-2027-01-01](../rules/DFE-OBRIG-2027-01-01.md), [DFE-OBRIG-2027-03-01](../rules/DFE-OBRIG-2027-03-01.md).

## DeRE

- Eventos mensais (D-1101, D-1106, D-2101, D-1198, D-1199): a partir de **15/12/2026**, primeiro período **novembro de 2026**.
- D-1121 (deduções) e D-2102 (cotistas de fundos): a partir de **15/02/2027**, período janeiro de 2027.
- Entrega até o dia 15 do mês seguinte ([DERE-EVENTOS-MENSAIS](../rules/DERE-EVENTOS-MENSAIS.md)).

## Quem tem data própria

- **Simples Nacional:** NFS-e das alíneas d a h em **01/01/2027**; todo o resto (NF-e, NFC-e, CT-e, BP-e, NFS-e a a c) em **01/03/2027**. O Ato 4 original dizia 01/01/2027 para tudo ([DFE-OBRIG-SIMPLES-NACIONAL](../rules/DFE-OBRIG-SIMPLES-NACIONAL.md), regra antiga encerrada em [DFE-OBRIG-SIMPLES-NACIONAL-ATO4](../rules/DFE-OBRIG-SIMPLES-NACIONAL-ATO4.md)).
- **MEI:** não informa o grupo IBSCBS na NF-e ([NFE-SIMPLES-CAMPOS-2026-12-14](../rules/NFE-SIMPLES-CAMPOS-2026-12-14.md)).
- **Pessoa física contribuinte e produtor rural pessoa física:** só a partir de 01/01/2027 (Dec. 12.955, art. 115, § 3º).
- **Produtor rural pessoa física e TAC não contribuintes:** dispensados de CNPJ de 2027 a 2028 (Ato Conjunto 8). A dispensa de documento do nanoempreendedor está no domínio `rtc-legislacao`.
- **Produtor rural não contribuinte com sistemática estadual:** mantida até 31/12/2028; NF-e consolidada até 31/12/2027 ([ATO12-PRODUTOR-RURAL-TRANSITORIO](../rules/ATO12-PRODUTOR-RURAL-TRANSITORIO.md)).

## Armadilhas

- **Data de emissão × fato gerador.** O Ato vale pelo fato gerador; as regras de validação olham a data de emissão. Nota emitida depois por fato anterior segue o fato.
- **Ato Conjunto 7 × Ato Técnico Conjunto 7.** O Ato Conjunto RFB/CGIBS 7, de 11/11/2026, é o do cronograma. O Ato Técnico Conjunto 7, de 28/09/2026, aprovou a NT 009 da NFS-e. Material de terceiros mistura os dois.
- **"Pode omitir até 31/12/2026."** Circula em sites atribuída ao Ato 4. O texto do Ato 4 não diz isso. A data está nas perguntas frequentes da NFS-e (NFSE-FAQ-20261124, 15.1), e só quer dizer que a nota não é rejeitada: a falta do grupo continua sendo desconformidade, sujeita a sanção.

## Quando isto importa na prática

Antes de dizer a um cliente que "a nota já tem de sair com IBS e CBS", confira o modelo, o regime (Simples tem data própria) e a data do fato gerador. Para o sistema, separe a obrigação (que já existe) da rejeição (que vem por etapas — ver [validacao-e-rejeicao-na-rtc.md](validacao-e-rejeicao-na-rtc.md)).

## Relacionados

- [validacao-e-rejeicao-na-rtc.md](validacao-e-rejeicao-na-rtc.md)
- [outros-documentos-cte-nfse-bpe.md](outros-documentos-cte-nfse-bpe.md)
- [simples-nacional-no-documento.md](simples-nacional-no-documento.md)
