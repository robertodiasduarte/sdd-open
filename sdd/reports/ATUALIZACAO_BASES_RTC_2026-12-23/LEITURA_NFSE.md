# Relatório — Portal da NFS-e nacional × base `rtc-documentos-fiscais`

Data da leitura: 2026-12-23. Data-base da base: 2026-12-19. Só leitura: nada foi alterado no repositório.

Método: inventário pela API JSON do Plone do portal (`https://www.gov.br/nfse/++api++/@search`, filtros `portal_type` = File, News Item e Document; `created` e `modified` a partir de 2026-09-01). Páginas e notícias lidas pela API (`/++api++/pt-br/<caminho>`), com SHA-256 da resposta JSON, como no registro-captura da base. Arquivos baixados por `<url>/@@download/file` (a URL simples devolve a página HTML do Plone, não o arquivo), com SHA-256 do arquivo como baixado. Texto dos PDFs extraído com `pdftotext -layout`; planilhas lidas como XML (zipfile), sem abrir nem executar nada. Datas de publicação: campo `created` da API (UTC). Os PDFs da NFS-e não usam marcação de mudança por cor.

## 1. Inventário

### 1.1 Itens ligados à reforma no portal, criados ou alterados desde 2026-09-01

**Biblioteca > Documentação técnica > RTC** (página modificada em 2026-12-19 01:33 UTC)

| Criado (UTC) | Item | Na base? |
|---|---|---|
| 2026-10-01 | NT 009 v1.01 (`nota-tecnica-009-se-cgnfs-e-v-1-01.pdf`) | não (substituída pela v1.02) |
| 2026-10-01 | Anexo VI v1.04.01 (`anexovi-leiautesrn_rtc_ibscbs-v1-04-01-nt009.xlsx`) | não (substituído pela v1.04.02) |
| 2026-10-01 | **Anexo VII v1.03.00** — tabela cIndOp (`anexovii-indop_ibscbs_v1-03-00-nt009.xlsx`) | declarado não lido → **lido agora** |
| 2026-10-26 | Anexo VIII v01.02.00 — tabela de correlação (`anexo_viii-tabela-correlacao-v01-02-00-20261026.xlsx`) | não; baixado, não comparado (ver seção 6) |
| 2026-12-02 | NT 009 v1.02 e Anexo VI v1.04.02 | sim; hash igual ao da base |
| 2026-12-11 | **NT 008 v1.03** — DANFSe (`nt-008-se-cgnfse-danfse-v1-03.pdf`, capa 02/12/2026); hoje não aparece mais na lista da pasta | declarada não lida → **lida agora** |
| 2026-12-17 | **NT 008 v1.03.01** — DANFSe (`nt-008-se-cgnfse-danfse-20261215-v-1-03-01.pdf`, capa 15/12/2026) | **nova para a base** (saiu antes da data-base, mas a base não a viu) |
| 2026-12-19 01:27 | NT 011 v1.00 (arquivo publicado de novo) | sim; hash igual ao da base |
| 2026-12-19 01:27 | **Anexo X — leiaute ReOps da NFS-e Digi v1.00** (`anexo_x-snnfsedigi-v1-00-1.xlsx`, aba `ReOps_0_0_4`) | **novo** |

**Biblioteca > Documentação Atual (Produção)** (página modificada em 2026-12-18; JSON com o mesmo hash da base, `b45d0ea4…`)

| Criado (UTC) | Item | Na base? |
|---|---|---|
| 2026-12-08 | Anexo I v1.02-20261208, Anexo II v1.02-20261208, XSD v1.02-20261208 | não |
| 2026-12-09 | Guias do Emissor Web e do Painel Municipal v1.4 (20261208) | não (operacionais) |
| 2026-12-10 (mod. 2026-12-16) | **Anexo I v1.02-20261210** — leiaute e regras da DPS/NFS-e 1.02 em produção | **lido agora** |
| (2026-02-09) | Anexo I v1.01-20260209 — regras dos endpoints 1.01 ainda em produção | **lido agora** (para comparar) |
| — | Anexo C indOp v1.01 (endpoints 1.01) | baixado, não comparado |

**Produção restrita**: Anexos I e II v1.01-20261124, v1.02-20261208 e v1.02-20261210; XSD 20261124 e 20261208; manuais e guias de 23 e 24/11/2026. Não lidos (versões de teste das mesmas peças de produção).

**Páginas (Document)**

| Criada / modificada | Página | Na base? |
|---|---|---|
| 2026-11-27 / 2026-12-18 | Cronograma das Releases da NT 009 | **lida agora** |
| 2017 / 2026-11-24 | Perguntas Frequentes (vigência declarada desde 16/09/2026) | **lida agora**: tem a data "até 31/12/2026" |
| 2025-10-31 / 2026-12-18 | APIs – Produção e Produção Restrita | baixada; não traz regra |

**Notícias desde 2026-09-01** (17 no total; as que tratam da reforma)

| Criada | Título curto | Na base? |
|---|---|---|
| 2026-09-16 | Publicado o Perguntas e Respostas da NFS-e | não |
| 2026-09-28 | Painel Municipal permite antecipar o Emissor Nacional para o Simples | não |
| 2026-10-09 | Ato Técnico Conjunto RFB/CGIBS nº 7 aprova NT 009 v1.01 e NT 010 (NFS-e Via) | **lida agora** |
| 2026-10-20 / 2026-11-24 | Release 1 / Release 2 da NT 009 em produção restrita | não (técnicas) |
| 2026-10-29 | Leiaute em produção e regras de IBS/CBS | sim; hash igual |
| 2026-10-29 | Simples Nacional só no Emissor Nacional | sim; hash igual |
| 2026-11-13 | Ato Conjunto 7 muda o cronograma da NFS-e | **lida agora** |
| 2026-12-04 | Releases 1 a 3 entram em produção em 08/12 | **lida agora** |
| 2026-12-08 | Releases 1 a 3 em produção | sim; hash igual |
| 2026-12-19 01:36 | **NFS-e Nacional publica a NT 011/2026 (NFS-e Digi)** | **nova**, lida agora |

As outras notícias falam de reuniões, homologação em Belo Horizonte, procurações e NFS-e Via (NT 010 em produção desde 19/10/2026).

### 1.2 O que é novo depois de 2026-12-19

Segundo `created`/`modified` da API:
- 2026-12-19 01:27–01:50 UTC (noite de 18/12 em Brasília): notícia da NT 011, Anexo X v1.00 e nova publicação do arquivo da NT 011 (mesmo SHA-256 da base).
- 2026-12-22: Anexo VI da NFS-e Via, "Guia para Manifestação do Adquirente" v01.02 (capa "Setembro/2026"), e as páginas "Manuais e anexos" e "Links" da NFS-e Via.
- Nenhuma notícia, NT ou anexo da NFS-e nacional depois disso, até a consulta de 2026-12-23.
- Saiu antes de 19/12 e a base não tem: **NT 008 v1.03.01** (17/12) e **Anexo I v1.02-20261210** de produção (modificado em 16/12).

## 2. Documentos lidos

| ID | Título | Versão | Publicação | URL | Arquivo | SHA-256 | Págs. |
|---|---|---|---|---|---|---|---|
| NFSE-NT008-V1.03 | NT SE/CGNFS-e nº 008 — Especificações Técnicas do DANFSe | 1.03 (capa 02/12/2026) | portal 2026-12-11 | https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc/nt-008-se-cgnfse-danfse-v1-03.pdf | nt-008-se-cgnfse-danfse-v1-03.pdf | 4da7e6d462d0b7259d5dad9952148b737a0cc45abc34a771d88a4d8da6127d1e | 43 |
| NFSE-NT008-V1.03.01 | NT SE/CGNFS-e nº 008 — Especificações Técnicas do DANFSe | 1.03.01 (capa 15/12/2026) | portal 2026-12-17 | https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc/nt-008-se-cgnfse-danfse-20261215-v-1-03-01.pdf | nt-008-se-cgnfse-danfse-20261215-v-1-03-01.pdf | 3a40559653db1cf789497efb5498fc9f40aab5d4ec24006274128a66a4b75949 | 43 |
| NFSE-ANEXOVII-V1.03.00 | Anexo VII da NT 009 — Indicadores de Operação (cIndOp) do IBS/CBS | 1.03.00 | portal 2026-10-01; produção restrita 27/11/2026; vigência desde 01/11/2026 (cronograma) | https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc/anexovii-indop_ibscbs_v1-03-00-nt009.xlsx | anexovii-indop_ibscbs_v1-03-00-nt009.xlsx | 95f30a44ee94adeea57fb92f3a0337b1e62fdc106f393e73894087889be9e5aa | 1 aba, 41 códigos |
| NFSE-ANEXOI-V1.02-20261210 | Anexo I — Leiaute e regras da DPS/NFS-e 1.02 (Sefin/ADN), produção | 1.02-20261210 | portal 2026-12-10, modificado 2026-12-16 | https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/documentacao-atual/anexo-i-sefin-adn-dps-nfse-snnfse-v1-02-20261210.xlsx | anexo-i-sefin-adn-dps-nfse-snnfse-v1-02-20261210.xlsx | 8cfdca673129cba16ec570a6cc87a13251b367f14947f7e6c11e6f82ca068f6a | 7 abas |
| NFSE-ANEXOI-V1.01-20260209 | Anexo I — Leiaute e regras da DPS/NFS-e 1.01 (endpoints 1.01 ainda em produção) | 1.01-20260209 | (anterior a set/2026) | https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/documentacao-atual/anexo-i-sefin-adn-dps-nfse-snnfse-v1.01-20260209.xlsx | anexo-i-sefin-adn-dps-nfse-snnfse-v1.01-20260209.xlsx | de5bc492959eadc8bfa7540e16939995924f2188f743648eaf84d3b31e9eeb7c | 5 abas |
| NFSE-ANEXOX-V1.00 | Anexo X — leiaute ReOps da NFS-e Digi (aba ReOps_0_0_4) | 1.00 | portal 2026-12-19 | https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc/anexo_x-snnfsedigi-v1-00-1.xlsx | anexo_x-snnfsedigi-v1-00-1.xlsx | e23356e5be4ccd6732907da1d66ff59cda86c0eb522ca20a3e6fc262be981675 | 1 aba, 90 linhas |
| NFSE-NT011-V1.00 (conferência) | NT SE/CGNFS-e nº 011 — NFS-e Digi | 1.00 (11/12/2026) | portal 2026-12-19 (nova publicação) | (já no CATALOGO) | nt-011-se-cgnfse-v1-0.pdf | 0e196059983c4f9c882005a55021618153b802ca0a71086c76ea5bd5d8894310 (= base) | 22 |
| NFSE-NT009-V1.02 / ANEXOVI-V1.04.02 (conferência) | — | — | — | (já no CATALOGO) | — | 1f686838… e 5c585d80… (= base) | 25 / 7 abas |
| NFSE-VIA-ANEXOVI-V01.02 | Manual da NFS-e Via v1.02 — Anexo VI: Guia para Inclusão do Evento de Manifestação do Adquirente | 01.02 (capa "Setembro/2026") | portal 2026-12-22 | https://www.gov.br/nfse/pt-br/nfs-e-via/documentacao-tecnica/manuais-e-anexos/anexo-vi-guia-para-manifestacao-do-adquirente-v-01-02-1.pdf | anexo-vi-guia-para-manifestacao-do-adquirente-v-01-02-1.pdf | 883c63ef5036b9c8f9798495ede070d9c837d08b9ced2e51ac5f4f91e9bca05d | 16 |
| NFSE-NOT-20261219-NT011 | Notícia: NFS-e Nacional publica NT 011/2026 (NFS-e Digi) | — | 2026-12-19 01:36 UTC | https://www.gov.br/nfse/pt-br/noticias/nfs-e-nacional-publica-nota-tecnica-no-011-2026-com-o-novo-modelo-para-plataformas-e-servicos-digitais | JSON da notícia | 05365121743f69eb78274dde86f678e69ac51835c1303e28e818dd0e3bbb85fb | — |
| NFSE-NOT-20261204-REL | Notícia: Releases 1, 2 e 3 entram em produção em 08/12 | — | 2026-12-04, mod. 2026-12-09 | https://www.gov.br/nfse/pt-br/noticias/releases-1-2-e-3-da-nota-tecnica-009-entram-em-producao-em-07-de-dezembro | JSON | aeb9c7019529daea59e3bfffa46f7b8735f437493172a1f764a9995fa4c3be22 | — |
| NFSE-NOT-20261113-ATO7 | Notícia: Ato Conjunto 7 muda o cronograma da NFS-e | — | 2026-11-13 | https://www.gov.br/nfse/pt-br/noticias/cgnfs-e-informa-ato-conjunto-rfb-cgibs-no-7-2026-atualiza-o-cronograma-de-obrigatoriedade-de-emissao-da-nfs-e-para-ibs-e-cbs | JSON | 2e7d700b927e21a263f7a9bb690a75067d9acf933ead286be89986aa7592af63 | — |
| NFSE-NOT-20261009-ATC7 | Notícia: Ato Técnico Conjunto 7 aprova NT 009 v1.01 e NT 010 | — | 2026-10-09, mod. 2026-10-15 | https://www.gov.br/nfse/pt-br/noticias/publicado-o-ato-tecnico-conjunto-rfb-cgibs-no-7-aprovando-a-versao-1-01-da-nota-tecnica-009-nfs-e-e-a-nota-tecnica-010-da-nfs-e-via | JSON | 060df7442c2934016e97ce7e66a6911d40c6db30582e286c12c7e3e1aac988be | — |
| NFSE-PAG-CRONOGRAMA-NT009 | Página: Cronograma das Releases da NT 009 | — | criada 2026-11-27, mod. 2026-12-18 | https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/atualizacoes-e-implantacoes/cronograma-das-releases-da-nota-tecnica-009 | JSON | f1c0bd6279f16f3723fd20fa159da1148660c863ac298089889134bf4a74ec61 | — |
| NFSE-PAG-FAQ | Página: Perguntas Frequentes | — | mod. 2026-11-24 (effective 2026-09-16) | https://www.gov.br/nfse/pt-br/perguntas-frequentes | JSON | e762a08d3674a39814d9bbe52f233c5592e5a5a127ab37d9da6bfc79c4f7f687 | — |

Também conferidos, com hash igual ao da base: NFSE-PAG-DOCATUAL, NFSE-NOT-20261029-LEIAUTE, NFSE-NOT-20261029-SN e NFSE-NOT-20261208-REL. Nada mudou nesses textos.

**NT 008 v1.03 × v1.03.01.** O texto extraído é igual, salvo a data da capa, uma linha nova no histórico (p. 5: "1.03.01 15/12/2026 Correção da fórmula do Total de Ajustes (Deduções/Reduções) para o ISSQN") e a ordem dos termos dessa fórmula na tabela de campos. Para a base, a versão a citar é a **v1.03.01**.

## 3. Mudanças por regra

### 3.1 NFSE-SEM-REJEICAO-IBSCBS-ADN (status premissa)

**(a) A data "até 31/12/2026" está numa fonte oficial do portal.**
- Base hoje: `rules/NFSE-SEM-REJEICAO-IBSCBS-ADN.md` linha 26: "A data final "31/12/2026" que circula em sites não aparece em fonte oficial." O mesmo está em `index.md` linha 63, `concepts/outros-documentos-cte-nfse-bpe.md` linha 50, `concepts/cronograma-de-obrigatoriedade-por-documento.md` linha 59 e `patterns/localizar-nota-tecnica-vigente.md` linha 50. O registro-captura também diz "Nenhuma fonte oficial lida traz essa data".
- Documento: NFSE-PAG-FAQ, item 15.1: "Não rejeição é diferente de sem consequência: até 31/12/2026, a ausência do IBS/CBS não rejeita o documento fiscal — mas evidencia "desconformidade", sujeitando o emitente às sanções previstas no Ato Conjunto nº 4/2026, conforme a categoria e a respectiva data de vigência". O item 15.2 diz: "O que é suspenso: apenas a regra que verifica se os grupos IBSCBS estão presentes na DPS/NFS-e. Documentos sem esses grupos continuam sendo autorizados normalmente (até a data-limite de cada categoria, ver 15.1)".
- Mudança proposta: a data "31/12/2026" passa a constar como **dita pelo FAQ oficial do portal** (página modificada em 24/11/2026), que é comunicado e não norma. Nenhum Ato Conjunto lido fixa a data. O próprio FAQ dá dois termos finais diferentes (31/12/2026 no 15.1, "data-limite de cada categoria" no 15.2) e lista categorias em 01/12/2026, o que o Ato 7 já tinha mudado. Status continua premissa.

**(b) O Anexo I de produção do leiaute 1.02 mantém a E0855; o Anexo I do leiaute 1.01 não a tem.**
- Base hoje: linha 11 (`conflito_com: [NFSE-ANEXOVI-V1.04.02]`) e linha 26 (o conflito citado é só com o Anexo VI v1.04.02).
- Documento: NFSE-ANEXOI-V1.02-20261210, aba "RN DPS_NFS-e 1.02", linha 608: "É obrigatório declarar informações de IBS/CBS quando a data de competência for igual ou posterior a 01/10/2026." — Obrig. | Rej. | E0855. Já no NFSE-ANEXOI-V1.01-20260209, aba "RN DPS_NFS-e", existem só a E0850 (linha 545) e a E0854 (linha 546); **não há E0855**.
- Mudança proposta: acrescentar NFSE-ANEXOI-V1.02-20261210 a `conflito_com` e registrar que o conflito está na documentação de **produção** do leiaute 1.02 (endpoints em produção desde 08/12/2026). Nos endpoints 1.01, que seguem em paralelo, a documentação não traz a regra, e isso combina com o comunicado de 29/10/2026. Se o ADN aplica de fato a E0855 nos endpoints 1.02 não dá para afirmar só pelos documentos; ver Dúvidas.

### 3.2 NFSE-LEIAUTE-NT009-PRODUCAO

**(a) Recomendação de migrar até 01/01/2027; desligamento do 1.01 sem data.**
- Base hoje: linha 22: "Os endpoints 1.01 (NT 004 e NT 007) continuam em produção em paralelo, sem data de desligamento publicada."
- Documento: NFSE-NOT-20261204-REL: "A data de descontinuação dos endpoints atuais será divulgada oportunamente em nova Nota Técnica" e "recomenda-se que municípios, empresas e demais usuários promovam a adequação de seus sistemas aos novos layouts e padrões até 01/01/2027".
- Mudança proposta: manter "sem data de desligamento"; acrescentar a **data recomendada de adequação, 01/01/2027** (recomendação, não prazo de corte) e que o desligamento virá "em nova Nota Técnica".

**(b) A produção 1.02 traz só os releases 1 a 3; o Simples Nacional (release 4) ainda não está em produção.**
- Base hoje: `concepts/outros-documentos-cte-nfse-bpe.md` linha 48: "Na NT 009: … Simples (opSimpNac 4 "optante pendente", regApIBSCBSSN, cAtvSN); gPgtoVinc; CNPJ alfanumérico", dentro do bloco "Leiaute vigente" (linha 47).
- Documento: NFSE-PAG-CRONOGRAMA-NT009: "Release 4 (em desenvolvimento) NT009 v1.01, item 2.4: Evoluções para o Simples Nacional. Reflexos nos Emissores, DANFSe, layout e regras." Conferência nas planilhas: o Anexo VI v1.04.02 cita regApIBSCBSSN 20 vezes, gTribSN 15, cAtvSN 6 e gPgtoVinc 21; o **Anexo I v1.02-20261210 de produção não cita nenhum deles** (0 ocorrências).
- Mudança proposta: dizer que o leiaute 1.02 **em produção** cobre os releases 1 a 3. Os campos do Simples (item 2.4 da NT 009) e o gPgtoVinc estão na NT 009 e no Anexo VI, mas não no Anexo I de produção; o release 4 não tem data.

**(c) Nova fonte de localização e data do cIndOp.**
- Base hoje: a fonte é NFSE-NOT-20261208-REL e NFSE-PAG-DOCATUAL (linhas 8-9). Não há regra sobre o Anexo VII.
- Documento: NFSE-PAG-CRONOGRAMA-NT009: "a nova tabela de códigos "cIndOp" (AnexoVII-IndOp_IBSCBS_v1.03.00) foi disponibilizada em Produção Restrita em 27/11/2026 com data de vigência iniciando em 01/11/2026". NFSE-NOT-20261009-ATC7: o Ato Técnico Conjunto RFB/SUFIS/CGIBS nº 7, de 28/09/2026 (publicado em 01/10/2026), aprovou "a versão 1.04.01 do anexo de Leiaute e Regras de Negócio e a versão 1.03.00 da tabela de Indicadores de Operação".
- Mudança proposta: acrescentar ao "Como esta base aplica" que a tabela cIndOp em vigor no leiaute 1.02 é o **Anexo VII v1.03.00**, com vigência desde 01/11/2026 e produção restrita desde 27/11/2026. Os endpoints 1.01 usam o Anexo C indOp v1.01 (página Documentação Atual). Ver também a regra nova 4.4.

### 3.3 NFSE-SIMPLES-EMISSOR-NACIONAL (editada em 2026-12-23, não revisada)

**(a) Regras de rejeição que dão base ao texto.**
- Base hoje: linha 22: "…o Ambiente Nacional rejeita nota municipal de optante com competência nova." Linha 9: localizador "texto da notícia; Ato Conjunto 12, art. 28, § 2º, III".
- Documento: NFSE-ANEXOI-V1.02-20261210, aba "RN DPS_NFS-e 1.02":
  - linha 249, **E0163** (ADN, nível 2): "Quando o emitente for ME/EPP (opSimpNac = 3) a NFS-e poderá ser compartilhada pelo município com o ADN somente se a data de competência for igual ou menor que 01/11/2026." — Obrig. | Rej.
  - linha 178, **E0039** (emissores nacionais): exceção à parametrização do município "2) o emitente da DPS for ME/EPP (opSimpNac = 3), quando a data de competência informada na DPS for igual ou posterior à 01/11/2026". A mensagem de erro diz: "…exceto quando o emitente for MEI ou ME/EPP apurando o ISSQN pelo Simples Nacional…".
  - As duas regras também estão no Anexo VI v1.04.02, aba "RN DPS_NFS-e", linhas 248 e 319. O Anexo I v1.01-20260209 tem a E0039 só com a exceção do MEI (linha 165) e não tem a E0163.
- Mudança proposta: acrescentar ao localizador "Anexo I v1.02-20261210, RN DPS_NFS-e 1.02, E0039 (linha 178) e E0163 (linha 249)". O texto da regra continua certo pela notícia. Fica registrado que a E0163, escrita como está, ainda aceita do sistema municipal a competência **igual a** 01/11/2026 (ver Dúvidas).

**(b) Confirmação pelo FAQ e independência do cronograma de IBS/CBS.**
- Documento: NFSE-PAG-FAQ, item 20.1: "A partir de 01/11/2026, ME/EPP optantes do Simples Nacional devem emitir NFS-e exclusivamente pelo Emissor Nacional (Web ou API) — sistemas próprios municipais ficam impedidos de autorizar essas emissões". Item 20.4: "o preenchimento dos grupos IBS/CBS para optantes do Simples só se torna obrigatório em 2027 — são cronogramas independentes".
- Mudança proposta: nenhuma no conteúdo. Pode-se citar o FAQ 20.1 como segunda fonte e anotar, em "Como esta base aplica", que a obrigação do Emissor Nacional não antecipa a do grupo IBS/CBS ([DFE-OBRIG-SIMPLES-NACIONAL]).

### 3.4 DFE-OBRIG-2027-03-01 (NFS-e Digi)

- Base hoje: linha 26: "A NFS-e Digi (NT 011) para plataformas terá vigência própria, ainda não definida." `index.md` linha 77 e `concepts/outros-documentos-cte-nfse-bpe.md` linha 53: "vigência a definir em ato conjunto".
- Documento: NFSE-NT011-V1.00, p. 3: "…do novo padrão que passará a vigorar a partir de data definida em Ato Conjunto do Comitê Gestor do IBS - CGIBS e da Receita Federal do Brasil – RFB". NFSE-NOT-20261219-NT011: "As regras definitivas de adesão à NFS-e Digi, credenciamento de contribuintes e utilização do novo modelo ainda estão em avaliação conjunta…" e "O layout disponibilizado possui caráter preliminar e será objeto de evoluções contínuas". NT 011, p. 7, em caráter preliminar: a adesão "será facultativa para os Prestadores de Serviços Digitais e para as Plataformas Digitais, ao menos relativamente aos serviços próprios"; depois da adesão, a NFS-e convencional das mesmas operações sai "sem novo destaque do IBS e da CBS, utilizando o Código de Situação Tributária - CST 820".
- Mudança proposta: **confirmada a vigência ainda não definida** (nenhum ato fixa data até 23/12/2026). Acrescentar como fontes a notícia de 19/12/2026 e o Anexo X v1.00 (leiaute ReOps preliminar). A obrigação de 01/03/2027 para plataformas e subitens 1.03/1.05/1.09 continua a do Ato 7. A NFS-e Digi seria via facultativa, conforme diretriz preliminar da NT 011.

### 3.5 DFE-OBRIG-SIMPLES-NACIONAL

- Base hoje: linha 22: "…começa em 1º de janeiro de 2027 na NFS-e das alíneas d a h do inciso III e em 1º de março de 2027 nas demais hipóteses…".
- Documento: NFSE-NOT-20261113-ATO7 confirma as duas datas ("1º de janeiro de 2027 — Para as hipóteses previstas nas alíneas "d" a "h"…"; "1º de março de 2027 — Para as demais hipóteses"). Já o NFSE-PAG-FAQ, item 15.1, diz outra coisa: "Em 01/01/2027: Optantes do Simples Nacional que optarem pelo destaque na janela de setembro/2026". O item 15.4 diz: "para ME, EPP e MEI, o preenchimento de IBS/CBS só é obrigatório a partir de 1º de janeiro de 2027".
- Mudança proposta: nenhuma na regra, que segue o Ato 7 e tem a notícia oficial de 13/11/2026 como segunda fonte. Registrar o FAQ 15.1/15.4 como **material desatualizado ou divergente**, na mesma linha do aviso que a DFE-OBRIG-SIMPLES-NACIONAL-ATO4 já dá para material antigo.

### 3.6 DFE-OBRIG-2026-10-01 e DFE-OBRIG-2027-01-01

- Base hoje: DFE-OBRIG-2026-10-01 linha 22 (alínea d em 01/10/2026); DFE-OBRIG-2027-01-01 linha 22 (alíneas e a h em 01/01/2027; "era 01/12/2026").
- Documento: NFSE-NOT-20261113-ATO7 confirma ("permanecem inalterados os prazos já vigentes, como o de 1º de outubro de 2026 para os serviços gerais…") e o adiamento de 01/12/2026 para 01/01/2027 e 01/03/2027. O FAQ 15.1 ainda lista "Em 01/12/2026" para as alíneas a a c e e a h.
- Mudança proposta: nenhuma; só acrescentar a notícia como fonte secundária oficial e anotar que o FAQ 15.1 está desatualizado nesse ponto.

### 3.7 Regras ATO12-*

Nenhum documento lido do portal da NFS-e mexe nas regras ATO12-*. O guia da NFS-e Via (manifestação do adquirente) não traz prazo e não se confunde com ATO12-MANIFESTACAO-DESTINATARIO, que é da NF-e. A NFS-e aparece só em ATO12-CANCELAMENTO-PRAZOS-2028, e nada lido muda o prazo de cancelamento.

### 3.8 Pontos fora das regras (index, concepts, patterns)

- `index.md` linha 76: tirar "NT 008 v1.03 e Anexo VII v1.03.00 da NFS-e" da lista de não lidos e acrescentar a NT 008 v1.03.01 ao CATALOGO.
- `patterns/localizar-nota-tecnica-vigente.md` linha 34: a NFS-e Digi segue "v1.00, sem vigência". Correto, com o Anexo X v1.00 a acrescentar.
- `concepts/outros-documentos-cte-nfse-bpe.md` linha 47: "Leiaute vigente: NT 009 v1.02 com Anexo VI v1.04.02". Ver 3.2(b): o Anexo I v1.02-20261210 é a planilha de **produção** e tem menos campos que o Anexo VI.

## 4. Regras novas propostas

**4.1 NFSE-DANFSE-GERADO-PELO-EMITENTE** — a API do ADN de geração do DANFSe está suspensa desde 03/08/2026; o DANFSe é gerado pelos softwares de emissão, ERPs e sistemas fiscais.
- Fonte: NFSE-NT008-V1.03.01, item 1, p. 6: "…a API de geração do DANFSe (https://adn.nfse.gov.br/danfse/docs/index.html) foi sobrestada (suspensa) na data de 03 de agosto de 2026." Vigência: de 2026-08-03. Status sugerido: confirmado.

**4.2 NFSE-DANFSE-ESPECIAL-NOVOS-FATOS-GERADORES** — operações dos novos fatos geradores de IBS/CBS que não tinham documento fiscal (códigos 99.02 a 99.05) usam o "DANFSe Especial", sem o bloco de ISSQN.
- Fonte: NFSE-NT008-V1.03.01, item 3, p. 26: "Para as operações que serão formalizadas por NFS-e e que são enquadradas como novos fatos geradores, no campo de incidência do IBS e da CBS, mas que não eram operações formalizadas por documento fiscal, será utilizado um modelo específico de DANFSe, denominado DANFSe Especial". O mesmo item diz: "não será necessária a apresentação do bloco de dados da Tributação Municipal (ISSQN)". Os códigos 99.02 a 99.05 vêm do cronograma (NFSE-PAG-CRONOGRAMA-NT009, release 3).
- Vigência: a NT não dá data de produção. O cronograma diz que o Emissor Web dos novos fatos geradores tinha "Implantação prevista para 11/12/2026". Não há confirmação de que foi feita. Status sugerido: premissa.

**4.3 NFSE-DANFSE-PISCOFINS-ATE-2026** — as linhas de PIS e COFINS de apuração própria e a descrição das contribuições retidas (tpRetPisCofins) só aparecem no DANFSe das NFS-e com competência até o fim de 2026.
- Fonte: NFSE-NT008-V1.03.01, item 2.4.5, Nota 7, p. 23 (repetida nas pp. 37, 41 e 43): "Esta linha será impressa para as NFS-e emitidas com data de competência até o final do ano-calendário de 2026." A nota está nas linhas "PIS - DÉBITO APURAÇÃO PRÓPRIA", "COFINS - DÉBITO APURAÇÃO PRÓPRIA" e "DESCRIÇÃO CONTRIB. SOCIAIS - RETIDAS". Vigência: até 2026-12-31 (competência). Status: confirmado. Faz par com NFE-PISCOFINS-DISPENSADO-2027 no lado da NF-e.

**4.4 NFSE-VTOTNF-2027** — o valor total da NFS-e (vTotNF) é igual a vLiq em 2026 e passa a ser vLiq + vCBS + vIBSTot a partir de 2027.
- Fonte: NFSE-ANEXOI-V1.02-20261210, aba "RN DPS_NFS-e 1.02", linha 109, E1555 (Obrig. | Rej.): "vTotNF = vLiq (em 2026) ⏎ vTotNF = vLiq + vCBS + vIBSTot (a partir de 2027)". O Anexo VI v1.04.02 (linha 140) traz a mesma fórmula, com variações para o Simples (regApIBSCBSSN), que ainda não estão em produção. O FAQ 15.5 diz o mesmo. Vigência: competência a partir de 2027-01-01. Status: confirmado para não optantes; premissa para o Simples (release 4).

**4.5 NFSE-CINDOP-ANEXOVII-V1.03** — o código cIndOp (local da operação do IBS/CBS) segue a tabela do Anexo VII v1.03.00, com vigência desde 01/11/2026. A coluna indNFSe marca os códigos aceitos na NFS-e. A E0859 proíbe informar cIndOp quando ind_gIBSCBS = 0.
- Fonte: NFSE-ANEXOVII-V1.03.00, aba "cIndOp Public" (41 códigos; colunas indNFe, indNFSe, indNFSe Via e NFSeLocIncidIBS); NFSE-PAG-CRONOGRAMA-NT009 (vigência 01/11/2026); NFSE-ANEXOI-V1.02-20261210, linha 610, E0859. Status: confirmado. Opcional: talvez caiba como tabela em `tabelas/` e não como regra.

**4.6 (opcional) NFSE-VIA-MANIFESTACAO-ADQUIRENTE** — na NFS-e Via, o adquirente identifica-se pelo evento de Manifestação com Aceite (203202) ou com Rejeição (203204). Segundo o guia, é "o único meio hábil para associar o CPF ou CNPJ do adquirente à operação", e a pessoa jurídica precisa dele para apropriar crédito de IBS/CBS.
- Fonte: NFSE-VIA-ANEXOVI-V01.02, item 2, pp. 6-8; norma técnica de origem: NT 010 (não lida aqui). Sem prazo no guia. Status: premissa, porque é guia operacional e não norma.

## 5. Dúvidas para o contador

1. **E0855 × comunicado de 29/10/2026 × FAQ 15.1.** A planilha de produção do leiaute 1.02 (Anexo I v1.02-20261210) diz que a falta de IBS/CBS rejeita a DPS com competência a partir de 01/10/2026. O comunicado e o FAQ dizem que não rejeita, e o FAQ fala "até 31/12/2026". O que vale para quem emite pelos endpoints 1.02? E a partir de 01/01/2027, a falta do grupo passa a rejeitar nos dois leiautes?
2. **"Desconformidade" e sanção.** O FAQ 15.1 diz que a nota sem o grupo, mesmo autorizada, sujeita o emitente "às sanções previstas no Ato Conjunto nº 4/2026". O contador confirma se o Ato 4 (redação do Ato 7) traz sanção e qual é? Esta leitura não achou isso no portal da NFS-e.
3. **E0163 e o dia 01/11/2026.** A regra aceita do município a NFS-e de ME/EPP com competência "igual ou menor que 01/11/2026". A notícia de 29/10 e a E0039 dizem que o Emissor Nacional vale para competência "igual ou posterior a 01/11/2026". Uma NFS-e com competência exatamente 01/11/2026 emitida pelo sistema municipal deve ser aceita?
4. **ME/EPP com ISSQN fora do Simples.** A mensagem da E0039 fala em "ME/EPP apurando o ISSQN pelo Simples Nacional", mas a descrição e a E0163 usam só opSimpNac = 3. A ME/EPP com regApTribSN = 2 ou 3 (ISSQN fora do Simples) também fica obrigada ao Emissor Nacional desde 01/11/2026?
5. **Simples Nacional e IBS/CBS na NFS-e em 01/01/2027.** O FAQ (15.1 e 15.4) diz que o Simples só é obrigado em 01/01/2027 e fala de opção "na janela de setembro/2026". O Ato 7, pela notícia de 13/11/2026 e pela base, diz 01/01/2027 para as alíneas d a h e 01/03/2027 para o resto, sem falar de opção. A base fica com o Ato 7. Concorda? O MEI informa o grupo IBS/CBS na NFS-e? O FAQ 15.4 põe "ME, EPP e MEI" juntos.
6. **NFS-e Digi.** A NT 011 diz, em caráter preliminar, que depois da adesão a NFS-e convencional das mesmas operações sai com CST 820, sem destaque. Até um ato conjunto fixar a vigência, a plataforma obrigada desde 01/03/2027 emite NFS-e convencional com o grupo IBS/CBS? A base não deve tirar conclusão disso antes do ato.

## 6. O que não consegui baixar ou ler, e por quê

- **Histórico de revisões do FAQ** (`@history` da API): o portal respondeu "You are not authorized to access this resource". Não dá para saber quando o trecho "até 31/12/2026" entrou no FAQ; só que a página foi modificada por último em 24/11/2026.
- **Anexo VIII v01.02.00** (correlação item × NBS × indOp × cClassTrib, 26/10/2026; SHA-256 12cc80bc92687856b47e961b98cdbaa3f8cae568c099b3ef71994e73482ac7d0) e **Anexo C indOp v1.01** (SHA-256 f59f066c5c3584ac26cc07d9b23f9fb6713e4bc9212b5e37fededf9244f29d15): baixados e convertidos, mas não comparados com a base, que não tem regra de correlação. Ficam para quem montar a tabela de cIndOp/cClassTrib.
- **Anexo II v1.02 (eventos), XSD v1.02, guias e manuais operacionais, e as peças de produção restrita**: não lidos, porque são técnicos ou operacionais e não tratam de vigência nem de obrigação.
- **Anexo X (NFS-e Digi)**: só lida a estrutura (90 linhas do leiaute ReOps 0.0.4). A planilha não traz data de vigência.
- **Leitura de cor**: não se aplica. Os PDFs da NFS-e (NT 008, NT 011) não marcam mudanças por cor; a mudança da v1.03.01 está no histórico de versões (p. 5).
- **Implantação do Emissor Web dos novos fatos geradores (prevista para 11/12/2026)**: nenhuma notícia ou página lida confirma que foi feita.
- **Ato Técnico Conjunto RFB/SUFIS/CGIBS nº 7 (28/09/2026)** e o "Ato Técnico Conjunto RFB/CGIBS nº 1/2026", citado no FAQ 15.1 como ratificação das NT 008 e 009: estão fora do portal da NFS-e e não foram lidos aqui. Nenhuma notícia do portal fala de ato técnico que aprove a NT 009 v1.02, o Anexo VI v1.04.02 ou a NT 008 v1.03.
