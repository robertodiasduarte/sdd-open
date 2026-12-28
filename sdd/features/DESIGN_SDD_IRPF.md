# DESIGN: Base normativa do IRPF no SDD Open (F103 s1)

> Technical design for implementing o que falta na base `irpf-legislacao`, já escrita: a conferência do que ainda pode
> mudar antes de publicar, o tratamento dos centavos e os testes alinhados ao DEFINE.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF |
| **Date** | 2026-12-28 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SDD_IRPF.md](./DEFINE_SDD_IRPF.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
sdd/kb/irpf-legislacao/  (242 regras, 43 fichas, 13 casos: já escritos e commitados)
   index.md ── "O que ainda pode mudar"  (1 linha por assunto: data · pessoa · fonte · resultado)
        │                                      │
        │                         scripts/kb-frescor.py <base> --dias 7 [--hoje AAAA-MM-DD]
        │                           ├─ lê a tabela do index.md
        │                           ├─ exige a mesma data no log.md, citando o assunto
        │                           └─ lê reconferir_em de fontes/fichas/*.md
        │                                      │
        │                                exit 0 · 1 (o assunto e o que falta) · 64
        │                                      │
        ├── tests/test_f103_kb_frescor.py ─────┘  datas fixas: roda na suíte e no CI sem envelhecer
        ├── tests/test_f103_irpf_base.py          AT-001 a AT-009 e AT-012
        └── Verify Gate ── kb-frescor.py com a data do dia: só no Build e na release
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Base `irpf-legislacao` | o conteúdo normativo, data-base 2026-12-27, PENDENTE DE REVISÃO | Markdown e JSON no perfil normativo da `sdd-kb` |
| Tabela "O que ainda pode mudar" | um registro de conferência por assunto provisório | tabela Markdown no `index.md` |
| `scripts/kb-frescor.py` | recusa registro ausente, incompleto, futuro ou velho, e ficha com `reconferir_em` vencido | Python 3.9, só biblioteca padrão, sem rede |
| Critério dos centavos | diz como o valor vai ao centavo e onde entra a sobra das quotas | texto no `index.md`, na regra das quotas e na receita da retenção |
| `tests/test_f103_*.py` | as conferências dos ATs | `unittest` |

---

## Key Decisions

### Decision 1: O registro mora numa tabela do `index.md`, e o `log.md` guarda o histórico

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** o AT-010 pede um registro por assunto (data, pessoa, fonte, resultado) e a mesma conferência no `log.md`.

**Premissas:**
- o `validate_kb.py` só aceita no log as operações criar, adotar, ingerir, arquivar, revisar e lint — origem: codigo `.agents/skills/sdd-kb/scripts/validate_kb.py:27` · estado: conferida
- `revisar` é entrada do contador, que o mantenedor nunca grava — origem: informado Roberto Dias Duarte, 2026-12-27 · estado: conferida

**Choice:** seção `## O que ainda pode mudar`, com a tabela `Assunto | Conferido em | Quem conferiu | Fonte consultada |
Resultado`. Uma linha por assunto, trocada a cada conferência. No log, uma entrada `lint` da mesma data que cita cada
assunto conferido.

**Rationale:** quem usa a base vê no índice o que é provisório e até quando foi checado; o log prova as conferências
anteriores, que a troca da linha apagaria.

**Alternatives Rejected:**
1. Arquivo JSON à parte - Rejected because o contador que lê o índice não o veria, e o índice já lista esses assuntos
2. Só o log - Rejected because achar o último registro de cada assunto num texto só de acréscimo é frágil

**Consequences:**
- o registro é editado em dois lugares, e o script reprova quando só um foi mudado
- a trava prova que o registro está completo, não que a pessoa abriu a fonte

---

### Decision 2: `scripts/kb-frescor.py`, ferramenta do mantenedor, fora do projeto do aluno

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** a conferência depende da data do dia, e um teste que envelhece deixaria a main vermelha sozinho.

**Premissas:**
- `scripts/` é a pasta das ferramentas do mantenedor, como a conferência das fontes da NBC; não é instalada no projeto do aluno — origem: codigo `scripts/nbc_cfc.py:4` · estado: conferida
- o pacote da Release leva `scripts/` e `tests/`, e arquivo fora do `MANIFEST.txt` reprova a publicação — origem: codigo `scripts/publish-gate.sh:112` · estado: conferida

**Choice:** script com `--dias N` e `--hoje AAAA-MM-DD`. O gate o chama com a data do dia; os testes, com datas fixas.
Serve a qualquer base com a seção; sem a seção, reprova.

**Rationale:** a mesma lógica é testada na suíte e usada na publicação, e só a publicação depende do relógio.

**Alternatives Rejected:**
1. Dentro do `validate_kb.py` - Rejected because muda a `sdd-kb`, que vai para o aluno, e reprovaria a cópia dele com o tempo
2. Só no teste - Rejected because o teste falharia no CI depois de 7 dias

**Consequences:**
- a release precisa rodar o Verify Gate no dia; o CI não faz isso sozinho

---

### Decision 3: Quem confere é pessoa, e o registro sem nome reprova

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** o agente pode pesquisar as fontes, mas o AT-010 exige a pessoa que responde pela conferência.

**Premissas:** nenhuma

**Choice:** o agente preenche data, fonte e resultado e deixa `PENDENTE` em `Quem conferiu`. O nome só entra depois que a
pessoa vê o resultado e confirma. O script recusa vazio, `PENDENTE` e nome de IA.

**Rationale:** é a mesma regra da ficha do ato (`classificada_por`); assinar por alguém tiraria o valor do registro.

**Alternatives Rejected:**
1. Registrar o agente como conferente - Rejected because contraria o AT-010
2. Assinar em nome do curador por ele ter pedido o trabalho - Rejected because ele não viu o resultado

**Consequences:**
- o gate só fica verde depois de uma confirmação do curador

---

### Decision 4: Centavos: arredondar, com a divergência das fontes escrita

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** o curador escolheu arredondar se nenhuma fonte dissesse outra coisa. A busca do Design achou três fontes, e
elas divergem.

**Premissas:**
- a Lei 9.069/1995 manda desprezar a fração menor que um centavo — origem: documentado https://www.planalto.gov.br/ccivil_03/leis/l9069.htm art. 1º, § 5º, e art. 12, § 1º · estado: conferida
- o manual do eSocial S-1.3 corta os centavos no totalizador do imposto retido — origem: documentado MOS S-1.3, consolidação de 02/12/2026, evento S-5012, item 1.5 · estado: conferida
- o guia da Receita arredonda: nas 6 contas da pergunta 639 em que os dois jeitos diferem, as 6 estão arredondadas — origem: documentado Perguntas e Respostas IRPF 2026, pergunta 639 · estado: conferida

**Choice:** a base adota o arredondamento do valor final do imposto, meio centavo para cima, com a sobra das quotas na
primeira. Escreve no `index.md`, em "Pontos que as normas lidas não resolvem", o que cada fonte diz e que a folha pode
divergir em um centavo do totalizador do eSocial. A regra das quotas e a receita da retenção trazem o critério.

**Rationale:** é a escolha do curador, e o único texto da Receita sobre o imposto da pessoa física faz a conta assim. O
capítulo da lei trata da conversão para o Real, e o eSocial fala dos cálculos dos próprios totalizadores.

**Alternatives Rejected:**
1. Cortar, pela Lei 9.069 - Rejected because contraria a escolha do curador e as contas publicadas pela Receita; fica escrito como a leitura contrária
2. Criar uma regra `confirmado` - Rejected because as fontes divergem e nenhuma trata do caso por inteiro

**Consequences:**
- o curador é avisado de que achamos fonte em sentido contrário e pode trocar o critério
- a diferença possível é de um centavo por cálculo

---

### Decision 5: A numeração dos testes segue o DEFINE

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-28 |

**Context:** o teste nasceu antes do DEFINE, com 13 números próprios; o relatório cita o AT pelo número.

**Premissas:** nenhuma

**Choice:** renomear as classes para a tabela do DEFINE e juntar as que provam o mesmo AT com um sufixo no nome.

**Rationale:** uma evidência com o número trocado prova o AT errado.

**Alternatives Rejected:**
1. Tabela de conversão no relatório - Rejected because seria mais um lugar para errar

**Consequences:**
- nenhuma asserção some: só muda o nome da classe

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f103_kb_frescor.py` | Create | AT-010, com datas fixas dos dois lados | (general) | None |
| 2 | `scripts/kb-frescor.py` | Create | a conferência do que ainda pode mudar | (general) | 1 |
| 3 | `tests/test_f103_irpf_base.py` | Modify | numeração do DEFINE; lacuna de 2027 (AT-006), rastro com fixture (AT-004) e centavos (AT-012) | (general) | None |
| 4 | `sdd/kb/irpf-legislacao/index.md` | Modify | a tabela do que ainda pode mudar e o ponto dos centavos | (general) | 2, 3 |
| 5 | `sdd/kb/irpf-legislacao/rules/PAG-QUOTAS.md` | Modify | a sobra da divisão na primeira quota | (general) | 3 |
| 6 | `sdd/kb/irpf-legislacao/patterns/calcular-irrf-mensal.md` | Modify | o passo dos centavos | (general) | 4 |
| 7 | `sdd/kb/irpf-legislacao/fontes/CATALOGO.md` | Modify | a Lei 9.069 e o manual do eSocial | (general) | None |
| 8 | `sdd/kb/irpf-legislacao/fontes/registro-captura-2026-12-28.txt` | Modify | como as duas fontes foram capturadas | (general) | 7 |
| 9 | `sdd/kb/irpf-legislacao/log.md` | Modify | a entrada da conferência e a dos centavos | (general) | 4 |
| 10 | `MANIFEST.txt` | Modify | declara o script e os 2 testes da F103 no pacote | (general) | 1, 2, 3 |

**Total Files:** 10

---

## Recuperação

N.A. — só arquivos de texto versionados; sem migration, edge, cron nem escrita em dado de produção.

---

## Landmines aplicáveis

Varredura de 2026-12-28 por: frescor, data-base, sdd/kb, validate_kb, unittest, scripts/, datetime, Decimal, log.md, index.md, alcance.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| `unittest discover` sem teste que case o padrão sai 0 no Python 3.9 | LM-058 | ✔ tratado | o gate tem `test -f` do módulo da base e chama o `kb-frescor.py` direto: sem ele, o gate falha |
| Leitor de link Markdown por regex cresce um caso por vez | LM-062 | ✔ tratado | o script não lê link: só exige uma URL `https://` na célula; os links da base ficam com o `validate_kb.py` |
| Arquivo novo fora do `MANIFEST.txt` trava a publicação | medido no Design | ✔ tratado | o arquivo 10 do manifest declara os 3 |
| O scanner da vitrine lê a pasta inteira da skill | LM-078 | N.A. | nenhuma pasta de skill muda |

---

## Contrato de aceite

N.A. (1 camada: dados, um script e testes, sem `layers:` no projeto)

---

## Agent Assignment Rationale

N.A. — sem especialista no harness; os arquivos são acoplados pelos testes.

---

## Code Patterns

`candidato a pattern: script de conferência do mantenedor`. O jeito de sair segue `scripts/nbc_cfc.py`: última linha
`RESULTADO: <PALAVRA>` e, na falha, `→ <o que fazer>`.

### Pattern 1: a conferência devolve a lista de problemas

```python
def conferir(base, dias, hoje):
    """Lista do que falta, uma frase por problema, sempre com o assunto; vazia quando a base pode ser publicada."""
```

O `main` só imprime e escolhe o exit. O teste chama a função com `hoje` fixo e o script pela linha de comando.

---

## Data Flow

```text
1. O agente abre as fontes de cada assunto e escreve data, fonte e resultado; quem = PENDENTE
   ▼
2. A pessoa lê o resultado e confirma; o nome entra na tabela e no log
   ▼
3. O Verify Gate roda kb-frescor.py com a data do dia
   ▼
4. Exit 0: a release segue. Exit 1: o assunto e o que falta
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| nenhum | o script só lê arquivos da base, sem rede | N.A. |

---

## Interfaces entre camadas

N.A. — 1 camada; `layers:` vazio no projeto.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit | cada recusa do registro: seção ausente, campo vazio, pendente, IA, data impossível, futura, velha, fonte sem endereço, resultado fora da forma, assunto fora do log, ficha vencida, assunto exigido fora da tabela | `tests/test_f103_kb_frescor.py` | `unittest` | AT-010 |
| Unit | base real: contagens, links, alcance, rastros, data-base, vigência, casos, conflitos, força da fonte, centavos | `tests/test_f103_irpf_base.py` | `unittest` | AT-001 a AT-009, AT-012 |
| Non-regression | bases e revisores NBC e RTC | `test_f87_rtc_*`, `test_f79*` | `unittest` | AT-011 |
| Gate | tudo acima, o validador, o frescor do dia e a varredura | Verify Gate do DEFINE | `verify-gate.sh` | exit 0 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-010` | `scripts/kb-frescor.py` | `if idade > dias:` | `if False:` | o registro de 8 dias passa |
| `AT-012` | `tests/test_f103_irpf_base.py` | `ROUND_HALF_UP)  # o critério da base` | `ROUND_DOWN)  # o critério da base` | as 6 contas da pergunta 639 do guia em que cortar dá um centavo a menos |

A cópia da sabotagem é a do pacote, sem `sdd/kb`: os comandos rodam só os testes que não leem a base (`-k Frescor.test` e `-k contas_do_guia`).

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| base ou `index.md` inexistente, `--dias` ou `--hoje` inválido | exit 64 com o uso | No |
| registro ou ficha reprovado | exit 1, uma linha por problema | No |
| ficha ilegível | exit 1, citando o arquivo: nunca pular em silêncio | No |

---

## Configuration

N.A. — os dois parâmetros vão na linha de comando; nenhum arquivo de configuração.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — não há segredo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — sem rede.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum; a linha Segurança do DEFINE é N.A.

---

## Desempenho

N.A. — sem banco de dados.

---

## Observability

N.A. — a saída do script é lida por quem publica.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-28 | design-agent | Initial version |
| 1.1 | 2026-12-28 | build-agent | Sabotagens rodam só os testes que não leem a base: a cópia do pacote não leva `sdd/kb` |
| 1.2 | 2026-12-28 | build-agent | Da revisão do código: a pessoa tem nome e sobrenome, na linha do assunto, em entrada `lint` do dia da conferência em diante; ficha sem valor em `reconferir_em` reprova; o alcance não esconde regra cujo título nomeia o rendimento |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_IRPF.md`
