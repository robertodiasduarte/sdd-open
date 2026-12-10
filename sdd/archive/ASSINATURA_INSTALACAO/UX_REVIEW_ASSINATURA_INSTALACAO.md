# UX REVIEW: Assinatura conferida na instalação e na atualização (F55, 1ª etapa)

> UX/CX review for `ASSINATURA_INSTALACAO` after DEFINE and before DESIGN

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_INSTALACAO |
| **Date** | 2026-12-09 |
| **Author** | ux-review-command |
| **DEFINE** | [DEFINE_ASSINATURA_INSTALACAO.md](../features/DEFINE_ASSINATURA_INSTALACAO.md) |
| **Status** | Ready for Design |
| **Lentes** | 2 recomendações · 0 alertas — não mudam o Status |

---

## UX Summary

A interface é texto: os comandos que o aluno copia, as mensagens do `init`, do `upgrade` e do `doctor`, e a seção da assinatura nos READMEs. O maior risco é o aluno precisar saber em que estado está a pasta dele ("instalei pela main ou pela publicada?") para escolher o comando. A recomendação mais forte: **um bloco só de atualizar, igual para todos**, que leva à versão publicada quem está na `main`, na `publicada` ou numa tag.

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | Aluno que copia os comandos do guia ou pede ao agente para rodá-los; em geral nunca usou git |
| **User Goal** | Instalar e atualizar sem decidir nada sobre versões |
| **Primary Pain** | Recebe "não conferida — a versão do clone não tem Release" e não sabe o que fez de errado |
| **Business/CX Goal** | Confiança: o que o README promete é o que a tela mostra |
| **Device/Context** | Mac ou Windows (Git Bash), uma vez por projeto e a cada versão nova; muitas vezes sem terminal interativo |

---

## Journey Map

| Step | User Intent | Emotion/Risk | Interface Need |
|------|-------------|--------------|----------------|
| Before | Lê o guia ou o README | não sabe o que é branch | o comando já traz `-b publicada`; nenhuma escolha |
| Entry | Copia o `git clone` | a pasta `~/sdd-open` já existe (2º projeto) e o git responde em inglês | 1 linha no guia: já tem a pasta, use os comandos de atualizar |
| Core Action | `init --dry-run`, depois `init` | a conferência baixa 2 MB, e a tela parece parada | a linha `… assinatura: conferindo` antes do download |
| Feedback | Lê o plano | 30 linhas de plano escondem o resultado | a linha da assinatura vem depois do resumo do plano, perto da pergunta |
| Recovery | Não conferiu ou reprovou | "fiz algo errado?" | motivo e conserto; na reprovação, "Nada foi escrito no projeto" |
| Interrupção → Retomada | Instalou com a pasta na `main` | achar que precisa reinstalar | os comandos de atualizar resolvem, sem reinstalar |
| Completion | `RESULTADO: INSTALADO` | — | o registro guarda a linha `assinatura:` |
| Follow-up | Sai versão nova | repete o comando antigo, só `git pull` | o aviso do `doctor` mostra os comandos novos |

---

## UX/CX Findings

| Priority | Area | Finding | Recommendation |
|----------|------|---------|----------------|
| MUST | Self-Evident | Um comando para quem está na `main` e outro para quem está na `publicada` obrigaria o aluno a saber onde está | um bloco só: `fetch`, `checkout publicada` e `pull`. O gate o executa a partir de 6 estados da pasta (a versão 1.1, só com `pull` e `checkout`, parava numa versão velha em 2 deles) |
| MUST | Confiança | Os READMEs e o quickstart põem o pacote em `/tmp`, que o sistema limpa. Com a conferência no `init` e no `upgrade`, um arquivo apagado ali vira reprovação ("diferem do pacote publicado") | usar `~/sdd-open`, como o guia |
| MUST | CLI | As mensagens da F51 dizem "o upgrade segue" e "não atualize"; no `init` seriam falsas | "a instalação segue" e "não instale" no `init` |
| MUST | CLI | O conserto atual (`git checkout v2.46.1`) prende a pasta numa tag, e o próximo `git pull` falha | o conserto passa a ser o bloco de atualizar |
| MUST | Confiança | "Não precisa fazer nada: ele confere sozinho" é falso sem o `gh` ou fora da versão publicada | dizer as 3 condições e o que acontece sem elas |
| MUST | CLI | "Este pacote é mais velho que o projeto" soa como erro do aluno que veio da `main` | iguais: aceitar e dizer que nada muda nos arquivos; diferentes: dizer que é só esperar a próxima versão |
| MUST | CLI | Pasta pessoal com espaço (`/c/Users/Ana Silva`) quebra o comando colado | o caminho sai entre aspas simples quando tem espaço ou acento |
| SHOULD | Recovery | No 2º projeto, o `git clone` falha porque a pasta existe | 1 linha no guia |
| SHOULD | Clareza | O guia não diz que o `gh` é o que liga a conferência | 1 linha opcional com o link do passo que o instala |
| WONT | Eficiência | Trocar a pasta de branch sozinho | fora de escopo no DEFINE: o programa mostra, não executa |
| WONT | Continuidade | Repetir o resultado no fim do `init` e nas skills | é a 2ª etapa da F55 |

---

## North Star Checks (Premium + Self-Evident)

### Premium (padrão de qualidade percebida)

| Dimensão | Status | Evidência / Risco |
|----------|--------|-------------------|
| Hierarquia visual em 200ms | ✅ | a assinatura fica entre o resumo do plano e a confirmação |
| Densidade calibrada (respira) | ✅ | no máximo 2 linhas por resultado |
| Acabamento "shipada", não "MVP a polir" | ✅ | os comandos dos documentos são executados no gate (AT-001, AT-002) |
| Tipografia, movimento, microinterações, surfaces, estados vazios | N.A. | texto de terminal e Markdown |

### Self-Evident / Zero-Explanation

| Anti-padrão | Está presente? | Onde / como remover |
|-------------|----------------|---------------------|
| Tooltip-muleta | ✅ Não | — |
| Helper text explicando o óbvio | ✅ Não | o guia não explica branch; diz "a última versão publicada" |
| Estado ambíguo | ❌ Sim, hoje | "conferida" cobria só parte dos arquivos; o AT-006 fecha |
| Cor conflitando com semântica | ✅ Não | ✅ conferida · ⚠️ não conferida e segue · 🛑 parou |
| Onboarding/tour obrigatório | ✅ Não | — |
| Documentação como contrato de UX | ✅ Não | cada mensagem traz o próprio conserto |

**Teste do estranho:** copia 3 linhas para instalar e 3 para atualizar, sem trocar nada além do nome do agente.

**Teste do suporte:** "apareceu não conferida, é vírus?" → a mensagem diz o motivo e que a instalação segue. "Diz que meu projeto é mais novo, e agora?" → a mensagem diz que é só esperar.

---

## Gamification Strategy

```text
Gamification decision: Not recommended because instalar é tarefa rara e curta; um selo sugeriria que a skill é segura, o que a assinatura não prova.
```

---

## 60/30/10 Visual Strategy

N.A. — texto de terminal e Markdown renderizado pelo GitHub; o projeto não controla as cores.

---

## Surface Assignment

N.A. — sem surface visual própria.

---

## Interaction Requirements

| Requirement | Why It Matters | Priority |
|-------------|----------------|----------|
| Um comando por linha, sem `&&` entre os comandos de git | o PowerShell antigo recusa `&&` | MUST |
| A conferência roda antes da confirmação e de qualquer escrita | o aluno decide sabendo o resultado | MUST |
| Gamificação | ver acima | WONT |

---

## Required States

| State | Required UX |
|-------|-------------|
| Loading | `… assinatura: conferindo o pacote v<X> (baixa 2 MB da Release)` |
| Empty | N.A. |
| Error | reprovada: 🛑, causa, conserto, "Nada foi escrito no projeto", código 2 |
| Success | `✅ assinatura: …` (texto da F51) |
| Partial Data | projeto vindo da `main`: as 2 mensagens abaixo |
| Permission Denied | não ocorre: sem login |
| Disabled | não conferida: ⚠️ com motivo e conserto; segue |

---

## Content and Copy Guidance

Texto aprovado: o Build o copia literalmente. O inglês traduz; os comandos e as mensagens do terminal ficam iguais.

### Instalar e atualizar (READMEs)

````markdown
## Instalar (2 comandos)

```bash
git clone -b publicada https://github.com/robertodiasduarte/sdd-open.git ~/sdd-open
cd meu-projeto && bash ~/sdd-open/bin/sdd-open.sh init --vendors codex   # ou claude, gemini, cursor, kimi
```

(o parágrafo atual sobre o plano e a confirmação)

Para atualizar, de dentro da pasta do projeto:

```bash
git -C ~/sdd-open fetch
git -C ~/sdd-open checkout publicada
git -C ~/sdd-open pull
bash ~/sdd-open/bin/sdd-open.sh upgrade
```

Esses comandos sempre levam à última versão publicada, inclusive se você instalou antes pela `main`.
Não tem a pasta `~/sdd-open`? Rode antes o `git clone` de Instalar, acima.
````

Guia, quickstart e `upgrade.md` usam os mesmos comandos de git; o `upgrade --dry-run` continua antes do `upgrade` onde já estava. No guia, os passos de atualizar viram um bloco copiável.

### Guia do aluno, depois do passo do `git clone`

> O `-b publicada` baixa a última versão publicada. Já tem a pasta `~/sdd-open`, de outro projeto? Pule o `git clone` e rode os 3 comandos `git` de "Quando sair versão nova".

> O `init` confere a assinatura do pacote antes de instalar, se o programa `gh` estiver no computador ([como instalar](../../README.pt-BR.md#-conferir-a-assinatura)). Sem ele, o `init` avisa e instala do mesmo jeito.

### Seção da assinatura (READMEs), no lugar de "Se você atualiza pelo `sdd-open.sh upgrade`…"

> **Quando é automático.** O `sdd-open.sh` confere sozinho ao instalar (`sdd-open.sh init`) e ao atualizar (`sdd-open.sh upgrade`), se 3 condições valem: o pacote é uma versão publicada (os comandos de [Instalar](#instalar-2-comandos) cuidam disso), o `gh` está instalado (passo 1 abaixo) e há internet.
>
> - Conferiu: aparece `✅ assinatura:` e ele continua.
> - Faltou uma condição: aparece `⚠️ assinatura: não conferida`, com o motivo, e ele continua sem conferir.
> - Reprovou: aparece `🛑 assinatura:` e ele para, sem escrever nada no projeto.
>
> Se o motivo for "não tem Release", a sua pasta do SDD Open não está numa versão publicada: rode os comandos de atualizar.
>
> Os passos abaixo são para quem baixa o pacote à mão.

### Mensagens

`<segue>` é "a instalação segue" no `init` e "o upgrade segue" no `upgrade`. `<pasta>` sai entre aspas simples quando tem espaço ou acento.

| Caso | Mensagem |
|---|---|
| Conferindo, conferida, sem `gh`, `gh` antigo, sem rede | os textos da F51, com `<segue>` |
| Clone fora de uma versão publicada | `⚠️  assinatura: não conferida — a versão <vX-N-gsha> do clone não tem Release; <segue>.` |
| ↳ conserto no `upgrade` | `→ para usar a versão publicada: git -C <pasta> fetch, depois git -C <pasta> checkout publicada, depois git -C <pasta> pull, e repita o upgrade` |
| ↳ conserto no `init` | o mesmo, terminando em `e repita o init (se ele já instalou, rode o upgrade)` |
| Pacote sem versão conhecida (`init`) | `⚠️  assinatura: não conferida — não sei a versão deste pacote; a instalação segue.` / `→ baixe o pacote pelos comandos de instalar do README` |
| Reprovou a assinatura, no `init` | o texto da F51, com `não instale` no lugar de `não atualize` |
| Pasta difere | o texto da F51, com `status --ignored` |
| ↳ só sobra do Python | `→ são sobras do Python, de quando um script rodou nessa pasta. Apague: find <pasta> -name __pycache__ -type d -prune -exec rm -rf {} +, e rode de novo` |
| Pacote assinado que não abriu | `🛑 assinatura: não consegui abrir o pacote <vX> baixado para comparar com a pasta <pasta>. Nada foi escrito no projeto.` / `→ confira o espaço em disco e rode de novo` |
| Projeto da `main`, arquivos iguais | `ℹ️  versão: este projeto foi instalado pela main, com os mesmos arquivos da <vX> publicada; só o registro muda.` |
| Projeto da `main`, arquivos diferentes | `🛑 este projeto foi instalado pela main e tem arquivos que ainda não saíram numa versão publicada (projeto <vX-N-gsha>, pacote <vX>). Nada foi escrito.` / `→ não precisa fazer nada agora: quando sair a próxima versão, repita os comandos de atualizar.` |
| `doctor`, saiu versão nova, pacote num clone | `→ git -C <pasta> fetch`, depois `checkout publicada`, depois `pull`, depois `bash <pasta>/bin/sdd-open.sh upgrade --dry-run (mostra o plano sem escrever)` |
| `doctor`, projeto da `main` e pacote na mesma versão publicada | `ℹ️  este projeto foi instalado pela main — para passar à <vX> publicada: bash <pasta>/bin/sdd-open.sh upgrade` |
| ↳ com arquivos não publicados | `este projeto foi instalado pela main e tem arquivos que ainda não saíram numa versão publicada: quando sair a próxima versão, repita os comandos de atualizar` |

---

## Accessibility and Responsiveness

N.A. — sem superfície visual própria; todo símbolo vem com palavra.

### Responsiveness

| Concern | Requirement |
|---------|-------------|
| Mobile | comandos em bloco de código, que o GitHub rola na horizontal |
| Long content | até 3 nomes de arquivo na reprovação, como na F51 |

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|-------|--------|-----------|
| Escolhas por passo (Hick-Hyman) | RECOMENDAÇÃO | um bloco de atualizar para todos os estados da pasta |
| Retomada (Zeigarnik) | OK | os comandos podem ser repetidos sem efeito colateral |
| Convenção (Jakob) | RECOMENDAÇÃO | manter `git clone` e `git pull`, que todo tutorial ensina |
| Alcance, Progresso real, Destaque único, Agrupamento | N.A. | sem controles nem formulário |
| Sinal de validação real | OK | chamados com "não tem Release" ou "mais velho que o projeto" depois da publicação (meta: 0 em 30 dias) |

---

## Design Handoff

Concrete requirements for `/design`:

- Os textos acima são literais; mudança de redação volta para esta revisão.
- Um bloco só de atualizar em todos os documentos e mensagens.
- `~/sdd-open` no lugar de `/tmp/sdd-open` nos READMEs e nos quickstarts, inclusive no comando do `doctor`.
- Gamificação: nenhuma.
- (lente L2) Um caminho só para atualizar.
- Como medir depois: chamados com "não tem Release" (meta 0 em 30 dias).

Components likely needed:

- `assinatura_conferir` com o verbo (`init` ou `upgrade`)
- Regra do projeto vindo da `main` no `upgrade` e no `doctor`
- Textos dos 7 documentos

Acceptance notes:

- [ ] Os comandos dos documentos rodam como estão (AT-001, AT-002).
- [ ] Nenhuma mensagem do `init` fala em "upgrade segue" nem "não atualize".
- [ ] Nenhuma frase promete segurança (AT-010).
- [ ] **Premium** e **Self-Evident**: causa e conserto em toda mensagem; testes do estranho e do suporte aprovados.

---

## Open UX Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | ux-review-command | Versão inicial |
| 1.1 | 2026-12-09 | ux-review-command | Mensagem do pacote sem versão conhecida, caso achado no Design |
| 1.2 | 2026-12-09 | ux-review-command | Bloco de atualizar com `fetch`, `checkout` e `pull`; linha para quem não tem a pasta; sobra do Python; `doctor` do projeto da `main` com arquivos não publicados |
| 1.3 | 2026-12-09 | ux-review-command | Mensagem do pacote assinado que não abriu (revisão do código, rodada 4) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ASSINATURA_INSTALACAO.md`
