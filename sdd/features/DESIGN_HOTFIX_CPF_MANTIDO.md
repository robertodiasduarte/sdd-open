# DESIGN: CPF mantido vale só para o número autorizado, e gate que não erra com texto grande (F109)

> Uma impressão digital do CPF, fora do projeto, presa à linha do registro; e uma busca que lê o texto até o fim no
> `verify-gate.sh` e no `gate-baseline.sh`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_CPF_MANTIDO |
| **Código** | F109.1 |
| **Date** | 2027-01-02 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_HOTFIX_CPF_MANTIDO.md](./DEFINE_HOTFIX_CPF_MANTIDO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
manter-cpf <DEFINE>
   │ 1. números do DEFINE ──► PBKDF2-SHA256 (sal sorteado, 600 mil) ──► códigos
   │ 2. grava ~/.config/sdd/cpf-mantido/<nome>.json   (fora do projeto, só o dono lê)
   │        <nome> = sha256 da linha do registro (quando, DEFINE, números mascarados, quem, motivo)
   ▼ 3. só então acrescenta a linha em sdd/IRPF_CPF_MANTIDO.md   (5 colunas, como hoje)

cpf --exigir · fronteira --snapshot · fronteira --comparar · conferir
   │ linha completa deste DEFINE? ── não ──► não vale (falta quem, quando ou motivo)
   │ as máscaras cobrem? ────────── não ──► não vale (outro final, ou um a mais)
   │ existe o arquivo com o nome calculado DA LINHA? ── não ──► decisão de novo
   │ os códigos cobrem os números de agora? ── não ──► decisão de novo (o número foi trocado)
   ▼ vale

verify-gate.sh · gate-baseline.sh:  contem "<texto>" <opções do grep>
   printf texto │ { grep -q …; guarda o código; cat >/dev/null }   ← ninguém fecha o pipe antes da hora
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Impressão digital (`scripts/motor_revisao.py`) | calcular, guardar, ler e comparar | Python, biblioteca padrão |
| Registro `sdd/IRPF_CPF_MANTIDO.md` | quem, quando e por quê; formato sem mudança | Markdown |
| `contem` (nos 2 scripts do gate) | procurar num texto de qualquer tamanho | bash 3.2, grep |
| Textos da skill e do passo 14 | dizer quando a pergunta volta | Markdown |

---

## Key Decisions

### Decision 1: Impressão digital num arquivo por decisão, com o nome tirado da linha do registro

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** a autorização só vale com as duas partes: a linha no projeto e a impressão digital no computador (AT-004, AT-011).

**Premissas:**
- o registro é lido por `ler_cpf_mantido`, célula a célula — origem: codigo `scripts/motor_revisao.py:1713` · estado: conferida
- a trava do `manter-cpf` é por projeto, e a pasta pessoal é de todos os projetos — origem: codigo `scripts/motor_revisao.py:3947` · estado: conferida

**Choice:** um arquivo JSON por decisão. O nome é o sha256 (32 caracteres) das 5 células da linha; o conteúdo é `formato`,
`iteracoes`, `sal` e `codigos`. Nada é escrito no registro além das 5 colunas de hoje.

**Rationale:** mudar qualquer célula muda o nome procurado, e o arquivo não é achado: a linha editada ou apagada deixa de
valer sem nenhuma conferência a mais. Cópia do projeto em outra pasta leva a mesma linha e acha o mesmo arquivo (AT-002). Um
arquivo por decisão dispensa trava entre projetos.

**Alternatives Rejected:**
1. Um arquivo só, com todas as decisões — dois projetos gravando juntos perderiam uma à outra.
2. Nome tirado do caminho do projeto — mudar a pasta de lugar faria a pergunta voltar.
3. Código da linha escrito no registro — sexta coluna, que o AT-007 proíbe.

**Consequences:**
- duas decisões com as 5 células iguais (mesmo minuto, mesma pessoa, mesmo motivo) dividem o arquivo: vale a última gravada, e a outra volta a perguntar
- não dá para distinguir "linha editada" de "outro computador": a mensagem cita as duas causas

---

### Decision 2: `~/.config/sdd/cpf-mantido/`, sem segunda opção

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** o Define deixou o lugar para o Design (A-001).

**Premissas:**
- o pacote já guarda arquivo pessoal em `${XDG_CONFIG_HOME:-~/.config}/sdd/quadro/`, pasta 700 e arquivo 600 — origem: codigo `sdd/bin/quadro-token.sh:8` · estado: conferida
- agente com gravação restrita ao projeto recusa a escrita com erro do sistema — origem: informado, relato do uso em 2027-01-02 · estado: pendente; o AT-005 cobre a recusa sem depender do agente

**Choice:** `${XDG_CONFIG_HOME:-~/.config}/sdd/cpf-mantido/`, pasta 700 e arquivo 600. `HOME` antes do `expanduser`;
`XDG_CONFIG_HOME` que não é caminho absoluto é ignorada. Pasta dentro do projeto, atalho em `sdd`, em `cpf-mantido` ou no
arquivo, e falha de escrita: `manter-cpf` sai 1, não grava nada e diz as 2 saídas (rodar com permissão para a pasta pessoal,
ou trocar o CPF por `[CPF]`).

**Rationale:** é o lugar que o pacote já usa, e o sistema não o limpa.

**Alternatives Rejected:**
1. Pasta temporária como segunda opção — é limpa pelo sistema, e em alguns é dividida com outros usuários.
2. `.git/` do projeto — agente com sandbox costuma proteger a pasta, projeto sem git não a tem, e a cópia perderia a decisão.

**Consequences:** num agente que só grava no projeto, manter um CPF pede a permissão da pessoa uma vez por decisão.

---

### Decision 3: Gravar a impressão digital antes da linha

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** são dois arquivos, e a queda entre um e outro não pode deixar uma autorização pela metade.

**Premissas:** nenhuma

**Choice:** primeiro o arquivo local, depois a linha. Se a linha falha, o arquivo criado agora é apagado.

**Rationale:** impressão digital sem linha não autoriza nada (AT-011); linha sem impressão digital ficaria no registro como decisão que não vale.

**Alternatives Rejected:**
1. A linha primeiro — uma falha deixaria no registro uma decisão que o programa recusa.

**Consequences:** uma queda de energia no meio deixa um arquivo sem linha, que não serve para nada.

---

### Decision 4: PBKDF2-SHA256, com limite dos dois lados na leitura

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** só há cerca de 10 milhões de CPFs por final (S10 do Define).

**Premissas:**
- `hashlib.pbkdf2_hmac` existe do Python 3.9 em diante — origem: documentado, `hashlib` da biblioteca padrão · estado: conferida no 3.9 do sistema pelo Verify Gate
- 64 ms por CPF com 600 mil repetições num Mac — origem: dados, medição de 2027-01-02 · estado: conferida

**Choice:** sal de 16 bytes de `secrets`, 600 mil repetições. Na leitura, menos que o mínimo ou mais que 10 milhões não
vale. A máscara é comparada antes: só calcula quem pode cobrir. O resultado fica na memória do processo.

**Rationale:** o mínimo impede trocar o arquivo por um fraco; o máximo impede que um arquivo alterado trave o programa.

**Alternatives Rejected:**
1. `scrypt` — depende de como o Python foi compilado.
2. SHA-256 com sal — todos os CPFs de um final em 4 segundos.

**Consequences:** cada conferência custa décimos de segundo a mais quando há CPF mantido; sem CPF, nada muda.

---

### Decision 5: Uma busca que lê o texto até o fim, em vez de here-string

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** `printf … | grep -q` falha quando o `grep` sai antes de o `printf` terminar. A ficha sugeria here-string.

**Premissas:**
- o here-string do bash 3.2 cria arquivo temporário, e sem pasta gravável o comando falha — origem: documentado, manual do bash, Here Documents · estado: conferida no Build por teste com a pasta temporária fechada
- a função não falha com 400 KB: 0 em 200 no bash 3.2 — origem: dados, medição de 2027-01-02 · estado: conferida

**Choice:** a função `contem <texto> <opções do grep>`, nos dois scripts: depois do `grep -q`, um `cat >/dev/null` lê o resto,
e o código devolvido é o do `grep`.

**Rationale:** o here-string que não consegue criar o arquivo temporário daria "não achei", e um vermelho declarado viraria
verde: a mesma falha que a frente conserta. A função não usa disco e não acrescenta quebra de linha ao texto: as 11
comparações continuam iguais com texto pequeno e vazio.

**Alternatives Rejected:**
1. Here-string — pelo motivo acima.
2. `grep … >/dev/null` sem `-q` — o grep do Linux percebe o `/dev/null` e também sai antes.
3. Tirar o `pipefail` — muda outras linhas dos scripts.

**Consequences:** a mesma função de 5 linhas em 2 scripts; cada um continua a rodar sozinho.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f109_hotfix_cpf_mantido.py` | Create | AT-001 a AT-012, vermelhos antes do código | (general) | None |
| 2 | `tests/apoio.py` | Modify | tirar `XDG_CONFIG_HOME` do ambiente dos testes: nenhum grava na pasta real de quem roda | (general) | None |
| 3 | `scripts/motor_revisao.py` | Modify | impressão digital; conferência pela linha e pelos números; mensagens | (general) | 1, 2 |
| 4 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 3 |
| 5 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 3 |
| 6 | `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | Modify | cópia do gerador | (general) | 3 |
| 7 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | Modify | sha do motor | (general) | 3 |
| 8 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | Modify | sha do motor | (general) | 3 |
| 9 | `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | Modify | sha do motor e ajuda do `cpf` e do `manter-cpf` | (general) | 3 |
| 10 | `sdd/bin/verify-gate.sh` | Modify | `contem` nas 10 linhas | (general) | 1 |
| 11 | `sdd/bin/gate-baseline.sh` | Modify | `contem` na linha 131 | (general) | 1 |
| 12 | `.agents/skills/sdd-irpf-review/assets/IRPF_CPF_MANTIDO_TEMPLATE.md` | Modify | quando a linha vale | (general) | 3 |
| 13 | `.agents/skills/sdd-irpf-review/references/procedimento.md` | Modify | quando a pergunta volta; falha de gravação | (general) | 3 |
| 14 | `.agents/skills/sdd-irpf-review/references/como-falar.md` | Modify | mensagem da decisão guardada | (general) | 3 |
| 15 | `.agents/skills/sdd-define/references/revisoes-automaticas.md` | Modify | tirar o limite antigo; quando a pergunta volta | (general) | 3 |
| 16 | `.agents/skills/sdd-irpf-review/SKILL.md` | Modify | versão 1.2.0 | (general) | 13 |
| 17 | `.agents/skills/sdd-irpf-review/manifest.json` | Modify | versão e o texto sobre o CPF | (general) | 16 |
| 18 | `.agents/skills/sdd-irpf-review/evals/cases.json` | Modify | versão | (general) | 16 |
| 19 | `.agents/skills/sdd-nbc-review/SKILL.md` | Modify | versão 1.4.4 | (general) | 4 |
| 20 | `.agents/skills/sdd-nbc-review/manifest.json` | Modify | versão | (general) | 19 |
| 21 | `.agents/skills/sdd-nbc-review/evals/cases.json` | Modify | versão | (general) | 19 |
| 22 | `.agents/skills/sdd-rtc-review/SKILL.md` | Modify | versão 1.5.1 | (general) | 5 |
| 23 | `.agents/skills/sdd-rtc-review/manifest.json` | Modify | versão | (general) | 22 |
| 24 | `.agents/skills/sdd-rtc-review/evals/cases.json` | Modify | versão | (general) | 22 |
| 25 | `.agents/skills/sdd-define/SKILL.md` | Modify | versão 2.15.1 | (general) | 15 |
| 26 | `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | versão | (general) | 25 |
| 27 | `tests/test_f14_textos.py` | Modify | versão fixada da `sdd-define` | (general) | 25 |
| 28 | `tests/test_f18_f20_textos.py` | Modify | versão fixada da `sdd-define` | (general) | 25 |
| 29 | `tests/test_f27_textos.py` | Modify | versão fixada da `sdd-define` | (general) | 25 |

**Total Files:** 29

---

## Recuperação

N.A. — sem migration, publicação automática ou agendamento. O único efeito fora do projeto são os arquivos de
`~/.config/sdd/cpf-mantido/`: apagar a pasta desfaz tudo, e a pergunta volta.

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| gate que só confere que o texto está lá | LM-001 | ✔ tratado | os testes rodam os programas; sabotagens abaixo |
| asserção que não avalia nada | LM-002 | ✔ tratado | cada teste novo tem de ficar vermelho no código de antes, fora o AT-007 |
| "bloqueou" conferido só pelo código de saída | LM-006 | ✔ tratado | os testes conferem o código exato e a mensagem da causa |
| número com 11 dígitos no pacote | LM-012 | ✔ tratado | CPF fictício montado na hora; sha em grupos pelo gerador |
| cópia com marca de origem | LM-022 | ✔ tratado | o gerador copia byte a byte |
| UTF-8 no ambiente esconde quebra no Windows | LM-030 | ✔ tratado | o teste usa o `Sandbox`, sem `PYTHONIOENCODING` |
| teste que pergunta a plataforma pelo `os.name` | LM-042 | ✔ tratado | `SEM_CHMOD` e `SEM_SYMLINK` do `tests/apoio.py` |
| `HOME` de teste que não chega ao processo filho | LM-043 | ✔ tratado | `HOME` no ambiente do processo e `XDG_CONFIG_HOME` retirada (arquivo 2) |
| `discover` verde sem o teste existir | LM-058 | ✔ tratado | o `cmd` do gate procura `def test_at0<nn>_` de cada AT |
| versão trocada só no `SKILL.md` | LM-061 | ✔ tratado | arquivos 16 a 29, achados por `git grep` da versão atual |
| item decidido sozinho na base do aluno | LM-106 | N.A. | nenhuma base muda |

Varredura rodada em 2027-01-02 pelos termos verify-gate, grep, pipefail, motor_revisao, cpf, gate-baseline, here-string,
Windows, HOME, versao e check-versions.

---

## Contrato de aceite

N.A. (1 camada)

---

## Agent Assignment Rationale

N.A. — sem agentes especialistas neste projeto; a sessão do Build faz.

---

## Code Patterns

candidato a pattern: shell, a função `contem`.

### Pattern 1: busca em texto de qualquer tamanho

```bash
# contem <texto> <opções do grep…>: o grep -q sai no 1º achado, e com pipefail o printf que ainda escrevia derrubava a
# condição (F109: um VERMELHO declarado virava verde com 300 KB). O cat lê o resto; o código é o do grep.
contem() {
  local texto="${1}"; shift
  printf '%s' "${texto}" | { grep -q "$@"; local rc=$?; cat >/dev/null; exit "${rc}"; }
}
```

### Pattern 2: a impressão digital

```python
CPF_ITERACOES, CPF_ITERACOES_TETO = 600_000, 10_000_000


def pasta_das_impressoes(raiz):
    """~/.config/sdd/cpf-mantido, fora do projeto. OSError se o lugar não serve."""
    casa = os.environ.get("HOME") or os.path.expanduser("~")
    xdg = os.environ.get("XDG_CONFIG_HOME") or ""
    base = xdg if os.path.isabs(xdg) else os.path.join(casa, ".config")
    ...  # absoluta, fora da raiz, sem atalho em sdd/ nem em cpf-mantido/


def arquivo_da_impressao(raiz, r):
    """O nome sai das 5 células da linha: linha editada procura outro arquivo, que não existe."""
    linha = json.dumps([r[c] for c in ("quando", "define", "numeros", "quem", "motivo")], ensure_ascii=False)
    return os.path.join(pasta_das_impressoes(raiz), hashlib.sha256(linha.encode("utf-8")).hexdigest()[:32] + ".json")
```

### Pattern 3: por que uma linha não vale

```python
def falta_da_linha(raiz, r, texto):
    """None se a linha vale para os CPFs do texto; senão, o motivo em uma frase."""
    # na ordem: campo vazio · máscaras que não cobrem · sem arquivo · arquivo que não se lê · outro número
```

`registros_que_cobrem` e `faltas_do_registro` passam a usar a mesma função: o motivo mostrado é sempre o que recusou.

---

## Data Flow

```text
1. a pessoa decide manter → manter-cpf → arquivo local → linha no registro
   │
   ▼
2. passo 14 → cpf --exigir → SEM DECISÃO (com o motivo) ou DECIDIDO
   │
   ▼
3. fronteira --snapshot → recusa sem foto, com o mesmo motivo
   │
   ▼
4. revisor → fronteira --comparar escreve **CPF mantido:** → conferir confere de novo
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| pasta pessoal do usuário | arquivo local | permissão do sistema (700 e 600) |

---

## Interfaces entre camadas

N.A. — o projeto não tem `layers:` configurado.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Aceitação (CPF) | AT-001 a AT-006, AT-011, AT-012: 3 pontos de recusa; registro antigo simulado pela pasta local apagada; linha editada campo a campo; arquivo corrompido, link, pasta fechada, 1 repetição | `tests/test_f109_hotfix_cpf_mantido.py` | `unittest` | todos os ATs |
| Regressão | AT-007 | o mesmo, mais `test_f103_irpf_review`, `test_f103_revisao_automatica`, `test_f87_motor_comum` | `unittest` e gerador | sem mudar teste antigo |
| Gate | AT-008 a AT-010, com 300 KB ou mais e a versão pequena lado a lado | o mesmo, mais `test_verify_gate`, `test_verify_gate_trace`, `test_gate_baseline` | `unittest` e bash | 6 sinais, 2 marcadores |
| Suíte inteira | tudo, antes da publicação | `tests/` | `scripts/testes-por-modulo.py` | verde |

**Sabotagens** (o trecho aparece 1 vez no arquivo; conferido no Build):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-001 | `scripts/motor_revisao.py` | `if Counter(codigos) - Counter(dado["codigos"]):` | `if False:` | CPF trocado por outro de mesmo final é aceito |
| AT-005 | `scripts/motor_revisao.py` | `except (OSError, ValueError, RecursionError):` | `except ZeroDivisionError:` | arquivo corrompido derruba o programa |
| AT-006 | `scripts/motor_revisao.py` | `os.O_EXCL, 0o600)` | `os.O_EXCL, 0o644)` | arquivo legível por outros |
| AT-009 | `sdd/bin/verify-gate.sh` | `cat >/dev/null; exit "${rc}"` | `exit "${rc}"` | vermelho declarado vira verde |
| AT-010 | `sdd/bin/gate-baseline.sh` | `cat >/dev/null; exit "${rc}"` | `exit "${rc}"` | falha no começo vira inconclusivo |
| AT-011 | `scripts/motor_revisao.py` | `("quando", "define", "numeros", "quem", "motivo")], ensure_ascii` | `("quando", "define", "numeros")], ensure_ascii` | linha com outro nome continua valendo |
| AT-012 | `scripts/motor_revisao.py` | `CPF_ITERACOES <= dado["iteracoes"] <= CPF_ITERACOES_TETO` | `0 < dado["iteracoes"] <= CPF_ITERACOES_TETO` | arquivo com 1 repetição é aceito |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| pasta pessoal não grava, é atalho ou fica no projeto | `DECISÃO NÃO GRAVADA`, sai 1, registro intacto, 2 saídas | No |
| arquivo local ausente | `CPF SEM DECISÃO` com o motivo | No |
| arquivo local corrompido, fraco ou atalho | idem, com "não se lê ou foi alterado" | No |
| registro não grava depois do arquivo local | apaga o arquivo criado agora, sai 1 | No |

---

## Configuration

N.A. — nenhuma chave nova; `HOME` e `XDG_CONFIG_HOME` são as do sistema.

---

## Segurança

1. **Onde mora cada segredo:** a impressão digital e o sal, em `~/.config/sdd/cpf-mantido/` · só o dono lê (700 e 600; no Windows, a permissão da pasta pessoal).
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — nenhum programa chama modelo nem rede.
4. **Cabeçalhos e CORS do host:** N.A. — sem servidor.
5. **Itens aplicados no Define:** S10 segredo guardado errado → PBKDF2-SHA256 com 600 mil repetições e sal por decisão, fora do projeto; o CPF inteiro não entra no arquivo, na tela nem no registro.

Limite aceito: quem já roda programas na conta da pessoa lê o arquivo e, com horas de máquina, chega ao número.

---

## Desempenho

N.A. — sem banco de dados.

---

## Observability

N.A. — programa de terminal; o `RESULTADO:` e o motivo são o registro.

---

## Advisor Ledger

Ver `sdd/reviews/LEDGER_REVISAO_HOTFIX_CPF_MANTIDO.md`.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | design-agent | versão inicial. O Roberto pediu o pipeline autônomo até a release; decididas pelo agente: [auto] pasta local sem segunda opção — porque a temporária é limpa; para desfazer: Decision 2 · [auto] função `contem` no lugar do here-string da ficha — porque o here-string depende de arquivo temporário; para desfazer: Decision 5 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_HOTFIX_CPF_MANTIDO.md`
