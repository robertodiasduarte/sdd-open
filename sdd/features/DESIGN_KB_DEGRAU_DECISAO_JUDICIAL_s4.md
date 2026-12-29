# DESIGN: bases RTC corrigidas e bases NBC em dia com a pesquisa de atos (F93 s4)

> A fatia é de conteúdo: 8 das 11 bases mudam, e nenhum programa muda. O texto inteiro está num anexo, já ensaiado numa cópia do
> repositório. Cada mudança deixa no `log.md` o antes, o depois, a fonte e o motivo.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL_s4 |
| **Código** | F93.1/s4 |
| **Date** | 2026-12-29 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md](./DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md) |
| **Protótipo** | [s4-prototipo.patch](../anexos/F93/s4-prototipo.patch), o texto completo de cada mudança, menos as 2 sementes, que são geradas |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 texto oficial (28 e 29/12/2026)          sdd/kb/<base>/                          skill dos revisores        base do aluno
 ┌──────────────────────────┐   ┌───────────────────────────────────┐   semente   ┌──────────────┐  decidir  ┌──────────┐
 │ DOU · CFC · AGU · CGIBS  │──▶│ rules/      11 regras             │────────────▶│ nbc-kb.json  │──────────▶│ item por │
 │ NFS-e · Receita          │   │ CATALOGO    tipo, fonte, SHA-256  │             │ rtc-kb.json  │ um por um │ item, com│
 └──────────────────────────┘   │ index.md    alerta, última        │             └──────────────┘           │ o antes e│
              │                 │             pesquisa, alterados   │                                        │ o depois │
              │                 │ log.md      antes · depois · por quê│                                      └──────────┘
              │                 │ registro-captura-2026-12-29.txt   │
              │                 └───────────────────────────────────┘
              └──▶ conferência em contexto fresco (8 regras + 21 que citam as NBC relidas, 3 delas corrigidas) ──▶ evidência com a impressão do texto
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/kb/rtc-*` (2 bases) | 5 regras, 9 rótulos, 5 fontes novas, alerta do adiamento, legenda dos tipos | Markdown |
| `sdd/kb/nbc-*` (6 bases) | 3 regras novas, 3 corrigidas, 1 fonte nova, 3 normas relidas, 2 rótulos | Markdown |
| `tests/test_f93_bases_s4.py` | 30 testes, AT-001 a AT-014; instala a base da v2.75.0 e roda os 2 revisores | unittest, stdlib |
| sementes das 2 skills | geradas pelo comando `semente` de cada revisor | JSON |
| 2 conferências, na pasta de evidências | o que um agente em contexto fresco leu, regra por regra | JSON |

---

## Key Decisions

### Decision 1: O conteúdo entra por anexo, uma base por tarefa

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** a base só passa no validador com regra, catálogo, índice, log e `RULE_MAP.md` coerentes. Uma tarefa por arquivo deixaria
a base reprovada no meio.

**Premissas:**
- o File Manifest aceita pasta como arquivo de uma tarefa — origem: codigo `sdd/bin/sdd-drive.sh` (`linhas_do_manifest`) · estado: conferida
- as sementes saem iguais em qualquer máquina — origem: codigo `tests/test_f93_bases_s4.py` (AT-011) · estado: conferida

**Choice:** cada tarefa aplica no repositório o trecho do anexo de uma pasta (`git apply --include`). As sementes ficam fora do anexo:
o comando `semente` as gera depois das bases.

**Rationale:** o texto que foi conferido e ensaiado é o que entra, sem reescrita.

**Alternatives Rejected:**
1. O executor redige cada texto - o texto novo não teria passado pela conferência.
2. Uma tarefa única - um erro numa base desfaria as outras.

**Consequences:**
- mudar uma regra depois da conferência reprova o AT-006 ou o AT-014, e a regra é conferida de novo.
- as duas sementes são geradas e gravadas no Build (tarefas 12 e 13), mas ficam fora do material da revisão externa, porque são cópia
  das bases em JSON, com cerca de 900 KB de diff: quem prova que são iguais é `semente . --conferir`, no Verify Gate, no AT-011 e em
  `sementes-conferidas.log`.

---

### Decision 2: A regra não tem link para outra regra que chega à parte

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o aluno decide item por item. No ensaio, as 2 regras da NBC TG 52 tinham link uma para a outra, e trazer só uma deixou a
base dele reprovada por link quebrado.

**Choice:** a regra nova cita a outra pelo código, em texto.

**Rationale:** a base do aluno passa no validador depois de cada decisão, em qualquer ordem (AT-008).

**Alternatives Rejected:**
1. Juntar as 2 regras - misturaria quem pode optar com o que fazer ao optar.
2. Ensinar o programa a levar a regra vizinha - muda o programa, fora do escopo.

**Consequences:**
- quem lê precisa procurar a outra regra pelo código; o `RULE_MAP.md` tem as duas.

---

### Decision 3: A página "Documentação Atual" da NFS-e é relida, com a versão nova

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** a R2 passa a se apoiar no texto de abertura da página. A base tinha a versão de 18/12/2026; a frase sobre os 2 endereços
de produção não está na cópia arquivada de 08/12, e a leitura de 19/12 só guardou a soma do JSON da página.

**Choice:** `[auto]` a linha `NFSE-PAG-DOCATUAL` passa para a versão de 24/12/2026, com data e SHA-256 novos; os valores antigos ficam
no `log.md`. A linha entrou na spec na v1.2.

**Rationale:** a regra confirmada aponta para o texto que foi lido de verdade.

**Alternatives Rejected:**
1. Manter a linha antiga - a prova da regra seria um texto que ninguém pode mostrar.

**Consequences:**
- a página não tem cópia permanente desta versão; o registro de captura diz isso.
- para desfazer: voltar a linha do catálogo e a R2 ao texto da v2.75.0.

---

### Decision 4: O aluno que já tem a base recebe regras e atos, não as linhas de norma

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o programa leva a regra, os atos que ela cita e as fontes que faltam. Linha de norma que o aluno já tem não é trocada
(AT-012 da s3), e índice, conceitos e padrões não têm decisão por item.

**Choice:** nada muda no programa. A R8 diz no próprio texto que os itens entraram pela Revisão NBC 33 e que a cópia de 2025 não os
traz. O aviso da release lista o que não chega por item: o alerta do adiamento, a linha "Última pesquisa" e as linhas das NBC TG 12, 36
e 40 e da página da NFS-e.

**Rationale:** quem traz a R8 e abre a cópia antiga entende por que não acha o item 30A.

**Alternatives Rejected:**
1. Id novo para as normas relidas - 20 regras iguais apareceriam como mudadas.

**Consequences:**
- a base do aluno fica válida, com a norma apontando para a cópia antiga até ele acertar com a `sdd-kb`.

---

### Decision 5: O histórico guarda a soma inteira, e a trava de números longos a aceita

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o AT-013 pede o SHA-256 antigo no `log.md`. Um teste da F79 barra 11 dígitos seguidos na semente, menos em carimbo do
Internet Archive e em soma de 64 caracteres do catálogo.

**Choice:** a exceção da soma de 64 caracteres passa a valer também para `log.md`. Outro número longo continua barrado.

**Rationale:** uma soma no log é tão inofensiva quanto a mesma soma no catálogo.

**Alternatives Rejected:**
1. Cortar a soma em pedaços - ninguém conseguiria comparar com o arquivo.

**Consequences:**
- a trava olha 2 arquivos por base, e não 1.

---

### Decision 6: As provas de conteúdo valem enquanto a s4 é a última a mexer na base

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** a F87 s6 e a curadoria vão mudar essas bases. Um teste que fixa o texto de hoje reprovaria a mudança legítima de amanhã.

**Choice:** quando a base ganha entrada posterior no `log.md`, o teste deixa de cobrar o texto exato dela e segue cobrando o que é
permanente: log só cresce, registro de captura não muda, limites da semente, ensaio e validador.

**Rationale:** a prova da fatia não vira trava das próximas.

**Alternatives Rejected:**
1. Apagar o teste depois da release - perderia as conferências permanentes.

**Consequences:**
- sem a tag v2.75.0 na cópia local, a comparação é pulada; na CI, a falta da tag reprova.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f93_bases_s4.py` | Create | 30 testes, AT-001 a AT-014 | (general) | None |
| 2 | `tests/test_f79_nbc_review.py` | Modify | soma de 64 caracteres aceita no `log.md` | (general) | None |
| 3 | `sdd/kb/rtc-documentos-fiscais/` | Modify | R1 a R4, 4 rótulos, 4 fontes novas, 1 relida, legenda, alerta | (general) | 1 |
| 4 | `sdd/kb/rtc-legislacao/` | Modify | R5, 5 rótulos, 2 fontes novas, legenda, alerta | (general) | 1 |
| 5 | `sdd/kb/nbc-quadro-geral/` | Modify | R6 e R7, NBC TG 52, correspondência, em consulta | (general) | 1 |
| 6 | `sdd/kb/nbc-instrumentos-financeiros/` | Modify | R8, R11 e NBC TG 40 relida | (general) | 1 |
| 7 | `sdd/kb/nbc-grupos-e-investimentos/` | Modify | R9, R10 e NBC TG 36 relida | (general) | 1 |
| 8 | `sdd/kb/nbc-receitas-e-passivos/` | Modify | NBC TG 12 relida | (general) | 1 |
| 9 | `sdd/kb/nbc-demonstracoes-contabeis/` | Modify | rótulo da Orientação CFC 1 | (general) | 1 |
| 10 | `sdd/kb/nbc-pequenas-e-micro/` | Modify | rótulo da Orientação CFC 1 | (general) | 1 |
| 11 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/` | Create | as 2 conferências contra o texto oficial | (general) | 3, 4, 5, 6, 7, 8 |
| 12 | `.agents/skills/sdd-nbc-review/` | Modify | semente gerada e versão 1.4.0 | (general) | 2, 5, 6, 7, 8, 9, 10 |
| 13 | `.agents/skills/sdd-rtc-review/` | Modify | semente gerada e versão 1.4.0 | (general) | 3, 4 |
| 14 | `MANIFEST.txt` | Modify | o teste novo no pacote | (general) | 1 |

**Total Files:** 14

## Como fazer e como conferir cada tarefa

Aplicar, da raiz: `git apply --include='<caminho>*' sdd/anexos/F93/s4-prototipo.patch`. Testar:
`python3 -B -m unittest discover -s tests -p test_f93_bases_s4.py -k <teste>`.

| Tarefa | Está pronta quando |
|---|---|
| 1 | os testes rodam; o vermelho por conteúdo que ainda não existe é o esperado: marque e escreva a contagem no commit |
| 2 | `test_f79_nbc_review.py` verde |
| 3 a 10 | `validate_kb.py <base>` sem `FAIL`; a pasta igual à do anexo |
| 11 | verdes `at006` e `at014` |
| 12, 13 | aplicar o anexo **e** gerar a semente (`nbc_review.py semente .` ou `rtc_review.py semente .`); `semente . --conferir` verde. Na 13, `check-versions.py --base v2.75.0` verde |
| 14 | os 30 testes verdes; `publish-gate` verde sobre o pacote montado |

---

## Recuperação

| # | Efeito | Como desfazer | Reversível? |
|---|---|---|---|
| 3 | bases novas publicadas nas 2 sementes | `git revert` do commit da release e versão nova; a base do aluno só muda com a decisão dele | sim |
| 12 | regra que o aluno já trouxe | o texto que saiu fica em `sdd/*_SEMENTE.md`, e o git do projeto dele guarda a versão anterior | sim |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | o validador e os 2 revisores rodam como na máquina do aluno; o sentido é conferido por agente fresco (AT-006, AT-014) |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | Decision 5; a semente escapa os números, e `publish-gate` roda sobre o pacote |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | tarefa 14 |
| Versão em lugar esquecido | LM-061 | ✔ tratado | `check-versions.py` com a última tag e a procura por `1.3.0` nas 2 skills e nos testes |

---

## Contrato de aceite

N.A. — uma camada só: textos das bases, a semente gerada deles e os testes.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 14 | Markdown, JSON e Python stdlib; nenhum agente especialista do projeto cobre as bases |

---

## Code Patterns

O que os testes leem e não pode mudar de forma:

```text
## [2026-12-29] ingerir | Pesquisa de atos de 2026-12-28

- mudança `<ID>`: antes: <…>; depois: <…>; fonte: <…>; data: AAAA-MM-DD; por: <quem>; motivo: <…>
```

```text
- `<ID>`: método: <como a soma foi feita>; cópia permanente: <https://… ou não existe>
```

A primeira fica no `log.md`; a segunda, no registro de captura (RTC) ou no catálogo (NBC).

---

## Formas de dado que os testes reconhecem

Cada forma tem um caso certo e um errado no arquivo de teste.

| Padrão | Formas aceitas | Recusadas |
|---|---|---|
| linha de catálogo | 8 células, com ou sem espaço em volta | cabeçalho, traços, outro número de células |
| SHA-256 | 64 caracteres de 0-9 e a-f | travessão, soma cortada, maiúscula |
| linha de mudança no log | os 6 campos preenchidos, na ordem | falta de campo, campo vazio |
| cópia permanente | endereço `http(s)://` ou "não existe" | vazio |
| id de ato | letras sem acento, números, `.`, `_`, `-` | acento, espaço, caractere de controle |

---

## Data Flow

```text
1. fonte baixada → texto lido → regra e linha do catálogo, com SHA-256, data e método
   │
2. agente fresco confere cada regra no texto oficial → evidência com a impressão do texto
   │
3. bases → semente → versão nova da skill
   │
4. aluno: novidades → decide item por item → a base dele passa no validador depois de cada um
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| sites oficiais (DOU, CFC, AGU, CGIBS, NFS-e, Simples Nacional) | leitura uma vez, antes do Build; nenhum teste usa a internet | nenhuma |
| robô mensal do CFC (`scripts/nbc_cfc.py`) | lê os catálogos NBC novos, sem mudança no robô | nenhuma |

---

## Segurança

| Item | Decisão do DEFINE | Como o DESIGN atende |
|---|---|---|
| S18, instrução escondida em conteúdo externo | já atendido | o texto baixado foi tratado como dado e resumido na regra; nada dele foi executado, e o registro de captura diz isso |
| S17, caractere de controle | já atendido (AT-010) | o teste reprova id com caractere de controle nas 2 sementes |

---

## Desempenho

N.A. — sem banco de dados.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Conteúdo | AT-001 a AT-007, AT-012, AT-013 | `tests/test_f93_bases_s4.py` | unittest; compara com a tag v2.75.0 | 11 regras, 11 rótulos, 11 fontes |
| Comportamento | AT-008, AT-009 | idem | os 2 revisores e o validador por subprocess | 8 ordens por revisor |
| Limites da semente | AT-010 | idem | casos errados fictícios | os 7 limites da s3 |
| Não regressão | AT-011 | idem | hash das regras e das bases fora da lista | 11 bases |
| Conferência de conteúdo | AT-006, AT-014 | 2 JSON de evidência | agente em contexto fresco, com o texto oficial | 21 + 8 regras |
| Testes que já existiam | revisores, robô do CFC, bases | 6 módulos, no Verify Gate | unittest | todos verdes |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| trecho do anexo não aplica | a base mudou na `main` depois do desenho: parar, com `bloqueio:` | Depois de refazer o anexo |
| regra diverge do texto oficial | corrigir o texto e conferir de novo só aquela regra | Sim |
| fonte mudou no site | o robô mensal avisa; a base guarda a data e a soma do que foi lido | N.A. |

---

## Configuration

N.A. — nenhuma chave nova.

---

## Observability

N.A. — a trilha é o `log.md` de cada base, versionado no git.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| — | revisão externa do DESIGN dispensável: 2 arquivos novos, sem superfície de segurança | — | — | `sdd-fluxo.sh review-design`, 2026-12-29 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-29 | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-drive sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`
