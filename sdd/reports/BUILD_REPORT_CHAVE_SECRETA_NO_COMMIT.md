# BUILD REPORT: CHAVE_SECRETA_NO_COMMIT — F60, chave secreta barrada no commit e antes de publicar

> O commit e a publicação recusam chave secreta nos formatos da ficha S11 (entre eles `sb_secret_` e `service_role`),
> aceitam a chave pública (`anon` e `sb_publishable_`), nunca mostram o valor e apontam o roteiro de troca.
> `sdd-higiene-dado` 1.3.0, `sdd-seguranca` 1.9.0 e `sdd-release` 2.33.0.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SECRETA_NO_COMMIT |
| **Date** | 2026-12-16 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_CHAVE_SECRETA_NO_COMMIT.md](../features/DEFINE_CHAVE_SECRETA_NO_COMMIT.md) |
| **DESIGN** | [DESIGN_CHAVE_SECRETA_NO_COMMIT.md](../features/DESIGN_CHAVE_SECRETA_NO_COMMIT.md) |
| **Status** | Blocked |

O código está pronto e os 10 critérios passam. O bloqueio é o Verify Gate: exit 2 nesta máquina, por 1 erro em 4278
testes, num teste que esta frente não altera (ver Blockers).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 25/25 |
| **Files Created** | 2 (`tests/test_f60_chave_secreta.py`, `TROCA_DE_CHAVE.md`), mais 23 alterados do manifest e 12 testes de regressão |
| **Lines of Code** | cerca de 3600 inserções em 73 arquivos, com documentos e evidências |
| **Build Time** | 1 sessão (2026-12-16) |
| **Tests Passing** | 48/48 da frente; suíte inteira: 4278 rodados, 1 erro, 11 pulados |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `sdd/hooks/pre-commit` | LM-001 | ✔ tratado | os testes fazem commit de verdade, com chave secreta e com chave pública |
| `tests/test_f60_chave_secreta.py` | LM-002 | ✔ tratado | AT-001 a AT-009 vermelhos antes do código, com log; 5 sabotagens pegas |
| `tests/test_f60_chave_secreta.py` | LM-012 | ✔ tratado | nenhum número de 11 dígitos nem hash inteiro gravado |
| `tests/test_f60_chave_secreta.py` | LM-014, LM-015 | ✔ tratado | `encoding="utf-8"` em todo `subprocess` |
| evidências e testes | LM-020 | ✔ tratado | chaves montadas em execução; mordeu duas vezes no caminho (Issues 2 e 3) e foi corrigido |
| contrato em prosa | LM-026 | N.A. | nenhum contrato do tipo "não exigir X" |
| `MANIFEST.txt` | LM-037 | ✔ tratado | os dois arquivos novos registrados |
| `sdd/hooks/pre-commit` | LM-059 | ✔ tratado | nenhuma busca por emoji |
| `pre-commit.sh` e `segredos.py` | LM-069 | ✔ tratado | um ponto de saída só para a máscara; o nome do arquivo também passa por ela |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `segredos.py` `tail`
regra: trava encadeada em `| tail` ou `| grep` perde o exit code, e o commit sai com a trava vermelha. **Do instead:** rodar a trava sozinha, guardar o `$?` e só então commitar.
evidencia: sdd/reviews/LEDGER_REVISAO_CHAVE_SECRETA_NO_COMMIT.md (linha `sem resultado`, rodada 3); BUILD_REPORT_CHAVE_SECRETA_NO_COMMIT.md, Issue 3
ficha: —
mordeu_antes: —
>>>
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sabotagem.sh` `evidence`
regra: a sabotagem que tira a máscara faz o teste imprimir o valor, e o log de evidência grava a chave por extenso. **Do instead:** a mensagem de falha do teste nunca imprime a saída bruta; rode `--segredos` antes de commitar a evidência.
evidencia: evidence/CHAVE_SECRETA_NO_COMMIT/AT-006.sabotagem.log (refeito sem o valor); BUILD_REPORT_CHAVE_SECRETA_NO_COMMIT.md, Issue 2
ficha: —
mordeu_antes: LM-020
>>>
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sdd/hooks/pre-commit` `pre-commit.sh`
regra: script antigo ignora argumento que não conhece e sai 0, que quem chama lê como "sim". **Do instead:** antes de usar um modo novo, confirme que a cópia instalada o conhece; se não, mantenha a recusa e avise.
evidencia: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R2.antes.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `tests/test_f60_chave_secreta.py`: AT-001 a AT-010; nasce vermelho | (direct) | ✅ Complete | - | - |
| 2 | `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md`: expressão S11 e o "confira" | (direct) | ✅ Complete | - | - |
| 3 | `.agents/skills/sdd-seguranca/references/TROCA_DE_CHAVE.md`: o roteiro | (direct) | ✅ Complete | - | - |
| 4 | `.agents/skills/sdd-seguranca/references/INCIDENTE.md`: aponta o roteiro no passo 1 | (direct) | ✅ Complete | - | - |
| 5 | `.agents/skills/sdd-seguranca/SKILL.md`: cita o roteiro; versão | (direct) | ✅ Complete | - | - |
| 6 | `.agents/skills/sdd-seguranca/manifest.json`: núcleo com o roteiro | (direct) | ✅ Complete | - | - |
| 7 | `.agents/skills/sdd-release/scripts/segredos.py`: cópia da S11, tipos, chave pública, mensagem | (direct) | ✅ Complete | - | - |
| 8 | `.agents/skills/sdd-release/SKILL.md`: item 10 roda `--segredos`; versão | (direct) | ✅ Complete | - | - |
| 9 | `.agents/skills/sdd-release/references/seguranca.md`: tabela de saídas do `--segredos` | (direct) | ✅ Complete | - | - |
| 10 | `.agents/skills/sdd-higiene-dado/scripts/pre-commit.sh`: busca por chave e `--so-chaves` | (direct) | ✅ Complete | - | - |
| 11 | `.agents/skills/sdd-higiene-dado/scripts/alarme.sh`: aviso de cópia antiga; texto do `desinstalar` | (direct) | ✅ Complete | - | - |
| 12 | `.agents/skills/sdd-higiene-dado/SKILL.md`: o que o alarme recusa; versão | (direct) | ✅ Complete | - | - |
| 13 | `.agents/skills/sdd-higiene-dado/references/COMO_FUNCIONA.md`: a busca por chave e a dispensa | (direct) | ✅ Complete | - | - |
| 14 | `.agents/skills/sdd-higiene-dado/CHANGELOG.md`: registro | (direct) | ✅ Complete | - | - |
| 15 | `sdd/hooks/pre-commit`: chama a busca sempre; H3 e gitleaks | (direct) | ✅ Complete | - | - |
| 16 | `docs/hooks.md`: a regra nova, em inglês | (direct) | ✅ Complete | - | - |
| 17 | `docs/pt-BR/hooks.md`: a regra nova, em português | (direct) | ✅ Complete | - | - |
| 18 | `MANIFEST.txt`: os dois arquivos novos | (direct) | ✅ Complete | - | - |
| 19 | `sdd/bin/seguranca-varredura.sh`: o exemplo `<motivo>` não vale como dispensa, como no `segredos.py` | (direct) | ✅ Complete | - | - |
| 20 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md`: versão | (direct) | ✅ Complete | - | - |
| 21 | `.agents/skills/sdd-higiene-dado/manifest.json`: versão | (direct) | ✅ Complete | - | - |
| 22 | `.agents/skills/sdd-higiene-dado/evals/cases.json`: versão | (direct) | ✅ Complete | - | - |
| 23 | `docs/security.md`: o que a S11 reconhece, em inglês | (direct) | ✅ Complete | - | - |
| 24 | `docs/pt-BR/security.md`: o que a S11 reconhece, em português | (direct) | ✅ Complete | - | - |
| 25 | `sdd/bin/seguranca-app.sh`: o relatório continua dizendo "chave de serviço do banco" | (direct) | ✅ Complete | - | - |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 25 arquivos acoplados: a mesma expressão mora no catálogo, no `segredos.py` e no alarme, conferida por teste |
| Recomendação | default — um autor mantém as cópias iguais |
| Decisão do usuário | pipeline autônomo pedido pelo Roberto, 2026-12-16; o modo default foi escolhido pelo agente, como opção recomendada |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | File Manifest | de 18 para 25 arquivos (versões, documentos de segurança, varredura e app de segurança) | revisar a spec | itens 19 a 25 no DESIGN |
| 2 | `sdd/hooks/pre-commit` | o gitleaks roda sem `--redact`, porque a dispensa precisa do arquivo e da linha; o valor não é impresso | desvio aprovado | AT-004 e AT-006 |
| 3 | 11 testes de versão e `tests/test_gerar_starter.py` | fora do manifest: versão nova das skills e endereço do roteiro no starter | desvio aprovado | verdes na suíte |
| 4 | `pre-commit.sh` e `sdd/hooks/pre-commit` | correções das 4 rodadas da revisão | desvio aprovado | DESIGN 1.6 e ledger da revisão |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f60_chave_secreta.py` | 653 | (direct) | ✅ | 48 testes, AT-001 a AT-010 |
| `.agents/skills/sdd-seguranca/references/TROCA_DE_CHAVE.md` | 61 | (direct) | ✅ | roteiro geral, com o Supabase detalhado |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

```text
N/A - não configurado
```

**Status:** ⏭️ Skipped

### Testes

```text
Frente, código final: 48 testes — OK
Suíte inteira (antes da rodada 4 da revisão): Ran 4278 tests — FAILED (errors=1, skipped=11)
ERROR: test_calco_velho_sai_e_o_novo_fica (test_python_resolver.Limpeza) — passou de 120 s
check-versions --base origin/main: VERDE
```

**Status:** ❌ 1 erro, fora do que esta frente altera (ver Blockers)

Alarme em Linux com mawk (Ubuntu 20.04 e Debian 12): o alarme inteiro foi conferido antes das correções da revisão. No
código final, só a máscara (`--mascarar`) foi repetida, no Debian 12 com mawk: igual à do Mac, sem parte da chave à mostra.
O AT-004 rodou com o gitleaks real (8.30.1) e com o substituto.
Windows e Linux com a versão final: ainda não conferidos; ficam para o CI, depois do envio.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (4835952). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** plan-review (2 rodadas) e delivery-review (3 rodadas completas e a 4ª sem auditor) · 2026-12-16 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** rodada 4: aprovado pelos dois revisores, com 2 achados leves; o auditor passou do teto de tempo (exit 67), então a rodada não vale como revisão completa
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CHAVE_SECRETA_NO_COMMIT.md`
**Proveniência:** o revisor padrão, Codex, estava sem crédito (exit 67) e foi trocado por `openrouter:deepseek/deepseek-v4-pro`; auditor `openrouter:qwen/qwen3.7-plus`; segundo revisor `claude` nas 4 rodadas do código. Custo: cerca de US$ 12,68.

As 2 correções da rodada 4 entraram **depois** dela: a versão final do código não tem revisão externa completa, e a
nova rodada foi dispensada. Linha para o ledger da release:

```yaml
review_externo: "dispensado — decisão do Roberto em 2026-12-16: na rodada 4 os dois revisores aprovaram, o auditor passou do teto de tempo (exit 67) e, depois dela, só entraram as 2 correções leves que ela pediu, com testes vermelhos antes e verdes depois (de3186b9)"
```

| Rodada | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D1 | N1: sdd/features/DESIGN_CHAVE_SECRETA_NO_COMMIT.md, Decision 4: a H3 busca a forma em base64 do papel anon | HIGH | APLICADA | `EXTERNAL_REVIEW_20261216-144157`; detalhe no ledger |
| D2 | N1: a forma procurada inclui as aspas do valor, então só casa com um campo cujo valor inteiro é service_role | MED | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261216-144532`; detalhe no ledger |
| 1 | R1@deepseek-v4-pro: o hook mascara o nome antes de comparar com a saída da busca | MED | APLICADA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 1 | R2@deepseek-v4-pro: o \s* da expressão já consome os espaços e o limpa_motivo faz strip: motivo com 4 espaços antes de <motivo> é recusado | LOW | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 1 | R3@deepseek-v4-pro: a recusa do <motivo> já existia no segredos.py, linha 270, fora do diff | MED | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 1 | R1@claude: teste: tests/test_f60_chave_secreta.py::AT004Gitleaks::test_at004_chave_no_nome_do_arquivo_nao_sai_inteira | MED | APLICADA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 1 | R2@claude: o instalar carimba na cópia a versão do SKILL.md (alarme.sh, VERSAO e o echo "# versão:") | MED | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 1 | R3@claude: sem o roteiro no projeto, a mensagem traz o endereço dele no GitHub | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 1 | R4@claude: os 41 métodos passaram a test_at0NN_* | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 1 | R5@claude: o motivo conta letras, não bytes | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-151924`; detalhe no ledger |
| 2 | R1@deepseek-v4-pro: o limite de 10 chaves por arquivo saiu: cada chave aparece com a sua linha, como pede o AT-001 | MED | APLICADA | `EXTERNAL_REVIEW_20261216-171349`; detalhe no ledger |
| 2 | R2@deepseek-v4-pro: a função existe fora do diff: sdd/bin/seguranca-app.sh:792, def papel(chave) | HIGH | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261216-171349`; detalhe no ledger |
| 2 | R1@claude: o hook só consulta a dispensa no script que conhece os modos | MED | APLICADA | `EXTERNAL_REVIEW_20261216-171349`; detalhe no ledger |
| 2 | R2@claude: sem o script, ou com o antigo, o hook mascara só a chave e mantém o resto do caminho | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-171349`; detalhe no ledger |
| 2 | N1: binascii.Error é subclasse de ValueError (issubclass devolve True no Python 3.9), então o except de segredos.py, chave_publica, já trata o base64 inválido | HIGH | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261216-171349`; detalhe no ledger |
| 3 | R1@claude: a recusa pelo nome do arquivo também passa pela máscara | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-172937`; detalhe no ledger |
| 3 | R2@claude: arquivo recusado pelo nome também tem a chave apontada, com linha, tipo e roteiro | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-172937`; detalhe no ledger |
| 3 | N1: o mesmo N1 da rodada 2: binascii.Error é subclasse de ValueError (issubclass devolve True no Python 3.9), então o except já o trata | MED | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261216-172937`; detalhe no ledger |
| 4 | R1@claude: a máscara da forma SERVICE_ROLE…=eyJ… deixava o miolo e a assinatura à mostra | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-190358`; detalhe no ledger |
| 4 | R2@claude: a máscara de reserva apagava pasta com nome parecido com chave | LOW | APLICADA | `EXTERNAL_REVIEW_20261216-190358`; detalhe no ledger |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define registrou N.A.: verificação local, sem login, rota pública, banco, upload nem chamada paga |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | no starter, o endereço do roteiro saía quebrado, porque o gerador reescreve os caminhos das skills | endereço montado em duas partes; `tests/test_gerar_starter.py` confere | 1 volta do gate |
| 2 | o log da sabotagem do AT-006 gravou chaves falsas por extenso num commit local; parte pode ter ido ao revisor externo | commit desfeito, log refeito sem o valor | pequeno |
| 3 | o commit local `089548f8` gravou uma senha inventada por extenso, porque a trava foi lida por `tail`, que esconde o exit; a revisão começou e foi parada | senha montada em execução; commits locais juntados com o OK do Roberto; `--segredos` sai 0 | pequeno |

Nenhuma chave real foi usada nem gravada.

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| os 4 itens de "Drift detectado" | lá descritos | nenhum critério mudou |

---

## Blockers

| Blocker | Required Action | Owner |
|---------|-----------------|-------|
| Verify Gate exit 2: `test_calco_velho_sai_e_o_novo_fica` trava nesta máquina sob o Claude Code, porque uma proteção local do comando `rm` entra no PATH e chama a si mesma dentro do teste. O teste e os arquivos do resolvedor do Python são iguais aos da `origin/main`. Roberto rodou a classe do teste num terminal comum em 2026-12-16: OK | rodar o gate inteiro, na versão final, num terminal comum, fora do Claude Code; exige exit 0 | Roberto |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (o próprio pacote: scripts, skills e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 5 sabotagens.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** uma linha adicionada ao commit contém uma chave de qualquer formato da lista, solta ou em variável, the alarme **shall** recusar o commit (exit 1) e mostrar arquivo, linha e tipo, uma vez por achado, com `sdd.higieneDado` ligado ou desligado | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-001.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-001.log` · `evidence/CHAVE_SECRETA_NO_COMMIT/AT-001.sabotagem.log` |
| AT-002 | **While** o alarme está desligado ou foi pulado, the publicação **shall** bloquear (exit 2) cada formato da lista, no diff, em arquivo novo e num commit já feito da frente, mesmo que outro commit tenha tirado a chave, nos modos completo e iniciante da `sdd-release` | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-002.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-002.log` · `evidence/CHAVE_SECRETA_NO_COMMIT/AT-002.sabotagem.log` |
| AT-003 | **If** o conteúdo só tem chave pública (`anon` ou `sb_publishable_`), solta, em variável `…ANON_KEY` ou em variável `…API_KEY`, **then** the alarme e a publicação **shall** sair 0 | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-003.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-003.log` |
| AT-004 | **Where** o gitleaks está instalado e o projeto não tem `.gitleaks.toml`, the dispatcher **shall** recusar `sb_secret_` e `service_role` e aceitar `anon` e `sb_publishable_` | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-004.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-004.log` |
| AT-005 | **When** a linha da chave, ou a de cima, tem `sdd-seguranca: aceito S11 — <motivo>`, the alarme, o dispatcher (com gitleaks) e a publicação **shall** liberar só aquela linha; sem motivo, ou com a dispensa em outra linha, a recusa continua | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-005.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-005.log` · `evidence/CHAVE_SECRETA_NO_COMMIT/AT-005.sabotagem.log` |
| AT-006 | **If** uma chave é recusada ou liberada, **then** the saída do alarme, do dispatcher e da publicação **shall** não conter o valor dela, só o tipo e a máscara com no máximo os 4 últimos caracteres | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-006.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-006.log` · `evidence/CHAVE_SECRETA_NO_COMMIT/AT-006.sabotagem.log` |
| AT-007 | **If** o computador não tem Python nem gitleaks, ou o alarme roda copiado em `.git/hooks` sem achar o catálogo, **then** the alarme **shall** recusar os mesmos formatos da AT-001; se a cópia em `.git/hooks` é de versão anterior, o `alarme.sh verificar` diz isso e o comando que atualiza | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-007.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-007.log` |
| AT-008 | The expressão do `segredos.py` **shall** ser igual à da ficha S11, a do alarme **shall** ser a tradução mecânica dela para o `awk`, e cada formato da tabela "A lista" **shall** ser recusado por ela; uma cópia alterada reprova o teste | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-008.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-008.log` · `evidence/CHAVE_SECRETA_NO_COMMIT/AT-008.sabotagem.log` |
| AT-009 | **When** uma chave é recusada, the mensagem do alarme e a da publicação **shall** apontar o roteiro de troca, e o roteiro **shall** trazer, nesta ordem, revogar ou trocar, atualizar a variável, publicar de novo e conferir que a antiga parou, com uma seção para a `sb_secret_` e outra para a `service_role`, que avisa que desligá-la desliga também a `anon` | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-009.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-009.log` |
| AT-010 | The alarme e a publicação **shall continue to** recusar CPF, CNPJ, `.env`, certificado e planilha como hoje (só com `sdd.higieneDado` ligado), aceitar classe CSS que começa por `sk-` sem dígito e cabeçalho PEM sem corpo, e aceitar o commit que só remove uma chave | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-010.antes.log` | true | `evidence/CHAVE_SECRETA_NO_COMMIT/AT-010.log` |

As sabotagens rodaram antes das correções da revisão; os `AT-nnn.log` são do código final.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 2 (4278 testes, 1 erro, 11 pulados, antes da rodada 4 da revisão) · `evidence/CHAVE_SECRETA_NO_COMMIT/GATE.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| desempenho | N.A. (sem banco) | - | N.A. |

---

## Final Status

### Overall: ❌ BLOCKED

**Completion Checklist:**

- [x] All tasks from manifest completed
- [ ] All verification checks pass
- [ ] All tests pass
- [ ] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [ ] Pronto para a `sdd-release`

---

## Next Step

**If Blocked:** resolver o bloqueio acima; com o gate em exit 0, seguir para a `sdd-release`.
