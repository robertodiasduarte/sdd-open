# GOVERNANÇA: SDD_IRPF_s3

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_IRPF_s3 | 2026-12-30 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases) | sdd/features/DEFINE_SDD_IRPF_s3.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir.

**Gatilhos encontrados:** dado pessoal / CPF (AT-002; linhas 44, 94 e 151) · tributo / imposto (AT-010; linhas 3 a 5 e 23 a 25) · nota fiscal, como "documento fiscal" (AT-010)

**Cobertura:** 20 itens: 0 já cobertos · 1 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

### G05 — Log forense de segurança · severidade média

**O que muda no app:** no passo 14, um CPF mantido no DEFINE só vai ao revisor da IRPF com o registro completo de quem decidiu, quando e por quê; faltando um dos três, nada é despachado.

**Por quê:** a revisão deixa de ser pedida à mão e passa a rodar sozinha: uma IA lê o DEFINE inteiro, com o dado pessoal de alguém que não está na conversa. Anos depois, a pergunta será quem autorizou essa leitura e com que motivo. O AT-002 recusa o CPF "que ninguém decidiu manter", mas não diz o que prova a decisão nem testa a decisão incompleta; o nome, a data e o motivo só aparecem por remissão à DEC-9 (a decisão de avisar do CPF e registrar quem o mantém). A `sdd-irpf-review` já tem esse registro, em `sdd/IRPF_CPF_MANTIDO.md`; falta o DEFINE exigi-lo no caminho automático, com teste que falhe. Limite a conhecer na decisão: pela ordem do AT-001, os revisores da NBC e da RTC leem o DEFINE antes, e as skills deles não procuram CPF; este requisito cobre só a leitura da IRPF, que é o que o DEFINE promete na linha 44. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o DEFINE tem CPF válido mantido e o registro da decisão não existe, não cobre todos os números ou está sem quem, quando (UTC) ou motivo, **then** the system **shall** recusar a foto de antes e o despacho do revisor da IRPF, dizer o que falta e não gravar registro incompleto; com o registro completo, **shall** guardá-lo fora do relatório da revisão, só com os 2 dígitos finais do número.

**Como provar:** roteiro (`prova_manual`), num projeto de teste e com CPF fictício:

1. escreva um DEFINE com termo do alarme da IRPF e um CPF fictício válido, e rode o passo 14: a revisão IRPF para na pergunta de trocar ou manter, sem despachar revisor;
2. responda manter e deixe de dar o nome, depois a data, depois o motivo, um por vez: nas três vezes nada é gravado em `sdd/IRPF_CPF_MANTIDO.md`, a foto de antes é recusada e `verify-gate.sh --checar` sai 5;
3. dê os três: o arquivo ganha 1 linha com quem, quando (UTC), o DEFINE, o número só com os 2 dígitos finais e o motivo, e a foto é tirada;
4. acrescente ao DEFINE um segundo CPF fictício e rode de novo: a foto é recusada até haver decisão que cubra os dois;
5. apague o relatório da revisão: o registro continua no projeto, separado dele.

O catálogo não tem `prova_script` para este item, e o projeto não tem banco: não há `.sql` a gravar. Os passos 1 a 4 cabem em teste com fixture negativa por campo, no módulo que o `cmd` do Verify Gate já roda.

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-30, com a pergunta antes da primeira das três revisões que for rodar, e não só antes da IRPF

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | a feature não grava lançamento: só texto, shell e Python (linha 162) |
| G02 — Partidas dobradas no banco | não há débito, crédito nem banco |
| G03 — Fechamento de período | não há competência contábil a fechar |
| G04 — Trilha de auditoria do negócio | nenhuma ação da feature muda dado contábil; a decisão de cada achado e a dispensa já são exigidas completas, com teste negativo, no AT-003 e no AT-007 |
| G06 — Prova de que o log não foi editado | a feature não cria trilha de negócio; relatórios e DEFINE ficam em arquivos do projeto, no histórico do git |
| G07 — Segregação de funções | não há lançamento a aprovar nem alçada; a IA aponta e o contador decide (linha 150) |
| G08 — Documento-fonte imutável | não há lançamento ligado a documento; o relatório que não é o deste DEFINE já é recusado no AT-003 |
| G09 — Aritmética exata | a feature não calcula nem guarda valor em dinheiro; só conta achados, casos e tentativas |
| G10 — Importação idempotente | não há importação de extrato nem de nota |
| G11 — Regra com vigência e memória de cálculo | a feature não cria nem muda regra (linhas 134 e 161) e não calcula imposto |
| G12 — Conciliação com totais de controle | não há lote nem total a conciliar |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G15 — Backup com restauração testada | a feature não cria banco nem armazenamento próprio; tudo são arquivos versionados no git |
| G16 — Certificado digital e segredos | a feature não usa certificado, senha nem chave; nenhum programa dela chama modelo (linha 163) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e a IA do DEFINE aponta achados num texto, não lançamentos |
| G18 — Registro da decisão da IA | N.A. por porte: não há sugestão de lançamento por IA |
| G19 — Taxa de correção | N.A. por porte: não há sugestão de lançamento por IA |
| G20 — Responsabilidade técnica | N.A. por porte: não há IA que lance nem período a fechar; o SDD Open não faz escrituração |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | não obrigatório nesta feature: o CPF mantido no DEFINE fica no histórico do git pelo tempo do repositório, e o DEFINE não diz o que fazer com um pedido de eliminação; trocar o número antes da revisão, como o AT-002 oferece, evita o caso |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: a lacuna foi aplicada |

## Aplicado no DEFINE

- G05 → AT-012, novo; AT-002, reescrito para cobrir as três revisões
- `prova_script`: nenhum gravado, porque a feature não tem banco; as provas entram em `tests/test_f103_revisao_automatica.py` no Build

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
