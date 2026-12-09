# BUILD REPORT: ASSINATURA_SKILLS, assinatura das Releases do sdd-open e do Starter

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS (F51) |
| **Date** | 2026-12-09 |
| **DEFINE** | [DEFINE_ASSINATURA_SKILLS.md](../features/DEFINE_ASSINATURA_SKILLS.md) |
| **DESIGN** | [DESIGN_ASSINATURA_SKILLS.md](../features/DESIGN_ASSINATURA_SKILLS.md) |
| **Status** | Complete |

---

## Summary

Toda Release do `sdd-open` e do Starter gerado passa a sair com um atestado de proveniência (Sigstore, sem chave
guardada) que cobre cada arquivo do `SHA256SUMS.txt`, criado antes da Release:

- **Workflows:** `actions/attest-build-provenance` (pino de commit, v4.2.2) com `subject-checksums:
  dist/SHA256SUMS.txt`, num passo anterior ao da Release; o bundle sobe como `atestado.sigstore.json`. Permissões
  `id-token: write` e `attestations: write` só no job que publica (no Starter, o topo ficou `contents: read`).
- **Notas da Release:** `scripts/starter/raiz/scripts/notas-assinatura.py` gera, do `SHA256SUMS.txt`, 1 comando por
  arquivo, a resposta esperada, os 3 falsos alarmes em 1 linha e o link para o README; o `gh release create` e a
  `softprops` põem essas notas antes das automáticas.
- **`upgrade`:** `bin/lib/assinatura.sh` baixa o `.tar.gz` e o atestado da Release da versão do pacote, confere com
  `gh attestation verify --bundle --signer-workflow` e compara cada arquivo instalável com a pasta. Reprovou ou difere:
  para antes de escrever, exit `2`. Não deu para conferir (sem `gh`, `gh` antigo, sem rede, versão sem Release): avisa
  em 1 linha com o conserto e segue. O registro ganha a linha `assinatura: conferida | não conferida (<motivo>)`.
- **Texto do aluno:** a seção "🔏 Conferir a assinatura" aprovada na UX review, literal, no README do Starter e nos 2
  do `sdd-open` (PT e EN); `upgrade.md` (PT e EN) e o guia do aluno com o comportamento e o link.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| as do DESIGN (`## Landmines aplicáveis`) | LM-006, LM-012, LM-031, LM-037, LM-050, LM-070, LM-073 | ✔ tratado | pacote sem `.git` nos testes, pino sem 11 dígitos, suítes em série, MANIFEST commitado antes do gate, suíte inteira no checkout, sem edição com suíte rodando, AT-004 confere a linha que só o código novo escreve |
| `notas-assinatura.py` (script novo com `main`) | — | ✔ tratado | a guarda F16W2 (saída UTF-8 e `\n`) faltava; a suíte inteira pegou (`test_f16w2_saida`), corrigido em `7bdf32d` |

---

## Candidatos ao playbook

- **Registro com cabeçalho de tamanho fixo:** um teste antigo lia o `sdd/open-instalado.txt` pulando 3 linhas; a
  linha `assinatura:` quebrou o teste (o código lê por regex e não quebrou). Ler o registro sempre pelas linhas de
  impressão (`^[0-9a-f]{64}  `), nunca por posição.
- **"Saída" em critério de aceite é ambígua:** o revisor externo leu "a saída de cada falso alarme" como o texto do
  `gh`; no pedido era "o jeito de sair". Em AT, escrever "o que fazer" ou "a mensagem impressa", nunca "a saída".

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 3 workflows, 1 biblioteca bash nova, 1 gerador Python, 3 READMEs, 3 docs, 2 testes alterados, 1 teste novo |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo até a Release, com push (Roberto, 09/12/2026) |
| Refatorar | ligado |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | linha de sabotagem do AT-005 | o trecho `ASSINATURA_ERRO=assinatura; return 2` não existe no código final | desvio aprovado | trocada por `if ! gh attestation verify` → `if false && ! gh attestation verify` no DESIGN |
| 2 | `tests/test_f22_upgrade.py` (AT-010) | o teste do pacote real pulava 3 linhas de cabeçalho do registro | desvio aprovado | lê só as linhas de impressão; a asserção (sha de cada arquivo igual ao registro) não mudou |

---

## Files Created

| File | Verified |
|------|----------|
| `bin/lib/assinatura.sh` | ✅ |
| `scripts/starter/raiz/scripts/notas-assinatura.py` | ✅ |
| `tests/test_f51_assinatura.py` | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`)
tipos: slot vazio

**Suíte inteira:** 3.856 testes verdes (10 pulados), exit 0; publish-gate verde · `evidence/ASSINATURA_SKILLS/SUITE.log`
(o `publish-gate.sh` em modo ci sobre um `git archive` de `7bdf32d`, depois `unittest discover` de `tests/` no
checkout). A 1ª rodada, antes de `7bdf32d`, teve 1 falha (a guarda UTF-8, acima).

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): workflows, scripts e textos do método; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | a Release do `sdd-open` cria o atestado sobre o `SHA256SUMS.txt` antes da Release e publica o bundle | `evidence/ASSINATURA_SKILLS/AT-001.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-001.log` |
| AT-002 | o `release.yml` e o `auto-release.yml` do Starter fazem o mesmo, com a `softprops` | `evidence/ASSINATURA_SKILLS/AT-002.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-002.log` |
| AT-003 | atestado falhou: nenhuma Release (7 mutantes do workflow) | `evidence/ASSINATURA_SKILLS/AT-003.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-003.log` |
| AT-004 | `upgrade` com `gh` e Release: baixa, confere, compara e grava `assinatura: conferida` | `evidence/ASSINATURA_SKILLS/AT-004.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-004.log` |
| AT-005 | reprovou ou a pasta difere: para antes de escrever, exit 2 | `evidence/ASSINATURA_SKILLS/AT-005.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-005.log` |
| AT-006 | não dá para conferir (6 casos): avisa, segue e grava o motivo | `evidence/ASSINATURA_SKILLS/AT-006.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-006.log` |
| AT-007 | o comando do README do Starter, com `gh` e rede reais: original 0; 1 byte, recompactado e "Source code" ≠ 0 | `evidence/ASSINATURA_SKILLS/AT-007.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-007.log` |
| AT-008 | os 3 READMEs: as 3 partes em ordem, comando, resposta, falsos alarmes, hash com limite, nenhuma promessa de segurança | `evidence/ASSINATURA_SKILLS/AT-008.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-008.log` |
| AT-009 | notas com 1 comando por arquivo, resposta, falsos alarmes e link | `evidence/ASSINATURA_SKILLS/AT-009.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS/AT-009.log` |
| AT-010 | os arquivos de hoje e as suítes existentes continuam verdes | `evidence/ASSINATURA_SKILLS/AT-010.antes.log` (verde, shall continue to) | true | `evidence/ASSINATURA_SKILLS/AT-010.log` (e `verify_gate.log`, `SUITE.log`) |

**Antes contra o código de antes:** `evidence/ASSINATURA_SKILLS/base-vermelha.sh` roda cada classe do teste final numa
cópia de `070e182` (o commit do DESIGN, sem `.git`) e grava o exit do unittest; o AT-010 roda lá as 5 suítes antigas.
Com `--depois`, o mesmo comando numa cópia de HEAD grava os `AT-nnn.log`.
Os logs `antes` da 1ª gravação diziam `[exit=0]` com os testes falhando (o exit era de um filtro), e foram refeitos
assim.

**Sabotagens (todas pegas, `RESULTADO: VERDE`):** AT-001 (`attestations: read`) · AT-003 (`continue-on-error: true`
no passo do atestado) · AT-005 (a reprovação do `gh` ignorada). Logs `AT-nnn.sabotagem.log`.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/ASSINATURA_SKILLS/verify_gate.log`

**Desempenho:** baixar o arquivo e o atestado e conferir com `gh` real: 4,2 s (teto 30 s) ·
`evidence/ASSINATURA_SKILLS/DESEMPENHO.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as sabotagens por AT, o smoke com `gh` real (AT-007) e a revisão externa do
código.

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ASSINATURA_SKILLS.md`
**Proveniência:** revisor codex (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`; diversidade de vendor.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| N1 (D1) | baixar o atestado antes do `gh`; falha de download é "não conferida" | HIGH | APLICADA | `AT006_NaoConferida.test_sem_atestado_na_release` |
| N2 (D1) | `gh` sem `--signer-workflow` é "gh antigo" | HIGH | APLICADA | `AT006_NaoConferida.test_gh_sem_signer_workflow` |
| R1 (rodada 1) | os READMEs não mostram a mensagem do `gh` de cada falso alarme | MED | REBATIDA_EVIDENCIA | "saída" no AT-008 é o jeito de sair; a UX review proíbe pedir para interpretar o erro; DEFINE reescrito sem a ambiguidade |

---

## Segurança

Gatilho `upload` (Define): 0 aplicados. A conferência baixa para pasta temporária e só extrai depois de verificar; o
`--signer-workflow` amarra o atestado ao workflow oficial; nenhuma credencial nova (o atestado usa o token OIDC do job).

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o AT-008 procurava "não prova quem publicou" e o texto aprovado começa a frase com maiúscula | as peças extras comparadas sem caixa; o texto aprovado não mudou | — |
| 2 | o teste do pacote real (`test_f22_upgrade`) supunha 3 linhas de cabeçalho no registro | lê pelas linhas de impressão | — |
| 3 | o `notas-assinatura.py` sem a guarda UTF-8 (pego pela suíte inteira) | guarda F16W2 copiada, `7bdf32d` | 1 rodada da suíte (~55 min) |
| 4 | os logs `antes` gravavam o exit de um filtro (`[exit=0]` com `FAILED`) | refeitos pelo `base-vermelha.sh`, que grava o exit do unittest | — |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| sabotagem do AT-005 com outro trecho | o trecho do DESIGN não existia no código final | nenhum: a sabotagem continua a mesma ideia (reprovação ignorada) |

---

## Final Status

### Overall: ✅ COMPLETE

Build completo: 23 testes da frente verdes (vermelhos antes), 3 sabotagens pegas, Verify Gate verde, suíte inteira
verde (3.856 testes, 10 pulados) em `7bdf32d`.

---

## Next Step

**Ready for:** `/sdd-release ASSINATURA_SKILLS` (assinatura das Releases do sdd-open e do Starter)
