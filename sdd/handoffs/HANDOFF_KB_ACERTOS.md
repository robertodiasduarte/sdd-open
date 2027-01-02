# HANDOFF: Acertos das bases NBC, da sdd-kb e do Starter (F107)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS |
| **Código** | F107 |
| **Objetivo** | os acertos pequenos que sobraram da F93 chegarem ao aluno: bases NBC mais exatas para 2027, a skill `sdd-kb` sem os pontos que confundem e o Starter com as versões novas |
| **Status** | 🚢 s1 (as bases NBC) publicada na v2.77.1 em 2026-12-30 e s2 (os acertos da `sdd-kb`) publicada na v2.79.0 em 2026-12-31. s3 (preços e Starter v1.6.3) publicada em 2026-12-31, sem versão nova do SDD Open. Frente encerrada em 2027-01-01 por decisão do Roberto; as oito sobras da seção Falta ficam anotadas, sem fatia |
| **Última sessão** | 2027-01-02 |
| **Branch / pasta** | nenhuma: a branch `kb-acertos` e a worktree `sdd-open-f107-kb-acertos` foram apagadas em 2027-01-01, com tudo na main |
| **Artefatos** | por fatia: `sdd/features/DEFINE_KB_ACERTOS_s<n>.md` · `sdd/features/DESIGN_KB_ACERTOS_s<n>.md` · `sdd/reports/BUILD_REPORT_KB_ACERTOS_s<n>.md` · `sdd/reports/evidence/KB_ACERTOS_s<n>/` · `sdd/reports/CUSTO_KB_ACERTOS_s<n>.md`. Da s1: `sdd/anexos/F107/s1-prototipo.patch` · `tests/test_f107_bases_s1.py`. Da s2: `tests/test_f107_kb_s2.py` · `sdd/reports/DRIVE_REPORT_KB_ACERTOS_s2.md` · `sdd/reviews/LEDGER_REVISAO_KB_ACERTOS_s2.md`. Da s3: `sdd/reports/evidence/KB_ACERTOS_s3/STARTER.md` · `sdd/reviews/LEDGER_REVISAO_KB_ACERTOS_s3.md` |
| **Verify Gate** | s1 verde em 2026-12-30 (`sdd/reports/evidence/KB_ACERTOS_s1/GATE.log`); s2 verde em 2026-12-31, avaliador aprovado no 4º ciclo (`sdd/reviews/AVALIACAO_KB_ACERTOS_s2_20261231-1006.md`); s3 verde em 2026-12-31, avaliador aprovado no 1º ciclo (`sdd/reviews/AVALIACAO_KB_ACERTOS_s3_20261231-2021.md`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-31 · s3 · parcial · CONCERNS · deploy no-op · trilha completa · 40bc934a
- 2026-12-31 · s2 · 2.79.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.79.0 no mesmo commit) · trilha completa · 4bcb099e
- 2026-12-30 · s1 · 2.77.1 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.77.1 no mesmo commit) · trilha completa · 728e26ba
<!-- publicado:fim -->

## Feito

- **s3 (2026-12-31):** preço do claude-opus-5-6 e do claude-sonnet-5-6 copiado da página oficial; relatórios de custo da s1 e da s2 refeitos com valor; Starter v1.6.3 gerado da v2.79.0, com a `sdd-kb` 2.6.0 e as outras 22 skills iguais.
- **s2 (2026-12-31):** o exemplo de NF-e segue a NT 2025.002-RTC; a tabela de quem cada ato obriga cita o artigo da IN RFB 2.058/2021 e do Regimento do CARF, lidos na consulta de normas da Receita Federal; a ficha avisa de CPF sem pontuação, sem reprovar; o teto de 20 páginas e a recusa da oferta de pesquisa têm execução. 24 conversas refeitas com agentes de contexto fresco, todas aprovadas. Antes e depois de cada texto: `.agents/skills/sdd-kb/CHANGELOG.md`, 2.6.0.
- **Define e Design da s1 (2026-12-29):** 20 itens levados ao Roberto; 18 aceitos, 12 e 17 recusados. O texto inteiro foi ensaiado num anexo.
- **Build da s1 (2026-12-30):** 13 regras alteradas e 1 nova (383 no total), a Revisão NBC 31 pela fonte do CFC em 6 bases e a `sdd-nbc-review` 1.4.2. A conferência no texto oficial achou 3 divergências, corrigidas por decisão do Roberto; na releitura, 14 de 14 conferem. 11 defeitos plantados, todos acusados.

## Falta

1. 🐛 `sdd/kb/nbc-receitas-e-passivos/patterns/encerrar-provisoes.md`, passo 3: ainda diz "desconte o longo prazo se for material"; a `TG25-45-VALOR-PRESENTE` já não limita ao longo prazo.
2. ✨ Ressalvas menores de redação em regras NBC, sem efeito na conclusão: seção própria do BUILD_REPORT da s1 e campo `nota` de `conferencia-14-regras.json`.
3. ✨ Outras Revisões NBC (12, 13, 19, 22 e 33) seguem no LegisWeb: o endereço equivalente no CFC não abriu em 2026-12-29.
4. ✨ Título da regra `UB12-10-EXC1` do exemplo: "não exige o grupo IBSCBS" pode ser lido como dispensa de preencher; o texto fala só da rejeição 1115. Esta e as outras notas de quem leu as 24 execuções: `sdd/reports/evidence/KB_ACERTOS_s2/casos/notas-do-avaliador.md`. Mudar texto da skill pede refazer as execuções.
5. ✨ Aviso de CPF: formas de escrever processo que ainda geram aviso ("processo numero" sem acento, "nºs.", "ROT", "AIRR", acento em caractere separado) e CPF que pode passar calado na oração de um processo. Lista completa: observações O1 e O2 de `sdd/reviews/AVALIACAO_KB_ACERTOS_s2_20261231-1006.md`. Limite aceito pelo Roberto em 2026-12-31.
6. ✨ A mensagem que recusa um valor errado no campo `vincula` repete o valor digitado; já era assim antes da s2.
7. ✨ O claude-haiku-5-5 segue sem preço, por decisão do Roberto em 2026-12-04 (o preço muda por faixa de tamanho), e a tabela não guarda desde quando cada preço vale. O custo de quem o usa sai em parte `n/d`.
8. ✨ `custo-feature.sh --frente F107` sai sem dados: ele não soma os relatórios por fatia.

Curadoria: as três fatias foram julgadas no lote de 2027-01-01, publicado na v2.79.2 (`sdd/reports/evidence/LOTE_20270101/`).

## Definition of Done

- [x] s1: bases NBC, com as 14 regras conferidas no texto oficial
- [x] s2: acertos da `sdd-kb`, com o exemplo e a tabela de atos conferidos na fonte oficial
- [x] s3: Starter v1.6.3 e tabela de preços

## ⛔ Landmines desta feature

- Mudou base `nbc-*`: `log.md` com motivo, semente gerada de novo e versão da `sdd-nbc-review` maior. Antes de gerar a semente outra vez, volte o arquivo dela ao da main: o histórico guarda cada versão, inclusive a que não saiu.
- Uma regra não leva link para outra: o aluno decide item por item, e o link quebra a base de quem trouxe só uma. Cite pelo código.
- O `sabotagem.sh` não alcança `sdd/kb/`, que fica fora do pacote: sabote num clone.
- Mudar o texto de uma das 14 regras sem entrada nova no `log.md` reprova `tests/test_f107_bases_s1.py` até ela ser relida contra a norma.
- Mudar qualquer texto da `sdd-kb` reprova os dois `conferir.py` (`KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/` e `KB_ACERTOS_s2/casos/`) até as 24 execuções serem refeitas. Feche todos os textos antes.
- O Roberto é o curador, não o contador: as bases ficam `PENDENTE DE REVISÃO` de propósito.

## Casos e testes em aberto

- `test_python_resolver` (Limpeza) reprova só na sessão do agente, pela proteção contra apagar arquivos.
- Quem já instalou as bases não recebe por item a fonte nova da Revisão NBC 31, as retificações lidas e as datas do índice.

## Eventos

- 2026-12-29 — Construir só depois da s2 da F103 (decisão do Roberto); ela saiu na v2.77.0 em 2026-12-30.
- 2026-12-29 — Revisões NBC e RTC do Define dispensadas pelo Roberto.
- 2026-12-30 — Três regras corrigidas depois da conferência; revisão externa dispensada e v2.77.1 autorizada (decisões do Roberto).
- 2026-12-30 — Release v2.77.1 no ar às 17h26; o teste do Mac foi o último a terminar (medições na F56 e na F105).
- 2026-12-31 — Aviso de CPF: Roberto autorizou o 3º e o 4º ciclos do avaliador, a 4ª e a 5ª leituras externas e aceitou o limite da lista de nomes.
- 2026-12-31 — O envio esperou o conserto de um teste de Windows que reprovava a main, feito por outra frente (v2.78.2).
- 2026-12-31 — Release v2.79.0 no ar às 15h05.
- 2026-12-31 — s3 na main do SDD Open e Starter v1.6.3 no ar; Roberto autorizou ir até o fim.
- 2027-01-01 — Frente encerrada na fila por decisão do Roberto; curadoria das três fatias publicada na v2.79.2.

## Prompt de retomada

```text
Frente F107 do SDD Open: acertos das bases NBC, da sdd-kb e do Starter. Responda em português, em linguagem simples.
A frente está encerrada desde 2027-01-01. As três fatias saíram: s1 na v2.77.1, s2 na v2.79.0 e s3 no Starter v1.6.3. Só restam as sobras pequenas da seção Falta.
Leia antes: bash sdd/bin/roadmap.sh ficha F107 e sdd/handoffs/HANDOFF_KB_ACERTOS.md (Falta e Landmines).
Pergunte ao Roberto qual sobra ele quer retomar e abra uma frente nova para ela; não construa nem publique sem o OK dele.
Cuidado: o preço dos modelos se copia da página oficial, nunca de memória; e mudar texto da sdd-kb pede refazer 24 execuções.
```
