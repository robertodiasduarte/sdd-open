# Regras e interpretações próprias — RTC

> **Revisado por:** {quem}
> **Criada em:** {quando} pela `sdd-rtc-review`, na 1ª leitura escolhida num conflito entre fontes.

Esta base é sua. Ela guarda duas coisas:

- **`interpretacoes.md`** — a leitura que você adotou quando duas fontes da reforma divergem. Uma linha por
  escolha, gravada pelo `rtc_review.py registrar`, com quem escolheu, quando, o motivo e o relatório. A leitura vale
  enquanto a regra não mudar (a versão é o sha256 do arquivo da regra); se a regra mudar, ela vence e o conflito
  volta a ser perguntado. Não apague linhas: trocar de leitura grava a nova e marca a anterior como substituída.
- **`rules/`** — regras que você acrescenta, no formato das bases RTC (cabeçalho com `regra`, `titulo`, `vigencia`,
  `fonte`, `status` e, se divergir de uma regra da base, `conflito_com: [<id>]`). Toda regra sua cuja vigência cruza
  o período do escopo entra no funil, marcada "regra sua".

A skill recomenda; o contador decide e responde.
