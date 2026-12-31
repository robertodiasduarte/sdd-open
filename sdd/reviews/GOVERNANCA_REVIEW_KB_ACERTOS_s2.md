# GOVERNANÇA: KB_ACERTOS_s2

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou a memória automática do projeto e o estado do git; nada da conversa do Define. A revisão foi feita pelo arquivo.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| KB_ACERTOS_s2 | 2026-12-30 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = enquanto o repositório existir | sdd/features/DEFINE_KB_ACERTOS_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir.

**Gatilhos encontrados:** nota fiscal (linhas 3, 22 e 67 a 80, AT-001) · tributo, na força dos atos da Receita Federal e do CARF (linhas 94 a 104, AT-003) · dado pessoal: CPF e CNPJ na ficha de um ato (linhas 24, 36 e 115 a 126, AT-006, AT-007 e AT-010). A feature muda textos, um exemplo didático e um aviso do validador; não grava nem calcula valor de empresa nenhuma. Por isso a maior parte do catálogo sai N.A., item a item.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G11 — Regra com vigência e memória de cálculo | AT-001 (linha 143) reprova se alguma data antiga da tabela do item 1 sobrar ou se o RULE_MAP divergir do gerado; as linhas 73 a 75 fixam a vigência nova das duas regras, com a fonte na linha 132. Não há cálculo, logo não há memória de cálculo a guardar |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | a feature não grava lançamento; muda texto de skill, exemplo e validador |
| G02 — Partidas dobradas no banco | não há lançamento nem banco de dados |
| G03 — Fechamento de período | não há competência a fechar |
| G04 — Trilha de auditoria do negócio | nenhum dado contábil muda: o exemplo é didático e as bases publicadas ficam iguais (AT-010). A correção do exemplo e da tabela de atos fica registrada com antes, depois e fonte no `CHANGELOG.md` (AT-009) |
| G05 — Log forense de segurança | o validador lê arquivos na máquina da pessoa, sem conta, acesso remoto nem exportação. O aviso não repete o CPF (AT-006), então o número não vai parar na saída do programa |
| G06 — Prova de que o log não foi editado | a feature não cria trilha de auditoria, e o `log.md` do exemplo não muda (linha 82) |
| G07 — Segregação de funções | não há lançamento a aprovar |
| G08 — Documento-fonte imutável | não há lançamento nem documento de cliente. A origem de cada texto oficial, com a impressão do arquivo e o trecho, está no AT-003 |
| G09 — Aritmética exata | nenhum valor em dinheiro é calculado; a conta do item 5 é a dos dígitos verificadores do CPF, com números inteiros |
| G10 — Importação idempotente | não há importação de transação nem de nota |
| G12 — Conciliação com totais de controle | não há lote nem saldo a conciliar |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G15 — Backup com restauração testada | a feature não cria banco nem dado de empresa; são arquivos de texto versionados no git |
| G16 — Certificado digital e segredos | não usa certificado, chave nem senha |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE não traz IA que grave, classifique ou sugira lançamento |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; também não há período a fechar |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | não obrigatório nesta feature: o aviso do AT-006 aponta o CPF, mas o DEFINE não diz o que a pessoa faz com ele. Um número que já entrou num commit continua no histórico do git mesmo depois de tirado da ficha, e o padrão do projeto guarda esse histórico sem prazo. Recomendação: o texto da skill manda tirar o número antes do commit |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhuma lacuna a aceitar |

## Aplicado no DEFINE

Recomendação da 2ª camada (G14) incorporada ao item 5 e ao AT-006: o texto da skill manda tirar o CPF antes do commit.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
