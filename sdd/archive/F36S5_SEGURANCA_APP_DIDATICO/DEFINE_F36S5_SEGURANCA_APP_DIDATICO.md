# DEFINE: F36 S5 — Relatório do app publicado que o aluno entende

> O `sdd/bin/seguranca-app.sh` passa a escrever o relatório para quem não é técnico: cada achado em 4 linhas tiradas do
> catálogo (o que é, por que importa, como confirmar, o que fazer), um "verde enganoso" que diz o que a nota não cobre,
> a nota A+ a F com o porquê, a comparação com a rodada anterior (novo, resolvido, continua) e o que sobra à mão em
> passos numerados. Tudo por regra fixa: o texto vem do catálogo e a nota do script; o agente não decide nada.
> Decisões em `sdd/features/BRAINSTORM_F36S5_SEGURANCA_APP_DIDATICO.md`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S5_SEGURANCA_APP_DIDATICO |
| **Date** | 2026-12-02 |
| **Author** | define-agent (com Roberto, decisões delegadas) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O relatório `APP_PUBLICADO.md` foi escrito para quem é técnico. O "o que é" de cada achado é a regra da sonda
("`Strict-Transport-Security` ausente, ou `max-age` menor que 15552000"), e nenhum lugar diz por que aquilo importa.
A nota boa de uma rodada parcial parece "seguro". O que ficou sem conferir aparece no fim, e o que a conferência
nunca olha não aparece em lugar nenhum. Cada rodada regrava o relatório, então o aluno não sabe se um achado sumiu
porque foi consertado ou porque não foi conferido. E os passos à mão são 2 frases fixas no código do script.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno do SDD que publicou um app | não é técnico; lê o relatório depois da publicação | não entende os termos nem sabe por onde começar |
| Aluno que consertou algo e publicou de novo | quer saber se o conserto valeu | não sabe se o achado sumiu por estar resolvido ou por não ter sido conferido |
| Quem lê a ficha da release | revisor ou o próprio aluno | vê a letra da nota sem o porquê |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Cada achado em 4 linhas, nesta ordem: **O que é** (texto para leigo da sonda + o que foi lido neste app) · **Por que importa** (texto para leigo da sonda) · **Como confirmar** (`confira` da ficha) · **O que fazer** (`evitar` da ficha) |
| **MUST** | O catálogo traz, por sonda, as duas frases para leigo (colunas novas de `## Sondas`), a lista do que a conferência nunca olha e os passos à mão por ficha; faltou texto ⇒ o script para (64), como na sonda sem regra |
| **MUST** | Seção "Verde enganoso" logo depois da nota, em toda rodada com nota: o que ficou sem conferir nesta rodada, o que a conferência nunca olha (do catálogo) e, se houver, os achados que um verificador por presença aprovaria |
| **MUST** | A escada da nota não muda; entra a linha "por que esta nota" (o degrau que casou e as sondas que contaram) e, na rodada parcial, o aviso de que a nota vale só para o que foi conferido |
| **MUST** | Comparação com a rodada anterior (o relatório mais recente da mesma URL em `sdd/reports/evidence/*/APP_PUBLICADO.md`, inclusive o desta frente antes de regravar): novo, resolvido, continua e sem comparação; "resolvido" só para sonda conferida agora |
| **MUST** | O relatório anterior é dado não confiável: só ids de sonda conhecida, data e commit no formato esperado entram no relatório novo; teto de arquivos e de tamanho |
| **MUST** | O que sobra à mão em passos numerados vindos do catálogo: S07 e S08 sempre, mais o passo da ficha de cada sonda sem conferir nesta rodada; cada passo diz o que a pessoa deve ver |
| **MUST** | Continua igual: códigos de saída, linha `resultado:`, linha `nota:`, linha do `--ficha`, teto de 30 requisições, só GET/HEAD/OPTIONS; nenhuma requisição nova |
| **SHOULD** | Terminal: depois da nota, uma linha "por que" e uma linha da comparação |
| **SHOULD** | Revisão externa (codex revisor, `openrouter:deepseek/deepseek-v4-flash` auditor) cobrindo também o trecho da rodada 4 da S3 que ficou sem revisão própria |

---

## Success Criteria

- [ ] **24 de 24** sondas com as duas frases para leigo preenchidas; uma célula vazia ou `—` numa delas ⇒ saída 64.
- [ ] Nos casos das fixtures (`origem`, `correto`, `supabase` e os de cabeçalho), **0** notas diferentes das de hoje e
      a mesma linha do `--ficha`.
- [ ] Pares de rodadas: `origem` → `correto` = 2 resolvidos; `correto` → `origem` = 2 novos; `origem` → `origem` =
      2 continua; sonda sem resposta agora = sem comparação (**0** "resolvido" para ela).
- [ ] Relatório anterior adulterado: **0** linhas copiadas dele além de ids, data e commit validados; **0** caracteres
      de controle no relatório novo.
- [ ] O número de requisições de cada caso é **o mesmo** de antes da mudança.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a rodada tem achado, the system **shall** escrever cada achado com as 4 linhas rotuladas **O que é**, **Por que importa**, **Como confirmar** e **O que fazer**, nesta ordem, com o texto igual ao das colunas novas da sonda e aos campos `confira` e `evitar` da ficha, e o valor lido neste app dentro do "O que é"; nenhum rótulo antigo (`O risco neste app`, `Como consertar`, `Como provar`) sobra | test |
| AT-002 | Unwanted | **If** uma linha de `## Sondas` tem uma das colunas novas vazia ou `—`, ou falta no catálogo a seção do que a conferência nunca olha ou a dos passos à mão (ou o passo de uma ficha que tem sonda), **then** the system **shall** sair 64 (ERRO DE USO) dizendo a linha e o que falta, sem nenhuma requisição ao app | test |
| AT-003 | Event-driven | **When** a rodada termina com nota, the system **shall** escrever, logo depois da nota, a seção "Verde enganoso" com: o que ficou sem conferir nesta rodada (ou "nada ficou sem conferir"), a lista fixa do catálogo do que a conferência nunca olha e, se houver achado com "verde enganoso" na sonda, a linha de hoje (`- Axx: …; aqui é achado.`) | test |
| AT-004 | Ubiquitous | The system **shall** acrescentar a linha "por que esta nota" com o degrau que casou e as sondas que contaram (ou "nenhum achado nem limpeza" no A+), sem mudar a nota, a linha `nota:` nem a escada para os mesmos casos; **While** a rodada é parcial, a linha **shall** dizer que a nota vale só para o que foi conferido | test |
| AT-005 | Event-driven | **When** existe relatório anterior válido da mesma URL, the system **shall** escrever "Comparação com a rodada anterior" com a data e o commit dele e cada sonda (achado, limpeza) como **novo**, **resolvido**, **continua** ou **sem comparação**, e uma linha de resumo no terminal; o anterior é o de `data:` mais recente, com resultado `SEM ACHADO`, `ACHADOS` ou `CHAVE EXPOSTA`, entre os `APP_PUBLICADO.md` e `APP_PUBLICADO.anterior.md` de `sdd/reports/evidence/*/` e o destino desta rodada (os desta rodada primeiro, depois os mais novos pelo relógio do arquivo, até 200), com `url:` igual sem diferença de maiúsculas | test |
| AT-006 | Unwanted | **If** a sonda falta numa das rodadas e foi justamente essa rodada que não a conferiu (sumiu agora sem ser conferida agora, ou apareceu agora sem ter sido conferida antes), **then** the system **shall** marcá-la "sem comparação" e nunca "resolvido" nem "novo" (achada antes e conferida inteira agora sem achado é "resolvido"); **If** não há relatório anterior válido da mesma URL, **then** the system **shall** escrever "primeira rodada para este endereço: nada para comparar"; **If** o anterior é do formato antigo (sem a linha legível por máquina), **then** the system **shall** comparar só os títulos dos achados (sem as limpezas) e dizer que o que ficou sem conferir naquela rodada não é conhecido; **If** a rodada atual é INCONCLUSIVO, ERRO DE USO ou DESLIGADA, **then** the system **shall** guardar antes o relatório com nota que ela substituiria em `APP_PUBLICADO.anterior.md`, na mesma pasta, que continua valendo como anterior | test |
| AT-007 | Unwanted | **If** o relatório anterior traz id de sonda que o catálogo não tem, texto com caractere de controle, quebra forjada, HTML ou link, linha enorme, data no futuro (mais de 5 minutos), ou o arquivo passa do teto (256 KiB, 200 arquivos) ou é um atalho (symlink), **then** the system **shall** ignorar o que não casa com o formato e escrever no relatório novo só ids conhecidos, a data e o commit validados por expressão — S17 e S12 | test |
| AT-008 | Ubiquitous | The system **shall** terminar o relatório com "O que sobra à mão" em passos numerados vindos do catálogo: o passo do S07 e o do S08 sempre, e o passo da ficha de cada sonda sem conferir nesta rodada, uma vez por ficha, cada um com "o que você deve ver"; o script não traz mais texto de passo escrito no código | test |
| AT-009 | shall continue to | The system **shall continue to** sair com os mesmos códigos (0, 1, 2, 3, 64), fazer o mesmo número de requisições em cada caso das fixtures, só com GET, HEAD e OPTIONS, e dar a mesma linha no `--ficha`; a rodada INCONCLUSIVO e a de ERRO DE USO **shall continue to** gravar só o cabeçalho de hoje, sem comparação | test |
| AT-010 | Ubiquitous | The `sdd-seguranca` (modo app publicado, passos 2 e 3) e a `sdd-release` (`references/seguranca.md`) **shall** descrever o relatório novo (4 linhas, verde enganoso, por que esta nota, comparação, passos à mão); o glossário de `como-falar.md` explica "verde enganoso" e "rodada anterior"; as versões sobem e o pacote da release inclui o catálogo e o script | test (texto) |

**Padrões considerados:** If/Then em AT-002, AT-006 e AT-007 · While em AT-004 (rodada parcial) · Where: N.A. (nenhuma
opção nova; `--nomes` não muda a comparação, que usa só ids) · shall continue to em AT-004 e AT-009 (o que já funciona
não muda).

**Saídas:** as de hoje — 0 SEM ACHADO · 1 ACHADOS · 2 CHAVE EXPOSTA · 3 INCONCLUSIVO · 64 ERRO DE USO.

---

## Clarifications

### Session 2026-12-02

- [x] (escopo) Os 5 itens numa fatia? → sim; comparação no mínimo, por sonda (delegada; brainstorm D1)
- [x] (dados) De onde vem o texto para leigo? → 2 colunas novas em `## Sondas`; "como confirmar" e "o que fazer" da ficha (delegada; AT-001, AT-002)
- [x] (edge cases) A rodada parcial rebaixa a nota? → não; a nota diz que vale só para o conferido (delegada; AT-004)
- [x] (dados) Qual é a rodada anterior? → o `APP_PUBLICADO.md` mais recente da mesma URL em `sdd/reports/evidence/*/`, com resultado que tem nota (delegada; AT-005)
- [x] (edge cases) Sonda sem resposta numa das rodadas? → "sem comparação", nunca "resolvido" (delegada; AT-006)
- [x] (terminologia) "Verde enganoso" em qual sentido? → os dois: o que a nota não cobre (sem conferir, nunca olhado) e o que um verificador por presença aprovaria (delegada; AT-003)
- [x] (restrições) O `--ficha` muda? → não (YAGNI; AT-009)
- [x] (UX) Onde vivem os passos à mão? → catálogo, por ficha; S07 e S08 sempre, mais um por sonda sem conferir (delegada; AT-008)

### Session 2026-12-02 (governança)

- [x] (governança) N.A. — revisor fresco: relatório de script de segurança, sem dinheiro, tributo, folha nem dado pessoal

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S17 aplicado → AT-007 (o relatório anterior é arquivo que outra pessoa pode ter editado: só ids e datas validados entram no relatório novo)
- [x] (segurança) S12 aplicado → AT-007 (HTML e link do relatório anterior nunca são copiados para o relatório, que o GitHub mostra como página)
- [x] (segurança) S10 recusado: a fatia não guarda senha nem segredo; os valores lidos do app continuam mascarados pelo `escrever_valor` de hoje, e a comparação usa só ids

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f36s5_didatico.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P" && test -f "$P/sdd/bin/seguranca-app.sh" && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f36s5_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f36s5_didatico.py`, com o servidor local e as
fixtures de `sdd/fixtures/seguranca-app/` (os pares de rodadas da comparação usam dois casos em sequência no mesmo
projeto temporário). O AT-009 compara contagem de requisições e saída com valores fixados no teste. O AT-010 é teste
de texto. A suíte inteira guarda a F36, a S3 e a S4.

**Baseline vermelho:** antes do Build, `tests/test_f36s5_didatico.py` não existe e o `cmd` sai ≠ 0 no primeiro termo;
cada AT é rodado contra o script 1.2.1 e tem de falhar (AT-004 e AT-009 falham pela linha nova; o lado "continua"
deles passa nos dois).

---

## Out of Scope

- S6: rodada periódica do site, S07 ativo, consultas a terceiros.
- Comparação na linha do `--ficha`; histórico de mais de uma rodada; comparar pelo valor lido ou pelos nomes de tabela;
  `--anterior ARQ`; relatório em HTML ou JSON; rebaixar a nota na rodada parcial; texto em inglês das colunas novas.
- Sondas novas ou regra de sonda alterada (as regras da S1–S3 ficam como estão).

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Exemplos e fixtures inventados, endereço só em domínio reservado (`.invalid`, `example.com`); nada do projeto privado | textos do catálogo genéricos |
| Segredo | Segredo de teste montado em tempo de execução, nunca literal nem impresso; caminho da pasta pessoal mascarado nos logs de evidência | testes e GATE.log |
| Technical | bash 3.2, Python 3.9 stdlib, `python3 -I -B`, Windows pelo Git Bash; pasta pessoal pelo `HOME` antes do `expanduser` (se usada) | sem dependência nova |
| Technical | A regra continua: o texto vem do catálogo, a nota do script | AT-002, AT-008 |
| Contrato | `--ficha`, saídas e as linhas `resultado:`/`nota:` iguais; os outros leitores do catálogo (`seguranca-varredura.sh`, testes do catálogo) continuam lendo `## Itens` | AT-009 |
| Release | Suíte inteira também no piso local (PATH com `python3` que faz exec de `/usr/bin/python3`, `SDD_TEST_BASH=/bin/bash`, `/usr/bin/python3 -B`) antes do envio | lição da S4 |
| Versão | `seguranca-app.sh` 1.3.0, `sdd-seguranca` 1.4.0, `sdd-release` 2.24.2; versão nova do Open; `check-versions.py` no gate | Design confirma |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-app.sh`; `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` (colunas novas de `## Sondas` e 2 seções novas), `SKILL.md`, `references/como-falar.md`; `.agents/skills/sdd-release/references/seguranca.md`; `tests/test_f36s5_didatico.py`; testes da F36 e da S3 que conferem rótulos antigos; docs conforme o raio de impacto | abordagem A do brainstorm |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | nenhum prompt de runtime; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | pulada — o comportamento que muda (montagem do relatório) é um bloco só do script, lido inteiro neste Define (`seguranca-app.sh` 1.2.1, linhas 1114–1213); os contratos que ficam estão no AT-009 | — |
| **Governança** | N.A. — relatório de script de segurança (ids de sonda, data, commit); sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-12-02 |
| **Segurança** | 2 aplicados (S17, S12) · 1 recusado (S10) · 0 adiados | 2026-12-02 — gatilho dado-de-terceiros (o relatório anterior pode ter sido editado por outra pessoa) |
| **Desempenho** | N.A. — sem banco | 2026-12-02 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Nenhum outro leitor do catálogo conta as células de `## Sondas` além do `seguranca-app.sh` e dos testes da F36 | outro leitor quebra com 7 colunas; o Design faz o grep | [ ] |
| A-002 | A linha `url:` do relatório (valor escapado e sem query) identifica o mesmo app entre rodadas | a comparação pega o app errado ou nenhum; o Design compara pelo valor normalizado | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | lido no código, linha a linha |
| Users | 3 | três leitores do relatório |
| Goals | 3 | MUST/SHOULD fechados, YAGNI registrado |
| Success | 3 | contagens verificáveis com as fixtures |
| Scope | 2 | o texto para leigo (24 × 2 frases) só se julga lendo; A-001 e A-002 no Design |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design (Governança pelo passo 11).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-02 | build-agent | AT-004 reescrito sem "shall continue to" no começo, mesmo sentido: a linha nova é o que muda; a nota igual também está no AT-009 |
| 1.2 | 2026-12-02 | define-agent | rodada 1 do código (R1@codex): AT-006 diz qual rodada precisa ter conferido |
| 1.1 | 2026-12-02 | define-agent | revisão D1 do DESIGN: AT-005 (ordem e maiúsculas), AT-006 (guarda do anterior; formato antigo sem limpezas), AT-007 (data no futuro), gate com aspas |
| 1.0 | 2026-12-02 | define-agent | AT-001 a AT-010 (AT-007 cobre S17 e S12) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F36S5_SEGURANCA_APP_DIDATICO.md`. UX review pulado: a feature não tem
interface (script de terminal e texto de relatório em Markdown).
