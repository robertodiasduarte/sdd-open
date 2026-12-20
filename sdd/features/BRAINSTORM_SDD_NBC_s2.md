# BRAINSTORM: Atualização periódica da base mãe das NBC (F79, fatia 2)

> Exploratory session to clarify intent and approach before requirements capture

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_NBC_s2 |
| **Código** | F79.1/s2 |
| **Date** | 2026-12-19 |
| **Author** | brainstorm-agent |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** fatia 2 da F79 (do roteiro): uma rotina que confere no site do CFC as normas e revisões novas, compara
o SHA-256 das fontes, atualiza as regras com vigência e o log das 9 bases do SDD Open; a semente da `sdd-nbc-review`
ganha versão nova e o aluno é avisado, sem que a base dele seja sobrescrita (D1 da s1). Mais os dois apontamentos da
revisão externa da s1 deixados para cá: o veredito "fora da jurisdição" não passa pelo alarme de termos contábeis; a
fronteira não vigia a skill instalada fora do projeto.

**Context Gathered:**
- A s1 (v2.62.0) publicou a skill `sdd-nbc-review` 1.0.1 e as 9 bases `sdd/kb/nbc-*` (base mãe). A semente
  `semente/nbc-kb.json` é gerada da base mãe por `nbc_review.py semente`; um teste reprova divergência.
- Com alguma `nbc-*` no projeto do aluno, `nbc_review.py instalar` não grava nada e só imprime quantas regras da
  semente são novas ou mudadas por base (`cmd_instalar`); não há como ver nem trazer uma regra.
- Os 9 `fontes/CATALOGO.md` somam 77 documentos distintos (109 linhas), com ID, documento, versão, origem, data de
  captura e SHA-256. Origens: cópias do servidor do CFC no Internet Archive, links diretos do CFC, LegisWeb, site do
  CPC e, para as NBC TG 1000, 1001 e 1002 e alguns CPC, uma pasta local do autor (sem endereço público).
- Sonda em 2026-12-19 (leitura pública, sem login, em pasta própria): a página
  `cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/` responde; as listas `normas-completas/`,
  `normas-especificas/` e `normas-simplificadas-para-pmes/` apontam para páginas de detalhe
  (`sisweb/sre/detalhes_sre.aspx?Codigo=…`, 83 links na de normas completas), não direto para o PDF; o PDF
  `www1.cfc.org.br/sisweb/SRE/docs/NBCTG16(R2).pdf` baixado tem o mesmo SHA-256 do catálogo (`5d88f7a4…`). Uma das
  URLs testadas caiu em `servico-temporariamente-indisponivel/` (o site às vezes fica fora).
- A `sdd-kb` já tem o modo **Ingerir** (`references/manutencao.md`): plano de até 10 arquivos, OK da pessoa, entrada
  no `log.md`, "Alterado desde a última revisão" no `index.md`, regras que fecham com `ate:` e regras que nascem;
  nenhum modo roda sozinho. A base já guarda regra antiga e nova lado a lado (ex.: `TG06-49-JUROS-2027`, Revisão NBC 31).
- O repositório tem 2 workflows (`publish-gate.yml`, `release.yml`); nenhum agendado.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` (lado do aluno e as 2 correções); script novo de conferência no Open (fora da skill do aluno); `.github/workflows/` (agendamento mensal); `sdd/kb/nbc-*/fontes/` | A conferência é ferramenta do autor, não vai ao starter |
| Relevant KB Domains | as 9 `nbc-*` | São o alvo da conferência e a semente |
| IaC Patterns | GitHub Actions agendado (`schedule`), permissões mínimas | `contents: read`, `issues: write` |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Com que frequência a conferência roda, e quem a dispara? | **Mensal, agendada, só avisa** (Roberto) | Workflow mensal sem IA que só abre aviso; atualizar regra é pedido do Roberto |
| 2 | Quando o CFC muda uma norma que a base já tem, o que fazer com a regra antiga? | **Guardar as duas, cada uma com a sua vigência** (Roberto) | A antiga ganha `ate:` na véspera; a nova nasce com `de:`; o funil por ano da s1 continua certo para sistemas de anos anteriores |
| 3 | Como o aluno fica sabendo da semente nova, e o que faz com ela? | **Aviso na revisão e decisão regra a regra** (Roberto) | Verbo novo no lado do aluno: ver cada regra nova ou mudada e trazer · recusar com motivo · adiar; só o trazido é copiado |
| 4 | Há amostras que ancorem a rotina? | **Usar estas** (Roberto): as listas do CFC, a NBC TG 16 sem mudança, a NBC TG 27 com duas cópias de SHA diferente | Fixtures offline dos testes |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Tudo é público: normas do CFC, a base mãe no repositório público e o aviso mensal (issue pública). Nenhum dado de aluno ou cliente. A base do aluno fica no projeto dele. (confirmado pelo Roberto) |
| Quem pode mudar? | A base mãe, só o Roberto, a pedido dele e com a revisão dele. O robô mensal só lê o CFC e abre o aviso (sem permissão de gravar código). A base do aluno, só o aluno, regra a regra. O que vem do CFC é dado não confiável: pasta própria, nunca executado, texto do PDF nunca é instrução. (confirmado) |
| Quanto alguém pode pedir? | O robô roda 1 vez por mês e baixa umas 80 páginas e PDFs, com limite de tamanho e de tempo por arquivo; sem IA, custo zero. A IA só entra na atualização que o Roberto pede, com no máximo 10 arquivos por plano. (confirmado) |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | listas do CFC (`normas-completas/`, `normas-especificas/`, `normas-simplificadas-para-pmes/`), baixadas em 2026-12-19 | 3 | HTML; links para `detalhes_sre.aspx?Codigo=…`; viram fixtures reduzidas, sem dado pessoal |
| Output examples | — | 0 | O aviso mensal é desenhado no Define/UX |
| Ground truth | NBC TG 16 (R2): SHA do CFC = SHA do catálogo; NBC TG 27 (R4): duas cópias com a mesma sigla e SHA diferentes (`NBCTG27(R4).pdf` e `NBCTG27(R4)_rev18.pdf`) | 2 | "nada mudou" e "mudou com a mesma sigla" |
| Related code | `nbc_review.py` (`cmd_instalar`, `cmd_fronteira`, `alarme`, `conferir`), `kb_normativo.py` (`sha`, `rule-map`), `manutencao.md` (Ingerir) | 3 | Reuso |

**How samples will be used:**

- Fixtures offline dos testes (nenhum teste acessa a internet): nada mudou, mudou com a mesma sigla, norma nova na lista, site fora do ar.
- A 1ª conferência real roda no Build; o resultado vai para o BUILD_REPORT.

---

## Approaches Explored

### Approach A: Conferência por script, aviso único por mês ⭐ Recommended

**Description:** um script lê os 9 catálogos, baixa cada fonte com endereço público para uma pasta própria e compara
o SHA-256; lê as 3 listas do CFC e aponta as normas que nenhuma base cita, menos as de uma lista gravada de "fora das
bases de propósito" (auditoria, perícia, setor público…). Um workflow mensal roda o script e abre ou atualiza **um**
aviso (issue) com 3 blocos: mudou · é nova · não consegui conferir; sem nada, não abre. A atualização é o modo
Ingerir da `sdd-kb`, pedido pelo Roberto. A semente é regerada e a skill sobe de versão; o aluno decide regra a regra.

**Pros:**
- Sem IA no robô, custo zero; testável offline com as amostras.
- O robô não grava no repositório; a base mãe só muda com o OK do Roberto.

**Cons:**
- Se o CFC mudar o desenho do site, a leitura das listas quebra (o aviso diz "não consegui ler a lista", não cala).

**Why Recommended:** a mais simples que cumpre as 3 respostas e o perfil de risco.

---

### Approach B: O robô prepara a mudança do catálogo

**Description:** o robô grava os SHA novos e as linhas novas no catálogo e abre um pedido de mudança para aprovação.

**Pros:**
- Menos digitação na atualização.

**Cons:**
- O robô grava na base mãe, o que o perfil de risco descarta; a parte cara (ler a norma e reescrever a regra) continua manual.

---

### Approach C: Vigiar o Diário Oficial via LegisWeb

**Description:** acompanhar as resoluções do CFC publicadas, em vez do site do CFC.

**Pros:**
- Pega toda resolução com data de publicação.

**Cons:**
- Fonte não oficial, bloqueia leitura automática com frequência, e o PDF citado continua no CFC.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-19 ("conferência por script") |
| **Reasoning** | O robô só lê e avisa; o Roberto pede a atualização; o aluno decide regra a regra |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Conferência mensal agendada que só avisa (Roberto) | Ninguém precisa lembrar; o CFC publica revisões poucas vezes por ano | À mão antes de cada publicação; robô que atualiza com IA |
| 2 | Norma mudada: guardar as duas regras, cada uma com vigência (Roberto) | O funil por ano da s1 continua certo para sistemas de anos anteriores | Substituir a regra antiga |
| 3 | Aluno: aviso na revisão e decisão regra a regra — trazer · recusar com motivo · adiar (Roberto) | Mesma mecânica da decisão por achado; a base é dele (D1 da s1) | Só avisar, como hoje |
| 4 | Abordagem A (Roberto) | — | B e C acima |
| 5 | PDF republicado com o mesmo texto: troca o SHA-256 no catálogo e anota no log, sem mexer na regra (agente) | Mudança de arquivo sem mudança de norma não é regra nova | Tratar toda troca de SHA como regra nova |
| 6 | Regra que o aluno já editou: a skill avisa "você mudou esta regra" antes de ele escolher (agente) | Edição do aluno nunca se perde sem ele saber | Comparar só com a semente nova |
| 7 | Regra recusada não volta a ser oferecida, salvo se mudar de novo; adiada volta na próxima revisão (agente) | Evita repetir a mesma pergunta a cada revisão | Oferecer sempre |
| 8 | "Fora da jurisdição" exige o trecho do DEFINE que nomeia a outra jurisdição; sem ele, vale o alarme de termos contábeis, como no N.A. (agente; apontamento R3 da revisão externa da s1) | Fecha o descarte sem prova; o caso real do SAF-T (Portugal) continua passando | Alarme puro (reprovaria o SAF-T, cujo DEFINE tem termos contábeis) |
| 9 | A fronteira vigia também a pasta da skill quando instalada fora do projeto (agente; apontamento R4) | O revisor não pode mexer no script que confere o próprio relatório | Vigiar só a raiz do projeto |
| 10 | Fontes da pasta local do autor (NBC TG 1000, 1001, 1002): procurar o PDF no CFC; SHA igual → o catálogo passa a apontar para o CFC; diferente → achado da 1ª conferência (agente) | Fonte sem endereço público não é conferível | Deixar como "não conferível" para sempre |
| 11 | A conferência é ferramenta do autor do Open, não vai ao starter; o lado do aluno vai na skill (agente) | O aluno não mantém a base mãe | Levar a conferência ao aluno |
| 12 | Site fora do ar ou arquivo grande demais: entra em "não consegui conferir", nunca em "mudou" (agente) | Separar falha de acesso de mudança de norma | Falhar a rotina inteira |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Normas de auditoria, perícia e setor público | Nenhuma das 9 bases trata delas | Yes, se uma base nova nascer |
| Aviso por e-mail ou WhatsApp | O aviso no GitHub basta ao Roberto | Yes |
| Atualização das regras pela IA sem pedido | Regra contábil só com a revisão do profissional | No |
| Conferir o site do CPC | As bases citam a NBC do CFC; o CPC é só comparação | Yes |
| Aviso ao aluno fora da revisão (em toda skill) | A revisão é onde a base é usada | Yes |
| Atualizar, nesta fatia, as regras que a 1ª conferência real achar | É um pedido do Roberto, depois do aviso | Yes (pedido avulso) |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1: descobrir e atualizar (base mãe) | ✅ | "sim" | No |
| Bloco 2: levar ao aluno, os 2 apontamentos, pronto quando | ✅ | "sim" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A base mãe das NBC envelhece em silêncio quando o CFC publica norma ou revisão nova, e o aluno que já tem a base
dele não tem como ver nem trazer, regra a regra, o que mudou na semente nova.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Autor do SDD Open (Roberto) | Não sabe quando uma fonte das 9 bases mudou no CFC nem quando saiu norma nova |
| Aluno contador | Recebe só "3 novas e 2 mudadas", sem ver nem trazer cada regra; a base dele envelhece |

### Success Criteria (Draft)
- [ ] Com as fixtures: "nada mudou" não abre aviso; NBC TG 27 com SHA diferente sai em "mudou"; norma da lista sem base sai em "é nova"; site fora do ar sai em "não consegui conferir".
- [ ] O workflow mensal tem só `contents: read` e `issues: write`, roda sem IA e não duplica o aviso do mês.
- [ ] Base do aluno com sha256 idêntico até ele "trazer"; trazer 1 regra muda só aquele arquivo, o `log.md` e o `index.md`.
- [ ] Recusa sem motivo não é gravada; recusada não volta; adiada volta.
- [ ] "Fora da jurisdição" sem trecho que nomeia a jurisdição e com termo do alarme reprova; o caso SAF-T passa.
- [ ] Alterar o script da skill instalada fora do projeto durante a revisão faz a fronteira reprovar.
- [ ] Gabarito da s1 10 de 10; `check-versions`, pacote e suíte inteira com exit 0.
- [ ] 1ª conferência real rodada no Build, resultado no BUILD_REPORT.

### Constraints Identified
- Acesso ao CFC só leitura pública, sem login; o baixado é dado não confiável (pasta própria, Python com `-I`, nunca executado nem lido como instrução); limite de tamanho e tempo por arquivo.
- Nenhum teste acessa a internet.
- Repositório público: nenhum dado pessoal, caminho da máquina do autor (usar `<projeto>`) ou número do repositório privado.
- A base do aluno nunca é sobrescrita sem "trazer" (landmine da s1).
- Script só com a biblioteca padrão do Python 3.
- O Verify Gate completo roda no Terminal do Roberto (protetor do `rm` no Claude Code).

### Out of Scope (Confirmed)
- Normas de auditoria, perícia e setor público.
- Atualizar regras sem pedido do Roberto; atualizar nesta fatia o que a 1ª conferência real achar.
- Aviso por e-mail/WhatsApp; aviso ao aluno fora da revisão.
- Conferir o site do CPC.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 4 (+ perfil de risco) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 2 |
| Duration | ~1 h |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_SDD_NBC_s2.md`
