# DEFINE: Revisor `sdd-irpf-review` avulso (F103 s2)

> O contador roda `/sdd-irpf-review` sobre o DEFINE e recebe, antes do Design, a revisão dos requisitos contra as regras do
> imposto de renda da pessoa física que valem para os anos, a residência fiscal e os rendimentos do sistema dele. Ele decide
> cada achado.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF_s2 |
| **Código** | F103.1/s2 |
| **Date** | 2026-12-28 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/features/BRAINSTORM_SDD_IRPF.md`, DEC-1 a DEC-5 da F103 e DEC-7 da F93, não reabertas |

---

## Problem Statement

O contador que especifica um sistema que calcula, retém ou declara imposto de renda da pessoa física não tem como conferir,
antes do Design, se os requisitos seguem a regra do ano-calendário certo, com citação que ele possa abrir. A base
`irpf-legislacao` está escrita (246 regras), mas nenhuma skill a usa. As duas revisões que existem (NBC e RTC) deixam esse
imposto de fora, e o motor comum só sabe filtrar por regime e documento fiscal.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador do SDD Open | escreve o DEFINE e responde pela interpretação | tabela, redutor e retenção mudam de um ano para o outro; o erro achado no código custa caro |
| Pessoa citada no DEFINE (empregado, sócio, locador) | dona do dado | CPF, renda e despesa médica podem ir ao revisor de IA sem necessidade |
| Mantenedor do SDD Open (Roberto) | mantém a base e as skills | precisa de um motor só para as três revisões e de casos que provem a skill |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `/sdd-irpf-review` completa, chamada à mão: instalar a base, escopo, funil, revisor fresco, conferência por programa e decisão achado a achado |
| **MUST** | funil por período, residência fiscal e rendimentos, com o motor comum e sem mudar a NBC nem a RTC |
| **MUST** | CPF válido no DEFINE: aviso e pedido de troca antes de o revisor de IA ler o texto |
| **MUST** | conflito entre fontes, inclusive liminar, sempre com as duas leituras |
| **MUST** | gabarito dos 10 casos passando, conferido pelo Roberto antes do Build |
| **MUST** | atualização da base do aluno item por item, sem tocar na `irpf-proprio` |
| **SHOULD** | aviso quando o período do sistema passa do que a base cobre |

---

## Success Criteria

- [ ] 1 arquivo-fonte do motor e 3 cópias iguais byte a byte
- [ ] testes da NBC, da RTC e do trazer com ficha (F93 s3) passando com 0 linhas mudadas
- [ ] 1ª instalação: todas as regras, fichas e tabelas da base mãe, e o `validate_kb.py` sai 0; 2ª instalação: 0 arquivos mudados
- [ ] 10 de 10 casos do gabarito
- [ ] 0 CPF inteiro na saída do programa, no relatório e nos arquivos gravados

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Non-regression | A `sdd-nbc-review` e a `sdd-rtc-review` **shall continue to** passar os testes delas sem mudança nesses arquivos e dar a mesma saída em `instalar`, `funil`, `alarme`, `novidades` e `semente`, byte a byte, com o motor que filtra por qualquer campo do escopo; as 3 cópias do motor **shall** ser iguais à fonte | test |
| AT-002 | Event-driven / Unwanted | **When** `instalar` roda num projeto sem `sdd/kb/irpf-legislacao`, the system **shall** copiar a base inteira da semente (regras, fichas, catálogo, tabelas, casos e `alcance.json`), registrá-la no `_index.yaml`, deixar o `validate_kb.py` em 0 e não criar `sdd/kb/irpf-proprio`; **If** a base já existe, **then** **shall** mudar 0 arquivos de `sdd/kb/`. A semente **shall** ser igual à base mãe e não conter nada da `irpf-proprio` | test |
| AT-003 | State-driven | **While** `sdd/IRPF_ESCOPO.md` falta, ou não traz os anos-calendário (de AAAA até AAAA ou aberto), ao menos 1 residência de {residente, nao-residente, saida-definitiva} e ao menos 1 rendimento de {trabalho, aluguel, lucros-dividendos, aplicacoes, ganho-de-capital, exterior, rural, outros}, ou traz o ano final antes do inicial ou valor fora das listas, `funil` e `conferir` **shall** sair com o código de escopo ausente, sem listar regra | test |
| AT-004 | Event-driven | **When** `funil` roda, the system **shall** listar só as regras cuja vigência cruza os anos-calendário (de 1º de janeiro do primeiro a 31 de dezembro do último) e cuja família vale para a residência e os rendimentos do escopo ou para todos; regra sem família e regra da `irpf-proprio` **shall** entrar com a marca do motivo, nunca sumir | test |
| AT-005 | Unwanted | **If** o DEFINE traz CPF com dígito verificador válido, com ou sem pontuação, **then** the system **shall** avisar antes do revisor, com a quantidade e a linha de cada um e o número mascarado, e a skill **shall** pedir a troca por dado fictício; se a pessoa mantiver, o relatório **shall** registrar quem decidiu, quando e o motivo. O CPF inteiro **shall** não aparecer na saída nem em arquivo gravado pela skill (fixture negativa) | test |
| AT-006 | Unwanted | **If** o relatório traz tipo de achado que não sai do veredito, citação fora do funil, achado sem a data-base, regra `premissa` sem "Confira antes de aceitar", ou AT que cita regra com `conflito_com` sem as duas leituras, **then** `conferir` **shall** reprovar citando o achado; na regra cujo conflito é com decisão `provisoria`, a leitura **shall** dizer que ela ainda não é definitiva (fixtures negativas) | test |
| AT-007 | Unwanted | **If** o período do escopo passa do último ano-calendário que a base cobre por inteiro (2026) e o relatório não traz o aviso de que 2027 só tem o que já foi publicado e de que a declaração do exercício 2027 não está na base, **then** `conferir` **shall** reprovar; **If** a data-base tem mais de 60 dias, **then** **shall** exigir também o aviso de base velha | test |
| AT-008 | Unwanted | **If** o relatório diz que não se aplica e o DEFINE traz termo do alarme (os do imposto: IRPF, IRRF, imposto de renda, carnê-leão, tabela progressiva, ganho de capital; e os de quem costuma reter: folha de pagamento, holerite, contracheque, 13º salário, pró-labore, dividendos, distribuição de lucros, juros sobre capital próprio), **then** `conferir` **shall** reprovar citando os termos, salvo quando o motivo é "imposto da pessoa jurídica" e o DEFINE cita IRPJ ou CSLL e nenhum termo próprio da pessoa física; "Receita", "aluguel", "salário" e "dependente" sozinhos **shall** não disparar | test |
| AT-009 | Event-driven / Unwanted | **When** o aluno escolhe uma leitura num conflito, com motivo, the system **shall** gravá-la em `sdd/kb/irpf-proprio` com quem, quando, a regra, a data-base e o sha256 dela, e reusá-la nas revisões seguintes; **If** a regra mudou, **then** a escolha **shall** vencer e o conflito **shall** voltar; **If** falta motivo, **then** nada **shall** ser gravado | test |
| AT-010 | Event-driven | **When** a base mãe traz item novo ou mudado, `novidades` **shall** listar regra, família, tabela e ficha, uma por uma, e `decidir` **shall** aceitar trazer, recusar (com motivo) ou adiar um item por vez, sem mudar a `irpf-proprio` | test |
| AT-011 | Event-driven | **When** `gabarito` roda, the system **shall** aprovar os 10 casos de `sdd/anexos/F103/gabarito-s2.md`, com o erro plantado de cada um achado, o de injeção igual ao original e os 2 sem regra de IRPF sem achado; **If** o anexo não traz quem conferiu, ou um caso difere dele, **then** o teste **shall** reprovar | test |
| AT-012 | Unwanted / Where | **If** o revisor de IA cria, altera ou apaga arquivo além do relatório, **then** `fronteira` **shall** listar cada um, a revisão **shall** ser descartada e nada **shall** ser apagado; o procedimento **shall** trazer o teto de 1 revisor, mais 1 se a conferência reprovar. **Where** a skill é copiada sozinha para um projeto sem `sdd/bin/`, todos os comandos **shall** rodar | test |
| AT-013 | Unwanted | **If** uma decisão sobre achado, conflito ou novidade chega sem quem ou sem quando (UTC), uma recusa, um adiamento de achado ou a troca de uma decisão já gravada chega sem motivo, ou um só pedido traz mais de um item, ou o texto traz quebra de linha, barra vertical, caractere de controle ou mais de 200 caracteres, **then** the system **shall** recusar, dizer o que falta e mudar 0 arquivos; na troca com motivo, a decisão anterior **shall** continuar legível, com quem, quando e motivo; **if** resta achado sem decisão, **then** `conferir`, na fase final, **shall** reprovar citando o achado (fixture negativa; governança G04) | test |
| AT-014 | Unwanted | **If** o DEFINE revisado traz CPF válido e falta o registro de quem o manteve, quando (UTC) e por quê, ou **if** o relatório traz um CPF válido inteiro, com ou sem pontuação, **then** `conferir` **shall** reprovar, citando a linha e só o número mascarado; a revisão descartada ou refeita **shall** não apagar esse registro (fixture negativa; governança G05) | test |

São 14 ATs, acima dos cerca de 10 recomendados: a skill nova só é útil inteira, e quase tudo já existe no motor. O que é novo
está no AT-004, no AT-005 e no AT-007.

**Padrões considerados:** While no AT-003; Where no AT-012; If/Then em 10 ATs; não regressão no AT-001.

---

## Clarifications

### Session 2026-12-28

- [x] (dados) o período do escopo é em anos-calendário, e não em datas: a vigência das regras segue o ano do rendimento (DEC da
  F103). Decidido pelo agente [auto · de rotina]
- [x] (dados) o aviso de base velha usa 60 dias, como na RTC. Decidido pelo agente [auto · de rotina]
- [x] (segurança) CPF válido avisa e pede a troca, sem impedir a revisão: é o que o Roberto aprovou no Brainstorm; quem mantém
  deixa o motivo no relatório
- [x] (escopo) folha de pagamento, pró-labore e dividendos disparam o alarme sem a palavra "imposto"? → Sim, essas e as
  parecidas; "aluguel", "salário" e "dependente" sozinhos, não. Decidido por Roberto Dias Duarte. Integrado no AT-008
- [x] (escopo) um caso a mais que os ~6 do Brainstorm para a virada do ano, um para a liminar, um de injeção e dois sem achado.
  Decidido pelo agente [auto · de rotina]

### Governança

- [x] (governança) G04, trilha de cada decisão → aplicada por Roberto Dias Duarte em 2026-12-28 como AT-013
- [x] (governança) G05, registro do CPF mantido → aplicada por Roberto Dias Duarte em 2026-12-28 como AT-014
- [x] (governança) G14, prazo de guarda do DEFINE com CPF: 2ª camada, recomendação do revisor, sem AT

### Segurança

- [x] (segurança) gatilhos: ia, dado-de-terceiros
- [x] (segurança) já atendidos: S18, instrução escondida no DEFINE (AT-011, caso de injeção); S20 e S07, agente com poder ou
  uso sem teto (AT-012); S17, linha forjada no registro (AT-013)
- [x] (segurança) os outros itens com esses gatilhos não valem: sem banco, login, senha, arquivo com link nem página

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto e Python

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14; do grep -q 'def test_at0'$n'_' tests/test_f103_irpf_review.py || { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- .agents/skills/sdd-nbc-review/semente .agents/skills/sdd-rtc-review/semente sdd/kb/rtc-legislacao sdd/kb/rtc-documentos-fiscais tests/test_f79_nbc_review.py tests/test_f79_nbc_s2.py tests/test_f87_rtc_review.py tests/test_f87_rtc_s4.py tests/test_f93_trazer_ficha.py && python3 scripts/gerar-motor-revisao.py --conferir && python3 -B .agents/skills/sdd-irpf-review/scripts/irpf_review.py semente . --conferir && python3 -B .agents/skills/sdd-irpf-review/scripts/irpf_review.py gabarito .agents/skills/sdd-irpf-review/evals && python3 scripts/kb-frescor.py sdd/kb/irpf-legislacao --dias 7 && python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && python3 -B scripts/testes-por-modulo.py --paralelo 6 --so test_f103_irpf_review,test_f103_irpf_base,test_f103_kb_frescor,test_f79_nbc_review,test_f79_nbc_s2,test_f87_rtc_review,test_f87_rtc_s4,test_f87_rtc_bases,test_f87_motor_comum,test_f87_revisoes_automaticas,test_f93_trazer_ficha,test_check_versions"
  pass_when: "exit 0"
  threshold: "10 de 10 casos no gabarito"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_at0<nn>_…` em `tests/test_f103_irpf_review.py`, que roda o programa como o
aluno o roda. A suíte inteira roda à parte, antes da publicação e no CI.

---

## Out of Scope

- disparo automático no fim da `sdd-define`, trava antes do Design, fronteira escrita na NBC e na RTC e a skill no `sdd-starter` (s3)
- regras da declaração do exercício 2027 (s4)
- calcular imposto, preencher declaração, programa da Receita e arquivo .DEC
- IRPJ, CSLL, cálculo do INSS e retenção entre empresas
- achar outros dados pessoais além do CPF (nome, renda, doença): o programa não os reconhece, e o aviso geral continua
- mudar o conteúdo da `irpf-legislacao`: isso segue pela `sdd-kb`, na s1

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Ordem | o Design só começa com a s3 da F93 e a s1 da F103 na main | a s3 da F93 muda o mesmo motor; a semente sai da base já passada pelo modo Pesquisar |
| Technical | Python 3.9, só biblioteca padrão, sem rede; o programa não chama IA; Windows com cp1252 e CRLF | conferência determinística |
| Uma fonte só | o motor se edita em `scripts/motor_revisao.py`; as cópias vêm do gerador | `gerar-motor-revisao.py --conferir` no gate |
| Contagem | 4 arquivos de teste fixam o número de skills (3 com 30 no total, 1 com 28) | sobem 1 no Build, com o motivo; a lista do `sdd-starter` fica em 22 até a s3 |
| Privacidade | repositório público: nada de CPF válido em arquivo, nem nome real | o teste do CPF monta o número na hora |
| Responsabilidade | a skill recomenda; o contador decide e responde | sem "aplicar todos" e sem selo de conformidade |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-irpf-review/` (SKILL.md, `references/`, `assets/`, `semente/`, `scripts/`, `evals/`); `scripts/motor_revisao.py` e `scripts/gerar-motor-revisao.py`; `tests/test_f103_irpf_review.py`; `MANIFEST.txt`, README, guia e `AGENTS.md.tmpl` | skill irmã da `sdd-rtc-review` |
| **KB Domains** | irpf-legislacao | base da s1, ainda fora da main |
| **IaC Impact** | None | só texto e Python |
| **LLM Prompts** | false | o brief do revisor é texto de skill; nenhum programa chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | recomendação do `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o ponto do motor que muda já está medido: `familias_de`, `familia_da_regra` e `no_funil` leem só `regimes` e `documentos` | conferido em 2026-12-28, também no motor da F93 s3 |
| **Governança** | GOVERNANCA_REVIEW_SDD_IRPF_s2.md · 2 aplicadas · 0 recusadas · 0 adiadas | 2026-12-28 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S07, S17, S18 e S20 já atendidos pelos ATs) | 2026-12-28 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto e Python | 2026-12-28 |
| **Revisão NBC** | dispensada — a spec não cria nem aplica regra contábil; o termo do alarme é só o nome da Receita Federal | Roberto Dias Duarte, 2026-12-28 |
| **Revisão RTC** | dispensada — a spec não cria nem aplica regra da reforma tributária; o termo do alarme só descreve o filtro atual do motor | Roberto Dias Duarte, 2026-12-28 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o motor da F93 s3 chega à main sem mudar os três pontos do funil | o Design refaz o corte | [x] conferida em 2026-12-29 (Design) |
| A-002 | a base passada pelo modo Pesquisar mantém as regras citadas no gabarito | o anexo é refeito antes da conferência do Roberto | [x] conferida em 2026-12-29 (Design) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | falta de revisão e limite do motor medidos |
| Users | 3 | inclui a pessoa citada no DEFINE |
| Goals | 3 | medíveis |
| Success | 2 | o gabarito ainda não foi conferido |
| Scope | 3 | alarme e fronteira fechados |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2026-12-28 | define-agent | rascunho, com uma dúvida aberta |
| 1.0 | 2026-12-28 | define-agent | termos do alarme (AT-008), decididos pelo Roberto |
| 1.1 | 2026-12-28 | define-agent | governança: G04 (AT-013) e G05 (AT-014) aplicadas; segurança e desempenho |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_IRPF_s2.md`, depois que a s3 da F93 e a s1 da F103 estiverem na main (sem tela: UX
review pulado).
