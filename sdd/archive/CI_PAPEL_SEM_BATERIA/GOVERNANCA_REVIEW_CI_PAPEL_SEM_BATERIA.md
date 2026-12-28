# GOVERNANÇA: CI_PAPEL_SEM_BATERIA

CONTAMINAÇÃO: sim — junto dos 5 campos veio, como contexto de fundo, o prompt de início da frente F104 (objetivo, fatos medidos, regras de publicação e fora do escopo), com um trecho cortado no meio. A revisão foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| CI_PAPEL_SEM_BATERIA | 2026-12-28 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f104-ci-papel-sem-bateria/sdd/features/DEFINE_CI_PAPEL_SEM_BATERIA.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal / CPF (linha 78, AT-002: a varredura que barra CPF válido em documento continua rodando no push só de papel). Não contam, por terem outro sentido: "valor de evento" (linha 142, dado do GitHub Actions) e "bases contábeis e tributárias" (linha 155, dito para afastar o uso delas).

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 19 N.A. · 0 na 2ª camada

## Lacunas

Nenhuma lacuna: a feature decide quais testes rodam num push. Ela não grava lançamento, não calcula valor e não guarda
dado pessoal. O único ponto do catálogo que ela toca, a conferência de segredo nos documentos, está exigido com teste negativo.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | AT-002 (linha 78): push só de papel com segredo ou CPF válido termina com o job da varredura vermelho; linha 41 (MUST) obriga a varredura a rodar quando a bateria é pulada; linhas 119 a 122 dizem que o teste executa o comando da varredura como está no workflow. Arquivo fora da lista roda a bateria inteira (AT-003). A feature não usa certificado, então o registro de uso não se aplica. Limite que já existe hoje e a feature não muda: a varredura lê os arquivos como ficaram no fim do push, e não commit a commit; segredo posto e tirado no mesmo push fica no histórico sem ser acusado. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento contábil: muda o workflow de testes e o programa que decide o que roda. |
| G02 — Partidas dobradas no banco | Sem lançamento, débito ou crédito, e sem banco. |
| G03 — Fechamento de período | Sem competência nem período contábil. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o motivo de pular ou rodar a bateria é impresso na execução (linha 46, AT-001), mas isso é registro de teste, não trilha de negócio. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a feature não tem acesso de usuário, exportação, certificado nem leitura de dado sensível a registrar. |
| G06 — Prova de que o log não foi editado | Porte atingido, mas não há trilha de auditoria a proteger nesta feature (G04 é N.A.). |
| G07 — Segregação de funções | Porte atingido, mas não há lançamento, aprovação nem alçada. |
| G08 — Documento-fonte imutável | Sem lançamento ligado a documento de origem. |
| G09 — Aritmética exata | Sem valor em dinheiro; os números do DEFINE são contagem de jobs e minutos. |
| G10 — Importação idempotente | Sem importação de extrato ou nota. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal nem cálculo; a lista de papel neutro é regra de teste. |
| G12 — Conciliação com totais de controle | Sem lote nem total de controle a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A feature não coleta nem guarda dado pessoal e não muda o prazo de guarda; o CPF aparece só como o que a varredura barra (AT-002). |
| G15 — Backup com restauração testada | Porte atingido, mas a feature não tem banco nem dado próprio a restaurar. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e nenhum modelo é chamado (linha 157). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | — |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: 0 lacunas |

## Aplicado no DEFINE

Nada a aplicar: 0 lacunas (2026-12-28).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
