# BUILD REPORT: F38, ficha da frente, prioridade e esforço na fila

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F38_FICHA_DA_FRENTE |
| **Date** | 2026-12-02 |
| **DEFINE** | [DEFINE_F38_FICHA_DA_FRENTE.md](../features/DEFINE_F38_FICHA_DA_FRENTE.md) (1.0) |
| **DESIGN** | [DESIGN_F38_FICHA_DA_FRENTE.md](../features/DESIGN_F38_FICHA_DA_FRENTE.md) (1.0) |
| **Status** | Complete |

---

## Summary

- **Ficha da frente** em `sdd/frentes/<ID>.md`, com 7 seções fixas (Objetivo, Benefícios, Principais funções,
  Diagnóstico, Decisões, Perguntas abertas, Prompt de início); molde `sdd/templates/FICHA_FRENTE_TEMPLATE.md`. O leitor
  ignora comentário HTML (o do molde) e não o exporta.
- **Chaves novas** na linha da fila: `prioridade` (alta, média, baixa; aceita `media`) e `esforco` (formiga, girafa,
  elefante; aceita a chave `esforço`). Valor fora da lista reprova no leitor e no gravador.
- **Prioridade é etiqueta**: o `proximo` não muda; o `lint` avisa "alta" abaixo de "baixa" entre frentes ativas.
- **JSON** (`estado`/`quadro --json`): `prioridade`, `esforco` e `ficha` (só `objetivo`, `beneficios`, `funcoes`, até
  600 caracteres cada); `formato` continua 1; as chaves antigas com os mesmos valores.
- **Gravador**: `incluir … --prioridade --esforco --ficha <arq>` (fila e ficha no mesmo commit), `editar … --prioridade
  --esforco` e o verbo `ficha <ID> --de <arq>`; a ficha passa pelo `roadmap.sh ficha --checar`; ficha mudada no remoto
  entre as tentativas ⇒ 20.
- **Comando novo** `roadmap.sh ficha <ID> [--prompt]` e `ficha --checar <arq>`.
- **Quadro em texto**: a coluna `DEPOIS` virou `NÃO INICIADO` (o JSON continua `depois`).
- Skills: `sdd-roadmap` 1.2.0 (Incluir monta a ficha com perguntas curtas; aviso de dado pessoal, G14) e
  `sdd-new-session` 1.12.0 (Abrir frente entrega o Prompt de início). Docs EN e PT, molde da fila, `MANIFEST.txt` e a
  troca do starter.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| bash do leitor chamado pelo gravador | LM-029 | ✔ tratado | `validar_ficha` usa `SDD_ROADMAP_BASH`, como o `validar` da fila |
| saída UTF-8 | LM-015 | ✔ tratado | ficha lida em bytes e decodificada em UTF-8; arquivo fora de UTF-8 ⇒ 64 com o conserto |
| versão fixada em teste antigo | LM-061 | ✔ tratado | 3 testes de texto com `sdd-new-session` 1.12.0 |
| starter | LM-035 | ✔ tratado | `scripts/starter/trocas/sdd-new-session.md` corta também o parágrafo da ficha |
| MANIFEST | LM-037 | ✔ tratado | molde e teste novos no `MANIFEST.txt` (o publish-gate acusou o teste; consertado) |
| arquivo no gate | LM-058 | ✔ tratado | o gate começa por `test -f tests/test_f38_ficha_da_frente.py` e confere o molde dentro do pacote |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `montar-pacote.sh` `test -f "$P/` `MANIFEST.txt` `Verify Gate`
regra: O `montar-pacote.sh` monta o pacote a partir do que está COMMITADO; um Verify Gate que confere arquivo novo dentro do pacote (`test -f "$P/…"`) ou o publish-gate (G3, allowlist) sai vermelho antes do commit, mesmo com o arquivo no disco e no MANIFEST. **Do instead:** commitar o build (com o arquivo novo no MANIFEST.txt) antes de rodar o gate; teste novo também entra no MANIFEST.
evidencia: sdd/reports/evidence/F38_FICHA_DA_FRENTE/GATE.log
ficha: —
mordeu_antes: LM-037
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 12 itens no manifest; leitor, gravador, skills e testes acoplados pelas mesmas chaves |
| Recomendação | default |
| Decisão do usuário | default; pipeline autônomo do dono do projeto (2026-12-02) |
| Refatorar | ligado |

---

## Drift detectado

- **Comentário HTML** na ficha: o molde tem comentários de várias linhas; o leitor passou a ignorá-los (sem exportar),
  guardando a contagem de linhas. Coberto por `test_comentario_do_molde_nao_sai` (AT-004).
- **Arquivos fora do manifest do DESIGN**: `scripts/starter/trocas/sdd-new-session.md`; 3 testes de texto com a
  versão e o mês da `sdd-new-session` (`test_f14_textos.py`, `test_f16_textos.py`, `test_matriz_new_session.py`); e
  `test_decisoes_lint.py` (46 perguntas: a do esforço, no `como-falar.md` da `sdd-roadmap`, com a marca `[D2 · muda o produto]`).
- **AT-005 e AT-009** usam a fila sem as chaves novas: são contrato que fica e passam também no leitor anterior.

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/templates/FICHA_FRENTE_TEMPLATE.md` | ✅ |
| `tests/test_f38_ficha_da_frente.py` | ✅ |

Alterados: `sdd/bin/roadmap.sh`, `sdd/bin/roadmap-gravar.sh`, `sdd/templates/ROADMAP_TEMPLATE.md`, as skills
`sdd-roadmap` (e `references/como-falar.md`) e `sdd-new-session`, docs EN e PT, `MANIFEST.txt`, a troca do starter e
5 testes antigos (rótulo NÃO INICIADO, chaves novas do JSON, versão e contagem de perguntas).

---

## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** `evidence/F38_FICHA_DA_FRENTE/GATE.log`.

**Contratos que ficam** (AT-009): a fila sem as chaves novas dá, pelo leitor novo, as mesmas chaves antigas com os
mesmos valores do leitor de `origin/main`; `formato` igual.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (17ea81c). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, moldes, testes e textos do método.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a fila tem `- prioridade: alta` e `- esforco: girafa` numa frente, `roadmap.sh estado` e `quadro` **shall** mostrar "prioridade alta" e "esforço girafa" na linha da frente, e o `quadro --json` **shall** trazer `"prioridade": "alta"` e `"esforco": "girafa"` com `"formato": 1` | `evidence/F38_FICHA_DA_FRENTE/AT-001.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-001.log` |
| AT-002 | **If** `prioridade` ou `esforco` tem valor fora da lista, **then** o `roadmap.sh lint` **shall** reprovar (2) citando a linha e o conserto, e o `roadmap-gravar.sh` **shall** recusar (2) sem criar commit | `evidence/F38_FICHA_DA_FRENTE/AT-002.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-002.log` |
| AT-003 | **While** uma frente "alta" está abaixo de uma "baixa" (as duas não encerradas), o `lint` **shall** sair 0 com um aviso que cita as duas, e o `proximo` **shall continue to** escolher a primeira pela posição | `evidence/F38_FICHA_DA_FRENTE/AT-003.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-003.log` |
| AT-004 | **Where** existe `sdd/frentes/<ID>.md` na branch padrão, o `quadro --json` **shall** trazer `ficha.objetivo`, `ficha.beneficios` e `ficha.funcoes` (cada um com até 600 caracteres, cortado com "…") e **shall not** trazer o texto de Diagnóstico, Decisões, Perguntas abertas nem Prompt de início | `evidence/F38_FICHA_DA_FRENTE/AT-004.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-004.log` · `evidence/F38_FICHA_DA_FRENTE/AT-004.sabotagem.log` |
| AT-005 | The system **shall continue to** dar "sem começar" (coluna `depois`/`proximo`) a uma frente que só tem a ficha, sem ESCOPO, BRAINSTORM, DEFINE, DESIGN, worktree nem branch | `evidence/F38_FICHA_DA_FRENTE/AT-005.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-005.log` · `evidence/F38_FICHA_DA_FRENTE/AT-005.sabotagem.log` |
| AT-006 | **When** o gravador roda `incluir <ID> … --ficha <arq> --push` ou `ficha <ID> --de <arq> --push`, ele **shall** criar um commit só na branch padrão com a fila e a ficha (ou só a ficha); **if** a ficha é inválida ou a frente não existe (no verbo `ficha`), **then** ele **shall** recusar (2) sem enviar | `evidence/F38_FICHA_DA_FRENTE/AT-006.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-006.log` · `evidence/F38_FICHA_DA_FRENTE/AT-006.sabotagem.log` |
| AT-007 | **If** a ficha da frente mudou na branch padrão entre a 1ª e a 2ª tentativa de envio, **then** o gravador **shall** parar (20) sem sobrescrever | `evidence/F38_FICHA_DA_FRENTE/AT-007.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-007.log` |
| AT-008 | **When** `roadmap.sh ficha <ID> --prompt` roda, ele **shall** imprimir só o Prompt de início da ficha da branch padrão; **if** a frente não tem ficha, **then** ele **shall** sair 11 (PULADO) | `evidence/F38_FICHA_DA_FRENTE/AT-008.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-008.log` · `evidence/F38_FICHA_DA_FRENTE/AT-008.sabotagem.log` |
| AT-009 | The system **shall continue to** aceitar a fila e o JSON de antes: fila sem as chaves novas lida igual; as chaves antigas do JSON com os mesmos valores; as suítes da F33 verdes | `evidence/F38_FICHA_DA_FRENTE/AT-009.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-009.log` |
| AT-010 | **When** o aluno inclui uma frente pela `sdd-roadmap` ou abre uma pela `sdd-new-session`, as skills **shall** trazer as instruções da ficha (perguntas curtas, "não sei" deixa vazio; o Prompt de início entregue na resposta final) e o molde da ficha **shall** existir no pacote | `evidence/F38_FICHA_DA_FRENTE/AT-010.antes.log` | true | `evidence/F38_FICHA_DA_FRENTE/AT-010.log` |

O "antes" de cada AT roda o arquivo de teste final contra o leitor, o gravador e as skills de `origin/main` (`17ea81c`).
O AT-005 e o AT-009 são verdes também antes, de propósito: conferem o que não pode mudar.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 3 sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F38_FICHA_DA_FRENTE.md`: 2 rodadas (codex + deepseek-v4-flash). R1 aplicada (o
`ficha --prompt` imprimia `RESULTADO: OK` depois do prompt; o AT-008 agora compara a saída inteira, e a 4ª sabotagem
morde); N1 da rodada 1 e N1 da rodada 2 rebatidos com evidência. Loop: PRONTO na rodada 2.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| Privacidade das 4 seções | aplicado | AT-004: o JSON monta `ficha` só com as 3 chaves públicas; marcador único em cada seção privada e no comentário do molde |
| S12 texto do aluno renderizado | aplicado | o Open entrega texto como valor JSON, sem HTML |
| G14 dado pessoal na ficha | aplicado como aviso | skill `sdd-roadmap`, molde e docs: não pôr dado pessoal de terceiros; regravar não apaga o histórico |

---

## Final Status

Pronto para a revisão externa e a release, com o Verify Gate no último commit da frente (`GATE.log`).

---

## Next Step

**Ready for:** `/sdd-release F38_FICHA_DA_FRENTE`
