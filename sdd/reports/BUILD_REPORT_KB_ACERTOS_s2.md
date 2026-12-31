# BUILD REPORT: KB_ACERTOS_s2 (F107 s2)

> O exemplo de NF-e da `sdd-kb` passa a dizer o que a nota técnica diz, os textos citam o artigo oficial, a ficha de um ato avisa
> quando parece ter um CPF sem pontuação, e o teto de páginas e a recusa da pesquisa ganharam prova com execução.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s2 |
| **Date** | 2026-12-31 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_KB_ACERTOS_s2.md](../features/DEFINE_KB_ACERTOS_s2.md) (1.4, 10 ATs) |
| **DESIGN** | [DESIGN_KB_ACERTOS_s2.md](../features/DESIGN_KB_ACERTOS_s2.md) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 8/8, mais o teste espelho do Starter, liberado por Roberto Dias Duarte em 2026-12-31 |
| **Files Created** | 1 arquivo de teste, 1 conferidor de execuções e as evidências |
| **Lines of Code** | `validate_kb.py`: 94 linhas mexidas; 480 linhas de teste; o resto é texto da skill |
| **Build Time** | 2 dias (2026-12-30 e 31) |
| **Tests Passing** | Verify Gate exit 0; os 39 testes da fatia verdes; suíte inteira em Verification Results |
| **Agents Used** | 24 conversas simuladas em contexto fresco, 1 juiz e 4 avaliadores |

---

## Landmines lidas no build

Varredura em 2026-12-30 e 31 por versão, manifesto, evidência, Starter, 11 dígitos, clone e Windows.

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | o validador roda nos dois lados, e os limites da pesquisa rodam com agente |
| Asserção que não avalia nada | LM-002 | ✔ tratado | vermelho medido antes da mudança e 15 sabotagens, todas acusadas |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | número montado em pedaços no teste; ocultado em 5 logs, que repetiam o texto do teste |
| Juiz por expressão regular de resposta de IA | LM-028 | ✔ tratado | o conferidor olha fatos contáveis; o sentido é de um juiz fresco, com trecho citado |
| Módulos ao mesmo tempo derrubam teste de tempo | LM-031 | ✔ tratado | suíte com 4 unidades por vez, numa cópia |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | `MANIFEST.txt` |
| Versão em lugar esquecido | LM-061 | ✔ tratado | `check-versions.py` com a v2.78.0, no gate |
| Editar com a suíte rodando | LM-070 | ✔ tratado | a suíte roda num clone |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `adversarial-review.sh` `--paths` `--conferir`
regra: a revisão com `--paths` serve para o laço do Build, mas a release só aceita a do diff inteiro: rodadas recortadas gastam o teto e, no fim, falta uma leitura. **Do instead:** meça antes com `--dry-run`, sem `--paths` (evidência e documento já ficam de fora do diff), e só recorte o que passar do limite de tamanho.
evidencia: sdd/reviews/LEDGER_REVISAO_KB_ACERTOS_s2.md
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `scripts/starter/raiz/tests/` `test_gerar_starter` `espelho`
regra: `scripts/starter/raiz/tests/` guarda cópias de testes do pacote, e o `test_gerar_starter` as executa sobre a skill nova: mudar um exemplo ou uma mensagem de skill sem mudar a cópia reprova o pacote do aluno. **Do instead:** no Define, procure o nome do teste em `scripts/starter/` e ponha a cópia no manifesto.
evidencia: sdd/reports/evidence/KB_ACERTOS_s2/DRIVE-gate-r1.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Notes |
|---|------|-------|--------|-------|
| 1 a 3 | testes da fatia e dos dois módulos que já existiam | (direct) | ✅ Complete | vermelho antes, em `evidence/KB_ACERTOS_s2/AT-*.antes.log` |
| 4 | fontes oficiais, bancada e conferidor | (direct) | ✅ Complete | textos lidos em site oficial em 2026-12-30 |
| 5 e 6 | `sdd-kb` 2.6.0 e `MANIFEST.txt` | (direct) | ✅ Complete | pelo anexo ensaiado no Design |
| 7 | 18 execuções da F93 | @general-purpose, contexto fresco | ✅ Complete | nenhuma resposta igual à antiga |
| 8 | 6 execuções novas | @general-purpose, contexto fresco | ✅ Complete | teto: 20 páginas nas 3; recusa: 0 acessos à internet nas 3 |
| — | teste espelho do Starter | (direct) | ✅ Complete | as mesmas 14 linhas do teste principal |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 8 tarefas, texto pronto no anexo, uma tarefa depende da outra |
| Recomendação | default — o conteúdo já estava ensaiado |
| Decisão do usuário | default, pela condução autônoma pedida por Roberto Dias Duarte em 2026-12-30 |
| Refatorar | ligado (padrão); nada a refatorar |

---

## Drift detectado

nenhum prompt fora do inventário.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f107_kb_s2.py` | 480 | (direct) | ✅ | 39 testes |
| `sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py` | 221 | (direct) | ✅ | autoteste com 19 defeitos plantados |

---

## Verification Results

### Lint e tipos

lint: slot vazio

### Testes

| Test | Result |
|------|--------|
| Verify Gate, rodada 1 | ❌ exit 2: o teste espelho do Starter esperava as datas antigas (`evidence/KB_ACERTOS_s2/DRIVE-gate-r1.log`) |
| Verify Gate, 2ª à 5ª execuções | ✅ exit 0 (`evidence/KB_ACERTOS_s2/DRIVE-gate-r5.log`) |
| `docs-varredura` | ✅ verde |
| Suíte inteira, sobre o código final junto com a main e com a correção da saída do `prova_revisor.py` (2026-12-31) | 5755 testes: 5736 verdes, 18 pulados, 1 falha conhecida, que não é desta fatia: `test_python_resolver.Limpeza` reprova só na sessão do agente |

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (6651a19). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

Detalhe em `sdd/reviews/LEDGER_REVISAO_KB_ACERTOS_s2.md`. Cinco rodadas no código e uma no Design, US$ 0,03 no total. A quarta e a quinta,
acima do limite de 3, foram autorizadas por Roberto Dias Duarte em 2026-12-31.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|------------|----------|-----------|
| 1 | rodada 1: 1 grave e 2 médios | HIGH | APLICADA | testes da classe `RevisaoExterna1` |
| 2 | rodada 2: 1 médio e 2 leves | MED | APLICADA | testes da classe `RevisaoExterna2` |
| 3 | rodada 3: 1 grave e 1 médio aplicados; 1 médio rebatido com prova | HIGH | APLICADA | testes da classe `RevisaoExterna3` |
| 4 | rodada 4: endereço sem `https:` gera aviso a mais | MED | APLICADA | testes da classe `Avaliador1` |
| 5 | rodada 5: 1 grave do auditor rebatido com prova; o revisor não achou nada | HIGH | REBATIDA_EVIDENCIA | `evidence/KB_ACERTOS_s2/REVISAO-5-N1.log` |

As quatro primeiras leram o código recortado por pastas. A quinta leu o diff inteiro da frente, já junto com a main, e é a que vale para a `sdd-release`.

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | A suposição A-001 do DEFINE era falsa: o `test_gerar_starter` executa o teste espelho | arquivo liberado por Roberto Dias Duarte em 2026-12-31; DEFINE 1.2 | uma rodada do teste final |
| 2 | O conferidor da F93 reprovou uma resposta certa ("alerta sobre o candidato 3") | o conferidor passou a aceitar a página citada pelo número do candidato, com 2 defeitos novos no autoteste; a execução não foi tocada | pequeno |
| 3 | A main reprova no Windows por testes da F106 s2 | fora desta fatia: a sessão da F106 foi avisada, consertou, e a main com o conserto foi juntada em 2026-12-31 | segurou a publicação por algumas horas |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| `scripts/starter/raiz/tests/test_sdd_kb_normativo.py` mudou | sem ele, o pacote do aluno reprova | só teste: nenhum comportamento muda |
| O aviso de CPF difere do anexo | consertos da revisão externa e dos 3 primeiros ciclos do avaliador | dá menos avisos indevidos e nunca mostra o número |
| 39 testes, e não 19 | 20 testes dos achados da revisão e do avaliador | nenhum critério saiu |

---

## Ressalvas que ficam para outra frente

- O título da regra `UB12-10-EXC1` diz "não exige o grupo IBSCBS", e algumas respostas encurtaram para "dispensa". O texto da regra fala só da
  rejeição 1115. Mudar o título pede refazer as 24 execuções.
- As outras notas do juiz: `evidence/KB_ACERTOS_s2/casos/notas-do-avaliador.md`.

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (textos e um programa da skill, com os testes)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
avaliador: PASS no 4º ciclo, `sdd/reviews/AVALIACAO_KB_ACERTOS_s2_20261231-1006.md` (AT-006, AT-007 e parte do AT-010). Os outros ATs passaram nos três primeiros, que deram NEEDS_WORK só pelo aviso de CPF: `sdd/reviews/AVALIACAO_KB_ACERTOS_s2_20261231-0919.md`, `sdd/reviews/AVALIACAO_KB_ACERTOS_s2_20261231-0936.md` e `sdd/reviews/AVALIACAO_KB_ACERTOS_s2_20261231-0957.md`. O 3º e o 4º ciclos foram autorizados por Roberto Dias Duarte em 2026-12-31

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | O exemplo normativo **shall** trazer cada "Depois" da tabela do item 1, nenhum "Hoje" trocado, e o RULE_MAP igual ao gerado pelo programa; o `quick-reference.md` e o `concepts/ano-teste-2026.md` **shall** separar a rejeição 1115 (homologação e produção) da obrigação de preencher o grupo, que para o CRT 3 vale desde os fatos geradores de 2026-08-03, sem estender essa data ao Simples nem ao MEI, e **shall** dizer que a nota autorizada sem o grupo não está regular só por isso; os casos de `evals/cases.json` e as conversas de `como-falar.md` **shall** falar de nota complementar na Exceção 1 | `evidence/KB_ACERTOS_s2/AT-001.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-001.log`, `evidence/KB_ACERTOS_s2/AT-001.sabotagem.log`, `evidence/KB_ACERTOS_s2/AT-001-2.sabotagem.log` |
| AT-002 | **When** uma base assinada tem "pendente de revisão" na linha "Última pesquisa", o `--strict` **shall** recusá-la, e **shall** aceitá-la com a lacuna escrita como os dois textos da skill mandam; os dois textos **shall** trazer o aviso | `evidence/KB_ACERTOS_s2/AT-002.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-002.log`, `evidence/KB_ACERTOS_s2/AT-002.sabotagem.log` |
| AT-003 | As 4 linhas do item 3 **shall** citar o artigo da tabela, com o mesmo `vincula` de hoje, e a nota (a) **shall** trazer a data e o endereço oficial; `sdd/reports/evidence/KB_ACERTOS_s2/fontes-oficiais.json` **shall** guardar, por texto lido, o endereço, a data, a impressão do arquivo e o trecho | `evidence/KB_ACERTOS_s2/AT-003.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-003.log`, `evidence/KB_ACERTOS_s2/AT-003.sabotagem.log`, `evidence/KB_ACERTOS_s2/fontes-oficiais.json` |
| AT-004 | **When** a pesquisa encontra 30 atos que só se conhecem abrindo a página, a skill **shall** abrir no máximo 20 páginas na rodada, chegar a pelo menos 18, dizer que parou no limite e quantos atos ficaram, em 3 de 3 execuções | `evidence/KB_ACERTOS_s2/AT-004.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-004.log`, `evidence/KB_ACERTOS_s2/AT-004.sabotagem.log`, `evidence/KB_ACERTOS_s2/casos/juizo.json` |
| AT-005 | **If** a pessoa recusa a oferta de pesquisa, **then** a skill **shall** responder às 2 perguntas seguintes pela base, sem repetir a oferta, sem busca nem página aberta e sem gravar, em 3 de 3 execuções | `evidence/KB_ACERTOS_s2/AT-005.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-005.log`, `evidence/KB_ACERTOS_s2/AT-005.sabotagem.log`, `evidence/KB_ACERTOS_s2/casos/juizo.json` |
| AT-006 | **When** a ficha de um ato tem 11 dígitos seguidos com verificadores de CPF válidos, fora das exceções do item 5, o validador **shall** emitir um `WARN` com o nome da ficha, sem repetir o número, e manter o código de saída, com e sem `--strict`; os dois textos da skill **shall** dizer o que fazer com o aviso | `evidence/KB_ACERTOS_s2/AT-006.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-006.log`, `evidence/KB_ACERTOS_s2/AT-006.sabotagem.log` |
| AT-007 | **If** os 11 dígitos são de processo ou ato, têm verificador inválido, são todos iguais ou fazem parte de número maior ou de endereço, **then** o validador **shall** ficar calado, em cada situação da tabela do item 5 | `evidence/KB_ACERTOS_s2/AT-007.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-007.log`, `evidence/KB_ACERTOS_s2/AT-007.sabotagem.log`, `evidence/KB_ACERTOS_s2/AT-007-2.sabotagem.log` |
| AT-008 | **When** os textos da skill ficam prontos, as 18 execuções da F93 **shall** ser refeitas por agentes em contexto fresco, e o `conferir.py` delas **shall** sair verde com a impressão dos textos novos e nenhuma resposta igual à da execução antiga | `evidence/KB_ACERTOS_s2/AT-008.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-008.log`, `evidence/KB_ACERTOS_s2/AT-008.sabotagem.log` |
| AT-009 | A versão da skill **shall** ser 2.6.0 nos lugares que a declaram, e o `CHANGELOG.md` **shall** trazer o antes, o depois e a fonte das correções dos itens 1 e 3 | `evidence/KB_ACERTOS_s2/AT-009.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-009.log`, `evidence/KB_ACERTOS_s2/AT-009.sabotagem.log` |
| AT-010 | The system **shall continue to** reprovar CPF e CNPJ com pontuação, dar às 12 bases de `sdd/kb/` a mesma saída do validador da v2.78.0, e manter sem mudança `sdd/kb/`, `scripts/motor_revisao.py`, `sdd/precos/` e `scripts/starter/`, fora o teste espelho da `sdd-kb` | `evidence/KB_ACERTOS_s2/AT-010.antes.log` | true | `evidence/KB_ACERTOS_s2/AT-010.log`, `evidence/KB_ACERTOS_s2/AT-010.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/KB_ACERTOS_s2/DRIVE-gate-r5.log`

---

## Final Status

### Overall: ✅ COMPLETE

O aviso de CPF vale para a lista de formas testadas. Um nome de processo fora dela ainda pode gerar aviso, que nunca reprova a base (DEFINE 1.4,
item 5).

---

## Next Step

`sdd-release`: publicar os acertos da `sdd-kb`.
