# DEFINE: Segurança da plataforma (Vercel e Cloudflare) no SDD Open (F63)

> Quem publica na Vercel ou na Cloudflare mede e sobe a segurança da conta com uma skill do próprio método, só de
> leitura, provada sobre um time e uma zona fictícios.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SEGURANCA_PLATAFORMA |
| **Date** | 2026-12-13 |
| **Author** | Roberto Dias Duarte (define-agent) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Código** | F63.1 |

---

## Problem Statement

O SDD Open dá a nota de segurança do **app** (`sdd-seguranca`), mas não tem como medir a segurança da **plataforma**
onde o app roda (proteção de pré-visualização, firewall, variáveis, token, zona da Cloudflare). A skill que faz isso
existe só no repositório privado da RDD, provada com fixtures da conta real, que não podem ir para um repositório
público.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem publica o app na Vercel, a zona na Cloudflare ou os dois | usa o SDD Open num projeto próprio | não sabe que configuração da conta falta nem em que ordem ligar, e a `sdd-release` não lembra de medir |
| Roberto (mantenedor) | publica o SDD Open, repositório público | precisa provar a skill sem nenhum dado da conta da RDD e com um gabarito que ele mesmo confere |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Skill `sdd-seguranca-plataforma` em `.agents/skills/`, portada da RDD (código, catálogos e references), com o nome, a abertura e o público do Open (quem já publica; não o iniciante), sem `agents/openai.yaml`. |
| **MUST** | Provas portadas para fixtures fictícias: time `time-exemplo` com `app-interno`, `portal-cliente` e `site-publico`, e zona `escritorio-modelo.example`; as 4 notas batem com a tabela calculada à mão e conferida pelo Roberto. |
| **MUST** | Nenhum dado da conta da RDD no repositório: nomes, ids, IPs e e-mails das fixtures são fictícios e verificáveis por regra. |
| **MUST** | A skill continua só de leitura: lista fechada de comandos e rotas, token com escrita recusado, valor de segredo nunca na saída. |
| **MUST** | A `sdd-release` grava em `## Falta` uma linha "nota da plataforma", sem rede, sem token e sem bloquear. |
| **MUST** | A skill entra no pacote como as outras: `MANIFEST.txt`, contagem de skills, READMEs, guia do aluno, cópias geradas pelo `sync`. |
| **SHOULD** | A `sdd-seguranca` aponta para a skill nova quando a pergunta é sobre Vercel ou Cloudflare; a `sdd-checar-ambiente` avisa quando falta Node ≥ 20. |
| **SHOULD** | AC-08 com a ressalva do plano do GitHub nos dois catálogos. |

---

## Success Criteria

- [ ] 100% das provas portadas passam com Node ≥ 20 sobre as fixtures fictícias, em no máximo 60 s no Mac de desenvolvimento.
- [ ] 4 de 4 notas fictícias (3 projetos + 1 zona) iguais às da tabela feita à mão, com cobertura e pontos.
- [ ] 0 nomes de host fora de `.example`, 0 IPs fora das faixas de documentação e 0 e-mails fora de `example.*` nas fixtures e nos testes novos.
- [ ] 0 ocorrências da lista privada de identificadores da RDD (arquivo fora do repositório) em todo o repositório, quando a lista está disponível.
- [ ] `seguranca-skill.py` sobre a skill nova sai 0 ou 1, nunca 2.
- [ ] As suítes existentes passam sem afrouxar asserção; `publish-gate.sh` e `sync --check` saem 0.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Ubiquitous | The SDD Open **shall** trazer `.agents/skills/sdd-seguranca-plataforma/` com `SKILL.md` (frontmatter com `name`, `metadata.version` e `compatibility` que declara Node ≥ 20), `references/` com os 2 catálogos, o roteiro e o guia do token, e `scripts/` com o diagnóstico; sem `agents/openai.yaml`; o `skill-lint.py --conversa`, o `check-versions.py`, o `MANIFEST.txt`, a contagem de skills (27), os 2 READMEs e o guia do aluno **shall** reconhecê-la, e o `sync --check` **shall** sair 0. | test |
| AT-002 | Event-driven | **When** o diagnóstico da Vercel roda sobre os 3 projetos do `time-exemplo` (cada um com o seu tipo de app), the skill **shall** dar a nota, a cobertura e os pontos da tabela do gabarito fictício, e o 1º passo do roteiro indicado nela. | test |
| AT-003 | Event-driven | **When** o diagnóstico da Cloudflare roda sobre `escritorio-modelo.example`, sozinho e junto com um projeto da Vercel (`--plataforma vercel,cloudflare`), the skill **shall** dar a nota, a cobertura e o 1º passo da tabela do gabarito, uma nota por plataforma, a menor primeiro. | test |
| AT-004 | Ubiquitous | The skill **shall continue to** cumprir os comportamentos provados na RDD, agora sobre as fixtures fictícias: lista fechada de comandos da Vercel CLI e de rotas GET da Cloudflare, `--anterior` com o que mudou, teto 5 com essencial pendente, respostas `sim/nao/nao_sei/nao_se_aplica`, fichas por `--ficha`, texto lido da conta sempre entre `‹dado›` e `‹/dado›` (nunca tratado como ordem), códigos de saída 0/1/2/3/4/64. | test |
| AT-005 | Unwanted | **If** o token da Cloudflare tem permissão de escrita, está inativo ou não vê a zona, **then** the skill **shall** sair 4 sem ler a configuração da zona; o token **shall** chegar só pela variável `SEGURANCA_CF_TOKEN`, nunca por argumento de linha de comando (que fica no histórico do shell); **if** um valor de variável, o token, um IP ou um e-mail apareceria na saída, **then** the skill **shall** mascarar o valor ou sair 1 sem gravar nada. | test (negativo) |
| AT-006 | Unwanted | **If** uma fixture ou um teste da skill traz nome de host fora de `.example`, IPv4 fora de 192.0.2.0/24, 198.51.100.0/24 e 203.0.113.0/24, IPv6 fora de 2001:db8::/32, e-mail fora de `example.*`, id de time fora do formato fictício, ou uma string com formato de token que não seja a isca marcada como inventada, **then** the prova de higiene **shall** falhar e citar o arquivo; **where** a variável `PUBLISH_GATE_EXTRA_PATTERNS` (a mesma do `publish-gate.sh`) aponta para a lista privada de padrões, a prova **shall** também falhar se qualquer padrão dela casar em qualquer arquivo rastreado do repositório. | test (negativo) |
| AT-007 | Event-driven | **When** a `sdd-release` fecha a ficha de um projeto que tem sinal de Vercel ou Cloudflare (pasta `.vercel/`, `vercel.json`, `wrangler.*` ou um relatório da skill), the `seguranca-plataforma-ficha` **shall** imprimir uma linha "nota da plataforma" por plataforma, com a nota e a data do último relatório ou "nunca medida", e o comando `/sdd-seguranca-plataforma`; com o relatório vencido (`refazer_ate` no passado), **shall** dizer "vencida"; sem sinal, **shall** não imprimir nada; sempre sem rede e com exit 0. | test |
| AT-008 | Unwanted | **If** o relatório da skill está ilegível, num formato que não é o desta skill ou é uma pasta, **then** the `seguranca-plataforma-ficha` **shall** imprimir a linha "relatório ilegível" com o caminho e sair 0, sem bloquear a release; **if** a chamada é errada, **then** **shall** sair 64. | test (negativo) |
| AT-009 | Optional feature | **Where** o Node está ausente ou abaixo de 20, the suíte **shall** pular as provas em Node com uma linha que diz quantas foram puladas e por quê, sem falhar; e a `sdd-checar-ambiente` **shall** avisar "Node ≥ 20 é necessário para a sdd-seguranca-plataforma" só quando a skill está instalada, sem bloquear. | test |
| AT-010 | Ubiquitous | The `sdd-seguranca` **shall** apontar para a `sdd-seguranca-plataforma` quando o assunto é a configuração da Vercel ou da Cloudflare; o AC-08 dos 2 catálogos **shall** dizer que o push protection em repositório privado depende do plano do GitHub; e o `seguranca-skill.py` sobre a skill nova **shall** sair 0 ou 1. As suítes existentes **shall continue to** passar sem afrouxar asserção. | test |

**Padrões considerados:** While — N.A.: a skill não tem modo de operação que mude a resposta (o tipo de app é argumento,
coberto pelo AT-002). If/Then — AT-005, AT-006 e AT-008. Where — AT-006 (lista privada) e AT-009 (Node).

---

## Clarifications

### Session 2026-12-13

- [x] (1-escopo) Forma, fluxo, Biblioteca, gabarito, fatias e abordagem → as 9 decisões do BRAINSTORM, tomadas pelo Roberto em 13/12/2026; integradas em Goals e Out of Scope.
- [x] (7-restrições) Gabarito conferido pelo Roberto antes do Build → decisão do Brainstorm (pergunta 4); a tabela sai no DESIGN e a conferência é a parada antes do Build.

### Decidi sozinho

- [x] (9-conclusão) Pipeline autônomo até a release, autorizado pelo Roberto em 2026-12-13 ("me pergunte somente questões críticas"); publicar continua pedindo OK, salvo release pré-autorizada com tudo verde.
- [x] (7-restrições) Sem `agents/openai.yaml` → o `doctor` avisa "skills do sdd-starter detectadas" quando acha esse arquivo numa `sdd-*` (bin/sdd-open.sh:1009-1017). Desfazer: incluir o arquivo e mudar a detecção do doctor.
- [x] (6-edge cases) Sinal de plataforma para a linha da ficha = `.vercel/`, `vercel.json`, `wrangler.*` ou relatório da skill; zona só na Cloudflare sem arquivo no projeto fica sem linha até o 1º relatório. Desfazer: acrescentar um slot `security.plataformas` no `sdd/config.yaml`.
- [x] (5-NFR) A higiene das fixtures é regra pública (`.example`, faixas de documentação); a lista dos nomes reais fica fora do repositório e só roda onde existe. Desfazer: não há; a lista no repositório público seria o próprio vazamento.
- [x] (1-escopo) As provas em Node ficam em `tests/seguranca_plataforma/` e entram no pacote (como todo `tests/`); por isso as fixtures também precisam ser fictícias por regra (AT-006).
- [x] (1-escopo) A skill não entra no `sdd-starter`: o gerador não leva `.mjs` (scripts/gerar-starter.py:42) e o público do starter é o iniciante.

### Governança

- [x] (governança) revisor fresco: 0 lacunas, 19 N.A., G16 na 2ª camada. Aplicado por decisão do Define: token só pela variável de ambiente (AT-005) e isca de token marcada na regra de higiene (AT-006). Recusado: registrar o uso do token (a skill não guarda nada do token, por princípio).

### Segurança

- [x] (segurança) gatilhos: credencial de terceiro (token da Cloudflare do próprio dono), leitura de conta externa
- [x] S11 (chave secreta no código) → aplicado: AT-005 (valor mascarado ou saída 1) e AT-006 (fixture sem dado real; a isca de token dos testes é inventada e marcada).
- [x] S18 (instrução escondida em conteúdo externo) → aplicado: AT-004 (texto lido da conta entre `‹dado›`, nunca ordem).
- [x] S20 (agente com poder demais) → aplicado: AT-004 (lista fechada de comandos e rotas, só leitura) e AT-005 (token com escrita recusado).
- [x] Item de rota pública, login, banco, upload e IA paga → N.A.: a skill roda na máquina do dono, sem servidor.

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f63_seguranca_plataforma.py && python3 -B -m unittest discover -s tests -p 'test_f63_seguranca_plataforma.py' && python3 -B -m unittest discover -s tests -p 'test_skill_lint.py' && python3 -B -m unittest discover -s tests -p 'test_conversa.py' && python3 -B -m unittest discover -s tests -p 'test_docs.py' && python3 -B -m unittest discover -s tests -p 'test_f36s4_auditar_skills.py' && python3 -B -m unittest discover -s tests -p 'test_f36_seguranca_app.py' && python3 -B -m unittest discover -s tests -p 'test_sdd_open.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001 a AT-010: `tests/test_f63_seguranca_plataforma.py` (novo), uma classe por AT; AT-002 a AT-005 rodam
  `node --test tests/seguranca_plataforma/` e conferem o resultado por AT; nasce vermelho contra `90da796`.
- AT-001 e AT-010 também pelas suítes existentes de lint, conversa, documentação e auditoria de skill.
- AT-007 e AT-008: o script da ficha roda contra projetos montados numa pasta temporária, sem rede.
- AT-009: o teste roda com um `PATH` sem `node` e com um `node` falso que diz v16.

---

## Out of Scope

- Ronda de segurança na `sdd-new-session` (S6) e Contas e chaves (S7, exceto a ressalva do AC-08): frentes próprias do Open, nessa ordem.
- VC-24 contar vulnerabilidades só do projeto (backlog da revisão da S1).
- Página S2 (fica na RDD) e ranking S5 (descartado).
- Cópia ou .zip na Biblioteca da RDD; mudanças no repositório da RDD (remover `skills-aluno/seguranca-plataforma/`), feitas numa sessão de lá depois do release.
- Levar a skill ao `sdd-starter`.
- Ligar a skill sozinha na release: a release só lembra; medir é a pedido.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Security | Repositório público: nenhum IP, e-mail, id de conta ou de zona, token ou nome DNS real, nem em documento | fixtures escritas do formato documentado das APIs, nunca por troca de nomes das reais |
| Security | Só leitura: a skill orienta e nunca aplica; leitura real de conta, se houver, só GET | o porte não mexe na lista fechada nem nas rotas, salvo para corrigir defeito |
| Technical | Node ≥ 20 só nesta skill; scripts de shell em bash 3.2; validadores em Python 3.9 stdlib | a linha da ficha é Python ou bash, nunca Node |
| Technical | Nome com prefixo `sdd-` | só `sdd-*` passa em init, sync, lint, assinatura e upgrade |
| Process | Skill nova nasce em `.agents/skills/`; cópias só por `sdd-open.sh sync` | nunca editar `.claude/skills` nem `.cursor/skills` à mão |
| Process | Folga do job do Mac (limite de 120 min) e do Windows (16 fatias de 45 min) | as provas em Node têm de caber em 60 s |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-seguranca-plataforma/`, `tests/seguranca_plataforma/`, `tests/test_f63_seguranca_plataforma.py`, `sdd/bin/seguranca-plataforma-ficha.py`, `.agents/skills/sdd-release/` (SKILL.md e `references/seguranca.md`), `.agents/skills/sdd-seguranca/SKILL.md`, `.agents/skills/sdd-checar-ambiente/`, `MANIFEST.txt`, `README.md`, `README.pt-BR.md`, `docs/pt-BR/guia-do-aluno.md`, testes com a contagem 26 | mapeado em 13/12 |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/` |
| **IaC Impact** | None | só leitura de conta |
| **LLM Prompts** | false | nenhum prompt em produção (0 sinais fortes, 0 fracos) |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | — |
| **Investigação** | N.A. — o porte não muda comportamento que já existe no Open; a fonte foi lida no Brainstorm (`origem/main` e7d51dad0 da RDD) | — |
| **Governança** | GOVERNANCA_REVIEW_SEGURANCA_PLATAFORMA.md · 0 aplicadas · 0 recusadas · 0 adiadas (G16 na 2ª camada: 2 pontos aplicados, 1 recusado) | 2026-12-13 |
| **Segurança** | 3 aplicados (S11, S18, S20) · 0 recusados · 0 adiados | 2026-12-13 |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration ou consulta | 2026-12-13 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Os runners do GitHub (ubuntu, macos, windows) têm Node ≥ 20 no PATH | as provas em Node seriam puladas no CI, e o gate só valeria na máquina local | [ ] conferir no Build pelo log do CI ou pela documentação das imagens |
| A-002 | O `seguranca-skill.py` não reprova o `fetch` só com GET da skill | a auditoria de skills (test_f36s4) ficaria vermelha | [ ] rodar no Build |
| A-003 | As 165 provas da RDD cabem em ≤ 60 s | o Windows estouraria a fatia | [ ] medir no Build |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | a skill existe; falta trazê-la sem dado real |
| Users | 3 | 2 públicos |
| Goals | 3 | MUST e SHOULD separados |
| Success | 3 | números em cada critério |
| Scope | 2 | o gabarito fictício só fecha no DESIGN, com a conferência do Roberto |
| **Total** | **14/15** | |

---

## Open Questions

Nenhuma bloqueante. A tabela do gabarito sai no DESIGN e é conferida pelo Roberto antes do Build.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-13 | define-agent | Versão inicial a partir do BRAINSTORM |
| 1.1 | 2026-12-13 | define-agent | Governança: token só por variável (AT-005) e isca marcada (AT-006); a lista privada do AT-006 reaproveita `PUBLISH_GATE_EXTRA_PATTERNS` |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SEGURANCA_PLATAFORMA.md` (sem interface visual; o texto da skill e a
linha da ficha passam pela revisão de UX do texto no Design: UX review pulada por não haver tela)
