# BUILD REPORT: F36S3 Consertos do `seguranca-app.sh`

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S3_SEGURANCA_APP_CONSERTOS |
| **Date** | 2026-12-01 |
| **DEFINE** | [DEFINE_F36S3_SEGURANCA_APP_CONSERTOS.md](../features/DEFINE_F36S3_SEGURANCA_APP_CONSERTOS.md) (1.1) |
| **DESIGN** | [DESIGN_F36S3_SEGURANCA_APP_CONSERTOS.md](../features/DESIGN_F36S3_SEGURANCA_APP_CONSERTOS.md) (1.1) |
| **Status** | Complete |

---

## Summary

`sdd/bin/seguranca-app.sh` 1.2.1 conserta os 8 defeitos da revisão de 01/12: o núcleo roda com `python3 -I` (um
`json.py` na pasta do projeto ou no `PYTHONPATH` não roda mais); corpo maior que 512 KiB deixa a nota "(parcial)" e
uma linha em "Não conferido"; a CSP julga também `script-src-elem` e `script-src-attr`; o HSTS é lido pela gramática
da RFC 6797 (diretiva repetida ou `max-age` malformado é achado); o `Referrer-Policy` vale pelo último valor conhecido;
as sondas `/.env`, `/.git/HEAD` e `.map` sem resposta entram em "Não conferido"; o `--ficha` não sai mais 64 por
estado do projeto (catálogo ausente, DEFINE ilegível viram ressalva); o relatório de ERRO DE USO traz `data · commit`,
e o `--ficha` da mesma publicação diz o motivo. Os gatilhos do DEFINE valem com maiúscula, acento ou espaço.

Skills: `sdd-seguranca` 1.2.1, `sdd-release` 2.24.1 (`references/seguranca.md`: o caso parcial e o `--ficha` sem 64),
`sdd-define` 2.11.1 (`web/MODO_WEB.md` com os 6 nomes exatos dos gatilhos). Docs (EN e PT) e `cli-conventions`
acompanham.

Testes: 9 em `tests/test_f36s3_consertos.py`, escritos antes do conserto e vermelhos contra o script de `27dc1f4`
(9 `AT-00N.antes.log`), 9 sabotagens pegas, e as 13 sabotagens da S1 e da S2 de novo na árvore nova, todas pegas
(LM-068).

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| versões fixadas em testes | LM-061 | ✔ tratado | `git grep` das versões antigas: 7 testes atualizados no mesmo commit |
| linha de identificação | LM-053 | ✔ tratado | `sdd-define` com `MODO_WEB.md`, `sdd-release` com `MODO_INICIANTE.md`; `test_gerar_starter` verde |
| teto de 500 linhas | LM-038 | ✔ tratado | a `sdd-release` só muda a versão |
| starter | LM-035 | ✔ tratado | o texto novo do `MODO_WEB.md` não cita `sdd/bin/` |
| chave de exemplo | LM-054 | ✔ tratado | os testes novos não escrevem chave |
| máscara | LM-069 | ✔ tratado | o endereço cortado passa por `escrever_valor("url")` |
| sabotagem que apaga conserto | LM-009 | ✔ tratado | `sabotagem.sh` (cópia do commit) e `SDD_SEGURANCA_APP` para o baseline |
| camada nova silencia sabotagem | LM-068 | ✔ tratado | as 13 sabotagens da S1/S2 de novo: 13 pegas (`AT-010-ressabotagem.log`) |
| edição com a suíte rodando | LM-070 | ✔ tratado | nada editado durante o Verify Gate |
| arquivo novo sem linha no MANIFEST | LM-037 | ✔ tratado | mordeu: o DESIGN não listou e o publish-gate barrou a 1ª passada do gate; linha acrescentada |
| asserção frouxa | LM-006 | ✔ tratado | mordeu na sabotagem do AT-009: o teste aceitava `**Banco**`, que passava sem a normalização; agora um gatilho por vez |

---

## Candidatos ao playbook

nenhum candidato

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 7 linhas no manifest; um script e textos do método |
| Recomendação | default |
| Decisão do usuário | default; frente aberta pelo Roberto para rodar até o release, parando antes do push |
| Refatorar | ligado |

---

## Drift detectado

- **Docs**: `docs/security.md`, `docs/pt-BR/security.md` e `docs/cli-conventions.md` ganharam a frase do `--ficha`
  sem 64 e das causas de "(parcial)"; não estavam no manifest.
- **AT-009**: o teste foi reforçado depois que a sabotagem não o derrubou (um gatilho por vez).
- **`sdd/bin/lib/python.sh`**: a sondagem da versão do Python passou a rodar com `-E -s` (revisão, rodada 3); não
  estava no manifest. Vale para todos os scripts que usam a biblioteca.
- **`tests/test_f16w_passo0.py`**: data da LM-028 que o lote de curadoria mudou (fora da frente, necessário para o gate).
- **`MANIFEST.txt`**: linha do teste novo (LM-037).
- **Revisão do código**: o `.map` sem resposta sai com o endereço; o HSTS é lido diretiva a diretiva, com `;` entre
  aspas e `includeSubDomains` sem valor; o `Referrer-Policy` é comparado como veio; o corte de resposta do banco não
  grava o caminho (nome de bucket ou tabela).
- **AT-007**: o DEFINE 1.1 diz que a ressalva sai só quando a linha dependia do que faltou (revisão D1).

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f36s3_consertos.py` | ✅ |

---

## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):**
- **1ª passada** (`a90da58`): saiu 2 no publish-gate, antes dos testes: `tests/test_f36s3_consertos.py` fora do
  `MANIFEST.txt` (LM-037, que o DESIGN não listou). Consertado em `9069ba4`.
- **2ª passada** (`7cbad15`, árvore depois da rodada 3 da revisão): exit 0 — `check-versions` verde (26 skills),
  publish-gate verde, 91 testes da F36 (1 pulado: o Supabase local, à parte) e 3.341 da suíte inteira (7 pulados) ·
  `GATE.log` daquela passada, trocado pelo da 3ª.
- **3ª passada** (`86995ce`, árvore depois da rodada 4): exit 0 — `check-versions` verde (26 skills), publish-gate
  verde, 95 testes da F36 (1 pulado) e 3.345 da suíte inteira (7 pulados) ·
  `evidence/F36S3_SEGURANCA_APP_CONSERTOS/GATE.log`.

**Suíte, antes do gate:** um vermelho que não era da frente: `tests/test_f16w_passo0.py` fixava a data `conf=` da
LM-028 em novembro, e o lote de curadoria de 2026-12-01 (`09acdb4`, na `main`) a mudou para dezembro. O teste passou a
aceitar qualquer data desde 2026-11-14. A `v2.36.1` levou à `main` o mesmo conserto (`ac33e11`); no rebase, ficou a
versão da `main`.

**Sabotagens:** as 9 da S3 refeitas na árvore final (`7cbad15`), todas pegas (`AT-00N.sabotagem.log`); as 13 da S1 e
da S2 na árvore do build, todas pegas (`AT-010-ressabotagem.log`); as 3 dos consertos da rodada 4, pegas
(`REVISAO-CODIGO-R4.sabotagem.log`).

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (27dc1f4). Aviso: não reprova.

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
| AT-001 | **If** a pasta de onde o script roda tem um `json.py` (módulo que o núcleo importa) ou `PYTHONPATH` aponta para uma pasta com ele, **then** the system **shall** usar o da biblioteca padrão: o módulo plantado não roda (o marcador que ele gravaria não existe) e a conferência sai como sem ele | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-001.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-001.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-001.sabotagem.log` |
| AT-002 | **If** a página ou um JS lido passa de 512 KiB, **then** the system **shall** julgar só os primeiros 512 KiB, pôr "(parcial)" na nota e listar em "Não conferido" a linha "maior que 512 KiB, lido só o começo: <endereço sem query>"; abaixo do limite, nada muda | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-002.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-002.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-002.sabotagem.log` |
| AT-003 | **If** a CSP traz `script-src-elem` ou `script-src-attr` com `'unsafe-inline'` sem nonce ou hash válido, **then** the system **shall** registrar A13-csp mesmo com `script-src` restrito; com as duas restritas (ou ausentes), sem achado | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-003.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-003.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-003.sabotagem.log` |
| AT-004 | **If** o `Strict-Transport-Security` tem `max-age` repetido, valor com algo além de dígitos (`31536000abc`, aspas sem fechar) ou outra diretiva repetida, **then** the system **shall** registrar A13-hsts; `max-age="31536000"; includeSubDomains` continua sem achado | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-004.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-004.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-004.sabotagem.log` |
| AT-005 | **If** o `Referrer-Policy` não tem nenhum valor conhecido (`strict-orign`, `same-origin unsafe-url` separado por espaço), **then** the system **shall** registrar A13-referrer; **When** a lista traz um valor desconhecido seguido ou precedido de um conhecido seguro, vale o último conhecido e não há achado | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-005.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-005.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-005.sabotagem.log` |
| AT-006 | **If** o pedido de `/.env`, `/.git/HEAD` ou de um `.map` não tem resposta (conexão perdida, redirecionamentos demais), **then** the system **shall** listar a sonda em "Não conferido" e pôr "(parcial)" na nota | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-006.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-006.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-006.sabotagem.log` |
| AT-007 | **If** o `--ficha` roda num projeto sem o catálogo da `sdd-seguranca` ou com o `--define` apontando um arquivo ilegível, **then** the system **shall** sair 0 com a linha da ficha e, quando a linha dependia do que faltou, uma ressalva que diz o que não foi lido; 64 continua só para chamada errada (sem `--define`, dois modos, opção desconhecida) | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-007.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-007.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-007.sabotagem.log` |
| AT-008 | **When** a rodada da publicação sai 64 e grava ERRO DE USO, the `--ficha` com o mesmo `--commit` **shall** dizer "não rodou: <motivo>"; com outro SHA, "outro commit" | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-008.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-008.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-008.sabotagem.log` |
| AT-009 | **Where** a linha `(segurança) gatilhos:` traz um gatilho com maiúscula, acento ou espaço (`Rota pública`, `Banco`), the `--ficha` **shall** reconhecê-lo como o nome do catálogo; o `seguranca.md` da `sdd-release` cita o caso parcial (banco fora da lista ⇒ `ℹ️`, não `✅`) e o `web/MODO_WEB.md` da `sdd-define` lista os 6 nomes exatos | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-009.antes.log` | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-009.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-009.sabotagem.log` |
| AT-010 | The system **shall continue to** passar os testes da S1 e da S2 (`tests/test_f36_seguranca_app.py`, `tests/test_f36_supabase_local.py`) e a suíte inteira, com as mesmas saídas (0, 1, 2, 3, 64) | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-010.antes.log` (verde: shall continue to) | true | `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-010.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-010-ressabotagem.log` · `evidence/F36S3_SEGURANCA_APP_CONSERTOS/GATE.log` |

Os testes da revisão do código reforçam os ATs; os logs que mostram cada um vermelho no código anterior à rodada são
`evidence/F36S3_SEGURANCA_APP_CONSERTOS/REVISAO-CODIGO-R1.antes.log` a `REVISAO-CODIGO-R4.antes.log`.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, a revisão externa do DESIGN (D1) e do código, o baseline vermelho de cada
AT e as sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F36S3_SEGURANCA_APP_CONSERTOS.md`. Engines: revisor `codex`, 2º revisor `claude`, auditor
`openrouter:deepseek/deepseek-v4-flash`.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Custo |
|---|---|---|---|---|---|
| D1 (DESIGN) | EXTERNAL_REVIEW_20261201-185238 | 2 | 1 | 1 | US$ 0,43 |
| 1 | EXTERNAL_REVIEW_20261201-190437 | 2 | 2 | 0 | US$ 0,71 |
| 2 | EXTERNAL_REVIEW_20261201-191356 | 6 | 6 | 0 | US$ 0,56 |
| 3 | EXTERNAL_REVIEW_20261201-192024 (com desempate) | 3 | 3 | 0 | US$ 1,04 |
| 4 (exceção D3) | EXTERNAL_REVIEW_20261201-230419 | 6 | 4 | 2 | US$ 0,63 |

Depois da rodada 3, o `sdd-fluxo.sh loop` parou no teto de 3 rodadas (D4). O Roberto decidiu uma 4ª rodada como
exceção (D3, 2026-12-01: código de segurança, e cada rodada achou defeito real), sobre `seguranca-app.sh`,
`lib/python.sh` e o teste novo contra `d2bcf54` (antes da S2): cobre os consertos da rodada 3 e o bloco da S2 que a
`v2.36.0` dispensou (consertos da rodada 4 da S2 e a regra das 3 respostas seguidas do bucket). Achou 3 defeitos reais,
os três medidos vermelhos antes do conserto (`REVISAO-CODIGO-R4.antes.log`); em dois o auditor discordou e a medida
o desmentiu: no `*.supabase.co`, o banco da lista recebia a chave pública do cliente anterior; `max-age` com milhares
de dígitos derrubava a conferência no Python 3.11+; e a sonda do cadastro deixava a S1 parcial por corte de 512 KiB.
Os consertos da rodada 4 têm teste e sabotagem, mas não têm revisão externa própria: o `loop` parou de novo no teto.

---

## Segurança

nenhum

---

## Final Status

Pronto para publicar, com o Verify Gate verde em `86995ce`. Os consertos da rodada 4 ficam sem revisão externa
própria (registrado no ledger da release).

---

## Next Step

**Ready for:** `/sdd-release F36S3_SEGURANCA_APP_CONSERTOS`
