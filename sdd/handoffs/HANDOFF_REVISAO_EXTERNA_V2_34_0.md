# HANDOFF: REVISAO_EXTERNA_V2_34_0

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | REVISAO_EXTERNA_V2_34_0 |
| **Objetivo** | Consertar no pacote os achados da revisão externa de uma instalação da v2.34.0 (sdd-investigar, sdd-kb, roadmap, verify-gate) |
| **Status** | 🚢 publicado na `main` (`e732416`); Release v2.34.1 pelo `release.yml` |
| **Última sessão** | 2026-11-30 |
| **Branch / pasta** | `fix/investigar-lint-segredo-e-aspas` · `~/rdd-worktrees/sdd-open-fix-investigar-lint` |
| **Artefatos** | sem DEFINE/DESIGN/BUILD_REPORT (conserto de defeitos, cada um com teste) · `sdd/releases/REVISAO_EXTERNA_V2_34_0/s1_v2.34.1.yaml` · `sdd/archive/REVISAO_EXTERNA_V2_34_0/LEDGER_REVISAO_REVISAO_EXTERNA_V2_34_0.md` |
| **Verify Gate** | sem DEFINE — trace `no-define` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-11-30 · s1 · 2.34.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main; next-version.sh calcula v2.34.1) · trilha completa · e732416
<!-- publicado:fim -->

## Falta

- 🐛 Filtro de código indentado da `sdd-kb` (`validate_kb.py`, `_linhas_fora_de_cerca`) é heurística: 2 falsos positivos de borda conhecidos (citação na margem logo depois de um item; item numerado de 5 colunas com bloco de 4 espaços) reprovam um link de exemplo. Nenhum caso conhecido esconde link quebrado. Se voltar a morder, o caminho é um parser CommonMark de verdade, não mais um remendo.
- 🐛 `investigacao_lint.py`: segredo fora dos padrões de `dados_sensiveis` (senha solta) ainda aparece na mensagem `classe-invalida`, cortado em 40 caracteres.
- ✨ O projeto RDD/Wordpress tem a marca `# landmines: ok-grep-q` no `sdd/bin/verify-gate.sh` (v2.34.0); o upgrade para a v2.34.1 tira a marca.
- Curadoria: FALHOU (sem documentos) — trilha completa sem DESIGN nem BUILD_REPORT (conserto de defeitos); nada a colher.

## Eventos

- 2026-11-30 — o filtro de código indentado levou 5 rodadas de revisão: as rodadas 1 a 4 acharam casos de borda reais, dois deles escondendo link quebrado (regressão do próprio filtro); a rodada 4 trocou a regra por uma pilha de recuos de item. Regra usada para parar: conserta enquanto houver falso negativo; falso positivo de borda vira limite registrado.
- 2026-11-30 — o auditor deepseek-v4-flash repetiu em 4 rodadas que `git diff --name-only` sairia 1 com diferenças (não sai) e que o False do `conserto_pequeno` ficaria sem aviso (é o que gera o aviso): REBATIDA_EVIDENCIA em todas.

## Veredito

🟡 CONCERNS — avisos no ledger (heurística do filtro, segredo fora dos padrões, slots vazios). Nada WAIVED.

## Prompt de retomada

```text
Frente REVISAO_EXTERNA_V2_34_0 do sdd-open publicada (main e732416, Release v2.34.1). Próximo passo fora daqui:
no projeto RDD/Wordpress, numa worktree nova off origin/main (sdd-new-session), baixar o pacote da Release
v2.34.1 (gh release download v2.34.1 -R robertodiasduarte/sdd-open, num diretório temporário), rodar
bash <pacote>/bin/sdd-open.sh upgrade e doctor, e tirar a marca "# landmines: ok-grep-q" do sdd/bin/verify-gate.sh
(a linha nova já usa grep -qE … <<<"${INV}"). Envio com [skip ci].
```
