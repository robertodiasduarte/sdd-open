# GOVERNANÇA: F41_CUSTO_DA_FRENTE

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F41_CUSTO_DA_FRENTE | 2026-12-04 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f41-custo-da-frente/sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dinheiro / valor — custo em US$ pago e nominal, somado por feature, por modelo e na frente, "centavo a centavo (decimal exato, 4 casas)" (linhas 56-57, 70; AT-001, AT-002, AT-004, linhas 82-85) · preço — tabela de preço por modelo do projeto em `sdd/precos/`, copiada da página oficial, e modelo sem preço virando aviso (linhas 4-6, 31-34, 58-59, 72, 111-113; AT-006, AT-007, linhas 87-88) · dado pessoal, pelo sentido — o script lê os registros locais das sessões do usuário e a pasta dele (`~/.claude/projects/…`, `--dir-sessoes`), com a regra de só sair número e nenhum caminho (linhas 35-36, 116-117, 126-127, 175; AT-009, linha 90). Nenhum gatilho de lançamento, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 2 lacunas · 16 N.A. · 2 na 2ª camada

## Lacunas

### G09 — Aritmética exata · severidade alta

**O que muda no app:** todo custo que o relatório reparte ou soma (sub-linha `↳ modelo` dentro da linha da fase, linha por modelo e total do `CUSTO_FRENTE`) passa a seguir uma regra escrita de arredondamento e do resíduo — quando as parcelas arredondadas não fecham com a linha, a diferença aparece numa linha própria, nunca some — e a célula `<0.000001` dos relatórios tem tratamento escrito, nunca vira zero nem derruba a soma.

**Por quê:** o `custo-feature.sh` já calcula em `Decimal`, mas grava cada célula arredondada uma a uma (`numero()`, `sdd/bin/custo-feature.sh` l.310-315: 4 casas; 6 casas abaixo de 0,0001; o texto `<0.000001` abaixo de 0,000001). O AT-004 exige que as sub-linhas por modelo "somem a linha", e o AT-001 soma relatórios já arredondados; com arredondamento parcela a parcela isso não fecha sempre: dois modelos de 0,10005 cada numa fase dão a linha 0,2001, mas cada sub-linha sai 0,1000 (arredondamento bancário, o padrão do `Decimal`), e a soma das sub-linhas fica 0,2000. No `CUSTO_FRENTE`, o total da frente (soma dos totais das features) e a soma das linhas por modelo (soma das sub-linhas) podem divergir 0,0001 por feature. A Success Criterion "bate centavo a centavo com a soma manual" não diz qual soma manual manda, e a célula `<0.000001` não é número: lida como zero, viola a regra "nunca zero" do próprio relatório (linha 3 do `CUSTO_F42`); lida como erro, quebra o somador. Sem a regra escrita, o Build escolhe uma por acaso, a fixture com valores redondos passa e o primeiro relatório real mostra parcelas que não fecham com o total. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** as sub-linhas `↳ modelo` de uma linha, ou as linhas por modelo do `CUSTO_FRENTE_<ID>.md`, depois de arredondadas para a escrita, não somam o valor arredondado da linha ou do total, **then** the system **shall** recusar fechar a diferença em silêncio: calcular em decimal exato sem arredondar antes da escrita, arredondar uma só vez por célula pela regra escrita (casas e modo) e mostrar o resíduo numa linha explícita de arredondamento, de modo que parcelas + resíduo = total; e **shall** tratar a célula `<0.000001` por regra escrita (nunca como zero, nunca como erro de leitura).

**Como provar:** `prova_manual` adaptado: 1) monte um registro de sessão fixture em que dois modelos caem na mesma fase com custo de 0,10005 cada e rode `custo-feature.sh <FEATURE>`: as duas sub-linhas `↳ modelo` mais a linha de resíduo somam exatamente a linha da fase (0,2001), e o modo de arredondamento é o da regra escrita; 2) monte 3 `CUSTO_<FEATURE>.md` fixture cujos totais e sub-linhas arredondaram para lados opostos e rode `--frente <ID>`: a soma das linhas por modelo mais o resíduo é igual ao total da frente, e o total é igual à soma manual dos totais das features; 3) ponha num desses relatórios uma célula `<0.000001`: o `CUSTO_FRENTE` sai com o tratamento escrito, nunca com 0 no lugar dela e nunca com exit ≠ 0; 4) controle: fixtures com valores que arredondam limpo fecham sem linha de resíduo (sem ele, um somador que sempre escreve resíduo passaria nos passos 1 a 3). Com o Verify Gate por comando do DEFINE (`unittest`): o `prova_script` do catálogo para este item é SQL de leitura do catálogo do Postgres (`forma: catalogo`) e não se adapta — a feature não tem banco (Desempenho, linha 130; IaC None, linha 190). A prova por comando equivalente é um caso em `tests/test_f41_custo_da_frente.py` com os 4 cenários acima e a mesma inversão: o caso só passa quando parcelas + resíduo = total nos cenários 1 e 2, `<0.000001` não vira 0 no 3 **e** não há linha de resíduo no 4; um mutante — arredondar cada sub-linha e copiar o total sem resíduo — tem de derrubar esse caso pelo nome.

**Decisão:** aplicar (Roberto, 2026-12-04)

### G10 — Importação idempotente · severidade alta

**O que muda no app:** rodar o `--frente <ID> --ficha` de novo sobre a mesma ficha (o normal: a release roda em cada fatia) substitui a linha de custo da frente no Diagnóstico, nunca acrescenta uma segunda; e uma feature que aparece repetida na linha `features:` da fila entra uma vez só no total.

**Por quê:** o SHOULD da linha 64 manda a sdd-release gravar o `CUSTO_FRENTE` e a linha da ficha "no encerramento de cada fatia" — uma frente como a F36, com 6 features na fila (linha 28), roda o `--ficha` até 6 vezes sobre a mesma ficha. O AT-010 diz que o `--ficha` "escreve a linha só no Diagnóstico" e que a ficha continua passando no `--checar`, mas não diz o que acontece quando a linha já existe: se o Build acrescentar, a ficha acumula totais parciais de datas diferentes, e quem lê soma duas vezes ou lê o velho. O AT-001 lê as features da fila sem dizer o que faz com um ID repetido; contado duas vezes, o total da frente dobra aquela feature sem aviso. Reprocessar a mesma entrada tem de deixar o mesmo resultado. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o `custo-feature.sh --frente <ID> --ficha <arquivo>` roda numa ficha que já tem a linha de custo da frente, ou a linha `features:` da frente repete um ID, **then** the system **shall** recusar duplicar: substituir a linha existente (a ficha fica com exatamente 1 linha de custo da frente no Diagnóstico) e contar cada feature uma vez só, com o mesmo total que a lista sem repetição.

**Como provar:** `prova_manual` adaptado: 1) numa fila e numa ficha fixture, rode `--frente <ID> --ficha <cópia>`: o Diagnóstico tem 1 linha de custo da frente; 2) rode de novo com os mesmos relatórios: continua 1 linha, com o mesmo total, e o `CUSTO_FRENTE_<ID>.md` só difere na linha "Gerado em"; 3) acrescente o relatório de mais uma feature e rode de novo: continua 1 linha, agora com o total novo; 4) repita um ID na linha `features:` da fila fixture: o total é igual ao da lista sem repetição; 5) `roadmap.sh ficha --checar` passa na ficha final. Com o Verify Gate por comando do DEFINE (`unittest`): o `prova_script` do catálogo para este item é SQL negativo sobre UNIQUE em tabela e não se adapta — a feature não tem banco (linhas 130, 190). A prova por comando equivalente é um caso em `tests/test_f41_custo_da_frente.py` com a mesma inversão: só passa quando, depois de 2 rodadas, a contagem de linhas de custo da frente no Diagnóstico é exatamente 1 **e** o total com ID repetido é igual ao sem repetição; um mutante — trocar "substituir a linha" por "acrescentar a linha" — tem de derrubar esse caso pelo nome.

**Decisão:** aplicar (Roberto, 2026-12-04)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento contábil; grava relatórios de custo em `sdd/reports/`, versionados no git, e uma linha na ficha pelo `roadmap-gravar.sh`. |
| G02 — Partidas dobradas no banco | Sem débito nem crédito contábil; a feature não tem banco (linha 130). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar; o relatório de cada feature já é gravado uma vez, na release dela. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; quem mudou a tabela de preços e quando fica no histórico do git, e cada linha de preço leva URL e data de conferência (AT-006, linha 177). |
| G05 — Log forense de segurança | O Open não tem login nem leitura de dado sensível de cliente a registrar; o leitor só devolve números das sessões locais e não imprime a pasta (AT-009, linha 175). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear; os relatórios ficam no histórico do git. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem; cada linha do `CUSTO_FRENTE` vem de um `CUSTO_<FEATURE>.md` versionado, e cada preço traz a URL oficial e a data (AT-006). |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A feature não guarda dado pessoal: só números saem do leitor e do relatório, sem texto de sessão nem caminho do usuário (linha 175; AT-009; S17, linha 127), e fixtures inventadas em vez de dado do privado (linha 180). |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; os relatórios e a tabela de preços estão no git. |
| G16 — Certificado digital e segredos | A feature não guarda nem lê segredo nem certificado: as tabelas de preço são públicas (S10, linha 128). |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; os nomes de modelo são dado contado, o script não chama modelo (LLM Prompts = false, linha 192). |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature. O preço muda e a tabela só guarda a data de conferência; o `CUSTO_<FEATURE>.md` não grava qual preço (nem de que data) usou em cada linha. O `CUSTO_FRENTE` soma os relatórios gravados em vez de recalcular (linhas 105-106), o que preserva o valor da época, mas não reproduz o cálculo. |
| G12 — Conciliação com totais de controle | Não obrigatório nesta feature. A lista das features sem relatório e o `x + n/d` (AT-002) já são pendência explícita; falta exigir que o total da frente e a soma das linhas por modelo sejam conferidos um contra o outro, parte que a lacuna G09 cobre pelo resíduo. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: G09 e G10 aplicadas |

## Aplicado no DEFINE

- G09 → AT-004 (sub-linha `↳ arredondamento` quando as parcelas arredondadas não fecham com a linha; `<0.000001` nunca vira zero) e AT-001 (o total da frente fecha com a soma das linhas por modelo, arredondamento incluído). Prova: teste em `tests/test_f41_custo_da_frente.py` (o `prova_script` do catálogo é SQL e a feature não tem banco).
- G10 → AT-010 (o `--ficha` substitui a linha de custo: sempre 1 no Diagnóstico) e AT-001 (feature repetida na fila conta uma vez). Prova: teste que roda o `--ficha` duas vezes e uma fila com ID repetido.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
