# GOVERNANÇA: SDD_NBC

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_NBC | 2026-12-18 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_SDD_NBC.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** dado pessoal / CPF / CNPJ — fixtures de DEFINEs reais de alunos, com nomes de alunos, escritórios e clientes (linha 48, AT-009, Constraints linha 137) · lançamento / receita / regra contábil — a feature julga as regras contábeis que o DEFINE do aluno impõe ao sistema dele (linhas 22–24, AT-008) e o aluno decide aplicar ou recusar cada divergência da NBC (linha 47)

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 17 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** cada decisão do aluno sobre um achado fica registrada no relatório com o achado, quem decidiu, quando (UTC) e o porquê; recusa sem motivo não é gravada, e o `conferir` reprova o relatório que tem decisão sem esses campos.

**Por quê:** a feature não grava lançamento, mas é ela que decide se a regra contábil do sistema do aluno segue ou diverge da NBC. Daqui a cinco anos, diante de um perito, a pergunta é "por que este sistema reconhece receita assim, se a norma diz outra coisa?" — e a única resposta é o registro de quem recusou o achado, quando e com que motivo. O DEFINE põe "recusar com motivo" como MUST (linha 47), mas nenhum AT exige o registro nem prova que a recusa sem motivo é recusada; o AT-010 só confere que o `SKILL.md` descreve a decisão por achado. Sem teste negativo, o requisito não está coberto. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o aluno recusa um achado sem dar motivo, ou o relatório traz uma decisão (aplicar · recusar · adiar) sem o achado, quem decidiu, quando (UTC) ou, na recusa, o motivo, **then** the system **shall** não gravar a recusa e repetir a pergunta pedindo o motivo, e `nbc_review.py conferir` **shall** reprovar o relatório listando cada achado com decisão incompleta.

**Como provar:** `prova_manual` adaptado: 1) rode a revisão num DEFINE de teste e recuse um achado com motivo; 2) confira no relatório 1 linha com o achado, quem decidiu, quando (UTC) e o motivo; 3) tente recusar outro achado sem motivo: a recusa não é gravada e a pergunta se repete; 4) apague à mão o motivo de uma recusa no relatório e rode `nbc_review.py conferir <relatorio> <define>`; 5) o `conferir` reprova citando o achado. O `prova_script` do catálogo é SQL contra a tabela de trilha e não se adapta: o DEFINE não tem banco de dados e põe "Prova por script SQL" fora do escopo (linha 126); a metade negativa (passos 4 e 5) cabe como caso em `tests/test_f79_nbc_review.py`, que o `cmd` do Verify Gate já roda.

**Decisão:** aplicar (Roberto, 2026-12-18)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G10 — Importação idempotente | AT-002 (Unwanted: com `sdd/kb/nbc-*` presente, `instalar` não cria, altera nem apaga nada — sha256 igual antes e depois) e Success Criteria linha 59; o caso de `sdd/kb/_index.yaml` que já lista um domínio `nbc-*` cuja pasta não existe não tem AT próprio (o AT-001 diz só "sem apagar domínio existente") |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: lê o DEFINE e a base, grava um relatório e, por decisão do aluno, edita o DEFINE |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados nesta feature |
| G03 — Fechamento de período | Não há competência nem lançamento nesta feature |
| G05 — Log forense de segurança | Não há login, acesso a sistema no ar nem exportação de dado sensível: é um script local sem rede (Constraints linha 140) |
| G06 — Prova de que o log não foi editado | Não há log em banco que um administrador edite; o relatório e o DEFINE vivem no git do projeto do aluno |
| G07 — Segregação de funções | Não há lançamento a aprovar nem alçada; a separação "a skill recomenda, o aluno decide" é tratada em G04 e nos Goals (linha 47) |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento de origem; a citação de regra é conferida pelo AT-005 |
| G09 — Aritmética exata | Não há valor monetário nem rateio; o script só conta regras e bases |
| G12 — Conciliação com totais de controle | Não há conciliação nem lote financeiro |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; além disso, não há banco com dados de empresas |
| G14 — Retenção × proteção de dados | As fixtures reais são anonimizadas antes de entrar no repositório (AT-009, Constraints linha 137); nenhum dado pessoal fica guardado sob obrigação legal |
| G15 — Backup com restauração testada | Não há banco de dados; a base do aluno e os relatórios vivem no git do projeto dele |
| G16 — Certificado digital e segredos | Não há certificado nem segredo: o script não usa rede e o gabarito roda sem chave de IA (Constraints linha 140, Clarifications linha 97) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e a IA desta feature sugere mudança de requisito no DEFINE, não lançamento |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; a IA não sugere lançamento |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; a IA não sugere lançamento |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período (o AT-010 já exige a linha "A skill recomenda; o contador decide e responde.") |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature: a vigência entra no funil (AT-003), mas o relatório não guarda a memória — o escopo usado e a versão do texto das regras citadas —, e a base do aluno é mutável; rodar de novo a revisão de um DEFINE antigo pode não reproduzir o mesmo relatório |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: a única lacuna foi aplicada |

## Aplicado no DEFINE

| Lacuna | AT novo | AT reescrito (antes → depois) | Clarity Score antes → depois |
|---|---|---|---|
| G04 | AT-011 | — | 15/15 → 15/15 |

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
