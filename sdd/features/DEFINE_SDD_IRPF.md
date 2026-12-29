# DEFINE: Base normativa do IRPF no SDD Open (F103 s1)

> A base `sdd/kb/irpf-legislacao`, com o imposto de renda da pessoa física e a retenção feita por quem paga a ela, que
> a `sdd-irpf-review` (s2) vai consultar: cada regra com artigo, vigência, fonte oficial e força da fonte.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF |
| **Código** | F103.1 |
| **Date** | 2026-12-28 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O contador que especifica um sistema que calcula, retém ou declara imposto de renda da pessoa física não tem como
conferir, antes do Design, se os requisitos seguem a regra do ano-calendário certo, com uma citação que ele possa
abrir. O revisor que fará isso (a s2) precisa antes de uma base que o SDD Open publique, teste e atualize num lugar só.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador (pela s2) | quem recebe a base no projeto e responde pela interpretação | tabela, redutor e retenção mudam de um ano para o outro, e o erro descoberto no código custa caro |
| Mantenedor do SDD Open (Roberto) | curador da base mãe | precisa manter a base num lugar só e provar que ela não envelheceu ao publicar |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | a base `irpf-legislacao` válida pelo `validate_kb.py`, com `RULE_MAP.md` gerado e registro no `_index.yaml` |
| **MUST** | anos-calendário 2025 e 2026 completos nas 21 famílias, e 2027 só no que já foi publicado, com as lacunas escritas |
| **MUST** | o `status` de cada regra respeita a força da fonte: guia, página ou decisão que não obriga a Receita não confirma regra |
| **MUST** | `alcance.json` cobre toda regra pelos filtros de residência fiscal e rendimentos |
| **MUST** | nenhum dado real, caminho de máquina nem nome de repositório privado |
| **MUST** | na publicação, o que ainda pode mudar foi conferido na fonte há 7 dias ou menos, com um registro por assunto: quem, quando, onde e o que achou |
| **MUST** | a base diz como o valor vai ao centavo e onde entra a sobra das quotas, com fonte ou como critério adotado |
| **SHOULD** | os exemplos numéricos oficiais chegam ao resultado publicado pela Receita |
| **COULD** | — |

---

## Success Criteria

- [ ] 246 regras nas 21 famílias, `validate_kb.py` com exit 0; o único aviso aceito, além do pendente de revisão, é o da Solução de Divergência Cosit 9/2012, sem ficha por decisão do curador
- [ ] 246 de 246 regras cobertas por exatamente 1 família do `alcance.json`; 0 valores fora das listas fechadas
- [ ] 58 fichas (38 soluções de consulta, 12 decisões judiciais, 6 atos da PGFN, 2 súmulas do CARF); 0 regras `confirmado` apoiadas só em ato que não obriga a Receita
- [ ] 13 de 13 casos numéricos da Receita com o mesmo resultado, ao centavo
- [ ] 100% das regras com `conflito_com` explicadas em "Conflitos entre fontes" do índice
- [ ] 0 links relativos quebrados; 0 rastros (caminho de máquina, repositório privado, CPF ou CNPJ válido)

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a suíte lê `sdd/kb/irpf-legislacao`, the system **shall** achar 246 regras cujos prefixos são exatamente os 21 fixados no Brainstorm, a base registrada no `_index.yaml` com `perfil: normativo`, e o `validate_kb.py` **shall** sair 0 | test |
| AT-002 | Ubiquitous | Todo link relativo da base **shall** apontar para arquivo que existe, e toda tabela ou caso citado entre crases também | test |
| AT-003 | Unwanted | **If** uma regra não casa com nenhuma família do `alcance.json`, um prefixo se repete, um valor sai das listas de residência ou de rendimentos, ou o motivo não cita trecho do título, **then** a conferência do alcance **shall** reprovar citando a regra ou a família (fixture negativa) | test |
| AT-004 | Unwanted | **If** um arquivo da base contém caminho absoluto de máquina, o nome do repositório privado da plataforma ou CPF/CNPJ válido, **then** a conferência **shall** reprovar citando o arquivo (fixture negativa) | test |
| AT-005 | Ubiquitous | O `index.md` e o `alcance.json` **shall** trazer a mesma data-base e `PENDENTE DE REVISÃO`, e o `log.md` **shall** não ter entrada `revisar` | test |
| AT-006 | Ubiquitous | Toda regra do exercício 2026 **shall** ter vigência de 2025-01-01 a 2025-12-31 (o ano-calendário do rendimento), e o `index.md` **shall** listar a declaração do exercício 2027 como não coberta enquanto nenhuma regra a trouxer | test |
| AT-007 | Event-driven | **When** os 13 casos oficiais e o exemplo do preço condicionado são calculados com as tabelas da base, the system **shall** chegar ao resultado publicado ou escrito na regra, ao centavo | test |
| AT-008 | Ubiquitous | Toda regra com `conflito_com` **shall** aparecer em "Conflitos entre fontes" do índice, com o que a base adota | test |
| AT-009 | Unwanted | **If** a fonte principal de uma regra é guia ou página da Receita, ou ato cuja ficha não diga que obriga a administração e está vigente, **then** a regra **shall** ter status `premissa` ou `nao-confirmado`; toda solução de consulta, decisão judicial e ato da PGFN do catálogo **shall** ter ficha classificada por pessoa, salvo a Solução de Divergência Cosit 9/2012 | test |
| AT-010 | Unwanted | **If** a base vai ser publicada e algum assunto provisório listado no `index.md` (liminar dos lucros de 2025, MP das apostas, instrução da tributação mínima, instrução do exercício 2027) não tem registro próprio de conferência com data real, não futura e de até 7 dias, quem conferiu (pessoa), fonte consultada e resultado ("sem mudança" ou o que mudou), ou há ficha com `reconferir_em` vencido, **then** o gate **shall** reprovar citando o assunto e o que falta (fixtures de data fixa dos dois lados); cada conferência nova **shall** entrar também no fim do `log.md` | test |
| AT-011 | Non-regression | The system **shall continue to** passar os testes das bases e dos revisores NBC e RTC sem mudança neles, e o funil dos dois **shall continue to** não listar regra de `irpf-legislacao` | test |
| AT-012 | Unwanted | **If** a base não diz como o valor calculado vai ao centavo e em qual quota entra o centavo que sobra, com a fonte oficial lida ou, na falta dela, em "Pontos que as normas lidas não resolvem" do `index.md` com o critério adotado (arredondar o valor final do imposto, meio centavo para cima; sobra na primeira quota), **then** a conferência da base **shall** reprovar; **if** um caso é calculado em ponto flutuante ou com outro critério, **then** o teste **shall** reprovar (base de R$ 5.350,50 na tabela mensal desde mai./2025 ⇒ R$ 562,66, e não R$ 562,65; R$ 1.000,00 em 3 quotas ⇒ R$ 333,34 + 333,33 + 333,33) | test |

**Padrões considerados:** While — N.A.: a base é dado estático, sem estado. Where — N.A.: não há opção ligável nesta
fatia. If/Then — AT-003, AT-004, AT-009, AT-010 e AT-012. São 12 ATs, 2 acima da referência de 10: o AT-011 é a não regressão e o AT-012 veio da governança.

---

## Clarifications

### Session 2026-12-27 (Brainstorm)

- [x] (escopo) Quantas bases? → uma, só a lei; o programa da Receita fica para uma segunda; integrado em Out of Scope
- [x] (dados) Quais anos? → 2025 e 2026 completos, 2027 só no publicado; integrado em Goals e AT-006
- [x] (dados) O que filtra as regras? → período, residência fiscal e rendimentos; integrado no AT-003
- [x] (terminologia) A vigência segue a norma, a entrega ou o rendimento? → o ano-calendário do rendimento; integrado no AT-006
- [x] (integrações) Como tratar decisão de tribunal? → com a ficha da F93; integrado no AT-009
- [x] (escopo) Fronteira com NBC e RTC? → pelo tributo, com a retenção sobre a pessoa física; integrado em Out of Scope

### Session 2026-12-28

- [x] (dados) Quem classifica cada ato? → o Roberto, como curador; 25 soluções de consulta e 18 decisões e atos da PGFN aprovados em 2026-12-28, mais 13 soluções e 2 súmulas do CARF da pesquisa de atos, em 2026-12-28 e 2026-12-29; integrado no AT-009
- [x] (dados) Qual data vale para aprovar os lucros de 2025? → a da lei, 31/12/2025, com aviso da liminar em três regras; integrado no AT-008
- [x] (sinal de conclusão) Quantos dias pode ter a última conferência do que ainda pode mudar no dia da publicação? → até 7 dias (Roberto); integrado no AT-010, em Goals e no Verify Gate

### Governança

- [x] (governança) G04 trilha da conferência → aplicada: um registro por assunto provisório, em vez de uma data só (Roberto, 2026-12-28); integrado no AT-010 e em Goals
- [x] (governança) G09 aritmética exata → aplicada: a base diz como trata os centavos; sem fonte oficial, arredonda e põe a sobra na primeira quota (Roberto, 2026-12-28); integrado no AT-012 e em Goals

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f103_irpf_base.py && python3 .agents/skills/sdd-kb/scripts/validate_kb.py sdd/kb/irpf-legislacao && python3 -B -m unittest discover -s tests -p 'test_f103*.py' && python3 scripts/kb-frescor.py sdd/kb/irpf-legislacao --dias 7 && python3 -B -m unittest discover -s tests -p 'test_f87_rtc_*.py' && python3 -B -m unittest discover -s tests -p 'test_f79*.py' && bash sdd/bin/docs-varredura.sh ."
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: AT-001 a AT-010 e AT-012 em `tests/test_f103_irpf_base.py` (o Build alinha a numeração do arquivo a esta
tabela e escreve o que falta do AT-006, do AT-010 e do AT-012); AT-011 em `test_f87_rtc_*` e `test_f79*`. Linha de base vermelha:
na `origin/main`, sem a base, o `test -f` já sai 1. O `kb-frescor.py` compara com a data do dia e por isso roda só no gate, no Build e na release;
a suíte comum testa a mesma conferência com datas fixas, para o CI da main não ficar vermelho com o passar do tempo. O
nome e o lugar do script o Design confirma. A suíte completa e o `publish-gate` rodam na release e no CI.

---

## Out of Scope

- a skill `sdd-irpf-review`, a `irpf-proprio` do aluno, o escopo por projeto e a conferência de CPF no DEFINE (s2)
- o disparo automático e a trava antes do Design (s3); as regras da declaração do exercício 2027 (s4)
- mudar o motor comum, a `sdd-nbc-review`, a `sdd-rtc-review` ou as bases delas
- revisar o conteúdo tributário no lugar do contador: a base fica `PENDENTE DE REVISÃO` de propósito
- os 10 itens cortados no Brainstorm, entre eles o programa da Receita e o arquivo .DEC, IRPJ, CSLL, cálculo do INSS,
  anos até 2024 e acordos internacionais país a país
- publicar antes da s3 da F93 (o motor dos revisores que lê ficha e fonte de apoio)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3 da biblioteca padrão, sem rede nos testes | a conferência na fonte é feita por pessoa ou agente, e o gate só lê a data registrada |
| Dependência | base com ficha ou `apoio` só publica depois da s3 da F93 | Design e Build avançam; a release espera |
| Conteúdo | toda regra só entra depois de lida na fonte oficial; doutrina e notícia não sustentam regra | catálogo com origem, data de captura e SHA-256 |
| Legal/Privacidade | exemplos fictícios; textos baixados fora do git | AT-004 |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/kb/irpf-legislacao/`, `sdd/kb/_index.yaml`, `tests/test_f103_irpf_base.py` | base mãe do Open, ao lado das `nbc-*` e `rtc-*` |
| **KB Domains** | irpf-legislacao, rtc-legislacao | a primeira é a entrega; a segunda é o molde de forma e de testes |
| **IaC Impact** | None | só arquivos de texto |
| **LLM Prompts** | false | nenhum prompt nem chamada de modelo nesta fatia |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | N.A. — a fatia só acrescenta arquivos; nada que já funciona muda | 2026-12-28 |
| **Governança** | GOVERNANCA_REVIEW_SDD_IRPF.md · 2 aplicadas · 0 recusadas · 0 adiadas | 2026-12-28 |
| **Segurança** | N.A. — a fatia só grava texto de lei e testes: sem login, rota pública, upload, IA nem banco; CPF e CNPJ já são recusados pelo AT-004 | 2026-12-28 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto | 2026-12-28 |
| **Revisão NBC** | dispensada — a spec não cria nem aplica regra contábil; o termo do alarme é só o nome da Receita Federal | Roberto Dias Duarte, 2026-12-28 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-28 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o `validate_kb.py` da `sdd-kb` 2.5.0 aceita a base escrita com a 2.4.0 | ajuste de formato | [x] PASS em 2026-12-28 |
| A-002 | a s3 da F93 não muda o formato da ficha nem do campo `apoio` | ajuste nas fichas | [x] (v2.75.0: `validate_kb.py` da `sdd-kb` 2.5.0 aprova as 58) |
| A-003 | se a instrução do exercício 2027 sair antes da release, ela continua na s4 | a s1 cresce | [ ] (Roberto, se ocorrer) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | quem, quando e o que falta |
| Users | 2 | o aluno só recebe a base pela s2 |
| Goals | 3 | MUST medíveis |
| Success | 3 | contagens fechadas |
| Scope | 3 | fora de escopo por fatia |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2026-12-28 | define-agent | rascunho a partir do Brainstorm e da base já escrita |
| 1.0 | 2026-12-28 | define-agent | AT-010 com o prazo de 7 dias (Roberto) |
| 1.1 | 2026-12-28 | define-agent | governança: G04 reescreve o AT-010, G09 cria o AT-012; NBC dispensada, RTC N.A. |
| 1.2 | 2026-12-29 | build-agent | contagens depois da pesquisa de atos: 244 regras e 58 fichas |
| 1.3 | 2026-12-29 | build-agent | 246 regras: duas novas, para períodos que estavam sem regra |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_IRPF.md` (sem interface: UX review pulado, a fatia só grava base e teste)
