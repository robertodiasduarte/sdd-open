# BRAINSTORM: F33 S3 — o quadro e a ligação com fora

> Sessão curta de exploração antes do Define, em modo autônomo (pipeline pedido pelo Roberto). Entrada: o Anexo B de
> `sdd/features/ESCOPO_F33_ROADMAP.md` (K1 a K4, K7, K8, que o `BRAINSTORM_F33S2_ROADMAP_LIGACAO.md` mandou para cá) e o
> achado da abertura desta frente. Valem sem reabrir as decisões do `BRAINSTORM_F33_ROADMAP.md` (D1 a D9, G1 a G4,
> M1 a M3, V1, P1 a P12) e da S2 (K5, K6, S2-D1 a S2-D6).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S3_ROADMAP_QUADRO (frente F33, `slice_id: s3`) |
| **Date** | 2026-11-29 |
| **Author** | brainstorm-agent (modo autônomo), com as decisões K7 e "fila agora" do Roberto |
| **Status** | Ready for Define |
| **Base** | `origin/main` = `e042ea1` (`v2.32.0` + E7); a fila ganhou `F33S3_ROADMAP_QUADRO` em `6c989f7` |

---

## Initial Idea

**Raw Input:** a última fatia do Anexo B: o `roadmap.sh quadro` (K1, K8), o `--json` no `estado` e no `quadro` (K2), o
slot `roadmap.publicar_cmd` chamado no fim de três skills (K3, K4) e a chave `apetite` (K7).

**Context Gathered:**
- O `roadmap.sh` (922 linhas) deriva tudo numa passada: `DER[f.id]` com estado, fase, feature corrente, ledgers, onde
  e último movimento; `proxima_frente()` é a regra única (P7). O `quadro` e o `--json` são só outras saídas disso.
- O `roadmap.sh` promete "só leitura, sem rede" (contrato `roadmap`, AT-009 da S1, V1). Um comando do projeto que
  envia o JSON pode ir à rede: não cabe nele.
- O `slot.sh` roda os 4 slots de smoke e schema com o contrato `0 ok · 2 reprovou · 10 nada a medir`, arquivos no
  fim do comando e uma pasta comum. Publicar não reprova nada: o contrato não serve.
- Precedentes de saída para máquina: `metricas-diff.sh` (stdout só com o conteúdo, `RESULTADO:` no stderr) e
  `versao-nova.sh` (`20` "não conferida", "nunca bloqueia quem chama").
- Achado da abertura (conferido no código, `proxima_acao()` e `derivar()`): a fatia aberta numa worktree, com a
  feature corrente já com ledger `parcial`, dá fase `Release` e a ação "/sdd-new-session", que manda abrir a
  worktree que já existe. Na F33 a causa era dupla: a feature da S3 não estava na fila (gravada com o OK do Roberto,
  `6c989f7`; depois disso o `proximo` disse Brainstorm) e, no jeito de fatia com o mesmo id (`s1`, `s2` de uma
  feature só, D1), não há feature nova para gravar: a fase continua a do último ledger.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Leitor estrito | `CHAVES` fixa 6 chaves; desconhecida ⇒ erro com linha (Decision 3 da S1) | `apetite` entra na lista; o pacote antigo reprova a fila que a usar |
| Gravador | `ORDEM` das chaves e as opções de `incluir`/`editar` no `roadmap-gravar.sh` | `--apetite` nos dois verbos; a validação continua a do leitor |
| Caminhos | o `estado` imprime a pasta do `--fila` e o `proxima_acao()` monta `git worktree remove <caminho absoluto>` | o JSON não leva comando nem caminho; só o nome da branch |
| Skills | `sdd-new-session` 449 linhas, `sdd-release` 463, `sdd-handoff` 197 (teto 500, LM-038); as frases da fila já são condicionais e saem do starter por troca (S2) | uma frase a mais em cada, no mesmo molde |
| Slots | `docs/adaptation-guide.md` e `test_f15_slots_textos` fixam "os 4 slots" do `slot.sh` | o slot novo mora numa seção `roadmap:` do config, lido pelo script próprio |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | (a) Formato do quadro | **Seções verticais na ordem do Kanban**, `DEPOIS · PRÓXIMO · EM ANDAMENTO · PUBLICADO`, cada uma com a contagem e as frentes na ordem da fila; ▶ na frente do `proximo`. Fronteira (K8): Próximo = a frente do `proximo` se ela ainda não começou; Depois = as outras sem começar; Em andamento = abertas; Publicado = encerradas. Descartada fica fora das colunas, numa linha "Descartadas: …" (descartar não é publicar). Colunas lado a lado: recusado (largura do terminal, leitor de tela) | 1 AT (K1, K8) |
| 2 | (b) Contrato do `--json` | **Um documento só para `estado` e `quadro`** (o mesmo cálculo; muda só `"comando"`), `"formato": 1`, campos em ASCII, `id` da fila, datas ISO, nenhum caminho (nem do `--fila`), nenhum comando montado, nenhum nome de máquina ou pessoa; stdout só com o JSON e `RESULTADO:` no stderr (molde do `metricas-diff.sh`); sem fila ou com fila malformada, nada no stdout e o mesmo exit. Campo novo só por acréscimo (teste de formato) | 1 AT (K2) |
| 3 | (c) Slot `publicar_cmd` | **Script próprio `sdd/bin/roadmap-publicar.sh`**, não o `slot.sh` (contrato de smoke) nem o `roadmap.sh` (só leitura, sem rede). Lê `roadmap.publicar_cmd` do `sdd/config.yaml`; vazio, ausente ou sem fila ⇒ `11` sem frase; senão roda o comando por `bash -c` na raiz, com o JSON do `quadro` no stdin e teto de 60 s; `0` ⇒ uma linha "publicado"; qualquer outra coisa ⇒ **uma** linha de aviso e `20`; nunca para quem chama (molde do `versao-nova.sh`) | 1 AT (K3) |
| 4 | (c') Onde o slot é chamado (K4) | Fim da `sdd-new-session` (depois do Abrir frente), da `sdd-release` (item 18, depois do `proximo`) e da `sdd-handoff` (3b; chamada pela release, pula), cada uma com uma frase condicional ao script, que sai do starter pelas trocas da S2 | 1 AT (K4 + P11) |
| 5 | (d) K7, apetite | **Roberto (29/11): chave nova no formato 1.** `- apetite: <N> h`, `até AAAA-MM-DD` ou os dois (`20 h até 2026-12-15`); opcional; o leitor valida o molde e a data; `estado`, `quadro` e JSON mostram, sem calcular nada (nem "apetite vencido", recusado no adendo 2). A fila continua `formato: 1`; o pacote antigo reprova a fila que a usar, e o leitor novo diz, em chave desconhecida, que ela pode ser de versão mais nova do pacote | 1 AT (K7) |
| 6 | (e) A fatia aberta sem documento | **Consertar no leitor.** Frente aberta com a branch nascida depois do último ledger da frente (o ledger está na base comum com a padrão) e com commits fora da padrão: a fase é a do documento de fase mais avançado que a branch acrescentou ou mudou desde a base, das features da frente; nenhum ⇒ sem fase, e a ação é Brainstorm (`/sdd-brainstorm`). Cobre os dois jeitos de fatia (D1). E a `sdd-roadmap`, no Abrir frente de frente existente com feature nova, grava também a feature (o mesmo OK) | 1 AT; texto na `sdd-roadmap` |
| 7 | A S3 encerra a F33? | **Sim**: com ela o Anexo B acaba (K9 a K12 saíram na S2). Depois da Release conferida, `roadmap-gravar.sh encerrar F33` com o OK do Roberto | só papel |
| 8 | Quantos ATs? | **9** (K1/K8, K2 `estado`, K2 `quadro`, K3, K4, K7, gravador `--apetite`, achado (e), "continua passando") | não divide |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | O JSON sai no terminal de quem roda; só vai para fora pelo comando que o próprio projeto põe no slot. Ele leva os textos da fila (nome da frente, por que, próxima, motivo da decisão), que podem citar cliente: o doc diz isso, e quem escreve o comando decide o que envia (o Anexo B manda a plataforma enviar por padrão só fase, coluna, datas e id) |
| Quem pode mudar? | O slot é do `sdd/config.yaml` do projeto (versionado, revisado como código). O Open não traz nenhum comando nem endereço |
| Quanto alguém pode pedir? | Nada pago. O comando do slot roda no máximo uma vez por skill que o chama, com teto de 60 s |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Fila real | `origin/main:sdd/ROADMAP.md` (`6c989f7`) | 4 frentes | prova do quadro no Open: F33 e F34 em andamento, F35 e F23 depois/em andamento |
| Fixtures da S1 e da S2 | `tests/test_f33_roadmap.py`, `tests/test_f33s2_roadmap_ligacao.py` | 78 testes | o molde de repositório temporário (bare, clones, worktrees) |
| Achado (e) | esta worktree antes de `6c989f7` | 1 | "fase Release · /sdd-new-session" numa worktree recém-aberta |

---

## Approaches Explored

### Abordagem A: saídas novas no `roadmap.sh` + `roadmap-publicar.sh` próprio ⭐ Recomendada
**Por quê:** `quadro` e `--json` reaproveitam a derivação (P7, nenhuma fonte nova); quem chama o comando de fora é um
script à parte, que pode ir à rede sem quebrar o contrato do leitor.
**Prós:** o leitor continua só leitura; o slot tem um contrato que nunca para quem chama. **Contras:** um script a
mais no `MANIFEST.txt` e nos docs.

### Abordagem B: o slot pelo `slot.sh`
**Por que não recomendada:** o contrato dele é de smoke (`2` reprova, arquivos no fim do comando, pasta comum
esvaziada); "falha avisa e segue" contrariaria as frases da release sobre o `slot.sh`, e os textos fixam 4 slots.

### Abordagem C: `roadmap.sh publicar`
**Por que não recomendada:** o leitor deixaria de ser "só leitura, sem rede" (contrato e AT-009 da S1).

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Abordagem A |
| **User Confirmation** | modo autônomo; K7 e a gravação da feature na fila confirmados pelo Roberto em 29/11; o resto ASSUMIDO pela evidência acima |
| **Reasoning** | única que entrega K1 a K4 sem tocar no contrato do leitor |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| K1/K8 | Quadro em seções verticais; descartada fora das colunas | Mesmo cálculo do `estado`; descartar não é publicar | Colunas lado a lado; descartada em Publicado |
| K2 | Um JSON para os dois comandos, `formato: 1`, sem caminho nem comando | Um contrato só; nada do computador vaza | Dois esquemas |
| K3 | `roadmap-publicar.sh`, `11` vazio, `20` falha, teto 60 s | "nunca para a release nem a ficha" | `slot.sh`; verbo no leitor |
| K4 | Frase condicional nas 3 skills, fora do starter | Molde da S2 | Prosa sem script |
| K7 | `apetite` no formato 1 (Roberto) | Só acréscimo; quem não usa não vê diferença | Formato 2; sem chave |
| (e) | Fase da fatia aberta pelos documentos que a branch mudou | Cobre os dois jeitos de fatia | Só gravar a feature na abertura |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Apetite vencido, alerta por data | Adendo 2 recusou; D6 (sem aviso de parada) | Yes, com dado |
| Limite de frentes abertas, coluna "Parada" | Anexo B: continuam fora (G2, D6) | Yes, se o Roberto reverter |
| Filtro de campos no `roadmap-publicar.sh` (só id, fase, coluna) | O comando do projeto decide; o Open não conhece a plataforma | Yes, com pedido da plataforma |
| Carimbo de hora no JSON | O receptor sabe quando recebeu; tira o determinismo do teste | Yes, por acréscimo |
| Quadro em HTML | Saída de terminal basta; a plataforma desenha o dela | Yes |
| Publicar pelo `roadmap-gravar.sh` a cada gravação | K4 fixou os três pontos de chamada | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| K7, saldo da OpenRouter, gravação da feature da S3 na fila | ✅ | chave nova no formato 1; vai recarregar; gravar agora | Yes |
| Formato do quadro, JSON, slot, achado (e) | ✅ (no relatório da sessão) | modo autônomo: ASSUMIDO | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A fila mostra o estado só como lista e só para quem está no terminal: não há visão de quadro (o que vem depois, o
próximo, o que anda, o que saiu), nenhuma saída que outro programa leia, nenhum jeito de o projeto mandar o quadro
para fora, e o apetite não cabe na fila. E a fatia aberta numa worktree nova aparece como "Release", mandando abrir
a worktree que já existe.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Roberto, no Open e no privado | Quer o quadro e o JSON para a plataforma (frente própria no privado) |
| Aluno | Aprende Kanban pessoal e apetite pelo ebook; a ferramenta não mostra nenhum dos dois |

### Success Criteria (Draft)
- K1, K8: `roadmap.sh quadro` com as 4 colunas e a fronteira Próximo/Depois.
- K2: `--json` no `estado` e no `quadro`, contrato com teste.
- K3, K4: `roadmap-publicar.sh` e as 3 chamadas, sem nada mudar com o slot vazio.
- K7: chave `apetite` no leitor, no gravador e nas saídas.
- (e): fatia aberta sem documento dá Brainstorm, nos dois jeitos de fatia.

### Constraints Identified
- bash 3.2 + python3 stdlib; suíte no Windows; `print` de teste só com cp1252.
- Teto de 500 linhas; starter gerado (trocas); versão de cada skill tocada; script novo no `MANIFEST.txt`;
  repositório público.

### Out of Scope (Confirmed)
- A plataforma (edge, tabela, tela "Meu quadro"): frente própria no projeto privado.
- O YAGNI acima e o da F33.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 3 ao Roberto (K7, saldo, gravação da fila) + 5 respondidas pela evidência (ASSUMIDO) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 2 |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F33S3_ROADMAP_QUADRO.md`
