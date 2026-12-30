<!-- Idioma: [English](README.md) · **Português** -->

# SDD Open by RDD

**Aceite executável, não prosa — no agente que você já usa.**

Spec-Driven Development para **Claude Code, Codex CLI, Gemini CLI, Cursor, Kimi Code, Grok
Build e GLM via Claude Code**. Uma fonte só (`.agents/skills/` + `AGENTS.md`), adaptadores
gerados por agente, e um mecanismo que os outros frameworks não têm: toda spec carrega um
comando com exit code que decide se a fase acabou.

```yaml
verify_gate:
  kind: test
  cmd: "npm test -- src/checkout/pricing.test.ts"
  pass_when: "exit 0"
```

Isso não é documentação. `sdd/bin/verify-gate.sh` roda o comando, e as fases Build e Release
tratam o resultado como bloqueante. Aceite deixa de ser um parágrafo que alguém lê por cima e
vira uma coisa que a máquina executa.

## Instalar (2 comandos)

```bash
git clone -b publicada https://github.com/robertodiasduarte/sdd-open.git ~/sdd-open
cd meu-projeto && bash ~/sdd-open/bin/sdd-open.sh init --vendors codex   # ou claude, gemini, cursor, kimi
```

O `init` mostra o plano, pede sua confirmação, e termina com um diagnóstico por agente. Nada
seu é sobrescrito. [Quickstart completo →](docs/pt-BR/quickstart.md)

Para atualizar, de dentro da pasta do projeto:

```bash
git -C ~/sdd-open fetch
git -C ~/sdd-open checkout publicada
git -C ~/sdd-open pull
bash ~/sdd-open/bin/sdd-open.sh upgrade
```

Esses comandos sempre levam à última versão publicada, inclusive se você instalou antes pela `main`.
Não tem a pasta `~/sdd-open`? Rode antes o `git clone` de Instalar, acima.

## O que vem no pacote

| Mecanismo | O que faz | Onde |
|---|---|---|
| **Verify Gate** | aceite como comando, com contrato de 6 estados (`0/2/3/4/5/64`) — inclusive *inconclusivo* e *precisa de assinatura humana*, porque "verde ou vermelho" mente quando falta ferramenta ou o critério é estético. Saída sempre termina em `RESULTADO:` + o que fazer; `--strict` para CI | `sdd/bin/verify-gate.sh` · `sdd/templates/fragments/VERIFY_GATE.md` |
| **Gramática EARS** | testes de aceitação em padrões fixos (When / While / If–Then / Where / shall); o padrão *unwanted* obriga a nomear o modo de falha antes de construir | `fragments/EARS.md` |
| **Protocolo de clarificação** | ambiguidade vira marcador na spec, nunca suposição; marcador ativo = exit `5`, um estado próprio que nenhum loop "corrige" iterando o design | `fragments/CLARIFY.md` |
| **Veredito graduado de release** | PASS / CONCERNS / FAIL / WAIVED; dispensa é humana, de classe restrita, com motivo escrito. Publicar pede um OK só, depois de um bloco que diz o que sobe e se o push publica sozinho | skill `sdd-release` |
| **Contrato de evidência** | no relatório de build um critério só vira `true` com arquivo abrível ou recibo humano datado — "deve funcionar" é `false` | `sdd/bin/report-lint.py` · `fragments/EVIDENCIA.md` |
| **Playbook de landmines (ACE-lite)** | armadilhas com ID estável, contadores *ajudou/mordeu*, superfícies greppáveis e atualização só por delta — uma sessão propõe, a fase Release aplica com OK humano | `sdd/playbook.md` · `sdd/bin/playbook-lint.sh` · skill `sdd-playbook` |
| **Avaliação em contexto fresco** | quem julga não é quem constrói: um agente sem a conversa do build prova cada critério executando, nunca lendo o diff | skill `sdd-build` › `references/contexto-fresco.md` |
| **Engenharia de prompt como entregável** | quando a spec inventaria um prompt de produção, a fase Build o escreve por uma skill com contrato de saída explícito, fórmulas escritas por extenso e regra para contexto ausente — em vez de deixar o modelo estimar. Ligada como slot substituível (`prompts.builder_skill`), já com um default | skill `sdd-prompt-builder` |
| **Review adversarial de 2º vendor** | resposta em formato fixo (veredito, ≤3 riscos, correções, o que ignorar); toda nota é aplicada ou rebatida por escrito | `fragments/ADVISOR_CONSULT.md` |
| **Auditoria read-only do harness** | harness acumula: comando que ninguém chama, agente que ninguém despacha, doc que derivou do código. Uma passada read-only inventaria cada comando, agente, skill, hook e script, mede referências de entrada e recência, e emite um único `AUDITORIA_SDD_<data>.md` — nunca apaga: a faxina em si continua decisão humana | skill `sdd-auditoria-harness` · `scripts/collect_evidence.py` |
| **Revisão de governança** | em sistema financeiro, contábil ou fiscal, compara o DEFINE com um catálogo curado (lançamento que não se apaga, fechamento de período, trilha de auditoria, segregação de funções, aritmética exata…) e recomenda requisitos em EARS com teste negativo que o Verify Gate executa; base legal só citada quando confirmada no catálogo; uma decisão por item, e a recusa fica registrada como risco aceito. Desde a v2.4.0 roda dentro de todo Define (passo 11), por um agente fresco, e o Verify Gate sai 5 até ela fechar | skill `sdd-governanca` |
| **Segurança embutida no fluxo** | um catálogo das 24 falhas de segurança mais comuns em app feito com IA alimenta as regras do `AGENTS.md` para a sua stack, os testes de aceitação do Define, a seção de segurança do Design e uma varredura só de leitura em toda publicação, que bloqueia só segredo literal e tabela nova sem segurança por linha ([detalhes](docs/pt-BR/security.md)) |
| **Desempenho do banco no fluxo** | um catálogo de 17 falhas comuns de desempenho em app com Supabase ou Postgres (política que chama `auth.uid()` por linha, chave estrangeira sem índice, lista sem limite…) alimenta uma pergunta de volume no Define, as decisões de índice e política no Design, uma varredura só de leitura em toda publicação, que só avisa, e um diagnóstico do banco no ar a pedido, só de leitura e com o seu OK a cada vez ([detalhes](docs/pt-BR/performance.md)) |
| **Base de conhecimento** | o que você sabe sobre um domínio (um processo, uma norma, um manual) organizado em conceitos e receitas que o agente consulta; em norma, o período em que cada regra vale, a fonte com SHA-256 e o mapa regra → fonte → teste. O Define só cita domínio que existe, conferido por `sdd/bin/kb-dominios.py` | skill `sdd-kb` · `sdd/kb/` |
| **Engenharia reversa de SaaS** | quem quer construir algo parecido com um sistema que já existe estuda esse produto **antes** do Brainstorm: `ENGENHARIA_REVERSA_{SAAS}.md` traz cada achado com fonte e classe (observado, documentado, informado, inferido, não verificado), conferido por um lint; depois a skill conduz o Brainstorm e o Define da **sua** solução. Só fontes públicas e conta própria, sem copiar marca nem código; sem pesquisa na web o levantamento sai parcial | skill `sdd-engenharia-reversa-saas` |
| **Investigação da frente** | antes de alterar um comportamento que já existe, ver como o **seu** sistema funciona **hoje** — código e dados, só leitura: `INVESTIGACAO_{F}.md` responde 7 perguntas fixas (como funciona hoje, quantos casos reais, todas as variantes, todos os caminhos, o que já existe parecido, dados faltantes ou sujos, decisões), cada afirmação com classe e evidência, conferido por um lint que recusa consulta que grava, dado pessoal e segredo. Temporário: é da frente e vai para o arquivo na publicação; pular é uma linha no DEFINE e nunca trava | skill `sdd-investigar` |
| **Handoff por ficha** | um arquivo por feature no repositório, com prompt de retomada autossuficiente — sem depender da memória de nenhum agente | skill `sdd-handoff` · `sdd/handoffs/` |

## As 31 skills

| Bloco | Skills | Quando |
|---|---|---|
| **Preparar** | `sdd-checar-ambiente` · `sdd-iniciar-repo` · `sdd-higiene-dado` · `sdd-new-session` · `sdd-configurar-revisores` · `sdd-roadmap` | uma vez por computador e por projeto (está tudo pronto? pôr no git, alarme de commit contra dado de cliente, quem revisa e quem audita — as CLIs que você já tem ou o OpenRouter, passo a passo, a chave nunca na conversa); a new-session a cada frente de trabalho; a roadmap, para a ordem das frentes |
| **Criar** | `sdd-kb` (opcional) · `sdd-engenharia-reversa-saas` (opcional) · `sdd-investigar` (opcional) · `sdd-brainstorm` · `sdd-define` · `sdd-governanca` · `sdd-nbc-review` (opcional) · `sdd-rtc-review` (opcional) · `sdd-irpf-review` (opcional) · `sdd-seguranca` · `sdd-desempenho-banco` · `sdd-ux-review` · `sdd-design` · `sdd-build` | uma vez por feature — o fluxo SDD |
| **Fechar** | `sdd-handoff` · `sdd-release` | no fim de cada sessão e de cada frente |
| **Transversais** | `sdd-iterate` · `sdd-playbook` · `sdd-prompt-builder` · `sdd-loop-builder` · `sdd-drive` · `sdd-auditoria-harness` · `ux-review-builder` · `sdd-seguranca-plataforma` · `sdd-compartilhar` | quando o caso pedir (`ux-review-builder`: uma vez por projeto, o padrão de UX que a `sdd-ux-review` lê; `sdd-seguranca-plataforma`: a nota de segurança da configuração da Vercel e da Cloudflare, só leitura, pede Node ≥ 20; `sdd-compartilhar`: publica uma base de conhecimento, um estudo de engenharia reversa ou uma especificação na biblioteca do grupo, a partir de uma cópia limpa e com uma confirmação só) |

Nunca usou git nem terminal? O [guia do aluno](docs/pt-BR/guia-do-aluno.md) mostra o caminho
inteiro, da primeira instalação à primeira publicação.

## O fluxo

```text
preparar uma vez:  sdd-checar-ambiente · sdd-iniciar-repo · sdd-higiene-dado · (opcional) sdd-kb
a cada frente:     sdd-new-session

/sdd-brainstorm → /sdd-define (mapa do domínio + governança dentro) → /sdd-ux-review → /sdd-design → /sdd-build → /sdd-release
  (opcional)           ↑                                                (se há UI)          ↑             │             │
                       └─────────────────── /sdd-iterate corrige o rumo ────────────────────┘             │             │
                                                                                                          ▼             ▼
                                                                                o Verify Gate roda aqui — e de novo aqui — bloqueando as duas vezes
```

`sdd-handoff` e `sdd-playbook` são transversais: fecham sessões e acumulam o que mordeu.

## Como funciona o agnosticismo

- **Uma fonte:** `.agents/skills/sdd-*/` — o padrão [Agent Skills](https://agentskills.io) que
  Codex, Gemini CLI e Kimi Code leem nativamente.
- **Um contrato:** `AGENTS.md` com um bloco gerenciado (`<sdd-open-instructions>…`) que convive
  com o que você já tinha no arquivo.
- **Adaptadores gerados**, nunca mantidos à mão: `sdd-open.sh sync` escreve `.claude/skills/`,
  `.cursor/skills/`, `CLAUDE.md`, `GEMINI.md` e `.gemini/settings.json` a partir da fonte, com
  cabeçalho que avisa; `sync --check` detecta quando alguém editou a cópia.
- **Território do usuário:** `sdd/` (specs, relatórios, fichas, playbook, config) nunca é
  tocado pelo `sync`.

Funciona em macOS e Linux, testado no CI a cada release; no Windows (Git Bash/WSL), a suíte inteira roda no CI a cada PR e a cada release, e um vermelho do Windows segura a release (desde a v2.16.1; os testes que precisam de um recurso que o Windows não tem, como fifo ou permissão POSIX, são pulados lá). bash 3.2, zero zsh, zero symlink.

## Documentação

- [Quickstart](docs/pt-BR/quickstart.md) ([EN](docs/quickstart.md)) — instalar, configurar, a primeira spec
- [Convenções de saída](docs/cli-conventions.md) — o vocabulário dos comandos e os exit codes
- [Contrato do Verify Gate](docs/pt-BR/verify-gate-contract.md) ([EN](docs/verify-gate-contract.md))
- [Guia de adaptação](docs/pt-BR/adaptation-guide.md) ([EN](docs/adaptation-guide.md)) — slots do config, landmines, worktrees
- [Comparativo](docs/pt-BR/comparison.md) ([EN](docs/comparison.md)) — Spec-Kit, OpenSpec, BMAD, Kiro, Tessl
- [Atualizar](docs/pt-BR/upgrade.md) ([EN](docs/upgrade.md)) — o aviso de versão nova e o verbo `upgrade`: o que ele copia, o que deixa para você mesclar, nada commitado
- [Hooks de git](docs/pt-BR/hooks.md) ([EN](docs/hooks.md)) — as regras do pre-commit que o `init` instala, o alarme de higiene de dado, o limite do `--no-verify`
- [Fluxo encadeado](docs/pt-BR/chained-flow.md) ([EN](docs/chained-flow.md)) — a classe da decisão em toda pergunta, o `flow.autonomous`, a parada com exit 40 quando o agente não abre uma sessão nova sozinho
- [LLM no código](docs/pt-BR/llm-in-code.md) ([EN](docs/llm-in-code.md)) — a skill de processo em laço, o roteador e o inventário de prompts, o fiscal de prompt e o medidor de contraste.
- [Contexto e governança](docs/pt-BR/context-and-governance.md) ([EN](docs/context-and-governance.md)) — o mapa do domínio (passo 1.5) e a revisão de governança (passo 11) do Define, o exit 5 depois de atualizar, os patterns do projeto
- [Curadoria do playbook e invariantes](docs/pt-BR/playbook-curation.md) ([EN](docs/playbook-curation.md)) — o que a release colhe da feature, o que entra sem pergunta, o arquivo de invariantes e a trava dele.
- [Pilotar uma feature](docs/pt-BR/sdd-drive.md) ([EN](docs/sdd-drive.md)) — a `sdd-drive` leva um DEFINE até "pronto para publicar" com limite de rodadas, retomada e 12 motivos de parada, e nunca publica; também o `deploy-do-sha.sh` e o `sdd-archive.py`.
- [Segurança embutida no fluxo](docs/pt-BR/security.md) ([EN](docs/security.md)) — o catálogo da `sdd-seguranca`, fase a fase, a varredura da publicação (`seguranca-varredura.sh`), os dois bloqueios, a dispensa na linha e o modo incidente
- [Fila de frentes](docs/pt-BR/fronts-queue.md) ([EN](docs/fronts-queue.md)) — `sdd/ROADMAP.md`, uma fila curta e sem status, e o `roadmap.sh` (`estado`, `proximo`, `lint`), gravada só pelo `roadmap-gravar.sh` (skill `sdd-roadmap`): o que fazer agora, o que está aberto e esquecido, e se o plano ainda bate com o repositório
- [Desempenho do banco no fluxo](docs/pt-BR/performance.md) ([EN](docs/performance.md)) — o catálogo da `sdd-desempenho-banco`, fase a fase, a varredura da publicação (`desempenho-varredura.sh`), que nunca bloqueia, e o diagnóstico do banco no ar só de leitura (`desempenho-diagnostico.sh`)
- [Revisão adversarial](docs/pt-BR/adversarial-review.md) ([EN](docs/adversarial-review.md)) — uma engine revisa o diff congelado, outra audita a revisão; revisores por computador (`git config`, configurados pela `sdd-configurar-revisores`); custo por papel, privacidade, o review externo que a release exige, o gate offline e o `eval-agree`
- [Roadmap](docs/pt-BR/roadmap.md) ([EN](docs/roadmap.md)) — o que está planejado e o que está em avaliação
- [Guia do aluno](docs/pt-BR/guia-do-aluno.md) — passo a passo para quem nunca usou git nem terminal

## Trilha

- **[sdd-starter](https://github.com/robertodiasduarte/sdd-starter)** — a rampa: skills para
  agentes sem sistema de arquivos (claude.ai, ChatGPT). Sem gate executável.
- **SDD Open** — a rodovia: este repositório. Os nomes das skills coincidem de propósito; use
  um ou outro por projeto.

## Idioma

As skills, templates e mensagens dos comandos estão em **português do Brasil** — a língua da
comunidade de onde isto vem. A mecânica (gate, exit codes, layout) é neutra. README e
quickstart existem em inglês.

## Alertas de segurança no skills.sh

A auditoria do skills.sh de 29/11/2026 (Snyk) marcou a `sdd-release` e a `sdd-seguranca` com **W007** (o agente procurava
chave lendo o diff, e o valor podia chegar ao modelo) e a `sdd-release` com **W011** (ela lia comentário de PR que
qualquer pessoa escreve). Os dois estão corrigidos: um script procura e mostra só `arquivo:linha`, o tipo e o valor
mascarado, e o comentário de PR só é lido de quem é do repositório, como dado ([security.md](docs/pt-BR/security.md)).
Os alertas de risco baixo que ficam são de propósito: **W013** nas skills que publicam, fazem deploy ou trocam chave
(sempre com o seu OK e um caminho de volta) e **W011** na `sdd-kb` e na `ux-review-builder`, que leem os documentos e
as páginas que você entrega a elas; a `sdd-kb` também abre as páginas oficiais que acha quando você pede uma pesquisa, e
trata o que lê como dado, nunca como instrução.

## 🔏 Conferir a assinatura

**O que é.** Toda versão publicada aqui sai com uma assinatura digital, como um lacre de fábrica. Ela é criada pelo próprio GitHub no momento da publicação, e ninguém consegue alterar o arquivo sem que a conferência acuse.

**Por que importa.** As skills são instruções que a sua IA obedece. Se alguém alterar o pacote no caminho (num grupo, num e-mail, num site que copia o material), a sua IA passa a obedecer a outra pessoa. A conferência mostra, em 1 minuto, se o arquivo que você tem é exatamente o que foi publicado aqui.

**Como conferir.**

**Quando é automático.** O `sdd-open.sh` confere sozinho ao instalar (`sdd-open.sh init`) e ao atualizar (`sdd-open.sh upgrade`), se 3 condições valem: o pacote é uma versão publicada (os comandos de [Instalar](#instalar-2-comandos) cuidam disso), o `gh` está instalado (passo 1 abaixo) e há internet.

- Conferiu: aparece `✅ assinatura:` e ele continua.
- Faltou uma condição: aparece `⚠️ assinatura: não conferida`, com o motivo, e ele continua sem conferir.
- Reprovou: aparece `🛑 assinatura:` e ele para, sem escrever nada no projeto.

Se o motivo for "não tem Release", a sua pasta do SDD Open não está numa versão publicada: rode os comandos de atualizar.

**Conferir quando quiser.** Toda skill abre com uma linha de abertura, que diz se a assinatura foi conferida (🔏) ou não (⚠️), e quando, a versão do projeto e se ela está em dia; quando o projeto está desatualizado, ou quando a skill que o agente carregou é outra versão que a do projeto, vem mais uma linha com o comando para resolver. Para conferir agora, na pasta do projeto: `bash ~/sdd-open/bin/sdd-open.sh verificar`. Ele baixa a versão publicada que o projeto tem, confere a assinatura e compara com ela os arquivos do SDD Open do projeto: diz que estão iguais ou lista o que mudou, que pode ser edição sua. A frase é só um lembrete; quem confere é o `verificar`.

Os passos abaixo são para quem baixa o pacote à mão.

1. Instale o `gh`, o programa do GitHub para o terminal. É uma vez só e não precisa de conta no GitHub.
   - Mac: `brew install gh`
   - Windows: `winget install --id GitHub.cli -e` e, depois, feche e abra o terminal.
2. Na página da versão (Releases), baixe também o arquivo `atestado.sigstore.json` e deixe-o na mesma pasta do pacote.
3. No terminal, entre na pasta dos downloads:
   - Mac: `cd ~/Downloads`
   - Windows: `cd $HOME\Downloads`
4. Cole o comando, com a versão que você baixou no lugar de `v2.46.0`:
   ```
   gh attestation verify sdd-open-v2.46.0.tar.gz --repo robertodiasduarte/sdd-open --bundle atestado.sigstore.json
   ```
5. Procure esta linha na resposta:
   - ✅ `✓ Verification succeeded!` — o arquivo é o publicado aqui, sem nenhuma alteração. Pode usar. Se aparecer também um aviso de versão nova do `gh`, ignore: vale a linha ✓.
   - ❌ qualquer outra resposta — não use este arquivo. Veja a tabela abaixo.

| Reprovou e… | O que fazer |
|---|---|
| o arquivo virou uma pasta | Confira o `.tar.gz`, não a pasta. |
| você descompactou e compactou de novo | O arquivo novo é outro. Confira o original, baixado daqui. |
| o arquivo se chama "Source code (tar.gz)" | Esse arquivo não é assinado. Baixe o `sdd-open-v<X.Y.Z>.tar.gz`. |
| a resposta diz que o `gh` não existe | Faça o passo 1 e abra o terminal de novo. |
| a resposta diz que não achou o `atestado.sigstore.json` | Faça o passo 2. |
| nenhum desses casos | Baixe o pacote de novo desta página e confira outra vez. Se reprovar de novo, não use o arquivo e avise o autor. |

**Sem o `gh`?** No Mac, na pasta dos downloads, com o `SHA256SUMS.txt` da mesma versão: `shasum -a 256 -c SHA256SUMS.txt` — o pacote aparece com `OK`. Isso só mostra que o download não veio corrompido. Não prova quem publicou: quem troca o pacote troca a lista junto.

**O que a assinatura não diz.** Ela prova que o arquivo é o que foi publicado aqui, sem alteração. Ela não prova que a skill é segura nem que está certa: para skill de outra pessoa, leia o conteúdo antes de instalar.

## Contribuindo, licença e atribuição

Releases são curadas; abra uma issue antes de um PR — [CONTRIBUTING.md](CONTRIBUTING.md).
MIT — [LICENSE](LICENSE). A estrutura de fases descende do **AgentSpec** de Luan Moreno Maciel;
o que foi acrescentado está listado em [NOTICE](NOTICE).
