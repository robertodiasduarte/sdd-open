# BUILD REPORT: F59, código de catálogo (s1: o gravador dá o código da frente)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59, slice s1) |
| **Date** | 2026-12-11 |
| **DEFINE** | [DEFINE_CODIGO_DE_CATALOGO.md](../features/DEFINE_CODIGO_DE_CATALOGO.md) (1.0) |
| **DESIGN** | [DESIGN_CODIGO_DE_CATALOGO.md](../features/DESIGN_CODIGO_DE_CATALOGO.md) (1.2) |
| **Status** | Complete |

---

## Summary

- **Gravador** (`roadmap-gravar.sh`): `incluir` sem ID dá o código `F<n>`, n = 1 + o maior número entre os IDs `F<n>`
  da fila e as fichas e investigações `F<n>.md` da padrão buscada (`F1` sem nenhum; zero à esquerda e ID em texto não
  contam). Push recusado ⇒ o número é recalculado na 2ª tentativa ("o código mudou: F3 → F4"), e a ficha e a
  investigação vão para o caminho e com o texto do código novo. `{{CODIGO}}` na ficha e na investigação vira o código;
  título de ficha com código escrito à mão ⇒ 2; ID posicional ⇒ 64, antes da rede. Saída: `CODIGO: F<n>` (sem
  `--push`, `CODIGO PROVISÓRIO: F<n> (pode mudar no envio…)`). O "1º envio entrou" do `incluir` é provado pelo sha do
  commit enviado (revisão do DESIGN, N1).
- **Leitor** (`roadmap.sh lint`): avisa frente com ID fora de `F<n>` cadastrada depois da 1ª `F<n>` (ordem dos commits
  da fila) e ID com zero à esquerda. O `cadastro` do JSON passa a ler o mesmo helper com cache; o JSON não muda.
- **Skills**: `sdd-roadmap` 1.4.0 (incluir sem ID, `{{CODIGO}}`, código lido de `CODIGO:` no Status) e
  `sdd-new-session` 1.16.0 (o código na resposta). Molde da ficha com `# {{CODIGO}} <nome>`. Docs EN e PT.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| gate que só confere fiação | LM-001 | ✔ tratado | testes rodam o gravador num remoto bare temporário; 5 sabotagens mordem |
| baseline vermelho | LM-002 | ✔ tratado | `AT-*.antes.log`: 17 de 20 testes vermelhos antes do código; o AT-007 é contrato, verde nos dois |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | o gate começa por `test -f tests/test_f59_codigo_de_catalogo.py` |
| versão fixada em teste | LM-061 | ✔ tratado | `test_matriz_new_session`, `test_f14_textos`, `test_f16_textos` passam a 1.16.0 |
| teto de 500 linhas da skill | LM-038 | ✔ tratado | `sdd-new-session` 463, `sdd-roadmap` 214 |
| sabotagem apaga conserto | LM-009 | ✔ tratado | sabotagens rodadas depois do commit `e5579b5`, pela cópia do `sabotagem.sh` |
| `subprocess` e encoding | LM-014 | ✔ tratado | os testes usam `self.roda` de `tests/apoio.py` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `trocas` `starter` `sdd-new-session` `casou 0 vez`
regra: Mudar uma linha da `sdd-new-session` (ou de outra skill com troca do starter) quebra os testes do starter das F33 S2/S3 com "o trecho casou 0 vez(es)": a troca em `scripts/starter/trocas/<skill>.md` casa o texto literal. **Do instead:** ao mudar texto de skill, `grep -rlF '<trecho>' scripts/starter/trocas/` e mude a troca no mesmo commit.
evidencia: sdd/reports/evidence/CODIGO_DE_CATALOGO/AT-008.log
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 16 arquivos no manifest; gravador, leitor, skills e testes acoplados pelo mesmo contrato (`incluir`, `CODIGO:`) |
| Recomendação | default |
| Decisão do usuário | default; pipeline autônomo pedido pelo Roberto (2026-12-11) |
| Refatorar | ligado (`cadastro` passou a usar `primeiro_da_frente`; `POS[0]` trocado por `FID` em todo o laço) |

Revisão do DESIGN: rodada D1 (codex + deepseek), N1 aplicada, R1 rebatida — `sdd/reviews/LEDGER_REVISAO_CODIGO_DE_CATALOGO.md`.

---

## Drift detectado

- **Arquivos fora do manifest original**: `scripts/starter/trocas/sdd-new-session.md` (entrou no manifest, linha 16,
  DESIGN 1.2) e `MANIFEST.txt` (o teste novo; achado pelo G3 do `publish-gate` na 1ª rodada do gate).
- **Decision 4 ajustada no build**: a regra antiga "texto igual ⇒ ENVIADO" ficou nos verbos que não são `incluir`,
  porque o `test_envio_que_ja_tinha_entrado_sai_0` da F33 S2 a fixa; no `incluir` vale só a prova pelo sha (N1).
- **Teste da F40 mudou de expectativa**: `incluir` com uma investigação `F3.md` já na padrão não é mais recusado; o
  número fica ocupado e a frente nova vira F4, sem tocar a F3 (`test_incluir_nao_sobrescreve_investigacao_que_ja_existe`).

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f59_codigo_de_catalogo.py` | ✅ |

Alterados: `sdd/bin/roadmap-gravar.sh`, `sdd/bin/roadmap.sh`, `sdd/templates/FICHA_FRENTE_TEMPLATE.md`,
`.agents/skills/sdd-roadmap/SKILL.md`, `.agents/skills/sdd-new-session/SKILL.md`, `docs/fronts-queue.md`,
`docs/pt-BR/fronts-queue.md`, `scripts/starter/trocas/sdd-new-session.md`, `MANIFEST.txt` e os testes
`test_f33s2_roadmap_ligacao.py`, `test_f33s3_roadmap_quadro.py`, `test_f38_ficha_da_frente.py`,
`test_f40_quadro_datas_investigacao.py`, `test_matriz_new_session.py`, `test_f14_textos.py`, `test_f16_textos.py`.

---

## Verification Results

lint: slot vazio (o projeto não tem `sdd/config.yaml`; os slots de lint e tipos estão vazios)

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** `evidence/CODIGO_DE_CATALOGO/GATE.log`.
1ª rodada vermelha (exit 2) só pelo G3 do `publish-gate`: `tests/test_f59_codigo_de_catalogo.py` fora do
`MANIFEST.txt`; corrigido em `5d44837`.

**Contratos que ficam** (AT-007): frentes em texto aceitas por todos os verbos; `estado --json` e `quadro --json`
iguais aos do leitor de `origin/main` na mesma fila.

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** roda `incluir --nome <n> --features <A> --push` sem ID, o gravador **shall** gravar a frente `F<max+1>` (max sobre IDs `F<n>` da fila e arquivos `F<n>.md` de `sdd/frentes/` e `sdd/investigacoes/` da padrão; `F1` numa fila sem nenhum, inclusive a de IDs em texto) e imprimir o código na linha `ENVIADO` | `evidence/CODIGO_DE_CATALOGO/AT-001.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-001.log` · `evidence/CODIGO_DE_CATALOGO/AT-001.sabotagem.log` |
| AT-002 | **If** o 1º push é recusado porque outra sessão incluiu uma frente nesse meio, **then** o gravador **shall** recalcular o código sobre a padrão nova e enviar `F<n+1>`, com a ficha em `sdd/frentes/F<n+1>.md` e o código novo no texto dela; nenhuma frente fica com código repetido | `evidence/CODIGO_DE_CATALOGO/AT-002.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-002.log` · `evidence/CODIGO_DE_CATALOGO/AT-002.sabotagem.log` |
| AT-003 | **When** `incluir` recebe `--ficha` e `--investigacao` com o marcador de código, o gravador **shall** gravar os dois com o código dado no lugar do marcador e nenhum marcador restante; **if** a ficha traz no título um código literal em vez do marcador, **then** **shall** recusar (2) sem commit | `evidence/CODIGO_DE_CATALOGO/AT-003.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-003.log` · `evidence/CODIGO_DE_CATALOGO/AT-003.sabotagem.log` |
| AT-004 | **If** `incluir` recebe um ID posicional, **then** o gravador **shall** sair 64 (ERRO DE USO) sem buscar nem enviar, com a seta para tirar o ID | `evidence/CODIGO_DE_CATALOGO/AT-004.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-004.log` · `evidence/CODIGO_DE_CATALOGO/AT-004.sabotagem.log` |
| AT-005 | **When** roda `incluir` sem `--push`, o gravador **shall** mostrar a mudança com o código provisório e a frase de que o código pode mudar no envio, sem enviar nada | `evidence/CODIGO_DE_CATALOGO/AT-005.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-005.log` |
| AT-006 | **If** a fila tem uma frente de ID fora de `F<n>` cadastrada depois da primeira frente `F<n>`, ou um ID `F` com zero à esquerda, **then** o `lint` **shall** sair 0 com um aviso que cita a frente; frentes em texto cadastradas antes da primeira `F<n>` não geram aviso | `evidence/CODIGO_DE_CATALOGO/AT-006.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-006.log` · `evidence/CODIGO_DE_CATALOGO/AT-006.sabotagem.log` |
| AT-007 | The system **shall continue to** aceitar frentes com ID em texto em `feature`, `mover`, `editar`, `encerrar`, `descartar`, `ficha` e `investigacao`, e a dar, na mesma fila, o `estado --json` e o `quadro --json` com as mesmas chaves e valores do leitor de `origin/main` | `evidence/CODIGO_DE_CATALOGO/AT-007.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-007.log` |
| AT-008 | **When** o aluno inclui uma frente pela `sdd-roadmap` ou pela `sdd-new-session`, a skill **shall** trazer o `incluir` sem ID, o marcador na ficha e o código lido da saída no Status; **shall not** trazer "próximo número livre"; as docs EN e PT **shall** citar o `incluir` sem ID e o marcador | `evidence/CODIGO_DE_CATALOGO/AT-008.antes.log` | true | `evidence/CODIGO_DE_CATALOGO/AT-008.log` |

O "antes" de cada AT roda o arquivo de teste final contra o gravador, o leitor, as skills e as docs do commit
`40d63fc` (antes do código). O AT-007 é verde também antes, de propósito: confere o que não pode mudar.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 5 sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_CODIGO_DE_CATALOGO.md`: rodada D1 do DESIGN (N1 aplicada, R1 rebatida) e rodada 1 do
código sem achados (`EXTERNAL_REVIEW_20261211-161858`, qwen revisor, deepseek auditor; o codex falhou por cota ou
cobrança em `EXTERNAL_REVIEW_20261211-140126`).

---

## Segurança

nenhum

---

## Final Status

Pronto para a release s1 (v2.48.0), com o OK do Roberto.

---

## Next Step

**Ready for:** `/sdd-release CODIGO_DE_CATALOGO`

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (8793e06). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo
