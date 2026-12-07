# GOVERNANÇA: HOTFIX_SNYK_FALSO_POSITIVO

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| HOTFIX_SNYK_FALSO_POSITIVO | 2026-12-07 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-hotfix-snyk-falso-positivo/sdd/features/DEFINE_HOTFIX_SNYK_FALSO_POSITIVO.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal — CPF, CNPJ, e-mail e telefone que o lint da `sdd-investigar` recusa no documento de investigação, e a regra "só contagem ou formato", nunca valor de registro (Goal MUST da linha 44, Success Criteria linha 55, AT-002, AT-004) · dado pessoal / segredo, pelo sentido — senha, chave ou string de conexão colada pelo aluno no chat, e o acesso do agente ao banco do aluno que a feature tira do caminho de dados (Goals linhas 42 e 46, AT-001, AT-003). A feature em si só muda texto de uma skill do framework, sem banco, tabela nem migration (Technical Context linhas 152-159). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 19 N.A. · 0 na 2ª camada

## Lacunas

Nenhuma. Os dois temas achados são dado pessoal e segredo na investigação; o item do catálogo que trata segredo (G16) já está coberto com teste que prova a recusa, e o que trata guarda de dado pessoal (G14) não se aplica, porque a skill é proibida de levar dado pessoal ao documento.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | AT-003 (senha, chave ou string de conexão colada no chat: não repetir, não gravar em arquivo nenhum, sugerir a troca) e AT-004 (o lint segue recusando os padrões de segredo no documento gravado, provado pela suíte `test_f34_sdd_investigar.py` com fixtures que reprovam e segredos montados em tempo de execução — linhas 69, 120-121). O caminho de dados novo (AT-001) tira o agente de segurar qualquer acesso ao banco, então não há uso de chave pela skill a levar a log forense. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento; muda o texto de uma skill e o teste dela, sem banco (linhas 152-159). |
| G02 — Partidas dobradas no banco | Sem lançamento, débito nem crédito; a frente não tem banco. |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; quem e quando de cada mudança do texto ficam no histórico do git e no `CHANGELOG.md` da skill (AT-005). |
| G05 — Log forense de segurança | A feature não cria acesso, leitura nem exportação nova: a consulta passa pela ferramenta de banco que o aluno já abriu, só de leitura (AT-001), e devolve só contagem ou formato, nunca valor de registro (AT-002). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil na feature. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Nenhum valor monetário lido, calculado ou mostrado; a skill só traz contagens inteiras. |
| G10 — Importação idempotente | Sem importação de extrato ou nota. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A skill não guarda dado pessoal: o documento de investigação é proibido de trazer CPF, CNPJ, e-mail, telefone ou valor de registro, e o lint recusa (AT-002, AT-004); não há registro com guarda legal a pseudonimizar. |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; o pacote é o repositório git. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE não tem IA que grave, classifique ou sugira lançamento — o agente só lê, e sem a ferramenta do aluno entrega a consulta para o aluno rodar (AT-001). |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; sem sugestão de lançamento a aceitar. |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; sem sugestão da IA a corrigir. |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; a feature não fecha período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | — |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum — 0 lacunas (Define, 2026-12-07) |

## Aplicado no DEFINE

nada a aplicar — 0 lacunas (Define, 2026-12-07)

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
