# HANDOFF: compartilhar na biblioteca do grupo (F80, a skill sdd-compartilhar)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_COMPARTILHAR |
| **Código** | F80 |
| **Objetivo** | o aluno publicar, de dentro do agente, a base de conhecimento, a engenharia reversa ou a especificação que produziu, com uma confirmação e sem expor dado privado |
| **Status** | 🛑 construída, não publicada: espera decisões do Roberto |
| **Última sessão** | 2026-12-22 |
| **Branch / pasta** | `f80-sdd-compartilhar` · `~/rdd-worktrees/sdd-open-f80-sdd-compartilhar` (sem push) |
| **Artefatos** | BRAINSTORM, DEFINE e DESIGN em `sdd/features/`; `sdd/reports/BUILD_REPORT_SDD_COMPARTILHAR.md`; em `sdd/reviews/`: LEDGER_REVISAO, GOVERNANCA_REVIEW, UX_REVIEW e as 7 AVALIACAO |
| **Verify Gate** | `bash sdd/bin/sdd-drive.sh verificar sdd/features/DEFINE_SDD_COMPARTILHAR.md`; ainda sem exit 0 |

## Feito

- A skill 1.0.0: `preparar` (cópia limpa), `cortes`, `autorizar`, `enviar` e `descartar`, contra o contrato v1.
- 86 testes contra um servidor falso; 5 de 5 sabotagens pegas; `publish-gate` verde.
- 5 rodadas da revisão externa e a D4 do DESIGN (PRONTO); 7 ciclos do avaliador, todos com NEEDS_WORK (do 3º ao 7º, só no AT-003; no 7º, sem achado grave). Todos os achados consertados ou rebatidos por escrito.

## Falta

1. Nada a decidir na limpeza: o Roberto fixou em 2026-12-22 que só achado grave barra, e o ciclo 7 não teve nenhum.
2. `/sdd-release` (o Verify Gate saiu 0 em cb461ab0).
3. Fatia futura: atualizar item já publicado.

## O que a plataforma precisa fazer

1. A revisão externa completa da fatia 2c (a publicação pelo terminal).
2. Avaliar os 3 ajustes da seção "Ajustes no servidor" do BUILD_REPORT; nenhum impede a skill.
3. Só depois disso, e com o OK do Roberto, ligar a abertura da biblioteca.

## Prompt de retomada

```text
Retomar a feature SDD_COMPARTILHAR (F80 do SDD Open: a skill sdd-compartilhar), construída e ainda não publicada.

Pasta: ~/rdd-worktrees/sdd-open-f80-sdd-compartilhar · branch f80-sdd-compartilhar.
Setup: GIT_TERMINAL_PROMPT=0 git fetch origin && git merge origin/main (a branch tem commits próprios).
Leia primeiro: sdd/handoffs/HANDOFF_SDD_COMPARTILHAR.md, sdd/reports/BUILD_REPORT_SDD_COMPARTILHAR.md e sdd/frentes/F80.md (Decisões: não reabrir).
Próxima ação: o Verify Gate e a /sdd-release (a última versão publicada é a v2.68.0).
Não faça: não chame servidor de verdade, não use permissão real, não mude o servidor da plataforma, não peça para ligar a abertura da biblioteca, não publique sem tudo verde.
Landmines: o repositório é público (sem nome de plataforma, domínio, e-mail ou caminho da máquina no pacote, nos testes e nos logs); regra nova de limpeza sempre com o par "o dado sai, o texto vizinho fica"; todo teste de conserto tem de falhar no commit anterior; edite só .agents/skills/ e rode o sync.
```

## Histórico de slices

- 2026-12-22 · s1 · construída, aguardando decisões.
