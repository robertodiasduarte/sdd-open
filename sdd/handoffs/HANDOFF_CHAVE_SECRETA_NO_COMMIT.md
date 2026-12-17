# HANDOFF: CHAVE_SECRETA_NO_COMMIT

> Ficha da feature, 1 arquivo por feature. Frente F60 da fila (chave secreta barrada no commit e antes de publicar).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SECRETA_NO_COMMIT |
| **Objetivo** | Todo commit nos projetos com os hooks do SDD Open, e toda publicação, recusam chave secreta sem mostrar o valor; a chave pública do Supabase passa, e um roteiro ensina a trocar a chave que vazou. |
| **Status** | ✅ publicada em `v2.60.0` (SHA `aaec5c60`); Release no ar em 2026-12-17 pelo run 50028603133, com os testes verdes em Linux, Mac e Windows. |
| **Última sessão** | 2026-12-17 |
| **Branch / pasta** | `f60-chave-secreta-barrada` · `~/rdd-worktrees/sdd-open-f60-chave-secreta-barrada` |
| **Artefatos** | `sdd/archive/CHAVE_SECRETA_NO_COMMIT/` · `sdd/reports/evidence/CHAVE_SECRETA_NO_COMMIT/` · `sdd/releases/CHAVE_SECRETA_NO_COMMIT/s1_v2.60.0.yaml` |
| **Verify Gate** | 🟢 0 no terminal do Roberto, sobre `5a19b21e`, antes da junção com a v2.59.0 — `sdd/reports/evidence/CHAVE_SECRETA_NO_COMMIT/GATE.log` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-17 · s1 · 2.60.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.60.0 no mesmo commit) · trilha completa · a19112e3
<!-- publicado:fim -->

## Feito

- O alarme de commit (`sdd-higiene-dado` 1.3.0) e a varredura da publicação (`sdd-release` 2.33.0) recusam chave secreta do Supabase, OpenAI e parecidas, Stripe, GitHub, AWS e chave privada. A ficha S11 do catálogo é a fonte da expressão; um teste confere as cópias.
- Chave falsa passa com dispensa e motivo na própria linha.
- Roteiro de troca de chave em `sdd-seguranca` 1.9.0 (`TROCA_DE_CHAVE.md`), geral, com o Supabase detalhado.
- O teto do job do Linux em `release.yml` subiu de 45 para 90 minutos.

## Falta

1. 🐛 **A F75 já cobre os dois defeitos que atrapalharam a publicação:** a chave do OpenRouter que pode aparecer na tela (derrubou o Mac no run da tag, 50028599786) e os 12 testes que reprovam na meia-noite UTC. São anteriores à F60.
2. 🐛 Dentro do Claude Code com a proteção local do `rm`, `test_python_resolver.Limpeza` estoura o tempo; num terminal comum, passa.
3. ✨ **F57 (trava de segredo nos logs de evidência):** ver se a F60 já a cobre; decisão do Roberto.
4. ✨ Gravar na lista oficial a decisão de que a busca por chave vale em todo projeto com os hooks, quando o Roberto der o OK.
5. Revisão externa da versão final dispensada pelo Roberto, com o motivo no ledger.
6. Lint, landmines, drift, testes do diff e os 3 smokes pulados: o repositório do pacote não tem `sdd/config.yaml`.
7. **Curadoria: na fila** (`sdd/curadoria/fila/CHAVE_SECRETA_NO_COMMIT/20261217T122745Z`): 10 deltas, 3 candidatos, 2 promoções; o lote da `sdd-playbook` julga.

Veredito 0d: 🟡 CONCERNS; nada WAIVED.

## ⛔ Landmines desta feature

- Nenhum teste grava chave com forma real por extenso, nem falsa: ela é montada em execução (LM-020).
- A expressão vive na ficha S11; quem a muda atualiza `segredos.py` e a tradução em `pre-commit.sh`, ou o teste reprova.

## Prompt de retomada

```text
A F60 está publicada (v2.60.0). Leia sdd/handoffs/HANDOFF_CHAVE_SECRETA_NO_COMMIT.md. Nada dela está pela metade: os defeitos
achados na publicação estão na F75, e falta decidir se a F57 ainda é necessária.
```

## Eventos

- 2026-12-16 — revisão externa, rodada 4: dois revisores aprovaram e o auditor passou do teto de tempo; nova rodada dispensada pelo Roberto.
- 2026-12-17 — com a v2.59.0 cortada nos 45 min, o Roberto autorizou subir o teto para 90 e enviar a v2.60.0.
- 2026-12-17 — run da tag vermelho por 1 teste no Mac (item 1); o run da `main`, do mesmo commit, passou e publicou.
