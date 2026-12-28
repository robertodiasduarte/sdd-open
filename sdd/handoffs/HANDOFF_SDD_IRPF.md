# HANDOFF: Revisor do IRPF no DEFINE (F103, a skill sdd-irpf-review)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF |
| **Código** | F103 |
| **Objetivo** | o aluno contador ter, no fim do Define, uma revisão dos requisitos contra as regras do imposto de renda da pessoa física e da retenção feita por quem paga a ela, com achados que ele decide um a um |
| **Status** | ▶ em andamento: a base da s1 está escrita na branch `kb-irpf`, fora da main, e já ajustada à s1 da F93 (v2.73.0); faltam as fichas dos atos e as decisões de tribunal. A publicação espera a s3 da F93 |
| **Última sessão** | 2026-12-27 |
| **Branch / pasta** | `kb-irpf` · worktree `kb-irpf` (nasceu de origin/main e53fb4a5; base em 53329391) |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_IRPF.md` · `sdd/kb/irpf-legislacao/` · `tests/test_f103_irpf_base.py`. DEFINE e DESIGN ainda não existem |
| **Verify Gate** | não rodado: não há DEFINE. A conferência da base é o `validate_kb.py`, PASS em 2026-12-27 |

## Feito

- **Brainstorm (2026-12-27):** uma base só, a da lei (`irpf-legislacao`), e as leituras do aluno em `irpf-proprio`; escopo por período, residência fiscal e rendimentos; vigência pelo ano-calendário do rendimento, nunca pelo exercício; 21 prefixos de regra; 10 itens fora, com o motivo.
- **Base da s1 escrita (2026-12-27, commit 228aa10d, na branch `kb-irpf` do GitHub, fora da main):** 238 regras em 21 famílias (228 `confirmado`, 9 `premissa`, 1 `nao-confirmado`), 68 fontes, 19 tabelas, 13 casos de cálculo, 13 conceitos e 7 receitas. Anos-calendário 2025 e 2026, e 2027 só no publicado. `PENDENTE DE REVISÃO` de propósito.
- **As 11 regras revistas (2026-12-27, com a `sdd-kb` 2.4.0):** a base passa a 239 regras (227 `confirmado`, 11 `premissa`, 1 `nao-confirmado`) e 79 fontes. Dez das 11 seguem `confirmado`, com norma, parecer normativo ou solução da Cosit como fonte; `PENSAO-BENS` baixou para `premissa`; nasceu `DAA-RETIFICAR-SEM-ANTECIPACAO`, `premissa`. As cinco linhas de guia, página e aviso passaram a `orientacao-oficial`. O detalhe está no `log.md` da base.
- **Conferência da primeira escrita:** `validate_kb.py` PASS; `test_f103_irpf_base.py` com 17 testes OK; `docs-varredura.sh` VERDE. Suíte completa: 168 de 171 arquivos verdes; 2 falharam por `__pycache__` criado pela própria rodada e passaram depois da limpeza; `test_python_resolver` falhou em `Limpeza` (a guarda de `rm` da sessão do Claude Code) e não foi repetido.
- **Fila (2026-12-27):** as 4 fatias e a próxima ação da F103 estão na main. Conferir: `bash sdd/bin/roadmap.sh fatias F103`.

## Falta

1. ~~Esperar a s1 da F93~~: saiu na v2.73.0.
2. ~~Rever as 11 regras~~: feito em 2026-12-27.
3. **Dar ficha às soluções de consulta** do catálogo (23: 17 de 2026 e 6 anteriores). Quem classifica é o Roberto (`classificada_por` nunca é a IA). As da Cosit vinculam a Receita pelo art. 33 da IN RFB 2.058/2021, já catalogada; as da Disit repetem uma da Cosit (`vinculada_a`).
4. **Catalogar as decisões do STF e do STJ**, com ficha: pensão alimentícia (ADI 5.422) e a data-limite de aprovação dos lucros de 2025 (ADI 7912 e ADI 7914), entre outras.
5. **Fazer o Define, o Design e o Build da s1** e publicar pela `sdd-release`. Pelo plano da F93, base mãe com ficha ou `apoio` só publica depois da s3 dela.
6. **Seguir para a s2** (a skill): o motor comum precisa aprender os filtros de residência e rendimentos e a conferir CPF antes de chamar o revisor.

## Definition of Done

- [x] Base escrita, registrada no `_index.yaml`, `RULE_MAP.md` gerado e `validate_kb.py` PASS
- [x] As 11 regras revistas
- [ ] Fichas das soluções de consulta e decisões de tribunal catalogadas
- [ ] s1 publicada
- [ ] s2, s3 e s4 publicadas

## ⛔ Landmines desta feature

- O exercício 2026 é o ano-calendário 2025. Prazo e limite da declaração de 2026 não valem para 2027, que segue como lacuna.
- LCI, LCA, CRI, CRA e LIG passam a pagar 5% desde 2027-01-01 (Lei 15.588/2026). O título emitido e integralizado até 2026-12-31 continua isento.
- Apostas de 2026 (MP 1.394/2026) e denúncia espontânea (LC 236/2026) estão como `premissa`. Conferir se o Congresso votou a MP e se a Receita ajustou a IN 1.500 antes de publicar.
- As soluções de consulta de 2026 foram lidas só pela ementa, e ela engana: a da SC Cosit 213/2019 parece negar o IPTU de anos anteriores, e a conclusão o aceita. Leia o PDF do inteiro teor antes de apoiar regra nela.
- Edite a base à mão. Ela nasceu de geradores temporários, que não foram guardados.
- Depois de editar, rode o `rule-map` e ajuste `N_REGRAS` no teste, se o número de regras mudar.
- Rode os testes com `python3 -B`, como o CI. Sem o `-B`, um `__pycache__` dentro da skill reprova o `test_f66_abertura.py`.
- O Roberto é o curador, não o contador. Nunca grave uma entrada "revisar" no `log.md`.

## Casos e testes em aberto

- 15 conflitos entre fontes e 11 pontos sem resposta, todos no `index.md` da base.
- `publish-gate` não rodado nesta branch.

## Eventos

- 2026-12-27 — As regras de tribunal esperam a F93 (decisão do Roberto no Brainstorm).
- 2026-12-27 — A s4 deixa de ser a atualização da base do aluno, que entra na s2, e passa a ser a declaração do exercício 2027 (decisão do Roberto).
- 2026-12-27 — Commit local e pausa até a s1 da F93 (decisão do Roberto).
- 2026-12-27 — Main trazida para a branch e 11 regras revistas (OK do Roberto; commit local, sem envio).
- 2026-12-27 — Branch `kb-irpf` enviada ao GitHub, sem PR (OK do Roberto).

## Recomendações

- Faça as fichas antes das decisões de tribunal: o conjunto é menor e a base do vínculo já foi lida.

---

## Prompt de retomada

```text
Retomar a feature SDD_IRPF (F103, o revisor do IRPF no DEFINE) no SDD Open.

Contexto: a s1 é a base normativa sdd/kb/irpf-legislacao, já escrita (239 regras) na branch kb-irpf, fora da main, e ajustada à s1 da F93 (sdd-kb 2.4.0). As 11 regras apoiadas só em orientação ou solução regional já foram revistas.
Pasta: a worktree kb-irpf · branch kb-irpf. Abra a sessão dentro dela.
Leia primeiro: sdd/handoffs/HANDOFF_SDD_IRPF.md, sdd/features/BRAINSTORM_SDD_IRPF.md, .agents/skills/sdd-kb/SKILL.md e .agents/skills/sdd-kb/references/normativo.md.

Setup:
1. git fetch origin && git status -sb
2. bash sdd/bin/roadmap.sh fatias F93: veja se a s3 já saiu; sem ela, base com ficha ou apoio não publica.
3. git merge origin/main

Tarefas:
1. Propor ao Roberto a classificação das 23 soluções de consulta (quem obriga e se ainda vale) e gravar as fichas com o OK dele.
2. Ler o inteiro teor das que são fonte de regra.
3. Mostrar ao Roberto a lista de decisões do STF e do STJ antes de catalogar.
4. Conferir se mudou algo desde 2026-12-27: MP 1.394, instrução da tributação mínima, IN da declaração de 2027.
5. Conferir: python3 .agents/skills/sdd-kb/scripts/kb_normativo.py rule-map sdd/kb/irpf-legislacao; python3 .agents/skills/sdd-kb/scripts/validate_kb.py sdd/kb/irpf-legislacao; python3 -B -m unittest discover -s tests -p 'test_f103*'; bash sdd/bin/docs-varredura.sh .
6. Seguir com sdd-define, sdd-design e sdd-build da s1; publicar pela sdd-release.

Não faça: push, tag, Release ou mudança na fila sem o OK do Roberto; editar a sdd-nbc-review, a sdd-rtc-review ou as bases delas; versionar o PROMPT_KB_IRPF.md; usar dado real em exemplo; gravar entrada "revisar" no log da base.
Landmines: exercício 2026 = ano-calendário 2025; toda regra só entra depois de lida na fonte oficial; base mãe com ficha ou apoio só publica depois da s3 da F93.
```

---

## Histórico de slices

### s1 (base) — 2026-12-27

- Brainstorm e cinco lotes de regras, da lei para baixo, com captura dupla das fontes e SHA-256 no catálogo.
- Onze soluções de consulta de 2026 entraram no fim e corrigiram duas regras: o reembolso médico de ano posterior só é tributável se a despesa foi deduzida, e quitar financiamento de construção não dá a isenção dos 180 dias.
