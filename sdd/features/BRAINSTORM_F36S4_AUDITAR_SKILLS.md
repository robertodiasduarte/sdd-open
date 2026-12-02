# BRAINSTORM: Auditor de segurança de skills de terceiros (F36 S4)

> Sessão exploratória para deixar claro o que se quer antes de escrever requisitos.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S4_AUDITAR_SKILLS |
| **Date** | 2026-12-01 |
| **Author** | brainstorm-agent (retomado do brainstorm parado em 01/12) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** "auditor de segurança de skills de terceiros (porte do auditar-harness)". Objetivo dito pelo Roberto em
01/12: **o aluno tem uma ferramenta para avaliar skills de terceiros que garante o mínimo de proteção.**

**Context Gathered:**
- Uma skill é uma pasta com um `SKILL.md` e, às vezes, scripts e referências. O agente obedece ao texto dela e roda os
  scripts com as permissões do aluno. Uma skill de terceiro, instalada por `npx skills add` ou copiada à mão, tem o mesmo
  poder que o próprio aluno no computador dele.
- `sdd-auditoria-harness` audita a faxina e a deriva do harness (o que o próprio projeto instalou); **não** é segurança e
  não lê skill de terceiro.
- `sdd-seguranca` tem 4 modos (Define, checklist, app publicado, incidente) e varre o **app** do aluno pelo catálogo
  S01–S24. Nenhum modo olha para as skills instaladas.
- `sdd-checar-ambiente` (F25) já percorre as pastas de skills de cada agente: `~/.claude/skills`, `~/.codex/skills`,
  `~/.agents/skills` e as do projeto (`.claude/skills`, `.agents/skills`, `.codex/skills`). Reconhece as skills do SDD
  pelo nome (`sdd-*` e `ux-review-builder`). O checar é só leitura: "sem mudar nada".
- Os scripts de segurança moram em `sdd/bin/` (`seguranca-varredura.sh`, `seguranca-app.sh`), só com a biblioteca
  padrão do Python 3.9, sem rede no caso da varredura.
- A frase "porte do auditar-harness" se refere a uma ferramenta do projeto privado. Pela regra do repositório público,
  nada dela é copiado. As regras daqui são escritas a partir do comportamento dos 4 riscos decididos, e o código é
  novo.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/seguranca-skill.py` (novo); modo novo em `.agents/skills/sdd-seguranca/`; item novo no `checar.sh` da `sdd-checar-ambiente` | segue o padrão dos scripts de segurança |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Quais riscos a 1ª versão confere? (brainstorm de 01/12) | 4: ler segredos; mandar dados para fora; comando perigoso; ordem escondida ao agente | as regras do script são só estas 4 famílias |
| 2 | Quem julga a skill? (01/12) | um script de regras fixas, nunca o agente | o risco 4 é texto feito para enganar um agente; o agente que lê a skill é o alvo |
| 3 | Quem roda e quando? | **o aluno antes de instalar, mais um aviso leve automático na `sdd-checar-ambiente`** (Roberto, 01/12) | dois pontos de entrada: o modo da `sdd-seguranca` e um item do checar |
| 4 | Ao achar um risco: só avisa ou bloqueia? | **recomendação aceita** (Roberto delegou as decisões em 01/12): veredito em 3 níveis com código de saída 0/1/2; nada bloqueia a instalação | ver decisão 4 abaixo |
| 5 | Como lidar com falso positivo de skill honesta? | **recomendação aceita**: explicar o contexto de cada achado e reservar "não instale" para os sinais que skill honesta não tem; sem lista de permitidos | ver decisão 5 |
| 6 | Onde mora? | **recomendação aceita**: 5º modo da `sdd-seguranca` ("skill de terceiros") + script em `sdd/bin/` | ver decisão 6 |

### Decisões delegadas, com prós, contras, custo e benefício

**D4: veredito e código de saída.** Recomendado: **0 "pode instalar" · 1 "olhe antes" · 2 "não instale" · 64 uso
errado**. Nunca bloqueia a instalação (o auditor não instala nada) nem o checar.
- Prós: o aluno lê uma palavra e sabe o que fazer; o código de saída permite que outra ferramenta use o resultado
  depois. É o mesmo padrão do `seguranca-app.sh` (1 aviso, 2 incidente).
- Contras: "não instale" pode errar. O aluno pode instalar mesmo assim, e é direito dele.
- Custo: baixo (uma tabela de gravidade no script). Benefício: alto, porque é o resultado que o aluno de fato lê.
- Alternativa rejeitada: só avisar, sem veredito, o que joga a decisão técnica no colo de quem não lê código. E
  bloquear de fato (recusar `npx skills add`) exigiria mexer no instalador de terceiro, o que não cabe aqui.

**D5: falso positivo.** Recomendado: **explicar cada achado no contexto** (arquivo:linha, trecho curto e mascarado, por
que pode ser honesto e o que conferir) e **reservar "não instale" para sinais que skill honesta não tem**: instrução em
canal escondido (comentário HTML, caractere invisível, base64 que decodifica para texto com regra), baixar e executar
(`curl … | sh`, `eval "$(curl …)"`) e ler segredo **e** mandar para fora na mesma skill. Um achado isolado dos riscos 1
a 3 dá "olhe antes".
- Prós: as skills honestas deste repositório (que usam `curl`, leem `.env`, apagam temporários) dão no máximo "olhe
  antes", nunca "não instale". O aluno aprende o porquê de cada achado.
- Contras: "olhe antes" vai aparecer bastante, e skill maliciosa bem feita, que só faz uma coisa, também cai nele.
- Custo: médio (o texto de cada regra). Benefício: alto, porque alarme falso em excesso faz o aluno ignorar o próximo.
- Alternativa rejeitada: **lista de permitidos** (o aluno marca "esta pode"). Ela vira o buraco, porque uma skill
  alterada depois herdaria a permissão. Fica no YAGNI.

**D6: onde mora.** Recomendado: **5º modo da `sdd-seguranca`** (`/sdd-seguranca skill <pasta>`) + `sdd/bin/seguranca-skill.py`
+ **um item novo** no `checar.sh`.
- Prós: o aluno já conhece a skill de segurança, e é uma skill a menos para instalar e aprender. O script segue o
  padrão dos outros `seguranca-*` (testes, sabotagem, Verify Gate).
- Contras: a `sdd-seguranca` cresce (vai de 4 para 5 modos). O "só o catálogo" dela trata de falha do **app**, então
  os 4 riscos de skill precisam de uma referência própria.
- Custo: baixo. Benefício: médio. Alternativa rejeitada: skill nova `sdd-auditar-skill`, que traz mais manifesto,
  docs, instalação e uma 27ª skill para o aluno decorar, para o mesmo resultado.

**D7: o aviso leve automático.** Recomendado: o auditor grava um **registro de conferência** (impressão digital da skill,
caminho, veredito, data) em `~/.sdd/skills-conferidas.tsv`. O `checar.sh` **só lê** esse registro e mostra **uma linha**
⚠️ com quantas skills de terceiros estão sem conferência na versão atual (nova ou alterada), com até 10 nomes e o comando
que confere. Skill do SDD (pelo nome) fica fora. Nunca 🔴.
- Prós: o checar continua só de leitura (a regra dele não muda). Uma linha só não vira ruído.
- Contras: **desvio do recomendado em 01/12** ("avisa uma vez por mudança"). Como o checar não pode gravar, o aviso
  aparece **até a skill ser conferida**, não uma vez só. Na prática isso protege mais, porque o aviso não some sem
  conferência. E uma skill de terceiro com nome `sdd-*` escapa do aviso, mas o checar já a acusa como duplicada quando
  ela pisa numa skill do SDD.
- Custo: baixo. Benefício: médio, porque cobre quem esqueceu de conferir antes de instalar.

**D8: o que o auditor nunca faz.** Não executa nada da skill. Não segue atalho (symlink) para fora da pasta: o atalho
vira achado. Não acessa a rede: para auditar antes de instalar, o aluno baixa a skill numa pasta temporária, e o modo da
skill dá os passos. Não imprime caractere de controle do terminal nem texto invisível cru: tudo sai como `<U+200B>`.
Trecho de no máximo 120 caracteres, com o que parece segredo mascarado.

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Só o aluno, no terminal dele. O registro `~/.sdd/skills-conferidas.tsv` tem só a impressão digital, o caminho, o veredito e a data, sem trecho da skill. Os trechos impressos vêm mascarados e com no máximo 120 caracteres. |
| Quem pode mudar? | Só o aluno. O auditor só lê a pasta da skill e grava apenas o próprio registro; o checar só lê o registro. |
| Quanto alguém pode pedir? | Sem rede e sem IA paga. Teto de leitura: 2.000 arquivos e 1 MiB por arquivo; o que passar disso vira achado "não li tudo" (olhe antes), nunca ✅. |

Gatilho relevante para a `sdd-seguranca`: **`ia`**. A skill auditada é conteúdo externo, e o texto dela pode ter sido
escrito para enganar o agente que lê o relatório. Por isso o relatório marca os trechos como dado, não instrução, e o
modo manda o agente ler **só o relatório**, nunca abrir os arquivos da skill suspeita.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files (honestas) | `.agents/skills/*` deste repositório | 26 skills | usam `curl`, leem `.env`, apagam temporários, e a `sdd-seguranca` cita "instrução escondida" como exemplo: o caso "honesto que parece suspeito" |
| Input files (maliciosas) | montadas pelos testes em tempo de execução (pasta temporária) | 1 por regra + 1 combinada | sem chave real (o formato é montado em pedaços); endereço só em domínio reservado `.invalid`; caractere invisível gerado por código, nunca salvo no repositório |
| Output examples | — | 0 | o relatório é definido no Define |
| Ground truth | o veredito esperado de cada fixture | 1 por fixture | escrito no teste |

**How samples will be used:** as 26 skills honestas viram um teste de "nenhuma dá não instale"; cada fixture maliciosa
prova uma regra (e o mutante dela, a sabotagem, derruba o teste).

---

## Approaches Explored

### Approach A: script de regras fixas + modo da `sdd-seguranca` + linha no checar ⭐ Recommended

**Description:** `sdd/bin/seguranca-skill.py <pasta>` lê os arquivos da skill, aplica as regras das 4 famílias e imprime
o veredito com os achados explicados. O modo `skill` da `sdd-seguranca` conduz o aluno (baixar numa pasta temporária,
rodar, explicar). O `checar.sh` lê o registro e avisa em uma linha.

**Pros:** determinístico (mesma skill, mesmo veredito); o agente nunca é o juiz; sem rede; testável com fixtures dos dois
lados; reaproveita a lista de pastas da F25.

**Cons:** regra fixa não pega o que não conhece (skill maliciosa criativa passa); "olhe antes" aparece em skill honesta.

**Why Recommended:** é o mínimo de proteção que se prova com teste, e não depende do agente, que é o alvo do risco 4.

### Approach B: skill nova e própria (`sdd-auditar-skill`)

**Pros:** nome que diz o que faz. **Cons:** mais uma skill para instalar, documentar e manter, para o mesmo script.

### Approach C: o agente lê a skill e julga

**Pros:** pega o que a regra fixa não conhece. **Cons:** o texto malicioso foi feito justamente para enganar o agente
que o lê; o veredito muda de uma rodada para outra; não se prova com teste. Rejeitada em 01/12.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-01: Roberto escolheu o "quem roda" e delegou o resto ("aceite sua recomendação") |
| **Reasoning** | mínimo de proteção provado por teste, sem o agente como juiz |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | 4 riscos na 1ª versão | os que mais custam e se detectam por texto | 6 riscos (5 e 6 no YAGNI) |
| 2 | script de regras fixas, Python stdlib | determinístico; o agente é o alvo | agente julgando |
| 3 | aluno antes de instalar + aviso leve no checar | só "antes" evita o dano; o aviso cobre o esquecimento | só automático; só manual |
| 4 | veredito 0/1/2, nada bloqueia | o aluno decide e responde; padrão do `seguranca-app.sh` | só aviso; bloqueio no instalador |
| 5 | contexto do achado; "não instale" só para sinal sem uso honesto | evita alarme falso que ensina a ignorar | lista de permitidos |
| 6 | 5º modo da `sdd-seguranca` + `sdd/bin/seguranca-skill.py` | skill que o aluno já conhece | skill nova |
| 7 | registro em `~/.sdd/`, checar só lê e avisa até conferir | o checar continua só de leitura | aviso uma vez por mudança, com o checar gravando |
| 8 | sem rede, sem executar, sem seguir atalho, saída escapada | o auditor não pode virar a porta de entrada | baixar pela URL |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Risco 5: permissão demais / mexer nas configurações do agente | mais difícil de separar do uso honesto; decisão de 01/12 | Yes |
| Risco 6: mudar depois de instalada (atualização sozinha, instrução de endereço externo) | parte é coberta pelo aviso do checar (a impressão digital muda); decisão de 01/12 | Yes |
| Baixar a skill pela URL dentro do auditor | rede e conteúdo não confiável no mesmo processo; o aluno baixa com `git clone` numa pasta temporária | Yes |
| Lista de permitidos | uma skill alterada herdaria a permissão | Yes, se presa à impressão digital |
| Saída em JSON (`--json`) | ninguém consome ainda | Yes |
| Agente como segundo leitor (LLM) | o risco 4 mira o agente | No (na 1ª versão) |
| Auditar MCP servers e plugins | outro formato e outro instalador | Yes |
| Aviso "uma vez só" com o checar gravando estado | quebra a regra "só leitura" do checar | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Riscos 1–4 e o script de regras fixas (01/12) | ✅ | aprovado no brainstorm de 01/12 | No |
| Quem roda e quando | ✅ | "o aluno antes de instalar, mais o aviso leve" | No |
| Decisões 4 a 8 | ✅ (resumo na conversa) | delegadas: "aceite sua recomendação" | Yes: o aviso passa a durar até a conferência (D7) |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O aluno instala skills de terceiros que rodam com o poder dele no computador e não tem como saber, antes de instalar, se
uma delas lê segredos, manda dados para fora, roda comando destrutivo ou esconde ordens para o agente.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno do SDD (não lê código) | não sabe avaliar uma skill achada na internet antes de instalar |
| Aluno que já instalou skills | não sabe quais nunca foram conferidas, nem se alguma mudou |

### Success Criteria (Draft)
- [ ] Para cada uma das 4 famílias, uma fixture maliciosa dá o veredito esperado e o teste cai com o mutante da regra.
- [ ] As 26 skills honestas deste repositório: nenhuma dá "não instale".
- [ ] Instrução escondida por comentário HTML, caractere invisível e base64 dá "não instale".
- [ ] A saída nunca traz caractere de controle nem invisível cru, e o segredo de teste nunca aparece inteiro.
- [ ] O `checar.sh` mostra 1 linha com as skills sem conferência e some depois da conferência; nunca 🔴; só lê.
- [ ] Sem rede: o script não importa módulo de rede.

### Constraints Identified
- Python 3.9 stdlib, `python3 -I`; roda em macOS, Linux e Windows (Git Bash).
- Repositório público: nenhum nome, domínio, caminho ou código do projeto privado. Fixtures sem chave real e sem
  endereço real.
- Não mexer em `sdd/bin/seguranca-app.sh` nem nos testes dele (a S3 roda em paralelo).

### Out of Scope (Confirmed)
- Riscos 5 e 6, baixar pela URL, lista de permitidos, JSON, LLM como juiz, MCP e plugins.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 6 (3 decididas pelo Roberto, 3 delegadas) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 8 |
| Validations Completed | 3 |
| Duration | 2 sessões (01/12) |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F36S4_AUDITAR_SKILLS.md`
