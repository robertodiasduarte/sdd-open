# BUILD REPORT: AVISO_ASSINATURA_CODIGO_FONTE — F74, o código-fonte não pede assinatura

> No código-fonte do SDD Open (clone, worktree ou fork), a abertura das skills troca o ⚠️ da assinatura por uma linha
> neutra, e o `verificar` diz que não se aplica. No projeto que instalou o pacote, nada muda. Na dúvida, o ⚠️ aparece.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | AVISO_ASSINATURA_CODIGO_FONTE |
| **Date** | 2026-12-16 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_AVISO_ASSINATURA_CODIGO_FONTE.md](../features/DEFINE_AVISO_ASSINATURA_CODIGO_FONTE.md) |
| **DESIGN** | [DESIGN_AVISO_ASSINATURA_CODIGO_FONTE.md](../features/DESIGN_AVISO_ASSINATURA_CODIGO_FONTE.md) |
| **Status** | Complete |

revisão do DESIGN: dispensável pelo script (2 arquivos novos, sem superfície de segurança).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 9/9 |
| **Files Created** | 2, mais 7 alterados |
| **Lines of Code** | 367 inserções e 6 remoções em código, teste e docs |
| **Build Time** | 1 sessão (2026-12-16) |
| **Tests Passing** | 19/19 da F74; F55 71, F66 41 e F22 versão 40; suíte inteira: 4251 testes, 3 erros que a base também tem nesta sessão (ver Testes) |
| **Agents Used** | 1 revisor de governança, 3 avaliadores |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `tests/test_f74_codigo_fonte.py` | LM-001 | ✔ tratado | os testes executam a abertura nos dois lados e há sabotagem |
| `tests/test_f74_codigo_fonte.py` | LM-002 | ✔ tratado | antes e depois de cada AT com o mesmo comando; AT-004 a AT-006 provados por sabotagem |
| `tests/test_f74_codigo_fonte.py` | LM-006 / LM-050 | ✔ tratado | sem o histórico, pula fora do CI e falha no CI |
| `sdd/bin/lib/codigo-fonte.sh` | LM-012 | ✔ tratado | o publish-gate confere o SHA |
| `MANIFEST.txt` | LM-037 | ✔ tratado | a biblioteca e o teste listados |
| `sdd/bin/assinatura-frase.sh` | LM-059 | ✔ tratado | o script só imprime o emoji |
| sabotagem | LM-009 | N.A. | o `sabotagem.sh` usa cópia descartável |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sabotagem.sh` `tests/`
regra: teste que depende do histórico do git se pula na cópia da sabotagem, que não tem `.git`, e a sabotagem parece apanhada sem ter sido testada. **Do instead:** dê ao teste uma variável que diz de onde clonar o histórico e confira que a cópia sem sabotagem rodou sem pular.
evidencia: sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-004.sabotagem.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `tests/test_f74_codigo_fonte.py` | (direct) | ✅ Complete | - | vermelho antes do código |
| 2 | `sdd/bin/lib/codigo-fonte.sh` | (direct) | ✅ Complete | - | `eh_codigo_fonte` |
| 3 | `sdd/bin/assinatura-frase.sh` | (direct) | ✅ Complete | - | a linha neutra |
| 4 | `sdd/bin/abertura.sh` | (direct) | ✅ Complete | - | só cabeçalho e ajuda |
| 5 | `bin/sdd-open.sh` | (direct) | ✅ Complete | - | `verificar` no código-fonte |
| 6 | `docs/upgrade.md` | (direct) | ✅ Complete | - | o caso do código-fonte |
| 7 | `docs/pt-BR/upgrade.md` | (direct) | ✅ Complete | - | o mesmo, em português |
| 8 | `docs/cli-conventions.md` | (direct) | ✅ Complete | - | `NÃO SE APLICA` e o exit 20 |
| 9 | `MANIFEST.txt` | (direct) | ✅ Complete | - | 2 linhas novas |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 9 arquivos pequenos e acoplados |
| Recomendação | default — a regra, a frase e o teste mudam juntos |
| Decisão do usuário | condução autônoma pedida pelo Roberto, 2026-12-16; recibo no drive |
| Refatorar | ligado (padrão) |

---

## Drift detectado

nenhum

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/lib/codigo-fonte.sh` | 40 | (direct) | ✅ | a regra "é código-fonte" |
| `tests/test_f74_codigo_fonte.py` | 275 | (direct) | ✅ | AT-001 a AT-009 |

---

## Verification Results

### Lint

lint: slot vazio

```text
N/A - o repositório do pacote não tem sdd/config.yaml
```

**Status:** ⏭️ Skipped

### Typecheck

```text
N/A - não configurado
```

**Status:** ⏭️ Skipped

### Testes

```text
Teste final do drive: exit 0 (evidence/AVISO_ASSINATURA_CODIGO_FONTE/DRIVE-gate-r3.log): check-versions, publish-gate, F74 19, F55 71, F66 41, F22 versão 40.
Suíte inteira: 4251 testes, 3 erros, 11 pulados, exit 1 (evidence/AVISO_ASSINATURA_CODIGO_FONTE/SUITE.log).
```

Os 3 erros são estouro de 120 s em `test_f16w2_processos` (2) e `test_python_resolver` (1). Repetidos isolados, 2 vezes
na branch e 2 na base `50a1ca7a`: os mesmos 3 falham nos dois lados. Causa: o primeiro `rm` do PATH desta sessão é um
script de proteção do agente que chama o próximo `rm` do PATH, e o atalho de `rm` desses testes o chama de volta, sem
fim. Esses 3 testes não foram vistos verdes nesta frente; num terminal comum ou no CI a proteção não existe.

**Status:** ✅ teste final | ⚠️ suíte inteira com 3 erros do ambiente, iguais na base

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (50a1ca7). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo
- fora da medição de complexidade (linguagem sem suporte): 1 arquivo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | a sabotagem ficava verde sem testar: a cópia sem `.git` pulava os testes | variável `SDD_F74_HISTORICO` | pequeno |
| 2 | achado A1 do avaliador: o `.git/info/grafts` fingia o histórico | teste novo, vermelho antes, e `GIT_GRAFT_FILE=/dev/null` | 1 gate a mais |
| 3 | achado C2-A1: a regra ia à rede em clone raso e parcial | teste novo, vermelho antes (`evidence/AVISO_ASSINATURA_CODIGO_FONTE/C2-A1.antes.log`), e `GIT_NO_LAZY_FETCH` com `GIT_ALLOW_PROTOCOL` | 1 gate e 1 ciclo a mais |
| 4 | AT-004 e AT-006 já valiam antes da frente | Roberto autorizou marcá-los como non-regression (DEFINE 1.2) | pergunta ao Roberto |
| 5 | 3 erros na suíte inteira | comparados com a base: ambiente, não a frente | 1 rodada de comparação |

---

## Deviations from Design

nenhum: o DEFINE 1.2 e o DESIGN 1.2 já trazem os consertos do A1 e do C2-A1.

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (scripts do pacote, com docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** PASS · ciclos: 3 · achados: 4 · `AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md`

Ciclo 1: PASS, A1 (`.git/info/grafts`) corrigido (`AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1500.md`). Ciclo 2: NEEDS_WORK, C2-A1 (rede em
clone raso e parcial) corrigido com teste (`AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1706.md`). O 3º ciclo, além do limite de 2, foi autorizado pelo Roberto em 2026-12-16.

Abertos, baixos, não bloqueiam: **C3-A1**, `CDPATH` exportado com `--raiz` relativo faz a regra examinar outra pasta e pode calar o ⚠️ numa
cópia (nenhuma skill chama assim); **C3-A2**, anterior à F74, com `CDPATH=.` exportado a abertura não imprime nada.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a abertura roda na raiz de um clone do SDD Open, com e sem `--inicio`, com e sem remoto, the system **shall** imprimir a linha neutra como única linha de assinatura, sem ⚠️, 🔏 nem "conferida", sair 0 e não escrever arquivo | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-001.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-001.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-002 | **When** a abertura roda numa worktree desse clone, the system **shall** imprimir a mesma linha neutra | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-002.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-002.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-003 | Num projeto criado por `sdd-open.sh init`, sem registro, com registro inválido ou com assinatura não conferida, the system **shall continue to** imprimir o ⚠️ com o texto de hoje | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-003.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-003.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-004 | Non-regression (já valia antes da F74, o ⚠️ saía sempre; decisão do Roberto, 2026-12-16): **If** a pasta tem só parte dos sinais (pacote do `git archive`; cópia do clone sem `.git`, solta ou dentro de outro repositório; falta cada um dos arquivos da regra; `VERSION` expandido; objetos do SDD Open buscados sem serem ancestrais do `HEAD`; clone raso; subpasta do clone), **then** the system **shall** imprimir o ⚠️, sem ir à rede nem gravar no `.git`, inclusive em clone raso e parcial | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-004.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-004.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-005 | **If** há sinal de instalação no clone (`sdd/open-instalado.txt`, válido ou não, ou `sdd/config.yaml`), **then** the system **shall** tratar a pasta como projeto e imprimir o ⚠️ | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-005.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-005.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-006 | Non-regression (já valia antes da F74, o ⚠️ saía sempre; decisão do Roberto, 2026-12-16): **If** o ambiente aponta o git para outro repositório (`GIT_DIR`, `GIT_WORK_TREE`), há um `git replace` ou um `.git/info/grafts` que finge o histórico, ou a biblioteca da regra falta, **then** the system **shall** imprimir o ⚠️ numa cópia sem o histórico | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-006.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-006.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-007 | **When** `sdd-open.sh verificar` roda no código-fonte, the system **shall** dizer `RESULTADO: NÃO SE APLICA`, sair 20, não citar `upgrade` nem `doctor` e não escrever nada; num projeto sem registro **shall continue to** sair 20 com `NÃO CONFERIDO` e o conselho de hoje | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-007.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-007.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-008 | **While** a pasta é código-fonte, the system **shall** continuar avisando quando a skill carregada não é a versão de `.agents/skills/` | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-008.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-008.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-009 | The system **shall** ter a biblioteca e o teste no `MANIFEST.txt`, o caso do código-fonte em `docs/upgrade.md` e `docs/pt-BR/upgrade.md`, e `NÃO SE APLICA` em `docs/cli-conventions.md` | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-009.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-009.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |
| AT-010 | The system **shall continue to** passar as suítes da F55, da F66 e do aviso de versão (`test_f22_versao.py`) sem mudança nelas | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-010.antes.log` | true | `evidence/AVISO_ASSINATURA_CODIGO_FONTE/AT-010.log` · `sdd/reviews/AVALIACAO_AVISO_ASSINATURA_CODIGO_FONTE_20261216-1745.md` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/AVISO_ASSINATURA_CODIGO_FONTE/DRIVE-gate-r3.log`

---

## Final Status

### Overall: ✅ COMPLETE

Não conferido: Windows (Git Bash) e Linux; a abertura dentro de uma skill real em sessão nova; os 3 testes acima num
ambiente sem a proteção do `rm`. A revisão por outro fornecedor rodou na release: nenhum achado (`sdd/reviews/LEDGER_REVISAO_AVISO_ASSINATURA_CODIGO_FONTE.md`).

## Next Step

`sdd-release`, só com a autorização do Roberto.
