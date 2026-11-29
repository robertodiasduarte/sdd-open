# BUILD REPORT: F32 — KB Wiki

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F32_KB_WIKI |
| **Date** | 2026-11-28 |
| **DEFINE** | [DEFINE_F32_KB_WIKI.md](../features/DEFINE_F32_KB_WIKI.md) (1.4) |
| **DESIGN** | [DESIGN_F32_KB_WIKI.md](../features/DESIGN_F32_KB_WIKI.md) (1.9) |
| **Status** | Complete |

---

## Summary

A `sdd-kb` passa de 2.2.5 para 2.3.0 com o ciclo de manutenção do "LLM Wiki": `log.md` só de acréscimo, checks de
órfão, link quebrado, formato e ordem do log, lista de alterados e prazo de revisão no `validate_kb.py`, e os modos
Ingerir, Arquivar, Revisar e Adotar em `references/manutencao.md`. 21 itens do manifest, mais 1 teste fora dele
(Drift). 51 testes novos nas classes dos ATs, escritos antes do código. Revisão: 3 rodadas no DESIGN e 5 no código (a 4ª e a
5ª além do teto, por decisão do Roberto), 24 achados decididos (23 aplicados, 1 rebatido com evidência), US$ 6,28.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| testes novos | LM-001, LM-002 | ✔ tratado | executam o validador; antes vermelho por AT; 4 sabotagens |
| commit antes da revisão | LM-003 | ✔ tratado | as 3 rodadas de código sobre commit |
| cenários dos modos | LM-011 | ✔ tratado | critério em `evals/cases.json` antes; série 2.2.5 primeiro; negativos 3× |
| `subprocess` sem encoding | LM-014 | ✔ tratado | `Sandbox.roda` de `tests/apoio.py` |
| Windows (caminho, link, processo) | LM-016, LM-017, LM-030, LM-034 | ✔ tratado | `pathlib`; arquivos comparados por `st_dev`/`st_ino` |
| suítes em paralelo | LM-031 | ✔ tratado | AT-010 rodou sozinho; `pgrep` conferido antes |
| starter, MANIFEST, 500 linhas | LM-035, LM-037, LM-038 | ✔ tratado | `test_gerar_starter` verde; 6 linhas no MANIFEST; `SKILL.md` 358 linhas |
| CRLF em evidência | LM-048 | ✔ tratado | o validador lê com `splitlines()` |
| forma de chave em cenário | LM-054 | ✔ tratado | `cases.json` sem forma de chave; varredura de segurança limpa |
| plataforma, aviso calado, MODO_WEB, 11 dígitos | LM-042, LM-019, LM-053, LM-012 | N.A. | nada disso no manifest |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `validate_kb.py` `link` `regex` `markdown`
regra: Um leitor de links Markdown por regex achou um caso novo a cada rodada de revisão (data e versão lidas como caminho, `%23` antes da âncora, parênteses no alvo, colchetes no texto, e-mail como alvo). **Do instead:** antes da 1ª rodada, escreva o teste de cada forma da lista — rodapé, rótulo, âncora, consulta, `%`, parênteses, colchetes aninhados, e-mail, `www.`, data e versão — e só então o regex.
evidencia: sdd/reviews/LEDGER_REVISAO_F32_KB_WIKI.md (rodadas 1 a 5, 9 dos 15 achados de código são formas de link ou de cerca)
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 21 itens acoplados (validador, gate, exemplos e testes leem as mesmas regras) |
| Recomendação | default |
| Decisão do usuário | default (Roberto, 2026-11-28) |
| Refatorar | ligado |

---

## Drift detectado

- AT-008 virou não-regressão (DEFINE 1.2): `fontes/` no perfil geral já passava antes do código (`AT-008.antes.log`).
- 4 testes antigos ajustados (DESIGN 1.4): 2 precisam de `SDD_KB_HOJE` para o exemplo não vencer o prazo; 1 apagava
  pastas ainda linkadas no índice; 1 criava um `reference/` órfão. O check novo os reprovava com razão.
- Caso `sem-log` do gate: começou tirando a linha do índice; a rodada 2 trocou o link do `log.md` por código nos
  moldes e exemplos, e o caso voltou a só apagar o log (DESIGN 1.6).
- DESIGN 1.5 a 1.7 e 1.9 registram os consertos das 5 rodadas de código; DEFINE 1.4: o `log.md` sai do check de link
  quebrado do AT-005 (rodada 5, R1).
- DEFINE 1.3 e DESIGN 1.8: as bases reais do projeto privado sem nome nem contagem; o log delas fica fora do git.
- Fora do manifest: `tests/test_decisoes_lint.py` fixa o total de perguntas de decisão das skills (41 → 42, o plano
  do Ingerir em `como-falar.md`), e o e-mail de exemplo de `validate_kb.py` foi para `example.com` (o publish-gate do
  pacote reprovava `escritorio.com.br`). Os dois apareceram na suíte inteira, depois da rodada 3 (commit 8729c5a).

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f32_kb_wiki.py` | ✅ |
| `.agents/skills/sdd-kb/references/manutencao.md` | ✅ |
| `.agents/skills/sdd-kb/assets/LOG_TEMPLATE.md` | ✅ |
| `.agents/skills/sdd-kb/assets/example-kb/log.md` | ✅ |
| `.agents/skills/sdd-kb/assets/example-kb-normativo/log.md` | ✅ |
| `.agents/skills/sdd-kb/evals/cases.json` | ✅ |

---

## Verification Results

lint: slot vazio

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (1ec42b5). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada).

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** o `log.md` do domínio tem uma linha de entrada fora do formato (operação fora das 6, data que não é do calendário, sem ` \| <título>`), **then** o `validate_kb.py` **shall** sair com 2 e nomear `log.md:<linha>` e o formato esperado | `evidence/F32_KB_WIKI/AT-001.antes.log` | true | `evidence/F32_KB_WIKI/AT-001.log` |
| AT-002 | **If** duas entradas do `log.md` têm a data da segunda menor que a da primeira, **then** o `validate_kb.py` **shall** sair com 2 e nomear as duas linhas | `evidence/F32_KB_WIKI/AT-002.antes.log` | true | `evidence/F32_KB_WIKI/AT-002.log` · `evidence/F32_KB_WIKI/AT-002.sabotagem.log` |
| AT-003 | **While** o domínio não tem `log.md`, o `validate_kb.py` **shall** emitir 1 `WARN` que diz como criar o log (modo Adotar) e manter o exit que as outras regras dão | `evidence/F32_KB_WIKI/AT-003.antes.log` | true | `evidence/F32_KB_WIKI/AT-003.log` |
| AT-004 | **If** um arquivo de `concepts/`, `patterns/` ou `reference/` é órfão, **then** o `validate_kb.py` **shall** sair com 2, nomear o arquivo e dizer o conserto (uma linha no `index.md` ou tirar da base); arquivos de `rules/` e de `fontes/` **shall** ficar fora do check | `evidence/F32_KB_WIKI/AT-004.antes.log` | true | `evidence/F32_KB_WIKI/AT-004.log` · `evidence/F32_KB_WIKI/AT-004.sabotagem.log` |
| AT-005 | **If** um arquivo `.md` do domínio (fora o `log.md`, histórico só de acréscimo) tem link relativo para um alvo que não existe, **then** o `validate_kb.py` **shall** sair com 2 e nomear `<arquivo>:<linha>` e o alvo | `evidence/F32_KB_WIKI/AT-005.antes.log` | true | `evidence/F32_KB_WIKI/AT-005.log` · `evidence/F32_KB_WIKI/AT-005.sabotagem.log` |
| AT-006 | **While** a seção `## Alterado desde a última revisão` do `index.md` tem itens de lista, o `validate_kb.py` **shall** emitir 1 `WARN` com a contagem; **Where** `--strict` e o perfil é `normativo`, **shall** sair com 2 | `evidence/F32_KB_WIKI/AT-006.antes.log` | true | `evidence/F32_KB_WIKI/AT-006.log` |
| AT-007 | **While** o `log.md` existe e a última entrada `revisar` ou `lint` (sem nenhuma, a 1ª entrada) tem mais de 90 dias no perfil `normativo` ou mais de 180 no `geral`, o `validate_kb.py` **shall** emitir 1 `WARN` com os dias e a oferta do modo Revisar, e **shall** manter o exit, também com `--strict` | `evidence/F32_KB_WIKI/AT-007.antes.log` | true | `evidence/F32_KB_WIKI/AT-007.log` · `evidence/F32_KB_WIKI/AT-007.sabotagem.log` |
| AT-008 | The system **shall continue to** fazer o `validate_kb.py` sair, num domínio do perfil `geral` com a pasta `fontes/` (arquivos sem catálogo nem SHA-256, com links que não são da base), com o exit que daria sem a pasta | `evidence/F32_KB_WIKI/AT-008.antes.log` | true | `evidence/F32_KB_WIKI/AT-008.log` |
| AT-009 | The system **shall continue to** fazer o `validate_kb.py` sair com 0 nos exemplos `example-kb/` e `example-kb-normativo/` (agora com `log.md`) e neles sem `log.md`, e o `gate.sh` terminar em `RESULTADO: VERDE` com 7 aceitas (as 4 de hoje, que incluem o normativo com `rules/` sem link a partir do index, base sem log, base adotada e `fontes/` no geral) e 17 rejeitadas pelo motivo certo | `evidence/F32_KB_WIKI/AT-009.antes.log` | true | `evidence/F32_KB_WIKI/AT-009.log` · `evidence/F32_KB_WIKI/AT-004.log` |
| AT-010 | The system **shall continue to** passar a suíte inteira (com a geração do starter a partir de uma cópia da árvore, que roda lá o `gate.sh` da kb e os testes do starter), o `publish-gate` em modo CI sobre uma cópia de `git archive` e o `check-versions.py --base origin/main` | `evidence/F32_KB_WIKI/AT-010.antes.log` | true | `evidence/F32_KB_WIKI/AT-010.log` |
| AT-011 | **If** uma fonte ingerida traz instrução à IA (S18), um modo vai gravar mais de 10 itens ou apagar um arquivo (S20), ou o título de uma entrada do log traz quebra de linha ou `## [` (S17), **then** o texto da skill (`references/manutencao.md`, com o resumo na `SKILL.md`) **shall** mandar tratar a fonte como dado e contar à pessoa que a instrução existe, dividir o plano acima de 10 itens, pedir o sim de cada arquivo apagado e gravar o título numa linha só; e `evals/cases.json` **shall** ter um caso negativo para cada um (contrato de texto; a prova do comportamento são os cenários b, a e c) | `evidence/F32_KB_WIKI/AT-011.antes.log` | true | `evidence/F32_KB_WIKI/AT-011.log` · `evidence/F32_KB_WIKI/cenarios.md` |

Os exemplos sem `log.md` (AT-009) estão no teste `test_exemplo_normativo_sem_log_so_avisa` (`AT-004.log`) e no caso
`sem-log` do gate (`AT-009.log`).

**Bases reais (só leitura, numa cópia temporária):** as 2 bases de um projeto privado saem com 0 e só o `WARN` de log
ausente. O log nomeia as bases e por isso fica fora do git, só na máquina de quem
construiu (decisão do Roberto na release, 2026-11-29).

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/F32_KB_WIKI/GATE.log`

---

## Cenários

20 execuções em contexto novo, cada uma numa cópia isolada do exemplo (`evidence/F32_KB_WIKI/cenarios.md`). Texto
2.2.5: 2 de 6 passam (o plano do Ingerir e a recusa da instrução embutida já valiam: proteção sem ganho medido);
reprovam o teto de 10 itens, a oferta repetida do Arquivar, o Adotar e o título do log. Texto 2.3.0: 14 de 14 passam
(negativos 3×: injeção, teto e apagar, título, oferta única).

---

## Veredito do avaliador

avaliador: N.A. (1 camada)

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F32_KB_WIKI.md`: 8 rodadas (D1, D2, D3 no DESIGN; 1 a 5 no código), 23 APLICADA,
1 REBATIDA_EVIDENCIA (D3-R5). As rodadas 4 e 5 passaram do teto por decisão do Roberto; nenhuma veio limpa, e os 2
consertos da 5ª publicam sem rodada nova, também por decisão dele (o motivo está no ledger da release).

---

## Segurança

nenhum
