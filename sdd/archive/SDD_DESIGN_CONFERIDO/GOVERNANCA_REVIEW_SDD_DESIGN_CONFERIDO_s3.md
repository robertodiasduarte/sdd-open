# GOVERNANÇA: SDD_DESIGN_CONFERIDO_s3

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo trechos da conversa do Define na sessão coordenadora (as 4 perguntas e as respostas do Roberto: os 5 pontos ✨ da s2 no escopo, a regra do lint que reprova sempre, a S20 aplicada à sondagem só leitura, a S05 recusada com motivo); a revisão abaixo foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_DESIGN_CONFERIDO_s3 | 2026-12-23 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido/sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s3.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dinheiro e dado pessoal (pelo sentido) — a sondagem só leitura roda uma consulta no banco do aluno para conferir a premissa de uma decisão de superfície de risco, que inclui "login, dinheiro ou dado de terceiros" (Regras da fatia, linhas 107-112; AT-008; Segurança, linha 202): o agente passa a ler um banco que pode guardar valor e dado de pessoa, ainda que devolva "só contagem ou formato (nunca o valor de um registro)" · escrita em dado de produção (pelo sentido) — `## Recuperação` passa a exigir como desfazer migration, edge, cron e escrita em dado de produção, e aceita a operação irreversível com a estratégia escrita, por exemplo "backup antes" (Regras da fatia, linhas 92-98; AT-002, AT-003). Sem gatilho, pelo sentido: o "custo" de rever a fatia não aparece; a restrição de privacidade (linha 268) trata de número medido num repositório privado, dado da empresa e não de pessoa; o "ledger" da revisão (AT-009, AT-010) é registro de achados de documento, não razão contábil; nenhum lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 18 N.A. · 2 na 2ª camada

## Lacunas

Nenhuma lacuna: nenhum item do mínimo inegociável (G01–G10) se aplica a esta fatia, que muda templates, a skill e
os lints do método, não grava lançamento nem cria tabela ou cálculo de valor, e cuja única consulta a banco (a
sondagem) só lê e devolve contagem ou formato, sob as travas do AT-008.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A fatia não grava lançamento: muda templates do DESIGN, a skill e os lints; a sondagem nunca grava, apaga nem altera esquema (AT-008). |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; a fatia não cria tabela nem migration do produto (Desempenho, linha 207). |
| G03 — Fechamento de período | Sem competência nem período contábil; nada na fatia grava em período. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação da fatia muda dado contábil: a sondagem é só leitura e a sua consulta fica registrada no DESIGN como a evidência da premissa `dados` (linhas 100-103). |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a sondagem não exporta nem mostra dado sensível: devolve só contagem ou formato, nunca o valor de um registro, com a consulta mostrada e aprovada antes (AT-008); não há certificado nem exportação nova. |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger (G04 N.A.). |
| G07 — Segregação de funções | Sem lançamento, aprovação ou alçada; o OK da pessoa antes da sondagem (AT-008) é autorização de leitura, não aprovação de lançamento. |
| G08 — Documento-fonte imutável | Sem lançamento apontando para documento de origem. |
| G09 — Aritmética exata | A fatia não cria nem muda cálculo de valor; a sondagem devolve contagem (inteiro) ou formato. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; os lints e o `loop` só leem os arquivos. |
| G11 — Regra com vigência e memória de cálculo | A fatia não cria nem muda regra fiscal ou de cálculo de valor. |
| G12 — Conciliação com totais de controle | Sem lote nem total de controle de valor; as contagens da fatia (linhas do manifest, camadas, `**Total Files:**` no AT-005) são de arquivos do DESIGN. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A fatia não guarda dado pessoal: a sondagem não traz o valor de nenhum registro, só contagem ou formato (AT-008), e o DESIGN registra a consulta, não o resultado por pessoa. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não; o agente da sondagem só lê, com o OK da pessoa, e não grava, classifica nem sugere lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G15 — Backup com restauração testada | Não obrigatório nesta feature. `## Recuperação` aceita a operação irreversível com a estratégia "backup antes" escrita em `Como desfazer` (linhas 96-98; AT-003), e o lint só confere que o campo não está vazio nem é traço ou molde: o DEFINE não pede que o backup citado tenha uma restauração de teste nem diga onde ela foi feita. |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. A sondagem usa o acesso do agente ao banco do aluno (AT-008) e a premissa `dados` grava "a consulta" como evidência no DESIGN (linhas 102-103), mas o DEFINE não exige que a credencial de conexão (senha, chave, URL com senha) fique fora do DESIGN, do trace e da consulta mostrada. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: 0 lacunas (Define, 2026-12-23) |

## Aplicado no DEFINE

nenhuma lacuna a aplicar; da 2ª camada, G15 levado ao AT-001 e G16 ao AT-008 (decisão do agente que conduz o Define, 2026-12-23)

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
