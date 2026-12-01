# DEFINE: F36 Conferência automática do app publicado

> Um script só de leitura confere o app publicado (cabeçalhos, CORS, vazamentos, chave no JS, arquivo exposto, cookie),
> dá a nossa nota A+ a F pelo valor e entra na publicação depois do deploy, com a ficha falando só do que é da frente.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP |
| **Date** | 2026-11-30 |
| **Author** | define-agent (com Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O modo **app publicado** da `sdd-seguranca` é todo à mão: a pessoa acaba num verificador público de cabeçalhos que deu
nota A a um site com HSTS desligado (`max-age=0`) e CSP que não limita script, e a `sdd-release` grava em toda ficha uma
linha fixa `/sdd-seguranca app <URL>` que sai como 🐛 e repetida em `## Alertas`, sem olhar se a frente mudou algo
exposto (escopo: `ESCOPO_F36_SEGURANCA_APP.md`; decisões: `BRAINSTORM_F36_SEGURANCA_APP.md`).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem publica um app com o SDD Open | em geral sem experiência de segurança | não sabe ler cabeçalhos; confia no "A" de um site de terceiros; faz 4 passos à mão e pula os mais chatos (S07) |
| Quem mantém a frente | lê a ficha depois da release | pendência 🐛 que não é defeito, repetida em Alertas, que descreve o site inteiro em toda frente |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `sdd/bin/seguranca-app.sh` (bash + Python 3.9 stdlib, padrão da `seguranca-varredura.sh`): slots `security.app_url` e `security.app_dominios`; URL fora deles recusada sem requisição; só GET, HEAD e OPTIONS; ≤ 30 requisições |
| **MUST** | Sondas: S13 pelo valor (HSTS ≥ 180 dias, CSP que limita script, moldura, `nosniff`, Referrer-Policy, Permissions-Policy); S14 (reflexo com credenciais; `*`); S15 (rastro no 404, `.map` baixável, versão em `Server`/`X-Powered-By`); S11 no JS servido (exit 2); S23 (`/.env`, `/.git/HEAD`); S24 (cookie sem Secure/HttpOnly) |
| **MUST** | `sdd/reports/evidence/{F}/APP_PUBLICADO.md` mascarado, com a nota A+–F e o motivo, a nota "por presença" ao lado, 4 linhas por achado e a seção "verde enganoso" |
| **MUST** | Catálogo: seção `## Sondas` (fora de `## Itens`) e fichas S23 e S24 no contrato de 13 linhas; a varredura lê igual |
| **MUST** | `sdd-release`: roda o script depois do deploy, ao lado do smoke, fora do OK; fecho por gatilho do DEFINE; nunca 🐛 nem repetição em Alertas; exit 2 para e abre o modo incidente |
| **MUST** | `sdd-seguranca`: modo app publicado reescrito (lê o que qualquer visitante vê, só nos domínios do slot; a pessoa decide e responde); passos à mão só para S07 e a tela do S08 |
| **SHOULD** | COOP, COEP e CORP como informativos; `X-XSS-Protection` como aviso de limpeza |
| **SHOULD** | Casos novos em `.agents/skills/sdd-seguranca/evals/cases.json` para o modo automático |

---

## Success Criteria

- [ ] Caso de origem (resposta gravada, sem domínio): nota por presença **A**, nossa **C**, exit 1, 2 achados do S13.
- [ ] App correto: exit 0 e nota **A+** em ≤ 30 requisições.
- [ ] 0 requisições quando a URL está fora do slot (exit 64).
- [ ] 0 métodos além de GET, HEAD e OPTIONS em toda a suíte de testes.
- [ ] 0 ocorrências dos marcadores plantados (cookie, corpo, chave) no relatório.
- [ ] 0 ocorrências da linha fixa `/sdd-seguranca app <URL>` como pendência 🐛 nos textos da release.
- [ ] A suíte inteira do repositório continua verde (a varredura sem mudança de saída).

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o app responde com `Strict-Transport-Security: max-age=0` e `Content-Security-Policy: upgrade-insecure-requests` (os demais cabeçalhos do caso de origem corretos), the system **shall** registrar os dois como achados do S13 com a gravidade do catálogo, sair com 1, mostrar nota "por presença" A e a nossa C, e trazer cada achado em 4 linhas (o que é · risco · como consertar · como provar) mais a seção "verde enganoso" | test |
| AT-002 | Event-driven | **When** o app responde com os 6 cabeçalhos em valor correto, 404 genérico e sem CORS aberto, the system **shall** sair com 0 e nota A+; COOP/COEP/CORP ausentes aparecem só como informativos e um `X-XSS-Protection` presente vira aviso de limpeza que leva a nota a A **sem mudar a saída** (continua 0) | test |
| AT-003 | Unwanted | **If** o app reflete um `Origin` falso com `Access-Control-Allow-Credentials: true`, **then** the system **shall** registrar um achado do S14; com `Access-Control-Allow-Origin: *` sem credenciais, um aviso do S14 | test |
| AT-004 | Unwanted | **If** a rota inexistente devolve rastro de pilha, SQL ou caminho de arquivo, um `.map` responde 200, ou `Server`/`X-Powered-By` traz versão, **then** the system **shall** registrar um achado do S15 para cada caso; com 404 genérico e sem versão, nenhum | test |
| AT-005 | Unwanted | **If** um JS servido por um domínio do slot casa com a expressão do S11, **then** the system **shall** sair com 2, com a chave mascarada (4 últimos caracteres) e o modo incidente apontado; **If** `/.env` ou `/.git/HEAD` responde 200 com conteúdo, **then** registra S23; **If** um `Set-Cookie` vem sem Secure ou sem HttpOnly, **then** registra S24 | test |
| AT-006 | Unwanted | **If** o slot `security.app_url` está vazio ou a URL pedida está fora de `security.app_url`/`security.app_dominios`, **then** the system **shall** sair com 64 sem nenhuma requisição; um redirecionamento para fora da lista não é seguido (um JS fora da lista vira aviso e deixa a nota parcial; a própria página fora da lista sai com 3, porque o 3xx não é a página); **If** a página do slot não responde (DNS, recusa, tempo esgotado), **then** sai com 3 (inconclusivo), sem nota | test |
| AT-007 | Ubiquitous | The system **shall** usar só GET, HEAD e OPTIONS, no máximo 30 requisições por rodada, sem enviar cookie (o servidor de teste registra método, contagem e cabeçalho `Cookie`) | test |
| AT-008 | Ubiquitous | The system **shall** gravar `APP_PUBLICADO.md` sem valor de cookie, trecho do corpo nem chave inteira (marcadores plantados no cookie, no corpo e na chave não aparecem no relatório) | test |
| AT-009 | Non-regression | The `seguranca-varredura.sh` **shall continue to** ler o catálogo com S23, S24 e `## Sondas` sem erro e com as saídas de hoje; os dois scripts veem as mesmas fichas com a mesma gravidade; **If** uma sonda cita um Snn inexistente, **then** `seguranca-app.sh` sai 64 | test |
| AT-010 | State + Optional | **Where** o DEFINE da frente tem gatilho `rota-publica` ou `login` (linha `(segurança) gatilhos:` da sessão `### Segurança` das Clarifications; DEFINE antigo sem ela: algum Snn da linha `Segurança` com esses gatilhos no catálogo, e a ficha diz que o DEFINE não registra os gatilhos), the release **shall** mandar os achados como pendência; **Where** não tem, uma linha informativa ("não vêm desta frente"); **While** o slot está vazio, uma linha ℹ️; os textos da `sdd-release` e da `sdd-seguranca` **shall** não conter mais a linha fixa como alerta, o 🐛 da conferência nem a regra "não acessa a URL" | test (texto) |
| AT-011 | Unwanted | **If** o script acha uma chave secreta (S11) num JS servido ou um `/.env` servido (S23), **then** the system **shall** mostrar só a forma mascarada (4 últimos caracteres) e nunca o conteúdo do `/.env` na saída do terminal, no `APP_PUBLICADO.md` e no texto que a release grava na ficha e no ledger (marcadores plantados procurados nos três lugares) | test |
| AT-012 | Unwanted | **If** um cabeçalho, URL ou `Location` vindo do app traz quebra de linha, caractere de controle ou markdown (`|`, crase, `#`), **then** the system **shall** gravá-lo no relatório numa linha só, como código e escapado, cortado em 200 caracteres e sem a parte `?…` das URLs (o teste planta um `Location` com quebra de linha, crase, "✅ nota A+" e `?token=MARCADOR`: nada vira linha nova, nada fecha o trecho de código e o marcador não aparece) | test |

**Padrões considerados:** While e Where no AT-010 · If/Then em AT-003 a AT-006, AT-009, AT-011 e AT-012 · não é bugfix (o AT-009 guarda a
varredura mesmo assim).

**Regra da nota (Clarifications, sessão 2026-11-30; escada lida de cima para baixo, revisão D1):** **F** chave secreta
no JS (exit 2) ou ≥ 2 altos · **D** 1 alto ou ≥ 4 médios · **C** 2–3 médios, ou 1 médio + ≥ 1 baixo, ou ≥ 3 baixos ·
**B** 1 médio, ou 1–2 baixos · **A** só avisos de limpeza · **A+** nenhum achado nem limpeza. Informativos não mudam a
nota. A nota "por presença" é calculada pela mesma leitura, contando só se os 6 cabeçalhos existem.

**Saídas:** 0 sem achado (limpeza e informativos não contam) · 1 achados · 2 chave secreta no JS · 3 inconclusivo (a página não respondeu; sem nota, nunca ✅) · 64 erro de uso
(slot, URL fora da lista, catálogo ilegível, sonda com Snn inexistente).

---

## Clarifications

### Session 2026-11-30

- [x] (escopo) A skill lê a URL publicada? → sim, só GET/HEAD/OPTIONS, só os domínios do slot, ≤ 30 requisições; a pessoa decide sobre cada achado (brainstorm, D2); integrado em Goals e AT-006/AT-007
- [x] (dados) Onde moram as sondas? → seção `## Sondas` do catálogo, fora de `## Itens` (brainstorm, D7); integrado em Goals e AT-009
- [x] (NFR) Como a nota desce de A+ a F? → degraus pela gravidade do pior problema (tabela acima); integrado em AT-001/AT-002
- [x] (sinal de conclusão) Aviso de limpeza e informativos mudam a saída? → não: saem 0 e só aparecem no relatório; a limpeza tira o "+", o informativo não muda a nota (revisão D1, R2); integrado em AT-002 e em Saídas
- [x] (segurança) S10 aplicado → AT-011; S17 aplicado → AT-012 (recomendações G16 e G14 da governança absorvidas)
- [x] (design) A release é texto que o agente segue: para o AT-011 ser testável, o script entrega pronta a linha da ficha e a release só a copia
- [x] (integrações) Verificador público de cabeçalhos → nunca chamado; o que ele confere é reproduzido pelo comportamento; citado só de forma genérica

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f36_seguranca_app.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/seguranca-app.sh && /usr/bin/python3 -m json.tool .agents/skills/sdd-seguranca/evals/cases.json >/dev/null && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f36_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** AT-001 a AT-012 têm, cada um, um método de teste nomeado `test_at0NN_*` em
`tests/test_f36_seguranca_app.py` (servidor local `http.server` com as respostas gravadas em
`sdd/fixtures/seguranca-app/`); o AT-009 roda também a suíte existente da varredura (`test_seguranca_*.py`, na
descoberta completa). O pacote publicado precisa levar o script novo (`test -f $P/sdd/bin/seguranca-app.sh`).

**Baseline vermelho:** antes do Build, `tests/test_f36_seguranca_app.py` não existe e o `cmd` sai ≠ 0 no primeiro
termo.

---

## Out of Scope

- S2 (S01, S03, S04, S08 vistos de fora com a chave pública): versão seguinte desta frente.
- S4 inteira: rodada periódica, comparação com a rodada anterior, S07 ativo, consultas a terceiros (`--terceiros`).
- Chamar qualquer verificador público de cabeçalhos ou a ferramenta da plataforma privada (R1).
- Teste de intrusão ativo, força bruta, varredura de portas ou de outros hosts; login, cadastro, troca de senha, e-mail.
- Corrigir o HSTS, a CSP ou a UX do projeto de origem.
- Módulo Python compartilhado do catálogo (abordagem C do brainstorm).

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Do projeto privado só a forma dos achados e contagens; regras reescritas do comportamento; verificador público citado só de forma genérica | fixtures sintéticas, sem domínio |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh` | sem `requests`; `urllib` com redirecionamento controlado à mão |
| Technical | Varredura sem rede e sem mudança de saída; fichas em exatamente 13 linhas | `## Sondas` fora de `## Itens`; S23/S24 com `padrao: só à mão`, `bloqueia: nao` |
| Technical | Release: hoje "a única parada depois do deploy é o smoke vermelho" | passa a ter 2 paradas (exit 2); o deploy não é revertido |
| Versão | `sdd-seguranca` e `sdd-release` sobem de versão; `check-versions.py` no gate | Design lista as versões novas |
| Testes | `tests/test_f18_f20_textos.py:92` fixa o texto da linha antiga | muda junto da `sdd-release` |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-app.sh` (novo); `.agents/skills/sdd-seguranca/` (SKILL, catálogo, evals); `.agents/skills/sdd-release/` (SKILL, `references/seguranca.md`); `sdd/config.example.yaml`; `tests/`; `sdd/fixtures/seguranca-app/` | script irmão da varredura (abordagem A) |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | só leitura HTTP; testes com servidor local |
| **LLM Prompts** | false | nenhum prompt de runtime; o texto didático vem do catálogo, sem modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Governança** | GOVERNANCA_REVIEW_F36_SEGURANCA_APP.md · 0 aplicadas · 0 recusadas · 0 adiadas | revisor fresco, 2026-11-30: tema dado pessoal; 0 lacunas, 18 N.A., 2ª camada G14 e G16 |
| **Segurança** | 2 aplicados (S10, S17) · 0 recusados · 0 adiados | 2026-11-30 — gatilho dado-de-terceiros (o app conferido pode responder dado de clientes; o relatório é público e permanente); stack nenhuma, só itens `todas`; S10 → AT-011 (cobre o G16 da governança), S17 → AT-012 (cobre o G14) |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration, consulta nem função de banco | 2026-11-30 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | 30 requisições cobrem página, 404, `.map`, `/.env`, `/.git/HEAD`, OPTIONS do CORS e os JS da página | sondas de JS truncadas; o relatório diz quantos JS ficaram de fora | [ ] |
| A-002 | Logo depois do deploy o host já serve a versão nova | relatório da versão anterior; Design decide espera ou nova tentativa | [ ] |
| A-003 | A ferramenta privada, rodada fora do repositório contra as fixtures, diverge em poucos casos | divergências viram casos novos ou decisões registradas | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | caso de origem com cabeçalhos e efeito na ficha |
| Users | 3 | duas personas com dor concreta |
| Goals | 3 | MUST/SHOULD fechados, YAGNI registrado |
| Success | 3 | números e zeros verificáveis |
| Scope | 2 | S2 adiada para a versão seguinte; fronteira com a F35 só no ponto de chamada da release |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design (Governança, Segurança e Desempenho pelos passos 11 a 13).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-11-30 | define-agent | Initial version |
| 1.1 | 2026-11-30 | design-agent | Saída 3 (inconclusivo) no AT-006 e em Saídas — decisão do Design com o Roberto |
| 1.2 | 2026-11-30 | design-agent | Revisão D1: escada da nota completa e informativo fora da nota (R2, R6); gatilho pela linha `gatilhos:` (R4); crase no AT-012 (R5); linha de gatilhos da própria F36 |
| 1.3 | 2026-11-30 | build-agent | Revisão do código, rodada 3 (R2@claude): AT-006 diz o que acontece com JS e com a própria página fora da lista |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F36_SEGURANCA_APP.md` — UX review pulado: a feature não tem interface
(script de terminal e texto de relatório; a didática é conferida pelos AT-001/AT-002).
