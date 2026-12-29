# IRPF_SEMENTE — as suas decisões sobre as novidades da semente do imposto de renda

> Este arquivo é a trilha das suas decisões sobre o que uma versão nova da `sdd-irpf-review` traz para a base do
> imposto de renda do projeto (`sdd/kb/irpf-legislacao`): regras, famílias do `alcance.json`,
> tabelas e fichas de ato. Quem grava é o programa de conferência da skill (`irpf_review.py decidir`), na hora de cada decisão: uma
> linha por item decidido, inclusive quando você traz. Não apague nem edite linhas: é por elas que a skill sabe o que
> você já trouxe, recusou ou adiou.
>
> A sua base própria (`sdd/kb/irpf-proprio`) nunca é gravada por aqui. A sua interpretação fica nela, e não na regra
> padrão: assim a atualização não pisa no que você fez.
>
> A skill recomenda; o contador decide e responde.

Como ler a tabela:

- **Quando (UTC)** — a data e a hora da decisão, em UTC (`AAAA-MM-DDTHH:MMZ`).
- **Item** e **Base** — o código da regra, a família (`<base>/alcance.json:<prefixo>`), a tabela
  (`<base>/tabelas/<data>/<arquivo>`) ou a ficha do ato (`<base>/fontes/fichas/<código>.md`), e a base onde o item fica.
  No ato, a impressão digital é uma só para a ficha e a linha dele no catálogo; a de cada um está no `log.md`.
- **Decisão** — `trazer` (o item da skill entrou na sua base), `recusar` (não entrou e não volta enquanto a skill
  trouxer a mesma versão) ou `adiar` (não entrou e volta na próxima revisão).
- **Quem** — quem decidiu.
- **Semente**, **Antes** e **Depois** — a impressão digital (SHA-256) do item: o da versão da skill, o da sua base
  antes da decisão e o dela depois. Na recusa e no adiamento, a base não muda, e Antes e Depois são iguais; `—`
  quando o item não existe na sua base.
- **Motivo** — obrigatório na recusa. Quando trazer uma regra vence uma interpretação que você adotou na
  `irpf-proprio`, o motivo diz isso ("vence a interpretação adotada B"). Nas outras decisões, `—`.

## Decisões

| Quando (UTC) | Item | Base | Decisão | Quem | Semente | Antes | Depois | Motivo |
|---|---|---|---|---|---|---|---|---|

## Texto que saiu

Quando trazer troca um item que você tinha mudado na sua base, o seu texto fica guardado aqui, inteiro, num bloco com
o código do item e a data e a hora da troca.
