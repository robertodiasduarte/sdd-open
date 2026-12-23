# GOVERNANÇA: SDD_RTC_s4

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo as mensagens do Roberto à sessão coordenadora (o pedido de retomada da s4 com as pendências e os landmines, a premissa "base padrão que cada aluno customiza" e o "sigo as recomendações"); a revisão abaixo foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_RTC_s4 | 2026-12-22 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_SDD_RTC_s4.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo (pelo sentido) — a base RTC padrão da reforma tributária do consumo, que o aluno contador personaliza com a interpretação dele e atualiza regra a regra (linhas 3–6, 24–27; AT-002 com norma e vigência da regra e data de vigência da tabela; AT-005 com a interpretação adotada; linha 161, citação RTC com data-base) · nota fiscal / documento fiscal — a base `rtc-documentos-fiscais` e a regra da emissão da NFS-e pelo Emissor Nacional (linhas 28–29 e 50; AT-009)

**Cobertura:** 20 itens: 3 já cobertos · 2 lacunas · 14 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** toda decisão do aluno sobre uma família do `alcance.json` ou uma tabela — inclusive o `trazer` — deixa 1 linha em `sdd/RTC_SEMENTE.md` com quando (UTC), quem, o item, a impressão digital (sha256) da semente, a de antes e a de depois e o motivo, sem reescrever as linhas anteriores; e o `trazer` que deixa vencida uma interpretação adotada diz isso na linha.

**Por quê:** a base do aluno é o fundamento das revisões tributárias que ele assina; daqui a cinco anos, quem reconstrói por que uma família passou a valer só para certos regimes ou por que uma tabela de vigência mudou precisa de quem decidiu, quando, o que havia antes e o que entrou. O DEFINE pede "o registro das decisões em `sdd/RTC_SEMENTE.md`" (linha 46), mas o AT-003 manda o `trazer` de família e de tabela só ao `log.md` (`ingerir`) e ao `index.md`; a linha no registro é exigida só para `recusar` e `adiar`, e o texto anterior só é guardado quando o aluno o tinha mudado (AT-004). Para as regras, a trilha completa vem do motor (AT-010, "como a NBC trata"); para famílias e tabelas, que são novas no motor, nenhum AT diz que quem, quando, antes e depois ficam gravados, nem que o `trazer` interrompido e retomado não perde a linha (o AT-010 cobre a retomada só das regras). Sem isso, o `trazer` de família altera a base sem deixar o "antes" nem o autor no registro que a própria skill lê para saber o que já foi decidido. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** `decidir` grava uma família no `alcance.json`, uma tabela ou uma regra na base do aluno sem gravar, na mesma operação, a linha em `sdd/RTC_SEMENTE.md` com quando (UTC), quem, o item, o sha256 da semente, o de antes e o de depois e o motivo (obrigatório na recusa) — ou altera uma linha anterior desse registro —, **then** the system **shall** recusar sem gravar nada (sha256 de todos os arquivos igual) e dizer o que corrigir.

**Como provar:** `prova_manual` adaptada — 1) numa cópia de teste do projeto, rode `rtc_review.py decidir` trazendo uma família do `alcance.json` e uma tabela; 2) confira, para cada uma, 1 linha nova em `sdd/RTC_SEMENTE.md` com quando (UTC), quem, o item (prefixo ou arquivo), o sha256 da semente, o de antes e o de depois, e as linhas anteriores do registro idênticas; 3) traga uma regra com interpretação adotada válida na `rtc-proprio` e confira que a linha diz que ela ficou vencida (a `rtc-proprio` com o mesmo sha256); 4) deixe o `sdd/RTC_SEMENTE.md` sem permissão de escrita e tente trazer outra família; 5) é recusado: o `alcance.json` e o `log.md` com o mesmo sha256. O `prova_script` do catálogo (SQL para Postgres) não se aplica: a feature não tem banco de dados (Technical Context: IaC None, só arquivos de texto e Python); a metade negativa (passos 4 e 5) cabe como caso com fixture em `tests/test_f87_rtc_s4.py`, que o `cmd` do Verify Gate já roda.

**Decisão:** aplicada — AT-003 reescrito e AT-011 (Roberto Dias Duarte, 2026-12-23)

### G07 — Segregação de funções · severidade alta

**O que muda no app:** a edição de conteúdo da base padrão não se registra como revisão do profissional: o Ingerir grava `ingerir` e põe o arquivo em "Alterado desde a última revisão", e só a revisão do profissional, registrada à parte com nome e data, tira o arquivo dessa lista ou grava `revisar`.

**Por quê:** quem altera o conteúdo de uma base fiscal não pode ser também quem atesta que ela foi revisada; é a mesma separação entre quem lança e quem aprova. O DEFINE nasce de um caso em que isso falhou: uma edição de conteúdo da `rtc-documentos-fiscais` foi registrada como revisão do profissional (linhas 28–29). A s4 corrige esse caso uma vez, por acréscimo (AT-009), e escreve o procedimento da atualização da base mãe (AT-008), mas o AT-008 é conferido como texto e o AT-009 pede que o `validate_kb.py` passe só "avisando" o arquivo alterado: nenhum AT recusa que a próxima atualização pelo procedimento grave `revisar`, ou limpe "Alterado desde a última revisão", na mesma operação que editou o conteúdo. Como a atualização da base padrão é o que chega a todos os alunos pelo `novidades`, uma edição que se passa por revisada chega a eles como conteúdo revisado. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** uma atualização da base padrão pelo Ingerir (procedimento "Atualização da base mãe" do AT-008) grava no `log.md` uma entrada `revisar`, ou tira um arquivo de "Alterado desde a última revisão" no `index.md`, sem uma revisão do profissional registrada à parte (nome e data), **then** the system **shall** reprovar (o `validate_kb.py` ou o teste da fatia sai com erro) e dizer que edição de conteúdo se registra como `ingerir`.

**Como provar:** `prova_manual` adaptada — 1) numa cópia de teste da base padrão, ingira pela `/sdd-kb` a mudança do texto de uma regra; 2) confira a entrada `ingerir` no `log.md` e a regra em "Alterado desde a última revisão" no `index.md`; 3) na mesma atualização, grave uma entrada `revisar` dessa regra (ou tire a regra da lista) sem a revisão do profissional com nome e data; 4) é recusado: a validação sai com erro; 5) só com a revisão do profissional registrada à parte, com nome e data, a regra sai da lista e a validação passa. O `prova_script` do catálogo (SQL para Postgres) não se aplica: a feature não tem banco de dados (Technical Context: IaC None); a recusa do passo 4 cabe como caso com fixture em `tests/test_f87_rtc_s4.py`, que o `cmd` do Verify Gate já roda.

**Decisão:** aplicada — AT-012 e a linha `revisado por` no AT-008 (Roberto Dias Duarte, 2026-12-23)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G06 — Prova de que o log não foi editado | No que esta fatia grava no repositório do Open: o AT-009 exige que todas as linhas anteriores do `log.md` da `rtc-documentos-fiscais` fiquem idênticas às da main (editar 1 linha reprova o teste), e o padrão do projeto põe a âncora fora do sistema (histórico público do git, tags e Releases). A parte do registro do aluno (`sdd/RTC_SEMENTE.md`, linhas anteriores idênticas) está na lacuna G04 |
| G10 — Importação idempotente | AT-006: `decidir` de item que não está na lista das novidades e `alcance.json` com prefixo repetido são recusados sem gravar (sha256 igual), então trazer de novo a mesma família ou tabela não duplica entrada nem linha de log; AT-004: item recusado com o mesmo texto não volta; AT-010: retomada do `trazer` interrompido e `decidir` concorrente, nas regras, como na NBC |
| G12 — Conciliação com totais de controle | Toda diferença entre a semente e a base do aluno vira ficha ou contagem, nunca ajuste silencioso: AT-001 (contagem por base, "a base não foi alterada", sha256 de todos os arquivos igual), AT-002 (uma ficha por item, contagem dos demais, nada gravado), AT-004 (texto que o aluno mudou nunca é trocado sem aviso e sem guarda), AT-003 (`adiar` registra e o item volta) |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: compara e copia regras, famílias e tabelas de uma base de conhecimento; o análogo — o log corrigido só por acréscimo — está no AT-009 |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados (Technical Context: IaC None, só arquivos de texto e Python) |
| G03 — Fechamento de período | Não há competência contábil a fechar; vigência é atributo da regra e da tabela, não período de escrituração |
| G05 — Log forense de segurança | Não há sistema no ar, login, leitura de dado sensível nem exportação: são scripts locais, só biblioteca padrão e sem rede (linha 158) |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento de origem; a citação das regras e o catálogo de fontes não mudam nesta fatia; o análogo — sha256 de cada versão publicada de regra, família e tabela — está no AT-007 |
| G09 — Aritmética exata | Não há valor monetário, cálculo nem rateio: as tabelas são copiadas como arquivo, sem conta |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; o análogo — a `rtc-proprio` do aluno nunca gravada e caminho fora das 2 bases recusado — está no AT-005 e no AT-006 |
| G14 — Retenção × proteção de dados | A feature não cria cadastro nem guarda dado de pessoa sob obrigação legal; o nome de quem decide é parte da trilha (G04) |
| G15 — Backup com restauração testada | Não há banco de dados; os arquivos vivem no repositório do projeto, e o texto que o aluno mudou é guardado antes da troca (AT-004) |
| G16 — Certificado digital e segredos | Não há certificado nem segredo: só biblioteca padrão, sem rede, e nenhum script chama modelo (linhas 158 e 175) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e `novidades` e `decidir` são determinísticos (linha 175); o análogo — nada entra na base sem a decisão do aluno, item a item, nunca "trazer todas" — está no AT-003 e na linha 162 |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; nenhuma IA sugere lançamento nesta feature |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; nenhuma IA sugere lançamento nesta feature |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período. "A skill recomenda, o contador decide" está na linha 162 |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature: a ficha mostra a vigência da regra e a data de vigência da tabela (AT-002), mas a semente guarda só o sha256 de cada versão publicada (AT-007) e o `trazer` de item não mudado pelo aluno não guarda o texto anterior (AT-004 guarda só o que o aluno mudou); revisar de novo um DEFINE antigo com a base como estava depende do histórico do git do projeto do aluno |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: as 2 lacunas foram aplicadas |

## Aplicado no DEFINE

| Item | No DEFINE |
|---|---|
| G04 | AT-003 reescrito (toda decisão de regra, família ou tabela, inclusive o `trazer`, acrescenta 1 linha em `sdd/RTC_SEMENTE.md` com quando, quem, item, base, semente, antes, depois e motivo; a interpretação vencida vai na linha) e AT-011 (sem a linha, nada é gravado; a retomada grava uma vez só); critério de sucesso novo |
| G07 | AT-012 (teste da fatia reprova `revisar` sem `revisado por` e arquivo tirado de "Alterado desde a última revisão" sem revisão; as 2 bases do Open passam) e o AT-008 (o procedimento manda a revisão do profissional numa entrada `revisar` à parte) |

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
