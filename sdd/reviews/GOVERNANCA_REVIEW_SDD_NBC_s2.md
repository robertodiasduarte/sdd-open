# GOVERNANÇA: SDD_NBC_s2

CONTAMINAÇÃO: sim — veio junto, como contexto de fundo, o que o Roberto disse à sessão que conduz o Define (as respostas do Brainstorm: "guardar as duas, cada uma com a sua vigência", "aviso na revisão e decisão regra a regra", "conferência por script", as confirmações "sim", "confirmo" e "usar estas", e "siga o pipeline autonomo até o release"); a revisão foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_NBC_s2 | 2026-12-19 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-sdd-nbc-s2/sdd/features/DEFINE_SDD_NBC_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** lançamento / receita / regra contábil, pelo sentido — a feature mantém e entrega ao aluno as regras das NBC (receitas e passivos, instrumentos financeiros, ativos e outras; linha 158) com que a revisão julga o sistema contábil dele, e o aluno decide trazer, recusar ou adiar cada regra na base dele (linha 47, AT-006 a AT-008) · dado pessoal — `--quem` grava o nome de quem decidiu em `sdd/NBC_SEMENTE.md` (AT-007) e o repositório público não pode levar dado pessoal (Constraints linha 145). As palavras da lista não aparecem; em dúvida, não é N.A. — seguiu item a item.

**Cobertura:** 20 itens: 2 já cobertos · 2 lacunas · 15 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** cada `decidir` registra, além de quem e quando (UTC), a versão da regra antes e depois — o sha256 do arquivo do aluno que saiu e o da versão da semente que entrou, e o texto que saiu quando era uma versão que o aluno tinha mudado — e o motivo na recusa; sem isso, nada é gravado.

**Por quê:** a base NBC do aluno é a régua com que a revisão diz se o sistema contábil dele segue a norma; daqui a cinco anos, a pergunta do perito é "que regra valia na base quando este DEFINE foi aprovado, e quem a trocou?". O DEFINE já exige quem e quando (AT-007) e recusa a decisão sem eles ou sem motivo (AT-008), mas não diz o que a entrada do `log.md` e o registro em `sdd/NBC_SEMENTE.md` contêm: nenhum AT exige o antes e o depois. O caso que dói é o "você mudou esta regra" (AT-006, Clarifications linha 98): o `trazer` grava por cima da versão do aluno (AT-007, "gravar só o arquivo daquela regra"), e, se o projeto do aluno não fez commit, o texto dele some sem rastro. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** `nbc_review.py decidir` grava uma decisão sem o id da regra, quem decidiu, quando (UTC), o sha256 da versão da base do aluno antes e o da versão da semente depois (e, na recusa, o motivo), ou um `trazer` sobre regra que o aluno mudou não guarda no `log.md` o texto que saiu, **then** the system **shall** recusar a decisão sem gravar nenhum arquivo, e o registro gravado **shall** trazer esses campos.

**Como provar:** `prova_manual` adaptado: 1) num projeto de teste com a base NBC instalada, altere à mão o texto de uma regra que a semente mudou; 2) rode `nbc_review.py decidir <raiz> <regra> trazer --quem <nome> --quando <UTC>`; 3) confira 1 entrada no `log.md` da base com quem, quando (UTC), sha256 antes e depois e o texto que saiu, e o mesmo registro em `sdd/NBC_SEMENTE.md`; 4) recuse outra regra sem motivo e sem `--quando`; 5) as duas tentativas são recusadas e o sha256 de `sdd/` fica igual. O `prova_script` do catálogo é SQL contra a tabela de trilha e não se adapta: o DEFINE não tem banco de dados; a metade negativa (passos 4 e 5) e a conferência dos campos (passo 3) cabem como casos em `tests/test_f79_nbc_s2.py`, que o `cmd` do Verify Gate já roda.

**Decisão:** pendente

### G10 — Importação idempotente · severidade alta

**O que muda no app:** repetir `decidir … trazer` (ou `recusar`, `adiar`) da mesma versão de uma regra já decidida não grava nada de novo — nem 2ª entrada no `log.md`, nem 2ª linha no `index.md`, nem 2º registro em `sdd/NBC_SEMENTE.md` — e diz que essa versão já foi decidida.

**Por quê:** o DEFINE garante a repetição sem efeito em dois pontos — o `instalar` com base já instalada não toca em `sdd/kb/` (AT-011) e o robô atualiza a issue do mês em vez de abrir outra (AT-004) —, mas não no `decidir`. O AT-008 recusa "regra que a semente não oferece", e isso só cobre a repetição se "não oferece" quer dizer "fora da lista do `novidades`"; lido como "id que não existe na semente", a 2ª chamada passa e grava de novo. Duas entradas "trazida" com datas diferentes para a mesma versão tornam o histórico da base ambíguo diante de quem o reconstrói. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** `nbc_review.py decidir` recebe uma regra cuja versão da semente já tem decisão registrada em `sdd/NBC_SEMENTE.md` (trazida, ou recusada com o mesmo texto), **then** the system **shall** sair sem gravar nenhum arquivo, dizendo que essa versão já foi decidida (sha256 de `sdd/` igual antes e depois); a adiada pode ser decidida de novo.

**Como provar:** `prova_manual` adaptado: 1) num projeto de teste, rode `decidir <raiz> <regra> trazer --quem <nome> --quando <UTC>`; 2) anote o número de entradas do `log.md`, de linhas do `index.md` e de registros em `sdd/NBC_SEMENTE.md`; 3) rode o mesmo comando de novo; 4) as contagens não mudam, o sha256 de `sdd/` fica igual e a saída diz que a versão já foi decidida. O `prova_script` do catálogo é SQL com UNIQUE na chave natural e não se adapta: o DEFINE não tem banco de dados; os passos 3 e 4 cabem como caso em `tests/test_f79_nbc_s2.py`, que o `cmd` do Verify Gate já roda.

**Decisão:** pendente

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G12 — Conciliação com totais de controle | AT-001 (cada fonte do catálogo sai em exatamente uma classe: igual, mudou ou não conferida), AT-003 (Unwanted: falha de acesso ou lista sem código vira "não conferida" com o motivo, nunca "mudou" nem "nova", e nada em `sdd/kb/` muda) e AT-004 (havendo bloco "não conferida", o aviso abre a issue do mês): a diferença vira pendência explícita e o robô não ajusta nada sozinho (Out of Scope linha 133) |
| G16 — Certificado digital e segredos | AT-004 (workflow sem segredo além do `GITHUB_TOKEN`, `permissions` exatamente `contents: read` e `issues: write`, sem IA) e Success Criteria linha 57; acesso ao CFC só leitura pública, sem login (Constraints linha 144) |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Não há lançamento: a feature compara arquivos de fonte, abre um aviso e copia regras da semente para a base do aluno; a regra substituída não se apaga, fecha pela vigência (AT-005) |
| G02 — Partidas dobradas no banco | Não há lançamento, débito nem crédito; não há banco de dados |
| G03 — Fechamento de período | Não há competência nem lançamento; a vigência das regras não é período contábil |
| G05 — Log forense de segurança | Não há login, leitura de dado sensível, exportação nem certificado: o robô só lê páginas públicas do CFC e os verbos do aluno rodam no projeto dele |
| G06 — Prova de que o log não foi editado | Não há trilha em banco que um administrador edite; o `log.md`, o `index.md` e `sdd/NBC_SEMENTE.md` vivem no git do projeto do aluno |
| G07 — Segregação de funções | Não há lançamento a aprovar nem alçada: cada aluno decide sobre a própria base; a separação "o robô avisa, o autor decide" está no AT-004 e no Out of Scope (linha 133) |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento; o SHA-256 das fontes no catálogo é só lido nesta fatia (AT-003: sha256 de `sdd/kb/` igual antes e depois), e a troca do SHA de PDF republicado é da atualização pedida, fora do escopo (Clarifications linha 97, Out of Scope linha 132) |
| G09 — Aritmética exata | Não há valor monetário nem rateio: os scripts comparam hashes, datas de vigência e códigos de norma |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; além disso, cada base vive no projeto do próprio aluno |
| G14 — Retenção × proteção de dados | O único dado pessoal é o `--quem` gravado no projeto do próprio aluno, sem registro contábil sob guarda legal; fixtures e BUILD_REPORT sem dado pessoal (Constraints linha 145) |
| G15 — Backup com restauração testada | Não há banco de dados; a base mãe e a do aluno vivem em git (guarda do padrão) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não; a conferência é sem IA (AT-004) e `LLM Prompts: false` (linha 160) |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature: na base mãe a vigência está coberta (AT-005 reprova substituída inexistente e `ate` que não é a véspera do `de` da nova, também sobre a base real), mas na base do aluno nada confere: `trazer` grava "só o arquivo daquela regra" (AT-007), e trazer a regra nova sem o fechamento da antiga (ou recusar só o fechamento) deixa duas regras valendo na mesma data — `vigencias` não roda na base do aluno |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: as 2 lacunas foram aplicadas |

## Aplicado no DEFINE

| Lacuna | AT novo | AT reescrito (antes → depois) | Clarity Score antes → depois |
|---|---|---|---|
| G04 | — | AT-007: "registrar a decisão em `sdd/NBC_SEMENTE.md`" → registra quem, quando, a decisão, o sha256 antes e depois e o texto que saiu, se o aluno a tinha mudado; trazer uma regra com `substitui` traz as duas (fecha também a 2ª camada) | 15/15 → 15/15 |
| G10 | AT-012 | AT-008: "regra que a semente não oferece" → "regra fora da lista do `novidades`" | 15/15 → 15/15 |

Decidido pelo agente, pela recomendação, sob a instrução do Roberto de seguir o pipeline sem parar (2026-12-19).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
