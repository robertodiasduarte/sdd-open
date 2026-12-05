# BUILD REPORT: F41, custo da frente

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Date** | 2026-12-04 |
| **DEFINE** | [DEFINE_F41_CUSTO_DA_FRENTE.md](../features/DEFINE_F41_CUSTO_DA_FRENTE.md) (1.2) |
| **DESIGN** | [DESIGN_F41_CUSTO_DA_FRENTE.md](../features/DESIGN_F41_CUSTO_DA_FRENTE.md) (1.3) |
| **Status** | Complete |

---

## Summary

O custo de cada feature já saía no `CUSTO_<FEATURE>.md` (F23). Faltavam o total da frente, o modelo em cada linha,
preços reais e um aviso quando a sessão não está na pasta da frente. Agora, tudo no `sdd/bin/custo-feature.sh`, sem
contador novo:

- **Modelo por linha:** cada linha de fase e a `revisão` ganham sub-linhas `↳ modelo <agente> · <modelo>`; o valor é
  arredondado uma vez e a diferença vai para `↳ arredondamento`, para as sub-linhas fecharem com a linha (G09).
- **Total da frente:** `--frente <ID>` soma os `CUSTO_<FEATURE>.md` gravados das features da fila (`roadmap.sh estado
  --json`), por feature e por modelo, e grava `sdd/reports/CUSTO_FRENTE_<ID>.md`; feature sem relatório entra como
  `n/d` na lista; `--ficha` troca a linha `- Custo da frente` da ficha (sempre uma só, G10). Nada vai ao quadro.
- **Preços do projeto:** `sdd/precos/precos.tsv` e `precos-cache.tsv`, copiados da página oficial com URL e data, lidos
  por cima da tabela do registry; a pasta fica fora do pacote (lista de permissão do `.gitattributes`). Modelo sem preço
  sai na seção `Modelos sem preço` e vira CONCERNS na release, sem bloquear.
- **Sessão fora da pasta:** fase com marca e sem sessão na pasta dá o aviso `⚠️ Sessão fora da pasta` com o conserto;
  `--dir-sessoes <agente>=<pasta>` aponta à mão a pasta das sessões (o `--dir` dos leitores). Nenhuma sessão é
  atribuída pelo horário.
- `sdd-release` 2.27.0 (pré-voo e Encerramento), `sdd-new-session` 1.14.0, `MARCA_FASE.md` e a doc EN e PT com a regra
  "conduza a frente numa sessão aberta na pasta dela".

Fora do escopo: quadro publicado, plataforma, F23 e exits ou formatos que outras skills leem.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `--frente` precisa de git | LM-006 | ✔ tratado | o teste monta um repositório git temporário com a fila na `main` |
| `sdd/precos/` fora do pacote | LM-045 | N.A. | a pasta é para ficar fora; o gate prova com `test ! -e $P/sdd/precos` |
| arquivo fora do pacote no gate | LM-050 | ✔ tratado | o teste da tabela real lê o checkout; a suíte rodou também num clone |
| `MANIFEST.txt` | LM-037 | ✔ tratado | `tests/test_f41_custo_da_frente.py` no manifest; `publish-gate` sobre o pacote montado |
| versão de skill nos testes | LM-061 | ✔ tratado | 11 testes trocados de 2.26.0/1.13.0 para 2.27.0/1.14.0 |
| leitor de Markdown por regex | LM-062 | ✔ tratado | o `--frente` só aceita o molde exato que o próprio script escreve; linha forjada é ignorada (AT-002) |
| número longo no pacote | LM-012 | N.A. | nenhum número longo nos arquivos do pacote |

---

## Candidatos ao playbook

nenhum candidato nesta build

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 12 itens no manifest; 1 script alterado, 2 tabelas novas, textos de 2 skills, fragmento e docs |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo do Define à Release (Roberto, 04/12/2026) |
| Refatorar | ligado |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | tabela de sabotagens | os trechos citavam nomes provisórios (`soma_frente(tot, c)`, `FALTA_RELATORIO`, `res_pago`, `fases_vazias`) | revisar a spec | DESIGN 1.2 com os trechos do código |
| 2 | `tests/test_f23_custo.py` | o DESIGN dizia "sem mudança"; o teste que fixava a lista exata de linhas passou a ignorar as sub-linhas `↳` | revisar a spec | DEFINE 1.2 e DESIGN 1.2; as linhas de antes seguem iguais |
| 3 | `sdd-new-session` | a regra da pasta ia na última linha do Passo 3; o gate pegou 2 testes (F16, F17) que fixam essa linha como texto curto | revisar a spec | a linha volta ao texto original (já manda continuar na pasta da frente); a regra fica no "Por que"; DESIGN 1.3 |

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/precos/precos.tsv` | ✅ |
| `sdd/precos/precos-cache.tsv` | ✅ |
| `tests/test_f41_custo_da_frente.py` | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`; o `sdd/config.yaml` desta frente é local e só liga o fluxo autônomo)
tipos: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** exit 0 em `5f92f5f` (sobre a v2.42.0, depois da revisão) — 3.685 testes verdes (10 pulados), mais os 24 da F41 em passada própria · `evidence/F41_CUSTO_DA_FRENTE/GATE.log`. Antes da revisão, exit 0 em `e104d92` (3.684 testes). Antes: o gate sobre `d959434` saiu 2 com 3 falhas da F41 (`test_windows`: o `--frente` chamava o `roadmap.sh` com `bash` pelo nome; `test_f16_textos` e `test_f17_textos`: a última linha da `sdd-new-session`), consertadas em `e104d92` com o vermelho em `GATE-R1.antes.log` e o verde em `GATE-R1.log`. Duas tentativas anteriores foram interrompidas pelas pausas (uma atravessou o sono do Mac) e não contam. Suíte também num clone limpo (LM-050), sem o `sdd/config.yaml` local: 3.684 verdes (10 pulados) · `evidence/F41_CUSTO_DA_FRENTE/CLONE.log`

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | `--frente` soma as features da fila por feature e por modelo e grava `CUSTO_FRENTE_<ID>.md` | `evidence/F41_CUSTO_DA_FRENTE/AT-001.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-001.log` |
| AT-002 | feature sem relatório ou linha `n/d` ⇒ `x + n/d`, nunca zero; relatório anterior à F41 entra como `sem modelo` | `evidence/F41_CUSTO_DA_FRENTE/AT-002.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-002.log` |
| AT-003 | ID inválido, frente fora da fila ou fila ilegível ⇒ 64 com a causa; nenhuma feature com relatório ⇒ 2 (`SEM DADOS`); nada gravado | `evidence/F41_CUSTO_DA_FRENTE/AT-003.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-003.log` |
| AT-004 | sub-linhas `↳ modelo` fecham com a linha, com `↳ arredondamento` | `evidence/F41_CUSTO_DA_FRENTE/AT-004.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-004.log` |
| AT-005 | linhas, colunas, valores e exits da F23 iguais | `evidence/F41_CUSTO_DA_FRENTE/AT-005.antes.log` (verde, shall continue to) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-005.log` |
| AT-006 | `sdd/precos` por cima do registry, com URL e data; fora do pacote | `evidence/F41_CUSTO_DA_FRENTE/AT-006.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-006.log` |
| AT-007 | modelo sem preço ⇒ seção `Modelos sem preço`; CONCERNS na release | `evidence/F41_CUSTO_DA_FRENTE/AT-007.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-007.log` |
| AT-008 | fase com marca e sem sessão na pasta ⇒ aviso com o conserto | `evidence/F41_CUSTO_DA_FRENTE/AT-008.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-008.log` |
| AT-009 | `--dir-sessoes` lê a pasta apontada; valor inválido ⇒ 64 com a causa | `evidence/F41_CUSTO_DA_FRENTE/AT-009.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-009.log` |
| AT-010 | regra nas skills e na doc; `--ficha` troca a linha; `quadro --json` igual | `evidence/F41_CUSTO_DA_FRENTE/AT-010.antes.log` (vermelho) | ✅ | `evidence/F41_CUSTO_DA_FRENTE/AT-010.log` |

`Antes` = cada AT rodando o teste final contra a árvore de `origin/main` (`ANTES.log` tem o resumo); o AT-005 é
`shall continue to` e passa antes por definição. Sabotagens (`SABOTAGENS.log`, um `AT-nnn.sabotagem.log` por AT):
AT-001, AT-002, AT-004, AT-006, AT-008, AT-009 e AT-010, todas pegas.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as 7 sabotagens e a revisão externa do código na Release.

---

## Advisor Ledger

Revisão adversarial do código na Release, 3 rodadas (teto 3), ledger `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md`:

| Rodada | Achados | Decisão | Custo |
|---|---|---|---|
| 1 (só `--paths`; não vale para a release) | R1 MED, N1 HIGH, N2 MED | 3 rebatidos com evidência | US$ 0,0107 |
| 2 (diff inteiro) | R1 HIGH, R2 MED, N1 HIGH | R1 e R2 rebatidos (R1 refutado também pelo desempate); N1 aplicado em `3ff05e8` (feature que a fila aceita e o `FEATURE_RE` recusa sumia da frente), `dano: sim`, teste vermelho antes e sabotagem pega | US$ 0,6213 |
| 3 (diff inteiro) | R1 MED, R2 MED (os mesmos da 2) | rebatidos; `sdd-fluxo loop` = PRONTO; `--conferir` confere | US$ 0,0036 |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S17 dado de terceiros | aplicado | nome de modelo, agente e feature fora do molde vira `?` ou é recusado; o somador só aceita o molde exato; nenhum texto de sessão nem caminho no relatório (AT-001, AT-002, AT-004) |
| S10 segredo guardado errado | recusado | a feature não guarda nem lê segredo; as tabelas de preço são públicas |

---

## Final Status

Build completo: 24 testes da F41 verdes (23 do Build e 1 da revisão R2) (vermelhos antes, menos o AT-005, que é `shall continue to`), 7 sabotagens
pegas (mais 1 da revisão), suítes da F23 verdes. Verify Gate `--strict` verde em `5f92f5f`: 3.685 testes (10 pulados).

---

## Next Step

**Ready for:** `/sdd-release F41_CUSTO_DA_FRENTE`
