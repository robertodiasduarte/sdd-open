# GOVERNANÇA: KB_ACERTOS_s3

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou a frase do usuário que abriu o Define, a memória automática do projeto e o estado do git. A revisão foi feita pelo arquivo.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| KB_ACERTOS_s3 | 2026-12-31 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = enquanto o repositório existir | sdd/features/DEFINE_KB_ACERTOS_s3.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir.

**Gatilhos encontrados:** preço, na tabela por modelo de IA (linhas 42, 49 e 59 a 69, AT-002 e AT-004) · valor em dólar, no custo nominal dos relatórios (linhas 24, 50 e 76 a 80, AT-001, AT-003 e AT-005). O valor é uma estimativa de gasto interno: tokens vezes tarifa pública, e não uma cobrança (linhas 79 e 80). A feature não trata lançamento, saldo, nota fiscal, tributo, folha nem dado pessoal. Por isso a maior parte do catálogo sai N.A., item a item.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G12 — Conciliação com totais de controle | AT-005 (linha 98): os relatórios refeitos têm de trazer os mesmos totais de entrada, saída, cache lido e cache criado de antes, com a origem de cada total declarada (a v2.79.0 na s1, o commit `b6de63c9` na s2). Total diferente reprova o teste. O que fica sem preço aparece como `n/d` e é citado em `Modelos sem preço`, nunca como zero (AT-003, linha 96) |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | a feature não grava lançamento; acrescenta linhas a uma tabela de preços, refaz dois relatórios e gera um pacote. As 7 linhas de preço que já existem em cada tabela não mudam (AT-004) |
| G02 — Partidas dobradas no banco | não há lançamento nem banco de dados |
| G03 — Fechamento de período | não há competência a fechar |
| G04 — Trilha de auditoria do negócio | nenhum dado contábil muda. Cada preço novo leva o endereço oficial e a data da consulta (AT-002), e o git registra quem mudou e quando |
| G05 — Log forense de segurança | não há conta, acesso remoto, exportação de dado sensível nem certificado; são arquivos de texto de um repositório público |
| G06 — Prova de que o log não foi editado | a feature não cria nem altera trilha de auditoria |
| G07 — Segregação de funções | não há lançamento a aprovar. O ato que tem efeito fora do repositório, publicar o Starter, só acontece com o OK do Roberto (linhas 53 e 159) |
| G08 — Documento-fonte imutável | não há lançamento nem documento de cliente. A origem dos preços está guardada em `fonte-precos.md`, com as linhas à letra e o SHA-256 da página baixada, e o AT-002 confere os números contra ela |
| G09 — Aritmética exata | a feature não cria nem muda cálculo: quem soma é o `custo-feature.sh`, que já usa decimal exato e só arredonda ao imprimir, e `sdd/bin/` está fora da fatia (linha 169). O AT-001 fixa o resultado esperado em 4 casas |
| G10 — Importação idempotente | não há importação de transação nem de nota |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G14 — Retenção × proteção de dados | não há dado pessoal: os relatórios saem só com números, sem caminho da máquina nem texto de sessão (linha 161) |
| G15 — Backup com restauração testada | a feature não cria banco nem dado de empresa; são arquivos versionados no git, e o Starter pode ser gerado de novo da mesma tag (AT-006) |
| G16 — Certificado digital e segredos | não usa certificado, chave nem senha. O pacote gerado ainda passa pela conferência de conteúdo proibido do Starter (AT-007) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE não traz IA que grave, classifique ou sugira lançamento; os nomes de modelo são linhas da tabela de preços (linha 172) |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; também não há período a fechar |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | não obrigatório nesta feature: a tabela guarda a data em que o preço foi conferido (AT-002), mas não o período em que ele valeu, e o DEFINE não pede que o relatório mostre a tarifa usada. Se um preço mudar, refazer um relatório antigo dará outro valor; para reproduzir o de hoje será preciso voltar à tabela pelo histórico do git. Como o valor é estimativa e não cobrança, o efeito é só de leitura |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhuma lacuna a aceitar |

## Aplicado no DEFINE

Nenhuma mudança. A recomendação da 2ª camada (G11) está em Out of Scope: exige mudar o programa de custo.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
