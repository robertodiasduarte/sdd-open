# DEFINE: F36 S6 — Rodada semanal do app publicado, com aviso só quando piora

> Um script novo, `sdd/bin/seguranca-semanal.sh`, roda a conferência do app publicado, decide por regra fixa se o app
> piorou em relação ao último relatório versionado e, se piorou, escreve o texto de uma issue curta e sem nomes. Um
> modelo de Action do GitHub (`sdd/templates/workflows/seguranca-semanal.yml`) chama o script toda semana, só com
> permissão de ler o código e abrir issue; o mesmo script instala o modelo no projeto, sem nunca sobrescrever.
> Decisões em `sdd/features/BRAINSTORM_F36S6_SEGURANCA_APP_CONTINUO.md`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S6_SEGURANCA_APP_CONTINUO |
| **Date** | 2026-12-03 |
| **Author** | define-agent (com Roberto; pipeline autônomo pedido em 2026-12-03) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A conferência do app publicado (`seguranca-app.sh`) só roda quando alguém publica. Um projeto parado nunca é conferido
de novo: se o host muda um cabeçalho, ou uma tabela fica legível por uma mudança feita no painel, ninguém fica sabendo
até a próxima publicação. Não há rodada agendada, nem aviso, nem forma de comparar o app de hoje com o último relatório
publicado sem que alguém rode o script à mão.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno do SDD com app publicado e projeto no GitHub | não é técnico; publica de vez em quando | não sabe quando o app piora entre uma publicação e outra |
| Quem mantém o SDD Open | entrega o modelo para todos os projetos | precisa de um modelo que funcione sem ajuste, com permissão mínima e testável fora do GitHub |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `seguranca-semanal.sh rodada` roda o `seguranca-app.sh` com o relatório numa pasta fora de `sdd/reports` e decide "piorou?" por regra fixa: nota pior que a do relatório anterior **ou** pelo menos um achado **novo**; sem relatório anterior, piorou = pelo menos um achado; chave exposta = sempre aviso de incidente |
| **MUST** | Com aviso, o script grava o título e o corpo da issue: nota anterior, nota atual, achados novos contados por gravidade, o link da execução e uma marca escondida; nunca nome de tabela, função, bucket, rota, URL do app nem valor lido |
| **MUST** | Não repetir aviso: com uma issue aberta **pela própria Action** com a mesma marca, o script não pede outra |
| **MUST** | Sem URL no slot, a rodada sai "desligada", sem nenhum pedido ao app e sem erro; site fora do ar (inconclusivo) sai sem aviso e sem erro; só erro de verdade (config quebrado, catálogo ilegível) sai com erro |
| **MUST** | O que o `seguranca-app.sh` imprime no terminal (onde podem sair nomes de tabela) não vai para o registro da execução, que em repositório público qualquer um lê |
| **MUST** | O `seguranca-app.sh` passa a escrever uma linha legível por máquina com a nota do relatório anterior e os achados novos por gravidade, sem mudar nenhuma outra linha, saída ou pedido |
| **MUST** | O modelo de Action: só `contents: read` e `issues: write`; só `schedule` (semanal) e `workflow_dispatch`; peças de terceiros presas por SHA; nenhum `${{ }}` dentro de `run:`; relatório anexado à execução |
| **MUST** | `seguranca-semanal.sh instalar` copia o modelo para `.github/workflows/seguranca-semanal.yml` do projeto e nunca sobrescreve um arquivo que já exista |
| **SHOULD** | Em repositório público, o relatório ganha a linha de aviso de que é visível a todos |
| **SHOULD** | A `sdd-seguranca` (modo app publicado) e a `sdd-release` oferecem a instalação numa linha, com OK, quando a URL está no slot e o arquivo falta; a documentação explica a rodada para o aluno |

---

## Success Criteria

- [ ] Regra "piorou?": **6 de 6** casos com o desfecho certo (nota caiu, achado novo, igual ou melhor, chave exposta,
      sem relatório anterior, site fora do ar), mais "desligada" sem **nenhum** pedido ao app.
- [ ] Texto da issue, com uma fixture que tem nome de tabela, de função, de bucket, a URL e uma chave secreta exposta:
      **0** ocorrências desses nomes e do valor da chave no título, no corpo e na saída do script (a chave, também no
      relatório anexado).
- [ ] Issue aberta igual: **0** pedidos de issue nova; issue igual aberta por outra conta: **1** pedido (não conta).
- [ ] Modelo de Action: **2** permissões, **2** gatilhos, **100%** das linhas `uses:` presas por SHA de 40 caracteres,
      **0** `${{` dentro de `run:`.
- [ ] Nas fixtures da F36 e da S5, **0** diferenças nas saídas, no número de pedidos e na linha do `--ficha` do
      `seguranca-app.sh`, além da linha nova.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a rodada termina com nota e há relatório anterior da mesma URL, the system **shall** sair 10 (AVISO) se a nota atual é pior que a anterior na escada A+ > A > B > C > D > F (o "(parcial)" não conta) ou se há pelo menos um achado **novo** na comparação; senão, **shall** sair 0 (SEM AVISO); "sem comparação" e limpeza nunca contam como novo | test |
| AT-002 | Unwanted | **If** não há relatório anterior válido da mesma URL, **then** the system **shall** sair 10 com o título de "primeira rodada" quando houver pelo menos um achado, e 0 sem achado; **If** o resultado é CHAVE EXPOSTA, **then** the system **shall** sair 10 com o título de incidente, mesmo sem nada novo | test |
| AT-003 | Unwanted | **If** o slot `security.app_url` está vazio, **then** the system **shall** sair 0 com "desligada" sem nenhum pedido ao app; **If** a conferência sai 3 (INCONCLUSIVO), **then** the system **shall** sair 0 sem aviso, dizendo "inconclusivo"; **If** a conferência sai 64 com o slot preenchido, ou o `seguranca-app.sh` não existe, **then** the system **shall** sair 64 (ERRO) com o motivo | test |
| AT-004 | Event-driven | **When** sai 10, the system **shall** gravar o título e o corpo da issue com: a nota anterior (ou "primeira rodada"), a nota atual, os achados novos contados por gravidade (alta, média, baixa), o link da execução (só se casar com `https://github.com/<dono>/<repo>/actions/runs/<n>`) e a marca `<!-- sdd-seguranca-semanal:<16 hex> -->`, calculada do resultado, da nota e dos ids de achado; título, corpo e saída do script **shall** não conter nome de tabela, função, bucket, rota, a URL do app nem valor lido (nem o valor de uma chave achada, no resultado CHAVE EXPOSTA, também fora do relatório anexado), e o que o `seguranca-app.sh` imprime **shall** não ser repassado | test |
| AT-005 | Unwanted | **If** a lista de issues abertas (JSON do `gh issue list`) traz uma issue com a mesma marca, aberta pela conta da Action (`github-actions[bot]` / `app/github-actions`), **then** the system **shall** sair 0 sem pedir issue nova, dizendo o número dela; issue com a marca aberta por outra conta, JSON ilegível ou maior que 1 MiB **shall** não contar (JSON ilegível: aviso numa linha, segue como sem issue) — S17 | test |
| AT-006 | Where | **Where** a rodada recebe `--publico`, the system **shall** acrescentar ao relatório a linha "Este relatório é visível a qualquer pessoa: o repositório é público."; sem a opção, nenhuma linha muda | test |
| AT-007 | Ubiquitous | The modelo `sdd/templates/workflows/seguranca-semanal.yml` **shall** ter só `permissions: contents: read, issues: write`; só os gatilhos `schedule` (uma vez por semana) e `workflow_dispatch`; toda linha `uses:` presa por SHA de 40 caracteres; nenhum `${{` dentro de um `run:` (valores do evento só por `env:`); o relatório anexado à execução; e chamar `bash sdd/bin/seguranca-semanal.sh rodada`, saindo verde quando o script não existe no projeto — S16, S19, S20 | test |
| AT-008 | Event-driven | **When** roda `seguranca-semanal.sh instalar`, the system **shall** copiar o modelo para `.github/workflows/seguranca-semanal.yml` e sair 0 (INSTALADO); **If** o arquivo já existe (igual ou diferente) ou é um atalho, **then** the system **shall** sair 10 (NADA A FAZER) sem tocar nele; **If** a pasta não é um projeto git, **then** the system **shall** sair 64 | test |
| AT-009 | shall continue to | The `seguranca-app.sh` **shall continue to** sair com os mesmos códigos, fazer os mesmos pedidos e dar a mesma linha no `--ficha` nas fixtures da F36 e da S5; a única linha nova do relatório é `comparacao: v1 · anterior=… · nota-anterior=… · novos=… · novos-gravidade=alta:N,media:N,baixa:N`, com `anterior=-` e `nota-anterior=-` quando não há anterior, e então todo achado conta como novo | test |
| AT-010 | Ubiquitous | A `sdd-seguranca` (modo app publicado) e a `sdd-release` (`references/seguranca.md`) **shall** oferecer a instalação numa linha, com OK, quando a URL está no slot e o arquivo falta; `docs/security.md` e `docs/pt-BR/security.md` **shall** explicar a rodada, o aviso e o limite dos 60 dias dos repositórios públicos; o glossário `como-falar.md` explica "rodada semanal" e "issue"; o `MANIFEST.txt` e o pacote incluem o script e o modelo; as versões sobem | test (texto) |

**Padrões considerados:** If/Then em AT-002, AT-003, AT-005 e AT-008 · While: N.A. (nenhum estado contínuo além do
"repositório público", que é opção, coberto pelo Where) · Where em AT-006 (`--publico`) · shall continue to em AT-009.

**Saídas:** `rodada`: 0 SEM AVISO (inclui DESLIGADA e INCONCLUSIVO) · 10 AVISO · 64 ERRO. `instalar`: 0 INSTALADO ·
10 NADA A FAZER · 64 ERRO DE USO.

---

## Clarifications

### Session 2026-12-03

- [x] (escopo) Como o aluno fica sabendo? → issue só quando piora (Roberto; AT-001, AT-004)
- [x] (integrações) Onde roda? → Action do GitHub semanal + "rodar agora" (Roberto; AT-007)
- [x] (escopo) S07 ativo e consultas a terceiros? → fora (Roberto; Out of Scope)
- [x] (dados) Base da comparação → o último relatório versionado da mesma URL, que a comparação da S5 já acha (Roberto, abordagem A; AT-001)
- [x] (edge cases) Sem URL, site fora do ar, sem relatório anterior → desligada; inconclusivo sem aviso; primeira rodada avisa uma vez se houver achado (Roberto, bloco 1; AT-002, AT-003)
- [x] (integrações) **Correção do brainstorm (decisão 9 e C4):** o `sdd-starter` é o pacote de skills para agentes, não o molde dos projetos dos alunos (`scripts/gerar-starter.py`: só skills, README, scripts e os workflows do próprio repositório do starter). O modelo de Action chega aos projetos só pelo `instalar`, oferecido com OK; o que o Roberto confirmou ("o aluno não escreve o arquivo") continua valendo (define-agent; AT-008, AT-010)
- [x] (restrições) Como a rodada sabe a nota anterior? → o `seguranca-app.sh` escreve a linha `comparacao:` com ela (a S5 lia só ids); o script semanal lê só as linhas de máquina do relatório novo (define-agent; AT-009)
- [x] (edge cases) Issue que o aluno fechou sem consertar → na semana seguinte, sem issue aberta igual, o aviso volta: o app continua pior que o publicado (define-agent; AT-005)
- [x] (restrições) Limite do GitHub: em repositório público, agendamentos são desligados depois de 60 dias sem atividade no repositório (o GitHub manda e-mail antes); a documentação diz isso e como religar (define-agent; AT-010)

### Session 2026-12-03 (governança)

- [x] (governança) REVISADO por revisor fresco: tema dado pessoal (o que a sonda lê do app pode ir a issue, registro e relatório públicos), 0 lacunas; G16 na 2ª camada aplicado no AT-004 (fixture com chave exposta)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S17 aplicado → AT-005 (em repositório público qualquer pessoa abre issue: só conta a issue da conta da Action; JSON ilegível ou enorme não conta)
- [x] (segurança) S12 aplicado → AT-004 (o corpo da issue, que o GitHub mostra como página, só tem texto fixo, números, notas da escada e o link validado por expressão; nada copiado do app nem do relatório anterior)
- [x] (segurança) S16 aplicado → AT-007 (nenhum `${{` dentro de `run:`: valores do evento só por `env:`, para um título de issue ou nome de branch não virar comando)
- [x] (segurança) S19 aplicado → AT-007 (toda peça de terceiros presa por SHA de 40 caracteres, como no `release.yml` do Open)
- [x] (segurança) S20 aplicado → AT-007 (o token da Action só lê o código e abre issue; `persist-credentials: false` no checkout)
- [x] (segurança) S07 recusado: o teste ativo do limite de tentativas ficou fora por decisão do brainstorm (a rodada só lê); o passo à mão continua no relatório

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f36s6_continuo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P" && test -f "$P/sdd/bin/seguranca-semanal.sh" && test -f "$P/sdd/templates/workflows/seguranca-semanal.yml" && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f36s6_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f36s6_continuo.py`. AT-001 a AT-006 usam o
servidor local e as fixtures de `sdd/fixtures/seguranca-app/` num projeto temporário com um relatório anterior
versionado (git init); o JSON das issues abertas é fixture inventada. AT-007 lê o modelo como texto. AT-008 roda o
instalador em projeto temporário. AT-009 compara saídas e pedidos com os da versão de antes. AT-010 é teste de texto.
A suíte inteira guarda a F36, a S3, a S4 e a S5.

**Baseline vermelho:** antes do Build, `tests/test_f36s6_continuo.py` não existe e o `cmd` sai ≠ 0 no primeiro termo;
cada AT é rodado contra a árvore de `origin/main` e tem de falhar (o script e o modelo não existem; AT-009 falha pela
linha `comparacao:`; o lado "continua" dele passa nos dois).

**C6 (execução real no GitHub):** fora do gate desta frente, por decisão do brainstorm (criar repositório é ação para
fora); vai para `Falta` na ficha.

---

## Out of Scope

- S07 ativo; consultas a terceiros (OSV, observatório, DNS); frequência configurável por projeto; fechar a issue
  sozinho; aviso por outro canal; GitLab e outros.
- Workflow no `sdd-starter` (correção nas Clarifications).
- Repositório de teste no GitHub e execução real nesta frente (C6).
- Mudar a escada da nota, as sondas ou a comparação da S5 (só a linha nova).

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Fixtures inventadas, endereço só em domínio reservado (`.invalid`, `example.com`); nada do projeto privado | fixtures e textos |
| Segredo | Segredo de teste montado em tempo de execução, nunca literal nem impresso; caminho da pasta pessoal mascarado nos logs de evidência | testes e GATE.log |
| Technical | bash 3.2, Python 3.9 stdlib (`python3 -I -B`), Windows pelo Git Bash para o script; a Action roda em `ubuntu-latest` | sem dependência nova |
| Technical | A decisão "piorou?" e o texto da issue saem do script, por regra fixa; o agente não decide | AT-001 a AT-005 |
| Permissão | A Action nunca grava no repositório: `contents: read`, `issues: write` | AT-007 |
| Contrato | Saídas, pedidos, `--ficha` e linhas de hoje do `seguranca-app.sh` iguais | AT-009 |
| Release | Suíte inteira também no piso local (PATH com `python3` que faz exec de `/usr/bin/python3`, `SDD_TEST_BASH=/bin/bash`, `/usr/bin/python3 -B`) antes do envio | lição da S4 |
| Versão | `seguranca-app.sh` 1.4.0, `seguranca-semanal.sh` 1.0.0, `sdd-seguranca` e `sdd-release` sobem; `check-versions.py` no gate | Design confirma os números |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-semanal.sh` (novo); `sdd/templates/workflows/seguranca-semanal.yml` (novo); `sdd/bin/seguranca-app.sh` (linha `comparacao:`); `.agents/skills/sdd-seguranca/` (SKILL.md, `references/como-falar.md`); `.agents/skills/sdd-release/references/seguranca.md`; `docs/security.md`, `docs/pt-BR/security.md`; `MANIFEST.txt`; `tests/test_f36s6_continuo.py` | abordagem A do brainstorm |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | Modelo de GitHub Actions (não usado pelo próprio Open) | AT-007 |
| **LLM Prompts** | false | nenhum prompt de runtime; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | pulada — o que muda no que existe é uma linha nova no relatório do `seguranca-app.sh`, ao lado da comparação da S5, lida inteira neste Define (linhas 1195–1405); os contratos que ficam estão no AT-009 | — |
| **Governança** | GOVERNANCA_REVIEW_F36S6_SEGURANCA_APP_CONTINUO.md · 0 aplicadas · 0 recusadas · 0 adiadas (G16, 2ª camada, aplicado no AT-004) | 2026-12-03 |
| **Segurança** | 5 aplicados (S17, S12, S16, S19, S20) · 1 recusado (S07) · 0 adiados | 2026-12-03 — gatilho dado-de-terceiros (issues abertas por qualquer pessoa no repositório público; relatório anterior) |
| **Desempenho** | N.A. — sem banco | 2026-12-03 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | `gh issue list --json author` devolve `author.login` = `app/github-actions` (ou `github-actions[bot]`) para issue aberta com o `GITHUB_TOKEN` | o filtro de autor recusa a própria issue e o aviso se repete; o Design confere na documentação do `gh` e aceita as duas formas | [ ] |
| A-002 | O `gh` está instalado no `ubuntu-latest` e usa `GH_TOKEN` | o passo da issue falha; o Design confere | [ ] |
| A-003 | Na Action, o checkout traz os `sdd/reports/evidence/*/APP_PUBLICADO.md` versionados, então a comparação da S5 acha a base sozinha | sem base, toda rodada vira "primeira rodada"; o Design confere se `sdd/reports` é versionado nos projetos | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | lido no código e no escopo da F36 |
| Users | 3 | aluno e mantenedor |
| Goals | 3 | MUST/SHOULD fechados, YAGNI registrado |
| Success | 3 | contagens verificáveis com fixtures |
| Scope | 2 | C6 fica fora do gate; A-001 a A-003 no Design |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design (Governança pelo passo 11).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-03 | build-agent | rodada 1 do código (R3@codex): sem anterior, a linha `comparacao:` lista todo achado como novo, para a issue de primeira rodada trazer as contagens (AT-009) |
| 1.0 | 2026-12-03 | define-agent | AT-001 a AT-010; correção do brainstorm (starter); G16 da governança no AT-004; S17, S12, S16, S19, S20 nos AT-004, AT-005 e AT-007 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F36S6_SEGURANCA_APP_CONTINUO.md`. UX review pulado: a feature não tem
interface (script de terminal, modelo de workflow e texto de issue em Markdown).
