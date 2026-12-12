# DEFINE: Frase da assinatura e comando verificar (F55, 2ª etapa)

> Ao começar uma frente, o aluno vê se a assinatura do SDD Open foi conferida no projeto dele e o comando para conferir a integridade quando quiser.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_VERIFICAR |
| **Date** | 2026-12-12 |
| **Author** | Roberto Dias Duarte (define-agent) |
| **Status** | Ready for UX Review |
| **Clarity Score** | 15/15 |
| **Entrada** | `sdd/features/BRAINSTORM_ASSINATURA_VERIFICAR.md` |

---

## Problem Statement

A 1ª etapa da F55 (v2.47.1) passou a conferir a assinatura no `init` e no `upgrade` e a gravar a linha `assinatura:` no registro `sdd/open-instalado.txt`, mas o aluno nunca vê esse resultado depois da instalação, e quem já está na última versão não tem como conferir: o `upgrade` sai em EM DIA antes de qualquer conferência. Também não há como checar, quando quiser, se as skills e os scripts do projeto ainda são os publicados.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que instalou pelo guia | começa frentes com `/sdd-brainstorm` ou `/sdd-define` | não sabe que a conferência existe nem se ela passou |
| Aluno com `assinatura: não conferida` ou sem a linha | instalou sem `gh`, pela `main` ou antes da v2.47.1 | o aviso não aparece em lugar nenhum, e o `upgrade` em dia não resolve |
| Roberto (quem publica) | mantém as skills e o `sdd-open.sh` | precisa de um jeito de o aluno provar a origem sem prometer que a skill é segura |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O `init` e o `upgrade` gravam no registro uma linha nova, logo abaixo de `assinatura:`, com o tipo (instalação ou atualização) e a data; todo leitor do registro continua a funcionar. |
| **MUST** | Um script do projeto em `sdd/bin/` lê o registro e imprime a frase: 🔏 (conferida, com o tipo, a versão e a data) só no começo da frente; ⚠️ (não conferida) em todas as fases. Nunca escreve, nunca usa a rede, nunca bloqueia quem chama. |
| **MUST** | O comando da frase é `bash ~/sdd-open/bin/sdd-open.sh verificar` quando esse arquivo existe; senão, o caminho é trocado por "a pasta onde você baixou o SDD Open". |
| **MUST** | Subcomando `verificar` no `sdd-open.sh`: baixa e confere o pacote publicado da versão do registro e compara com ele tudo o que o registro cobre; tudo igual ⇒ regrava só `assinatura: conferida` e a linha da data (tipo "verificação"); diferença ⇒ lista e não escreve. |
| **MUST** | As 6 skills de fase (`sdd-brainstorm`, `sdd-define`, `sdd-ux-review`, `sdd-design`, `sdd-build`, `sdd-release`) chamam o script ao começar, se ele existir no projeto. |
| **MUST** | Nenhum texto novo promete que a skill é segura; o texto do aluno passa pela `/sdd-ux-review`. |
| **SHOULD** | O README (pt-BR e inglês), o guia do aluno e a ajuda do `sdd-open.sh` citam o `verificar`. |

---

## Success Criteria

- [ ] Nos 4 estados do registro (conferida com a linha nova · conferida sem ela · não conferida · sem registro), a frase sai certa nas 6 fases: 24 combinações no teste, 0 divergências.
- [ ] Em 100% das execuções do `verificar` que não terminam em "tudo igual", o registro sai byte a byte igual ao de antes.
- [ ] Depois de um `verificar` com tudo igual, as linhas de impressão do registro são byte a byte as de antes, e a frase muda de ⚠️ para 🔏.
- [ ] A frase cabe numa linha de até 160 caracteres com o comando pronto.
- [ ] Na 1ª versão publicada depois desta frente, um projeto novo instalado pelo guia mostra 🔏 com "instalação" e o `verificar` responde tudo igual (conferido à mão depois da publicação).
- [ ] A `/sdd-ux-review` termina sem achado bloqueante aberto.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o `init` (1ª instalação) ou o `upgrade` grava o registro, the `sdd-open.sh` **shall** gravar, logo abaixo da linha `assinatura:`, uma linha com o tipo ("instalação" ou "atualização") e a data do dia, e `registro_versao`, `registro_impressoes` e `sdd/bin/versao-nova.sh` (que esta frente não muda) e o `upgrade` seguinte **shall** ler esse registro como liam o de antes. | test |
| AT-002 | Event-driven | **When** o script da frase roda no começo da frente (no `/sdd-brainstorm`, ou no `/sdd-define` quando a frente não tem BRAINSTORM) e o registro tem `assinatura: conferida`, the script **shall** imprimir uma linha 🔏 com "Assinatura RDD conferida", o tipo, a versão e a data do registro, e o comando do `verificar`; com o registro sem a linha da data, a mesma frase sem tipo nem data; nas outras fases, nada; valor do registro fora do formato (versão `vX.Y.Z`, data `AAAA-MM-DD`, tipo de uma lista fixa) não é repetido. | test |
| AT-003 | State-driven | **While** o registro não tem `assinatura: conferida` (não conferida, sem a linha, ou sem registro), the script da frase **shall** imprimir a linha ⚠️ "Assinatura RDD não conferida" com o comando do `verificar` em todas as fases. | test |
| AT-004 | Optional feature | **Where** existe `~/sdd-open/bin/sdd-open.sh`, the script da frase **shall** mostrar o comando `bash ~/sdd-open/bin/sdd-open.sh verificar`; onde não existe, o comando com o caminho trocado por "a pasta onde você baixou o SDD Open". | test |
| AT-005 | Event-driven | **When** o `verificar` roda num projeto e a assinatura do pacote publicado da versão do registro confere e todo arquivo coberto pelo registro é igual ao publicado, the `sdd-open.sh` **shall** dizer que está tudo igual ao publicado, regravar só a linha `assinatura: conferida` e a linha da data com "verificação", manter as impressões byte a byte e sair 0. | test |
| AT-006 | Unwanted | **If** algum arquivo coberto pelo registro difere do publicado ou falta no projeto, **then** the `verificar` **shall** listar os caminhos (até 10, com "e mais N"), lembrar que a mudança pode ser edição do próprio aluno, não escrever nada e sair com código diferente de 0. | test (negativo) |
| AT-007 | Unwanted | **If** não dá para conferir (sem `gh`, `gh` antigo, sem rede, versão sem Release, projeto sem registro ou registro sem versão), **then** the `verificar` **shall** dizer "não conferida" com o motivo e o que fazer, não escrever nada e sair com código diferente de 0 e de 2. | test (matriz) |
| AT-008 | Unwanted | **If** a assinatura do pacote baixado reprova, **then** the `verificar` **shall** dizer que reprovou, não escrever nada e sair 2. | test (negativo) |
| AT-009 | Ubiquitous | The 6 skills de fase **shall** chamar o script da frase ao começar, só se ele existir no projeto, e repassar a linha ao aluno; the frase, a saída do `verificar`, a ajuda e os documentos **shall** não prometer que a skill é segura. | test |
| AT-010 | Non-regression | The `init`, o `upgrade` e o `doctor` **shall continue to** funcionar como na v2.50.0, e as suítes existentes passam sem afrouxar asserção. | test |

**Padrões considerados:** While — AT-003 (estado do registro). If/Then — AT-006, AT-007 e AT-008. Where — AT-004 (pasta do guia presente).

---

## Clarifications

### Session 2026-12-12

- [x] (2-dados) Onde gravar a data e se foi instalação ou atualização? → uma linha nova no registro, abaixo de `assinatura:`; decisão do Roberto; integrado em Goals e AT-001
- [x] (3-UX) Como a frase mostra o comando para quem não usa `~/sdd-open`? → confere se `~/sdd-open/bin/sdd-open.sh` existe; decisão do Roberto; integrado em AT-004
- [x] (1-escopo) O que o `verificar` compara? → tudo o que o registro cobre, contra a versão do registro; decisão do Roberto; integrado em AT-005 e AT-006
- [x] (6-edge cases) O `verificar` atualiza o registro? → só quando tudo passa, e só as duas linhas; decisão do Roberto; integrado em AT-005 a AT-008
- [x] (1-escopo) Fora desta etapa → restaurar arquivos, frase em inglês, as duas pendências da 1ª etapa, frase nas skills avulsas; decisão do Roberto; integrado em Out of Scope

### Decidi sozinho

- [x] (9-conclusão) Pipeline autônomo até a release, pedido pelo Roberto em 2026-12-12 ("execute o pipeline autonomo ate o release").
- [x] (6-edge cases) "Uma vez por frente" para a 🔏: o brainstorm sempre; o define só quando não há BRAINSTORM da frente. A skill decide pelo arquivo e avisa o script. Desfazer: mostrar nas duas.
- [x] (6-edge cases) Projeto sem registro ou com registro sem a linha `assinatura:` → ⚠️, porque a assinatura de fato não foi conferida. Desfazer: rever o AT-003.
- [x] (2-dados) Comparação contra a versão do registro, não contra a última publicada → contra a última, toda versão nova viraria "diferença". Desfazer: rever o AT-005.
- [x] (1-escopo) O `verificar` não pede confirmação antes de regravar as duas linhas → só escreve quando tudo passa e não toca nos arquivos do aluno. Desfazer: pedir `--yes`.

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f55_assinatura_verificar.py && python3 -B -m unittest discover -s tests -p 'test_f55_assinatura_verificar.py' && python3 -B -m unittest discover -s tests -p 'test_f55_assinatura_instalacao.py' && python3 -B -m unittest discover -s tests -p 'test_f51_assinatura.py' && python3 -B -m unittest discover -s tests -p 'test_f22_upgrade.py' && python3 -B -m unittest discover -s tests -p 'test_f22_versao.py' && python3 -B -m unittest discover -s tests -p 'test_sdd_open.py' && python3 -B -m unittest discover -s tests -p 'test_docs.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001 a AT-009: `tests/test_f55_assinatura_verificar.py` (novo), uma classe por AT; nasce vermelho contra `413d0d6`.
- AT-001 lê o registro novo com `registro_versao`, `registro_impressoes` e o `versao-nova.sh`, e o `upgrade` seguinte o lê no teste da atualização (o checkout do CI não garante a tag v2.50.0 para um `git show`).
- AT-002 a AT-004 rodam o script da frase com `HOME` trocado, nos 4 estados do registro e nas 6 fases.
- AT-005 a AT-008 rodam o `sdd-open.sh verificar` de verdade, com o `gh` e a Release de mentira das suítes da F51 e da F55.
- AT-010: as 6 suítes existentes.

---

## Out of Scope

- Restaurar os arquivos que diferem do publicado (o `upgrade` já lida com edições do aluno).
- A frase em inglês: as skills são em português.
- As pendências da 1ª etapa: `~/sdd-open` numa pasta pessoal do Windows com apóstrofo, e o `verify-gate.sh` gravando `exit: 0` quando interrompido. Ficam na ficha.
- A frase nas skills avulsas (`/sdd-kb`, `/sdd-roadmap` e outras), que não começam frente.
- Comparar os arquivos a cada uso ("✅ origem conferida"): descartado na ficha.
- Gravar a pasta do pacote no registro: iria para o git do aluno com o nome de usuário.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2, Git Bash no Windows, Python 3.9 stdlib | sem `declare -A`, sem `date` do GNU |
| Technical | Só o pacote escreve o registro; o registro é lido pelo `sdd-open.sh` de versões antigas | a linha nova não pode começar com `versao:` nem com 64 hex |
| Technical | O `verificar` roda da pasta do pacote, nunca de dentro do projeto | o script da frase só lê e só mostra o comando |
| Security | Limite aceito na ficha: uma skill adulterada pode imitar a frase; a prova é o `verificar` | o texto não diz que a frase prova alguma coisa |
| Security | Decisões da F51: sem `gh`, sem rede ou sem Release avisa e segue; reprovou ⇒ para antes de escrever | o `verificar` usa a mesma conferência (`assinatura_conferir` e o que ela usa) |
| Process | Folga do job do Mac no `release.yml` (F56) | conferir antes de publicar |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `bin/sdd-open.sh`, `bin/lib/versao.sh`, `bin/lib/assinatura.sh`, `sdd/bin/` (script novo), `.agents/skills/sdd-{brainstorm,define,ux-review,design,build,release}/SKILL.md`, `README.md`, `README.pt-BR.md`, `docs/pt-BR/guia-do-aluno.md`, `tests/` | onde cada parte do aceite mora |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/` |
| **IaC Impact** | None | nada de workflow nem branch |
| **LLM Prompts** | false | muda texto de skill (instrução ao agente), sem prompt em produção (0 sinais fortes, 0 fracos) |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | recomendação `pular` do `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o Diagnóstico da ficha `sdd/frentes/F55.md` e o Context Gathered do BRAINSTORM (leitores do registro, com o arquivo) cumprem esse papel | — |
| **Código** | F55.3 | `roadmap.sh codigo ASSINATURA_VERIFICAR` |
| **Governança** | N.A. — o DEFINE trata da conferência de assinatura e integridade do pacote (registro, frase e `verificar`), sem dinheiro, saldo, lançamento, nota fiscal, tributo, folha nem dado pessoal | revisor fresco, 2026-12-12 |
| **Segurança** | N.A. — linha de comando sem login, rota pública, dado de terceiros, envio de arquivo, IA ou banco; o registro é escrito pelo pacote, e o script da frase só repete valores no formato esperado (AT-002), para o agente nunca ler texto livre vindo dele | 2026-12-12 |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration ou consulta | 2026-12-12 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Todo leitor do registro escolhe a linha pelo começo (`versao:` ou 64 hex) e ignora as outras | a linha nova quebraria o `upgrade` de versões antigas | [x] lido em `bin/lib/versao.sh:127-137` e `sdd/bin/versao-nova.sh:62-63` |
| A-002 | O pacote extraído da Release tem os mesmos instaláveis que o registro cobre | o `verificar` acusaria falta de arquivos que o pacote não tem | [ ] provar no Build com a Release de mentira e, depois, com a v2.50.0 real |
| A-003 | O `upgrade` em dia não confere a assinatura | o `verificar` seria redundante | [x] amostra do BRAINSTORM: `RESULTADO: EM DIA` sem conferência na v2.50.0 |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | reproduzido na amostra |
| Users | 3 | 3 públicos, com a dor de cada um |
| Goals | 3 | as decisões da ficha e do brainstorm, uma por meta |
| Success | 3 | números em cada critério |
| Scope | 3 | fora de escopo decidido pelo Roberto |
| **Total** | **15/15** | |

---

## Open Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-12 | define-agent | Versão inicial, a partir do BRAINSTORM |
| 1.1 | 2026-12-12 | define-agent | Governança, segurança e desempenho N.A.; AT-002 só repete valores no formato |
| 1.2 | 2026-12-12 | build-agent | AT-001: os leitores de hoje em vez do `git show v2.50.0:` |

---

## Next Step

**Ready for:** `/sdd-ux-review sdd/features/DEFINE_ASSINATURA_VERIFICAR.md` (a frase, as mensagens do `verificar` e os documentos são a interface desta frente)
