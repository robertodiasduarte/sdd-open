# BUILD REPORT: KB_ACERTOS_s1 (F107 s1)

> Treze regras das bases NBC ficaram mais exatas, uma regra nova cobre os itens 19A e 19B da NBC TG 40, e a Revisão NBC 31 aponta para o
> CFC. A conferência no texto oficial achou 3 divergências durante o Build; as três foram corrigidas por decisão do Roberto.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s1 |
| **Date** | 2026-12-30 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_KB_ACERTOS_s1.md](../features/DEFINE_KB_ACERTOS_s1.md) (1.2, 10 ATs) |
| **DESIGN** | [DESIGN_KB_ACERTOS_s1.md](../features/DESIGN_KB_ACERTOS_s1.md) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 12/12, mais a correção de 3 regras depois da conferência |
| **Files Created** | 1 regra, 1 arquivo de teste e as evidências |
| **Lines of Code** | nenhum programa mudou; 413 linhas de teste novo, o resto é texto das bases e a semente gerada |
| **Build Time** | 1 dia (2026-12-30) |
| **Tests Passing** | Verify Gate exit 0; os 25 testes da fatia verdes; suíte inteira em Verification Results |
| **Agents Used** | 2 conferentes em contexto fresco |

---

## Landmines lidas no build

Varredura em 2026-12-30 por semente, sabotagem, `export-ignore`, `MANIFEST`, versão, `log.md` e clone.

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | validador e revisor rodam como na máquina do aluno (AT-008); o sentido é conferido por agente fresco (AT-007) |
| Asserção que não avalia nada | LM-002 | ✔ tratado | vermelho medido antes da mudança e 11 sabotagens |
| Sabotagem que apaga conserto não salvo | LM-009 | ✔ tratado | commit antes; cada sabotagem num clone próprio |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | `publish-gate` verde |
| Módulos ao mesmo tempo derrubam teste de tempo | LM-031 | ✔ tratado | suíte com 4 unidades por vez, numa cópia; vermelho visto com carga é conferido sozinho |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | tarefa 12 |
| Versão em lugar esquecido | LM-061 | ✔ tratado | `check-versions.py` com a última tag, no gate |
| Editar com a suíte rodando | LM-070 | ✔ tratado | a suíte roda num clone |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sabotagem.sh` `export-ignore` `sdd/kb/`
regra: o `sabotagem.sh` monta a cópia com `git archive`, que deixa `sdd/kb/` de fora; a sabotagem de uma base sai como erro de uso ("não é um arquivo comum na cópia"), e parece chamada errada. **Do instead:** para arquivo fora do pacote, sabote num `git clone` do último commit, um por sabotagem, com a execução limpa antes.
evidencia: sdd/reports/evidence/KB_ACERTOS_s1/AT-001.sabotagem.log
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sdd/kb/` `conferencia` `ensaio` `DESIGN`
regra: ensaiar o texto de uma regra com a conferência simulada deixa a divergência aparecer só no Build, com o texto já decidido: aqui, 3 de 14 regras voltaram ao curador. **Do instead:** rode a conferência em contexto fresco contra o texto oficial ainda no Define, antes de pedir a decisão.
evidencia: sdd/reports/evidence/KB_ACERTOS_s1/conferencia-rodada-1.json
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Notes |
|---|------|-------|--------|-------|
| 1 e 2 | testes da fatia e ajuste das 8 ordens da F93 | (direct) | ✅ Complete | vermelho antes, em `evidence/KB_ACERTOS_s1/AT-*.antes.log` |
| 3 a 8 | as 6 bases NBC | (direct) | ✅ Complete | anexo do DESIGN com a data 2026-12-30 |
| 9 | `sdd/kb/_index.yaml` | (direct) | ✅ Complete | 7 datas |
| 10 | conferência das 14 regras | @general-purpose, 2 agentes frescos | ✅ Complete | rodada 1: 11 conferem, 3 divergem; rodada 2, outro agente: as 3 corrigidas conferem |
| 11 | `sdd-nbc-review` 1.4.2 | (direct) | ✅ Complete | semente gerada sobre a publicada na v2.77.0 |
| 12 | `MANIFEST.txt` | (direct) | ✅ Complete | linha posta à mão, como o DESIGN previa |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 12 tarefas, texto já pronto no anexo, uma tarefa depende da outra |
| Recomendação | default — o conteúdo já estava ensaiado |
| Decisão do usuário | default, pelo plano apresentado e aprovado por Roberto Dias Duarte, 2026-12-30 |
| Refatorar | ligado (padrão); nada a refatorar: nenhum programa mudou |

revisão do DESIGN: dispensável (2 arquivos novos, sem superfície de segurança no manifest)

---

## Drift detectado

nenhum prompt fora do inventário.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/kb/nbc-instrumentos-financeiros/rules/TG40-19A-OPCAO-DE-VENDA.md` | 26 | (direct) | ✅ | a regra nova |
| `tests/test_f107_bases_s1.py` | 413 | (direct) | ✅ | 25 testes |

---

## Verification Results

### Lint e tipos

lint: slot vazio

### Testes

| Test | Result |
|------|--------|
| Verify Gate (6 módulos, 12 bases, semente, versões) | ✅ exit 0 |
| `publish-gate` sobre o pacote montado | ✅ verde |
| `docs-varredura` | ✅ verde |
| Suíte inteira sobre o código final | 5619 testes: 5600 verdes, 18 pulados, 1 falha que não é desta fatia: `test_python_resolver.Limpeza` falha igual na main sem ela (790065f0), nesta máquina, e o `publish-gate` da main está verde no GitHub |

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (instalar: `python3 -m pip install lizard`)

### Duplicação

- não medido: jscpd ausente (instalar: `npm install -g jscpd`)

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | A conferência achou 3 divergências: `TG12-26-QUANDO` (lista de exceções parecia completa), `TG25-45-VALOR-PRESENTE` (título limitava ao longo prazo) e `TG36-4-DISPENSA` (faltava o item 4A) | corrigidas com os textos aceitos por Roberto Dias Duarte em 2026-12-30; DEFINE 1.2 | uma rodada a mais |
| 2 | O `sabotagem.sh` não alcança `sdd/kb/`, que fica fora do `git archive` | mesmo procedimento em clones; 11 de 11 sabotagens pegas | pequeno |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| 3 regras diferentes do anexo | a conferência no texto oficial divergiu, e o DESIGN manda levar ao Roberto | o anexo fica como registro do ensaio; vale o texto das bases |
| O teste passa a aceitar o título novo da `TG25-45-VALOR-PRESENTE` | o título mudou por decisão | só nesse item; nos outros, título diferente reprova |

---

## Ressalvas que ficam para outra frente

Nenhuma muda a conclusão de uma regra:

- `patterns/encerrar-provisoes.md`, passo 3 (nbc-receitas-e-passivos), ainda diz "desconte o longo prazo se for material"; o título da
  `TG25-45-VALOR-PRESENTE` já não limita ao longo prazo.
- `TG12-26-QUANDO`: lida às pressas, a exceção pode parecer valer para todo item não monetário; o item 10 diz "nem todo".
- `TG25-45-VALOR-PRESENTE`: não conta que o item 47 remete à NBC TG 12.
- `TG36-4-DISPENSA`: a consulta do item 4(a)(i) inclui os sócios sem direito a voto.
- As da rodada 1 sobre as outras regras estão no campo `nota` de `evidence/KB_ACERTOS_s1/conferencia-14-regras.json`.

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (conteúdo das bases, com a semente gerada e os testes)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | As 13 regras alteradas (itens 01 a 03, 08 a 11, 13 a 16, 18 e 19) **shall** trazer o texto e o localizador da coluna "Depois" e não trazer mais o trecho trocado da coluna "Hoje", com um teste por item | `evidence/KB_ACERTOS_s1/AT-001.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-001.log`, `evidence/KB_ACERTOS_s1/AT-001.sabotagem.log` |
| AT-002 | A regra `TG40-19A-OPCAO-DE-VENDA` (item 04) **shall** ter a fonte, o localizador, o status e a vigência da tabela, os 4 dados do item 19A, os 3 do item 19B e o aviso de que a exigência já existe na NBC TG 26 | `evidence/KB_ACERTOS_s1/AT-002.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-002.log` |
| AT-003 | As 6 linhas `REVNBC31` (item 05) **shall** apontar para o PDF do CFC, com SHA-256, data, método e indicação de cópia permanente, e a origem, a data e o SHA-256 anteriores **shall** ficar no `log.md` | `evidence/KB_ACERTOS_s1/AT-003.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-003.log` |
| AT-004 | Os 2 catálogos do item 06 **shall** trazer a leitura das retificações com o endereço do Diário Oficial e não listá-las entre o que não foi lido | `evidence/KB_ACERTOS_s1/AT-004.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-004.log` |
| AT-005 | O campo `updated` (item 07) **shall** ter as datas da tabela nas 7 bases listadas e o valor da v2.76.0 nas demais bases NBC e nas RTC | `evidence/KB_ACERTOS_s1/AT-005.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-005.log` |
| AT-006 | **While** a s2 da F103 não estiver publicada na fila (item 20), o Verify Gate **shall** reprovar | `evidence/KB_ACERTOS_s1/AT-006.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-006.log` |
| AT-007 | **When** o texto das 14 regras fica pronto, um agente em contexto fresco **shall** ler cada uma contra o texto oficial e gravar o item lido, o resultado e a impressão do texto em `sdd/reports/evidence/KB_ACERTOS_s1/conferencia-14-regras.json`; regra ausente, divergente ou mudada depois da leitura **shall** reprovar o teste | `evidence/KB_ACERTOS_s1/AT-007.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-007.log`, `evidence/KB_ACERTOS_s1/conferencia-14-regras.json` |
| AT-008 | **When** o aluno com as bases da v2.76.0 traz os 14 itens, em 8 ordens diferentes, a base dele **shall** passar no `validate_kb.py` depois de cada decisão, sem recusa e sem item sobrando | `evidence/KB_ACERTOS_s1/AT-008.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-008.log` |
| AT-009 | **If** uma mudança de regra ou de catálogo não tem no `log.md` o antes, o depois, a fonte, a data, quem decidiu e o motivo, ou uma entrada antiga difere da v2.76.0, **then** o teste **shall** reprovar e dizer a base e o item | `evidence/KB_ACERTOS_s1/AT-009.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-009.log` |
| AT-010 | The system **shall continue to** manter byte a byte as regras NBC fora da lista, inclusive as dos itens 12 e 17, com o mesmo status e `conflito_com` nas alteradas; aprovar todas as bases no validador; manter a semente igual às bases, `PENDENTE DE REVISÃO` nos índices, e as bases RTC e do IRPF, `scripts/motor_revisao.py` e a `sdd-kb` sem mudança desta fatia | `evidence/KB_ACERTOS_s1/AT-010.antes.log` | true | `evidence/KB_ACERTOS_s1/AT-010.log`, `evidence/KB_ACERTOS_s1/AT-010-conteudo.log` (a comparação byte a byte) |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/KB_ACERTOS_s1/GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

A revisão externa do código não foi rodada: a `sdd-release` pede a revisão ou uma dispensa com motivo, e essa decisão é do Roberto.

---

## Next Step

`sdd-release`: publicar os acertos das bases NBC, com o OK do Roberto.
