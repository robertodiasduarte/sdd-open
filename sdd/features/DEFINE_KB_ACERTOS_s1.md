# DEFINE: acertos das bases NBC (F107 s1)

> Treze regras das bases NBC ficam mais exatas, uma regra nova cobre os itens 19A e 19B da NBC TG 40, e a Revisão NBC 31
> passa a apontar para o site do CFC. Quem já instalou as bases recebe cada regra como uma decisão dele.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s1 |
| **Código** | F107.1/s1 |
| **Date** | 2026-12-29 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | ficha da F107 (`bash sdd/bin/roadmap.sh ficha F107`), as sobras da F93 em `sdd/handoffs/HANDOFF_KB_DEGRAU_DECISAO_JUDICIAL.md` e o campo `nota` de `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/conferencia-21-regras.json` |

---

## Problem Statement

Nenhuma regra conhecida das bases NBC está errada de forma grave, mas treze dizem menos, ou um pouco mais, do que a norma: a
da NBC TG 52, por exemplo, pede comparativo em texto que o item 15 só exige quando necessário. A Revisão NBC 31 é citada por um
site privado, e uma lacuna do catálogo já tem resposta no Diário Oficial.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Contador que usa o revisor NBC | decide, item por item, o que entra na base dele | prepara nota que a norma não pede, ou deixa de fora uma que ela pede |
| Quem consulta a base (pessoa, skill ou software) | lê regra, status e fonte | encontra site privado no lugar da fonte oficial |
| Mantenedor do SDD Open | publica as bases mãe e a semente | a Revisão NBC 31 fica fora da conferência mensal do CFC |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | cada mudança igual à decisão registrada abaixo, sem mudança fora dela |
| **MUST** | cada regra alterada conferida contra o texto oficial, em contexto fresco |
| **MUST** | a base do aluno aprovada no validador depois de cada decisão |
| **SHOULD** | Revisão NBC 31 com fonte oficial nas 6 bases que a citam |
| **COULD** | data do índice atual nas bases NBC que mudaram |

---

## Success Criteria

- [ ] 13 regras alteradas e 1 nova; 0 regras NBC alteradas fora da lista; 0 mudanças de status
- [ ] regras NBC publicadas: de 382 para 383
- [ ] linhas `REVNBC31` com origem no LegisWeb: de 6 para 0
- [ ] 14 de 14 regras com resultado `confere` na leitura contra o texto oficial
- [ ] 8 ordens diferentes de decisão numa base instalada pela v2.76.0: 0 reprovações, 0 itens sobrando

---

## Mudanças decididas

Decisões de Roberto Dias Duarte em 2026-12-29, sobre a lista de 20 itens com antes, depois, prós, contras e recomendação. Ele
respondeu "aceito" às recomendações: sim para 1 a 11, 13 a 16, 18, 19 e 20; não para 12 e 17. O número do item é o da lista.
Cada item tem um teste próprio, que roda com
`python3 -B -m unittest discover -s tests -p test_f107_bases_s1.py -k item_NN`.

### Regras (itens 1 a 4, 8 a 11, 13 a 16, 18 e 19)

| Item | Base | Regra | Hoje | Depois | Localizador |
|---|---|---|---|---|---|
| 01 | nbc-instrumentos-financeiros | `TG40-7-SIGNIFICANCIA` | "A Revisão NBC 31 reescreve os itens 8 e 20 para quando a NBC TG 51 for aplicada." | "Com a NBC TG 51, a partir de 2027, a Revisão NBC 31 muda só a frase inicial dos itens 8 e 20: os valores são apresentados na demonstração ou divulgados em nota. A lista do que informar não muda." | sem mudança |
| 02 | nbc-instrumentos-financeiros | `TG40-25-VALOR-JUSTO` | "nem, em certos casos, para contrato com participação discricionária (29(c))" | "nem para contrato com participação discricionária, se o valor justo dela não puder ser medido de forma confiável (29(c)); nesse caso, a nota traz as informações do item 30" | itens 25, 29 e 30 |
| 03 | nbc-quadro-geral | `TG52-20-AO-OPTAR` | "quem deixa a norma também traz o comparativo, de valores e de texto" | "quem deixa a norma também traz o comparativo dos valores, salvo se outra norma permitir ou exigir o contrário; o das explicações em texto, só quando for necessário para entender o período atual (item 15)" | sem mudança |
| 04 | nbc-instrumentos-financeiros | `TG40-19A-OPCAO-DE-VENDA` (nova) | não existe | status confirmado; fonte `REVNBC31`; vale de 2027-01-01, sem termo final. Texto: "Instrumento que o dono pode devolver em troca de dinheiro e que fica no patrimônio líquido tem nota: valor, como a entidade administra a recompra e o que mudou no ano, saída de caixa esperada e como foi calculada. Se ele, ou o que só paga na liquidação da entidade, mudou entre passivo e patrimônio: valor, época e motivo." Na aplicação: "Até 2026, a exigência está nos itens 80A e 136A da NBC TG 26." | alteração 5, itens 19A, 19B e 44KK da NBC TG 40 |
| 08 | nbc-receitas-e-passivos | `TG12-13-REVERSAO` | "Na compra ou venda a prazo, os juros saem"; "O registro fiscal continua pelo valor do documento (14)." | "Na compra ou venda a prazo com financiamento embutido (na venda, se significativo), os juros saem"; "Na venda, o valor da nota fiscal fica em conta de Receita Bruta, para controle, e os juros, em conta de dedução (item 14)." | sem mudança |
| 09 | nbc-receitas-e-passivos | `TG12-26-QUANDO` | não cita exceção | acrescenta: "Exceções: tributo diferido e certos financiamentos subsidiados (`TG12-11-FORA`), e item não monetário como o adiantamento por bens e serviços (10)." (revisto em 2026-12-30) | itens 4, 8, 10 a 12, 22, 26 e 27 |
| 10 | nbc-receitas-e-passivos | `TG25-45-VALOR-PRESENTE` | "Registrar a taxa escolhida e o motivo." | acrescenta antes: "O item 4 da NBC TG 12 dá preferência à norma específica, o que favorece a NBC TG 25." O `conflito_com` continua. O título, que dizia "Provisão de longo prazo é descontada", passa a "Provisão é descontada a valor presente quando o efeito é material" (revisto em 2026-12-30) | sem mudança |
| 11 | nbc-grupos-e-investimentos | `TG36-20-PERIODO` | "Comprou em outubro: só o último trimestre entra na DRE." | "Controle obtido em 1º de outubro, exercício até dezembro: só o último trimestre entra na DRE." | sem mudança |
| 13 | nbc-grupos-e-investimentos | `TG36-4-DISPENSA` | "que mede todas as controladas"; "Consolidadas em IFRS também servem." | "obrigada a medir todas as controladas"; "Consolidadas em IFRS, como editadas pelo IASB, também servem."; e acrescenta: "A norma não se aplica a planos de benefícios pós-emprego e outros de longo prazo a empregados, que seguem a NBC TG 33 (4A)." (revisto em 2026-12-30) | sem mudança |
| 14 | nbc-grupos-e-investimentos | `TG36-7-CONTROLE` | "Quem decide em nome de outro é agente e não controla." | acrescenta: "Para saber se é agente, veja o alcance das decisões, os direitos dos outros, a remuneração e a participação própria (B60). Some os direitos de quem age pelo investidor (`TG36-B74-AGENTE-DE-FATO`)." | itens 5 a 18, B58 e B60 |
| 15 | nbc-grupos-e-investimentos | `TG36-B35-MAIORIA` | "votos potenciais" | "votos potenciais que possam ser exercidos de fato (B47)" | sem mudança |
| 16 | nbc-instrumentos-financeiros | `TG40-14-GARANTIA-E-ATRASO` | só a dívida do item 18 | acrescenta: "Vale também para outra cláusula descumprida que permita cobrança antecipada, salvo se sanada ou renegociada até a data das demonstrações (19)." | itens 14, 18 e 19 |
| 18 | nbc-instrumentos-financeiros | `TG40-35F-PERDA-ESPERADA` | só a matriz do modelo simplificado | acrescenta: "Nos demais casos, a exposição é aberta por grau de risco (35M)." | sem mudança |
| 19 | nbc-instrumentos-financeiros | `TG40-42D-TRANSFERENCIA` | natureza, riscos, relação com o passivo e valores | acrescenta: as restrições de uso; o quadro de valor justo, quando o credor só pode cobrar dos ativos cedidos; e o envolvimento contínuo, inclusive em ativo já baixado | itens 42A, 42B, 42D e 42E |

### Fonte, lacuna, índice e ordem (itens 5, 6, 7 e 20)

| Item | Onde | Hoje | Depois |
|---|---|---|---|
| 05 | linha `REVNBC31` do catálogo de nbc-ativos, nbc-demonstracoes-contabeis, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-quadro-geral e nbc-receitas-e-passivos | origem no LegisWeb | origem `https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf`, com data de leitura e SHA-256 do arquivo; o endereço do Diário Oficial fica anotado; o texto do catálogo deixa de dizer que a Revisão 31 foi lida no LegisWeb |
| 06 | catálogos de nbc-demonstracoes-contabeis e nbc-quadro-geral | "O conteúdo da retificação [...] DOU de 25/02/2026", entre o que não foi lido | sai da lista do que não foi lido; entra a leitura dos avisos da NBC TG 51 e da Revisão NBC 31 (só o da NBC TG 51 no quadro geral), com os endereços: ajustes de redação e correções pontuais, que as cópias do CFC já trazem |
| 07 | `updated` de `sdd/kb/_index.yaml` | 2026-12-17 | nas 6 bases que esta fatia muda, a data da entrada dela no `log.md`; em nbc-pequenas-e-micro, 2026-12-29, data da mudança feita pela F93; as outras bases não mudam |
| 20 | ordem das frentes | a s2 da F103 (o revisor do IRPF) está em construção e sobe a `sdd-nbc-review` para 1.4.1 | o Build desta fatia só começa com a s2 da F103 publicada; a versão da `sdd-nbc-review` sobe a partir da que ela deixar |

### Recusadas

| Item | Regra | Motivo |
|---|---|---|
| 12 | `TG36-25-PERDA-DE-CONTROLE`: citar o empreendimento controlado em conjunto | muito raro; custaria uma decisão a cada aluno |
| 17 | `TG40-31-RISCOS`: citar os itens 41 e B11D | pouco uso em empresa não financeira |

A nota da `TG36-B93-DATA` não pede mudança de texto.

### Textos oficiais lidos em 2026-12-29

| Texto | Onde | O que se confirmou |
|---|---|---|
| Revisão NBC 31 | CFC e [Diário Oficial](https://www.in.gov.br/web/dou/-/norma-brasileira-de-contabilidade-nbc-n-31-de-13-de-novembro-de-2025-676924051) | itens 8, 19A, 19B, 20 e 44KK da NBC TG 40; exercícios iniciados a partir de 01/01/2027; SHA-256 do PDF começa por `9f663ae3959e35b5` |
| Retificações de 25/02/2026 | Diário Oficial: [Revisão 31](https://www.in.gov.br/web/dou/-/aviso-de-retificacao-nbc-31-688896216) e [NBC TG 51](https://www.in.gov.br/web/dou/-/aviso-de-retificacao-nbc-tg-51-688776899) | os trechos comparados já estão corrigidos nas cópias do CFC |
| NBC TG 12, 25, 36 e 40 | CFC | mesmo SHA-256 do catálogo |
| NBC TG 26 | CFC | os itens 80A e 136A já trazem a exigência dos itens 19B e 19A |
| NBC TG 52 | [Diário Oficial](https://www.in.gov.br/web/dou/-/norma-brasileira-de-contabilidade-nbc-tg-n-52-de-10-de-dezembro-de-2026-751699773) | item 15: comparativo em texto só se necessário para o entendimento |

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Ubiquitous | As 13 regras alteradas (itens 01 a 03, 08 a 11, 13 a 16, 18 e 19) **shall** trazer o texto e o localizador da coluna "Depois" e não trazer mais o trecho trocado da coluna "Hoje", com um teste por item | test |
| AT-002 | Ubiquitous | A regra `TG40-19A-OPCAO-DE-VENDA` (item 04) **shall** ter a fonte, o localizador, o status e a vigência da tabela, os 4 dados do item 19A, os 3 do item 19B e o aviso de que a exigência já existe na NBC TG 26 | test |
| AT-003 | Ubiquitous | As 6 linhas `REVNBC31` (item 05) **shall** apontar para o PDF do CFC, com SHA-256, data, método e indicação de cópia permanente, e a origem, a data e o SHA-256 anteriores **shall** ficar no `log.md` | test |
| AT-004 | Ubiquitous | Os 2 catálogos do item 06 **shall** trazer a leitura das retificações com o endereço do Diário Oficial e não listá-las entre o que não foi lido | test |
| AT-005 | Ubiquitous | O campo `updated` (item 07) **shall** ter as datas da tabela nas 7 bases listadas e o valor da v2.76.0 nas demais bases NBC e nas RTC | test |
| AT-006 | State-driven | **While** a s2 da F103 não estiver publicada na fila (item 20), o Verify Gate **shall** reprovar | test |
| AT-007 | Event-driven | **When** o texto das 14 regras fica pronto, um agente em contexto fresco **shall** ler cada uma contra o texto oficial e gravar o item lido, o resultado e a impressão do texto em `sdd/reports/evidence/KB_ACERTOS_s1/conferencia-14-regras.json`; regra ausente, divergente ou mudada depois da leitura **shall** reprovar o teste | test |
| AT-008 | Event-driven | **When** o aluno com as bases da v2.76.0 traz os 14 itens, em 8 ordens diferentes, a base dele **shall** passar no `validate_kb.py` depois de cada decisão, sem recusa e sem item sobrando | test |
| AT-009 | Unwanted | **If** uma mudança de regra ou de catálogo não tem no `log.md` o antes, o depois, a fonte, a data, quem decidiu e o motivo, ou uma entrada antiga difere da v2.76.0, **then** o teste **shall** reprovar e dizer a base e o item | test |
| AT-010 | Non-regression | The system **shall continue to** manter byte a byte as regras NBC fora da lista, inclusive as dos itens 12 e 17, com o mesmo status e `conflito_com` nas alteradas; aprovar todas as bases no validador; manter a semente igual às bases, `PENDENTE DE REVISÃO` nos índices, e as bases RTC e do IRPF, `scripts/motor_revisao.py` e a `sdd-kb` sem mudança desta fatia | test |

**Where:** N.A. — nenhuma opção liga ou desliga este conteúdo.

---

## Clarifications

### Session 2026-12-29

- [x] (1-escopo) Quais itens entram? → 1 a 11, 13 a 16, 18 e 19; o "aceito" do Roberto foi lido como aceite das recomendações;
  integrado em "Mudanças decididas"
- [x] (1-escopo) Itens 19A e 19B: regra ou aviso? → regra nova, com o aviso de que a exigência já existe na NBC TG 26; item 04
- [x] (7-restrições) Construir antes ou depois da s2 da F103? → depois; item 20 e AT-006
- [x] (9-conclusão) O teste das 21 regras da F93 basta? → não: com uma entrada nova no `log.md` ele deixa de comparar o texto;
  a conferência própria está no AT-007

### Session 2026-12-30 (Build)

- [x] (9-conclusão) A conferência em contexto fresco (AT-007) achou 3 divergências: `TG12-26-QUANDO`, `TG25-45-VALOR-PRESENTE` e
  `TG36-4-DISPENSA`. Corrigir? → sim, as três com os textos propostos (Roberto Dias Duarte, 2026-12-30); integrado nos itens 09,
  10 e 13 de "Mudanças decididas"

### Governança

Revisor fresco em 2026-12-29 (`sdd/reviews/GOVERNANCA_REVIEW_KB_ACERTOS_s1.md`): 20 itens, 0 lacunas. Da leitura dele saiu um
ajuste de redação: o AT-009 agora diz com qual versão as entradas antigas do `log.md` são comparadas.

### Revisões NBC e RTC

- [x] (1-escopo) O alarme das duas disparou. Dispensadas por Roberto Dias Duarte em 2026-12-29, como na F93: elas comparam a
  spec com as bases que esta fatia corrige. No lugar, a conferência de cada regra contra o texto oficial, em contexto fresco (AT-007)

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendido: S18, instrução escondida em conteúdo externo (o texto das normas entra como dado, resumido na regra
  e conferido no AT-007; nada dele é executado)
- [x] (segurança) os outros itens com esse gatilho não valem: sem banco, login, upload, página nem chamada paga a modelo

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 001 002 003 004 005 007 008 009 010; do grep -qE 'def test_f107s1_at'$n'_' tests/test_f107_bases_s1.py || { echo sem teste: AT-$n; exit 1; }; done && for i in 01 02 03 04 05 06 07 08 09 10 11 13 14 15 16 18 19; do grep -qE 'def test_f107s1_at[0-9]+_item_'$i'_' tests/test_f107_bases_s1.py || { echo sem teste: item $i; exit 1; }; done && { bash sdd/bin/roadmap.sh fatias F103 | grep -qE '^s2 · publicada' || { echo AT-006: a s2 da F103 nao esta publicada; exit 1; }; } && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- scripts/motor_revisao.py .agents/skills/sdd-kb .agents/skills/sdd-rtc-review .agents/skills/sdd-irpf-review sdd/kb/rtc-legislacao sdd/kb/rtc-documentos-fiscais sdd/kb/irpf-legislacao && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && python3 -B .agents/skills/sdd-nbc-review/scripts/nbc_review.py semente . --conferir && python3 -B scripts/nbc_cfc.py vigencias . && echo test_f107_bases_s1 test_f93_bases_s4 test_f93_trazer_ficha test_f79_nbc_review test_f79_nbc_s2 test_sdd_kb_normativo | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 origin/main)"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_f107s1_at<nnn>_…`; o AT-006 é o comando da fila dentro do gate. Cada item
aceito de 01 a 19 tem um teste com `item_<NN>` no nome; o 20 é o AT-006. O gate nasce vermelho: o arquivo de teste não existe e
a s2 da F103 não está publicada. Os arquivos de teste rodam em paralelo, 3 por vez. A suíte inteira e o `publish-gate` rodam à
parte, antes da publicação.

---

## Out of Scope

- itens 12 e 17 da lista, recusados
- as Revisões NBC 12, 13, 19, 22 e 33 e a Orientação Técnica CFC 1, que seguem no LegisWeb
- a skill `sdd-kb` (s2 da F107), o `sdd-starter` e a tabela de preços (s3 da F107)
- as bases da reforma tributária (F87) e do IRPF (F103), inclusive a data delas no índice
- mudar `scripts/motor_revisao.py`
- revisão das bases por contador: a base mãe é curadoria prévia e segue `PENDENTE DE REVISÃO`

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Conteúdo | nada fora da lista decidida | conteúdo a mais vira candidato a outra frente |
| Compatibilidade | regra nova ou mudada é uma decisão do aluno; catálogo e índice não têm decisão por item | a release diz que a fonte nova e as datas só chegam a quem instala agora |
| Processo | mudou base `nbc-*`: `log.md` com motivo, semente regerada e conferida, versão da `sdd-nbc-review` maior | sem isso, os testes do revisor reprovam |
| Direito autoral | o texto das normas é resumido, com o item citado | nenhuma transcrição longa |
| Técnico | Python 3.9, bash 3.2, só biblioteca padrão; Windows com cp1252 e CRLF | `encoding="utf-8"` e `newline` explícito nos testes |
| Repositório público | sem sequência de 11 dígitos nem caminho da máquina | `publish-gate` e varredura antes da release |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/kb/` (6 bases NBC e o índice), a semente e a versão da `sdd-nbc-review`, `tests/` | conteúdo, não programa |
| **KB Domains** | nbc-quadro-geral, nbc-demonstracoes-contabeis, nbc-ativos, nbc-receitas-e-passivos, nbc-instrumentos-financeiros, nbc-grupos-e-investimentos | as bases que mudam |
| **IaC Impact** | None | só arquivos de texto, JSON e testes |
| **LLM Prompts** | false | o conteúdo das bases é lido pelo revisor, mas não é prompt de produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | N.A. — o levantamento está em "Mudanças decididas", com o hoje e o depois | conferido em 2026-12-29 |
| **Governança** | GOVERNANCA_REVIEW_KB_ACERTOS_s1.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-29 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados | 2026-12-29 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto | 2026-12-29 |
| **Revisão NBC** | dispensada — ela compara a spec com as bases que esta fatia corrige; no lugar, cada regra é conferida contra o texto oficial, em contexto fresco (AT-007) | Roberto Dias Duarte, 2026-12-29 |
| **Revisão RTC** | dispensada — ela compara a spec com as bases que esta fatia corrige; no lugar, cada regra é conferida contra o texto oficial, em contexto fresco (AT-007) | Roberto Dias Duarte, 2026-12-29 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | os arquivos do CFC e as páginas do Diário Oficial seguem iguais até o Build | SHA-256 e datas de leitura mudariam | [ ] (Build) baixar de novo e registrar a data |
| A-002 | a s2 da F103 não muda o conteúdo das bases NBC nem a semente delas | a lista do que mudou seria comparada com outra versão | [ ] (Build) `git diff v2.76.0 origin/main -- sdd/kb/nbc-*` antes de começar |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | cada defeito tem regra e trecho nomeados |
| Users | 3 | quem decide, quem consulta, quem publica |
| Goals | 3 | medíveis |
| Success | 3 | contagens fechadas |
| Scope | 2 | a data do Build depende de outra frente |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-29 | define-agent | Initial version (fatia s1 da F107), com as decisões de Roberto Dias Duarte |
| 1.1 | 2026-12-29 | define-agent | Governança sem lacunas; AT-009 com a versão de comparação; revisões NBC e RTC dispensadas por Roberto Dias Duarte |
| 1.2 | 2026-12-30 | build-agent | Itens 09, 10 e 13 revistos depois da conferência do AT-007, por decisão de Roberto Dias Duarte |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_KB_ACERTOS_s1.md` (sem tela: UX review pulado)
