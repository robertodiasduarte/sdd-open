# GOVERNANÇA: F33S3_ROADMAP_QUADRO

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F33S3_ROADMAP_QUADRO | 2026-11-29 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f33-s3-roadmap/sdd/features/DEFINE_F33S3_ROADMAP_QUADRO.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido — o quadro da pessoa sai do computador para fora (a plataforma de ensino) pelo slot `roadmap.publicar_cmd`, com o JSON do `quadro` no stdin (linhas 3-4, 59; AT-004, linha 90), e o DEFINE proíbe que esse JSON leve a pasta pessoal, o nome da máquina e o `user.name`/`user.email` do git (AT-003, linha 89; C3, linha 116). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha: o `apetite` (linhas 60, 82; AT-007, AT-008) é tempo em horas e data, não valor.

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
| G01 — Lançamento que não se apaga | A feature não grava lançamento; o que ela grava é a fila de frentes (`roadmap-gravar.sh`, AT-008), cujo histórico já é o do git. |
| G02 — Partidas dobradas no banco | Sem débito, crédito nem banco de dados; scripts bash e python3 sobre arquivos (Constraints, linha 164). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; toda mudança na fila passa por commit do gravador (AT-008), e o leitor é só leitura (linha 165). |
| G05 — Log forense de segurança | O Open não tem login nem dado sensível de cliente a registrar em leitura; a única saída para fora é o comando que o próprio projeto põe no slot, vazio por padrão (AT-005), e o que o JSON não pode levar já está fixado com recusa provada (AT-003). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Nenhum valor monetário: o `apetite` é inteiro de 1 a 9999 horas e uma data, sem cálculo (C7, linha 122; Out of Scope, linha 155). |
| G10 — Importação idempotente | Sem importação de extrato ou nota; publicar de novo manda o quadro inteiro, e o que a plataforma faz com ele é frente própria no privado (Out of Scope, linha 153). |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo; o quadro é o mesmo cálculo do `estado` (AT-001), sem valor a recalcular. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | O Open não guarda o dado publicado: entrega o JSON ao comando do projeto e não retém nada; o JSON é limpo de dado pessoal da máquina com recusa provada (AT-003); guarda e eliminação do lado de quem recebe são da plataforma, fora do escopo (linha 153). |
| G15 — Backup com restauração testada | Sem base de dados do sistema; a fila vive no git, com o histórico dele. |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; nada na feature grava, classifica ou sugere lançamento. |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O slot `roadmap.publicar_cmd` é um comando livre num arquivo do projeto (`sdd/config.yaml`, com molde no `config.example.yaml`, linha 62) que vai mandar o quadro a um serviço de fora — o lugar natural de alguém colar um token (ex.: um cabeçalho de autorização no comando). O DEFINE não diz que o comando não leva segredo em claro (que o token vem de variável de ambiente), nem que a linha de aviso do publicador (AT-005) e a linha "publicado" (AT-004) não repetem o texto do comando ou a saída de erro dele, onde o token apareceria; e não diz se o `sdd/config.yaml` do projeto do aluno é versionado. Fica sem requisito; o caso aparece de verdade na frente da plataforma, no privado. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: 0 lacunas; G16 da 2ª camada aplicado no AT-005 pelo Define |

## Aplicado no DEFINE

pendente — decide o Define

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
