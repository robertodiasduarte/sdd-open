# DEFINE: F39 — Consertos do auditor de skills e da conferência do app

> Fecha os defeitos que uma revisão externa (03/12/2026) achou no `sdd/bin/seguranca-skill.py` e no
> `sdd/bin/seguranca-app.sh`, cada um com um teste que falha no código de hoje. Os detalhes de reprodução ficam fora do
> repositório até a publicação: aqui cada defeito é descrito pelo comportamento.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F39_CONSERTOS_SEGURANCA |
| **Date** | 2026-12-03 |
| **Author** | define-agent (com Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O auditor de skills de terceiros pode dar "PODE INSTALAR" a uma skill da qual ele não leu tudo: um arquivo com extensão
de mídia que não é mídia de verdade é contado como visto sem análise, e uma pasta que não pode ser listada some da
análise sem aviso. O aviso da `sdd-checar-ambiente` não vê skill instalada em subpasta e esquece a skill que o auditor
reprovou e que foi instalada mesmo assim. Na conferência do app publicado, dois endereços que só diferem em maiúsculas
no caminho dividem o relatório anterior, e o texto das docs sobre "sem comparação" diz mais do que o script faz.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que vai instalar uma skill de terceiro | não lê código; confia no veredito | um "pode instalar" com parte da skill sem leitura |
| Aluno com skills já instaladas | roda a `sdd-checar-ambiente` | skill em subpasta ou já reprovada não aparece no aviso |
| Quem publica o app | roda a conferência antes e depois de consertar | comparação com o relatório de outra página; texto que promete outra regra |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Defeito 1 (grave): arquivo com extensão de mídia só conta como mídia se começar pela assinatura do formato; o resto é analisado como texto (decodificação tolerante) e nunca deixa o veredito em 0 |
| **MUST** | Defeito 2 (grave): pasta que não pode ser listada vira achado "não li tudo" com o caminho dela; o veredito nunca é 0 com parte não lida |
| **MUST** | Defeito 3: o `--pendentes` acha skill em subpasta das pastas dos agentes, pela mesma busca da auditoria |
| **MUST** | Defeito 4: skill instalada cuja versão atual o auditor reprovou continua avisada, com texto próprio ("conferida e reprovada") |
| **MUST** | Defeito 6: o relatório anterior é o do mesmo endereço com esquema e host sem diferença de maiúsculas e o caminho exato |
| **MUST** | Defeito 5: o código continua como está (decisão da F36S5, AT-006); as docs e a `sdd-seguranca` passam a dizer a regra exata |
| **SHOULD** | Defeito 7: medição registrada como evidência; sem mudança de código (não se comprovou) |
| **SHOULD** | Revisão adversarial externa antes da release |

---

## Success Criteria

- [ ] 5 defeitos de código (1, 2, 3, 4, 6) com teste vermelho no código de origem (`origin/main` 78de241) e verde depois.
- [ ] Os 2 graves: **0** caminhos em que uma parte da skill fica sem leitura e o veredito sai 0.
- [ ] **26 de 26** skills deste repositório continuam com veredito 0 ou 1.
- [ ] Cada conserto tem uma sabotagem que derruba o teste dele.
- [ ] Suíte inteira verde; `check-versions.py` e `publish-gate` verdes.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** um arquivo da skill tem extensão de mídia e não começa pela assinatura de nenhum formato de mídia, **then** the system **shall** analisá-lo como texto (decodificação tolerante, com as mesmas regras), registrar o achado K0 de arquivo não legível como texto e nunca contá-lo como mídia vista; com K1 e K2 dentro dele, o veredito **shall** ser 2; **If** um arquivo sem extensão de mídia não é UTF-8 válido, **then** the system **shall** também passar o texto dele pelas regras, além do K0 | test |
| AT-002 | Unwanted | **If** uma pasta dentro da skill não pode ser listada, **then** the system **shall** registrar K0 "não conseguiu abrir" com o caminho da pasta, contá-la em "não lidos", marcá-la na impressão digital e nunca sair 0 | test |
| AT-003 | Event-driven | **When** o `--pendentes` roda e uma pasta de skills dos agentes tem uma skill em subpasta (até 3 níveis, como na auditoria), the system **shall** listá-la como pendente até ser conferida, sem as do SDD (`sdd-*`, `ux-review-builder`) e sem as pastas que começam por ponto | test |
| AT-004 | Event-driven | **When** a impressão digital atual de uma skill instalada tem, no registro, veredito 2 como a conferência mais recente, the system **shall** listá-la no `--pendentes` como reprovada e sair 1, e a `sdd-checar-ambiente` **shall** mostrar uma linha ⚠️ própria ("conferida e reprovada"), nunca 🔴 e sem gravar nada | test |
| AT-005 | Event-driven | **When** a conferência do app procura o relatório anterior, the system **shall** tratar como o mesmo endereço só o que difere em maiúsculas no esquema e no host; dois endereços que diferem em maiúsculas no caminho **shall** ser endereços diferentes | test |
| AT-006 | Ubiquitous | The system **shall continue to** marcar "resolvido" a sonda achada numa rodada parcial e conferida inteira, sem achado, na rodada seguinte (F36S5, AT-006) | test |
| AT-007 | Ubiquitous | The system **shall continue to** dar 0 a skill sem achado e a mídia com assinatura válida, 0 ou 1 a cada uma das 26 skills de `.agents/skills/`, o mesmo veredito e as mesmas saídas aos casos da F36S4, e a mesma comparação e requisições aos casos da F36S5; a suíte inteira, o `check-versions.py` e o `publish-gate` **shall continue to** passar | test |
| AT-008 | Ubiquitous | The docs PT e EN, a `sdd-seguranca` (SKILL e `como-falar.md`) e a troca do starter **shall** dizer que "sem comparação" vale quando a rodada que não tem a sonda é a que não a conferiu; a referência das famílias **shall** citar os ids novos (`K0-midia`, `K0-pasta`); as versões **shall** subir (`seguranca-skill.py` 1.0.1, `seguranca-app.sh` 1.4.1, `sdd-seguranca` 1.5.1, `sdd-checar-ambiente` 1.10.2) | test |

**Padrões considerados:** If/Then em AT-001 e AT-002 (o gatilho indesejado é o próprio defeito) · While: N.A. (nenhum
estado durante a rodada) · Where: N.A. (nenhuma opção muda regra) · shall continue to: AT-006 e AT-007 (bugfix); AT-008 é o texto e as versões, separado na 1.1.

---

## Clarifications

### Session 2026-12-03

- [x] (escopo) Brainstorm? → não: os 7 defeitos vêm nomeados, com função e linha, no prompt da frente (fora do repositório)
- [x] (escopo) Defeito 5 → **mantido como está**: "achada antes e conferida inteira agora sem achado é resolvido" foi decidido na F36S5 (AT-006) e é verdade (a rodada nova olhou tudo). O que destoa é o texto das docs e da skill; ele é corrigido (AT-006). Rebatido com evidência no ledger da revisão (Roberto, 03/12)
- [x] (integrações) Defeito 7 → **não comprovado, registrado e fechado** (Roberto, 03/12): no Supabase local (CLI 2.100.1), com a chave `sb_publishable_` também no `Authorization: Bearer`, a tabela legível respondeu 200 com contagem 2 e a protegida 200 com contagem 0, igual a sem o Bearer; o cliente oficial manda a chave do mesmo jeito. O Supabase hospedado não foi medido: pendência na ficha
- [x] (edge cases) Mídia com assinatura válida e texto colado depois (arquivo que é imagem e script ao mesmo tempo) → entra no AT-001 só com as regras visíveis (K1 a K4 sem os canais escondidos): o caractere invisível e o base64 dariam falso positivo em dado comprimido
- [x] (dados) Qual conferência vale no defeito 4 → a mais recente da mesma impressão digital (o registro é só acréscimo, em ordem)
- [x] (terminologia) Defeito 6 → esquema e host sem diferença de maiúsculas (a decisão 5 da F36S5 queria o host); o caminho, a porta e o resto como estão
- [x] (sinal de conclusão) Versão → a próxima livre depois da v2.39.0 (F40), refeita sobre o `origin/main` atualizado

### Session 2026-12-03 (governança)

- [x] (governança) N.A. — revisor fresco: sem dinheiro, tributo, folha nem dado pessoal

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) S18 já atendido pela F36S4 (AT-007 de lá: trecho delimitado e marcado como dado); os consertos desta frente são, eles mesmos, de segurança (AT-001, AT-002)

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f39_consertos.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f39_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem métodos `test_at00N_*` em `tests/test_f39_consertos.py`; as skills maliciosas são
montadas em pasta temporária pelo teste (nada malicioso fica salvo); o AT-004 roda o `checar.sh` com `HOME` temporário;
o AT-006 é o cenário da revisão (comportamento que fica); o AT-007 é a suíte inteira (F36S4 e F36S5 incluídas) mais
um teste de mídia de verdade; o AT-008 confere textos, ids e versões.

**Baseline vermelho:** antes do Build, `tests/test_f39_consertos.py` não existe e o `cmd` sai ≠ 0 no primeiro termo; no
Build, cada teste novo é rodado contra o código de origem e registrado vermelho (AT-006 e AT-007 são de regressão e já
passam: estão aí para que o conserto não quebre o que vale).

---

## Out of Scope

- Mudar a regra do "resolvido" (defeito 5) e o cabeçalho `Authorization` da sonda do banco (defeito 7).
- Os 3 achados da mesma revisão que não se confirmaram (sem `set -e` no `checar.sh`; ordem do `escrever_valor`; saída
  cedo do `registra_erro`).
- Ler o conteúdo de pacote (`.zip`, `.gz`) e analisar o interior de mídia de verdade além das regras visíveis.
- Regra nova no auditor ou sonda nova na conferência do app.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Nenhum dado da plataforma privada; reprodução detalhada só depois da release (DEFINE, commit, CHANGELOG) | testes descrevem o caso pelo comportamento |
| Segredo | Segredo de teste montado em pedaços; endereço só em `.invalid` (LM-020) | fixtures no teste |
| Technical | Python 3.9 stdlib, `python3 -I`; `checar.sh` em bash 3.2; Windows pela `sdd/bin/lib/python.sh` | sem dependência nova |
| Technical | O auditor continua sem executar nada, sem rede e sem seguir atalho; o `checar.sh` continua só de leitura | AT-004, AT-007 |
| Versão | Publicação só depois da v2.39.0 (F40), como a próxima versão livre; versões das skills tocadas sobem (`check-versions.py`) | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-skill.py`; `sdd/bin/seguranca-app.sh`; `.agents/skills/sdd-checar-ambiente/` (`scripts/checar.sh`, SKILL); `.agents/skills/sdd-seguranca/` (SKILL, `references/como-falar.md`); `scripts/starter/trocas/sdd-seguranca.md`; `docs/pt-BR/security.md` e o par em inglês; `tests/test_f39_consertos.py` | o Design fecha a lista pelo raio de impacto |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | nenhum prompt de runtime; o auditor e a conferência não chamam modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | pulada — cada defeito vem com a função e a linha onde mora, e o Define leu cada uma e reproduziu os de código | 2026-12-03 |
| **Governança** | N.A. — o DEFINE trata só do auditor de skills e da conferência do app, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-12-03 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados | 2026-12-03 — gatilho ia; S18 já coberto pela F36S4; a frente é conserto de segurança |
| **Desempenho** | N.A. — sem banco | 2026-12-03 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O `os.walk` com `onerror` recebe a pasta que não pôde ser listada (o `OSError` traz o caminho) | o AT-002 precisa listar à mão | [ ] Design mede |
| A-002 | Nenhuma das 26 skills deste repositório tem arquivo com extensão de mídia (o AT-007 não muda por elas) | uma imagem honesta sem assinatura conhecida viraria K0 | [ ] Design confere |
| A-003 | O Supabase hospedado trata o Bearer com `sb_publishable_` como o local | o defeito 7 se confirma no hospedado e a sonda de tabela daria verde falso | [ ] não medido (sem projeto de teste hospedado) — pendência |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | defeitos nomeados e reproduzidos |
| Users | 3 | três papéis com dor concreta |
| Goals | 3 | MUST por defeito; 5 e 7 decididos |
| Success | 3 | baseline vermelho, zeros e contagens |
| Scope | 2 | A-003 fica sem medição no hospedado |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-03 | define-agent | AT-001 a AT-007; defeitos 5 e 7 decididos com o Roberto |
| 1.1 | 2026-12-03 | build-agent | AT-008 separado do AT-006 e do AT-007: textos, ids e versões são mudança (vermelho antes); o que fica nos dois é só regressão (`report-lint`) |
| 1.2 | 2026-12-03 | release-agent | versões do AT-008 sobre a v2.39.1 (F36S6 publicou `seguranca-app.sh` 1.4.0 e `sdd-seguranca` 1.5.0 antes): 1.4.1 e 1.5.1 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F39_CONSERTOS_SEGURANCA.md` — UX review pulado: sem interface.
