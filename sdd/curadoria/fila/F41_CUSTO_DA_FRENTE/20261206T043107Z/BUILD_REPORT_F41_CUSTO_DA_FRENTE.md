# BUILD REPORT: F41, custo da frente (s3: custo no quadro)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s3) |
| **Date** | 2026-12-05 |
| **DEFINE** | [DEFINE_F41_CUSTO_DA_FRENTE.md](../features/DEFINE_F41_CUSTO_DA_FRENTE.md) (1.1, s3) |
| **DESIGN** | [DESIGN_F41_CUSTO_DA_FRENTE.md](../features/DESIGN_F41_CUSTO_DA_FRENTE.md) (1.1, s3) |
| **Status** | Complete |

---

## Summary

A s3 leva o custo da frente até o quadro, com as decisões B e C do handoff da s2:

- **`custo-feature.sh --regenerar`** refaz o `CUSTO_<F>.md` só com a pasta de sessões apontada. Com marcas de fase, o
  custo sai por fase; sem marcas, uma linha `sem divisão por fase`. O que não dá para medir de novo (a linha `revisão`,
  a linha `Voltas`) é copiado do relatório anterior. Se nenhuma mensagem for lida, o comando sai com exit 2 e o relatório
  anterior fica como estava, byte a byte.
- **Seção `## Por fase`** no relatório da frente. Fecha com o total pela regra G09: uma linha `arredondamento` e uma
  linha `fora das fases`.
- **Marcas de fase no git:** o `.gitignore` deixa de esconder `sdd/traces/`. O Encerramento da release commita o
  `sdd/traces/<F>.jsonl` junto com o CUSTO. Os dois continuam fora do pacote, por `export-ignore`.
- **Publicador (`roadmap-publicar.sh`):** com o slot `roadmap.publicar_custo: sim`, cada frente leva um `custo` lido do
  `CUSTO_FRENTE_<ID>.md` do commit da fila, conferido por `custo-feature.sh --quadro`. Se o slot estiver ausente, o envio
  sai igual, byte a byte, e o publicador avisa numa linha ℹ️ para o aluno decidir se liga (decisão do Roberto). Com
  `nao`, o envio sai igual e sem aviso.
- **O que veio de fora é conferido antes de entrar (S17):** só passa célula no molde exato que o próprio script escreve.
  As somas também são conferidas: modelos = total, fases = total, sub-linhas = fase, contagem de features. Uma linha de
  tabela fora do molde faz o `custo` sair como `null`.
- **Dados:** os 14 `CUSTO_<F>.md` foram regenerados com a pasta da worktree de cada feature. As marcas das features
  F23B2, F25, F32 e F33 foram recuperadas do arquivo de worktrees. Os 7 `CUSTO_FRENTE_` passam pelo `--quadro`.

O JSON do `roadmap.sh quadro --json` continua no `formato 1`, sem mudança. O `custo` só entra no envio do publicador.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | `tests/test_f41_s3_custo_no_quadro.py` entrou no `MANIFEST.txt`; `sdd/traces/` e `sdd/reports/` ficam fora do pacote (o gate confere `test ! -e $P/sdd/traces`) |
| versão de skill nos testes | LM-061 | ✔ tratado | sdd-release 2.28.0, sdd-handoff 2.7.0 e sdd-new-session 1.15.0: os números fixados nos 11 testes subiram junto |
| leitor de Markdown por regex | LM-062 | ✔ tratado | o `--quadro` e o `## Por fase` usam o molde que o próprio script escreve; o que fica fora dele dá exit 2 ⇒ `custo: null`, sem caso novo tolerado |
| `git show` em modo texto | LM-064 | ✔ tratado | o publicador lê o `CUSTO_FRENTE` em bytes e grava o temporário em bytes |

---

## Candidatos ao playbook

| Candidato | Por quê |
|---|---|
| Leitor de tabela de um arquivo que o próprio script escreve: confira cada linha contra a forma exata que ele escreveria (e a tabela contígua), não caso a caso | a revisão achou linha estragada que passava em 4 rodadas seguidas, cada uma com um caso novo (sem `\|`, imitando o cabeçalho, coluna depois do último `\|`, linha em branco); a forma exata fechou a classe de uma vez (LM-062) |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 18 itens no manifest; 2 scripts, 3 skills, 1 teste novo, 11 testes com versão fixada, docs e dados |
| Recomendação | default |
| Decisão do usuário | fatia s3 da F41, trilha completa e autônoma até a release; parar antes de publicar (Roberto, 05/12/2026) |
| Refatorar | ligado (a regra G09 da s2, `residuo()`, também fecha o `## Por fase`) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `--quadro` | o DESIGN 1.0 conferia só as tabelas `Por fase` e `Por modelo`; no Build, uma célula forjada na `Por feature` passava | conferir também a `Por feature` | DESIGN 1.1, com a sabotagem do AT-021 nessa tabela |
| 2 | sabotagens | as linhas das sabotagens no DESIGN 1.0 eram esboço | trocar pelos trechos reais | DESIGN 1.1 |
| 3 | revisão | R1 e R2 (rodada 1), R1 (rodada 2) e R1 e R2 (rodada 3) e R1 e N1 (rodada 4) mudaram o `--quadro` e o total do `## Por fase` além do DESIGN | aplicar | testes novos no AT-018, no AT-019 e no AT-021; ledger |
| 4 | raio de impacto (release, 0b) | o DESIGN não listava as trocas do starter nem o `MODO_INICIANTE` da sdd-release, que copiam o texto das skills | consertar antes do OK | trocas e linha de versão atualizadas; `test_gerar_starter` 26 falhas → verde (`RAIO-TROCAS.antes.log`, `RAIO-TROCAS.log`, `RAIO-s3.md`) |
| 5 | Verify Gate da release | 3 testes de texto de outras frentes fixavam o que a s3 mudou de propósito: o mês da sdd-handoff (`test_f14_textos`), `sdd/traces/` no `.gitignore` (`test_f19_textos`) e a distância até "Chamada pela `sdd-release`, pule" (`test_f33s3_roadmap_quadro`) | ajustar os testes, sem mudar código | gate vermelho em `GATE-s3-vermelho.log` (3 falhas em 3.710); gate refeito em `GATE-s3.log` |

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f41_s3_custo_no_quadro.py` (22 testes) | ✅ |
| `sdd/reviews/GOVERNANCA_REVIEW_F41_CUSTO_DA_FRENTE.md` | ✅ |
| `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md` (s3) | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`; o `sdd/config.yaml` desta frente é local e só liga o fluxo autônomo)
tipos: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** sobre o código final, o da rodada 4 da revisão. Ele roda: check-versions, publish-gate, `sdd/precos` e `sdd/traces` fora do pacote, os
testes da F41 numa passada própria e a suíte inteira. Resultado em `evidence/F41_CUSTO_DA_FRENTE/GATE-s3.log`.

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e a doc do método; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-013 | `--regenerar` com marcas ⇒ custo por fase; sem marcas ⇒ `sem divisão por fase`; só a pasta apontada conta | `evidence/F41_CUSTO_DA_FRENTE/AT-013.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-013.log` |
| AT-014 | nenhuma mensagem lida ⇒ exit 2, relatório anterior mantido byte a byte | `evidence/F41_CUSTO_DA_FRENTE/AT-014.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-014.log` |
| AT-015 | sem META ⇒ `revisão` e `Voltas` copiadas do relatório anterior | `evidence/F41_CUSTO_DA_FRENTE/AT-015.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-015.log` |
| AT-016 | exit 64 sem `--dir-sessoes`, sem relatório anterior ou com `--saida` | `evidence/F41_CUSTO_DA_FRENTE/AT-016.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-016.log` |
| AT-017 | `sdd/traces` no git e no texto da release | `evidence/F41_CUSTO_DA_FRENTE/AT-017.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-017.log` |
| AT-018 | `## Por fase` fecha com o total (G09) | `evidence/F41_CUSTO_DA_FRENTE/AT-018.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-018.log` |
| AT-019 | `publicar_custo: sim` ⇒ `custo` no envio | `evidence/F41_CUSTO_DA_FRENTE/AT-019.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-019.log` |
| AT-020 | slot ausente ⇒ mesmos bytes e uma linha ℹ️; `nao` ⇒ mesmos bytes, sem aviso | `evidence/F41_CUSTO_DA_FRENTE/AT-020.antes.log` (vermelho; o caso `nao` já passava) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-020.log` |
| AT-021 | célula forjada ou linha fora do molde ⇒ `custo: null` | `evidence/F41_CUSTO_DA_FRENTE/AT-021.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-021.log` |
| AT-022 | continuidade: suítes da s1, da s2 e da F23 | `evidence/F41_CUSTO_DA_FRENTE/AT-022.antes.log` (verde: continuidade) | ✅ (62 testes) | `evidence/F41_CUSTO_DA_FRENTE/AT-022.log` |
| AT-023 | `--regenerar` duas vezes ⇒ mesmos bytes (G10) | `evidence/F41_CUSTO_DA_FRENTE/AT-023.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-023.log` |

`Antes` = os testes da s3 rodando contra o código de `origin/main` (`fc51a74`), uma classe por AT; `ANTES-s3.log` tem a primeira passada da classe inteira, antes dos testes da revisão. Sabotagens:
as 8 do DESIGN 1.1 e as 2 da revisão (`REVISAO-S3-R1.sabotagem.log`, `REVISAO-S3-R1-RODADA2.sabotagem.log`). Todas
foram pegas. As evidências estão em `evidence/F41_CUSTO_DA_FRENTE/`.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele ficam as 10 sabotagens e a revisão externa do código, em 2 rodadas.

---

## Advisor Ledger

Revisão adversarial do código da s3, 2 rodadas (teto 3), ledger `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md`:

| Rodada | Achados | Decisão | Custo |
|---|---|---|---|
| 1 (`EXTERNAL_REVIEW_20261205-154626`) | — | sem resultado: faltava a chave da OpenRouter no ambiente (exit 65); refeita | US$ 0,0000 |
| 1 (`EXTERNAL_REVIEW_20261205-154933`) | R1 HIGH, R2 MED, N1 HIGH (auditor) | R1 e R2 aplicadas com teste e sabotagem; N1 rebatida com evidência | US$ 0,0182 |
| 2 (`EXTERNAL_REVIEW_20261205-160031`) | R1 MED | aplicada com teste e sabotagem; `sdd-fluxo loop` = PRONTO | US$ 0,0041 |
| 3 (`EXTERNAL_REVIEW_20261205-223212`) | R1 MED, R2 MED | aplicadas com teste, vermelho antes (`REVISAO-S3-R3.antes.log`); `sdd-fluxo loop` = PRONTO | US$ 0,0035 |
| 4 (`EXTERNAL_REVIEW_20261205-223959`, confirmação do código da rodada 3) | R1 MED, N1 MED (auditor) | aplicadas com teste, vermelho antes (`REVISAO-S3-R4.antes.log`); a classe inteira fechada: linha na forma exata e tabela contígua; `sdd-fluxo loop` = PRONTO | US$ 0,0032 |
| confirmação (código final) | — | passada sobre o código final, para o `--conferir` da release | ver o ledger |

O revisor `codex` está incluído na assinatura. O custo é só o do auditor: US$ 0,0290 nas rodadas 1 a 4.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S17 (dado de fora validado antes de usar) | aplicado | o `CUSTO_FRENTE` lido do git só entra no envio se passar pelo `--quadro`: células no molde exato, somas conferidas, nome de fase no padrão do `marca-fase.sh`; o resto vira `custo: null` (AT-021) |

---

## Final Status

Build completo, com 22 testes novos (AT-013 a AT-023), vermelhos no código de `origin/main`. As 10 sabotagens foram
pegas, e as suítes da s1, da s2 e da F23 continuam verdes (62 testes). A revisão externa terminou PRONTO na rodada 4 (a 4ª foi a confirmação do código da 3ª); o raio de impacto da release achou três textos do starter fora de passo, consertados antes do OK.

---

## Next Step

**Ready for:** `/sdd-release F41_CUSTO_DA_FRENTE` (s3)
