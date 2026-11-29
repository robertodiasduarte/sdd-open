# BRAINSTORM: F33 Roadmap — ordem de execução de frentes, features e fatias

> Sessão de exploração antes do Define. Entrada: `sdd/features/ESCOPO_F33_ROADMAP.md` (escopo, medição, decisões
> D1–D8 e propostas P1–P12) e `sdd/features/PESQUISA_F33_ROADMAP.md` (dez ferramentas lidas na fonte).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33_ROADMAP |
| **Date** | 2026-11-29 |
| **Author** | brainstorm-agent, com as decisões do Roberto |
| **Status** | Ready for Define |
| **Base** | `origin/main` = `a2923d4` (`v2.30.0`, F32 publicada durante a sessão; a branch foi rebaseada) |

---

## Initial Idea

**Raw Input:** "sinto falta do controle de execução do roadmap de frentes, features, slices. O próprio sdd-open é
um projeto grande e infinito, e às vezes me perco na ordem de execução de frentes e slices." (Roberto, 29/11)

Três perguntas sem resposta por comando: **o que eu faço agora?** · **o que está aberto e esquecido?** · **o plano
escrito ainda é verdade?**

**Context Gathered:**
- A tabela *Estado das frentes* (`sdd/features/PLANO_F4_F15_CONSOLIDADO.md`) é à mão e descolou: sem linha da F25,
  sem futuro, data do cabeçalho errada. A linha da F33 (🔨) entrou nesta sessão (`e79d6e4`). A F32 ganhou a dela com
  a `v2.30.0`; **a F25 continua sem linha** e fica sem linha inventada.
- O disco sozinho não basta (escopo §2.2): ordem e pertinência não existem nele; 27 features do Open são anteriores
  ao ledger.
- A fatia aparece em dois jeitos: id próprio (`F23B2_MODELO_POR_PAPEL`) e `slice_id` no ledger (`s1`–`s3` da F30).
  **Medido nesta sessão:** a fatia com id próprio também grava `slice_id` (`b2_v2.21.0.yaml`, `estado: parcial`), e o
  `parcial` dela quer dizer "a **frente** F23 tem mais por vir", não "a B2 está incompleta".
- O ledger já tem `estado: pausa` ("a frente parou e por quê", `sdd-release/references/ledger.md:53`); nenhum ledger
  do Open usa.
- A `main` do Open não tem proteção no GitHub (consulta à API em 29/11); o checkout principal do privado é só leitura.
- O python3 da biblioteca padrão não lê YAML: o `slot.sh` lê o `sdd/config.yaml` com expressão regular.
- O `trilha.sh` mede o diff **fora** dos documentos do SDD: uma frente nova só com BRAINSTORM/DEFINE mede 0 linhas e
  passaria por conserto pequeno (achado que corrigiu a P10).
- `docs/roadmap.md` (EN e pt-BR) vai no pacote (`MANIFEST.txt`): dois temas públicos, sem frente nem fatia.
- Estado do Open em 29/11: 4 worktrees (principal, F32 ×2, F33); 42 branches, 36 contidas na `main`, 6 fora (4 de
  05 a 10/11, `feat/f32-kb-wiki`, `feat/f33-roadmap`); 15 features com ledger, as três da F23 em `parcial`, o resto
  `shipado`.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/roadmap.sh` (+ python3 embutido), molde da fila em `sdd/templates/`, skill `.agents/skills/sdd-roadmap/` (S2) | Arquivo novo do pacote: duas linhas no `.gitattributes` e entrada no `MANIFEST.txt` (G3 do publish-gate) |
| Modelo de script | `sdd/bin/slot.sh` (bash 3.2 + python3 stdlib, `RESULTADO:` e exit codes da convenção) | Mesmo contrato de saída e mesmo cuidado de UTF-8/`\n` do F16W2 |
| Leitores existentes | ledgers `sdd/releases/{F}/{slice}_{versão}.yaml`, `sdd/archive/{F}/`, `trilha.sh` | Ler, não reescrever; a fase vem dos documentos |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | D1 — Convenção de fatia daqui em diante? | **(c)** os dois jeitos valem (id próprio e `sN` no ledger); a fila diz a que frente cada feature pertence; "acabou" é medido **por frente** | Script lê os ledgers de todas as features listadas; nada do passado é renomeado |
| 2 | D3 — Quem escreve a fila, e onde? | **(a)** só na branch padrão, por script, com um OK de push | Uma fila vista por todas as worktrees; gravação nasce na S2; `lint` reprova fila alterada fora da padrão |
| 3 | D2 — Formato da fila? | **(a)** markdown com listas e **leitor estrito** | Chave desconhecida reprova com linha e conserto; isso também barra campo de status |
| 4 | D4 — Linha de corte? | **(c)** tag ou data, as duas convertidas num commit, regra única; corte que não resolve bloqueia | Feature é passado se o 1º documento dela já estava no commit do corte |
| 5 | D5 — Onde fica "encerrada sem ledger" e "descartada"? | **(a)** na fila, `- decisao: encerrada|descartada AAAA-MM-DD, motivo` | Sem mudança na release nem nos leitores do ledger; worktree aberta vence a decisão |
| 6 | D6 — Aviso de frente parada? | **(a)** sem aviso; o `estado` mostra a data do último movimento | O A11 dá o dado para calibrar um aviso depois |
| 7 | D7 — Destino da tabela, do cronograma e do `docs/roadmap.md`? | **(a)** tabela e cronograma congelam com ponteiro para a fila (S2); `docs/roadmap.md` fica; a fila do Open sai do pacote (`export-ignore`) | Uma fonte só para o futuro; histórico preservado |
| 8 | D8 — `lint` reprova ou avisa? | **(a)** reprova erro de escrita na fila, avisa descolamento do disco | Fila sempre válida; nenhuma release presa por decisão pendente |
| 9 | P4, P6, P7, P10 | Confirmadas; P6 ajustada (S1 só lê, verbo de gravação na S2); P10 com o conserto (conserto pequeno **e** nenhum documento de fase novo) | Ver Key Decisions |
| 10 | Avaliação contra práticas de SDLC (pedido do Roberto antes de confirmar) | Entram G1 `por que:`, G2 contagem de frentes abertas, G3 gravação concorrente segura, G4 `formato: 1`, e a decisão nova **D9** `branch:` | Ver Key Decisions e YAGNI |
| 11 | Amostra: a saída esperada dos três comandos no Open de hoje está certa? | Sim, com três regras novas (espera = posição; worktree aberta ignora o corte; fase lida na branch da frente aberta) | Telas viram fixtures e casos do Define |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem vê o repositório vê a fila. No Open o repositório é público e a fila do Open **pode ser pública** (Roberto, 29/11), como o plano já é; o `export-ignore` a tira só do pacote. A saída do `roadmap.sh` (nomes de branch e de pasta) aparece só no terminal de quem roda; nada é gravado |
| Quem pode mudar? | Quem tem push na branch padrão, sempre pelo script, com o OK do Roberto (S2). Numa worktree, ninguém: o `lint` reprova a fila alterada fora da padrão |
| Quanto alguém pode pedir? | Nada pago e nenhum login. O `roadmap.sh` só lê o git local, sem rede. A rede entra só na gravação da S2: busca e push da padrão, no máximo uma nova tentativa (G3) |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | disco do Open: `sdd/features/`, `sdd/archive/`, `sdd/releases/`, `git worktree list`, branches | 42 features, 15 com ledger, 4 worktrees, 42 branches | Os três formatos de fatia: F23B2, `s1`–`s3` da F30, `s2` da F30 em cinco versões |
| Ground truth | `sdd/reports/evidence/F33_ROADMAP/prototipo-derivar.open.txt` | 1 | Mostra o erro a evitar (casar worktree pelo nome: 2 de 2 errados). Protótipo descartável: não reaproveitar sem teste |
| Ground truth | contagens do privado (escopo §2.2) | só números | 84 features, 26 `parcial`, 36 de 49 worktrees sem casamento pelo nome |
| Output examples | seção "Saída esperada" abaixo | 4 telas | Escritas à mão na sessão e aceitas pelo Roberto |
| Related code | `sdd/bin/slot.sh`, `sdd/bin/trilha.sh`, `sdd-release/references/ledger.md` | 3 | Contrato de saída, regra da trilha curta, esquema do ledger |

**How samples will be used:** as quatro telas e a fila de exemplo viram fixtures (repositório git temporário) e
casos de aceite do Define; o disco real do Open e do privado entra no A11, só leitura.

### Saída esperada no Open (aceita em 29/11)

Fila de exemplo (a real nasce na S2):

```markdown
formato: 1
corte: v2.30.0

## F33 Roadmap
- features: F33_ROADMAP
- branch: feat/f33-roadmap
- por que: sem a fila, eu me perco na ordem das outras frentes

## F34 Smoke com Playwright
- depois de: F33
- features: F34_SMOKE_PLAYWRIGHT
- por que: decisão R2 de 29/11, vem depois do roadmap

## F23 Economia mensurável
- features: F23_ECONOMIA_MENSURAVEL, F23B2_MODELO_POR_PAPEL, F23B3_CADEIA_REVISAO
- proxima: Grupo A (A1 a A4)
- por que: em espera desde 17/11 ("talvez nem precise"); reavaliar antes de abrir
```

`bash sdd/bin/roadmap.sh estado`

```text
Roadmap · corte v2.30.0 (a2923d4, 29/11) · fila lida da origin/main

#  Frente                      Fase         Fatias publicadas            Onde                        Último movimento
1  F33 Roadmap                 Brainstorm   —                            worktree feat/f33-roadmap   29/11
2  F34 Smoke com Playwright    —            —                            — · espera F33              —
3  F23 Economia mensurável     Design       s1 v2.18.0 · b3 v2.19.0 ·    —                           17/11
                                            b2 v2.21.0 (parcial)
                                            próxima: Grupo A (A1 a A4)

2 frentes abertas (F33, F23) · 1 na fila sem começar (F34)
RESULTADO: OK
```

`bash sdd/bin/roadmap.sh proximo`

```text
PROXIMO: F33 Roadmap · próxima ação: Define · na worktree feat/f33-roadmap
→ /sdd-define sdd/features/BRAINSTORM_F33_ROADMAP.md
RESULTADO: OK
```

`bash sdd/bin/roadmap.sh lint`

```text
⚠️  AVISO · worktree sem linha na fila: feat/f32-kb-wiki (~/rdd-worktrees/sdd-open-f32-kb-wiki),
    último movimento 29/11, com trabalho que não está na main.
    → inclua na fila (skill sdd-roadmap) ou feche a worktree.

Ignorados: 4 branches anteriores ao corte · 36 branches já na main · 1 worktree de conserto pequeno
(f32-publicar) · 12 features publicadas até o corte (F16W2 … F32, e mais 2)
1 aviso, 0 erro
RESULTADO: OK
```

Reprovação (D8), com `depois de: F35` na F34:

```text
🛑 ERRO · sdd/ROADMAP.md, linha 11: "depois de: F35" aponta para uma frente que não está na fila.
    → corrija para uma frente existente ou apague a linha.
1 erro
RESULTADO: REPROVADO   (exit 2; o proximo, com a mesma fila, sai 20, bloqueado)
```

O que a amostra prova: a F25 não gera aviso (publicada antes do corte); o único aviso real é a worktree
`feat/f32-kb-wiki`, que guarda o plano da documentação por área das features — o "aberto e esquecido" da pergunta 2.

---

## Approaches Explored

### Approach A: fila curta escrita por pessoa, estado derivado na hora ⭐ Recommended

**Description:** `sdd/ROADMAP.md` guarda só o que uma pessoa decide (ordem, pertinência, dependência, branch,
decisão, porquê). `roadmap.sh` deriva fase, fatias e "aberto" de documentos, ledgers, worktrees e branches, a cada
chamada.

**Pros:**
- Nada para esquecer de atualizar; uma fonte só; responde às três perguntas.
- Copia o que funcionou na pesquisa (um escritor só, status fora do arquivo de ordem, falha fechada) e usa o ledger,
  a peça que nenhuma das dez ferramentas tem.

**Cons:**
- Cada chamada lê o git (segundos no privado; medir no A11).
- A fila pede um OK de push a cada mudança.

**Why Recommended:** é o único desenho em que o status não pode descolar, porque não é gravado.

### Approach B: fila mais um arquivo de estado gerado pela release

**Description:** a release grava `sdd/roadmap-estado.json`; o script só lê o arquivo.

**Pros:** leitura instantânea.

**Cons:** é o "arquivo de estado paralelo" que o `RESUMO_ETAPA.md` proíbe; envelhece entre releases e não vê a
worktree aberta; repete o BMAD v6 e o `STATE.md` do GSD.

### Approach C: sem fila, tudo adivinhado do disco

**Description:** só o script, casando worktree e feature pelo nome.

**Pros:** nenhum arquivo novo.

**Cons:** medido e insuficiente — 2 de 2 worktrees erradas no Open; não distingue terminada, abandonada e "tem mais
por vir" em 27 features antigas; não existe ordem no disco.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-11-29, nesta sessão |
| **Reasoning** | É o desenho que as nove decisões montaram; B e C repetem falhas medidas |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| R1 | O controle entra no Open como frente própria (antes da sessão) | Pedido do Roberto | Privado ou starter |
| R2 | Vem antes do smoke com Playwright (antes da sessão) | Idem | — |
| D1 | Os dois jeitos de fatia valem; a fila declara a pertinência; "acabou" é por frente | Custo de construção igual ao de um formato só, porque o passado obriga a ler os dois | Só `sN`; só id próprio |
| D2 | Markdown com listas, leitor estrito | Legível para o aluno; o leitor caseiro é necessário em qualquer formato; recusa campo de status | YAML |
| D3 | A fila só muda na branch padrão, por script, com OK de push | Uma fila vista por todas as worktrees; número da frente em série | Cada frente na própria branch (incidente de 10/11); um arquivo por frente |
| D4 | Corte por tag ou data, convertido num commit; não resolve ⇒ bloqueia | Serve a projeto com e sem versão, com uma regra só | Só tag; só data |
| D5 | `decisao: encerrada|descartada AAAA-MM-DD, motivo` na fila | Decisão de pessoa, não entrega; não mexe na release | Ledger de encerramento |
| D6 | Sem aviso de frente parada; o `estado` mostra o último movimento | Fato sem limite inventado | N fixo; slot |
| D7 | Tabela e cronograma congelam com ponteiro (S2); `docs/roadmap.md` fica; fila do Open fora do pacote | Uma fonte só; sem ela fora do pacote, o roadmap "ligaria" em todo projeto (contra a P11) | Manter vivos; gerar a tabela |
| D8 | `lint` reprova erro de escrita e avisa descolamento | Fila sempre válida sem travar release por decisão pendente | Tudo avisa; tudo reprova |
| D9 | `- branch:` na linha da frente, gravado na abertura pela `sdd-new-session` (S2) | Vínculo declarado; casar pelo nome errou 2 de 2 | Arquivo na worktree; casar pelo nome |
| G1 | `- por que:` opcional (uma linha) | O cronograma congelado tinha o porquê; sem a chave, seria retrocesso | — |
| G2 | O `estado` termina com "N frentes abertas", sem limite | WIP visível (Kanban), sem limite chutado | Limite de WIP |
| G3 | Gravação na padrão busca, grava, e com push recusado refaz uma vez; na 2ª recusa para; nunca força | Duas sessões abrindo frente ao mesmo tempo | "max+1" sem conferência |
| G4 | 1ª linha `formato: 1`; versão desconhecida é recusada com o conserto | O `upgrade` (F22) precisa saber o formato que tem na mão | — |
| P1–P3, P5, P8, P9, P11, P12 | Confirmadas pelas decisões acima | — | — |
| P4 | A fila diz só a próxima fatia (`proxima:`), nunca o total | Regra da `sdd-handoff` | "2 de 3" |
| P6 | A S1 só lê; o verbo que grava nasce na S2 | Provar a leitura sem risco de escrita | Gravar já na S1 |
| P7 | Uma função só decide a próxima; `estado` e `proximo` concordam por teste | Defeito do Task Master (#1319) | — |
| P10 | Fica fora do `lint` só a worktree na trilha curta **e** sem documento de fase novo | O `trilha.sh` ignora documentos: frente nova mediria 0 linhas | Só a trilha curta |
| M1 | "Em espera" é posição na fila, não status | Sem status escrito | `decisao: em espera` |
| M2 | Worktree aberta ignora o corte; branch sem worktree respeita | `feat/f32-kb-wiki` é 17 s anterior à tag do corte e está aberta | Corte vale para tudo |
| M3 | A fase de uma frente aberta é lida na branch dela (pelo `branch:`), na padrão depois do merge | Senão a F33 apareceria sem fase | Ler só a padrão |
| V1 | O script não vai à rede; diz a idade da cópia da `origin/main` | Leitura rápida e que funciona sem internet | `git fetch` em toda chamada |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Prioridade automática, estimativa, datas, gráfico | Não respondem às três perguntas | Yes, com pedido |
| Sincronizar com GitHub Issues ou Projects | Serviço externo; o pacote é só arquivos | Yes, frente própria |
| Aviso de frente parada com N dias (D6) | Limite sem dado | Yes, com o número do A11 |
| Limite de frentes abertas (G2) | Idem | Yes, com dado |
| Total de fatias "2 de 3" (P4) | Escopo muda; vira status | No |
| `decisao: em espera` | Espera é posição | No |
| Ledger de encerramento (D5) | Mexe na release por caso raro | Yes, se a fila não bastar |
| YAML; um arquivo por frente (D2, D3) | Leitor caseiro com mais arestas; conflito de ordem | No |
| Tabela gerada a partir da fila (D7) | Estado gravado em arquivo | No |
| Gerar o `docs/roadmap.md` pela fila | Público e propósito diferentes | Yes, se os temas virarem frentes |
| Meta de resultado e lead time por frente | Fora das três perguntas | Yes; lead time derivável do ledger |
| "Não pareia com" (coluna do cronograma) | Raro; o `lint` já acusa trabalho antes da dependência | Yes |
| Reescrever fichas e ledgers antigos | O corte cobre o passado | No |
| Verbo que grava a fila na S1 | Não sai do escopo: vai para a S2 (P6) | Já previsto |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Avaliação contra práticas de SDLC (pedido do Roberto) | ✅ | Aceitou G1–G4 e D9 | Yes: 5 itens entraram |
| Amostra: saída esperada dos três comandos | ✅ | Aceita, com as três regras | Yes: M1–M3 |
| Bloco 1 — o que muda no dia do Roberto | ✅ | Certo | No |
| Bloco 2 — regras do script, gravidades, exit codes | ✅ | Certo, inclusive "não vai à rede" | Yes: V1 |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
Quem toca várias frentes no SDD Open não tem, por comando, a resposta para "o que faço agora?", "o que está aberto e
esquecido?" e "o plano escrito ainda é verdade?", porque a ordem e a pertinência só existem em listas à mão que
descolam do repositório.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Roberto, no Open e no privado | Perde a ordem de frentes e fatias; tabela à mão descolada; roadmap do privado na memória de um agente |
| Aluno com várias features (starter, S2) | Mesmo problema em escala menor, sem pagar nada se tiver uma feature só |

### Success Criteria (Draft)
Os A1–A11 do escopo §7 continuam, mais:
- [ ] A12: o leitor estrito reprova `formato` desconhecido, chave desconhecida e `decisao` fora de `encerrada|descartada` (G4, D2, D5).
- [ ] A13: a feature listada em duas frentes reprova; `encerrada` com worktree aberta só avisa e a frente aparece aberta (D5, P8).
- [ ] A14: o `estado` marca a mesma frente que o `proximo` devolve, em todas as fixtures (P7).
- [ ] A15: uma worktree só com documentos de fase e sem linha é acusada; a de conserto pequeno não (P10 consertada).
- [ ] A16: uma worktree aberta anterior ao corte é acusada; a branch sem worktree anterior ao corte é ignorada (M2).
- [ ] A17: a fase de uma frente aberta vem da branch declarada em `branch:` (M3).
- [ ] A18: corte por data e por tag chegam ao mesmo commit na fixture; tag inexistente sai `20` (D4).
- [ ] A19: o `estado` mostra a idade da cópia da `origin/main` e nenhum comando acessa a rede (V1).
- [ ] A20: o pacote montado não contém o `sdd/ROADMAP.md` do Open e contém o molde (D7).
- [ ] A21: as quatro telas da amostra são reproduzidas a partir de uma fixture com o mesmo estado.
- [ ] S2: a gravação refaz uma vez com push recusado e para na 2ª, sem `--force` (G3); a `sdd-new-session` grava `branch:` (D9).

### Constraints Identified
- bash 3.2 + python3 stdlib, como o `slot.sh`; suíte do Windows (F16W).
- Fonte das skills em `.agents/skills/`; cópias por `sdd-open.sh sync`; starter só pela geração da tag (F17).
- Arquivo novo do pacote: `.gitattributes` e `MANIFEST.txt`; publish-gate sobre o pacote montado
  (`P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P"`).
- Nenhuma atualização depende de instrução em prosa para o agente (P12).
- Do privado, só contagens no repositório (A11).
- Versão: a próxima depois da `v2.30.0`, conferida com `git ls-remote --tags origin` antes da release.

### Out of Scope (Confirmed)
- Tudo da tabela YAGNI acima.
- O smoke com Playwright (anexo A do escopo, frente F34) e a documentação por área das features.
- A linha da F25 na tabela antiga.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 11 (D1–D8, P4/P6/P7/P10, avaliação SDLC, amostra) + perfil de risco |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 14 |
| Validations Completed | 4 |
| Duration | 1 sessão (29/11) |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F33_ROADMAP.md`
