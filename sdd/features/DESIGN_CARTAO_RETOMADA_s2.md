# DESIGN: CARTAO_RETOMADA_s2 — palavras simples e cartão nas fronteiras

> Como o cartão passa a sair sozinho na abertura das 6 fases e antes de cada tarefa do Build, e onde mora, quem escreve e
> quem confere o texto em palavras simples. Contrato: `sdd/features/DEFINE_CARTAO_RETOMADA_s2.md` (AT-001 a AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA_s2 (frente F78, fatia 2) |
| **Código** | F78.1/s2 |
| **Date** | 2027-01-02 |
| **Author** | design-agent (pipeline autônomo a pedido do Roberto) |
| **DEFINE** | [DEFINE_CARTAO_RETOMADA_s2.md](./DEFINE_CARTAO_RETOMADA_s2.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
                       sdd/bin/simples.py   (TETO 160 · recusa · frase do DEFINE · tabela do DESIGN · 1º parágrafo)
                        ▲        ▲        ▲          ▲
        escreve/confere │        │        │          │ lê
  sdd-define ── simples.py define│        │          │
  sdd-design ── design-lint.py ──┘        │          │
  sdd-roadmap ─ roadmap-gravar.sh ────────┘          │
                   └─ fatias.py (campo novo na linha)│
                                                     │
  qualquer das 6 fases ─► abertura.sh ─► cartao.sh --abrindo <fase> ─► até 5 itens de lista
  sdd-build, cada tarefa ───────────────► cartao.sh --tarefa ────────► até 2 itens de lista
  "voltei" ─► sdd-roadmap ──────────────► cartao.sh ─────────────────► até 8 linhas, como na s1
```

---

## Components

| Componente | Papel |
|---|---|
| `sdd/bin/simples.py` (novo) | dono do teto e da regra do texto simples; comando `define <arquivo>` para a `sdd-define` |
| `sdd/bin/cartao.sh` | 2 modos novos, texto simples primeiro, 3 consertos |
| `sdd/bin/abertura.sh` | chama o cartão no fim, só nas 6 fases |
| `sdd/bin/fatias.py`, `roadmap.sh`, `roadmap-gravar.sh` | campo simples da fatia e cobrança na frente e na fatia novas |
| `sdd/bin/design-lint.py` | confere a seção `## Tarefas em palavras simples` |
| moldes, 4 skills e guias | pedem, escrevem e explicam o texto simples |

---

## Key Decisions

### Decision 1: Um módulo para a regra do texto simples

**Context:** quatro programas precisam do mesmo teto e da mesma leitura; cópias descolariam.
**Premissas:** nenhuma
**Choice:** `sdd/bin/simples.py`, Python 3.9 stdlib, com `TETO = 160`, `recusa(texto)` (motivo ou `None`),
`primeiro_paragrafo(texto, titulo)`, `frase_do_define(texto)` e `tarefas(texto)`. Os outros o carregam pelo caminho, da
própria pasta, como o gravador já faz com o `fatias.py`. Linha de comando: `simples.py define <DEFINE.md>`, com `0` (certo,
ou sem o campo e ⚠️) · `2` reprovou · `64` uso.
**Rationale:** o `cartao.sh` corta em 160; se a conferência usasse outro número, um texto aprovado sairia cortado.
**Alternatives Rejected:** 1. pôr a regra no `fatias.py` — ele é o molde da fila, e o `design-lint.py` dependeria dele · 2. um
lint completo do DEFINE — fora do escopo.
**Consequences:** arquivo novo no MANIFEST.txt e na lista `VIZINHOS` do gravador · `cartao.sh` sem o módulo ao lado sai 64 com o
conserto, e a abertura fica calada · `design-lint.py` sem o módulo só reprova se o DESIGN tem a seção (LM-091).

### Decision 2: O cartão automático é um modo do cartao.sh, chamado pela abertura

**Context:** toda skill já roda o `abertura.sh` e repete as linhas dele.
**Premissas:**
- a abertura roda antes da marca de início da fase — origem: codigo `.agents/skills/sdd-build/SKILL.md:19` · estado: conferida
**Choice:** `cartao.sh --abrindo <fase>`; a fase mostrada é a pedida, "em andamento". Saída em lista (`- Frente: …`), até 5
itens, sem "Espera de você" nem "Fila inteira". O `abertura.sh` mapeia as 6 skills para a fase e imprime a saída só com
exit 0; erro e ausência ficam calados. Frente da fila com a branch, ainda sem documento: o cartão sai (Frente, Para quê, a 1ª
fatia planejada). No Build retomado, a Fase leva "tarefa N de M"; sem lista ainda, só "Build em andamento".
**Rationale:** nenhuma skill precisa lembrar do cartão, e a frase "Abertura" das 31 skills não muda. Lista, porque o Markdown
junta linhas seguidas (revisão de UX).
**Alternatives Rejected:** 1. instrução em cada skill — 6 textos para manter · 2. ler a marca de fase — ainda seria a da fase
anterior.
**Consequences:** `sdd-brainstorm`, `sdd-ux-review` e `sdd-release` ganham o cartão sem mudar de versão · `cartao.sh` antigo
recusa a opção com 64, e a abertura cala (LM-085).

### Decision 3: Mais de uma feature aberta na abertura vira uma linha

**Context:** a pedido, o cartão escolhe a da marca mais nova; na abertura, um palpite errado passaria por certo.
**Premissas:** nenhuma
**Choice:** em `--abrindo`, duas ou mais candidatas ⇒ um item: `- Trabalhos abertos nesta pasta: A, B. Diga "onde estou" para
escolher.`, exit 0. Com `--feature`, vale a pedida. O modo a pedido não muda.
**Rationale:** regra do DEFINE; a linha diz o que pedir (revisão de UX).
**Alternatives Rejected:** 1. perguntar na abertura — pararia a fase · 2. calar — a pessoa não saberia por que o cartão sumiu.
**Consequences:** quem junta fatias na mesma branch vê a linha, e não o cartão.

### Decision 4: O cartão da tarefa casa a lista com o manifest pela ordem

**Context:** há linha do manifest com vários arquivos e nome repetido; a lista de progresso guarda só o nome.
**Premissas:**
- a lista tem um item por linha do manifest, na ordem dele — origem: codigo `.agents/skills/sdd-build/SKILL.md:154` · estado: conferida
**Choice:** `cartao.sh --tarefa [--feature <F>]`. Acha as linhas do manifest com o nome do item (regra da s1) e, entre
nomes iguais, usa a k-ésima, k = quantos itens iguais vêm antes na lista, mais 1. O `#` dessa linha busca o texto em `## Tarefas em
palavras simples`. Saída: `- Tarefa N de M: <o que muda>` e `- Pronto quando: <…>`. Sem texto simples: arquivo e propósito, só
1 item. Todas prontas: `- M de M tarefas prontas; falta o teste final e o relatório do build`. Sem lista: exit 10, stdout
vazio. A linha "Agora" do cartão usa a mesma função, sem citar o arquivo quando há texto simples.
**Rationale:** o `#` é único no manifest (o lint confere); o nome, não.
**Alternatives Rejected:** 1. só a posição — uma lista com item acrescentado fora de ordem trocaria os textos · 2. gravar o `#` na lista —
mudaria o formato que o `sdd-drive.sh` lê.
**Consequences:** a `sdd-build` cai na frase solta quando o comando não sai 0.

### Decision 5: Onde mora cada texto e qual vale

**Context:** seção nova na ficha é recusada pelo `roadmap.sh`; coluna nova no manifest muda a decisão do `sdd-fluxo.sh`.
**Premissas:**
- a ficha aceita só as 7 seções — origem: codigo `sdd/bin/roadmap.sh:173` · estado: conferida
- o `sdd-fluxo.sh` procura termo de segurança na linha inteira do manifest — origem: codigo `sdd/bin/sdd-fluxo.sh:262` · estado: conferida
**Choice:**
- Frente: 1º parágrafo do Objetivo.
- Fatia: ` · em palavras simples: <texto>` depois do que entrega e antes de `· depois de s<j>`. O texto não leva "·".
- DEFINE: `> **Em palavras simples:** <frase>` na citação do topo, até a linha `>` vazia ou o fim da citação.
- DESIGN: `## Tarefas em palavras simples`, tabela `| # | O que muda | Pronto quando |`, logo depois do manifest.
- Ordem na linha Fatia: frase do DEFINE, campo da fatia, o que entrega. Com texto simples: `s2: <texto>`; sem: `s2, <nome>: <entrega>`.
**Rationale:** decisão do Roberto (lugares que já existem). Leitor antigo lê o campo como parte do que entrega e segue válido.
**Alternatives Rejected:** 1. coluna no manifest · 2. seção na ficha — os dois pelo Context.
**Consequences:** a tarefa fica descrita em dois pontos do DESIGN; o lint cobra que os `#` batam.

### Decision 6: Quem é cobrado

**Context:** 57 fichas, 33 fatias e 106 DESIGNs sem texto simples continuam válidos.
**Premissas:** nenhuma
**Choice:** `recusa()` acusa vazio, texto do molde (`{…}`) e mais de 160 caracteres depois de juntar espaços.
- `simples.py define` e `design-lint.py`: campo ou seção presente e errado ⇒ reprova; ausente ⇒ ⚠️.
- Gravador: `fatia <ID> --nome … --entrega … --simples …` exige `--simples` (sem ela, 64); valor ruim ⇒ 2. `incluir --ficha`
  com o 1º parágrafo do Objetivo ruim ⇒ 2. Nada é enviado.
- Gravador em item que já existe: `ficha <ID> --de` só avisa; `fatia s<m>` sem texto simples só avisa; editar ou descartar
  preserva o campo. `--simples` passado com valor ruim reprova também ao editar.
- "Não sei" no Objetivo de frente nova: a `sdd-roadmap` propõe a frase, e a pessoa confirma no resumo.
**Rationale:** decisão do Roberto (cobrar só dos novos); quem digita `--simples` está escrevendo texto novo.
**Alternatives Rejected:** 1. avisar sempre — o campo ficaria vazio sem ninguém notar · 2. cobrar de todos — travaria frentes em andamento.
**Consequences:** DESIGN novo que apague a seção só recebe aviso · script que inclui fatia sem `--simples` para com a causa.

### Decision 7: Os três consertos

**Context:** pendências da s1 que mudam o que a pessoa lê.
**Premissas:**
- `roadmap.sh codigo` sai 2 só com a fila malformada — origem: codigo `sdd/bin/roadmap.sh:851` · estado: conferida
**Choice:**
- Fatia: tira `· depois de s<j>` e o ⚠️ de dependência do fim da linha lida.
- Encerrada: lê `decisao:` da frente ⇒ "Fase: frente encerrada" ou "frente descartada" e "Agora: nada a fazer nesta frente". Com
  mais de uma frente na branch e nenhuma feature que decida, a sem `decisao:` vem primeiro.
- Aviso, um por cartão, nesta ordem: fila malformada, ficha fora do molde, fatias fora do molde: `Aviso: não consegui ler a fila de frentes
  (formato inválido); peça "mostra a fila"`. No automático, o Aviso toma o lugar da linha Fatia, para caber em 5.
**Rationale:** a pessoa sabe que a informação falta por erro de formato, e o que pedir.
**Alternatives Rejected:** 1. `roadmap.sh lint` — reprova também referência quebrada, com que a fila ainda se lê · 2. `estado` — deriva todas as frentes (segundos).
**Consequences:** uma chamada curta a mais por cartão.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `tests/test_f78_s2_palavras_simples.py` | Create | AT-001 a AT-010, vermelhos antes do código | None |
| 2 | `sdd/bin/simples.py` | Create | Decision 1: regra única e comando `define` | 1 |
| 3 | `sdd/bin/fatias.py` | Modify | campo `simples` em `LINHA`/`montar`/`ler`; `recusa_simples`; fim proibido | 2 |
| 4 | `sdd/bin/roadmap.sh` | Modify | `linha_fatia` mostra o campo; texto de uso | 3 |
| 5 | `sdd/bin/roadmap-gravar.sh` | Modify | `--simples`, cobrança da ficha nova, aviso da antiga, `VIZINHOS`, texto de uso | 2, 3, 4 |
| 6 | `sdd/bin/design-lint.py` | Modify | confere a seção; avisa sem ela | 2 |
| 7 | `sdd/bin/cartao.sh` | Modify | `--abrindo`, `--tarefa`, texto simples, Decision 7 | 2, 4 |
| 8 | `sdd/bin/abertura.sh` | Modify | cartão no fim, nas 6 fases; cabeçalho de uso | 7 |
| 9 | `sdd/templates/DEFINE_TEMPLATE.md`, `sdd/templates/DESIGN_TEMPLATE.md`, `sdd/templates/FICHA_FRENTE_TEMPLATE.md` | Modify | campo e exemplo aprovado | 2 |
| 10 | `.agents/skills/sdd-define/web/assets/DEFINE_TEMPLATE.md`, `.agents/skills/sdd-define/web/assets/DEFINE_EXEMPLO.md`, `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md` | Modify | os mesmos campos no modo web | 9 |
| 11 | `.agents/skills/sdd-define/SKILL.md`, `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | escrever a frase e rodar `simples.py define`; versão | 2, 9 |
| 12 | `.agents/skills/sdd-design/SKILL.md`, `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | escrever a seção; o que o lint cobra; versão | 6, 9 |
| 13 | `.agents/skills/sdd-build/SKILL.md`, `.agents/skills/sdd-build/references/como-falar.md`, `.agents/skills/sdd-build/web/MODO_WEB.md` | Modify | cartão da tarefa antes de cada uma; exemplo; versão | 7 |
| 14 | `.agents/skills/sdd-roadmap/SKILL.md`, `.agents/skills/sdd-roadmap/references/como-falar.md` | Modify | Objetivo em palavras simples, `--simples`, cartão; versão | 5, 7 |
| 15 | `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md`, `docs/pt-BR/guia-do-aluno.md`, `docs/cli-conventions.md` | Modify | os dois cartões, o texto simples, os exits | 5, 7 |
| 16 | `sdd/WORKFLOW_CONTRACTS.yaml`, `MANIFEST.txt` | Modify | contrato do cartão; 2 arquivos novos no pacote | 1, 2, 7 |
| 17 | `tests/test_f78_cartao.py`, `tests/test_f62_fatia.py`, `tests/test_design_lint.py` | Modify | linha sem "depois de"; `--simples` nas inclusões; aviso novo fora das comparações com o lint antigo | 5, 6, 7 |
| 18 | `tests/test_f14_textos.py`, `tests/test_f18_f20_textos.py`, `tests/test_f27_textos.py`, `tests/test_contrato_build_release.py`, `tests/test_correcoes_w0.py`, `tests/test_f15_slots_textos.py`, `tests/test_f19_textos.py`, `tests/test_f73_upgrade_atrasado.py` | Modify | versões das 4 skills | 11, 12, 13, 14 |

**Total Files:** 18

---

## Tarefas em palavras simples

| # | O que muda | Pronto quando |
|---|---|---|
| 1 | Escrever primeiro as provas de que tudo isto funciona. | As provas rodam e reprovam, porque nada foi construído ainda. |
| 2 | Criar a regra única do que é um texto curto e preenchido. | Um texto vazio ou comprido demais é recusado, com o motivo. |
| 3 | Dar a cada fatia da fila um lugar para a explicação simples. | Uma fatia antiga continua sendo lida como antes. |
| 4 | Mostrar a explicação simples quando alguém lista as fatias. | A lista traz a explicação ao lado de cada fatia. |
| 5 | Pedir a explicação simples ao pôr uma frente ou fatia nova na fila. | Sem a explicação, nada é enviado, e a pessoa vê o que falta. |
| 6 | Conferir se o plano de construção explica cada tarefa em palavras simples. | Um plano com tarefa sem explicação é devolvido com o número dela. |
| 7 | Fazer o resumo usar as palavras simples e ganhar uma versão curta por tarefa. | O resumo mostra a tarefa certa, com palavras simples, num trabalho retomado. |
| 8 | Fazer o resumo aparecer sozinho ao começar cada fase. | Abrir uma fase mostra o resumo sem ninguém pedir. |
| 9 | Pôr nos modelos de documento o espaço da explicação, com um exemplo. | Quem abre um modelo vê onde escrever e um exemplo pronto. |
| 10 | Levar o mesmo espaço aos modelos de quem trabalha pelo navegador. | Os dois modelos do navegador têm o mesmo espaço e o mesmo exemplo. |
| 11 | Ensinar a IA a escrever a explicação da entrega ao definir o que será feito. | O guia dela manda escrever a frase e conferir antes de entregar. |
| 12 | Ensinar a IA a explicar cada tarefa ao planejar a construção. | O guia dela manda escrever as duas frases de cada tarefa. |
| 13 | Ensinar a IA a mostrar o resumo curto antes de cada tarefa. | O guia dela traz o passo e um exemplo de resposta. |
| 14 | Ensinar a IA a pedir a explicação simples quando a fila ganha algo novo. | O guia dela traz a pergunta e o que fazer com um "não sei". |
| 15 | Explicar nos manuais o resumo automático e as palavras simples. | Os manuais em português e em inglês contam a mesma coisa. |
| 16 | Incluir as peças novas no pacote que os alunos instalam. | O pacote montado traz as peças novas. |
| 17 | Atualizar as provas antigas que esperavam o texto de antes. | As provas antigas passam, com a mesma exigência de antes. |
| 18 | Atualizar o número da versão onde ele é conferido. | Nenhuma prova de versão reprova. |

---

## Recuperação

N.A. — nenhum efeito persistente: só arquivos do pacote, que o git desfaz. O gravador continua enviando só com `--push` e o OK da pessoa.

---

## Landmines aplicáveis

Varredura de 2027-01-02 pelos nomes do manifest e pelos conceitos (bash, Python no Windows, teste, versão de skill, fila).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---|---|---|---|
| regra nova no lint do DESIGN derruba moldes de teste | LM-091 | ✔ tratado | sem a seção, só ⚠️; os módulos que rodam o lint entram na conferência do #6 |
| versão de skill fixada em testes | LM-037, LM-061 | ✔ tratado | #18 lista os 8 módulos; `check-versions.py --base` no Verify Gate |
| teto de 500 linhas da SKILL.md | LM-038 | ✔ tratado | a `sdd-define` tem 490: até 5 linhas novas |
| saída em cp1252 e `\r\n` no Windows | LM-014, LM-015, LM-030 | ✔ tratado | `simples.py` reconfigura a saída; testes com `encoding="utf-8"` |
| `bash` do WSL no Windows | LM-029 | ✔ tratado | a abertura chama `bash` de dentro do bash; o `cartao.sh` segue com `SDD_CARTAO_BASH` |
| fallback silencioso esconde caminho errado | LM-017 | ✔ tratado | o AT-002 cala com `cartao.sh` ausente e com erro; o AT-001 prova a fala pelo caminho real, com `--raiz` de outra pasta |
| aviso gasto por `2>/dev/null` | LM-019 | ✔ tratado | o cartão roda em processo próprio |
| script antigo ignora opção nova e sai 0 | LM-085 | ✔ tratado | o `cartao.sh` da s1 recusa opção desconhecida com 64; a abertura só imprime com 0 |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | o Verify Gate procura cada `test_f78s2_at0NN_` |
| plataforma por `os.name` no teste | LM-042 | ✔ tratado | constantes do `tests/apoio.py` |
| teste que varre o repositório inteiro | LM-100 | ✔ tratado | o AT-005 olha só DESIGN sem a seção e ficha, e só o que esta regra acusa |
| testes de tempo caem em paralelo | LM-031 | ✔ tratado | vermelho só com carga se repete sozinho; o limite de 5 s vai no relatório, não na suíte |
| guarda do `rm` na sessão | LM-090 | ✔ tratado | `test_python_resolver.Limpeza` vale pelo CI |
| data calculada na carga do módulo | LM-087 | N.A. | nenhum teste novo usa a data do dia |
| base que anda durante o build | LM-081 | ✔ tratado | `git fetch` e comparação antes do gate final |
| teto do ledger na fatia 2 | LM-083 | ✔ tratado | ledger próprio desta fatia |
| revisão do DESIGN só por leitura | LM-065 | ✔ tratado | revisor e auditor, mais os testes vermelhos antes do código |
| número longo de run no documento | LM-012 | ✔ tratado | nenhum id de run citado |
| teto por grupo de processos; PATH restrito; `-text` na evidência; forma de chave em fixture; scanner da vitrine | LM-016, LM-034, LM-048, LM-054, LM-078 | N.A. | a frente não usa nada disso |

---

## Contrato de aceite

N.A. (1 camada)

---

## Agent Assignment Rationale

N.A. — arquivos acoplados pela mesma regra; um autor só mantém nomes e frases iguais.

---

## Code Patterns

### Pattern 1: carregar o módulo ao lado

```python
def modulo(nome):   # com sys.dont_write_bytecode ligado: nada de __pycache__ no projeto
    spec = importlib.util.spec_from_file_location("sdd_" + nome, os.path.join(BIN, nome + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
```

### Pattern 2: a fase da skill, na abertura

```bash
FASE_CARTAO=""
case "${SKILL}" in
  sdd-brainstorm|sdd-define|sdd-ux-review|sdd-design|sdd-build|sdd-release) FASE_CARTAO="${SKILL#sdd-}" ;;
esac
if [ -n "${FASE_CARTAO}" ] && [ -f "${BIN}/cartao.sh" ]; then
  cartao="$(bash "${BIN}/cartao.sh" --abrindo "${FASE_CARTAO}" --raiz "${RAIZ}" </dev/null 2>/dev/null)" \
    && [ -n "${cartao}" ] && printf '%s\n' "${cartao}"
fi
```

---

## Data Flow

```text
1. a pessoa pede a fase → a skill roda abertura.sh (assinatura, versão, cópia da skill)
2. abertura.sh → cartao.sh --abrindo <fase> → branch, fila, documentos → itens, ou nada
3. a skill repete as linhas; depois marca o início da fase
4. no Build, antes de cada tarefa → cartao.sh --tarefa → 1ª "- [ ]" → # do manifest → texto simples
```

---

## Integration Points

N.A. — nenhum sistema externo; o cartão não vai à rede.

## Interfaces entre camadas

N.A. — 1 camada (o pacote não tem `layers:`).

---

## Testing Strategy

| Tipo | Escopo | Arquivo | O que prova |
|---|---|---|---|
| Integração | AT-001, AT-002 | `tests/test_f78_s2_palavras_simples.py` | as 6 fases pela `abertura.sh` de verdade; silêncio em cada estado; uma linha com duas features |
| Integração | AT-003, AT-004 | idem | 2 de 5 prontas mostra a 3; célula com vários arquivos; nome repetido; 160 inteiro, 161 cortado; DEFINE acima da fatia |
| Integração | AT-005, AT-006 | idem | os DESIGNs e fichas do repositório sem acusação desta regra; cada forma de reprovar, e a `main` sem commit novo |
| Integração | AT-007, AT-008 | idem | os 3 consertos; texto hostil em todos os campos; foto de arquivos, índice e refs igual antes e depois |
| Texto | AT-009 | idem | skills, moldes e guias nas 2 línguas |
| Regressão | AT-010 | idem, mais os módulos do Verify Gate | linha antiga lida igual; cartão a pedido até 8 linhas; drive e fluxo com a seção |
| Comportamento | A-001 | saídas em `sdd/reports/evidence/CARTAO_RETOMADA_s2/` | 3 sessões novas do agente: abrir fase, começar tarefa, voltar no meio; fora do Verify Gate |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/bin/abertura.sh` | `sdd-brainstorm\|sdd-define\|sdd-ux-review\|` | `sdd-brainstorm\|sdd-define\|` | a Revisão de UX abre sem o cartão |
| `AT-003` | `sdd/bin/cartao.sh` | `iguais[min(antes, len(iguais) - 1)]` | `iguais[0]` | nome repetido mostra o texto da outra tarefa |
| `AT-006` | `sdd/bin/simples.py` | `if len(t) > TETO:` | `if False:` | texto de 161 caracteres aprovado |
| `AT-007` | `sdd/bin/cartao.sh` | `if DECISAO_DA_FRENTE:` | `if False:` | frente encerrada com próxima ação |

---

## Error Handling

| Erro | O que acontece | Repete? |
|---|---|---|
| `cartao.sh` ausente, antigo ou com erro | a abertura sai como hoje, exit 0 | Não |
| `simples.py` ausente ao lado | `cartao.sh` e gravador: 64 com o conserto; `design-lint.py`: reprova só com a seção presente | Não |
| fila, ficha ou fatias fora do molde | linha Aviso | Não |
| `--tarefa` sem lista | exit 10; a skill escreve uma frase | Não |

---

## Configuration

N.A. — nenhuma chave nova.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco. Os textos da fila passam pela varredura de dado pessoal e segredo do gravador, sem dispensa.
3. **Credencial de cada agente ou integração:** N.A. — leitura local; `GIT_ALLOW_PROTOCOL=none` continua valendo.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum. O texto do projeto é dado: uma linha, sem caractere de controle, até 160; as skills dizem que uma ordem escrita nele nunca se obedece (AT-008, AT-009).

---

## Desempenho

N.A. — sem banco. A abertura com o cartão fica abaixo de 5 s neste repositório, medida no BUILD_REPORT.

---

## Observability

N.A. — comando local, sem serviço.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | design-agent | Initial version |
| 1.1 | 2027-01-02 | build-agent | #10 ganha o DEFINE de exemplo; #17 troca `test_f66_abertura.py`, que passou sem mudança, por `test_design_lint.py` |
| 1.2 | 2027-01-02 | build-agent | avaliação, raio de impacto e revisões: as 2 linhas da tarefa também na resposta que termina com tarefa pendente; número da tarefa é o da 1ª pendente; formas do rótulo e do campo listadas no código (INV-005); `sdd-iterate` 2.2.5 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CARTAO_RETOMADA_s2.md`
