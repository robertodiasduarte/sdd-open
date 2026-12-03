# GOVERNANÇA: F36S6_SEGURANCA_APP_CONTINUO

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F36S6_SEGURANCA_APP_CONTINUO | 2026-12-03 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f36s6-seguranca-app-continuo/sdd/features/DEFINE_F36S6_SEGURANCA_APP_CONTINUO.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido — a rodada sonda o app publicado do aluno, cujas tabelas podem ficar legíveis ("uma tabela fica legível", linha 24) e cujo conteúdo lido pode trazer dado de clientes do aluno; o DEFINE decide para onde vai o que foi lido: nunca "valor lido" no título, no corpo da issue nem na saída do script (linha 44; AT-004), o que o `seguranca-app.sh` imprime fica fora do registro da execução, que em repositório público qualquer um lê (linha 47; AT-004), e o relatório é anexado à execução, com aviso de que é visível a todos em repositório público (AT-006, AT-007). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha: "nota" no DEFINE é a nota de segurança (A+ a F, AT-001), não nota fiscal; "chave exposta" é segredo do app, não dado pessoal.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 19 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento; grava só o texto da issue, o relatório da rodada (fora de `sdd/reports`) e, no `instalar`, uma cópia do modelo que nunca sobrescreve (AT-004, AT-008). |
| G02 — Partidas dobradas no banco | Sem débito, crédito nem banco próprio: script de terminal e modelo de workflow (Technical Context, linha 168). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; cada rodada já fica registrada pela própria execução da Action e pelo relatório anexado (AT-007). |
| G05 — Log forense de segurança | O SDD Open não tem login nem lê dado sensível em nome de usuário identificado; a rodada é uma sonda externa por agendamento, e o que ela poderia expor no registro público é tratado pelo AT-004 (nada do que o `seguranca-app.sh` imprime é repassado). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear; o histórico da execução e dos relatórios versionados é o do GitHub e do git. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil; a Action não grava no repositório (`contents: read`, AT-007). |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem; o relatório anterior usado na comparação é o versionado no git (linha 100, A-003). |
| G09 — Aritmética exata | Sem valor monetário: a "nota" comparada é uma escada de letras (A+ > A > B > C > D > F, AT-001) e as contagens de achados são inteiros. |
| G10 — Importação idempotente | Sem importação de extrato ou nota fiscal; o análogo do processo — não repetir o aviso — já está no DEFINE com recusa provada (issue aberta igual pela Action ⇒ 0 pedidos de issue nova, AT-005). |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo a recalcular; a regra "piorou?" é fixa no script e a linha `comparacao:` guarda a nota anterior e os achados novos (AT-001, AT-009). |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A feature não guarda dado pessoal: o relatório e a issue levam notas, contagens por gravidade, ids de achado e o link da execução, nunca valor lido (AT-004); não há registro contábil sob guarda legal a pseudonimizar. |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; o que a rodada produz se refaz rodando de novo. |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; o script não chama modelo (LLM Prompts = false, linha 171) e a decisão "piorou?" é por regra fixa (Constraints, linha 156). |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O DEFINE cobre parte com recusa provada: o token da Action entra só por `env:`, nunca por `${{` dentro de `run:` (AT-007), o segredo de teste é montado em tempo de execução, nunca literal nem impresso (Constraints, linha 154), e "valor lido" nunca sai na issue nem na saída (AT-004). Fica sem requisito: o resultado CHAVE EXPOSTA (AT-002) não tem caso que prove que o valor da chave achada no app fica fora do título, do corpo, da saída do script e do relatório anexado — a fixture do critério de sucesso (linha 60) traz nome de tabela, função, bucket e URL, mas não uma chave; e o uso do `GITHUB_TOKEN` só fica registrado pela execução da Action. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: 0 lacunas (define-agent, 2026-12-03) |

## Aplicado no DEFINE

G16 (2ª camada) aplicado no AT-004 e no critério de sucesso: a fixture da chave exposta prova que o valor da chave nunca sai no título, no corpo, na saída do script nem no relatório anexado (define-agent, 2026-12-03).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
