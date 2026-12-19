# BUILD REPORT: HOTFIX_REPORT_LINT_ARQUIVO (F82)

> O `report-lint.py` procura também na família arquivada em `sdd/archive/{F}/` (e na pasta do nome sem o sufixo
> `_S<n>`): DEFINE, DESIGN e avaliação. A release seguinte de uma feature já arquivada deixa de reprovar sem dispensa.
> Origem: issue #50, patch de @pauloferreiracontabil, reimplementado aqui com a ordem de procura corrigida pela revisão externa.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_REPORT_LINT_ARQUIVO |
| **Date** | 2026-12-19 |
| **Author** | build-agent (sdd-drive) |
| **DEFINE** | [DEFINE_HOTFIX_REPORT_LINT_ARQUIVO.md](../features/DEFINE_HOTFIX_REPORT_LINT_ARQUIVO.md) |
| **DESIGN** | [DESIGN_HOTFIX_REPORT_LINT_ARQUIVO.md](../features/DESIGN_HOTFIX_REPORT_LINT_ARQUIVO.md) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 3/3 do drive, mais 2 correções da revisão externa |
| **Files Created** | 1 (`tests/test_report_lint_arquivo.py`) |
| **Tests Passing** | Verify Gate exit 0 (rodada 3 do drive); 13 testes novos; suíte inteira 4411 testes |
| **Agents Used** | 6 (revisor de governança, 3 executores do drive, avaliador, 2º revisor da revisão externa) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| arquivo novo no pacote | LM-037 | ✔ tratado | `tests/test_report_lint_arquivo.py` no `MANIFEST.txt`; `publish-gate` verde |
| `discover` sem módulo | LM-058 | ✔ tratado | `test -f tests/test_report_lint_arquivo.py` no começo do gate |
| asserção sem vermelho antes | LM-002 | ✔ tratado | os logs `AT-00n.antes.log` rodam os testes contra o `report-lint.py` do main; 6 sabotagens em `SABOTAGENS.log` |
| cópia do pacote sem `sdd/archive/` | LM-006, LM-050 | ✔ tratado | o teste dos 3 casos reais pula só quando `sdd/archive/` não existe |
| conferir só a existência do arquivo criado pelo teste | LM-073 | ✔ tratado | as asserções conferem o exit e a classe da violação |
| versão de skill fixada em teste | LM-061 | N.A. | nenhuma skill muda; a versão do pacote vem da tag |
| `export-ignore` | LM-045 | N.A. | nenhuma regra do `.gitattributes` muda |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `test_python_resolver` `rm-guard` `Verify Gate local` `sdd-drive verificar`
regra: Rodada de dentro de uma sessão do Claude Code, a suíte inteira tem 1 falha de ambiente: `test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica`. O PATH da sessão começa com a guarda de `rm`, o teste copia essa guarda para o PATH reduzido dele, e ela chama a si mesma. Na F82 isso custou 1 rodada do drive. **Do instead:** antes de chamar `sdd-drive.sh verificar`, rode a suíte fora do drive; se a única falha for essa, rode o `verificar` com a guarda fora do PATH (com o OK do dono) ou num terminal sem ela.
evidencia: sdd/reports/evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r1.log
ficha: —
mordeu_antes: F81 (registrada como aviso conhecido no BUILD_REPORT dela)
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 3 arquivos (1 novo), 1 camada |
| Recomendação | sdd-drive, um executor fresco por tarefa |
| Decisão do usuário | o pedido da frente mandou seguir Define → Drive → revisão → release sem parar (Roberto, 2026-12-19) |
| Refatorar | ligado (padrão) |

Revisão do DESIGN: dispensável (`review-design` saiu 1: 1 arquivo novo de teste, sem superfície de segurança).

---

## Drift detectado

A revisão externa mudou a ordem de procura do patch da issue duas vezes (DESIGN Decision 1, v1.1 e v1.2). No patch, o
nome exato era procurado em todas as pastas antes do nome base. Agora a busca vai pasta por pasta, a de trabalho
primeiro, e em cada uma tenta o nome exato e depois o base. No DEFINE, o glob aberto `DEFINE_{base}*.md` só entra se
nenhum dos dois existir em pasta nenhuma. O AT-003 do DEFINE foi reescrito (v1.1) para dizer o que o lint faz com o
DEFINE de outra feature.

---

## Files Created

`tests/test_report_lint_arquivo.py` (13 testes). Alterados: `sdd/bin/report-lint.py` e `MANIFEST.txt`.

---

## Raio dos 13 scripts

Nenhum dos 13 scripts quebra uma segunda release de feature arquivada; nenhum muda nesta frente. Detalhe com a linha
citada em `## Raio` do DESIGN; o Verify Gate confere as 13 linhas.

| Script | Por que não quebra |
|--------|--------------------|
| `adversarial-review.sh` | lê os documentos da feature só como contexto do revisor; sem eles, avisa e revisa |
| `avaliador-guard.sh` | só conta documento não rastreado; o arquivamento é `git mv`, rastreado |
| `cartao.sh` | cartão de retomada, só leitura; a release não o chama |
| `contexto-lint.sh` | as pastas só aparecem num aviso de `superficies:` |
| `custo-feature.sh` | ledger ausente não é erro; a 2ª release grava ledger novo em `sdd/reviews/` |
| `docs-extract-decisions.sh` | índice regenerável dos DESIGNs; não roda na release |
| `eval-revisores.sh` | métrica dos revisores; fora da release |
| `investigacao-lint.sh` | recebe o caminho; `sdd/features` só no comentário |
| `ledger-revisao-lint.sh` | recebe o caminho; `sdd/reviews` só no comentário |
| `sdd-drive.sh` | recebe o caminho do DEFINE; mudança em `sdd/archive/` conta como código (lado conservador) |
| `sdd-fluxo.sh` | procura o DESIGN ao lado do DEFINE recebido, o que vale no arquivo |
| `docs-varredura.py` | usa o `export-ignore`, que já cobre `sdd/archive/` |
| `kb-dominios.py` | acha a raiz pela pasta acima de `sdd/features/` ou pelo diretório corrente |

---

## Verification Results

### Lint e tipos

lint: slot vazio

### Testes

- Verify Gate do DEFINE, rodado pelo `sdd-drive.sh`:
  - rodada 1 vermelha por ambiente: `test_python_resolver.Limpeza` com a guarda de `rm` do Claude Code no PATH (`evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r1.log`);
  - rodada 2 vermelha no `check-versions`: o origin/main tinha recebido a v2.62.1 da F81 durante a suíte (`DRIVE-gate-r2.log`);
  - rodada 3 exit 0, com a guarda fora do PATH por autorização do Roberto: 4411 testes, 11 pulados (`DRIVE-gate-r3.log`);
  - rodada 3 refeita depois do merge do origin/main (04ff6b8e, só CHANGELOG da sdd-kb): exit 0, 4411 testes, 11 pulados (`DRIVE-gate-r4.log`);
  - e de novo depois do merge do fechamento da F81 (3a805e4d, só documentos): exit 0, 4411 testes, 11 pulados (`DRIVE-gate-r5.log`).
- A falha do resolvedor aparece igual numa cópia limpa do origin/main, e o módulo passa sem a guarda no PATH; o CI do GitHub roda a mesma suíte verde.
- Testes do report-lint: 99 OK (`AVAL-testes-report-lint.log`).
- Depois do último merge do origin/main (só o CHANGELOG da sdd-kb): `check-versions` verde e a revisão externa ainda confere.

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente

### Duplicação

- não medido: jscpd ausente

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_HOTFIX_REPORT_LINT_ARQUIVO.md` (3 rodadas; a última, com DEFINE e DESIGN, sem achados)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| R1 (rodada 1) | DEFINE e DESIGN arquivados de nome exato passavam na frente do base vivo em `sdd/features/` | HIGH | APLICADA | `test_define_da_pasta_de_trabalho_vem_antes_do_arquivado`, `test_design_da_pasta_de_trabalho_vem_antes_do_arquivado` |
| R1@claude (rodada 2) | o DEFINE de outra fatia em `sdd/features/` passava na frente do exato arquivado | MED | APLICADA | `test_define_exato_arquivado_vem_antes_da_fatia_irma` |

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution |
|---|-------|------------|
| 1 | os 3 executores registraram `CONTAMINAÇÃO: sim`: viram de fundo a mensagem da frente; trabalharam pelos arquivos | registrado; o avaliador rodou sem contaminação |
| 2 | o executor do teste notou que o AT-003 dizia "recusar o recibo", e o lint trata o DEFINE alheio como ausente | DEFINE v1.1, commit próprio |
| 3 | revisão externa, rodadas 1 e 2: ordem de procura do DEFINE e do DESIGN | DESIGN v1.1 e v1.2, 3 testes novos, sabotagens refeitas |
| 4 | gate local vermelho pela guarda de `rm` do Claude Code | rodada 3 com a guarda fora do PATH, autorizada pelo Roberto |
| 5 | o origin/main andou duas vezes (F81 e o CHANGELOG da sdd-kb) | merge na branch e reconferência |

---

## Falta

- **Limitação conhecida, decisão do DEFINE:** a prova de existência da avaliação é só pelo nome do arquivo. A avaliação arquivada da release anterior vale para a release nova da mesma feature, como já acontece com as avaliações que ficam em `sdd/reviews/`. Esta frente não muda a regra.
- Relatórios de fatia com sufixo minúsculo `_s<n>` (F36 s2, F41 s2 a s4) continuam reprovando por outra regra, a da pasta de evidência, igual ao main. Fora do escopo (avaliador, observação).
- O sdd-starter e o repositório Wordpress recebem a correção depois, a partir da versão publicada (fora do escopo).

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** contagem impossível (sem `sdd/config.yaml` neste repositório); por isso o avaliador rodou
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** PASS · ciclos: 1 · achados: 1 de processo (o main andou; resolvido com o merge), 1 observação · `AVALIACAO_HOTFIX_REPORT_LINT_ARQUIVO_20261219-1616.md`

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o report-lint confere um BUILD_REPORT da feature `F` cuja avaliação `AVALIACAO_F_<AAAAMMDD-HHMM>.md` está só em `sdd/archive/F/` (ou em `sdd/archive/<base>/`, para `F` = `<base>_S<n>`), the system **shall** aceitá-la como prova de existência e como evidência citada (na tabela e no veredito, inclusive citada pelo caminho `sdd/reviews/<nome>`) e sair 0 | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-001.antes.log` | true | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-001.log` · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/SABOTAGENS.log` |
| AT-002 | **When** o DEFINE ou o DESIGN da feature `F` está só em `sdd/archive/F/` (ou em `sdd/archive/<base>/`), the system **shall** ler dele o `kind` do Verify Gate (recibo humano aceito só com `manual-ux`), os ATs e a contagem de camadas, como leria em `sdd/features/` | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-002.antes.log` | true | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-002.log` · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/SABOTAGENS.log` |
| AT-003 | **If** a avaliação ou o DEFINE com o nome da feature `F` está só na pasta arquivada de outra feature (`sdd/archive/OUTRA/`), **then** the system **shall** ignorá-lo: sair 1 com `[avaliação ausente]`, com a mensagem mandando gravar em `sdd/reviews/` (e, para o DEFINE, tratar o recibo humano como sem DEFINE localizável, com o aviso de hoje, sem ler o `kind` do DEFINE alheio) | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-003.antes.log` (contra a busca em qualquer pasta do arquivo, a alternativa rejeitada; no main o AT já valia) | true | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-003.log` · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/SABOTAGENS.log` |
| AT-004 | **When** o report-lint roda sobre `sdd/archive/<F>/BUILD_REPORT_<F>.md` para `UPGRADE_PROJETO_ATRASADO`, `AVISO_ASSINATURA_CODIGO_FONTE` e `CHAVE_SEM_ECO_E_TESTES_DE_DATA`, the system **shall** sair 0 nas 3 | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-004.antes.log` | true | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-004.log` · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AVAL-at004.log` |
| AT-005 | **The system shall continue to** reprovar o BUILD_REPORT sem avaliação em nenhuma das pastas da feature (`[avaliação ausente]`, exit 1) e passar, sem mudar o que conferem, os testes existentes do report-lint (`test_report_lint*.py`, `test_f30_report_lint.py`) e a suíte inteira | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-005.antes.log` | true | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-005.log` · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r3.log` |
| AT-006 | The system **shall** ter, no `## Raio` do DESIGN, cada um dos 13 scripts (`adversarial-review.sh`, `avaliador-guard.sh`, `cartao.sh`, `contexto-lint.sh`, `custo-feature.sh`, `docs-extract-decisions.sh`, `eval-revisores.sh`, `investigacao-lint.sh`, `ledger-revisao-lint.sh`, `sdd-drive.sh`, `sdd-fluxo.sh`, `docs-varredura.py`, `kb-dominios.py`) com o veredito e o motivo; um que quebre a 2ª release entra no build com teste | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-006.antes.log` | true | `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AT-006.log` · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/AVAL-at006-raio.log` · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r3.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r5.log`

---

## Final Status

### Overall: ✅ COMPLETE

Pronto para a `sdd-release`.

---

## Next Step

`sdd-release` (report-lint procura também na família arquivada; issue #50)
