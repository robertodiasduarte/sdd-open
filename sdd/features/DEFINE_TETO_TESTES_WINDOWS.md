# DEFINE: Grupos lentos de testes do Windows longe do teto de tempo (F105)

> **Em palavras simples:** Uma versão boa deixa de ficar presa só porque a máquina do GitHub estava lenta ao rodar os testes do Windows.
>
> As classes de teste lentas rodam em partes menores, e as 16 fatias do Windows passam a ser montadas pelo tempo medido das
> classes lentas, não só pelo número de testes.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | TETO_TESTES_WINDOWS |
| **Código** | F105.1 |
| **Date** | 2027-01-02 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |
| **Origem** | `sdd/frentes/F105.md` |

---

## Problem Statement

No Windows, cada grupo de testes tem um teto de 600 s e cada fatia, um limite de 45 min. O `release.yml` só publica com as 16
fatias verdes: um grupo lento que estoura o teto segura a versão sem que nenhum teste tenha reprovado.

Medido em 2027-01-02, nas 12 execuções completas mais recentes do publish-gate (commits e07254c2 a cc107a79; tabelas em
`sdd/reports/evidence/TETO_TESTES_WINDOWS/ANTES-grupos.tsv` e `ANTES-fatias.tsv`):

| Grupo | Pior tempo | Execuções acima de 400 s |
|---|---|---|
| `test_f22_upgrade.ComRegistro[1de2]` | 600 s (parou no teto, commit 07ab0846) | 10 de 12 |
| `test_f22_upgrade.ComRegistro[2de2]` | 588 s | 12 de 12 |
| `test_claude_adapter.Projeto[1de2]` | 581 s | 12 de 12 |
| `test_f51_assinatura.AT006_NaoConferida` | 566 s | 9 de 12 |
| `test_f17c_gerador.ModoWeb` | 521 s | 4 de 12 |
| `test_gerar_starter.SkillDeModo` | 516 s | 4 de 12 |
| `test_sdd_open.Projeto[7de7]` | 469 s | 3 de 12 |
| `test_f22_upgrade.SemRegistro` | 429 s | 3 de 12 |
| `test_gerar_starter.Gera[1de2]` | 425 s | 5 de 12 |

São 8 classes. A ficha tinha 7: `test_sdd_open.Projeto`, já dividida em 4 testes por parte, não passou de 400 s na execução
que a ficha mediu, mas passou em 3 das 12. A pior fatia levou de 32 a 44,5 min.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem publica o SDD Open | roda o `release.yml` e espera as 16 fatias | a versão fica sem Release por lentidão da máquina, até alguém repetir a tarefa |
| Aluno contador | instala a versão publicada | a correção atrasa por um alarme falso |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | nenhum grupo acima de 400 s e nenhuma fatia acima de 35 min numa execução real no Windows |
| **MUST** | a suíte inteira continua rodando: cada teste uma vez, nas mesmas 16 fatias |
| **MUST** | um teste acusa quem devolver uma classe lenta à divisão antiga |
| **SHOULD** | a divisão aguentar testes novos sem a pior fatia depender de sorte |

---

## Success Criteria

- [ ] pior grupo numa execução real no Windows: até 400 s (hoje, até 600 s)
- [ ] pior fatia na mesma execução: até 35 min (hoje, até 44,5 min)
- [ ] 0 testes perdidos em relação ao commit 42a5967c; 0 testes em duas partes
- [ ] 0 mudanças no teto de 600 s, nos 45 min por fatia, nas 16 fatias e nos workflows

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Non-regression | The system **shall continue to** rodar todo teste que existe no commit 42a5967c: todo id dele está na lista de agora, e id novo só é aceito se for de `test_testes_por_modulo` ou se já estiver na main | test |
| AT-002 | Ubiquitous | The system **shall** pôr cada teste em exatamente uma parte e cada parte em exatamente uma das 16 fatias, com a soma igual à suíte inteira lida pelo próprio unittest, e **shall** devolver as mesmas fatias para a mesma entrada | test |
| AT-003 | Unwanted | **If** uma das classes lentas voltar à divisão antiga, sair da lista de tempos, ou a lista citar uma classe que não existe mais, **then** `tests/test_testes_por_modulo.py` **shall** reprovar dizendo qual é a classe | test |
| AT-004 | Event-driven | **When** o publish-gate roda no Windows com as 16 fatias verdes, the system **shall** terminar todo grupo em até 400 s e toda fatia em até 35 min | test |
| AT-005 | Unwanted | **If** a evidência do Windows não tem as 16 fatias, traz grupo que não está OK, fatia que não está verde, grupos diferentes dos que o script de agora monta, ou `scripts/testes-por-modulo.py` ou `tests/` mudaram depois do commit medido, **then** a conferência **shall** sair 1 dizendo o motivo (fixture negativa por caso) | test |
| AT-006 | Non-regression | The system **shall continue to** usar o teto de 600 s por grupo, 45 min por fatia e 16 fatias, sem nenhuma mudança em `.github/workflows/` nesta frente | test |
| AT-007 | State-driven | **While** uma classe não está na lista de tempos, the system **shall** distribuí-la pelo número de testes, como hoje, e **shall** dizer na tela o número real de testes da fatia, não o peso | test |

**Padrões considerados:** While — AT-007. Where — N.A.: nenhuma opção de configuração nova. If/Then — AT-003 e AT-005.
Non-regression — AT-001 e AT-006.

---

## Clarifications

### Session 2027-01-02

Decididas pelo Roberto no pedido:

- [x] (escopo) Quais classes? → todas as que têm grupo acima de 400 s em qualquer execução medida; integrado em Problem Statement e AT-003
- [x] (restrição) O que pode mudar? → a divisão em partes e o peso de `fatiar()`; o resto fica; integrado em AT-006 e Constraints
- [x] (sinal de conclusão) Como saber que acabou? → execução real no Windows, com evidência presa ao commit medido; AT-004 e AT-005
- [x] (UX) Revisão de UX → N.A.: não há tela

Decididas pelo agente, com como desfazer:

- [x] (escopo) `test_f17c_textos.ModoWebGerado` chegou a 377 s numa das 12 execuções → dividida também, para o critério de 400 s ter
  folga. Desfazer: tirar a linha dela em `GRUPO_DA_CLASSE`
- [x] (edge) Teste que chega pela main durante a frente → aceito no AT-001, porque não é desta frente. Desfazer: tirar a
  exceção na conferência
- [x] (etapas) Brainstorm pulado: a ficha já trazia o diagnóstico, as opções e as decisões

### Governança 2027-01-02

- [x] (governança) N.A. por decisão do Roberto: a frente só muda como os testes do pacote são divididos entre máquinas

### Segurança

- [x] (segurança) sem gatilho: nenhum login, rota, dado de terceiros, envio de arquivo ou chamada paga

### Desempenho

- [x] (desempenho) sem banco de dados

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "python3 -B scripts/testes-por-modulo.py --paralelo 4 --so test_testes_por_modulo,test_release_workflow,test_f87_revisoes_automaticas.Divisao && python3 -B sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py autoteste && python3 -B sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py contagem && python3 -B sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py windows && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && bash sdd/bin/docs-varredura.sh ."
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

| AT | Quem prova |
|---|---|
| AT-001, AT-006 | `conferir.py contagem` |
| AT-002 | `conferir.py contagem`, `test_f87_revisoes_automaticas.Divisao` e `test_testes_por_modulo` |
| AT-003, AT-007 | `test_testes_por_modulo` |
| AT-004 | `conferir.py windows` |
| AT-005 | `conferir.py autoteste` |

O lint é o `publish-gate.sh` sobre o pacote e a `docs-varredura.sh` sobre os documentos. A suíte inteira roda no GitHub, na mesma
execução que gera a evidência do Windows.

---

## Out of Scope

- deixar o upgrade ou os testes mais rápidos: uma chamada do `gerar-starter.py` leva cerca de 62 s no Windows, e isso fica
- dividir a suíte do Mac
- a F99 (conferência da publicação)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | teto de 600 s, 45 min por fatia, 16 fatias e workflows não mudam | só `scripts/testes-por-modulo.py` e o teste dele mudam |
| Technical | nenhum teste pulado, apagado ou enfraquecido | AT-001 |
| Technical | a divisão é estável: a mesma entrada dá as mesmas fatias | o tempo vem de uma lista gravada no script, nunca de medição na hora |
| Technical | o teste mais caro sozinho chegou a 314 s (estimado pelos logs) | nenhum grupo fica abaixo disso sem mexer no teste |
| Resource | até 2 execuções manuais do publish-gate | a opção escolhida precisa de folga na simulação |
| Publicação | push só da branch da frente; main, tag, PR e release só com OK novo do Roberto | a frente para antes da `/sdd-release` |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/testes-por-modulo.py`; `tests/test_testes_por_modulo.py`; `sdd/reports/evidence/TETO_TESTES_WINDOWS/` | a evidência fica fora do pacote (export-ignore) |
| **KB Domains** | nenhum | nenhuma base trata de teste no CI |
| **IaC Impact** | None | os workflows não mudam |
| **LLM Prompts** | false | nenhum prompt muda |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | recomendação do `contexto-lint.sh --sugerir` |
| **Investigação** | pulada — o diagnóstico está em `sdd/frentes/F105.md` e foi medido de novo em 12 execuções | ver Problem Statement |
| **Governança** | N.A. — sem dinheiro, tributo, folha ou dado pessoal: só muda a divisão dos testes do pacote entre máquinas | decisão de Roberto Dias Duarte, 2027-01-02 |
| **Segurança** | N.A. — sem login, rota pública, dado de terceiros, banco ou chamada paga | 2027-01-02 |
| **Desempenho** | N.A. — sem banco de dados | 2027-01-02 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão IRPF** | N.A. — sem termo do alarme | 2027-01-02 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o custo de cada teste pode ser estimado pelos comandos lentos que o log marca, com o resto dividido por igual | a simulação erra; a medição real decide | [ ] medição no Windows |
| A-002 | repetir o preparo de uma classe em mais partes custa pouco perto dos testes dela | a fatia cresce | [ ] medição no Windows |
| A-003 | a lentidão futura fica perto da faixa das 12 execuções | um grupo pode passar de 400 s, ainda longe dos 600 s | [ ] uso |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido em 12 execuções |
| Users | 3 | quem publica e quem recebe a versão |
| Goals | 3 | ligados aos ATs |
| Success | 3 | números |
| Scope | 3 | decidido pelo Roberto |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | define-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_TETO_TESTES_WINDOWS.md`
