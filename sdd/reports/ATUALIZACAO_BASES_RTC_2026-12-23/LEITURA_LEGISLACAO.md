# Leitura de atos da reforma — domínio rtc-legislacao (data-base da base: 2026-12-19; leitura em 2026-12-23)

Escopo: a lei e os atos da reforma (CBS, IBS, IS, split payment, Simples na reforma, regulamentos). Base comparada: `sdd/kb/rtc-legislacao` (rules/, concepts/, patterns/, index.md). Quando o ato trata de documento fiscal, está marcado **→ rtc-documentos-fiscais**.

Método de hash: PDFs (CGIBS) = SHA-256 do arquivo como baixado. Páginas HTML (Planalto e DOU/in.gov.br) = SHA-256 do texto extraído (scripts e estilos retirados, espaços reduzidos, linhas vazias suprimidas; no DOU, só o bloco `texto-dou`). **Atenção:** o extrator desta leitura não é byte a byte o mesmo da captura de 19/12, então os hashes de texto daqui não se comparam com os do CATALOGO (ex.: Dec. 12.955 compilado deu outro hash; a mudança foi conferida pelo conteúdo, não pelo hash — ver seção 1.3).

---

## 1. Inventário

### 1.1 Novo depois de 2026-12-19 (publicado de 20 a 23/12/2026)

| Ato | Assinatura | Publicação | Tema | Domínio |
|---|---|---|---|---|
| Ato Conjunto RFB/CGIBS nº 19 | 18/12/2026 | sítio do CGIBS em 22/12/2026 ("DOU" no nome do arquivo; não achado na busca do DOU) | Outros componentes da base de cálculo de CBS/IBS na importação de bens materiais (taxas Inmetro, TFPC, TCIF/TS, taxas agropecuárias) | legislação; campo na DUIMP/DIR → avisar docs fiscais |
| Ato Conjunto RFB/CGIBS nº 20 | 18/12/2026 | CGIBS 22/12/2026 | Alocação de créditos em incorporação/loteamento (CIB-Obra; CNO até o CIB-Obra operar) e vedação de crédito das contrapartidas do redutor de ajuste | legislação; emissão de NF-e ABI mod. 77 "Alocação de Créditos" → **rtc-documentos-fiscais** |
| Ato Conjunto RFB/CGIBS nº 21 | 18/12/2026 | CGIBS 22/12/2026 | Recálculo de CBS/IBS na venda de unidades quando o redutor de ajuste usou valor estimado | legislação; documentos do art. 195 do Ato 12 → **rtc-documentos-fiscais** |
| Ato Conjunto RFB/CGIBS nº 22 | 18/12/2026 | CGIBS 22/12/2026 | Laudo PcD/TEA e reconhecimento da alíquota zero de CBS/IBS na compra de automóvel; efeitos até 31/12/2027 | legislação |
| Ato Conjunto RFB/CGIBS nº 23 | 18/12/2026 | CGIBS 22/12/2026 | Base de cálculo em seguros de ramos elementares e de pessoas sem sobrevivência (receitas de ativos garantidores, a partir de 01/01/2027); evento na DeRE | legislação (DeRE → docs fiscais/obrigações) |
| Ato Técnico Conjunto RFB/SUARA/CGIBS/Diretoria-Executiva nº 17 | 17/12/2026 | DOU 21/12/2026, Seção 1, p. 59; CGIBS 21/12/2026 | Aprova a documentação técnica da Plataforma Pública do Split Payment (Guia 1.0.0, Manual de Integração 1.2.0, OpenAPI 1.2.0, Operações 1.1.0, Segurança 1.1.0, Tempos 1.1.0). **Não fixa data de início** | legislação (split) e docs fiscais |
| Resolução CAS-SUFRAMA nº 540 | 15/12/2026 | DOU 21/12/2026, Seção 1 Extra B, p. 10 (havia entrada de 18/12 também) | Projetos industriais ZFM: enquadramento do produto para o crédito presumido de IBS (bem intermediário, final, de capital, de informática, com incentivo estadual integral) | legislação (ZFM) |
| Resolução CGSN nº 199 | 18/12/2026 | DOU 22/12/2026, Seção 1 Extra C, p. 6; efeitos a partir de 01/01/2027 | Altera a Res. CGSN 140 e a 196: RAD/recolhimento do IBS-CBS no PGDAS-D; regra para desenquadrado do Simei/optante pendente em 2027; ajuste da apuração assistida pelo optante; gov.br só a partir de 05/04/2027; novas tabelas dos Anexos I (2029+) e V (2027–2033) | legislação (Simples) |
| Portaria Conjunta STN/RFB/MF nº 18 | 21/12/2026 | DOU 22/12/2026, Seção 1 Extra C, p. 8; vigor em 01/01/2027 | Pré-autorização de pagamentos no Siafi (restituições/ressarcimentos da reforma) | fora das regras (operacional) |
| Portaria CGIBS nº 15/2026 | 22/12/2026 | CGIBS 22/12/2026 | Comissão de Ética do CGIBS | administrativo, sem efeito tributário |

Sem novidade de 20 a 23/12 (conferido): nenhuma resolução CGIBS depois da nº 24; nenhum decreto de 13.211 a 13.218 (23/12) trata da reforma; nenhuma lei de 15.589 a 15.595 nem MP de 1.400 a 1.408 menciona CBS, IBS ou IS; LC 243 não existe no Planalto; o Dec. 12.955 compilado só cita como alteradores os Decs. 13.075, 13.133 e 13.194; o LC 214 compilado ainda não incorpora a LC 242.

### 1.2 Publicado entre 2026-09-01 e 2026-12-19 que a base de legislação **não** cataloga (achado agora)

| Ato | Publicação | Tema | Peso para a base |
|---|---|---|---|
| **Portaria MF nº 3.074, de 09/10/2026** | DOU 09/10/2026, Seção 1 Extra B | **Divulga as alíquotas da CBS sobre combustíveis** (ato do Ministro, delegado pelo Dec. 13.133); efeitos a partir do 91º dia da publicação | alto — resolve pendência do index |
| **Portaria MF nº 3.543, de 30/11/2026** | DOU 30/11/2026, Seção 1 Extra C | **Substitui o Anexo da Portaria 3.074** (novos valores); efeitos a partir de 01/03/2027 | alto |
| Portaria Conjunta MF/CGIBS nº 14, de 02/10/2026 | DOU 05/10/2026; CGIBS 07/10/2026 | Metodologia de cálculo das alíquotas de CBS (2027) e IBS (2029) sobre combustíveis | médio |
| Portaria Conjunta MF/CGIBS nº 16, de 16/12/2026 | DOU 17/12/2026; CGIBS 18/12/2026 | Crédito presumido 2027 na compra de frete de TAC PF/MEI: CBS 4,48%, IBS 0,054% | médio |
| Portaria Conjunta MF/CGIBS nº 17, de 17/12/2026 | DOU 17/12/2026; CGIBS 18/12/2026 | Crédito presumido 2027 na compra de produtor rural/integrado não contribuinte (por grupo de NCM) | médio |
| Ato Declaratório Interpretativo RFB nº 9, de 10/12/2026 | DOU 18/12/2026, p. 207 | Habilitações de PIS/Cofins/IPI (Repetro, Reporto, Reidi, Rehidro, Padis, RET, Recine) seguem eficazes para a CBS a partir de 01/01/2027; autorizações de veículo com isenção de IPI valem para CBS/IS zero | médio |
| Ato Declaratório Interpretativo RFB nº 10, de 15/12/2026 | DOU 16/12/2026 | Optante do Simples que opta pelo regime regular da CBS tem direito ao crédito presumido do estoque (LC 214 art. 381) | médio |
| Resolução CGSN nº 194, de 25/09/2026 | DOU 28/09/2026, Seção 1 Extra C, p. 8 | Prazos de opção para 2027 (lida agora em fonte primária — item 2) | alto |
| IN RFB nº 2.355, de 04/12/2026 | DOU 11/12/2026, Seção 1 Extra E, p. 15 | PUC: uso de créditos de PIS/Cofins contra a CBS (lida agora em fonte primária — item 2) | alto |
| Decreto nº 13.140, de 21/10/2026 | DOU 21/10/2026 Extra A | Dispensa de CNPJ e de DF-e do nanoempreendedor no âmbito da União; para o IBS só a partir de 01/01/2029 e com manifestação do CGIBS; DASN-SIMEI como documento do MEI | médio (vizinho: docs fiscais) |
| Portaria RFB nº 763, de 19/11/2026 | DOU 23/11/2026 | Piloto RTC-CBS | baixo |
| IN RFB nº 2.353, de 30/11/2026 | DOU 07/12/2026 Extra A | Novo Anexo da Dirbi | baixo |
| Atos Conjuntos RFB/CGIBS 9 (PNCT 2027), 11 (valor de mercado do imóvel), 13 (IPCA nos valores dos regulamentos), 14 (fatores/margens na importação de serviços financeiros), 16 (retorno de bens / consignação) | CGIBS de 02/12 a 17/12/2026 | baixados (hashes na seção 2) e lidos só no cabeçalho | médio; ver seção 6 |
| Atos Técnicos Conjuntos RFB/CGIBS 1 a 16 (ATC 16 = documentação da NF-e/NFC-e, DOU 17/12/2026) | CGIBS 01/08 a 18/12/2026 | documentação técnica | **→ rtc-documentos-fiscais** |
| Portaria MF nº 3.709, de 16/12/2026 | DOU 17/12/2026 | Regimento Interno da RFB | fora do escopo |

### 1.3 Onde procurei (fontes oficiais)
- CGIBS: `/atos-conjuntos`, `/resolucoes`, `/regulamentos`, `/atos-tecnicos-conjuntos`, `/portarias-conjuntas`, `/portarias` (páginas lidas em 23/12/2026). `/noticias`, `/documentos-tecnicos` e `/comunicados-oficiais` carregam a lista por script e vieram vazias.
- Planalto: decretos 13.210 a 13.222 (13.219+ = 404), leis 15.589 a 15.600 (15.596+ = 404), LCs 243 a 245 (404), MPs 1.400 a 1.412 (1.409+ = 404), Dec. 12.955 compilado e LC 214 compilada (conferidos os atos alteradores citados). O Planalto recusa conexão sem User-Agent de navegador; com ele, respondeu.
- DOU (in.gov.br, busca pública) de 19 a 23/12/2026 por: "Contribuição Social sobre Bens e Serviços", "Imposto sobre Bens e Serviços", "Imposto Seletivo", "Comitê Gestor do Simples Nacional", "split payment", "Lei Complementar nº 214", "Decreto nº 12.955"; e em janelas maiores por combustíveis/CBS, "Decreto nº 13.133", "Portaria Conjunta MF/CGIBS", "Plataforma Pública do Split Payment", "recolhimento na liquidação financeira".
- Receita Federal e Ministério da Fazenda: listas de notícias de dezembro/2026 (nenhuma notícia sobre data de início do split nem sobre alíquotas do IS de 2028).

---

## 2. Documentos lidos

| ID | Título | Versão | Publicação | URL | Arquivo | SHA-256 | Págs. |
|---|---|---|---|---|---|---|---|
| IN-RFB-2355-2026 | Instrução Normativa RFB nº 2.355, de 4/12/2026 (altera a IN RFB 2.055/2021: PUC) | texto do DOU | DOU 11/12/2026, Seção 1 Extra E, p. 15 | https://www.in.gov.br/en/web/dou/-/instrucao-normativa-rfb-n-2.355-de-4-de-dezembro-de-2026-750232917 | in2355.html (texto) | dd4a67dae9db270e0aeaafb67521a2ef1d6bf57a87593d0e7e6590d88323ba27 | 1 p. DOU |
| RES-CGSN-194-2026 | Resolução CGSN nº 194, de 25/09/2026 (altera a Res. CGSN 186) | texto do DOU | DOU 28/09/2026, Seção 1 Extra C, p. 8 | https://www.in.gov.br/en/web/dou/-/resolucao-cgsn-n-194-de-25-de-setembro-de-2026-735097948 | cgsn194-dou.html (texto) | 9d9b0162c216d49c41a946296cfc0b052c220c32f1d55e444617233c98a106d0 | 1 p. DOU |
| RES-CGSN-199-2026 | Resolução CGSN nº 199, de 18/12/2026 (altera Res. CGSN 140 e 196) | texto do DOU | DOU 22/12/2026, Seção 1 Extra C, p. 6 | https://www.in.gov.br/en/web/dou/-/resolucao-cgsn-n-199-de-18-de-dezembro-de-2026-752249777 | cgsn199.html (texto) | 03132170c7f3aa7711af64cd774a0ab08839e8ad3efe6d71530fde799e3b30d8 | DOU |
| PORT-MF-3074-2026 | Portaria MF nº 3.074, de 9/10/2026 (alíquotas da CBS sobre combustíveis) | texto do DOU | DOU 09/10/2026, Seção 1 Extra B | https://www.in.gov.br/en/web/dou/-/portaria-mf-n-3.074-de-9-de-outubro-de-2026-737756370 | pmf3074.html (texto) | 740ed827852337934a91ccfb4088657cad31997b6d878477b423baf63932290f | DOU |
| PORT-MF-3543-2026 | Portaria MF nº 3.543, de 30/11/2026 (substitui o Anexo da Portaria 3.074) | texto do DOU | DOU 30/11/2026, Seção 1 Extra C | https://www.in.gov.br/en/web/dou/-/portaria-mf-n-3.543-de-30-de-novembro-de-2026-747561417 | pmf3543.html (texto) | e90e54e4c4d81ab693e18167fdf9fb5f779c8d90d21e2f96eb7a3bc404d866db | DOU |
| PORT-CONJ-MF-CGIBS-14-2026 | Portaria Conjunta MF/CGIBS nº 14, de 2/10/2026 (metodologia combustíveis) | texto do DOU | DOU 05/10/2026 | https://www.in.gov.br/en/web/dou/-/portaria-conjunta-mf/cgibs-n-14-de-2-de-outubro-de-2026-736295196 | pcmf14.html (texto) | 41fc7a19a6eb6b9b14f6fb1388d6647df559eac0814174c808ae314aab018822 | DOU |
| PORT-CONJ-MF-CGIBS-16-2026 | Portaria Conjunta MF/CGIBS nº 16, de 16/12/2026 (crédito presumido TAC) | texto do DOU | DOU 17/12/2026, Extra D | https://www.in.gov.br/en/web/dou/-/portaria-conjunta-mf/cgibs-n-16-de-16-de-dezembro-de-2026-751386935 | pcmf16.html (texto) | 22dab593567aad9a8d2b6b43808fdd5e6e4f5677c696fe23247a72969d157215 | DOU |
| PORT-CONJ-MF-CGIBS-17-2026 | Portaria Conjunta MF/CGIBS nº 17, de 17/12/2026 (crédito presumido produtor rural) | texto do DOU | DOU 17/12/2026, Extra D | https://www.in.gov.br/en/web/dou/-/portaria-conjunta-mf/cgibs-n-17-de-17-de-dezembro-de-2026-751386912 | pcmf17.html (texto) | 1cce85d05c62622bd12123122abb33d79b35cac37896dcf2455a50ef0c9388fb | DOU |
| ADI-RFB-9-2026 | Ato Declaratório Interpretativo RFB nº 9, de 10/12/2026 | texto do DOU | DOU 18/12/2026, Seção 1, p. 207 | https://www.in.gov.br/en/web/dou/-/ato-declaratorio-interpretativo-rfb-n-9-de-10-de-dezembro-de-2026-751358944 | adi9.html (texto) | b7ddbe248604a05b8005e4e6425cc69f04c39e0178f44ef6f554a57ab5bf50c5 | DOU |
| ADI-RFB-10-2026 | Ato Declaratório Interpretativo RFB nº 10, de 15/12/2026 | texto do DOU | DOU 16/12/2026, Seção 1 | https://www.in.gov.br/en/web/dou/-/ato-declaratorio-interpretativo-rfb-n-10-de-15-de-dezembro-de-2026-751066301 | adi10.html (texto) | 38d80d843151bb3b9b918b4f31873d987d7df007c25f3a7b4bf352ccd1d07810 | DOU |
| ATC-SUARA-17-2026 | Ato Técnico Conjunto RFB/SUARA/CGIBS/Diretoria-Executiva nº 17, de 17/12/2026 (split payment) | texto do DOU | DOU 21/12/2026, Seção 1, p. 59 | https://www.in.gov.br/en/web/dou/-/ato-tecnico-conjunto-rfb/suara/cgibs/diretoria-executiva-n-17-de-17-de-dezembro-de-2026-751677801 | atc17.html (texto) | fc7aecad17458c7379557cb4266ff2d64dcd20a4ded97e7145c2e3ec0b732f69 | DOU |
| RES-CAS-SUFRAMA-540-2026 | Resolução CAS-SUFRAMA nº 540, de 15/12/2026 | texto do DOU | DOU 21/12/2026, Seção 1 Extra B, p. 10 | https://www.in.gov.br/en/web/dou/-/resolucao-cas-suframa-n-540-de-15-de-dezembro-de-2026-751424355 | suframa540.html (texto) | 01c215769ce365a722bedc416e19d94a79a97e31db1e61b750cc20f69c73b4fd | DOU |
| PORT-CONJ-STN-RFB-MF-18-2026 | Portaria Conjunta STN/RFB/MF nº 18, de 21/12/2026 | texto do DOU | DOU 22/12/2026, Extra C, p. 8 | https://www.in.gov.br/en/web/dou/-/portaria-conjunta-stn/rfb/mf-n-18-de-21-de-dezembro-de-2026-752250020 | pc18.html (texto) | 88792c4e88e3712cedbba63e4d28d5e29a48137629dc0c5b1892972c805ddf24 | DOU |
| DEC13140-2026 | Decreto nº 13.140, de 21/10/2026 | texto do DOU | DOU 21/10/2026, Extra A | https://www.in.gov.br/en/web/dou/-/decreto-n-13.140-de-21-de-outubro-de-2026-739686339 | d13140.html (texto) | e7205983496eda62f36f395458dec25eb1e83e4ade5766bc90798e78a88dccd4 | DOU |
| ATO-CONJ-19-2026 | Ato Conjunto RFB/CGIBS nº 19, de 18/12/2026 | PDF assinado 18/12/2026 | CGIBS 22/12/2026 | https://www.cgibs.gov.br/upload/arquivos/202612/22064506-ato-conjunto-rfb-cgibs-19-18-12-dou-1.pdf | 22064506-ato-conjunto-rfb-cgibs-19-18-12-dou-1.pdf | 39818c4b5d3a2c0576e79c3dfa3308b27ea5538d72bf6a63ec57ee28a392fe11 | 2 |
| ATO-CONJ-20-2026 | Ato Conjunto RFB/CGIBS nº 20, de 18/12/2026 | idem | CGIBS 22/12/2026 | https://www.cgibs.gov.br/upload/arquivos/202612/22064508-ato-conjunto-rfb-cgibs-20-18-12-dou-1.pdf | 22064508-ato-conjunto-rfb-cgibs-20-18-12-dou-1.pdf | 0150501d71a671494e121705f5a695bb5ea5e5b410103306d28d485ad1acd97d | 3 |
| ATO-CONJ-21-2026 | Ato Conjunto RFB/CGIBS nº 21, de 18/12/2026 | idem | CGIBS 22/12/2026 | https://www.cgibs.gov.br/upload/arquivos/202612/22064508-ato-conjunto-rfb-cgibs-21-18-12-dou-1.pdf | 22064508-ato-conjunto-rfb-cgibs-21-18-12-dou-1.pdf | 86e549db8a06cea2dca29a0ea1b18696aaaafe2f0fa81fb5d58d429a33b3c29b | 5 |
| ATO-CONJ-22-2026 | Ato Conjunto RFB/CGIBS nº 22, de 18/12/2026 | idem | CGIBS 22/12/2026 | https://www.cgibs.gov.br/upload/arquivos/202612/22064509-ato-conjunto-rfb-cgibs-22-18-12-dou-1.pdf | 22064509-ato-conjunto-rfb-cgibs-22-18-12-dou-1.pdf | 5c9672beb85b7d6b2f8fe94f1ac051f2a89370fa9675b2c3bacd046f887761b8 | 3 |
| ATO-CONJ-23-2026 | Ato Conjunto RFB/CGIBS nº 23, de 18/12/2026 | idem | CGIBS 22/12/2026 | https://www.cgibs.gov.br/upload/arquivos/202612/22064510-ato-conjunto-rfb-cgibs-23-18-12-dou-1.pdf | 22064510-ato-conjunto-rfb-cgibs-23-18-12-dou-1.pdf | 46473bbcac29bb902ee3f5fef70b1d134cf938bf0cffd0ed335b000a03cc544c | 2 |
| LEI15588-2026 (releitura) | Lei nº 15.588/2026, arts. 30, 31 e 40 | Planalto | DOU 16/12/2026 | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15588.htm | l15588.html (texto) | bfeb38761b8682b9273d7ac0d12d6c60f92ea0d439a01982a207ed84e53543fb | — |

Baixados e lidos só no cabeçalho/vigência (não sustentam mudança proposta): Atos Conjuntos 9 (94caca55…30f2, 6 p.), 11 (b40da0e9…9ec9, 6 p.), 13 (4efdf8ea…195f, 3 p.), 14 (da1f0404…4763, 2 p.), 16 (0be7fb2e…6938, 2 p.); Portaria CGIBS 15/2026 (018496ce…0a2a, 3 p.); Portaria RFB 763 (5cb9e71c…8a8f); IN RFB 2.353 (a6df81c1…77d4); ATC 16 (c9561961…7ec9); Portaria MF 3.709 (702256ad…711d). Planalto conferido sem efeito: Decs. 13.210–13.218, Leis 15.589–15.595, MPs 1.400–1.408.

---

## 3. Mudanças por regra

### 3.1 `index.md` (linhas 89–90) e `concepts/regimes-especificos.md` (linha 15) — alíquotas da CBS sobre combustíveis em 2027
- **Base hoje:** index.md:89 "Valores que dependem de ato ainda não publicado nesta data-base: … alíquotas da CBS sobre combustíveis em 2027 (ato do Ministro da Fazenda não conferido)". regimes-especificos.md:15 "Desde o Dec. 13.133/2026, o Ministro da Fazenda divulga as alíquotas da CBS por combustível a partir de 2027".
- **Documento:** Portaria MF 3.074/2026, art. 1º: "As alíquotas da Contribuição sobre Bens e Serviços - CBS incidentes sobre operações, ainda que iniciadas no exterior, com os combustíveis de que trata o art. 259, caput, incisos I a VIII, do Decreto nº 12.955 … ficam divulgadas na forma do Anexo"; art. 3º: "entra em vigor na data de sua publicação e produz efeitos a partir do nonagésimo primeiro dia contado da data de sua publicação" (publicação 09/10/2026). Anexo (R$/unidade): gasolina 0,7925/l; EAC 0,1922/l; diesel 0,3515/l; biodiesel 0,1480/l; GLP 0,1677/kg; EHC 0,1922/l; QAV 0,0712/l; óleo combustível 0,3403/kg.
  Portaria MF 3.543/2026, art. 1º: "O Anexo da Portaria MF nº 3.074 … fica substituído na forma do Anexo a esta Portaria"; art. 2º: "produzindo efeitos a partir de 1º de março de 2027". Novo Anexo: gasolina 0,8404/l; EAC 0,2097/l; diesel 0,3771/l; biodiesel 0,1480/l; GLP 0,1840/kg; EHC 0,2097/l; QAV 0,0826/l; óleo combustível 0,3590/kg. O novo Anexo não repete as ressalvas do anterior (biodiesel da agricultura familiar; GLP doméstico em botijão até 13 kg).
- **Mudança proposta:** tirar "alíquotas da CBS sobre combustíveis em 2027" da lista de pendências do index e criar regra nova (ver 4.1), com a Portaria 3.074 (efeitos a partir do 91º dia após 09/10/2026, ≈ 07 ou 08/01/2027 — ver Dúvidas) e a 3.543 (valores substitutos a partir de 01/03/2027). Catalogar Portaria MF 3.074, Portaria MF 3.543 e Portaria Conjunta MF/CGIBS 14 (degrau `ato-normativo`).

### 3.2 `concepts/cronograma-de-transicao.md` (linha 25), `index.md` (linha 90) e `rules/TRANS-PISCOFINS-EXT-2027.md` (linha 26) — créditos de PIS/Cofins contra a CBS
- **Base hoje:** cronograma:25 "O pedido de uso desses créditos (IN RFB 2.355/2026) só foi visto em fonte secundária e não está conferido." TRANS-PISCOFINS-EXT-2027:26 "Os créditos de PIS e Cofins não usados continuam válidos e seguem as regras dos arts. 378 a 383 da LC 214."
- **Documento (IN RFB 2.355, DOU 11/12/2026, vigor na publicação, art. 5º):** art. 56-A: crédito "em 31 de dezembro de 2026 … ainda não apropriados ou utilizados … poderá utilizá-los para compensação com débitos próprios da CBS, mediante prévia formalização do … PUC"; § 1º exige crédito válido, "registrados na EFD-Contribuições", não utilizado e disponível. Art. 56-B: PUC pelo estabelecimento matriz, no PER/DCOMP (ou Requerimentos Web se impossível). Art. 56-C: "referir-se a um único trimestre-calendário"; PIS e Cofins separados; § 3º "utilizada exclusivamente na compensação de débitos da CBS, vedados o ressarcimento em espécie e a compensação com outros tributos". Art. 56-D: "somente depois de transmitida a EFD-Contribuições relativa ao período de apuração de dezembro de 2026". Art. 56-E: § 1º após deferimento, uso "automática[mente] pela apuração assistida da CBS"; § 2º a apresentação "não extingue débito … não caracteriza compensação … não suspende a exigibilidade"; § 3º suspende o prazo do art. 378, I, entre a apresentação e a disponibilização; § 5º acréscimos legais "até a data da apresentação do PUC". Art. 56-F: veda crédito sujeito a decisão em processo em curso; declaração sob as penas da lei.
- **Mudança proposta:** catalogar IN-RFB-2355-2026 (degrau `ato-normativo`), retirar a ressalva de "fonte secundária" do cronograma e do index, e criar a regra nova 4.2. Na TRANS-PISCOFINS-EXT-2027, acrescentar link para a regra nova.

### 3.3 `rules/SIMPLES-OPCAO-REGULAR.md` (linha 26) e `patterns/orientar-simples-nacional-regime-regular.md` (linha 24) — janela de opção para 2027
- **Base hoje:** SIMPLES-OPCAO-REGULAR:26 "A operacionalização da janela fica com o CGSN, cujo ato não foi conferido nesta data-base; também não foi conferido se houve janela em setembro de 2026 para o 1º semestre de 2027." Pattern:24 "Pista não conferida (fonte secundária): a Resolução CGSN 194/2026 teria prorrogado a opção pelo regime regular para o 1º semestre de 2027 até 30/10/2026."
- **Documento (Res. CGSN 194, DOU 28/09/2026, vigor na publicação):** nova redação do art. 2º da Res. CGSN 186: "Para o período de janeiro a junho de 2027, a opção por apurar e recolher o … IBS e a … CBS de acordo com o regime regular … deverá ser exercida no Portal do Simples Nacional no período do dia 01 de setembro de 2026 ao dia 30 de outubro de 2026 e produzirá efeitos a partir de 1º de janeiro de 2027"; parágrafo único: cancelamento "em caráter irretratável no período do dia 03 de novembro de 2026 ao dia 20 de dezembro de 2026". Art. 1º da 186: opção pelo Simples de 01/09 a 15/10/2026, cancelamento 03/11 a 20/12/2026, regularização de pendências até 30/10/2026. Art. 3º: empresa em início de atividade com CNPJ de 16/10 a 31/12/2026 (Simples) e de 31/10 a 31/12/2026 (regime regular) fora dessas janelas.
- **Mudança proposta:** confirmar a janela do 1º semestre de 2027 (01/09 a 30/10/2026; cancelamento 03/11 a 20/12/2026; efeitos em 01/01/2027) com a fonte RES-CGSN-194-2026 e retirar a "pista não conferida". A janela de março/2027 (2º semestre) continua sem ato conferido.

### 3.4 `rules/SIMPLES-OPCAO-REGULAR.md` / `concepts` de Simples — Res. CGSN 199 (efeitos a partir de 01/01/2027)
- **Base hoje:** a base não cita as Res. CGSN 140/196/199 (grep sem resultado para "CGSN 19").
- **Documento:** art. 144-H (desenquadrado do Simei ou optante pendente em 2027) usa "as alíquotas previstas na primeira faixa dos Anexos I a V … e, quando aplicável, o fator 'r' de 0,28", com ajuste posterior; art. 144-I: o optante "deverá realizar ajustes nas apurações assistidas da CBS e do IBS quando houver ausência, insuficiência, incorreção ou divergência de informações no documento fiscal"; art. 144-J: autenticação gov.br "somente será exigida a partir de 5 de abril de 2027"; art. 45-B, § 2º: o valor recolhido (RAD/adquirente) "deverá ser informado … no PGDAS-D relativo ao período de apuração em que ocorreu a operação, para fins de dedução"; arts. 2º e 3º: novas tabelas do Anexo I (a partir de 2029) e do Anexo V (2027–2028, 2029, 2030, 2031, 2032, 2033+), com partilha de CBS e IBS; art. 4º revoga trechos da Res. 196.
- **Mudança proposta:** citar a Res. CGSN 199 no conceito/pattern do Simples (ajuste da apuração assistida pelo optante; uso do PGDAS-D para deduzir o recolhido pelo adquirente). As tabelas do Anexo V são detalhe de cálculo do Simples — registrar como fonte, sem copiar.

### 3.5 `rules/RESP-SOLIDARIA-SEM-DFE.md`, `rules/RAD-*`, `concepts/split-payment.md` (linha 23) e `concepts/mapa-das-normas.md` (linha 38) — data de início do split payment
- **Base hoje:** split-payment.md:23 "**Nenhum texto conferido fixa a data de início.** O Ato Conjunto 2/2026 só autorizou publicar o manual…". mapa:38 lista "ato conjunto com a data do split payment" como não encontrado.
- **Documento:** ATC SUARA 17 (DOU 21/12/2026), art. 1º: "Fica aprovada a documentação técnica … aplicáveis à Plataforma Pública do Split Payment: I - Guia Introdutório - versão 1.0.0; II - Manual de Integração - versão 1.2.0; III - Documento OpenAPI - versão 1.2.0; IV - Manual de Operações - versão 1.1.0; V - Manual de Segurança - versão 1.1.0; e VI - Manual de Tempos - versão 1.1.0"; art. 3º: vigor e efeitos "na data de sua publicação no Diário Oficial da União e no sítio eletrônico do CGIBS". Não há data de início do recolhimento.
- **Mudança proposta:** manter "sem data de início"; acrescentar que em 21/12/2026 a documentação técnica foi aprovada (ATC 17) e que a busca de 23/12 também não achou ato com data. Catalogar ATC-SUARA-17-2026. A documentação em si → **rtc-documentos-fiscais** (concepts/vinculacao-ao-pagamento-split-no-documento.md e rules/SPLIT-YC-110300-PREPARATORIO.md:26 "Nenhum ato lido fixa a data do split" continua verdadeiro).

### 3.6 `rules/IS-INICIO-EFEITO-ALIQUOTAS.md` (linha 26) e `concepts/imposto-seletivo.md` (linha 37) — alíquotas do IS a partir de 2028
- **Base hoje:** imposto-seletivo.md:37 "Para fatos de 2028 em diante, confira a lei nova do art. 31."
- **Documento:** Lei 15.588, art. 31: "O Poder Executivo federal encaminhará ao Congresso Nacional, até 31 de maio de 2027, projeto de lei que estabelecerá as alíquotas do IS aplicáveis a partir de 1º de janeiro de 2028"; art. 40, parágrafo único: "O disposto no Capítulo IV permanecerá em vigor até o início da produção de efeitos da lei prevista no art. 31." Nenhuma lei, MP ou decreto até 23/12/2026 fixa alíquotas de 2028.
- **Mudança proposta:** sem mudança de conteúdo; atualizar a data da conferência ("conferido em 23/12/2026: sem lei do art. 31"). Observação: o Cap. IV não tem data final própria — permanece até a lei nova produzir efeitos.

### 3.7 `concepts/regimes-diferenciados.md` (linha 50) — crédito presumido na compra de produtor rural e de TAC em 2027
- **Base hoje:** "Quem compra dele, do transportador autônomo, … tem crédito presumido a partir de 01/01/2027 (arts. 168 a 171; art. 544, III)" — sem os percentuais.
- **Documento:** Portaria Conjunta MF/CGIBS 16, art. 2º: "fixados em 4,48% … para a CBS e em 0,054% … para o IBS" (frete de TAC PF não contribuinte ou MEI), efeitos a partir de 01/01/2027; art. 4º: vale o percentual "vigente na data da aquisição do serviço de transporte, ainda que a confirmação do pagamento … ocorra em ano-calendário posterior". Portaria Conjunta MF/CGIBS 17, Anexo I: grupos 1 a 4 (CBS 2,32%/2,59%/4,36%/4,08%; IBS 0,022%/0,025%/0,040%/0,038%), produtor rural integrado CBS 1,58%/IBS 0,015%, "percentual geral" CBS 3,12%/IBS 0,029%; art. 3º: aquisições com fato gerador de 01/01 a 31/12/2027.
- **Mudança proposta:** regras novas 4.3 e 4.4 (percentuais de 2027) e link no conceito.

### 3.8 `concepts/regimes-especificos.md` (linhas 19 e 30) — imóveis: alocação de crédito, redutor de ajuste e recálculo
- **Base hoje:** :30 "Os dois regulamentos ganharam regras sobre redutor de ajuste estimado e recálculo obrigatório em incorporação e loteamento (art. 375-A)".
- **Documento:** Ato Conjunto 20, art. 3º: cada empreendimento recebe "CIB-Obra"; § 2º "Até a entrada em efetiva operação do CIB-Obra, o Cadastro Nacional de Obras – CNO será utilizado"; art. 4º: incorporadoras e loteadoras "deverão emitir a … NF-e ABI, modelo 77, do tipo Alocação de Créditos"; § 3º rateio mensal dos indiretos pela proporção dos custos diretos; art. 5º: "é vedada a apropriação de créditos de CBS e de IBS sobre os bens e serviços adquiridos … para a realização das contrapartidas que integrem o redutor de ajuste"; § 2º não podem compensar débitos e, se usados, "deverão ser estornados". Vigor na publicação (DOU e sítio do CGIBS). Ato Conjunto 21, art. 2º: recálculo "até o último dia útil do mês seguinte ao da conclusão da obra" (habite-se) e "anualmente, até o último dia útil do mês de dezembro"; art. 3º: recálculo "não altera o valor do redutor de ajuste já atribuído"; arts. 4º e 6º: diferença a recolher até o último dia útil do mês seguinte ao recálculo (obra) ou "de janeiro do ano seguinte" (anual); a maior vira crédito ou restituição; art. 7º atualização pelo IPCA; art. 13: vedado crédito das contrapartidas incluídas no redutor inicial, salvo gastos após o recálculo. Parágrafo único do art. 1º: aplica-se a aquisições de imóvel até 31/12/2026 (qualquer alienante) e, a partir de 01/01/2027, de alienante fora do regime regular.
- **Mudança proposta:** regra nova 4.5 (vedação de crédito das contrapartidas + alocação por CIB-Obra/CNO) e 4.6 (prazos do recálculo). Emissão da NF-e ABI "Alocação de Créditos" e documentos do art. 195 do Ato 12 → **rtc-documentos-fiscais** (concepts/cronograma-de-obrigatoriedade-por-documento.md:37 já traz a NF-e ABI em 01/03/2027 — ver Dúvidas).

### 3.9 `concepts/regimes-diferenciados.md` (linha 44) — automóveis PcD/TEA
- **Base hoje:** "| Automóveis para PcD, TEA e taxistas | 149 a 155 | Requisitos próprios |".
- **Documento:** Ato Conjunto 22: laudo emitido por serviço público de saúde, privado conveniado ao SUS ou Detran/clínicas credenciadas (art. 2º, § 1º); laudo permanente "prazo indeterminado de validade" (§ 3º, I); requerimento em sistema eletrônico único RFB/estado (art. 3º); reconhecimento tácito do IBS "no prazo de dez dias úteis contados da decisão favorável em relação à CBS" (art. 4º, § 1º); autorização com "validade de duzentos e setenta dias" (§ 2º); pedidos de isenção de IPI pendentes em 31/12/2026 convertidos (art. 6º); "produzindo efeitos até 31 de dezembro de 2027" (art. 7º). ADI RFB 9, arts. 5º e 6º: a alíquota zero de CBS e IS para os casos cobertos pela isenção de IPI da Lei 8.989 em 31/12/2026 "dispensa a apresentação de novo pedido", e as autorizações já emitidas "permanecem eficazes … desde que utilizadas dentro do respectivo prazo de validade".
- **Mudança proposta:** regra nova 4.7.

### 3.10 `rules/REPORTO-2028.md`, `rules/REPETRO-2040.md` e conceito de regimes aduaneiros — habilitações anteriores
- **Base hoje:** as regras não tratam da validade das habilitações de PIS/Cofins/IPI na CBS (grep sem resultado para "habilita" nesses arquivos).
- **Documento:** ADI RFB 9, art. 1º: atos de habilitação/coabilitação "permanecem eficazes, a partir de 1º de janeiro de 2027"; art. 2º lista Repetro-Industrialização, Reporto, Reidi, Rehidro, Padis, RET das incorporações e Recine; art. 3º: não exige novo requerimento desde que o benefício esteja "expressamente disciplinado pela legislação aplicável à CBS", ato válido, sem cancelamento e com requisitos mantidos; art. 9º "não constitui concessão, ampliação, prorrogação".
- **Mudança proposta:** uma linha em REPORTO-2028 e REPETRO-2040 (e no conceito de regimes aduaneiros), com fonte ADI-RFB-9-2026.

### 3.11 `rules/RESIDUOS-CRED-PRES-CBS-2027.md` / conceito de Simples — crédito presumido do estoque para optante do Simples no regime regular
- **Base hoje:** cronograma:29 "Crédito presumido de CBS sobre o estoque em 01/01/2027, apurado até 30/06/2027 (art. 381)" — sem tratar do optante do Simples.
- **Documento:** ADI RFB 10, art. 2º: optantes do Simples "que exerçam a opção pela apuração e pelo recolhimento da … CBS pelo regime regular … têm direito à apropriação do crédito presumido previsto no art. 381 da Lei Complementar nº 214".
- **Mudança proposta:** acrescentar no cronograma e no pattern do Simples, fonte ADI-RFB-10-2026.

### 3.12 `rules/DISPENSA-CNPJ-NANO-PRODUTOR-TAC-2028.md` (linhas 22 e 26) — nanoempreendedor
- **Base hoje:** :22 "O nanoempreendedor fica dispensado da inscrição no CNPJ e da emissão de documento fiscal até 31/12/2028, salvo se optar pelo regime regular (Ato Conjunto 6)."
- **Documento:** Dec. 13.140, art. 1º: dispensa "pela União" do CNPJ e da emissão de DF-e para o nanoempreendedor, sem prazo final no texto; parágrafo único, II: as dispensas "produzirão efeitos, no âmbito das competências relacionadas ao IBS, a partir de 1º de janeiro de 2029, e após manifestação favorável do … CGIBS"; art. 2º: DASN-SIMEI pode ser usada como documento fiscal do MEI nas vendas a consumidor final.
- **Mudança proposta:** registrar o Dec. 13.140 ao lado do Ato Conjunto 6 (dispensa federal sem termo final; no IBS só de 2029 em diante e condicionada) e mandar a parte do DASN-SIMEI como documento → **rtc-documentos-fiscais**. A relação entre "até 31/12/2028" (Ato 6) e o Decreto vai para Dúvidas.

### 3.13 Importação — base de cálculo (sem regra hoje)
- **Base hoje:** não há regra de base de cálculo na importação (rules/IMP-PAGTO-ANTES-ENTREGA.md trata só do pagamento).
- **Documento:** Ato Conjunto 19, art. 2º: integram a base, "quando incidentes até a sua liberação", Taxas de Avaliação da Conformidade e de Serviços Metrológicos (Lei 9.933), TFPC (Lei 10.834), TCIF e TS (Lei 13.451) e taxas de fiscalização agropecuária (DL 1.899); art. 3º: informadas na DUIMP/DIR "em campo próprio"; parágrafo único: licença que ampare várias declarações vai inteira para a primeira. Vigor na publicação.
- **Mudança proposta:** regra nova 4.8; campo da DUIMP/DIR → avisar **rtc-documentos-fiscais**.

### 3.14 Seguros (sem regra hoje)
- **Documento:** Ato Conjunto 23, art. 2º: receitas financeiras de ativos garantidores de provisões técnicas consideradas "na proporção dos períodos em que o ativo permanecer nessa condição … a partir de 1º de janeiro de 2027"; § 1º informada na DeRE "em evento específico"; art. 3º ativo permanece informado até liquidação.
- **Mudança proposta:** linha no conceito regimes-especificos (serviços financeiros/seguros) com fonte ATO-CONJ-23-2026; evento na DeRE → **rtc-documentos-fiscais**/DERE-EVENTOS.

### 3.15 `concepts/zona-franca-de-manaus-e-alc.md` (linha 15)
- **Base hoje:** "A indústria incentivada também precisa de projeto aprovado pelo CAS com PPB (arts. 442 e 460). Os projetos já aprovados devem ser 'adequados'…".
- **Documento:** Res. CAS-SUFRAMA 540, art. 7º, § 1º (categorias para o crédito presumido de IBS: bem intermediário, bem final, bem de capital, bem de informática, bem com incentivo estadual integral); § 2º "Cada produto receberá um único enquadramento para fins de IBS, ressalvada a hipótese de que trata o art. 13"; art. 12, § 1º "O enquadramento produz efeitos a partir da publicação do ato aprobatório"; art. 9º o enquadramento "não implica classificação fiscal … na NCM".
- **Mudança proposta:** acrescentar no conceito ZFM, fonte RES-CAS-SUFRAMA-540-2026; vigor na publicação (art. 61) — qual das duas datas do DOU, ver Dúvidas.

### 3.16 `concepts/mapa-das-normas.md` (linha 38)
- **Base hoje:** "Conferido em 19/12/2026 e não encontrado. Decreto que altere o Regulamento da CBS depois do 13.194 (lista do Planalto até o Dec. 13.210, de 18/12) …".
- **Mudança proposta:** atualizar para 23/12/2026 (até o Dec. 13.218, nenhum altera o Regulamento) e acrescentar na tabela: Portarias MF 3.074 e 3.543, Portarias Conjuntas MF/CGIBS 14, 16 e 17, ADIs RFB 9 e 10, IN RFB 2.355, Res. CGSN 194 e 199, Dec. 13.140, ATC SUARA 17, Atos Conjuntos 19 a 23.

---

## 4. Regras novas propostas

| # | ID sugerido | Texto da regra (o que o documento diz) | Vigência | Fonte |
|---|---|---|---|---|
| 4.1 | CBS-COMBUSTIVEIS-ALIQ-2027 | Alíquotas específicas da CBS por unidade (Anexo da Portaria MF 3.074) a partir do 91º dia após 09/10/2026; Anexo substituído pela Portaria MF 3.543 a partir de 01/03/2027 (valores na seção 3.1). Base em volume a 20 °C para líquidos por volume. | de ≈07–08/01/2027 (3.074) e de 01/03/2027 (3.543) | PORT-MF-3074-2026 art. 1º, 3º e Anexo; PORT-MF-3543-2026 arts. 1º e 2º; Dec. 13.133 |
| 4.2 | CRED-PISCOFINS-PUC | Crédito de PIS/Cofins não cumulativo existente em 31/12/2026 só é usado contra débito próprio da CBS por PUC (PER/DCOMP, pela matriz, um trimestre por pedido, PIS e Cofins separados), depois de transmitida a EFD-Contribuições de 12/2026; uso automático na apuração assistida após deferimento; a apresentação não extingue nem suspende o débito; vedado ressarcimento em espécie ou outra compensação. | desde 11/12/2026 (publicação); uso a partir da EFD de 12/2026 | IN-RFB-2355-2026 (IN 2.055 arts. 56-A a 56-F) |
| 4.3 | CRED-PRES-TAC-2027 | Crédito presumido 2027 na compra de frete de TAC PF não contribuinte ou MEI: CBS 4,48%, IBS 0,054% (coeficiente C 0,0448 e 0,00054); vale o percentual da data da aquisição. | 01/01/2027 a 31/12/2027 | PORT-CONJ-MF-CGIBS-16-2026 arts. 2º a 5º |
| 4.4 | CRED-PRES-PRODUTOR-RURAL-2027 | Crédito presumido 2027 na compra de produtor rural/integrado não contribuinte: percentual por grupo do Anexo II (NCM do documento fiscal), integrado 1,58%/0,015%, geral 3,12%/0,029%. | fatos geradores de 01/01 a 31/12/2027 | PORT-CONJ-MF-CGIBS-17-2026 arts. 2º e 3º, Anexos I e II |
| 4.5 | IMOVEL-CRED-ALOCACAO-CONTRAPARTIDAS | Incorporadora/loteadora aloca créditos por empreendimento (CIB-Obra; CNO até o CIB-Obra operar); indiretos rateados pela proporção dos custos diretos; vedado crédito de bens/serviços das contrapartidas que integram o redutor de ajuste (estorno se usado). | desde a publicação (22/12/2026 no sítio do CGIBS; DOU não confirmado) | ATO-CONJ-20-2026 arts. 3º a 5º |
| 4.6 | IMOVEL-RECALCULO-REDUTOR-ESTIMADO | Recálculo de CBS/IBS quando o redutor usou estimativa: até o último dia útil do mês seguinte à conclusão da obra e anualmente até o último dia útil de dezembro; diferença a pagar no prazo do art. 4º/6º; a maior vira crédito ou restituição; IPCA; redutor atribuído não muda. | desde a publicação (22/12/2026, idem) | ATO-CONJ-21-2026 arts. 1º a 13 |
| 4.7 | AUTO-PCD-TEA-RECONHECIMENTO | Alíquota zero de CBS/IBS na compra de automóvel por PcD/TEA: laudo (SUS/Detran), requerimento eletrônico único, IBS tácito em 10 dias úteis após a decisão da CBS, autorização válida por 270 dias; autorizações de IPI já emitidas valem para CBS e IS no prazo delas. | Ato 22: da publicação até 31/12/2027; ADI 9: a partir de 01/01/2027 | ATO-CONJ-22-2026; ADI-RFB-9-2026 arts. 5º e 6º |
| 4.8 | IMP-BASE-TAXAS-LIBERACAO | Na importação de bens materiais integram a base de CBS/IBS as taxas listadas no Ato 19, quando incidentes até a liberação; valor informado em campo próprio da DUIMP/DIR. | desde a publicação (22/12/2026, idem) | ATO-CONJ-19-2026 arts. 2º e 3º |
| 4.9 | HABILITACAO-PISCOFINS-IPI-VALE-CBS | Habilitações/coabilitações da RFB (Repetro-Industrialização, Reporto, Reidi, Rehidro, Padis, RET, Recine e outras da LC 214) seguem eficazes para a CBS sem novo requerimento, cumpridos os requisitos. | a partir de 01/01/2027 | ADI-RFB-9-2026 arts. 1º a 4º e 7º |
| 4.10 | SIMPLES-JANELA-1S2027 | Janela da opção pelo regime regular para jan–jun/2027: 01/09 a 30/10/2026; cancelamento 03/11 a 20/12/2026; efeitos 01/01/2027; empresa nova com CNPJ de 31/10 a 31/12/2026 fora da janela geral. (Pode ser fundida em SIMPLES-OPCAO-REGULAR.) | 1º semestre de 2027 | RES-CGSN-194-2026 |

---

## 5. Dúvidas para o contador

1. **Início das alíquotas de combustíveis.** A Portaria 3.074 produz efeitos "a partir do nonagésimo primeiro dia contado da data de sua publicação" (09/10/2026). Contando o dia da publicação como o 1º, o 91º dia é 07/01/2027; contando a partir do dia seguinte, 08/01/2027. Qual data a base deve fixar? E de 01/01/2027 até essa data, qual alíquota da CBS vale para combustíveis?
2. **Valores de janeiro e fevereiro de 2027.** A Portaria 3.543 substitui o Anexo da 3.074 "produzindo efeitos a partir de 1º de março de 2027". Leitura do texto: Anexo antigo do início dos efeitos da 3.074 até 28/02/2027, novo a partir de 01/03/2027. Confirmar.
3. **Ressalvas retiradas do Anexo.** O Anexo antigo excetuava o biodiesel da agricultura familiar e o GLP doméstico em botijão de até 13 kg; o novo não traz essas ressalvas. As exceções sumiram ou continuam valendo por outra norma (Regulamento, art. 259 e seguintes)?
4. **Atos Conjuntos 19 a 23 no DOU.** O sítio do CGIBS diz "publicado … em 22/12/2026" e os arquivos têm "DOU" no nome, mas a busca do DOU não os achou (nem por número nem por termos do texto). Como todos "entra[m] em vigor na data de sua publicação no DOU e no sítio", qual data de vigência registrar?
5. **Ato Conjunto 20 × cronograma da NF-e ABI.** O Ato 20 manda emitir a NF-e ABI "do tipo Alocação de Créditos" com vigor na publicação, e a base de documentos fiscais registra obrigatoriedade da NF-e ABI em 01/03/2027. A alocação de créditos é exigida antes de 01/03/2027?
6. **Nanoempreendedor.** Ato Conjunto 6 dispensa até 31/12/2028; Dec. 13.140 dispensa "pela União" sem termo final, e para o IBS só a partir de 01/01/2029, com manifestação do CGIBS. A dispensa federal passa a não ter data final? E para o IBS em 2027–2028, vale o Ato 6?
7. **ADI 10 e o Simples.** O ADI fala só da CBS (art. 41, § 3º, do Dec. 12.955). O crédito presumido do estoque do art. 381 alcança também o optante que escolheu o regime regular só no IBS?
8. **Res. CAS-SUFRAMA 540.** Art. 61: "entra em vigor na data de sua publicação". A busca do DOU devolve duas entradas (18/12/2026 e 21/12/2026, Extra B); a lida é a de 21/12. Qual publicação conta (republicação, retificação ou duplicidade)?
9. **Res. CGSN 199, art. 144-H.** Primeira faixa e fator "r" de 0,28 até haver informações de RBT12 — isso vale só para o desenquadrado do Simei e para o optante pendente de 2027, ou para todo início de atividade?

---

## 6. O que não consegui baixar ou ler, e por quê

- **Atos Conjuntos 19 a 23 no DOU:** não achados na busca pública do in.gov.br (pode ser atraso de indexação ou edição extra não indexada). Lidos no PDF do CGIBS, que é fonte oficial.
- **Documentação técnica do split (ATC 17)** em consumo.tributos.gov.br e no CGIBS: não baixada — é tema de documentos fiscais e não fixa data.
- **Atos Conjuntos 9, 11, 13, 14 e 16:** baixados com hash (seção 2), lidos só no cabeçalho por escopo/tempo; o 13 (IPCA dos valores dos regulamentos) e o 14 (margens na importação de serviços financeiros) podem tocar valores da base e merecem leitura própria.
- **Páginas dinâmicas do CGIBS** (`/noticias`, `/documentos-tecnicos`, `/comunicados-oficiais`): a lista vem por script e chegou vazia.
- **Normas da Receita (normas.receita.fazenda.gov.br):** o sistema virou aplicação de script com API própria; usei o texto do DOU, que é a publicação oficial.
- **Res. CGSN 186 (texto original) e 196:** não lidas; a 194 e a 199 só alteram trechos e foram lidas na íntegra.
- **Hash comparável com a captura de 19/12:** os hashes de texto daqui usam extrator diferente; para recatalogar, rodar o extrator da base sobre os mesmos URLs.
- **Portal da Legislação (www4.planalto.gov.br) com listas anuais:** redireciona para o portal novo, que recusou a conexão; a varredura foi feita por número de ato no ccivil_03.
