# DEFINE: F36S3 Consertos do `seguranca-app.sh`

> A conferência do app publicado (`sdd/bin/seguranca-app.sh`, S1 `v2.35.0` e S2 `v2.36.0`) tem 8 defeitos achados na
> revisão de 01/12 (linha F36 do `sdd/ROADMAP.md`): ela aprova o que devia reprovar (CSP com `script-src-elem` frouxo,
> HSTS e `Referrer-Policy` malformados), não diz quando leu só parte (corpo cortado em 512 KiB, sonda de arquivo interno
> que falhou), roda Python que lê módulo da pasta atual e, no `--ficha`, sai 64 ou diz "outro commit" no lugar do motivo.
> Esta frente conserta os 8, as 2 ressalvas do raio de impacto da S2 e faz a revisão externa que a `v2.36.0` dispensou.
> Decisões D1–D12 da S1 e D1–D11 da S2 não se reabrem.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S3_SEGURANCA_APP_CONSERTOS |
| **Date** | 2026-12-01 |
| **Author** | define-agent (frente S3, sem brainstorm: a lista vem do ROADMAP e do HANDOFF da F36) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O `seguranca-app.sh` existe para não repetir o "verde enganoso" dos verificadores públicos, mas ainda aprova três
formas de cabeçalho que um navegador trata como fracas ou inválidas, esconde duas leituras parciais (nota sem
"(parcial)") e, no fecho da release, pode derrubar a linha da ficha (saída 64) ou trocar o motivo de um erro de uso por
"outro commit". O núcleo Python também roda com a pasta atual no caminho de módulos: um `json.py` plantado no projeto
seria executado. Fonte: `sdd/ROADMAP.md` (F36, `proxima`) e `sdd/handoffs/HANDOFF_F36_SEGURANCA_APP.md` (`## Falta`).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem publica um app pelo SDD Open | lê a nota e os achados depois do deploy | recebe nota boa com CSP, HSTS ou `Referrer-Policy` que o navegador ignora; não sabe que parte da página não foi lida |
| Quem fecha a release | copia a linha do `--ficha` para a ficha | a linha some (saída 64) ou diz "outro commit" quando o motivo real era outro |
| Quem mantém o método | roda o script em qualquer pasta | um módulo com nome da biblioteca padrão na pasta atual muda o que o script faz |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Núcleo Python isolado (`python3 -I`): nem a pasta atual nem variáveis `PYTHON*` entram no caminho de módulos |
| **MUST** | Corpo maior que 512 KiB (página ou JS) marcado: nota "(parcial)" e linha em "Não conferido" com o endereço sem query |
| **MUST** | CSP: `script-src-elem` e `script-src-attr`, quando presentes, julgados como o `script-src` (`'unsafe-inline'` sem nonce ou hash válido é achado) |
| **MUST** | HSTS malformado é achado: `max-age` repetido, valor que não é só dígitos (com ou sem aspas fechadas), diretiva repetida |
| **MUST** | `Referrer-Policy` sem nenhum valor conhecido é achado; vale o último valor conhecido (o que o navegador faz) |
| **MUST** | Sonda de arquivo interno (`/.env`, `/.git/HEAD`, `.map`) que não teve resposta entra em "Não conferido" (hoje o erro é descartado) |
| **MUST** | `--ficha` nunca sai 64 por estado do projeto (catálogo ausente, DEFINE ilegível): sai 0 com a linha e a ressalva; 64 só para chamada errada |
| **MUST** | O relatório de ERRO DE USO traz a linha `data: … · commit: …`, e o `--ficha` com o mesmo SHA diz o motivo, não "outro commit" |
| **SHOULD** | Ressalvas da S2: `seguranca.md` da `sdd-release` cita o caso parcial do `--ficha`; o `web/MODO_WEB.md` da `sdd-define` traz os nomes exatos dos gatilhos; o leitor dos gatilhos ignora caixa, acento e espaço |
| **SHOULD** | Revisão externa (codex revisor, `openrouter:deepseek/deepseek-v4-flash` auditor) do diff da S3 **e** do bloco da rodada 4 da S2 e da regra das 3 respostas seguidas do bucket, que a `v2.36.0` dispensou |

---

## Success Criteria

- [ ] 8 de 8 defeitos com um teste que falha na árvore de `27dc1f4` e passa depois (log `AT-0NN.antes.log` vermelho).
- [ ] **0** execuções de módulo plantado na pasta atual.
- [ ] **0** casos de cabeçalho malformado dos testes aprovados; **0** falsos em valores válidos (aspas fechadas, valor desconhecido seguido de um conhecido).
- [ ] **0** saídas 64 do `--ficha` com `--define` presente.
- [ ] Os testes da S1 e da S2 (`test_f36_*.py`) e a suíte inteira continuam verdes.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** a pasta de onde o script roda tem um `json.py` (módulo que o núcleo importa) ou `PYTHONPATH` aponta para uma pasta com ele, **then** the system **shall** usar o da biblioteca padrão: o módulo plantado não roda (o marcador que ele gravaria não existe) e a conferência sai como sem ele | test |
| AT-002 | Unwanted | **If** a página ou um JS lido passa de 512 KiB, **then** the system **shall** julgar só os primeiros 512 KiB, pôr "(parcial)" na nota e listar em "Não conferido" a linha "maior que 512 KiB, lido só o começo: <endereço sem query>"; abaixo do limite, nada muda | test |
| AT-003 | Unwanted | **If** a CSP traz `script-src-elem` ou `script-src-attr` com `'unsafe-inline'` sem nonce ou hash válido, **then** the system **shall** registrar A13-csp mesmo com `script-src` restrito; com as duas restritas (ou ausentes), sem achado | test |
| AT-004 | Unwanted | **If** o `Strict-Transport-Security` tem `max-age` repetido, valor com algo além de dígitos (`31536000abc`, aspas sem fechar) ou outra diretiva repetida, **then** the system **shall** registrar A13-hsts; `max-age="31536000"; includeSubDomains` continua sem achado | test |
| AT-005 | Unwanted | **If** o `Referrer-Policy` não tem nenhum valor conhecido (`strict-orign`, `same-origin unsafe-url` separado por espaço), **then** the system **shall** registrar A13-referrer; **When** a lista traz um valor desconhecido seguido ou precedido de um conhecido seguro, vale o último conhecido e não há achado | test |
| AT-006 | Unwanted | **If** o pedido de `/.env`, `/.git/HEAD` ou de um `.map` não tem resposta (conexão perdida, redirecionamentos demais), **then** the system **shall** listar a sonda em "Não conferido" e pôr "(parcial)" na nota | test |
| AT-007 | Unwanted | **If** o `--ficha` roda num projeto sem o catálogo da `sdd-seguranca` ou com o `--define` apontando um arquivo ilegível, **then** the system **shall** sair 0 com a linha da ficha e, quando a linha dependia do que faltou, uma ressalva que diz o que não foi lido; 64 continua só para chamada errada (sem `--define`, dois modos, opção desconhecida) | test |
| AT-008 | Event-driven | **When** a rodada da publicação sai 64 e grava ERRO DE USO, the `--ficha` com o mesmo `--commit` **shall** dizer "não rodou: <motivo>"; com outro SHA, "outro commit" | test |
| AT-009 | Optional | **Where** a linha `(segurança) gatilhos:` traz um gatilho com maiúscula, acento ou espaço (`Rota pública`, `Banco`), the `--ficha` **shall** reconhecê-lo como o nome do catálogo; o `seguranca.md` da `sdd-release` cita o caso parcial (banco fora da lista ⇒ `ℹ️`, não `✅`) e o `web/MODO_WEB.md` da `sdd-define` lista os 6 nomes exatos | test (texto e comportamento) |
| AT-010 | Non-regression | The system **shall continue to** passar os testes da S1 e da S2 (`tests/test_f36_seguranca_app.py`, `tests/test_f36_supabase_local.py`) e a suíte inteira, com as mesmas saídas (0, 1, 2, 3, 64) | test |

**Padrões considerados:** If/Then em AT-001 a AT-007 · Where em AT-009 · While: N.A. (o script não guarda estado
entre rodadas) · shall continue to no AT-010 (é conserto: a S1 e a S2 ficam como estão).

**Saídas (iguais às da S1 e S2):** 0 sem achado · 1 achados · 2 chave secreta no JS · 3 inconclusivo · 64 erro de uso.

---

## Clarifications

### Session 2026-12-01

- [x] (escopo) Brainstorm? → não: a lista dos 8 defeitos está no ROADMAP e as ressalvas no HANDOFF (decisão de rotina da frente)
- [x] (escopo) `script-src-attr` entra junto com `script-src-elem`? → sim: é a mesma falha (atributo `onclick` inline) e a mesma regra; deixá-la de fora repetiria o defeito na próxima revisão
- [x] (dados) O que conta como `Referrer-Policy` conhecida → os 8 valores da especificação; o navegador usa o último conhecido e ignora o resto
- [x] (sinal de conclusão) "--ficha sai 64 sem app_url" → no projeto sem o catálogo (o mesmo que não ligou a conferência) e com DEFINE ilegível; a correção não muda as saídas da rodada, só o modo de leitura
- [x] (escopo) A linha de gatilhos gravada por dois passos (ressalva 3 do raio da S2) → fora: o leitor já usa a primeira, e mudar o passo 12 da `sdd-define` é outra frente
- [x] (escopo) Achados novos da revisão externa do bloco da S2 → entram nesta frente se forem defeito do script; regra nova vai para a fila

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S10 e S17 já atendidos: os valores novos (endereço cortado, motivo do ERRO DE USO) passam pela escrita única da S1 (`escrever_valor`) e pela máscara da S2; o AT-001 fecha a execução de módulo plantado

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f36s3_consertos.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/seguranca-app.sh && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f36*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** AT-001 a AT-009 têm cada um um método `test_at00N_*` em `tests/test_f36s3_consertos.py`, que usa o
servidor local da S1/S2; AT-010 é a descoberta `test_f36*.py` e a suíte inteira.

**Baseline vermelho:** antes do Build, `tests/test_f36s3_consertos.py` não existe e o `cmd` sai ≠ 0 no primeiro termo;
cada teste novo roda contra o script de `27dc1f4` e falha (log `AT-00N.antes.log`).

---

## Out of Scope

- A fatia didática (S5) e a contínua (S6) do roadmap; o auditor de skills (S4).
- Julgar `*`, `https:` ou `data:` no `script-src` (outra regra; vai para a fila se a revisão pedir).
- Mudar o passo 12 da `sdd-define` (linha de gatilhos gravada por dois passos).
- Rodar a ferramenta da plataforma privada (R1) e qualquer dado do projeto privado.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Nada do projeto privado; regras reescritas do comportamento | casos de teste montados no teste |
| Segredo | Chave de teste nunca literal nem sem máscara em log | chaves montadas como na S1/S2 (LM-054) |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; `-I` ignora `PYTHONIOENCODING` | a saída UTF-8 já vem do `reconfigure` do núcleo |
| Technical | Decisões da S1 e da S2 intactas: teto 30/10, só GET/HEAD/OPTIONS, escrita única, máscara, saídas | consertos dentro das funções existentes |
| Versão | `sdd-seguranca` 1.2.1 (e `VERSAO` do script), `sdd-release` 2.24.1, `sdd-define` 2.11.1 com o `web/MODO_WEB.md` (LM-053) | `check-versions.py` no gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-app.sh`; `.agents/skills/sdd-seguranca/SKILL.md`; `.agents/skills/sdd-release/` (`references/seguranca.md`, SKILL); `.agents/skills/sdd-define/` (SKILL, `web/MODO_WEB.md`); `tests/test_f36s3_consertos.py` | sem arquivo novo fora de `tests/` |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | nenhum prompt de runtime |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | pulada — os 8 defeitos estão nomeados com a função onde moram; o Design leu cada uma | 2026-12-01 |
| **Governança** | GOVERNANCA_REVIEW_F36S3_SEGURANCA_APP_CONSERTOS.md · 0 aplicadas · 0 recusadas · 0 adiadas | revisor fresco (sessão nova `claude -p`), 2026-12-01: gatilho dado-de-terceiros levou à revisão item a item; 20 N.A., 0 lacunas |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados | 2026-12-01 — gatilho dado-de-terceiros; S10 e S17 já atendidos pela escrita única; o próprio AT-001 é conserto de segurança |
| **Desempenho** | N.A. — sem banco da feature | 2026-12-01 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | `python3 -I` com o script lido de stdin não põe a pasta atual em `sys.path` | AT-001 precisa de outra trava (apagar `sys.path[0]`) | [x] medido em 2026-12-01: sem `-I`, `sys.path[0]` = `''` e o `json.py` plantado roda; com `-I`, não (3.9 e 3.15) |
| A-002 | O navegador ignora valor desconhecido de `Referrer-Policy` e usa o último conhecido | AT-005 trata a lista inteira como inválida | [x] especificação Referrer Policy, seção 11.1 |
| A-003 | HSTS com diretiva repetida é ignorado pelo navegador (RFC 6797, 6.1) | AT-004 só trata o valor | [x] RFC 6797 6.1 |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | 8 defeitos nomeados no roadmap |
| Users | 3 | três papéis com dor concreta |
| Goals | 3 | MUST por defeito, SHOULD separado |
| Success | 3 | 8 de 8 com baseline vermelho, zeros |
| Scope | 2 | "--ficha sai 64 sem app_url" interpretado (Clarifications); a revisão externa pode trazer achados novos |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-01 | define-agent | AT-001 a AT-010 dos 8 defeitos da revisão de 01/12 e das ressalvas da S2 |
| 1.1 | 2026-12-01 | design-agent | AT-007: a ressalva sai quando a linha dependia do que faltou (revisão D1, R1@claude) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F36S3_SEGURANCA_APP_CONSERTOS.md` — UX review pulado: sem interface.
