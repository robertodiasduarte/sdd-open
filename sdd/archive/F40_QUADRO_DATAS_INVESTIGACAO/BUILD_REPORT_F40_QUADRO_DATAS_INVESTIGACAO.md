# BUILD REPORT: F40, datas da frente e investigação inicial no quadro

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F40_QUADRO_DATAS_INVESTIGACAO |
| **Date** | 2026-12-03 |
| **DEFINE** | [DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.md](../features/DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.md) (1.0) |
| **DESIGN** | [DESIGN_F40_QUADRO_DATAS_INVESTIGACAO.md](../features/DESIGN_F40_QUADRO_DATAS_INVESTIGACAO.md) (1.0) |
| **Status** | Complete |

---

## Summary

- **JSON** (`estado`/`quadro --json`): cada frente ganha `cadastro` (data do commit que pôs a frente na fila; renomear
  não muda; `F3` não se confunde com `F30`), `conclusao` (só encerrada: data da `decisao`, senão a do ledger `shipado`
  mais recente) e `investigacao` (`{"data": …}` do commit que criou `sdd/investigacoes/<ID>.md`, ou `null`). Sempre
  presentes; `formato` 1; nenhuma chave antiga muda; caminho e conteúdo da investigação nunca saem.
- **Investigação inicial** em `sdd/investigacoes/<ID>.md`: permanente, não é documento de fase; o `lint` avisa a que
  não tem frente na fila.
- **Gravador**: `incluir … --investigacao <arq>` (fila, ficha e investigação num commit só) e o verbo
  `investigacao <ID> --de <arq>`; texto UTF-8 não vazio, sem byte nulo, até 100 KB; investigação mudada no remoto entre
  as tentativas ⇒ 20; `incluir` com investigação que já existe ⇒ 2 com o comando de troca.
- **Skill `sdd-roadmap` 1.3.0**: no Incluir, uma pergunta pela investigação inicial, com o aviso de dado pessoal e de
  repositório público. Docs EN e PT.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| placeholder de data do git novo | (teste F33S3 AT-002) | ✔ tratado | `%ci` cortado em 10 caracteres; o texto do placeholder curto não aparece no script |
| saída UTF-8 | LM-015 | ✔ tratado | investigação lida em bytes; fora de UTF-8 ⇒ 64 com o conserto |
| MANIFEST e pacote | LM-037 | ✔ tratado | teste novo no `MANIFEST.txt`; o gate roda depois do commit do build |
| lista fixa de chaves em teste antigo | LM-061 | ✔ tratado | `FRENTE` da F33S3 e AT-009 da F38 aceitam as 3 chaves novas (o formato só cresce) |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `codex exec` `contexto fresco` `stdin`
regra: `codex exec "<prompt>"` chamado por uma ferramenta sem terminal fica parado em "Reading additional input from stdin..." e nunca responde. **Do instead:** `codex exec … "<prompt>" </dev/null` (ou `-` com o prompt no stdin) ao despachar um revisor fresco pelo CLI.
evidencia: sdd/reports/evidence/F40_QUADRO_DATAS_INVESTIGACAO/GOV-codex-stdin.log
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 8 itens no manifest; leitor, gravador, skill e testes acoplados pelas mesmas chaves |
| Recomendação | default |
| Decisão do usuário | default; pipeline autônomo do dono do projeto (2026-12-03) |
| Refatorar | ligado (o gravador generalizou `ficha_em` em `doc_em` e a normalização em `normalizar`) |

---

## Drift detectado

- **Arquivos fora do manifest do DESIGN**: `MANIFEST.txt` (o teste novo).
- **Sabotagens 2 e 5 não morderam na 1ª rodada**: faltavam o caso "F30 antes de F3" e o de "frente aberta com uma
  fatia shipada"; os dois casos entraram no AT-001 e no AT-002, e as 5 sabotagens mordem.
- **Datas no texto do `estado`**: não feitas (YAGNI do BRAINSTORM; o dono permitiu "se couber").

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f40_quadro_datas_investigacao.py` | ✅ |

Alterados: `sdd/bin/roadmap.sh`, `sdd/bin/roadmap-gravar.sh`, `.agents/skills/sdd-roadmap/SKILL.md`, docs EN e PT,
`MANIFEST.txt`, `tests/test_f33s3_roadmap_quadro.py` e `tests/test_f38_ficha_da_frente.py` (lista de chaves).

---

## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** `evidence/F40_QUADRO_DATAS_INVESTIGACAO/GATE.log`.
O comando do gate rodou à mão no 1ee5fec (`GATE.log`, exit 0: 22 da F40, 20 da F38, 117 da F33, 3.454 da suíte, 8 pulados).
O `verify-gate.sh` sobre o DEFINE saía vermelho porque o `cmd` do bloco trazia aspas escapadas (`P=\"…\"`), que o
leitor do bloco não desfaz: o `montar-pacote` virava `""/tmp/…""` (`tree not found`). As aspas foram desescapadas, como no
DEFINE da F38 (só a linha `cmd`; o requisito não mudou), e o gate oficial rodou de novo: `GATE-oficial.log`.

**Contratos que ficam** (AT-008): na mesma fila, o leitor novo dá as chaves antigas com os mesmos valores do leitor de
`origin/main` e o mesmo topo do documento; só entram as 3 chaves.

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skill, testes e textos do método.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** uma frente entra na fila num commit, `quadro --json` e `estado --json` **shall** trazer `cadastro` com a data desse commit, mesmo depois de a frente ser renomeada, sem confundir `## F3 ` com `## F30 `; **where** a frente só existe no ensaio, **shall** trazer `null` | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-001.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-001.log` · `evidence/F40_QUADRO_DATAS_INVESTIGACAO/S2-prefixo-do-id.log` |
| AT-002 | **While** a frente está encerrada, o JSON **shall** trazer `conclusao` com a data da `decisao` (encerrada ou descartada) ou, sem decisão, a do ledger `shipado` mais recente; **while** ela está aberta (mesmo com uma fatia shipada) ou sem começar, **shall** trazer `null` | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-002.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-002.log` · `evidence/F40_QUADRO_DATAS_INVESTIGACAO/S4-conclusao-sem-decisao.log` · `evidence/F40_QUADRO_DATAS_INVESTIGACAO/S5-conclusao-em-aberta.log` |
| AT-003 | **Where** existe `sdd/investigacoes/<ID>.md` na padrão, o JSON **shall** trazer `investigacao: {"data": <commit que criou o arquivo>}` e **shall not** trazer o caminho nem o texto; a frente **shall continue to** dar "sem começar" se só tem a investigação | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-003.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-003.log` · `evidence/F40_QUADRO_DATAS_INVESTIGACAO/S1-caminho-no-json.log` |
| AT-004 | **When** o gravador roda `incluir … --ficha <a> --investigacao <b> --push`, ele **shall** criar um commit só com a fila, a ficha e a investigação; **if** a investigação já existe na padrão, **then** **shall** recusar (2) sem commit | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-004.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-004.log` |
| AT-005 | **When** roda `investigacao <ID> --de <arq> --push`, **shall** criar um commit só com ela (repetir ⇒ 10); **if** o arquivo está vazio, passa de 100 KB ou tem byte nulo, ou a frente não existe, **then** **shall** recusar (2); fora de UTF-8 ou sem `--de` ⇒ 64; nada enviado | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-005.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-005.log` · `evidence/F40_QUADRO_DATAS_INVESTIGACAO/S3-sem-conferencia.log` |
| AT-006 | **If** a investigação da frente mudou na padrão entre a 1ª e a 2ª tentativa de envio, **then** o gravador **shall** parar (20) sem sobrescrever | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-006.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-006.log` |
| AT-007 | **If** há `sdd/investigacoes/<ID>.md` sem frente `<ID>` na fila, **then** o `lint` **shall** sair 0 com um aviso que cita o arquivo | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-007.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-007.log` |
| AT-008 | The system **shall continue to** dar, na mesma fila, as chaves antigas do JSON com os mesmos valores do leitor de `origin/main` e o mesmo topo do documento; só entram chaves novas | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-008.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-008.log` |
| AT-009 | **When** o aluno inclui uma frente pela `sdd-roadmap`, a skill **shall** trazer a pergunta da investigação inicial, os comandos `--investigacao` e `investigacao <ID> --de` e o aviso de dado pessoal; as docs EN e PT **shall** citar as 3 chaves e `sdd/investigacoes/` | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-009.antes.log` | true | `evidence/F40_QUADRO_DATAS_INVESTIGACAO/AT-009.log` |

O "antes" de cada AT roda o arquivo de teste final contra o leitor, o gravador e a skill de `origin/main` (`ec9c498`).
O AT-008 é verde também antes, de propósito: confere o que não pode mudar.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 5 sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F40_QUADRO_DATAS_INVESTIGACAO.md`.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| Privacidade da investigação | aplicado | AT-003: o JSON leva só a data; marcador único no texto e o caminho conferidos fora; sabotagem S1 morde |
| Dado pessoal na investigação | aplicado como aviso | skill `sdd-roadmap` e docs: sem dado pessoal de terceiros; num repositório público o texto fica visível |
| Arquivo enorme ou binário | aplicado | teto de 100 KB, byte nulo e UTF-8 conferidos antes da rede (AT-005) |

---

## Final Status

Pronto para a revisão externa e a release, com o Verify Gate no commit do build (`GATE.log`).

---

## Next Step

**Ready for:** `/sdd-release F40_QUADRO_DATAS_INVESTIGACAO`

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (ec9c498). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

