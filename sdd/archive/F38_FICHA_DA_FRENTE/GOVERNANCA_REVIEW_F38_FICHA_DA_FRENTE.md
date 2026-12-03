# GOVERNANÇA: F38_FICHA_DA_FRENTE

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F38_FICHA_DA_FRENTE | 2026-12-02 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-aprimorar-kanban/sdd/features/DEFINE_F38_FICHA_DA_FRENTE.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido — a ficha é texto livre do aluno, gravada por commit na branch padrão (linhas 3-6, 43, 49; AT-006), e três seções dela saem do repositório no `quadro --json` para a plataforma, onde o aluno e o mentor as veem (linhas 4-6, 35, 46, 148; AT-004); o próprio DEFINE marca o gatilho `dado-de-terceiros` ("pode ter o que não deve sair do repositório", linha 103). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 19 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal em texto livre que é gravado no git e publicado; o item do catálogo que toca nele (G14) é da segunda camada e, não coberto, fica na 2ª camada (recomendado), não como lacuna.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento; grava a linha da fila e a ficha, texto de planejamento do aluno, por commit do git (AT-006). |
| G02 — Partidas dobradas no banco | Sem débito, crédito nem banco de dados (linha 109: "sem banco"). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; cada mudança da ficha já é um commit (quem, quando, antes e depois) e a sobrescrita concorrente é recusada (AT-006, AT-007). |
| G05 — Log forense de segurança | O Open não tem login nem lê dado sensível de cliente; a publicação do `quadro --json` é ação do aluno sobre a própria fila, e o envio à plataforma está fora deste repositório (Out of Scope, linha 135). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear; o histórico da ficha é o do git (Out of Scope, linha 136). |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil; o OK antes do envio é o protocolo de hoje do gravador (linha 49). |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Sem valor monetário; os únicos números são o teto de 600 caracteres e o `formato: 1` (AT-004, AT-001). |
| G10 — Importação idempotente | Sem importação de extrato ou nota; `ficha --de` regrava a ficha de uma frente, e a mudança concorrente para em 20 (AT-007). |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo a recalcular. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Sem base de dados do sistema; a fila e as fichas moram no git do repositório do aluno, com o remoto como cópia. |
| G16 — Certificado digital e segredos | A feature não lida com certificado nem chave; o que a ficha leva para fora é coberto pela regra de privacidade do DEFINE (só 3 seções saem, AT-004). |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; o "Prompt de início" é texto do aluno para a sessão dele, não IA que grava lançamento (linha 160). |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque a ficha é texto livre que pode trazer dado pessoal de terceiro (linha 103) e fica em dois lugares permanentes: o histórico da branch padrão (cada `ficha --de` é um commit novo; a versão anterior continua no git, AT-006) e a cópia publicada na plataforma (AT-004). O DEFINE limita o que sai (só Objetivo, Benefícios e Principais funções) mas não escreve o caminho de um pedido de eliminação: o que o aluno faz quando acha dado pessoal numa ficha já gravada ou publicada (regravar a ficha não apaga o histórico, e a cópia da plataforma é outra fatia, linha 135). |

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
