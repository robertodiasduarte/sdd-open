# GOVERNANÇA: F36_SEGURANCA_APP

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F36_SEGURANCA_APP (slice s2) | 2026-12-01 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_F36_SEGURANCA_APP.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido (em dúvida, não é N.A.) — o script passa a sondar o banco Supabase do app publicado do aluno, que guarda dado de clientes: conta as linhas de cada tabela que a chave pública alcança (Goal MUST da linha 44; AT-013), lê a configuração de cadastro e login (AT-018), põe os nomes de tabela, função e bucket no terminal e, com `--nomes`, no `APP_PUBLICADO.md` (linha 45; AT-019), que o padrão do projeto declara público e permanente; e os achados do banco seguem para os textos da `sdd-release` como pendência da frente (AT-021) · segredo de terceiro — a chave pública achada vai, mascarada, para arquivo, terminal e log (AT-019), e a chave de papel de serviço achada no JS dá saída 2 (AT-020). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 18 N.A. · 2 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal (e segredo) do banco do app publicado, que o script nunca lê linha a linha (Out of Scope, linha 130) mas cujos nomes e contagens podem ir para registro público; os itens do catálogo que tocam nele (G14, G16) são da segunda camada e, não cobertos por inteiro, ficam na 2ª camada (recomendados), não como lacuna.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: é um script só de leitura (GET/HEAD, AT-016) que gera um relatório de segurança. |
| G02 — Partidas dobradas no banco | Sem lançamento contábil; o banco sondado é do app do aluno e o script não escreve nele (Out of Scope, linha 134). |
| G03 — Fechamento de período | Sem competência nem lançamento. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o que a rodada fez com o banco (método, caminho, contagem, cabeçalhos) é conferido pelo AT-016 no servidor imitado. |
| G05 — Log forense de segurança | O script não tem usuário, login nem acesso controlado: lê só o que a chave pública, entregue a qualquer visitante, alcança (linha 43; AT-016), sem ler linha de tabela (linha 130). |
| G06 — Prova de que o log não foi editado | Não há trilha de negócio a proteger (G04 N.A.); o relatório fica no histórico do git. |
| G07 — Segregação de funções | Sem lançamento nem aprovação acima de alçada; a decisão sobre cada achado é da pessoa que publica, e o fecho da release só a classifica como pendência (AT-021). |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Nenhum valor monetário; o script só lida com contagens inteiras de linhas e de achados por gravidade (AT-013, AT-017). |
| G10 — Importação idempotente | Sem importação de extrato ou nota; cada rodada é uma leitura nova do app e do banco. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo de valor; as regras das sondas são técnicas, não tributárias. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; o relatório se refaz rodando o script de novo, e o banco sondado é do aluno. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE declara LLM Prompts = false (linha 159). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA no sistema (linha 159). |
| G19 — Taxa de correção | N.A. por porte: sem IA no sistema (linha 159). |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA no sistema (linha 159). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque o `APP_PUBLICADO.md` vai para registro público e permanente (guarda = enquanto o repositório existir): o AT-019 prova com marcador que, sem `--nomes`, os nomes de tabela, função e bucket não entram no arquivo, mas com `--nomes` eles entram por extenso, junto com a contagem de linhas de cada tabela legível (AT-013), o que pode revelar quantos clientes o app guarda e nomes que carregam dado de pessoa; os textos que a `sdd-release` grava com os achados do banco (AT-021) não passam pela mesma prova de marcador; e não há caminho escrito para remover um nome ou uma contagem depois que entraram no histórico do git. |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. A S2 cobre boa parte, com recusa provada: chave pública só com os 4 últimos caracteres no arquivo, no terminal e nos logs de sabotagem (AT-019), mandada só ao domínio do banco (AT-016), chave de papel de serviço nunca usada em pedido (AT-020), chave de teste nunca literal no repositório (linha 144). Fica sem requisito: a mesma prova por marcador para a chave de papel de serviço achada (o AT-020 prova que ela não é usada, não que só aparece mascarada) e para os textos da `sdd-release` que recebem os achados do banco (ficha, ledger em `sdd/releases/`, públicos e permanentes; AT-021). |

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
