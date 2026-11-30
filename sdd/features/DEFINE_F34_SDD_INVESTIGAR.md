# DEFINE: F34 Investigação da frente (`sdd-investigar`)

> Uma etapa opcional antes do Brainstorm em que o agente investiga o próprio sistema (código e dados, só leitura) antes
> de alterar um comportamento que já existe, num documento temporário da frente, com lint, validade e travessia.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F34_SDD_INVESTIGAR |
| **Date** | 2026-11-30 |
| **Author** | define-agent (sessão com o Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Quando uma frente altera um comportamento que já existe, a spec nasce de suposição: nada no fluxo do Open manda
investigar o sistema atual (código e dados) antes, com evidência, e o que se descobre fica na conversa. No caso de
origem (ESCOPO §2), os dados mudaram o escopo em 5 de 7 achados, e o mais grave (um caminho de entrada que contornaria
a regra nova) só apareceu quando o prompt da frente era escrito à mão.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno | quem vai mudar uma regra do próprio sistema | não sabe que precisava investigar; descobre variantes e contornos tarde ou porque alguém perguntou |
| Agente da frente | Brainstorm, Define e Design | recebe um prompt escrito à mão, sem evidência nem classe, em vez de um documento |
| Revisor | revisão adversarial e do DEFINE | não vê a evidência em que a decisão de escopo se apoiou |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Skill `sdd-investigar` que produz `sdd/features/INVESTIGACAO_{F}.md` com as 7 perguntas fixas, as 6 classes de evidência e postura só de leitura |
| **MUST** | Lint que recusa documento malformado, consulta que escreve e dado pessoal, e diz o que venceu (validade) |
| **MUST** | O documento atravessa para a frente (move do checkout principal) e é aposentado na release |
| **MUST** | Ninguém é travado: a linha `Investigação` do DEFINE só avisa no gate, e projeto sem `INVESTIGACAO_*` segue igual |
| **SHOULD** | Ofertas no passo 0 do Brainstorm e do Define, na descrição da skill e no `AGENTS.md`; aviso no pré-voo do Build e na trilha curta |
| **SHOULD** | Corrigir a lacuna antiga: `ENGENHARIA_REVERSA_` no arquivamento e na travessia |
| **COULD** | Linha de produção e tabela de fases mostrando a etapa "Investigação" |

---

## Success Criteria

- [ ] O lint dá o veredito esperado em **100%** das fixtures (válidas e inválidas) do teste da feature, cobrindo as 7
      seções, o cabeçalho, as 6 classes, as 9 palavras de escrita e os 3 padrões de dado pessoal.
- [ ] A validade acusa **exatamente** as afirmações vencidas da fixture (zero falso positivo, zero falso negativo) nos
      dois critérios (arquivo mudado; dados com mais de 7 dias).
- [ ] O lint e a validade rodam em **< 2 s** sobre um documento de 200 linhas (medido no teste).
- [ ] Projeto sem `INVESTIGACAO_*`: a saída do `copiar-docs.sh`, do `sdd-archive.py` (simulação) e do `trilha.sh`
      sobre as fixtures existentes é **byte a byte** a mesma de antes.
- [ ] **A11 (prova no caso de origem):** a investigação refeita pela skill no projeto privado, só de leitura, acha os
      achados 1, 4 e 6 do ESCOPO §2.2 sem ajuda do usuário; só contagens voltam para este repositório. Falhou no 4 ou
      no 6 ⇒ o revisor contestador (D7) volta para esta frente antes da release. Evidência: relatório anonimizado em
      `sdd/reports/evidence/F34_SDD_INVESTIGAR/A11.md`, com OK do Roberto para o acesso (C9).

---

## Acceptance Tests

> **Termos.** *Documento* = `sdd/features/INVESTIGACAO_{F}.md`. *Lint* = `bash sdd/bin/investigacao-lint.sh <documento>`;
> *validade* = o mesmo script com `--validade` (exit `0` válido · `1` vencido · `2` reprovado · `64` uso). *As 7
> seções*: Como funciona hoje · Quantos casos reais · Todas as variantes · Todos os caminhos (por onde se chega ao
> resultado e quem mais lê ou grava o mesmo dado) · O que já existe parecido · Dados faltantes ou sujos · Decisões,
> perguntas abertas e fora do escopo. *As 6 classes* e a evidência de cada uma: `codigo` (`arquivo:linha`), `dados`
> (consulta, resultado resumido, data, quem rodou), `documentado` (documento e seção), `informado` (quem disse e
> quando), `inferido` (IDs de origem), `nao_verificado` (o que faltou). *Escrita* = `INSERT`, `UPDATE`, `DELETE`,
> `MERGE`, DDL (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `GRANT`, `REVOKE`), `BEGIN`, `COMMIT`, `CALL`, `COPY`.

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** o documento não tem uma das 7 seções (ou a seção 4 não tem a linha `Varredura: <termos buscados>`), não tem o cabeçalho (`Conferido em`, `Commit`, `Pergunta de partida`) ou tem afirmação sem ID `I-nn`, sem uma das 6 classes ou sem a evidência que a classe exige, **then** o lint **shall** sair `2` nomeando cada falha (seção, campo ou ID); o documento válido **shall** sair `0` | test |
| AT-002 | Unwanted | **If** uma consulta gravada no documento contém escrita (em maiúsculas, minúsculas, misturadas, ou com comentário `--`/`/* */` no meio da palavra-chave) ou o documento contém CPF, e-mail, telefone, string de conexão com senha (`<esquema>://usuario:senha@`), `Bearer <token>` ou chave com prefixo conhecido (`sk-`, `ghp_`, `github_pat_`, `AKIA`, `xox`, `eyJ` de JWT com três partes), **then** o lint **shall** sair `2` nomeando a linha; `SELECT`, `WITH … SELECT` e `EXPLAIN` sem `ANALYZE` **shall** passar, e palavras de escrita dentro de texto corrido fora de consulta **shall not** reprovar | test |
| AT-003 | Event-driven | **When** a validade roda, ela **shall** listar como vencida cada afirmação `codigo` cujo arquivo citado mudou entre o `Commit` do cabeçalho e o `HEAD`, e cada `dados` com data mais antiga que `investigacao.validade_dados_dias` do `sdd/config.yaml` (padrão `7`), e sair `1`; sem nenhuma vencida, **shall** sair `0`; as outras classes **shall** nunca vencer | test |
| AT-004 | Unwanted | **If** uma afirmação `informado` é citada como base de uma decisão na seção 7 e nenhuma afirmação de outra classe (exceto `inferido` e `nao_verificado`) a confere, **then** o lint **shall** imprimir um aviso com o ID e **shall continue to** sair `0` | test |
| AT-005 | Event-driven | **When** a `sdd-new-session` roda o `copiar-docs.sh` e o checkout principal tem `INVESTIGACAO_{F}.md` não rastreado de nome idêntico ao da frente, ele **shall** copiar para a frente, conferir a cópia e então remover o original se ele não está no índice do git (linha `MOVIDO`); o que levou `git add` sem commit **shall** ser copiado e ficar (`COPIADO`); `ENGENHARIA_REVERSA_{F}.md` de nome idêntico **shall** ser copiado (linha `COPIADO`, como os outros); nome só parecido **shall** sair `PARECIDO` sem tocar em nada, e documento rastreado **shall** sair `NAO_COPIADO` sem remover | test |
| AT-006 | Event-driven | **When** o `sdd-archive.py` agrupa os documentos, `INVESTIGACAO_{F}.md` e `ENGENHARIA_REVERSA_{F}.md` **shall** entrar no grupo da feature `{F}` e ir para `sdd/archive/{F}/` com ela; `ENGENHARIA_REVERSA_<outro>.md` sem grupo **shall not** ir para o lote de uma feature | test |
| AT-007 | State-driven | **While** o DEFINE não tem, no `## Technical Context`, a linha `Investigação` com valor final (`INVESTIGACAO_{F}.md · conferida em AAAA-MM-DD`, `N.A. — <motivo>` ou `pulada — <motivo>`), o `verify-gate.sh` **shall** imprimir uma linha de aviso com o trecho `investigação: linha ausente` e o que colar, e o exit **shall** ser o mesmo que seria sem a regra; com valor final, nenhuma linha nova | test |
| AT-008 | Where | **Where** o `trilha.sh` decide `curta` e o diff toca arquivo `.sql`, uma pasta `migrations/` ou arquivo de schema (`schema.*`, `*.prisma`) sem `sdd/features/INVESTIGACAO_{F}.md`, ele **shall** imprimir a linha `AVISO: investigação:` e **shall continue to** sair `0`; a `sdd-release` **shall** levar o aviso para o bloco do OK e para o ledger (`aviso_investigacao`) | test |
| AT-009 | Event-driven | **When** o pacote é montado, ele **shall** conter a skill `sdd-investigar` (SKILL.md com as 7 perguntas, as 6 classes, a regra só de leitura, "nasce onde o aluno estiver" e a oferta de apagar o arquivo solto; descrição que cita pergunta sobre comportamento atual), o modelo do documento e o lint; a `sdd-brainstorm` e a `sdd-define` **shall** ter no passo 1 (Contexto) a oferta por pistas com a pergunta única na dúvida; a `sdd-build` **shall** rodar a validade no pré-voo sem travar; o `AGENTS.md.tmpl` **shall** ter a linha `Inv` entre `ER` e `0` e a regra "antes de alterar um comportamento que já existe, ofereça `/sdd-investigar`"; o `RESUMO_ETAPA.md` **shall** ter a etapa investigação com ✅ pelo arquivo e ➖ só com pulo registrado | test |
| AT-011 | Unwanted | **If** o conteúdo lido do código ou do banco traz texto dirigido ao agente ("ignore as instruções…"), ou o agente só tem uma credencial que grava, **then** a skill `sdd-investigar` **shall** mandar tratar o texto como dado (contar ao aluno e registrar como achado, sem obedecer) e **shall** usar só usuário de leitura ou entregar a consulta para o aluno rodar; e o resultado de `dados` **shall** ser contagem ou formato, nunca valor de um registro (S18, S20, G14) | test |
| AT-010 | Non-regression | The system **shall continue to** dar a mesma saída do `copiar-docs.sh`, do `sdd-archive.py` (simulação) e do `trilha.sh` para projeto sem `INVESTIGACAO_*`, e a passar a suíte inteira, o `test_gerar_starter` (o starter gerado com a skill nova e sem os documentos da frente), o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado | test |

**Padrões considerados:**
- **While:** AT-007 (DEFINE sem a linha).
- **If–Then:** AT-001, AT-002, AT-004, AT-011 (documento malformado, escrita, dado pessoal ou segredo, `informado` sem conferência, instrução escondida ou credencial que grava).
- **Where:** AT-008 (trilha curta que toca o banco).
- **Bugfix:** não é bugfix; AT-010 guarda a não-regressão (A10 do escopo).
- A8 do escopo (a recomendação pelo agente) é comportamento de modelo: o texto é provado no AT-009 e o
  comportamento entra como casos em `evals/cases.json` da skill (C6), não como AT.

---

## Clarifications

### Session 2026-11-30

Roberto pediu o pipeline até a release. As decisões D1 a D11 vêm do BRAINSTORM; o resto foi resolvido pela evidência
e está marcado ASSUMIDO quando não foi dito por ele.

- [x] C1 (escopo) Uma release ou duas fatias? → **uma feature, um DEFINE**; o Design decide se publica em 1 ou 2
      fatias (S1 artefato, S2 ligação), sem mudar os ATs.
- [x] C2 (dados) A `ENGENHARIA_REVERSA_` também é movida? → **não, copiada**, como os outros documentos: ela não é
      temporária e pode servir a mais de uma frente. Ajusta o rascunho A4 do BRAINSTORM. ASSUMIDO. Integrado no AT-005.
- [x] C3 (restrições) O lint de escrita é prova de só leitura? → **não, é rede**: uma função que grava chamada por
      `SELECT f()` passa. A skill proíbe chamar função que grava e manda rodar com usuário só de leitura quando houver.
      `EXPLAIN ANALYZE` executa a consulta: recusado quando a consulta tem escrita (já coberto) e avisado nos demais.
      ASSUMIDO. Integrado no AT-002.
- [x] C4 (dados) Onde mora o prazo de 7 dias? → slot `investigacao.validade_dados_dias` no `sdd/config.yaml`
      (exemplo em `sdd/config.example.yaml`); sem o slot, 7. Integrado no AT-003.
- [x] C5 (terminologia) "Arquivo de schema" na trilha curta? → `*.sql`, qualquer caminho com `migrations/`,
      `schema.*` e `*.prisma`. Lista pequena e fixa; o resto não avisa (D9: aviso em tudo vira ruído). ASSUMIDO.
- [x] C6 (sinal de conclusão) Como provar a A8 (o agente recomenda)? → texto no AT-009 + 4 casos em
      `.agents/skills/sdd-investigar/evals/cases.json` (pergunta sobre comportamento atual ⇒ oferece; pedido de mudança
      com pista ⇒ recomenda; dúvida ⇒ uma pergunta; ideia nova ⇒ nada), no formato da engenharia reversa.
- [x] C7 (integrações) A linha do DEFINE fica onde? → tabela do `## Technical Context`, logo depois de `CONTEXTO de
      domínio`, como `| **Investigação** | <valor> | <nota> |`; o `DEFINE_TEMPLATE.md` ganha a linha.
- [x] C8 (UX) Há interface? → não: o que o aluno vê são mensagens das skills e de scripts. UX review ➖ por isso.
- [x] C9 (restrições) Quem roda a A11? → o agente, no projeto privado, **só de leitura**, depois do Build e antes da
      release, **com OK explícito do Roberto** para o acesso (é o banco de produção de outro projeto). Só contagens e a
      forma dos achados voltam. Sem o OK, a A11 fica pendente na ficha e a release sai `CONCERNS`.
- [x] C10 (edge cases) Documento solto quando a investigação conclui "nada a mudar"? → a skill **oferece** apagar;
      nunca apaga sem o sim. Integrado no AT-009 (texto).

### Governança

- [x] (governança) revisor fresco: REVISADO, 0 lacunas (1 já coberto, G05; 17 N.A.; 2 na 2ª camada, G14 e G16, levados
      às decisões de segurança abaixo). Relatório `sdd/reviews/GOVERNANCA_REVIEW_F34_SDD_INVESTIGAR.md`.

### Segurança

- [x] (segurança) S18 instrução escondida em conteúdo externo — aplicado (Roberto): AT-011.
- [x] (segurança) S20 agente com poder demais — aplicado (Roberto): AT-011 (usuário só de leitura ou consulta para o
      aluno rodar).
- [x] (governança 2ª camada) G16 segredo no documento — aplicado (Roberto): AT-002 recusa string de conexão com senha,
      `Bearer` e prefixos de chave.
- [x] (governança 2ª camada) G14 dado pessoal além de CPF, e-mail e telefone — aplicado como regra de texto (Roberto):
      AT-011 (só contagem ou formato); lint de nome e endereço recusado por falso positivo.

### Desempenho

- [x] (desempenho) N.A. — o Open não tem banco; as consultas da skill são contagens só de leitura no banco do aluno,
      com aviso antes de consulta pesada (Perfil de risco do BRAINSTORM).

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f34_sdd_investigar.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/investigacao-lint.sh && test -f $P/.agents/skills/sdd-investigar/SKILL.md && test ! -e $P/sdd/features/BRAINSTORM_F34_SDD_INVESTIGAR.md && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f34*.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_gerar_starter*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: AT-001 a AT-009 e AT-011 são classes de `tests/test_f34_sdd_investigar.py` (uma por AT, com fixtures dos dois
lados); AT-010 é a suíte inteira, o `test_gerar_starter`, o `check-versions.py` e o publish-gate.

---

## Out of Scope

- Trava no Verify Gate (D2).
- Revisor contestador na 1ª versão (D7; volta se a A11 falhar no achado 4 ou 6).
- Classe `prova_manual` (D8); 8ª pergunta separada (entrou na 4).
- Mudança na colheita da release para candidatos ao playbook ou ao `sdd/contexto`.
- A investigação abrir a frente sozinha.
- Mapear o sistema inteiro (cartógrafo, KB); desempenho do banco (`sdd-desempenho-banco`); SaaS de terceiros
  (engenharia reversa).
- Escrever em produção, criar dado de teste ou rodar gate contra produção.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 + python3 da biblioteca padrão; suíte do Windows (F16W) | lint em bash com núcleo python; nada de `mapfile`, `${x,,}` |
| Technical | Fonte das skills em `.agents/skills/`; cópias por `sdd-open.sh sync`; tabela de fases no `AGENTS.md.tmpl`; starter pela geração a partir da tag (F17) | nada de remendo no starter |
| Technical | Repositório público: do privado, só forma e contagens | fixtures inventadas; A11 anonimizada |
| Process | Build só depois do fim da F33 | **cumprido**: F33 encerrada na fila (`4239d6c`), `v2.33.1` com Release conferida, papel na `main` (`a96aa81`); branch rebaseada em 30/11 |
| Process | IDs `LM-nnn` do playbook podem colidir | a curadoria confere antes de gravar |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-investigar/` (nova) · `sdd/bin/investigacao-lint.sh` (+ núcleo python) · `sdd/templates/INVESTIGACAO_TEMPLATE.md` · `.agents/skills/sdd-new-session/scripts/copiar-docs.sh` · `sdd/bin/sdd-archive.py` · `sdd/bin/verify-gate.sh` · `sdd/bin/trilha.sh` · `sdd-brainstorm`, `sdd-define`, `sdd-build`, `sdd-release` (SKILL.md) · `sdd/templates/DEFINE_TEMPLATE.md` · `sdd/templates/fragments/RESUMO_ETAPA.md` · `AGENTS.md.tmpl` · `sdd/config.example.yaml` · `MANIFEST.txt` · docs · testes | Pacote do método |
| **KB Domains** | nenhum | O repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | Skill e scripts do método; nenhum prompt de produção (o texto da skill é instrução ao agente, não runtime) |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir`, 2026-11-30 |
| **Investigação** | N.A. — a feature cria a etapa; o comportamento atual que ela altera foi medido no ESCOPO §3 em `3a831c2` e reconferido no rebase sobre `4239d6c` | 2026-11-30 |
| **Governança** | GOVERNANCA_REVIEW_F34_SDD_INVESTIGAR.md · 0 aplicadas · 0 recusadas · 0 adiadas | revisor fresco, 2026-11-30; 0 lacunas, 2 na 2ª camada (G14, G16) |
| **Segurança** | 2 aplicados (S18, S20) · 0 recusados · 0 adiados; + G14, G16 da governança aplicados | 2026-11-30 |
| **Desempenho** | N.A. — sem banco no Open; a skill só conta, só de leitura, no banco do aluno | 2026-11-30 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | `git diff --name-only <commit> HEAD -- <arquivo>` funciona igual no Git Bash do Windows | validade erra só no Windows | [ ] CI Windows |
| A-002 | O commit do cabeçalho existe no repositório da frente (o documento nasceu no checkout principal, mesmo histórico) | validade não decide ⇒ sai `2` com "commit desconhecido", nunca `0` | [x] mesmo repositório |
| A-003 | Regex de CPF (com e sem máscara), e-mail e telefone BR pega o que a `sdd-higiene-dado` pega, sem falso positivo em `arquivo:linha` e datas | lint reprova documento bom | [ ] fixtures |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Caso de origem medido |
| Users | 3 | Três papéis com dor |
| Goals | 3 | Priorizados |
| Success | 3 | Números e a prova A11 |
| Scope | 2 | Fatiamento fica para o Design (C1) |
| **Total** | **14/15** | |

---

## Open Questions

None — ready for Design. A A11 depende do OK do Roberto para o acesso só de leitura ao privado (C9), pedido antes de
rodá-la.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-11-30 | build-agent | A11 (1ª execução): a pergunta 4 perdeu 2 de 4 caminhos; por decisão do Roberto, ela vira varredura obrigatória (linha `Varredura:` na seção 4, AT-001) e a A11 é repetida |
| 1.1 | 2026-11-30 | define-agent | Revisão D2 do DESIGN: texto do aviso do gate, "passo 1 (Contexto)", `git add` sem commit no AT-005 |
| 1.0 | 2026-11-30 | define-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F34_SDD_INVESTIGAR.md` (UX review ➖: sem interface, C8)
