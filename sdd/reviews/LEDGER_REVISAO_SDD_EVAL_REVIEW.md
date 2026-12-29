# Ledger da revisão — SDD_EVAL_REVIEW

Revisão do DESIGN (F106 s1): revisor openrouter:openai/gpt-6.1-sol (a conta do codex está sem crédito), auditor
openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre o DEFINE e o DESIGN. O auditor concordou com os 3 achados e trouxe 3.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN Decisions 4 e 5 e Recuperação: o livro grava o início e o custo máximo antes do envio; a chamada sem fim conta pelo máximo | sim | EXTERNAL_REVIEW_20261229-164149 | sem-recuperacao |
| R2 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 4 e Configuration: `--chamadas` (120) por modelo e medida, contado pelo livro, com tentativas e retomada | sim | EXTERNAL_REVIEW_20261229-164149 | at-sem-cobertura |
| R3 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 6: 5 e 5, e um lado completa o outro até 10 | nao | EXTERNAL_REVIEW_20261229-164149 | contradiz-contexto |
| N1 | HIGH | REBATIDA_ESCOPO | rodada=D1 | `sdd/features/DEFINE_SDD_EVAL_REVIEW.md:31`: o único usuário é o mantenedor, dono dos dois arquivos, no próprio computador; adulteração por ele não é risco desta ferramenta. O descasamento por engano é recusado: a folha tem de ter os mesmos itens da chave (Decision 6) | nao | EXTERNAL_REVIEW_20261229-164149 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=D1 | `sdd/features/DESIGN_SDD_EVAL_REVIEW.md:142`: o pior caso é de propósito, para o teto valer sempre; num pedido de 100 KB para o gpt-6.1-sol, a entrada pelo máximo é US$ 0,20 de uma reserva de US$ 1,48, e a sobra volta quando a chamada termina | nao | EXTERNAL_REVIEW_20261229-164149 | — |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=D1 | `sdd/bin/adversarial-review.sh:132`: 64 é o código de uso em todos os scripts do pacote, e o motivo vem escrito na saída; ninguém automatiza esta ferramenta | nao | EXTERNAL_REVIEW_20261229-164149 | — |
revisor2: dispensado rodada=D1 — sem superfície de risco
