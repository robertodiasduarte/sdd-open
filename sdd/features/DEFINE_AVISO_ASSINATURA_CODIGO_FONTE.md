# DEFINE: AVISO_ASSINATURA_CODIGO_FONTE — o aviso de assinatura no código-fonte do SDD Open (F74)

> No código-fonte do SDD Open (clone, worktree ou fork), a abertura das skills troca o ⚠️ da assinatura por uma linha
> neutra, e o `verificar` diz que ali não se aplica. Em todo o resto, inclusive o zip do pacote e a cópia da pasta, o
> ⚠️ continua igual.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | AVISO_ASSINATURA_CODIGO_FONTE (frente F74) |
| **Código** | F74.1 |
| **Date** | 2026-12-16 |
| **Author** | define-agent (pipeline autônomo; só decisão crítica vai ao Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Quem trabalha no repositório do SDD Open vê, em toda skill, um aviso de assinatura que não tem como resolver: o
`verificar` sai 20 e manda fazer um upgrade que instalaria o pacote por cima do próprio código-fonte (I-01 a I-07). Aviso
que sempre aparece deixa de ser lido, e é o mesmo que protege quem instalou o pacote.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem mantém o SDD Open ou um fork | roda as skills no código-fonte | ⚠️ em toda skill, sem conserto possível |
| Aluno com o pacote instalado | roda as skills no projeto dele | precisa que o ⚠️ continue confiável |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | No código-fonte, 0 linhas ⚠️ de assinatura na abertura; 1 linha neutra no lugar |
| **MUST** | Num projeto, o ⚠️ sai igual ao de hoje, letra por letra |
| **MUST** | Imitar parte dos sinais, ou copiar a pasta inteira, não cala o ⚠️ |
| **MUST** | `verificar` no código-fonte diz que não se aplica e não manda fazer upgrade |
| **SHOULD** | Documentação nos dois idiomas |

---

## Regras

- **Código-fonte** é a pasta em que tudo isto vale junto:
  1. não há `sdd/open-instalado.txt` nem `sdd/config.yaml` (nem como atalho): qualquer um dos dois diz que ali é projeto;
  2. existem `MANIFEST.txt`, `bin/sdd-open.sh` e `scripts/publish-gate.sh`, e a 1ª linha do `VERSION` começa por
     `$Format:`;
  3. a pasta é a raiz de uma árvore de trabalho do git;
  4. o 1º commit do SDD Open (`4669ca4290890ca1a21ccfde1659179b9ffedab2`) é ancestral do `HEAD`.
- **Na dúvida, o ⚠️.** Sinal que falta, git ausente ou que falha, clone raso: não é código-fonte.
- **Linha neutra:** `ℹ️ Código-fonte do SDD Open: a assinatura RDD não se aplica aqui, só no projeto que instala o pacote.`
  Nunca usa 🔏 nem a palavra "conferida".
- **`verificar` no código-fonte:** `RESULTADO: NÃO SE APLICA`, exit 20 (o mesmo de "não conferido"), sem escrever nada.
- A regra mora num arquivo só, lido pela abertura e pelo `sdd-open.sh`. Não usa a rede nem o endereço do remoto.

| Caso | Resultado |
|---|---|
| Clone, worktree, fork com o histórico | linha neutra |
| Zip ou `.tar.gz` do pacote | ⚠️ |
| Projeto que copiou a pasta do pacote ou do clone, sem o `.git` | ⚠️ |
| Clone raso | ⚠️ |
| Clone em que o `init` ou o `upgrade` rodou | ⚠️ |

---

## Success Criteria

- [ ] Clone e worktree: 1 linha neutra e 0 linhas ⚠️ de assinatura, com e sem `--inicio`
- [ ] 10 imitações parciais ou mais: ⚠️ em todas
- [ ] Projeto criado pelo `init`, nos 3 estados (sem registro, registro inválido, não conferida): ⚠️ igual ao de hoje
- [ ] 0 testes da F55 e da F66 alterados, e todos verdes
- [ ] 0 arquivos escritos pela abertura e pelo `verificar` no código-fonte

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a abertura roda na raiz de um clone do SDD Open, com e sem `--inicio`, com e sem remoto, the system **shall** imprimir a linha neutra como única linha de assinatura, sem ⚠️, 🔏 nem "conferida", sair 0 e não escrever arquivo | test |
| AT-002 | Event-driven | **When** a abertura roda numa worktree desse clone, the system **shall** imprimir a mesma linha neutra | test |
| AT-003 | Non-regression | Num projeto criado por `sdd-open.sh init`, sem registro, com registro inválido ou com assinatura não conferida, the system **shall continue to** imprimir o ⚠️ com o texto de hoje | test |
| AT-004 | Unwanted | Non-regression (já valia antes da F74, o ⚠️ saía sempre; decisão do Roberto, 2026-12-16): **If** a pasta tem só parte dos sinais (pacote do `git archive`; cópia do clone sem `.git`, solta ou dentro de outro repositório; falta cada um dos arquivos da regra; `VERSION` expandido; objetos do SDD Open buscados sem serem ancestrais do `HEAD`; clone raso; subpasta do clone), **then** the system **shall** imprimir o ⚠️, sem ir à rede nem gravar no `.git`, inclusive em clone raso e parcial | test |
| AT-005 | Unwanted | **If** há sinal de instalação no clone (`sdd/open-instalado.txt`, válido ou não, ou `sdd/config.yaml`), **then** the system **shall** tratar a pasta como projeto e imprimir o ⚠️ | test |
| AT-006 | Unwanted | Non-regression (já valia antes da F74, o ⚠️ saía sempre; decisão do Roberto, 2026-12-16): **If** o ambiente aponta o git para outro repositório (`GIT_DIR`, `GIT_WORK_TREE`), há um `git replace` ou um `.git/info/grafts` que finge o histórico, ou a biblioteca da regra falta, **then** the system **shall** imprimir o ⚠️ numa cópia sem o histórico | test |
| AT-007 | Event-driven | **When** `sdd-open.sh verificar` roda no código-fonte, the system **shall** dizer `RESULTADO: NÃO SE APLICA`, sair 20, não citar `upgrade` nem `doctor` e não escrever nada; num projeto sem registro **shall continue to** sair 20 com `NÃO CONFERIDO` e o conselho de hoje | test |
| AT-008 | State-driven | **While** a pasta é código-fonte, the system **shall** continuar avisando quando a skill carregada não é a versão de `.agents/skills/` | test |
| AT-009 | Ubiquitous | The system **shall** ter a biblioteca e o teste no `MANIFEST.txt`, o caso do código-fonte em `docs/upgrade.md` e `docs/pt-BR/upgrade.md`, e `NÃO SE APLICA` em `docs/cli-conventions.md` | test |
| AT-010 | Non-regression | The system **shall continue to** passar as suítes da F55, da F66 e do aviso de versão (`test_f22_versao.py`) sem mudança nelas | test |

N.A. considerado: **Where** — não há opção nova de configuração.

---

## Clarifications

### Session 2026-12-16

- [x] (UX) Silêncio ou linha neutra? → linha neutra: o silêncio é igual a um script que falhou (agente, rotina)
- [x] (escopo) Fork? → é código-fonte; a linha não afirma que o conteúdo é o publicado (agente)
- [x] (escopo) Zip e cópia da pasta? → ⚠️ (prompt: na dúvida, o ⚠️ aparece)
- [x] (edge cases) Clone em que o `init` rodou? → ⚠️; para voltar, apagar o que o `init` criou (agente)
- [x] (integrações) Exit do `verificar`? → continua 20: 0 seria lido como conferido (agente)

### Session 2026-12-16 (governança)

- [x] (governança) revisor fresco: N.A. — scripts locais e documentação, sem tema da triagem

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f74_codigo_fonte.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f74*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f55*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f66*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f22_versao.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** AT-001 a AT-009 têm um método `test_at0NN_*` em `tests/test_f74_codigo_fonte.py`; o AT-010 são as
três suítes do `cmd`. Os testes montam um clone de verdade deste repositório e executam os scripts.

**Baseline vermelho:** sem a mudança, AT-001, AT-002, AT-007 (código-fonte), AT-008 e AT-009 falham. AT-003 a AT-006 já
passam hoje, porque o ⚠️ sai sempre: quem prova que eles avaliam algo é a sabotagem do Build (tirar a conferência do
histórico e a dos sinais de instalação precisa derrubá-los).

A suíte inteira roda à parte, antes do "pronto para publicar", e o resultado vai ao relatório.

---

## Out of Scope

- `init`, `upgrade` e `doctor` no código-fonte: continuam como hoje
- Reconhecer clone raso; qualquer consulta à rede
- Mudar o texto, o momento ou a regra do ⚠️ e da 🔏 num projeto
- Barrar chave secreta no commit (F60)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 e Git Bash; sem dependência nova | a regra usa só `git` e o shell |
| Segurança | A regra nunca pode calar o ⚠️ num projeto comum | todo erro vira "não é código-fonte" |
| Compatibilidade | Projeto instalado antes desta versão não tem a biblioteca | sem ela, a abertura segue como hoje |
| Histórico | Se o histórico público for reescrito, o 1º commit muda | o ⚠️ volta e o AT-001 fica vermelho no CI |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/lib/codigo-fonte.sh` (novo); `sdd/bin/assinatura-frase.sh`; `bin/sdd-open.sh`; `docs/`; `tests/test_f74_codigo_fonte.py` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | scripts e documentação |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | INVESTIGACAO_AVISO_ASSINATURA_CODIGO_FONTE.md · conferida em 2026-12-16 | — |
| **Governança** | N.A. — scripts locais e documentação, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-12-16 |
| **Segurança** | N.A. — comando local, sem login, rota pública, banco, envio de arquivo nem chamada paga | 2026-12-16 |
| **Desempenho** | N.A. — sem tabela, migration nem consulta de banco | 2026-12-16 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O 1º commit é ancestral de toda versão | a regra falharia em versão antiga | [x] é a única raiz do histórico; ancestral da v2.58.0 e do HEAD |
| A-002 | O CI tem o histórico inteiro | o AT-001 não montaria o clone | [x] `fetch-depth: 0` nos jobs que rodam a suíte |
| A-003 | Nenhum `sdd/config.yaml` é versionado aqui | a regra 1 negaria o próprio código-fonte | [x] `git ls-files` não o lista |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | reproduzido |
| Users | 3 | quem mantém e quem instala |
| Goals | 3 | do prompt do pipeline |
| Success | 3 | contagens |
| Scope | 2 | `init` e `upgrade` no código-fonte ficam como estão |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há tela; muda uma linha de texto da abertura e a saída de um comando.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-16 | define-agent | Roberto autorizou: AT-004 e AT-006 como non-regression (já passavam antes; quem prova é a sabotagem) e o clone raso e parcial sem rede no AT-004 (achado C2-A1 do avaliador) |
| 1.1 | 2026-12-16 | define-agent | AT-006 cobre também o `.git/info/grafts` (achado A1 do avaliador) |
| 1.0 | 2026-12-16 | define-agent | AT-001 a AT-010 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_AVISO_ASSINATURA_CODIGO_FONTE.md`
