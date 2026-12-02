# HANDOFF: F36S4 Auditor de skills de terceiros

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S4_AUDITAR_SKILLS |
| **Objetivo** | Dar ao aluno, antes de instalar uma skill de terceiro, um auditor por regras fixas (o agente nunca julga) para 4 riscos: ler segredo, mandar dados para fora, comando perigoso e ordem escondida ao agente; mais um aviso leve na `sdd-checar-ambiente` |
| **Status** | ✅ DoD fechado — `v2.37.2` publicada (ledger `s4_v2.37.2.yaml`, veredito 🟡 CONCERNS); as tags `v2.37.0` e `v2.37.1` ficaram sem Release (o CI segurou) |
| **Última sessão** | 2026-12-02 |
| **Branch / pasta** | `f36s4-auditar-skills` · `~/rdd-worktrees/sdd-open-f36s4-auditar-skills` (aterrissada sobre a `v2.36.2`) |
| **Artefatos** | `sdd/archive/F36S4_AUDITAR_SKILLS/` (BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, governança, ledger da revisão) · ledger `sdd/releases/F36S4_AUDITAR_SKILLS/s4_v2.37.0.yaml` · evidência `sdd/reports/evidence/F36S4_AUDITAR_SKILLS/` |
| **Verify Gate** | 🟢 0 em `8043150` (sobre a `v2.36.2`): 44 testes da feature e 3.389 no todo (`evidence/F36S4_AUDITAR_SKILLS/GATE-rebase.log`); `68560ab` (v2.37.2): 45 da feature, suíte inteira verde no piso local (3.390) e o CI completo verde (Linux, piso do macOS e as 16 fatias do Windows) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-02 · s4 · 2.37.2 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.37.2 no commit) · trilha completa · a9b58f8
- 2026-12-01 · s4 · 2.37.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.37.0 no commit) · trilha completa · 8043150
<!-- publicado:fim -->

## Feito

- `sdd/bin/seguranca-skill.py` (Python stdlib, só lê): 4 famílias de regras (K1 a K4) e K0 para o que não foi lido;
  vereditos 0 pode instalar · 1 olhe antes · 2 não instale · 64 erro de uso; nunca executa nada da skill nem acessa a
  rede; texto da skill sai mascarado e entre aspas angulares; registro em `~/.sdd/skills-conferidas.tsv` por impressão digital.
- `sdd-seguranca` 1.3.0: modo **skill de terceiros** e `references/SKILLS_TERCEIROS.md`; `sdd-checar-ambiente` com o
  aviso de skill de terceiro sem conferência (`--pendentes`); docs EN e PT, `cli-conventions`, trocas do starter.
- 44 testes (10 ATs mais os das rodadas), cada AT vermelho no código anterior; 6 sabotagens pegas na árvore final.
  Segredo de teste montado em tempo de execução, nunca literal nem impresso.
- `v2.37.2`: a pasta pessoal vem do `HOME` primeiro (`bd0b303`; no Windows o Python usava o `USERPROFILE` e o
  `--pendentes` olhava outra pasta) e o item 9 do `checar` roda o Python com `-B` (`68560ab`, `sdd-checar-ambiente`
  1.10.1; o Python 3.9 da Apple gravava cache na pasta pessoal). Cada um com teste vermelho no código anterior.
- Revisão externa: DESIGN (D1), 3 rodadas do código e uma curta na release; 26 linhas no ledger, 22 aplicadas e 7
  rebatidas com evidência (algumas linhas valem para mais de um revisor).

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **Consertos da v2.37.2 sem revisão externa própria:** pequenos, com teste que falha antes (dispensa no ledger).
- **Windows e piso só no CI:** o Verify Gate local roda com o Python do Homebrew; as diferenças de `HOME` (Windows) e
  do cache do Python da Apple (piso) só apareceram no CI. Script Python que acha a pasta pessoal usa `HOME` antes do
  `expanduser`; Python chamado por algo que promete não gravar nada roda com `-B`. Antes da release, vale rodar a
  suíte no piso local (`/usr/bin/python3`).
- **Limites declarados do auditor:** "pode instalar" não é garantia (regra fixa só acha o que conhece); arquivo acima de
  1 MiB, ou além do 2.000º, entra na impressão só por caminho e tamanho, então uma troca do mesmo tamanho não aparece
  como "alterada" (esse arquivo já dá "olhe antes").
- **Fora desta versão (YAGNI):** riscos 5 e 6 — permissão demais ou mudança na configuração do agente, e skill que
  muda sozinha depois de instalada.
- **Codex rápido demais:** em 3 revisões o codex terminou em menos de 30 s sem achados; elas valeram pelo 2º revisor e
  pelo auditor.
- **Revisão da release:** cobre só o trecho desde `cf0e69a`; o resto foi revisado nas rodadas 1 a 3.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes
  pulados.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
- Curadoria: na fila (`sdd/curadoria/fila/F36S4_AUDITAR_SKILLS/20261202T083603Z`, 11 deltas, 1 candidato, LM-020
  mordeu: invariante pendente de julgamento no lote).

## Veredito

- 🟡 CONCERNS: codex sem achados em 3 revisões; revisão da release só sobre o delta; slots vazios; limites declarados.
  Nenhum WAIVED.

## Histórico de slices

### Release s4 (`v2.37.2`) — 2026-12-02

- A `v2.37.0` foi enviada, mas 5 testes da feature falharam no Windows e 1 no piso do macOS; o job `release`, que
  espera esses testes, não publicou. A `v2.37.1` consertou o Windows e o piso segurou de novo; a `v2.37.2` consertou o
  piso e saiu. Uma outra sessão pôs um commit de custo na `main` no meio do envio: entrou por merge (sem `--force`) e o
  run da `main`, que publicaria uma `v2.37.3` igual, foi cancelado por decisão do Roberto. Lição: a trava "deploy espera
  os testes" segurou 2 defeitos que o gate local não via.

- A `main` andou durante o OK (a S3 publicou a `v2.36.2`): o commit foi reaplicado sobre ela; conflitos só de versão
  (`sdd-seguranca` ficou 1.3.0; `sdd-define` 2.11.1 e `sdd-release` 2.24.1 da `main`) e da lista do `MANIFEST.txt`;
  Verify Gate verde de novo antes do envio. Lição: um conserto da rodada 1 (impressão sobre o conteúdo inteiro)
  contrariou o teto de leitura do AT-006 que a rodada 2 defendeu; a regra escrita venceu e o limite foi declarado.
