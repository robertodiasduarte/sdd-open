# DEFINE: F36 Conferência automática do app publicado — S2 (o banco visto de fora)

> Com a chave pública que a própria página entrega, o `seguranca-app.sh` passa a conferir de fora, só lendo, o que o
> banco Supabase deixa qualquer visitante ver: tabela legível (S01), função exposta (S03), bucket público (S04) e
> cadastro aberto sem confirmação (S08); sem Supabase, o formulário de cadastro (S08). A S1 (`v2.35.0`, DEFINE 1.3 em
> `sdd/archive/F36_SEGURANCA_APP/`) não é reaberta; os ATs continuam a numeração dela.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP (slice s2) |
| **Date** | 2026-12-01 |
| **Author** | define-agent (com Roberto) |
| **Status** | Ready for Build |
| **Clarity Score** | 15/15 |

---

## Problem Statement

A falha mais comum de app feito com IA (tabela, função ou bucket que a chave pública alcança, e cadastro aberto sem
confirmação de e-mail) só é conferida hoje pela busca de texto no repositório (`seguranca-varredura.sh`). Ninguém
confere em produção o que a chave pública, que a própria página entrega a qualquer visitante, consegue ver; o painel do
banco muda sem passar por nenhum diff (escopo: `sdd/archive/F36_SEGURANCA_APP/ESCOPO_F36_SEGURANCA_APP.md`, seção 1,
item 5; decisões: `sdd/features/BRAINSTORM_F36_SEGURANCA_APP.md`).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem publica um app com Supabase pelo SDD Open | em geral sem experiência de segurança | não sabe que a chave pública lê a tabela; a varredura de texto não vê o painel do banco |
| Quem mantém a frente | lê a ficha depois da release | precisa saber se o achado do banco é da frente (gatilho `banco`, `upload`, `login`) ou do site |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Descoberta: endereço do Supabase e chave pública (token de papel `anon` ou `sb_publishable_`) procurados no HTML e nos JS já lidos; banco fora de `security.app_dominios` não recebe nenhum pedido e sai "não conferido" com a linha exata para acrescentar |
| **MUST** | Sondas: A01 (HEAD com contagem por tabela; nomes da lista da raiz e do JS), A03 (função na lista da raiz, nunca chamada), A04 (bucket público), A08 (configuração de login; sem Supabase, formulário de cadastro com senha); só GET/HEAD ao banco, nunca `/rpc/`, ≤ 10 pedidos ao banco dentro dos 30 da rodada |
| **MUST** | Relatório: `APP_PUBLICADO.md` traz só a contagem por ficha; nomes no terminal (e no arquivo só com `--nomes`); chave com os 4 últimos caracteres; "cobertura parcial" quando a lista da raiz está fechada; achado do banco = saída 1 |
| **MUST** | Catálogo: 5 linhas novas em `## Sondas` (A01-tabela, A03-funcao, A04-bucket, A08-cadastro e o informativo A08-aberto) citando as fichas existentes; nenhuma ficha nem slot novo |
| **MUST** | `sdd-release`: o fecho trata achado como pendência da frente também com os gatilhos `banco` e `upload` |
| **MUST** | `sdd-seguranca` 1.2.0 (modo app publicado diz o que o banco confere sozinho); `sdd-define` com o passo 12 citando a linha `(segurança) gatilhos:` e o `web/MODO_WEB.md` junto |
| **MUST** | Testes: imitação do Supabase no servidor local da suíte (3 sistemas); prova com Supabase local que pula sem Docker; sabotagens novas (pedir ao banco fora da lista, gravar nome sem `--nomes`, teto do banco, chave de serviço, nome inválido); "nunca chamar função" provado pelo log do servidor imitado (nenhum caminho do código monta `/rpc/`: a guarda é segunda camada, revisão D1) |
| **SHOULD** | Evals `app-publicado-automatico`, `app-publicado-slot-vazio` e um novo do banco, rodados em contexto novo |
| **SHOULD** | Revisão externa (codex revisor, `openrouter:deepseek/deepseek-v4-flash` auditor) cobrindo o diff da S2 e os consertos da rodada 4 e do raio de impacto da S1 |

---

## Success Criteria

- [ ] Supabase local com 4 problemas plantados e 4 casos certos: **4 de 4** achados, **0 de 4** falsos.
- [ ] **0** pedidos a `/rpc/`, **0** métodos além de GET/HEAD ao banco, **≤ 10** pedidos ao banco e **≤ 30** no total em toda a suíte.
- [ ] **0** pedidos ao banco quando o domínio dele está fora da lista.
- [ ] **0** nomes plantados no `APP_PUBLICADO.md` sem `--nomes`; **0** chaves inteiras em arquivo, terminal ou log de sabotagem.
- [ ] Página sem Supabase: saída e nota iguais às da S1; os 42 testes da S1 continuam verdes; a suíte inteira continua verde.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-013 | Event-driven | **When** a página traz o endereço do Supabase (dentro da lista) e a chave pública, e o banco imitado tem tabela com contagem > 0, função na lista da raiz, bucket público e cadastro aberto sem confirmação de e-mail, the system **shall** registrar A01, A03, A04 e A08 com a gravidade da ficha e sair 1; contagem recusada, função ausente da lista, bucket privado e cadastro fechado não geram achado | test |
| AT-014 | Event-driven | **When** o script roda contra o Supabase local com 4 problemas plantados e 4 casos certos, the system **shall** achar exatamente os 4 problemas; a chave vem de `supabase status` em tempo de execução e só aparece mascarada; sem Docker ou sem o CLI, o teste pula dizendo por quê | test |
| AT-015 | Unwanted | **If** o domínio do banco não está em `security.app_dominios`, **then** the system **shall** fazer 0 pedidos a ele, marcar as 4 sondas de achado (A01, A03, A04, A08-cadastro; o informativo A08-aberto não conta) "não conferido" com a linha exata para acrescentar e seguir com as sondas da S1 | test |
| AT-016 | Ubiquitous | The system **shall** usar com o banco só GET e HEAD, nunca um caminho `/rpc/`, no máximo 10 pedidos ao banco e 30 no total, e mandar a chave pública só ao domínio do banco (o servidor imitado registra método, caminho, contagem e cabeçalhos) | test |
| AT-017 | Unwanted | **If** a lista da raiz responde fechada, **then** the system **shall** marcar A03 "não conferido", seguir A01 e A04 com os nomes do JS e dizer "cobertura parcial"; **If** uma tabela dá contagem 0, **then** não registra achado e diz "vazia ou protegida" | test |
| AT-018 | Optional | **Where** o cadastro está aberto com confirmação de e-mail, ou, sem Supabase, a página aponta um formulário de cadastro com campo de senha, the system **shall** registrar um informativo do S08, sem mudar a saída | test |
| AT-019 | Unwanted + Optional | **If** o script roda sem `--nomes`, **then** `APP_PUBLICADO.md` **shall** trazer só a contagem por ficha (nomes plantados como marcador não aparecem) e o terminal mostra os nomes; **Where** `--nomes` é passado, o arquivo traz os nomes; em todos os casos a chave aparece só com os 4 últimos caracteres no arquivo, no terminal e nos logs de sabotagem | test |
| AT-020 | Unwanted | **If** um JS servido traz uma chave de papel de serviço, **then** the system **shall** sair 2 (S11) sem usá-la em nenhum pedido | test |
| AT-021 | Optional | **Where** o DEFINE da frente tem gatilho `banco` ou `upload` (além de `rota-publica` e `login`), the release **shall** mandar os achados do banco como pendência da frente; sem esses gatilhos, eles ficam na linha informativa do site | test (texto) |
| AT-022 | Non-regression | The system **shall continue to** dar, para página sem Supabase, a mesma saída e a mesma nota da S1, com os testes da S1 verdes; as 5 linhas novas de `## Sondas` (A01-tabela, A03-funcao, A04-bucket, A08-cadastro, A08-aberto) têm regra no script (sem uma das duas, sai 64); o passo 12 da `sdd-define` e o `web/MODO_WEB.md` citam a linha `(segurança) gatilhos:` | test |
| AT-023 | Unwanted | **If** um nome de tabela, função ou bucket vindo da lista da raiz ou do JS traz `/`, `?`, `&`, `#`, `..` ou qualquer caractere fora de letra, número e `_`, **then** the system **shall** descartá-lo sem fazer pedido e contá-lo em "nomes recusados: N" (o servidor imitado planta `x?select=*` e `../rpc/f`, e nenhum pedido sai para eles) — S05 | test |
| AT-024 | Unwanted | **If** o script acha a chave pública ou uma chave de papel de serviço, **then** the system **shall** mostrar só os 4 últimos caracteres na saída do terminal, no `APP_PUBLICADO.md` e na linha que o `--ficha` entrega à release (as duas chaves, montadas em tempo de execução, são procuradas inteiras nos três lugares) — S10 | test |

**Padrões considerados:** If/Then em AT-015, AT-017, AT-019, AT-020, AT-023 e AT-024 · Where em AT-018, AT-019 e AT-021 · While: N.A.
(o script não tem estado que dure entre rodadas) · shall continue to no AT-022 (não é bugfix, mas guarda a S1).

**Saídas (iguais às da S1):** 0 sem achado · 1 achados (inclusive do banco) · 2 chave secreta no JS (inclusive chave de
papel de serviço) · 3 inconclusivo · 64 erro de uso.

---

## Clarifications

### Session 2026-12-01

- [x] (escopo) S03 chama a função? → não; só confere se a lista da raiz a mostra para a chave pública (brainstorm, pergunta 1); integrado em Goals e AT-016/AT-017
- [x] (dados) De onde vêm os nomes? → lista da raiz quando aberta + nomes no JS (brainstorm, pergunta 2); integrado em AT-013/AT-017
- [x] (integrações) Teste com Supabase real? → imitação na suíte + Supabase local como prova à parte, que pula sem Docker (brainstorm, pergunta 3); integrado em AT-013/AT-014
- [x] (dados) Como o script sabe se grava os nomes no arquivo? → nunca por padrão; a pessoa liga com `--nomes` (sem consulta ao host do repositório, sem slot novo; repositório privado não ganha os nomes sozinho); integrado em Goals e AT-019
- [x] (sinal de conclusão) S01 é `bloqueia: sim`: vira parada depois do deploy? → não; achado do banco é saída 1, a parada continua só para chave secreta (D12 da S1 não reaberta)
- [x] (escopo) Fecho da release → amplia a D5 da S1 com os gatilhos `banco` e `upload`; integrado em AT-021

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros, banco
- [x] (segurança) S05 aplicado → AT-023; S10 aplicado → AT-024 (cobre o G16 da governança)
- [x] (segurança) S17 já atendido: com o AT-023 os nomes vindos do banco só têm letra, número e `_`, e o resto do texto passa pela escrita única da S1 (AT-012)

### Desempenho

- [x] (desempenho) N.A. — a feature não cria tabela, migration, consulta nem função; só lê, com teto de 10 pedidos ao banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "grep -q '^| A01-tabela |' .agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md && test -f tests/test_f36_supabase_local.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/seguranca-app.sh && /usr/bin/python3 -m json.tool .agents/skills/sdd-seguranca/evals/cases.json >/dev/null && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f36_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** AT-013, AT-015 a AT-020, AT-022, AT-023 e AT-024 têm cada um um método `test_at0NN_*` em
`tests/test_f36_seguranca_app.py` (servidor local que imita também o Supabase); AT-014 em
`tests/test_f36_supabase_local.py` (Supabase local; pula sem Docker, e o Build guarda o log da rodada com Docker como
evidência do A9); AT-021 e a parte de texto do AT-022 são testes de texto no mesmo arquivo da S2. A suíte completa
guarda a S1 e a varredura.

**Baseline vermelho:** antes do Build, `## Sondas` não tem a linha `A01-tabela` e o `cmd` sai ≠ 0 no primeiro termo.

---

## Out of Scope

- Listar arquivos de bucket (exige POST), ler linha de tabela, chamar função, conferir logado com duas contas.
- GraphQL do Supabase, provedores de login social, Firebase e outros bancos.
- Supabase local na suíte do GitHub.
- Toda a S4 (rodada periódica, S07 ativo, consultas a terceiros).
- Teste de intrusão ativo, força bruta, varredura de portas ou de outros hosts; qualquer escrita ou chave de serviço.
- Consultar o host do repositório para saber se ele é público.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Do projeto privado só a forma dos achados e contagens; regras reescritas do comportamento | prova com Supabase local montado no teste |
| Segredo | Chave de teste nunca literal no repositório nem sem máscara em log (inclusive de sabotagem) | chave montada ou lida de `supabase status` em tempo de execução |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; a suíte não depende de Docker | imitação em `http.server` |
| Technical | Decisões da S1 (DEFINE 1.3, DESIGN 1.1) intactas: teto 30, só GET/HEAD/OPTIONS, redirecionamento à mão na lista, máscara única | o bloco do banco usa o mesmo cliente HTTP (abordagem A) |
| Technical | A S1 não manda `Authorization`; o banco exige a chave pública em `apikey`/`Authorization` | só ao domínio do banco e só a chave pública achada (AT-016) |
| Versão | `sdd-seguranca` 1.2.0, `sdd-release` 2.24.0, `sdd-define` versão menor; Open `v2.36.0`; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-app.sh` (bloco no `conferir()`); `.agents/skills/sdd-seguranca/` (SKILL, catálogo, evals); `.agents/skills/sdd-release/` (fecho); `.agents/skills/sdd-define/` (passo 12, `web/MODO_WEB.md`); `sdd/config.example.yaml` (comentário); `tests/` | abordagem A do brainstorm |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | Supabase local só na prova à parte |
| **LLM Prompts** | false | nenhum prompt de runtime; o texto vem do catálogo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Governança** | GOVERNANCA_REVIEW_F36_SEGURANCA_APP.md · 0 aplicadas · 0 recusadas · 0 adiadas | revisor fresco, 2026-12-01 (2ª tentativa; a 1ª falhou por escrita minha em `sdd/traces/` durante a revisão): tema dado pessoal; 0 lacunas, 18 N.A., 2ª camada G14 e G16 |
| **Segurança** | 2 aplicados (S05, S10) · 0 recusados · 0 adiados | 2026-12-01 — gatilhos dado-de-terceiros e banco; stack nenhuma, só itens `todas`; S05 → AT-023, S10 → AT-024 (cobre o G16); S17 já atendido (AT-023 + AT-012 da S1); G14 coberto pelo padrão sem nomes no arquivo (AT-019) |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco da feature; só leitura com teto | 2026-12-01 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-101 | O Supabase responde HEAD com `Prefer: count=exact` trazendo a contagem em `Content-Range`, sem corpo | A01 precisa de GET com `limit=0`; confirmar no Supabase local no Design | [x] confirmado no Supabase local em 2026-12-01 (DESIGN, Decision 3) |
| A-102 | `/auth/v1/settings` responde à chave pública com `disable_signup` e `mailer_autoconfirm` | A08 sem Supabase-config; confirmar no Supabase local | [x] confirmado no Supabase local em 2026-12-01 (DESIGN, Decision 3) |
| A-103 | A lista da raiz (`/rest/v1/`) pode estar fechada à chave pública | já previsto: cobertura parcial (AT-017) | [x] confirmado no Supabase local em 2026-12-01 (DESIGN, Decision 3) |
| A-104 | Há uma leitura só-GET que diz se um bucket é público | sem ela, A04 só pelos nomes do JS e por GET de objeto público; confirmar no Design | [x] confirmado no Supabase local em 2026-12-01 (DESIGN, Decision 3) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | item 5 do escopo, falha mais comum de app feito com IA |
| Users | 3 | duas personas com dor concreta |
| Goals | 3 | MUST/SHOULD fechados, YAGNI registrado |
| Success | 3 | 4/4 e 0/4, zeros e tetos verificáveis |
| Scope | 3 | as 4 suposições sobre o Supabase confirmadas no Supabase local (Design 2.1) |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design (Governança, Segurança e Desempenho pelos passos 11 a 13).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.1 | 2026-12-01 | design-agent | 5 linhas em `## Sondas` (A08 com achado e informativo); A-101 a A-104 confirmadas no Supabase local; revisão D2: AT-015 diz as 4 sondas de achado (R3@claude); sabotagem de "chamar função" trocada pela prova por fora (D1, R1@claude) |
| 2.0 | 2026-12-01 | define-agent | S2: AT-013 a AT-024 (AT-023 e AT-024 da segurança) (a S1 está em `sdd/archive/F36_SEGURANCA_APP/DEFINE_F36_SEGURANCA_APP.md`, 1.3) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F36_SEGURANCA_APP.md` — UX review pulado: a feature não tem interface
(script de terminal e texto de relatório).
