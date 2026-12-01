# GOVERNANÇA: F36_SEGURANCA_APP

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F36_SEGURANCA_APP | 2026-11-30 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_F36_SEGURANCA_APP.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido (em dúvida, não é N.A.) — o script lê o que o app publicado do aluno devolve: valor de `Set-Cookie` (AT-005, AT-007), corpo de resposta, inclusive rastro de pilha, SQL e caminho de arquivo no 404 (AT-004) e o conteúdo de `/.env` e `/.git/HEAD` (AT-005), e grava o relatório `APP_PUBLICADO.md` no repositório (Goal MUST da linha 42; AT-008), que o padrão do projeto declara público e permanente · segredo de terceiro — chave secreta achada no JS servido (AT-005, exit 2) vai, mascarada, para o relatório. Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 18 N.A. · 2 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal (e segredo) lido do app publicado e gravado em registro público; os itens do catálogo que tocam nele (G14, G16) são da segunda camada e, não cobertos por inteiro, ficam na 2ª camada (recomendados), não como lacuna.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: é um script só de leitura HTTP que gera um relatório de segurança. |
| G02 — Partidas dobradas no banco | Sem lançamento contábil nem banco de dados. |
| G03 — Fechamento de período | Sem competência nem lançamento. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o que a rodada fez (métodos, contagem de requisições) é conferido pelo AT-007 e fica no próprio relatório. |
| G05 — Log forense de segurança | O script não tem usuário, login nem acesso controlado a dado sensível de um sistema; só lê o que qualquer visitante vê (Goal MUST da linha 45) e não envia cookie (AT-007). |
| G06 — Prova de que o log não foi editado | Não há trilha de negócio a proteger (G04 N.A.); o relatório fica no histórico do git. |
| G07 — Segregação de funções | Sem lançamento nem aprovação acima de alçada; a decisão sobre cada achado é da pessoa que publica (Goal MUST da linha 45). |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Nenhum valor monetário; a nota A+–F sai de contagens inteiras de achados por gravidade (regra da nota, linhas 81-83). |
| G10 — Importação idempotente | Sem importação de extrato ou nota; cada rodada é uma leitura nova do app. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo de valor; a regra da nota é técnica, não tributária. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; o relatório se refaz rodando o script de novo. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE declara LLM Prompts = false (linha 158). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA no sistema (linha 158). |
| G19 — Taxa de correção | N.A. por porte: sem IA no sistema (linha 158). |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA no sistema (linha 158). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque o relatório vai para registro público e permanente (guarda = enquanto o repositório existir): o AT-008 prova com marcador que valor de cookie, trecho do corpo e chave inteira não entram, mas o que o relatório grava por extenso — valor dos cabeçalhos, a URL de cada JS (com a parte da consulta, `?…`) e o destino de um redirecionamento recusado (aviso do AT-006, cabeçalho `Location`) — não passa por esse teste e pode levar token, e-mail ou id de pessoa; e não há caminho escrito para remover um dado pessoal achado depois que o relatório entrou no histórico do git. |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O AT-005 e o AT-008 cobrem a metade "fora do código" no `APP_PUBLICADO.md`, com recusa provada (chave mascarada nos 4 últimos caracteres; o marcador plantado na chave não aparece), e o script não usa segredo próprio (S2, com a chave pública, fica fora do escopo, linha 129). Fica sem requisito: a mesma prova por marcador na saída do terminal e nos textos que a `sdd-release` grava depois do deploy (ficha, `## Alertas`, ledger em `sdd/releases/`, também públicos e permanentes) e no conteúdo de `/.env` servido quando o S23 dispara. |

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
