# GOVERNANÇA: ROADMAP_SEM_PERDA_DE_DETALHE_s4

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| ROADMAP_SEM_PERDA_DE_DETALHE_s4 | 2026-12-21 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe/sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal — levar uma descoberta de um repositório privado para um público "com risco de levar dado privado" (Problem Statement, linhas 27-28; Target Users, linha 39; Goal SHOULD, linha 52) · dado pessoal — varredura de segredo, e-mail de pessoa e CPF/CNPJ válido na frase do apontamento, na investigação extra e no resumo, recusados com exit 2 sem o trecho, inclusive com a dispensa `docs-varredura:` (AT-004; Success Criteria, linhas 91-92; Segurança, linhas 138-139) · dado pessoal — a varredura "não reconhece número interno, nome de cliente nem caminho privado" e a leitura da pessoa é a barreira (regra "Avisos do resumo", linhas 77-79; Constraints "Privacidade", linha 184; AT-007) · dado pessoal — a frase do apontamento (até 300 caracteres) e a investigação extra entram por commit em `sdd/apontamentos/<ID>.md` e `sdd/investigacoes/<ID>/<nome>.md` na branch padrão (linhas 58-67; AT-001, AT-002), que o padrão guarda enquanto o repositório existir, e o retirar deixa o texto no git ("o git guarda o que havia", linhas 66-67) · dado pessoal — o caminho do pedido de eliminação (G14) para os arquivos novos nos guias da fila (AT-009). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma. O único tema achado é dado pessoal (e segredo) em texto que entra num registro público e permanente (a frase do apontamento, a investigação extra) ou que sai do repositório para ser levado a outro (o resumo); os itens do catálogo que tocam nele (G14, G16) são da segunda camada: o G16 está coberto pelo AT-004 e o G14, coberto só por documentação, fica na 2ª camada (recomendado), não como lacuna. Nenhum item do mínimo inegociável (G01–G10) se aplica: a fatia não grava lançamento contábil e não tem banco de dados.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | AT-004: segredo, e-mail de pessoa e CPF/CNPJ válido na frase, na investigação extra ou no resumo recusados com exit 2, sem o trecho na saída e sem gravar nada, inclusive quando o texto traz a dispensa `docs-varredura:`; com a varredura NÃO CONFERIDO, recusa sem `--aceito-nao-conferido` e, com ele, as regras próprias da varredura continuam valendo. Rastreabilidade (linhas 156-158): o AT-004 roda também com um PATH sem o gitleaks. Regra "Investigação extra" (linha 60): mesma varredura da investigação de hoje. Success Criteria (linhas 91-92): 0 ocorrência do valor na saída e 0 arquivo gravado nos 3 caminhos. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A fatia não grava lançamento contábil: grava apontamentos e investigações de planejamento de produto num repositório git, sem banco; o "retirar" de um apontamento (linhas 66-67) é regra do próprio gravador, não escrituração. |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; a feature não tem banco de dados (Desempenho N.A., linha 203). |
| G03 — Fechamento de período | Sem competência nem período contábil a travar; a data "conferida em"/"gravada em" (linhas 68-69) só informa, não trava nada. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o commit de cada gravação (AT-001, AT-002) registra planejamento de produto, fora do escopo deste item. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a fatia não tem login nem lê dado sensível de cliente de um sistema; o resumo (AT-007) é um script local que lê um arquivo que a pessoa já tem no disco e grava fora de qualquer repositório, não uma exportação de dado sob guarda do sistema. |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger (G04 N.A.); a integridade dos arquivos novos é a do git, e o `roadmap.sh investigacoes` (AT-005) confere o molde, não uma cadeia. A conferência de versão do gravador (AT-010) protege a regra que grava, não um log. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil; o OK antes do envio (Constraints, linha 182) não é alçada. |
| G08 — Documento-fonte imutável | A investigação e o anexo apontados não são origem de lançamento; o apontamento liga planejamento a pesquisa, sem documento-fonte contábil. |
| G09 — Aritmética exata | Sem valor monetário; os únicos números são tetos de caracteres, códigos I-nn, números de seção, datas e códigos de saída, inteiros. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; o "nada muda ⇒ sai 10" (AT-003) e o "a padrão já tem o resultado ⇒ sai 0" (AT-006) são do gravador, não importação. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo; calcular o que venceu numa investigação está fora do escopo (linha 170). |
| G12 — Conciliação com totais de controle | Sem lote financeiro nem total de controle a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Porte atingido, mas a fatia não tem base de dados do sistema a restaurar; os arquivos novos vivem no repositório git e no remoto dele. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e o DEFINE não tem IA que grave, classifique ou sugira lançamento (LLM Prompts = false, linha 198). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque a frase do apontamento e a investigação extra entram num registro público e permanente (guarda = enquanto o repositório existir) e o DEFINE só documenta o caminho do pedido de eliminação: o AT-009 pede que a skill e os 2 guias da fila o tragam, mas nenhum AT prova o que acontece com o pedido, e apagar uma investigação está fora do escopo (linha 173). Três pontos ficam abertos: (1) a varredura (AT-004) recusa segredo, e-mail de pessoa e CPF/CNPJ válido, mas, como o próprio DEFINE diz (linhas 77-78), não reconhece nome de cliente nem outro dado pessoal em texto livre — o aviso "leia tudo antes de usar" está só no resumo (AT-007), e nenhum AT pede aviso equivalente antes de gravar uma investigação extra (um documento inteiro, até o teto) ou a frase de um apontamento, que vão para a padrão pública; (2) "retirar" um apontamento (linhas 66-67) e regravar uma investigação extra (reenvio, linha 60) tiram o texto do arquivo, mas não do histórico do git, e o DEFINE não diz à pessoa que retirar não é eliminar; (3) o resumo é escrito para ser levado de um repositório privado a um público (Target Users, linha 39), e o envio está fora do escopo (linha 171): a barreira contra dado pessoal não reconhecido pela varredura é só a leitura da pessoa (Constraints, linha 184). |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| G14 — a varredura não reconhece nome de cliente nem outro dado pessoal em texto livre | Roberto (pipeline delegado; decisão do agente) | 2026-12-21 | a barreira é a leitura da pessoa, pedida pelo aviso na tela antes do envio, e o OK antes do `--push`, como na s3 |

## Aplicado no DEFINE

- G14 (2ª camada, recomendado) → regras "Retirar" e "Aviso antes do envio", AT-001 (o aviso na tela sem `--push`) e AT-009 (retirar não apaga do histórico; sem dado pessoal de terceiros na frase e na extra; o caminho do pedido de eliminação).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
