# GOVERNANÇA: CHAVE_SECRETA_NO_COMMIT

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| CHAVE_SECRETA_NO_COMMIT | 2026-12-16 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f60-chave-secreta-barrada/sdd/features/DEFINE_CHAVE_SECRETA_NO_COMMIT.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal / CPF / CNPJ (AT-010, linha 87) — a feature altera o alarme de commit que também recusa CPF e CNPJ, e exige que essa recusa continue. É o único tema, e indireto: a feature não coleta nem grava dado pessoal. "Nem chamada paga" (linha 165) é uma negação e não conta. Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 19 N.A. · 0 na 2ª camada

## Lacunas

Nenhuma. A feature é uma verificação local de arquivos, sem banco, sem lançamento e sem valor monetário. O item do catálogo que trata do assunto dela (G16, segredos fora do código) já está exigido com teste que prova a recusa.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | AT-001 (commit recusado para cada formato da lista), AT-002 (publicação sai 2 com o alarme desligado ou pulado, inclusive em commit já feito da frente), AT-007 (a recusa vale sem Python nem gitleaks), AT-010 (certificado e `.env` continuam recusados) e AT-006 (o valor nunca aparece na saída). A exceção é restrita: AT-005 só libera a linha com motivo escrito. A parte do item sobre registrar cada uso do certificado não tem objeto aqui: a feature não usa certificado nem chave, só procura. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento. |
| G02 — Partidas dobradas no banco | Sem débito, crédito nem banco de dados. |
| G03 — Fechamento de período | Sem competência contábil. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação da feature muda dado contábil. |
| G05 — Log forense de segurança | Sem login, sem exportação, sem leitura de dado sensível guardado e sem uso de certificado: não há acesso a registrar. |
| G06 — Prova de que o log não foi editado | A feature não cria trilha nem log. |
| G07 — Segregação de funções | Não há lançamento nem aprovação com alçada. |
| G08 — Documento-fonte imutável | Nenhum documento-fonte é recebido nem ligado a lançamento. |
| G09 — Aritmética exata | Nenhum valor monetário é lido, calculado ou mostrado. |
| G10 — Importação idempotente | Nada é importado; a verificação só lê os arquivos. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal nem cálculo. |
| G12 — Conciliação com totais de controle | Sem lote nem total a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A feature não guarda dado pessoal; o alarme lê o que vai ao commit e recusa CPF e CNPJ (AT-010). |
| G15 — Backup com restauração testada | A feature não cria base de dados nem registro a restaurar. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE não traz IA que grave ou sugira lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não. |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não. |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; também não há fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | nenhum |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: 0 lacunas |

## Aplicado no DEFINE

Nada a aplicar: 0 lacunas.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
