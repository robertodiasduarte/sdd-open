# INVESTIGAÇÃO: SDD_RTC_s4

Conferido em: 2026-12-22 · Commit: 7bc760d0 · Vale até: o início do Build (código: até um arquivo citado mudar; dados: 7 dias)
Pergunta de partida: o que a sdd-kb, o motor das revisões e a sdd-rtc-review precisam mudar para as bases RTC serem atualizadas periodicamente, reaproveitando o novidades e o decidir da F79 s2, sem tocar na rtc-proprio do aluno.

## O que descobrimos

- O motor já tem `novidades` e `decidir` (I-01, I-02), mas a RTC não os liga: o `tema.json` dela não lista os verbos nem o registro das decisões (I-03, I-04). Ligar só a chave quebra: o `decidir` grava no caminho do registro, que a RTC não tem (I-05).
- O `novidades` só compara `rules/` (I-06). O `alcance.json` (família → regime e documento) e as `tabelas/` mudam com as notas técnicas e nunca chegariam ao aluno; regra nova de família nova entra no funil marcada "sem alcance" (I-07, I-08).
- A `rtc-proprio` não é tocada por nada do `decidir` (I-09), mas também não é avisada: a interpretação adotada vence sozinha quando a regra muda (I-10), e a ficha do `novidades` não diz isso antes do "trazer" (I-11).
- Do lado do mantenedor, a NBC tem um robô mensal que confere as fontes no CFC e abre aviso (I-14); a RTC não tem nada parecido, e as fontes dela estão em 7 sites, com páginas HTML que mudam sem mudar a regra (I-16, I-22).
- O `log.md` da `rtc-documentos-fiscais` registra como `revisar` uma edição de conteúdo (I-18): para o validador, isso conta como revisão do profissional e o índice diz "nenhum arquivo alterado" (I-19, I-20).

<!-- Cada afirmação é uma linha de tabela: | I-nn | classe | afirmação | evidência | -->

## 1. Como funciona hoje

A NBC atualiza a base do aluno em dois tempos: o autor regera a semente no Open depois de um Ingerir da `/sdd-kb`, e
o aluno, numa revisão, vê uma ficha por regra nova ou mudada e decide trazer, recusar ou adiar. A RTC tem a semente e
o histórico de versões, mas para no `instalar`: com a base já instalada, só diz que a atualização chega numa versão futura.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | `calcular_novidades` compara cada regra da semente com a base instalada (nova, mudada ou igual) e marca "editada pelo aluno" quando o texto dele não está no histórico de versões publicadas. | scripts/motor_revisao.py:2136 |
| I-02 | codigo | O `decidir … trazer` grava a regra, acrescenta a fonte que falta no catálogo, regera o RULE_MAP pela sdd-kb, acrescenta `ingerir` no `log.md` e anota "Alterado desde a última revisão" no `index.md` da base. | scripts/motor_revisao.py:2563 |
| I-03 | codigo | Os verbos da RTC são instalar, funil, alarme, conferir, fronteira, gabarito, semente, registrar e aplicar; faltam novidades e decidir. | .agents/skills/sdd-rtc-review/scripts/tema.json:259 |
| I-04 | codigo | Com a base já instalada e sem o verbo novidades, o `instalar` só imprime o texto `sem_novidades` ("a atualização das bases RTC instaladas chega numa versão futura da skill"). | scripts/motor_revisao.py:560 |
| I-05 | codigo | O `decidir` monta o caminho do registro com `T.registro`, que vem de `nomes.registro` do tema; a NBC tem `sdd/NBC_SEMENTE.md`, a RTC não tem a chave. | scripts/motor_revisao.py:2635 |
| I-12 | codigo | A semente guarda, por regra, o sha256 de cada versão publicada (`historico`), unindo o da semente anterior a cada `semente`. | scripts/motor_revisao.py:1963 |
| I-13 | documentado | A atualização da base mãe NBC é um Ingerir da `/sdd-kb` com plano e OK, seguido de `vigencias`, semente regerada e versão nova da skill. | .agents/skills/sdd-nbc-review/references/procedimento.md §Atualização da base mãe |

## 2. Quantos casos reais

Sem banco: os números vêm dos arquivos do repositório (semente, catálogos, validador da sdd-kb), lidos só.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-21 | dados | A semente da RTC tem 146 arquivos e 96 regras com histórico; nenhuma regra tem mais de uma versão publicada e nenhuma declara `substitui` (o par e a cadeia da NBC nunca foram exercidos na RTC). 11 regras têm `conflito_com` preenchido. | Q-01 · 2026-12-22 · rodada por Claude |
| I-22 | dados | Os 2 catálogos citam 7 sites: cgibs.gov.br (17 citações), planalto.gov.br (15), nfe.fazenda.gov.br (13), gov.br/nfse (12), dfe-portal.svrs.rs.gov.br (4), in.gov.br (1) e docs.receitafederal.gov.br (1). | Q-02 · 2026-12-22 · rodada por Claude |
| I-23 | dados | As 2 bases passam no validador da sdd-kb com 1 aviso cada (`PENDENTE DE REVISÃO`); `rtc-legislacao` 53 regras e 36 fontes, `rtc-documentos-fiscais` 43 regras, 31 fontes e 3 tabelas. | Q-03 · 2026-12-22 · rodada por Claude |

## 3. Todas as variantes

O que uma atualização pode trazer, por tipo de arquivo da base.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-06 | codigo | Só arquivos `<base>/rules/<id>.md` entram no `novidades` e no histórico; conceitos, receitas, `index.md`, `alcance.json` e `tabelas/` ficam de fora. | scripts/motor_revisao.py:134 |
| I-07 | codigo | O funil lê as famílias do `alcance.json` instalado na base do aluno, não o da semente. | scripts/motor_revisao.py:280 |
| I-08 | codigo | Regra sem família no `alcance.json` entra no funil, marcada "sem alcance": uma família nova da semente nunca some, mas também não filtra até o `alcance.json` do aluno ganhar a linha. | scripts/motor_revisao.py:387 |
| I-24 | documentado | O aluno pode marcar as famílias dele no `alcance.json` (decisão 11 do Brainstorm): trocar o arquivo inteiro apagaria essas marcas. | sdd/features/BRAINSTORM_SDD_RTC.md §Key Decisions Made |
| I-25 | inferido | Variantes de uma regra na atualização: nova; mudada sem edição do aluno; mudada com edição do aluno; nova que substitui outra (par ou cadeia); regra com interpretação adotada; regra que uma regra da `rtc-proprio` declara em conflito. As 4 primeiras o motor já trata; as 2 últimas não têm aviso. | de I-01, I-10, I-11 |

## 4. Todos os caminhos

Quem lê ou grava as bases RTC e o registro de decisões.

Varredura: rtc-legislacao, rtc-documentos-fiscais, rtc-kb.json, rtc-proprio, interpretacoes.md, alcance.json, historico, registro, NBC_SEMENTE, novidades, decidir, nbc_cfc, nbc-cfc

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-09 | codigo | O `decidir` só grava em bases do tema; a base própria (`rtc-proprio`) nunca é uma delas. | scripts/motor_revisao.py:137 |
| I-10 | codigo | Uma interpretação adotada fica "vencida" quando o sha da regra na base do aluno deixa de ser o da versão gravada nela: depois de um "trazer", a pergunta reabre sozinha na revisão seguinte. | scripts/motor_revisao.py:638 |
| I-11 | codigo | A ficha do `novidades` mostra norma, vigência, antes e depois, par e "editada por você", e nada sobre interpretação adotada ou regra própria em conflito. | scripts/motor_revisao.py:2211 |
| I-14 | codigo | O robô `nbc-cfc` roda todo dia 1 e confere só as bases `sdd/kb/nbc-*`, com a lista de sites do CFC. | scripts/nbc_cfc.py:331 |
| I-15 | codigo | A semente é gerada lendo a pasta inteira de cada base (inclusive `alcance.json`, `tabelas/` e `log.md`): toda edição da base mãe pede `semente` de novo, senão o teste de divergência reprova. | scripts/motor_revisao.py:1991 |
| I-16 | inferido | Uma página HTML (planalto, notícias do gov.br) muda de bytes sem mudar a norma; comparar o SHA-256 delas daria aviso falso todo mês. Os PDFs do CGIBS e as planilhas do Portal NF-e são arquivos estáveis. | de I-22 |
| I-17 | codigo | Na SKILL da RTC, atualizar a base mãe "é a /sdd-kb, no repositório do SDD Open", sem procedimento escrito, ao contrário da NBC. | .agents/skills/sdd-rtc-review/SKILL.md:120 |

## 5. O que já existe parecido

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-26 | codigo | O `scripts/nbc_cfc.py` (conferência do SHA-256 das fontes e das listas de normas) é amarrado ao CFC: glob `nbc-*`, hosts do CFC e gramática de sigla das NBC. Serve de molde, não de reuso direto. | scripts/nbc_cfc.py:44 |
| I-27 | codigo | O molde do registro das decisões da NBC (`assets/NBC_SEMENTE_TEMPLATE.md`) é lido pelo motor por `nomes.registro_template`; a RTC precisa do seu. | scripts/motor_revisao.py:87 |

## 6. Dados faltantes ou sujos

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-18 | codigo | O `log.md` da `rtc-documentos-fiscais` tem a entrada de 2026-12-20 com o verbo `revisar` para a edição de "O que a regra diz" de NFSE-SIMPLES-EMISSOR-NACIONAL. | sdd/kb/rtc-documentos-fiscais/log.md:21 |
| I-19 | documentado | O protocolo da sdd-kb manda registrar edição de conteúdo como Ingerir, com o arquivo em "Alterado desde a última revisão"; `revisar` é a conferência do profissional, que esvazia essa lista. | .agents/skills/sdd-kb/references/manutencao.md §Ingerir |
| I-20 | codigo | O validador conta o prazo da revisão (90 dias no normativo) a partir do último `revisar` ou `lint` do log. | .agents/skills/sdd-kb/scripts/validate_kb.py:430 |
| I-28 | codigo | O `index.md` da `rtc-documentos-fiscais` diz "Nenhum arquivo alterado desde a última revisão", embora a regra do Emissor Nacional tenha mudado depois da data-base. | sdd/kb/rtc-documentos-fiscais/index.md:68 |
| I-29 | codigo | O `index.md` da `rtc-documentos-fiscais` lista documentos não lidos nesta data-base (NT 2026.008 e 2026.009 da NF-e, NTs do CT-e e do BP-e, NT 008 da NFS-e e outros): é a fila da primeira atualização real. | sdd/kb/rtc-documentos-fiscais/index.md:76 |

## 7. Decisões, perguntas abertas e fora do escopo

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-30 | documentado | A tag v2.68.0 foi apagada sem Release, a pedido do Roberto, e o número fica pulado; a s3 saiu na Release v2.67.0 e o ledger `s3_v2.68.0.yaml` não se edita. | sdd/handoffs/HANDOFF_SDD_RTC.md §Feito |

- D-1: a entrada `revisar` do Emissor Nacional (2026-12-20) vira `ingerir`, por uma entrada nova de correção no log (o log é só acréscimo) e a linha em "Alterado desde a última revisão"? Decisão do Roberto, como contador. (base: I-18, I-19, I-20, I-28)
- D-2: a revisão das 2 bases e dos 2 `alcance.json` (hoje `PENDENTE DE REVISÃO`) entra na s4 ou segue pendente? É trabalho do profissional; o agente pode preparar a lista de achados do modo Revisar. (base: I-23)
- D-3: o lado do mantenedor na s4 é só o procedimento escrito (Ingerir da `/sdd-kb`, semente, versão), ou também um robô mensal das fontes RTC, como o da NBC? (base: I-14, I-16, I-17, I-22, I-26)
- D-4: como o `alcance.json` novo chega ao aluno sem apagar as marcas dele (família a família, na mesma lista de fichas)? (base: I-07, I-08, I-24)
- D-5: as `tabelas/` (CST, cClassTrib, crédito presumido) entram nas novidades ou ficam fora, como os conceitos? (base: I-06)
- D-6: a ficha avisa a interpretação adotada que vai vencer e a regra própria que declara conflito com a regra trazida, sem gravar nada na `rtc-proprio`. (base: I-10, I-11, I-25)
- D-7: a s4 faz uma primeira atualização real (os documentos não lidos da I-29) ou prova o mecanismo só com semente de teste? (base: I-29)
- Fora do escopo: corrigir o ledger `s3_v2.68.0.yaml` (base: I-30); buscar nota técnica sozinho no portal e gravar na base sem o autor (YAGNI do Brainstorm).

## Consultas

Sem banco: as "tabelas" abaixo são arquivos do repositório, lidos por um script Python de leitura.

### Q-01

A semente da RTC: arquivos, regras com histórico, regras com mais de uma versão, `substitui` e `conflito_com`.

```sql
select count(*) as arquivos, count(historico) as regras, sum(versoes > 1), sum(tem_substitui), sum(tem_conflito)
from semente_rtc;
```

### Q-02

Os endereços de origem dos dois catálogos de fontes, agrupados por site.

```sql
select host, count(*) from catalogo_rtc where origem like 'http%' group by host order by 2 desc;
```

### Q-03

O validador da sdd-kb em cada base RTC (sem `--strict`).

```sql
select base, resultado, avisos, regras, fontes, tabelas from validate_kb where base like 'rtc-%';
```
