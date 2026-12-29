# Localizar a nota técnica vigente e atualizar o sistema

> **Resolve:** saber qual versão de nota técnica, informe técnico e tabela vale hoje para cada documento fiscal, e o que conferir quando sai uma versão nova.
> **Fonte:** Portal NF-e (Notas Técnicas, Informes Técnicos, Diversos), portal SVRS de DF-e, portal da NFS-e nacional, capturados em 2026-12-19 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** a lista do passo 1 reflete 2026-12-19; depois dessa data, refaça o passo 2.

## Quando usar

- Toda semana ou toda quinzena, para ver se saiu versão nova.
- Antes de uma virada de etapa (14/12/2026, 18/01, 02/02, 22/03, 05/04 e 26/04/2027).
- Quando o fornecedor do ERP diz que "já atualizou para a NT".

## Quando NÃO usar

- Para lei, regulamento ou ato conjunto: é o domínio `rtc-legislacao`.

## Passo a passo

1. **Parta da lista vigente em 19/12/2026:**

| Documento | Nota técnica / tabela | Versão |
|---|---|---|
| NF-e e NFC-e (leiaute RTC) | NT 2025.002 | v1.61 |
| Tabelas CST e cClassTrib | IT 2025.002 e planilha | v1.71 (30/10/2026) |
| Crédito presumido | planilha cCredPres | v1.70 |
| Eventos da RTC | NT 2026.011 | v1.00 |
| Imposto Seletivo | NT 2026.013, IT 2026.004, tabelas cClassTribIS e NCM do IS | v1.00 |
| Vinculação ao pagamento (split) | NT 2026.006 | v1.02 |
| Simples Nacional | NT 2026.005 | v1.01 |
| CT-e (valor líquido) | NT CT-e 2026.004 | v1.02 |
| CT-e (RTC) | NT CT-e 2025.001 | v1.14b (não lida aqui) |
| BP-e | NT BP-e 2026.004 e 2026.006 | v1.02 e v1.00 |
| NFS-e nacional | NT 009 + Anexo VI | v1.02 + v1.04.02 |
| NFS-e Digi | NT 011 | v1.00, sem vigência |

2. **Confira cada portal** pela página de listagem (não por busca na internet): Portal NF-e → Notas Técnicas e Informes Técnicos; SVRS → documentos do CT-e e BP-e; portal da NFS-e → documentação atual.
3. **Versão nova?** Abra o **histórico de alterações** no começo da NT e o **cronograma** (tabela de datas por RV). Anote: RVs criadas, alteradas, removidas; datas de homologação e produção; códigos de rejeição novos ou reaproveitados.
4. **Compare com esta base.** Para cada mudança, ache a regra em [RULE_MAP.md](../RULE_MAP.md). Mudou a data ou o texto? A regra antiga ganha `ate:` e nasce outra — não se edita o passado.
5. **Peça ao ERP** a versão do schema (PL) que ele usa e a data em que entrou em homologação. Compare com o cronograma.
6. **Teste em homologação** antes da data de produção da etapa.

## Como saber que deu certo

A versão de cada linha do passo 1 confere com o portal, e o ERP declara o mesmo schema.

## Armadilhas comuns

- **Número de NT não identifica o tema fora da família:** a 2026.006 é split na NF-e e Confirmação do Embarque no BP-e; a 2026.004 é Imposto Seletivo (IT) na NF-e e valor líquido no CT-e.
- **Data no nome do arquivo não prova vigência.** Vale o cronograma dentro da NT.
- **Site de terceiro com data "oficial":** procure a data no portal do órgão. A "omissão permitida até 31/12/2026" da NFS-e está nas perguntas frequentes oficiais, mas com outro sentido: a nota não é rejeitada, e a desconformidade continua.
- **Cor no PDF:** texto riscado ou destacado indica o que mudou; a leitura da cor é sujeita a erro (ver registro de captura).

## Relacionados

- [cronograma-de-obrigatoriedade-por-documento.md](../concepts/cronograma-de-obrigatoriedade-por-documento.md)
- [outros-documentos-cte-nfse-bpe.md](../concepts/outros-documentos-cte-nfse-bpe.md)
