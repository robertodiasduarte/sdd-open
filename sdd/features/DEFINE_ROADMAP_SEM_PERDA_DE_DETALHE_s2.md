# DEFINE: ROADMAP_SEM_PERDA_DE_DETALHE_s2 — fatia 2, o verbo decisao

> A decisão tomada numa sessão não tem data, autor nem estado: fica em texto livre na seção "Decisões" da ficha, que o
> verbo `ficha` troca inteira, e uma proposta do agente pode ser escrita como "decidida" antes de a pessoa decidir.
> Esta fatia dá ao gravador o verbo `decisao`: uma linha por decisão, só por acréscimo, num arquivo próprio da frente
> (`sdd/decisoes/<ID>.md`), com código (DEC-1, DEC-2…), data, estado e quem decidiu; e o Prompt de início que a
> sdd-new-session entrega passa a trazer as decisões que valem. Escopo fechado com o Roberto em 14/12/2026
> (brainstorm e revisão das decisões da sessão); o resto da frente F62 sai nas fatias 3 e 4.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 (frente F62, fatia 2) |
| **Código** | F62.1/s2 |
| **Date** | 2026-12-13 |
| **Author** | define-agent (pipeline autônomo até a release, a pedido do Roberto; só decisão crítica vai a ele) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A seção "Decisões" da ficha é texto livre, sem data, autor nem estado (I-06), e o verbo `ficha <ID> --de` troca o
arquivo inteiro (I-02). No caso de 13/12/2026, a ficha de uma frente foi regravada 3 vezes num dia (I-22), e um ensaio
já dizia "ordem decidida" antes de a pessoa decidir (I-26). As fichas deste repositório misturam o decidido e o
proposto no mesmo texto (F61, F62, F64, F65). Quem abre a frente depois não sabe o que já foi decidido, por quem, nem
o que ainda é proposta a confirmar.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem decide na sessão (aluno ou mantenedor, com o agente) | decide no checkout principal ou numa worktree | a decisão some ou é sobrescrita quando a ficha é regravada |
| Quem abre a frente depois | recebe o Prompt de início da ficha | não sabe o que foi decidido, por quem, nem o que é proposta |
| Quem mantém um repositório público | aceita o que o gravador envia | um dado pessoal no texto de uma decisão vai para o histórico, que não se apaga |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Verbo `decisao <ID>`: acrescenta uma linha a `sdd/decisoes/<ID>.md` na `origin/<padrão>` num commit só, de qualquer pasta, só com `--push`; sem ele, mostra a mudança |
| **MUST** | Código dado pelo gravador (DEC-1, DEC-2…); a linha antiga nunca muda |
| **MUST** | `proposta` é o padrão; `decidida` só com `--por <quem>` |
| **MUST** | `--substitui DEC-<n>` e `--confirma DEC-<n>` (o texto da proposta copiado, idêntico) |
| **MUST** | O Prompt de início (`roadmap.sh ficha <ID> --prompt`) termina com as decisões que valem: as decididas, depois as propostas a confirmar |
| **MUST** | Varredura de segredo e dado pessoal no texto e no `--por`, como no anexo; nada sai no quadro (D-6) |
| **SHOULD** | A skill `sdd-roadmap` diz quando usar o verbo, separa-o da chave `decisao:` da fila e pede o OK antes do `--push` |
| **SHOULD** | O guia da fila diz o caminho para um pedido de eliminação de dado pessoal (G14) e os limites do verbo |

---

## Regras da decisão datada (decididas no brainstorm de 14/12)

- **Onde.** `sdd/decisoes/<ID>.md` na branch padrão. O arquivo nasce na 1ª decisão com o cabeçalho
  `# Decisões da frente <ID>`, uma linha em branco, a linha de comentário
  `<!-- Gravado só pelo gravador (roadmap-gravar.sh decisao); só por acréscimo: nunca edite uma linha. -->` e uma linha
  em branco; depois, uma linha por decisão.
- **Linha.** `- DEC-<n> · AAAA-MM-DD · <estado> · <texto>` e, se substitui outra, ` · substitui DEC-<m>` no fim.
  `<estado>` é `decidida por <quem>`, `proposta por <quem>` ou `proposta`.
- **Código.** `<n>` = 1 + o maior `DEC-<n>` do arquivo na padrão (1 no arquivo novo).
- **Estado.** Sem `--decidida`, `proposta` (com `por <quem>` se veio `--por`). `--decidida` exige `--por`.
- **Quem.** `--por`: uma linha, não vazio, até 60 caracteres, sem ` · `.
- **Texto.** `--texto`: uma linha, não vazio, até 500 caracteres; pode ter ` · `; não pode terminar em
  `· substitui DEC-<n>` (o leitor confundiria com a substituição).
- **Data.** `--data AAAA-MM-DD`, padrão hoje; data futura é recusada.
- **Substituir.** `--substitui DEC-<m>`: `DEC-<m>` tem de existir e ainda valer (nenhuma outra linha a substitui).
- **Confirmar.** `--confirma DEC-<m> --por <quem>`: `DEC-<m>` tem de ser uma proposta que ainda vale; a linha nova é
  `decidida por <quem>`, com o texto de `DEC-<m>` copiado letra por letra, e ` · substitui DEC-<m>`. Não se junta a
  `--texto`, `--substitui` nem `--decidida`.
- **Vale.** Uma decisão vale enquanto nenhuma linha a substitui.
- **Frente.** A frente tem de estar na fila da padrão (aberta, encerrada ou descartada).
- **Varredura.** O texto e o `--por` passam pelo `docs-varredura` como o anexo (VERMELHO recusa sem o trecho; NÃO
  CONFERIDO só com `--aceito-nao-conferido`, e as regras próprias valem mesmo assim). A dispensa de CPF/CNPJ por
  comentário (`docs-varredura: aceito`) não vale aqui: texto com ela é recusado (G14).
- **Prompt.** `roadmap.sh ficha <ID> --prompt`, depois do prompt e da linha dos anexos: uma linha em branco,
  `Decisões da frente (sdd/decisoes/<ID>.md):`, as decididas que valem (uma por linha, como estão no arquivo, sem o
  ` · substitui …`), e, se houver proposta que vale, `Propostas, a confirmar com a pessoa:` e as propostas. Sem
  arquivo, ou sem nenhuma que vale, a saída é a de hoje. Linha fora do molde no arquivo ⇒ uma linha
  `⚠️ sdd/decisoes/<ID>.md tem <k> linha(s) fora do molde: rode roadmap.sh decisoes <ID>` no fim.
- **Leitor.** `roadmap.sh decisoes <ID>` lista todas as linhas com o estado (`vale` ou `substituída por DEC-<m>`);
  `roadmap.sh decisoes --checar <arquivo>` confere o molde (0 ou 2 com a linha e o motivo). O gravador confere o
  arquivo novo por ele antes de enviar.

---

## Success Criteria

- [ ] As decisões da F62 desta sessão (uma proposta da investigação, a confirmação dela e uma substituição) gravadas num
      repositório de teste, num commit cada, e o Prompt de início com as decididas e as propostas certas
- [ ] 1 texto com um dado pessoal de teste recusado, e 0 ocorrência do valor na saída do gravador
- [ ] 0 regressões na suíte inteira (F33, F38, F40, F53, F59 e a s1 da F62 em especial)
- [ ] 0 diferença no `quadro --json` de uma fila com e sem decisões datadas

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a pessoa roda `roadmap-gravar.sh decisao <ID> --texto <t> --push` com uma frente da fila, the system **shall** acrescentar a linha `- DEC-<n> · <hoje> · proposta · <t>` a `sdd/decisoes/<ID>.md` na `origin/<padrão>` num commit só (`roadmap: decisao <ID> DEC-<n>`), criando o arquivo com o cabeçalho na 1ª vez, sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff e não enviar nada | test |
| AT-002 | Ubiquitous | The system **shall** dar a cada linha o código 1 + o maior `DEC-<n>` do arquivo, manter as linhas anteriores byte a byte, gravar `decidida por <quem>` com `--decidida --por`, `proposta por <quem>` com só `--por`, e a data do `--data` quando ela vem | test |
| AT-003 | Event-driven | **When** a pessoa passa `--substitui DEC-<m>` (que vale), the system **shall** terminar a linha nova em ` · substitui DEC-<m>`; e, **when** passa `--confirma DEC-<m> --por <quem>` (uma proposta que vale), **shall** gravar `decidida por <quem>` com o texto de `DEC-<m>` idêntico e ` · substitui DEC-<m>` | test |
| AT-004 | Unwanted | **If** a frente não está na fila, `--decidida` ou `--confirma` vêm sem `--por`, o alvo de `--substitui` ou `--confirma` não existe ou já não vale, `--confirma` aponta uma decidida ou vem com `--texto`, `--substitui` ou `--decidida`, o texto está vazio, passa de 500 caracteres ou termina em `· substitui DEC-<n>`, o `--por` passa de 60 caracteres ou tem ` · `, ou a data está fora do molde ou no futuro, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada | test |
| AT-005 | Unwanted | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido no texto ou no `--por`, inclusive com a dispensa `docs-varredura: aceito` na mesma linha, **then** the system **shall** recusar com exit 2 sem o trecho; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | test |
| AT-006 | Event-driven | **When** a frente tem decisões na branch padrão, `roadmap.sh ficha <ID> --prompt` **shall** imprimir, depois do prompt e da linha dos anexos, uma linha em branco, `Decisões da frente (sdd/decisoes/<ID>.md):`, as decididas que valem e, sob `Propostas, a confirmar com a pessoa:`, as propostas que valem, sem as substituídas; e, sem arquivo, **shall** imprimir o mesmo de hoje | test |
| AT-007 | Event-driven | **When** a pessoa roda `roadmap.sh decisoes <ID>`, the system **shall** listar todas as linhas com `vale` ou `substituída por DEC-<m>`; e `decisoes --checar <arquivo>` **shall** sair 0 no molde e 2 com a linha e o motivo fora dele (código repetido, substitui de código que não existe, linha sem os campos) | test |
| AT-008 | Event-driven | **When** o 1º push é recusado porque outra sessão acrescentou uma decisão à mesma frente, the system **shall** refazer a linha sobre a padrão nova com o próximo código e dizer que o código mudou; **if** o alvo de `--substitui` ou `--confirma` deixou de valer nesse meio, **then** **shall** recusar com exit 2; e, se a padrão já tem a linha pedida, **shall** sair 0 dizendo que o envio tinha entrado | test |
| AT-009 | Ubiquitous | The system **shall continue to** dar o mesmo `quadro` e `quadro --json` com e sem `sdd/decisoes/`, a mesma chave `decisao:` da fila nos verbos `encerrar` e `descartar`, e a mesma saída dos outros verbos | test |
| AT-010 | Ubiquitous | The system **shall** documentar o verbo no `-h` do gravador, na skill `sdd-roadmap` (quando usar; `proposta` por padrão e `decidida` só com a resposta da pessoa; o OK antes do `--push`; sem dado pessoal de terceiros; a diferença da chave `decisao:` da fila), no molde da ficha (seção "Decisões") e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`, com o caminho para um pedido de eliminação de dado pessoal (G14) e os 2 limites conhecidos | test |

N.A. considerados: **While** — nenhum estado contínuo (cada gravação busca a padrão e grava de uma vez); **Where** —
coberto no AT-005 (`--aceito-nao-conferido`).

---

## Clarifications

### Session 2026-12-13

- [x] (dados) Formato da linha → código DEC-<n> dado pelo gravador, data, estado e quem; `substitui` no fim (Roberto; o código DEC-, e não D<n>, na revisão das decisões da sessão)
- [x] (dados) Onde mora → arquivo próprio da frente, `sdd/decisoes/<ID>.md`, só por acréscimo (Roberto)
- [x] (UX) Prompt de início → as que valem, por inteiro; decididas primeiro, propostas depois "a confirmar com a pessoa" (Roberto; a ordem, decisão do agente)
- [x] (escopo) Brainstorm e Define gravando pelo verbo → fora (Roberto)
- [x] (escopo) Conferência da versão do gravador → s3 (Roberto)
- [x] (escopo) `--confirma DEC-<n>` → dentro (Roberto, na revisão das decisões da sessão)
- [x] (escopo) Gravar as decisões desta sessão da F62 pelo verbo depois da release, mostrando cada linha antes do envio (Roberto)
- [x] (governança) G14 → um parágrafo no guia da fila com o caminho do pedido de eliminação (Roberto)
- [x] (edge cases) Decisão de frente encerrada ou descartada → aceita, como o anexo (decisão do agente)
- [x] (edge cases) Duas sessões gravando decisão na mesma frente → a 2ª refaz a linha com o próximo código; acréscimo não apaga nada da outra (decisão do agente)
- [x] (terminologia) O verbo é `decisao` (nome da ficha da frente); a chave `decisao:` da fila continua sendo a de encerrar e descartar, e o guia separa as duas (decisão do agente)
- [x] (restrições) Teto do texto → 500 caracteres; do `--por` → 60 (decisão do agente: uma decisão é uma frase; o detalhe vai para um anexo)

### Session 2026-12-13 (governança)

- [x] (governança) revisor fresco: REVISADO · 0 lacunas · 18 N.A. · 1 já coberto (G16, pelo AT-005) · 1 na 2ª camada (G14) (`sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`)
- [x] (governança) G14 aplicado → AT-005: no verbo `decisao`, a dispensa de CPF/CNPJ por comentário (`docs-varredura: aceito — <motivo>`) não vale, porque o texto é uma linha só e a dispensa viajaria com o dado; e AT-010: o caminho do pedido de eliminação no guia (Roberto escolheu o parágrafo; a recusa da dispensa, decisão do agente pela recomendação do revisor)
- [x] (governança) G14, risco aceito: o `--por` grava o nome de quem decidiu, que a varredura não reconhece; a skill pede só o primeiro nome ou o papel. O `--confirma` copia o texto da proposta, que já passou pela varredura ao ser gravada (agente, com o pipeline delegado pelo Roberto)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S10 já atendido pelo AT-005 (segredo e dado pessoal no texto recusados antes do envio, sem mostrar o trecho)
- [x] (segurança) S17 já atendido pelo AT-004 (texto e `--por` numa linha só, com teto; o ID da frente no molde; valor de opção com quebra de linha já é recusado pelo gravador)
- [x] (segurança) S04 e S12 fora: a stack é bash e Python de linha de comando, não Supabase nem web

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f62_decisao.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f62*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f62_decisao.py`. Os AT-001 a AT-005 e AT-008
rodam o gravador sobre um repositório temporário com remoto local, como os testes da s1; o AT-005 roda também com um
PATH sem o gitleaks; o AT-006, o AT-007 e o AT-009 rodam o `roadmap.sh` sobre a mesma fila com e sem decisões; o AT-010
confere o `-h`, a skill, o molde e as duas docs. O AT-009 é guardado também pelas suítes da F33, F38, F40, F53, F59 e
da s1 da F62, que o padrão `test_*.py` roda.

**Baseline vermelho:** antes do Build, `tests/test_f62_decisao.py` não existe e o `cmd` sai ≠ 0 no primeiro termo; com
o arquivo e sem o código, o verbo `decisao` sai 64 (verbo desconhecido).

---

## Out of Scope

- Brainstorm e Define gravando decisões pelo verbo; várias decisões num envio só; `--decisao` no `incluir`
- Apagar ou editar uma decisão; decisões no quadro publicado (D-6)
- Migrar o texto livre da seção "Decisões" das fichas (D-8, s3)
- A conferência da versão do gravador (D-5, I-46): s3
- A fatia planejada (s3) e a investigação com mais de um destino (s4)
- Mudar a `sdd-new-session` e a `sdd-release` (as decisões chegam pelo prompt que a `sdd-new-session` já entrega)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | D-6: ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; do quadro só saem 3 seções | o verbo segue o caminho do `anexo` |
| Privacidade | O quadro e o publicador nunca leem `sdd/decisoes/` | AT-009 |
| Segurança | O gravador nunca imprime o trecho achado pela varredura | AT-005 |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8 (LM-014, LM-015); rede só no fetch e no push | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/`, `sdd/bin/` e `sdd/templates/`; arquivo novo entra no MANIFEST.txt | Design lista o raio |
| Versão | `sdd-roadmap` 1.7.1 → 1.8.0 e a próxima versão livre do Open (v2.55.0 no Define; a v2.55.0 saiu antes por outra frente, e esta fatia publica a v2.56.0), conferida na hora; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap-gravar.sh` (verbo `decisao`); `sdd/bin/roadmap.sh` (`decisoes`, `decisoes --checar`, as decisões no `ficha --prompt`); `sdd/templates/FICHA_FRENTE_TEMPLATE.md`; `.agents/skills/sdd-roadmap/SKILL.md`; `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`; `tests/test_f62_decisao.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | como na s1 |
| **Investigação** | sdd/investigacoes/F62.md · conferida em 2026-12-13 | linhas de código reconferidas contra a `origin/main` 7351b18 |
| **Governança** | GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md · 1 aplicada · 0 recusadas · 0 adiadas | 2026-12-13 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S10 e S17 já atendidos: AT-005, AT-004) | 2026-12-13 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco | 2026-12-13 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Uma decisão cabe em 500 caracteres | o teto recusa e o conserto diz para pôr o detalhe num anexo | [x] as linhas da seção "Decisões" das fichas F61 a F68 têm até ~400 caracteres |
| A-002 | Quem roda o gravador tem o gitleaks (a mesma dependência da s1) | sem ele, toda gravação pede `--aceito-nao-conferido` e o OK | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | I-06, I-22, I-26 e as fichas que misturam decidido e proposto |
| Users | 3 | quem decide, quem abre a frente, quem mantém o repositório público |
| Goals | 3 | 9 decisões do Roberto no brainstorm e na revisão |
| Success | 3 | amostras reais, contagens verificáveis |
| Scope | 2 | YAGNI e fatias seguintes listados; os limites conhecidos ficam escritos no guia |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há interface; o texto novo é o uso do gravador, as linhas no Prompt de início e as mensagens de
recusa, no padrão das mensagens do gravador (`🛑 roadmap-gravar: …` e `→ <conserto>`).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-13 | define-agent | governança: G14 aplicado (AT-005, AT-010); segurança: S10 e S17 já atendidos |
| 1.0 | 2026-12-13 | define-agent | AT-001 a AT-010, fatia 2 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`
