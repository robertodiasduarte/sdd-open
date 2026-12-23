# Relatório — Portal DF-e da SVRS (CT-e e BP-e) × base `rtc-documentos-fiscais`

Data da leitura: 2026-12-23. Data-base da base: 2026-12-19. Só leitura; nada foi editado no repositório.
Método: listas e PDFs baixados de `https://dfe-portal.svrs.rs.gov.br/` (download por `/{SISTEMA}/DownloadArquivoEstatico/?sistema=...&tipoArquivo=...&nomeArquivo=...`, o mesmo que o botão da página chama por JavaScript; não pede cookie). SHA-256 do arquivo como baixado. Texto extraído com `pdftotext -layout`. Os PDFs do CT-e e do BP-e **não** usam marcação de cor para mudanças (o histórico de versões é a única marca), então nenhuma regra abaixo depende de leitura de cor.

---

## 1. Inventário

### 1.1 O que está no portal desde 2026-09-01, ligado à reforma

Fonte: listas "Documentos", "Avisos" e "Notícias" do CT-e e do BP-e, baixadas em 2026-12-23 (SHA-256 do HTML, que muda a cada carga: lista CT-e `ad77c3d1…946e`, lista BP-e `5f265daf…46e`, Avisos CT-e `d3d698bc…0fb8`, Avisos BP-e `57f198bd…f537`).

**Notas técnicas e informes (data da lista):**

| Data na lista | Família | Documento | Lido antes pela base? |
|---|---|---|---|
| 04/12/2026 | BP-e | NT 2026.006 v1.00 — eventos de embarque (110130/110131) | sim |
| 02/12/2026 | CT-e | NT 2026.005 v1.01 — Simples Nacional | **não → lido agora** |
| 02/12/2026 | CT-e | NT 2026.004 v1.02 — Valor Líquido | sim (hash diverge, ver 2.2) |
| 02/12/2026 | BP-e | NT 2026.005 v1.01 — Simples Nacional | **não (a base nem lista) → lido agora** |
| 02/12/2026 | BP-e | NT 2026.004 v1.02 — Valor Líquido | sim (hash diverge, ver 2.2) |
| 02/12/2026 | CT-e / BP-e | Pacotes de schemas NT 2026.005 SN 1.01 e NT 2026.004 1.02 | não se aplica (schema) |
| 30/10/2026 | DF-e | IT 2025.002 v1.71 e tabela cClassTrib (mesmos da NF-e) | sim (via Portal NF-e) |
| 01/10/2026 | DF-e | Tabela cCredPres v1.70 | sim (via Portal NF-e) |

Antes de 01/09/2026, mas ainda vigentes e citados pela base como "não lidos": CT-e NT 2025.001 v1.14b (lista 30/04/2026), CT-e NT 2026.001 v1.01 (02/03/2026), CT-e NT 2026.002 v1.01 (01/08/2026), BP-e NT 2025.001 v1.14a (12/03/2026). Também na lista e não lidos pela base: BP-e NT 2026.001 v1.01, BP-e NT 2026.002 v1.01, IT 2026.001 v1.01 (meios de pagamento, 25/08/2026) e BP-e NT 2025.002 v2.00 (BP-e TA, 25/08/2026; ver seção 6).

**Avisos e notícias desde 01/09/2026 (CT-e e BP-e):**
- 10/09/2026 — link para o "MOC Online" (SEFAZ-PR).
- 05/10, 15/10, 27/10 e 12/11/2026 — adiamentos: NT 2026.004 de CT-e e BP-e passa de 16/11 para **14/12/2026** em produção; NT 2026.005 (Simples) de CT-e e BP-e passa a ter **schema e RV em 14/12/2026**.
- 19/10/2026 — NT 2026.004 implantada em homologação da SVRS.
- 30/10/2026 (CT-e) — evento de Apropriação de Crédito Presumido (211110) liberado em homologação; "Deverá ser usado o codCredPres = 02".
- 09/11/2026 — em homologação, as RVs de alíquota e de vTotDFe aceitam valores de 2026 e simulações de 2027.
- 04/12/2026 — NT 2026.004 v1.02 e NT 2026.005 v1.01 implantadas em homologação para CT-e, BP-e, NF3e, NFCom, NFAg e NFGas; "A data de produção das referidas NTs é a que conta na publicação para 14dez."
- Aviso de 2025/2026 mantido na lista do CT-e: "O CTe com tipo de emissão EPEC continuará sendo recepcionado para que sejam conciliados os eventos já registrados".

### 1.2 O que é novo depois de 2026-12-19

**Nada.** Nas listas de CT-e e BP-e, a nota técnica mais recente é a BP-e 2026.006 v1.00 (04/12/2026); o aviso mais recente é de 04/12/2026; a notícia mais recente do CT-e é de 30/10/2026 e a do BP-e é de 10/09/2026. Não há aviso confirmando a implantação em produção em 14/12/2026 (só a data anunciada).

Achado de integridade: dois PDFs já catalogados têm hoje SHA-256 diferente do registrado em 19/12 (ver 2.2).

---

## 2. Documentos lidos

### 2.1 Catálogo

URL de download: `https://dfe-portal.svrs.rs.gov.br/{SIS}/DownloadArquivoEstatico/?sistema={SIS}&tipoArquivo=3&nomeArquivo={arquivo}` (SIS = CTE ou BPE; para o IT, `sistema=DFE&tipoArquivo=16`, pelo caminho `/DFE/`).

| ID proposto | Título | Versão | Publicação | Arquivo | SHA-256 | Pág. |
|---|---|---|---|---|---|---|
| NT-CTE-2025.001-V1.14B | NT CT-e 2025.001 — Reforma Tributária do Consumo (CT-e, CT-e OS, CT-e Simplificado; GTV-e sem destaque) | 1.14b, capa "01 de maio de 2026" | lista: 30/04/2026; 1.14b em homologação 04/05/2026, produção "Até 15/05/2026" | CTe_Nota_Tecnica_2025_001_RTC_v1.14b.pdf | c664274f51ef2efee5e9bf934fb18cf1a78289592420a6cf3efb2eba2c95ce70 | 21 |
| NT-CTE-2026.001-V1.01 | NT CT-e 2026.001 — Vinculação com a transação de pagamento | 1.01, 27/02/2026 | lista: 02/03/2026; homologação 06/04/2026, produção 04/05/2026 | CTe_Nota_Tecnica_2026_001_RTC_VinculacaoPgto_v1.01.pdf | de3c0f85e4c55dd2c14b0e506fc96ab30e022c030bf9cc18cd2c646897787829 | 9 |
| NT-CTE-2026.002-V1.01 | NT CT-e 2026.002 — RTC (exigência de IBS/CBS, ISUF, devolução, CBS zero ALC/ZFM, antecipação de pagamento) | 1.01, 16/07/2026 | lista: 01/08/2026; resto da NT: homologação 03/08, produção 31/08/2026; rejeição 310 em produção: "implementação futura" | CTe_Nota_Tecnica_2026_002 v1.01.pdf | 604b6b61981a2f57e9c6256789c4f880f5d0b965c5bad857367583b5dd0ed473 | 12 |
| NT-CTE-2026.005-V1.01 | NT CT-e 2026.005 — Simples Nacional | 1.01, "novembro de 2026" (rodapés ainda dizem v1.00) | lista: 02/12/2026; campos e RVs em produção 14/12/2026; evento 412140 "Implementação Futura" | CTe_Nota_Tecnica_2026_005_SN_v1.01.pdf | 38da0893a740784df85e21e4b939ab151ce93b6da3a0b75a371b431d6b16b7f6 | 12 |
| NT-CTE-2026.004-V1.02 (recaptura) | NT CT-e 2026.004 — Valor Líquido (CT-e, CT-e OS e CT-e Simplificado) | 1.02, "novembro de 2026" | lista: 02/12/2026; produção 14/12/2026 | CTe_Nota_Tecnica_2026_004_v1.02.pdf | 15202ce8fce854cb1bc0b5d23e97268ab51844b34a89e06fb74c9294eb7ffc84 | 19 |
| NT-BPE-2025.001-V1.14A | NT BP-e 2025.001 — RTC (BP-e e BP-e TM; evento Excesso de Bagagem) | 1.14a, 11/03/2026 | lista: 12/03/2026; 1.14a homologação 06/04/2026, produção 04/05/2026 | BPe_Nota_Tecnica_2025_001_RTC_v1.14a.pdf | f850d08ddbb97f4ca9116761f411efa8d3f7d4e46413cb3a9aea1e2030782050 | 19 |
| NT-BPE-2026.001-V1.01 | NT BP-e 2026.001 — Vinculação com a transação de pagamento (BP-e, BP-e TM, BP-e TA) | 1.01, 27/02/2026 | lista: 02/03/2026; homologação 06/04/2026, produção 04/05/2026 | BPe_Nota_Tecnica_2026_001_RTC_VinculacaoPgto_v1.01.pdf | 97fca1505aed85ff98056a914d40f98f75041e1839da4135d65a8df133de9202 | 9 |
| NT-BPE-2026.002-V1.01 | NT BP-e 2026.002 — RTC (BP-e, BP-e TA, BP-e TM) | 1.01, 16/07/2026 | lista: 01/08/2026; mesmas datas da CT-e 2026.002 | BPe_Nota_Tecnica_2026_002 v1.01.pdf | 41a1ffbd52be79cbad4b687578162ca0918b0895ad74801f0d2fe6ae149925bc | 9 |
| NT-BPE-2026.005-V1.01 | NT BP-e 2026.005 — Simples Nacional | 1.01, "novembro de 2026" | lista: 02/12/2026; produção 14/12/2026; evento 412140 futuro | BPe_Nota_Tecnica_2026_005_SN_v1.01.pdf | ac3460535dedf139d66358028ead91abf026e1ce0b404598eb857db101470c97 | 12 |
| NT-BPE-2026.004-V1.02 (recaptura) | NT BP-e 2026.004 — Valor Líquido | 1.02 | lista: 02/12/2026; produção 14/12/2026 | BPe_Nota_Tecnica_2026_004_v1.02.pdf | c9617544d2429eab6e73235bfa802489530d4b573c19c317a585409580affe04 | 11 |
| NT-BPE-2026.006-V1.00 (recaptura) | NT BP-e 2026.006 — Confirmação do Embarque | 1.00 | lista: 04/12/2026 | BPe_Nota_Técnica_2026_006 v1.00.pdf | 097082b33fcbc5db50cbb108ba3b53fd18b93d2f5d31950ca27f582721475a18 (= catálogo) | 8 |
| IT-DFE-2026.001-V1.01 | Informe Técnico 2026.001 — Tabela de Meios de Pagamento para Vinculação com o Split (todos os DF-e) | 1.01, agosto de 2026 | lista: 25/08/2026; v1.00 homologação abril/2026, produção maio/2026 | IT 2026.001 v.1.01 - Tabelas de Meios de Pagamento para Vinculação com o Split.pdf | 1e58913755c4e617f30619448909dd9ef82b0c772bcd44dc85774e77bcd28900 | 3 |

Baixado, só o histórico conferido (fora da janela e fora do pedido): BP-e NT 2025.002 v2.00 (BP-e TA), `BPe_Nota_Tecnica_2025_002_BPeTA_v2.00.pdf`, SHA-256 cbb6cda211d91c017f42c40fd71302bfc20a2fbe3317a7967d8fb5f88198579e, 83 p.

### 2.2 Divergência de hash nos já catalogados

| ID | SHA-256 no CATALOGO (19/12) | SHA-256 hoje (baixado 2×, estável) | Metadado do PDF de hoje |
|---|---|---|---|
| NT-CTE-2026.004-V1.02 | 34a6033a…46df | 15202ce8…fc84 | CreationDate 02/12/2026 14:43 |
| NT-BPE-2026.004-V1.02 | 006f7c4c…4e93 | c9617544…fe04 | CreationDate 03/12/2026 10:20 |
| NT-BPE-2026.006-V1.00 | 097082b3…5a18 | igual | — |

Os PDFs de hoje são anteriores a 19/12 pelo metadado. Sem a cópia de 19/12 não dá para dizer se o portal republicou o arquivo ou se o hash do catálogo veio de outro arquivo. O conteúdo de hoje confirma tudo o que a base afirma desses dois documentos (datas, rejeições 928, 629, 1085, 150, 365; eventos 211110/211111 e 112140). Proposta: registrar os hashes novos com nota "recapturado em 2026-12-23; arquivo diferente do de 19/12, conteúdo conferido".

---

## 3. Mudanças por regra

### 3.1 `rules/CTE-FIM-FSDA-EPEC-GLOBALIZADO.md` — complemento (a regra continua certa)

- **Base hoje (linha 22):** "o evento EPEC e sua liberação não são aceitos (629)".
- **Documento:** NT CT-e 2026.004 v1.02, §6, p. 10: "O evento EPEC deixa de ser aceito pelo ambiente de autorização, mas o CTe com tipo de emissão EPEC continua sendo recepcionado para que os eventos já registrados possam ser conciliados." O aviso da lista do CT-e diz o mesmo e acrescenta: "A rejeição retornada na tentativa de geração de novas EPEC será de tipo de evento inválido."
- **Documento:** mesma página, regra G103/H077, "Exceção 2: Essa regra não será aplicada se informado grupo de Juros e Multa (gMultaJuros) ou grupo de Antecipação de Pagamento (gPagAntecipado)".
- **Mudança proposta:** acrescentar em "Como esta base aplica" que o CT-e com tpEmis 4 já registrado continua sendo recebido para conciliação (só o evento EPEC novo é rejeitado, 629) e que o atraso de 168 h não se aplica a CT-e com gMultaJuros ou gPagAntecipado. Vigência sem mudança: 2026-12-14.
- **Catálogo (linha 26):** o título diz "CT-e, CT-e OS e GTV-e", mas a NT 2026.004 não cita a GTV-e. A lista do portal e o §2 dizem "CTe, CTe OS e CTe Simplificado". Trocar "GTV-e" por "CT-e Simplificado" e atualizar o SHA-256 (ver 2.2).

### 3.2 `rules/DFE-OBRIG-2026-08-03.md` — falta dizer que o CT-e e o BP-e também não rejeitam em produção

- **Base hoje (linha 26):** "A rejeição técnica da nota sem o grupo é outra coisa: na NF-e em produção ela ainda não existe" (só fala da NF-e).
- **Documento:** NT CT-e 2026.002 v1.01, §2, p. 3, RV 001, cStat 310 "IBS / CBS não informado": "HOMOLOGAÇÃO: 01/07/2026 / PRODUÇÃO: implementação futura / IMPORTANTE: Aplicável para emitente com CRT 3=Regime Normal". Texto igual na NT BP-e 2026.002 v1.01, §2, p. 3. A NT CT-e 2025.001 v1.14b (§5, RV 001, p. 9) e a BP-e 2025.001 v1.14a (§5, RV 001, p. 8) marcam a 310 como "Futura": "Esta regra passou para implementação futura, no entanto se o grupo for informado, todas as regras de validação serão aplicadas". Notícia SVRS de 03/08/2026: produção em 31/08 "com excessão da Regra de Validação que exige IBS e CBS que passou para implementação futura". A NT 2026.004 v1.02 (CT-e e BP-e) não reativa a 310.
- **Mudança proposta:** estender a frase da linha 26 ao CT-e, ao CT-e OS, ao CT-e Simplificado, ao BP-e, ao BP-e TM e ao BP-e TA: em produção, a falta do grupo IBSCBS não é rejeitada (310 sem data); em homologação, é rejeitada desde 01/07/2026, só para CRT 3. Ver a regra nova 4.1.

### 3.3 `rules/DFE-OBRIG-SIMPLES-NACIONAL.md` e `concepts/simples-nacional-no-documento.md` — o CT-e e o BP-e do Simples já são validados desde 14/12/2026

- **Base hoje:** a regra (linha 22) fixa a obrigatoriedade do Simples em 01/03/2027 para CT-e e BP-e. O conceito (linha 47) diz, para a NF-e: "Só os totais [...] Não há RV que obrigue tpRegimeIBSCBS ou cAtivSN."
- **Documento:** NT CT-e 2026.005 v1.01, histórico, p. 3: "1.01 Ajusta datas de produção da criação dos campos e Regras de validação — Implantada — 14/12/2026". §4, p. 5: rejeições 1090, 1091 e 1092 (tpRegimeIBSCBS incompatível com o CRT; "NÃO DEVE ser informado" para MEI). §6, p. 6 a 8: 1100 "Grupo de informações do IBS e CBS (gIBSCBS) NÃO PODE ser informado para optante sem regime regular", 1101 (gTribSN obrigatório, com gIBSSN e gCBSSN, para CRT 1 sem regime regular), 1102 a 1109. §7, p. 9: totais 1110 a 1112. Texto igual na NT BP-e 2026.005 v1.01 (sem a regra do CT-e Complementar). O CT-e não tem cAtivSN.
- **Mudança proposta:** não muda a data de obrigatoriedade (01/03/2027, Ato 7). Acrescentar no conceito, numa seção "No CT-e e no BP-e", que desde 14/12/2026 a SVRS rejeita CT-e e BP-e de CRT 1 sem regime regular que tragam gIBSCBS (1100) ou que não tragam gTribSN completo (1101), e que o MEI não pode informar tpRegimeIBSCBS (1092) nem os grupos (1107). Diferente da NF-e, aqui há RV de estrutura, não só de totais. Ver a regra nova 4.2.

### 3.4 `rules/EVT-110001-CANCELAVEIS.md` e `concepts/vinculacao-ao-pagamento-split-no-documento.md` — no CT-e e no BP-e cada evento tem o seu cancelamento

- **Base hoje:** EVT-110001-CANCELAVEIS (linha 26): "A NT 2026.006 manda cancelar o 110300 [...] pelo 110001, e a NT 2026.005 faz o mesmo com o 412140" (NF-e). Conceito de vinculação, linha 49: "O BP-e e o CT-e têm evento de vinculação da transação de pagamento (Ato 12, arts. 12 e 76; NT CT-e 2026.001)."
- **Documento:**
  - NT CT-e 2026.001 v1.01, §4, p. 9: "Código do Tipo de Evento: 110301" (Cancelamento da Vinculação de Pagamento), autor o emissor. Igual na NT BP-e 2026.001 v1.01 (p. 9).
  - NT CT-e 2026.005 v1.01, §9, p. 12: "Código do Tipo de Evento: 412141" (Cancelamento da Tributação do Simples Nacional), "Autor do Evento: Administração Tributária". Igual no BP-e.
  - NT CT-e 2026.004 v1.02, §10, p. 16: o 211110 "é incremental [...] e este evento não é passível de cancelamento. Em caso de erro, poderá ser utilizado o evento de Estorno [...]" (211111, §11, p. 18).
- **Mudança proposta:** a regra EVT-110001 fica como está, porque é da NF-e. Acrescentar uma nota: o conflito 110300/412140 × 110001 é só da NF-e, porque no CT-e e no BP-e o cancelamento é por evento próprio (110301 e 412141). No conceito de vinculação, linha 49, trocar por: "CT-e (CT-e, CT-e OS, CT-e Simplificado) e BP-e (BP-e, TM, TA) têm o grupo pgtoVinc e os eventos 110300 e 110301, em produção desde 04/05/2026 (NT 2026.001 v1.01 de cada família)". Ver a regra nova 4.3.

### 3.5 `rules/SPLIT-YC-110300-PREPARATORIO.md` — a data de 14/12/2026 vale só para a NF-e

- **Base hoje (linha 22):** "O grupo YC (gPgtoVinc) e o evento 110300 estão em produção desde 14/12/2026 com caráter preparatório."
- **Documento:** NT CT-e 2026.001 v1.01, histórico, p. 3: "1.01 Equalização dos códigos de meios de pagamento [...] 06 abril 2026 / 04 maio 2026"; e "Não há exigência de preenchimento ou uso dos campos de split payment em 2026 no ambiente de produção das empresas."
- **Mudança proposta:** deixar explícito no título ou no texto que a regra é da NF-e e da NFC-e. No CT-e e no BP-e o leiaute equivalente está em produção desde 04/05/2026, com o mesmo caráter preparatório (regra nova 4.3).

### 3.6 `concepts/outros-documentos-cte-nfse-bpe.md` — seções CT-e e BP-e

- **Base hoje, linha 35:** "Outras NTs no portal: 2025.001 v1.14b, 2026.001 (vinculação), 2026.002 e 2026.005 (Simples). Não lidas."
- **Mudança proposta:** substituir pelos achados das regras novas 4.1 a 4.8. Na linha 33 ("vTotDFe sem somar IBS e CBS em 2026"), acrescentar "a partir de 2027 soma vTPrest + vIBS + vCBS (rejeição 365)". Fonte: NT CT-e 2026.004 v1.02, histórico, p. 3: "A regra do valor total do DFe retorna a soma de IBS e CBS a partir de 2027"; §4, p. 9.
- **Linha 34 (Ato 12, substituição do CT-e só depois do evento de desacordo):** a NT CT-e 2025.001 v1.14b, §11, p. 20, regra G084/H067, traz: "Exceção: O evento não será exigido para CT-e com tomador do exterior". Registrar como exceção técnica e mandar para as dúvidas (5.1).
- **Linha 39 (BP-e 2026.004):** sem mudança, conferido. Acrescentar que a NT BP-e 2025.001 v1.14a (§10, p. 18, F69) diz: "a partir de 2027 deverá considerar vIBS e vCBS para consolidar a soma" das formas de pagamento.

### 3.7 `patterns/localizar-nota-tecnica-vigente.md` (linhas 30 a 32) e `index.md` (linha 76)

- **Base hoje:** "CT-e (RTC) | NT CT-e 2025.001 | v1.14b (não lida aqui)"; "BP-e | NT BP-e 2026.004 e 2026.006"; e o index lista como não lidas as NT CT-e 2025.001, 2026.001, 2026.002 e 2026.005 e a NT BP-e 2025.001 v1.14a.
- **Mudança proposta:** a tabela do CT-e passa a ter 2025.001 v1.14b, 2026.001 v1.01, 2026.002 v1.01, 2026.004 v1.02 e 2026.005 v1.01; a do BP-e, 2025.001 v1.14a, 2025.002 v2.00 (TA), 2026.001 v1.01, 2026.002 v1.01, 2026.004 v1.02, 2026.005 v1.01 e 2026.006 v1.00. Tirar da linha 76 do index os documentos lidos agora. Acrescentar a armadilha: "no CT-e e no BP-e a NT de vinculação é a 2026.001; na NF-e é a 2026.006".

---

## 4. Regras novas propostas

| # | ID proposto | O que diz | Vigência | Fonte (página, trecho) |
|---|---|---|---|---|
| 4.1 | CTE-BPE-SEM-REJEICAO-310-PRODUCAO | Em produção, o CT-e e o BP-e sem o grupo IBSCBS não são rejeitados (310 sem data). Em homologação, são rejeitados desde 01/07/2026, só para CRT 3. Se o grupo vier, todas as RVs se aplicam. | de 2026-08-03 (data em que a 310 entraria), sem termo | NT CT-e 2026.002 v1.01 §2 p. 3 "PRODUÇÃO: implementação futura"; NT BP-e 2026.002 v1.01 §2 p. 3; NT CT-e 2025.001 v1.14b §5 p. 9 |
| 4.2 | CTE-BPE-SIMPLES-CAMPOS-2026-12-14 | tpRegimeIBSCBS no emit (1 a 4); gTribSN (gIBSSN, gCBSSN); RVs 1090 a 1112 e 909 (CT-e Complementar de emitente do Simples: chaves do mesmo ano e mês). O MEI não informa IBSCBS nem tpRegimeIBSCBS. Evento 412140 e cancelamento 412141, ambos do fisco, com data "Implementação Futura". | campos e RVs: 2026-12-14; eventos: sem data | NT CT-e 2026.005 v1.01 histórico p. 3, §4 p. 5, §6 p. 6 a 8, §7 p. 9, §8 p. 10, §9 e §10 p. 12; NT BP-e 2026.005 v1.01 (igual, sem o §10) |
| 4.3 | CTE-BPE-VINCPGTO-2026-05-04 | Grupo pgtoVinc (CT-e, CT-e OS, CT-e Simplificado; BP-e, TM, TA), evento 110300 do emissor e cancelamento 110301. Meios de pagamento aceitos: 15, 17, 18, 20, 23 e 24; outro código dá a rejeição 1003. Preparatório: "Não há exigência [...] em 2026". | produção 2026-05-04 | NT CT-e 2026.001 v1.01 p. 3, 6, 7 e 9; NT BP-e 2026.001 v1.01; IT 2026.001 v1.01 p. 3 |
| 4.4 | CTE-PAGTO-ANTECIPADO-2026-08-31 | tpPagAnt (1 = pagamento antecipado; 3 = fornecimento com pagamento anterior) e gPagAntecipado/chDFePagAnt (1 a 99 chaves, mesmo CNPJ-base, CT-e Normal ou Substituição autorizado, não substituído, com tpPagAnt 1); rejeições 1026, 1027, 1030 a 1035, 1039, 1020 e 1046. Só no CT-e: a NT BP-e 2026.002 não tem essa seção. | produção 2026-08-31 | NT CT-e 2026.002 v1.01 §7 p. 11 e 12 |
| 4.5 | CTE-BPE-ISUF-ALCZFM-2026-08-31 | Campo ISUFEmit; CBS zero em ALC/ZFM pelo grupo gALCZFMCBS (exige ISUF, 1021; municípios conforme a tabela, 1022; vTribRegCBS calculado, 1024); devolução de tributo (gDevTrib) vedada no CT-e e no BP-e (1017 a 1019, "só poderá ser informado em notas fatura"). | produção 2026-08-31 | NT CT-e 2026.002 v1.01 §4 a §6 p. 6 a 10; NT BP-e 2026.002 v1.01 §4 a §6 |
| 4.6 | CTE-BPE-VTOTDFE-SOMA-2027 | vTotDFe obrigatório quando há IBSCBS (360, produção 02/03/2026). Em 2026, vTotDFe = vTPrest (CT-e) / vBP (BP-e); a partir de 2027, soma vIBS e vCBS (365). No BP-e vale também para o BP-e TM e para o evento Excesso de Bagagem. | 360: 2026-03-02; soma: 2027-01-01 | NT CT-e 2025.001 v1.14b §7 p. 17 e histórico p. 4; NT CT-e 2026.004 v1.02 §4 p. 9; NT BP-e 2025.001 v1.14a §9 p. 18 |
| 4.7 | CTE-ICMS-PREVISTO-2027-03-01 | Grupo gICMSPrevistoPagtoAntecip/vICMSPrevisto, obrigatório quando tpPagAnt = 1 ou tpOperGov = 4 e vedado nos outros casos (1051 a 1053). | homologação 2027-02-01; produção 2027-03-01 | NT CT-e 2026.004 v1.02 §2 p. 5: "Implantação em homologação em 01/02/2027. Implantação em produção em 01/03/2027." |
| 4.8 | CTE-MULTA-JUROS-2026-12-14 | CT-e de multa e juros (gMultaJuros/chCTeRef): ICMS com CST 41 (1072); mesmo emitente, tomador, UFs, CST/cClassTrib, tipo e modal do CT-e referenciado (1073 a 1083); IBS e CBS "somente o complemento que representa a multa e o juros". | produção 2026-12-14 | NT CT-e 2026.004 v1.02 §2 p. 6 e 7 |

Possíveis regras menores (o leitor decide se entram): CT-e aquaviário de cabotagem com CFOP 5352/6352 e mesmo CNPJ → "CST deve ser = 00" (rejeição 759; NT CT-e 2025.001 v1.14b §16 p. 21; produção "Até 15/05/2026"). CT-e Complementar: chave com até 12 meses, 24 no ferroviário e no multimodal (933; §12 p. 20). CT-e OS de transporte de valores exige UF e município de fim (380, produção desde 05/01/2026; §14 p. 20). GTV-e só aceita tpEmis 1 ou 2 (§13 p. 20). CT-e Simplificado com um só município de fim (370; §8 p. 17).

---

## 5. Dúvidas para o contador

1. **Substituição do CT-e com tomador do exterior.** O Ato 12, como a base o resume, exige o evento de Prestação de Serviço em Desacordo antes da substituição. A NT CT-e 2025.001 v1.14b (§11, p. 20) dispensa o evento "para CT-e com tomador do exterior". Vale a exceção técnica?
2. **CBS zero em ALC/ZFM no CT-e: qual critério de município?** A NT 2026.002 v1.01 (§6, p. 7) usa os municípios de início e de fim da prestação, do emitente e do tomador PJ. As NT 2026.004 v1.02 (§3, p. 8) e 2026.005 v1.01 (§6, p. 6), na RV 326 de 2026, falam em "Município do Fato Gerador (cMunFG) e emitente" e em "cClass permitir alíquota zero". Pode ser texto copiado da NF-e. Qual vale?
3. **Compras governamentais no CT-e, 2027 e 2028.** A NT 2025.001 v1.14b (RV 347, p. 15) zera pIBSUF e pIBSMun nas compras da União "De 2027 até 2032". A NT 2026.004 v1.02 (§3, p. 7 e 8) diz: União ou Município → pIBSUF = 0; Estado ou DF → pIBSUF = soma de IBS-UF e IBS-Mun; União → pCBS = soma de IBS-UF, IBS-Mun e CBS. A NT mais nova substitui a antiga ou elas convivem?
4. **Obrigação × rejeição.** Com a 310 sem data no CT-e e no BP-e, a obrigação de informar IBS e CBS desde 03/08/2026 (Ato 4) fica sem trava técnica para CRT 3. É o mesmo tratamento da NF-e?
5. **Cabotagem "CST = 00".** O texto da rejeição 759 tem dois dígitos e parece o CST do ICMS, não o CST de IBS/CBS (três dígitos). Confirmar.
6. **"Para todos os fins" no tpRegimeIBSCBS.** Mesma dúvida já registrada para a NF-e: a frase aparece logo depois dos valores 2, 3 e 4 (NT CT-e 2026.005 §2.1 p. 4).
7. **Cancelamento do 412140.** Na NF-e, a base diz que é pelo 110001; no CT-e e no BP-e é pelo 412141, do fisco. É divergência entre famílias ou a NF-e também terá evento próprio?

---

## 6. O que não consegui baixar ou ler, e por quê

- **Cópias de 19/12 da NT CT-e e da NT BP-e 2026.004 v1.02:** não estão guardadas, então não dá para dizer o que mudou nos arquivos (ver 2.2). Comparei o conteúdo de hoje com o que a base afirma, e bate.
- **BP-e NT 2025.002 v2.00 (BP-e TA), 83 p.:** baixada, mas só o histórico e o escopo foram lidos. Está fora da janela (lista 25/08/2026) e fora do pedido. A lista diz "[2.00 Publicação versão final (Ato Técnico Conjunto 2/2026]" e "a este documento devem ser aplicadas as modificações das NTs 2026.001 e 2026.002". O "Ato Técnico Conjunto 2/2026" não está no catálogo da base; fica como pista para quem lê legislação e atos.
- **Pacotes de schema (.zip):** não baixados. A lista registra correções sem mudar a versão da NT, por exemplo no CT-e 2026.004: "EPEC poderá ser aceita no tpEmis do CTe/CTeSimp para que EPECs pendentes possam ser enviadas" e "xDecPag opcional no schema do evento de apropriação de cred pres".
- **Confirmação da implantação em produção em 14/12/2026:** o portal não publicou aviso depois de 04/12/2026. A data de 14/12 vem das NTs e dos avisos de adiamento, não de um aviso de "implantado".
- **MOC Online (SEFAZ-PR) e FAQ:** fora do escopo, não lidos.
