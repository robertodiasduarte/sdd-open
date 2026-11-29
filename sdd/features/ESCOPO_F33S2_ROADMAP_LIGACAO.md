# ESCOPO — F33 S2: a fila de frentes ligada ao fluxo (gravação, skills, starter, fila do Open)

> **Status:** proposta, antes do Brainstorm · **Data:** 2026-11-29 · **Base:** `origin/main` = `d877d2b` (`v2.31.1`)
> **Frente:** F33 Roadmap, fatia S2 (feature com id próprio, `F33S2_ROADMAP_LIGACAO`, pela D1: a fila diz a que frente
> ela pertence; o ledger desta fatia é `slice_id: s2`).
> **Entrada obrigatória:** `sdd/features/BRAINSTORM_F33_ROADMAP.md` (D1 a D9, G1 a G4, M1 a M3, V1: decisões que
> **valem para a S2 sem reabrir**), `sdd/features/DESIGN_F33_ROADMAP.md` (como a S1 lê a fila) e
> `sdd/handoffs/HANDOFF_F33_ROADMAP.md` (Falta, item 1).

## 1. O que a S1 entregou (v2.31.1)

`bash sdd/bin/roadmap.sh estado|proximo|lint [--fila <arquivo>]`, só leitura e sem rede, sobre `sdd/ROADMAP.md` lido
da branch padrão. Exit codes `0 · 2 · 10 · 11 · 20 · 64`. Sem a fila, os três saem `11` sem aviso. Contrato em
`sdd/WORKFLOW_CONTRACTS.yaml` › `roadmap`; doc em `docs/fronts-queue.md` (EN e pt-BR).

O que a S1 **não** faz, e é desta fatia: ninguém grava a fila (hoje só à mão, na `main`); nenhuma skill chama o
`roadmap.sh`; o Open não tem `sdd/ROADMAP.md` (a tabela *Estado das frentes* continua sendo a fonte); o starter não
sabe que a fila existe.

## 2. O que a S2 entrega (decidido no brainstorm da F33; não reabrir)

| # | Entrega | Decisão de origem |
|---|---|---|
| E1 | **Verbo que grava a fila**, só na branch padrão: monta um checkout temporário de `origin/<padrão>`, aplica a mudança, roda o `lint` (exit 2 ⇒ não grava), faz um commit de uma linha e **pede o OK antes do push**; push recusado ⇒ busca de novo e refaz **uma** vez; na 2ª recusa, para com a mensagem; **nunca** `--force` | D3, G3, P12 |
| E2 | **Skill `sdd-roadmap`**: conversa para incluir frente ou feature, reordenar, encerrar, descartar e "onde estou?"; tudo o que grava passa pelo verbo E1 | P1, D5 |
| E3 | **`sdd-new-session`**: ao abrir uma frente num projeto com a fila, confere se ela tem linha; sem linha, pergunta onde entra; grava `- branch:` na linha da frente (pelo E1) | D9 |
| E4 | **`sdd-release`**: o pré-voo roda o `lint` (erro ⇒ aviso no bloco do OK, nunca aborta pela fila); o relatório final termina com o `proximo` e a contagem de avisos | D8, P3 (a release **não** grava na fila) |
| E5 | **`sdd-handoff`**: o fecho da ficha termina com o `proximo` | P7 |
| E6 | **`sdd-checar-ambiente`**: as worktrees órfãs que ela já lista ganham "sem linha no roadmap" (lê o `lint`) | 5.3 do escopo da F33 |
| E7 | **Fila real do Open** (`sdd/ROADMAP.md`) gravada pelo E1, a partir do rascunho medido na S1; a tabela *Estado das frentes* e o *Cronograma recomendado* do `PLANO_F4_F15_CONSOLIDADO.md` **congelam** com um ponteiro para a fila | D7 |
| E8 | Sem `sdd/ROADMAP.md`, **nada muda** em nenhuma skill: nenhuma frase, pergunta ou parada nova | P11 |

## 3. Decisões em aberto (para o Brainstorm desta fatia, uma por vez)

| # | Pergunta | Opções | Recomendação |
|---|---|---|---|
| S2-D1 | Onde mora o verbo que grava? | (a) `roadmap.sh` ganha `incluir|mover|encerrar|descartar|vincular` · (b) script próprio `roadmap-gravar.sh` | (b): o `roadmap.sh` continua só leitura, como o contrato da S1 promete; o gravador reusa o leitor estrito por chamada |
| S2-D2 | Quem faz o push da fila? | (a) o script, depois do OK que a skill pede · (b) o script só commita no checkout temporário e a skill dá o comando de push | (a), com o OK sempre na skill (uma pergunta), e o script recusando push sem a flag que só a skill passa |
| S2-D3 | O starter recebe a fila? | (a) sim: `roadmap.sh`, molde e a skill `sdd-roadmap` na geração · (b) não na S2: o starter é para quem tem uma feature | (b): P11 já protege o aluno, e o gerador do starter (LM-035) e o teto de linhas pesam; registrar como "pode voltar" |
| S2-D4 | Como as skills de fase chamam o `roadmap.sh` sem quebrar o starter? | (a) texto nas skills, com o trecho fora do que o starter gera · (b) só nas versões do Open, via `references/` que o starter não copia | medir o gerador antes de decidir (`python3 -B -m unittest discover -s tests -p 'test_gerar_starter*.py'`) |
| S2-D5 | A `sdd-new-session` pergunta onde entra a frente sem linha — e se a resposta for "não sei"? | (a) entra no fim da fila · (b) não grava e avisa | (a): fim da fila é a posição mais conservadora e o `lint` não acusa mais a worktree |
| S2-D6 | Corte da fila real do Open | `v2.30.0` (o rascunho da S1) ou `v2.31.1` | `v2.31.1`: tudo até a S1 é passado, e a F33 entra pela linha dela |

## 4. Restrições medidas (2026-11-29)

| Fato | Efeito |
|---|---|
| `sdd-new-session/SKILL.md` tem 445 linhas e `sdd-release/SKILL.md` 459; o teto é 500 (LM-038) | texto novo vai para `references/`; a `SKILL.md` só aponta |
| As 4 skills ligadas (`sdd-new-session`, `sdd-release`, `sdd-handoff`, `sdd-checar-ambiente`) estão em `scripts/starter/lista.txt` | texto que cite `sdd/bin/…` ou `sdd/templates/…` derruba o lint do init do gerador (LM-035); rodar `test_gerar_starter` antes do gate |
| `tests/test_decisoes_lint.py` fixa "42 pergunta(s) em 31 arquivo(s)" | cada pergunta nova `[Dn · …]` sobe a asserção no mesmo commit (LM-044) |
| Skill com versão nova: `check-versions.py`; `sdd-define/design/build` também no `web/MODO_WEB.md` (LM-053) | subir a versão de cada skill tocada; as 3 de fase não devem ser tocadas |
| Skill nova (`sdd-roadmap`) | `.agents/skills/` é a fonte; cópias por `bin/sdd-open.sh sync`; entrada no `MANIFEST.txt` e no `.gitattributes` se for pasta nova fora das liberadas (LM-037, LM-045) |
| `release.yml` publica sozinho a cada push na `main` que toque `.agents/skills/**` ou `sdd/bin/**` (patch); um minor exige a tag posta à mão no mesmo push (`next-version.sh`) | S2 traz comando e skill novos ⇒ **minor** (`v2.32.0`, conferir com `git ls-remote --tags origin`) com a tag no push atômico |
| O CI do Windows roda 16 fatias e já caiu por lentidão (`test_contexto_lint.Sabotagem` 121,8 s; `test_sdd_open.Projeto` 600 s) | se cair só por tempo no mesmo commit da ponta, repetir os jobs que falharam (`gh run rerun <id> --failed`), nunca um run de commit antigo |

## 5. Critérios de aceite (rascunho; viram ATs no Define)

| # | Critério |
|---|---|
| B1 | O gravador recusa (`2`) mudança que deixaria a fila malformada, sem commit nenhum |
| B2 | O gravador só toca `sdd/ROADMAP.md`, num checkout temporário de `origin/<padrão>`; a pasta atual e a worktree ficam iguais |
| B3 | Sem o OK (a flag da skill), não há push; com push recusado, uma nova tentativa depois da busca; na 2ª, para; nunca `--force` (repositório bare de fixture) |
| B4 | Duas gravações concorrentes (dois clones) terminam com a fila tendo as duas mudanças, ou a 2ª parada com a mensagem |
| B5 | `sdd-new-session` num projeto **sem** fila: o texto e as perguntas são os de hoje (teste de contrato de texto) |
| B6 | `sdd-new-session` num projeto **com** fila e frente sem linha: uma pergunta, e a linha gravada com `branch:` |
| B7 | `sdd-release` e `sdd-handoff`: com fila, o fecho mostra o `PROXIMO:`; sem fila, nada |
| B8 | `sdd-checar-ambiente`: worktree órfã sem linha marcada; sem fila, a saída de hoje |
| B9 | O Open publica com `sdd/ROADMAP.md` na `main` (fora do pacote) e a tabela congelada com o ponteiro; `roadmap.sh lint` no Open sai `0` |
| B10 | Suíte inteira, `test_gerar_starter`, publish-gate sobre o pacote e `check-versions` verdes |

## 6. Insumo do Anexo B do escopo da F33 (K1 a K12): entra no Brainstorm desta fatia

O `ESCOPO_F33_ROADMAP.md` ganhou em 29/11, depois do build da S1, o **Anexo B** (quadro Kanban, ligação com a
plataforma) e dois adendos (revisão do ebook "Uma frente de cada vez", conferida no código). O anexo foi escrito na
pasta da S1 sem commit e veio para esta branch no 1º commit dela. Ele marca K1 a K12 como insumo do DEFINE da S2:

| ID | O que | Situação |
|---|---|---|
| K1, K8 | `roadmap.sh quadro` (Depois · Próximo · Em andamento · Publicado), mesmo cálculo do `estado` | proposta; K8 é a regra da fronteira Próximo/Depois |
| K2 | `--json` no `estado` e no `quadro`, `"formato": 1` | proposta |
| K3, K4 | slot `roadmap.publicar_cmd` (vazio por padrão) chamado no fim da `sdd-new-session`, `sdd-release` e `sdd-handoff` | proposta |
| **K5** | **frente `descartada` hoje libera quem depende dela** (o `proximo` a trata como encerrada) | **o anexo pedia decidir antes da release da S1, que já saiu (v2.31.1) com esse comportamento.** Decidir primeiro no Brainstorm da S2: (a) `descartada` bloqueia quem depende (20 no `proximo`, aviso no `lint`) ou (b) manter e documentar |
| K6, K12 | o `proximo` prefere retomar a frente aberta mais alta; mensagens por exit code | proposta |
| K7 | chave opcional `apetite` na fila | proposta (muda o leitor estrito e o `formato`?) |
| K9 | testes a partir dos cenários do ebook | (a) com o K5; (b) a (d) na S2 |
| K10 | roteiro da skill `sdd-roadmap` (adoção, revisão semanal, ordem, ideia nova) | complementa o E2 |
| K11 | seção "Como usar a fila" nos docs EN e pt-BR, sem link para o ebook | complementa o E2 |

Peso: com o Anexo B, a S2 pode passar de ~10 ATs. O Brainstorm decide se divide (ex.: S2 = gravação e ligação;
S3 = quadro, JSON e publicar) em vez de inchar uma fatia só.

## 7. Fora do escopo

- Tudo o que o YAGNI da F33 tirou (prioridade automática, datas, GitHub Issues, limite de WIP, aviso por N dias, total
  de fatias, `decisao: em espera`, YAML).
- Mudar o leitor da S1 além do que o gravador precisar (qualquer mudança no `roadmap.sh` volta a passar pelos testes
  `tests/test_f33_roadmap.py`, 42 hoje).
- O smoke com Playwright (F34, anexo A do `ESCOPO_F33_ROADMAP.md`).
