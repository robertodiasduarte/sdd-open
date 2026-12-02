# GOVERNANÇA: F36S4_AUDITAR_SKILLS

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F36S4_AUDITAR_SKILLS | 2026-12-01 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f36s4-auditar-skills/sdd/features/DEFINE_F36S4_AUDITAR_SKILLS.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido — segredos e credenciais do aluno (chave SSH, credencial do git, da nuvem ou do npm, variável de token, despejo do ambiente) que a skill de terceiro pode ler e que podem aparecer no trecho do relatório, com a regra de mascarar (linha 45, Goal MUST; linhas 59-60, Success Criteria; AT-001; AT-007; linha 155, Constraints "Segredo de teste nunca literal no repositório nem inteiro em saída") · dado pessoal, pelo sentido — o registro `~/.sdd/skills-conferidas.tsv` grava o caminho de cada skill, que nas pastas globais dos agentes traz o nome de usuário da pasta pessoal (linha 46, Goal MUST; AT-008). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha: a "chamada paga" da linha 111 é motivo de recusa do S07, não algo que a feature trate.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 19 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma. Os temas achados são segredo e dado pessoal locais, na máquina do próprio aluno; o único item do catálogo que toca neles com o porte atingido é o G16, da segunda camada, que, não coberto por inteiro, fica na 2ª camada (recomendado), não como lacuna.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento contábil; ela lê arquivos de texto de uma skill e grava um registro local de conferência. |
| G02 — Partidas dobradas no banco | Sem lançamento nem débito e crédito; a feature não tem banco de dados (linha 116). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; o registro de conferência (AT-008) é uma marca local de "já conferi esta versão", não trilha de negócio. |
| G05 — Log forense de segurança | Script local que o próprio aluno roda na própria máquina, sem login, sem acesso de terceiros e sem exportação de dado sensível; os segredos que aparecem num trecho saem mascarados (AT-007). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio a encadear; o registro de conferência só alimenta o aviso ⚠️ do `checar.sh` (AT-009), e editá-lo à mão muda um aviso, não um fato contábil. |
| G07 — Segregação de funções | Sem lançamento nem aprovação; a decisão de instalar é do aluno, depois de ler o veredito (AT-010). |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem; a impressão digital do AT-008 identifica a versão da skill conferida, não um documento contábil. |
| G09 — Aritmética exata | Sem valor monetário; os únicos números são contagens, tamanhos em bytes e códigos de saída, inteiros. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; a feature não importa dado financeiro. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo; as regras K1 a K4 são de segurança, não de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | O registro guarda só impressão digital, caminho, veredito e data, sem trecho (AT-008), na pasta pessoal do próprio aluno; nada vai ao repositório nem a terceiro, e não há dado sob guarda legal nem dado pessoal de terceiro a eliminar. |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; o registro local pode ser refeito rodando o auditor de novo. |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não e o DEFINE não tem IA que grave, classifique ou sugira lançamento; o veredito vem de regras fixas, nunca do agente (linha 95; "LLM Prompts" = false, linha 170). |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O DEFINE prova que o segredo sai mascarado no trecho (AT-007, só os 4 últimos caracteres) e fora do registro (AT-008, sem trecho), e o `publish-gate.sh` do Verify Gate passa o gitleaks no pacote da release; mas a regra da linha 155 ("segredo de teste nunca literal no repositório") não tem recusa provada para a pasta `tests/`, onde as fixtures são montadas em pedaços, e o Success Criteria das linhas 59-60 ("0 segredos de teste inteiros … no registro") não tem AT que procure o segredo inteiro no registro depois de uma auditoria com achado K1. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito |

## Aplicado no DEFINE

- G16 (2ª camada): AT-008 passa a procurar o segredo de teste inteiro no registro e na saída (decisão do Define, 2026-12-01)

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
