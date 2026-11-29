# Prompt de sessão — F33 S2: a fila de frentes ligada ao fluxo (pipeline autônomo)

Cole o bloco abaixo numa sessão nova do agente, aberta na pasta `~/rdd-worktrees/sdd-open-f33-s2-roadmap`
(branch `f33-s2-roadmap`, nascida de `origin/main` = `d877d2b`, `v2.31.1`).

```text
Frente F33 S2 do sdd-open (feature F33S2_ROADMAP_LIGACAO, slice s2 da frente F33 Roadmap): ligar a fila de frentes
ao fluxo. A S1 (v2.31.1) entregou o sdd/bin/roadmap.sh (estado, proximo, lint, --fila), só leitura. Esta fatia
entrega o gravador da fila (só na branch padrão, com OK de push), a skill sdd-roadmap, as chamadas na
sdd-new-session, sdd-release, sdd-handoff e sdd-checar-ambiente, e a fila real do Open no lugar da tabela
"Estado das frentes".

MODO: pipeline autônomo até a release. Avalie cada decisão, recomende e siga a recomendação, registrando-a
(Revision History, Clarifications, recibo "Decidi sozinho"). Pergunte ao Roberto SÓ o que é crítico:
  1. o OK único antes do push (o bloco da sdd-release);
  2. a dispensa de revisão externa, se houver (pergunta D3 da sdd-release);
  3. o OK do push da fila real do Open (E7), que grava na main fora da release;
  4. uma decisão de produto que contrarie o BRAINSTORM_F33_ROADMAP.md (D1 a D9, G1 a G4): não reabra; se o
     terreno a desmentir, pare e pergunte.
Para o Roberto: linguagem de leigo, prós, contras e custo, recomendação; quem decide é ele.

LEIA ANTES:
1. `## Sempre` de sdd/playbook.md.
2. sdd/features/ESCOPO_F33S2_ROADMAP_LIGACAO.md inteiro (entregas E1 a E8, decisões S2-D1 a S2-D6, restrições
   medidas, critérios B1 a B10).
3. sdd/features/BRAINSTORM_F33_ROADMAP.md (decisões que valem sem reabrir) e sdd/features/DESIGN_F33_ROADMAP.md
   (Decisions 2, 3, 7: leitura da padrão, leitor estrito, branch aberta).
4. sdd/handoffs/HANDOFF_F33_ROADMAP.md (Falta) e sdd/reports/BUILD_REPORT_F33_ROADMAP.md (o que a revisão achou).
5. O Anexo B (e os 2 adendos) no fim de sdd/features/ESCOPO_F33_ROADMAP.md: K1 a K12 (quadro, JSON, slot de
   publicar, apetite, roteiro da skill, docs) e a seção 6 do ESCOPO_F33S2 que os resume.

ROTEIRO:
1. Registre a linha da S2 na F33 em "Estado das frentes" de sdd/features/PLANO_F4_F15_CONSOLIDADO.md (regra F26),
   no 1º commit desta branch.
2. sdd-brainstorm: PRIMEIRO o K5 (frente descartada libera quem depende dela; a S1 saiu assim) — é decisão de
   produto: pergunte ao Roberto (crítico 4). Depois decida se o Anexo B cabe nesta fatia ou vira S3 (mais de ~10 ATs
   = dividir). Então feche S2-D1 a S2-D6 pela evidência (meça antes; ex.: S2-D4 roda o test_gerar_starter);
   marque ASSUMIDO o que não tiver evidência. Gere BRAINSTORM_F33S2_ROADMAP_LIGACAO.md.
3. sdd-define (B1 a B10 viram ATs em EARS; gate com `test -f tests/test_f33s2_*.py` antes do discover, LM-058;
   publish-gate sobre o pacote montado). Governança pelo revisor fresco.
4. sdd-design, com revisão obrigatória (arquivos novos ≥ 3). Ver "REVISÃO" abaixo.
5. sdd-build: testes antes do código, antes vermelho por AT, sabotagens, Verify Gate inteiro.
6. sdd-release: minor (v2.32.0, conferir com `GIT_TERMINAL_PROMPT=0 git ls-remote --tags origin`), tag posta à mão
   no mesmo push atômico do commit. Depois do OK: Release conferida (baixar, `shasum -a 256 -c`, VERSION),
   papel (ficha, plano, colheita, custo).
7. E7 (fila real do Open) só depois da release: grave sdd/ROADMAP.md pelo gravador novo, a partir de
   sdd/reports/evidence/F33_ROADMAP/OPEN_estado.log (frentes F33, F34 Smoke com Playwright, F23 em espera), com o
   corte decidido em S2-D6; peça o OK do push (crítico 3); congele a tabela e o cronograma com o ponteiro.

REVISÃO (lição da S1, BUILD_REPORT_F33_ROADMAP):
- O par openrouter:deepseek/deepseek-v4-pro (revisor) + openrouter:qwen/qwen3.7-plus (auditor) aprovou o DESIGN e o
  código da S1 "sem achados" em segundos; revisões em contexto fresco que EXECUTAM casos acharam 7 problemas no
  DESIGN e 10 defeitos provados no código. Revisão sem nenhum achado num diff com código novo = rasa: peça uma
  segunda leitura que execute casos (subagente fresco, ou outro vendor), além do par.
- A chave da OpenRouter está em ~/.config/rdd-eval.env (carregar só no processo: `set -a; . ~/.config/rdd-eval.env;
  set +a`). Antes, o saldo: /api/v1/credits (limit_remaining é o limite da chave, não o saldo). Em 29/11, depois da
  S1, o saldo era US$ 0,65, e cada rodada custou US$ 0,13 a 0,39: sem recarga, cabem 2 a 4 rodadas. Saldo que não
  cobre a rodada é pergunta crítica (recarregar, outra engine, ou só a revisão em contexto fresco), nunca dispensa calada.
- `adversarial-review.sh --conferir` só aceita a revisão desta versão do código: qualquer conserto depois dela pede
  rodada nova. Ledger da revisão: severidade HIGH|MED|LOW, dano sim|nao, a pasta EXTERNAL_REVIEW_* na última coluna
  (revisão sem pasta vai para o Advisor Ledger do DESIGN ou do BUILD_REPORT, não para o ledger).

REGRAS QUE MORDEM AQUI (todas medidas na S1 ou nesta abertura):
- Teto de 500 linhas por SKILL.md (LM-038): sdd-new-session tem 445, sdd-release 459. Texto novo em references/.
- As 4 skills ligadas são geradas no starter: citar sdd/bin/ ou sdd/templates/ no texto delas derruba o gerador
  (LM-035). Rode `python3 -B -m unittest discover -s tests -p 'test_gerar_starter*.py'` antes do gate.
- Pergunta nova [Dn · …] sobe "42 pergunta(s) em 31 arquivo(s)" de tests/test_decisoes_lint.py (LM-044).
- Versão de cada skill tocada sobe (check-versions); não toque sdd-define/design/build (LM-053).
- Skill nova: fonte em .agents/skills/; MANIFEST.txt no mesmo commit (LM-037); `bin/sdd-open.sh sync` para as cópias.
- Caminho entre crases no sdd/WORKFLOW_CONTRACTS.yaml tem de existir no repositório (test_f12_textos): o
  sdd/ROADMAP.md do projeto vai sem crases lá.
- print de teste só com caracteres do cp1252: o ▶ num print derrubou a Release v2.31.0 no Windows (a tag ficou sem
  Release; a v2.31.1 saiu com o conserto). Antes do gate: procurar print com caractere fora do cp1252.
- O shell desta sessão é zsh: variável não se parte em palavras; laço com lista de argumentos vai num script bash.
- `rm -rf` com `$(...)` é bloqueado: imprima o caminho e remova o literal.
- O Verify Gate inteiro leva ~45 min (3.091 testes): rode em segundo plano e não mexa na árvore enquanto ele roda;
  um conserto no meio invalida o gate e a revisão.
- CI do Windows: queda só por tempo (fatia 13: test_contexto_lint.Sabotagem, test_sdd_open.Projeto) no commit da
  ponta ⇒ `gh run rerun <id> --failed`; nunca rerun de um run de commit antigo.
- A fila do próprio Open NÃO pode ir no pacote: `sdd/** export-ignore` já a tira; o AT confere no pacote montado.
- O gravador nunca escreve fora de sdd/ROADMAP.md e nunca empurra sem o OK; sem sdd/ROADMAP.md, nenhuma skill muda
  de comportamento (P11).
- Repositório público: do projeto privado entram só contagens (nenhum nome de feature, caminho, aluno ou domínio).
  Rodada lá só de leitura, com `--fila <rascunho>` fora dos dois repositórios.
- Publish-gate sobre o pacote, como o CI: `P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash
  scripts/publish-gate.sh "$P"`.

FIM: relatório final com versão, SHAs, Release conferida, custo, o recibo "Decidi sozinho" e o resumo de etapa;
ficha da F33 atualizada (a S2 no bloco Publicado; Status ✅ se a frente encerrar com o ledger shipado).
```
