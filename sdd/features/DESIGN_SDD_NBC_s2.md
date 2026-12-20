# DESIGN: Atualização periódica da base mãe das NBC — s2

> Desenho técnico da F79.1/s2: a conferência mensal das fontes das 9 bases NBC no CFC (script do autor + workflow que
> só abre aviso), a vigência das regras que substituem outras, a semente com histórico e os verbos `novidades` e
> `decidir` da `sdd-nbc-review`, e as duas correções da revisão externa da s1 (jurisdição e fronteira).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_NBC_s2 |
| **Date** | 2026-12-19 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SDD_NBC_s2.md](./DEFINE_SDD_NBC_s2.md) |
| **UX Review** | [UX_REVIEW_SDD_NBC_s2.md](../reviews/UX_REVIEW_SDD_NBC_s2.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
┌──────────────────────────────── SDD Open (autor) ─────────────────────────────────────┐
│                                                                                        │
│  .github/workflows/nbc-cfc.yml  (dia 1, 09:17 UTC · workflow_dispatch)                 │
│     permissions: contents read · issues write                                          │
│        │  python3 -I scripts/nbc_cfc.py conferir . --aviso A --titulo T                │
│        ▼                                                                               │
│  [conferir] sdd/kb/nbc-*/fontes/CATALOGO.md ──► URL conferível? ──► GET (stream, sha)  │
│             scripts/nbc_cfc.json (listas, linha de base, limites) ──► GET listas       │
│        │        nada é gravado em disco além de A e T (fora do projeto)                │
│        ▼                                                                               │
│     exit 0 (nada) │ exit 10 (aviso)  ──► gh issue list/create/edit "NBC: conferência…" │
│                                                                                        │
│  Roberto pede a atualização ──► sdd-kb Ingerir (plano ≤10, OK) ──► regra nova com      │
│     `substitui:` + antiga com `ate:` ──► [vigencias] confere os pares                  │
│        ──► nbc_review.py semente (histórico por regra) ──► sdd-nbc-review 1.x.0        │
└────────────────────────────────────────────────────────────────────────────────────────┘
┌──────────────────────────────── projeto do aluno ─────────────────────────────────────┐
│  /sdd-nbc-review  ──► 1 linha "a versão nova traz N novas e M mudadas" (instalar)      │
│     … revisão da s1, com a regra nova da jurisdição e a fronteira que vê a skill …     │
│  fim ──► "ver agora?" ──► [novidades] fichas (antes/depois, editada?, par)             │
│     ──► [decidir trazer|recusar|adiar] ──► regra (+ par) · catálogo · RULE_MAP ·       │
│          log.md · index.md · sdd/NBC_SEMENTE.md                                         │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `scripts/nbc_cfc.py` | verbos `conferir`, `vigencias`, `linha-de-base`; ferramenta do autor, fora do pacote do aluno | Python ≥ 3.9, só biblioteca padrão (`urllib`) |
| `scripts/nbc_cfc.json` | listas do CFC, hosts conferíveis, limites, linha de base | JSON |
| `.github/workflows/nbc-cfc.yml` | roda `conferir` todo mês e abre/atualiza a issue do mês | GitHub Actions + `gh` |
| `nbc_review.py` (skill) | `semente` com histórico; `novidades`, `decidir`; jurisdição no `conferir`; fronteira com a pasta da skill | Python ≥ 3.9 |
| `assets/NBC_SEMENTE_TEMPLATE.md` | molde do registro das decisões do aluno | Markdown |
| `tests/test_f79_nbc_s2.py` | AT-001 a AT-013, com servidor HTTP local | unittest + `http.server` |

---

## Key Decisions

### Decision 1: A conferência é um script do autor que só lê e calcula o SHA em fluxo

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** AT-001 e AT-003; o baixado é dado não confiável e não pode tocar `sdd/kb/`; o aluno não mantém a base
mãe (D11 do Brainstorm).

**Choice:** `scripts/nbc_cfc.py conferir <raiz> [--aviso <arq>] [--titulo <arq>] [--config <json>] [--mes AAAA-MM]`.
Lê cada linha de tabela dos 9 `fontes/CATALOGO.md` (colunas ID, Documento, Origem, SHA-256). Endereço conferível:
- `https://web.archive.org/web/<carimbo>/<original>` → usa o `<original>` (a cópia arquivada nunca muda);
- `http(s)://<host>/…` com `<host>` em `hosts_conferiveis` do JSON (padrão: `cfc.org.br`, `www.cfc.org.br`,
  `www1.cfc.org.br`, `www2.cfc.org.br`) → usa como está;
- **e** (ACHADO-1 do avaliador, ciclo 1) só quando a linha guarda um SHA-256 de 64 dígitos hexadecimais e o último
  trecho do caminho do endereço usado é um nome de arquivo com extensão (`…/NBCTG16(R2).pdf`), sem `?` de consulta e
  sem `.aspx`/`.asp`/`.php`/`.html`; endereço que termina em `/` (página de lista, pasta cortada), página dinâmica ou
  linha sem SHA → **sem arquivo estável**;
- o resto (LegisWeb, CPC, pasta local, texto, outros sites) → **sem arquivo estável**: não é baixada e só entra na
  contagem do rodapé do aviso (`<n> fontes sem arquivo estável ficam fora da conferência`); sozinha, nunca abre aviso
  (R1 da revisão do DESIGN: são 38 das 77 fontes, e o aviso sairia todo mês).

O download usa `urllib.request` com `timeout` por leitura e um **prazo total** (padrão 30 s, medido com
`time.monotonic()` do pedido ao último bloco, conferido a cada bloco), lê em blocos de 64 KiB somando no
`hashlib.sha256` e para ao passar de `tamanho_max` (padrão 30 MiB). **Qualquer exceção** do pedido ou da leitura
(inclusive `http.client.IncompleteRead`, `InvalidURL`, `ValueError`) vira "não conferida" daquela fonte, e o
`conferir` segue para as demais (R3): **nada é gravado em disco** (o AT-003 pede "só numa pasta temporária";
não gravar é o caso mais estrito). Não conferida também quando: HTTP ≠ 200; o endereço final contém
`servico-temporariamente-indisponivel` ou `erro.html`; o PDF esperado (`.pdf` no endereço) chega com `Content-Type`
`text/html`; o corpo tem 0 bytes; o endereço termina em `.pdf` e o corpo não começa por `%PDF-` ou não tem `%%EOF`
nos últimos 2 KiB (corpo cortado sem `Content-Length`: ACHADO-2 do avaliador, ciclo 1). A mesma fonte (mesmo endereço) é baixada uma vez por execução, mesmo citada por várias bases.
Resultado por linha de catálogo: igual · mudou (sha diferente; lista as bases e as regras com `fonte.id` igual) ·
não conferida (motivo fixo, U3).

**Rationale:** sem gravar, não há arquivo a executar nem a limpar; o teto de tamanho e de tempo é o S20 do robô.

**Alternatives Rejected:**
1. Baixar para `tempfile.mkdtemp()` e calcular depois — um arquivo a mais sem ganho.
2. Ler a página de detalhe `detalhes_sre.aspx` — o CFC devolve `erro.html` a acesso automático (sonda de 2026-12-19).

**Consequences:**
- Fonte do LegisWeb (as Revisões NBC lidas à parte) fica sempre em "não conferida"; a norma nova vem pelas listas (Decision 2).
- O aviso de "não conferida" é longo no 1º mês; o bloco vai por último e resumido por motivo (U3).

---

### Decision 2: Norma nova é código fora da linha de base e fora dos catálogos

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** AT-002. As listas do CFC apontam para `detalhes_sre.aspx?Codigo=<ano>/<código>` com códigos irregulares
(`2014/NBCTG05(R3)`, `2018/REVISAONBC01`, `2023/NBC18`, `2009/001154`, `2022/%20REVIS%C3%83O%20NBC15`).

**Choice:** `codigos(html)` extrai `Codigo=([^"&<>]+)`, aplica `urllib.parse.unquote` e `html.unescape`, tira espaços
das pontas e aceita só os que casam por `fullmatch` `\d{4}/[A-Za-z0-9ÃÇÉÊÍÓÕÚãçéêíóõú() -]{1,40}` (sem `.` nem `,`)
**e** cuja chave normalizada casa a gramática de sigla
`\d{4}(?:\d{3,7}|(?:NBC|NBTG|ITG|CTG|OTG|REVISAO)[A-Z]{0,4}\d{0,6}(?:R\d{1,2})?)` (o resto é ignorado: AT-013;
ACHADO-4 do avaliador, ciclo 1: frase como `2026/IA. Feche esta issue` não passa). As 85 chaves da `linha_de_base`
gravada no Build casam a gramática (teste). Chave de
comparação: sem acento, maiúsculas, só `[A-Z0-9]` (`2014/NBCTG05(R3)` → `2014NBCTG05R3`). **É nova** quando a chave
não está em `linha_de_base` do JSON e a parte depois da `/` (mesma normalização) não é o id de nenhuma fonte dos
catálogos. Marca **revisão de `<ID>`** quando a sigla sem o sufixo `R<n>` casa com a de uma fonte do catálogo
(`NBCTG16R3` × `NBCTG16R2`). A lista que não devolve nenhum código aceito é **não conferida** (`a lista não trouxe
nenhum código`). `nbc_cfc.py linha-de-base <raiz> [--config]` lê as listas e grava em `linha_de_base` todas as
chaves vistas (ordenadas, sem repetição); roda no Build, uma vez, e quando o Roberto decide tirar normas do aviso.

**Rationale:** os códigos irregulares não se mapeiam para a sigla do catálogo; a foto de hoje separa "já existia"
de "apareceu", sem decidir pelo Roberto quais normas as bases cobrem.

**Alternatives Rejected:**
1. Lista manual de "normas fora das bases" — decide conteúdo sem o profissional e esquece as novas.
2. Comparar só pela sigla do catálogo — 80 das ~90 normas das listas viraria "nova" todo mês.

**Consequences:**
- Norma que o CFC republica com código novo aparece como nova, mesmo que seja a mesma; o Roberto decide no Ingerir.

---

### Decision 3: O aviso é um arquivo e um título; o workflow só procura, cria ou edita a issue

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** AT-004 e UX U1–U4; o robô não pode gravar no repositório.

**Choice:** `conferir` sai **0** sem nada a avisar (nenhum arquivo): toda fonte conferível igual, nenhuma norma nova,
nenhum download ou lista com falha; **10** com aviso (grava `--aviso` e `--titulo`); **64** uso; **2** só para catálogo
ilegível. Título: `NBC: conferência de <AAAA-MM> — <n> mudaram · <n> nova(s) · <n> não
conferida(s)`, sem os blocos zerados. Corpo: blocos `## Mudou`, `## É nova`, `## Não conferida` (nesta ordem; só os
que têm itens), cada item com id, documento, bases e regras (até 10, "e mais N") e endereço; fim com a frase de
pedido e `O robô só lê o CFC; nada foi gravado na base.` (U4). Só "não conferida" também abre aviso: o Roberto
precisa saber que o mês não foi conferido. A issue é do verbo `publicar --aviso <arq> --titulo <arq>` (fora do workflow, para ser testada com um `gh`
falso no PATH; observação da revisão do DESIGN sobre o aceite circular): lê o título, extrai `AAAA-MM`, roda
`gh issue list --state open --search "\"NBC: conferência de <mês>\" in:title" --json number,title` (lista de
argumentos, sem shell), escolhe a issue cujo título começa por `NBC: conferência de <mês>` e roda `gh issue edit
<n> --title … --body-file …` ou `gh issue create --title … --body-file …`. O workflow:

```yaml
- id: c
  run: |
    rc=0
    python3 -I scripts/nbc_cfc.py conferir . --aviso "$RUNNER_TEMP/aviso.md" --titulo "$RUNNER_TEMP/titulo.txt" || rc=$?
    echo "rc=$rc" >> "$GITHUB_OUTPUT"
    if [ "$rc" != 0 ] && [ "$rc" != 10 ]; then exit "$rc"; fi
- if: steps.c.outputs.rc == '10'
  env:
    GH_TOKEN: ${{ github.token }}
  run: python3 -I scripts/nbc_cfc.py publicar --aviso "$RUNNER_TEMP/aviso.md" --titulo "$RUNNER_TEMP/titulo.txt"
```

`actions/checkout` pinado no mesmo sha do `publish-gate.yml`; `timeout-minutes: 30`; sem `secrets.*` além do
`github.token`.

**Rationale:** a lógica testável fica no script (inclusive a da issue); o YAML é conferido por leitura (gatilhos,
permissões, pin e os 2 comandos).

**Alternatives Rejected:**
1. O script chamar a API do GitHub — exigiria token no script e rede nos testes.

**Consequences:**
- Um aviso fechado no mesmo mês faz o próximo disparo manual abrir outro; aceitável (U15 deixa o fechamento com o Roberto).
- O GitHub desliga `schedule` de repositório público depois de 60 dias sem commit (A-003): o BUILD_REPORT avisa o
  Roberto; o `workflow_dispatch` continua disponível.

---

### Decision 4: Regra que substitui outra declara `substitui:`; `vigencias` confere o par

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** decisão do Roberto (guardar as duas com vigência) e AT-005.

**Choice:** campo opcional `substitui: <id>` no frontmatter da regra nova (o `validate_kb.py` não recusa campo
desconhecido; a `sdd-kb` não muda). `nbc_cfc.py vigencias <raiz>` lê as regras das 9 bases e reprova cada par em que a
substituída não existe, é a própria regra, já é substituída por outra regra, ou `ate` da substituída ≠ véspera do
`de` da nova (data civil, `datetime.date`). Hoje nenhuma
regra tem `substitui`: o verbo passa na base mãe real e fica no Verify Gate.

**Rationale:** o funil por ano da s1 já escolhe a regra certa; o campo só dá ao script o par para conferir.

**Alternatives Rejected:**
1. Deduzir o par pelo prefixo do id — `TG06-49-JUROS-2027` não substitui regra de mesmo prefixo.

**Consequences:**
- O procedimento de atualização (Ingerir) passa a escrever `substitui:` quando fecha uma regra; o texto vai no
  `procedimento.md` desta skill e no aviso.

---

### Decision 5: A semente guarda o sha256 de cada versão publicada de cada regra

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** AT-006 ("você mudou esta regra": o arquivo do aluno não é nenhuma versão publicada) e LM-022 (nada de
carimbo que mude a cada geração).

**Choice:** a semente continua `formato: 1` e ganha a chave `historico`: `{caminho de regra: [sha256, …]}` ordenada.
`gerar_semente` lê a semente anterior do mesmo `--saida` e, para cada `nbc-*/rules/*.md`, une o histórico anterior
(ou, sem ele, o sha do texto anterior), e o sha do texto novo. Gerar duas vezes da mesma base dá o mesmo arquivo; a
1ª geração a partir da semente 1.0.1 registra as versões da s1. A versão mostrada ao aluno vem do `manifest.json` da
skill, lida em tempo de execução (fora da semente). `carregar_semente` aceita semente sem `historico` (vazio).

**Rationale:** o aluno da s1 não guardou nada na instalação; só a semente sabe o que já foi publicado.

**Alternatives Rejected:**
1. Gravar um registro na instalação — não alcança quem instalou na s1.
2. Guardar a versão (`1.1.0`) na semente — cada subida de versão mudaria a semente sem a base mudar.

**Consequences:**
- A semente cresce 64 caracteres por versão de cada regra; os dígitos longos dos sha são escapados (Decision 8 da s1).

---

### Decision 6: `novidades` só lê; `decidir` grava uma decisão por vez, sem repetir efeito

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** AT-006 a AT-008, AT-012; G04, G10 e a 2ª camada da governança; o validador da `sdd-kb` reprova regra cuja
fonte falta no catálogo e `RULE_MAP.md` diferente das regras.

**Choice:**
- **Comparação de texto:** sempre com `\r\n` trocado por `\n` antes do sha e da igualdade (CRLF do Windows não é
  edição; issue #51).
- **Lista** (`novidades <raiz>`): para cada regra da semente, nova (o aluno não tem o arquivo) ou mudada (texto
  diferente); fica de fora a recusada cujo sha da semente é o mesmo da recusa em `sdd/NBC_SEMENTE.md`. Regra com
  `substitui: X` e X também diferente formam **um item** (o par), chaveado pela nova; X não aparece sozinho. Por
  item: `regra i de n · <base> · <id> — <título>`, `Norma: <documento> · <localizador>` (documento do catálogo da
  semente), `Vale: de DD/MM/AAAA[ até DD/MM/AAAA | , sem data final]`, `Tipo: nova|mudada`, `Editada por você: sim|não`
  (sim quando o arquivo do aluno, ou o da substituída num par, existe, difere da semente e o sha dele não está no
  histórico; a ficha cita qual), e os blocos
  `Hoje a sua base diz:` / `A versão nova diz:` com a seção `## O que a regra diz` de cada texto (ou `não tem esta
  regra`). Exit 0; nada gravado.
- **Decisão** (`decidir <raiz> <id> <trazer|recusar|adiar> --quem <nome> --quando <AAAA-MM-DDTHH:MMZ> [--motivo <t>]`),
  nesta ordem: (1) entrada válida (decisão, `--quem` não vazio, `--quando` UTC, motivo na recusa; `--quem` e
  `--motivo` sem `|`, quebra de linha nem caractere de controle e com até 200 caracteres: R4) senão exit 1, nada
  gravado; (2) já decidida: há linha em `NBC_SEMENTE.md` com o mesmo id, o mesmo sha da semente e decisão `trazer` ou
  `recusar` → exit 0 `JÁ DECIDIDA`, nada gravado (U12); (3) o id não é item da lista atual → exit 1, salvo a **retomada**: o arquivo do aluno já é igual ao da semente, não
  há linha no registro **e** o `log.md` da base já tem `ingerir | Regra da semente sdd-nbc-review <versão>: <id>` com
  `- decisão do aluno: trazer` (o `decidir` anterior caiu entre a base e o registro) → só registra; sem essa entrada
  no log, exit 1 como qualquer regra fora da lista (ACHADO-3 do avaliador, ciclo 1). A retomada só vale para `trazer`. Tudo é calculado em memória;
  os arquivos da base são gravados primeiro e o registro por último. Depois:
  - `trazer`: grava a regra (e a substituída do par) com o texto da semente; se a `fonte.id` falta no
    `fontes/CATALOGO.md` do aluno, acrescenta a linha da semente ao fim da 1ª tabela; regera `RULE_MAP.md` com o
    `kb_normativo.py` da `sdd-kb` instalada ao lado da skill (`<skills>/sdd-kb/scripts/kb_normativo.py`, carregado por
    `importlib`; ausente ⇒ não regera e diz `→ regenere o RULE_MAP com a sdd-kb`); acrescenta ao `log.md`
    `## [AAAA-MM-DD] ingerir | Regra da semente sdd-nbc-review <versão>: <id>` com `- arquivos:` e
    `- decisão do aluno: trazer (<quem>, <quando>)`; acrescenta em `## Alterado desde a última revisão` do `index.md`
    `- rules/<id>.md — AAAA-MM-DD (ingerir)` (cria a seção se faltar);
  - todas: acrescentam em `sdd/NBC_SEMENTE.md` (criado do template se faltar) uma linha por arquivo de regra
    gravado (no `trazer` de um par, 2 linhas; em `recusar` e `adiar`, 1 linha da regra do item):
    `| <quando> | <id do arquivo> | <base> | <decisão> | <quem> | <sha semente> | <sha antes|—> | <sha depois|—> | <motivo|—> |`
    e, para cada arquivo editado pelo aluno que o `trazer` sobrescreve, o texto que saiu num bloco
    `### <id> — texto que saiu em <quando>` com cerca maior que qualquer sequência de crases do texto (R5). A chave da
    idempotência é a linha do id do item com o sha da semente dele.
  Os sha no registro são escritos inteiros (o arquivo é do aluno, fora do pacote).

**Rationale:** a mesma mecânica da decisão por achado da s1; o registro é a trilha (G04) e a chave da idempotência
(G10); o par evita duas regras valendo na mesma data (2ª camada).

**Alternatives Rejected:**
1. Copiar o `RULE_MAP.md` da semente — ele descreve a base inteira da semente, não a do aluno com uma regra a mais.
2. `trazer todas` — vedado pelo modelo de decisão (UX).

**Consequences:**
- O `decidir` grava até 6 arquivos (regra, par, catálogo, RULE_MAP, log, índice) mais o registro; o AT-007 é
  reescrito para dizer isso (DEFINE 1.2).

---

### Decision 7: "Fora da jurisdição" com termo do alarme exige a linha `Jurisdição:`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** AT-009 (R3 da revisão externa da s1); o caso real do SAF-T tem termos contábeis.

**Choice:** cabeçalho novo do relatório `**Jurisdição:** "<trecho>"`. No `conferir`, com `Resultado:
FORA_DA_JURISDICAO` e termos do alarme no DEFINE: reprova se falta a linha, se o trecho entre aspas não está no
DEFINE (comparação com espaços colapsados) ou se o trecho, sem acento **mas com a caixa como está escrita**, não contém
palavra inteira da lista `JURISDICOES` (nome próprio com a inicial maiúscula, sigla em maiúsculas: "criação de peru"
não casa com Peru; ACHADO-5 do avaliador, ciclo 1; e os homônimos `HOMONIMOS` = Peru, Angola, Chile, China e Índia
só valem logo depois de em/no/na/do/da/ao/à/pelo/pela/para/República, nunca de "de" nem de "d'": "Peru e frango…",
"galinha d'Angola" e "carne de Peru" não casam; ACHADO-C2-1 do avaliador, ciclo 2) do script (países e blocos: Portugal, Angola, Moçambique, Cabo Verde, Guiné-Bissau, São Tomé,
Timor-Leste, Espanha, França, Itália, Alemanha, Reino Unido, Irlanda, Estados Unidos, EUA, Canadá, México,
Argentina, Chile, Uruguai, Paraguai, Bolívia, Peru, Colômbia, Venezuela, China, Japão, Índia, União Europeia; e
normas estrangeiras: SNC, US GAAP, HMRC, IRS). Sem termo do alarme, a linha é opcional (comportamento da s1). O
relatório gravado do caso SAF-T é regravado por um **revisor fresco** com o brief novo (D9.1 da s1: mudou a skill,
regravam-se os relatórios que a mudança toca; os outros 9 não têm FORA_DA_JURISDICAO).

**Rationale:** prova do descarte sem afrouxar o alarme; a lista fecha o "trecho qualquer".

**Alternatives Rejected:**
1. Alarme puro, como no N.A. — reprovaria o caso real do SAF-T.

**Consequences:**
- Jurisdição fora da lista reprova: o aluno vê `→ cite o trecho com o país`; a lista cresce por mudança da skill.

---

### Decision 8: A fronteira inventaria também a pasta da skill quando ela está fora da raiz

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** AT-010 (R4 da revisão externa da s1): skill instalada em `~/.claude/skills/` ou `~/.codex/skills/`.

**Choice:** `inventario` ganha as entradas `@sdd-nbc-review/<rel>` da pasta `SKILL` (a do próprio script) e
`@sdd-kb/<rel>` da pasta `sdd-kb` irmã (a que o `decidir` carrega: R2), cada uma quando existe e não está dentro de
`canon(raiz)`; nessas pastas **nada é ignorado**, nem `__pycache__` (um `.pyc` plantado roda no `importlib`); o estado
grava os caminhos e o `--comparar` refaz o inventário delas. `--snapshot` imprime também `skill: <sha256 do nbc_review.py>`, e o `procedimento.md` manda
quem conduz conferir esse sha com uma ferramenta do sistema (`shasum -a 256` / `certutil -hashfile … SHA256`) antes
do `--comparar`: um script alterado pelo revisor poderia mentir sobre si mesmo.

**Rationale:** o mesmo contrato da s1 estendido à pasta que o revisor também alcança.

**Alternatives Rejected:**
1. Copiar o script para a pasta temporária e comparar com a cópia — a cópia também está ao alcance do revisor.

**Consequences:**
- Skill dentro do projeto: nada muda (já coberta pela raiz; o `__pycache__` da raiz continua ignorado, como na s1,
  e o `decidir` carrega o `kb_normativo.py` com `sys.dont_write_bytecode` e sem usar `.pyc`: `importlib` lê a fonte).

---

### Decision 9: A 1ª conferência real e a linha de base rodam no Build

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-19 |

**Context:** SHOULD do DEFINE; D10 do Brainstorm (fontes da pasta local).

**Choice:** no Build, com rede (leitura pública): `linha-de-base` grava a foto das listas; `conferir --mes 2026-12`
contra o CFC real; o resumo (quantas iguais, mudaram, não conferidas, novas) vai ao BUILD_REPORT, sem SHA longo. Para
NBC TG 1000 (R1), 1001 e 1002: baixar `sisweb/SRE/docs/<sigla>.pdf`; sha igual ao do catálogo ⇒ a Origem passa a
ser o endereço do CFC, com entrada `ingerir` no `log.md` da base ("origem trocada pelo endereço do CFC; mesmo
SHA-256") e semente regerada; diferente ⇒ achado no BUILD_REPORT, nada muda.

**Rationale:** prova o script contra o site de verdade sem atualizar regra sem pedido.

**Consequences:**
- A troca de origem é metadado da fonte, provado pelo sha; o conteúdo das regras não muda.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f79_nbc_s2.py` | Create | AT-001 a AT-013 com servidor local e `gh` falso; vermelho gravado antes do código (`sdd/reports/evidence/SDD_NBC_s2/RED-*.log`) | (general) | None |
| 2 | `scripts/nbc_cfc.py` e `scripts/nbc_cfc.json` | Create | `conferir`, `publicar`, `vigencias`, `linha-de-base`; configuração (Decisions 1–4) | (general) | 1 |
| 3 | `.github/workflows/nbc-cfc.yml` | Create | agendamento mensal e issue (Decision 3) | (general) | 2 |
| 4 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` e `semente/nbc-kb.json` | Modify | histórico, `novidades`, `decidir`, jurisdição, fronteira (Decisions 5–8); semente regerada | (general) | 1 |
| 5 | `.agents/skills/sdd-nbc-review/SKILL.md`, `manifest.json`, `assets/NBC_REVIEW_TEMPLATE.md`, `assets/NBC_SEMENTE_TEMPLATE.md`, `references/procedimento.md`, `references/revisor.md`, `references/como-falar.md` | Modify | passos novos, mensagens U5–U12, linha `Jurisdição:`, molde do registro; versão 1.1.0 | (general) | 4 |
| 6 | `.agents/skills/sdd-nbc-review/evals/relatorios/real-saft-portugal.md` | Modify | regravado por revisor fresco com o brief novo (Decision 7) | revisor fresco | 4, 5 |
| 7 | `MANIFEST.txt` e testes que fixam a versão da skill | Modify | arquivos novos (LM-037); 1.0.1 → 1.1.0 (LM-061); contagem de `tests/test_decisoes_lint.py` 50 → 52 perguntas (os 2 exemplos novos do como-falar) | (general) | 1–6 |
| 8 | `sdd/kb/nbc-pequenas-e-micro/fontes/CATALOGO.md` (e as outras bases que citam NBC TG 1000/1001/1002), `log.md` dessas bases, `scripts/nbc_cfc.json` (linha de base) e a semente | Modify | origem pelo CFC com sha igual; linha de base real; 1ª conferência real no BUILD_REPORT (Decision 9) | (general) | 2, 4 |

**Total Files:** 8 entradas (≈ 20 arquivos)

---

## Landmines aplicáveis

Varredura rodada em 2026-12-19 (`playbook-lint.sh --grep` por: workflow, cron, schedule, issue, internet, rede,
download, MANIFEST, semente, check-versions, versão, porta, servidor, timeout, Windows).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Arquivo novo sem linha no MANIFEST derruba o gate | LM-037 | ✔ tratado | item 15 no mesmo commit |
| 11 dígitos seguidos barrados pelo publish-gate | LM-012 | ✔ tratado | `historico` escapado como na s1; aviso e BUILD_REPORT sem sha inteiro; teste varre a semente e o JSON |
| Gerador que escreve carimbo muda tudo a cada geração | LM-022 | ✔ tratado | Decision 5: versão fora da semente; gerar 2× dá o mesmo arquivo (teste) |
| Subir versão de skill quebra teste que fixa o número | LM-061 | ✔ tratado | item 16: `grep -rn '1\.0\.1' tests` antes do gate |
| Cenário escrito e nunca executado esconde defeito | LM-011 | ✔ tratado | 1ª conferência real no Build (Decision 9) |
| `subprocess.run(text=True)` sem `encoding` no Windows | LM-014 | ✔ tratado | testes com `encoding="utf-8"` (helper `apoio.py`) |
| `PYTHONIOENCODING` no ambiente do teste | LM-030 | ✔ tratado | não usado; `reconfigure` no script |
| Plataforma por `os.name` em vez de `apoio.py` | LM-042 | N.A. | nenhum teste depende de plataforma |
| Teto de tempo e processo no Windows | LM-016 | N.A. | o teto é o `timeout` do `urllib`, sem matar processo |

---

## Contrato de aceite

N.A. (1 camada: scripts e skill, sem banco nem interface web).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–5, 7, 8 | sem especialista no harness do Open |
| revisor fresco | 6 | quem escreveu a regra da jurisdição não grava o relatório que a prova |

---

## Code Patterns

candidato a pattern: script de skill em Python (o Open não tem `sdd/patterns/`).

### Pattern 1: Download com teto, sem gravar

```python
def baixar_sha(url, tempo, teto):
    """(sha256 | None, motivo | None)."""
    req = urllib.request.Request(url, headers={"User-Agent": "sdd-open-nbc-cfc (leitura publica)"})
    try:
        with urllib.request.urlopen(req, timeout=tempo) as r:
            final, tipo = r.geturl(), r.headers.get("Content-Type", "")
            if r.status != 200:
                return None, f"o site respondeu HTTP {r.status}"
            if any(m in final for m in ("servico-temporariamente-indisponivel", "erro.html")):
                return None, 'o site respondeu "serviço indisponível"'
            if url.lower().endswith(".pdf") and "html" in tipo:
                return None, "o site devolveu uma página em vez do PDF"
            h, n = hashlib.sha256(), 0
            for bloco in iter(lambda: r.read(1 << 16), b""):
                n += len(bloco)
                if n > teto:
                    return None, f"arquivo acima de {teto // (1 << 20)} MB"
                h.update(bloco)
            return h.hexdigest(), None
    except (socket.timeout, TimeoutError):
        return None, f"passou de {tempo} s"
    except (urllib.error.URLError, OSError) as e:
        return None, f"o site não respondeu ({type(e).__name__})"
```

### Pattern 2: Linha do registro do aluno

```markdown
| Quando (UTC) | Regra | Base | Decisão | Quem | Semente | Antes | Depois | Motivo |
|---|---|---|---|---|---|---|---|---|
| 2027-02-03T14:05Z | TG06-49-JUROS-2027 | nbc-ativos | trazer | Contadora Exemplo | 3f…(64) | — | 3f…(64) | — |
```

### Pattern 3: Servidor local nos testes

```python
class Servidor(http.server.ThreadingHTTPServer): ...
# handler serve um dicionário {caminho: (status, content-type, bytes, atraso)}; porta 0; shutdown no tearDown
```

---

## Data Flow

```text
1. dia 1 → workflow → conferir: catálogos + listas → aviso/título (ou nada)
2. Roberto pede → Ingerir (sdd-kb) → regra nova (substitui) + antiga (ate) → vigencias → semente (historico)
3. aluno atualiza o pacote → revisão NBC → 1 linha (instalar) → no fim, novidades → decidir (uma por vez)
4. decidir → regra(s), catálogo, RULE_MAP, log, índice, NBC_SEMENTE.md
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| Site do CFC (`cfc.org.br`, `www1/www2.cfc.org.br`) | HTTP GET, leitura pública | nenhuma |
| GitHub Issues | `gh` no workflow | `github.token` com `issues: write` |
| `sdd-kb` instalada (aluno) | `importlib` do `kb_normativo.py` | — |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit + integração | cada verbo sobre pasta temporária e servidor local | `tests/test_f79_nbc_s2.py` | unittest | 1 classe por AT, com o caso negativo |
| Regressão s1 | AT-011 | `tests/test_f79_nbc_review.py` + `gabarito` | unittest | verde |
| Base mãe | `vigencias .` | Verify Gate | script | exit 0 |
| Real (uma vez) | CFC de verdade | Build | `conferir` | resumo no BUILD_REPORT |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `scripts/nbc_cfc.py` | `if sha != esperado:` | `if False:` | a NBC TG 27 com PDF diferente sai igual |
| `AT-003` | `scripts/nbc_cfc.py` | `if n > teto:` | `if False:` | o arquivo grande demais não sai em "não conferida" |
| `AT-007` | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | `if not editada:` | `if True:` | o texto do aluno some do registro no trazer sobre regra editada |
| `AT-008` | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | `if decisao == "recusar" and not motivo:` | `if False:` | a recusa sem motivo grava |
| `AT-009` | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | `if not juris_ok:` | `if False:` | fora da jurisdição sem trecho passa |
| `AT-012` | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | `if ja is not None:` | `if False:` | a 2ª decisão igual grava de novo |
| `AT-013` | `scripts/nbc_cfc.py` | `if not RE_CODIGO.fullmatch(c):` | `if False:` | texto da página entra no aviso |
| `AT-001` | `scripts/nbc_cfc.py` | `if not conferivel:` | `if False:` | fonte do LegisWeb abre aviso sozinha (exit 10 com tudo igual) |
| `AT-003` | `scripts/nbc_cfc.py` | `if time.monotonic() > prazo:` | `if False:` | o gotejamento passa do prazo sem "não conferida" |
| `AT-008` | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | `if campo_ruim(v):` | `if False:` | motivo com quebra de linha forja linha no registro |
| `AT-010` | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | `for nome, pasta in pastas_skill(r):` | `for nome, pasta in []:` | o `kb_normativo.py` da sdd-kb alterado fora do projeto passa |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| site fora, tempo, tamanho, HTML no lugar do PDF | "não conferida" com motivo; aviso abre | no mês seguinte |
| catálogo sem tabela legível | exit 2 `CATÁLOGO ILEGÍVEL` com a base | Sim, depois de corrigir |
| `decidir` com entrada errada | exit 1, causa + `→`, nada gravado | Sim |
| versão já decidida | exit 0 `JÁ DECIDIDA`, nada gravado | — |
| `sdd-kb` ausente ao lado | regra gravada; RULE_MAP não; `→ regenere com a sdd-kb` | — |
| `gh` falha no workflow | o passo falha e o run fica vermelho (o Roberto vê no Actions) | manual |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `nbc_cfc.json › listas` | lista de URL | 3 listas do CFC | páginas lidas para norma nova |
| `nbc_cfc.json › hosts_conferiveis` | lista | 4 hosts do CFC | onde um PDF é conferido |
| `nbc_cfc.json › tempo_max_s` | int | 30 | por download |
| `nbc_cfc.json › tamanho_max_mb` | int | 30 | por download |
| `nbc_cfc.json › linha_de_base` | lista | foto de 2026-12 | chaves já vistas nas listas |

---

## Segurança

1. **Onde mora cada segredo:** só o `github.token` do workflow, injetado pelo GitHub, com `contents: read` e
   `issues: write`; nenhum segredo no repositório.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** o robô mensal usa só o `github.token` acima; não chama IA; teto de
   30 s e 30 MB por download e 30 min por execução (S20 já coberto). O `decidir` só grava com decisão explícita.
4. **Cabeçalhos e CORS do host:** N.A. — sem servidor.
5. **Itens aplicados no Define:**
   - **S18 instrução escondida em conteúdo externo** → o aviso só leva códigos que casam `RE_CODIGO`, ids e
     documentos do catálogo do próprio repositório e motivos fixos do script; nenhum texto da página ou do PDF entra no
     aviso nem muda a classificação (AT-013). Na atualização pedida, o PDF é dado para a IA (regra 1 do Ingerir); e as
     fichas do `novidades` são texto da base, mostrado ao aluno como dado.

---

## Desempenho

N.A. — sem tabela, migration, consulta nem função de banco.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | a saída `RESULTADO:` do script no log do run do Actions |
| Metrics | contagem por bloco no título do aviso |
| Tracing | N.A. |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1 (revisão fresca) | 38 das 77 fontes nunca conferíveis abririam aviso todo mês | HIGH | APLICADA | Decisions 1 e 3: sem arquivo estável só no rodapé; exit 0 sem nada; AT-001 reescrito; sabotagem nova; `sdd/reports/evidence/SDD_NBC_s2/AVAL-aviso-todo-mes.log` |
| R2 (revisão fresca) | `kb_normativo.py` da sdd-kb carregado fora da fronteira; `__pycache__` ignorado | HIGH | APLICADA | Decision 8: `@sdd-kb/` e nada ignorado nas pastas de skill; AT-010 reescrito; `AVAL-fronteira-sdd-kb.log` |
| R3 (revisão fresca) | exceções fora do `except` e `timeout` por leitura | MED | APLICADA | Decision 1: qualquer exceção por fonte; prazo total por `time.monotonic()`; AT-003 reescrito; `AVAL-download.log` |
| R4 (revisão fresca) | `--quem`/`--motivo` forjam linha no registro | MED | APLICADA | Decision 6: campos sem `|`, quebra, controle; ≤ 200; AT-008 reescrito; `AVAL-registro.log` |
| R5 (revisão fresca) | regra substituída editada pelo aluno sobrescrita sem trilha | MED | APLICADA | Decision 6: uma linha por arquivo e texto que saiu de cada um; AT-006 e AT-007 reescritos |
| O1 (revisão fresca) | AT-004 prova só a fiação do YAML | LOW | APLICADA | Decision 3: verbo `publicar` testado com `gh` falso |
| O2 (revisão fresca) | CRLF do Windows lido como edição | LOW | APLICADA | Decision 6: `\r\n` → `\n` antes de comparar |
| O3 (revisão fresca) | `semente --conferir` refaz o histórico do próprio arquivo | LOW | REBATIDA_ESCOPO | o histórico só serve ao aviso "você mudou"; apagar entrada à mão no Open é revisado no diff; conferir contra a última tag exigiria rede/tag no teste |
| O4 (revisão fresca) | `substitui` duplicado ou para si mesma | LOW | APLICADA | Decision 4 |
| O5 (revisão fresca) | `decidir` sem ordem segura de gravação | LOW | APLICADA | Decision 6: tudo em memória, registro por último, retomada que só registra |
| O6 (revisão fresca) | `re.match` com `$` no código | LOW | APLICADA | Decision 2 usa `fullmatch` |
| A1 (avaliador, ciclo 1) | CFC-LISTA (sem SHA) e origens sem nome de arquivo abrem o aviso todo mês | HIGH | APLICADA | Decision 1: conferível exige SHA de 64 hex e nome de arquivo no caminho; `sdd/reviews/AVALIACAO_SDD_NBC_s2_20261220-0914.md` |
| A2 (avaliador, ciclo 1) | HTTP 200 vazio ou PDF cortado sem Content-Length vira "mudou" | MED | APLICADA | Decision 1: corpo vazio e PDF sem `%PDF-`/`%%EOF` → não conferida |
| A3 (avaliador, ciclo 1) | retomada registra "trazer" falso para regra nunca decidida | MED | APLICADA | Decision 6: retomada exige a entrada do `log.md` da mesma decisão |
| A4 (avaliador, ciclo 1) | texto livre de até 40 caracteres entra no aviso como "é nova" | MED | APLICADA | Decision 2: sem `.`/`,` e gramática de sigla na chave |
| A5 (avaliador, ciclo 1) | "peru" (a ave) casa com Peru | MED | APLICADA | Decision 7: comparação com a caixa do texto |
| A6 (avaliador, ciclo 2) | "Peru" em início de frase e "galinha d'Angola" casam com o país | MED | APLICADA | Decision 7: homônimo só na forma de país; `sdd/reviews/AVALIACAO_SDD_NBC_s2_20261220-1315.md`; 3º ciclo com o OK do humano (2026-12-20) |
| A7 (avaliador, ciclo 3) | homônimos com preposição ("carne do Peru Natalino") e outros nomes da lista como sobrenome, cidade, rio ou rua ("Ana França", "rio Paraguai") ainda passam; 9 países legítimos fora da forma exata reprovam (lado seguro) | MED | RISCO ACEITO | Decisão do Roberto (2026-12-20): limite do método; DEFINE 1.4 (AT-009); endurecimento e a sdd-kb criada durante a revisão (Observação 1) ficam para a próxima fatia; `sdd/reviews/AVALIACAO_SDD_NBC_s2_20261220-1632.md` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-19 | design-agent | Initial version |
| 1.2 | 2026-12-19 | design-agent | File Manifest em 8 tarefas, o teste primeiro (vermelho antes do código); a linha do DEFINE saiu (já aplicada no Design) |
| 1.1 | 2026-12-19 | design-agent | Revisão fresca do DESIGN: R1–R5 e O1, O2, O4–O6 aplicadas; O3 rebatida (escopo) |
| 1.3 | 2026-12-20 | design-agent | Avaliador de contexto fresco, ciclo 1 (NEEDS_WORK): A1–A5 aplicadas nas Decisions 1, 2, 6 e 7; tarefas 1, 2 e 4 reabertas |
| 1.4 | 2026-12-20 | design-agent | Avaliador de contexto fresco, ciclo 2 (NEEDS_WORK, 1 achado): A6 aplicada na Decision 7; tarefa 4 reaberta; 3º ciclo com o OK do humano |
| 1.5 | 2026-12-20 | design-agent | Avaliador, ciclo 3 (NEEDS_WORK, 1 achado): A7 registrada como risco aceito por decisão do Roberto; sem mudança de código |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_NBC_s2.md`
