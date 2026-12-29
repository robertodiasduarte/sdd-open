# CT-e, NFS-e, BP-e e os demais documentos

> **O que é:** o que a reforma muda nos documentos fiscais além da NF-e: o leiaute vigente de cada família, as regras de emissão do Ato Conjunto 12, os prazos de cancelamento e o que ainda está em aberto. A NFS-e entra só com o que foi conferido na fonte oficial.
> **Fonte:** Ato Conjunto 12/2026; NT CT-e 2026.004 v1.02; NT BP-e 2026.004 v1.02 e 2026.006 v1.00; NT 009 v1.02, Anexo VI v1.04.02 e NT 011 da NFS-e; comunicados do CGNFS-e — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** leiautes em produção em 2026-12-08 (NFS-e) e 2026-12-14 (CT-e e BP-e); Ato 12 publicado em 2026-12-14, com prazos de cancelamento a partir de 2028-01-01.

## Por que isto existe

O Ato Conjunto 12 regula a emissão dos 18 documentos fiscais da reforma, em 22 capítulos (arts. 1º a 208). Cada família tem a sua nota técnica e o seu portal: NF-e, CT-e e BP-e no Portal NF-e e na SVRS; NFS-e no portal nacional da NFS-e.

## Prazos de cancelamento (Ato 12)

| Documento | Prazo | Desde |
|---|---|---|
| NF-e, MDF-e | 24 h da autorização | 01/01/2028 |
| NFC-e | 30 min | 01/01/2028 |
| CT-e, CT-e OS | 168 h, se o transporte não começou | 01/01/2028 |
| BP-e | até o embarque (Não Embarque: 24 h do embarque) | 01/01/2028 |
| NFS-e, NF3e, NFCom | até o 5º dia do mês seguinte | 01/01/2028 |
| NFGas, NFAg, NF-e ABI, NFS-e Via | até o 5º dia do mês seguinte | publicação (fora do art. 208) |
| DC-e | 24 h (15 dias se plataforma ou Correios) | publicação |
| GTV-e | 45 dias | publicação |

Regra: [ATO12-CANCELAMENTO-PRAZOS-2028](../rules/ATO12-CANCELAMENTO-PRAZOS-2028.md). Até 2027 vale o prazo da documentação técnica anterior, não conferido aqui. Que os seis últimos valham desde a publicação é leitura desta base, porque não estão no art. 208.

## CT-e e CT-e OS

- **NT CT-e 2026.004 v1.02 ("Valor Líquido")**, produção em 14/12/2026 ([CTE-FIM-FSDA-EPEC-GLOBALIZADO](../rules/CTE-FIM-FSDA-EPEC-GLOBALIZADO.md)):
  - acaba a contingência FS-DA (salvo MG) e o EPEC; nasce a contingência offline (depois de 168 h, autorização fora de prazo);
  - CT-e Globalizado passa a ser rejeitado;
  - evento 211110 do tomador para crédito presumido na contratação de TAC ou MEI, e estorno 211111;
  - valor líquido (sem tributos), multa e juros, IBS e CBS por item no CT-e Simplificado;
  - vTotDFe sem somar IBS e CBS em 2026.
- **Ato 12:** substituição do CT-e só depois do evento Prestação de Serviço em Desacordo, em até 45 dias; o substituto sai em até 60 dias da autorização do original, uma vez só.
- Outras NTs no portal: 2025.001 v1.14b, 2026.001 (vinculação), 2026.002 e 2026.005 (Simples). Não lidas.

## BP-e

- **NT BP-e 2026.004 v1.02**, produção em 14/12/2026: valor líquido, vTotDFe sem IBS e CBS em 2026, multa e juros, evento Fornecimento Não Realizado (112140).
- **NT BP-e 2026.006 v1.00:** Confirmação do Embarque (110130) e seu cancelamento (110131), produção em 03/2027. A emissão do BP-e é tratada como pagamento antecipado; o fato gerador se consolida na viagem. Se a alíquota muda entre a venda e o embarque, o grupo gIBSCBS vai no evento.
- **Ato 12:** um BP-e por passageiro e por assento.
- **Em conflito:** a Confirmação do Embarque não está no rol de eventos do BP-e do Ato 12 (art. 76); e a NT 2026.004 fala em "todos os modais" para o 112140, mas ainda diz que o autor é o emissor do BP-e TA.
- **O número 2026.006** é vinculação ao pagamento na NF-e e Confirmação do Embarque no BP-e. Número de NT não identifica o tema fora da família.

## NFS-e nacional (só o confirmado)

- **Leiaute vigente: NT 009 v1.02** com Anexo VI v1.04.02, em produção desde 08/12/2026 (leiaute 1.02 da DPS). O leiaute 1.01 (NT 004 e NT 007) continua em produção em paralelo, sem data de desligamento ([NFSE-LEIAUTE-NT009-PRODUCAO](../rules/NFSE-LEIAUTE-NT009-PRODUCAO.md)).
- **Na NT 009:** CST e cClassTrib (os mesmos da NF-e) antes do grupo gIBSCBS; o detalhe só quando o indicador ind_gIBSCBS manda (CST 400, 410 e 820 dispensam); notas de ajuste (finNFSe, tpNFSeDebito, tpNFSeCredito); Simples (opSimpNac 4 "optante pendente", regApIBSCBSSN, cAtvSN); gPgtoVinc; CNPJ alfanumérico.
- **Falta do grupo IBS/CBS:** o comunicado de 29/10/2026 diz que o Ambiente Nacional **não rejeita**. A planilha de regras do Anexo VI traz a **E0855**, que exige IBS/CBS a partir da competência 01/10/2026. Conflito aberto ([NFSE-SEM-REJEICAO-IBSCBS-ADN](../rules/NFSE-SEM-REJEICAO-IBSCBS-ADN.md)).
- **"Pode omitir até 31/12/2026":** as perguntas frequentes do portal (15.1) dizem que, até essa data, a falta do grupo não rejeita a nota, mas evidencia desconformidade, sujeita a sanção. Não é dispensa.
- **Emissor Nacional obrigatório** para ME e EPP do Simples desde 01/11/2026 (Resolução CGSN 191), vedado em operação sujeita só ao ICMS, e (Ato 12, art. 28) para operação não tributada pelo ISS, MEI e NFS-e de ajuste.
- **Ato 12:** correção só por substituição; eventos de confirmação ou rejeição por fornecedor, adquirente e intermediário, com Confirmação Tácita pelo fisco, sem prazo fixado; DPS em até 7 dias da competência se o emissor estiver fora do ar (limite: 5º dia do mês seguinte); NFS-e da taxa condominial dispensada até 31/12/2028.
- **NT 011 v1.00 (11/12/2026):** NFS-e Digi para plataformas e streaming (subitens 1.03, 1.05 e 1.09), com vigência a definir em ato conjunto.
- **Erro do portal:** o regulamento E1000 devolve os erros da Calculadora RTC desde 24/04/2026.

## Outros pontos do Ato 12

- NFC-e: vedada a partir de R$ 200.000,00; identificação obrigatória a partir de R$ 10.000,00; só dá crédito com CNPJ do adquirente ([ATO12-NFCE-LIMITES](../rules/ATO12-NFCE-LIMITES.md)).
- Compras governamentais: documento do fornecimento separado do documento do pagamento (art. 206).
- Contingência sem transmissão posterior deixa a operação desacobertada (Dec. 12.955, art. 123, II).

## Quando isto importa na prática

Para transportadoras (fim do EPEC e do FS-DA já valendo), prestadores de serviço (dois leiautes da NFS-e convivendo, Emissor Nacional para o Simples) e empresas de ônibus e aviação (Confirmação do Embarque em 2027).

## Relacionados

- [cronograma-de-obrigatoriedade-por-documento.md](cronograma-de-obrigatoriedade-por-documento.md)
- [../patterns/localizar-nota-tecnica-vigente.md](../patterns/localizar-nota-tecnica-vigente.md)
