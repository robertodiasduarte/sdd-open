# DEFINE: Assinatura conferida na instalação e na atualização (F55, 1ª etapa)

> O aluno que copia os comandos do guia instala e atualiza a partir de uma versão publicada, e o `init` confere a assinatura como o `upgrade` já faz.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_INSTALACAO |
| **Date** | 2026-12-09 |
| **Author** | Roberto Dias Duarte (define-agent) |
| **Status** | Ready for UX Review |
| **Clarity Score** | 15/15 |

---

## Problem Statement

A F51 assinou as Releases e pôs a conferência no `upgrade`, mas o aluno que segue o guia não passa por ela: o `git clone` o deixa na `main`, que quase sempre está à frente da última versão publicada, o `init` não confere nada e o `upgrade` responde "não conferida — a versão do clone não tem Release". O README, porém, diz que quem usa o `upgrade` "não precisa fazer nada".

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que instala agora | copia os comandos do guia ou do README, em geral pedindo ao agente | instala arquivos da área de trabalho do projeto, sem conferência e sem saber disso |
| Aluno que já instalou pela `main` | tem um registro como `v2.46.1-14-g714cb47` | ao trocar o pacote para a versão publicada, o `upgrade` recusa: "este pacote é mais velho que o projeto" |
| Roberto (quem publica) | mantém o workflow de release e os textos | o texto promete uma conferência que não acontece no caminho ensinado |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Branch `publicada` no repositório do SDD Open: só aponta para commits de versões com Release, e o `release.yml` a avança depois de criar a Release. |
| **MUST** | Os comandos de instalar e de atualizar do guia do aluno e dos 2 READMEs, copiados como estão, deixam o pacote do aluno numa versão publicada, sem ele digitar número de versão. O quickstart e o `upgrade.md` (pt-BR e inglês), que ensinam os mesmos comandos, mudam junto. |
| **MUST** | O `init` confere a assinatura com as mesmas regras do `upgrade` e grava a linha `assinatura:` no registro `sdd/open-instalado.txt`. |
| **MUST** | A comparação com o pacote publicado cobre todo arquivo do pacote que chega ao projeto, no `init` e no `upgrade`, e não só os 210 instaláveis de hoje. |
| **MUST** | Quem instalou pela `main` chega à versão publicada: o `upgrade` aceita o pacote `vX.Y.Z` num projeto `vX.Y.Z-N-g<sha>` quando os arquivos instalados pelo pacote são iguais. |
| **MUST** | O README diz quando a conferência acontece sozinha e quando não. O texto do aluno, inclusive as mensagens novas do terminal, passa pela `/sdd-ux-review` e nunca promete que a skill é segura. |

---

## Success Criteria

- [ ] 100% dos blocos de instalar e de atualizar dos 7 documentos (guia, 2 READMEs, 2 quickstarts, 2 `upgrade.md`) deixam o pacote numa versão `vX.Y.Z` exata, com a `main` de teste à frente dela.
- [ ] 0 commits sem Release na `publicada`: com a Release falhando, a branch não se move.
- [ ] Na 1ª versão publicada depois desta frente, um clone novo feito com o comando do guia, com o `gh` instalado, grava `assinatura: conferida` no registro (conferido à mão depois da publicação).
- [ ] Com rede, a conferência acrescenta no máximo 30 s ao `init` (medido no Build).
- [ ] A `/sdd-ux-review` termina sem achado bloqueante aberto.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** os comandos de instalar do guia do aluno (os 2 blocos), dos 2 READMEs e dos 2 quickstarts são executados como estão no documento, com a `main` do repositório à frente da última versão publicada, the SDD Open **shall** deixar o pacote na última versão publicada e gravar `versao: vX.Y.Z` exata no registro do projeto. | test |
| AT-002 | Event-driven | **When** sai uma versão nova e os comandos de atualizar do guia do aluno, dos 2 quickstarts e dos 2 `upgrade.md` são executados como estão no documento, sobre um pacote instalado pelo AT-001, the SDD Open **shall** levar o pacote e o registro do projeto à versão nova exata. | test |
| AT-003 | Event-driven | **When** a Release `vX.Y.Z` existe com os seus arquivos, the `release.yml` **shall** avançar a `publicada` para o commit da tag, num passo posterior ao que cria a Release, sem reescrever a história da branch; rodar o job de novo com a Release já criada **shall** completar esse avanço. | test (com mutante) |
| AT-004 | Unwanted | **If** a criação da Release falha, ou a versão publicada é anterior à que a `publicada` já aponta, **then** the `release.yml` **shall** deixar a `publicada` onde está; **if** a Release saiu e o GitHub recusa o avanço, **then** o job **shall** terminar vermelho e mostrar o comando para avançar a branch à mão. | test (negativo, com mutante) |
| AT-005 | Optional feature | **Where** o `gh` aceita `--bundle` e `--signer-workflow` e a versão do pacote tem Release, the `init` **shall** conferir a assinatura do `.tar.gz`, comparar a pasta do pacote com ele antes da confirmação, mostrar o resultado e gravar `assinatura: conferida` no registro da 1ª instalação; com `--dry-run`, mostrar o resultado e não escrever nada. | test |
| AT-006 | Unwanted | **If** a assinatura reprova, ou difere do publicado qualquer arquivo do pacote que o `init` ou o `upgrade` copia ou usa como modelo para escrever no projeto (os instaláveis, `AGENTS.md.tmpl`, `bin/adapters/`, `sdd/fixtures/` e `sdd/config.example.yaml`), **then** the `init` e o `upgrade` **shall** parar antes de escrever qualquer arquivo ou configuração do projeto, dizer o que reprovou e o que fazer, e sair com código 2. | test (negativo) |
| AT-007 | Unwanted | **If** não dá para conferir (sem `gh`, `gh` antigo, sem rede ou versão sem Release), **then** the `init` **shall** avisar com o motivo, seguir com a instalação e gravar `assinatura: não conferida (<motivo>)`; quando o motivo é um clone na `main`, o conserto mostrado pelo `init` e pelo `upgrade`, executado como está, **shall** levar o clone à última versão publicada, inclusive num clone feito antes de a `publicada` existir. | test (matriz dos 4 motivos) |
| AT-008 | State-driven | **While** o registro do projeto é `vX.Y.Z-N-g<sha>` e as impressões nele gravadas são iguais às do pacote `vX.Y.Z`, the `upgrade` **shall** aceitar o pacote, conferir a assinatura pelas regras de sempre, gravar `versao: vX.Y.Z` e a linha `assinatura:`, sem alterar as skills nem os arquivos editados pelo aluno; o `doctor` **shall** indicar esse `upgrade` em vez de mandar atualizar o pacote. | test |
| AT-009 | Unwanted | **If** o registro é `vX.Y.Z-N-g<sha>` e as impressões nele gravadas diferem das do pacote `vX.Y.Z`, **then** the `upgrade` **shall** sair com código 64 sem escrever nada e dizer que o projeto tem arquivos ainda não publicados e que o caminho é atualizar quando sair a próxima versão. | test (negativo) |
| AT-010 | Ubiquitous | The 2 READMEs **shall** dizer que a conferência acontece sozinha no `init` e no `upgrade` quando o pacote é uma versão publicada, o `gh` está instalado e há internet; que fora disso a instalação segue com um aviso; e como quem instalou pela `main` passa para a versão publicada; sem a frase "não precisa fazer nada" sem condição e sem prometer que a skill é segura. | test |
| AT-011 | Non-regression | The `upgrade` **shall continue to** recusar, com código 64, todo outro pacote mais velho que o projeto, e o `init` **shall continue to** não sobrescrever arquivo do aluno nem regravar o registro de um projeto que já tem `sdd/`; as suítes existentes passam sem afrouxar asserção. | test |

**Padrões considerados:** While — AT-008 (registro vindo da `main`). If/Then — AT-004, AT-006, AT-007 e AT-009. Where — AT-005 (`gh` presente); não há chave para desligar a conferência (D-07 da F51).

**Testes do Diagnóstico que viraram aceite:** clone do guia na `main` e `init` sem conferir → AT-001, AT-005 · `git pull` e `upgrade` "não conferida" → AT-002, AT-007 · pacote na tag confere → AT-005 e a suíte da F51 · projeto da `main` recusado pelo pacote na tag → AT-008, AT-009 · `init` a partir do `.tar.gz` extraído → AT-005, com o pacote sem `.git`.

---

## Clarifications

### Session 2026-12-09

- [x] (3-UX) Como o aluno chega à última versão publicada sem digitar o número? → uma branch só com versões publicadas, a `publicada`; decisão do Roberto; integrado em Goals, AT-001 a AT-004
- [x] (6-edge cases) Projeto instalado pela `main` e pacote na última versão publicada → o `upgrade` aceita quando os arquivos são iguais; diferentes, recusa e manda esperar a próxima versão; decisão do Roberto; integrado em AT-008, AT-009
- [x] (7-restrições) A comparação cobre só os instaláveis ou todo arquivo do pacote que chega ao projeto? → todos, no `init` e no `upgrade`; decisão do Roberto; integrado em Goals, AT-006 e Constraints
- [x] (1-escopo) Brainstorm → pulado: o prompt de início da ficha manda seguir direto pelo Define, com o diagnóstico e as decisões já na ficha

### Decidi sozinho

- [x] (3-UX) O bloco de atualizar passou a ter 3 comandos de git (`fetch`, `checkout publicada`, `pull`) → com 2, a pasta que já tinha a `publicada` e estava em outra branch parava numa versão velha. Desfazer: rever a UX review 1.2.
- [x] (9-conclusão) Pipeline autônomo até a release, autorizado pelo Roberto em 2026-12-09; criar a `publicada` e publicar continuam pedindo OK.
- [x] (6-edge cases) A Release saiu e o GitHub recusou o avanço da `publicada` → job vermelho com o comando para avançar à mão; a versão seguinte também recupera a branch. Desfazer: rever o AT-004.
- [x] (1-escopo) O quickstart e o `upgrade.md` ensinam os mesmos comandos → mudam junto com o guia e os READMEs. Desfazer: tirar os 4 arquivos do AT-001 e do AT-002.
- [x] (6-edge cases) `init` repetido num projeto que já tem `sdd/` → confere quando há algo a escrever, mas não regrava o registro, como hoje. Desfazer: restringir a conferência à 1ª instalação.

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f55_assinatura_instalacao.py && python3 -B -m unittest discover -s tests -p 'test_f55_assinatura_instalacao.py' && python3 -B -m unittest discover -s tests -p 'test_f51_assinatura.py' && python3 -B -m unittest discover -s tests -p 'test_f22_upgrade.py' && python3 -B -m unittest discover -s tests -p 'test_f22_versao.py' && python3 -B -m unittest discover -s tests -p 'test_sdd_open.py' && python3 -B -m unittest discover -s tests -p 'test_release_workflow.py' && python3 -B -m unittest discover -s tests -p 'test_docs.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001 a AT-010: `tests/test_f55_assinatura_instalacao.py` (novo), uma classe por AT; nasce vermelho contra `0e52a34`.
- AT-001 e AT-002 extraem os comandos dos documentos e os executam, com o endereço do GitHub redirecionado (`insteadOf` do git) para um repositório local que tem a `publicada` e a `main` à frente dela. O teste troca só a pasta pessoal e responde "y" à confirmação (por `--yes`); reescrever o comando, não.
- AT-003 e AT-004 executam o passo do workflow contra um repositório local e conferem a ordem dos passos, com 1 mutante por regra.
- AT-006 altera um arquivo de cada grupo comparado, um por vez, no `init` e no `upgrade`. AT-005 a AT-009 rodam o `sdd-open.sh` de verdade, com o `gh` e a Release de mentira da suíte da F51, nos dois lados.
- AT-011: casos próprios no arquivo novo e as 6 suítes existentes.

---

## Out of Scope

- A 2ª etapa da F55: a frase 🔏/⚠️ no começo da frente e o comando `verificar`. DEFINE próprio depois que esta publicar; as decisões estão na ficha.
- Conferir de novo um projeto que já está na mesma versão do pacote (`EM DIA`): é o papel do `verificar`.
- Trocar sozinho o clone do aluno de branch: o programa mostra o comando, não o executa.
- O aviso de versão nova (`versao-nova.sh`) continua lendo as tags: entre a tag enviada à mão e a Release, ele pode anunciar uma versão que a `publicada` ainda não tem.
- Dividir os testes do Mac (F56).
- O `sdd-starter` e o `skills-by-rdd`.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Process | Durante uma publicação, nenhuma mudança em `.github/workflows/` chega à `main`, a menos que a versão seja refeita a partir da ponta nova | o GitHub recusa criar a Release (403) de um commit cujo workflow difere do da `main`; já vale hoje (Prova da A-001) |
| Process | A `publicada` precisa existir no GitHub, em `v2.46.1`, **antes** de os documentos novos chegarem à `main` | o aluno lê o README na `main`; sem a branch, o comando novo falha até a Release sair. Criá-la pede o OK do Roberto |
| Process | Antes de publicar, conferir a folga do job do Mac no `release.yml`: 73m42s de 75 na v2.46.1 (F56) | esta frente acrescenta testes; se não couber, a medida provisória aceita na F56 é subir o limite |
| Technical | A tag não garante Release: a `v2.46.0` tem tag e não tem Release | nada nesta frente escolhe a versão do aluno pela última tag |
| Technical | bash 3.2 e Python 3.9 stdlib; comandos do aluno iguais no Mac e no Windows | sem `sort -V`, sem encadear comandos que o PowerShell recusa |
| Technical | A lista comparada cresce, mas o registro `sdd/open-instalado.txt` continua só com os instaláveis | projetos já instalados e o plano do `upgrade` não mudam |
| Security | O `.tar.gz` só é extraído depois de conferido, numa pasta temporária, e nada dele é copiado ao projeto (F51) | o `init` usa a mesma função do `upgrade`, não uma cópia |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.github/workflows/release.yml`, `bin/sdd-open.sh`, `bin/lib/assinatura.sh`, `README.md`, `README.pt-BR.md`, `docs/pt-BR/guia-do-aluno.md`, `docs/quickstart.md`, `docs/upgrade.md` e os 2 em `docs/pt-BR/`, `tests/` | onde cada parte do aceite mora hoje |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/` |
| **IaC Impact** | Modify existing | 1 workflow e 1 branch nova no repositório |
| **LLM Prompts** | false | nenhum prompt em produção (0 sinais fortes, 0 fracos) |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | recomendação `pular` do `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — o Diagnóstico da ficha `sdd/frentes/F55.md`, testado como aluno em 2026-12-09, cumpre esse papel | os testes não foram refeitos |
| **Governança** | N.A. — o DEFINE trata da conferência da assinatura do pacote, sem dinheiro, saldo, lançamento, nota fiscal, tributo, folha nem dado pessoal | revisor fresco, 2026-12-09 |
| **Segurança** | N.A. — linha de comando sem login, rota pública, dado de terceiros, envio de arquivo, IA ou banco; a proteção do pacote baixado está no AT-006 e em Constraints | 2026-12-09 |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration ou consulta | 2026-12-09 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Depois que a Release sai, o `GITHUB_TOKEN` com `contents: write` avança a `publicada`, mesmo quando a versão muda um arquivo de workflow | o passo falharia nas versões que mexem no CI | [x] provado em 2026-12-09, com o limite descrito em "Prova da A-001" |
| A-002 | `git clone -b publicada` e depois `git pull` trazem a tag junto, e o pacote se reconhece como `vX.Y.Z` | o `init` trataria o pacote como versão sem Release | [x] simulado em 2026-12-09 numa cópia local: clone em v2.45.3, `git pull` até v2.46.1 |
| A-003 | Entre versões, a `main` raramente muda arquivo instalável | o AT-009 seria o caso comum, e o aluno esperaria | [x] nos últimos 200 commits da `main`, 179 estavam à frente da tag e nenhum tinha instalável diferente; a conta não vê o intervalo entre o envio e a criação da tag |

### Prova da A-001

Feita no repositório público `robertodiasduarte/teste-f55-publicada` (arquivado), com `git push origin <sha>:refs/heads/publicada` num passo depois da Release:

| Caso | Release | `publicada` |
|---|---|---|
| versão comum | saiu | avançou |
| versão que altera e cria arquivo de workflow, na ponta da `main` | saiu | avançou |
| recuo para um commit anterior | não se aplica | recusado (non-fast-forward); não se moveu |
| a `main` recebe outra mudança de workflow durante a publicação | **falhou** (HTTP 403 no `gh release create --target`) | não se moveu (passo pulado) |
| o mesmo, com a tag enviada à mão e o job rodado de novo | **falhou** (o mesmo 403) | não se moveu (passo pulado) |
| só o avanço da branch, sem Release nem tag, com a `main` à frente em workflow | não se aplica | recusado pelo GitHub ("refusing to allow a GitHub App to create or update workflow") |

O 403 vem do comando que o `release.yml` do `sdd-open` já usa, sem depender da branch nova. Não foi testado: o avanço pela API e a recusa nos segundos entre a Release e o avanço.

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | reproduzido como aluno |
| Users | 3 | 3 públicos, com a dor de cada um |
| Goals | 3 | as 4 partes do aceite, mais a branch que as sustenta |
| Success | 3 | números em cada critério |
| Scope | 3 | A-001 provada, com o limite escrito |
| **Total** | **15/15** | |

---

## Open Questions

Nenhuma: pronto para a UX Review.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | define-agent | Versão inicial, com as 2 perguntas da ficha que são da 1ª etapa fechadas |
| 1.1 | 2026-12-09 | define-agent | Alcance da comparação decidido; governança e segurança N.A.; A-001 provada, AT-004 com a recusa do GitHub |

---

## Next Step

**Ready for:** `/sdd-ux-review sdd/features/DEFINE_ASSINATURA_INSTALACAO.md` (o texto e as mensagens do terminal são a interface desta frente)
