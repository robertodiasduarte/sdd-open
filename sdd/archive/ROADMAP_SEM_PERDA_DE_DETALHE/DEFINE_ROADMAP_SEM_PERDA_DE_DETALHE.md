# DEFINE: ROADMAP_SEM_PERDA_DE_DETALHE — fatia 1, o verbo anexo

> Um documento de apoio de uma frente (insumo, pesquisa com fontes, avaliação de viabilidade, desenho de uma fatia)
> não tem verbo para chegar à branch padrão: a sessão que fica no checkout principal só salva o que o gravador leva, e
> o documento some na conversa ou numa worktree alheia. Esta fatia dá ao gravador o verbo `anexo`, nos moldes da
> investigação, com vários anexos por frente numa pasta, a varredura de segredo e dado pessoal antes do envio (também
> para a investigação) e a lista dos anexos no Prompt de início que a sdd-new-session entrega. Escopo fechado com o
> Roberto em 13/12/2026 (brainstorm); o resto da frente F62 sai nas fatias 2 a 4.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE (frente F62, fatia 1) |
| **Código** | F62.1 |
| **Date** | 2026-12-13 |
| **Author** | define-agent (pipeline autônomo até a release, a pedido do Roberto; só decisão crítica vai a ele) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O gravador da fila (`sdd/bin/roadmap-gravar.sh`) tem 11 verbos e nenhum grava documento de apoio (I-01). Quem investiga
e decide no checkout principal não pode fazer commit; só o gravador grava (I-35). No caso de 13/12/2026, o desenho de
uma fatia (cerca de 130 linhas) ficou sem commit numa worktree de outra sessão (I-23) e os endereços de uma pesquisa
só existiam na conversa (I-25). O único documento extra por frente é a investigação: um arquivo só, trocado inteiro.

E o gravador monta o commit direto no índice e envia: o pre-commit não roda, e nem a investigação passa por varredura
de segredo antes de ir para um repositório que pode ser público.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem investiga no checkout principal (aluno ou mantenedor, com o agente) | levanta e decide numa sessão que não pode fazer commit | o documento de apoio fica sem commit, na conversa ou numa worktree alheia |
| Quem abre a frente depois | recebe o Prompt de início da ficha | não sabe que o documento existe nem onde está |
| Quem mantém um repositório público | aceita o que o gravador envia | um segredo ou dado pessoal colado num documento de apoio vai para o histórico sem conferência |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Verbo `anexo <ID> --de <arquivo> [--nome <nome>]`: grava `sdd/anexos/<ID>/<nome>.<ext>` na `origin/<padrão>` num commit só, de qualquer pasta, só com `--push`; sem ele, mostra a mudança |
| **MUST** | Vários anexos por frente; regravar o mesmo nome troca só aquele |
| **MUST** | Varredura (`docs-varredura.sh`) no anexo e na investigação antes de gravar: VERMELHO recusa sem mostrar o trecho; NÃO CONFERIDO recusa sem a opção explícita |
| **MUST** | O Prompt de início (`roadmap.sh ficha <ID> --prompt`) termina com a lista dos anexos da frente |
| **MUST** | Nada do anexo sai no quadro; os verbos de hoje continuam iguais (D-6) |
| **SHOULD** | A skill `sdd-roadmap` diz quando usar o verbo e pede o OK antes do `--push` e antes da opção de não conferido |

---

## Regras do anexo (decididas no brainstorm de 13/12)

- **Onde.** `sdd/anexos/<ID>/<nome>.<ext>` na branch padrão. A pasta é a única fonte: nenhuma chave nova na fila.
- **Nome.** `--nome`, ou o nome do arquivo do `--de` sem a extensão. Reduzido a minúsculas sem acento, com espaço,
  `_` e `.` trocados por hífen, só `[a-z0-9-]`, hífens repetidos viram um, sem hífen nas pontas, até 60 caracteres.
  Vazio depois da redução ⇒ recusa. A extensão vem do arquivo do `--de`, em minúsculas, e tem de ser `md`, `txt`,
  `csv`, `json`, `yaml` ou `yml`; sem extensão vale `md`.
- **Texto.** As regras da investigação: UTF-8, não vazio, sem byte nulo, até 100 KB (`TETO_INVESTIGACAO`).
- **Frente.** A frente tem de estar na fila da padrão (aberta, encerrada ou descartada).
- **Varredura.** O gravador copia só o arquivo a gravar para uma pasta temporária e roda `docs-varredura.sh --pasta`
  sobre ela (o script ao lado do gravador): 0 segue; 1 (VERMELHO) recusa com exit 2, repassando as linhas `🔴` com o
  caminho da pasta temporária trocado por "o anexo" (ou "a investigação"); 2 (NÃO CONFERIDO, sem o gitleaks) ou o script ausente
  recusa com exit 2, salvo com `--aceito-nao-conferido`. Mesmo com a opção, o gravador aplica as regras próprias da
  varredura, que não dependem do gitleaks (e-mail de pessoa, CPF/CNPJ válido, certificado, chave privada, compactado),
  e recusa no achado; só a busca de segredo do gitleaks fica dispensada, e a saída diz isso. Sem o `docs-varredura` ao lado do
  gravador, recusa mesmo com a opção: nada pode ser conferido. Vale para
  `anexo`, `investigacao` e `incluir --investigacao`. A dispensa de CPF/CNPJ da varredura ("docs-varredura: aceito —
  <motivo>") continua valendo.
- **Lista.** `roadmap.sh ficha <ID> --prompt` lê os nomes em `sdd/anexos/<ID>/` na mesma ref da ficha e, com algum,
  acrescenta depois do prompt uma linha em branco e `Anexos da frente (sdd/anexos/<ID>/): <nome1>, <nome2>` em ordem
  alfabética. Sem anexo, a saída é a de hoje.

---

## Success Criteria

- [ ] As duas amostras públicas (`PESQUISA_F33_ROADMAP.md` e `ESCOPO_F33_ROADMAP.md`) gravadas como anexos de uma
      frente num repositório de teste, num commit cada, e as duas na linha do Prompt de início
- [ ] 1 anexo com um segredo de teste recusado, e 0 ocorrência do valor do segredo na saída do gravador
- [ ] 0 regressões na suíte inteira (F33, F38, F40, F53 e F59 em especial)
- [ ] 0 diferença no `quadro --json` de uma fila com e sem anexos

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a pessoa roda `roadmap-gravar.sh anexo <ID> --de <arquivo> --push` com uma frente da fila, the system **shall** gravar `sdd/anexos/<ID>/<nome>.<ext>` na `origin/<padrão>` num commit só (`roadmap: anexo <ID> <nome>.<ext>`), sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff do anexo e não enviar nada | test |
| AT-002 | Ubiquitous | The system **shall** dar ao anexo o nome do `--nome` ou do arquivo, reduzido pela regra (minúsculas sem acento, `[a-z0-9-]`, até 60), com a extensão do arquivo em `md`, `txt`, `csv`, `json`, `yaml` ou `yml` (`md` sem extensão) | test |
| AT-003 | Event-driven | **When** a frente já tem anexos e a pessoa grava de novo um nome que existe, the system **shall** trocar só aquele anexo, deixando os outros como estão; e, com o mesmo conteúdo, **shall** sair 10 sem commit | test |
| AT-004 | Unwanted | **If** a frente não está na fila, o arquivo está vazio, fora de UTF-8, tem byte nulo, passa de 100 KB, tem extensão fora da lista ou o nome fica vazio depois da redução, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada | test |
| AT-005 | Unwanted | **If** a varredura acha segredo, e-mail de pessoa, certificado, CPF/CNPJ válido ou compactado no anexo ou na investigação (`anexo`, `investigacao`, `incluir --investigacao`), **then** the system **shall** recusar com exit 2, citando a regra e a linha sem o trecho e sem o caminho temporário, e não enviar nada | test |
| AT-006 | Unwanted | **If** a varredura sai NÃO CONFERIDO (sem gitleaks) ou o `docs-varredura.sh` não está ao lado do gravador, **then** the system **shall** recusar com exit 2 e o conserto; **where** a pessoa passa `--aceito-nao-conferido`, the system **shall** ainda recusar um arquivo com e-mail de pessoa, CPF/CNPJ válido ou chave privada, e gravar o limpo dizendo, na saída, que a busca de segredo do gitleaks não rodou; sem o `docs-varredura` ao lado, **shall** recusar também com a opção | test |
| AT-007 | Event-driven | **When** a frente tem anexos na branch padrão, `roadmap.sh ficha <ID> --prompt` **shall** imprimir o prompt e, depois de uma linha em branco, `Anexos da frente (sdd/anexos/<ID>/): ` com os nomes em ordem alfabética; e, sem anexo, **shall** imprimir só o prompt, como hoje | test |
| AT-008 | Event-driven | **When** o 1º push é recusado e, na nova busca, o mesmo anexo mudou na padrão por outra sessão, the system **shall** parar com exit 20 sem regravar; e, se o anexo na padrão já é o pedido, **shall** sair 0 dizendo que o envio tinha entrado | test |
| AT-009 | Ubiquitous | The system **shall continue to** dar o mesmo `quadro` e `quadro --json` (mesmas chaves por frente, nenhum nome nem conteúdo de anexo) com e sem anexos na padrão, e a mesma saída de todos os outros verbos para entradas que a varredura deixa passar | test |
| AT-010 | Ubiquitous | The system **shall** documentar o verbo no uso do gravador (`-h`), na skill `sdd-roadmap` (quando usar: documento de apoio que a conversa levantou e que a frente vai precisar; o OK antes do `--push` e antes do `--aceito-nao-conferido`) e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` | test |

N.A. considerados: **While** — nenhum estado contínuo (cada gravação busca a padrão e grava de uma vez); **Where** —
coberto no AT-006 (`--aceito-nao-conferido`).

---

## Clarifications

### Session 2026-12-13

- [x] (escopo) Fatias da F62 → 4: s1 anexo, s2 decisão por acréscimo, s3 fatia planejada, s4 investigação com mais de um destino; os menores (D-5) entram na fatia em que encostam (Roberto)
- [x] (dados) Quantos anexos por frente → vários, em `sdd/anexos/<ID>/<nome>.<ext>`; regravar troca só aquele (Roberto)
- [x] (restrições) Varredura → no anexo e na investigação; VERMELHO recusa; NÃO CONFERIDO só com opção explícita e o OK da pessoa; teto de 100 KB (Roberto)
- [x] (UX) Como a sessão nova acha o anexo → a lista sai da pasta, no fim do Prompt de início (Roberto, abordagem A)
- [x] (terminologia) Nome da opção → `--aceito-nao-conferido` (decisão do agente: diz o que a pessoa aceita, como o "docs-varredura: aceito —" da dispensa)
- [x] (edge cases) `docs-varredura.sh` ausente ao lado do gravador (projeto antigo que copiou só o gravador) → tratado como NÃO CONFERIDO, nunca como VERDE (decisão do agente: o default seguro)
- [x] (edge cases) Anexo de frente encerrada ou descartada → aceito: o documento de apoio pode vir depois (decisão do agente; o verbo `investigacao` faz o mesmo)
- [x] (dados) Extensões aceitas → `md`, `txt`, `csv`, `json`, `yaml`, `yml` (decisão do agente: um catálogo CSV não vira `.md`; o conteúdo é sempre texto)
- [x] (UX) Formato da linha da lista → nomes com a extensão, separados por vírgula, numa linha só (decisão do agente: o prompt é colado numa janela nova; uma linha basta e não muda o resto do prompt)
- [x] (sinal de conclusão) A investigação gravada pelos testes antigos passa pela varredura → a CI tem o gitleaks nos três sistemas (`.github/workflows/publish-gate.yml`, linhas 26, 182, 241); um fixture que cair na varredura é corrigido no fixture, nunca afrouxando a regra (decisão do agente)

### Session 2026-12-13 (governança)

- [x] (governança) revisor fresco: REVISADO · 0 lacunas · 18 N.A. · 2 na 2ª camada (`sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE.md`)
- [x] (governança) G16 aplicado → AT-006: sem o gitleaks, as regras próprias da varredura (e-mail, CPF/CNPJ, certificado, chave privada, compactado) continuam valendo e o `--aceito-nao-conferido` só dispensa a busca do gitleaks; a saída diz exatamente isso (decisão do agente, pela recomendação do revisor, com o pipeline delegado pelo Roberto)
- [x] (governança) G14 adiado: o pedido de eliminação de um dado pessoal que já entrou no histórico público não tem caminho no gravador (apagar anexo está fora da s1, e reescrever o histórico é decisão do dono do repositório); a barreira desta fatia é a varredura antes da entrada (decisão do agente; volta quando houver o verbo de apagar)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros, upload
- [x] (segurança) S10 já atendido pelo AT-005 e pelo AT-006 (segredo em texto aberto recusado antes do envio, sem mostrar o trecho)
- [x] (segurança) S17 já atendido pelo AT-002 e pelo AT-004 (o nome vira caminho: reduzido a `[a-z0-9-]`, sem `..` nem barra; valor de opção com quebra de linha já é recusado pelo gravador)
- [x] (segurança) S04 e S12 fora: a stack é bash e Python de linha de comando, não Supabase nem web
- [x] (segurança) upload: o "arquivo enviado" é um arquivo local que a pessoa escolhe; teto de 100 KB, só texto, compactado recusado pela varredura

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f62_anexo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f62*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f62_anexo.py`. Os AT-001 a AT-006 e AT-008
rodam o gravador sobre um repositório temporário com remoto local, como os testes da F40 e da F53; o AT-006 roda com um
PATH sem o gitleaks e com uma cópia do gravador sem o `docs-varredura.sh` ao lado; o AT-007 e o AT-009 rodam o
`roadmap.sh` sobre a mesma fila com e sem anexos; o AT-010 confere o `-h`, a skill e as duas docs. O AT-009 é guardado
também pelas suítes da F33, F38, F40, F53 e F59, que o padrão `test_*.py` roda.

**Baseline vermelho:** antes do Build, `tests/test_f62_anexo.py` não existe e o `cmd` sai ≠ 0 no primeiro termo; com o
arquivo e sem o código, o verbo `anexo` sai 64 (verbo desconhecido).

---

## Out of Scope

- Apagar anexo pelo gravador; descrição do anexo; vários anexos num envio só; `--anexo` no `incluir`
- Anexo binário (D-10); anexo, nome de anexo ou contagem no quadro publicado (D-6)
- A conferência da versão do gravador (D-5, I-46): fatia 2
- O aviso de validade da investigação (D-5, I-36) e a investigação com mais de um destino: fatia 4
- A decisão datada (fatia 2) e a fatia planejada (fatia 3)
- Mudar a `sdd-new-session` (a lista chega pelo prompt que ela já entrega)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | D-6: fila, ficha e investigação num commit só; ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; do quadro só saem 3 seções | o verbo segue o caminho do `investigacao` |
| Privacidade | O quadro e o publicador nunca leem `sdd/anexos/` | AT-009 |
| Segurança | O gravador nunca imprime o trecho achado pela varredura | AT-005 |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8 (LM-014, LM-015); rede só no fetch e no push | sem dependência nova; o gitleaks já é a dependência da varredura |
| Fonte | Edita-se em `.agents/skills/` e `sdd/bin/`; arquivo novo entra no MANIFEST.txt | Design lista o raio |
| Versão | `sdd-roadmap` 1.6.0 → 1.7.0 e a próxima versão livre do Open (v2.53.0 hoje), conferida na hora; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap-gravar.sh` (verbo `anexo`, `--aceito-nao-conferido`, varredura no anexo e na investigação); `sdd/bin/roadmap.sh` (a lista no `ficha --prompt`); `.agents/skills/sdd-roadmap/SKILL.md`; `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`; `tests/test_f62_anexo.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` = PULAR |
| **Investigação** | sdd/investigacoes/F62.md · conferida em 2026-12-13 | linhas de código reconferidas contra a `origin/main` 65ac540: 15 de 15 |
| **Governança** | GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE.md · 1 aplicada · 0 recusadas · 1 adiada | 2026-12-13 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S10 e S17 já atendidos: AT-005, AT-006, AT-002, AT-004) | 2026-12-13 — gatilhos dado-de-terceiros, upload |
| **Desempenho** | N.A. — sem banco | 2026-12-13 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Um documento de apoio cabe em 100 KB de texto | o teto recusa e o conserto diz para resumir; o bruto fica fora do repositório | [x] amostras de 4 a 25 KB |
| A-002 | Quem roda o gravador tem o gitleaks (a mesma dependência da varredura dos documentos) | sem ele, toda gravação pede `--aceito-nao-conferido` e o OK | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | o caso de 13/12 e a brecha do pre-commit, provados no código |
| Users | 3 | quem investiga, quem abre a frente, quem mantém o repositório público |
| Goals | 3 | 5 decisões do Roberto no brainstorm |
| Success | 3 | amostras reais, contagens verificáveis |
| Scope | 2 | as fatias 2 a 4 e o YAGNI listados; a ordem fina de cada fatia seguinte fica para o brainstorm dela |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há interface; o texto novo é o uso do gravador, uma linha no Prompt de início e as mensagens de
recusa, que seguem o padrão das mensagens do gravador (`🛑 roadmap-gravar: …` e `→ <conserto>`).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-13 | define-agent | governança: G16 aplicado no AT-006, G14 adiado |
| 1.0 | 2026-12-13 | define-agent | AT-001 a AT-010, fatia 1; S10 e S17 já atendidos |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md`
