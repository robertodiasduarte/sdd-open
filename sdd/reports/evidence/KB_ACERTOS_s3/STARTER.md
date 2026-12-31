# Geração do sdd-starter a partir da v2.79.0 (F107 s3)

O pacote inicial foi gerado com a `sdd-kb` 2.6.0 e está num commit local. **Ainda não foi enviado nem publicado.**

| Item | Valor |
|---|---|
| Data | 2026-12-31 |
| Tag de origem | `sdd-open` v2.79.0, commit `4bcb099e`, a versão mais recente publicada na hora da geração |
| Ponto de partida | `sdd-starter` v1.6.2, commit `410a690`, igual à main dele |
| Onde está | clone em `$HOME/rdd-worktrees/sdd-starter-f107`, branch `f107-s3` |
| Commit local | `7ab714b` (25ª geração), sem edição à mão; o conteúdo é o do `972cab5`, refeito só para trocar o e-mail do autor pelo noreply do GitHub |
| Comando | `python3 scripts/gerar-starter.py --tag v2.79.0 <clone>` → `RESULTADO: GERADO`, 23 skills |

## O que mudou contra a v1.6.2

19 arquivos, 223 linhas a mais e 70 a menos:

- 17 em `skills/sdd-kb/` (2.5.0 → 2.6.0)
- `tests/test_sdd_kb_normativo.py`, o teste dela
- `GERADO.txt`, a lista de somas do pacote

As outras 22 skills estão iguais byte a byte.

## Conferências

`python3 -B sdd/reports/evidence/KB_ACERTOS_s3/conferir.py AT006 AT007 AT008` → exit 0

| Critério | Resultado | O que foi conferido |
|---|---|---|
| AT-006 | PASS 1, FAIL 0 | igual a uma segunda geração num clone limpo; só a `sdd-kb` mudou |
| AT-007 | PASS 1, FAIL 0 | os comandos da CI do Starter saíram 0 e montaram 23 zips |
| AT-008 | PASS 2, FAIL 0 | arquivo editado à mão e geração de outra tag são recusados |

## O que falta

Enviar o commit à main do `sdd-starter`, depois do teste final e da revisão. O envio é a publicação: o workflow dele cria a
v1.6.3 sozinho. Se sair outra versão do SDD Open antes disso, parar e perguntar de qual tag gerar.
