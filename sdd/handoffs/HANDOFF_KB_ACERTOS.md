# HANDOFF: Acertos das bases NBC, da sdd-kb e do Starter (F107)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS |
| **Código** | F107 |
| **Objetivo** | os acertos pequenos que sobraram da F93 chegarem ao aluno: bases NBC mais exatas para 2027, a skill `sdd-kb` sem os pontos que confundem e o Starter com as versões novas |
| **Status** | 🚢 s1 (as bases NBC) publicada na v2.77.1 em 2026-12-30. Faltam a s2, os acertos da `sdd-kb`, e a s3, o Starter e a tabela de preços |
| **Última sessão** | 2026-12-30 |
| **Branch / pasta** | `kb-acertos` · worktree `sdd-open-f107-kb-acertos` |
| **Artefatos** | `sdd/features/DEFINE_KB_ACERTOS_s1.md` · `sdd/features/DESIGN_KB_ACERTOS_s1.md` · `sdd/reports/BUILD_REPORT_KB_ACERTOS_s1.md` · `sdd/anexos/F107/s1-prototipo.patch` · `tests/test_f107_bases_s1.py` · `sdd/reports/evidence/KB_ACERTOS_s1/` · `sdd/reports/CUSTO_KB_ACERTOS_s1.md` |
| **Verify Gate** | s1 verde em 2026-12-30 (`sdd/reports/evidence/KB_ACERTOS_s1/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-30 · s1 · 2.77.1 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.77.1 no mesmo commit) · trilha completa · 728e26ba
<!-- publicado:fim -->

## Feito

- **Define e Design da s1 (2026-12-29):** 20 itens levados ao Roberto; 18 aceitos, 12 e 17 recusados. O texto inteiro foi ensaiado num anexo.
- **Build da s1 (2026-12-30):** 13 regras alteradas e 1 nova (383 no total), a Revisão NBC 31 pela fonte do CFC em 6 bases e a `sdd-nbc-review` 1.4.2. A conferência no texto oficial achou 3 divergências, corrigidas por decisão do Roberto; na releitura, 14 de 14 conferem. 11 defeitos plantados, todos acusados.

## Falta

1. ✨ **s2: acertos da `sdd-kb`.** Começa pelo Define. Conferir: `bash sdd/bin/roadmap.sh fatias F107`.
2. ✨ **s3: Starter e tabela de preços.** Os modelos claude-opus-5-6 e claude-sonnet-5-6 seguem sem preço; o custo sai `n/d`.
3. 🐛 `sdd/kb/nbc-receitas-e-passivos/patterns/encerrar-provisoes.md`, passo 3: ainda diz "desconte o longo prazo se for material"; a `TG25-45-VALOR-PRESENTE` já não limita ao longo prazo.
4. ✨ Ressalvas menores de redação em regras NBC, sem efeito na conclusão: seção própria do BUILD_REPORT da s1 e campo `nota` de `conferencia-14-regras.json`.
5. ✨ Outras Revisões NBC (12, 13, 19, 22 e 33) seguem no LegisWeb: o endereço equivalente no CFC não abriu em 2026-12-29.
6. 🐛 Aviso de CPF da `sdd-kb` (`.agents/skills/sdd-kb/scripts/validate_kb.py`, `ENDERECO`): endereço escrito sem `https:` (`//tribunal…`) com 11 dígitos de verificador válido gera um aviso a mais, que nunca reprova. Achado R1 da rodada 4 da revisão da s2.
7. ✨ Título da regra `UB12-10-EXC1` do exemplo: "não exige o grupo IBSCBS" pode ser lido como dispensa de preencher; o texto fala só da rejeição 1115. Esta e as outras notas de quem leu as 24 execuções: `sdd/reports/evidence/KB_ACERTOS_s2/casos/notas-do-avaliador.md`. Mudar texto da skill pede refazer as execuções.

Curadoria: na fila (`sdd/curadoria/fila/KB_ACERTOS_s1/`).

## Definition of Done

- [x] s1: bases NBC, com as 14 regras conferidas no texto oficial
- [ ] s2: acertos da `sdd-kb`
- [ ] s3: Starter e tabela de preços

## ⛔ Landmines desta feature

- Mudou base `nbc-*`: `log.md` com motivo, semente gerada de novo e versão da `sdd-nbc-review` maior. Antes de gerar a semente outra vez, volte o arquivo dela ao da main: o histórico guarda cada versão, inclusive a que não saiu.
- Uma regra não leva link para outra: o aluno decide item por item, e o link quebra a base de quem trouxe só uma. Cite pelo código.
- O `sabotagem.sh` não alcança `sdd/kb/`, que fica fora do pacote: sabote num clone.
- Mudar o texto de uma das 14 regras sem entrada nova no `log.md` reprova `tests/test_f107_bases_s1.py` até ela ser relida contra a norma.
- O Roberto é o curador, não o contador: as bases ficam `PENDENTE DE REVISÃO` de propósito.

## Casos e testes em aberto

- `test_python_resolver` (Limpeza) reprova só na sessão do agente, pela proteção contra apagar arquivos.
- Quem já instalou as bases não recebe por item a fonte nova da Revisão NBC 31, as retificações lidas e as datas do índice.

## Eventos

- 2026-12-29 — Construir só depois da s2 da F103 (decisão do Roberto); ela saiu na v2.77.0 em 2026-12-30.
- 2026-12-29 — Revisões NBC e RTC do Define dispensadas pelo Roberto.
- 2026-12-30 — Três regras corrigidas depois da conferência; revisão externa dispensada e v2.77.1 autorizada (decisões do Roberto).
- 2026-12-30 — Release v2.77.1 no ar às 17h26; o teste do Mac foi o último a terminar (medições na F56 e na F105).

## Prompt de retomada

```text
Frente F107 do SDD Open: acertos das bases NBC, da sdd-kb e do Starter. Responda em português, em linguagem simples.
A s1 (bases NBC) saiu na v2.77.1. Conduza a s2, os acertos da sdd-kb, até o Define pronto; não construa nem publique sem o OK do Roberto.
Leia antes: bash sdd/bin/roadmap.sh ficha F107, bash sdd/bin/roadmap.sh fatias F107 e sdd/handoffs/HANDOFF_KB_ACERTOS.md (Falta e Landmines).
Cuidado: mudar texto da sdd-kb pede refazer as execuções de sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/.
```
