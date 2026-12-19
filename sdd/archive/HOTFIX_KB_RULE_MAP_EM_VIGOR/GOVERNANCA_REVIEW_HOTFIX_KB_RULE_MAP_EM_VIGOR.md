# GOVERNANÇA: HOTFIX_KB_RULE_MAP_EM_VIGOR

CONTAMINAÇÃO: sim — veio junto, como contexto de fundo, a mensagem de quem abriu a frente (o defeito reproduzido, a decisão de desenho "<de> → sem termo final" e a legenda, os arquivos a mexer, o que já foi medido e as autorizações da release); a revisão foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| HOTFIX_KB_RULE_MAP_EM_VIGOR | 2026-12-19 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-hotfix-kb-rule-map-em-vigor/sdd/features/DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir.

**Gatilhos encontrados:** tributo, pelo sentido (linhas 21–24, 56–58 e AT-001, AT-002, AT-006, AT-007): a KB normativa registra regras fiscais com vigência, e o exemplo que o DEFINE manda regerar (`assets/example-kb-normativo/RULE_MAP.md`) é de NF-e/NFC-e com IBS, CBS e IS (regras UB12-10-CRT3, UB12-10-EXC1, ALIQ-REF-2026); o RULE_MAP é lido para saber se uma regra vale na data do fato. A palavra não aparece no DEFINE; em dúvida, não é N.A. — seguiu item a item.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 19 N.A. · 0 na 2ª camada

## Lacunas

Nenhuma.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G11 — Regra com vigência e memória de cálculo | A parte que cabe aqui (regra fiscal com início e fim de vigência, leitura reprodutível por data) está no esquema `vigencia.de`/`vigencia.ate`, mantido fora do escopo (linha 134), e provada pelo AT-002 (o mapa sai byte a byte igual com duas datas de hoje diferentes, sem ler relógio), pelo AT-006 (`data_fato` fora da vigência de regra sem `ate` faz o validador acusar, com "(<de> → sem termo final)") e pelo AT-005 (mapa antigo "→ em vigor" reprova). A memória de cálculo não se aplica: a feature não calcula valor nenhum. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: muda o texto de uma coluna e uma legenda num Markdown gerado. |
| G02 — Partidas dobradas no banco | Não há lançamento, débito nem crédito; não há banco de dados. |
| G03 — Fechamento de período | Não há competência nem lançamento; a vigência das regras não é período contábil. |
| G04 — Trilha de auditoria do negócio | Não há ação que mude dado contábil; o histórico do RULE_MAP é o do git. |
| G05 — Log forense de segurança | Não há acesso, login, dado sensível, exportação nem certificado: é gerador de Markdown e validador locais. |
| G06 — Prova de que o log não foi editado | Não há trilha de auditoria de negócio a proteger nesta feature. |
| G07 — Segregação de funções | Não há aprovação de lançamento nem alçada; não há papéis no sistema. |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento-fonte; a feature não ingere arquivo. |
| G09 — Aritmética exata | Não há valor monetário nem cálculo: o gerador escreve datas e texto fixo. |
| G10 — Importação idempotente | Não há importação de extrato ou nota; o gerador é determinístico e regera o mesmo arquivo. |
| G12 — Conciliação com totais de controle | Não há lote, total de controle nem conciliação. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; além disso, não há dado de CNPJ. |
| G14 — Retenção × proteção de dados | Não há dado pessoal nem registro contábil sob guarda legal. |
| G15 — Backup com restauração testada | Não há base de dados da feature; o registro é o repositório git (guarda do padrão). |
| G16 — Certificado digital e segredos | Não há certificado nem segredo envolvido. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não; o DEFINE declara `LLM Prompts: false`. |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não. |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não. |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | nenhum item |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: 0 lacunas (Define, 2026-12-19) |

## Aplicado no DEFINE

| Lacuna | AT novo | AT reescrito (antes → depois) | Clarity Score antes → depois |
|---|---|---|---|
| — | — | — | nenhum: 0 lacunas (Define, 2026-12-19) |

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
