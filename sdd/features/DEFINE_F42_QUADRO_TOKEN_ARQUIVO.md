# DEFINE: F42 — Quadro publicado sem falha silenciosa

> O quadro de frentes publicado numa plataforma ficou velho por várias releases do próprio SDD Open sem ninguém notar:
> o slot `roadmap.publicar_cmd` não existia nas pastas das frentes, e o token, num `export` do perfil do terminal, não
> chega à sessão do agente e passa pela IA quando ela o grava. Esta frente põe o token num arquivo do usuário, gravado
> pela própria pessoa, que o `roadmap-publicar.sh` entrega só ao comando de envio, e faz toda falha de envio dizer o
> conserto. Pedido do Roberto, 03/12/2026, pipeline autônomo.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F42_QUADRO_TOKEN_ARQUIVO |
| **Date** | 2026-12-03 |
| **Author** | define-agent (pipeline autônomo; decisões delegadas pelo Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

`roadmap-publicar.sh` (F33S3) roda o comando do slot `roadmap.publicar_cmd`, e a doc manda guardar o token "numa
variável de ambiente que o comando lê" (`docs/pt-BR/fronts-queue.md` l.154-156, `sdd/config.example.yaml` l.195-200).
Isso falha de três jeitos:

1. **O token não chega.** Ele mora num `export` do perfil do terminal (`.zshrc`), que a sessão do agente nem sempre
   carrega: sessão aberta antes, app de janela, Windows. O `curl` sai sem senha e a plataforma recusa.
2. **O token passa pela IA.** No pedido que a plataforma entrega ao aluno, é a IA que grava o `export` no perfil:
   o valor entra na conversa. É o mesmo tipo de risco que o alerta W007 apontou e a F36S7 fechou.
3. **A falha não aparece.** Sem o slot, o script sai 11 (PULADO) e nenhuma skill diz nada. Com o slot e o comando
   falhando, sai uma linha genérica (`o comando saiu 22`). Com o SDD Open da pasta mais velho que a fila na padrão, o
   `roadmap.sh` reprova a fila e o aviso só diz "a fila não pôde ser lida".

No próprio SDD Open, que não versiona `sdd/config.yaml`, nenhuma pasta de frente tinha o slot: F38, F39 e F40 seguiram
"em andamento" no quadro publicado depois de encerradas, e a F41 não apareceu até o envio à mão.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno | usa o SDD Open com a fila e o quadro numa plataforma | o quadro fica velho sem aviso; a IA vê o token dele |
| Mantenedor do SDD Open | publica o próprio quadro | o slot some nas pastas de frente; o envio falha calado |
| Agente da sessão | roda a release, o handoff e a abertura de frente | não tem como entregar o token sem lê-lo |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Um comando que a pessoa roda num terminal dela grava o token num arquivo do usuário (`~/.config/sdd/quadro/<nome>`, pasta 700, arquivo 600), sem o valor aparecer na tela, no histórico nem na conversa |
| **MUST** | O `roadmap-publicar.sh` lê esse arquivo e entrega o token só ao comando de envio, por uma variável de ambiente dele (`SDD_QUADRO_TOKEN`), sem nunca imprimi-lo |
| **MUST** | Toda falha de envio diz a causa e o conserto em uma linha: token não guardado, arquivo com permissão aberta, comando recusado, fila ilegível ou SDD Open mais velho que a fila |
| **MUST** | O jeito antigo (token numa variável de ambiente que o comando lê) continua funcionando igual |
| **SHOULD** | O slot também pode vir do `git config` local (`sdd.quadro-publicar-cmd`, `sdd.quadro-token`), que vale para todas as pastas de frente do repositório e nunca é commitado |
| **SHOULD** | A release, o handoff e a abertura de frente mostram a linha do aviso no resumo final, não só no meio da saída |

---

## Success Criteria

- [ ] Em 0 dos casos de teste o valor do token aparece em stdout, stderr ou arquivo gerado pelos scripts
- [ ] 5 causas de falha distintas têm 5 mensagens distintas, cada uma com o conserto
- [ ] 0 regressões nos testes da F33S3 (`tests/test_f33s3_roadmap_quadro.py`) e na suíte inteira
- [ ] O arquivo do token nasce com permissão 600 e a pasta com 700 (fora do Windows)

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a pessoa roda `bash sdd/bin/quadro-token.sh guardar <nome>` num terminal (stdin é tty) e cola o token, the system **shall** gravar o valor em `${XDG_CONFIG_HOME:-$HOME/.config}/sdd/quadro/<nome>` com permissão 600 (pasta 700), sem eco do valor, e sair 0; `conferir <nome>` sai 0 com "guardado" e nunca imprime o valor | test |
| AT-002 | Unwanted | **If** o `guardar` roda sem tty (pelo agente), com nome fora de `[a-z0-9][a-z0-9-]{0,39}`, com valor vazio ou com espaço, ou com o arquivo ou a pasta sendo um link simbólico, **then** the system **shall** sair 64 (uso) ou 1 (valor inválido) sem gravar nada | test |
| AT-003 | Event-driven | **When** o slot `roadmap.publicar_token` (ou o `git config sdd.quadro-token`) tem um nome e o arquivo existe, the system **shall** rodar o comando do slot com `SDD_QUADRO_TOKEN` no ambiente dele, igual ao conteúdo do arquivo sem o fim de linha, e o valor não aparece na saída do `roadmap-publicar.sh` | test |
| AT-004 | Unwanted | **If** o nome está no slot e o arquivo não existe, **then** the system **shall** não rodar o comando, sair 20 e imprimir uma linha que manda rodar `bash sdd/bin/quadro-token.sh guardar <apelido>` num terminal da pessoa (o publicador não ecoa o nome do slot: revisão N2, rodada 5) | test |
| AT-005 | Unwanted | **If** o arquivo do token tem permissão de leitura para o grupo ou para outros (fora do Windows), **then** the system **shall** não rodar o comando, sair 20 e dizer `chmod 600 <pasta>/<apelido>` (sem ecoar o nome: revisão N2, rodada 5) | test |
| AT-006 | Event-driven | **When** o `sdd/config.yaml` não tem `roadmap.publicar_cmd`, the system **shall** usar o `git config --get sdd.quadro-publicar-cmd` do repositório, e o slot do arquivo vence quando os dois existem | test |
| AT-007 | Unwanted | **If** o `roadmap.sh quadro --json` sai 2 (fila que esta versão não lê), **then** the system **shall** sair 20 com uma linha que diz que a fila tem erro ou que o SDD Open desta pasta é mais velho que ela, com os dois consertos (`roadmap.sh lint`; atualizar o pacote) | test |
| AT-008 | Unwanted | **If** o comando sai ≠ 0, **then** the system **shall** dizer na linha de aviso o exit dele e, para os exits de recusa do `curl -f` (22), que a plataforma recusou o envio e o token pode estar errado ou vencido | test |
| AT-009 | Ubiquitous | The system **shall continue to** publicar como antes quando o slot só tem o comando e o token vem de variável de ambiente, com os mesmos exits (0, 11, 20, 64) e sem mostrar comando nem saída dele | test |
| AT-010 | Ubiquitous | The system **shall** ter nas skills `sdd-release`, `sdd-handoff` e `sdd-new-session` (e nas trocas do starter) a regra de repetir a linha de aviso do exit 20 no resumo final, e a doc (`fronts-queue.md` EN e PT, `config.example.yaml`, `cli-conventions.md`) descrever o arquivo do token, o `quadro-token.sh` e o `git config` | test |

N.A. considerados: **While** — nenhum estado contínuo; **Where** — o Windows é a única variação e está nos AT-001 e
AT-005 (permissão não se confere lá; o arquivo fica no perfil do usuário).

---

## Clarifications

### Session 2026-12-03

- [x] (escopo) Onde o token mora? → arquivo do usuário, `~/.config/sdd/quadro/<nome>`, permissão 600, gravado pela
      própria pessoa; chaveiro do sistema e perfil do terminal ficaram de fora (Roberto, 03/12)
- [x] (integrações) Como o token chega ao comando? → variável `SDD_QUADRO_TOKEN` só no ambiente do processo do comando;
      o comando continua livre (o SDD Open não conhece plataforma) e passa a escrever `$SDD_QUADRO_TOKEN` (decisão
      autônoma, D2 de forma: o contrato do slot não muda)
- [x] (restrições) O `guardar` roda pelo agente? → não: sem tty sai 64, como o `guardar-chave.sh` da
      `sdd-configurar-revisores`; o valor nunca passa pela conversa (decisão autônoma, leitura mais segura)
- [x] (dados) Fim de linha do arquivo → removido na leitura (`\n` e `\r\n`), nada mais (decisão autônoma)
- [x] (edge cases) Permissão aberta → recusa com `chmod 600`, como o `ssh` faz com a chave (decisão autônoma, leitura
      mais segura); no Windows (Git Bash) a permissão não se confere
- [x] (integrações) SDD Open sem `sdd/config.yaml` versionado → `git config` local do repositório, que todas as
      worktrees enxergam, como o `sdd.editor` da `sdd-new-session` (decisão autônoma)
- [x] (terminologia) "nome do token" = um apelido do projeto na plataforma (`sdd-open`), não o valor
- [x] (sinal de conclusão) Pedido que a plataforma entrega ao aluno → fica para uma sessão no repositório da
      plataforma (Roberto, 03/12); esta frente só documenta o jeito novo

### Session 2026-12-03 (governança)

- [x] (governança) N.A. — sem dinheiro, tributo, folha nem dado pessoal; o token é credencial de envio do quadro

### Segurança

- [x] (segurança) gatilhos: segredo, chamada externa
- [x] (segurança) S11 aplicado → AT-001 a AT-005 e AT-009 (o token não passa pela conversa nem pela saída)
- [x] (segurança) S20 recusado: nenhum agente novo; o comando do slot já existia e continua sendo do projeto

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f42_quadro_token_arquivo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/quadro-token.sh && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f42_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f42_quadro_token_arquivo.py`. O tty do AT-001
vem de um pseudo-terminal (`pty`); o `HOME` e o `XDG_CONFIG_HOME` apontam para pasta temporária; o token de teste é
montado em pedaços (LM-020, LM-054) e o comando do slot é um script falso que grava num arquivo só se a variável
chegou igual (nunca o valor). O AT-009 é guardado também pela suíte da F33S3.

**Baseline vermelho:** antes do Build, `tests/test_f42_quadro_token_arquivo.py` e `sdd/bin/quadro-token.sh` não
existem e o `cmd` sai ≠ 0 no primeiro termo.

---

## Out of Scope

- O pedido que a plataforma entrega ao aluno (repositório da plataforma; pendência registrada)
- Chaveiro do sistema (Keychain, Credential Manager)
- O modo web e o starter sem terminal (a pessoa sem terminal não grava o arquivo; fica como hoje)
- Mudar o formato do `quadro --json` ou o teto de 60 s
- Publicar o quadro de outro jeito que não o comando do slot

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Segredo | Token de teste nunca literal no repositório nem inteiro em saída ou evidência (LM-020, LM-054) | montado em pedaços no teste |
| Compatibilidade | Exits e mensagens de sucesso do `roadmap-publicar.sh` não mudam para quem usa variável de ambiente | AT-009 |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8 (LM-014, LM-015) | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/` e `sdd/bin/`; `bin/sdd-open.sh sync` replica | Design lista o raio |
| Versão | versões novas de `sdd-release`, `sdd-handoff` e `sdd-new-session`; versão nova do Open; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/quadro-token.sh` (novo); `sdd/bin/roadmap-publicar.sh`; `.agents/skills/sdd-release`, `sdd-handoff`, `sdd-new-session` (SKILL.md); `scripts/starter/trocas/`; `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md`, `docs/cli-conventions.md`; `sdd/config.example.yaml`; `tests/test_f42_quadro_token_arquivo.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente, não prompt de runtime; nenhum script chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` = PULAR |
| **Investigação** | pulada — o comportamento que muda está citado com arquivo e linha (o `roadmap-publicar.sh` inteiro foi lido; doc l.143-156; config l.195-202) e os chamadores foram listados por busca (3 skills, 2 trocas do starter, `WORKFLOW_CONTRACTS.yaml`) | — |
| **Governança** | N.A. — sem dinheiro, tributo, folha nem dado pessoal | 2026-12-03 |
| **Segurança** | 1 aplicado (S11) · 1 recusado (S20) · 0 adiados | 2026-12-03 — gatilhos segredo, chamada externa |
| **Desempenho** | N.A. — sem banco | 2026-12-03 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O `curl -f` sai 22 quando a plataforma responde 4xx | a dica de token errado não aparece; a linha genérica continua com o exit | [ ] |
| A-002 | O Git Bash do Windows tem `HOME` e cria arquivo no perfil do usuário | o `guardar` falha no Windows; o jeito antigo segue | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | 3 falhas com linha e caso real |
| Users | 3 | três personas |
| Goals | 3 | MUST fechados, fora de escopo explícito |
| Success | 3 | contagens e zeros verificáveis |
| Scope | 2 | o pedido da plataforma fica para outra sessão |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-03 | release-agent | AT-004 e AT-005: o publicador diz `<apelido>` em vez do nome do slot (revisão N2, rodada 5) |
| 1.0 | 2026-12-03 | define-agent | AT-001 a AT-010 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F42_QUADRO_TOKEN_ARQUIVO.md`. UX review pulado: sem interface (script
de terminal e texto de skill).
