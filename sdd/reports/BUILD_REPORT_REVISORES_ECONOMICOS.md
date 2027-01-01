# BUILD REPORT: REVISORES_ECONOMICOS (F108.1, o conserto da sugestão de revisores)

> A `sdd-configurar-revisores` passa a sugerir só modelo aprovado na medição, para cada papel, conforme os agentes que a pessoa tem.
> - **Um agente:** a assinatura revisa, e o `qwen/qwen3.7-plus` audita, por cerca de US$ 0,03 numa mudança comum.
> - **Nenhum agente:** o `openai/gpt-6.1-sol` revisa e o qwen audita, por cerca de US$ 0,22. O auditor eliminado na medição saiu da sugestão.
> - **Dois ou mais:** quem constrói não é sugerido como revisor.
> - **Nada muda** no programa da revisão, na regra de auditor diferente do revisor, nem na escolha de quem já configurou.

---

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | REVISORES_ECONOMICOS |
| **Date** | 2026-12-31 |
| **Author** | build-agent (na execução autônoma até a release, pedida pelo mantenedor) |
| **DEFINE** | [DEFINE_REVISORES_ECONOMICOS.md](../features/DEFINE_REVISORES_ECONOMICOS.md) (11 ATs) |
| **DESIGN** | [DESIGN_REVISORES_ECONOMICOS.md](../features/DESIGN_REVISORES_ECONOMICOS.md) (1.1) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 14/14 (File Manifest) |
| **Files Created** | 2 novos e 12 alterados, fora os documentos e as evidências |
| **Lines of Code** | `diagnosticar.sh` 633; `test_f108_revisores_economicos.py` 297 |
| **Build Time** | 1 dia (2026-12-31) |
| **Tests Passing** | os 11 ATs; a suíte inteira está em Verification Results |
| **Agents Used** | 1 revisor de governança, 2 execuções do cenário da skill, em contexto novo; revisão externa pelo `codex`, com auditor `claude` |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| modelo do OpenRouter que estoura o tempo é cobrado | LM-010 | ✔ tratado | os 2 modelos sugeridos tiveram menos de 5% de falhas na medição |
| número com 11 dígitos num arquivo do pacote | LM-012 | ✔ tratado | nenhum nas evidências nem nas tabelas |
| arquivo novo fora do `MANIFEST.txt` | LM-037 | mordeu | a tabela `sdd/review/sugestoes.tsv` foi declarada, mas o teste novo não; o `publish-gate` da CI barrou o 1º envio em 2027-01-01, antes de publicar. Corrigido no `fa0a0e96` |
| versão da skill fixada em outros arquivos | LM-061 | ✔ tratado | `check-versions.py --base v2.79.0` verde |
| revisão "sem achados" que é rasa | LM-066 | N.A. | as rodadas 1 e 2 trouxeram achados, conferidos um a um |
| outra frente publica no meio | LM-081 | ✔ tratado | `origin/main` juntada antes da suíte e da última revisão |
| teste que varre o repositório inteiro | LM-100 | N.A. | o teste novo só lê a pasta da skill e um projeto temporário |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `auditor` `AGREE` `achado` `teste antes do conserto`
regra: Achado do revisor confirmado pelo auditor ainda pode estar errado: os dois leem só o diff, e o caminho pode terminar antes da linha citada. **Do instead:** escrever o teste do cenário do achado antes do conserto e ler por que ele falha; se o cenário nunca chega à linha, rebater com esse teste
evidencia: sdd/reviews/LEDGER_REVISAO_REVISORES_ECONOMICOS.md (R1 da rodada 2)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | testes dos ATs, vermelhos antes do código | (direct) | ✅ Complete | - | o AT-010 (não regressão) é verde antes, no código da `main` |
| 2 | tabelas de sugestão e de preço | (direct) | ✅ Complete | - | preços conferidos na lista pública em 2026-12-31 |
| 3 | `diagnosticar.sh` | (direct) | ✅ Complete | - | — |
| 4 | textos da skill, cenário, documentação | (direct) | ✅ Complete | - | — |
| 5 | as 4 sabotagens do DESIGN | (direct) | ✅ Complete | - | a do AT-005 passou calada na 1ª vez; o teste ganhou 2 casos |
| 6 | cenário `sem-nada-um-agente`, 2 vezes | 2 agentes de contexto novo | ✅ Complete | - | 2 aprovadas; as duas apontaram "uma outra IA", texto corrigido |
| 7 | achados da revisão externa | (direct) | ✅ Complete | - | ledger da revisão |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 14 arquivos, quase todos dependentes do mesmo programa e das mesmas frases |
| Recomendação | default — um autor só mantém iguais o script, a tabela e os textos |
| Decisão do usuário | [auto · de rotina] default, no "execute o pipeline autonomo até o release" (2026-12-31) |
| Refatorar | ligado; `da_mesma_empresa` saiu de dentro de `par_sugerido` quando o par alternativo passou a precisar dela |

---

## Drift detectado

nenhum

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f108_revisores_economicos.py` | 297 | (direct) | ✅ | novo: os 11 ATs |
| `sdd/review/sugestoes.tsv` | 7 | (direct) | ✅ | novo: o modelo medido de cada papel |
| `sdd/review/precos.tsv` | 12 | (direct) | ✅ | alterado: entra o gpt-6.1-sol; data nova nos outros 2 |
| `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh` | 633 | (direct) | ✅ | alterado: `--agente`, o par, a estimativa e o aviso |
| `tests/test_f28_revisores.py` | 621 | (direct) | ✅ | alterado: o que fixava o par e a estimativa antigos |
| `.agents/skills/sdd-configurar-revisores/SKILL.md` | 207 | (direct) | ✅ | alterado: versão 1.1.0 e o caminho novo |
| `.agents/skills/sdd-configurar-revisores/references/como-falar.md` | 143 | (direct) | ✅ | alterado: exemplos 1, 3 e 5, glossário |
| `.agents/skills/sdd-configurar-revisores/references/PASSO_A_PASSO.md` | 84 | (direct) | ✅ | alterado: US$ 5 com renovação mensal |
| `.agents/skills/sdd-configurar-revisores/evals/cases.json` | 41 | (direct) | ✅ | alterado: o cenário de um agente só |
| `.agents/skills/sdd-configurar-revisores/manifest.json` | 43 | (direct) | ✅ | alterado: caminhos e execuções |
| `docs/adversarial-review.md` | 381 | (direct) | ✅ | alterado: de onde vem o par |
| `docs/pt-BR/adversarial-review.md` | 353 | (direct) | ✅ | alterado: idem |
| `docs/pt-BR/guia-do-aluno.md` | 912 | (direct) | ✅ | alterado: o caminho de um agente só |
| `MANIFEST.txt` | 1235 | (direct) | ✅ | alterado: declara o arquivo novo |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Testes | Resultado |
|---|---|---|
| os 11 ATs, e os módulos da skill e da revisão | 173 | VERDE, no Verify Gate · `evidence/REVISORES_ECONOMICOS/GATE.log` |
| suíte inteira | 5.817 | 1 falha em 1.407 unidades, 18 pulados, no commit 901cc2a4 · `evidence/REVISORES_ECONOMICOS/SUITE.log`. A falha é a `test_python_resolver.Limpeza`, já conhecida: a guarda de `rm` da sessão do agente impede o teste de apagar um arquivo; no CI ela passa. Depois disso entraram só a `main` (F107 s3, sem arquivo em comum) e documentos |

**Status:** ✅ Pass, com a falha conhecida

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (c0b398d). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-31 · `sdd/bin/adversarial-review.sh`
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_REVISORES_ECONOMICOS.md`
**Proveniência:** revisor `codex`, auditor `claude`, os dois por assinatura; a configuração do computador não mudou. O valor em dólar que o
`claude` informa em cada rodada é o equivalente em preço de tabela: não há chave de API paga no ambiente.
**Revisão do DESIGN:** dispensável (2 arquivos novos, sem superfície de segurança no manifest).

| Rodada | Achados | Aplicados | Rebatidos |
|---|---|---|---|
| 1 | R1 (médio): o par recomendado, já gravado, ficava sem estimativa | R1 | — |
| 2 | R1 (médio) e N1 (médio, do auditor): com o codex, o par alternativo oferecia pagar pelo modelo dele | N1 | R1, com teste |
| 3 (versão final) | nenhum | — | — |

---

## Segurança

nenhum

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| o par alternativo não é sugerido quando um modelo dele é da empresa de um agente instalado | achado N1 da rodada 2 | DESIGN 1.1 |

---

## Decidi sozinho

| Decisão | Como desfazer |
|---|---|
| aplicar a lacuna da governança (AT-011, arredondamento e preço que falta) | tirar o AT-011 do DEFINE e o teste |
| auditor `claude` nas revisões desta frente, só pela flag, para não haver chamada paga | rodar a revisão sem `--auditor` |
| deixar o gemini fora do alcance do comando da revisão: a cobrança dele é desconhecida | rodar com o PATH normal |
| não avisar, no diagnóstico, quem já gravou o auditor eliminado | uma linha a mais no diagnóstico; é pergunta ao mantenedor |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (skill e tabelas do pacote)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o diagnóstico roda sem revisor configurado e com 1 agente disponível, the system **shall** sugerir esse agente como revisor e `openrouter:qwen/qwen3.7-plus` como auditor, e estimar só o custo do auditor | `evidence/REVISORES_ECONOMICOS/AT-001.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-001.log` |
| AT-002 | **When** o diagnóstico roda sem revisor configurado e sem agente disponível, the system **shall** sugerir `openrouter:openai/gpt-6.1-sol` como revisor e `openrouter:qwen/qwen3.7-plus` como auditor | `evidence/REVISORES_ECONOMICOS/AT-002.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-002.log` |
| AT-003 | **When** o diagnóstico roda sem revisor configurado, com 2 ou mais agentes disponíveis e o nome do agente que constrói, the system **shall** sugerir como revisor um agente diferente do que constrói, e como auditor outro agente diferente do revisor | `evidence/REVISORES_ECONOMICOS/AT-003.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-003.log` · sabotagem pega: `evidence/REVISORES_ECONOMICOS/AT-003.sabotagem.log` |
| AT-004 | **While** não há revisor configurado e o único agente disponível é o que constrói, the system **shall** imprimir um aviso com 2 pontos: a revisão pode repetir os pontos cegos da construção, e mudança de segurança fica sem 2º revisor; com revisores configurados, o aviso não sai | `evidence/REVISORES_ECONOMICOS/AT-004.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-004.log` |
| AT-005 | **If** a tabela de sugestões falta, está ilegível ou não traz um papel, **then** the system **shall** dizer que não há modelo sugerido e mandar atualizar o pacote, sem sugerir outro modelo no lugar | `evidence/REVISORES_ECONOMICOS/AT-005.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-005.log` · sabotagem pega: `evidence/REVISORES_ECONOMICOS/AT-005.sabotagem.log` |
| AT-006 | **If** o único agente é o codex, ou o codex está no par, **then** the system **shall** nunca juntar o codex e `openai/gpt-6.1-sol` no mesmo par sugerido | `evidence/REVISORES_ECONOMICOS/AT-006.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-006.log` · sabotagem pega: `evidence/REVISORES_ECONOMICOS/AT-006.sabotagem.log` |
| AT-007 | **When** há preço para o par sugerido, the system **shall** mostrar o custo de uma mudança comum e avisar que mudança muito grande pode passar de 10 vezes esse valor, sem a palavra "até" | `evidence/REVISORES_ECONOMICOS/AT-007.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-007.log` |
| AT-008 | O passo a passo da chave **shall** recomendar limite de US$ 5 com renovação mensal, e a pergunta do caminho **shall** pôr "a sua assinatura revisa, o OpenRouter audita" como primeira opção para quem tem um agente só | `evidence/REVISORES_ECONOMICOS/AT-008.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-008.log` |
| AT-009 | **If** o nome passado em `--agente` não é um agente da lista, **then** the system **shall** tratá-lo como "outro", sem erro e sem aviso de mesmo agente | `evidence/REVISORES_ECONOMICOS/AT-009.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-009.log` |
| AT-010 | The system **shall continue to** só ler no diagnóstico, recusar revisor e auditor iguais no `--gravar`, não mudar a escolha já gravada, nunca imprimir a chave e nunca chamar um modelo | `evidence/REVISORES_ECONOMICOS/AT-010.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-010.log` |
| AT-011 | **If** falta na tabela de preços, ou está ilegível, o preço de um modelo do OpenRouter que está no par sugerido, **then** the system **shall** dizer qual modelo está sem preço e não mostrar estimativa nenhuma; com todos os preços, **shall** contar em decimal exato e arredondar uma vez, no total, para o centavo mais próximo, com "menos de US$ 0,01" abaixo de um centavo | `evidence/REVISORES_ECONOMICOS/AT-011.antes.log` | true | `evidence/REVISORES_ECONOMICOS/AT-011.log` · sabotagem pega: `evidence/REVISORES_ECONOMICOS/AT-011.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/REVISORES_ECONOMICOS/GATE.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| estimativa só da auditoria, numa mudança comum | US$ 0,03 ± 25% | US$ 0,03 | ✅ |
| estimativa do par só pelo OpenRouter | US$ 0,23 ± 25% | US$ 0,22 | ✅ |
| chamadas de modelo nos testes | 0 | 0 | ✅ |

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

**If Complete:** `sdd-release` — a sugestão nova de revisores, com o OK do mantenedor antes do push
