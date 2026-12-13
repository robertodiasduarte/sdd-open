# GOVERNANÇA: ROADMAP_SEM_PERDA_DE_DETALHE

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| ROADMAP_SEM_PERDA_DE_DETALHE | 2026-12-13 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe/sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal — "um segredo ou dado pessoal colado num documento de apoio vai para o histórico sem conferência" (linha 41) e a varredura de dado pessoal antes de gravar (Goal MUST, linha 51) · dado pessoal — CPF/CNPJ válido e e-mail de pessoa recusados no anexo e na investigação (AT-005), com a dispensa de CPF/CNPJ por comentário mantida (linhas 71-72) · dado pessoal — o anexo vai para a branch padrão de um repositório que pode ser público (linhas 31, 41) e fica no histórico do git, que o padrão guarda enquanto o repositório existir; regravar o mesmo nome (AT-003) troca a ponta, não o histórico. Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 18 N.A. · 2 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal (e segredo) em documento que fica público e permanente; os itens do catálogo que tocam nele (G14, G16) são da segunda camada e, não cobertos por inteiro, ficam na 2ª camada (recomendados), não como lacuna. Nenhum item do mínimo inegociável (G01–G10) se aplica: a fatia não grava lançamento e não tem banco de dados.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A fatia não grava lançamento contábil: grava arquivos de texto de apoio em `sdd/anexos/<ID>/` num repositório git, sem banco. |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; a feature não tem banco de dados. |
| G03 — Fechamento de período | Sem competência nem período contábil a travar. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; quem, quando e o quê de cada anexo ficam no commit (`roadmap: anexo <ID> <nome>.<ext>`, AT-001), fora do escopo deste item. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a fatia não tem login, não lê dado sensível de cliente nem usa certificado; o envio do anexo é publicação de quem roda o gravador, registrada no commit. |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger (G04 N.A.); a integridade do anexo é a do git. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil; o envio pede o OK da pessoa antes do `--push` (AT-010), que não é alçada. |
| G08 — Documento-fonte imutável | O anexo é documento de apoio de uma frente, não a origem de um lançamento; regravar o mesmo nome é permitido de propósito (AT-003). |
| G09 — Aritmética exata | Sem valor monetário; os únicos números são tamanhos em bytes e códigos de saída, inteiros. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; o "mesmo conteúdo sai 10 sem commit" (AT-003) é do gravador, não importação. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro nem total de controle a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Porte atingido, mas a fatia não tem base de dados do sistema a restaurar; o anexo vive no repositório git e no remoto dele. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e o DEFINE não tem IA que grave, classifique ou sugira lançamento (LLM Prompts = false, linha 194). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque o anexo entra num registro público e permanente (guarda = enquanto o repositório existir) sem caminho escrito para um pedido de eliminação: apagar anexo pelo gravador está fora do escopo (linha 165), regravar o mesmo nome (AT-003) deixa a versão anterior no histórico, a dispensa de CPF/CNPJ por comentário (linhas 71-72) deixa um CPF/CNPJ válido passar com motivo, e com `--aceito-nao-conferido` o anexo é gravado sem nenhuma conferência de dado pessoal (ver G16). |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O AT-005 prova a recusa de segredo, certificado e chave privada quando a varredura roda; mas o `docs-varredura.py` atual (linhas 339-343) sai NÃO CONFERIDO **antes** de aplicar as regras próprias (e-mail, CPF/CNPJ, chave privada `PRIVATE KEY`), e não só o segredo do gitleaks. Com `--aceito-nao-conferido` (AT-006), o anexo e a investigação vão para a padrão sem conferência alguma, enquanto o AT-006 diz à pessoa só que "o segredo não foi conferido". Nenhum AT prova que uma chave privada ou um CPF válido é recusado nesse caminho. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| G14 — Retenção × proteção de dados (adiado) | agente, com o pipeline delegado pelo Roberto | 2026-12-13 | sem verbo de apagar anexo na s1; a varredura antes da entrada é a barreira; volta com o verbo de apagar |

## Aplicado no DEFINE

- G16 → AT-006 reescrito: sem o gitleaks, as regras próprias da varredura continuam valendo; o `--aceito-nao-conferido` só dispensa a busca do gitleaks, e a saída diz isso.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
