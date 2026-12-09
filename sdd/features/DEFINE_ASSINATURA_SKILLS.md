# DEFINE: Assinatura das skills publicadas (F51)

> Cada Release do SDD Open e do SDD Starter sai com um atestado de origem, o `upgrade` o confere sozinho e o aluno aprende a conferir com um comando copiado e colado.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS |
| **Date** | 2026-12-09 |
| **Author** | Roberto Dias Duarte (define-agent) |
| **Status** | Ready for UX Review |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Hoje a Release do `sdd-open` e a do `sdd-starter` publicam só o `SHA256SUMS.txt`, que detecta download corrompido mas não prova quem publicou: quem troca um arquivo da Release troca o `SHA256SUMS.txt` junto. O aluno que recebe uma skill por um colega, um grupo ou um site "espelho" não tem como saber se a sua IA vai obedecer ao autor ou a outra pessoa.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno do Starter | baixa o zip de uma skill e sobe no Claude ou no ChatGPT, em geral sem terminal | não tem como confirmar que o zip é o publicado; o `shasum` que o README ensina não prova origem |
| Aluno do SDD Open | atualiza o projeto com `sdd-open.sh upgrade`, a partir de um clone ou de um pacote extraído | o `upgrade` instala o que estiver na pasta, sem conferir se ela é a publicada |
| Roberto (quem publica) | mantém os workflows de release | uma Release trocada depois de publicada, ou publicada sem assinatura, não seria notada |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Release do `sdd-open`: atestado (`actions/attest-build-provenance`, `subject-checksums: dist/SHA256SUMS.txt`) criado **antes** da Release, e o arquivo do atestado (`atestado.sigstore.json`) publicado junto. |
| **MUST** | Release do Starter gerado (`release.yml` e `auto-release.yml`, gerados de `scripts/starter/raiz/.github/workflows/`): o mesmo, cobrindo cada zip. |
| **MUST** | `sdd-open.sh upgrade`: baixa o `.tar.gz` e o atestado da Release da versão do pacote, confere com `gh attestation verify --bundle`, compara cada arquivo que vai instalar com o conteúdo do `.tar.gz`; reprovou ⇒ para antes de escrever; não deu para conferir ⇒ avisa em 1 linha e segue; grava a linha `assinatura:` no registro `sdd/open-instalado.txt`. |
| **MUST** | Texto do aluno: completo no README do Starter e nos 2 READMEs do `sdd-open` (o inglês traduzido); versão curta gerada nas notas de cada Release, com um comando por arquivo daquela versão. Passa pela `/sdd-ux-review` com a régua "se tem que explicar, está errado" e nunca promete que a skill é segura. |
| **SHOULD** | O guia do aluno (`docs/pt-BR/guia-do-aluno.md`) e o `upgrade.md` (pt-BR e inglês) ganham 1 linha com o link para o texto. |
| **SHOULD** | Em todo texto, o comando do aluno é a forma sem login (`--bundle atestado.sigstore.json`); o texto ensina a instalar o `gh`, e quem não instala confere só o hash, com o limite dito. |

---

## Success Criteria

- [ ] Na 1ª Release de cada repositório depois desta frente, 100% dos arquivos listados no `SHA256SUMS.txt` têm atestado (`gh attestation verify` sai 0 em cada um).
- [ ] 0 Releases publicadas sem atestado: com o passo de assinar falhando, o job termina sem criar a Release.
- [ ] Um arquivo alterado em 1 byte reprova (saída ≠ 0) em 100% dos casos testados (o `.tar.gz` e cada zip), e o original passa (saída 0).
- [ ] Com rede, a conferência acrescenta no máximo 30 s ao `upgrade` (medido no Build, registrado no BUILD_REPORT).
- [ ] A `/sdd-ux-review` do texto do aluno termina sem achado bloqueante aberto.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** uma tag `vX.Y.Z` dispara o `.github/workflows/release.yml` do `sdd-open`, the workflow **shall** criar o atestado sobre `dist/SHA256SUMS.txt` (que lista o `.tar.gz`) num passo anterior ao que cria a Release, no job com `id-token: write` e `attestations: write`, e publicar `atestado.sigstore.json` junto com o pacote e o `SHA256SUMS.txt`. | test |
| AT-002 | Event-driven | **When** o `release.yml` ou o `auto-release.yml` do Starter gerado publica uma Release, the workflow **shall** criar o atestado sobre `dist/SHA256SUMS.txt` (que lista cada zip) num passo anterior ao da `softprops/action-gh-release`, no job com `id-token: write` e `attestations: write`, e publicar `atestado.sigstore.json` junto. | test |
| AT-003 | Unwanted | **If** o passo do atestado falhar, **then** the workflow **shall** terminar sem criar a Release: nenhum passo de Release roda depois dele com `if: always()`, `if: failure()` ou `continue-on-error`, e o passo do atestado não tem `continue-on-error`. | test (negativo, com mutante) |
| AT-004 | Optional feature | **Where** o `gh` instalado aceita `attestation verify --bundle` e a versão do pacote tem Release, the `upgrade` **shall** baixar o `.tar.gz` e o `atestado.sigstore.json` dessa Release, conferir com `gh attestation verify <tar.gz> --repo robertodiasduarte/sdd-open --bundle <atestado>`, comparar cada arquivo instalável da pasta com o do `.tar.gz` e, passando, seguir com o plano de sempre e gravar `assinatura: conferida` no registro. | test |
| AT-005 | Unwanted | **If** a conferência reprova (o `gh` sai ≠ 0 sobre o `.tar.gz` baixado) ou um arquivo instalável da pasta difere do `.tar.gz`, **then** the `upgrade` **shall** parar antes de escrever qualquer arquivo do projeto, dizer em 1 linha o que reprovou e o que fazer, e sair com o código de reprovação que o Design fixar (diferente de 0, 1 e 64). | test (negativo) |
| AT-006 | Unwanted | **If** não dá para conferir — sem `gh`, `gh` sem `--bundle`, download sem rede ou com erro, ou versão do pacote sem Release (clone entre duas versões, `vX.Y.Z-N-g<sha>`) —, **then** the `upgrade` **shall** avisar em 1 linha com o motivo, seguir com o plano de sempre e gravar `assinatura: não conferida (<motivo>)` no registro. | test (matriz dos 4 motivos) |
| AT-007 | Event-driven | **When** o comando de conferência que está no README do Starter roda sobre um zip da Release do repositório de teste `robertodiasduarte/teste-f51-assinatura`, the `gh` **shall** sair 0 no zip original e ≠ 0 no mesmo zip alterado em 1 byte, no zip recompactado e no "Source code (zip)" da tag. | smoke (rede) |
| AT-008 | Ubiquitous | The README do Starter e os 2 READMEs do `sdd-open` **shall** trazer, nesta ordem, o que é a assinatura, por que ela importa e como conferir: o passo de instalar o `gh` (Mac e Windows), o comando com `--bundle` e `--repo` oficial, a resposta esperada `✓ Verification succeeded!`, a regra "qualquer outra resposta: não use", os 3 falsos alarmes (zip que o navegador descompactou, zip recompactado, "Source code") com o que fazer em cada um, a conferência pelo hash com o limite dito, e a frase de que a assinatura não prova que a skill é segura — sem nenhuma frase que prometa segurança. | test |
| AT-009 | Event-driven | **When** a Release é criada, the workflow **shall** publicar notas com 1 comando de conferência para cada arquivo assinado daquela versão (cada linha do `SHA256SUMS.txt`), a resposta esperada, os 3 falsos alarmes em 1 linha cada e o link para a seção do README. | test (gerador sobre fixture) |
| AT-010 | Non-regression | The system **shall continue to** publicar os arquivos de hoje (`.tar.gz` ou zips e `SHA256SUMS.txt`, gerados do mesmo jeito) e o `upgrade` **shall continue to** passar nas suítes existentes sem asserção alterada. | test |

**Padrões considerados:** While — o estado que muda o comportamento é "pacote sem Release" (clone entre versões), coberto no AT-006. If/Then — AT-003, AT-005 e AT-006. Where — AT-004 (`gh` com `--bundle` presente); não há chave de configuração para desligar a conferência (decisão D-07 abaixo).

---

## Clarifications

### Session 2026-12-09

- [x] (5-integrações) A `softprops/action-gh-release` v2.6.2 funciona com a Release imutável? → sim, provado no repositório de teste, junto com o `gh release create` (seção 10 de `sdd/investigacoes/F51.md`); integrado em Goals e Constraints
- [x] (5-integrações) O `gh attestation verify` exige login? → sim; sem login, só com `--bundle`; por isso o atestado sobe como arquivo da Release e todo comando do aluno usa `--bundle`; integrado em Goals e AT-004, AT-008
- [x] (1-escopo) O aluno sem `gh` → o texto ensina a instalar; quem não instala confere só o hash, com o limite dito; página que confere pelo aluno descartada; integrado em AT-008
- [x] (3-UX) Onde mora o texto → completo no README de cada repositório; versão curta gerada nas notas de cada Release; guia do aluno e `upgrade.md` com 1 linha de link; integrado em Goals, AT-008, AT-009
- [x] (1-escopo) O `skills-by-rdd` → frente própria, a F54 (incluída no roadmap, `af0bc97`); integrado em Out of Scope
- [x] (2-dados) O registro de instalação guarda o resultado → sim, 1 linha `assinatura:`; integrado em AT-004 e AT-006
- [x] (5-integrações) Como o `upgrade` confere uma pasta se o atestado cobre o `.tar.gz` → baixa o `.tar.gz` e o atestado da Release da sua versão, confere e compara arquivo a arquivo; integrado em AT-004, AT-005, AT-006

### Decidi sozinho (pipeline autônomo autorizado pelo Roberto em 2026-12-09)

- [x] (D-07 · 1-escopo) Chave para desligar a conferência no `upgrade`? → não há; sem rede ele já avisa e segue, e uma chave a mais seria um jeito fácil de pular a única proteção. Desfazer: acrescentar a chave numa frente futura.
- [x] (D-08 · 3-UX) `upgrade --dry-run` confere? → sim: a conferência roda e o resultado aparece no plano; nada é gravado (nem o registro). Desfazer: o Design pode restringir ao `upgrade` real.

### Segurança

- [x] (segurança) gatilhos: upload
- [x] (segurança) nenhuma ficha do catálogo cruza: a única com o gatilho upload (S04) é da stack supabase; a restrição de extrair só depois de conferir, numa pasta temporária nova, entra em Constraints por decisão desta sessão

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f51_assinatura.py && python3 -B -m unittest discover -s tests -p 'test_f51_assinatura.py' && python3 -B -m unittest discover -s tests -p 'test_f22_upgrade.py' && python3 -B -m unittest discover -s tests -p 'test_f22_versao.py' && python3 -B -m unittest discover -s tests -p 'test_sdd_open.py' && python3 -B -m unittest discover -s tests -p 'test_f17c_gerador.py' && python3 -B -m unittest discover -s tests -p 'test_f26_marca_starter.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001 a AT-009: `tests/test_f51_assinatura.py` (novo), uma classe por AT; nasce vermelho contra `1a5b5a3`. AT-001 a AT-003 executam a leitura do workflow (YAML) e cada um tem um mutante que o derruba (passo do atestado depois da Release, `continue-on-error` no atestado, permissão ausente). AT-004 a AT-006 rodam o `upgrade` de verdade contra um `gh` de mentira no `PATH` e uma Release de mentira servida de uma pasta local, nos dois lados (passa e reprova). AT-007 usa a rede e o `gh` real contra a Release do repositório de teste; sem rede, falha (não é pulado em silêncio). AT-009 roda o gerador das notas sobre um `SHA256SUMS.txt` de fixture.
- AT-010: as 5 suítes existentes, sem asserção alterada.

---

## Out of Scope

- O repositório `skills-by-rdd`: vai para a F54, logo depois desta.
- Assinar a pasta de cada skill por dentro (`skill.oms.sig`, formato OMS).
- As páginas da plataforma de ensino que apontam para os downloads (outro repositório).
- Assinar as tags (`git tag -s`).
- Trocar a `softprops/action-gh-release` para a v3.
- Qualquer conferência feita pelo agente ao carregar uma skill.
- Ligar a Release imutável no `sdd-starter`: depois desta release, com OK próprio.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 (o `/bin/bash` do macOS) e Python 3.9 stdlib no `sdd-open.sh` e nos scripts | o download usa `curl`, já exigido; sem dependência nova para o aluno além do `gh`, que é opcional |
| Technical | O atestado só existe em repositório público nos planos Free, Pro e Team | os 2 repositórios já são públicos |
| Technical | Actions fixadas por commit, como as outras (`actions/attest-build-provenance` v4.2.2 = `4d101475d8b20a2381f78447822ac1eab6504dd8`) | o Design copia o pino provado no repositório de teste |
| Technical | O `gh` só imprime o resultado quando a saída é a tela | o `upgrade` decide pelo código de saída, nunca pelo texto |
| Process | Ligar a Release imutável é configuração do repositório, um por vez, com OK do Roberto | o `sdd-open` publica do mesmo jeito com ela ligada ou desligada (provado); a release desta frente não depende dela |
| Security | O `.tar.gz` baixado só é extraído depois de conferido, numa pasta temporária nova, e serve só para comparar: nada dele é copiado para o projeto (a instalação continua saindo da pasta do pacote); a pasta temporária é apagada no fim, inclusive na reprovação | evita que um arquivo baixado e não conferido escreva fora da pasta temporária |
| Process | O starter é gerado deste repositório (`scripts/gerar-starter.py`) | mudar o Starter é mudar `scripts/starter/raiz/` e regenerar |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.github/workflows/release.yml`, `bin/sdd-open.sh` e `bin/lib/`, `scripts/starter/raiz/` (workflows e README), `README.md`, `README.pt-BR.md`, `docs/upgrade.md`, `docs/pt-BR/upgrade.md`, `docs/pt-BR/guia-do-aluno.md`, `tests/` | onde cada parte do aceite mora hoje |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/` |
| **IaC Impact** | Modify existing | 2 workflows de release (sdd-open e Starter gerado) e a configuração de Release imutável do `sdd-open` (fora da release, com OK) |
| **LLM Prompts** | false | nenhum prompt em produção; "skill" aqui é o arquivo publicado, não um prompt que este código roda (0 sinais fortes, 0 fracos) |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | recomendação `pular` do `contexto-lint.sh --sugerir` |
| **Investigação** | `sdd/investigacoes/F51.md` · conferida em 2026-12-09 | investigação da frente (não `INVESTIGACAO_<F>.md`), com as provas da seção 10 |
| **Governança** | N.A. — o DEFINE assina e confere os pacotes publicados e não trata dinheiro, saldo, lançamento, nota fiscal, tributo, folha nem dado pessoal | revisor fresco, 2026-12-09 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (gatilho upload; nenhuma ficha da stack) | 2026-12-09 |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration ou consulta | 2026-12-09 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | A URL `releases/download/<tag>/<arquivo>` de repositório público baixa sem login | o `upgrade` precisaria do `gh release download`, que pede login | [x] o README do Starter e a plataforma já usam essa URL |
| A-002 | O `.tar.gz` do `git archive` contém, byte a byte, os arquivos instaláveis do clone na mesma tag (exceto o `VERSION`, carimbado) | a comparação acusaria diferença falsa num clone limpo | [ ] o Build prova com um clone e o pacote da v2.45.3 |
| A-003 | O `--bundle` confere sem login também no runner sem rede para o Sigstore | sem rede, a conferência não roda — e isso já é "avisa e segue" | [x] sem rede cai no AT-006 |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | o que o hash não prova, com o ataque concreto |
| Users | 3 | 3 públicos, com a dor de cada um |
| Goals | 3 | 4 MUST = as 4 partes do aceite |
| Success | 3 | números em cada critério |
| Scope | 2 | o comportamento exato da comparação num clone (A-002) só se prova no Build |
| **Total** | **14/15** | |

---

## Open Questions

Nenhuma — pronto para a UX Review do texto do aluno.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | define-agent | Versão inicial, depois de fechar as 7 perguntas da ficha e das provas no repositório de teste |

---

## Next Step

**Ready for:** `/sdd-ux-review sdd/features/DEFINE_ASSINATURA_SKILLS.md` (o texto do aluno é a interface desta frente)
