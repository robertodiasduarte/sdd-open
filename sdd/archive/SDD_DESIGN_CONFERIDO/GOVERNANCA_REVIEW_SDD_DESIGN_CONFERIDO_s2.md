# GOVERNANÇA: SDD_DESIGN_CONFERIDO_s2

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo trechos da conversa do Define na sessão coordenadora (as perguntas D2 e D3 e as respostas do Roberto: as 4 pendências da s1 que entram, a classe só nas rodadas do DESIGN, o `eval-revisores` como leitor, o `loop` que não conclui com o DESIGN mudado); a revisão abaixo foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_DESIGN_CONFERIDO_s2 | 2026-12-22 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido/sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dinheiro / valor (pelo sentido) — o `custo-feature.sh` soma o custo da frente em dólar (pago e nominal) das pastas de revisão que o ledger cita, e hoje pula em silêncio a linha que não tem 7 células, "o que tiraria rodadas e danos do custo da frente sem nenhum aviso" (Problem Statement, linhas 33-34; Target Users, linha 57; Goal MUST, linha 67; Success Criteria, linhas 119-121; Clarifications, linhas 169-171; AT-005) · dinheiro / valor (pelo sentido) — o relatório do `eval-revisores.sh` traz custo pago, custo nominal e custo por falha com dano por engine, e a fatia exige que "os demais números do relatório" fiquem iguais com a coluna nova (AT-004). Sem gatilho, pelo sentido: o "ledger" da revisão é o registro dos achados de uma revisão de documento, não razão contábil; "dano" diz se o achado causaria dano, não é valor; o hash do DESIGN no META (AT-008) protege a conclusão da revisão, não documento contábil; a restrição de privacidade (linha 245) trata de número medido num repositório privado, dado da empresa e não de pessoa; a reforma tributária aparece só para dizer que as bases de `sdd/kb/` estão fora do assunto (linha 254); a coluna nova só aceita os 7 nomes ou `—` (AT-002), sem texto livre que leve dado pessoal. Nenhum gatilho de lançamento, nota fiscal, tributo, folha ou dado pessoal.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 19 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma lacuna: nenhum item do mínimo inegociável (G01–G10) se aplica a esta fatia, que não grava lançamento, não tem
banco de dados e não cria nem muda cálculo de valor — muda quais linhas do ledger os leitores aceitam, e o AT-005 e o
AT-004 exigem que o custo e os demais números saiam iguais com 7 e com 8 colunas.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A fatia não grava lançamento contábil: grava uma coluna a mais no ledger da revisão (registro de achados de documento), num repositório git, sem banco. |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; o que se conta são linhas de achado, rodadas e pastas de revisão. |
| G03 — Fechamento de período | Sem competência nem período contábil; a "conclusão" da rodada (AT-008) é o fim de uma revisão de DESIGN, não fechamento de período. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; quem revisou e o que foi aplicado ficam no ledger e no commit, fora do escopo deste item. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a fatia não lê dado sensível, não usa certificado e não cria exportação nova. |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger (G04 N.A.); o hash do DESIGN no META (AT-008) prova que o documento revisado não mudou, não protege trilha contábil. |
| G07 — Segregação de funções | Sem lançamento, aprovação nem alçada; a separação entre quem escreve e quem revisa o DESIGN é regra do método, não aprovação de lançamento. |
| G08 — Documento-fonte imutável | Sem lançamento apontando para documento de origem; o DESIGN com hash no META (AT-008) não é documento-fonte de lançamento. |
| G09 — Aritmética exata | A fatia não cria nem muda cálculo de valor: muda só quais linhas do ledger o `custo-feature.sh` e o `eval-revisores.sh` aceitam (contagens inteiras), e o valor em dólar continua vindo do META como hoje, com o mesmo resultado exigido nos dois formatos (AT-004, AT-005). |
| G10 — Importação idempotente | Sem importação de extrato ou nota; os leitores só leem o ledger, sem gravar o que leram. |
| G11 — Regra com vigência e memória de cálculo | A fatia não cria nem muda regra de cálculo de valor ou regra fiscal; a contagem por classe do `eval-revisores.sh` (AT-004) é contagem de achados, não valor. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A fatia não acrescenta dado pessoal: a coluna nova só aceita os 7 nomes do revisor ou `—` (AT-002), e o hash do DESIGN no META não identifica pessoa. |
| G15 — Backup com restauração testada | Sem banco nesta fatia; o ledger e o META vivem no repositório git e no remoto dele. |
| G16 — Certificado digital e segredos | A fatia não lê nem grava senha, chave ou certificado; o sha256 do DESIGN gravado no META (AT-008) não é segredo. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não; a IA desta fatia (o revisor do DESIGN) classifica defeitos de um documento de projeto, não grava, classifica nem sugere lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G12 — Conciliação com totais de controle | Não obrigatório nesta fatia. O AT-005 garante que a linha de 8 células entra no custo da frente, mas a linha fora dos dois formatos (nem 7 nem 8 células) continua saindo do custo em silêncio no `custo-feature.sh`, sem virar pendência no relatório do custo; o lint a recusa (AT-002), mas o DEFINE não exige que o custo seja calculado só depois do lint nem que avise a linha que pulou. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: 0 lacunas |

## Aplicado no DEFINE

G12 (2ª camada) → AT-005 ganhou o caso da linha fora dos dois formatos: listada como fora da conta e custo da revisão `n/d` (Define, 2026-12-22).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
