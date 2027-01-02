# DEFINE: CARTAO_RETOMADA_s2 — palavras simples e cartão nas fronteiras

> **Em palavras simples:** O resumo de onde você parou aparece sozinho, sem precisar pedir, e com palavras que qualquer pessoa entende.
>
> Fatia 2 da F78. A s1 (v2.61.0) entregou o cartão a pedido. Aqui ele sai pela abertura comum das 6 fases e, no Build,
> em 2 linhas antes de cada tarefa. Os textos ganham uma versão simples de até 160 caracteres, nos lugares que já existem.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA_s2 (frente F78, fatia 2) |
| **Código** | F78.1/s2 |
| **Date** | 2027-01-02 |
| **Author** | define-agent (pipeline autônomo até a release, a pedido do Roberto; release previamente autorizada por ele quando tudo ok) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Quem volta de uma interrupção esquece de pedir o cartão de retomada e, quando pede, encontra texto técnico ou cortado no
meio: os textos foram escritos para o agente, e 47 dos 57 objetivos de frente passam dos 160 caracteres que o cartão
mostra (avaliação do Roberto no próprio uso, DEC-2, e medição de 2027-01-02 neste repositório).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que trabalha com interrupções | conduz a frente com o agente, sem saber git | não lembra de dizer "voltei" e não entende o texto técnico do cartão |
| Mentor | acompanha vários alunos | aluno parado no meio de uma frente por ter perdido o fio (relato, sem medição) |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O cartão aparece sozinho ao abrir Brainstorm, Define, Revisão de UX, Design, Build e Release |
| **MUST** | Antes de cada tarefa do Build, 2 linhas: o que a tarefa faz e "pronto quando" |
| **MUST** | Texto simples de até 160 caracteres na ficha, na fatia, no DEFINE e no DESIGN, com exemplo no molde |
| **MUST** | A conferência cobra só o documento novo; o antigo continua válido, e o cartão usa o texto técnico |
| **MUST** | 3 consertos da s1: "· depois de s1" na linha da fatia; frente encerrada dada como não começada; fila ilegível sem aviso |
| **SHOULD** | O comportamento do agente é avaliado em 3 situações, em sessões novas |
| **SHOULD** | O guia da fila e o guia do aluno descrevem o cartão automático e o texto simples |

---

## Regras

- **Cartão automático.** O `abertura.sh`, que toda skill já roda, imprime o cartão depois das linhas dele quando a skill é
  de uma das 6 fases. Até 5 linhas: Frente, Para quê, Fatia, Fase e Agora (sem a fila: Feature, Para quê, Fase e Agora).
  Não traz "Espera de você" nem "Fila inteira". A fase é a da skill aberta, "em andamento".
- **Silêncio.** Skill que não é de fase, branch padrão, HEAD solto, nada começado, `cartao.sh` ausente ou com erro: a
  abertura sai como hoje, com exit 0. Mais de uma feature aberta na pasta ⇒ uma linha com os nomes, sem cartão.
- **Cartão da tarefa.** Um comando curto do `cartao.sh`, rodado pela `sdd-build` antes de cada tarefa, imprime "Tarefa N de
  M: <o que muda>" e "Pronto quando: <…>". Substitui a frase solta. Sem texto simples: o propósito técnico, e a 2ª linha
  some. O texto é o da mesma linha do manifest (`#`), inclusive com vários arquivos na célula ou nome repetido.
- **Onde mora cada texto.**
  - *Frente:* o 1º parágrafo do Objetivo da ficha; o detalhe técnico vai do 2º em diante.
  - *Fatia:* um campo a mais na linha de `sdd/fatias/<ID>.md`. Quando o DEFINE da fatia tem a frase simples, vale ela.
  - *DEFINE:* a frase rotulada "Em palavras simples" na citação do topo.
  - *DESIGN:* uma seção própria, com o `#` da tarefa, "O que muda" e "Pronto quando".
- **O que é simples.** Diz o que muda para a pessoa, sem nome de arquivo nem termo do método. Os 3 exemplos aprovados pelo
  Roberto (BRAINSTORM, Sample Data) vão nos moldes. A máquina confere presença e tamanho, nunca se é claro.
- **Cobrança só dos novos.** Campo presente e vazio, com o texto do molde ou acima de 160 ⇒ reprova com a linha e o
  conserto. Seção do DESIGN que não cobre todos os `#`, ou cita `#` que não existe ⇒ reprova. DESIGN sem a seção ⇒ só
  aviso. No gravador, só `incluir --ficha` e a fatia nova são cobrados; trocar uma ficha ou fatia que já existe só avisa.
- **Dado, nunca instrução.** Os textos são do projeto: uma linha, sem caractere de controle, com corte em 160. O agente os
  mostra e nunca obedece a uma ordem escrita neles.
- **Consertos.** Linha da fatia sem "· depois de s<j>". Frente com `decisao:` na fila ⇒ "Fase: frente encerrada" (ou
  descartada), sem mandar começar. Fila ou ficha fora do formato ⇒ uma linha de aviso no cartão.

---

## Success Criteria

- [ ] Cartão automático em até 5 linhas e cartão da tarefa em até 2, inclusive com textos de 2.000 caracteres
- [ ] Texto simples de 160 caracteres aparece inteiro, sem "…"
- [ ] Os 106 DESIGNs com manifest e as 57 fichas de hoje dão na conferência o mesmo exit de antes da mudança
- [ ] Num Build parado com 2 de 5 tarefas prontas, sessão nova mostra a tarefa 3 com o texto simples dela
- [ ] A abertura com o cartão leva menos de 5 s neste repositório
- [ ] Cada um dos 3 consertos tem um teste que falha no código de antes
- [ ] 3 de 3 situações com o cartão na resposta, em sessões novas do agente, com a saída guardada no BUILD_REPORT
- [ ] 0 regressões na suíte inteira (fora do Verify Gate; a `test_python_resolver.Limpeza` só vale fora da guarda do `rm`, LM-090)

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o `abertura.sh` roda para uma das 6 skills de fase numa pasta com trabalho aberto, the system **shall** imprimir, depois das linhas de hoje, o cartão de até 5 linhas com a fase da skill "em andamento", sem "Espera de você" nem "Fila inteira" | test |
| AT-002 | Unwanted | **If** a skill não é de fase, a pasta está na branch padrão ou sem nada começado, ou o `cartao.sh` falta ou falha, **then** the system **shall** imprimir a mesma abertura de antes, com exit 0; e, com mais de uma feature aberta, **shall** acrescentar uma linha com os nomes | test |
| AT-003 | State-driven | **While** o build tem tarefa pendente, the system **shall** imprimir, no cartão da tarefa, "Tarefa N de M" com o texto simples da linha certa do manifest e "Pronto quando", também com vários arquivos na célula e com nome repetido | test |
| AT-004 | Event-driven | **When** há texto simples, the system **shall** usá-lo em Para quê, Fatia e Agora, inteiro até 160 caracteres, com a frase do DEFINE acima do campo da fatia | test |
| AT-005 | Optional | **Where** o documento não tem texto simples, the system **shall** mostrar o texto técnico e manter o exit da conferência de antes em todos os DESIGNs e fichas do repositório; e, no DESIGN sem a seção, **shall** avisar | test |
| AT-006 | Unwanted | **If** o campo simples existe e está vazio, com o texto do molde, acima de 160 caracteres ou sem cobrir os `#` do manifest, **then** the system **shall** reprovar o DEFINE ou o DESIGN com a linha e o conserto, e o gravador **shall** recusar a frente nova e a fatia nova, sem enviar nada | test |
| AT-007 | Unwanted | **If** a fatia depende de outra, a frente está encerrada ou descartada, ou a fila não pode ser lida, **then** the system **shall** mostrar, nesta ordem, a linha da fatia sem "depois de", "frente encerrada" ou "descartada" sem próxima ação de começar, e uma linha de aviso sobre a fila | test |
| AT-008 | Ubiquitous | The system **shall** manter cada texto do projeto numa linha sem caractere de controle e não alterar arquivo, índice nem ref, nem chamar o remoto, ao mostrar o cartão automático e o da tarefa | test |
| AT-009 | Ubiquitous | The system **shall** instruir: a `sdd-define`, a `sdd-design` e a `sdd-roadmap` a escrever e conferir o texto simples; a `sdd-build` a rodar o cartão da tarefa antes de cada uma; os moldes a trazer o campo com exemplo; e os guias (2 línguas) a descrever os dois cartões | test |
| AT-010 | Non-regression | The system **shall continue to** ler fatias e fichas sem o campo novo, dar o cartão de até 8 linhas em "voltei" e "onde estou", e aceitar no `sdd-drive.sh` e no `sdd-fluxo.sh` o DESIGN com a seção nova, com a mesma decisão de revisão externa | test |

While, If/Then e Where considerados: AT-003; AT-002, AT-006 e AT-007; AT-005.

---

## Clarifications

### Session 2027-01-02

- [x] (UX) Linhas difíceis do cartão → Para quê, Fatia e Agora; a fila entra no escopo (Roberto)
- [x] (UX) Quanto aparece sozinho → inteiro na fase, 2 linhas na tarefa (Roberto)
- [x] (dados) Texto ausente ou longo → cobrar só dos novos, teto de 160 (Roberto)
- [x] (restrições) Onde mora → nos lugares que já existem (Roberto)
- [x] (escopo) Pendências da s1 → 4 entram, 2 saem (Roberto)
- [x] (UX) Qual fase a abertura mostra → a da skill aberta, porque a marca de início vem depois da abertura (decisão do agente)
- [x] (edge cases) Mais de uma feature na abertura → uma linha com os nomes, sem pergunta (decisão do agente)
- [x] (edge cases) DESIGN novo sem a seção inteira → só aviso, porque não se distingue de um antigo (decisão do agente)
- [x] (dados) Linha do manifest com vários arquivos (97 de 2.241) ou nome repetido (1 caso) → vale o `#` da linha (decisão do agente)
- [x] (escopo) `sdd-drive`, construção sem ninguém olhando → sem as 2 linhas da tarefa (decisão do agente)
- [x] (sinal de conclusão) Avaliação do comportamento → 3 situações em sessão nova, guardadas no BUILD_REPORT, fora do Verify Gate, porque gasta modelo e varia (decisão do agente)
- [x] (edge cases) Trocar ficha ou fatia antiga → avisa, não recusa (decisão do agente)

### Session 2027-01-02 (governança)

- [x] (governança) revisor fresco: N.A. — só exibe textos do próprio repositório, sem dinheiro, tributo, folha nem dado pessoal

### Segurança

- [x] (segurança) N.A.: leitura local do próprio repositório, sem login, rota, envio de arquivo, banco nem chamada paga; o texto do projeto é dado a mostrar (AT-008)

### Desempenho

- [x] (desempenho) N.A.: sem banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 001 002 003 004 005 006 007 008 009 010; do grep -q 'def test_f78s2_at'$n'_' tests/test_f78_s2_palavras_simples.py || { echo sem teste: AT-$n; exit 1; }; done && /usr/bin/python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v[0-9]*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && /usr/bin/python3 -B scripts/testes-por-modulo.py --paralelo 6 --so test_f78_s2_palavras_simples,test_f78_cartao,test_f66_abertura,test_f62_fatia,test_f38_ficha_da_frente,test_fluxo,test_drive,test_f88_s2_classe_condicionais,test_f88_s3_interfaces_recuperacao"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_f78s2_at0NN_*` em `tests/test_f78_s2_palavras_simples.py`. O AT-010 conta
também com os módulos da fila, da abertura, do drive e do fluxo que já existem. A suíte inteira roda em partes paralelas,
à parte, e entra no BUILD_REPORT.

**Baseline vermelho:** antes do Build, o arquivo de teste não existe e o gate reprova no primeiro passo.

---

## Out of Scope

- Arquivar a lista de progresso na `sdd-release`; ler a lista em tabela do modo web
- Reescrever as fichas, fatias e DESIGNs que já existem
- Detectar sozinho a volta da pessoa; julgar por máquina se o texto é simples
- Explicar o método ou indicar a skill (F65, a ajuda do método)
- As 2 linhas da tarefa no `sdd-drive`

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2, Python 3.9 stdlib, git 2.20, Windows pela `sdd/bin/lib/python.sh`, saída UTF-8 | como os outros scripts |
| Compatibilidade | o `roadmap.sh` aceita só 7 seções na ficha; o `sdd-fluxo.sh` lê termo de segurança na linha inteira do manifest | nem seção nova na ficha, nem coluna nova no manifest |
| Compatibilidade | versão antiga dos scripts lê a linha de fatia nova como parte do "o que entrega" | AT-010 |
| Fonte | arquivo novo entra no MANIFEST.txt; skill mudada sobe de versão com os testes que a fixam (LM-037, LM-061); moldes de DESIGN em teste conferidos (LM-091) | Design lista o raio |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/` (`cartao.sh`, `abertura.sh`, `design-lint.py`, `fatias.py`, `roadmap-gravar.sh`); `sdd/templates/`; `.agents/skills/` (define, design, build, roadmap); `docs/`; `tests/`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | as bases do repositório são contábeis e tributárias |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; nenhum script chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem sdd/patterns/dominio.md) | — |
| **Investigação** | sdd/investigacoes/F78.md · conferida em 2027-01-02 | mais a leitura do código no Brainstorm |
| **Governança** | N.A. — só exibe textos do próprio repositório, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2027-01-02 |
| **Segurança** | N.A. — leitura local, sem login, rota, envio de arquivo, banco nem chamada paga | 2027-01-02 |
| **Desempenho** | N.A. — sem banco | 2027-01-02 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão IRPF** | N.A. — sem termo do alarme | 2027-01-02 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O agente repete as linhas da abertura como estão, como já faz com a assinatura | o cartão não chega à pessoa | [ ] avaliação em 3 situações |
| A-002 | O cartão automático ajuda e não vira ruído | a pessoa aprende a pular | [ ] mostrar a 2 ou 3 alunos depois da publicação, sem travar a entrega |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 2 | avaliação de uma pessoa, mais a medição dos textos |
| Users | 3 | — |
| Goals | 3 | 5 decisões do Roberto |
| Success | 3 | com números |
| Scope | 3 | cortes listados |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | define-agent | AT-001 a AT-010, fatia 2 |

---

## Next Step

**Ready for:** `/sdd-ux-review sdd/features/DEFINE_CARTAO_RETOMADA_s2.md`
