# GOVERNANÇA: F36S3_SEGURANCA_APP_CONSERTOS

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F36S3_SEGURANCA_APP_CONSERTOS | 2026-12-01 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_F36S3_SEGURANCA_APP_CONSERTOS.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir.

**Gatilhos encontrados:** dado de terceiros, pelo sentido (Clarifications › Segurança, linha 108: "gatilhos: dado-de-terceiros"; Technical Context › Segurança, linha 167) — o script lê páginas e JS de um app publicado, que podem trazer dado de cliente. Nenhum outro tema: o DEFINE não trata dinheiro, saldo, lançamento, nota fiscal, tributo nem folha (o "valor" das linhas 109 e 151 é valor de cabeçalho HTTP e de variável, não monetário). Em dúvida sobre o dado de terceiros, a triagem não saiu N.A.; cada item foi julgado.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 20 N.A. · 0 na 2ª camada

## Lacunas

Nenhuma.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature conserta um script de conferência de cabeçalhos HTTP; não grava lançamento. |
| G02 — Partidas dobradas no banco | Sem lançamento nem banco na feature (Desempenho: "sem tabela, migration, consulta nem função de banco"). |
| G03 — Fechamento de período | Sem competência nem lançamento. |
| G04 — Trilha de auditoria do negócio | Não há ação que mude dado contábil; o script só lê o app publicado (só GET/HEAD/OPTIONS) e escreve um relatório. |
| G05 — Log forense de segurança | Sem usuários, login nem leitura de dado sensível guardado pelo sistema; o script é uma ferramenta de linha de comando. |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria a proteger (G04 N.A.). |
| G07 — Segregação de funções | Sem fluxo de criação e aprovação. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Sem valor monetário: os números tratados são tamanho de corpo (512 KiB), `max-age` do HSTS e códigos de saída. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; nada é inserido em banco. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo; as regras são de cabeçalho HTTP. |
| G12 — Conciliação com totais de controle | Sem lote nem conciliação. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; e a feature não tem banco. |
| G14 — Retenção × proteção de dados | O script não guarda dado de terceiros: julga cabeçalhos e JS na hora, e os valores que vão ao relatório passam pela escrita única e pela máscara da S1/S2 (linha 109); não há registro contábil sob guarda legal. |
| G15 — Backup com restauração testada | Sem banco nem dado de negócio a restaurar. |
| G16 — Certificado digital e segredos | A feature não usa certificado A1 nem segredo próprio; as chaves de teste já são montadas no teste e mascaradas em log (Constraints › Segredo, linha 150). |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não; "LLM Prompts: false" (linha 164). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA no sistema. |
| G19 — Taxa de correção | N.A. por porte: sem IA no sistema. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA no sistema. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | — |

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
