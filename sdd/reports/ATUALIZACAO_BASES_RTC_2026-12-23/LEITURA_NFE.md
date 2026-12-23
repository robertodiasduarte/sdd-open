# Relatório de leitura — Portal Nacional da NF-e — base `rtc-documentos-fiscais`

Data da leitura: 2026-12-23. Data-base da base: 2026-12-19.
Escopo: documentos do Portal Nacional da NF-e que a base ainda não catalogou. Só leitura; nada foi editado no repositório.
Método: download por `exibirArquivo.aspx?conteudo=<id>` com o cookie do portal (o mesmo método do `registro-captura-2026-12-19.txt`); SHA-256 do arquivo como baixado; texto extraído com `pdftotext` (com e sem `-layout`); planilhas lidas como XML de dentro do .xlsx, sem abrir em programa e sem executar nada. Os arquivos ficaram na subpasta `dl/` desta pasta de trabalho.
Leitura de cor: as páginas em que a regra depende de texto riscado ou destacado foram renderizadas em PNG e conferidas a olho (NT 2026.008, p. 5 a 8; NT 2026.009, p. 5; NT 2026.010, p. 3). Convenção vista: riscado em vermelho = removido; fundo amarelo ou verde = texto novo.
Conferência cruzada: a NT 2026.006 v1.02 foi baixada de novo só para conferir um código de rejeição; o SHA-256 bate com o do CATALOGO (`4d039fe4…eb1d`), o que mostra que o método de download dá o mesmo arquivo da captura de 19/12.

---

## 1. Inventário

### 1.1 O que existe no portal desde 2026-09-01 ligado à reforma

Fonte: listas do portal (Notas Técnicas, Informes Técnicos, Documentos > Diversos) baixadas em 2026-12-23.

| Publicação | Documento | Tema | Situação na base |
|---|---|---|---|
| 18/12/2026 | NT 2026.013 v1.00 | Imposto Seletivo na NF-e/NFC-e | catalogada |
| 18/12/2026 | IT 2026.004 v1.00 + tabelas NCM do IS e cClassTribIS | Imposto Seletivo | catalogados |
| 09/12/2026 | NT 2025.002 v1.61 | leiaute RTC | catalogada |
| 07/12/2026 | NT 2026.011 v1.00 | eventos RTC | catalogada |
| 07/12/2026 | **NT 2026.010 v1.10** | modelo do DANFE (modelo 55) para a RTC | **lida aqui** |
| 04/12/2026 | NT 2025.002 v1.60 | leiaute RTC (não vigente) | substituída pela v1.61 |
| 02/12/2026 | **NT 2026.008 v1.02** | valor líquido do produto | **lida aqui** |
| 02/12/2026 | NT 2026.006 v1.02 | vinculação ao pagamento (split) | catalogada (rebaixada só para conferência) |
| 02/12/2026 | NT 2026.005 v1.01 | Simples Nacional | catalogada |
| 30/10/2026 | **NT 2026.007 v1.11** | LCC-RFB, CCC e emissão por contribuinte exclusivo do IBS/CBS | **lida aqui** |
| 30/10/2026 | **IT 2026.003 v1.00** | Tabela de Códigos da NF-e ABI v1.01 | **lido aqui** |
| 30/10/2026 | IT 2025.002 v1.71 + tabela cClassTrib | cClassTrib e CST | catalogados |
| 30/10/2026 | NT 2026.008 v1.01, 2026.006 v1.01, 2026.005 v1.00, 2025.002 v1.53 | versões anteriores | não vigentes |
| 01/10/2026 | NT 2026.007 v1.10, 2026.008 v1.00, 2026.010 v1.00, 2025.002 v1.52; IT 2025.002 v1.70 + tabelas | versões anteriores | não vigentes (a tabela cCredPres de 01/10 segue vigente e está catalogada) |
| 09/09/2026 | **NT 2026.009 v1.00** | correção da RV I08-140 (CFOP de devolução) | **lida aqui** |
| 04/09/2026 | IT 2023.002 v2.10 + Tabela de CFOP | tabela de CFOP (tem a coluna `indExcIBSCBS` que a NT 2026.007 usa) | **não lida** (ver seção 6) |
| 25/08/2026 | **IT 2026.001 v1.01** | meios de pagamento da vinculação (split) | **lido aqui** |
| 12/05/2026 | **IT 2026.002 v1.00 + Tabela de Alíquotas da CBS** | alíquotas da CBS (anterior a 01/09, incluído por pedido) | **lidos aqui** |

Sem relação direta com a reforma, só listados: NT 2023.002 v1.02 (27/10/2026, fim da autorização assíncrona e da inutilização), NT 2026.002 v1.11 (01/10/2026, DANFE Simplificado Tipo 2), NT 2021.003 v1.50 e NT 2023.003 v1.40 (25/09/2026), IT 2024.001 v2.40 (03/09/2026, NCM).

### 1.2 O que é novo depois de 2026-12-19

Nada. O item mais recente nas três listas é de 18/12/2026 (NT 2026.013, IT 2026.004 e as duas tabelas do IS), todos já catalogados. Confere com o que o coordenador já tinha verificado.

---

## 2. Documentos lidos

URL base: `https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=<id>` (no id, espaço da lista = `+`, como no CATALOGO).

| ID | Título | Versão | Publicação no portal | URL (id) | Arquivo (Content-Disposition) | SHA-256 | Páginas |
|---|---|---|---|---|---|---|---|
| NT-2026.008-V1.02 | Nota Técnica 2026.008 — RTC, Valor Líquido (NF-e/NFC-e) | 1.02 (capa: novembro de 2026) | 02/12/2026 | `rOcNQUi7Alw=` | NFe_NT_2026.008_v1.02_RTC_ValorLiquido.pdf | 49d4da8503c3e2bb6eee29c010dd9ad2d19baa1d416656687a3e3010e363d12e | 8 |
| NT-2026.009-V1.00 | Nota Técnica 2026.009 — Alteração de Regra de Validação de CFOP | 1.00 (setembro de 2026) | 09/09/2026 | `ADlgg2xjMZI=` | NT2026.009_v1.00_Alteracao_RV_CFOP.pdf | 50b7dec40bba8928b4d544feb4fdbd8c8bac16e37c99d926ddb2834cf246f15d | 5 |
| NT-2026.010-V1.10 | Nota Técnica 2026.010 — DANFE Reforma Tributária (modelo 55) | 1.10 (dezembro de 2026) | 07/12/2026 | `bKlqICSxX2g=` | NT2026.010_v1_10_DANFE MOD 55_RTC.pdf | dec1f729551516cd52260b81f476c3f2c2339f01d1810b65bd83456a5001c720 | 12 |
| NT-2026.007-V1.11 | Nota Técnica 2026.007 — Emissão por Contribuinte exclusivo do IBS/CBS (LCC-RFB e CCC) | 1.11 (outubro de 2026) | 30/10/2026 | `HXzgTeht+5Q=` | NFe_NT2026.007_v1.11 - Emissão NF-e sem IE.pdf | b13006ce48488111ac077356e137817545957db6748cdf41a3eeea21818dd4e8 | 11 |
| IT-2026.001-V1.01 | Informe Técnico 2026.001 — Tabela de Meios de Pagamento para Vinculação Pgto | 1.01 (agosto de 2026) | 25/08/2026 | `vZg2QuZtVg0=` | IT 2026.001 v.1.01 - Tabelas de Meios.pdf | 1e58913755c4e617f30619448909dd9ef82b0c772bcd44dc85774e77bcd28900 | 3 |
| IT-2026.002-V1.00 | Informe Técnico 2026.002 — Tabelas: Alíquota da CBS | 1.00 (12/05/2026) | 12/05/2026 | `p3diw3stE7w=` | IT 2026.002 v.1.00 - Tabela de Aliquotas da CBS.pdf | 80a40a1a5fac20f0e798467eab4e5a3a68732211e5db850469a64bac75fd07ca | 4 |
| TAB-ALIQCBS-V1.00 | Planilha "Tabela de Alíquotas da CBS" (Documentos > Diversos), referente ao IT 2026.002 | 1.00 | 12/05/2026 | `LRksVAMl7nQ=` | IT 2026.002 v.1.00 - Aliquotas da CBS.xlsx | 33f17aa3322de841c7cb7bd469a2785d34cea34fadd0571e18bd8f7c88872f3b | 1 aba ("Planilha1") |
| IT-2026.003-V1.00 | Informe Técnico 2026.003 — NF-e ABI: Tabela de Códigos v1.01 e revogação da v1.00a | 1.00 (outubro de 2026) | 30/10/2026 | `ubZJ18I0T78=` | NFeABI_Informe Técnico NFe ABI 2026.003 - v1.pdf | 2118c85b0d7a03fa2daccc65c1ccdf7cff2cdd052d95261e49bd6f95167f0581 | 3 |
| TAB-MEIOSPAG-2026-03-06 | Planilha "Tabela de Meios de pagamento" (Diversos), só para conferir os códigos do IT 2026.001 | publicada em 06/03/2026 | 06/03/2026 | `uekMIW1ydFM=` | Tabela_de_meios_de_pagamento - 04032026.xlsx | f85d4a6d50390f824921703d166d3f2f4ec637b7244fa922248ef14e782d8a2d | 1 aba ("Plan1") |

Conferência, sem documento novo: NT-2026.006-V1.02 (`G/xTZsy3NEA=`), SHA-256 4d039fe427cb386f8c8eb55d1d580a2e83d01c02a7fe3eaedf6b4a358dc8eb1d, igual ao CATALOGO.

Conteúdo das planilhas:
- TAB-ALIQCBS-V1.00: "Ano | Alíquota" → `2026 | 0,009` (valor gravado 8.9999999999999993E-3, isto é, 0,9%); `2027 | aguarda legislação`. Não há linha para 2028 em diante.
- TAB-MEIOSPAG-2026-03-06: códigos tPag 01 a 05, 10 a 24, 90, 91 e 99. Os códigos 23 (Pix Automático) e 24 (TEF "Book Transfer") já estão na tabela, com `dIniVig` 04/05/2026 (data serial 46146 do Excel).

---

## 3. Mudanças por regra

Cada entrada traz: o que a base diz hoje (arquivo:linha), o que o documento diz (página, trecho literal curto) e a mudança proposta.

### 3.1 `concepts/grupo-ibscbs-e-totais-da-nfe.md` e `index.md` — ponto não fechado do vItem (VB01-10): **fechado pela NT 2026.008**
- Base hoje: `concepts/grupo-ibscbs-e-totais-da-nfe.md:66` — "A regra do vItem (VB01-10, ainda "implementação futura") diz que `vProd` "contém vIBS, vCBS e vIS" […] A forma exata de somar depende de a NT 2026.008 ser lida, o que não foi feito. Marcado como não confirmado." e `index.md:62` — "vItem (VB01-10). A NT diz que vProd "contém vIBS, vCBS e vIS" […] Esta base registra a fórmula como está na NT, sem interpretar."
- Documento: NT 2026.008 v1.02, p. 7 (VB01-10) e p. 8 (VB01-20): o trecho "(contém vIBS, vCBS e vIS)" está **riscado em vermelho** (removido; conferido a olho na p. 7 e na p. 8); as linhas "(+) vIBS", "(+) vCBS", "(+) vIS", "(+) vTotIBSMonoItem", "(+) vTotCBSMonoItem" e as exceções estão em amarelo (novas). Exceções: "Exceção 1: Em 2025 e 2026 não somar vIBS, vCBS, vIS, vTotIBSMonoItem, vTotCBSMonoItem." e "Exceção 2: Esta regra não se aplica nas operações de importação (CFOP inicia com "3")." Continua "Observação: Implementação Futura.", sem data. Histórico (p. 3): v1.01 "Regras de validação alteradas: VB01-10, VB01-20" com implantação "Implementação Futura".
- Também: NT 2026.008 p. 5, campo I11 vProd: a observação "A partir de 2027, os valores de IBS, CBS e IS compõem o Valor Total Bruto, exceto nas notas de importação." está **riscada em vermelho** (removida). E p. 4 (Introdução): "No campo vProd deve ser informado o valor total do produto ou serviço, desconsiderados os valores de IBS, CBS e IS"; "No campo vItem deve ser informado o valor total do item, incluindo todos os tributos"; "vNFTot […] soma do valor total dos itens (vItem)".
- Mudança proposta: tirar a marca de "não confirmado"; registrar que vProd **não** contém IBS, CBS e IS, e que a fórmula do vItem (VB01-10/VB01-20, rejeição 1105) soma vIBS, vCBS e vIS (e, no VB01-10, vTotIBSMonoItem e vTotCBSMonoItem) a partir de 2027, sem somar em 2025–2026 e sem aplicar na importação; a RV de fórmula segue sem data de produção. Remover a linha 62 de "Conflitos" do `index.md` (ou movê-la para resolvido) e tirar "NT 2026.008" da lista de não lidos (`index.md:76`).

### 3.2 `rules/NFE-RV-ETAPA3-2027-04-26.md` — separar VB01-05 (data) de VB01-10/20 (sem data)
- Base hoje: linha 22 — "Passam a valer VB01-05 (vItem obrigatório com gIBSCBS, 1137), W60-05 […] e W60-10 […]".
- Documento: NT 2026.008 v1.02, p. 3: v1.02 "Alteração da data de implantação em Produção — 14/12/2026 (exceto RV NB01-30, VB01-10 e VB01-20)"; p. 7–8: VB01-10 e VB01-20 "Observação: Implementação Futura."
- Mudança proposta: acrescentar em "Como esta base aplica" que a etapa de 26/04/2027 exige a **presença** do vItem (VB01-05), mas a **fórmula** do vItem (VB01-10 e VB01-20, rejeição 1105) é da NT 2026.008 e continua "implementação futura", sem data publicada; fonte NT-2026.008-V1.02, p. 3 e 7–8.

### 3.3 `rules/NFE-UB12-10-PRODUCAO-SEM-REJEICAO.md` — exceção para o emitente sem IE (UB12-11)
- Base hoje: linha 3 do título e linha 22 — "Em produção, a NF-e sem o grupo IBSCBS não é rejeitada"; "A RV UB12-10 está como implementação futura para produção."
- Documento: NT 2026.007 v1.11, p. 8, RV UB12-11 (modelo 55): "Se não informada a IE do emitente (tag: emit/IE): - Não informado grupo de imposto IBS e CBS (tag: det/imposto/IBSCBS). Observação: Regra de validação exclusiva da SVRS." — rejeição 162 "Grupo IBS/CBS obrigatório para contribuinte exclusivo do IBS/CBS [nItem:999]". Cronograma (p. 3): v1.11 homologação "Até 26/10/2026", produção "16/11/2026".
- Mudança proposta: acrescentar a exceção — desde 16/11/2026 (produção; homologação até 26/10/2026), a NF-e modelo 55 **sem IE do emitente**, autorizada na SVRS, **é rejeitada** (162) se o item não traz o grupo IBSCBS; a regra geral (sem rejeição em produção) continua para quem informa IE.

### 3.4 `rules/DFE-OBRIG-NFE-NAO-CONTRIB-ICMS.md` — como o não contribuinte do ICMS emite
- Base hoje: linha 22 — "Para o sujeito passivo de IBS e CBS que não é contribuinte do ICMS, a obrigatoriedade da NF-e começa em 1º de dezembro de 2026." (fonte só o Ato Conjunto 4).
- Documento: NT 2026.007 v1.11, p. 4 (Resumo): "permitir que contribuintes exclusivos do IBS/CBS (não contribuintes do ICMS) possam emitir NF-e sem a informação da Inscrição Estadual (IE)"; p. 4 (Visão Geral): "A autorização da NF-e por parte dos contribuintes exclusivos da tributação do IBS/CBS será realizada de forma centralizada, somente pela Sefaz Virtual do Rio Grande do Sul (SVRS)."; p. 6 (leiaute C17): ocorrência "0-1", "Observação 2: Para emitente contribuinte exclusivo do IBS/CBS sem Inscrição Estadual na UF (não contribuinte do ICMS), não informar a IE." Produção 16/11/2026 (p. 3).
- Mudança proposta: acrescentar em "Como esta base aplica" o meio técnico — NF-e modelo 55 sem `emit/IE`, autorizada só na SVRS, em produção desde 16/11/2026 (antes da obrigação de 01/12/2026) — com link para a regra nova NFE-EMIT-SEM-IE-SVRS-2026-11-16 (seção 4) e a NT 2026.007 como segunda fonte.

### 3.5 `rules/SPLIT-YC-110300-PREPARATORIO.md` e `concepts/vinculacao-ao-pagamento-split-no-documento.md` — códigos aceitos em tpMeioPgto
- Base hoje: `concepts/vinculacao-ao-pagamento-split-no-documento.md:26` — "`tpMeioPgto` | 1-1 | meio de pagamento (Tabela Nacional, IT 2026.001)"; linha 30 — "Rejeições: 215 […], 1273 (meio de pagamento inválido), 1274 […]". A regra SPLIT-YC-110300-PREPARATORIO não lista códigos.
- Documento: IT 2026.001 v1.01, p. 3: "O grupo de informação da vinculação da transação de pagamento utilizará os seguintes códigos": 15 Boleto; 17 Pix QRCode; 18 TED; 20 PIX chave ou QRCode estático; 23 Pix automático*; 24 TEF / booktransfer* ("*Novos códigos que serão atualizados na tabela nacional"). "A utilização de um código diferente dos relacionados acima causará a rejeição 1003 – Tipo de Pagamento inválido". Cronograma (p. 3): v1.00 homologação "Abril/2026", produção "Maio/2026"; v1.01 sem data ("Adequação do IT para considerar todos os modelos de DFe"). A tabela nacional de 06/03/2026 já traz 23 e 24 com início de vigência 04/05/2026.
- Conflito: a NT 2026.006 v1.02, p. 8, RV YC05-10, dá "1273 Rejeição: Meio de pagamento inválido [nPag: 999]" (e p. 10, P26-10, 1273 para o evento); o IT diz 1003.
- Mudança proposta: no conceito e na regra, registrar que só os códigos 15, 17, 18, 20, 23 e 24 são aceitos em tpMeioPgto (YC05 e evento 110300), com fonte IT-2026.001-V1.01, p. 3; registrar o conflito 1273 (NT) × 1003 (IT) em "Conflitos" do `index.md`, adotando a NT (documento de leiaute) até teste em homologação. Tirar "IT 2026.001" da lista de não lidos.

### 3.6 `rules/NFE-ALIQ-TESTE-2026.md` — segunda fonte para 0,9% da CBS
- Base hoje: linha 22 — "Para documento emitido em 2025 e 2026, pIBSUF deve ser 0,1%, pIBSMun 0% e pCBS 0,9%".
- Documento: TAB-ALIQCBS-V1.00 — "2026 | 0,009" (0,9%); IT 2026.002 v1.00, p. 4: "divulgar tabela de alíquota da CBS a ser utilização nos documentos fiscais". NT 2026.010 v1.10, p. 4: "Em 2026 (fase de teste) – as alíquotas são fixas […] (0,1% para o IBS estadual e 0,9% para a CBS)."
- Mudança proposta: nenhuma no conteúdo; acrescentar TAB-ALIQCBS-V1.00 / IT-2026.002-V1.00 como fonte de apoio. **O IT 2026.002 não muda regra de alíquota.**

### 3.7 `rules/NFE-ALIQ-CBS-2027-TABELA.md` — a tabela do portal ainda diz "aguarda legislação"
- Base hoje: linha 26 — "O número vem da lei e da tabela de alíquotas da CBS publicada no portal, não da NT." (a tabela não está catalogada).
- Documento: TAB-ALIQCBS-V1.00 (publicada em 12/05/2026, a única nas listas em 23/12/2026): "2027 | aguarda legislação".
- Mudança proposta: catalogar a tabela e registrar que, em 23/12/2026, a tabela do portal não traz número para 2027. **Toca a lei:** o domínio `rtc-legislacao` (TRANS-CBS-2027 e TRANS-CBS-REF-2027) já registra a referência de 2027 pela Resolução do Senado 61/2026; a tabela do portal não foi atualizada. Avisar `rtc-legislacao` (ver Dúvidas).

### 3.8 `rules/NFE-ALIQ-IBS-2027-2028.md` — confirmação
- Base hoje: linha 22 — "Para documento emitido em 2027 e 2028, pIBSUF e pIBSMun devem ser 0,05% cada um."
- Documento: NT 2026.010 v1.10, p. 4: "A partir de 2027 — passa a haver cobrança efetiva, com o IBS à alíquota estadual de 0,05% e municipal de 0,05% no biênio 2027–2028 (art. 344), e a CBS conforme legislação vigente."
- Mudança proposta: nenhuma; fonte de apoio.

### 3.9 `rules/NFE-PISCOFINS-DISPENSADO-2027.md` — confirmação e acréscimo na nota de débito 06
- Base hoje: linha 26 — "Até 31/12/2026 a nota de débito de pagamento antecipado (tpNFDebito 06) ainda admite PIS e COFINS."
- Documento: NT 2026.008 v1.02, p. 6, B25-80 (rejeição 1001): "Exceção 2: tpNFDebito="06-Pagamento Antecipado" permite a informação do PIS, PISST, COFINS e COFINSST em NF-e com data de emissão em 2026." e, novas, "Exceção 3: […] permite a informação do IPI." e "Exceção 4: […] permite a informação do grupo ICMS/ICMSPrevistoPagtoAntecip (id: NB01)." B25-80 alterada com produção em 14/12/2026 (p. 3).
- Mudança proposta: acrescentar a NT 2026.008 como fonte do trecho do tpNFDebito 06; as exceções 3 e 4 vão para a regra nova NFE-NB01-ICMSPREVISTO (seção 4).

### 3.10 `rules/NFE-SIMPLES-CAMPOS-2026-12-14.md` — CRT conferido contra a LCC-RFB
- Base hoje: linha 26 — "A NT só traz RVs dos totais (1275, 1276, 1277, 1284); não há RV que obrigue tpRegimeIBSCBS ou cAtivSN."
- Documento: NT 2026.007 v1.11, p. 9, RV 12C21-20 (55/65, rejeição 180 "Código Regime Tributário do emitente diverge do cadastro na Receita Federal"): CRT 1 ↔ regTrib 1 (optante pelo Simples); CRT 2 ↔ regTrib 1; CRT 3 ↔ regTrib 9 (outros); CRT 4 (MEI) ↔ regTrib 2 (optante pelo MEI). "Exceção: Em Homologação, não rejeitar se CCC.indContribTeste=1." Produção 16/11/2026.
- Mudança proposta: acrescentar que, desde 16/11/2026, o CRT informado é conferido contra o regime na LCC-RFB (180); CRT errado barra a nota antes de qualquer campo do Simples. Fonte NT-2026.007-V1.11, p. 9.

### 3.11 `rules/DFE-OBRIG-2027-03-01.md` — NF-e ABI: sem mudança de data
- Base hoje: linha 22 — NF-e ABI (77) obrigatória a partir de 01/03/2027.
- Documento: IT 2026.003 v1.00, p. 3: publica a "Tabela de Códigos da NF-e ABI v.1.01" e revoga a "v.1.00a - Publicada em 25/08/2026". Muda a descrição de modOper "2. Arrematação, Adjudicação ou Remição" para "2. Arrematação Judicial, Adjudicação ou Remição"; altera as opções de `infOper/tpInstrumento` (sai "Carta de arrematação" e "Carta de adjudicação"); acrescenta códigos de `evDesfazimAlienac/tpDesfaz`.
- Mudança proposta: nenhuma na data; acrescentar em "Como esta base aplica" que a tabela de códigos vigente é a v1.01 (IT 2026.003, 30/10/2026). O IT diz que "as arrematações em leilão extrajudicial estão enquadradas na modalidade "1. Alienação em geral" com IBS e CBS devidos pelo vendedor ou transmitente" — **toca a lei** (sujeição passiva): vai para `rtc-legislacao`.

### 3.12 Conceitos, receitas e `index.md` tocados (sem mudança de regra)
- `concepts/notas-de-debito-credito-e-ajuste.md:24` (tpNFDebito 06): acrescentar o grupo NB01 (ICMS previsto) — ver regra nova.
- `concepts/eventos-da-rtc-na-nfe.md:15` ("Autorização na SVRS, salvo o 211122"): acrescentar que, desde 16/11/2026, **qualquer** evento de autoria do emitente sem IE vai para a SVRS (NT 2026.007, p. 11, RV 1P10-40, rejeição 188 "Evento de NF-e de contribuinte exclusivo do IBS/CBS deve ser autorizado na SVRS"; exceção série 890–919).
- `concepts/validacao-e-rejeicao-na-rtc.md` e `patterns/diagnosticar-rejeicao.md`: rejeições novas — 1278 a 1283 (NT 2026.008), 156 a 188 (NT 2026.007), 1105 (fórmula do vItem, sem data).
- `patterns/localizar-nota-tecnica-vigente.md`: acrescentar NT 2026.007 v1.11, 2026.008 v1.02, 2026.009 v1.00, 2026.010 v1.10 e IT 2026.001 v1.01, 2026.002 v1.00 e 2026.003 v1.00.
- `index.md:76`: tirar NT 2026.008, NT 2026.009, IT 2026.001 e "NT do DANFE" da lista de não lidos.
- `patterns/emitir-nota-de-debito-credito-ou-ajuste.md` e `concepts/notas-de-debito-credito-e-ajuste.md` (tpNFCredito 03 e 06): CFOP 1.949/2.949 aceitos — ver regra nova NFE-CFOP-I08-140.

Contagem: **10 regras existentes afetadas** (3.2 a 3.11), mais a seção 3.1, que fecha um ponto de conceito e uma linha de conflito do `index.md`. Delas, 5 mudam conteúdo (NFE-RV-ETAPA3-2027-04-26, NFE-UB12-10-PRODUCAO-SEM-REJEICAO, DFE-OBRIG-NFE-NAO-CONTRIB-ICMS, SPLIT-YC-110300-PREPARATORIO, NFE-SIMPLES-CAMPOS-2026-12-14) e 5 só ganham fonte ou nota (NFE-ALIQ-TESTE-2026, NFE-ALIQ-CBS-2027-TABELA, NFE-ALIQ-IBS-2027-2028, NFE-PISCOFINS-DISPENSADO-2027, DFE-OBRIG-2027-03-01). As tabelas em `tabelas/` (cst-ibs-cbs.json, ccredpres.json, cst-is.json) **não** são tocadas por nenhum dos documentos lidos. Nenhuma regra CCLASSTRIB-* nem EVT-* muda de conteúdo.

---

## 4. Regras novas propostas

Datas: homologação e produção sempre explícitas. Nomes no padrão da base.

1. **NFE-VALOR-LIQUIDO-2026-12-14** — Campos de valor líquido sem tributos na NF-e e na NFC-e (vUnComLiq, vProdLiq, vProdLiqTot) em produção desde 14/12/2026; facultativos.
   - Fonte: NT-2026.008-V1.02, p. 3 (cronograma), p. 5 (leiaute), p. 6 e 8 (RVs).
   - Diz: sequência I11a (0-1) com I11b `vUnComLiq` e I11c `vProdLiq`; total W01a `vProdLiqTot` (0-1). "Observação: Futuramente essa sequência será obrigatória." (p. 5). RVs: I11c-20 (1279, vProdLiq ≠ vUnComLiq × qCom em finNFe=1, tolerância 0,01), W01a-10 (1282, total ausente quando algum item tem vProdLiq), W01a-20 (1283, total ≠ soma). I11c-10 (1278, vProdLiq obrigatório) "Observação: Implementação futura." Removida a UB16-10.
   - Datas: v1.00 homologação até 26/10/2026; v1.02 produção **14/12/2026**. I11c-10 sem data.

2. **NFE-NB01-ICMSPREVISTO-2026-12-14** — Grupo NB01 "ICMS Previsto no Pagamento Antecipado" (vICMSPrevisto) na NF-e de pagamento antecipado, aceito desde 14/12/2026 e proibido nos demais casos.
   - Fonte: NT-2026.008-V1.02, p. 4, 5 e 6.
   - Diz: grupo NB01 (filho de N01, ocorrência 1-1) "utilizado exclusivamente" com "tpNFDebito = 06-Pagamento antecipado" ou "tpOperGov = 4-Recebimento do pagamento com fornecimento posterior"; NB02 `vICMSPrevisto` = "Valor do ICMS que incidirá no momento do fornecimento futuro", "Em cenários onde não haverá valor de ICMS devido no fornecimento, informar 0." NB01-10 (1280, proibido na NFC-e), NB01-20 (1280, proibido fora de ND 06 / tpOperGov 4). B25-80 passa a aceitar, na ND 06, PIS/COFINS (só emissão em 2026), IPI e o grupo ICMS/NB01.
   - Datas: produção **14/12/2026** (homologação até 26/10/2026).

3. **NFE-NB01-30-OBRIGATORIO-2027-03-01** — NB01 obrigatório na ND 06 e no tpOperGov 4: rejeição 1281 a partir de 01/03/2027 (homologação 01/02/2027).
   - Fonte: NT-2026.008-V1.02, p. 3 e p. 7: "Observação 1: Implantação em homologação em 01/02/2027. Observação 2: Implantação em produção em 01/03/2027."

4. **NFE-VITEM-FORMULA-SEM-DATA** — Fórmula do vItem (VB01-10 e VB01-20, rejeição 1105): vProd sem IBS, CBS e IS; a partir de 2027 somam-se vIBS, vCBS, vIS (e, fora do faturamento direto de veículo novo, vTotIBSMonoItem e vTotCBSMonoItem); não se aplica à importação; implementação futura.
   - Fonte: NT-2026.008-V1.02, p. 4, 7 e 8 (leitura de cor conferida a olho nas p. 5, 7 e 8). Status sugerido: confirmado no conteúdo, sem data.

5. **NFE-EMIT-SEM-IE-SVRS-2026-11-16** — Contribuinte exclusivo do IBS/CBS (sem IE) emite NF-e modelo 55 sem `emit/IE`, só na SVRS, desde 16/11/2026 (homologação até 26/10/2026).
   - Fonte: NT-2026.007-V1.11, p. 3 a 8 e 11.
   - Diz: definição (p. 4) "não informe a tag emit/IE; possua CNPJ com situação Cadastral "Ativa" […]; não possua Inscrição Estadual habilitada para ICMS na UF do emitente, conforme consulta ao CCC". RVs: C17-11 (166, só SVRS), C17-42 (156, NFC-e proibida; "Exceção: Regra de validação NÃO se aplica a partir de 2033"), C17-43 (157, CNPJ obrigatório), C18-50 (158, IEST proibida), I08-191 (159, CFOP só da tabela `indExcIBSCBS` do IT 2023.002), N01-10 (161, ICMS e ICMSUFDest proibidos, salvo finNFe=4 e tpNFCredito=03), UB12-11 (162, IBSCBS obrigatório), 1C17-02 (163, emitente tem IE ativa no CCC), 1C17-04 (164, situação irregular na UF), 1P10-40 (188, eventos do emitente sem IE só na SVRS). C17-10 (IE nula) excluída; B02-10, C12-10, B25-90 e P12-40 ganham exceção na SVRS.

6. **NFE-LCC-RFB-2026-11-16** — Situação do CNPJ na LCC-RFB conferida na autorização (emitente, destinatário, retirada, entrega e autor de evento) desde 16/11/2026, com a LCC de produção mesmo em homologação.
   - Fonte: NT-2026.007-V1.11, p. 5 e 9 a 11. RVs 12C02-10/20 (178/179), 12C21-20 (180, CRT × regTrib), 12E02-10/20 (181/182), 12F02-10/20 (183/184), 12G02-10/20 (185/186), 1P10-30/32 (187/170). "(*1) Utilizar a LCC-RFB do ambiente de Produção, mesmo no Web Service de Homologação." Exceções de homologação para `CCC.indContribTeste=1` e CNPJ alfanumérico. Registrar só por tocar a reforma (CRT e emissão sem IE); o resto é cadastro.

7. **NFE-CFOP-I08-140-2026-09-17** — CFOP 1.949 e 2.949 aceitos na devolução (finNFe 4) e nas notas de crédito tpNFCredito 03 e 06 desde 17/09/2026.
   - Fonte: NT-2026.009-V1.00, p. 3 a 5. Na p. 5 (leitura de cor conferida a olho), a restrição da Exceção 1 ("na devolução de venda. Para estes CFOP verificar a condição: - Devolução de mercadoria (tag: finNFe = 4) (NT 2015.002)") está riscada em vermelho; fica "Exceção 1: Aceitar os CFOP 1.949 e 2.949." A regra vale para "Nota de Crédito (tag: finNFe=5) do tipo "03=Retorno por Recusa Total […]"" e "do tipo "06=Retorno por Recusa Parcial na Entrega"". Rejeição 327.
   - Datas: teste e produção "Até 17/09/2026" (p. 3).

8. **DANFE-RTC-MOD55-2027-01** — Novo leiaute do DANFE modelo 55 para IBS, CBS e IS, produção "Até 01/2027" (v1.00 tinha 01/12/2026).
   - Fonte: NT-2026.010-V1.10, p. 3 a 9 (e modelos nas p. 10 a 12).
   - Diz: bloco "Total do IBS/CBS/IS" (vCBS W56, vIBSUF W41, vIBSMun W46, vIS W33, monofásicos W58, W59, W59a, W59b); no emitente, CRT e campo reservado "Tipo de Regime de Apuração do IBS e da CBS" ("tag/ID a ser publicada em NT futura"; "Não imprimir conteúdo enquanto não houver definição"); no item, cClassTrib, vBC, alíquotas e valores. Impressão da alíquota: "quando houver redução de alíquota (ind_gRed = 1) ou compra governamental (gCompraGov) […] o DANFE deverá exibir a alíquota efetiva (pAliqEfet)" (p. 5). Monofásico Ad Rem sem "%" (p. 6). **Regra transitória** (p. 6 a 9): "VLR UNIT" e "VLR TOTAL" mostram o preço comercial "já incluindo IBS, CBS e IS, quando incidentes", podendo divergir de vUnCom, vProd, vFrete, vSeg, vDesc e vOutro do XML; "VALOR TOTAL DA NOTA" deve coincidir com vNFTot quando informado; mensagem facultativa em `infAdFisco`.
   - Data: produção "Até 01/2027" (sem dia); teste "-".

---

## 5. Dúvidas para o contador

1. **Código de rejeição do meio de pagamento na vinculação.** A NT 2026.006 v1.02 (p. 8 e 10) dá 1273 "Meio de pagamento inválido"; o IT 2026.001 v1.01 (p. 3) diz "rejeição 1003 – Tipo de Pagamento inválido". Qual a SEFAZ devolve? Sugestão: testar em homologação.
2. **DANFE com valor diferente do XML.** A NT 2026.010 permite imprimir preço com IBS, CBS e IS em "VLR UNIT" e "VLR TOTAL", diferente de vProd, enquanto a NT 2026.008 manda vProd "desconsiderados os valores de IBS, CBS e IS". O cliente vai ver no DANFE um valor que não está no XML. Como orientar o cliente, e se vale usar o `infAdFisco` sugerido?
3. **Emitente sem IE com nota de débito 06.** O grupo NB01 é filho do grupo ICMS (N01) e passa a ser obrigatório na ND 06 em 01/03/2027 (NB01-30). Já a N01-10 (NT 2026.007) proíbe o grupo ICMS para o emitente sem IE, salvo devolução e tpNFCredito 03. Os textos não dizem como o contribuinte exclusivo do IBS/CBS emite a ND 06 a partir de 01/03/2027.
4. **Alíquota da CBS de 2027 no documento.** A tabela do portal (12/05/2026) ainda diz "aguarda legislação" em 23/12/2026; o domínio `rtc-legislacao` registra a referência de 2027 pela Resolução do Senado 61/2026. Que número a SEFAZ vai validar na UB56-20 em 01/01/2027? (Toca a lei — vai para `rtc-legislacao`.)
5. **Data de produção do DANFE.** "Até 01/2027" não diz o dia. Notas impressas no leiaute antigo em janeiro de 2027 estão irregulares?
6. **NFC-e do contribuinte exclusivo.** A C17-42 proíbe a NFC-e para quem não tem IE com "Exceção: Regra de validação NÃO se aplica a partir de 2033". Até 2032 esse contribuinte, se vender a consumidor final, emite NF-e modelo 55?
7. **Produção antes da obrigação.** A emissão sem IE entrou em produção em 16/11/2026, e a obrigação do não contribuinte do ICMS (Ato Conjunto 4, art. 1º, § 4º) começa em 01/12/2026. Prestador de serviço contribuinte só do ISS que vende ativo imobilizado já deve emitir NF-e 55 sem IE desde 01/12/2026? (A NT, p. 4, dá exemplos: "alienação de bens do ativo imobilizado, as transferências de bens entre estabelecimentos".)
8. **Arrematação em leilão extrajudicial.** O IT 2026.003 diz que entra na modalidade "1. Alienação em geral" "com IBS e CBS devidos pelo vendedor ou transmitente". É um ponto de sujeição passiva (lei): conferir contra a LC 214 e o regulamento no domínio `rtc-legislacao`.

---

## 6. O que não consegui baixar ou ler, e por quê

- **Tabela de Códigos da NF-e ABI v1.01** (citada pelo IT 2026.003): fica na aba "NF-e ABI" > "Diversos" do portal, que não está nas três listas baixadas. Não procurei o link; o IT só descreve as mudanças.
- **IT 2023.002 v2.10 e Tabela de CFOP de 04/09/2026**: a RV I08-191 da NT 2026.007 manda consultar a coluna `indExcIBSCBS` dessa tabela para o emitente sem IE. Fora da lista pedida; não lida. É a próxima leitura para saber quais CFOP o contribuinte exclusivo pode usar.
- **NT 2026.007**: não conferi as cores do PDF. O histórico diz que a v1.10 mudou RVs e a v1.11 só datas, e o texto extraído não mostra trecho riscado duplicado nas RVs citadas; se alguma regra da seção 4 depender de texto removido, conferir a olho nas p. 5 a 11.
- **NT 2026.010**: só a p. 3 foi conferida a olho (v1.10 em verde). Os itens 4.8 a 4.13 (regra transitória do preço comercial) são, pelo resumo da v1.10 (p. 4), o texto novo; conferir a olho nas p. 6 a 9 se for preciso separar v1.00 de v1.10. Os modelos (p. 10 a 12) foram lidos só como texto.
- **Arquivos separados dos modelos do DANFE** ("DANFE - Modelo55 - Vertical" e "Horizontal", citados na p. 10): não aparecem nas listas de Notas Técnicas nem de Diversos; não baixados. Os modelos estão impressos nas p. 11 e 12 do próprio PDF.
- Nada falhou no download: os 9 arquivos vieram com HTTP 200 e o tipo esperado (PDF ou XLSX).
