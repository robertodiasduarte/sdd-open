# Prompt de sessão — F23 Grupo A: IA confiável no app do aluno (pipeline autônomo)

> Cole na sessão aberta **dentro** desta pasta: `~/rdd-worktrees/sdd-open-f23a-ia-confiavel`
> (branch `f23a-ia-confiavel`, nascida de `origin/main` = `e33e5a0`). Escrito em 2026-12-06.
> Responda sempre em português. Repositório PÚBLICO: nenhum nome de aluno, cliente, frente privada ou número medido
> no repositório privado entra em commit, evidência, CHANGELOG ou ledger — só contagens e casos ilustrativos.
> As skills ficam em `.agents/skills/<nome>/SKILL.md`: leia o SKILL.md pelo caminho e siga-o.

## Objetivo

Retomar a F23 pelo **Grupo A** (em espera desde 17/11; o Roberto decidiu retomar em 06/12) e levá-lo até a release,
em modo autônomo: **você avalia prós e contras de cada decisão, decide sozinho o que é de rotina e registra; só
pergunta o que é crítico** (definição exata abaixo).

O Grupo A ensina o método SDD a construir a IA do app do aluno para que ela:
- **A1 + A2** — não tome a ação errada: ferramenta (função que a IA chama) com contrato — nome = verbo do efeito,
  efeito, reversível?, alternativa só leitura quando irreversível, argumentos com efeito externo e a **validação em
  código** de cada um;
- **A3** — não chute quando devia conferir: "preciso que o responsável confira" vira saída prevista do contrato, e o
  gabarito marca cada caso `responder` / `conferir` / `tanto faz` (responder num `conferir` = erro **grave** se há
  dinheiro ou tributo);
- **A4** — só troque de modelo com prova: protocolo de custo × acerto (casos com resposta conhecida, meta por prompt,
  erro grave com meta zero, repetições, custo por tarefa concluída, teto de gasto; o modelo mais barato que bate a
  meta), com script no Open e planilha-molde no starter.

## Leia primeiro (nesta ordem)

1. `## Sempre` de `sdd/playbook.md`.
2. `sdd/handoffs/HANDOFF_F23_ECONOMIA_MENSURAVEL.md` — Decisões (ESCOPO-1, 2, 6, 7 são do Grupo A), Falta, Landmines,
   Casos em aberto.
3. `sdd/features/ESCOPO_F23_ECONOMIA_MENSURAVEL.md` §3 (lições 3, 4, 6, 7 e os papers) e §4 (tabela do Grupo A:
   "onde o Open está hoje" × "o que entra").
4. `sdd/features/BRAINSTORM_F23_ECONOMIA_MENSURAVEL.md` — decisões 8 a 10, prova do Grupo A, YAGNI.
5. As superfícies que o Grupo A muda, para saber o estado de HOJE (a F23 é de 15/11; o Open andou até a v2.44):
   `sdd/templates/LLM_PROMPTS_DESIGN.md` (ou onde o inventário de prompts morar hoje), `sdd/bin/design-lint.py`
   (campos `one-shot`/`loop`), `.agents/skills/sdd-prompt-builder/` (`prompt-building-rules.md`: `<tools>`,
   `<missing_context_rules>`), `.agents/skills/sdd-loop-builder/` (`NEEDS_APPROVAL`), `.agents/skills/sdd-seguranca/`
   (item "agente com poder demais"), `.agents/skills/sdd-define/` (gate `eval`), `sdd/bin/papel-serie.sh` e
   `papel-medir.sh` (B2: série de medição com teto), o gerador do starter.
6. `bash sdd/bin/playbook-lint.sh --grep <termo> sdd/playbook.md` para: `design-lint`, `inventário`, `prompt-builder`,
   `starter`, `MANIFEST`, `eval`, `papel-serie`, `ferramenta`.

## O pipeline

1. **Investigação curta (só leitura).** Grave `sdd/features/INVESTIGACAO_F23A_IA_CONFIAVEL.md` pela `sdd-investigar`:
   o que já existe hoje de cada A1–A4 (pode ter nascido algo depois de 15/11 — ex.: F36/F39/F43 na `sdd-seguranca`),
   o que mudou nas superfícies, e o que sobra de fato para fazer. Se algum item já estiver coberto, ele sai do escopo
   (decisão sua, registrada; é rotina).
2. **Fatiamento (decisão sua, registrada).** Ponto de partida recomendado, a confirmar pela investigação:
   - **S1 — A1+A2 contrato de ferramenta**: linha `Tipo=ferramenta` no inventário, `design-lint` conferindo, regra
     `<tools>` do prompt-builder, ponte com a `sdd-seguranca` e a `sdd-loop-builder`. Menor e independente.
   - **S2 — A3+A4 gabarito e medição**: saída `conferir` no contrato, gabarito por caso, protocolo e script de
     medição, gate `eval` do Define, planilha-molde do starter.
   Cada fatia publica sozinha (release própria). Comece pela S1.
3. **Por fatia:** `sdd-define` (ATs em EARS + Verify Gate executável; o bloco 3 do BRAINSTORM é a entrada; a decisão
   de governança e o passo de segurança seguem a skill) → `sdd-drive` (Design, Build tarefa a tarefa em contexto
   fresco, Verify Gate, correções até o limite de rodadas; ele para antes de publicar) → revisão externa adversarial
   → `sdd-release`.
4. **Ficha:** mantenha a ficha da F23 (`HANDOFF_F23_ECONOMIA_MENSURAVEL.md`) por acréscimo, com uma subseção por
   fatia do Grupo A, como as B1–B3. Feature IDs: `F23A1_CONTRATO_FERRAMENTA`, `F23A2_CONFERIR_E_MEDIR` (ou o que o
   fatiamento decidir, no mesmo padrão).

## Como decidir sozinho (toda decisão que não é crítica)

Para cada decisão, antes de seguir:
1. Liste 2 ou 3 opções reais (não espantalhos).
2. Para cada uma: prós, contras, risco para o aluno iniciante, custo de desfazer depois, o que o playbook e as
   decisões do Roberto já dizem.
3. Escolha pela ordem: **o que o Roberto já decidiu** > **segurança do aluno** > **o que se desfaz fácil** > **menos
   peça nova (reusar o que existe; YAGNI)** > **menos texto para o aluno ler**.
4. Registre como ADR curto no DESIGN (ou DEFINE, se for de requisito): contexto · opções · escolha · porquê · como
   desfazer. E acrescente uma linha no recibo **"Decidi sozinho"** do resumo de etapa daquela fase.
5. Se ao listar os prós e contras a decisão cair numa classe crítica abaixo, ela vira pergunta.

**Já decidido pelo Roberto — não reabra:** ESCOPO-1 (linha própria `Tipo=ferramenta` com contrato, absorve o A2,
`design-lint` confere), ESCOPO-2 (gabarito `responder`/`conferir`/`tanto faz`; erro grave com dinheiro/tributo; sem
teto numérico; taxa de conferência ao lado do acerto), ESCOPO-6 (A4 no starter = planilha-molde + passo a passo, sem
terminal), ESCOPO-7 (dados brutos do caso: condicional; sem eles, 3 casos ilustrativos marcados como tal), lições
1, 2 e 5 fora. Também: release pré-autorizada quando tudo está verde (abaixo).

## Pergunte SÓ o que é crítico

Use o formato de `sdd/templates/fragments/PERGUNTA_DECISAO.md`, com a marca da classe, a recomendada primeiro com o
porquê dos prós e contras, e **não sei**. Junte as perguntas pendentes da mesma fase numa só mensagem (numeradas) em
vez de parar várias vezes. Crítico é:

- **[D1 · não se desfaz]** — publicar o **starter** (outro repositório; o Roberto sempre autorizou cada geração);
  gasto pago acima de **US$ 20 nominal** numa medição (o A4 pode rodar modelos de verdade: proponha o teto antes);
  qualquer envio fora da pasta que não seja a release pré-autorizada.
- **[D2 · muda o produto]** só quando: corta ou adia uma das lições A1–A4; contraria uma decisão do Roberto acima; ou
  **quebra projeto de aluno que já existe** (ex.: o `design-lint` passar a recusar DESIGN antigo sem linha de
  ferramenta — proponha a forma de transição, mas a escolha entre "aviso" e "recusa" para projetos antigos é dele).
- **[D3 · muda a regra do método]** só quando é regra nova **além** do que o ESCOPO já fixou: tornar o gate `eval`
  obrigatório onde hoje é opcional, mudar o playbook, dispensar uma revisão.
- **[D4 · limite de tentativas]** — a revisão não convergiu (3 rodadas) ou o avaliador falhou 2 ciclos.
- **[D5 · provas em conflito]** — achado grave refutado com evidência dos dois lados.
- Dado pessoal ou dado do repositório privado que precisaria entrar no Open.

Todo o resto (nomes de campo, formato de arquivo, ordem das tarefas, texto de aviso, estrutura de teste, onde mora
cada regra, quantos casos ilustrativos, qual script reusar) é **seu**: decida com o método acima e siga.

## Release

Pré-autorizada pelo Roberto quando **tudo** está verde: Verify Gate 0; report-lint, lint, drift, testes do diff e
ledger da revisão verdes; revisão externa da versão final sem achado pendente (OpenRouter liberado: informe o custo);
raio de impacto sem consumidor quebrado nem invariante violada; varredura de segurança sem achado novo; veredito PASS
ou CONCERNS só com avisos conhecidos ⇒ publique (push + tag + verificar + papel) e mostre o bloco do OK como recibo.
Qualquer coisa fora disso (gate ≠ 0, WAIVED, FAIL-candidato, achado sem decisão, INV `estado=humano`, smoke vermelho)
⇒ pare e pergunte. A geração do starter **não** está pré-autorizada (D1 acima).

## Landmines conhecidas desta frente

- Todo arquivo novo do pacote entra no `MANIFEST.txt` (LM-037); a `sdd-release` tem teto de 500 linhas (LM-038).
- Skill do starter que cita `sdd/bin/` derruba o gerador e ~30 testes: rode `test_gerar_starter` antes do gate.
- Teste que pergunta a plataforma usa as constantes de `tests/apoio.py`, nunca `os.name`; CI do Windows pega
  argumento com quebra de linha e travas de arquivo.
- Série de medição numa caixa de areia igual à sessão real (B2); `/tmp` pode estar bloqueado na caixa.
- Nunca pôr nome ou preço de modelo no pacote (escolha local, fora do pacote); `precos.tsv` só por commit revisado.
- IDs `LM-nnn` colidem entre sessões paralelas: busque a `origin/main` antes de propor um; nunca `--ours`/`--theirs`
  no playbook.
- Há outra frente correndo em paralelo (conserto do `--conferir-entrada`, em `playbook-curator.sh` e na skill
  `sdd-playbook`): não toque nesses arquivos; quem publicar por último rebaseia (versão e CHANGELOG).

## Fora do escopo

- Repositório privado (`~/RDD/Wordpress`): nada.
- Fila `sdd/ROADMAP.md`: só pela `sdd-roadmap` (`roadmap-gravar.sh`); não edite à mão.
- Pendências das fatias B (meta do avaliador, preço do codex, `test_checar` instável): só se a investigação mostrar
  que bloqueiam o Grupo A.

## A cada fim de fase

Resumo de etapa (`sdd/templates/fragments/RESUMO_ETAPA.md`) com o recibo **Decidi sozinho** (uma linha por decisão:
o quê, a escolha, o porquê em meia frase). Ao fim de cada fatia publicada: versão, commit, veredito, custo
(sessões + revisão), o que ficou para a fatia seguinte. Se o contexto apertar, `sdd-handoff` antes de parar.
