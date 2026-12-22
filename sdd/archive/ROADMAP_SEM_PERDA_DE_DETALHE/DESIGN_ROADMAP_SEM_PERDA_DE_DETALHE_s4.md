# DESIGN: ROADMAP_SEM_PERDA_DE_DETALHE_s4 — fatia 4, a investigação com mais de um destino

> Como o gravador ganha a investigação extra (`investigacao <ID> --nome`) e o verbo `apontamento`, o leitor mostra as
> investigações e os apontamentos (Prompt de início e `roadmap.sh investigacoes <ID>`), um script novo monta o resumo que
> sai para outro repositório, e o gate reconhece a investigação da frente. Contrato:
> `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md` (AT-001 a AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s4 (frente F62, fatia 4) |
| **Código** | F62.1/s4 |
| **Date** | 2026-12-21 |
| **Author** | design-agent (pipeline autônomo a pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md` (v1.1) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
pessoa + agente (sdd-roadmap)
   │  investigacao F62 --de A --nome pesquisa-web                 (extra: sdd/investigacoes/F62/pesquisa-web.md)
   │  apontamento F54 --para sdd/investigacoes/F51.md --texto T   (grava ou troca a frase)
   │  apontamento F54 --para sdd/anexos/F55/x.md --retirar        (tira a linha)
   ▼
roadmap-gravar.sh ──importa──► sdd/bin/apontamentos.py  (molde, leitura, alvo, gravar e retirar: num lugar só)
   │  busca origin/main ─► conferir_versao (agora com apontamentos.py)
   │  frente na fila · alvo existe na padrão (git cat-file) · varre a frase · commit só com o arquivo ─► --push
   ▼
origin/main: sdd/investigacoes/<ID>/<nome>.md · sdd/apontamentos/<ID>.md
   ▲
roadmap.sh ──importa──► sdd/bin/apontamentos.py
   ├─ ficha <ID> --prompt   prompt · Investigações (com a data) · Apontamentos · anexos · decisões · fatias
   ├─ investigacoes <ID>    o mesmo bloco, sozinho (0 · 11 sem nada · 2 fora do molde)
   └─ lint                  aceita sdd/investigacoes/<ID>/<nome>.md de uma frente da fila
quadro / quadro --json: nunca leem as extras nem os apontamentos

investigacao-resumo.sh <investigação no disco> (--listar | --itens I-01,I-03 | --secoes 2,5) --para <arquivo fora de git>
   └─ escolhe · monta (cabeçalho sem o nome do repositório) · varre (docs-varredura) · avisa na tela · grava (sem sobrescrever)

verify-gate.sh: a linha Investigação aceita também sdd/investigacoes/<ID>[/<nome>].md
```

---

## Components

| Componente | Papel |
|---|---|
| `sdd/bin/apontamentos.py` | módulo puro (stdlib): o molde da linha, a leitura do arquivo, a forma do alvo, a data da investigação pelo cabeçalho, gravar e retirar sobre o texto |
| `sdd/bin/roadmap-gravar.sh` | `--nome` no verbo `investigacao`; o verbo `apontamento` (recusas, varredura, commit, reenvio); `apontamentos.py` na conferência de versão |
| `sdd/bin/roadmap.sh` | o bloco de investigações e apontamentos no `ficha --prompt`; o comando `investigacoes <ID>`; o `lint` aceita as extras |
| `sdd/bin/investigacao-resumo.sh` | script novo: lista, escolhe, monta, varre e grava o resumo fora de repositório |
| `sdd/bin/verify-gate.sh` | a linha Investigação aceita o caminho da investigação da frente |
| `sdd-roadmap` (skill), `DEFINE_TEMPLATE.md`, guias | quando usar, o cuidado com dado privado, a linha Investigação |

---

## Key Decisions

### Decision 1: O apontamento é o caminho do alvo, num arquivo próprio da frente

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** o alvo precisa dizer a frente, o tipo (investigação ou anexo) e o nome; o agente que abre a frente precisa
abri-lo; o gravador precisa conferir que existe.
**Choice:** `sdd/apontamentos/<ID>.md`, cabeçalho `# Apontamentos da frente <ID>`, linha em branco, o comentário
`<!-- Gravado só pelo gravador (roadmap-gravar.sh apontamento); uma linha por alvo. -->`, linha em branco; depois
`- <caminho> · <frase>`, uma por alvo, na ordem em que entraram. O caminho casa uma de 3 formas (`ALVO`):
`sdd/investigacoes/<ID2>.md`, `sdd/investigacoes/<ID2>/<nome>.md` (`<nome>` em `[a-z0-9-]{1,60}`) ou
`sdd/anexos/<ID2>/<arquivo>` (`<arquivo>` = `[a-z0-9-]{1,60}` + `.md|.txt|.csv|.json|.yaml|.yml`), com `<ID2>` em
`[A-Za-z0-9_]+`. Como a linha começa pelo caminho, que não tem espaço nem `·`, a frase pode ter ` · `.
**Rationale:** o caminho é a identidade que o git já confere (`cat-file -e <base>:<caminho>`) e o que o agente abre; o
arquivo próprio não toca a fila, e o leitor antigo nunca o vê (medido na s3).
**Alternatives Rejected:** 1. `<ID2> · <tipo> · <nome>` — rejeitada porque obriga a montar o caminho de volta e cria um
2º vocabulário · 2. chave na fila — rejeitada porque o leitor antigo recusa a fila inteira.
**Consequences:** o caminho do anexo muda se o anexo for renomeado (não há verbo de renomear); o leitor avisa com ⚠️.

### Decision 2: Gravar troca a frase no lugar; retirar tira a linha

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** decisão do Roberto: apontar de novo troca a frase; um apontamento errado pode sair.
**Choice:** `apontamento <ID> --para <c> --texto <f>`: sem linha do alvo, acrescenta no fim; com linha, troca a frase,
na mesma posição; frase igual ⇒ 10. `--retirar` (sem `--texto`): tira a linha; sem a linha ⇒ 2. O alvo é conferido na
padrão só ao gravar. Frase: `strip`, não vazia, até 300, sem `docs-varredura:`, numa linha (o gravador já recusa
caractere de controle em toda opção). O arquivo que fica só com o cabeçalho continua no repositório.
**Rationale:** a frase muda com o entendimento; o apontamento é ponteiro, não decisão, e o git guarda o histórico.
**Alternatives Rejected:** 1. linha riscada com motivo (como a fatia) — rejeitada porque o ponteiro errado continuaria
aparecendo para quem abre a frente · 2. apagar o arquivo quando vazio — rejeitada porque o commit ficaria com 2 formas.
**Consequences:** um verbo, duas operações; mensagens de commit `roadmap: apontamento <ID> <caminho>` e
`roadmap: apontamento <ID> retirar <caminho>`. Sem `--push`, depois do diff do apontamento ou da investigação extra, o
gravador imprime `⚠️ a varredura não reconhece nome de cliente nem outro dado pessoal em texto livre; leia antes do --push:
a padrão é pública e guarda o histórico (retirar não apaga)` (G14, aplicado no Define).

### Decision 3: A investigação extra reusa o verbo `investigacao`

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** o verbo já tem teto, varredura, `{{CODIGO}}`, reenvio e "já está assim ⇒ 10".
**Choice:** `--nome` passa a valer no `investigacao`; com ele, `CAMINHO_INVEST = sdd/investigacoes/<ID>/<nome>.md`, o
nome reduzido por `nome_anexo` (sem a extensão do `--de`: sempre `.md`), mensagem `roadmap: investigacao <ID> <nome>`.
O `--nome` do `investigacao` sai da recusa de "R$" (`PUBLICAS`), como o do anexo. O `incluir` continua sem extra.
**Rationale:** um caminho de código, já revisado em 3 fatias.
**Alternatives Rejected:** 1. verbo novo `investigacao-extra` — rejeitada porque duplicaria o reenvio · 2. guardar a
extra como anexo — rejeitada pelo Roberto (abordagem A).
**Consequences:** `nome_anexo` ganha um parâmetro para fixar a extensão.

### Decision 4: A data da investigação

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** só 1 das 9 investigações tem o cabeçalho do molde; commit recente não prova pesquisa recente (Codex).
**Choice:** `apontamentos.data_conferida(texto)`: nas linhas antes do 1º título `## `, a 1ª que começa por `Conferido em:`
(com ou sem `**`) e traz `AAAA-MM-DD` ⇒ `conferida em AAAA-MM-DD`. Senão o leitor usa
`git log -1 --format=%cs <REF> -- <caminho>` ⇒ `gravada em AAAA-MM-DD`; sem saída, `sem data`.
**Rationale:** o rótulo diz de onde veio a data; o leitor não adivinha datas escritas de 5 jeitos.
**Alternatives Rejected:** 1. ler "Data:", "Lida em" etc. — rejeitada: 4 formatos para 8 arquivos, frágil · 2. só o git —
rejeitada porque perde a data de conferência quando ela existe.
**Consequences:** uma chamada de git por investigação mostrada.

### Decision 5: O bloco no Prompt de início e o comando `investigacoes`

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** a sessão nova recebe o `ficha --prompt` pela `sdd-new-session`; uma frente sem ficha também precisa ver.
**Choice:** função `bloco_investigacoes(fid)` no leitor, lida da `REF`. Linhas:
`Investigações da frente:` e `- sdd/investigacoes/<ID>.md · conferida em …` (a principal primeiro, depois as extras em
ordem de nome); `Apontamentos da frente (sdd/apontamentos/<ID>.md):` e
`- <caminho> · <data se investigação> · <frase>`, com ` ⚠️ o arquivo não existe mais` no fim quando o alvo falta, e
`⚠️ sdd/apontamentos/<ID>.md tem <k> linha(s) fora do molde` quando for o caso. No `--prompt`, o bloco sai depois do
prompt e antes dos anexos, com uma linha em branco antes; sem investigação e sem apontamento, nada (saída de hoje).
`roadmap.sh investigacoes <ID>`: o bloco, 0; nada ⇒ 11; arquivo fora do molde ⇒ o bloco com as linhas 🔴 e 2.
**Rationale:** um lugar para montar, dois para mostrar; a frente sem investigação fica byte a byte igual (AT-010).
**Alternatives Rejected:** 1. só no `--prompt` — rejeitada porque a frente sem ficha não teria onde ver · 2. no
`estado` — rejeitada pelo ruído numa tela de todas as frentes.
**Consequences:** os testes da s1 que conferem o `--prompt` de frente com anexo continuam valendo (sem investigação na
fixture); a F62 real passa a mostrar a linha da investigação.

### Decision 6: O resumo é um script próprio, que lê do disco e grava fora de repositório

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** o gravador envia e o leitor nunca grava; o caso real é um `INVESTIGACAO_<F>.md` de um repositório privado.
**Choice:** `sdd/bin/investigacao-resumo.sh` (bash + Python no heredoc, como o gravador), sem git obrigatório:
- `--listar`: os I-nn (linhas de tabela `| I-nn |` fora de cerca) e as seções numeradas (títulos `## ` a `###### `, com
  até 3 espaços antes, fora de cerca, na ordem, com o número); 0.
- `--itens I-01,I-03` e/ou `--secoes 2,5` + `--para <arquivo>`: item ou seção inexistente, repetido no documento, ou
  pedido 2 vezes ⇒ 2; a seção vai do título até o próximo título de nível igual ou maior.
- `--para`: recusa se existe, se a pasta não existe, ou se `git -C <pasta> rev-parse --show-toplevel` sai 0.
- Cabeçalho: `# Resumo de investigação`, linha em branco, `Origem: investigação da frente <ID>` (o `<ID>` do caminho
  `sdd/investigacoes/<ID>.md` ou `…/<ID>/<nome>.md`) ou `Origem: investigação de outro repositório`;
  `Conferida em: AAAA-MM-DD` ou `Conferida em: não informada`; `Versão do código: <commit do cabeçalho>` ou
  `Versão do código: não informada`; e a linha `> Só os itens escolhidos. As provas citam arquivos do repositório de
  origem, que quem lê pode não alcançar.` Depois, para itens, o cabeçalho da tabela (`| ID | Classe | Afirmação |
  Evidência |` e o separador) e as linhas na ordem do documento; para seções, o texto de cada uma, na ordem do documento.
- Varredura: o texto montado passa pelo `docs-varredura.sh --pasta` (o mesmo contrato do `varrer` do gravador: 1 recusa
  sem o trecho; 2 recusa sem `--aceito-nao-conferido`, e com ele aplica `regras_do_arquivo`); `docs-varredura:` no texto
  escolhido ⇒ 2.
- Avisos na tela: sempre o do que a varredura não reconhece; `⚠️ I-30 cita I-04, que ficou de fora` para cada `I-nn`
  citado num item escolhido e não escolhido; `⚠️ o texto escolhido cita o nome do repositório de origem (<k> vez(es))`,
  com o nome tirado de `basename` da raiz git do arquivo (e do `origin`, se houver), comparado sem caixa; o nome nunca é
  impresso.
- Grava com `open(…, "x")`, em UTF-8 e `\n`; 0 com `GRAVADO: <arquivo>` e a seta "leia o arquivo inteiro antes de usar".
**Rationale:** o resumo existe para atravessar repositórios; ler do disco serve ao privado, e gravar fora de git impede o
commit antes da leitura.
**Alternatives Rejected:** 1. verbo do gravador — rejeitada: o gravador envia para a padrão deste repositório, e o resumo
vai para outro · 2. subcomando do `roadmap.sh` — rejeitada: o leitor nunca grava · 3. stdout — rejeitada: a linha
`RESULTADO:` entraria no arquivo redirecionado (o defeito do custo da s1 e da s2).
**Consequences:** um script a mais no pacote (MANIFEST, cli-conventions, contratos); sem o `docs-varredura` ao lado, recusa
sempre.

### Decision 7: O gate reconhece a investigação da frente

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** `verify-gate.sh:219` só aceita `INVESTIGACAO_…`, `N.A. — …` e `pulada — …`.
**Choice:** a regex ganha a alternativa `` `?sdd/investigacoes/[A-Za-z0-9_]+(/[a-z0-9-]+)?\.md`? `` no começo da célula;
o resto da célula (` · conferida em …`) é livre como hoje. O molde `{…}` continua avisando. O `DEFINE_TEMPLATE.md`
cita a forma nova na linha Investigação.
**Rationale:** conserto de forma, sem ler disco, como o caso `INVESTIGACAO_`.
**Alternatives Rejected:** 1. conferir que o arquivo existe — rejeitada: o gate roda na worktree, e a investigação mora na
padrão; daria falso aviso numa pasta atrasada.
**Consequences:** os DEFINEs das s1 a s3 e o da F51 deixam de avisar.

### Decision 8: Lint, conferência de versão, skills e documentos

| **Status** | Accepted | · | **Date** | 2026-12-21 |

**Context:** AT-005, AT-009, AT-010; LM-037 (MANIFEST), LM-061 (versão fixada em teste).
**Choice:** `investigacoes_da_padrao` aceita `sdd/investigacoes/<ID>/<nome>.md` de frente da fila (o JSON continua só com
a data da principal); `VIZINHOS` ganha `apontamentos.py`; `sdd-roadmap` 1.11.0 → 1.12.0 (seção "Investigação extra,
apontamento e resumo": quando usar; o OK antes do `--push`; o resumo é lido inteiro pela pessoa antes de ir a outro
repositório; sem dado pessoal de terceiros na frase) e o teste que fixa `1.11.0`; `DEFINE_TEMPLATE.md`;
`docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` (os comandos, o leitor antigo, o G14 valendo para os arquivos
novos); `docs/cli-conventions.md` (exits do `investigacoes`, do `apontamento` e do script novo);
`sdd/WORKFLOW_CONTRACTS.yaml`; `MANIFEST.txt`.
**Rationale:** a skill conduz o agente; o guia é o contrato para quem lê.
**Alternatives Rejected:** 1. mudar a `sdd-new-session` — rejeitada: o bloco chega pelo `--prompt` que ela já entrega.
**Consequences:** o número da `sdd-roadmap` muda num teste.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---------|------|-----------|--------------|
| 1 | `sdd/bin/apontamentos.py` | Create | molde, leitura, alvo, data, gravar e retirar | — |
| 2 | `sdd/bin/roadmap-gravar.sh` | Modify | `--nome` na investigação, verbo `apontamento`, conferência de versão, uso | 1 |
| 3 | `sdd/bin/roadmap.sh` | Modify | bloco no `--prompt`, `investigacoes <ID>`, lint das extras, uso | 1 |
| 4 | `sdd/bin/investigacao-resumo.sh` | Create | o resumo | — |
| 5 | `sdd/bin/verify-gate.sh` | Modify | a linha Investigação | — |
| 6 | `sdd/templates/DEFINE_TEMPLATE.md` | Modify | a forma nova da linha Investigação | 5 |
| 7 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | 1.12.0: a seção nova | 2, 3, 4 |
| 8 | `docs/fronts-queue.md` | Modify | os comandos, o leitor antigo, G14 | 2, 3, 4 |
| 9 | `docs/pt-BR/fronts-queue.md` | Modify | idem, em português | 2, 3, 4 |
| 10 | `docs/cli-conventions.md` | Modify | os exits novos | 2, 3, 4 |
| 11 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | os comandos e o script novo | 2, 3, 4 |
| 12 | `tests/test_f62_apontamento.py` | Create | AT-001 a AT-010 | 1 a 11 |
| 13 | `tests/test_f73_upgrade_atrasado.py` | Modify | o número da `sdd-roadmap` (LM-061) | 7 |
| 14 | `MANIFEST.txt` | Modify | as linhas de #1, #4 e #12 | 1, 4, 12 |

**Total Files:** 14

---

## Landmines aplicáveis

Varredura rodada em 2026-12-21 com os termos roadmap, gravador, investigac, apontament, verify-gate, CRLF, MANIFEST,
versão, varredura, SKILL, unittest, e-mail, push, git show, Windows, resumo, show-toplevel, heredoc, bash, stdout, regex,
gate e teste.

| LM | Veredito | Como |
|----|----------|------|
| LM-064 (I/O de conteúdo em modo texto troca CRLF) | ✔ tratado | o arquivo dos apontamentos é lido da padrão e escrito pelo `montar_commit` em bytes, como o das fatias; a extra passa pelo caminho da investigação de hoje |
| LM-037 (arquivo novo sem linha no MANIFEST) | ✔ tratado | #14 no mesmo commit de #1, #4 e #12 |
| LM-061 (versão de skill fixada em teste) | ✔ tratado | `grep -rnF '1.11.0'` em `tests`, nas skills, `references/` e `web/` antes do gate (#7, #13) |
| LM-038 (SKILL.md até 500 linhas; `sdd-roadmap` em 371) | ✔ tratado | a seção nova cabe em até 30 linhas; `wc -l` e `test_conversa` antes do gate |
| LM-058 (discover sem teste sai 0) | ✔ tratado | `test -f tests/test_f62_apontamento.py` no gate |
| LM-012 (11 dígitos seguidos barram o publish-gate) | ✔ tratado | o CPF de teste nasce em tempo de execução (`cpf_valido()` da Base) |
| LM-020 (dado falso por extenso no log) | ✔ tratado | as mensagens de falha dos testes de varredura não imprimem a saída bruta; o CPF e o e-mail são montados em execução |
| LM-006 (script que só roda em repositório git; asserção de bloqueio pelo motivo errado) | ✔ tratado | o resumo não exige git (lê do disco); os testes do resumo montam a investigação de exemplo no próprio teste, sem ler `sdd/investigacoes/` (que pode faltar numa cópia de `git archive`), e cada recusa confere o exit exato e a frase do motivo |
| LM-073 (conferir que existe o que o teste criou) | ✔ tratado | as recusas conferem que o `--para` não foi criado e que a padrão não ganhou commit; as gravações conferem o conteúdo novo, não só a existência |
| LM-085 (versão anterior ignora argumento novo e sai 0) | ✔ tratado | o gravador antigo recusa `--nome` no `investigacao` e o verbo `apontamento` (64, pela lista `PERMITIDAS` e `VERBOS`); o novo recusa rodar com um `apontamentos.py` diferente do da padrão (AT-010) |
| LM-014, LM-015, LM-029 (Windows: encoding e bash) | ✔ tratado | os testes usam `encoding="utf-8", errors="replace"` e a constante `BASH` de `tests/apoio.py`; o heredoc do resumo reconfigura stdout e stderr como o do gravador |
| LM-046 (regex de e-mail sem teto) | N.A. | a varredura é a do `docs-varredura`, sem regex nova de e-mail; as regex novas (`ALVO`, `LINHA`) têm teto ou casam linha curta |
| LM-081 (outra frente publica no meio do build) | ✔ tratado | `git fetch` e `git diff --stat <base>..origin/main -- sdd/bin .agents/skills/sdd-roadmap docs tests` antes do Verify Gate final |
| LM-082 (suíte com `&`) | ✔ tratado | o gate roda pela ferramenta em segundo plano, nunca com `&` |
| LM-070 (editar durante a suíte) | ✔ tratado | nenhuma edição com a suíte rodando; a sabotagem roda módulo a módulo |

---

## Contrato de aceite

N.A. (1 camada: scripts de linha de comando e o texto das skills que os chamam).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 14 | o repositório não tem agentes especialistas; o Build faz direto |

---

## Code Patterns

### Pattern 1: o molde (`apontamentos.py`)

```python
PASTA = "sdd/apontamentos"
ALVO = re.compile(r"^sdd/(?:investigacoes/([A-Za-z0-9_]+)(?:/([a-z0-9-]{1,60}))?\.md"
                  r"|anexos/([A-Za-z0-9_]+)/[a-z0-9-]{1,60}\.(?:md|txt|csv|json|yaml|yml))$")
LINHA = re.compile(r"^- (\S+) · (\S.*)$")
CONFERIDO = re.compile(r"^\**Conferido em:?\**:?\s*(\d{4}-\d{2}-\d{2})")
TETO_TEXTO = 300

def frente_do_alvo(caminho):   # o <ID2> do alvo, ou None fora das 3 formas
    m = ALVO.match(caminho)
    return (m.group(1) or m.group(3)) if m else None
```

### Pattern 2: o alvo conferido na padrão (gravador)

```python
if git("cat-file", "-e", "%s:%s" % (base, ALVO_PEDIDO))[0] != 0:
    recusa("o alvo %s não existe na origin/%s; nada foi enviado" % (ALVO_PEDIDO, PADRAO),
           "confira o caminho (bash sdd/bin/roadmap.sh investigacoes %s mostra as da outra frente)." % outra)
```

### Pattern 3: a seção do resumo

```python
TITULO = re.compile(r"^ {0,3}(#{2,6})\s+\S")   # revisão D1, N1: até 3 espaços antes do #, como no markdown

def secao(linhas, i):   # i = índice do título; vai até o próximo título de nível igual ou maior, fora de cerca
    nivel = len(TITULO.match(linhas[i]).group(1))
    fim = next((j for j in range(i + 1, len(linhas)) if titulo(linhas, j) and nivel_de(linhas[j]) <= nivel), len(linhas))
    return linhas[i:fim]
```

---

## Data Flow

1. Na sessão que planeja, o agente monta `apontamento F54 --para … --texto …` e roda sem `--push`: o diff mostra a linha.
2. Com o OK, `--push`: busca, confere a versão, a frente, o alvo e a frase, varre, envia.
3. A sessão que abre a F54 recebe no Prompt de início a investigação da F51, com a data e a frase.
4. Para outro repositório: `investigacao-resumo.sh <arquivo> --listar`, depois `--itens …  --para ~/Desktop/resumo.md`;
   a pessoa lê; no destino, `roadmap-gravar.sh anexo <ID> --de ~/Desktop/resumo.md`, com o OK de sempre.

---

## Integration Points

| Ponto | Como |
|---|---|
| `docs-varredura.sh` e `.py` | o `varrer()` do gravador para a frase e a extra; o resumo repete o contrato |
| `sdd-new-session` | entrega o `ficha --prompt`, sem mudança |
| `verify-gate.sh` | só a regex da linha Investigação |
| quadro publicado | não lê `sdd/apontamentos/` nem as extras |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Integração | gravador e leitor sobre um remoto temporário (base `test_f62_fatia.Base`) | `unittest` | AT-001 a AT-006, AT-010 |
| Integração | o resumo sobre investigações de exemplo montadas no teste (no molde da F62: cabeçalho, tabela I-nn, seções numeradas), numa pasta temporária fora de git | `unittest` | AT-007, AT-008 |
| Integração | o `verify-gate.sh` sobre DEFINEs semeados (a linha Investigação) | `unittest` | AT-009 |
| Texto | `-h`, skill, molde, guias | `unittest` | AT-009 |
| Regressão | suíte inteira | `testes-por-modulo.py --paralelo 6` | 0 regressões |

`tests/test_f62_apontamento.py`, uma classe por AT:
- AT-001: extra gravada, 1 commit, só ela, principal e outra extra iguais, fila igual, pasta limpa; sem `--push`, 0 commit,
  o diff e a linha do aviso (G14); nome reduzido e reservado do Windows recusado.
- AT-002: F2 aponta para `sdd/investigacoes/F1.md` (semeada) e para `sdd/anexos/F1/x.md`; troca de frase no lugar;
  retirar só a linha; mensagem do commit; arquivo com o cabeçalho.
- AT-003: frente fora da fila; alvo inexistente; fora das 3 formas (`sdd/frentes/F1.md`, `../`); da própria frente;
  retirar o que não está; frase vazia ou com 301; arquivo da padrão fora do molde; frase igual ⇒ 10. 0 commit em todos.
- AT-004: CPF e e-mail montados na frase, na extra e no resumo; a dispensa na frase e no resumo; sem gitleaks (PATH
  restrito) ⇒ 2, e com `--aceito-nao-conferido` o limpo passa e o CPF continua recusado; 0 arquivo do resumo gravado.
- AT-005: `--prompt` da F2 com a principal (com `Conferido em:` ⇒ "conferida em") e uma extra (sem ⇒ "gravada em" do
  commit), 2 apontamentos (um com o alvo apagado depois ⇒ ⚠️), antes da linha dos anexos; `investigacoes F2` igual; F3
  sem nada ⇒ 11; linha fora do molde ⇒ 2; `lint` sem aviso para a extra de frente da fila e com aviso para a de frente
  que não existe.
- AT-006: gancho `pre-receive` (o da s3): outra sessão aponta para outro alvo ⇒ as duas linhas ficam; troca a frase do
  mesmo alvo ⇒ 20; já tem a linha pedida ⇒ 0 "o 1º envio tinha entrado"; outra sessão grava a mesma extra com outro texto ⇒ 20.
- AT-007: `--listar` do exemplo (em `sdd/investigacoes/F9.md` de uma pasta temporária) mostra os I-nn e as seções;
  `--itens I-01,I-03` ⇒ 2 linhas de afirmação, cabeçalho com "frente F9", "Conferida em: <data do exemplo>",
  "Versão do código: <commit do exemplo>", sem o nome do arquivo; um item que cita outro deixado de fora ⇒ o aviso; um
  exemplo sem cabeçalho (como a F59) com `--secoes` ⇒ 1 seção e "não informada"; o exemplo dentro de um repositório
  temporário cujo nome aparece no texto ⇒ o aviso, sem o nome na saída.
- AT-008: item inexistente, seção 99, pedido repetido, sem escolha, `--para` existente, `--para` dentro de um repositório
  git, arquivo com byte inválido ⇒ 2 ou 64, 0 arquivo gravado.
- AT-009: DEFINE semeado com `sdd/investigacoes/F62.md · …`, `` `sdd/investigacoes/F51.md` ``,
  `sdd/investigacoes/F62/x.md` ⇒ sem a linha `⚠️  investigação`; vazia e molde ⇒ com ela; termos no `-h` dos 3 scripts,
  na skill, no molde e nos 2 guias (`apontamento <ID>`, `sdd/apontamentos/`, `investigacoes <ID>`,
  `investigacao-resumo.sh`, `--retirar`, `leia`, `filter-repo`).
- AT-010: `investigacao` sem `--nome` grava `sdd/investigacoes/F1.md`; `quadro --json`, `estado --json` e
  `sdd/ROADMAP.md` iguais com e sem os arquivos novos; `ficha --prompt` de frente sem nada igual ao de hoje; o gravador
  com um `apontamentos.py` antigo do histórico da padrão recusa (2).

**Sabotagens** (dado e publicação: a frase e o resumo vão para um repositório público):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-004 | `sdd/bin/investigacao-resumo.sh` | a chamada da varredura | nada | o CPF vai para o arquivo |
| AT-004 | `sdd/bin/roadmap-gravar.sh` | o `varrer(` da frase do apontamento | um `pass` | o CPF entra na padrão |
| AT-008 | `sdd/bin/investigacao-resumo.sh` | a recusa do `--para` dentro de git | nada | o resumo é gravado num repositório |
| AT-003 | `sdd/bin/roadmap-gravar.sh` | o `cat-file -e` do alvo | um alvo sempre presente | o apontamento quebrado é gravado |

O trecho exato de cada sabotagem é fixado no Build, depois de o código existir (o trecho a trocar aparece 1 vez).

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| opção que falta ou não vale, alvo fora do molde, escolha fora do molde | `uso` (64) | Não |
| frente fora da fila, alvo inexistente, da própria frente, retirar sem a linha, frase fora da regra, item ou seção inexistente, `--para` que não pode | `recusa` (2) com o conserto | Não |
| varredura VERMELHO, dispensa no texto | `recusa` (2), sem o trecho | Não |
| `apontamentos.py` ausente | gravador: 64; leitor: ⚠️ no `--prompt`, 64 no `investigacoes` | Não |
| push recusado | busca e refaz uma vez (AT-006) | 1 vez |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma chave nova |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo novo; o acesso ao remoto é o do git da pessoa.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco; os arquivos novos são vistos por quem lê o repositório e
   mudam só pelo gravador, com o OK; o resumo fica fora de repositório até a pessoa o ler e anexar.
3. **Credencial de cada agente ou integração:** N.A. — o agente roda os scripts com o git da pessoa.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum aplicado; S10 e S17 já atendidos (AT-004: varredura sem o trecho, sem a dispensa;
   AT-003: a frase numa linha, com teto).

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE).

---

## Observability

Uma linha 🛑 e uma → por recusa, e `RESULTADO:`; as linhas 🔴 da varredura com o rótulo ("o apontamento", "a
investigação", "o resumo"); ⚠️ do alvo que sumiu, do item citado fora do resumo e do nome do repositório.

---

## Advisor Ledger

Rodada D1 (`EXTERNAL_REVIEW_20261221-171740`, exigida pelo `review-design`: 3 arquivos novos): revisor `codex`, 0
achados; auditor `openrouter:deepseek/deepseek-v4-flash`, 1 novo. O Codex já tinha revisado as decisões e a abordagem no
brainstorm (seção "Revisão externa do brainstorm" do BRAINSTORM).

| Nota | Origem | Veredito | Onde |
|---|---|---|---|
| N1 (MED): o nível do título conta errado com espaço antes do `#` | auditor, D1 | APLICADA | Pattern 3 e Decision 6 (até 3 espaços antes); teste no AT-007; `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-21 | design-agent | revisão D1: N1 aplicado (título com espaço antes do #) |
| 1.0 | 2026-12-21 | design-agent | Decisions 1 a 8, manifest de 14 arquivos; o aviso do G14 na Decision 2 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md`
