# GOVERNANÇA: F34_SDD_INVESTIGAR

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F34_SDD_INVESTIGAR | 2026-11-30 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f34-sdd-investigar/sdd/features/DEFINE_F34_SDD_INVESTIGAR.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal / CPF — o lint recusa documento com CPF, e-mail ou telefone (linha 42, Goals; linha 54, Success Criteria; AT-002, linha 81; A-003, linha 201) · dado pessoal, pelo sentido — a classe `dados` grava no documento a consulta e o "resultado resumido" lidos do banco do sistema do aluno (linha 73; AT-001, linha 80), o documento atravessa para a frente e é arquivado no git na release (AT-005, AT-006), e a prova A11 lê só de leitura o banco de produção de outro projeto (Success Criteria, linhas 60-63; C9, linha 126). Nenhum gatilho de valor, saldo, lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 17 N.A. · 2 na 2ª camada

## Lacunas

Nenhuma.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G05 — Log forense de segurança | AT-001 (linha 80): toda afirmação `dados` exige a consulta, o resultado resumido, a data e quem rodou, e o lint sai `2` quando falta um deles — a leitura do banco que vira documento (a "exportação" desta feature) carrega o evento de leitura, provado pelo lado que falha; AT-003 vence o dado com mais de 7 dias. O acesso ao banco de produção da A11 só com OK explícito do Roberto, só de leitura, evidência em `A11.md` (C9, linha 126; linha 163). |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento; a postura é só de leitura (AT-002) e o único arquivo que ela cria é o documento da investigação. |
| G02 — Partidas dobradas no banco | Sem débito nem crédito; a feature não grava no banco (linha 163). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; o que ela muda são arquivos do método, versionados no git. |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria; o documento e o seu `Commit` de cabeçalho ficam no histórico do git (AT-003, AT-006). |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem; a evidência `codigo` já é amarrada a `arquivo:linha` e ao commit (AT-001, AT-003). |
| G09 — Aritmética exata | A feature não lê, compara nem mostra valor monetário; os números dela são contagens, dias de validade e tempo de execução (Success Criteria). |
| G10 — Importação idempotente | Sem importação de extrato ou nota; a travessia repetida não duplica (`MOVIDO` remove o original, nome parecido sai `PARECIDO`, AT-005). |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | A feature não cria base de dados; só lê a do aluno (linha 163). |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; o agente investiga só de leitura e não grava, classifica nem sugere lançamento. |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. O lint cobre 3 padrões com recusa provada (CPF, e-mail, telefone — AT-002, A-003), mas o "resultado resumido" da classe `dados` pode levar nome, endereço, CNPJ, conta bancária ou valor de salário lidos do banco do aluno, e nada os recusa. O documento é arquivado no git na release (AT-006) — no padrão deste projeto, guarda "enquanto o repositório existir", pública e permanente —, onde um pedido de eliminação já não alcança o dado: a correção teria de ser antes do commit (pseudonimizar ou só contar, como a A11 já faz para o privado). |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. A classe `dados` grava a consulta no documento, e nada recusa uma string de conexão com senha, um token ou uma chave colada junto da consulta; o documento vai para o git com a frente (AT-005, AT-006). A recomendação de usuário só de leitura (C3, linha 112) não diz onde fica a credencial dele. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: 0 lacunas |

## Aplicado no DEFINE

0 lacunas. Da 2ª camada, por decisão do Roberto em 2026-11-30: G16 no AT-002 (o lint recusa string de conexão com
senha, `Bearer` e prefixos de chave) e G14 no AT-011 (o resultado de `dados` é só contagem ou formato).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
