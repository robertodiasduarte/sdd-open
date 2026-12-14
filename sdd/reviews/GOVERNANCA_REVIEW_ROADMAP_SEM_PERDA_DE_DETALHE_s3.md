# GOVERNANÇA: ROADMAP_SEM_PERDA_DE_DETALHE_s3

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| ROADMAP_SEM_PERDA_DE_DETALHE_s3 | 2026-12-14 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe/sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal — varredura de segredo e dado pessoal no nome, no "o que entrega" e no motivo (Goal MUST, linha 51; regra "Varredura", linhas 87-89; AT-004: e-mail de pessoa e CPF/CNPJ válido recusados, inclusive com a dispensa `docs-varredura: aceito`) · dado pessoal — o texto livre de cada fatia (nome até 80, o que entrega até 300, motivo do descarte até 200 caracteres; linhas 69-80) entra por commit em `sdd/fatias/<ID>.md` na branch padrão (linhas 58-63, AT-001), que o padrão guarda enquanto o repositório existir, e a linha descartada "fica no arquivo" (AT-002; "nada se apaga", linha 148) · dado pessoal — o quadro e o publicador nunca leem `sdd/fatias/` (Constraints, linha 205; AT-009) e o gravador nunca imprime o trecho achado (Constraints, linha 206). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal (e segredo) no texto livre de uma fatia, que entra num registro público e permanente; os itens do catálogo que tocam nele (G14, G16) são da segunda camada: o G16 está coberto pelo AT-004 e o G14, não coberto, fica na 2ª camada (recomendado), não como lacuna. Nenhum item do mínimo inegociável (G01–G10) se aplica: a fatia não grava lançamento contábil e não tem banco de dados.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | AT-004 (e regra "Varredura", linhas 87-89): segredo, e-mail de pessoa e CPF/CNPJ válido no nome, no "o que entrega" ou no motivo recusados com exit 2 sem o trecho, inclusive com a dispensa `docs-varredura: aceito`; sem o gitleaks, recusa sem `--aceito-nao-conferido` e, com ele, as regras próprias da varredura continuam valendo; a Rastreabilidade (linhas 175-176) roda o AT-004 também com um PATH sem o gitleaks. Constraints, linha 206: o gravador nunca imprime o trecho achado. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A fatia não grava lançamento contábil: grava linhas de planejamento de uma frente em `sdd/fatias/<ID>.md` num repositório git, sem banco (o "descartar em vez de apagar" e o código que nunca muda, linhas 68 e 78-80, são regras do próprio gravador, não escrituração). |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; a feature não tem banco de dados. |
| G03 — Fechamento de período | Sem competência nem período contábil a travar. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o commit `roadmap: fatia <ID> s<m>` (AT-001) e o sufixo de descarte com data e motivo (AT-002) registram planejamento de produto, fora do escopo deste item. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a fatia não tem login, não lê dado sensível de cliente nem usa certificado; o envio é publicação de quem roda o gravador, registrada no commit. |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger (G04 N.A.); a integridade do arquivo de fatias é a do git, e o `fatias --checar` (AT-005) confere o molde, não a cadeia. A conferência de versão do gravador (AT-008) protege a regra que grava, não um log. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil; o OK antes do `--push` (AT-010; Constraints, linha 203) não é alçada. |
| G08 — Documento-fonte imutável | A linha de fatia não é a origem de um lançamento; não há documento-fonte ligado a ela. |
| G09 — Aritmética exata | Sem valor monetário; os únicos números são o código `s<m>`, tetos de caracteres, datas e códigos de saída, inteiros. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; o "a padrão já tem o resultado pedido ⇒ sai 0" (AT-007) e o "a mudança não muda nada ⇒ sai 10" (AT-003) são do gravador, não importação. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro nem total de controle a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Porte atingido, mas a fatia não tem base de dados do sistema a restaurar; o arquivo de fatias vive no repositório git e no remoto dele. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e o DEFINE não tem IA que grave, classifique ou sugira lançamento (LLM Prompts = false, linha 220). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque o texto livre de cada fatia (nome, o que entrega, motivo do descarte) entra num registro público e permanente (guarda = enquanto o repositório existir), o descarte mantém a linha no arquivo (AT-002) e apagar uma fatia está fora do escopo (linha 192). Dois pontos ficam abertos: (1) a varredura (AT-004) recusa segredo, e-mail de pessoa e CPF/CNPJ válido, mas não reconhece nome de pessoa nem outro dado pessoal em texto livre — um nome de cliente no "o que entrega" ou no motivo do descarte grava para sempre; (2) diferente da s2, cujo guia da fila ganhou o caminho do pedido de eliminação, o AT-010 desta fatia não pede que a skill `sdd-roadmap` nem o `docs/fronts-queue.md` digam o que fazer com um pedido de eliminação de dado pessoal gravado em `sdd/fatias/<ID>.md`, nem que o texto da fatia não deve ter dado pessoal de terceiros. |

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
