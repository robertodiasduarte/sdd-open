# DESIGN: Roteiro para medir e escolher os modelos da revisão (F106 s4)

> Um roteiro em Markdown conduz a medida do pedido à troca, e o programa ganha duas defesas: a medida que misturou modelos para e não
> recomenda, e a prova com valor de outro tipo é acusada pelo id certo.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s4 |
| **Date** | 2027-01-02 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW_s4.md](./DEFINE_SDD_EVAL_REVIEW_s4.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 mantenedor: "medir os revisores"
      ▼
 ROTEIRO.md ── 1 papel e modelos ── 2 preço ── 3 estimativa ──► [OK do gasto] ── 4 medir ── 5 ler a folha (só revisor)
      │                                                             │
      │                                             prova_revisor.py rodar
      │                                               └─ nome informado mudou? ─► para esse nome · exit 4
      ▼
 6 placar ── 7 cópia conferida ──► recomendação?
      │            └─ medida misturada ─► nenhuma recomendação
      ├─► [OK da tabela] ─► sdd/review/sugestoes.tsv + precos.tsv ─► (push só com outro OK: publica versão)
      └─► [OK da troca]  ─► diagnosticar.sh --gravar ─► git config deste computador
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md` | os passos da conversa, com os comandos e as perguntas | Markdown |
| `scripts/prova_revisor.py` | modelo informado: parada, aviso e contagem; campos da prova em texto | Python 3.9 |
| `scripts/prova_conferentes.py` | as mesmas defesas nos achados, nos pares e no placar dos dois papéis | Python 3.9 |

---

## Key Decisions

### Decision 1: O modelo de verdade é o nome informado, sem o provedor

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** AT-001 a AT-003. O nome pedido não prova quem respondeu.

**Premissas:**
- o OpenRouter informa `modelo via provedor`, e o Claude, o nome inteiro — origem: dados, as respostas das 5 medidas guardadas · estado: conferida
- o codex nunca informa o modelo — origem: codigo `sdd/bin/adapters/codex.sh:63` · estado: conferida

**Choice:** `quem_respondeu(r)` devolve o texto de `modelo_informado` antes de ` via `, ou `None`. `None` nunca conta como troca. O nome
informado não é comparado com o pedido, só com os outros do mesmo nome na medida.

**Rationale:** provedor diferente é rotina (até 13 para o mesmo modelo); modelo diferente invalida a nota.

**Alternatives Rejected:**
1. Comparar com o nome pedido - rejeitada porque `claude` nunca casaria, e um apelido do provedor pararia uma medida boa.

**Consequences:**
- no codex a troca não é detectável; o aviso da estimativa (Decision 3) e a linha "não informaram" do placar dizem isso

### Decision 2: A troca para aquele nome, e as respostas ficam

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** AT-001 e AT-002.

**Premissas:** nenhuma

**Choice:** a `Corrida` guarda o 1º nome informado, lido das respostas já gravadas quando a medida é retomada. Cada resposta é gravada e
depois comparada, dentro da trava da medida; nome diferente preenche `parou` e `misturou`. As chamadas em andamento terminam e são
guardadas. Com alguém misturado, `executar` sai com 4 mesmo que não falte chamada, e o próximo passo é "comece uma medida nova, com outro
`--id` e o nome inteiro", e não "rode o mesmo comando". O `placar` conta pelas respostas em disco, sem confiar na corrida: medida antiga
misturada, como a `desempate1`, também perde a recomendação.

**Rationale:** gastar mais numa nota que já não vale é perda certa; apagar resposta paga também.

**Alternatives Rejected:**
1. Só avisar e seguir - rejeitada porque a medida inteira seria repetida do mesmo jeito.
2. Aproveitar o grupo maior - rejeitada porque a nota sairia de um conjunto incompleto, escolhido depois de ver as respostas.

**Consequences:**
- uma mudança na última chamada também reprova a medida; é o correto

### Decision 3: O nome sem modelo é avisado, não recusado

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** AT-004.

**Premissas:**
- `claude`, `codex` e `gemini` têm `-` na coluna do modelo; `openrouter` tem um modelo fixo — origem: codigo `sdd/review/registry.tsv` · estado: conferida

**Choice:** na estimativa, para cada medido sem modelo: `⚠️ claude não fixa o modelo: ele pode mudar no meio da medida. Use o nome inteiro, na
forma claude:<modelo>.` O apelido `openrouter` segue recusado na medida com papel, como na s3.

**Rationale:** medir "o que a revisão usa hoje" com o nome genérico é um pedido legítimo; o risco fica dito antes do gasto.

**Alternatives Rejected:**
1. Recusar o nome genérico - rejeitada porque o DEFINE pede aviso, e quebraria a retomada de medida antiga.

**Consequences:**
- quem ignora o aviso ainda é parado pela Decision 2, menos no codex

### Decision 4: O tipo de cada campo da prova é conferido antes do uso

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** AT-005. Das 76 provas alteradas em cópia, 4 deram erro interno e 4 culparam `a1`, que estava certo, em vez do par errado.

**Premissas:**
- a falha nasce em `nomes()`, que lê a prova de todos os itens ao conferir um só — origem: codigo `scripts/prova_conferentes.py:113` · estado: conferida

**Choice:** `fora_do_texto(prova)` devolve `o campo <nome> da prova tem de ser texto`, para `modulo`, `teste`, `sem`, `patch` e `testes_de`;
campo ausente ou `null` segue para as regras atuais. É a primeira conferência da prova em casos, achados e pares. `nomes()` passa a pular
o que não é texto: o item errado é acusado na vez dele.

**Rationale:** uma função para os três arquivos; a mensagem diz o campo em vez do erro do Python ou do git.

**Alternatives Rejected:**
1. Capturar `AttributeError` em volta de tudo - rejeitada porque continuaria sem o id, ou com o id errado.

**Consequences:**
- o item errado deixa de ser procurado como "nome que entrega o gabarito" até ser corrigido; ele já reprova sozinho

### Decision 5: O roteiro é um texto com comandos que o teste executa

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** AT-006 a AT-009. Decisão do mantenedor: roteiro curto, fora do pacote.

**Premissas:**
- `sdd/evals/` fica fora do pacote e não dispara versão — origem: codigo `.gitattributes` e `.github/workflows/release.yml:36` · estado: conferida
- o saldo da conta só se lê na página de créditos ou com chave de gestão — origem: documentado `.agents/skills/sdd-configurar-revisores/references/PASSO_A_PASSO.md` §tabela de fontes · estado: conferida

**Choice:** `ROTEIRO.md`, até 120 linhas, com 9 passos:

| Passo | O que acontece | Pergunta |
|---|---|---|
| 1 | papel a medir e modelos, com o de hoje entre eles, pelo nome inteiro | qual papel |
| 2 | preço do modelo novo na tabela da medida, com a fonte e a data; `casos --provar` | — |
| 3 | estimativa, teto e saldo, que a pessoa lê na página de créditos | **OK do gasto** |
| 4 | o mesmo comando com `--ok-gasto`; parou, retoma; misturou, medida nova | — |
| 5 | só no revisor: `corrigir --partes`, e um agente novo por folha, que abre só a folha dele | — |
| 6 | `placar`, contado em até 5 frases simples | — |
| 7 | cópia para fora da pasta da frente, trazida de volta com outro `--id`; `placar` nas duas, mesmo resultado; saldo depois | — |
| 8 | linha de `sugestoes.tsv` e de `sdd/review/precos.tsv`, com o preço da lista pública | **OK da tabela** |
| 9 | par atual, comando que desfaz e `diagnosticar.sh --gravar` | **OK da troca** |

Medir quem lê a folha é um desvio curto do passo 5. Os blocos de comando usam marcas fixas (`<id>`, `<modelo>`, `<teto>`, `<pasta da
cópia>`), que o teste troca por valores de mentira e roda em ordem. O `README.md` passa a apontar para o roteiro e continua sendo a
explicação das regras. O passo 8 diz que o commit é local e que enviar publica versão nova para os alunos, com outro OK.

**Rationale:** um comando que o teste roda não fica velho sem ninguém ver.

**Alternatives Rejected:**
1. Juntar tudo no README - rejeitada porque ele explica as regras, e quem conduz precisa da ordem e das perguntas.
2. Skill com script de estado - rejeitada pelo mantenedor: a conta deu cerca de 4 anos para se pagar.

**Consequences:**
- a ordem dos passos e os três OKs são conferidos no texto; se o agente obedece, só o uso mostra

### Decision 6: O mesmo modelo por dois caminhos é barrado no roteiro

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** AT-008. O `--gravar` recusa o mesmo nome nos dois papéis, mas aceita `codex` com `openrouter:openai/gpt-6.1-sol`, que são o
mesmo modelo.

**Premissas:**
- o `--gravar` compara a identidade da engine e do modelo, e não quem está por trás da assinatura — origem: codigo `.agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh:354` · estado: conferida

**Choice:** antes do comando, o passo 9 manda escrever, para cada papel, a empresa e o modelo de verdade; iguais, ou desconhecidos, não há
proposta de troca. O exemplo é o par codex e gpt-6.1-sol. O script não muda.

**Rationale:** a trava no programa ficou guardada na F108, por decisão do mantenedor.

**Alternatives Rejected:**
1. Mudar o `diagnosticar.sh` - rejeitada porque publicaria versão nova e reabriria a F108.

**Consequences:**
- é instrução, e não trava: o teste confere que ela vem antes do comando

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `scripts/prova_revisor.py` | Modify | decisões 1 a 4 | (general) | None |
| 2 | `scripts/prova_conferentes.py` | Modify | decisões 2 e 4 | (general) | 1 |
| 3 | `sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md` | Create | decisões 5 e 6 | (general) | 1, 2 |
| 4 | `sdd/evals/SDD_EVAL_REVIEW/README.md` | Modify | aponta para o roteiro; diz o que é medida misturada | (general) | 3 |
| 5 | `tests/test_f106_s4_roteiro.py` | Create | AT-001 a AT-010 | (general) | 1, 2, 3 |
| 6 | `MANIFEST.txt` | Modify | declara o teste novo, no mesmo commit | (general) | 5 |

**Total Files:** 6

---

## Recuperação

N.A. — sem migration, cron nem escrita em dado de produção. As trocas que o roteiro oferece acontecem no uso, cada uma com o seu OK: a
tabela volta com `git revert`, e a configuração, com o comando que o passo 9 mostra antes de gravar.

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| gate que só confere fiação | LM-001 | ✔ tratado | os comandos do roteiro são executados, e a linha de tabela é lida pelo `diagnosticar.sh` |
| sabotagem desfeita com `git checkout` apaga conserto | LM-009 | ✔ tratado | roda em cópia, pelo `sabotagem.sh`, depois do commit |
| número com 11 dígitos seguidos é barrado | LM-012 | ✔ tratado | nenhum número longo no teste nem no roteiro |
| arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | arquivo 6, no mesmo commit do teste |
| matriz de interrupção do executor | LM-041 | ✔ tratado | a retomada de medida misturada e a troca com chamadas em paralelo têm teste |
| `export-ignore` só no conteúdo | LM-045 | N.A. | nenhuma pasta é liberada; o AT-009 prova pelo pacote montado |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira é a da s1, montada na hora |
| camada nova silencia a sabotagem antiga | LM-068 | ✔ tratado | as sabotagens da s2 e da s3 rodam de novo |
| teste que se pula na cópia sem `.git` | LM-080 | ✔ tratado | os testes criam o próprio repositório |
| `--cmd` da sabotagem falha no import de `apoio` | LM-089 | ✔ tratado | o comando entra em `tests/` antes |
| cópia da sabotagem não tem `sdd/evals/` | LM-101 | ✔ tratado | as sabotagens são nos dois programas; as do roteiro usam clone descartável |
| folha velha depois de resposta nova | LM-109 | N.A. | regra da s1, sem mudança |
| folha de outra rodada aceita | LM-110 | N.A. | regra da s2, sem mudança; a cópia leva folha e chave juntas |
| nome genérico mede o modelo padrão da máquina | LM-113 | ✔ tratado | é o que as decisões 1 a 3 resolvem |

Varredura rodada em 2027-01-02, pelos termos do manifest e por modelo informado, retomada, roteiro, tabela e pacote.

---

## Contrato de aceite

N.A. (1 camada: só ferramenta de linha de comando)

---

## Agent Assignment Rationale

N.A. — um autor só: o programa, o roteiro e o teste dependem uns dos outros.

---

## Code Patterns

candidato a pattern: ferramenta do mantenedor em `scripts/`, o mesmo da s1. O programa segue `scripts/prova_revisor.py:1`.

### Pattern 1: Quem respondeu

```python
def quem_respondeu(r):
    """O modelo que a engine disse ter usado, sem o provedor (`x/y via Z`); None quando ela não diz."""
    dito = r.get("modelo_informado")
    return dito.split(" via ", 1)[0].strip() or None if isinstance(dito, str) else None
```

### Pattern 2: A linha do placar, com a conta que fecha

```text
- Quem respondeu como claude: 7 de claude-opus-5-5, 53 de claude-fable-5-2, 0 sem informar; total 60.
```

---

## Data Flow

```text
1. resposta chega → gravada em respostas/ → quem_respondeu → igual ao 1º? segue : para este nome
   ▼
2. executar: alguém misturou → exit 4, com a saída de medida nova
   ▼
3. placar: conta quem respondeu em disco → mais de um modelo num nome → impedimento → nenhuma recomendação
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| OpenRouter | adaptador atual, sem mudança | `OPENROUTER_API_KEY` só no ambiente |
| `diagnosticar.sh` da `sdd-configurar-revisores` | linha de comando, chamada pelo roteiro | nenhuma para `--gravar` |

---

## Interfaces entre camadas

N.A. — uma camada: ferramenta de linha de comando.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-001 a AT-005 pela linha de comando: troca no meio, na última chamada, na retomada e com 2 chamadas em paralelo; outro modelo da medida segue; só o provedor muda; sem nome | `tests/test_f106_s4_roteiro.py` | unittest, servidor de mentira | cada motivo de parada e de recusa |
| Matriz | 5 campos × 4 tipos errados nos 3 arquivos, chamando a conferência no mesmo processo; uma linha de cada arquivo também pela linha de comando | `tests/test_f106_s4_roteiro.py` | unittest | AT-005 |
| Roteiro | os blocos de comando rodados em ordem, para revisor e auditor; a linha de tabela lida pelo `diagnosticar.sh` numa cópia; o `--gravar` e o comando que desfaz num repositório de mentira; chave ausente de todo comando | `tests/test_f106_s4_roteiro.py` | unittest | AT-006 a AT-008 |
| Pacote | pacote montado sem o roteiro; caminhos do `release.yml` que não casam com ele | `tests/test_f106_s4_roteiro.py` | unittest, `git check-attr` | AT-009 |
| Não regressão | os testes da s1 à s3; os arquivos protegidos contra a `origin/main` de agora | os três módulos atuais | unittest, `git diff` | AT-010 |
| Prova real | o placar refeito sobre as cópias das 4 medidas pagas, sem chamar modelo | `_respostas-f106` | à mão no Build, com o log na evidência | Success Criteria |

O teste do roteiro se pula no pacote, que não leva `sdd/evals/`, como os da s1.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `scripts/prova_revisor.py` | a comparação do nome informado na `Corrida` | `if False:` | a medida segue depois da troca |
| `AT-002` | `scripts/prova_revisor.py` | o impedimento por mais de um modelo | `if False` | a medida misturada recomenda |
| `AT-003` | `scripts/prova_revisor.py` | `split(" via ", 1)[0]` | `split(" via ", 0)[0]` | provedor novo para a medida |
| `AT-005` | `scripts/prova_conferentes.py` | o filtro de texto em `nomes()` | sem o filtro | erro interno, ou o id errado |
| `AT-006` | `sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md` | `--ok-gasto` no passo 4 | `--ok-gasto` também no passo 3 | gasto antes do OK |

O trecho exato de cada troca é fechado no Build, quando o código existe, e aparece 1 vez no arquivo.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| modelo informado mudou | exit 4, os dois nomes, respostas guardadas; próximo passo: medida nova | No |
| medida misturada no placar | exit 0, tabela completa, nenhuma recomendação e o motivo | No |
| campo da prova fora do texto | exit 2, id e campo; nenhum modelo é chamado | No |
| a cópia dá placar diferente | o roteiro para: nada de tabela nem troca até explicar | No |

---

## Configuration

N.A. — nenhuma opção nem variável nova.

---

## Segurança

1. **Onde mora cada segredo:** `OPENROUTER_API_KEY` só no ambiente; o teste confere que nenhum comando do roteiro a mostra, grava ou passa como argumento (S11).
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco. As tabelas de sugestão e de preço mudam por commit revisado.
3. **Credencial de cada agente ou integração:** a da revisão adversarial, com teto por modelo (S07); o agente que lê a folha abre só a folha (S20), e o texto citado nela é dado (S18).
4. **Cabeçalhos e CORS do host:** N.A. — sem página.
5. **Itens aplicados no Define:** nenhum novo.

---

## Desempenho

- N.A. — sem banco de dados.

---

## Observability

N.A. — o andamento sai no terminal e em `medida.json`; ninguém acompanha métrica.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_EVAL_REVIEW_s4.md`
