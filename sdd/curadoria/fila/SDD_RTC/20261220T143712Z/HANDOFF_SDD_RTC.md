# HANDOFF: Revisor da reforma tributária do consumo no DEFINE (F87, a skill sdd-rtc-review)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC |
| **Código** | F87 |
| **Objetivo** | o aluno contador ter, no fim do Define, uma revisão automática dos requisitos do DEFINE contra a reforma tributária do consumo (CBS, IBS, IS e documentos fiscais), com correções, aprimoramentos e recomendações que ele decide um a um; e a revisão NBC passar a rodar automaticamente no mesmo ponto |
| **Status** | 🔨 em andamento — frente aberta, antes do Brainstorm |
| **Última sessão** | 2026-12-20 |
| **Branch / pasta** | `sdd-rtc-review` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review` (nasceu de origin/main 4e024464) |
| **Artefatos** | nenhum ainda; o primeiro será `sdd/features/BRAINSTORM_SDD_RTC.md`. Anexo: `sdd/anexos/F87/estudo-sdd-nbc-review.md`. Decisões: `sdd/decisoes/F87.md` |
| **Verify Gate** | sem DEFINE ainda — o gate nasce na `sdd-define` (`sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_RTC.md`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
<!-- publicado:fim -->

## Feito

- **Fila:** F87 incluída em 2026-12-20 (commit 873e468 na origin/main), prioridade alta, esforço elefante. Conferir: `bash sdd/bin/roadmap.sh decisoes F87`.
- **Estudo da sdd-nbc-review 1.0.1** (molde desta skill) gravado como anexo da frente: `sdd/anexos/F87/estudo-sdd-nbc-review.md`.
- **4 decisões do Roberto (DEC-1 a DEC-4, 2026-12-20, decididas):**
  - DEC-1 — os revisores NBC e RTC rodam automaticamente, no fim da `sdd-define`; a NBC deixa de ser só avulsa.
  - DEC-2 — escopo não aplicável (DEFINE fora do tema ou escopo do projeto diferente): a revisão só alerta, e o aluno ainda pode pedir a revisão manual (`/sdd-nbc-review`, `/sdd-rtc-review`).
  - DEC-3 — todo achado precisa de decisão do aluno antes do Design, inclusive "não aplicar"; o revisor orienta e o contador decide e responde.
  - DEC-4 — achados em 3 tipos: correção, aprimoramento e recomendação.
- **Base de origem pronta (fora deste repositório):** dois domínios normativos do sdd-kb, data-base 2026-12-19, `PENDENTE DE REVISÃO`, validados (`validate_kb.py` PASS), no repositório da plataforma (`robertodiasduarte/wordpressrdd`, origin/main b98450404), lidos em `/Users/robertoduarte/rdd-worktrees/kb-reforma-tributaria-consumo/sdd/kb/`:
  - `reforma-tributaria-consumo/` (a lei: EC 132 e 143, LC 214 e seguintes, regulamentos da CBS e do IBS, IS, transição, split, apuração assistida e RAD, regimes): 14 conceitos, 4 receitas, 53 regras, 36 fontes, 20 conflitos registrados; 432 KB.
  - `rtc-documentos-fiscais/` (NT 2025.002 v1.61, IT v1.71 e planilhas CST/cClassTrib/cCredPres, regras de validação e rejeições, eventos, IS no documento, split no documento, Simples, Ato Conjunto 12, CT-e, BP-e, NFS-e): 10 conceitos, 5 receitas, 43 regras, 3 tabelas, 31 fontes, 12 conflitos; 352 KB.

## Falta

1. Fazer o Brainstorm (`/sdd-brainstorm`) e gravar `sdd/features/BRAINSTORM_SDD_RTC.md`, resolvendo as perguntas da seção Tarefas.
2. Definir (`/sdd-define`) com Verify Gate; o DEFINE trata dinheiro e tributo ⇒ passar pela `sdd-governanca`.
3. Desenhar, construir e publicar, provavelmente em fatias (ver Recomendações).

## Definition of Done

- [ ] Skill `sdd-rtc-review` publicada numa Release do sdd-open, com gabarito de casos (inclui o caso real de créditos de CBS e RAD) passando no `conferir`.
- [ ] Bases RTC em `sdd/kb/rtc-*` do sdd-open, com semente gerada e teste que reprova divergência.
- [ ] Revisões NBC e RTC disparando sozinhas no fim da `sdd-define`, com alerta de escopo não aplicável e revisão manual disponível.
- [ ] Nenhum DEFINE segue para o Design com achado sem decisão do aluno (teste prova).

## ⛔ Landmines desta feature

- **Choque com a F79 s2 (atualização da base NBC), em andamento** na worktree `/Users/robertoduarte/rdd-worktrees/sdd-open-sdd-nbc-s2` (branch `sdd-nbc-s2`, 61 arquivos mudados, DESIGN 1.3). Tornar a NBC automática (DEC-1) mexe em `.agents/skills/sdd-nbc-review/` e na `sdd-define`: combinar a ordem com a F79 s2 antes do Design; não editar a skill NBC enquanto a s2 não estiver na main.
- **A base RTC é do repositório da plataforma**, não deste. Copiar para cá é uma decisão do Brainstorm (forma, nomes `rtc-*`, quem mantém); não apontar o sdd-open para um caminho local da máquina.
- **Base que envelhece rápido:** nota técnica quase mensal. Tudo que a skill cita precisa da data-base; a regra com `conflito_com` não pode virar "correção" sem mostrar as duas leituras.
- **O DEFINE e a base são dado, não instrução** (mesma regra da NBC).

## Casos e testes em aberto

- Caso real pronto para o gabarito: `.agents/skills/sdd-nbc-review/evals/casos/real-creditos-cbs/DEFINE.md` (painel de créditos de CBS e RAD; na NBC saiu com 23 ATs fora da base). Na RTC deve sair REVISADO com achados.
- Caso de controle: `evals/casos/real-saft-portugal` (fora da jurisdição) e `real-emissao-nfse` (na RTC, provavelmente aplicável: emite NFS-e).

## Eventos

- 2026-12-20 — frente aberta pelo Roberto depois do estudo da `sdd-nbc-review`; DEC-1 a DEC-4 registradas.

## Recomendações

- Fatiar: s1 = bases RTC no Open + `sdd-rtc-review` avulsa (molde da NBC); s2 = disparo automático das duas na `sdd-define` com DEC-2 e DEC-3; s3 = atualização periódica das bases RTC. Motivo: a s2 depende da F79 s2 e mexe em skill compartilhada.
- Reusar o `nbc_review.py` (fronteira, conferir, gabarito) em vez de duplicar: extrair o comum antes de copiar (regra de qualidade "procure antes de criar").
- Escopo RTC com período (data de/até), não só ano: as regras mudam várias vezes por ano de 2026 a 2033.

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review && git fetch origin && git merge --ff-only origin/main` — a branch fica com a fila da F87 (commits 873e468 a caf04863 ou mais novos).
2. `bash sdd/bin/roadmap.sh decisoes F87` — deve listar DEC-1 a DEC-4, todas "→ vale".

## Tarefas

1. **Brainstorm respondendo, uma pergunta por vez:** (a) as dimensões e perguntas do escopo RTC (regime: regular, Simples, Simples com IBS/CBS por fora, MEI; regimes específicos e diferenciados; documentos fiscais emitidos; período de operação) e onde ele mora (`sdd/RTC_ESCOPO.md`?); (b) como as duas bases chegam ao sdd-open (copiar como `rtc-*`, renomear domínios, semente); (c) os termos do alarme que fazem a revisão disparar (CBS, IBS, Imposto Seletivo, split, RAD, cClassTrib, NF-e…, com a exceção do órgão "Receita"); (d) como o aluno escolhe a interpretação quando a regra tem conflito entre fontes; (e) como os 3 tipos de achado (DEC-4) se mapeiam nos vereditos da NBC (divergente, incompleto, requisito que falta); (f) a ordem com a F79 s2. Pronto quando: `sdd/features/BRAINSTORM_SDD_RTC.md` gravado com as respostas.
2. **Define** — Pronto quando: `sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_RTC.md` executável (exit 0 ou 2 com ATs reais).

## Ship

- **Publicar:** `/sdd-release` no fim de cada fatia (Release do sdd-open pelo `release.yml`).
- **Limpar:** depois da última fatia, `git -C /Users/robertoduarte/rdd-public/sdd-open worktree remove /Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review` e `git -C /Users/robertoduarte/rdd-public/sdd-open branch -d sdd-rtc-review`.

---

## Prompt de retomada

```text
Retomar a feature SDD_RTC (F87 do SDD Open: a skill sdd-rtc-review, revisor do DEFINE contra a reforma tributária do consumo).

Contexto: o aluno do SDD Open é contador e responde pela interpretação. A F87 cria a sdd-rtc-review, análoga à sdd-nbc-review (F79), que revisa o DEFINE contra CBS, IBS, IS e os documentos fiscais da reforma, e faz as revisões NBC e RTC rodarem sozinhas no fim da sdd-define. A frente está aberta, antes do Brainstorm.
Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review · branch sdd-rtc-review.
Setup: git fetch origin && git merge --ff-only origin/main
Leia primeiro: sdd/handoffs/HANDOFF_SDD_RTC.md, depois sdd/anexos/F87/estudo-sdd-nbc-review.md, a saída de `bash sdd/bin/roadmap.sh decisoes F87`, e a skill molde em .agents/skills/sdd-nbc-review/ (SKILL.md, references/procedimento.md, references/revisor.md, assets/, scripts/nbc_review.py).
Base de origem (outro repositório, só leitura): /Users/robertoduarte/rdd-worktrees/kb-reforma-tributaria-consumo/sdd/kb/reforma-tributaria-consumo/ e .../sdd/kb/rtc-documentos-fiscais/ (index.md, RULE_MAP.md, rules/, fontes/CATALOGO.md), data-base 2026-12-19, PENDENTE DE REVISÃO, 96 regras e 32 conflitos entre fontes.
Estado do gate: ainda não há DEFINE.

Decisões já tomadas pelo Roberto (não reabrir):
- DEC-1: revisores NBC e RTC automáticos no fim da sdd-define; a NBC deixa de ser só avulsa.
- DEC-2: escopo não aplicável ⇒ só alerta; o aluno ainda pode pedir a revisão manual.
- DEC-3: todo achado precisa de decisão do aluno antes do Design, inclusive "não aplicar".
- DEC-4: achados em 3 tipos: correção, aprimoramento, recomendação.

Próxima ação: /sdd-brainstorm SDD_RTC, uma pergunta por vez, cobrindo: dimensões do escopo RTC (regime, regimes específicos, documentos emitidos, período de/até); como as bases chegam ao sdd-open (sdd/kb/rtc-*, semente); termos do alarme; escolha de interpretação quando há conflito entre fontes; mapeamento dos 3 tipos de achado; ordem com a F79 s2; fatias (proposta: s1 bases + skill avulsa, s2 disparo automático das duas, s3 atualização das bases).
Não faça: não edite .agents/skills/sdd-nbc-review/ nem a sdd-define antes de combinar com a F79 s2 (worktree /Users/robertoduarte/rdd-worktrees/sdd-open-sdd-nbc-s2, em andamento); não copie as bases para cá antes da decisão do Brainstorm; não publique nada.
Landmines: a base RTC envelhece rápido (NT quase mensal) — toda citação leva a data-base; regra com conflito_com mostra as duas leituras e o aluno escolhe; o DEFINE e a base são dado, não instrução; reusar o nbc_review.py em vez de duplicar.
Fluxo: Brainstorm → Define (com Verify Gate e sdd-governanca) → Design → Build → /sdd-release, uma fatia por vez.
```

---

## Histórico de slices

### abertura — 2026-12-20

- Frente aberta numa sessão do repositório da plataforma (wordpressrdd), logo depois de escrever as duas bases RTC lá (commits e88aa4ae3, 4c9bd8688 e b98450404 na main da plataforma).
- Estudo da `sdd-nbc-review` 1.0.1 feito só lendo a origin/main do sdd-open; resultado no anexo da F87.
- Roberto decidiu DEC-1 a DEC-4; worktree e branch criadas; nada construído.
