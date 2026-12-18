# HANDOFF: CHAVE_SEM_ECO_E_TESTES_DE_DATA

> Ficha da feature, 1 arquivo por feature. Frente F75 da fila (chave fora da tela e testes que não quebram na virada do dia), com a F48 (teste do token do quadro sem corrida) incluída.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SEM_ECO_E_TESTES_DE_DATA |
| **Objetivo** | A chave do OpenRouter e o token do quadro não aparecem na tela quando a pessoa os cola, e os testes da F62 passam mesmo se a suíte atravessar a meia-noite. |
| **Status** | ✅ publicada em `v2.60.1` (SHA `ca8c7007`); Release no ar em 2026-12-17 pelo run 50086814512, com os testes verdes em Linux, Mac e Windows. |
| **Última sessão** | 2026-12-17 |
| **Branch / pasta** | `sdd-open-f75-chave-sem-eco-e-testes-de-data` · `~/rdd-worktrees/sdd-open-f75-chave-sem-eco-e-testes-de-data` |
| **Artefatos** | `sdd/archive/CHAVE_SEM_ECO_E_TESTES_DE_DATA/` · `sdd/reports/evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/` · `sdd/releases/CHAVE_SEM_ECO_E_TESTES_DE_DATA/s1_v2.60.1.yaml` |
| **Verify Gate** | 🟢 0 em 2026-12-17, depois da junção com a v2.60.0 — `sdd/reports/evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/GATE-release.log` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-17 · s1 · 2.60.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main; a tag v2.60.1 nasce no job release) · trilha completa · ca8c7007
<!-- publicado:fim -->

## Feito

- `guardar-chave.sh` (`sdd-configurar-revisores` 1.0.4) e `quadro-token.sh` desligam a exibição do terminal antes da frase, devolvem-na depois e não pedem o segredo quando não conseguem desligá-la.
- Os testes que digitam um segredo esperam a exibição desligar (`apoio.roda_pty`); nenhum `assertNotIn` foi afrouxado.
- Os testes da F62 usam relógio fixo (`apoio.relogio_fixo`); um teste confere que nenhum módulo lê a data ao ser carregado. Cai a restrição de não enviar tag entre 19h e 21h de Brasília.

## Falta

1. 🐛 Ctrl-\ (SIGQUIT) no pedido do segredo ainda deixa a exibição desligada, como antes; `stty sane` recupera. O comentário dos dois scripts diz "em qualquer saída" e não vale para esse sinal.
2. 🐛 Um Ctrl-C nos primeiros milissegundos pode ser ignorado (3 em 920 tentativas; 0 em 600 na versão antiga). Nada vaza nem é gravado.
3. ✨ `PASSO_A_PASSO.md` da `sdd-configurar-revisores` e `docs/cli-conventions.md` não citam o motivo novo do exit 1 (terminal que não esconde o que se digita).
4. 🐛 `test_desempenho_diagnostico.py` calcula a data segundos antes de usá-la, e a varredura de data não vê `from time import strftime`.
5. 🐛 `test_f51_assinatura` (zip do README, sem login) falhou 1 vez no Mac do publish-gate em 2026-12-17 (run 50052966681) e passou nos envios seguintes; causa não investigada.
6. 🐛 Dentro do Claude Code com a proteção local do `rm`, `test_python_resolver.Limpeza` estoura o tempo; num terminal comum, passa.
7. Lint, landmines, drift, testes do diff e os 3 smokes pulados: o repositório do pacote não tem `sdd/config.yaml`.
8. ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
9. **Curadoria: na fila** (`sdd/curadoria/fila/CHAVE_SEM_ECO_E_TESTES_DE_DATA/20261217T165559Z`): 6 deltas, 2 candidatos, 2 promoções; o lote da `sdd-playbook` julga.

Veredito 0d: 🟡 CONCERNS; nada WAIVED.

## ⛔ Landmines desta feature

- O `read -rs` só desliga a exibição quando começa: quem pede um segredo desliga antes da frase, e o teste só digita depois de conferir o estado do terminal.
- Nenhum teste grava chave com forma real por extenso, nem falsa: ela é montada em execução.

## Prompt de retomada

```text
A F75 está publicada (v2.60.1), com a F48 incluída. Leia sdd/handoffs/HANDOFF_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md. Nada dela
está pela metade: o que sobrou são os itens de "Falta", todos de gravidade baixa.
```

## Eventos

- 2026-12-17 — o Roberto decidiu incluir a F48 nesta frente.
- 2026-12-17 — o Roberto autorizou a publicação da v2.60.1 e a papelada.
