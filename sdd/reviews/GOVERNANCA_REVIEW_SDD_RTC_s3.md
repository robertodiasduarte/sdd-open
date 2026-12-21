# GOVERNANÇA: SDD_RTC_s3

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo as mensagens do Roberto à sessão coordenadora (o que a s3 entrega, as pendências da s2, os landmines e o "aceito todas"); a revisão abaixo foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_RTC_s3 | 2026-12-21 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_SDD_RTC_s3.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo (pelo sentido) — as revisões disparadas julgam o DEFINE do aluno contra a reforma tributária do consumo, e a decisão do contador vira premissa ou pendência no DEFINE (linhas 3–5, 23–25; AT-002, AT-008) · lançamento e saldo (pelo sentido) — a revisão NBC confere regra contábil, e o contador decide cada achado (linhas 4–5, 44; AT-003, AT-007, AT-008) · nota fiscal / documento fiscal — a base `rtc-documentos-fiscais` (linha 166)

**Cobertura:** 20 itens: 0 já cobertos · 1 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** decisão do contador já gravada não some: revisar de novo o mesmo DEFINE, ou trocar uma decisão, deixa a anterior legível no projeto (quem, quando, motivo); e a dispensa da revisão só libera o Design e o build com motivo, nome e data.

**Por quê:** o DEFINE cobre bem a primeira decisão: o AT-008 (linha 75) exige quem, data e hora em UTC e motivo, com recusa testada quando falta o motivo. Faltam três partes da trilha. (1) **Revisar de novo.** O relatório tem um nome só por feature (`sdd/reviews/NBC_REVIEW_<F>.md` e `RTC_REVIEW_<F>.md`), e o revisor grava nele com todas as decisões `pendente`; o procedimento das duas skills não diz o que fazer com um relatório já decidido. Esta fatia aumenta esse caso: o passo 14 roda sozinho em todo Define, pode ser refeito numa sessão nova (AT-006, linha 73) e a revisão pedida à mão continua valendo (AT-009, linha 76). Perdem-se então a decisão anterior e o motivo dela; o `aplicar` do motor troca o bloco do mesmo relatório no DEFINE, então a premissa e a pendência antigas saem junto; e a interpretação adotada na `rtc-proprio`, que aponta para o relatório em que a escolha foi feita, passa a apontar para um texto que já não a contém. O git só guarda a versão anterior se o aluno fez commit entre as duas revisões, e nada no DEFINE garante isso. (2) **Trocar a decisão.** O `registrar` do motor substitui a linha Decisão sem deixar o antes; recusar hoje e aplicar amanhã não deixa rastro. (3) **Dispensar.** O AT-006 oferece a dispensa "com motivo, nome e data", mas nenhum AT diz que a trava recusa a dispensa sem esses campos; no modelo que ela segue, a linha Governança, o `verify-gate.sh` confere só o motivo. Assim, a única saída que pula a revisão inteira pode ficar sem autor. Daqui a cinco anos, a pergunta é "quem aceitou seguir com este tratamento, quando e por quê, e o que tinha decidido antes?", e a resposta tem de estar no projeto. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** uma revisão NBC ou RTC vai gravar sobre um relatório que já tem achado decidido, ou `registrar` troca uma decisão já gravada, ou a linha Revisão NBC ou Revisão RTC diz `dispensada` sem motivo, nome ou data, **then** the system **shall** recusar a perda da decisão anterior (o relatório ou a decisão de antes fica guardado no projeto, com quem, quando e motivo, no caminho citado pelo relatório novo, e a troca de decisão exige motivo; sem isso, nada é gravado) e, na dispensa incompleta, `verify-gate.sh` **shall** sair 5 citando o campo que falta (fixture negativa em cada caso).

**Como provar:** `prova_manual` adaptado: 1) num projeto de teste, rode o passo 14 num DEFINE com termo contábil, recuse um achado e adie outro, com motivo, e não faça commit; 2) rode a revisão de novo sobre o mesmo DEFINE: as duas decisões anteriores continuam legíveis no projeto, com quem, quando (UTC) e motivo, e o relatório novo diz onde estão; 3) com `registrar`, troque uma decisão já gravada sem dar motivo: a troca é recusada e o sha256 dos arquivos não muda; repita com motivo: a decisão nova é gravada e a anterior continua legível; 4) escreva `dispensada — <motivo>` na linha Revisão NBC sem nome nem data e rode `verify-gate.sh --checar`: sai 5 citando o campo que falta; 5) complete nome e data num DEFINE sem relatório com achado pendente: a trava não para por isso. O `prova_script` do catálogo é SQL contra a tabela de trilha e não se adapta: o DEFINE não tem banco de dados (Technical Context, linhas 167 e 173). A metade negativa (passos 3 e 4) e a preservação da decisão anterior cabem como fixtures em `tests/test_f87_revisoes_automaticas.py`, que o `cmd` do Verify Gate já roda.

**Decisão:** aplicar · Roberto Dias Duarte · 2026-12-21

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | nenhum item inteiro nesta feature: a parte coberta de G04 (primeira decisão com quem, quando e motivo, AT-008; trava do achado sem decisão, AT-003 e AT-004) está descrita na lacuna |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: lê o DEFINE e as bases e grava relatório e linhas de texto no DEFINE; a decisão que não pode sumir está em G04 |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados (linhas 167 e 173) |
| G03 — Fechamento de período | Não há competência contábil a fechar; o ano e o período do escopo são recorte de vigência das regras |
| G05 — Log forense de segurança | Não há sistema no ar, login nem exportação: são scripts locais sem rede (linha 152); o aviso de que uma IA lê o DEFINE inteiro está no AT-002 |
| G06 — Prova de que o log não foi editado | Não há log em banco que um administrador edite; relatório e DEFINE são arquivos do projeto do aluno |
| G07 — Segregação de funções | Não há lançamento a aprovar nem alçada; o revisor é outro agente, e o contador decide achado a achado (linha 156) |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento de origem; a citação com data-base não muda nesta fatia (linha 155) |
| G09 — Aritmética exata | Não há valor monetário, cálculo nem rateio |
| G10 — Importação idempotente | Não há importação; o análogo — rodar `aplicar` de novo sem duplicar linha no DEFINE — já tem teste da s2, que o AT-009 mantém |
| G12 — Conciliação com totais de controle | Não há conciliação nem lote financeiro; o análogo — achado sem decisão nunca passa em silêncio — está no AT-003 e no AT-004 |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; a gravação fora da raiz do projeto é recusada no AT-011 |
| G14 — Retenção × proteção de dados | A feature não cria cadastro nem guarda dado de pessoa sob obrigação legal; o nome de quem decide é parte da trilha |
| G15 — Backup com restauração testada | Não há banco de dados; os arquivos vivem no repositório do projeto |
| G16 — Certificado digital e segredos | Não há certificado nem segredo: só biblioteca padrão, sem rede, e nenhum script chama modelo (linhas 152 e 168) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e a IA sugere mudança de requisito, não lançamento; o análogo — nada entra no DEFINE sem a decisão do aluno — está no AT-008 e na linha 156 |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; a IA não sugere lançamento |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; a IA não sugere lançamento |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período. "A skill recomenda, o contador decide" está na linha 156 |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature: o relatório não guarda o sha256 de cada regra citada, então revisar de novo um DEFINE antigo, com a base já atualizada, pode não reproduzir o mesmo resultado; a atualização das bases é a s4 (linha 139) |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: a única lacuna foi aplicada |

## Aplicado no DEFINE

| Lacuna | AT novo | AT reescrito |
|---|---|---|
| G04 | AT-014 (a decisão anterior continua legível ao revisar de novo ou trocar) | AT-006 (dispensa sem motivo, nome ou data para o gate) · AT-008 (motivo também para trocar decisão) |

Clarity Score: 14/15 antes, 14/15 depois.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
