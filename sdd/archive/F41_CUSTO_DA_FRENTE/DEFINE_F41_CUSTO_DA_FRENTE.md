# DEFINE: F41 — Custo da frente

> O `custo-feature.sh` (F23) grava o custo de cada feature, por fase, mas ninguém vê quanto uma frente inteira
> custou, nem com qual modelo, e o custo das sessões sai `n/d` porque a tabela de preços não tem os modelos em uso.
> Esta feature soma os relatórios das features da frente num `CUSTO_FRENTE_<ID>.md` separado por modelo, põe o
> modelo em cada linha do relatório da feature, preenche os preços do projeto a partir da página oficial e faz o
> custo avisar, com o conserto, quando a sessão que fez o trabalho não foi aberta na pasta da frente. Pedido do
> Roberto, decisões de 04/12/2026 na ficha F41, pipeline autônomo.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Date** | 2026-12-04 |
| **Author** | define-agent (pipeline autônomo; decisões da ficha F41 e do Roberto em 04/12/2026) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O `sdd/bin/custo-feature.sh` grava `sdd/reports/CUSTO_<FEATURE>.md` na release de cada feature (sdd-release,
Encerramento, `SKILL.md` l.454), com uma linha por fase. Há quatro lacunas:

1. **Sem total da frente.** Uma frente tem várias features e fatias (a F36 tem 6 na linha `features:` da fila);
   para saber quanto ela custou é preciso abrir relatório por relatório e somar à mão.
2. **Sem modelo por linha.** O modelo só aparece em "Fora da conta" quando falta preço (`custo-feature.sh`
   l.277-284, l.703-704); a linha da fase não diz se o gasto foi do Opus ou do Sonnet.
3. **Sem preço.** `sdd/review/precos.tsv` só tem dois modelos da OpenRouter e `precos-cache.tsv` está vazia;
   toda sessão do Claude sai `n/d`. E as duas tabelas estão em `sdd/review/`, que entra no pacote
   (`.gitattributes`, `bin/lib/versao.sh` l.8): o cabeçalho da `precos-cache.tsv` diz que o pacote não traz preço
   de modelo nenhum.
4. **Sessão fora da pasta.** O leitor `sdd/bin/adapters/sessao-claude.py` só procura
   `~/.claude/projects/<pasta da frente convertida>` (l.62-66). A F42 foi conduzida de outra pasta: define, design,
   build e release saíram com 0 tokens e `n/d`, e o relatório só disse `claude SEM REGISTRO`
   (`sdd/reports/CUSTO_F42_QUADRO_TOKEN_ARQUIVO.md`), sem dizer a causa nem o conserto.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Mantenedor do SDD Open (Roberto) | decide a ordem da fila | não compara o custo de uma frente com o que ela entregou sem somar relatórios à mão |
| Quem conduz uma frente | roda as fases e a release | não vê quanto a frente já gastou nem com qual modelo; o custo sai `n/d` ou zerado sem explicação |
| Projeto que instala o SDD Open | usa o `custo-feature.sh` | não pode receber preço de vendor do pacote (agnóstico de vendor) |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `custo-feature.sh --frente <ID>` soma os `CUSTO_<FEATURE>.md` das features da frente (lidas da fila pelo `roadmap.sh`) num `sdd/reports/CUSTO_FRENTE_<ID>.md`, com tokens de entrada, saída, cache lido e cache criado, pago e nominal, por feature e por modelo |
| **MUST** | Cada linha de custo do `CUSTO_<FEATURE>.md` (fases, `sem fase`, `revisão`) passa a ter o modelo: sub-linhas `↳ modelo <agente> · <modelo>` logo abaixo dela, com tokens e custo daquele modelo |
| **MUST** | Preços do projeto numa pasta fora do pacote (`sdd/precos/`), lida antes da tabela do pacote, preenchida com os modelos que o projeto usa, copiados da página oficial com URL e data |
| **MUST** | Modelo usado (sessão ou revisão por assinatura) sem preço sai numa linha própria do relatório; a sdd-release a transforma em aviso (veredito CONCERNS), sem bloquear |
| **MUST** | Fase marcada sem nenhuma sessão lida na pasta: o relatório e a saída dizem, em linguagem clara, que a sessão não foi aberta na pasta da frente e como apontar à mão a pasta das sessões |
| **MUST** | `--dir-sessoes <agente>=<pasta>` leva o `--dir` do leitor até o custo; nunca se atribui sessão pelo horário fora da pasta apontada |
| **MUST** | A regra "conduza a frente numa sessão aberta na pasta dela" está na doc e nas skills que abrem (sdd-new-session) e fecham (sdd-release) a frente |
| **SHOULD** | `--frente <ID> --ficha <arquivo>` escreve o total na seção Diagnóstico de uma cópia da ficha da frente, para a release gravá-la pelo `roadmap-gravar.sh` |
| **SHOULD** | A sdd-release grava o `CUSTO_FRENTE_<ID>.md` e a linha da ficha no encerramento de cada fatia |

---

## Success Criteria

- [ ] A soma do `CUSTO_FRENTE` bate, centavo a centavo (decimal exato, 4 casas), com a soma manual de 2 ou mais relatórios de fixture
- [ ] 0 linhas novas no quadro publicado: `roadmap.sh quadro --json` sai igual com e sem a linha de custo na ficha, e `roadmap-publicar.sh` não muda (diff vazio)
- [ ] 100% dos modelos usados neste projeto (sessões e revisão, levantados nos registros em 04/12/2026) com preço na `sdd/precos/`, exceto os de preço por faixa (decisão do Roberto, 04/12)
- [ ] 0 arquivos de `sdd/precos/` no pacote montado (`scripts/montar-pacote.sh`)
- [ ] 0 regressões nas suítes da F23 (`test_f23_custo.py`, `test_f23b2_papeis.py`, `test_f23b3_revisao.py`) e na suíte inteira

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** `custo-feature.sh --frente <ID>` roda e a fila tem a frente, the system **shall** ler as features dela pelo `roadmap.sh estado --json` (feature repetida na lista conta uma vez), somar os `CUSTO_<FEATURE>.md` que existem e gravar `sdd/reports/CUSTO_FRENTE_<ID>.md` com uma linha por feature, uma linha por modelo (`agente · modelo`, mais `arredondamento` quando houver) e o total (entrada, saída, cache lido, cache criado, pago, nominal), somas decimais exatas em que as linhas por modelo fecham com o total, e sair 0 (`RESULTADO: MEDIDO`) | test |
| AT-002 | Unwanted | **If** uma feature da frente não tem `CUSTO_<FEATURE>.md`, ou uma linha dele tem `n/d`, **then** the system **shall** mostrá-la como `n/d` (o total vira `x + n/d`), nunca zero, e listar as features sem relatório; relatório anterior à F41 (sem sub-linhas de modelo) entra pelo total numa linha `sem modelo (relatório anterior à F41)` | test |
| AT-003 | Unwanted | **If** o ID é inválido, a frente não está na fila ou a fila não se lê, **then** the system **shall** sair 64 com a causa, sem gravar arquivo; **if** nenhuma feature da frente tem relatório, **then** sair 2 (`SEM DADOS`) sem gravar | test |
| AT-004 | Event-driven | **When** `custo-feature.sh <FEATURE>` grava o relatório, the system **shall** pôr, logo abaixo de cada linha de fase, de `sem fase` e de `revisão`, uma sub-linha `↳ modelo <agente> · <modelo>` por modelo que caiu nela, com os tokens e os custos daquele modelo; o custo é somado em decimal exato e arredondado uma vez, na escrita, e, **if** as parcelas escritas não somam o valor escrito da linha, **then** uma sub-linha `↳ arredondamento` mostra a diferença (nunca some, e `<0.000001` nunca conta como zero); as sub-linhas ficam fora do total | test |
| AT-005 | Ubiquitous | The system **shall continue to** gravar as mesmas linhas de fase, `↳ papel`, `sem fase`, `revisão` e `**total**`, com as mesmas 9 colunas e os mesmos valores, e os mesmos exits (0, 2, 64) nos modos feature, `--linha-de-base` e `--execucao` | test |
| AT-006 | Where | **Where** o projeto tem `sdd/precos/precos.tsv` ou `sdd/precos/precos-cache.tsv`, the system **shall** usar o preço dela para o par `agente · modelo` antes do da tabela da pasta do registry (sem `--precos`); a `sdd/precos/` deste repositório tem os modelos em uso com URL `https://` oficial e data de conferência, e fica fora do pacote montado | test |
| AT-007 | Unwanted | **If** um modelo usado numa sessão, ou num papel de revisão por assinatura, não tem preço, **then** the system **shall** escrever a linha `Modelos sem preço: <n> (<agente · modelo>, …)` no relatório (`Modelos sem preço: nenhum.` quando não falta), manter o exit 0, e a sdd-release **shall** transformar essa linha em aviso de veredito CONCERNS, sem bloquear | test |
| AT-008 | Unwanted | **If** há fase marcada e nenhuma mensagem de sessão caiu nela, **then** the system **shall** escrever no relatório e na saída uma linha `⚠️ Sessão fora da pasta:` que diz, em palavras, que a sessão que fez o trabalho não foi aberta na pasta da frente, que a regra é conduzir a frente numa sessão aberta na pasta dela e que `--dir-sessoes <agente>=<pasta>` aponta à mão a pasta das sessões, sem mudar o exit | test |
| AT-009 | Event-driven | **When** `--dir-sessoes <agente>=<pasta>` é passado (uma ou mais vezes), the system **shall** rodar o leitor daquele agente com `--dir <pasta>` e contar as sessões de lá pelas marcas de fase, sem imprimir a pasta no relatório; agente sem leitor, pasta que não existe ou valor sem `=` ⇒ exit 64 | test |
| AT-010 | Ubiquitous | The system **shall** ter a regra "conduza a frente numa sessão aberta na pasta dela" na `sdd-new-session`, na `sdd-release`, no fragmento `MARCA_FASE.md` e na doc do custo (`docs/adversarial-review.md` EN e PT); a `sdd-release` roda o `--frente`, a linha da ficha (`--ficha`, gravada pelo `roadmap-gravar.sh ficha`) e o aviso de modelo sem preço; e o `--ficha` escreve a linha só no Diagnóstico, **substitui** a linha que já existe (rodado duas vezes, a ficha tem exatamente 1 linha de custo), a ficha continua passando no `roadmap.sh ficha --checar` e o `quadro --json` não muda |

N.A. considerados: **While** — nenhum estado contínuo (o script roda e termina).

---

## Clarifications

### Session 2026-12-04

- [x] (escopo) Onde fica o total da frente? → só no repositório: `sdd/reports/CUSTO_FRENTE_<ID>.md` e uma linha na
      ficha da frente; nada no quadro publicado nem no `roadmap-publicar.sh` (Roberto, 04/12, ficha F41)
- [x] (dados) De onde vêm as features da frente? → da linha `features:` da fila, lida pelo `roadmap.sh estado --json`
      (o mesmo leitor da fila; nenhum parser novo de `ROADMAP.md`) (decisão autônoma)
- [x] (dados) Somar sessões de novo ou somar relatórios? → somar os `CUSTO_<FEATURE>.md` gravados: os traces e as
      sessões de features antigas não ficam no repositório (Roberto, ficha F41: "some os CUSTO")
- [x] (integrações) Modelo por linha sem mudar o formato que os testes e leitores usam → sub-linhas `↳ modelo …` de
      9 colunas, como as `↳ papel …` da F23B2; as linhas de fase e o total não mudam (decisão autônoma)
- [x] (restrições) Onde mora o preço do projeto? → `sdd/precos/`, fora das entradas do pacote (o `git archive` e o
      `init` só levam `templates bin hooks review patterns …`); o Design justifica (Roberto pediu a justificativa)
- [x] (edge cases) Modelos com preço por faixa de tamanho do prompt (`claude-haiku-5-5` acima de 100 mil tokens,
      `gpt-6.1-sol` acima de 272 mil) → ficam sem preço, com comentário na tabela; se usados, saem `n/d` e viram
      aviso CONCERNS (Roberto, 04/12, opção recomendada)
- [x] (edge cases) Sessão fora da pasta → aviso claro + `--dir-sessoes` à mão; nunca atribuir pelo horário
      (Roberto, 04/12, ficha F41)
- [x] (terminologia) "pasta das sessões" = a pasta que o leitor lê no `--dir` (no Claude Code,
      `~/.claude/projects/<pasta convertida>`; no Codex, a pasta `sessions`)
- [x] (sinal de conclusão) A release desta própria frente grava o primeiro `CUSTO_FRENTE_F41.md`

### Session 2026-12-04 (governança)

- [x] (governança) REVISADO por revisor fresco: 2 lacunas (G09 aritmética exata, G10 regravação idempotente), as duas aplicadas pelo Roberto em 2026-12-04 → AT-001, AT-004, AT-010

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S17 aplicado → AT-004 e AT-001: nome de modelo, agente e feature fora do molde vira `?` ou é recusado, e o somador só aceita linha de tabela com o molde exato; nada de texto de sessão nem caminho no relatório
- [x] (segurança) S10 Senha ou segredo guardado errado — recusado: a feature não guarda nem lê segredo (as tabelas de preço são públicas)

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f41_custo_da_frente.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test ! -e $P/sdd/precos && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f41_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f41_custo_da_frente.py`. O AT-005 é guardado
também pelas suítes da F23 (`test_f23_custo.py`, `test_f23b2_papeis.py`, `test_f23b3_revisao.py`), que rodam com
uma mudança só: o teste da F23 que fixava a lista exata de linhas passa a ignorar as sub-linhas `↳` novas (as linhas
de antes seguem iguais, na mesma ordem). As sessões e os META.txt são fixtures (como na F23); a fila vem de um repositório git temporário com
`sdd/ROADMAP.md` na `main`, para o `roadmap.sh` lê-la de verdade.

**Baseline vermelho:** antes do Build, `tests/test_f41_custo_da_frente.py` não existe e o `cmd` sai ≠ 0 no primeiro
termo; o teste, escrito antes do conserto, falha em cada AT (evidência em
`sdd/reports/evidence/F41_CUSTO_DA_FRENTE/ANTES.log`).

---

## Out of Scope

- Quadro publicado e `roadmap-publicar.sh` (o total fica só no repositório; a plataforma é outro repositório)
- A F23 (economia mensurável), que segue em espera
- Mudar exit code ou formato de saída que outras skills leem (as linhas de fase, o total, `--execucao` e
  `--linha-de-base` ficam iguais)
- Preço por faixa de tamanho do prompt (mudaria o formato da `precos.tsv`, lida pelos scripts da revisão)
- Os scripts da revisão (`adversarial-review.sh`, `eval-revisores.sh`) passarem a ler `sdd/precos/`
- Recalcular o custo por fase de features antigas (os traces ficam fora do git)
- Atribuir sessão de outra pasta pelo horário

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Privacidade | Só números saem dos leitores e do relatório; nenhum texto de sessão, nenhum caminho do usuário | `--dir-sessoes` não imprime a pasta |
| Agnóstico | O pacote não leva preço de vendor | `sdd/precos/` fora das entradas do pacote |
| Preço | Copiado da página oficial, com URL e data; nunca de memória | fonte e data em cada linha da tabela |
| Compatibilidade | Exits e linhas atuais do `custo-feature.sh` não mudam | AT-005 e as suítes da F23 |
| Technical | bash 3.2 + Python 3.9 stdlib; pulos de plataforma só com as constantes de `tests/apoio.py` | sem dependência nova |
| Dado do privado | Número medido no repositório privado não entra em documento do Open | fixtures inventadas |
| Versão | versões novas de `sdd-release` e `sdd-new-session`; versão nova do Open; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/custo-feature.sh`; `sdd/precos/precos.tsv` e `precos-cache.tsv` (novos, do projeto); `sdd/review/precos*.tsv` (só cabeçalho); `.agents/skills/sdd-release/SKILL.md`, `.agents/skills/sdd-new-session/SKILL.md`; `sdd/templates/fragments/MARCA_FASE.md`; `docs/adversarial-review.md`, `docs/pt-BR/adversarial-review.md`; `tests/test_f41_custo_da_frente.py` e fixtures; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | o script conta tokens de registros locais; não chama modelo nem cria prompt de runtime (nomes de modelo aparecem como dado, não como dependência) |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` = PULAR |
| **Investigação** | pulada — o comportamento que muda está citado com arquivo e linha (o `custo-feature.sh` e o `sessao-claude.py` foram lidos inteiros; o único leitor do `CUSTO_*.md` fora dos testes é a sdd-release, l.454) | — |
| **Governança** | GOVERNANCA_REVIEW_F41_CUSTO_DA_FRENTE.md · 2 aplicadas · 0 recusadas · 0 adiadas | 2026-12-04 |
| **Segurança** | 1 aplicado (S17) · 1 recusado (S10) · 0 adiados | 2026-12-04 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem banco | 2026-12-04 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Os nomes de modelo do registro do Claude Code (`message.model`) são os IDs da página de preços | a linha não casa e sai como sem preço (aviso, nunca zero) | [x] models overview, 04/12 |
| A-002 | O cache criado das sessões é de validade 1 h (preço "1h cache writes") | o nominal do cache criado sai maior que o real | [x] registros de 04/12: 1h ≫ 5m |
| A-003 | O `roadmap.sh estado --json` lê a fila da branch padrão também numa worktree de frente | a frente não é achada; exit 64 com a causa | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | quatro lacunas com arquivo e linha e o caso real da F42 |
| Users | 3 | três personas |
| Goals | 3 | MUST fechados pelas decisões de 04/12 |
| Success | 3 | somas exatas, zeros e contagens verificáveis |
| Scope | 2 | os scripts da revisão continuam lendo só a tabela do pacote |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-04 | build-agent | rastreabilidade do AT-005: o teste da F23 que fixava as linhas ignora as sub-linhas `↳` |
| 1.1 | 2026-12-04 | define-agent | G09 e G10 da governança aplicadas em AT-001, AT-004 e AT-010 |
| 1.0 | 2026-12-04 | define-agent | AT-001 a AT-010 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md`. UX review pulado: sem interface (script de
terminal e texto de skill).
