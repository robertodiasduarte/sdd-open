# Plano da 1ª atualização real das bases RTC (data-base nova: 2026-12-23)

> Bases: `sdd/kb/rtc-legislacao` e `sdd/kb/rtc-documentos-fiscais`, data-base anterior 2026-12-19, ambas PENDENTE DE REVISÃO.
> Procedimento: "Atualização da base mãe" (`.agents/skills/sdd-rtc-review/references/procedimento.md`): ingerir → revisar → semente → versão.
> Este plano não grava nada. As citações, páginas e SHA-256 estão nos 4 relatórios de leitura desta pasta (LEITURA_*.md).
> Os documentos foram lidos como dado, em fonte oficial; o que é interpretação ficou em "Dúvidas para o contador".

## O que foi lido

| Leitura | Documentos lidos | Regras existentes afetadas | Regras novas | Dúvidas | Novo depois de 19/12 |
|---|---|---|---|---|---|
| NF-e (Portal Nacional) | 7 + 2 planilhas | 10 (5 de conteúdo, 5 só fonte ou nota) | 8 | 8 | nada (último: 18/12) |
| CT-e e BP-e (SVRS) | 12 | 7 (regras e conceitos) | 8 | 7 | nada (último: 04/12) |
| NFS-e nacional | 9 | 7 | 5 (+1 opcional) | 6 | Anexo X (NFS-e Digi) e guia da NFS-e Via |
| Legislação e atos | 20 na íntegra + 10 só cabeçalho | 16 entradas | 10 | 9 | Atos Conjuntos 19 a 23, ATC 16 e 17, Res. CGSN 199, Res. CAS-SUFRAMA 540 |

Conferido por mim, além dos leitores: o trecho riscado da NT 2026.008 (p. 5, a observação do vProd está riscada em vermelho);
os valores da Portaria MF 3.074 e da 3.543 no texto do DOU (gasolina R$ 0,7925 e R$ 0,8404 por litro); o SHA-256 novo das
NT 2026.004 v1.02 de CT-e e de BP-e (dois downloads iguais, ambos diferentes do catálogo de 19/12).

## Ingestão em 5 lotes

Cada lote: ingerir com a `/sdd-kb` (regras, `alcance.json`, catálogo, `log.md` como `ingerir`, "Alterado desde a última
revisão"), validar com `validate_kb.py`, e só então a sua revisão do lote.

1. **NF-e.** Principais:
   - NT 2026.008 v1.02: vProd sem IBS, CBS e IS; vItem soma os tributos a partir de 2027; campos de valor líquido em
     produção desde 14/12/2026; grupo NB01 (ICMS previsto) obrigatório em 01/03/2027 (homologação 01/02/2027).
     Fecha a divergência do vItem que a base deixou aberta.
   - NT 2026.007 v1.11: NF-e 55 sem IE, só na SVRS, para o contribuinte só de IBS/CBS (produção 16/11/2026); abre exceção
     na NFE-UB12-10-PRODUCAO-SEM-REJEICAO (para esse emitente o grupo IBSCBS é obrigatório).
   - NT 2026.009: CFOP 1.949 e 2.949 aceitos nas notas de crédito 03 e 06 desde 17/09/2026.
   - NT 2026.010 v1.10 (DANFE da reforma): produção "até 01/2027", sem dia.
   - IT 2026.001, 2026.002 e 2026.003: sem mudança de alíquota; tabela de meios de pagamento; NF-e ABI v1.01.
2. **CT-e e BP-e.** Principais:
   - a rejeição 310 (falta do grupo IBS/CBS) está como "implementação futura" em produção nas duas famílias;
   - o Simples no CT-e e no BP-e é validado desde 14/12/2026, com rejeições de estrutura (1090 a 1092, 1100 a 1112);
   - a vinculação ao pagamento nessas famílias está em produção desde 04/05/2026 (a base diz 14/12/2026);
   - cada evento tem cancelamento próprio (110301, 412141, estorno 211111);
   - datas novas: pagamento antecipado e ISUF/CBS zero em ALC/ZFM (31/08/2026), vICMSPrevisto (01/03/2027),
     CT-e de multa e juros (14/12/2026).
3. **NFS-e.** Principais:
   - "até 31/12/2026" existe em fonte oficial (FAQ 15.1), como comunicado, não norma; a planilha de produção 1.02 mantém
     a E0855, que rejeita a partir da competência 10/2026: a base registra as duas;
   - a produção 1.02 cobre só os releases 1 a 3 (campos do Simples e gPgtoVinc ainda não);
   - NFS-e Digi segue sem data (NT 011 e notícia de 19/12);
   - NFSE-SIMPLES-EMISSOR-NACIONAL (editada em 2026-12-23) confere com as regras E0039 e E0163;
   - regras novas: API do DANFSe suspensa desde 03/08/2026, DANFSe Especial, PIS/COFINS no DANFSe só até 2026,
     vTotNF a partir de 2027 (E1555), cIndOp pelo Anexo VII desde 01/11/2026.
4. **Legislação.** Principais:
   - CBS sobre combustíveis em 2027 já tem ato: Portaria MF 3.074 (efeitos no 91º dia após 09/10/2026) e 3.543
     (novos valores a partir de 01/03/2027); sai da lista de pendências do `index.md`;
   - IN RFB 2.355/2026 (PUC: créditos de PIS/Cofins contra a CBS) e Res. CGSN 194/2026 lidas em fonte primária;
   - novos de 20 a 23/12: Atos Conjuntos 19 a 23 (importação, incorporação imobiliária, PcD/TEA, seguros), Res. CGSN 199,
     Res. CAS-SUFRAMA 540, ATC 16 e 17;
   - split payment e IS de 2028 continuam sem data (o projeto de lei das alíquotas do IS vai até 31/05/2027).
5. **Catálogo.** Recapturar as NT 2026.004 v1.02 de CT-e e de BP-e (SHA-256 mudou; título "GTV-e" errado, o certo é
   "CT-e Simplificado"); catalogar cada documento novo; para o Planalto e o DOU, usar o mesmo extrator de texto da captura
   de 19/12, para os hashes se compararem.

## As 30 dúvidas

Proposta: nenhuma trava a ingestão. A base padrão registra o que as fontes oficiais dizem; onde elas divergem, a base
registra as duas, com citação, na seção de divergências do `index.md` e na própria regra, sem escolher. A interpretação de
cada aluno vai para a `rtc-proprio` dele. As 30 dúvidas estão, com a citação, na seção 5 de cada LEITURA_*.md.

Cinco pedem a sua leitura antes de a regra ser escrita, porque mudam uma data ou um valor que a regra afirma:
1. Combustíveis: o 91º dia da Portaria 3.074 cai em 07 ou em 08/01/2027? E de 01/01/2027 até lá, qual CBS vale?
2. Combustíveis: as ressalvas do Anexo antigo (biodiesel da agricultura familiar, GLP até 13 kg) sumiram no Anexo novo?
3. Atos Conjuntos 19 a 23: o site do CGIBS diz publicados em 22/12, mas a busca do DOU não os acha. Que data de vigência?
4. NFS-e: a E0855 (rejeita desde 10/2026) contra o comunicado e o FAQ (não rejeita até 31/12/2026), para os endpoints 1.02.
5. Split no NF-e: rejeição 1003 (IT 2026.001) ou 1273 (NT 2026.006) para o meio de pagamento inválido?

## O que ficou por ler

Tabela de CFOP do IT 2023.002 v2.10 (coluna indExcIBSCBS); Tabela de Códigos da NF-e ABI v1.01; cores da NT 2026.007; Anexo
VIII e Anexo C da NFS-e; Atos Conjuntos 9, 11, 13, 14 e 16 (só cabeçalho); Ato Técnico Conjunto 2/2026 (citado pela NT do
BP-e TA); histórico do FAQ da NFS-e (a API negou).
