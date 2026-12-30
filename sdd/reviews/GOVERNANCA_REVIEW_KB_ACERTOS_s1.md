# GOVERNANÇA: KB_ACERTOS_s1

CONTAMINAÇÃO: sim — junto com os 5 campos, o ambiente anexou o pedido inicial do usuário à sessão que conduz o Define e a resposta "aceito". A revisão foi feita pelo arquivo.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| KB_ACERTOS_s1 | 2026-12-29 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = enquanto o repositório existir | sdd/features/DEFINE_KB_ACERTOS_s1.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir.

**Gatilhos encontrados:** valor (linhas 71 a 74 e 84) · compra, venda, juros e nota fiscal (linha 75) · tributo (linha 76) · dívida e cobrança (linha 82). Os temas aparecem no texto das regras que orientam o contador. A feature não grava nem calcula valor de empresa nenhuma; por isso a maior parte do catálogo sai N.A., item a item.

**Cobertura:** 20 itens: 3 já cobertos · 0 lacunas · 17 N.A. · 0 na 2ª camada

## Lacunas

Nenhuma.

## Já coberto

Aqui o registro protegido é a regra contábil publicada, não um lançamento.

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G04 — Trilha de auditoria do negócio | AT-009 (linha 128): mudança de regra ou de catálogo sem antes, depois, fonte, data, quem decidiu e motivo no `log.md` reprova o teste. AT-003 (linha 122) guarda no `log.md` a origem, a data e o SHA-256 anteriores |
| G06 — Prova de que o log não foi editado | AT-009 (linha 128): entrada antiga do `log.md` alterada reprova, com a base e o item. A âncora fora do arquivo é o histórico público do git e as tags, como diz o padrão do projeto |
| G11 — Regra com vigência e memória de cálculo | AT-002 (linha 121) confere a vigência da regra nova (item 04, linha 74); AT-010 (linha 129) reprova mudança nas regras fora da lista; o Verify Gate (linha 157) roda o validador das bases e a conferência de vigências. Não há cálculo, logo não há memória de cálculo a guardar |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | a feature não grava lançamento; muda o texto de regras |
| G02 — Partidas dobradas no banco | não há lançamento nem banco de dados |
| G03 — Fechamento de período | não há competência a fechar |
| G05 — Log forense de segurança | não há acesso, exportação nem leitura de dado sensível: o conteúdo é público |
| G07 — Segregação de funções | não há lançamento a aprovar. A leitura das 14 regras por agente em contexto fresco está no AT-007 |
| G08 — Documento-fonte imutável | não há lançamento nem documento de cliente. A origem da norma, com SHA-256, está no AT-003, que pede a indicação de cópia permanente, não a guarda do arquivo |
| G09 — Aritmética exata | nenhum valor é calculado nem gravado |
| G10 — Importação idempotente | não há importação de transação nem de nota. A chegada das regras à base do aluno está no AT-008 |
| G12 — Conciliação com totais de controle | não há lote nem saldo a conciliar |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G14 — Retenção × proteção de dados | não trata dado pessoal de cliente; o único nome é o de quem decidiu, já público no repositório |
| G15 — Backup com restauração testada | a feature não cria banco nem dado de empresa; são arquivos de texto versionados no git |
| G16 — Certificado digital e segredos | não usa certificado, chave nem senha |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE não traz IA que sugira lançamento |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; também não há período a fechar |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | nenhum item |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | pendente — decide o Define |

## Aplicado no DEFINE

pendente — decide o Define

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
