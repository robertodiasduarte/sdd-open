# GOVERNANÇA: UPGRADE_PROJETO_ATRASADO

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| UPGRADE_PROJETO_ATRASADO | 2026-12-14 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f73-upgrade-projeto-atrasado/sdd/features/DEFINE_UPGRADE_PROJETO_ATRASADO.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido — a receita "Decisões que estão nas fichas" copia o texto de `## Decisões` das fichas para `sdd/decisoes/<ID>.md` com `--push` e, quando a ficha diz quem decidiu, grava o nome dessa pessoa em `--decidida --por <quem>` (Goal MUST, linha 51; regra "Receita", linhas 72-76; AT-007), num registro só por acréscimo na branch padrão, que o padrão guarda enquanto o repositório existir · dado pessoal, pelo sentido — o leitor `decisoes --na-ficha` imprime esse texto das fichas, só lendo (linhas 66-71; AT-006) · dado do projeto de terceiro — o ensaio na cópia da RDD grava só contagens e nomes de arquivo do pacote, "nada da RDD entra no repositório" (linha 92; Constraints, linha 184). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha: o "lançamento" do método aqui é decisão de produto, e "publicada" é versão do pacote.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal (nome de quem decidiu e texto livre) copiado da ficha para o registro de decisões, público e permanente; os itens do catálogo que tocam nele (G14, G16) são da segunda camada: o G16 está coberto pela gravação só pelo verbo `decisao`, cuja varredura o AT-009 mantém, e o G14, não coberto por inteiro, fica na 2ª camada (recomendado), não como lacuna. Nenhum item do mínimo inegociável (G01–G10) se aplica: a feature não grava lançamento contábil e não tem banco de dados (linha 138).

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | Regra "Receita" (linhas 72-76) e AT-007: a receita só grava pelo verbo `decisao` do gravador, uma decisão por chamada, e nunca escreve o registro por outro caminho; AT-009 exige que `test_f62*` continue passando sem mudar o que confere, e é ali que o gravador recusa segredo, e-mail de pessoa e CPF/CNPJ válido no `--texto` e no `--por` (F62 s2). O DEFINE não nomeia a varredura: a cobertura vem por herança do gravador, não por AT próprio desta feature. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento contábil: troca arquivos do pacote num projeto e grava linhas de decisão de produto em `sdd/decisoes/<ID>.md`, sem banco. |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; a feature não tem banco de dados. |
| G03 — Fechamento de período | Sem competência nem período contábil a travar. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o registro de decisões (com data, estado e quem) e o `sdd/open-instalado.txt` do upgrade registram decisões e versões do produto, fora do escopo deste item. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a feature não tem login, não lê dado sensível de cliente nem usa certificado; a única rede é a consulta anônima de versão (linha 134). |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger (G04 N.A.); a integridade do registro de decisões é a do git, e o `decisoes --checar` (AT-002) confere o molde. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil; o OK da pessoa antes de cada gravação (AT-007) é confirmação de decisão de produto, não alçada. |
| G08 — Documento-fonte imutável | A linha de decisão não é a origem de um lançamento; o texto da ficha, que nunca é editado nem apagado (linha 76, Out of Scope linha 171), não é documento-fonte contábil. |
| G09 — Aritmética exata | Sem valor monetário; os únicos números são versões, contagens, tetos de caracteres e códigos de saída, inteiros. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; "o que já está no registro não é proposto de novo" (linhas 73-74) é regra da receita, não importação financeira. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro nem total de controle a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Porte atingido, mas a feature não tem base de dados do sistema a restaurar; o editado fica intocado com `.novo` ao lado (AT-001) e o registro vive no repositório git e no remoto dele. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e o DEFINE não tem IA que grave, classifique ou sugira lançamento (LLM Prompts = false, linha 197). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque a receita leva texto livre e nome de pessoa da ficha para um registro só por acréscimo, público e permanente (guarda = enquanto o repositório existir), e o DEFINE não diz nada sobre isso. Dois pontos ficam abertos: (1) `--decidida --por <quem>` copia o nome que a ficha traz (linhas 74-75), e a varredura do gravador não reconhece nome — nenhum AT diz se a receita grava o nome como está ou só o primeiro nome ou o papel; (2) a mesma decisão passa a existir em dois lugares permanentes (a ficha, que a receita nunca edita nem apaga — linha 76, Out of Scope linha 171 — e `sdd/decisoes/<ID>.md`), o que dobra o que um pedido de eliminação teria de alcançar. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| G14 (duplicação ficha + registro) | agente (pipeline delegado) | 2026-12-14 | a regra da frente é nunca apagar o texto da ficha; o registro é a fonte datada |

## Aplicado no DEFINE

G14 → AT-007: `--por` com o primeiro nome ou o papel, nunca o nome completo de terceiro.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
