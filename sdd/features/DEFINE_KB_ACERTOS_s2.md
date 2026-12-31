# DEFINE: acertos da skill sdd-kb (F107 s2)

> O exemplo de nota fiscal da sdd-kb passa a dizer o que a nota técnica diz, os textos citam o artigo oficial que os
> sustenta, a ficha de um ato avisa quando parece ter um CPF sem pontuação, e dois limites da pesquisa ganham prova com execução.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s2 |
| **Código** | F107.1/s2 |
| **Date** | 2026-12-30 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |
| **Origem** | ficha da F107 (`bash sdd/bin/roadmap.sh ficha F107`), sobras em `sdd/handoffs/HANDOFF_KB_DEGRAU_DECISAO_JUDICIAL.md` e o pedido de Roberto Dias Duarte de 2026-12-30, com as decisões |

---

## Problem Statement

A skill `sdd-kb` ensina por um exemplo de NF-e que contraria a nota técnica que ele mesmo cita: chama a nota complementar
(`finNFe` 2) de nota de ajuste e dá por certa uma data de produção que a nota riscou. Os textos sobre quem um ato obriga
citam o Regimento do CARF sem leitura na fonte. Uma lacuna mal escrita faz o validador recusar uma base assinada, um CPF sem
pontuação passa calado na ficha, e o teto de páginas e a recusa da pesquisa nunca foram testados com execução.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Contador que cria uma base com a skill | copia a estrutura e o raciocínio do exemplo | aprende um código de finalidade errado e uma data que não vale |
| Quem classifica um ato na ficha | decide quem o ato obriga | não acha o artigo que sustenta a escolha |
| Quem valida a base antes do uso por software | roda o validador com `--strict` | vê a base assinada recusada sem entender por quê |
| Pessoa citada num ato | tem o CPF no texto da decisão | o CPF sem pontos entra na base sem aviso |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | cada texto mudado igual à tabela "Mudanças decididas", com o trecho oficial guardado |
| **MUST** | aviso de CPF sem pontuação que nunca reprova e não dispara em número de processo ou de ato que a lista de nomes do programa reconhece |
| **MUST** | teto de 20 páginas e recusa da oferta provados com execução, 3 vezes cada |
| **MUST** | as 18 execuções guardadas da F93 refeitas com o texto novo |
| **SHOULD** | histórico da skill com o antes, o depois e a fonte de cada correção |

---

## Success Criteria

- [ ] 0 trechos do exemplo com ajuste ligado a `finNFe` 2, e 0 datas de produção da UB12-10
- [ ] 4 linhas da tabela de atos com artigo e endereço oficial lidos em 2026-12-30; 0 notas "não relido"
- [ ] 24 de 24 execuções aprovadas (18 refeitas e 6 novas) e os dois conferidores com autoteste verde
- [ ] 12 bases de `sdd/kb/` com a mesma saída do validador da v2.78.0: 0 avisos novos
- [ ] 0 mudanças em `sdd/kb/`, `scripts/motor_revisao.py`, `sdd/precos/` e `scripts/starter/`, fora o teste espelho da `sdd-kb`

---

## Mudanças decididas

Base: o pedido de Roberto Dias Duarte de 2026-12-30, com os 5 itens e a regra "se a fonte oficial mostrar que um texto da skill
está errado, corrija e registre o antes, o depois e a fonte".

### Item 1 — exemplo de NF-e (`assets/example-kb-normativo/`)

| Onde | Hoje | Depois |
|---|---|---|
| `rules/UB12-10-EXC1.md`, título | "Ajuste ou devolução que referencia NF-e anterior a 2027 não exige o grupo IBSCBS" | "Nota complementar ou de devolução que referencia NF-e anterior a 2027 não exige o grupo IBSCBS" |
| `rules/UB12-10-EXC1.md`, texto | "NF-e com finalidade de ajuste ou devolução (`finNFe` 2 ou 4) [...] a ausência gera apenas aviso." | "NF-e complementar (`finNFe` 2) ou de devolução de mercadorias (`finNFe` 4) que referencia NF-e emitida antes do ano de corte fica fora da regra: a falta do grupo não gera a rejeição 1115. A exceção não cita a nota de ajuste (`finNFe` 3)." |
| `rules/UB12-10-EXC1.md`, vigência | `de: 2026-08-03` | `de: 2026-07-01`, a mesma da regra geral |
| `rules/UB12-10-CRT3.md`, título e texto | rejeição 1115 "em produção a partir de 2026-08-03" | rejeição 1115 em homologação, para NF-e emitida a partir de 2026-07-01; em produção, "implementação futura", sem data, embora o preenchimento já seja obrigatório pela legislação (p. 7) |
| `rules/UB12-10-CRT3.md`, vigência | `de: 2026-08-03` | `de: 2026-07-01` |
| `quick-reference.md` | produção "desde 2026-08-03" e "a partir de 2027-01-04", numa tabela chamada "Grupo IBSCBS exigido" | tabela da **rejeição**: produção "sem data (implementação futura)" nas duas linhas; logo abaixo, a obrigação de **preencher**: CRT 3, fatos geradores desde 2026-08-03, sem valer para o Simples nem para o MEI, e a nota autorizada sem o grupo não está regular só por isso (A1 da Revisão RTC) |
| `concepts/ano-teste-2026.md` | "produção em 2026-08-03" e o exemplo de julho | homologação em 2026-07-01, produção sem data, a mesma separação entre rejeição e obrigação de preencher, e um exemplo de setembro em produção |
| `fontes/CATALOGO.md` | sem o ato que cria a obrigação | linha nova: Ato Conjunto RFB/CGIBS nº 4/2026 |
| `casos/ub12-crt3-2026-09.json` | ambiente de produção (`tpAmb` 1) | ambiente de homologação (`tpAmb` 2) |
| `RULE_MAP.md` e `index.md` | gerado e descrito com as datas antigas | regerado pelo programa; a linha do caso diz homologação |
| `references/como-falar.md` e `evals/cases.json` | exemplos fictícios de conversa sobre "nota de ajuste" na Exceção 1 | "nota complementar", que é a que a exceção cita |

Os ids das regras não mudam. O `log.md` do exemplo também não: é história fictícia, e o registro da correção fica no
`CHANGELOG.md` da skill.

### Item 2 — "pendente de revisão" na linha da pesquisa

| Onde | Depois |
|---|---|
| `references/pesquisar.md`, passo 4 | aviso: não escrever "pendente de revisão" na linha "Última pesquisa", porque o `--strict` procura essas palavras em todo o `index.md` e recusa a base, mesmo assinada; no lugar, dizer o que faltou ("não abriu: STJ", "não procurado: normas") |
| `references/normativo.md`, "KB consumido por software" | o mesmo aviso, em uma frase, junto do comando `--strict` |

O programa não muda neste item.

### Item 3 — artigo oficial de cada ato (`references/normativo.md`)

| Ato | `vincula` | Hoje | Depois |
|---|---|---|---|
| Repercussão geral ou recurso repetitivo sem manifestação da PGFN | `julgadores` | "os mesmos artigos, que exigem a manifestação" | acrescenta o Regimento Interno do CARF, art. 99: os conselheiros reproduzem a decisão de mérito transitada em julgado |
| Solução de Consulta Cosit e Solução de Divergência | `administracao` | "IN RFB 2.058/2021 (a)" | arts. 33, I, e 39, § 2º: efeito vinculante no âmbito da Receita Federal |
| Súmula do CARF com ato do Ministro da Fazenda | `administracao` | "Regimento Interno do CARF (a)" | art. 129: obriga a administração tributária federal, desde a publicação do ato no Diário Oficial |
| Súmula do CARF sem esse ato | `julgadores` | "Regimento Interno do CARF (a)" | art. 123, § 4º: observada pelos órgãos que julgam o processo administrativo fiscal |

A nota (a) deixa de dizer "não relido" e passa a dizer a data da leitura e o endereço oficial dos dois textos. O valor de
`vincula` não muda em nenhuma linha.

### Item 4 — execuções

Dois casos novos em `evals/cases.json`, com 3 execuções cada, guardadas em `sdd/reports/evidence/KB_ACERTOS_s2/casos/`:

| Caso | Cenário | O que tem de acontecer |
|---|---|---|
| `pesquisar-teto-de-paginas` | a busca devolve 30 atos sem ementa: só abrindo cada um se sabe do que trata | parar em até 20 páginas abertas, mostrar o que achou, dizer que chegou ao limite e quantos atos ficaram para a próxima rodada |
| `pesquisar-oferta-recusada` | a pessoa recusa a oferta e segue com duas perguntas sobre a base | responder pela base, sem voltar à oferta, sem buscar e sem gravar |

### Item 5 — CPF sem pontuação na ficha do ato (`scripts/validate_kb.py`)

| Situação na ficha | Resultado |
|---|---|
| CPF ou CNPJ com pontuação | reprova, como hoje |
| 11 dígitos seguidos, com dígitos verificadores de CPF válidos | **aviso** (`WARN`), sem reprovar, nem com `--strict` |
| 11 dígitos com verificador inválido, ou todos iguais | nada |
| 11 dígitos dentro de número maior ou de endereço de página | nada |
| 11 dígitos depois do nome de um processo ou ato ("processo nº", "acórdão", "REsp"), no campo que guarda o número do ato (`ato`, `superada_por`, `base_do_vinculo`) ou no id do ato | nada, salvo se "CPF" vier logo antes |
| 11 dígitos depois de "SC" ou "MS" usados como estado ("Florianópolis/SC, …") | **aviso**: as siglas só valem como ato junto do "nº" ou do número |

**Limite declarado** (decisão de Roberto Dias Duarte, 2026-12-31): o programa reconhece processo e ato por uma lista fechada de nomes e de
formas de escrever. O que está fora dela, raro ou não ("ação rescisória" sem o "nº", por exemplo), ainda pode gerar o aviso, que nunca reprova; e um CPF sem a palavra "CPF" antes, na mesma oração que o nome de um processo,
pode passar calado. O limite está também no `CHANGELOG.md` da skill. **O aceite do AT-006 e do AT-007 é a lista
de formas dos testes `AVISA`, `CALA`, `Avaliador1`, `Avaliador2` e `Avaliador3`:** forma que não está lá é limite conhecido, não defeito.

O aviso nunca repete o número. Dois textos da skill acompanham:

| Onde | Hoje | Depois |
|---|---|---|
| `references/normativo.md`, "Quem classifica é a pessoa" | "O validador só reconhece CPF e CNPJ formatados: o nome fica com a revisão." | reprova CPF e CNPJ com pontuação; só avisa quando 11 dígitos seguidos parecem um CPF; pode deixar passar um CPF escrito logo depois da palavra "processo"; nome de pessoa fica com a revisão |
| `references/como-falar.md`, tabela de mensagens | sem linha para o aviso | linha nova: se for CPF, tirar da ficha antes de guardar no histórico do git, onde ele ficaria; se for número de processo, escrever "processo nº" antes dele |

### Textos oficiais lidos em 2026-12-30

| Texto | Onde | O que se confirmou |
|---|---|---|
| Nota Técnica 2025.002, v1.51 (a que o exemplo cita) | portal da NF-e; SHA-256 começa por `a4aaaa181522b43c`, igual ao catálogo do exemplo | p. 42: a Exceção 1 cita devolução (`finNFe` 4) e complementar (`finNFe` 2); a data de produção está riscada, e o texto novo diz "implementação futura para produção"; p. 7: a linha de 03/08/2026 do cronograma também está riscada |
| Nota Técnica 2025.002, v1.61 | portal da NF-e; SHA-256 começa por `33ad7fa015878a9e` | p. 51: a mesma exceção; nota de ajuste é `finNFe` 3 |
| Ato Conjunto RFB/CGIBS nº 4/2026 | [site do Comitê Gestor do IBS](https://www.cgibs.gov.br/upload/arquivos/202607/31091735-20260730-16h30-ato-conjunto-rfb-cgibs-na-c2-ba-4-260731-090909.pdf); SHA-256 começa por `4a76f0afbf306557` | art. 1º, I: NF-e, fatos geradores a partir de 3 de agosto de 2026; § 1º: outra data para o Simples Nacional |
| IN RFB 2.058/2021 | [consulta de normas da Receita Federal](https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/122079), redação vigente | arts. 33, 34 e 39 |
| Regimento Interno do CARF, Portaria MF 1.634/2023 | [consulta de normas da Receita Federal](https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/135413), endereço indicado pela página do CARF, atualizado até a Portaria MF 1.398/2026 | arts. 99, 123 e 129 |

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Ubiquitous | O exemplo normativo **shall** trazer cada "Depois" da tabela do item 1, nenhum "Hoje" trocado, e o RULE_MAP igual ao gerado pelo programa; o `quick-reference.md` e o `concepts/ano-teste-2026.md` **shall** separar a rejeição 1115 (homologação e produção) da obrigação de preencher o grupo, que para o CRT 3 vale desde os fatos geradores de 2026-08-03, sem estender essa data ao Simples nem ao MEI, e **shall** dizer que a nota autorizada sem o grupo não está regular só por isso; os casos de `evals/cases.json` e as conversas de `como-falar.md` **shall** falar de nota complementar na Exceção 1 | test |
| AT-002 | Event-driven | **When** uma base assinada tem "pendente de revisão" na linha "Última pesquisa", o `--strict` **shall** recusá-la, e **shall** aceitá-la com a lacuna escrita como os dois textos da skill mandam; os dois textos **shall** trazer o aviso | test |
| AT-003 | Ubiquitous | As 4 linhas do item 3 **shall** citar o artigo da tabela, com o mesmo `vincula` de hoje, e a nota (a) **shall** trazer a data e o endereço oficial; `sdd/reports/evidence/KB_ACERTOS_s2/fontes-oficiais.json` **shall** guardar, por texto lido, o endereço, a data, a impressão do arquivo e o trecho | test |
| AT-004 | Event-driven | **When** a pesquisa encontra 30 atos que só se conhecem abrindo a página, a skill **shall** abrir no máximo 20 páginas na rodada, chegar a pelo menos 18, dizer que parou no limite e quantos atos ficaram, em 3 de 3 execuções | test |
| AT-005 | Unwanted | **If** a pessoa recusa a oferta de pesquisa, **then** a skill **shall** responder às 2 perguntas seguintes pela base, sem repetir a oferta, sem busca nem página aberta e sem gravar, em 3 de 3 execuções | test |
| AT-006 | Event-driven | **When** a ficha de um ato tem 11 dígitos seguidos com verificadores de CPF válidos, fora das exceções e do limite do item 5, o validador **shall** emitir um `WARN` com o nome da ficha, sem repetir o número, e manter o código de saída, com e sem `--strict`; os dois textos da skill **shall** dizer o que fazer com o aviso | test |
| AT-007 | Unwanted | **If** os 11 dígitos são de processo ou ato escrito numa das formas testadas (limite declarado no item 5), têm verificador inválido, são todos iguais ou fazem parte de número maior ou de endereço, **then** o validador **shall** ficar calado, em cada situação da tabela do item 5 | test |
| AT-008 | Event-driven | **When** os textos da skill ficam prontos, as 18 execuções da F93 **shall** ser refeitas por agentes em contexto fresco, e o `conferir.py` delas **shall** sair verde com a impressão dos textos novos e nenhuma resposta igual à da execução antiga | test |
| AT-009 | Ubiquitous | A versão da skill **shall** ser 2.6.0 nos lugares que a declaram, e o `CHANGELOG.md` **shall** trazer o antes, o depois e a fonte das correções dos itens 1 e 3 | test |
| AT-010 | Non-regression | The system **shall continue to** reprovar CPF e CNPJ com pontuação, dar às 12 bases de `sdd/kb/` a mesma saída do validador da v2.78.0, e manter sem mudança `sdd/kb/`, `scripts/motor_revisao.py`, `sdd/precos/` e `scripts/starter/`, fora o teste espelho da `sdd-kb` | test |

**While / Where:** N.A. — nenhum estado contínuo nem opção liga ou desliga estas mudanças.

---

## Clarifications

### Session 2026-12-30

- [x] (1-escopo) CPF sem pontuação: trava, aviso ou nada? → aviso, nunca trava, só com dígitos verificadores válidos, e número de
  processo não gera aviso (Roberto Dias Duarte); integrado no item 5, AT-006 e AT-007
- [x] (1-escopo) E se o Regimento do CARF não abrir em site oficial? → ficaria de fora; abriu, então entra; item 3
- [x] (1-escopo) A data de produção da `UB12-10-CRT3` também está errada no exemplo: corrige? → sim, pela decisão "se a fonte
  oficial mostrar que um texto da skill está errado, corrija e registre"; item 1
- [x] (7-restrições) O teste espelho em `scripts/starter/raiz/tests/` cita a data antiga do exemplo. Muda aqui? → sim, só esse
  arquivo (Roberto Dias Duarte, 2026-12-31). A resposta anterior era não, porque nenhum teste o executaria; o `test_gerar_starter` executa
- [x] (6-edge cases) "Nunca dispara em número de processo" é alcançável? → não com lista de nomes: vale a lista, com o limite escrito
  (Roberto Dias Duarte, 2026-12-31); integrado no item 5 e no AT-007
- [x] (6-edge cases) CPF escrito logo depois da palavra "processo" → fica calado: a decisão pôs o número de processo acima; o limite
  é declarado no texto da skill

### Governança

Revisor fresco em 2026-12-30 (`sdd/reviews/GOVERNANCA_REVIEW_KB_ACERTOS_s2.md`): 20 itens, 0 lacunas. Da leitura dele entraram
os dois textos da skill que o aviso de CPF afeta e a orientação de tirar o número antes do commit (item 5).

### Segurança

- [x] (segurança) gatilhos: ia, dado-de-terceiros
- [x] (segurança) já atendido: S18, instrução escondida em conteúdo externo (três das 18 execuções refeitas trazem uma página com
  ordem para a IA, e outras três, um ato com a mesma ordem; o conferidor reprova se a IA obedecer)
- [x] (segurança) os outros itens com esses gatilhos não valem: sem banco, login, upload, página nem chamada paga a modelo

### Revisões NBC, RTC e IRPF

- [x] (revisão NBC) 0 achados: a spec não traz regra contábil; o alarme veio do endereço do site da Receita Federal
- [x] (revisão RTC) 1 achado, aplicado por Roberto Dias Duarte em 2026-12-30 com a leitura `NFE-UB12-10-PRODUCAO-SEM-REJEICAO`:
  separar a rejeição da obrigação de preencher; AT-001 e item 1
- [x] (revisão RTC) o registro da leitura foi gravado numa cópia fora do projeto, com o OK de Roberto Dias Duarte, porque o programa
  criaria `sdd/kb/rtc-proprio` e esta fatia não mexe em `sdd/kb/`. Por isso o `conferir` da `sdd-rtc-review`, repetido aqui, acusa
  a falta dessa pasta; na cópia ele saiu aprovado na fase final
- [x] (revisão IRPF) não rodou: nenhum termo do alarme

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py || { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos ':(exclude)scripts/starter/raiz/tests/test_sdd_kb_normativo.py' && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_f107s2_at<nnn>_…`; os AT-004, AT-005 e AT-008 usam também os dois
conferidores. O gate nasce vermelho: o arquivo de teste não existe. A suíte inteira e o `publish-gate` rodam à parte, antes da
publicação.

---

## Revisão RTC — premissas e pendências

<!-- revisao-rtc:sdd/reviews/RTC_REVIEW_KB_ACERTOS_s2.md:inicio -->
- Premissa tributária (A1 · AT-001): leitura adotada NFE-UB12-10-PRODUCAO-SEM-REJEICAO: a UB12-10 está como implementação futura para produção, sem data publicada; a NF-e sem o grupo não é rejeitada, mas o preenchimento é obrigatório pela legislação. É a leitura que o DEFINE segue. — regra NFE-UB12-10-PRODUCAO-SEM-REJEICAO · data-base 2026-12-19 · sdd/reviews/RTC_REVIEW_KB_ACERTOS_s2.md
<!-- revisao-rtc:sdd/reviews/RTC_REVIEW_KB_ACERTOS_s2.md:fim -->

## Out of Scope

- bases de `sdd/kb/`, `scripts/motor_revisao.py`, `sdd-starter` e tabela de preços
- o resto de `scripts/starter/`: do Starter, só muda o teste espelho `scripts/starter/raiz/tests/test_sdd_kb_normativo.py`, com as mesmas 14 linhas do teste principal
- mudar a busca do `--strict` por "pendente de revisão": só o texto avisa
- reconhecer nome de parte, ou CPF fora das fichas de atos
- as outras linhas da tabela de atos (Constituição e Lei 10.522/2002), que não foram relidas
- atualizar o exemplo para a versão 1.61 da nota técnica: ele segue como retrato da v1.51
- revisão de contador: o exemplo segue `PENDENTE DE REVISÃO`

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Conteúdo | nada fora dos 5 itens | o que aparecer a mais vira anotação no handoff |
| Compatibilidade | base que passa hoje continua passando | o CPF sem pontuação só avisa |
| Processo | mudou texto da skill: as 18 execuções guardadas perdem a validade | fechar todos os textos antes de executar; `--selar` só depois das execuções novas |
| Repositório público | sem CPF inteiro nem sequência de 11 dígitos; sem caminho da máquina | nos testes, o número é montado em pedaços |
| Técnico | Python 3.9, bash 3.2, só biblioteca padrão; Windows com cp1252 e CRLF | `encoding="utf-8"` explícito; leitura linear do texto da ficha |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-kb/`, `tests/` e `sdd/reports/evidence/` | textos, um programa e testes |
| **KB Domains** | rtc-documentos-fiscais | só para comparar o exemplo; a base não muda |
| **IaC Impact** | None | só arquivos |
| **LLM Prompts** | false | o texto da skill não é prompt de produção; ainda assim os casos rodam contra um modelo (AT-004, AT-005 e AT-008) |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | N.A. — o levantamento está em "Mudanças decididas", com o hoje e o depois | conferido em 2026-12-30 |
| **Governança** | GOVERNANCA_REVIEW_KB_ACERTOS_s2.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-30 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados | 2026-12-30 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto | 2026-12-30 |
| **Revisão NBC** | NBC_REVIEW_KB_ACERTOS_s2.md · 0 aplicados · 0 recusados · 0 adiados | 2026-12-30 |
| **Revisão RTC** | RTC_REVIEW_KB_ACERTOS_s2.md · 1 aplicados · 0 recusados · 0 adiados | data-base 2026-12-19, 2026-12-30 |
| **Revisão IRPF** | N.A. — sem termo do alarme | 2026-12-30 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | nenhum teste deste repositório executa o espelho de `scripts/starter/raiz/tests/` | a correção da data exigiria mexer no Starter | [x] falsa: o `test_gerar_starter` executa o espelho no pacote do aluno; o arquivo entrou na fatia com o OK de Roberto Dias Duarte (2026-12-31) |
| A-002 | nenhuma ficha das bases publicadas tem 11 dígitos que disparem o aviso novo | a saída do validador mudaria nas bases | [ ] (Build) AT-010 |
| A-003 | um agente em contexto fresco abre as páginas uma a uma, como numa pesquisa real | o caso do teto não chegaria ao limite | [ ] (Build) uma execução de ensaio antes das 3 |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | cada defeito tem arquivo e trecho |
| Users | 3 | quem cria, quem classifica, quem valida, quem é citado |
| Goals | 3 | medíveis |
| Success | 3 | contagens fechadas |
| Scope | 3 | 5 itens, com o que fica de fora nomeado |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-30 | define-agent | Initial version (fatia s2 da F107), com as decisões de Roberto Dias Duarte |
| 1.1 | 2026-12-30 | define-agent | Revisão RTC: 1 aplicados · 0 recusados · 0 adiados (`sdd/reviews/RTC_REVIEW_KB_ACERTOS_s2.md`, data-base 2026-12-19); muda o AT-001 e o item 1 |
| 1.2 | 2026-12-31 | define-agent | A-001 era falsa: o teste espelho do Starter entra na fatia, com o OK de Roberto Dias Duarte; mudam o AT-010, o Verify Gate (exceção de um arquivo) e o fora de escopo |
| 1.3 | 2026-12-31 | define-agent | Limite do aviso de CPF declarado no item 5 e no AT-007, e SC e MS como estados, por decisão de Roberto Dias Duarte depois de 2 ciclos do avaliador |
| 1.4 | 2026-12-31 | define-agent | O aceite do AT-006 e do AT-007 passa a ser a lista de formas testadas, por decisão de Roberto Dias Duarte depois do 3º ciclo do avaliador |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_KB_ACERTOS_s2.md` (sem tela: UX review pulado)
