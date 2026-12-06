# GOVERNANÇA: F41_CUSTO_DA_FRENTE

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F41_CUSTO_DA_FRENTE (slice s4) | 2026-12-06 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f41-custo-da-frente/sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dinheiro / valor — o custo em US$ da frente, dividido por fase, com o `**total**`, a linha `arredondamento` (o que as fases não fecham) e o `**total**` do `## Por fase` igual ao do `## Por modelo` (linhas 3, 22-31, 52, 54, 59-61; AT-025, AT-026, AT-028, linhas 70-73) · preço — o preço do modelo, fora do escopo desta fatia (linha 119) · dado pessoal, pelo sentido — as marcas de fase (horário de cada fase do trabalho de quem conduz a frente) passam a ir para o git também em projeto sem a fila de frentes (linhas 33-37, 43-44, 53; AT-027, linha 72). Nenhum gatilho de lançamento contábil, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 16 N.A. · 2 na 2ª camada

## Lacunas

### G09 — Aritmética exata · severidade alta

**O que muda no app:** quando uma feature da frente cai inteira em `fora das fases` por ter uma linha `total` ou `arredondamento` no relatório (AT-026), o `## Por fase` do `CUSTO_FRENTE_<ID>.md` continua fechando por regra — a linha `fora das fases` leva o `**total**` daquela feature, pago e nominal, as linhas de fase mais a `arredondamento` somam o `**total**`, e o `--quadro` aceita o arquivo e o marca como `parcial`, em vez de recusá-lo como hoje.

**Por quê:** o AT-026 prova só duas coisas no caminho novo: que nada da feature vai para o resíduo do total nem para a linha `arredondamento`, e que o `**total**` do `## Por fase` é igual ao do `## Por modelo`. Igualdade de totais não prova que as parcelas fecham: um `--frente` que tire a feature do `## Por fase` (ou ponha nela só parte do valor, ou trate um `n/d` dela como zero) e escreva o total pelo `## Por modelo` passa nesse teste com as fases somando menos que o total — a mesma brecha que a G09 da s3 fechou no AT-018, mas só para as entradas de lá. O AT-028 segura a regra de fechamento apenas para "traces e relatórios sem nome reservado", e o próprio Problem Statement (linha 30) diz que o defeito de hoje aparece justamente como o `--quadro` recusando o arquivo; nenhum AT exige que, depois do conserto, o `CUSTO_FRENTE_` com uma feature em `fora das fases` passe pelo `--quadro` (que confere as somas) e saia `parcial`. Sem isso, a divisão por fase de uma frente pode deixar de fechar com o total pago sem nenhum teste vermelho. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** um `CUSTO_<F>.md` lido pelo `--frente` tem uma linha de topo `total` ou `arredondamento` e a feature vai para `fora das fases`, **then** the system **shall** recusar fechar a diferença em silêncio: pôr na linha `fora das fases` exatamente o `**total**` daquela feature (pago e nominal, com `n/d` e `<0.000001` mantidos, nunca como zero), manter que as linhas de fase mais a linha `arredondamento` somam exatamente o `**total**` e que esse `**total**` é igual ao do `## Por modelo`, e o `--quadro` sobre esse `CUSTO_FRENTE_<ID>.md` sair `0` com `parcial: true`.

**Como provar:** `prova_manual` adaptado: 1) monte uma frente fixture com 2 `CUSTO_<F>.md`: um normal, com `↳ arredondamento` sob o `**total**`, e outro com uma linha de topo `total` (sem asteriscos) e valor diferente de zero, e rode `custo-feature.sh --frente <ID>`; 2) confira que a linha `fora das fases` tem exatamente o `**total**` do segundo relatório, pago e nominal; 3) confira que as linhas de fase mais a `arredondamento` somam o `**total**` do `## Por fase`, e que ele é igual ao do `## Por modelo`; 4) rode o `--quadro`: sai `0` e o JSON traz `parcial: true`; 5) controle: troque a linha `total` por `arredondamento` (mesmo resultado) e depois por um nome comum (a feature volta às fases, sem `fora das fases`). Com o Verify Gate por comando do DEFINE (`unittest`, linhas 104-111): o `prova_script` do catálogo para este item é SQL de leitura do catálogo do Postgres (`forma: catalogo`) e não se adapta — a feature não tem banco (linha 100). A prova por comando equivalente é um caso em `tests/test_f41_s4_fase_reservada.py` com os cenários acima e a mesma inversão: só passa quando `fora das fases` = `**total**` da feature **e** parcelas + `arredondamento` = `**total**` **e** o `--quadro` sai `0` com `parcial: true`; um mutante — pular a feature de nome reservado no `## Por fase` e manter o `**total**` lido do `## Por modelo` — tem de derrubar esse caso pelo nome.

**Decisão:** aplicada (Roberto, 2026-12-06)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G12 — Conciliação com totais de controle | AT-025 (a marca ignorada vira linha em "Fora da conta", com a linha do trace e o nome, e nunca uma linha de fase com esse nome; Success Criteria, linhas 59-60: mesmo relatório que o trace sem a marca, mais a linha) e AT-026 (a feature vai inteira para `fora das fases`, com linha em "Fora da conta", sem somar nada ao resíduo nem ao `arredondamento`): a diferença vira pendência explícita, com teste do lado que falha. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento contábil; o `marca-fase.sh` passa a recusar mais nomes e o `custo-feature.sh` reescreve relatórios versionados no git (linhas 95-96). |
| G02 — Partidas dobradas no banco | Sem débito nem crédito contábil; a feature não tem banco (linha 100). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; o que o relatório deixa de contar fica dito em "Fora da conta" (AT-025, AT-026), e quem gravou o custo fica no commit (AT-027). |
| G05 — Log forense de segurança | Sem login nem leitura de dado de terceiro; nada sai do computador que já não saía (linhas 95-96). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear; marcas e relatórios ficam no histórico do git (AT-027). |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem; a fonte da divisão por fase (o trace) passa a ir para o git por nome com ou sem a fila (AT-027). |
| G10 — Importação idempotente | A fatia não cria importação nem reprocessamento novo: a marca reservada é ignorada a cada leitura do trace, sem acumular, e a regeneração repetida já é provada pelo AT-023 da s3, mantido pelo AT-028. |
| G11 — Regra com vigência e memória de cálculo | A fatia não muda regra de cálculo nem preço: só a atribuição de uma marca a uma fase; preço fica fora do escopo (linha 119). |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G16 — Certificado digital e segredos | A feature não guarda nem lê segredo nem certificado: as marcas têm só horário, feature, fase e contadores. |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; nomes de modelo são dado contado, o script não chama modelo (LLM Prompts = false, linha 135). |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. O AT-027 estende a todo projeto, com ou sem a fila de frentes, a ordem de commitar `sdd/traces/{F}.jsonl` — o horário de cada fase do trabalho de quem conduz a frente —, que fica permanente no git do projeto do aluno (público, se o repositório for público); o DEFINE não diz o que fazer se a pessoa pedir para tirar esse dado. |
| G15 — Backup com restauração testada | Não obrigatório nesta feature. O motivo do AT-027 é não perder as marcas (linhas 36-37), mas a prova é só o texto da `sdd-release` (`kind: test` sobre o SKILL.md): nenhum teste refaz o relatório por fase a partir do trace commitado, depois de apagada a pasta da frente. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: a única lacuna foi aplicada |

## Aplicado no DEFINE

- G09 → AT-026 reescrito: a feature de nome reservado vai inteira para `fora das fases` com exatamente o `**total**` dela (pago e nominal, `n/d` mantido), as fases mais a `arredondamento` fecham com o `**total**`, que é igual ao do `## Por modelo`, e o `--quadro` sai `0` com `parcial: true`.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
