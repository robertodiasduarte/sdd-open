# BUILD REPORT: F36 Conferência automática do app publicado

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP |
| **Date** | 2026-11-30 |
| **DEFINE** | [DEFINE_F36_SEGURANCA_APP.md](../features/DEFINE_F36_SEGURANCA_APP.md) (1.3) |
| **DESIGN** | [DESIGN_F36_SEGURANCA_APP.md](../features/DESIGN_F36_SEGURANCA_APP.md) (1.1) |
| **Status** | Complete |

---

## Summary

`sdd/bin/seguranca-app.sh` confere o app publicado como qualquer visitante (GET, HEAD e OPTIONS, no máximo 30
requisições, só nos domínios dos slots `security.app_url` e `security.app_dominios`) e grava
`sdd/reports/evidence/{F}/APP_PUBLICADO.md` com a nota A+ a F pelo valor, a nota por presença ao lado, 4 linhas por
achado, o "verde enganoso" e o que continua à mão. O catálogo ganhou as fichas S23 (arquivo interno exposto) e S24
(cookie sem travas) e a seção `## Sondas` (19 sondas), lida só pelo script novo; a varredura lê igual. A
`sdd-seguranca` 1.1.0 reescreve o modo app publicado e grava a linha `(segurança) gatilhos:` no modo Define; a
`sdd-release` 2.23.0 roda o script depois do deploy, para só com chave secreta servida (2ª parada) e copia a linha
pronta de `--ficha` para `## Falta`, nunca 🐛 nem em Alertas. Starter, docs (EN e PT), `cli-conventions`, READMEs
(24 falhas) e `MANIFEST.txt` acompanham.

Testes: `tests/test_f36_seguranca_app.py`, 42 testes contra um servidor local com 8 respostas gravadas
(`sdd/fixtures/seguranca-app/`), escritos antes do código (12 `AT-nnn.antes.log` vermelhos); 7 sabotagens pegas.
Revisões externas: DESIGN (D1, 6 achados) e código em 4 rodadas (41 achados aplicados com teste, 4 rebatidos).

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| testes novos | LM-001, LM-002 | ✔ tratado | o script roda contra respostas gravadas dos dois lados; `AT-nnn.antes.log` vermelhos; 7 sabotagens |
| review | LM-003 | ✔ tratado | commit antes de cada rodada |
| urllib e redirecionamento | LM-057 | ✔ tratado | `http.client` direto; redirecionamento seguido à mão, só dentro da lista |
| chave de exemplo | LM-054 | ✔ tratado | chave e marcadores montados no teste; varredura sem achado |
| caminho pessoal no pacote | LM-012 (família) | ✔ tratado | o publish-gate barrou `/home/...` num teste da rodada 1; montado na hora |
| saída no Windows | LM-014, LM-017, LM-030, LM-042 | ✔ tratado | casca da varredura com `lib/python.sh`; `Sandbox` e constantes de `tests/apoio.py`; `test_windows` verde |
| starter | LM-035 | ✔ tratado | 6 trocas novas em `scripts/starter/trocas/sdd-seguranca.md`; `test_gerar_starter` verde |
| MANIFEST | LM-037 | ✔ tratado | script, teste e as 9 fixtures; publish-gate verde |
| teto de 500 linhas | LM-038 | ✔ tratado | release 471, seguranca 198 |
| linha de identificação | LM-053 | ✔ tratado | mordeu: o `references/MODO_INICIANTE.md` da release também traz a linha (o DESIGN tinha dado N.A.) |
| `discover` vazio | LM-058 | ✔ tratado | `test -f tests/test_f36_seguranca_app.py` no gate |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `MODO_INICIANTE.md` `linha de identificação` `sdd-release` `gerar-starter`
regra: A LM-053 vale também para a `sdd-release`: o starter monta a release a partir de `references/MODO_INICIANTE.md`, que traz a mesma linha `sdd-release vX.Y.Z · …` do SKILL.md; subir a versão só no SKILL derruba o gerador do starter (24 testes). **Do instead:** ao subir a versão de uma skill de `scripts/starter/modos.tsv`, troque a linha também no arquivo de modo que a tabela cita.
evidencia: sdd/features/DESIGN_F36_SEGURANCA_APP.md (Landmines, LM-053 dado como N.A.); commit da rodada 1 da revisão do código
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `máscara` `query` `relatório público` `formato a formato`
regra: Mascarar segredo formato a formato (URL absoluta, depois relativa, depois sem barra, depois depois da vírgula) rende um achado grave novo a cada rodada de revisão: na F36 foram 4 rodadas no mesmo ponto. **Do instead:** a regra de mascarar é pela forma do dado que não pode sair (todo trecho que começa por `?`, toda ocorrência da expressão de chave), aplicada num ponto único de saída, com um teste que planta o marcador em cada tipo de valor.
evidencia: sdd/reviews/LEDGER_REVISAO_F36_SEGURANCA_APP.md (R2@codex r1, R2@codex r2, R1@codex r3, R1@codex r4)
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 15 itens no manifest, script, catálogo, skills e testes acoplados pelos mesmos nomes |
| Recomendação | default |
| Decisão do usuário | default (Roberto, 2026-11-30, "padrao"); depois, "siga o pipeline até o release" |
| Refatorar | ligado |

---

## Drift detectado

- O catálogo passou de 22 para 24 fichas: READMEs (EN e PT), `docs/pt-BR/guia-do-aluno.md`, `tests/test_seguranca_catalogo.py` e o
  `test_seguranca_varredura.py` (o `--checklist` lista 22) mudaram junto; não estavam no manifest.
- Versões fixadas em 8 testes antigos (`sdd-release` 2.23.0, `sdd-seguranca` 1.1.0) e o `references/MODO_INICIANTE.md` da release.
- `bin/sdd-open.sh`: só o comentário do "único leitor".
- As 9 fixtures entram no pacote (o `MANIFEST.txt` declara as fixtures, como as outras de `sdd/fixtures/`), não só no repositório.
- Sabotagens do AT-006 e do AT-012 reapontadas (DESIGN 1.1): a guarda de domínio tem duas camadas; quebra de linha não chega ao relatório (o HTTP a descarta), então o risco do AT-012 é a crase.
- Revisão do código: saída 3 também para página com erro, redirecionamento para fora, cadeia longa e exceção interna; `--ficha --commit`; JS fora da lista deixa a nota parcial; gatilho lido só da sessão `### Segurança` (DEFINE 1.3, AT-006).

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/seguranca-app.sh` | ✅ |
| `tests/test_f36_seguranca_app.py` | ✅ |
| `sdd/fixtures/seguranca-app/` (8 respostas e o README) | ✅ |

---

## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):**
- **Passadas interrompidas** enquanto a revisão do código mudava o código (rodadas 1 a 4), sem resultado.
- **1ª passada completa** (`8e8c0f1`): saiu 2 — 3.274 testes, 1 falha no `test_f16w2_saida` (o Python embutido sem o
  bloco padrão de saída UTF-8), consertada em seguida · `evidence/F36_SEGURANCA_APP/GATE-1-vermelho.log`.
- **2ª passada** (`2e493a4`): saiu 2 no `check-versions`, porque a `main` publicou a v2.34.1 durante o build; rebase sem
  conflito.
- **3ª passada** (`eb02525`, depois do rebase): **exit 0** — 3.292 testes, 6 pulados, 38 min ·
  `evidence/F36_SEGURANCA_APP/GATE.log`.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o app responde com `Strict-Transport-Security: max-age=0` e `Content-Security-Policy: upgrade-insecure-requests` (os demais cabeçalhos do caso de origem corretos), the system **shall** registrar os dois como achados do S13 com a gravidade do catálogo, sair com 1, mostrar nota "por presença" A e a nossa C, e trazer cada achado em 4 linhas (o que é · risco · como consertar · como provar) mais a seção "verde enganoso" | `evidence/F36_SEGURANCA_APP/AT-001.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-001.log` · `evidence/F36_SEGURANCA_APP/AT-001.sabotagem.log` |
| AT-002 | **When** o app responde com os 6 cabeçalhos em valor correto, 404 genérico e sem CORS aberto, the system **shall** sair com 0 e nota A+; COOP/COEP/CORP ausentes aparecem só como informativos e um `X-XSS-Protection` presente vira aviso de limpeza que leva a nota a A **sem mudar a saída** (continua 0) | `evidence/F36_SEGURANCA_APP/AT-002.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-002.log` |
| AT-003 | **If** o app reflete um `Origin` falso com `Access-Control-Allow-Credentials: true`, **then** the system **shall** registrar um achado do S14; com `Access-Control-Allow-Origin: *` sem credenciais, um aviso do S14 | `evidence/F36_SEGURANCA_APP/AT-003.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-003.log` |
| AT-004 | **If** a rota inexistente devolve rastro de pilha, SQL ou caminho de arquivo, um `.map` responde 200, ou `Server`/`X-Powered-By` traz versão, **then** the system **shall** registrar um achado do S15 para cada caso; com 404 genérico e sem versão, nenhum | `evidence/F36_SEGURANCA_APP/AT-004.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-004.log` |
| AT-005 | **If** um JS servido por um domínio do slot casa com a expressão do S11, **then** the system **shall** sair com 2, com a chave mascarada (4 últimos caracteres) e o modo incidente apontado; **If** `/.env` ou `/.git/HEAD` responde 200 com conteúdo, **then** registra S23; **If** um `Set-Cookie` vem sem Secure ou sem HttpOnly, **then** registra S24 | `evidence/F36_SEGURANCA_APP/AT-005.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-005.log` · `evidence/F36_SEGURANCA_APP/AT-005.sabotagem.log` |
| AT-006 | **If** o slot `security.app_url` está vazio ou a URL pedida está fora de `security.app_url`/`security.app_dominios`, **then** the system **shall** sair com 64 sem nenhuma requisição; um redirecionamento para fora da lista não é seguido (um JS fora da lista vira aviso e deixa a nota parcial; a própria página fora da lista sai com 3, porque o 3xx não é a página); **If** a página do slot não responde (DNS, recusa, tempo esgotado), **then** sai com 3 (inconclusivo), sem nota | `evidence/F36_SEGURANCA_APP/AT-006.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-006.log` · `evidence/F36_SEGURANCA_APP/AT-006.sabotagem.log` |
| AT-007 | The system **shall** usar só GET, HEAD e OPTIONS, no máximo 30 requisições por rodada, sem enviar cookie (o servidor de teste registra método, contagem e cabeçalho `Cookie`) | `evidence/F36_SEGURANCA_APP/AT-007.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-007.log` · `evidence/F36_SEGURANCA_APP/AT-007.sabotagem.log` |
| AT-008 | The system **shall** gravar `APP_PUBLICADO.md` sem valor de cookie, trecho do corpo nem chave inteira (marcadores plantados no cookie, no corpo e na chave não aparecem no relatório) | `evidence/F36_SEGURANCA_APP/AT-008.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-008.log` · `evidence/F36_SEGURANCA_APP/AT-008.sabotagem.log` |
| AT-009 | The `seguranca-varredura.sh` **shall continue to** ler o catálogo com S23, S24 e `## Sondas` sem erro e com as saídas de hoje; os dois scripts veem as mesmas fichas com a mesma gravidade; **If** uma sonda cita um Snn inexistente, **then** `seguranca-app.sh` sai 64 | `evidence/F36_SEGURANCA_APP/AT-009.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-009.log` (a varredura e o catálogo continuam verdes) · `evidence/F36_SEGURANCA_APP/AT-009-leitores.log` (os dois leitores e a sonda sem ficha ou sem regra) |
| AT-010 | **Where** o DEFINE da frente tem gatilho `rota-publica` ou `login` (linha `(segurança) gatilhos:` da sessão `### Segurança` das Clarifications; DEFINE antigo sem ela: algum Snn da linha `Segurança` com esses gatilhos no catálogo, e a ficha diz que o DEFINE não registra os gatilhos), the release **shall** mandar os achados como pendência; **Where** não tem, uma linha informativa ("não vêm desta frente"); **While** o slot está vazio, uma linha ℹ️; os textos da `sdd-release` e da `sdd-seguranca` **shall** não conter mais a linha fixa como alerta, o 🐛 da conferência nem a regra "não acessa a URL" | `evidence/F36_SEGURANCA_APP/AT-010.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-010.log` |
| AT-011 | **If** o script acha uma chave secreta (S11) num JS servido ou um `/.env` servido (S23), **then** the system **shall** mostrar só a forma mascarada (4 últimos caracteres) e nunca o conteúdo do `/.env` na saída do terminal, no `APP_PUBLICADO.md` e no texto que a release grava na ficha e no ledger (marcadores plantados procurados nos três lugares) | `evidence/F36_SEGURANCA_APP/AT-011.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-011.log` · `evidence/F36_SEGURANCA_APP/AT-011.sabotagem.log` |
| AT-012 | **If** um cabeçalho, URL ou `Location` vindo do app traz quebra de linha, caractere de controle ou markdown (`|`, crase, `#`), **then** the system **shall** gravá-lo no relatório numa linha só, como código e escapado, cortado em 200 caracteres e sem a parte `?…` das URLs (o teste planta um `Location` com quebra de linha, crase, "✅ nota A+" e `?token=MARCADOR`: nada vira linha nova, nada fecha o trecho de código e o marcador não aparece) | `evidence/F36_SEGURANCA_APP/AT-012.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-012.log` · `evidence/F36_SEGURANCA_APP/AT-012.sabotagem.log` |

Os testes da revisão do código reforçam os ATs; as provas de que falham no código anterior a cada rodada estão em
`evidence/F36_SEGURANCA_APP/REVISAO-CODIGO.antes.log`, `REVISAO-CODIGO-R2.antes.log`, `REVISAO-CODIGO-R3.antes.log` e
`REVISAO-CODIGO-R4.antes.log`.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, quatro rodadas de revisão externa do código (revisor `codex`, 2º revisor
`claude`, auditor `openrouter:deepseek/deepseek-v4-flash`) e as 7 sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F36_SEGURANCA_APP.md`:

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Custo |
|---|---|---|---|---|---|
| D1 (DESIGN) | EXTERNAL_REVIEW_20261130-181708 | 6 | 6 | 0 | US$ 0,65 |
| 1 | EXTERNAL_REVIEW_20261130-200733 | 14 | 12 | 2 | US$ 1,17 |
| 2 | EXTERNAL_REVIEW_20261130-202222 (auditor passou do teto) | 10 | 10 | 0 | US$ 1,20 |
| 3 | EXTERNAL_REVIEW_20261130-204643 (com desempate) | 8 | 6 | 2 | US$ 2,03 |
| 4 | EXTERNAL_REVIEW_20261130-210419 (autorizada depois do teto D4) | 10 | 10 | 0 | US$ 1,41 |

Depois da rodada 4, o Roberto decidiu seguir sem uma 5ª (D4, 2026-11-30): os consertos dela têm teste que falha no
código anterior e trocam a máscara por regra única; a revisão externa dessa última mudança fica registrada como não feita.

---

## Segurança

nenhum

---

## Final Status

Pronto para publicar. Verify Gate verde, 42 testes da F36 e 7 sabotagens; revisão do código em 4 rodadas, a última
sem revisão externa dos próprios consertos (decisão D4 registrada). Pendência fora do Open: rodar a ferramenta da
plataforma privada contra `sdd/fixtures/seguranca-app/` e registrar só a contagem de divergências (D11).

---

## Next Step

**Ready for:** `/sdd-release F36_SEGURANCA_APP`
