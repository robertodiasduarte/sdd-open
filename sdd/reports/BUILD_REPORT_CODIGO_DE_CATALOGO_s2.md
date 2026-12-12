# BUILD REPORT: F59, código de catálogo (s2: o código da feature e da fatia)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59, slice s2) |
| **Date** | 2026-12-11 |
| **DEFINE** | [DEFINE_CODIGO_DE_CATALOGO_s2.md](../features/DEFINE_CODIGO_DE_CATALOGO_s2.md) (1.0) |
| **DESIGN** | [DESIGN_CODIGO_DE_CATALOGO_s2.md](../features/DESIGN_CODIGO_DE_CATALOGO_s2.md) (1.2) |
| **Status** | Complete |

---

## Summary

- **Leitor** (`roadmap.sh`): verbo `codigo <FEATURE>` imprime `CODIGO: F<n>.<k>` (k a posição, a partir de 1, na
  linha `features` da frente `F<n>`) e, com o sufixo `_s<m>`, `CODIGO: F<n>.<k>/s<m>`; o nome inteiro vale primeiro.
  Fora da fila ou em frente com ID em texto (inclusive `F059`): 10, sem linha `CODIGO:`; sem fila: 11; nome fora do
  molde: 64. Não lê o disco.
- **JSON** (`quadro --json`, `estado --json`): cada frente ganha `codigos` (`{feature: "F<n>.<k>"}`, `null` em ID de
  texto) e cada item de `fatias` ganha `codigo` (`F<n>.<k>/s<m>`, `null` sem código ou com `slice_id` fora de `s<m>`).
  O resto do documento é igual ao do leitor de `origin/main`.
- **Lint**: avisa (exit 0) o DEFINE (`sdd/features/`, `sdd/archive/*/`) ou o ledger da padrão cujo código gravado
  descolou da posição, citando o arquivo, o gravado e o da posição. Nesta fila: 0 avisos novos (os 4 de antes).
- **Skills**: `sdd-define` 2.12.0, `sdd-design` 2.14.0, `sdd-build` 2.20.0, `sdd-release` 2.29.0 terminam o Status com o
  código; a `sdd-define` grava a linha `Código`, a `sdd-release` e o `references/ledger.md` o campo `feature_codigo`.
  Molde do DEFINE com a linha `Código`. Docs EN e PT.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| gate que só confere fiação | LM-001 | ✔ tratado | AT-001 a AT-005 rodam o leitor num remoto temporário; 4 sabotagens mordem |
| baseline vermelho | LM-002 | ✔ tratado | `AT-*.antes.log` contra o commit `78ce874` (antes do código), com o teste final: 7 vermelhos e o AT-005 (contrato que fica) verde |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | o gate começa por `test -f tests/test_f59s2_codigo_da_feature.py` |
| versão fixada em teste | LM-061 | ✔ tratado | 10 arquivos de teste com pinos; o `grep` do DESIGN pegou 7, o gate e a suíte acharam mais 3 (manifest 27–29) |
| teto de 500 linhas da skill | LM-038 | ✔ tratado | `sdd-release` 490, `sdd-define` 460, `sdd-build` 394, `sdd-design` 333 |
| sabotagem apaga conserto | LM-009 | ✔ tratado | sabotagens rodadas depois do commit `7af9c75`, pela cópia do `sabotagem.sh` |
| `PIPESTATUS` no zsh | LM-018 | ✔ tratado | gate e logs gravados por `bash`, com `rc=$?`; a 1ª rodada do gate pelo zsh saiu com `[gate rc=]` vazio e foi refeita |
| `subprocess` e encoding | LM-014 | ✔ tratado | os testes usam `self.roda` de `tests/apoio.py` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `MODO_WEB.md` `MODO_INICIANTE.md` `linha de identificação` `starter`
regra: Subir a versão de uma skill de fase (`sdd-define`, `sdd-design`, `sdd-build`, `sdd-release`) sem mudar a linha `<skill> vX.Y.Z · <mês>/<ano>` do `web/MODO_WEB.md` (ou do `references/MODO_INICIANTE.md` da release) faz o gerador do starter sair 65 ("o modo tem de trazer, uma vez, a mesma linha de identificação do SKILL.md") e derruba o teste do starter da F33 S3. **Do instead:** ao subir a versão de uma skill, `grep -rn "<skill> v<antiga>" .agents/skills/<skill>/` e troque todas as linhas de identificação no mesmo commit.
evidencia: sdd/reports/evidence/CODIGO_DE_CATALOGO_s2/AT-007.log
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 29 arquivos no manifest, quase todos texto; o código num arquivo só (`roadmap.sh`) |
| Recomendação | default |
| Decisão do usuário | default; Design, revisão e Build seguidos, parada antes da release (Roberto, 2026-12-11) |
| Refatorar | ligado (a constante `CODIGO` do lint da s1 subiu para o topo e é reusada) |

Revisão do DESIGN: rodada D1 (codex + deepseek), R1 rebatida — `sdd/reviews/LEDGER_REVISAO_CODIGO_DE_CATALOGO_s2.md`.

---

## Drift detectado

- **Manifest de 20 para 29** (DESIGN 1.2): pinos de versão que o `grep` inicial não pegou (`test_f14_drive_textos`,
  `test_f36s5_didatico`, `test_correcoes_w0` e mais duas linhas de `test_contrato_build_release`), a linha de versão
  das cópias `web/MODO_WEB.md` e do `MODO_INICIANTE.md` (o starter confere), e os testes de compatibilidade da F38 e da
  F40, que só aceitavam as chaves novas da F40.
- **Texto das skills**: as frases que citam o `roadmap.sh` dizem "ou sem o script", porque o teste da F33 S2 exige
  isso nas skills ligadas à fila (`sdd-release`); a mesma frase foi para as 4 skills.
- **Lint só com ledgers da padrão**: `feats_da_frente` mistura os ledgers da branch aberta nos objetos da padrão; o
  lint guarda antes a lista dos ledgers da padrão (`LEDGERS_DA_PADRAO`), como a Decision 3 pede.

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f59s2_codigo_da_feature.py` | ✅ |

Alterados: os 28 outros arquivos do manifest do DESIGN 1.2.

---

## Verification Results

lint: slot vazio (o projeto não tem `sdd/config.yaml`; os slots de lint e tipos estão vazios)

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** `evidence/CODIGO_DE_CATALOGO_s2/GATE.log`.
1ª rodada vermelha (exit 2) pelo `test_f40_quadro_datas_investigacao.AT008_Compatibilidade`, que não conhecia
`codigos`; corrigido em `bf2181c`, com a regra "ou sem o script" da F33 S2.

**Na fila deste repositório:** `roadmap.sh codigo CODIGO_DE_CATALOGO_s2` dá `CODIGO: F59.1/s2`; o `lint` dá os mesmos 4
avisos de antes, nenhum novo.

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** roda `roadmap.sh codigo <FEATURE>` para uma feature da linha `features` da frente `F<n>`, o leitor **shall** imprimir `CODIGO: F<n>.<k>`, com k a posição dela a partir de 1, e sair 0; **when** o nome traz o sufixo `_s<m>` e a feature sem ele está na fila, **shall** imprimir `CODIGO: F<n>.<k>/s<m>` | `evidence/CODIGO_DE_CATALOGO_s2/AT-001.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-001.log` · `evidence/CODIGO_DE_CATALOGO_s2/AT-001.sabotagem.log` |
| AT-002 | **If** a feature não está na fila, ou a frente dela tem ID em texto, **then** o verbo **shall** sair 10 sem linha `CODIGO:`; **if** o projeto não tem fila, **then** **shall** sair 11; nome fora do molde ⇒ 64 | `evidence/CODIGO_DE_CATALOGO_s2/AT-002.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-002.log` · `evidence/CODIGO_DE_CATALOGO_s2/AT-002.sabotagem.log` |
| AT-003 | **When** roda `quadro --json` ou `estado --json`, cada frente **shall** trazer o código de cada feature (nulo na frente de ID em texto) e cada item de `fatias` o código da fatia (`F<n>.<k>/s<m>`, nulo sem código); as demais chaves e valores **shall** ser iguais aos do leitor de `origin/main` na mesma fila, com `formato` 1 | `evidence/CODIGO_DE_CATALOGO_s2/AT-003.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-003.log` · `evidence/CODIGO_DE_CATALOGO_s2/AT-003.sabotagem.log` |
| AT-004 | **If** a linha `Código` de um DEFINE (em `sdd/features/` ou `sdd/archive/`) ou o `feature_codigo` de um ledger (`sdd/releases/`) difere do código da posição atual, **then** o `lint` **shall** sair 0 com um aviso que cita o arquivo, o código gravado e o da posição | `evidence/CODIGO_DE_CATALOGO_s2/AT-004.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-004.log` · `evidence/CODIGO_DE_CATALOGO_s2/AT-004.sabotagem.log` |
| AT-005 | The system **shall continue to** aceitar sem aviso o ledger sem `feature_codigo` e o DEFINE sem a linha `Código`, e a reprovar (2) a feature que aparece em duas frentes ou duas vezes na mesma frente | `evidence/CODIGO_DE_CATALOGO_s2/AT-005.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-005.log` |
| AT-006 | **When** o agente grava um DEFINE ou um ledger de release, o molde do DEFINE, a `sdd-define`, a `sdd-release` e o `references/ledger.md` **shall** trazer a linha `Código` e o campo `feature_codigo`, preenchidos pela saída do `roadmap.sh codigo`, e dizer que, sem código (exit ≠ 0), a linha e o campo ficam de fora | `evidence/CODIGO_DE_CATALOGO_s2/AT-006.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-006.log` |
| AT-007 | **When** uma skill de fase (`sdd-define`, `sdd-design`, `sdd-build`, `sdd-release`) mostra o Status, ela **shall** trazer a regra de terminar a linha com `· F<n>.<k>/s<m>` lido do verbo, sem mudar o começo da linha (o nome da fase) | `evidence/CODIGO_DE_CATALOGO_s2/AT-007.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-007.log` |
| AT-008 | **When** o aluno lê a documentação da fila, as docs EN e PT **shall** citar o verbo `codigo`, a regra da posição e o aviso do lint | `evidence/CODIGO_DE_CATALOGO_s2/AT-008.antes.log` | true | `evidence/CODIGO_DE_CATALOGO_s2/AT-008.log` |

O "antes" de cada AT roda o arquivo de teste final contra o leitor, o molde, as skills e as docs do commit `78ce874`
(antes do código). O AT-005 é verde também antes, de propósito: confere o que não pode mudar. O caso "o verbo `codigo`
sai 2 com feature repetida" mora no AT-002 (o `report-lint` reprovou a 1ª versão, que o punha no AT-005).

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 4 sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_CODIGO_DE_CATALOGO_s2.md`: rodada D1 do DESIGN (R1 rebatida) e rodada 1 do código
(`EXTERNAL_REVIEW_20261211-201039`, codex revisor sem achados, deepseek auditor): N1 (HIGH, "o lint não varre os ledgers")
rebatida com evidência — `PRINCIPAL` é indexado por feature e o AT-004 passa exigindo o aviso do ledger. Rodada 2 (`EXTERNAL_REVIEW_20261211-204513`, depois de
mover o caso do verbo para o AT-002): revisor sem achados; N1 do auditor (MED, "espaços na linha Código") rebatida com
evidência — o regex já tira os espaços das pontas. Rodada 3 (`EXTERNAL_REVIEW_20261211-214149`), sobre o merge com a
main depois da F53: sem achados.

---

## Segurança

nenhum

---

## Final Status

Pronto para a release s2 (v2.50.0; a F53 publicou a v2.49.0 antes), com o OK do Roberto.

---

## Next Step

**Ready for:** `/sdd-release CODIGO_DE_CATALOGO`

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (7a89223). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo
