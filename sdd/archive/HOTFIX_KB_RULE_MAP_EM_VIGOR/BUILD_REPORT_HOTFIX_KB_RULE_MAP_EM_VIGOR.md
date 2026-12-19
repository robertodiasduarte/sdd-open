# BUILD REPORT: HOTFIX_KB_RULE_MAP_EM_VIGOR (F81)

> O RULE_MAP da sdd-kb deixa de escrever "em vigor": sem `ate`, a célula diz "<de> → sem termo final", e o cabeçalho
> traz a legenda de `premissa` e `nao-confirmado`. sdd-kb 2.3.4. Origem: issue #51.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_KB_RULE_MAP_EM_VIGOR |
| **Date** | 2026-12-19 |
| **Author** | build-agent (sdd-drive) |
| **DEFINE** | [DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md](../features/DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md) |
| **DESIGN** | [DESIGN_HOTFIX_KB_RULE_MAP_EM_VIGOR.md](../features/DESIGN_HOTFIX_KB_RULE_MAP_EM_VIGOR.md) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 13/13 (10 do drive e 3 do raio de impacto da release) |
| **Files Created** | 0 |
| **Tests Passing** | Verify Gate exit 0 (rodada 2); suíte inteira: ver Verification Results |
| **Agents Used** | 14 (revisor de governança, 10 executores do drive, avaliador, 2 do raio de impacto) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| skill gerada pelo starter | LM-035 | ✔ tratado | `test_gerar_starter.py` verde (34); ele achou o regex do AT-005 que não aceitava o caminho reescrito pelo starter, corrigido antes do gate |
| `MANIFEST.txt` | LM-037 | ✔ tratado | nenhum arquivo novo no pacote; `publish-gate` verde |
| número longo | LM-012 | ✔ tratado | `publish-gate` verde |
| versão em `modos.tsv` | LM-053 | N.A. | `sdd-kb` não está em `modos.tsv` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `check-versions` `evals/cases.json` `versão da skill` `test_f32_kb_wiki`
regra: Subir a versão de uma skill não é só o SKILL.md: o `check-versions` exige a mesma versão no `evals/cases.json` (e no `manifest.json`, quando há), e um teste pode fixar a versão literal (na F81, `test_f32_kb_wiki.py` fixava a da sdd-kb); o DESIGN que lista só o SKILL.md custou 1 executor parado e 1 rodada do gate. **Do instead:** antes do manifest, `git grep -n "<versão atual>" -- tests .agents/skills/<skill>` e ponha no manifest todo arquivo que a cita.
evidencia: sdd/reports/evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r1.log
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 10 arquivos pequenos e acoplados, 0 novos |
| Recomendação | sdd-drive, um executor fresco por tarefa |
| Decisão do usuário | o pedido da frente mandou seguir Define → Drive → revisão → release sem parar (Roberto, 2026-12-19) |
| Refatorar | ligado (padrão) |

Revisão do DESIGN: dispensável (`review-design` saiu 1: 0 arquivos novos, sem superfície de segurança).

---

## Drift detectado

O DESIGN cresceu duas vezes num CORRIGIR, ambas pela versão da skill: `evals/cases.json` (item 9, o executor do
SKILL.md parou) e `tests/test_f32_kb_wiki.py` (item 10, gate da rodada 1 vermelho). A sabotagem do AT-003 foi redescrita
pelo trecho real do código (Revision History 1.1 a 1.3).

---

## Files Created

Nenhum. Alterados: `kb_normativo.py`, `validate_kb.py`, `RULE_MAP.md` e `patterns/conferir-vigencia-antes-de-usar.md` do
exemplo normativo, `references/normativo.md`, `SKILL.md` e `evals/cases.json` (2.3.4), `CHANGELOG.md`,
`tests/test_sdd_kb_normativo.py`, `scripts/starter/raiz/tests/test_sdd_kb_normativo.py`, `tests/test_kb_dominios.py` e
`tests/test_f32_kb_wiki.py`. Na release: os 9 `sdd/kb/nbc-*/RULE_MAP.md`, a semente `nbc-kb.json` e a `sdd-nbc-review` 1.0.1 (`SKILL.md`, `manifest.json`, `evals/cases.json`).

---

## Verification Results

### Lint e tipos

lint: slot vazio

### Testes

- Verify Gate do DEFINE, rodado pelo `sdd-drive.sh`: rodada 1 vermelha (a versão fixa no teste da F32), rodada 2 exit 0 (`evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r2.log`); o avaliador rodou o mesmo `cmd` de novo, exit 0 (`evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AVAL-gate.log`)
- `test_gerar_starter.py`: 34 OK; a cópia do teste no layout do starter: 69 OK (`evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AVAL-starter.log`)
- Suíte inteira: 4398 testes, 11 pulados, 1 falha de ambiente (test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica: a guarda de rm do Claude Code no PATH; aviso conhecido de releases anteriores). Evidência: `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/SUITE.log`; o módulo passa com o PATH do sistema em `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/SUITE-python-resolver.log` (exit 0).
- CI do Windows (run 50511711693, fatia 11/16): o AT-007 reprovou porque comparava byte a byte e o `write_text` grava `\r\n` no Windows; o teste passou a normalizar o fim de linha nas duas cópias (o `--check` do produto já lia em modo texto). Revisão do conserto: `sdd/reports/reviews/EXTERNAL_REVIEW_20261219-135728`.

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente

### Duplicação

- não medido: jscpd ausente

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` (revisão adversarial externa da versão final, na etapa seguinte)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| — | — | — | — | — |

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution |
|---|-------|------------|
| 1 | o executor do SKILL.md parou: `check-versions` exige a versão no `evals/cases.json`, fora do manifest | DESIGN 1.1, item 9 |
| 2 | gate da rodada 1 vermelho: `test_f32_kb_wiki.py` fixava `2.3.3` | DESIGN 1.2, item 10 |
| 3 | o regex do AT-005 não aceitava o caminho que o starter reescreve (`<pasta da skill sdd-kb>`) | regex trocado para `[^\`]*`, nos dois arquivos de teste, antes do gate |
| 5 | raio de impacto da release (2 agentes frescos, de forma independente): as 9 bases `sdd/kb/nbc-*`, vindas com a v2.62.0 depois do DEFINE, reprovavam no validador novo, e a semente da `sdd-nbc-review` instalaria no aluno uma base já reprovada; nenhum teste rodava o validador sobre elas | AT-009 (vermelho antes, verde depois); as 9 regeradas, a semente regerada (`--conferir` igual), `sdd-nbc-review` 1.0.1 |
| 4 | um `__pycache__` na pasta da skill (script rodado sem `-B`) derrubava `test_f66_abertura.py` | removido; está no `.gitignore` e não vai ao pacote |

---

## Falta

- KBs normativas dos projetos reprovam no validador até regerar o RULE_MAP (esperado; o CHANGELOG e a mensagem dão o comando)
- O sdd-starter e o repositório Wordpress recebem a correção depois, a partir da versão publicada (fora do escopo)
- A cópia do teste no starter não tem o teste do `kb-dominios` (o starter não leva `sdd/bin/`) — avaliador, observação 1

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** contagem impossível (sem `sdd/config.yaml` neste repositório); por isso o avaliador rodou
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** PASS · ciclos: 1 · achados: 0 que bloqueiem, 3 observações · `AVALIACAO_HOTFIX_KB_RULE_MAP_EM_VIGOR_20261219-1110.md`

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** `kb_normativo.py rule-map` gera o mapa de uma regra com `vigencia.ate` null, com status `confirmado`, `premissa` ou `nao-confirmado`, a célula Vigência **shall** ser "<de> → sem termo final" e o RULE_MAP **shall** não conter "em vigor" | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-001.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-001.log` |
| AT-002 | **While** a regra começa depois da data de geração (`de: 2033-01-01`, `ate: null`), o gerador **shall** escrever "2033-01-01 → sem termo final" e o mapa **shall** sair byte a byte igual com duas datas de hoje diferentes (`SDD_KB_HOJE`) | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-002.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-002.log` |
| AT-003 | O cabeçalho do RULE_MAP **shall** ter uma linha de legenda fixa, fora da tabela, dizendo que `premissa` e `nao-confirmado` não se aplicam sem ressalva | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-003.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-003.log` · `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-003.sabotagem.log` |
| AT-004 | Uma regra com `ate` **shall continue to** sair "<de> → <ate>", com as mesmas 9 colunas, e o `kb-dominios.py` **shall continue to** listar regra → teste de um RULE_MAP com a legenda | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-004.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-004.log` · `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-004.sabotagem.log` |
| AT-005 | **If** uma KB tem o RULE_MAP gerado pela versão anterior ("→ em vigor"), **then** o `validate_kb.py` **shall** reprovar com "RULE_MAP.md: missing or differs" e o comando que o regera | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-005.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-005.log` |
| AT-006 | **If** a `data_fato` de um caso cai fora da vigência de uma regra sem `ate`, **then** a mensagem do validador **shall** mostrar "(<de> → sem termo final)", nunca "em vigor" | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-006.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-006.log` · `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-006.sabotagem.log` |
| AT-007 | O exemplo normativo **shall** passar no validador e no `gate.sh` da skill, e a pasta `.agents/skills/sdd-kb/` **shall** ter 0 ocorrências de "em vigor" e "in force" | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-007.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-007.log` · `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r2.log` |
| AT-008 | A skill sdd-kb **shall** sair com versão nova de correção e um item no CHANGELOG que manda regerar o RULE_MAP, aprovada pelo `check-versions` e pelo `publish-gate` | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-008.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-008.log` · `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r2.log` |

| AT-009 | Toda base normativa do pacote (`sdd/kb/nbc-*`, 9 bases) **shall** passar no `rule-map --check` da sdd-kb nova, e a semente da `sdd-nbc-review` **shall** levar os mesmos RULE_MAP, sem o rótulo "→ em vigor" | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-009.antes.log` | true | `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/AT-009.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r2.log`

---

## Final Status

### Overall: ✅ COMPLETE

Pronto para a revisão adversarial externa e a `sdd-release`.

---

## Next Step

`sdd-release` (RULE_MAP da sdd-kb sem "em vigor"; sdd-kb 2.3.4)
