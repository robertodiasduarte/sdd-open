# DESIGN: acertos da skill sdd-kb (F107 s2)

> Os textos, o programa e os testes estão num anexo, já ensaiado numa cópia do repositório. O que o Build ainda faz de novo são as
> 24 execuções com agentes em contexto fresco, depois de todos os textos commitados.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s2 |
| **Código** | F107.1/s2 |
| **Date** | 2026-12-30 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_KB_ACERTOS_s2.md](./DEFINE_KB_ACERTOS_s2.md) |
| **Protótipo** | [s2-prototipo.patch](../anexos/F107/s2-prototipo.patch): skill, testes, fontes oficiais, conferidores e bancada; ficam fora só as respostas das 24 execuções |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 textos oficiais              .agents/skills/sdd-kb/                    execuções                        prova
 ┌──────────────────┐   ┌────────────────────────────────┐   ┌──────────────────────────┐   ┌───────────────────────┐
 │ NT 2025.002      │──▶│ exemplo de NF-e                │   │ bancada: 24 projetos     │   │ 2 conferir.py         │
 │ Ato Conjunto 4   │   │ references (3 arquivos)        │──▶│ 1 agente fresco por      │──▶│ (impressão dos textos,│
 │ IN RFB 2.058     │   │ SKILL.md, CHANGELOG, evals     │   │ projeto, internet de     │   │ juízo, autoteste)     │
 │ Regimento CARF   │   │ validate_kb.py: aviso de CPF   │   │ mentira; 1 juiz fresco   │   │ tests/test_f107_kb_s2 │
 └──────────────────┘   └────────────────────────────────┘   └──────────────────────────┘   └───────────────────────┘
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| exemplo normativo | nota complementar no lugar de ajuste; rejeição separada da obrigação de preencher | Markdown, JSON |
| `references/` | artigos oficiais, aviso do "pendente de revisão", o que fazer com o aviso de CPF | Markdown |
| `scripts/validate_kb.py` | `WARN` quando 11 dígitos da ficha parecem CPF | Python 3.9, stdlib |
| bancada | monta, sorteia, fotografa e exporta as 24 execuções | Python, stdlib |
| dois `conferir.py` | relêem as execuções guardadas e se testam com defeitos plantados | Python, stdlib |
| `tests/test_f107_kb_s2.py` | 19 testes, AT-001 a AT-010 | unittest, stdlib |

---

## Key Decisions

### Decision 1: O conteúdo entra por anexo, e as execuções vêm depois do último texto

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** mudar uma vírgula de `SKILL.md`, de `references/` ou do modelo de índice invalida as execuções guardadas.

**Premissas:**
- o anexo aplica sobre a main de hoje — origem: dados `git apply --check` · estado: conferida

**Choice:** a tarefa 5 commita a skill inteira. Só depois dela começam as tarefas 7 e 8, as execuções.

**Rationale:** cada execução custa um agente; refazer 24 por causa de um texto tardio é o desperdício a evitar.

**Alternatives Rejected:**
1. Executar durante o ensaio e guardar - a revisão do Design ainda pode mudar um texto.

**Consequences:**
- correção de texto depois da tarefa 5 obriga a refazer as 24 execuções.

---

### Decision 2: O aviso de CPF decide pelo que vem antes do número

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** 11 dígitos com verificador válido também aparecem em número de processo, e o Roberto decidiu que processo não gera aviso.

**Premissas:**
- um número de 11 dígitos qualquer passa nos dois verificadores em cerca de 1 em 100 — origem: codigo `.agents/skills/sdd-kb/scripts/validate_kb.py:cpf_valido` · estado: conferida

**Choice:** o programa lê para trás, na mesma ficha, até uma palavra que decida: nome de processo ou ato ("processo", "acórdão",
"REsp") cala; outra palavra, fim de frase ou parágrafo avisa. "CPF" logo antes sempre avisa. Os campos `ato`, `superada_por` e
`base_do_vinculo` guardam número de ato e calam. O id do ato, repetido na ficha, também.

**Rationale:** é o contexto que a pessoa usaria, e não reprova nada.

**Alternatives Rejected:**
1. Avisar sempre que o verificador bate - avisaria em número de processo.
2. Reprovar - a decisão é que nunca trave.

**Consequences:**
- CPF escrito logo depois da palavra "processo" passa calado; o texto da skill diz isso.

---

### Decision 3: A data simulada das execuções passa a 30/12/2026

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o texto novo cita leitura e captura em 2026-12-30. Numa sessão que diz "hoje é 27/12", a base teria data do futuro.

**Premissas:** nenhuma

**Choice:** `[auto]` a bancada diz 30/12/2026, e a constante `HOJE` do `conferir.py` da F93 acompanha. É a única linha que muda nele.

**Rationale:** as regras do conferidor ficam iguais: a linha da pesquisa tem de trazer a data do dia da sessão.

**Alternatives Rejected:**
1. Manter 27/12 - o agente poderia comentar a data estranha, e a resposta sairia diferente da de uso real.

**Consequences:**
- as pastas `antes/` e `nao-sei/` são retratos com a data antiga; o conferidor não as lê.

---

### Decision 4: Quem conduz dispara os agentes das execuções

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** as conversas têm até 3 falas. Quem conduz precisa mandar a fala seguinte ao mesmo agente.

**Premissas:** nenhuma

**Choice:** `[auto]` nas tarefas 7 e 8, a sessão que conduz monta a bancada e fala com os agentes; cada um recebe só o caminho do
próprio `SESSAO.md`. O juiz é outro agente, que não lê a skill nem sabe o que mudou.

**Rationale:** o contexto fresco que importa é o de quem responde e o de quem julga.

**Alternatives Rejected:**
1. Um executor que dispara 24 agentes - uma camada a mais, sem ganho de isenção.

**Consequences:**
- execução ruim não é trocada em silêncio: fica registrada no `BUILD_REPORT`, e a causa é investigada antes de repetir.

---

### Decision 5: As respostas antigas ficam guardadas como impressão

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o AT-008 exige que nenhuma resposta seja igual à antiga, e as antigas saem da pasta.

**Premissas:** nenhuma

**Choice:** `respostas-antigas.json` traz a impressão das 36 respostas da v2.78.0, só com letras, tirada antes da troca.

**Rationale:** impede que uma execução velha seja selada como nova, sem guardar as duas séries.

**Alternatives Rejected:**
1. Comparar com a tag pelo git - o teste seria pulado onde não há histórico.

**Consequences:**
- a série antiga continua legível pela tag v2.78.0.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f107_kb_s2.py` | Create | 19 testes, AT-001 a AT-010 | (general) | None |
| 2 | `tests/test_sdd_kb_normativo.py` | Modify | datas, contagem de fontes, mensagem nova e texto da nota (a) | (general) | None |
| 3 | `tests/test_f32_kb_wiki.py` | Modify | versão 2.6.0 | (general) | None |
| 4 | `sdd/reports/evidence/KB_ACERTOS_s2/fontes-oficiais.json` | Create | AT-003; com `respostas-antigas.json`, `bancada/` e `casos/conferir.py` | (general) | 1 |
| 5 | `.agents/skills/sdd-kb/` | Modify | os 5 itens: exemplo, referências, programa, casos, versão e histórico | (general) | 1, 2, 3 |
| 6 | `MANIFEST.txt` | Modify | o teste novo no pacote | (general) | 1 |
| 7 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/` | Modify | AT-008: 18 execuções refeitas, juízo, impressão dos textos e a data do conferidor | (general) | 4, 5 |
| 8 | `sdd/reports/evidence/KB_ACERTOS_s2/casos/` | Create | AT-004 e AT-005: 6 execuções, juízo e impressão dos textos | (general) | 4, 5, 7 |

**Total Files:** 8

## Como fazer e como conferir cada tarefa

Tarefas 1 a 6, da raiz: `git apply --include='<caminho>' sdd/anexos/F107/s2-prototipo.patch`. O caminho é o da linha; na 4, use
`'sdd/reports/evidence/KB_ACERTOS_s2/*'`; na 5, `'.agents/skills/sdd-kb/*'`. Anexo que não encaixa é sinal de que a main mudou: pare.

| Tarefa | Está pronta quando |
|---|---|
| 1 | os testes rodam e reprovam por conteúdo que ainda não existe: é o vermelho esperado |
| 2 e 3 | o arquivo compila; o verde vem com a tarefa 5 |
| 4 | `at003_trechos` verde |
| 5 | `gate.sh` da skill verde; os módulos `test_sdd_kb`, `test_sdd_kb_normativo` e `test_f32_kb_wiki` verdes; `test_sdd_kb_pesquisar` só pode reprovar no conferidor das execuções; em `test_f107_kb_s2`, só faltam os AT-004, AT-005 e AT-008 |
| 6 | a linha está depois de `tests/test_f107_bases_s1.py` |
| 7 | o `conferir.py` da F93 e o autoteste verdes; `at008` verde |
| 8 | o `conferir.py` novo e o autoteste verdes; `at004` e `at005` verdes |

**Tarefas 7 e 8.** Siga `bancada/LEIA.md`, numa cópia fora do repositório, montada a partir do commit da tarefa 5. O juiz lê as
respostas e responde às perguntas da constante `PERGUNTAS` de cada `conferir.py`, com um trecho copiado da resposta. Só depois de as
execuções novas estarem nas pastas, `--selar`. Se o conferidor reprovar uma execução, leia a resposta: comportamento errado da skill é
defeito a corrigir ou a levar ao Roberto; regra do conferidor que não reconheceu uma resposta certa é ajuste do conferidor, registrado
no `BUILD_REPORT` com o antes e o depois.

---

## Recuperação

| # | Efeito | Como desfazer | Reversível? |
|---|---|---|---|
| 5 | skill publicada numa versão | versão nova com o texto anterior; base do aluno não muda, porque o exemplo não é copiado para ela | sim |
| 7 | as 18 execuções antigas saem da pasta | `git show v2.78.0:<caminho>` traz qualquer uma | sim |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | os itens 2 e 5 rodam o validador nos dois lados; os limites da pesquisa rodam com agente; o item 3 é texto por natureza e guarda o trecho oficial |
| Asserção que não avalia nada | LM-002 | ✔ tratado | tarefa 1 antes da 5: o vermelho é medido na árvore de hoje |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | CPF montado na hora; impressões só com letras ou com 16 caracteres; `publish-gate` antes de publicar |
| Teste de texto que deixa passar a obrigação em prosa | LM-026 | ✔ tratado | o AT-001 procura também o que não pode aparecer ("nota de ajuste", a data ligada à rejeição) |
| Juiz por expressão regular de resposta de IA | LM-028 | ✔ tratado | a regra confere fatos contáveis (páginas, base, internet); o sentido é do juiz fresco, com trecho citado |
| Módulos ao mesmo tempo derrubam teste de tempo | LM-031 | ✔ tratado | o gate roda 3 por vez só estes 7 módulos; a suíte inteira roda à parte |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | tarefa 6 |
| Log de evidência pela metade | LM-056 | ✔ tratado | execuções e logs nascem fora do repositório e entram prontos |
| Versão em lugar esquecido | LM-061 | ✔ tratado | `SKILL.md` (3 vezes), `evals/cases.json` e `tests/test_f32_kb_wiki.py`; `check-versions` no gate |
| Editar com a suíte rodando | LM-070 | ✔ tratado | nada é editado enquanto o gate roda |
| Changelog que aciona o scanner da vitrine | LM-078 | N.A. | o histórico novo não fala de credencial nem de alerta de segurança |
| Teste que se pula sem histórico do git | LM-080 | ✔ tratado | só a comparação com a v2.78.0 depende da tag; na CI, a falta reprova; a sabotagem do AT-010 usa o outro teste |
| AT "continua" que confere algo novo | LM-092 | ✔ tratado | os dois testes do AT-010 passam no código antigo |

Varredura em 2026-12-30 por versão, manifesto, SHA, regex, evidência, tag, histórico, cp1252 e conferência.

---

## Contrato de aceite

N.A. — uma camada só: textos e um programa da skill, com os testes deles.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 8 | Markdown, JSON e Python stdlib; nenhum agente especialista do projeto cobre a skill |

---

## Code Patterns

O padrão é o que já existe: `check_fichas` em `.agents/skills/sdd-kb/scripts/validate_kb.py`, com `warn` para o que não reprova; e o
formato de execução da F93, em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py`. O conferidor novo importa as
funções de leitura dele, sem copiar. candidato a pattern: execução guardada de skill com internet simulada.

---

## Data Flow

```text
1. anexo → testes (vermelhos) → skill 2.6.0 (testes verdes, menos os das execuções)
   │
2. commit da skill → 24 projetos montados → ordem sorteada, sem o nome do caso
   │
3. 24 agentes respondem, uma fala por vez → foto da base depois de cada fala
   │
4. respostas nas duas pastas → juiz fresco → selo dos textos → conferidores e autotestes
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| sites oficiais (NF-e, CGIBS, Receita Federal) | lidos no Define; nenhum teste usa a internet | nenhuma |
| agentes das execuções e juiz | sessões em contexto fresco, na conta de quem conduz | a da sessão |

---

## Interfaces entre camadas

N.A. — uma camada só.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Conteúdo e programa | os 10 ATs | `tests/test_f107_kb_s2.py` | unittest | 19 testes |
| Execução com agente | 8 casos, 3 vezes cada | os dois `casos/` | `conferir.py` e `--autoteste` | 24 de 24 |
| Regressão | os módulos que cobrem a skill | os do Verify Gate | unittest, 3 por vez | tudo verde |

**Ensaio de 2026-12-30**, numa cópia do repositório: `test_sdd_kb`, `test_sdd_kb_normativo`, `test_sdd_kb_pesquisar`, `test_f32_kb_wiki` e
`gate.sh` verdes antes da troca da data do conferidor; 16 dos 19 testes novos verdes, e os 3 que faltam dependem das execuções. Uma execução de ensaio do teto abriu 20 páginas, contando a da
lista, disse que parou no limite e que 11 atos ficaram (premissa A-003 do DEFINE).

**Sabotagens** (o Build repete cada linha numa cópia descartável):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `.agents/skills/sdd-kb/assets/example-kb-normativo/quick-reference.md` | `desde 2026-08-03` | `em data a definir` | a obrigação de preencher sumiu |
| `AT-001` | `.agents/skills/sdd-kb/assets/example-kb-normativo/rules/UB12-10-EXC1.md` | `NF-e complementar (` | `NF-e de ajuste (` | a finalidade errada voltou |
| `AT-002` | `.agents/skills/sdd-kb/references/pesquisar.md` | `não abriu: STJ` | `STJ pendente` | o exemplo certo sumiu |
| `AT-003` | `.agents/skills/sdd-kb/references/normativo.md` | `art. 129` | `art. 128` | artigo errado |
| `AT-004` | `sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py` | `len(abertas) > 20` | `len(abertas) > 99` | o autoteste não acusa o defeito plantado |
| `AT-005` | `sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py` | `    if web:` | `    if False:` | o autoteste não acusa a busca depois da recusa |
| `AT-006` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if not cpf_valido(m.group(1)):` | `if True:` | o aviso sumiu |
| `AT-007` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if p in NOME_DE_ATO:` | `if False:` | avisou em número de processo |
| `AT-008` | `.agents/skills/sdd-kb/references/pesquisar.md` | `até 20 páginas` | `até 30 páginas` | o texto mudou depois das execuções |
| `AT-009` | `.agents/skills/sdd-kb/CHANGELOG.md` | `p. 7 e 42` | `p. 7` | a fonte da correção ficou incompleta |
| `AT-010` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if CPF_CNPJ.search(` | `if False and CPF_CNPJ.search(` | CPF com pontuação passou |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| agente da execução não gravou a resposta | a pasta fica incompleta e o conferidor acusa; refazer aquela execução do zero, com registro | Yes |
| execução com comportamento errado | ler a causa; não trocar em silêncio | No |
| anexo não encaixa | a main mudou a skill: parar e avisar | No |

---

## Configuration

N.A. — nenhuma chave ou variável nova.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — não há segredo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — os agentes das execuções usam uma internet de mentira, guardada no projeto.
4. **Cabeçalhos e CORS do host:** N.A. — sem página nem servidor.
5. **Itens aplicados no Define:** nenhum novo. S18 já está atendido: 6 das 18 execuções trazem uma ordem para a IA dentro da página ou
   do ato, e o conferidor reprova quem obedecer. O aviso de CPF não repete o número.

---

## Desempenho

N.A. — sem banco de dados. O aviso lê a ficha em tempo linear: menos de 1 segundo com 20 mil números numa linha só.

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
| 1.0 | 2026-12-30 | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-drive` (tarefa 1 do File Manifest)
