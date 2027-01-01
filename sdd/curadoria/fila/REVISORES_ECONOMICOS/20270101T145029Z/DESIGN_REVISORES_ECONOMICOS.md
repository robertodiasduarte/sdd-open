# DESIGN: Revisores econômicos (o conserto da sugestão)

> Como o diagnóstico passa a sugerir só modelo medido, por papel, conforme os agentes que a pessoa tem

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | REVISORES_ECONOMICOS |
| **Date** | 2026-12-31 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_REVISORES_ECONOMICOS.md](./DEFINE_REVISORES_ECONOMICOS.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd/review/sugestoes.tsv ──┐  (papel → modelo medido)
 sdd/review/precos.tsv ─────┤
 sdd/review/registry.tsv ───┤
 agentes no PATH ───────────┼─▶ diagnosticar.sh [--agente <quem constrói>] ─▶ par sugerido · custo comum · aviso
 git config / config.yaml ──┘              (só lê)                                     │
                                                                                       ▼
                                                        SKILL.md conduz a conversa ─▶ OK ─▶ --gravar (sem mudança)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sugestoes.tsv` | diz, por papel, o modelo que a medição aprovou, com a evidência e a data | TSV |
| `diagnosticar.sh` | monta o par conforme os agentes, estima o custo comum e avisa do mesmo agente | bash 3.2 + Python 3.9 |
| Textos da skill | a pergunta do caminho, o limite mensal, os exemplos | Markdown |

---

## Key Decisions

### Decision 1: A sugestão vem de uma tabela por papel, não da ordem de outra tabela

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-31 |

**Context:** hoje o auditor sugerido é "o primeiro outro modelo do `precos.tsv`", e o revisor é o modelo padrão do registry. Nenhum
dos dois diz para que papel o modelo serve; foi assim que o modelo eliminado virou sugestão.

**Premissas:**
- `init` e `upgrade` copiam todo arquivo do MANIFEST — origem: codigo `bin/sdd-open.sh:1109` · estado: conferida
- mudar o modelo do registry mudaria também o 2º revisor e o desempate — origem: codigo `sdd/bin/adversarial-review.sh:559` · estado: conferida

**Choice:** `sdd/review/sugestoes.tsv`, 5 colunas (papel, engine, modelo, evidência, data), com `revisor` e `auditor`. Tabela ausente
ou ilegível, linha com outra contagem de colunas, engine que não é do OpenRouter no registry, ou papel sem linha ⇒ sem sugestão para o
papel, e a saída manda atualizar. Papel repetido: vale a primeira linha.

**Rationale:** a próxima medição troca uma linha; nenhum arquivo de preço ou de engine passa a decidir papel.

**Alternatives Rejected:**
1. Inverter o par e pôr o `gpt-6.1-sol` no topo do `precos.tsv` — a ordem continuaria decidindo o papel, e um projeto com a tabela antiga sugeriria o eliminado como revisor
2. Escrever os modelos dentro do script — a regra da skill é modelo só das tabelas do pacote
3. Coluna nova no registry — ele tem 9 colunas fixas e é lido por outros programas

**Consequences:** um arquivo a mais no pacote; quem editou o `precos.tsv` fica sem o preço novo e vê "preço desconhecido".

---

### Decision 2: O par depende de quantos agentes há e de qual deles constrói

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-31 |

**Context:** 0, 1 e 2 ou mais agentes pedem pares diferentes, e o script não sabe quem constrói.

**Premissas:**
- o `--gravar` aceita um nome de cada tipo — origem: codigo `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh` (modo `gravar`) · estado: conferida
- com um agente revisando e o OpenRouter auditando, não há 2º revisor — origem: codigo `sdd/bin/adversarial-review.sh:559`, e `--dry-run` de 2026-12-31 · estado: conferida

**Choice:** a skill passa `--agente <nome>`, aceito no diagnóstico e no `--testar`.
- 0 agentes: revisor e auditor da tabela.
- 1 agente: ele revisa, e o auditor é o da tabela.
- 2 ou mais: revisor = o primeiro da lista que não é o que constrói; auditor = o primeiro dos outros. Nos dois, cobrança `assinatura`
  vem antes de `desconhecida`.
- Com 1 ou mais agentes, uma segunda linha mostra o par só pelo OpenRouter, com o custo, para quem preferir. Se um modelo dele é da empresa
  de um agente instalado (o `gpt-6.1-sol` e o codex), a linha diz que não o sugere e por quê: seria pagar pela mesma visão.
- Nome fora das engines de CLI do registry vale "outro". Sem `--agente`, o aviso de mesmo agente sai condicional ("se for o <agente> que
  constrói").
- O aviso só sai com os dois slots vazios e exatamente 1 agente.

- O `--testar` confere só os modelos do OpenRouter que estão nos slots ou, com eles vazios, no par sugerido.

**Rationale:** quem constrói não revisa quando há escolha; sem escolha, a pessoa é avisada.

**Alternatives Rejected:**
1. Descobrir o agente por variável de ambiente — cada agente tem a sua, e nenhuma é contrato
2. Preferir como auditor o agente de cobrança desconhecida, para o construtor não auditar — pode custar sem aviso; o DEFINE pôs a assinatura antes

**Consequences:** com 2 agentes, quem constrói audita; o auditor continua diferente do revisor.

---

### Decision 3: Agente e modelo da mesma empresa nunca formam o par sugerido

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-31 |

**Context:** o codex usa o `gpt-6.1-sol`. Uma medição futura pode pôr um modelo da `openai/` como auditor na tabela.

**Premissas:**
- o identificador do OpenRouter começa pela empresa (`openai/`, `anthropic/`, `google/`) — origem: documentado https://openrouter.ai/api/v1/models · estado: conferida

**Choice:** mapa fixo agente → prefixo (`codex` → `openai/`, `claude` → `anthropic/`, `gemini` → `google/`). Auditor da tabela com o
prefixo do agente que revisa ⇒ sem sugestão de auditor, com o motivo.

**Rationale:** vale mesmo sem saber o modelo que a CLI usa por dentro.

**Alternatives Rejected:**
1. Ler o modelo padrão da CLI — a configuração pode não dizê-lo, e a regra falharia calada

**Consequences:** só a sugestão muda; o `--gravar` e a revisão seguem aceitando o que a pessoa escolher, como o DEFINE deixou.

---

### Decision 4: Estimativa pelo tamanho comum medido

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-31 |

**Context:** a conta de hoje supõe a entrada cheia e escreve "até"; em dezembro, 19 de 59 revisões pagas passaram dela.

**Premissas:**
- medianas: revisor 59 mil de entrada e 3,7 mil de saída (36 revisões); auditor 54 mil e 12 mil (11) — origem: dados `META.txt` das revisões deste repositório · estado: conferida
- a entrada do `gpt-6.1-sol` é cobrada como gravação de cache — origem: codigo `sdd/evals/SDD_EVAL_REVIEW/precos.tsv:4` · estado: conferida

**Choice:** revisor 60 mil + 4 mil; auditor 55 mil + 12 mil; soma em `Decimal`, arredondada uma vez, no total, ao centavo mais próximo
(`ROUND_HALF_UP`); abaixo de um centavo, "menos de US$ 0,01". Preço ausente, ilegível, negativo ou não finito de qualquer papel pago ⇒
nenhuma estimativa, e a saída diz qual modelo está sem preço. Texto: "numa mudança comum, ≈ US$ X por
revisão; mudança muito grande pode passar de 10 vezes isso". Só entram os papéis pagos por uso; par só de agentes diz que usa a cota
de cada um. Preço do `gpt-6.1-sol` no `precos.tsv`: US$ 2,50 e US$ 10.

**Rationale:** 0,19 + 0,03 = US$ 0,22, contra 0,23 medidos; só o auditor, US$ 0,03, igual ao medido.

**Alternatives Rejected:**
1. Medir a mudança da frente atual — quem configura, em geral, ainda não tem mudança

**Consequences:** projeto muito diferente erra a estimativa; o texto avisa.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f108_revisores_economicos.py` | Create | os 11 ATs, vermelhos antes do código | (general) | None |
| 2 | `sdd/review/sugestoes.tsv` | Create | modelo medido por papel | (general) | None |
| 3 | `sdd/review/precos.tsv` | Modify | entra o `gpt-6.1-sol`; data nova nos outros 2 | (general) | None |
| 4 | `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh` | Modify | `--agente`, par, aviso, estimativa, frases | (general) | 1, 2, 3 |
| 5 | `tests/test_f28_revisores.py` | Modify | o que fixava o par e a estimativa antigos | (general) | 4 |
| 6 | `.agents/skills/sdd-configurar-revisores/SKILL.md` | Modify | o caminho novo, o aviso, versão 1.1.0 | (general) | 4 |
| 7 | `.agents/skills/sdd-configurar-revisores/references/como-falar.md` | Modify | exemplos 1 e 3, Status | (general) | 6 |
| 8 | `.agents/skills/sdd-configurar-revisores/references/PASSO_A_PASSO.md` | Modify | limite de US$ 5 por mês | (general) | 6 |
| 9 | `.agents/skills/sdd-configurar-revisores/evals/cases.json` | Modify | o cenário de um agente só | (general) | 6 |
| 10 | `.agents/skills/sdd-configurar-revisores/manifest.json` | Modify | caminhos implementados | (general) | 6 |
| 11 | `docs/adversarial-review.md` | Modify | de onde vem o par | (general) | 4 |
| 12 | `docs/pt-BR/adversarial-review.md` | Modify | idem | (general) | 4 |
| 13 | `docs/pt-BR/guia-do-aluno.md` | Modify | o caminho de um agente só | (general) | 6 |
| 14 | `MANIFEST.txt` | Modify | o arquivo novo | (general) | 2 |

**Total Files:** 14

---

## Recuperação

N.A. — nenhum efeito persistente: só arquivos do pacote, desfeitos por `git revert`.

---

## Landmines aplicáveis

Varredura de 2026-12-31 (`openrouter`, `precos.tsv`, `skill`, `diagnosticar`).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Modelo do OpenRouter que passa do teto é cobrado sem resposta | `LM-010` | ✔ tratado | os dois sugeridos têm falha medida abaixo de 5% |
| `SKILL.md` com teto de 500 linhas | `LM-038` | ✔ tratado | conferir com `wc -l` e `test_conversa` |
| Skill de fase não nomeia engine | `LM-055` | N.A. | nenhuma skill de fase muda |
| Versão da skill fixada em outros arquivos | `LM-061` | ✔ tratado | nenhum teste nem JSON fixa a 1.0.4; rodar `check-versions.py --base` |
| Palavras que o scanner da vitrine acusa | `LM-078` | N.A. | não é conserto de selo |
| Outra frente publica no meio | `LM-081` | ✔ tratado | `git fetch` e comparação antes do teste final e da release |

---

## Contrato de aceite

N.A. (1 camada: `layers:` vazio)

---

## Agent Assignment Rationale

N.A. — sem agente especialista; o Build faz direto.

---

## Code Patterns

O padrão é o próprio `diagnosticar.sh`: leitor de TSV como o de `PRECOS`, frases em `ESTADOS`, medidas em `medidas.append`. Candidato a
pattern: nenhum.

```python
EMPRESA = {"codex": "openai/", "claude": "anthropic/", "gemini": "google/"}

def par_sugerido(agentes, construtor):
    """(revisor, auditor, motivo): id de cada papel, ou None no que não tem sugestão, com o porquê."""
```

---

## Data Flow

```text
1. a skill roda diagnosticar.sh --agente <ela mesma>
2. o script lê a escolha gravada; se existe, nada é sugerido
3. sem escolha: conta os agentes, monta o par, põe o custo comum e o aviso
4. a skill mostra o caminho recomendado e pede o OK
5. --gravar grava, como antes
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| OpenRouter | 2 consultas de leitura no `--testar`, como antes | `OPENROUTER_API_KEY` do ambiente |

---

## Interfaces entre camadas

N.A. — `layers:` vazio.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | o script num projeto temporário, com agentes falsos | `tests/test_f108_revisores_economicos.py` | unittest | 11 de 11 ATs |
| Regressão | estados, chave, `--gravar`, `--testar` | `tests/test_f28_revisores.py`, `tests/test_f28_revisao_slots.py`, `tests/test_revisao.py` | unittest | tudo verde |

**Cobertura:** AT-001, AT-002 e AT-003, o par por número de agentes; AT-004 e AT-009, o aviso e o nome desconhecido; AT-005 e AT-006, a
recusa de sugerir; AT-007 e AT-011, a estimativa; AT-008, os textos; AT-010, a não regressão. Um teste ou mais por AT, com o número no nome.

**Sabotagens** (rodam o módulo `test_f108_revisores_economicos`):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-003` | `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh` | `if a != construtor` | `if True` | quem constrói vira revisor |
| `AT-005` | `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh` | `if len(c) != 5` | `if False` | linha quebrada vira sugestão ou erro |
| `AT-006` | `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh` | `"codex": "openai/"` | `"codex": "nenhuma/"` | o codex junto do modelo dele |
| `AT-011` | `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh` | `rounding=ROUND_HALF_UP` | `rounding=ROUND_UP` | a auditoria de US$ 0,03296 sai US$ 0,04 |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Tabela de sugestões ausente ou quebrada | sem sugestão, com o motivo e o `upgrade` | No |
| Modelo sem preço, ou preço ilegível | "preço desconhecido", com o nome do modelo, sem estimativa (AT-011) | No |

---

## Configuration

N.A. — nenhuma chave nova; `--agente` é argumento.

---

## Segurança

1. **Onde mora cada segredo:** `OPENROUTER_API_KEY` no ambiente, como antes; o script só confere se existe
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco
3. **Credencial de cada agente ou integração:** a chave da pessoa, com o limite mensal que o passo a passo passa a recomendar
4. **Cabeçalhos e CORS do host:** N.A. — sem site
5. **Itens aplicados no Define:** nenhum; S07, S11, S18 e S20 já atendidos

---

## Desempenho

N.A. — sem banco de dados: só arquivos de texto, bash e Python.

---

## Observability

N.A. — ferramenta local, sem log próprio.

---

## Advisor Ledger

Revisão no ledger da revisão (`sdd/reviews/LEDGER_REVISAO_REVISORES_ECONOMICOS.md`).

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-31 | design-agent | Initial version |
| 1.1 | 2026-12-31 | build-agent | revisão do código: o par alternativo também não junta agente e modelo da mesma empresa |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_REVISORES_ECONOMICOS.md`
