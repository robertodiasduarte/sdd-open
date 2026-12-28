# NBC_SEMENTE — as suas decisões sobre as regras novas da skill

> Este arquivo é a trilha das suas decisões sobre as regras novas ou mudadas que uma versão nova da
> `sdd-nbc-review` traz para as bases NBC do projeto (`sdd/kb/nbc-*`). Quem grava é o programa de conferência da
> skill (`nbc_review.py decidir`), na hora de cada decisão: uma linha por arquivo de regra decidido. Não apague nem
> edite linhas: é por elas que a skill sabe o que você já trouxe, recusou ou adiou.
>
> A skill recomenda; o contador decide e responde.

Como ler a tabela:

- **Quando (UTC)** — a data e a hora da decisão, em UTC (`AAAA-MM-DDTHH:MMZ`).
- **Regra** e **Base** — o código da regra, ou o caminho da ficha do ato (`<base>/fontes/fichas/<código>.md`), e a base
  onde fica. No ato, a impressão digital é uma só para a ficha e a linha dele no catálogo; a de cada um está no `log.md`.
- **Decisão** — `trazer` (a regra da skill entrou na sua base), `recusar` (não entrou e não volta enquanto o texto
  da skill for o mesmo) ou `adiar` (não entrou e volta na próxima revisão).
- **Quem** — quem decidiu.
- **Semente**, **Antes** e **Depois** — a impressão digital (SHA-256) do texto da regra: o da versão da skill, o da
  sua base antes da decisão e o dela depois; `—` quando a regra não existia na sua base ou a decisão não a gravou.
- **Motivo** — obrigatório na recusa; nas outras decisões, `—`.

## Decisões

| Quando (UTC) | Regra | Base | Decisão | Quem | Semente | Antes | Depois | Motivo |
|---|---|---|---|---|---|---|---|---|

## Texto que saiu

Quando trazer troca uma regra, a ficha de um ato ou a linha dele no catálogo que você tinha mudado na sua base, o seu texto fica guardado aqui, inteiro, num bloco
com o código da regra e a data e a hora da troca.
