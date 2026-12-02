# BRAINSTORM: Relatório do app publicado que o aluno entende (F36 S5)

> Sessão exploratória para deixar claro o que se quer antes de escrever requisitos.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S5_SEGURANCA_APP_DIDATICO |
| **Date** | 2026-12-02 |
| **Author** | brainstorm-agent (decisões delegadas pelo Roberto: "avalie, recomende e siga a recomendação") |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** "O aluno, que não é técnico, precisa entender o resultado da conferência do app publicado e saber o que
fazer." Escopo do roadmap (F36, `proxima: S5`): (1) cada achado em 4 linhas do catálogo (o que é, por que importa, como
confirmar, o que fazer); (2) "verde enganoso": quando "nada achado" não quer dizer seguro; (3) nota de A a F por regra
fixa e explicada; (4) comparação com a rodada anterior; (5) o que sobra à mão, em passos numerados.

**Context Gathered (observado no código, `seguranca-app.sh` 1.2.1):**
- Boa parte já existe **em forma crua**, escrita para quem é técnico:
  - cada achado já sai em 4 linhas (`O que é` = coluna "reprova quando" da sonda; `O risco neste app` = o valor lido;
    `Como consertar` = `evitar` da ficha; `Como provar` = `confira` da ficha). O "o que é" é a regra técnica
    ("`Strict-Transport-Security` ausente, ou `max-age` menor que 15552000"), não uma explicação; **"por que importa"
    não existe** em lugar nenhum do catálogo;
  - a nota A+ a F já sai por escada fixa (F chave no JS ou 2+ altos · D · C · B · A só limpeza · A+ nada), com a escada
    impressa, mas **sem dizer qual degrau casou nem por quê**;
  - a seção `## Verde enganoso` já existe, mas no outro sentido: lista os achados que um verificador público "por
    presença" aprovaria. O sentido do roadmap ("nada achado" ≠ seguro) está espalhado: `(parcial)` colado na nota e a
    seção `## Não conferido` no fim do relatório. **O que a conferência nunca olha** (só a página inicial, nada atrás do
    login, limites de uso) não está escrito em lugar nenhum do relatório;
  - `## O que continua à mão` tem 2 passos fixos (S07 e S08) **escritos dentro do script**, não no catálogo, e ignora o
    que ficou sem conferir nesta rodada;
  - **comparação com a rodada anterior não existe**: o relatório é regravado a cada rodada
    (`sdd/reports/evidence/{F}/APP_PUBLICADO.md`) e não tem uma linha que outra rodada consiga ler com segurança.
- O `--ficha` (linha da ficha na release) lê `resultado:` e `nota:` do relatório; os testes da F36 e da S3 conferem
  os rótulos atuais (`- **O que é:**` etc.) e a linha `nota: X · por presença`.
- A ficha da S3 (`## Falta`) pede que **a próxima frente que mexer no `seguranca-app.sh` revise** os consertos da rodada
  4 que ficaram sem revisão externa própria (chave do próprio cliente no `*.supabase.co`, `max-age` com milhares de
  dígitos, corte na sonda do cadastro). Esta frente mexe no script: a revisão externa dela cobre esse trecho.
- A S6 (rodada periódica, S07 ativo, consultas a terceiros) fica fora. A comparação desta fatia tem de servir à S6
  sem retrabalho: a S6 só grava relatórios em mais um lugar.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/seguranca-app.sh` (bloco do relatório e do terminal); `## Sondas` e uma seção nova do catálogo; `sdd-seguranca` (modo app publicado, passos 2 e 3); `sdd-release/references/seguranca.md` | sem script novo |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

Sessão com decisões delegadas: cada resposta é a recomendação, com prós, contras, custo e benefício, seguida.

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Os 5 itens cabem numa fatia, ou algum vira fatia própria? | **Uma fatia só**, com a comparação no mínimo que funciona (ver D1) | um DEFINE, uma revisão, uma release |
| 2 | De onde vem o texto para leigo? | **Do catálogo, por sonda**: duas colunas novas (o que é, por que importa) escritas para quem não é técnico; "como confirmar" e "o que fazer" continuam vindo da ficha (`confira` e `evitar`) | o agente nunca escreve a explicação; o teste dos dois leitores continua valendo |
| 3 | A nota muda? | **A escada não muda.** Entra a frase "por que esta nota" (o degrau que casou e as sondas que contaram) e, na parcial, "no que foi conferido" | nenhum relatório antigo muda de nota; o `--ficha` continua lendo a mesma linha |
| 4 | O que é "rodada anterior"? | **O relatório mais recente da mesma URL**, entre os `APP_PUBLICADO.md` de `sdd/reports/evidence/*/` (o desta frente, antes de ser regravado, também conta) | não cria estado novo; a S6 só precisa gravar o relatório numa pasta desse padrão |
| 5 | Como comparar sem mentir? | Por sonda: **novo**, **resolvido**, **continua** e **sem comparação** (a sonda ficou sem conferir numa das duas rodadas). "Resolvido" só quando a sonda foi conferida agora e não reprovou | "nada achado" por falta de resposta nunca vira "resolvido" |
| 6 | "Verde enganoso" fica com qual sentido? | **Os dois, numa seção no topo** quando não há achado ou a rodada foi parcial: o que ficou sem conferir agora, o que esta conferência nunca olha (lista fixa no catálogo) e o que um verificador público aprovaria | o aluno lê o limite antes da nota boa |
| 7 | O que sobra à mão? | **Passos numerados vindos do catálogo**: S07 e S08 (fixos) mais um passo por sonda que ficou sem conferir, cada um com "o que você deve ver" | o texto sai do script para o catálogo |

### Decisões delegadas, com prós, contras, custo e benefício

**D1: uma fatia só.** Recomendado: os 5 itens na S5; a comparação no mínimo (por sonda, sem nomes, sem histórico novo).
- Prós: os 5 mexem no mesmo bloco do script (a montagem do relatório) e nos mesmos testes; separar faria duas revisões
  e duas releases das mesmas linhas. A comparação é a parte que mais ensina ("isto foi resolvido de verdade, ou só não
  foi conferido?") e precisa de uma linha legível por máquina que esta fatia cria de qualquer jeito.
- Contras: a fatia fica maior que um conserto (estimativa: 150 a 250 linhas no script, 25 a 35 testes novos).
- Custo: médio. Benefício: alto, porque é o que transforma o relatório em algo que o aluno usa.
- Alternativa rejeitada: S5a (1, 2, 3 e 5) + S5b (comparação), ou a comparação na S6. A S6 ainda não tem data, e a
  comparação já vale entre uma publicação e a próxima.

**D2: texto para leigo no catálogo, por sonda.** Recomendado: duas colunas novas em `## Sondas` ("o que é" e "por que
importa"), em português simples, sem sigla sem tradução; o "lido neste app" fica junto do "o que é".
- Prós: uma linha por sonda, num lugar só; o script já recusa sonda sem regra e passa a recusar sonda sem texto.
  Explicação por sonda (e não por ficha) porque a S13 tem 10 sondas com riscos diferentes (HSTS ≠ moldura).
- Contras: a tabela fica mais larga; quem mantém outra implementação das regras precisa ler 7 colunas em vez de 5.
- Custo: baixo no código, médio no texto (24 sondas × 2 frases). Benefício: alto.
- Alternativas rejeitadas: o agente explicar na conversa (varia de rodada para rodada, contra a regra "o agente não
  decide"); um campo novo na ficha (quebra o contrato de 13 campos e não distingue as sondas da S13).

**D3: a nota fica, explicada.** Recomendado: a escada atual; uma linha "por que esta nota" com o degrau e as sondas;
na parcial, a nota diz "no que foi conferido". Sem teto de nota por parcial.
- Prós: regra já testada e publicada; o aluno vê o porquê sem ler a escada inteira.
- Contras: "A+ (parcial)" ainda pode soar bem; a seção do verde enganoso no topo compensa.
- Alternativa rejeitada: rebaixar a nota quando a rodada é parcial (inventa risco que não foi medido e mistura duas
  coisas numa letra).

**D4: comparação pelo relatório anterior.** Recomendado: o relatório ganha uma linha legível por máquina com as sondas
reprovadas e as não conferidas; a rodada lê, antes de gravar, o relatório mais recente da mesma URL. Relatório antigo
(sem a linha): compara só os achados pelos títulos `### Snn · Axx`, com a ressalva escrita.
- Prós: sem arquivo de histórico novo, sem estado fora do repositório; a S6 só grava relatórios numa pasta do mesmo
  padrão. Só ids de sonda: nenhum nome de tabela, nenhum valor lido entra na comparação.
- Contras: o relatório anterior é um arquivo do repositório, editável por qualquer um: é lido como dado não confiável
  (só ids que casam com o formato da sonda, o resto ignorado).
- Alternativa rejeitada: um `HISTORICO.tsv` no repositório (mais um arquivo que cresce e diverge do relatório).

**D5: o que sobra à mão vem do catálogo.** Recomendado: seção nova no catálogo com os passos fixos (S07 e S08) e, para
cada sonda sem conferir nesta rodada, o `confira` da ficha como passo; cada passo termina em "o que você deve ver".
- Prós: tira texto didático do script (a regra "o texto vem do catálogo" passa a valer também aqui).
- Contras: o `confira` de algumas fichas fala de código; ajustar o texto dessas fichas fica no Define.

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | O relatório pode ir para um repositório público. A comparação e as explicações só acrescentam ids de sonda, contagens e texto do catálogo; nenhum nome de tabela, função ou bucket (salvo `--nomes`, como hoje), nenhuma chave, nenhum caminho da pasta pessoal. |
| Quem pode mudar? | Só o script grava o relatório. Os relatórios anteriores são arquivos do repositório que qualquer um pode editar: lidos como dado não confiável, só os ids no formato de sonda conhecida são aceitos. |
| Quanto alguém pode pedir? | Nada novo à rede: explicação, nota e comparação são feitas sem pedir nada ao app; o teto de 30 requisições não muda. A leitura dos relatórios anteriores tem teto de tamanho e de quantidade de arquivos. |

Gatilhos relevantes para a `sdd-seguranca`: nenhum novo do app do aluno; para o próprio script, `rota-publica` (o que
ele lê do app) já está coberto pela S1–S3.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/fixtures/seguranca-app/*.json` | 9 casos | respostas HTTP gravadas, sem domínio e sem chave escrita; servem às rodadas "antes" e "depois" da comparação |
| Output examples | o relatório atual gerado pelos testes (`origem`, `correto`, `supabase`) | 3 | o formato a reescrever; rótulos atuais conferidos por teste |
| Ground truth | as sondas esperadas de cada caso, nos testes da F36 e da S3 | 1 por caso | a comparação "antes × depois" é montada com dois casos |
| Related code | `nota()`, bloco do relatório e `linha_ficha()` em `sdd/bin/seguranca-app.sh` | — | onde mexer |

**How samples will be used:** pares de casos (ex.: `origem` → `correto`) provam novo, resolvido e continua; um caso com
sonda sem resposta prova o "sem comparação"; o caso `correto` prova o verde enganoso no topo.

---

## Approaches Explored

### Approach A: relatório didático por regras fixas, no próprio `seguranca-app.sh` + catálogo ⭐ Recommended

**Description:** o script continua o único a gravar o relatório; o catálogo ganha o texto para leigo por sonda, a lista
do que a conferência nunca olha e os passos à mão; a comparação lê o relatório anterior antes de gravar.

**Pros:** um lugar só para cada coisa (regra no script, texto no catálogo); o `--ficha` e a release não mudam de
contrato; tudo testável com as fixtures que já existem.

**Cons:** o script cresce (já tem 1.213 linhas); a tabela de sondas fica mais larga.

**Why Recommended:** entrega os 5 itens sem peça nova e mantém "o agente não decide a nota nem o texto".

### Approach B: um segundo script que lê um JSON da rodada e escreve o relatório

**Pros:** separa medir de explicar; o relatório pode ser refeito sem rede. **Cons:** formato JSON novo, dois scripts que
precisam andar juntos, mais um ponto de entrada no pacote, para o mesmo resultado. Rejeitada (custo maior que o ganho).

### Approach C: o agente explica o relatório na conversa

**Pros:** nenhum código. **Cons:** o texto e a ênfase mudam de rodada para rodada; contra a regra do roadmap ("por
regra fixa, nunca julgamento do agente"); sem terminal o aluno ficaria sem nada. Rejeitada.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-02: Roberto delegou ("avalie, recomende e siga a recomendação") |
| **Reasoning** | os 5 itens sem peça nova; texto e nota por regra fixa |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Os 5 itens numa fatia | mesmo bloco de código e mesmos testes | S5a + S5b; comparação na S6 |
| 2 | Texto para leigo por sonda, em colunas de `## Sondas` | uma linha por sonda; S13 tem riscos diferentes por sonda | agente explicando; campo novo na ficha |
| 3 | Escada da nota igual, com "por que esta nota" | regra testada; nenhuma nota antiga muda | teto de nota por parcial |
| 4 | Rodada anterior = relatório mais recente da mesma URL | sem estado novo; serve à S6 | `HISTORICO.tsv` |
| 5 | "Resolvido" só se conferido agora | não confundir "sem resposta" com "consertado" | comparar só os achados |
| 6 | Verde enganoso no topo, nos dois sentidos | o limite antes da nota boa | só o sentido "por presença" |
| 7 | Passos à mão no catálogo, mais um por sonda sem conferir | texto fora do script | passos fixos no script |
| 8 | A revisão externa cobre também o trecho da rodada 4 da S3 | pedido na ficha da S3 | revisar só o delta da S5 |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Comparação na linha do `--ficha` ("+1 novo, 2 resolvidos") | a ficha já aponta o relatório; mudar a linha mexe no contrato da release | Yes |
| Histórico com mais de uma rodada (tendência) | só a anterior responde "o que mudou" | Yes (S6) |
| Comparar pelo valor lido (ex.: `max-age` subiu) ou pelos nomes de tabela | nomes não vão para o relatório; o valor muda sem mudar o risco | Yes |
| `--anterior ARQ` (escolher o relatório de comparação) | ninguém pede hoje; a S6 decide se precisa | Yes |
| Relatório em HTML ou JSON | o aluno lê o Markdown; ninguém consome JSON | Yes |
| Rebaixar a nota na rodada parcial | inventa risco não medido | No |
| Texto em inglês para as colunas novas | o catálogo é em português | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| O que já existe e o que falta (contexto) | ✅ (na conversa) | delegado | No |
| Decisões D1 a D5 | ✅ (na conversa) | delegado: "siga a recomendação" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O relatório da conferência do app publicado diz o que reprovou em linguagem de quem é técnico, não diz por que cada
achado importa, deixa uma nota boa parecer "seguro" quando parte não foi conferida, não diz o que mudou desde a rodada
anterior e deixa ao aluno descobrir sozinho o que ainda precisa fazer à mão.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno do SDD (não técnico) | não entende "max-age menor que 15552000" nem sabe por que isso importa |
| Aluno depois de uma publicação | não sabe se o que consertou saiu do relatório porque foi resolvido ou porque não foi conferido |
| Quem revisa a ficha da release | precisa da nota com o porquê, sem ler a escada |

### Success Criteria (Draft)
- [ ] Cada achado sai em 4 linhas (o que é, por que importa, como confirmar, o que fazer), todas vindas do catálogo; uma
  sonda sem as colunas novas faz o script parar (64), como a sonda sem regra.
- [ ] O caso `correto` (sem achado) traz o verde enganoso no topo, com a lista fixa do que a conferência nunca olha.
- [ ] Uma rodada parcial sem achado diz "no que foi conferido" e lista o que ficou sem conferir antes da nota.
- [ ] A nota e a escada não mudam para nenhum caso das fixtures; a linha "por que esta nota" cita o degrau e as sondas.
- [ ] `origem` → `correto` dá 2 resolvidos; `correto` → `origem` dá 2 novos; `origem` → `origem` dá 2 continua; uma
  sonda sem resposta na rodada atual dá "sem comparação", nunca "resolvido".
- [ ] Relatório anterior adulterado (id inventado, texto enorme, caractere de controle) não entra na comparação nem
  no relatório novo.
- [ ] O que sobra à mão sai em passos numerados vindos do catálogo, com S07, S08 e um passo por sonda sem conferir.
- [ ] O `--ficha` dá a mesma linha de antes para os mesmos casos.

### Constraints Identified
- bash 3.2, Python 3.9 stdlib, Windows pelo Git Bash; `python3 -I -B`; a pasta pessoal vem do `HOME` antes do
  `expanduser` (se for usada); suíte inteira também no piso local antes da release.
- Repositório público: exemplos e fixtures inventados, endereço só em domínio reservado; segredo de teste montado em
  tempo de execução e nunca impresso; caminho da pasta pessoal mascarado nos logs de evidência.
- A nota e o texto saem do script e do catálogo; o agente não decide.

### Out of Scope (Confirmed)
- S6 (rodada periódica, S07 ativo, consultas a terceiros); os itens da tabela YAGNI acima.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 7 (todas delegadas e respondidas pela recomendação) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 7 |
| Validations Completed | 2 |
| Duration | 1 sessão (02/12) |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F36S5_SEGURANCA_APP_DIDATICO.md`
