# GOVERNANÇA: ROADMAP_SEM_PERDA_DE_DETALHE_s2

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| ROADMAP_SEM_PERDA_DE_DETALHE_s2 | 2026-12-13 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe/sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal — "um dado pessoal no texto de uma decisão vai para o histórico, que não se apaga" (Target Users, linha 39) · dado pessoal — varredura de segredo e dado pessoal no texto e no `--por` (Goal MUST, linha 52; regra "Varredura", linhas 78-79; AT-005: e-mail de pessoa e CPF/CNPJ válido recusados) · dado pessoal — o `--por <quem>` grava o nome de quem decidiu numa linha só por acréscimo de `sdd/decisoes/<ID>.md` na branch padrão (linhas 64-68, AT-002, AT-003), que o padrão guarda enquanto o repositório existir · dado pessoal — caminho para um pedido de eliminação de dado pessoal (G14) no guia da fila (Goal SHOULD, linha 54; AT-010; Clarifications, linha 132) e o quadro e o publicador que nunca leem `sdd/decisoes/` (Constraints, linha 182; AT-009). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal (e segredo) numa linha de decisão que fica pública e permanente; os itens do catálogo que tocam nele (G14, G16) são da segunda camada: o G16 está coberto pelo AT-005 e o G14, não coberto por inteiro, fica na 2ª camada (recomendado), não como lacuna. Nenhum item do mínimo inegociável (G01–G10) se aplica: a fatia não grava lançamento contábil e não tem banco de dados.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | AT-005 (e regra "Varredura", linhas 78-79): segredo, e-mail de pessoa e CPF/CNPJ válido no `--texto` ou no `--por` recusados com exit 2 sem o trecho; sem o gitleaks, recusa sem `--aceito-nao-conferido` e, com ele, as regras próprias da varredura (chave privada, certificado, CPF/CNPJ, e-mail) continuam valendo; a Rastreabilidade (linhas 156-157) roda o AT-005 também com um PATH sem o gitleaks. Constraints, linha 183: o gravador nunca imprime o trecho. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A fatia não grava lançamento contábil: grava linhas de decisão de uma frente em `sdd/decisoes/<ID>.md` num repositório git, sem banco (a linha antiga que nunca muda, AT-002, é regra do próprio gravador, não escrituração). |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; a feature não tem banco de dados. |
| G03 — Fechamento de período | Sem competência nem período contábil a travar. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o arquivo de decisões só por acréscimo, com data, estado e quem, e o commit `roadmap: decisao <ID> DEC-<n>` (AT-001) registram decisões de produto, fora do escopo deste item. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a fatia não tem login, não lê dado sensível de cliente nem usa certificado; o envio é publicação de quem roda o gravador, registrada no commit. |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger (G04 N.A.); a integridade do arquivo de decisões é a do git, e o `decisoes --checar` (AT-007) confere o molde, não a cadeia. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil; `--decidida` e `--confirma` exigem `--por` (AT-004) e a skill pede o OK da pessoa antes do `--push` (AT-010), o que não é alçada. |
| G08 — Documento-fonte imutável | A linha de decisão não é a origem de um lançamento; não há documento-fonte ligado a ela. |
| G09 — Aritmética exata | Sem valor monetário; os únicos números são o código `DEC-<n>`, tetos de caracteres e códigos de saída, inteiros. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; o "a padrão já tem a linha pedida ⇒ sai 0" (AT-008) é do gravador, não importação. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro nem total de controle a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Porte atingido, mas a fatia não tem base de dados do sistema a restaurar; o arquivo de decisões vive no repositório git e no remoto dele. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e o DEFINE não tem IA que grave, classifique ou sugira lançamento (LLM Prompts = false, linha 197). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque a linha de decisão entra num registro público e permanente (guarda = enquanto o repositório existir) e o DEFINE só a documenta: o AT-010 confere que o guia da fila tem o parágrafo do pedido de eliminação, mas nenhum AT prova o que acontece com o pedido, e apagar ou editar uma decisão está fora do escopo (linha 169). Três pontos ficam abertos: (1) o `--por` grava, por desenho, o nome de uma pessoa em cada decisão decidida ou confirmada (linhas 65-68), e a varredura não reconhece nome — a regra "sem dado pessoal de terceiros" é só texto da skill (AT-010); (2) "como no anexo" (linha 78) herda a dispensa de CPF/CNPJ por `docs-varredura: aceito — <motivo>` "na linha ou na de cima" do `docs-varredura.py` (linhas 24-25, 179), e o `--texto` é uma linha só: um texto que traga a própria dispensa grava um CPF/CNPJ válido para sempre, e o AT-005 não diz se a dispensa vale no verbo `decisao`; (3) o `--confirma` copia o texto de uma proposta letra por letra (linhas 73-75), repetindo no arquivo qualquer dado que a proposta tenha. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| G14 — o nome em `--por` e a cópia do texto no `--confirma` | agente, com o pipeline delegado pelo Roberto | 2026-12-13 | a skill pede só o primeiro nome ou o papel; a proposta copiada já passou pela varredura |

## Aplicado no DEFINE

- G14 → AT-005 (a dispensa `docs-varredura: aceito` não vale no verbo `decisao`) e AT-010 (o caminho do pedido de eliminação no guia da fila), 2026-12-13

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
