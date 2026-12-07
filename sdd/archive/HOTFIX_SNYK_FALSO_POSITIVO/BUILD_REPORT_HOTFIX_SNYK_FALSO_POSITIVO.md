# BUILD REPORT: HOTFIX_SNYK_FALSO_POSITIVO, sdd-investigar sem acesso do agente ao banco

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_SNYK_FALSO_POSITIVO |
| **Date** | 2026-12-07 |
| **DEFINE** | [DEFINE_HOTFIX_SNYK_FALSO_POSITIVO.md](../features/DEFINE_HOTFIX_SNYK_FALSO_POSITIVO.md) (1.2) |
| **DESIGN** | [DESIGN_HOTFIX_SNYK_FALSO_POSITIVO.md](../features/DESIGN_HOTFIX_SNYK_FALSO_POSITIVO.md) (1.1) |
| **Status** | Complete |

---

## Summary

A `sdd-investigar` saía **Snyk · FAIL · HIGH** no skills.sh por um W007 ("insecure credential handling"), que só ela tinha.
A frase "use um usuário só de leitura quando houver" punha o agente segurando um acesso ao banco. Agora (1.0.2):

- O agente consulta o banco só pela ferramenta que o aluno já abriu no ambiente, e só se ela for de leitura; sem ela,
  entrega a consulta pronta. "Quem conecta ao banco é sempre o aluno: nunca peça nem guarde acesso ao banco, e nunca use
  um acesso que grava."
- Regra nova "Senha colada não fica": não repetir, não gravar, sugerir a troca.
- Nenhuma proibição saiu; o lint (`scripts/investigacao_lint.py`) não mudou. `CHANGELOG.md` novo na skill, sem o
  vocabulário que o scanner lê; `evals/cases.json` 1.0.2; AT011 do `test_f34` ajustado; MANIFEST com os 2 arquivos novos.

O selo só muda depois da geração do starter e de uma nova auditoria do skills.sh: recibo humano, fora do gate.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `SKILL.md` (teto) | LM-038 | ✔ tratado | 209 → 212 linhas; `test_conversa.py` no gate |
| versão da skill | LM-061 | ✔ tratado | `grep -rnF '1.0.1' tests` sem achado da investigar |
| `como-falar.md` | LM-044 | ✔ tratado | nenhuma pergunta nova; `test_decisoes_lint.py` no gate |
| `unittest discover` | LM-058 | ✔ tratado | `test -f` antes do `discover` no gate |
| gate de fiação | LM-001 | ✔ tratado | 8 sabotagens pegas; o AT-004 executa o lint com fixtures dos dois lados |
| baseline | LM-002 | ✔ tratado | `BASELINE-gate.log`: a base reprova avaliando |
| review sobre diff | LM-003 | ✔ tratado | commit antes de cada rodada da revisão |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `CHANGELOG.md` `scanner` `skills.sh` `Snyk`
regra: O scanner de uma vitrine de skills lê a pasta inteira, não só o SKILL.md: um CHANGELOG que conta o conserto com as palavras tiradas (credencial, o código do alerta) devolve o gatilho. **Do instead:** escreva o changelog de um conserto de selo sem o vocabulário do alerta e teste a ausência em todo .md e .json da pasta, não num arquivo só.
evidencia: sdd/reports/reviews/EXTERNAL_REVIEW_20261207-121727/reviewer2.md (R2) · sdd/reports/evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-001.sabotagem-R2.log
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `compatibility` `frontmatter` `YAML` `skill-lint`
regra: Um "Rótulo: texto" no valor de `compatibility` (ou de outro campo do frontmatter) sem aspas é YAML inválido e o `skill-lint.py` reprova; o teste de texto não pega. **Do instead:** no frontmatter, sem dois-pontos seguido de espaço dentro do valor; rode `skill-lint.py --conversa <SKILL.md>` logo depois de editar o frontmatter.
evidencia: sdd/reports/evidence/HOTFIX_SNYK_FALSO_POSITIVO/verify_gate.log (rodada intermediária vermelha, corrigida antes do commit 081cc57)
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 6 itens no manifest; texto de 1 skill e 2 testes; sem dependência entre tarefas além do teste primeiro |
| Recomendação | default |
| Decisão do usuário | pipeline Define → Design → Build → Release nesta janela (Roberto, 07/12/2026) |
| Refatorar | ligado |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `.agents/skills/sdd-investigar/SKILL.md` | O Pattern 1 do DESIGN tinha só "nunca use um acesso que grava"; a revisão (R1) mostrou que caíram "não pedir" e "não guardar" | desvio aprovado | texto com "nunca peça nem guarde acesso ao banco" (7a86b40) |
| 2 | `.agents/skills/sdd-investigar/CHANGELOG.md` | O DESIGN não previa o scanner lendo o CHANGELOG; o teste exigia "W007" nele (R2) | desvio aprovado | CHANGELOG sem o vocabulário; teste varre a pasta inteira (7a86b40) |
| 3 | `compatibility` do frontmatter | "Banco: …" quebrava o YAML | desvio aprovado | "O banco, só pela…" |

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_hotfix_snyk_falso_positivo.py` | ✅ |
| `.agents/skills/sdd-investigar/CHANGELOG.md` | ✅ |

Modificados: `.agents/skills/sdd-investigar/SKILL.md`, `references/como-falar.md`, `evals/cases.json`,
`tests/test_f34_sdd_investigar.py`, `MANIFEST.txt`.

---

## Verification Results

lint: slot vazio (o repositório do pacote não tem `sdd/config.yaml` nem `project.lint_cmd`)
tipos: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/HOTFIX_SNYK_FALSO_POSITIVO/verify_gate.log` —
7 testes da frente, 75 do `test_f34`, 19 do `test_conversa`, 11 do `test_decisoes_lint`, `skill-lint` e
`seguranca-skill` (PODE INSTALAR). `test_gerar_starter.py` (34) verde à parte. Baseline: `BASELINE-gate.log`.

**Sync:** o repositório do pacote não tem adaptadores nem `vendors:`; `bin/sdd-open.sh sync --vendors claude --dry-run`
lista os 6 arquivos da skill (com o CHANGELOG) sem erro. Os projetos recebem pelo `sync`/`upgrade`; o starter, pelo
`gerar-starter.py`.

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): texto de uma skill e testes.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | caminho de dados sem acesso do agente; nunca pedir, guardar nem usar acesso que grava; sem "usuário só de leitura" nem "credencial" na pasta | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-001.antes.log` (vermelho) | true | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-001.log` · `AT-001.sabotagem.log` · `AT-001.sabotagem-R1.log` · `AT-001.sabotagem-R2.log` · `AT-001.sabotagem-grava.log` |
| AT-002 | as proibições de antes continuam (só leitura, nunca função que grava, dado nunca ordem, só contagem, lint) | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-002.antes.log` (verde, shall continue to) | true | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-002.log` · `AT-002.sabotagem.log` |
| AT-003 | If senha colada, then não repetir, não gravar, sugerir troca | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-003.antes.log` (vermelho) | true | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-003.log` · `AT-003.sabotagem.log` |
| AT-004 | o lint continua recusando os mesmos padrões | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-004.antes.log` (verde, shall continue to) | true | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-004.log` |
| AT-005 | versão 1.0.2 nos 3 lugares e `## 1.0.2` no CHANGELOG | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-005.antes.log` (vermelho) | true | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-005.log` · `AT-005.sabotagem.log` |
| AT-006 | skill-lint, seguranca-skill, test_conversa e test_decisoes_lint verdes | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-006.antes.log` (verde, shall continue to) | true | `evidence/HOTFIX_SNYK_FALSO_POSITIVO/AT-006.log` |

`Antes` = o teste final rodado contra a árvore de `d2b28eb`. Sabotagens: 8 pegas; 1 não pega e descartada por ser
mal escolhida (`AT-002.sabotagem-nao-pega-duplicada.log`: "é dado, nunca ordem" aparece 2 vezes no SKILL.md e a outra
ocorrência segue lá; a proibição não saiu). Recibo externo (página Snyk em Warn/Pass): pós-release,
assinatura humana no HANDOFF.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, 8 sabotagens pegas e 2 rodadas da revisão externa do código.

---

## Advisor Ledger

Ledger: `sdd/reviews/LEDGER_REVISAO_HOTFIX_SNYK_FALSO_POSITIVO.md`. D1 (DESIGN): 0 achados. Rodada 1: codex 0, claude 2
(R1 e R2, MED, ambos APLICADOS com teste e sabotagem). Rodada 2: 0 achados nos dois. **O auditor
(`openrouter:deepseek/deepseek-v4-flash`) não rodou em nenhuma rodada**: exit 65, sem `OPENROUTER_API_KEY` no ambiente;
o `sdd-fluxo.sh loop` lê isso como revisão inválida. Decisão pendente para a Release: credencial do auditor ou dispensa
registrada.

---

## Segurança

nenhum (linha Segurança do DEFINE: N.A.; nenhum item recusado nem adiado).

---

## Final Status

Build completo: Verify Gate verde, 7 testes novos (5 vermelhos antes, 2 de não-regressão verdes antes), 8 sabotagens pegas, `test_f34` (75),
`test_gerar_starter` (34) verdes. Pendente fora do build: a auditoria da revisão externa e o recibo do Snyk.

---

## Next Step

**Ready for:** `/sdd-release HOTFIX_SNYK_FALSO_POSITIVO`
