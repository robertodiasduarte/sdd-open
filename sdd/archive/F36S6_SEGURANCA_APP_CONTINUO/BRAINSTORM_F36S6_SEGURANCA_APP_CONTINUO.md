# BRAINSTORM: Rodada semanal do app publicado, com aviso só quando piora (F36 S6)

> Sessão exploratória para deixar claro o que se quer antes de escrever requisitos.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S6_SEGURANCA_APP_CONTINUO |
| **Date** | 2026-12-03 |
| **Author** | brainstorm-agent (perguntas respondidas pelo Roberto, uma por vez) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** `/sdd-brainstorm F36S6_SEGURANCA_APP_CONTINUO`. Roadmap (F36, `proxima: S6`): "contínuo: rodada periódica
do site, S07 ativo opcional, consultas a terceiros opcionais". Escopo da F36 (`sdd/archive/F36_SEGURANCA_APP/
ESCOPO_F36_SEGURANCA_APP.md`, então "S4 — contínuo", D3, D4 e D10): tirar o "site inteiro" de cima de cada frente com
uma rodada periódica que compara com a anterior.

**Context Gathered (observado no código, `seguranca-app.sh` 1.3.0):**
- A conferência só roda quando alguém chama, ou na release, depois do deploy. Nada é agendado: um projeto parado nunca
  é conferido de novo, nem quando o host muda um cabeçalho.
- O script só lê (GET, HEAD, OPTIONS), no máximo 30 pedidos, só nos domínios do slot `security.app_url` /
  `security.app_dominios`; sem URL no slot, sai 64 (desligada). Exits: 0 SEM ACHADO · 1 ACHADOS · 2 CHAVE EXPOSTA ·
  3 INCONCLUSIVO · 64 ERRO DE USO. `--saida ARQ` escolhe onde grava o relatório.
- A comparação da S5 (`anterior()`) acha sozinha o relatório mais recente da mesma URL entre os
  `sdd/reports/evidence/*/APP_PUBLICADO.md` versionados, e conta `novo · resolvido · continua · sem comparação`. Ela
  lê da rodada anterior só data, commit e ids de sonda; **a nota anterior não é lida**.
- A release grava um `APP_PUBLICADO.md` versionado a cada publicação: é a base natural da comparação semanal.
- O starter dos alunos é gerado daqui (`scripts/gerar-starter.py`, `scripts/starter/raiz/.github/workflows/` com
  `ci.yml` e `auto-release.yml`): um workflow novo entra no starter nesta mesma frente.
- O SDD Open em si não tem app publicado: a S6 entrega um modelo de Action para os projetos dos alunos.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/` (script novo da rodada semanal), um modelo de workflow, `scripts/starter/raiz/.github/workflows/`, `sdd-seguranca` (modo app publicado) e `sdd-release/references/seguranca.md` (oferta de instalar) | a lógica fica num script testável; a Action só o chama |
| Relevant KB Domains | N/A | — |
| IaC Patterns | GitHub Actions: `release.yml` do Open e `ci.yml` do starter | mesmo estilo; peças de terceiros presas por SHA |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Quando a rodada periódica terminar, como o aluno fica sabendo? | **Aviso só quando piora** (nota caiu ou achado novo), por issue do GitHub, que chega por e-mail; sem mudança, só o relatório guardado | precisa de uma regra fixa "piorou?" e de não repetir o aviso |
| 2 | Onde a rodada roda? | **Numa Action do GitHub, uma vez por semana**; cada projeto tem a sua; o aluno não escreve o arquivo (vem no starter, ou o agente instala com OK) | roda com o projeto parado e o computador desligado; exige GitHub |
| 3 | O teste ativo do S07 (limite de tentativas) entra? | **Não, fica à mão por enquanto** | a rodada continua só lendo; nada de e-mail disparado, crédito gasto ou IP bloqueado |
| 4 | Consultas a terceiros (OSV, observatório, DNS) entram? | **Não, a rodada fala só com o app** | sem domínio do aluno mandado para fora e sem rodada falhando por culpa de outro serviço |

Pergunta de esclarecimento (entre a 2 e a resposta): "cada aluno terá a sua Action? quem irá criar?" — respondida:
o arquivo mora no repositório do projeto; vem no starter (desligado sem URL) ou é instalado pelo agente com OK.

---

## Perfil de risco

> As 3 perguntas de segurança, uma linha cada. Respostas sugeridas pelo agente e confirmadas pelo Roberto.

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Em repositório público, qualquer um vê issues e execuções: a issue traz só nota anterior, nota atual e quantos achados novos por gravidade, nunca nome de tabela, rota ou função; o relatório completo fica anexado à execução, sem nomes (como hoje sem `--nomes`); em repositório público, o relatório avisa que é visível a todos |
| Quem pode mudar? | Só quem tem escrita no repositório muda o arquivo da Action ou a URL; a Action tem só `contents: read` e `issues: write` (nada de commit, push ou deploy); pedido de mudança de fora (fork) não dispara a rodada |
| Quanto alguém pode pedir? | Uma rodada por semana, no máximo 30 leituras ao app (o teto que o script já tem), mais o botão "rodar agora" para quem tem escrita; sem chamada paga, sem IA; menos de 1 minuto dos minutos grátis do GitHub |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | N/A | 0 | nada do projeto privado (repositório público); respostas HTTP inventadas, como nos testes da F36 |
| Output examples | relatórios de exemplo da S5 (`.invalid`) nos testes `tests/test_f36s5_didatico.py` | — | nota, comparação, passos à mão |
| Ground truth | N/A | 0 | — |
| Related code | `.github/workflows/release.yml`, `scripts/starter/raiz/.github/workflows/ci.yml`, `sdd/bin/seguranca-app.sh` | 3 | formato de workflow; onde o arquivo entra no starter; a comparação reaproveitada |

**How samples will be used:**

- fixtures inventadas (relatório anterior e atual, só domínio reservado) para os testes da regra "piorou?";
- o estilo do `release.yml` para o modelo de workflow.

---

## Approaches Explored

### Approach A: comparar com o último relatório versionado ⭐ Recommended

**Description:** a Action roda o script com o relatório numa pasta temporária; a comparação da S5 acha o último
`APP_PUBLICADO.md` versionado (o da última release). Um script do Open decide "piorou?" por regra fixa e escreve o texto
da issue; a Action só abre a issue quando ele manda e quando não há uma aberta igual (marca escondida no texto).

**Pros:**
- nenhum estado novo; permissão mínima (`contents: read`, `issues: write`);
- reaproveita a comparação da S5 sem mudá-la;
- testável inteira no computador.

**Cons:**
- "piorou" = pior que a última publicação, não que a semana passada;
- um achado novo continua "novo" até a próxima release (resolvido com a issue que não se repete).

**Why Recommended:** a mais simples, sem estado, com a permissão que o perfil de risco pede.

---

### Approach B: guardar cada rodada como anexo da execução

**Description:** cada rodada baixa o anexo da anterior e compara semana com semana.

**Pros:**
- comparação semanal de verdade.

**Cons:**
- mais uma permissão (`actions: read`); o anexo some em 90 dias;
- casos novos (primeira rodada, anexo vencido, rodada que falhou no meio), só testáveis dentro do GitHub.

---

### Approach C: gravar as rodadas numa branch separada

**Description:** a Action faz commit do relatório numa branch própria.

**Pros:**
- histórico completo no repositório.

**Cons:**
- exige escrita no repositório, contra o perfil de risco confirmado.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-03, "sim, A com esse corte" |
| **Reasoning** | sem estado novo, permissão mínima, reaproveita a S5, testável no computador |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Aviso só quando piora (nota caiu ou ≥1 achado novo), por issue | aviso semanal sem mudança vira ruído | aviso sempre; só guardar |
| 2 | Action do GitHub semanal + botão "rodar agora" | roda com o projeto parado | sessão do agente; agendador do computador |
| 3 | A decisão "piorou?" e o texto da issue saem de um script, por regra fixa | testável fora do GitHub; o agente não decide | lógica no YAML |
| 4 | Base da comparação = último relatório versionado | sem estado novo | anexo da execução; branch própria |
| 5 | Issue aberta igual ⇒ não abre outra | não repetir o aviso toda semana | comentar na issue |
| 6 | Chave exposta (S11) sempre abre issue de incidente (sem repetir) | já é vazamento | tratar como achado comum |
| 7 | Sem URL ⇒ execução verde "desligada"; site fora do ar ⇒ verde, "inconclusivo", sem issue; só erro de verdade deixa vermelho | o GitHub manda e-mail quando a execução agendada fica vermelha | avisar inconclusivo |
| 8 | Sem relatório anterior ⇒ tudo é novo: com achado, uma issue de "primeira rodada" | o aluno precisa saber do estado inicial uma vez | nunca avisar sem base |
| 9 | Starter traz o arquivo (desligado sem URL); projeto existente: instalador que nunca sobrescreve, oferecido em uma linha com OK pela conferência do app e pela release | cobre projetos novos e antigos | só um dos caminhos |
| 10 | C6 (execução real no GitHub) fica como Falta, sem repositório de teste | criar repositório é ação para fora; C1–C5 cobrem a lógica | repositório público de teste nesta frente |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| S07 ativo (limite de tentativas) | envia pedidos: e-mail real, crédito, conta bloqueada, IP do GitHub bloqueado | Yes (comando manual com OK, nunca na rodada semanal) |
| Consultas a terceiros (OSV, observatório, DNS) | privacidade e rodadas que falham por culpa de outros; OSV é do repositório, não do app | Yes |
| Dia e frequência por projeto | semanal serve; o aluno edita a linha do horário | Yes |
| Fechar a issue sozinho quando melhora | fechar errado esconderia um problema | Yes |
| Aviso por outro canal (Slack, WhatsApp) | o e-mail da issue já chega | Yes |
| GitLab e outros | o público usa GitHub | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1: o que acontece numa semana (4 desfechos, 3 bordas) | ✅ | "confirmo." | No |
| Bloco 2: entrega e critérios de pronto (C1–C6) | ✅ | "confirmo" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A conferência do app publicado só roda quando alguém publica; um projeto parado nunca é conferido de novo, e uma
mudança do host (um cabeçalho que some) passa sem ninguém saber.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno com app publicado no GitHub | não sabe quando o app piora entre uma publicação e outra |
| Mantenedor do SDD Open | precisa de um modelo que funcione em qualquer projeto sem ajuste |

### Success Criteria (Draft)
- [ ] C1: a regra "piorou?" passa nos casos nota caiu, achado novo, igual/melhor, chave exposta, sem relatório anterior e site fora do ar
- [ ] C2: o texto da issue nunca traz nome de tabela, rota ou função (fixture com nomes) e leva a marca que evita repetir
- [ ] C3: o modelo de workflow tem só `contents: read` e `issues: write`, só `schedule` e `workflow_dispatch`, peças presas por SHA, nada gravado em `sdd/reports`
- [ ] C4: o projeto gerado pelo starter traz o workflow; sem URL, a rodada sai "desligada" e verde
- [ ] C5: o instalador cria o arquivo, recusa sobrescrever e diz o que fez
- [ ] C6: uma execução real no GitHub (Falta nesta frente; provada no primeiro projeto que instalar)

### Constraints Identified
- Repositório público: nada do projeto privado; fixtures inventadas, domínio reservado (`.invalid`, `example.com`).
- bash 3.2, Python 3.9 stdlib, Windows pelo Git Bash (o script e o instalador); a Action roda em `ubuntu-latest`.
- A rodada só lê o app (GET, HEAD, OPTIONS, teto de 30); a Action nunca grava no repositório.
- O agente não decide a nota nem o "piorou?": regra fixa do script.

### Out of Scope (Confirmed)
- S07 ativo; consultas a terceiros; frequência configurável; fechar issue sozinho; outros canais; GitLab.
- Repositório de teste no GitHub nesta frente.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 4 de descoberta + 1 de esclarecimento + perfil de risco + amostras |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 2 |
| Duration | ~1 h |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F36S6_SEGURANCA_APP_CONTINUO.md`
