# Prompt de sessão — F33 S3: quadro, JSON, publicar e apetite (pipeline autônomo)

Cole o bloco abaixo numa sessão nova do agente, aberta na pasta `~/rdd-worktrees/sdd-open-f33-s3-roadmap`
(branch `f33-s3-roadmap`, nascida de `origin/main` = `e042ea1`, depois da `v2.32.0`; a fila já aponta a F33 para
esta branch, `53df378`).

```text
Frente F33 S3 do sdd-open (feature F33S3_ROADMAP_QUADRO, slice s3 da frente F33 Roadmap): o quadro e a ligação com
fora. A S1 (v2.31.1) deu o roadmap.sh (estado, proximo, lint); a S2 (v2.32.0) deu o roadmap-gravar.sh, K5 e K6, a
skill sdd-roadmap e as ligações nas skills, e a fila real do Open está na main (sdd/ROADMAP.md). Esta fatia entrega
o que o brainstorm da S2 mandou para a S3: K1 e K8 (roadmap.sh quadro), K2 (--json no estado e no quadro), K3 e K4
(slot roadmap.publicar_cmd e as chamadas) e K7 (chave apetite), todos do Anexo B de
sdd/features/ESCOPO_F33_ROADMAP.md.

MODO: pipeline autônomo até a release. Avalie cada decisão, recomende e siga a recomendação, registrando-a
(Revision History, Clarifications, recibo "Decidi sozinho"). Pergunte ao Roberto SÓ o que é crítico:
  1. o OK único antes do push (o bloco da sdd-release);
  2. a dispensa de revisão externa, se houver, ou saldo da OpenRouter que não cobre a rodada;
  3. todo push da fila (sdd/ROADMAP.md) pelo roadmap-gravar.sh, que grava na main fora da release;
  4. decisão de produto que contrarie os brainstorms da F33 e da S2 (D1 a D9, G1 a G4, K5, K6): não reabra; se o
     terreno a desmentir, pare e pergunte. Em especial: o K7 muda o leitor estrito e talvez o "formato" da fila
     (formato: 1 → 2?): é decisão de produto, pergunte.
Para o Roberto: linguagem de leigo, prós, contras e custo, recomendação; quem decide é ele.

LEIA ANTES:
1. `## Sempre` de sdd/playbook.md.
2. O Anexo B e os 2 adendos no fim de sdd/features/ESCOPO_F33_ROADMAP.md (K1 a K12) e a seção 6 de
   sdd/features/ESCOPO_F33S2_ROADMAP_LIGACAO.md.
3. sdd/features/BRAINSTORM_F33S2_ROADMAP_LIGACAO.md (por que K1–K4, K7, K8 vieram para cá) e
   sdd/features/DESIGN_F33S2_ROADMAP_LIGACAO.md (Decisions 2 a 7: gravador por plumbing, push seguro, edição por blocos,
   --so-fila, K5, K6) e sdd/features/DESIGN_F33_ROADMAP.md (Decisions 3 e 8: leitor estrito, saída fixa).
4. sdd/handoffs/HANDOFF_F33S2_ROADMAP_LIGACAO.md (Falta) e sdd/reports/BUILD_REPORT_F33S2_ROADMAP_LIGACAO.md (o que as
   revisões acharam e os candidatos ao playbook).
5. bash sdd/bin/roadmap.sh estado (a fila real do Open; a S3 é a "proxima" da F33).

ROTEIRO:
1. No 1º commit desta branch: este prompt e a linha da S3 na F33. A tabela "Estado das frentes" do
   sdd/features/PLANO_F4_F15_CONSOLIDADO.md está CONGELADA (E7): não acrescente linha nela; o estado mora na fila.
2. sdd-brainstorm: feche pela evidência, uma por vez, e marque ASSUMIDO o que não tiver: (a) o formato do quadro
   (colunas Depois · Próximo · Em andamento · Publicado; fronteira K8); (b) o contrato do --json ("formato": 1, só
   acréscimo, id estável, nenhum caminho absoluto nem nome de máquina); (c) o slot publicar_cmd (vazio = nada muda;
   falha avisa em 1 linha e nunca para release nem ficha; recebe o JSON pelo stdin); (d) K7 (pergunta ao Roberto);
   (e) o achado da abertura desta frente: com a worktree nova sem documentos, o proximo ainda sugere /sdd-new-session
   em vez de /sdd-brainstorm, porque a fase vem dos ledgers da S2 — decidir se a S3 conserta (a fatia aberta e sem
   documento deveria dar Brainstorm). Se passar de ~10 ATs, divida de novo.
3. sdd-define (ATs em EARS; gate com `test -f tests/test_f33s3_*.py` antes do discover, LM-058; publish-gate sobre o
   pacote montado). Governança pelo revisor fresco (o JSON pode ir para uma plataforma: confira dado pessoal).
4. sdd-design, com revisão obrigatória se houver ≥ 3 arquivos novos. Ver "REVISÃO".
5. sdd-build: testes antes do código, antes vermelho por AT, sabotagens, Verify Gate inteiro.
6. sdd-release: minor (v2.33.0, conferir com `GIT_TERMINAL_PROMPT=0 git ls-remote --tags origin`), tag posta à mão no
   mesmo push atômico do commit. Depois do OK: Release conferida (baixar, `shasum -a 256 -c`, VERSION), papel (ficha,
   colheita, custo). Se a S3 fechar a F33: `roadmap-gravar.sh encerrar F33` (com OK) ou ledger `shipado`.

REVISÃO (lições da S1 e da S2):
- O par openrouter:deepseek/deepseek-v4-pro + openrouter:qwen/qwen3.7-plus foi raso nas duas fatias (DESIGN "sem
  achados" ou fora de foco); quem achou os defeitos foram revisões em contexto fresco que EXECUTAM casos em bares e
  clones temporários (S2: 11 no DESIGN, 8 no código). Peça sempre essa leitura, além do par.
- O auditor qwen passou do teto de 15 min 2 vezes na S2 (exit 67): troque só o auditor por `--auditor claude` (pela
  assinatura; diversidade: vendor), sem gastar a OpenRouter.
- Chave em ~/.config/rdd-eval.env (carregar só no processo: `set -a; . ~/.config/rdd-eval.env; set +a`). Saldo em
  29/11 depois da S2: US$ 0,08 — não cobre uma rodada; confira /api/v1/credits e peça a recarga ao Roberto antes.
- `adversarial-review.sh --conferir` só aceita a revisão desta versão do código, e o diff inclui tests/: qualquer
  conserto depois dela, inclusive em teste, pede rodada nova. Junte os consertos antes da rodada final.

REGRAS QUE MORDERAM NA S2 (e as de antes):
- Versão de skill fixada em testes: procure todas as formas antes do gate, inclusive com aspas
  (`grep -rnE 'version: "X\.Y\.Z"|<skill> vX\.Y\.Z|"X\.Y\.Z"' tests/`); na S2, 2 escaparam e custaram um gate de 38 min.
- Pergunta nova `[Dn · …]` só conta se o negrito terminar em `?**`; confira que o "N pergunta(s) em M arquivo(s)" do
  `sdd-decisoes-lint.sh --sites .agents/skills` subiu e suba o test_decisoes_lint (LM-044).
- `print` de contagem em teste com subTest: conte só os casos que passaram (`ok += 1` dentro do with); senão o log de
  "antes" diz PASS com tudo falhando.
- Commite o BUILD_REPORT e todo log de evidência ANTES de aterrissar a release: na S2, 3 logs e 1 linha ficaram fora do
  commit da v2.32.0.
- I/O de conteúdo versionado em bytes (git show, hash-object), UTF-8 estrito, fim de linha do arquivo preservado.
- Teto de 500 linhas por SKILL.md (LM-038; sdd-release tem 463); skills do starter não citam sdd/bin (LM-035: frase
  condicional + troca em scripts/starter/trocas/, e a troca não pode deixar resíduo — compare o starter gerado de
  origin/main e de HEAD); `python3 -B -m unittest discover -s tests -p 'test_gerar_starter*.py'` antes do gate.
- Skill nova: contagens fixas em test_conversa, test_docs, test_skill_lint, test_f21_textos e test_f27_textos, a ficha
  no guia do aluno, os 2 READMEs, AGENTS.md.tmpl, MANIFEST.txt (LM-037).
- Caminho entre crases no sdd/WORKFLOW_CONTRACTS.yaml tem de existir no repositório (test_f12_textos).
- print de teste só com caracteres do cp1252 (a lição da v2.31.0).
- O shell é zsh: sem PIPESTATUS e sem word-splitting; laço e exit de pipeline num script bash. `rm` com variável é
  bloqueado: escreva o caminho literal.
- O Verify Gate inteiro leva ~38 min (3.128 testes): rode em segundo plano, com o log no scratchpad, e não mexa na
  árvore enquanto ele roda. `test_checar.TestRemoto.test_rede_pendurada_inteira_api_e_remoto` é instável por tempo
  (12,10 s com teto de 12 s): confirme isolado antes de culpar o código.
- CI do Windows: queda só por tempo no commit da ponta ⇒ `gh run rerun <id> --failed`; nunca rerun de commit antigo.
- A fila do Open não vai no pacote (`sdd/** export-ignore`); o AT confere no pacote montado.
- Repositório público: do projeto privado entram só contagens.
- Publish-gate sobre o pacote, como o CI: `P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash
  scripts/publish-gate.sh "$P"` (barra e-mail fora de example.com, inclusive em mensagem de script).

FIM: relatório final com versão, SHAs, Release conferida, custo, o recibo "Decidi sozinho" e o resumo de etapa;
ficha da S3 (própria, como a da S2) e a da F33 atualizadas; o próximo da fila (`bash sdd/bin/roadmap.sh proximo`).
```
