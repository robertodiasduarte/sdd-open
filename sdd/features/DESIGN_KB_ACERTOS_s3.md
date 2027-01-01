# DESIGN: Starter com a sdd-kb nova e tabela de preços em dia (F107 s3)

> Quatro linhas de preço, uma lista de teste, dois relatórios refeitos e uma geração do Starter por programa. O conferidor e as
> mudanças de texto estão num anexo já ensaiado.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s3 |
| **Código** | F107.1/s3 |
| **Date** | 2026-12-31 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_KB_ACERTOS_s3.md](./DEFINE_KB_ACERTOS_s3.md) |
| **Protótipo** | [s3-prototipo.patch](../anexos/F107/s3-prototipo.patch): conferidor, teste final, preços e lista de modelos |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 página oficial ──▶ fonte-precos.md ──▶ sdd/precos/*.tsv ──▶ custo-feature.sh ──▶ CUSTO_KB_ACERTOS_s1 e _s2
                                              │                                          │
                                              └──────────────┬───────────────────────────┘
                                                             ▼
 tag v2.79.0 ──▶ gerar-starter.py ──▶ clone do Starter ──▶ gate.sh (conferir.py + módulos de custo e do gerador)
                                              │
                                              ▼  só na publicação, depois do gate
                                   main do sdd-starter ──▶ workflow dele ──▶ Release v1.6.3
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/precos/` | preço público por modelo, em duas tabelas | TSV |
| `conferir.py` | AT-001 a AT-009 | Python 3.9, stdlib |
| `gate.sh` | roda tudo em paralelo, uma classe de teste por processo | bash 3.2 |
| clone do Starter | recebe a geração e fica num commit local até a publicação | git |

---

## Key Decisions

### Decision 1: O conferidor mora na pasta de evidências

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-31 |

**Context:** o teste confere números com data (preço de 2026-12-31, v1.6.2, v2.79.0). Em `tests/`, reprovaria na próxima mudança de preço.

**Premissas:**
- mudar `sdd/bin/` publica uma versão — origem: codigo `.github/workflows/release.yml` · estado: conferida
- `sdd/reports/` fica fora do pacote — origem: codigo `.gitattributes` · estado: conferida

**Choice:** `conferir.py` e `gate.sh` em `sdd/reports/evidence/KB_ACERTOS_s3/`; em `tests/`, só a lista de modelos que já existia muda.

**Rationale:** prova desta entrega não vira regra permanente da suíte, e a fatia não gera versão do SDD Open.

**Alternatives Rejected:**
1. `sdd/bin/gates/` — rejeitada porque geraria uma versão nova só por causa do teste
2. módulo novo em `tests/` — rejeitada porque fixaria preço datado na suíte

**Consequences:** a CI não repete estes critérios depois; ela segue conferindo a forma da tabela e a lista de modelos.

### Decision 2: O Starter é conferido contra uma segunda geração

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-31 |

**Context:** o Starter não se edita à mão, e o `check-gerado.py` dele só compara com o próprio `GERADO.txt`.

**Premissas:**
- o gerador dá sempre o mesmo resultado para a mesma tag — origem: dados, duas gerações no ensaio, iguais · estado: conferida

**Choice:** gerar de novo, da v2.79.0, num clone na v1.6.2, e comparar o commit inteiro, arquivo por arquivo.

**Rationale:** acusa edição à mão mesmo que alguém também acerte o `GERADO.txt`, e acusa outra tag.

**Alternatives Rejected:**
1. só o `check-gerado.py` — rejeitada porque confia no arquivo que veio junto
2. comparar por lista de arquivos escrita à mão — rejeitada porque envelhece

**Consequences:** cada conferência gera o Starter 3 vezes, em segundos e sem internet.

### Decision 3: A versão do Starter é a automática

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-31 |

**Context:** o Starter tem dois caminhos: envio à main (o workflow soma 1 na última casa) ou tag manual, para mudança maior.

**Premissas:**
- o envio que muda `skills/` publica sozinho — origem: codigo `.github/workflows/auto-release.yml` do Starter · estado: conferida

**Choice:** envio à main, com a v1.6.3 criada pelo workflow.

**Rationale:** nenhuma skill nova e nenhuma quebra; a v1.6.2, com duas skills novas, saiu pelo mesmo caminho.

**Alternatives Rejected:**
1. tag manual v1.7.0 — rejeitada porque anunciaria uma mudança maior do que a que existe

**Consequences:** o envio é a publicação. Por isso é o último passo, depois do teste final e da revisão.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/reports/evidence/KB_ACERTOS_s3/conferir.py` | Create | AT-001 a AT-009; com `gate.sh` | (general) | None |
| 2 | `sdd/precos/precos.tsv` | Modify | 2 linhas novas; com `sdd/precos/precos-cache.tsv` e a lista de `tests/test_f41_custo_da_frente.py` | (general) | 1 |
| 3 | `sdd/reports/CUSTO_KB_ACERTOS_s1.md` | Modify | AT-005; com `sdd/reports/CUSTO_KB_ACERTOS_s2.md` | (general) | 2 |
| 4 | `sdd/reports/evidence/KB_ACERTOS_s3/STARTER.md` | Create | registro da geração: tag, commit local, o que mudou, conferências | (general) | 1 |

**Total Files:** 4

## Como fazer e como conferir cada tarefa

Da raiz do SDD Open. Anexo que não encaixa é sinal de que a main mudou: pare.

| Tarefa | Como fazer | Está pronta quando |
|---|---|---|
| 1 | `git apply --include='sdd/reports/evidence/KB_ACERTOS_s3/*' sdd/anexos/F107/s3-prototipo.patch` | `conferir.py AT001 AT002 AT003 AT005` reprova por preço que ainda não existe; AT004 e AT009 passam |
| 2 | `git apply --include='sdd/precos/*' --include='tests/*' sdd/anexos/F107/s3-prototipo.patch` | `conferir.py AT001 AT002 AT003 AT004 AT009` verde, e a classe `AT006Precos` do módulo de custo |
| 3 | `bash sdd/bin/custo-feature.sh KB_ACERTOS_s1` e o mesmo com `KB_ACERTOS_s2` | `conferir.py AT005` verde |
| 4 | clone do `sdd-starter` em `$HOME/rdd-worktrees/sdd-starter-f107`, branch `f107-s3` na `v1.6.2`; `python3 scripts/gerar-starter.py --tag v2.79.0 <clone>`; commit no clone, **sem enviar** | `conferir.py AT006 AT007 AT008` verde |

Mensagem do commit no Starter, no molde das anteriores: `feat: 25ª geração a partir do sdd-open v2.79.0 (sdd-kb 2.6.0: exemplo de NF-e
corrigido, artigo oficial em cada ato e aviso de CPF sem pontuação)`.

---

## Recuperação

| # | Efeito | Como desfazer | Reversível? |
|---|---|---|---|
| 2 | custo nominal passa a aparecer | `git revert` do commit | sim |
| 4 | na publicação, a Release v1.6.3 fica pública | `git revert` no Starter e novo envio, que publica a v1.6.4 com o texto anterior | sim |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | o preço é provado rodando o programa de custo; o Starter, gerando de novo |
| Asserção que não avalia nada | LM-002 | ✔ tratado | vermelho medido antes: 1, 2, 3, 5, 6 e 8 reprovam; 4, 7 e 9 protegem o que existe |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | os relatórios têm até 9 dígitos por número; `docs-varredura.sh` antes do envio |
| Módulos ao mesmo tempo derrubam teste de tempo | LM-031 | ✔ tratado | 6 processos em 12 núcleos; ensaio verde |
| Texto de skill que o Starter gera | LM-035, LM-053 e LM-088 | N.A. | nenhuma skill muda aqui; a geração da v2.79.0 já passou |
| Teste que se pula sem histórico do git | LM-080 | ✔ tratado | sem a tag ou sem o Starter, o critério reprova; nenhum se pula |
| Execução verde sem teste rodado | LM-099 | ✔ tratado | depois do envio, conferir que a tarefa `gate` rodou |

Varredura em 2026-12-31 por precos, starter, custo-feature, publish-gate, evidence e HOME.

---

## Contrato de aceite

N.A. — uma camada só: tabelas, relatórios e pacote gerado.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 4 | TSV, Python stdlib e git; nenhum agente especialista cobre isto |

---

## Code Patterns

O apoio dos testes de custo já existe: classe `Base` em `tests/test_f41_custo_da_frente.py`; o conferidor a importa, sem copiar.

---

## Data Flow

```text
1. conferidor (vermelho) → preços → relatórios refeitos (verde nos AT-001 a AT-005)
2. tag v2.79.0 → Starter gerado num clone → commit local (verde nos AT-006 a AT-008)
3. teste final → revisão → envio do SDD Open → envio do Starter → Release v1.6.3 conferida
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| página de preços da Anthropic | lida no Define; nenhum teste usa a internet | nenhuma |
| repositório `sdd-starter` | clone na tarefa 4; envio só na publicação | a do git de quem conduz |

---

## Interfaces entre camadas

N.A. — uma camada só.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Critérios | AT-001 a AT-009 | `conferir.py` | unittest | 9 de 9 |
| Regressão | custo (F23 e F41) e gerador do Starter | 5 módulos de `tests/` | unittest, uma classe por processo | 200 testes verdes |

**Ensaio de 2026-12-31**, num clone: 55 partes, 6 com falha antes da mudança e 0 depois.

**Sabotagens** (o Build repete cada linha numa cópia descartável; as linhas do Starter, numa cópia do clone, com commit):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/precos/precos-cache.tsv` | `claude-opus-5-6	0.20	8` | `claude-opus-5-6	0.50	8` | nominal errado |
| `AT-002` | `sdd/precos/precos.tsv` | `claude-sonnet-5-6	2	10` | `claude-sonnet-5-6	3	10` | valor diferente do da página |
| `AT-003` | `sdd/precos/precos.tsv` | `claude	claude-opus-5-6	` | `claude	claude-haiku-5-5	` | o haiku ganhou preço |
| `AT-004` | `sdd/precos/precos.tsv` | `claude-opus-4-8	5	25` | `claude-opus-4-8	4	25` | preço antigo mudou |
| `AT-005` | `sdd/reports/CUSTO_KB_ACERTOS_s1.md` | `| 18.9040 |` | `| n/d |` | total sem valor |
| `AT-006` | Starter: `skills/sdd-define/SKILL.md` | `name: sdd-define` | `name: sdd-defina` | outra skill mudou |
| `AT-007` | Starter: `skills/sdd-kb/SKILL.md` | `version: "2.6.0"` | `version: "2.5.0"` | a CI do Starter reprova |
| `AT-008` | `sdd/reports/evidence/KB_ACERTOS_s3/conferir.py` | `if a.get(c) != b.get(c)]` | `if False]` | a edição à mão passou |
| `AT-009` | `sdd/reports/evidence/KB_ACERTOS_s3/conferir.py` | `ARQUIVOS = [` | `ARQUIVOS = ["sdd/bin/custo-feature.sh", ` | a fatia geraria versão |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| sem o clone do Starter, ou com mudança fora do commit | AT-006 a AT-008 reprovam e dizem o motivo | No |
| versão nova do SDD Open antes do envio | parar e perguntar de qual tag gerar | No |
| workflow do Starter reprova | nenhuma Release sai; ler o log antes de repetir | No |

---

## Configuration

N.A. — só a variável opcional `SDD_STARTER_CLONE`, lida pelo conferidor.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo; o envio usa o git de quem conduz.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — os executores não enviam nada.
4. **Cabeçalhos e CORS do host:** N.A. — sem página nem servidor.
5. **Itens aplicados no Define:** nenhum.

---

## Desempenho

N.A. — sem banco de dados.

---

## Observability

N.A. — nada roda em servidor.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-31 | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_KB_ACERTOS_s3.md`
