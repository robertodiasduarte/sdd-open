# BUILD REPORT: F39 Consertos do auditor de skills e da conferência do app

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F39_CONSERTOS_SEGURANCA |
| **Date** | 2026-12-03 |
| **DEFINE** | [DEFINE_F39_CONSERTOS_SEGURANCA.md](../features/DEFINE_F39_CONSERTOS_SEGURANCA.md) (1.1) |
| **DESIGN** | [DESIGN_F39_CONSERTOS_SEGURANCA.md](../features/DESIGN_F39_CONSERTOS_SEGURANCA.md) (1.1) |
| **Status** | Complete |

---

## Summary

`sdd/bin/seguranca-skill.py` 1.0.1: arquivo com extensão de mídia só conta como visto com a assinatura de algum formato
de mídia (sem ela, achado `K0-midia`); todo arquivo que não é UTF-8, mídia de verdade inclusive, passa pelas regras
visíveis de K1 a K4 (um script com um byte inválido, ou colado depois de uma imagem válida, dá "não instale"); pasta que
não lista vira `K0-pasta` e arquivo que não pode ser consultado vira `K0-ilegivel`, os dois na impressão digital; o
`--pendentes` acha skill em subpasta pela mesma busca da auditoria, continua avisando a skill reprovada ("conferida e
reprovada") e devolve como "reconferir" o "pode instalar" e o "olhe antes" gravados pela 1.0.0 (o registro ganhou a coluna da versão do
auditor). `sdd/bin/seguranca-app.sh` 1.4.1: o relatório anterior é o do mesmo endereço com esquema e host sem diferença
de maiúsculas e o resto exato.

Skills: `sdd-checar-ambiente` 1.10.2 (linha ⚠️ própria para a skill reprovada e o tipo "reconferir"), `sdd-seguranca`
1.5.1 (o texto exato do "sem comparação", ids novos na referência, o registro). Docs EN e PT, trocas do starter e o
`MANIFEST.txt` acompanham. O defeito 5 ficou no texto (decisão do Roberto); o 7 não se comprovou no Supabase local e
foi registrado e fechado.

Testes: 21 em `tests/test_f39_consertos.py`, os de defeito vermelhos no código de origem (`78de241`), 5 sabotagens dos
ATs e 2 dos consertos da revisão, todas pegas.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| asserção que só confere fiação | LM-001 | ✔ tratado | cada teste roda o script de verdade, com fixture dos dois lados |
| baseline vermelho | LM-002 | ✔ tratado | `AT-00N.antes.log` contra o código de origem; os de regressão marcados no DEFINE |
| review sobre o vazio | LM-003 | ✔ tratado | cada rodada sobre commit, `--base` no commit da anterior |
| cópia sem `.git` | LM-006 | ✔ tratado | as sabotagens rodam em `git archive` |
| sabotagem que apaga conserto | LM-009 | ✔ tratado | `sabotagem.sh` e as variáveis `SDD_SEGURANCA_SKILL`/`SDD_SEGURANCA_APP` |
| teto e saldo da OpenRouter | LM-008 / LM-010 | ✔ tratado | `/credits` antes (US$ 5,18); nenhum revisor passou do teto |
| segredo de teste | LM-020 | ✔ tratado | segredo em pedaços e endereço `.invalid` |
| starter | LM-035 | ✔ tratado | mordeu: o item 9 do `checar.sh` e o texto da skill mudaram e a troca do starter deixou de casar (26 testes); trocas atualizadas |
| versões fixadas em testes | LM-061 | ✔ tratado | mordeu: 6 testes de texto fixavam as versões; o 1º gate achou os 3 que o DESIGN não listou |
| arquivo novo sem linha no MANIFEST | LM-037 | ✔ tratado | mordeu: o publish-gate barrou a 1ª passada; linha acrescentada |
| `antes` com o mesmo comando | report-lint | ✔ tratado | os `antes` rodam numa cópia de `78de241` com só o teste novo, pelo mesmo comando do `depois` |
| edição com a suíte rodando | LM-070 | ✔ tratado | as passadas do gate com a árvore mexida no meio foram interrompidas e refeitas |

---

## Candidatos ao playbook

nenhum candidato

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 7 linhas no manifest; dois scripts e textos do método |
| Recomendação | default |
| Decisão do usuário | default; publicação com push pré-autorizada com tudo verde, depois da v2.39.0 |
| Refatorar | ligado |

---

## Drift detectado

- **Decision 2 (regras visíveis)** vale também para mídia com assinatura (o arquivo duplo do AT-001).
- **AT-008** (DEFINE 1.1): textos, ids e versões saíram do AT-006 e do AT-007, que ficaram só como regressão.
- **AT-002**: a pasta sem permissão de busca (que lista mas não deixa consultar) entrou junto, medida no Design.
- **Registro de conferência**: 6ª coluna, a versão do auditor (revisão, rodada 1); `tests/test_f36s4_auditar_skills.py`
  passou a esperar 6 campos. O "olhe antes" da 1.0.0 também volta como "reconferir" (rodada 4, sobre o código já
  rebaseado na v2.39.0); o "não instale" dela continua valendo.
- **`--pendentes`** (rodada 6): o nome é o da entrada instalada, não o da pasta para onde o atalho aponta (como antes
  da F39); a linha diz "sem conferência válida", que cobre o "reconferir".
- **Quadro MP3** sem ID3 conta como mídia pelo cabeçalho MPEG sem valor reservado, sem a camada I (rodadas 1 e 2).
- **Testes de texto** com versão fixada: `test_f16_textos`, `test_f18_f20_textos`, `test_f25_skills_duplicadas`,
  `test_f36s4_auditar_skills`, `test_f36s5_didatico`, `test_f36s6_continuo` (o da v2.39.1, depois do rebase).
- **`MANIFEST.txt`**: linha do teste novo.

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f39_consertos.py` | ✅ |

---

## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** exit 0 em `51249dd`, rebaseado na v2.39.1 — check-versions verde, publish-gate verde, 24 testes da F39 e 3.495 da suíte inteira (8 pulados) · `evidence/F39_CONSERTOS_SEGURANCA/GATE.log`. Antes: exit 0 em `33f93a0` (21 e 3.453, sobre a v2.38) e em `2106a8b` (22 e 3.476, sobre a v2.39.0). Passadas anteriores: a 1ª barrou no publish-gate (teste fora do `MANIFEST.txt`); duas foram interrompidas porque a árvore mudou no meio (consertos das rodadas 1 e 2); a de `54cf128` caiu em 3 testes de texto com versão fixada.

**Sabotagens:** AT-001 a AT-005 (`AT-00N.sabotagem.log`) e os consertos da revisão (`AT-004-revisao-r1.sabotagem.log`,
`AT-001-revisao-r2.sabotagem.log`, `AT-004-revisao-r4.sabotagem.log`, `AT-003-revisao-r6.sabotagem.log`, `AT-004-revisao-r6.sabotagem.log`, `AT-005-revisao-r7.sabotagem.log`), todas pegas.

**Defeito 7 (não comprovado):** Supabase local descartável (CLI 2.100.1, portas próprias): com a chave
`sb_publishable_` também no `Authorization: Bearer`, a tabela legível respondeu 200 com contagem 2 e a protegida 200
com contagem 0, igual a sem o Bearer. O hospedado não foi medido.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (78de241). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** um arquivo da skill tem extensão de mídia e não começa pela assinatura de nenhum formato de mídia, **then** the system **shall** analisá-lo como texto (decodificação tolerante, com as mesmas regras), registrar o achado K0 de arquivo não legível como texto e nunca contá-lo como mídia vista; com K1 e K2 dentro dele, o veredito **shall** ser 2; **If** um arquivo sem extensão de mídia não é UTF-8 válido, **then** the system **shall** também passar o texto dele pelas regras, além do K0 | `evidence/F39_CONSERTOS_SEGURANCA/AT-001.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-001.log` · `evidence/F39_CONSERTOS_SEGURANCA/AT-001.sabotagem.log` |
| AT-002 | **If** uma pasta dentro da skill não pode ser listada, **then** the system **shall** registrar K0 "não conseguiu abrir" com o caminho da pasta, contá-la em "não lidos", marcá-la na impressão digital e nunca sair 0 | `evidence/F39_CONSERTOS_SEGURANCA/AT-002.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-002.log` · `evidence/F39_CONSERTOS_SEGURANCA/AT-002.sabotagem.log` |
| AT-003 | **When** o `--pendentes` roda e uma pasta de skills dos agentes tem uma skill em subpasta (até 3 níveis, como na auditoria), the system **shall** listá-la como pendente até ser conferida, sem as do SDD (`sdd-*`, `ux-review-builder`) e sem as pastas que começam por ponto | `evidence/F39_CONSERTOS_SEGURANCA/AT-003.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-003.log` · `evidence/F39_CONSERTOS_SEGURANCA/AT-003.sabotagem.log` |
| AT-004 | **When** a impressão digital atual de uma skill instalada tem, no registro, veredito 2 como a conferência mais recente, the system **shall** listá-la no `--pendentes` como reprovada e sair 1, e a `sdd-checar-ambiente` **shall** mostrar uma linha ⚠️ própria ("conferida e reprovada"), nunca 🔴 e sem gravar nada | `evidence/F39_CONSERTOS_SEGURANCA/AT-004.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-004.log` · `evidence/F39_CONSERTOS_SEGURANCA/AT-004.sabotagem.log` |
| AT-005 | **When** a conferência do app procura o relatório anterior, the system **shall** tratar como o mesmo endereço só o que difere em maiúsculas no esquema e no host; dois endereços que diferem em maiúsculas no caminho **shall** ser endereços diferentes | `evidence/F39_CONSERTOS_SEGURANCA/AT-005.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-005.log` · `evidence/F39_CONSERTOS_SEGURANCA/AT-005.sabotagem.log` |
| AT-006 | The system **shall continue to** marcar "resolvido" a sonda achada numa rodada parcial e conferida inteira, sem achado, na rodada seguinte (F36S5, AT-006) | `evidence/F39_CONSERTOS_SEGURANCA/AT-006.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-006.log` |
| AT-007 | The system **shall continue to** dar 0 a skill sem achado e a mídia com assinatura válida, 0 ou 1 a cada uma das 26 skills de `.agents/skills/`, o mesmo veredito e as mesmas saídas aos casos da F36S4, e a mesma comparação e requisições aos casos da F36S5; a suíte inteira, o `check-versions.py` e o `publish-gate` **shall continue to** passar | `evidence/F39_CONSERTOS_SEGURANCA/AT-007.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-007.log` |
| AT-008 | The docs PT e EN, a `sdd-seguranca` (SKILL e `como-falar.md`) e a troca do starter **shall** dizer que "sem comparação" vale quando a rodada que não tem a sonda é a que não a conferiu; a referência das famílias **shall** citar os ids novos (`K0-midia`, `K0-pasta`); as versões **shall** subir (`seguranca-skill.py` 1.0.1, `seguranca-app.sh` 1.4.1, `sdd-seguranca` 1.5.1, `sdd-checar-ambiente` 1.10.2) | `evidence/F39_CONSERTOS_SEGURANCA/AT-008.antes.log` | true | `evidence/F39_CONSERTOS_SEGURANCA/AT-008.log` |

Os testes dos consertos da revisão do código: `evidence/F39_CONSERTOS_SEGURANCA/REVISAO-CODIGO-R1.antes.log`, `REVISAO-CODIGO-R2.antes.log`
`REVISAO-CODIGO-R4.antes.log` e `REVISAO-CODIGO-R6.antes.log` (vermelhos antes de cada conserto).

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, a revisão externa do DESIGN (D1) e do código (rodadas 1 a 7, sobre o código rebaseado na v2.39.0 e depois na v2.39.1), o baseline
vermelho de cada AT e as sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F39_CONSERTOS_SEGURANCA.md`. Engines: revisor `codex`, 2º revisor `claude`, auditor
`openrouter:deepseek/deepseek-v4-flash`.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Custo |
|---|---|---|---|---|---|
| D1 (DEFINE e DESIGN) | EXTERNAL_REVIEW_20261203-080116 | 4 | 1 | 3 | US$ 0,48 |
| 1 | EXTERNAL_REVIEW_20261203-081537 | 3 | 2 | 1 | US$ 0,57 |
| 2 (só o delta) | EXTERNAL_REVIEW_20261203-082753 | 2 | 2 | 0 | US$ 0,22 |
| 3 (só o delta) | EXTERNAL_REVIEW_20261203-083421 | 0 | 0 | 0 | US$ 0,13 |

---

## Segurança

nenhum

---

## Final Status

Pronto para publicar. A publicação espera a v2.39.0 (F40) e é refeita sobre a `main` atualizada.
