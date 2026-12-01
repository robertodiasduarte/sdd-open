# DESIGN: F36S3 Consertos do `seguranca-app.sh`

> Oito consertos dentro das funções que já existem no `sdd/bin/seguranca-app.sh` (S1 e S2), mais duas frases de
> documentação e as versões. Nenhuma sonda, ficha, slot ou saída nova.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S3_SEGURANCA_APP_CONSERTOS |
| **Date** | 2026-12-01 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F36S3_SEGURANCA_APP_CONSERTOS.md](./DEFINE_F36S3_SEGURANCA_APP_CONSERTOS.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 bash (wrapper)  ──exec python3 -I -B -──▶  núcleo Python (heredoc)            [AT-001]
                                              │
   argumentos ─▶ RAIZ ─▶ config ─▶ catálogo ──┤ --ficha: catálogo ilegível vira ressalva, não 64   [AT-007]
                                              │
            --ficha ─▶ linha_ficha() ─▶ gatilhos_do_define() (nome_gatilho normaliza)  [AT-007/008/009]
                                              │
            rodada ─▶ conferir(url)
                        ├─ seguir()/pedir()  ─▶ corpo lido até 512 KiB + 1 byte ─▶ ESTADO["cortados"]  [AT-002]
                        ├─ julgar_cabecalhos()
                        │     ├─ idade_hsts()   (RFC 6797: diretiva repetida / valor inválido ⇒ None)  [AT-004]
                        │     ├─ CSP: script-src, script-src-elem, script-src-attr                    [AT-003]
                        │     └─ Referrer-Policy: último valor conhecido                               [AT-005]
                        ├─ /.env, /.git/HEAD, .map: erro do seguir() ⇒ NAO_CONFERIDO                   [AT-006]
                        └─ banco (S2, sem mudança)
                      ─▶ relatório: nota "(parcial)" + "Não conferido"
            uso()/registra_erro() ─▶ ERRO DE USO com "data: … · commit: …"                            [AT-008]
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| wrapper bash | acha o Python e passa o núcleo por stdin | bash 3.2, `sdd/bin/lib/python.sh` |
| `pedir()` | único cliente HTTP; agora sabe quando cortou o corpo | `http.client` |
| `julgar_cabecalhos()` + `idade_hsts()` | julga o valor de cada cabeçalho | Python stdlib |
| `conferir()` | sondas de arquivo interno passam o erro adiante | Python stdlib |
| `linha_ficha()` + `gatilhos_do_define()` + `nome_gatilho()` | a linha da ficha, sem rede, sem 64 por estado | Python stdlib (`unicodedata`) |
| `registra_erro()` | o relatório de ERRO DE USO com data e commit | Python stdlib |

---

## Key Decisions

### Decision 1: `python3 -I` no `exec`, sem mexer no `sys.path` à mão

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** o núcleo vem por stdin (`python3 -B -`); nesse modo `sys.path[0]` é `''`, a pasta atual. Medido (A-001):
um `json.py` na pasta do projeto roda no `import json`. O script é chamado da raiz do projeto do aluno, que pode ter
qualquer `.py`.

**Choice:** `exec python3 -I -B - "$@"`. O `-I` tira a pasta atual e ignora `PYTHONPATH`, `PYTHONHOME` e o
`site-packages` do usuário.

**Rationale:** a mesma trava já usada em `sdd/bin/deploy-do-sha.sh`; uma flag, sem código.

**Alternatives Rejected:**
1. `sys.path.pop(0)` na primeira linha - Rejected because o `import sys` do topo já rodou antes e `PYTHONPATH` continuaria valendo.

**Consequences:**
- `-I` também ignora `PYTHONIOENCODING`; a saída UTF-8 já vem do `reconfigure` das primeiras linhas do núcleo.

---

### Decision 2: Corpo cortado é leitura parcial, dita no relatório

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** `pedir()` lê `MAX_CORPO` bytes e segue; uma página de 600 KiB com a chave no fim sai "sem achado" com
nota sem "(parcial)". O limite (D da S1) fica.

**Choice:** ler `MAX_CORPO + 1`; se veio mais, cortar em `MAX_CORPO` e guardar o endereço sem query em
`ESTADO["cortados"]` (uma vez cada). A nota ganha "(parcial)" e "Não conferido" ganha
`- maior que 512 KiB, lido só o começo: <url>` pela escrita única (`escrever_valor("url", …)`).

**Rationale:** um byte a mais é o jeito barato e exato de saber que havia mais; o endereço passa pela máscara única.

**Alternatives Rejected:**
1. Ler pelo `Content-Length` - Rejected because resposta em blocos não o traz e o cabeçalho pode mentir.

**Consequences:**
- Vale para todo corpo lido, inclusive `/.env` e respostas do banco; um JSON do banco cortado já vira "não conferido" pela S2.

---

### Decision 3: CSP julga `script-src-elem` e `script-src-attr` com a mesma regra

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** CSP 3: `<script>` usa `script-src-elem` quando existe, e atributo `onclick=` usa `script-src-attr`; só
na ausência deles vale `script-src` → `default-src`. Hoje um `script-src 'self'` com
`script-src-elem 'unsafe-inline'` passa.

**Choice:** a regra de "`'unsafe-inline'` sem nonce ou hash válido" (rodada 4, R2) se aplica a cada uma das três
listas presentes (`script-src` ou `default-src`, `script-src-elem`, `script-src-attr`); qualquer uma frouxa ⇒ A13-csp.

**Rationale:** a falha é a mesma e o texto da ficha (S13) já descreve script inline.

**Alternatives Rejected:**
1. Só `script-src-elem` (o texto do roadmap) - Rejected because o `-attr` é o mesmo buraco (handler inline) e voltaria na próxima revisão.

**Consequences:**
- Nada muda para quem não usa as diretivas novas.

---

### Decision 4: HSTS por gramática (RFC 6797, 6.1), não por regex de prefixo

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** a regex atual pega os dígitos do começo: `max-age=31536000abc` passa, e `max-age=31536000; max-age=0`
também. O navegador ignora o cabeçalho inteiro quando uma diretiva se repete ou o valor é inválido.

**Choice:** `idade_hsts(valor)` separa por `;`, exige `nome[=valor]` com nome-token, recusa diretiva repetida e só aceita
`max-age` com valor `\d+` ou `"\d+"` inteiro; devolve a idade ou `None`. `None` ou idade < 180 dias ⇒ A13-hsts.

**Rationale:** julgar como o navegador julga; o "x-max-age" da rodada 3 continua de fora porque o nome é comparado inteiro.

**Alternatives Rejected:**
1. Regex com âncora de fim - Rejected because não pega a diretiva repetida.

**Consequences:**
- Aspas fechadas continuam válidas (`max-age="31536000"`).

---

### Decision 5: `Referrer-Policy` pelo último valor conhecido

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** a especificação manda o navegador ler a lista (todos os cabeçalhos juntos, por vírgula), ignorar valor
desconhecido e usar o último conhecido. Hoje `strict-orign` (erro de digitação) passa como seguro.

**Choice:** juntar `r.todos("referrer-policy")` por vírgula, filtrar pelos 8 valores da especificação e julgar o
último; nenhum conhecido ⇒ A13-referrer (como ausente); último `unsafe-url` ou `no-referrer-when-downgrade` ⇒ A13-referrer.

**Rationale:** o mesmo julgamento do navegador, sem falso para quem acrescenta um valor novo antes do conhecido.

**Alternatives Rejected:**
1. Recusar a lista inteira com qualquer desconhecido - Rejected because o navegador não faz isso e daria falso.

**Consequences:**
- Dois cabeçalhos `Referrer-Policy` passam a ser lidos juntos (antes, só o primeiro).

---

### Decision 6: Erro da sonda de arquivo interno vira "não conferido"

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** `seguir()` não levanta exceção: devolve `(None, motivo)`. As sondas `/.env`, `/.git/HEAD` e `.map`
descartam o motivo (`r, _ = seguir(…)`); o `except` em volta nunca pega nada.

**Choice:** guardar o motivo; `r is None` com motivo diferente de "sem orçamento" ⇒ `NAO_CONFERIDO.append(sid)`
(o "sem orçamento" já é contado em `ESTADO["sem_orcamento"]`). A lista sai sem repetição no relatório.

**Rationale:** o mesmo tratamento que o A11-js recebeu na rodada 4 (R3@codex).

**Alternatives Rejected:**
1. Fazer `seguir()` levantar exceção - Rejected because mudaria as outras 3 chamadas que dependem do par.

**Consequences:**
- Uma rodada com `/.env` caindo deixa de dar nota sem "(parcial)".

---

### Decision 7: `--ficha` nunca sai 64 por estado do projeto

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** o `--ficha` só lê o relatório e o DEFINE, mas carrega o catálogo antes (64 se faltar) e sai 64 com o
DEFINE ilegível. A release copia a linha no fecho: um 64 tira a conferência da ficha.

**Choice:** no modo `--ficha`, `ler_catalogo` levanta `CatalogoIlegivel` em vez de `uso()`; o script segue com
`FICHAS = {}` e o motivo guardado. A conferência "catálogo e script batem" (`REGRAS`) não roda no `--ficha`.
`gatilhos_do_define` devolve `(gatilhos, ressalva)`: DEFINE ilegível ⇒ `[]` e
" (DEFINE ilegível: os gatilhos da frente não foram lidos)"; sem a linha de gatilhos e sem catálogo ⇒ ressalva dizendo
que o catálogo faltou. Com a linha `(segurança) gatilhos:` no DEFINE, o catálogo não é lido para nada
(os gatilhos vêm da linha, os achados vêm do relatório): a linha sai sem ressalva, porque nada do que ela usa faltou
(revisão D1, R1@claude). 64 fica para chamada errada (sem `--define`, dois modos, opção desconhecida, `--feature` inválido).

**Rationale:** o modo de leitura descreve o estado; quem decide o que fazer é a release, com a linha na mão.

**Alternatives Rejected:**
1. Exigir o catálogo também no `--ficha` e documentar - Rejected because é o defeito relatado.

**Consequences:**
- A linha com DEFINE ilegível trata a frente como sem gatilho (`ℹ️ Site`), com a ressalva visível.

---

### Decision 8: ERRO DE USO com data e commit; gatilhos normalizados

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** `registra_erro` grava `resultado: ERRO DE USO` sem a linha `data: … · commit: …`; o `--ficha` com
`--commit` não acha o commit e diz "outro commit". O leitor de gatilhos compara o texto como veio: `Rota pública` não
casa com `rota-publica` (ressalva da S2).

**Choice:** `registra_erro` escreve `data: <UTC> · commit: <--commit ou HEAD curto ou -> · seguranca-app <VERSAO>`
(o `--commit` só com letras e números, até 12; `git` só se já estiver definido). `nome_gatilho()` tira acento (NFKD),
crases, asteriscos e `_` das pontas, põe em minúsculas e troca espaço e `_` por `-`.

**Rationale:** a mesma linha que o `cabecalho()` das outras saídas escreve; o leitor tolera o que o agente escreve.

**Alternatives Rejected:**
1. Pular a checagem de commit para ERRO DE USO - Rejected because um ERRO DE USO de outra publicação viraria motivo desta.

**Consequences:**
- Relatórios antigos de ERRO DE USO (sem a linha) continuam dando "outro commit" quando há `--commit`.

---

### Decision 9: Versões, textos e starter

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** `check-versions.py` exige versão nova onde o texto muda; 7 testes fixam as versões exatas (LM-061); as
skills de `scripts/starter/modos.tsv` levam o arquivo de modo junto (LM-053); a `sdd-release` está no teto de 500
linhas (LM-038).

**Choice:** script `VERSAO = "1.2.1"`; `sdd-seguranca` 1.2.1 (SKILL: versão); `sdd-release` 2.24.1 (SKILL e
`references/MODO_INICIANTE.md`: versão; `references/seguranca.md`: o caso parcial); `sdd-define` 2.11.1 (SKILL e
`web/MODO_WEB.md`: versão; `MODO_WEB.md`: os 6 nomes exatos dos gatilhos). Testes com versão fixa atualizados.

**Rationale:** cada arquivo que muda sobe junto, como na S1 e na S2.

**Alternatives Rejected:**
1. Não subir a `sdd-seguranca` (o script mora em `sdd/bin/`) - Rejected because o `VERSAO` do script anda com a skill desde a S1.

**Consequences:**
- A versão do Open sai na release (patch automático do `release.yml`).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/bin/seguranca-app.sh` | Modify | Decisions 1 a 8; `VERSAO = "1.2.1"` | (general) | None |
| 2 | `tests/test_f36s3_consertos.py` | Create | AT-001 a AT-009 (usa o `Servidor` e a `Base` de `test_f36_seguranca_app.py`) | (general) | 1 |
| 3 | `.agents/skills/sdd-seguranca/SKILL.md` | Modify | 1.2.1 | (general) | 1 |
| 4 | `.agents/skills/sdd-release/references/seguranca.md` | Modify | caso parcial do `--ficha`; `--ficha` sem 64 por estado | (general) | 1 |
| 5 | `.agents/skills/sdd-release/SKILL.md` e `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | 2.24.1 nos dois (LM-053) | (general) | 4 |
| 6 | `.agents/skills/sdd-define/SKILL.md` e `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | 2.11.1 nos dois; os 6 nomes exatos no `MODO_WEB.md` | (general) | None |
| 7 | `tests/test_contrato_build_release.py`, `tests/test_f14_drive_textos.py`, `tests/test_f14_textos.py`, `tests/test_f15_slots_textos.py`, `tests/test_f18_f20_textos.py`, `tests/test_f19_textos.py`, `tests/test_f27_textos.py` | Modify | versões fixadas (LM-061) | (general) | 3, 5, 6 |

**Total Files:** 7 linhas (13 arquivos)

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| versão subida só no SKILL quebra testes fixados | `LM-061` | ✔ tratado | `git grep` das versões antigas fora de `sdd/archive`: 7 testes no manifest (#7) |
| versão de skill de `modos.tsv` só no SKILL derruba o starter | `LM-053` | ✔ tratado | `sdd-define` com `web/MODO_WEB.md` e `sdd-release` com `references/MODO_INICIANTE.md` (#5, #6); `test_gerar_starter` antes do gate |
| `sdd-release` no teto de 500 linhas | `LM-038` | ✔ tratado | a `SKILL.md` só muda a versão (#5) |
| texto com `sdd/bin/` quebra o starter | `LM-035` | ✔ tratado | o texto novo do `MODO_WEB.md` não cita `sdd/bin/` |
| fixture com forma de chave bloqueia o S11 | `LM-054` | ✔ tratado | os testes novos usam as chaves montadas da S1/S2 |
| mascarar formato a formato | `LM-069` | ✔ tratado | o endereço cortado passa pela escrita única (`escrever_valor("url")`) |
| sabotagem desfeita por `git checkout` apaga conserto | `LM-009` | ✔ tratado | sabotagens em cópia do script na pasta temporária do teste |
| camada nova silencia sabotagem antiga | `LM-068` | ✔ tratado | depois do build, todas as sabotagens da S1/S2 e as novas rodam de novo |
| editar a árvore com a suíte rodando | `LM-070` | ✔ tratado | nenhuma edição enquanto a suíte roda no Verify Gate |
| `text=True` sem `encoding` no Windows | `LM-014` | N.A. | o teste novo usa `self.roda` do `apoio`, que já força UTF-8 |

Varredura rodada em 2026-12-01 com 11 termos (`seguranca-app`, `python3`, `versão`, `SKILL.md`, `modos.tsv`,
`starter`, `máscara`, `sabotagem`, `suíte`, `Windows`, `CRLF`): 10 entradas, 9 tratadas, 1 N.A.

---

## Contrato de aceite

A preencher no Build (passo 1.5 da `sdd-build`).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–7 | o repositório não tem agentes especialistas |

---

## Code Patterns

### Pattern 1: Corpo cortado

```python
corpo = r.read(MAX_CORPO + 1) if metodo != "HEAD" else b""
if len(corpo) > MAX_CORPO:     # um byte a mais diz que havia mais
    corpo = corpo[:MAX_CORPO]
    if sem_query(url) not in ESTADO["cortados"]:
        ESTADO["cortados"].append(sem_query(url))
```

### Pattern 2: HSTS pela gramática

```python
def idade_hsts(valor):
    vistas, idade = set(), None
    for parte in (valor or "").split(";"):
        if not parte.strip():
            continue
        m = DIRETIVA.match(parte.strip())
        if not m or m.group(1).lower() in vistas:
            return None
        vistas.add(m.group(1).lower())
        if m.group(1).lower() == "max-age":
            n = re.fullmatch(r'(\d+)|"(\d+)"', m.group(2) or "")
            if not n:
                return None
            idade = int(n.group(1) or n.group(2))
    return idade
```

### Pattern 3: Sonda com o erro passado adiante

```python
r, erro_s = seguir(juntar(base, caminho))
if r is None and erro_s != "sem orçamento":
    NAO_CONFERIDO.append(sid)
```

---

## Data Flow

1. O wrapper roda o núcleo com `-I`: a pasta atual não entra no caminho de módulos.
2. Argumentos, raiz, config. No `--ficha`, o catálogo ilegível vira motivo guardado; nos outros modos continua 64.
3. `--ficha`: lê o relatório; ERRO DE USO agora tem `data · commit` e casa com o `--commit` da mesma publicação; os
   gatilhos passam por `nome_gatilho()`; DEFINE ilegível vira ressalva. Sai 0.
4. Rodada: cada `pedir()` marca o corpo cortado; `julgar_cabecalhos` usa `idade_hsts`, as três listas de script e o
   último Referrer conhecido; as sondas de arquivo interno passam o erro para "não conferido".
5. Relatório: "(parcial)" quando há corte ou sonda sem resposta; "Não conferido" lista cada um, sem repetição.

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| App publicado (`security.app_url`) | HTTP GET/HEAD/OPTIONS, como na S1 | nenhuma |
| Supabase do app | HTTP GET/HEAD, como na S2 | chave pública achada na página |

Falha de rede continua como na S1/S2: sonda sem resposta vira "não conferido"; página sem resposta, saída 3.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit / integração | AT-001 a AT-009 contra o servidor local | `tests/test_f36s3_consertos.py` | unittest + `apoio.Sandbox` | 1 método por AT, com o lado negativo |
| Baseline vermelho | cada teste novo contra o script de `27dc1f4` | `sdd/reports/evidence/F36S3_SEGURANCA_APP_CONSERTOS/AT-00N.antes.log` | `git show 27dc1f4:sdd/bin/seguranca-app.sh` numa cópia | 9 de 9 vermelhos |
| Sabotagem | cada conserto revertido numa cópia do script; o teste do AT tem de ficar vermelho | `AT-00N.sabotagem.log` | script de sabotagem na pasta temporária | 1 por conserto |
| Não regressão | S1 + S2 + suíte inteira | `tests/test_f36_*.py`, `tests/` | Verify Gate | 100% verde |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| catálogo ausente no `--ficha` | ressalva na linha, saída 0 | Não |
| DEFINE ilegível no `--ficha` | ressalva, gatilhos vazios, saída 0 | Não |
| corpo maior que 512 KiB | julga o começo, "(parcial)" | Não |
| sonda de arquivo interno sem resposta | "não conferido", "(parcial)" | Não |
| `git` indisponível no ERRO DE USO | `commit: -` | Não |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `security.app_url` | string | vazio | sem mudança |
| `security.app_dominios` | string | vazio | sem mudança |

---

## Segurança

O DEFINE não tem item aplicado (gatilho `dado-de-terceiros`, S10 e S17 já atendidos). O conserto do AT-001 é ele
mesmo de segurança: o núcleo deixa de executar módulo plantado na pasta do projeto. Os valores novos no relatório
(endereço cortado, motivo do ERRO DE USO) passam pela escrita única e pela máscara.

---

## Desempenho

N.A. — sem banco da feature.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Leitura parcial | nota "(parcial)" e linhas em "Não conferido" no `APP_PUBLICADO.md` e no terminal |
| Motivo do erro de uso | `motivo:` e `data · commit` no `APP_PUBLICADO.md`; a linha do `--ficha` o repete |

---

## Advisor Ledger

| # | Nota | Severidade | Status | Resolução |
|---|------|------------|--------|-----------|
| 1 | R1@claude: Decision 7 não dizia a ressalva com catálogo ausente e linha de gatilhos presente | MED | APLICADA | Decision 7 e AT-007: a ressalva diz o que a linha usou e faltou; com a linha de gatilhos, nada faltou |
| 2 | N1 (auditor): "redirecionamentos demais" geraria "sem orçamento" e sairia do "não conferido" | HIGH | REBATIDA_EVIDENCIA | `seguir()` devolve `"redirecionamentos demais (mais de 5)"`, motivo diferente de `"sem orçamento"` (`sdd/bin/seguranca-app.sh`, fim de `seguir`); o caso de laço está no AT-006 e entra em "não conferido" |

Rodada D1: revisor `codex` (24 s sem achados: não conta), 2º revisor `claude`, auditor
`openrouter:deepseek/deepseek-v4-flash`; ledger em `sdd/reviews/LEDGER_REVISAO_F36S3_SEGURANCA_APP_CONSERTOS.md`.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-01 | design-agent | Decisions 1 a 9 para os 8 defeitos e as ressalvas da S2 |
| 1.1 | 2026-12-01 | design-agent | revisão D1 (`EXTERNAL_REVIEW_20261201-185238`): Decision 7 diz que, com a linha de gatilhos, o catálogo ausente não gera ressalva (R1@claude, aplicada); N1 rebatido (Advisor Ledger) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F36S3_SEGURANCA_APP_CONSERTOS.md`
