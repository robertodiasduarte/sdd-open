# BRAINSTORM: Frase da assinatura e comando verificar (F55, 2ª etapa)

> Conversa para entender o problema antes de virar requisito.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_VERIFICAR |
| **Date** | 2026-12-12 |
| **Author** | brainstorm-agent (sessão com o Roberto; a partir da abordagem, pipeline autônomo a pedido dele) |
| **Status** | Ready for Define |
| **Frente** | F55, 2ª etapa (a 1ª, ASSINATURA_INSTALACAO, saiu na v2.47.1) |

---

## Initial Idea

**Raw Input:** "Abra a 2ª etapa da F55 do SDD Open: a frase 🔏/⚠️ para o aluno e o comando `verificar`." As decisões
da frase estão na ficha `sdd/frentes/F55.md` (Decisões); o texto do aluno passa pela /sdd-ux-review e nunca promete
que a skill é segura.

**Context Gathered:**
- A conferência da assinatura mora em `bin/lib/assinatura.sh` (`assinatura_conferir VK TMP VERBO`): baixa o `.tar.gz`
  e o atestado da Release da versão, confere com `gh attestation verify --bundle`, extrai e compara com a pasta do
  pacote tudo o que pode chegar ao projeto. Chamada pelo `init` (F55, 1ª etapa) e pelo `upgrade` (F51).
- O registro `sdd/open-instalado.txt` é gravado só por `registro_escrever` (`bin/lib/versao.sh`), com cabeçalho,
  `versao:`, `assinatura:` (opcional) e as impressões `<sha256>  <caminho>`.
- Leitores do registro: `registro_versao` e `registro_impressoes` (`bin/lib/versao.sh`) e `sdd/bin/versao-nova.sh`;
  todos escolhem a linha pelo começo (`versao:` ou 64 hex). Ninguém lê `assinatura:` fora dos testes; os testes da
  F55 conferem a linha exata `assinatura: conferida` logo depois de `versao:`.
- O registro vai para o git do projeto (não está em nenhum `.gitignore` do pacote): o repositório do aluno pode ser
  público.
- O `upgrade` sai em EM DIA antes de conferir (diagnóstico da ficha, confirmado na amostra abaixo): um projeto na
  última versão não tem como conferir a assinatura.
- O guia do aluno (`docs/pt-BR/guia-do-aluno.md`) usa sempre `~/sdd-open` como pasta do pacote.
- Precedente de script de projeto lido pelas skills: `sdd/bin/versao-nova.sh` (F22), chamado pela `sdd-new-session`
  e pela `sdd-release`, que nunca bloqueia e só lê.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `bin/sdd-open.sh` (subcomando `verificar`), `bin/lib/versao.sh` (linha nova do registro), `sdd/bin/` (script da frase), `.agents/skills/sdd-*/SKILL.md` (chamada da frase) | o `verificar` roda da pasta do pacote; a frase, do projeto |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| A1 | (aberta da ficha) Onde gravar a data e se foi instalação ou atualização? | Uma linha nova no registro, logo abaixo de `assinatura:` | todo leitor de hoje a ignora; projeto antigo ganha a linha no próximo `init`/`upgrade`, e até lá a frase sai sem data |
| A2 | (aberta da ficha) Como a frase mostra o comando certo para quem não usa `~/sdd-open`? | Conferir se `~/sdd-open/bin/sdd-open.sh` existe: existe ⇒ o comando pronto; não existe ⇒ o caminho troca por "a pasta onde você baixou o SDD Open" | nada novo gravado, nada pessoal no git do aluno |
| 1 | O que o `verificar` compara com o publicado? | Tudo o que o registro cobre (a mesma lista do `upgrade`), contra a versão que o registro diz instalada | `playbook.md` editado aparece na lista, com o lembrete de que pode ser edição do aluno |
| 2 | Quando o `verificar` passa, ele atualiza o registro? | Sim, só quando tudo passa (assinatura conferida e todos os arquivos iguais): regrava `assinatura: conferida` e a linha da data com "verificação"; as impressões não mudam | o ⚠️ deixa de aparecer; com diferença, o registro não muda |
| 3 | O que fica de fora desta etapa? | As quatro: restaurar arquivos, frase em inglês, as duas pendências da 1ª etapa, a frase nas skills avulsas | ver YAGNI |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | O registro vai para o git do projeto, que pode ser público: versão, data, conferida ou não, e a impressão de cada arquivo; nada pessoal (o caminho da pasta ficou fora de propósito, A2). A lista de diferenças do `verificar` sai só na tela de quem roda. |
| Quem pode mudar? | Quem escreve na pasta do projeto ou em `~/sdd-open`, inclusive uma skill adulterada, que pode imitar a frase 🔏 (limite aceito na ficha: a prova é o `verificar`). O `verificar` só escreve no projeto quando tudo passa, e só as duas linhas do registro. |
| Quanto alguém pode pedir? | Cada `verificar` baixa ~2 MB da Release e confere pelo `gh` sem login; sem chamada paga nem de IA; o aluno dispara à mão. Limite de pedidos anônimos do GitHub: recusa vira "não conferida" com o motivo, e segue (F51). |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | instalação de teste em pasta temporária (fora do repositório), clone `-b publicada` = v2.50.0, `init --vendors codex --yes` | 1 | `RESULTADO: INSTALADO`, assinatura conferida |
| Output examples | registro gravado pelo `init` (transcrito abaixo) | 1 | cabeçalho de 2 linhas, `versao: v2.50.0`, `assinatura: conferida`, 326 impressões |
| Output examples | `upgrade --dry-run` no mesmo projeto | 1 | `= 326 iguais ao pacote novo` · `RESULTADO: EM DIA` — sem conferência |
| Related code | `tests/test_f55_assinatura_instalacao.py`, `tests/test_f51_assinatura.py` | 2 | fixtures de Release falsa (`SDD_OPEN_DL_BASE`) e `gh` falso reutilizáveis |

Registro real (v2.50.0), início:

```text
# Registro do SDD Open: a versão instalada e a impressão (sha256) de cada arquivo que veio do pacote.
# Gravado pelo init (1ª instalação) e pelo upgrade. Não edite; apagar faz o próximo upgrade pedir --de.
versao: v2.50.0
assinatura: conferida
f10a8a3f…37ec1  .agents/skills/sdd-auditoria-harness/SKILL.md
```

**How samples will be used:** formato de partida da linha nova; prova de que o `upgrade` em dia não confere (o
`verificar` é o único caminho para quem está na última versão); fixtures dos testes vêm das suítes F51/F55.

---

## Approaches Explored

### Approach A: `verificar` no pacote + script da frase no projeto ⭐ Recommended

**Description:** subcomando `verificar` no `bin/sdd-open.sh`, reutilizando `assinatura_conferir` (baixa e confere o
pacote da versão do registro) e comparando as impressões do projeto com as do pacote conferido. Um script novo em
`sdd/bin/` (instalado no projeto como os outros) lê o registro e imprime a frase 🔏/⚠️; as skills de fase o chamam
ao começar.

**Pros:**
- A prova (`verificar`) roda do pacote, não do projeto que ela confere; a frase é só um lembrete, como a ficha decide.
- Reaproveita a conferência da F51/F55 e a lista de instaláveis do `upgrade`: "tudo igual" significa a mesma coisa nos três.
- O script da frase segue o molde do `versao-nova.sh`: só lê, nunca bloqueia, sem rede.

**Cons:**
- Duas peças (comando e script) e uma linha a mais em várias skills.

**Why Recommended:** é a divisão que a ficha já fixou (frase sai de script que lê o registro; `verificar` roda pela
pasta do SDD Open) com o menor código novo.

### Approach B: frase e verificação dentro do `doctor`

**Description:** o `doctor` do pacote ganha a frase e a conferência; as skills mandam rodar o `doctor`.

**Pros:** uma peça só; o `doctor` já compara skills e `sdd/bin/` com o pacote local.

**Cons:** o `doctor` é rápido e sem rede; com a conferência, passaria a baixar 2 MB a cada chamada. A skill não sabe
onde está o pacote para chamar o `doctor` toda fase. A ficha pede um comando com nome próprio.

### Approach C: `verificar` dentro do projeto (`sdd/bin/`)

**Description:** o comando morar no projeto, ao lado do script da frase.

**Pros:** o aluno não precisa saber onde está o pacote.

**Cons:** um projeto adulterado conferiria a si mesmo; a ficha decide que o `verificar` roda pela pasta do SDD Open.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | ASSUMIDO — 2026-12-12, depois que o Roberto pediu o pipeline autônomo até o release; a abordagem segue as decisões da ficha |
| **Reasoning** | única que respeita as duas decisões da ficha (frase por script que lê o registro; `verificar` pela pasta do pacote) |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Data e tipo numa linha nova do registro | leitores escolhem linha pelo começo; nada quebra | juntar na `assinatura:`; usar a data do arquivo |
| 2 | Caminho do comando por presença de `~/sdd-open` | sempre verdadeiro na máquina; nada pessoal no git | gravar a pasta; texto genérico para todos |
| 3 | `verificar` compara tudo o que o registro cobre | um modelo ou script alterado engana tanto quanto uma skill | só skills; skills + scripts |
| 4 | `verificar` regrava `assinatura:` e a data só quando tudo passa | é o único caminho de sair do ⚠️ para quem está em dia | só ler; regravar com diferença |
| 5 | Comparação contra a versão do registro, não a última | senão toda versão nova viraria "diferença" (ASSUMIDO: convenção óbvia) | comparar com a última |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| `verificar` restaurar os arquivos que diferem | apagaria edição legítima do aluno; o `upgrade` já sabe lidar com elas | Yes |
| Frase em inglês | as skills são em português | Yes |
| Pendência: `~/sdd-open` em pasta do Windows com apóstrofo | não é da frase nem do `verificar`; anotada na ficha para frente própria | Yes |
| Pendência: `verify-gate.sh` grava `exit: 0` quando interrompido | idem | Yes |
| Frase nas skills avulsas (`/sdd-kb`, `/sdd-roadmap`…) | não começam frente; a ficha fala em "quando a frente começa" e "todas as fases" | Yes |
| Comparar arquivos a cada uso ("✅ origem conferida") | já descartado na ficha | No |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Perguntas abertas A1 e A2 (dados do registro e caminho) | ✅ | escolheu a recomendada nas duas | No |
| O que o `verificar` compara e quando regrava | ✅ | escolheu a recomendada nas duas | No |
| Perfil de risco | ✅ | "ok" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O aluno não vê se a assinatura do SDD Open foi conferida no projeto dele, e quem está na última versão não tem como
conferir nem como checar, quando quiser, se as skills e os scripts ainda são os publicados.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno que instalou pelo guia | não sabe que a conferência existe nem se ela passou |
| Aluno que instalou sem `gh`, pela `main` ou antes da v2.47.1 | fica "não conferida" sem saber, e o `upgrade` em dia não resolve |

### Success Criteria (Draft)
- [ ] Ao começar uma frente (brainstorm ou define), o aluno vê a frase 🔏 com "instalação", "atualização" ou "verificação", a versão e a data, lidas do registro.
- [ ] Com o registro sem `assinatura: conferida`, a frase ⚠️ aparece em todas as fases.
- [ ] O comando da frase aponta para `~/sdd-open` só quando essa pasta tem o `sdd-open.sh`.
- [ ] `verificar` com tudo igual: diz "tudo igual ao publicado" e regrava só `assinatura:` e a linha da data.
- [ ] `verificar` com diferença: lista o que mudou (até 10, "e mais N"), lembra que pode ser edição do aluno, não escreve.
- [ ] `verificar` sem `gh`, sem rede ou sem Release: diz "não conferida" com o motivo e não escreve.
- [ ] Nenhum texto promete que a skill é segura.

### Constraints Identified
- bash 3.2, Git Bash no Windows; só o pacote escreve o registro; o registro continua legível pelos leitores antigos.
- Decisões da F51: sem `gh`/rede/Release avisa e segue; reprovou ⇒ para antes de escrever.
- Limite aceito: uma skill adulterada pode imitar a frase.

### Out of Scope (Confirmed)
- Restaurar arquivos; frase em inglês; as duas pendências da 1ª etapa; a frase em skills avulsas.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 (2 abertas da ficha + 3 de descoberta) + perfil de risco + amostras |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 3 |
| Duration | ~1 h |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_ASSINATURA_VERIFICAR.md`
