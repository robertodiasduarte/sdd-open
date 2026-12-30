# SDD Starter

**Skills de Spec-Driven Development para iniciantes, agnósticas de agente — by RDD.**

> 🇺🇸 **English version below** — click "English version" at the end of this page.

O SDD Starter é um conjunto de **skills** portáteis que guiam qualquer agente de IA — Claude (claude.ai ou Claude Code), ChatGPT, Codex ou qualquer agente de código — por um fluxo simples de desenvolvimento guiado por especificação:

```
💡 Brainstorm  →  📋 Define  →  📐 Design  →  🔨 Build  →  📄 Handoff
```

Cada fase produz um artefato Markdown que alimenta a próxima. Você termina com requisitos de verdade, arquitetura de verdade e código funcionando — em vez de um prompt único e uma reza. As aplicações que você especificar podem mirar qualquer alvo que seu agente consiga construir: Windows, macOS, web, Lovable, Base44 e outros.

Se você quer a versão avançada deste fluxo — com Verify Gate executável, contrato de exit codes e integração com CI — veja o projeto irmão **[SDD Open](https://github.com/robertodiasduarte/sdd-open)**. O SDD Starter é a rampa de entrada; o SDD Open é a rodovia.

## As skills

| Skill | Fase | Entrada | Saída |
|---|---|---|---|
| [`sdd-engenharia-reversa-saas`](skills/sdd-engenharia-reversa-saas/) | Estudar um sistema que já existe, antes do Brainstorm (opcional) | Um SaaS que você quer tomar como referência: fontes públicas e a sua própria conta | `ENGENHARIA_REVERSA_{SAAS}.md` (cada achado com a fonte e a classe, conferido por lint) |
| [`sdd-investigar`](skills/sdd-investigar/) | Ver como o seu sistema funciona hoje antes de mudar uma regra (opcional, antes do Brainstorm) | A sua pergunta ("hoje isso faz X, certo?"), o código e, se der, os dados, só lendo | `INVESTIGACAO_{F}.md` (7 perguntas, cada afirmação com a classe e a prova; temporário, da frente) |
| [`sdd-brainstorm`](skills/sdd-brainstorm/) | Explorar a ideia | Uma ideia, problema ou notas soltas | `BRAINSTORM_{FEATURE}.md` |
| [`sdd-define`](skills/sdd-define/) | Formalizar requisitos | O arquivo de Brainstorm | `DEFINE_{FEATURE}.md` (testes de aceitação EARS, Clarity Score, Verify Gate) |
| [`sdd-design`](skills/sdd-design/) | Arquitetar a solução | Brainstorm + Define | `DESIGN_{FEATURE}.md` (arquitetura, ADRs, File Manifest) |
| [`sdd-build`](skills/sdd-build/) | Implementar — e, se o manifest tem migration, aplica a migration no banco depois de confirmar o projeto (nome e ref) | Os três artefatos + projeto gravável | Código funcionando + `BUILD_REPORT_{FEATURE}.md` (com as migrations aplicadas e a prova) |
| [`sdd-handoff`](skills/sdd-handoff/) | Fechar o ciclo | O trabalho da sessão | `HANDOFF_{FEATURE}.md` + prompt de retomada |

E dez skills **complementares**, que não entram na sequência — elas alimentam as fases:

| Skill | Para quê | Entrada | Saída |
|---|---|---|---|
| [`sdd-kb`](skills/sdd-kb/) | Ensinar seu contexto à IA | O que você sabe sobre um domínio | Base de conhecimento consultável — para legislação e normas, com vigência por regra, hierarquia das fontes e registro de conflitos |
| [`sdd-prompt-builder`](skills/sdd-prompt-builder/) | Escrever o prompt de produção do seu app | O que o prompt precisa fazer + o contrato de saída | O prompt pronto, com fórmulas e regra para dado ausente |
| [`sdd-auditoria-harness`](skills/sdd-auditoria-harness/) | Faxina e deriva do seu harness, em qualquer motor | A raiz do repositório | `AUDITORIA_SDD_<data>.md` (read-only: não altera nada) |
| [`ux-review-builder`](skills/ux-review-builder/) | Criar o padrão de experiência do seu projeto e a sua `ux-review` — a revisão que roda entre o Define e o Design | Uma entrevista sobre público, referências e o que é inaceitável | `UX_STANDARD.md` + skill `ux-review` + `UX_REVIEW_TEMPLATE.md` |
| [`sdd-seguranca`](skills/sdd-seguranca/) | Conferir as falhas de segurança mais comuns de app feito com IA — e o que fazer quando algo vazou | O app, antes de publicar (ou o incidente) | Item a item, a conferência à mão de cada falha; no incidente, primeiro fechar a porta |
| [`sdd-desempenho-banco`](skills/sdd-desempenho-banco/) | Lembrar índice, política e paginação antes do banco ficar lento — e olhar o banco no ar sem mexer nele | O Define e o Design de uma feature com banco (ou o app lento) | Uma pergunta de volume, as decisões de índice e, a pedido, um diagnóstico só de leitura com o seu OK |
| [`sdd-loop-builder`](skills/sdd-loop-builder/) | Desenhar o laço de um agente de IA que repete até terminar | O processo que se repete | Quando ele para, quanto pode gastar e como confere que terminou |
| [`sdd-governanca`](skills/sdd-governanca/) | Saber o que o sistema vai ter de provar numa fiscalização — para app que trata dinheiro, tributo ou dado pessoal | O DEFINE, depois do Define e antes do Design | `GOVERNANCA_REVIEW_{FEATURE}.md` com as lacunas, a decisão de cada uma e os requisitos aplicados no DEFINE |
| [`sdd-nbc-review`](skills/sdd-nbc-review/) | Conferir os requisitos contábeis do DEFINE contra as Normas Brasileiras de Contabilidade — você decide cada achado | O DEFINE, depois do Define, quando ele decide como algo vai para as demonstrações | `NBC_REVIEW_{FEATURE}.md` com um veredito por requisito e a sua decisão em cada achado |
| [`sdd-rtc-review`](skills/sdd-rtc-review/) | Conferir os requisitos fiscais do DEFINE contra a reforma tributária do consumo (CBS, IBS, IS e documentos fiscais) — você decide cada achado | O DEFINE, depois do Define, quando ele calcula tributo sobre o consumo ou emite documento fiscal | `RTC_REVIEW_{FEATURE}.md` com um veredito por requisito, a data-base de cada regra e a sua decisão em cada achado |
| [`sdd-irpf-review`](skills/sdd-irpf-review/) | Conferir os requisitos do DEFINE contra as regras do imposto de renda da pessoa física e da retenção na fonte — você decide cada achado | O DEFINE, depois do Define, quando ele calcula, retém ou informa imposto de renda de pessoa física | `IRPF_REVIEW_{FEATURE}.md` com um veredito por requisito, a data-base de cada regra e a sua decisão em cada achado |

E cinco skills para **preparar o ambiente e trabalhar em frentes isoladas** no seu repositório (Claude Code ou Codex no terminal):

| Skill | Para quê | Quando chamar | O que faz |
|---|---|---|---|
| [`sdd-checar-ambiente`](skills/sdd-checar-ambiente/) | Saber se está tudo pronto | Antes da primeira frente, ou quando algo estranho acontecer | Diz em uma linha se o ambiente está pronto, ou o comando exato do que falta — inclusive senha, certificado A1 ou chave já salvos no git (read-only; tira uma skill duplicada só com o seu sim ao plano) |
| [`sdd-higiene-dado`](skills/sdd-higiene-dado/) | Barrar dado de cliente antes do git | Ao preparar a máquina do escritório | Com o seu OK, instala um alarme de commit que recusa CPF/CNPJ, `.env`, certificado A1 e planilha nova — e explica como corrigir |
| [`sdd-iniciar-repo`](skills/sdd-iniciar-repo/) | Pôr no git um projeto que ainda não usa | Uma vez, quando a pasta do projeto ainda não tem git | Confere a pasta, lista o que entraria (senha, certificado A1, planilha, arquivo grande), propõe o `.gitignore` e, com o seu OK em cada etapa, faz o primeiro commit e cria um repositório **privado** no GitHub |
| [`sdd-new-session`](skills/sdd-new-session/) | Abrir uma frente de trabalho | No começo de cada tarefa | Cria worktree + branch a partir da produção atualizada e prepara a pasta (dependências, `.env`, as skills que estão fora do git) |
| [`sdd-release`](skills/sdd-release/) | Fechar a frente e publicar | No fim da tarefa, de dentro da pasta da frente | Verifica (testes, segredo no diff, base atualizada), mostra uma vez o que vai para produção, só publica depois do seu OK e confere o deploy (inclusive na Vercel) |

Cada pasta de skill é autocontida: um `SKILL.md` com o procedimento completo, `references/` com os protocolos, `assets/` com os templates canônicos de saída (quando aplicável) `scripts/` com o que a skill roda e `agents/openai.yaml` para agentes baseados em OpenAI.

## De onde vêm estas skills

As 23 skills deste repositório são **geradas** a partir do [SDD Open](https://github.com/robertodiasduarte/sdd-open): `sdd-checar-ambiente`, `sdd-iniciar-repo`, `sdd-higiene-dado`, `sdd-new-session`, `sdd-kb`, `sdd-seguranca`, `sdd-auditoria-harness`, `sdd-prompt-builder`, `sdd-engenharia-reversa-saas` e `sdd-loop-builder` (desde a 1ª geração, nov/2026), e `sdd-brainstorm`, `sdd-handoff`, `sdd-governanca`, `sdd-release` e `ux-review-builder` (desde a 2ª), e `sdd-define`, `sdd-design` e `sdd-build` (desde a 3ª), e `sdd-desempenho-banco` (desde a 12ª), e `sdd-investigar` (desde a geração da `v2.34.0`), e `sdd-nbc-review` (desde a geração da `v2.62.0`), e `sdd-rtc-review` (desde a geração da `v2.68.0`), e `sdd-irpf-review` (desde a geração da `v2.78.0`). Cada uma traz um `GERADO.txt` e não se edita aqui: quem melhora, melhora no Open, e a próxima geração traz a mudança. `docs/`, `exemplos/` e `tests/` também vêm do Open.

O que a 2ª geração muda para você: brainstorm, handoff e governança funcionam igual na web (o documento sai no chat, dizendo que nada foi gravado); a `sdd-release` confere o deploy da **Vercel** ligada ao GitHub (pelo status do commit, com o endereço no fim), sem pedir token; as skills geradas guardam os documentos em `sdd/features/`, `sdd/handoffs/` e `sdd/reviews/`.

O que a 3ª geração muda para você: `sdd-define`, `sdd-design` e `sdd-build` continuam com as mesmas perguntas e o mesmo jeito de trabalhar, e passam a guardar o DEFINE e o DESIGN em `sdd/features/` e o BUILD_REPORT em `sdd/reports/`, como as outras; nenhuma skill pede mais para você rodar um validador. Na web, o documento sai no chat.

## Instalação

Dois caminhos, dependendo do seu agente — instruções completas no [Quickstart](docs/quickstart.pt-BR.md):

- **Claude Code** — um comando: `npx skills add robertodiasduarte/sdd-starter -a claude-code -y` (instala em `.claude/skills/` do projeto; com `-g`, em `~/.claude/skills/`, valendo em todo projeto).
- **Codex** — o mesmo comando trocando o motor: `npx skills add robertodiasduarte/sdd-starter -a codex -y` (instala em `.agents/skills/` do projeto; com `-g`, em `~/.agents/skills/` — o Codex lê essa pasta e também `~/.codex/skills/`).
- **Cursor, Kimi, Gemini CLI e outros** — mesmo comando com o nome do seu agente em `-a`. Sem Node.js, clone este repositório e copie as pastas de `skills/` para o diretório de skills do seu agente.
- **claude.ai ou ChatGPT (web)** — baixe os `.zip` prontos, um por skill, anexados na [última Release](../../releases/latest) e faça o upload no seu agente.

Cada skill diz a própria versão, marcada SDD Starter, e a data na primeira resposta (ex.: `sdd-define v1.0.0 · SDD Starter · out/2026`); a descrição dela, na lista de skills do seu agente, também diz "SDD Starter" logo no começo. Se aparecer "SDD Open" no lugar, é a cópia do projeto irmão. Se você instalou pelo `.zip` e a [última Release](../../releases/latest) traz uma versão mais nova, baixe de novo — o `.zip` não se atualiza sozinho.

## Documentação

- [Quickstart](docs/quickstart.pt-BR.md) ([EN](docs/quickstart.md)) — instale e rode seu primeiro fluxo em minutos.
- [Workflow](docs/workflow.pt-BR.md) ([EN](docs/workflow.md)) — como as quatro fases se encadeiam e o que cada artefato contém.
- [Exemplo: extensão que baixa suas NFS-e](exemplos/baixar-nfse/README.md) — um kit pronto para você construir a aplicação com o seu agente, em português.

## Contribuindo

As releases são curadas. Abra uma issue para discutir antes de enviar um PR — veja [CONTRIBUTING.md](CONTRIBUTING.md).

## 🔏 Conferir a assinatura de uma skill

**O que é.** Toda versão publicada aqui sai com uma assinatura digital, como um lacre de fábrica. Ela é criada pelo próprio GitHub no momento da publicação, e ninguém consegue alterar o arquivo sem que a conferência acuse.

**Por que importa.** Uma skill é uma instrução que a sua IA obedece. Se alguém alterar o arquivo no caminho (num grupo, num e-mail, num site que copia o material), a sua IA passa a obedecer a outra pessoa. A conferência mostra, em 1 minuto, se o arquivo que você tem é exatamente o que foi publicado aqui.

**Como conferir.**

1. Instale o `gh`, o programa do GitHub para o terminal. É uma vez só e não precisa de conta no GitHub.
   - Mac: `brew install gh`
   - Windows: `winget install --id GitHub.cli -e` e, depois, feche e abra o terminal.
2. Na página da versão (Releases), baixe também o arquivo `atestado.sigstore.json` e deixe-o na mesma pasta do zip.
3. No terminal, entre na pasta dos downloads:
   - Mac: `cd ~/Downloads`
   - Windows: `cd $HOME\Downloads`
4. Cole o comando, com o nome do zip da sua skill no lugar de `sdd-define.zip`:
   ```
   gh attestation verify sdd-define.zip --repo robertodiasduarte/sdd-starter --bundle atestado.sigstore.json
   ```
5. Procure esta linha na resposta:
   - ✅ `✓ Verification succeeded!` — o arquivo é o publicado aqui, sem nenhuma alteração. Pode usar. Se aparecer também um aviso de versão nova do `gh`, ignore: vale a linha ✓.
   - ❌ qualquer outra resposta — não use este arquivo. Veja a tabela abaixo.

| Reprovou e… | O que fazer |
|---|---|
| o arquivo virou uma pasta (o Safari descompacta sozinho) | Baixe de novo com o botão direito → "Baixar arquivo vinculado" e confira o `.zip`, não a pasta. |
| você descompactou e compactou de novo | O zip novo é outro arquivo. Confira o zip original, baixado daqui. |
| o arquivo se chama "Source code" | Esse arquivo não é assinado. Baixe o `.zip` com o nome da skill. |
| a resposta diz que o `gh` não existe | Faça o passo 1 e abra o terminal de novo. |
| a resposta diz que não achou o `atestado.sigstore.json` | Faça o passo 2. |
| nenhum desses casos | Baixe o zip de novo desta página e confira outra vez. Se reprovar de novo, não use o arquivo e avise o autor. |

**Sem o `gh`?** No Mac, na pasta dos downloads, com o `SHA256SUMS.txt` da mesma versão: `shasum -a 256 -c SHA256SUMS.txt` — cada arquivo que você tem aparece com `OK`. Isso só mostra que o download não veio corrompido. Não prova quem publicou: quem troca o zip troca a lista junto.

**O que a assinatura não diz.** Ela prova que o arquivo é o que foi publicado aqui, sem alteração. Ela não prova que a skill é segura nem que está certa: para skill de outra pessoa, leia o conteúdo antes de instalar.

Cada skill também declara a autoria no próprio `SKILL.md` (campo `metadata.author` e a linha de crédito no rodapé), então ela viaja junto com a pasta, mesmo instalada isoladamente.

## Licença e atribuição

MIT — veja [LICENSE](LICENSE). Uso, cópia e modificação são livres; o que a licença exige é que o aviso de copyright e a atribuição sejam preservados na redistribuição.

Autoria: **Roberto Dias Duarte**. Este projeto se apoia em conceitos do **AgentSpec** de Luan Moreno Maciel — veja [NOTICE](NOTICE).

---

<details>
<summary>🇺🇸 <strong>English version</strong> (click to expand)</summary>

# SDD Starter

**Beginner-friendly, agent-agnostic Spec-Driven Development skills — by RDD.**

> Skill content is currently written in **Brazilian Portuguese**; English skill versions are planned.

SDD Starter is a set of portable **skills** that guide any AI agent — Claude (claude.ai or Claude Code), ChatGPT, Codex, or any coding agent — through a simple Spec-Driven Development flow:

```
💡 Brainstorm  →  📋 Define  →  📐 Design  →  🔨 Build  →  📄 Handoff
```

Each phase produces a Markdown artifact that feeds the next one. You end up with real requirements, a real architecture, and working code — instead of a one-shot prompt and a prayer. The apps you specify can target anything your agent can build: Windows, macOS, web, Lovable, Base44, and more.

If you want the advanced version of this workflow — with an executable Verify Gate, exit-code contracts, and CI integration — see the sibling project **[SDD Open](https://github.com/robertodiasduarte/sdd-open)**. SDD Starter is the on-ramp; SDD Open is the highway.

## The skills

| Skill | Phase | Input | Output |
|---|---|---|---|
| [`sdd-engenharia-reversa-saas`](skills/sdd-engenharia-reversa-saas/) | Study a system that already exists, before the Brainstorm (optional) | A SaaS you want as a reference: public sources and your own account | `ENGENHARIA_REVERSA_{SAAS}.md` (each finding with its source and class, checked by a lint) |
| [`sdd-investigar`](skills/sdd-investigar/) | See how your own system works today before changing a rule (optional, before the Brainstorm) | Your question ("today it does X, right?"), the code and, if possible, the data, read-only | `INVESTIGACAO_{F}.md` (7 questions, each claim with its class and evidence; temporary, belongs to the front) |
| [`sdd-brainstorm`](skills/sdd-brainstorm/) | Explore the idea | An idea, problem, or rough notes | `BRAINSTORM_{FEATURE}.md` |
| [`sdd-define`](skills/sdd-define/) | Formalize requirements | The Brainstorm file | `DEFINE_{FEATURE}.md` (EARS acceptance tests, Clarity Score, Verify Gate) |
| [`sdd-design`](skills/sdd-design/) | Architect the solution | Brainstorm + Define | `DESIGN_{FEATURE}.md` (architecture, ADRs, File Manifest) |
| [`sdd-build`](skills/sdd-build/) | Implement — and, when the manifest has a migration, applies the migration to the database after confirming the project (name and ref) | All three artifacts + writable project | Working code + `BUILD_REPORT_{FEATURE}.md` (with the migrations applied and the proof) |
| [`sdd-handoff`](skills/sdd-handoff/) | Close the cycle | The session's work | `HANDOFF_{FEATURE}.md` + resume prompt |

Plus ten **complementary** skills that are not part of the sequence — they feed the phases:

| Skill | Purpose | Input | Output |
|---|---|---|---|
| [`sdd-kb`](skills/sdd-kb/) | Teach the AI your context | What you know about a domain | A consultable knowledge base — for laws and regulations, with per-rule validity dates, a source hierarchy and recorded conflicts |
| [`sdd-prompt-builder`](skills/sdd-prompt-builder/) | Write your app's production prompt | What the prompt must do + the output contract | The ready prompt, with formulas and a rule for missing data |
| [`sdd-auditoria-harness`](skills/sdd-auditoria-harness/) | Cleanup and drift of your harness, on any engine | The repository root | `AUDITORIA_SDD_<date>.md` (read-only: changes nothing) |
| [`ux-review-builder`](skills/ux-review-builder/) | Build your project's UX standard and your own `ux-review` — the review that runs between Define and Design | An interview on audience, references and what is unacceptable | `UX_STANDARD.md` + `ux-review` skill + `UX_REVIEW_TEMPLATE.md` |
| [`sdd-seguranca`](skills/sdd-seguranca/) | Check the most common security flaws of AI-built apps — and what to do when something leaked | The app, before shipping (or the incident) | Item by item, the manual check for each flaw; in an incident, close the door first |
| [`sdd-desempenho-banco`](skills/sdd-desempenho-banco/) | Remember indexes, policies and pagination before the database gets slow — and look at the live database without touching it | The Define and Design of a feature with a database (or the slow app) | One volume question, the index decisions and, on request, a read-only diagnosis with your OK |
| [`sdd-loop-builder`](skills/sdd-loop-builder/) | Design the loop of an AI agent that repeats until done | The repeating process | When it stops, how much it may spend and how it checks it is really done |
| [`sdd-governanca`](skills/sdd-governanca/) | Know what the system will have to prove in a tax audit — for apps that handle money, taxes or personal data | The DEFINE, after Define and before Design | `GOVERNANCA_REVIEW_{FEATURE}.md` with the gaps, the decision on each one and the requirements applied to the DEFINE |
| [`sdd-nbc-review`](skills/sdd-nbc-review/) | Check the DEFINE's accounting requirements against the Brazilian Accounting Standards (NBC) — you decide each finding | The DEFINE, after Define, when it decides how something goes into the financial statements | `NBC_REVIEW_{FEATURE}.md` with one verdict per requirement and your decision on each finding |
| [`sdd-rtc-review`](skills/sdd-rtc-review/) | Check the DEFINE's tax requirements against the Brazilian consumption tax reform (CBS, IBS, IS and electronic invoices) — you decide each finding | The DEFINE, after Define, when it computes consumption tax or issues tax documents | `RTC_REVIEW_{FEATURE}.md` with one verdict per requirement, the base date of each rule and your decision on each finding |
| [`sdd-irpf-review`](skills/sdd-irpf-review/) | Check the DEFINE's requirements against the Brazilian personal income tax rules (IRPF) and its withholding — you decide each finding | The DEFINE, after Define, when it computes, withholds or reports personal income tax | `IRPF_REVIEW_{FEATURE}.md` with one verdict per requirement, the base date of each rule and your decision on each finding |

And five skills to **prepare the environment and work in isolated workstreams** in your repository (Claude Code or Codex in the terminal):

| Skill | Purpose | When to call | What it does |
|---|---|---|---|
| [`sdd-checar-ambiente`](skills/sdd-checar-ambiente/) | Know whether everything is ready | Before the first workstream, or when something odd happens | Says in one line whether the environment is ready, or the exact command for what is missing — including passwords, A1 certificates or keys already committed to git (read-only; removes a duplicate skill only after you approve the plan) |
| [`sdd-higiene-dado`](skills/sdd-higiene-dado/) | Stop client data before it reaches git | When preparing the office machine | With your OK, installs a commit alarm that rejects CPF/CNPJ numbers, `.env`, A1 certificates and new spreadsheets — and explains how to fix it |
| [`sdd-iniciar-repo`](skills/sdd-iniciar-repo/) | Put a project that has no git into git | Once, when the project folder has no git yet | Checks the folder, lists what would go in (passwords, A1 certificates, spreadsheets, large files), proposes the `.gitignore` and, with your OK at each step, makes the first commit and creates a **private** GitHub repository |
| [`sdd-new-session`](skills/sdd-new-session/) | Open a workstream | At the start of each task | Creates worktree + branch from up-to-date production and prepares the folder (dependencies, `.env`, skills kept out of git) |
| [`sdd-release`](skills/sdd-release/) | Close the workstream and ship | At the end of the task, from inside the workstream folder | Checks (tests, secrets in the diff, up-to-date base), shows once what goes to production, ships only after your OK and checks the deploy (Vercel included) |

Each skill folder is self-contained: a `SKILL.md` with the full procedure, `references/` with protocols, `assets/` with the canonical output templates, (where applicable) `scripts/` with what the skill runs, and `agents/openai.yaml` for OpenAI-based agents.

## Where these skills come from

All 23 skills in this repository are **generated** from [SDD Open](https://github.com/robertodiasduarte/sdd-open): `sdd-checar-ambiente`, `sdd-iniciar-repo`, `sdd-higiene-dado`, `sdd-new-session`, `sdd-kb`, `sdd-seguranca`, `sdd-auditoria-harness`, `sdd-prompt-builder`, `sdd-engenharia-reversa-saas` and `sdd-loop-builder` (since the first generation, Nov 2026), and `sdd-brainstorm`, `sdd-handoff`, `sdd-governanca`, `sdd-release` and `ux-review-builder` (since the second), and `sdd-define`, `sdd-design` and `sdd-build` (since the third), and `sdd-desempenho-banco` (since the twelfth), and `sdd-investigar` (since the `v2.34.0` generation), and `sdd-nbc-review` (since the `v2.62.0` generation), and `sdd-rtc-review` (since the `v2.68.0` generation), and `sdd-irpf-review` (since the `v2.78.0` generation). Each one carries a `GERADO.txt` and is not edited here: improvements go to SDD Open, and the next generation brings them. `docs/`, `exemplos/` and `tests/` also come from SDD Open.

What the second generation changes for you: brainstorm, handoff and governance work the same on the web (the document comes out in the chat, saying nothing was saved); `sdd-release` checks the deploy of **Vercel** connected to GitHub (through the commit status, with the address at the end), without asking for a token; the generated skills keep documents in `sdd/features/`, `sdd/handoffs/` and `sdd/reviews/`.

What the third generation changes for you: `sdd-define`, `sdd-design` and `sdd-build` keep the same questions and the same way of working, and now keep the DEFINE and the DESIGN in `sdd/features/` and the BUILD_REPORT in `sdd/reports/`, like the others; no skill asks you to run a validator anymore. On the web, the document comes out in the chat.

## Installation

Two paths, depending on your agent — full instructions in the [Quickstart](docs/quickstart.md):

- **Claude Code** — one command: `npx skills add robertodiasduarte/sdd-starter -a claude-code -y` (installs into the project's `.claude/skills/`; add `-g` for `~/.claude/skills/`).
- **Codex** — same command, different engine: `npx skills add robertodiasduarte/sdd-starter -a codex -y` (installs into the project's `.agents/skills/`; with `-g`, into `~/.agents/skills/` — Codex reads that folder and `~/.codex/skills/` too).
- **Cursor, Kimi, Gemini CLI and others** — same command with your agent's name in `-a`. Without Node.js, clone this repo and copy the folders under `skills/` into your agent's skills directory.
- **claude.ai or ChatGPT (web)** — download the ready-made per-skill `.zip` files attached to the [latest Release](../../releases/latest) and upload them to your agent.

Each skill states its own version, marked SDD Starter, and date in its first reply (e.g. `sdd-define v1.0.0 · SDD Starter · out/2026`); its description in your agent's skill list also says "SDD Starter" near the start. If you see "SDD Open" instead, that is the sibling project's copy. If you installed from a `.zip` and the [latest Release](../../releases/latest) has a newer version, download it again — a `.zip` does not update itself.

## Documentation

- [Quickstart](docs/quickstart.md) ([PT-BR](docs/quickstart.pt-BR.md)) — install and run your first flow in minutes.
- [Workflow](docs/workflow.md) ([PT-BR](docs/workflow.pt-BR.md)) — how the four phases chain together, and what each artifact contains.
- [Example: a Chrome extension that downloads Brazilian service invoices](exemplos/baixar-nfse/README.md) — a ready kit to build with your agent, in Portuguese.

## Contributing

Releases are curated. Please open an issue to discuss before sending a PR — see [CONTRIBUTING.md](CONTRIBUTING.md).

## License & attribution

MIT — see [LICENSE](LICENSE). This project builds on concepts from **AgentSpec** by Luan Moreno Maciel — see [NOTICE](NOTICE).

</details>
