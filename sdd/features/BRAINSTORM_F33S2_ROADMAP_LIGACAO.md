# BRAINSTORM: F33 S2 — a fila de frentes ligada ao fluxo

> Sessão curta de exploração antes do Define, em modo autônomo (pipeline pedido pelo Roberto). Entrada:
> `sdd/features/ESCOPO_F33S2_ROADMAP_LIGACAO.md` (E1 a E8, S2-D1 a S2-D6, B1 a B10) e o Anexo B de
> `sdd/features/ESCOPO_F33_ROADMAP.md` (K1 a K12). Valem sem reabrir as decisões do `BRAINSTORM_F33_ROADMAP.md`
> (D1 a D9, G1 a G4, M1 a M3, V1, P1 a P12).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S2_ROADMAP_LIGACAO (frente F33, `slice_id: s2`) |
| **Date** | 2026-11-29 |
| **Author** | brainstorm-agent (modo autônomo), com as decisões K5 e K6 do Roberto |
| **Status** | Ready for Define |
| **Base** | `origin/main` = `d877d2b` (`v2.31.1`) |

---

## Initial Idea

**Raw Input:** ligar a fila de frentes (S1, só leitura) ao fluxo: quem grava a fila, as skills que a consultam e a
fila real do Open no lugar da tabela *Estado das frentes*.

**Context Gathered:**
- A S1 (`v2.31.1`) deu `sdd/bin/roadmap.sh estado|proximo|lint [--fila]`, só leitura, sem rede; o contrato
  (`sdd/WORKFLOW_CONTRACTS.yaml` › `roadmap`) e o AT-009 da S1 prometem que ele **nunca grava**.
- O Anexo B (K1 a K12) chegou depois do build da S1 e pesa: com ele inteiro, a S2 passaria de 15 critérios.
- O K5 está confirmado no código: `decisao: descartada` deixa a frente `encerrada`, e o `proximo_frente()` aceita
  isso como dependência satisfeita.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Gravador | `sdd/bin/roadmap.sh` é só leitura por contrato | script próprio `sdd/bin/roadmap-gravar.sh` (S2-D1) |
| Starter | `scripts/gerar-starter.py` copia a pasta **inteira** da skill (inclusive `references/`), salvo as de `scripts/starter/modos.tsv` (a `sdd-release` sai só do `references/MODO_INICIANTE.md`) | a opção (b) da S2-D4 ("`references/` que o starter não copia") parte de premissa falsa |
| Precedente | `versao-nova.sh` (F22, `sdd-new-session`) e os revisores (F28, `sdd-checar-ambiente`): frase ou bloco condicional à existência do script no Open, retirado do starter por `scripts/starter/trocas/<skill>.md` | o mesmo molde para as chamadas ao `roadmap.sh` |
| Tamanho | `sdd-new-session` 445 linhas, `sdd-release` 459, `sdd-handoff` 193, `sdd-checar-ambiente` 344; teto 500 (LM-038) | uma linha por skill; o roteiro vai para a skill nova |
| Perguntas | `test_decisoes_lint` fixa "42 pergunta(s) em 31 arquivo(s)" (LM-044) | cada `[Dn · …]` novo sobe a asserção |
| Emoji no Windows | `grep` de emoji falha no Git Bash (LM-059) | a `checar` procura um trecho ASCII da linha do `lint` |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | K5 — dependência descartada libera quem depende? | **Bloquear** (Roberto, 29/11): quem depende de frente descartada não é indicado pelo `proximo`; sem outra candidata, `proximo` sai `20` nomeando a linha; o `lint` avisa | muda o `roadmap.sh` da S1, com teste (K9 a) |
| 2 | K6 — o `proximo` indica frente nova com outra aberta abaixo? | **Preferir a aberta** (Roberto, 29/11): se a primeira candidata não começou e há candidata aberta abaixo, o `proximo` devolve a aberta e diz "há frente aberta abaixo desta; retome-a ou desça esta" (K12); o `estado` marca a mesma (P7) | muda a regra do AT-003 da S1, com teste (K9 b) |
| 3 | O Anexo B cabe na S2? | **Dividir** (decidido sozinho, recomendação do próprio escopo §6): a S2 leva E1 a E8 mais K5, K6, K12, K9, K10 e K11; K1, K2, K3, K4, K7 e K8 vão para a **S3** | S2 com ~12 ATs; o quadro, o JSON, o slot de publicar e o apetite (que muda o leitor estrito) não incham esta fatia |
| 4 | S2-D1 — onde mora o verbo que grava? | **(b)** `sdd/bin/roadmap-gravar.sh`. Evidência: contrato `roadmap` da S1 e AT-009 (nada é gravado), com sabotagem | o `roadmap.sh` continua só leitura; o gravador o chama para validar |
| 5 | S2-D2 — quem empurra? | **(a)** o script, só com `--push`, que a skill passa depois do OK (uma pergunta). Sem `--push`, mostra a mudança e sai sem enviar | B3 |
| 6 | S2-D3 — o starter recebe a fila? | **(b)** não. Evidência: o lint do gerador proíbe `sdd/bin/` no starter (LM-035); sem `roadmap.sh` lá, a fila não teria leitor. Pode voltar | trocas tiram as frases novas das 3 skills geradas |
| 7 | S2-D4 — como as skills chamam sem quebrar o starter? | **Medido** (`test_gerar_starter`: 34 testes, OK, 124 s): `sdd-release` livre (modo); nas outras 3, uma linha condicional a `sdd/bin/roadmap.sh` e uma troca por skill, como F22 e F28 | o teste do gerador entra no gate |
| 8 | S2-D5 — "não sei" onde entra a frente? | **(a)** fim da fila | a pergunta da `sdd-new-session` tem "não sei" = fim |
| 9 | S2-D6 — corte da fila do Open | **`v2.31.1`**: tudo até a S1 é passado; a F33 entra pela linha dela | E7 |
| 10 | Como o gravador monta a mudança sem tocar na pasta de ninguém? | **Plumbing do git** em vez de checkout temporário (decidido sozinho): lê `origin/<padrão>:sdd/ROADMAP.md`, aplica o verbo em memória, valida, e monta blob, árvore (índice temporário) e commit com `commit-tree`; push `<commit>:refs/heads/<padrão>`. Mesma garantia do E1 ("checkout temporário de `origin/<padrão>`") sem pasta nem worktree registrada | B2 mais forte: nada no disco de trabalho muda |
| 11 | Projeto sem remoto `origin`? | **ASSUMIDO**: o gravador sai `64` ("a fila só muda por push na padrão"); o aluno sempre tem GitHub (a `sdd-new-session` exige) | sem caminho de escrita local na `main` |
| 12 | E6 — como a `checar` sabe da worktree sem linha? | `checar.sh` roda `roadmap.sh lint` só se o script existe; exit 11 ⇒ nada; exit 2 ⇒ um item "a fila tem erro"; exit 0 ⇒ cada frente cuja linha do `lint` contém `worktree sem linha na fila: <branch> (` (ASCII, LM-059) ganha um item | contrato da linha fixado no `WORKFLOW_CONTRACTS.yaml` |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem vê o repositório vê a fila; a do Open é pública por decisão do Roberto (brainstorm da F33). Fica fora do pacote (`sdd/** export-ignore`) |
| Quem pode mudar? | Quem tem push na padrão, só pelo `roadmap-gravar.sh --push`, depois do OK pedido pela skill. Nunca `--force` |
| Quanto alguém pode pedir? | Nada pago e nenhum login novo. Rede só no gravador: 1 busca + 1 push, mais 1 busca + 1 push se o primeiro for recusado |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Fila de rascunho | `sdd/reports/evidence/F33_ROADMAP/OPEN_estado.log` | 3 frentes | F33, F34, F23; vira a fila real com corte `v2.31.1` |
| Precedente de condicional + troca | `scripts/starter/trocas/sdd-new-session.md`, `sdd-checar-ambiente.md` | 2 | molde das trocas novas |
| Cenários do ebook | Anexo B, K9 (a) a (d) | 4 | viram testes |

---

## Approaches Explored

### Abordagem A: gravador por plumbing + uma linha condicional por skill + skill `sdd-roadmap` com o roteiro ⭐ Recomendada
**Por quê:** a fila só muda num commit sobre a `origin/<padrão>` fresca, sem tocar em pasta nenhuma; as skills de
fase ganham uma linha cada (teto de linhas e starter protegidos); todo o "como conversar" mora numa skill só.
**Prós:** B2 por construção; trocas pequenas; P11 garantido pelo exit 11 do `roadmap.sh`. **Contras:** o hook
`pre-commit` do projeto não roda no commit da fila (a validação é o leitor estrito).

### Abordagem B: checkout temporário (`git worktree add --detach`) + commit comum
**Por que não recomendada:** registra e apaga uma worktree a cada gravação (o `lint` e a `checar` a veriam se o
processo morrer no meio) e escreve arquivos em disco sem ganho de garantia.

### Abordagem C: o `roadmap.sh` ganha os verbos de escrita
**Por que não recomendada:** quebra o contrato "só leitura" da S1 e mistura rede com um comando que promete não ir
à rede (V1).

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Abordagem A |
| **User Confirmation** | modo autônomo; K5 e K6 confirmados pelo Roberto em 29/11; o resto ASSUMIDO pela evidência acima |
| **Reasoning** | única que cumpre B2 sem disco e preserva o contrato da S1 |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| K5 | Dependência descartada bloqueia | Descartar não é entregar | Manter e documentar |
| K6 | O `proximo` prefere retomar a aberta | Menos trabalho pela metade (o ebook ensina abertas no topo) | Ordem pura da fila |
| S3 | K1, K2, K3, K4, K7, K8 numa fatia S3 | Peso; o K7 muda o `formato` da fila | Tudo na S2 |
| S2-D1 a D6 | (b), (a), (b), medido, (a), `v2.31.1` | Tabela de perguntas | — |
| E1' | Plumbing em vez de checkout | B2 por construção | Worktree temporária |
| Verbos | `criar --de`, `incluir`, `feature`, `mover`, `editar` (inclui `--branch`, o "vincular"), `encerrar`, `descartar` | Cobrem o E2 e o E7 com uma regra de escrita só | Um verbo por chave |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| K1, K8 `quadro` | Outra forma de mostrar o `estado`; não liga nada ao fluxo | Yes — S3 |
| K2 `--json` | Só serve ao slot de publicar | Yes — S3 |
| K3, K4 slot `roadmap.publicar_cmd` | Plataforma fora do Open; depende do JSON | Yes — S3 |
| K7 `apetite` | Muda o leitor estrito (e talvez o `formato`) | Yes — S3 |
| Fila no starter (S2-D3) | Sem leitor lá; P11 já protege o aluno | Yes, com pedido |
| Escrita local sem `origin` | Aluno sempre tem remoto; escrever na `main` local suja a pasta principal | Yes, com caso real |
| Verbo `vincular` separado | `editar --branch` faz o mesmo | No |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| K5 e K6 (decisões de produto) | ✅ | Bloquear; preferir a aberta | Yes |
| Divisão S2/S3 e medições S2-D1 a D6 | ✅ (no relatório da sessão) | modo autônomo: ASSUMIDO | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A fila de frentes da S1 só é lida: ninguém a grava com segurança, nenhuma skill a consulta, e o Open ainda decide a
ordem por uma tabela à mão. Além disso, a S1 indica frente que depende de outra descartada e pode mandar abrir frente
nova com outra aberta.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Roberto, no Open e no privado | Grava a fila à mão; a tabela descola |
| Aluno com uma feature | Não pode pagar nada: sem a fila, nada muda |

### Success Criteria (Draft)
- B1 a B10 do escopo, mais: K5 (descartada bloqueia), K6 (preferir a aberta, com a frase do K12), K9 (a) a (d) como
  testes, K10 no roteiro da `sdd-roadmap`, K11 na seção "Como usar a fila" dos docs EN e pt-BR.

### Constraints Identified
- bash 3.2 + python3 stdlib; suíte no Windows; `print` de teste só com cp1252.
- Teto de 500 linhas; starter gerado (trocas); `test_decisoes_lint`; versão de cada skill tocada; skill nova com
  `MANIFEST.txt`, `bin/sdd-open.sh sync`; repositório público.

### Out of Scope (Confirmed)
- S3 (K1, K2, K3, K4, K7, K8); YAGNI da F33; F34.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 2 ao Roberto (K5, K6) + 10 respondidas pela evidência (ASSUMIDO) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 7 |
| Validations Completed | 2 |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F33S2_ROADMAP_LIGACAO.md`
