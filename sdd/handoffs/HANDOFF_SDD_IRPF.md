# HANDOFF: Revisor do IRPF no DEFINE (F103, a skill sdd-irpf-review)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF |
| **Código** | F103 |
| **Objetivo** | o aluno contador ter, no fim do Define, uma revisão dos requisitos contra as regras do imposto de renda da pessoa física e da retenção feita por quem paga a ela, com achados que ele decide um a um |
| **Status** | ▶ em andamento: a base da s1 está escrita na branch `kb-irpf`, fora da main, já ajustada à s1 da F93 (v2.73.0), com as fichas das soluções de consulta e das decisões de tribunal. Define, Design e Build prontos, com o Verify Gate verde. A publicação espera a s3 da F93 |
| **Última sessão** | 2026-12-28 |
| **Branch / pasta** | `kb-irpf` · worktree `kb-irpf` (nasceu de origin/main e53fb4a5; base em 53329391) |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_IRPF.md` · `sdd/kb/irpf-legislacao/` · `tests/test_f103_irpf_base.py` · `sdd/features/DEFINE_SDD_IRPF.md` · `sdd/features/DESIGN_SDD_IRPF.md` · `scripts/kb-frescor.py` · `sdd/reports/BUILD_REPORT_SDD_IRPF.md` · `sdd/reviews/GOVERNANCA_REVIEW_SDD_IRPF.md` · `sdd/reviews/LEDGER_REVISAO_SDD_IRPF.md` |
| **Verify Gate** | verde em 2026-12-28 (`sdd/reports/evidence/SDD_IRPF/GATE.log`). Volta a reprovar 7 dias depois da última conferência, de propósito |

## Feito

- **Brainstorm (2026-12-27):** uma base só, a da lei (`irpf-legislacao`), e as leituras do aluno em `irpf-proprio`; escopo por período, residência fiscal e rendimentos; vigência pelo ano-calendário do rendimento, nunca pelo exercício; 21 prefixos de regra; 10 itens fora, com o motivo.
- **Base da s1 escrita (2026-12-27, commit 228aa10d, na branch `kb-irpf` do GitHub, fora da main):** 238 regras em 21 famílias (228 `confirmado`, 9 `premissa`, 1 `nao-confirmado`), 68 fontes, 19 tabelas, 13 casos de cálculo, 13 conceitos e 7 receitas. Anos-calendário 2025 e 2026, e 2027 só no publicado. `PENDENTE DE REVISÃO` de propósito.
- **As 11 regras revistas (2026-12-27, com a `sdd-kb` 2.4.0):** a base passa a 239 regras (227 `confirmado`, 11 `premissa`, 1 `nao-confirmado`) e 79 fontes. Dez das 11 seguem `confirmado`, com norma, parecer normativo ou solução da Cosit como fonte; `PENSAO-BENS` baixou para `premissa`; nasceu `DAA-RETIFICAR-SEM-ANTECIPACAO`, `premissa`. As cinco linhas de guia, página e aviso passaram a `orientacao-oficial`. O detalhe está no `log.md` da base.
- **Fichas das soluções de consulta (2026-12-28):** 25 fichas em `sdd/kb/irpf-legislacao/fontes/fichas/`, classificadas pelo Roberto: todas obrigam a Receita e estão vigentes. Entraram três da Cosit (350/2014, 82/2023 e 130/2024), e o catálogo vai a 82 fontes. A Solução de Divergência 9/2012 fica sem ficha, só como apoio. A leitura do inteiro teor corrigiu `GCAP-PRECO-CONDICIONAL`: as parcelas da mesma condição se somam para achar a faixa.
- **Decisões de tribunal e atos da PGFN (2026-12-28):** 18 fichas aprovadas pelo Roberto (6 do STF, 6 do STJ, 6 da PGFN). A base vai a 242 regras (230 `confirmado`, 11 `premissa`, 1 `nao-confirmado`) e 103 fontes. Nasceram `TRAB-ALIMENTACAO`, `TRAB-REINTEGRACAO` e `GCAP-OPCAO-ACOES` (`premissa`). A desapropriação saiu de `GCAP-FATO`, e as multas de 50% e 75% deixaram de se somar. A liminar dos lucros de 2025 está como `provisoria`, com aviso em três regras.
- **Conferência da primeira escrita:** `validate_kb.py` PASS; `test_f103_irpf_base.py` com 17 testes OK; `docs-varredura.sh` VERDE. Suíte completa: 168 de 171 arquivos verdes; 2 falharam por `__pycache__` criado pela própria rodada e passaram depois da limpeza; `test_python_resolver` falhou em `Limpeza` (a guarda de `rm` da sessão do Claude Code) e não foi repetido.
- **Design e Build da s1 (2026-12-28):** `scripts/kb-frescor.py` recusa a publicação sem conferência de até 7 dias, com pessoa, fonte e log; o critério dos centavos está escrito; os testes seguem os 12 ATs. Três rodadas de revisão externa: 23 achados, 20 aplicados. A revisão achou 10 regras escondidas pelo `alcance.json` e uma contradição sobre a isenção dos 65 anos; as duas coisas foram corrigidas.
- **Fila (2026-12-27):** as 4 fatias e a próxima ação da F103 estão na main. Conferir: `bash sdd/bin/roadmap.sh fatias F103`.

## Falta

1. ~~Esperar a s1 da F93~~: saiu na v2.73.0.
2. ~~Rever as 11 regras~~: feito em 2026-12-27.
3. ~~Dar ficha às soluções de consulta~~: feito em 2026-12-28.
4. ~~Catalogar as decisões do STF e do STJ~~: feito em 2026-12-28.
5. ~~Fazer o Design e o Build da s1~~: feito em 2026-12-28.
6. ~~Roberto confirmar as 4 conferências e o critério dos centavos~~: feito em 2026-12-28.
7. **Passar a base pelo modo Pesquisar da `sdd-kb` 2.5.0, depois da s3 da F93** (DEC-7 da F93, 2026-12-28): a lista de candidatos vai ao Roberto antes de gravar.
8. **Publicar pela `sdd-release`, depois da s3 da F93.** No dia, refazer as 4 conferências, trazer a main e revisar a versão final.
9. **Design da s2** (a skill), sobre `sdd/features/DEFINE_SDD_IRPF_s2.md`, já pronto (14 ATs), só depois da s3 da F93 e da s1 na main. Antes do Build, o Roberto confere os casos de `sdd/anexos/F103/gabarito-s2.md`.

## Definition of Done

- [x] Base escrita, registrada no `_index.yaml`, `RULE_MAP.md` gerado e `validate_kb.py` PASS
- [x] As 11 regras revistas
- [x] Fichas das soluções de consulta
- [x] Decisões de tribunal catalogadas, com ficha
- [x] Design e Build da s1
- [x] As 4 conferências confirmadas por uma pessoa
- [ ] Base passada pelo modo Pesquisar da `sdd-kb` 2.5.0 (DEC-7 da F93)
- [ ] s1 publicada
- [ ] s2, s3 e s4 publicadas

## ⛔ Landmines desta feature

- O exercício 2026 é o ano-calendário 2025. Prazo e limite da declaração de 2026 não valem para 2027, que segue como lacuna.
- LCI, LCA, CRI, CRA e LIG passam a pagar 5% desde 2027-01-01 (Lei 15.588/2026). O título emitido e integralizado até 2026-12-31 continua isento.
- Apostas de 2026 (MP 1.394/2026) e denúncia espontânea (LC 236/2026) estão como `premissa`. Conferir se o Congresso votou a MP e se a Receita ajustou a IN 1.500 antes de publicar.
- A ementa engana: a da SC Cosit 213/2019 parece negar o IPTU de anos anteriores, e a da 96/2026 não diz que as parcelas se somam. Leia o PDF do inteiro teor antes de apoiar regra nela. Só a 3033/2026 e a 1006/2026 seguem lidas pela ementa, porque o portal não traz o PDF.
- A liminar das ADIs 7912 e 7914 (lucros de 2025 aprovados até 31/01/2026) pode cair ou ser mantida: reconferir até 2027-03-01 e antes de publicar. O mesmo vale para o novo pedido na ADI 7917 (Simples).
- Ficha com `efeito: afasta` ou `suspende` só lista em `regras_afetadas` a regra que perde força; a que a decisão confirma leva o ato em `apoio`.
- Edite a base à mão. Ela nasceu de geradores temporários, que não foram guardados.
- Depois de editar, rode o `rule-map` e ajuste `N_REGRAS` no teste, se o número de regras mudar.
- Rode os testes com `python3 -B`, como o CI. Sem o `-B`, um `__pycache__` dentro da skill reprova o `test_f66_abertura.py`.
- Centavos: o Roberto manteve o arredondamento em 2026-12-28, sabendo que a Lei 9.069/1995 e o manual do eSocial apontam para o corte. Se o critério mudar, mudam o `index.md`, `PAG-QUOTAS`, a receita do IRRF e a função `cent` do teste.
- A cópia do `sabotagem.sh` não leva `sdd/kb`: use `-k` com testes que não leem a base.
- O Roberto é o curador, não o contador. Nunca grave uma entrada "revisar" no `log.md`.

## Casos e testes em aberto

- 17 conflitos entre fontes, 3 assuntos em discussão no STF e 12 pontos sem resposta, todos no `index.md` da base.
- `publish-gate` em modo `ci`, na cópia do pacote: verde em 2026-12-28. No modo da publicação, falta rodar.
- A ação da OAB (ADI 7917, Simples) está em discussão no índice, mas não é um dos 4 assuntos que a trava confere.

## Eventos

- 2026-12-27 — As regras de tribunal esperam a F93 (decisão do Roberto no Brainstorm).
- 2026-12-27 — A s4 deixa de ser a atualização da base do aluno, que entra na s2, e passa a ser a declaração do exercício 2027 (decisão do Roberto).
- 2026-12-27 — Commit local e pausa até a s1 da F93 (decisão do Roberto).
- 2026-12-27 — Main trazida para a branch e 11 regras revistas (OK do Roberto; commit d12d9ce3, enviado ao GitHub no mesmo dia, sem PR).
- 2026-12-27 — Branch `kb-irpf` enviada ao GitHub, sem PR (OK do Roberto).
- 2026-12-28 — Classificação de 25 soluções de consulta decidida pelo Roberto; a de divergência 9/2012 fica sem ficha.
- 2026-12-28 — Lista de 18 decisões e atos da PGFN aprovada pelo Roberto, com a base mantendo a data da lei para os lucros de 2025.
- 2026-12-28 — Main trazida para a branch (sdd-kb 2.5.0) e Define da s1 fechado. Decisões do Roberto: conferência de até 7 dias na publicação, com um registro por assunto; centavos arredondados, com a sobra na primeira quota; revisão NBC dispensada.
- 2026-12-28 — Pipeline autônomo do Design até a publicação (OK do Roberto). Build concluído e branch enviada, sem PR; parou na confirmação das 4 conferências e na s3 da F93.
- 2026-12-28 — Roberto confirmou as 4 conferências e manteve o arredondamento dos centavos. Verify Gate verde.
- 2026-12-28 — Define da s2 fechado. Decisões do Roberto: folha, pró-labore, dividendos e parecidos disparam o alarme; registro de cada decisão e do CPF mantido; revisões NBC e RTC dispensadas.

## Recomendações

- Para decisão nova de tribunal, comece pela lista de Jurisprudência Vinculante da Receita e pela de dispensa da PGFN: elas dizem desde quando a Receita está obrigada.

---

## Prompt de retomada

```text
Retomar a feature SDD_IRPF (F103, o revisor do IRPF no DEFINE) no SDD Open.

Contexto: a s1 é a base normativa sdd/kb/irpf-legislacao, já escrita (242 regras) na branch kb-irpf, fora da main, e ajustada à s1 da F93. Define, Design e Build prontos, com o Verify Gate verde em 2026-12-28. As 11 regras apoiadas só em orientação ou solução regional já foram revistas, e 25 soluções de consulta e 18 decisões de tribunal e atos da PGFN já têm ficha.
Pasta: a worktree kb-irpf · branch kb-irpf. Abra a sessão dentro dela.
Leia primeiro: sdd/handoffs/HANDOFF_SDD_IRPF.md, sdd/features/BRAINSTORM_SDD_IRPF.md, .agents/skills/sdd-kb/SKILL.md e .agents/skills/sdd-kb/references/normativo.md.

Setup:
1. git fetch origin && git status -sb
2. bash sdd/bin/roadmap.sh fatias F93: veja se a s3 já saiu; sem ela, base com ficha ou apoio não publica.
3. git merge origin/main

Tarefas:
1. Conferir o andamento das ADIs 7912, 7914 e 7917 no STF.
2. Conferir se mudou algo desde 2026-12-28 nas listas da Receita e da PGFN.
3. Conferir se mudou algo desde 2026-12-27: MP 1.394, instrução da tributação mínima, IN da declaração de 2027.
4. Conferir: python3 .agents/skills/sdd-kb/scripts/kb_normativo.py rule-map sdd/kb/irpf-legislacao; python3 .agents/skills/sdd-kb/scripts/validate_kb.py sdd/kb/irpf-legislacao; python3 -B -m unittest discover -s tests -p 'test_f103*'; bash sdd/bin/docs-varredura.sh .
5. Refazer as 4 conferências de "O que ainda pode mudar" (index.md), com o nome do Roberto só depois que ele vir os resultados, e rodar: python3 scripts/kb-frescor.py sdd/kb/irpf-legislacao --dias 7
6. Com a s3 da F93 publicada, passar a base pelo modo Pesquisar da sdd-kb 2.5.0 (DEC-7 da F93) e levar a lista ao Roberto antes de gravar.
7. Com o Verify Gate verde, revisar a versão final e publicar pela sdd-release.

Não faça: push, tag, Release ou mudança na fila sem o OK do Roberto; editar a sdd-nbc-review, a sdd-rtc-review ou as bases delas; versionar o PROMPT_KB_IRPF.md; usar dado real em exemplo; gravar entrada "revisar" no log da base.
Landmines: exercício 2026 = ano-calendário 2025; toda regra só entra depois de lida na fonte oficial; base mãe com ficha ou apoio só publica depois da s3 da F93.
```

---

## Histórico de slices

### s1 (base) — 2026-12-27

- Brainstorm e cinco lotes de regras, da lei para baixo, com captura dupla das fontes e SHA-256 no catálogo.
- Onze soluções de consulta de 2026 entraram no fim e corrigiram duas regras: o reembolso médico de ano posterior só é tributável se a despesa foi deduzida, e quitar financiamento de construção não dá a isenção dos 180 dias.
