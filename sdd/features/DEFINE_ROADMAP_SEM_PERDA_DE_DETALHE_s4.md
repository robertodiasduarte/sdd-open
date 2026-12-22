# DEFINE: ROADMAP_SEM_PERDA_DE_DETALHE_s4 — fatia 4, a investigação com mais de um destino

> O que se levanta para uma frente e serve a outras é copiado à mão: as cópias podem divergir, ninguém confere uma
> citação em texto solto, e levar uma descoberta a outro repositório depende de quem copia não deixar passar dado
> privado. Esta fatia dá ao gravador várias investigações por frente e o verbo `apontamento` (para a investigação ou o
> anexo de outra frente); o Prompt de início passa a mostrar as investigações, com a data, e os apontamentos; um comando
> próprio gera o resumo só com o que foi escolhido; e o gate reconhece a investigação da frente.
> Escopo fechado com o Roberto em 21/12/2026 (brainstorm). É a última fatia planejada da frente F62.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s4 (frente F62, fatia 4) |
| **Código** | F62.1/s4 |
| **Date** | 2026-12-21 |
| **Author** | define-agent (pipeline autônomo a pedido do Roberto; a publicação pede o OK dele) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Cada frente tem uma investigação só, trocada inteira (I-03). O que serve a mais de uma frente é copiado: um documento de
225 linhas está em 7 frentes, com 1 linha diferente em cada; a F54 cita a investigação da F51 em texto solto, que ninguém
confere. Quem abre a frente não é avisado da investigação nem de quando ela é (I-36). Para outro repositório, as provas
são copiadas à mão (I-24), e só a atenção de quem copia impede um dado privado de entrar num repositório público. E o
`verify-gate.sh` avisa "linha ausente" quando o DEFINE cita `sdd/investigacoes/<ID>.md`, mesmo preenchida.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem planeja uma frente a partir de uma pesquisa já feita | pessoa e agente, em qualquer pasta | copia o documento ou cita o caminho em texto livre |
| Quem abre a frente depois | recebe o Prompt de início | não sabe que há investigação, de quando é, nem o que interessa nela |
| Quem leva uma descoberta a outro repositório | pessoa e agente, muitas vezes de um privado para um público | monta o texto à mão, com risco de levar dado privado |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Várias investigações por frente: a de hoje fica em `sdd/investigacoes/<ID>.md`; as extras, com nome, em `sdd/investigacoes/<ID>/<nome>.md` |
| **MUST** | Verbo `apontamento <ID>`: apontar para a investigação ou o anexo de outra frente, com uma frase; trocar a frase; retirar |
| **MUST** | O Prompt de início e `roadmap.sh investigacoes <ID>` mostram as investigações, com a data, e os apontamentos |
| **MUST** | `investigacao-resumo.sh`: um resumo só com as afirmações ou seções escolhidas, num arquivo fora de repositório, para a pessoa ler inteiro antes de usar |
| **MUST** | O gate reconhece a investigação da frente na linha Investigação |
| **SHOULD** | A skill `sdd-roadmap`, o molde do DEFINE e o guia da fila ensinam os comandos e o cuidado com dado privado |

---

## Regras (do brainstorm de 21/12; o que o agente decidiu está em Clarifications)

- **Investigação extra.** `investigacao <ID> --de <arquivo> --nome <nome>` grava `sdd/investigacoes/<ID>/<nome>.md`; o
  nome segue a regra do anexo (`[a-z0-9-]`, até 60, sem nome reservado do Windows) e a extensão é sempre `.md`. Sem
  `--nome`, vale o de hoje. Mesmo teto, varredura, `{{CODIGO}}` e reenvio da investigação de hoje.
- **Apontamento.** `sdd/apontamentos/<ID>.md`, uma linha por alvo: `- <caminho do alvo> · <frase>`. O alvo é o caminho no
  repositório: `sdd/investigacoes/<ID2>.md`, `sdd/investigacoes/<ID2>/<nome>.md` ou `sdd/anexos/<ID2>/<arquivo>`, com
  `<ID2>` diferente de `<ID>`, e existe na `origin/<padrão>`. O arquivo nasce com o título e o comentário, como o das fatias.
- **Gravar.** `apontamento <ID> --para <caminho> --texto <frase>`: alvo novo acrescenta a linha no fim; alvo que já está
  troca a frase no lugar. A frase: uma linha, não vazia, até 300 caracteres.
- **Retirar.** `apontamento <ID> --para <caminho> --retirar`: a linha sai do arquivo; o git guarda o que havia. O alvo não
  precisa mais existir. Retirar não é eliminar: o texto continua no histórico; para um pedido de eliminação vale o caminho
  do guia da fila (G14).
- **Aviso antes do envio.** Sem `--push`, o gravador mostra, junto com o diff da investigação extra ou do apontamento, a
  linha: a varredura não reconhece nome de cliente nem outro dado pessoal em texto livre; leia o texto antes do `--push`,
  porque a padrão é pública e guarda o histórico (G14).
- **Data.** "conferida em AAAA-MM-DD" quando o cabeçalho da investigação (antes da 1ª seção) tem `Conferido em:
  AAAA-MM-DD`; senão, "gravada em AAAA-MM-DD", a data do último commit da padrão que mudou o arquivo.
- **Prompt de início.** Depois do prompt e antes dos anexos: as investigações da frente, uma por linha, com a data; e os
  apontamentos, com a data quando o alvo é uma investigação, e ⚠️ quando o alvo não existe mais.
- **Resumo.** Lê o arquivo da investigação no disco (o de `sdd/investigacoes/` ou um `INVESTIGACAO_<F>.md`), em qualquer
  repositório. `--listar` mostra os códigos I-nn e as seções numeradas. `--itens I-01,I-03` e `--secoes 2,5` escolhem.
  O arquivo de `--para` ainda não existe e fica fora de qualquer repositório git. O cabeçalho do resumo traz o código da
  frente (quando o caminho o diz), a data e a versão do código (`Commit:`), ou "não informada"; nunca o nome do
  repositório nem o do arquivo.
- **Avisos do resumo (na tela, nunca no arquivo).** Sempre: a varredura não reconhece número interno, nome de cliente nem
  caminho privado, leia tudo antes de usar. Quando for o caso: um item escolhido cita outro que ficou de fora; o texto
  escolhido traz o nome do repositório de origem.
- **Gate.** A linha Investigação aceita também `sdd/investigacoes/<ID>.md` e `sdd/investigacoes/<ID>/<nome>.md`, com ou
  sem crases; confere só a forma e continua sem bloquear.

---

## Success Criteria

- [ ] Num repositório de teste, a F54 aponta para `sdd/investigacoes/F51.md` e para um anexo da F55, e o Prompt de início
      mostra os 2 apontamentos, a investigação com a data
- [ ] Uma frente com 2 investigações: gravar uma deixa a outra byte a byte igual, em 1 commit com 1 arquivo
- [ ] Resumo de 3 afirmações da investigação da F62: 3 linhas de afirmação, 0 outras; resumo por seção da F59
- [ ] 1 texto com um dado pessoal de teste recusado no apontamento, na investigação extra e no resumo, com 0 ocorrência do
      valor na saída e 0 arquivo gravado
- [ ] 0 aviso do gate nos DEFINEs das s1 a s3 desta frente; 1 aviso na linha vazia
- [ ] 0 diferença no `quadro --json` e no `sdd/ROADMAP.md`; 0 regressões na suíte inteira

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a pessoa roda `roadmap-gravar.sh investigacao <ID> --de <arquivo> --nome <nome> --push`, the system **shall** gravar `sdd/investigacoes/<ID>/<nome>.md` na `origin/<padrão>`, num commit só com ele, sem mudar `sdd/investigacoes/<ID>.md`, as outras extras, `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff, a linha do aviso antes do envio, e não enviar nada | test |
| AT-002 | Event-driven | **When** a pessoa roda `roadmap-gravar.sh apontamento <ID> --para <caminho> --texto <frase> --push` com um alvo de outra frente que existe na padrão, the system **shall** pôr a linha `- <caminho> · <frase>` em `sdd/apontamentos/<ID>.md` (no fim, ou no lugar da linha do mesmo alvo), num commit só com ele; e, **when** roda com `--retirar`, **shall** tirar só essa linha; as outras ficam byte a byte | test |
| AT-003 | Unwanted | **If** a frente não está na fila, o alvo não existe na padrão, está fora das 3 formas, é da própria frente ou (no retirar) não está no arquivo, a frase está vazia ou passa de 300 caracteres, ou o arquivo da padrão está fora do molde, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada; e, se nada muda, **shall** sair 10 | test |
| AT-004 | Unwanted | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido na frase, na investigação extra ou no resumo, ou a frase ou o resumo traz a dispensa `docs-varredura:`, **then** the system **shall** recusar com exit 2, sem o trecho na saída e sem gravar nada; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | test |
| AT-005 | Event-driven | **When** a frente tem investigação ou apontamento, `roadmap.sh ficha <ID> --prompt` **shall** mostrar, depois do prompt e antes dos anexos, cada investigação com "conferida em" ou "gravada em" e a data, e cada apontamento com o caminho, a data (se o alvo é investigação), a frase e ⚠️ se o alvo não existe mais; `roadmap.sh investigacoes <ID>` **shall** mostrar o mesmo bloco, sair 11 sem nenhum e 2 com linha fora do molde; e o `lint` **shall** aceitar as extras de uma frente da fila | test |
| AT-006 | Event-driven | **When** o 1º push é recusado porque outra sessão mudou a padrão, the system **shall** conferir o alvo de novo e refazer o apontamento sobre o arquivo novo; **if** a linha do mesmo alvo, ou a mesma investigação extra, mudou nesse meio, **then** **shall** sair 20 sem enviar; e, se a padrão já tem o resultado pedido, **shall** sair 0 dizendo que o envio tinha entrado | test |
| AT-007 | Event-driven | **When** a pessoa roda `investigacao-resumo.sh <investigação> --itens <I-nn,…>` e/ou `--secoes <n,…>` com `--para <arquivo>`, the system **shall** gravar só o cabeçalho e o que foi escolhido, com a classe e a evidência de cada afirmação sem mudança, sem o nome do repositório nem o do arquivo de origem no cabeçalho; e **shall** mostrar na tela o aviso do que a varredura não reconhece, os itens citados que ficaram de fora e se o texto traz o nome do repositório; `--listar` **shall** mostrar os códigos e as seções numeradas | test |
| AT-008 | Unwanted | **If** um item ou uma seção não existe ou se repete no documento, nada foi escolhido, o `--para` já existe ou fica dentro de um repositório git, ou a investigação não é texto em UTF-8, **then** the system **shall** recusar (2, ou 64 no erro de uso) com o conserto e sem gravar nada | test |
| AT-009 | Event-driven | **When** a linha Investigação do DEFINE traz `sdd/investigacoes/<ID>.md` ou `sdd/investigacoes/<ID>/<nome>.md`, com ou sem crases, o `verify-gate.sh` **shall** seguir sem o aviso; **if** a linha falta, está vazia ou traz o molde sem preencher, **then** **shall** avisar como hoje, sem mudar o exit; e a skill `sdd-roadmap`, o `DEFINE_TEMPLATE.md`, os `-h` e os 2 guias da fila **shall** documentar os comandos, a leitura do resumo pela pessoa, que retirar não apaga do histórico, que a frase e a investigação extra não trazem dado pessoal de terceiros, e o caminho do pedido de eliminação (G14) para os arquivos novos | test |
| AT-010 | Ubiquitous | The system **shall continue to** gravar a investigação sem `--nome` no endereço de hoje, dar o mesmo `quadro --json`, `estado --json` e `sdd/ROADMAP.md` com e sem extras e apontamentos, dar o mesmo `ficha --prompt` para a frente sem investigação e sem apontamento, e aplicar a conferência de versão do gravador também ao módulo novo | test |

N.A. considerados: **While** — nenhum estado contínuo (cada gravação busca a padrão e grava de uma vez); **Where** —
coberto no AT-004 (`--aceito-nao-conferido`).

---

## Clarifications

### Session 2026-12-21

- [x] (escopo) Apontamento, investigação e anexo; resumo por afirmação ou seção; data sem cálculo do que venceu; tudo numa entrega só (Roberto, brainstorm)
- [x] (dados) O alvo do apontamento → o caminho do arquivo no repositório: diz a frente, o tipo e o nome de uma vez, e o agente abre direto (decisão do agente)
- [x] (dados) A data → "conferida em" só com o cabeçalho `Conferido em:`; senão "gravada em", do git: commit recente não prova pesquisa recente (decisão do agente, achado do Codex)
- [x] (edge cases) Duas sessões na mesma linha → para com 20; em linhas diferentes → as duas ficam (decisão do agente, o padrão das fatias)
- [x] (edge cases) Alvo que some depois → ⚠️ na leitura; retirar não exige o alvo (decisão do agente)
- [x] (dados) Investigação sem `Commit:` → o resumo diz "versão do código: não informada" (decisão do agente: melhor dizer que falta do que adivinhar do texto)
- [x] (integrações) O resumo é um script próprio, não um verbo do gravador nem do leitor: o gravador envia, o leitor nunca grava, e o resumo faz uma terceira coisa (decisão do agente)
- [x] (restrições) `--para` fora de qualquer repositório git e sem sobrescrever: o resumo não entra num commit por engano antes da leitura (decisão do agente, da regra "não grava em repositório nenhum" do Roberto)
- [x] (terminologia) O gate confere a forma da linha, não a existência do arquivo, como já faz com `INVESTIGACAO_…` (decisão do agente)

### Session 2026-12-21 (governança)

- [x] (governança) revisor fresco: REVISADO · 0 lacunas · 18 N.A. · 1 já coberto (G16, pelo AT-004) · 1 na 2ª camada (G14) (`sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md`)
- [x] (governança) G14, 2ª camada aplicada → regras "Retirar" e "Aviso antes do envio", AT-001 e AT-009: o gravador avisa, sem `--push`, que a varredura não reconhece dado pessoal em texto livre; a skill e os guias dizem que retirar não apaga do histórico e pedem a frase e a extra sem dado pessoal de terceiros (decisão do agente, pela recomendação do revisor, com o pipeline delegado pelo Roberto)
- [x] (governança) G14, risco aceito: a varredura não reconhece nome de cliente; a barreira é a leitura da pessoa, pedida pelo aviso na tela, e o OK antes do envio (como na s3)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S10 já atendido pelo AT-004 (segredo e dado pessoal na frase, na investigação extra e no resumo recusados antes de gravar, sem mostrar o trecho)
- [x] (segurança) S17 já atendido pelo AT-003 (a frase numa linha, com teto; valor de opção com quebra de linha ou caractere de controle já é recusado pelo gravador)
- [x] (segurança) S04 e S12 fora: a stack é bash e Python de linha de comando, não Supabase nem web

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f62_apontamento.py && /usr/bin/python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v[0-9]*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B scripts/testes-por-modulo.py --paralelo 6"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem uma classe `AT0NN_*` em `tests/test_f62_apontamento.py`. AT-001 a AT-004 e AT-006 rodam o
gravador sobre um repositório temporário com remoto local, como nas s1 a s3; o AT-004 roda também com um PATH sem o
gitleaks; o AT-005 e o AT-010 rodam o `roadmap.sh` com e sem os arquivos novos; o AT-007 e o AT-008 rodam o
`investigacao-resumo.sh` sobre cópias das investigações da F62 e da F59; o AT-009 roda o `verify-gate.sh` sobre DEFINEs
semeados. O `testes-por-modulo.py` (o executor do CI) roda a suíte inteira, 6 unidades por vez, e reprova se alguma falha.

**Baseline vermelho:** antes do Build, `tests/test_f62_apontamento.py` não existe e o `cmd` sai ≠ 0 no primeiro termo; com o
arquivo e sem o código, o verbo `apontamento` sai 64 e o `investigacao-resumo.sh` não existe.

---

## Out of Scope

- Trocar as cópias antigas por apontamentos; gravar os da F54 e das 7 frentes na fila de verdade
- Calcular o que venceu numa investigação; conferir se a prova de uma afirmação ainda vale
- Enviar o resumo a outro repositório; apontar para um arquivo de outro repositório
- Investigações extras e apontamentos no quadro publicado e no JSON
- Apagar um anexo ou uma investigação; investigação extra no `incluir` (grava-se depois, com o ID)
- Mudar a `sdd-new-session` (o bloco chega pelo Prompt de início) e a `sdd-investigar`

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | D-6: ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; do quadro só saem 3 seções | o verbo segue o caminho da `fatia` |
| Compatibilidade | Leitor antigo: ignora os apontamentos e avisa no `lint` sobre as extras, sem deixar de ler a fila | dito no guia |
| Privacidade | Repositório público: todo texto novo passa pela varredura, que não mostra o trecho; a leitura da pessoa é a barreira do que ela não reconhece | AT-004, AT-007 |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8; rede só no fetch e no push | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/`, `sdd/bin/` e `sdd/templates/`; arquivo novo entra no MANIFEST.txt | Design lista o raio |
| Versão | `sdd-roadmap` 1.11.0 → 1.12.0 e a próxima versão livre do Open, conferida na hora | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap-gravar.sh`, `sdd/bin/roadmap.sh`, `sdd/bin/apontamentos.py` (novo), `sdd/bin/investigacao-resumo.sh` (novo), `sdd/bin/verify-gate.sh`, `sdd/templates/DEFINE_TEMPLATE.md`, a skill `sdd-roadmap`, os 2 guias da fila, `docs/cli-conventions.md`, `sdd/WORKFLOW_CONTRACTS.yaml`, `MANIFEST.txt`, `tests/test_f62_apontamento.py` | — |
| **KB Domains** | nenhum | as bases de `sdd/kb/` são contábeis e fiscais |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; os scripts não chamam modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | como nas s1 a s3 |
| **Investigação** | sdd/investigacoes/F62.md · conferida em 2026-12-13 | os trechos usados foram relidos na `origin/main` 2434362f em 2026-12-21 |
| **Governança** | GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md · 1 aplicada · 0 recusadas · 0 adiadas | 2026-12-21 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S10 e S17 já atendidos: AT-004, AT-003) | 2026-12-21 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco | 2026-12-21 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Quem roda o gravador e o resumo tem o gitleaks | sem ele, toda gravação pede `--aceito-nao-conferido` e o OK | [ ] |
| A-002 | As afirmações I-nn estão em linhas de tabela que começam por `\| I-nn \|` (molde da `sdd-investigar`) | outra forma sai só por seção | [x] `sdd/investigacoes/F62.md` |
| A-003 | A suíte passa com 6 unidades ao mesmo tempo neste Mac | teste de tempo pode falhar sob carga: repete-se sozinho antes de concluir | [ ] a medir no Build |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido no brainstorm: 7 cópias, 7 fichas que citam outro repositório, o aviso falso do gate |
| Users | 3 | quem planeja, quem abre, quem leva para fora |
| Goals | 3 | as decisões do Roberto no brainstorm |
| Success | 3 | contagens verificáveis, amostras reais |
| Scope | 2 | as extras não têm caso real neste repositório |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há interface; o texto novo é o uso dos scripts, o bloco do Prompt de início e as mensagens de recusa,
no padrão das que já existem.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-21 | define-agent | AT-001 a AT-010, fatia 4 |
| 1.1 | 2026-12-21 | define-agent | governança: G14 na 2ª camada aplicado (regras, AT-001, AT-009); segurança: S10 e S17 já atendidos |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md`
