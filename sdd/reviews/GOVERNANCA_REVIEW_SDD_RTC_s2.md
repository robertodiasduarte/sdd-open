# GOVERNANÇA: SDD_RTC_s2

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo a mensagem do Roberto à sessão coordenadora (o que a s2 entrega, as decisões do Brainstorm, os landmines e a ordem com a F79 s2); a revisão abaixo foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_RTC_s2 | 2026-12-20 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_SDD_RTC_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo — a skill julga os requisitos do DEFINE do aluno contra a reforma tributária do consumo (CBS, IBS, IS), cita regra com data-base e grava a interpretação que o contador adota quando as fontes divergem (linhas 3–5, 24–27, 50; AT-005 a AT-008) · nota fiscal / documento fiscal — o escopo traz os documentos {nfe, nfce, nfse, cte, bpe, nenhum} e o funil filtra pela base `rtc-documentos-fiscais` (AT-004, AT-005, AT-011) · dado pessoal (pelo sentido) — o revisor de IA lê o DEFINE inteiro do aluno e a `rtc-proprio` é conteúdo do escritório (Constraints linha 170); o gabarito reusa os 10 casos da NBC, DEFINEs reais (AT-012)

**Cobertura:** 20 itens: 0 já cobertos · 2 lacunas · 17 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** a interpretação adotada gravada na `sdd/kb/rtc-proprio` passa a trazer quem escolheu a leitura, quando (UTC), o motivo da escolha e o caminho do relatório em que ela foi feita; escolha sem motivo não é gravada, e interpretação sem esses campos não dispensa o achado de conflito nas revisões seguintes.

**Por quê:** a interpretação adotada é a decisão de maior peso desta fatia: é o contador escolhendo entre duas fontes em conflito, e ela é reusada em toda revisão seguinte, em que o `conferir` **dispensa** o achado de conflito (AT-008, linha 80; Clarifications linhas 110–113). A partir daí o relatório novo não mostra mais o conflito, e o único registro da escolha é a linha da `rtc-proprio` — que o AT-008 define só com leitura, regra, data-base e sha256 da regra: sem quem, sem quando e sem por quê. O AT-009 (linha 81) cobre bem a trilha da decisão **dentro do relatório** (quem, data e hora UTC, motivo na recusa e no adiamento, com fixture negativa), mas não a escolha de leitura num conflito, que não é aplicar · recusar · adiar e não tem motivo exigido; e a premissa tributária que o "aplicar" grava no DEFINE leva leitura, regra e data-base, mas não o caminho do relatório (a linha de pendência do adiamento leva). Daqui a cinco anos, diante de um fiscal, a pergunta é "por que o sistema trata este crédito pela leitura X, se a nota técnica dizia Y?" — e a resposta tem de sair da própria `rtc-proprio`, não da memória de quem rodou a revisão. Como a `rtc-proprio` é um arquivo de texto que o aluno pode editar à mão, o vínculo com o relatório de origem é também o que permite conferir que a leitura gravada é a que foi decidida; o histórico do git do projeto do aluno registra a edição posterior. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o aluno escolhe uma leitura num achado de conflito sem dar motivo, ou uma interpretação adotada em `sdd/kb/rtc-proprio` não traz quem escolheu, data e hora em UTC, o motivo e o caminho do relatório em que a escolha foi feita, ou a premissa tributária gravada no DEFINE não traz o caminho do relatório, **then** the system **shall** não gravar a escolha e repetir a pergunta pedindo o motivo, `funil` **shall** tratar a interpretação incompleta como não válida (o conflito volta a exigir o achado do AT-007) e `conferir` **shall** reprovar citando a interpretação ou a premissa (fixture negativa).

**Como provar:** `prova_manual` adaptado: 1) rode a revisão num DEFINE de teste com um AT que cita regra com `conflito_com` e escolha uma leitura dando o motivo; 2) confira em `sdd/kb/rtc-proprio` 1 interpretação adotada nova com quem, quando (UTC), leitura, regra, data-base, sha256 da regra, motivo, o caminho do relatório e, se houver, a interpretação vencida que ela substitui (o antes e o depois); 3) tente escolher a leitura de outro conflito sem motivo: a escolha não é gravada e a pergunta se repete; 4) numa cópia de teste, apague à mão o quem ou o motivo de uma interpretação adotada e rode `funil` e `conferir` sobre um relatório sem o achado de conflito; 5) o `funil` não traz a interpretação como válida e o `conferir` reprova citando a interpretação. O `prova_script` do catálogo é SQL contra a tabela de trilha e não se adapta: o DEFINE não tem banco de dados (Technical Context linhas 181–182: só arquivos de texto e Python, sem chamada de modelo); a metade negativa (passos 3 a 5) cabe como fixture em `tests/test_f87_rtc_review.py`, que o `cmd` do Verify Gate já roda, ao lado das fixtures do AT-008 e do AT-009.

**Decisão:** aplicar · **Quem:** Roberto Dias Duarte · **Quando:** 2026-12-20T17:13Z · **Motivo:** —

### G10 — Importação idempotente · severidade alta

**O que muda no app:** para a mesma regra na mesma versão (mesmo sha256) existe no máximo uma interpretação adotada válida na `rtc-proprio`; uma segunda escolha para a mesma chave não é gravada em duplicidade, e trocar de leitura sem a regra mudar é uma decisão nova, com motivo, que marca a anterior como substituída sem apagá-la.

**Por quê:** a gravação da `instalar` está coberta — o AT-003 (linha 75) exige sha256 igual em `sdd/kb/` na 2ª instalação, com teste, e o AT-001 (linha 73) exige o gerador idempotente. A gravação na `rtc-proprio` não: o achado é por AT (AT-007), e a interpretação é por regra, válida para o projeto inteiro (AT-008). Um DEFINE com dois ATs que citam a mesma regra em conflito gera dois achados na mesma revisão; rodar a revisão de novo antes de a interpretação valer gera outro. Nada no DEFINE impede que duas interpretações válidas, com leituras diferentes, fiquem gravadas para a mesma regra e o mesmo sha256 — e aí o funil traz duas leituras "adotadas" e o `conferir` dispensa o conflito com qualquer uma delas. A chave natural da interpretação é (id da regra, sha256 da versão), como a chave de acesso é a da nota. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** a escolha de uma leitura grava, ou `sdd/kb/rtc-proprio` já contém, uma segunda interpretação adotada válida para a mesma regra e o mesmo sha256, **then** the system **shall** não gravar a segunda (a troca de leitura só por decisão nova com motivo, que marca a anterior como substituída), e `funil` e `conferir` **shall** reprovar citando a regra e as duas interpretações (fixture negativa).

**Como provar:** `prova_manual` adaptado: 1) rode a revisão num DEFINE de teste com dois ATs que citam a mesma regra com `conflito_com` e escolha a leitura no primeiro achado; 2) anote quantas interpretações adotadas válidas a `rtc-proprio` tem para essa regra (1); 3) escolha a outra leitura no segundo achado e rode a revisão de novo sobre o mesmo DEFINE; 4) a contagem de interpretações válidas para a regra continua 1 (a segunda escolha é recusada, ou a anterior aparece substituída com motivo, nunca as duas válidas), e numa cópia de teste com duas válidas à mão o `funil` e o `conferir` reprovam citando a regra. O `prova_script` do catálogo é SQL com UNIQUE na chave natural e não se adapta: o DEFINE não tem banco de dados; a metade negativa (passo 4) cabe como fixture em `tests/test_f87_rtc_review.py`, que o `cmd` do Verify Gate já roda.

**Decisão:** aplicar · **Quem:** Roberto Dias Duarte · **Quando:** 2026-12-20T17:13Z · **Motivo:** —

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | nenhum item inteiro nesta feature: a parte coberta de G04 (decisão no relatório, AT-009) e de G10 (`instalar` e gerador, AT-003 e AT-001) está descrita em cada lacuna |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: lê o DEFINE, o escopo e as bases, grava um relatório, a `rtc-proprio` e, por decisão do aluno, linhas no DEFINE |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados (Technical Context linha 181) |
| G03 — Fechamento de período | O "período" do escopo (AT-004) é o recorte de vigência do sistema revisado, não competência contábil; não há lançamento a travar |
| G05 — Log forense de segurança | Não há sistema no ar, login nem exportação: são scripts locais sem rede (Constraints linha 167). O revisor de IA lê o DEFINE inteiro, e a linha 170 diz que a skill avisa isso, mas sem AT que prove o aviso |
| G06 — Prova de que o log não foi editado | Não há log em banco que um administrador edite; relatório, DEFINE e `rtc-proprio` vivem no git do projeto do aluno |
| G07 — Segregação de funções | Não há lançamento a aprovar nem alçada; a separação "a skill recomenda, o contador decide" está na decisão achado a achado (AT-009) e o revisor é fresco, não o autor do DEFINE |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento de origem; o análogo — cada citação com a data-base da regra (AT-006) e a interpretação presa ao sha256 da versão da regra (AT-008) — já está no DEFINE |
| G09 — Aritmética exata | Não há valor monetário, cálculo nem rateio; calcular tributo está fora de escopo (linha 155); a conta de 60 dias (AT-010) é de datas |
| G12 — Conciliação com totais de controle | Não há conciliação nem lote financeiro; o análogo — regra sem alcance e regra da `rtc-proprio` entram no funil marcadas, nunca descartadas em silêncio (AT-005) — já está no DEFINE |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; a separação entre o conteúdo do escritório e o Open (`rtc-proprio` nunca na semente) já tem teste no AT-003 |
| G14 — Retenção × proteção de dados | Nenhum dado pessoal fica guardado sob obrigação legal: os 10 casos da NBC reusados no gabarito (AT-012) já entraram anonimizados pela F79; a `rtc-proprio` guarda interpretação, não dado de pessoa |
| G15 — Backup com restauração testada | Não há banco de dados; as bases, a `rtc-proprio` e os relatórios vivem no git do projeto do aluno |
| G16 — Certificado digital e segredos | Não há certificado nem segredo: Python sem rede e nenhum script chama modelo (Constraints linha 167, Technical Context linha 182) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e a IA desta feature sugere mudança de requisito, não lançamento; o análogo — nada vai ao DEFINE nem à `rtc-proprio` sem a decisão do aluno — está no AT-008 e no AT-009 |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; a IA não sugere lançamento (o relatório não registra modelo nem versão do brief do revisor) |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; a IA não sugere lançamento |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período. A frase "a skill recomenda; o contador decide e responde" está só em Constraints (linha 171), sem AT que a exija no relatório |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature: a vigência entra no funil com teste (AT-005) e cada citação leva a data-base (AT-006, AT-010), mas o relatório não guarda a memória — o escopo usado (período, regimes, documentos) e o sha256 de cada regra citada —; com as bases mudando quase todo mês, rodar de novo a revisão de um DEFINE antigo pode não reproduzir o mesmo relatório |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: as duas lacunas foram aplicadas |

## Aplicado no DEFINE

- G04 → AT-013 (If/Then): interpretação adotada só com quem, data e hora em UTC, motivo e caminho do relatório; premissa no DEFINE com o caminho do relatório; incompleta não vale; fixture negativa em `tests/test_f87_rtc_review.py`.
- G10 → AT-014 (If/Then): no máximo uma interpretação adotada válida por regra e sha256; troca só por decisão nova com motivo, que marca a anterior como substituída; fixture negativa em `tests/test_f87_rtc_review.py`.
- AT-008 não contradiz nenhuma das duas: fica como está (o AT-013 e o AT-014 restringem o que ele grava).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
