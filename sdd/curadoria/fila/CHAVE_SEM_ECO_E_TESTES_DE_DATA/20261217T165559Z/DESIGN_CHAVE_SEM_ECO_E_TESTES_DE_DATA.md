# DESIGN: CHAVE_SEM_ECO_E_TESTES_DE_DATA (F75, com a F48)

> Os dois scripts desligam a exibição com `stty` antes da frase e a religam num `trap … EXIT`; os testes ganham um
> terminal de mentira único, que espera a exibição desligar, e um relógio fixo para o gravador da fila.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SEM_ECO_E_TESTES_DE_DATA |
| **Date** | 2026-12-17 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md](./DEFINE_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 guardar-chave.sh · quadro-token.sh
   stty -g ─▶ trap EXIT ─▶ stty -echo ─▶ frase ─▶ read -rs ─▶ stty <estado de antes>
      │ falhou                                       │ Ctrl-C · TERM · HUP
      └▶ "Nada foi gravado", exit 1                  └▶ trap EXIT ─▶ stty <estado de antes>

 tests/apoio.py: roda_pty
   pty ─▶ lider.py (segura o terminal) ─▶ bash <script>
   espera a frase E a exibição desligada ─▶ digita ─▶ devolve saída, exit e a exibição no fim

 tests/apoio.py: relogio_fixo ─▶ PYTHONPATH=tests/fixtures/relogio + SDD_TESTE_HOJE ─▶ roadmap-gravar.sh ─▶ python3
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `guardar-chave.sh`, `quadro-token.sh` | pedir o segredo sem mostrá-lo | bash 3.2 + `stty` |
| `tests/apoio.py` › `roda_pty` | o terminal de mentira das suítes | Python, `pty`, `termios` |
| `tests/fixtures/terminal/lider.py` | segurar o terminal e dizer se a exibição voltou | Python |
| `tests/fixtures/relogio/sitecustomize.py` | fixar `datetime.date.today()` no Python filho | Python |

---

## Key Decisions

### Decision 1: `stty` antes da frase, `trap … EXIT` para voltar

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-17 |

**Context:** o `read -rs` só desliga a exibição quando começa, depois da frase. No bash 3.2, se um sinal mata o script
no meio do `read`, a exibição fica desligada no terminal da pessoa.

**Choice:** guardar o estado com `stty -g`, armar o `trap … EXIT`, rodar `stty -echo`, mostrar a frase e ler com
`read -rs`. A volta é para o estado guardado, logo depois da leitura; o `trap` cobre as outras saídas.

**Rationale:** medido no bash 3.2 e no 5.2: o `trap … EXIT` roda quando SIGINT, SIGTERM ou SIGHUP mata o script, e o
código de saída continua sendo o do sinal. O `read -s` fica como segunda proteção.

**Alternatives Rejected:**
1. `trap` próprio para INT, TERM e HUP - rejeitada porque obriga a refazer o código de saída do sinal, e o EXIT já cobre
2. `read -rsp 'frase'` - rejeitada porque a ordem entre a frase e a exibição fica por conta da versão do bash
3. `stty echo` na volta - rejeitada porque ligaria a exibição de quem já a tinha desligada

**Consequences:**
- o script passa a depender do `stty`, que vem no macOS, no Linux e no Git para Windows

### Decision 2: Sem conseguir esconder, não pede

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-17 |

**Context:** o `stty` pode falhar num terminal fora do comum.

**Choice:** mensagem "Nada foi gravado", a próxima ação e exit 1, o código que os dois scripts já usam para "nada gravado".

**Rationale:** pedir o segredo sem esconder é o defeito que a frente conserta.

**Alternatives Rejected:**
1. Seguir só com o `read -s` - rejeitada porque volta a corrida, em silêncio

**Consequences:**
- quem estiver num terminal sem `stty` precisa trocar de terminal

### Decision 3: O mesmo padrão nos dois scripts, um ajudante só nos testes

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-17 |

**Context:** `guardar-chave.sh` vive numa skill, que se copia sozinha; `quadro-token.sh` vive em `sdd/bin/`.

**Choice:** repetir as 6 linhas nos dois scripts. Nos testes, `apoio.roda_pty` substitui os dois `roda_pty` copiados.

**Rationale:** uma biblioteca comum faria a skill depender de `sdd/bin/`; os testes já dividem o `apoio.py`.

**Alternatives Rejected:**
1. `sdd/bin/lib/` comum - rejeitada porque a skill copiada sozinha pararia de funcionar

**Consequences:**
- mudar o padrão pede mexer nos dois; o teste roda os mesmos casos contra os dois

### Decision 4: Dois jeitos de digitar no teste

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-17 |

**Context:** um teste que sempre espera a exibição desligar passaria também no script com o defeito.

**Choice:** por padrão, `roda_pty` espera a exibição desligar (os testes da F28 e da F42). Os testes da corrida digitam
ao ver a frase, com uma função `read` que espera 1 s, posta por `BASH_ENV`.

**Rationale:** a pausa torna a corrida certa no código antigo e não cria falha intermitente no novo: se a máquina
atrasar, o teste só perde sensibilidade.

**Alternatives Rejected:**
1. Só esperar a exibição - rejeitada porque deixaria de acusar o defeito
2. Repetir a corrida muitas vezes - rejeitada porque depende da sorte

**Consequences:**
- cada teste da corrida leva cerca de 1 s

### Decision 5: Relógio fixo no Python filho, sem mudar o gravador

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-17 |

**Context:** o teste e o `roadmap-gravar.sh` leem o relógio em momentos diferentes.

**Choice:** `tests/fixtures/relogio/sitecustomize.py`, carregado pelo `PYTHONPATH` do teste, faz `datetime.date.today()` devolver
`SDD_TESTE_HOJE`. O `HOJE` dos testes vira uma data fixa.

**Rationale:** o teste e o gravador passam a ver sempre o mesmo dia, sem uma variável de teste dentro do produto.

**Alternatives Rejected:**
1. Calcular a data em cada conferência - rejeitada porque a virada ainda cabe entre o comando e a conferência
2. Passar `--data` - rejeitada porque deixaria de provar a data que o gravador põe sozinho
3. Uma variável no gravador - rejeitada porque deixaria qualquer um datar uma decisão em outro dia

**Consequences:**
- se o gravador passar a ler a data por outro caminho, esses testes reprovam na hora, e o relógio de teste precisa acompanhar

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/fixtures/terminal/lider.py` | Create | segura o terminal e anota a exibição no fim | (general) | None |
| 2 | `tests/fixtures/relogio/sitecustomize.py` | Create | a data fixa do Python filho | (general) | None |
| 3 | `tests/apoio.py` | Modify | `roda_pty` e `relogio_fixo` | (general) | 1, 2 |
| 4 | `tests/fixtures/relogio/virada.py` | Create | roda os testes de data com o dia virando depois da carga | (general) | 2 |
| 5 | `tests/test_f75_chave_e_data.py` | Create | AT-001 a AT-009, vermelho antes do conserto | (general) | 3, 4 |
| 6 | `.agents/skills/sdd-configurar-revisores/scripts/guardar-chave.sh` | Modify | exibição desligada antes da frase | (general) | 5 |
| 7 | `sdd/bin/quadro-token.sh` | Modify | o mesmo | (general) | 5 |
| 8 | `.agents/skills/sdd-configurar-revisores/SKILL.md` | Modify | versão 1.0.4 | (general) | 6 |
| 9 | `tests/test_f28_revisores.py` | Modify | usa o `roda_pty` do apoio | (general) | 3, 6 |
| 10 | `tests/test_f42_quadro_token_arquivo.py` | Modify | o mesmo | (general) | 3, 7 |
| 11 | `tests/test_f62_decisao.py` | Modify | data fixa | (general) | 3 |
| 12 | `tests/test_f62_fatia.py` | Modify | data fixa | (general) | 3 |
| 13 | `MANIFEST.txt` | Modify | os 4 arquivos novos | (general) | 1, 2, 4, 5 |

**Total Files:** 13

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | `LM-001` | ✔ tratado | os testes executam os scripts num terminal; há sabotagem por AT |
| Asserção que não avalia nada | `LM-002` | ✔ tratado | cada AT tem o log de antes; o AT-007 exige pelo menos 12 testes rodados |
| Revisão de árvore com arquivo fora do commit | `LM-003` | ✔ tratado | commit antes de cada revisão |
| Migration dada como aplicada | `LM-004` | N.A. | sem banco |
| 11 dígitos seguidos no pacote | `LM-012` | ✔ tratado | chave e token falsos montados em pedaços |
| Arquivo novo fora do `MANIFEST.txt` | `LM-037` | ✔ tratado | item 13 |

Varredura rodada em 2026-12-17.

---

## Contrato de aceite

N.A. (1 camada)

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 13 | mudança pequena e acoplada |

---

## Code Patterns

### Pattern 1: pedir um segredo (candidato a pattern: shell)

```bash
# A exibição é desligada ANTES da frase: o read -s só a desliga quando começa, e o que fosse colado nesse intervalo
# aparecia na tela (F75). O trap a devolve em qualquer saída: no bash 3.2, um Ctrl-C no meio do read a deixava desligada.
exibicao=""
exibicao_volta() { [ -z "${exibicao}" ] || stty "${exibicao}" 2>/dev/null; exibicao=""; }
trap exibicao_volta EXIT
if ! exibicao="$(stty -g 2>/dev/null)" || [ -z "${exibicao}" ] || ! stty -echo 2>/dev/null; then
  echo "Nada foi gravado: não consegui esconder o que você digita neste terminal, e a chave apareceria na tela."
  echo "→ abra outra janela de terminal e rode o mesmo comando."
  exit 1
fi
printf 'Cole a chave do OpenRouter e tecle Enter (ela não aparece enquanto você cola): '
IFS= read -rs K
exibicao_volta
printf '\n'
```

### Pattern 2: relógio fixo

```python
HOJE = "2026-12-16"   # fixa: o relógio do gravador também é (relogio_fixo), e a virada do dia não separa os dois

class Base(s1.Base):
    def setUp(self):
        super().setUp()
        self.env = relogio_fixo(self.env, HOJE)
```

---

## Data Flow

```text
1. A pessoa roda o script no terminal dela
   │
   ▼
2. O script guarda o estado, desliga a exibição e só então mostra a frase
   │
   ▼
3. A pessoa cola o segredo; nada aparece
   │
   ▼
4. A exibição volta ao estado guardado; o script confere o valor e grava
```

---

## Integration Points

N.A.: nada fora do computador.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-001 a AT-005, os mesmos casos contra os 2 scripts | `tests/test_f75_chave_e_data.py` | `unittest` + `pty` | macOS bash 3.2 e Linux bash 5 |
| Unidade | AT-006, com scripts de mentira | `tests/test_f75_chave_e_data.py` | `unittest` + `pty` | espera e prazo |
| Integração | AT-007, dia virando entre a carga e o teste | `tests/test_f75_chave_e_data.py`, `tests/fixtures/relogio/virada.py` | processo filho | todo teste da F62 que cita a data |
| Varredura | AT-008, com controle positivo | `tests/test_f75_chave_e_data.py` | `ast` | todos os módulos de `tests/` |
| Regressão | AT-009 | F28, F42 e F62 | `unittest` | suítes inteiras |
| Pacote | AT-010 | `check-versions.py`, `publish-gate.sh` | Verify Gate | — |

**Sabotagens**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `.agents/skills/sdd-configurar-revisores/scripts/guardar-chave.sh` | `! stty -echo 2>/dev/null` | `! true` | a chave aparece na saída |
| `AT-002` | `sdd/bin/quadro-token.sh` | `! stty -echo 2>/dev/null` | `! true` | o token aparece na saída |
| `AT-003` | `sdd/bin/quadro-token.sh` | `trap exibicao_volta EXIT` | `:` | a exibição fica desligada depois do Ctrl-C |
| `AT-004` | `sdd/bin/quadro-token.sh` | `\|\| stty "${exibicao}" 2>/dev/null; exibicao=""` | `\|\| :; exibicao=""` | a exibição fica desligada depois do Enter |
| `AT-005` | `.agents/skills/sdd-configurar-revisores/scripts/guardar-chave.sh` | `! stty -echo 2>/dev/null` | `! true` | o script pede a chave com a exibição ligada |
| `AT-007` | `tests/test_f62_decisao.py` | `self.env = relogio_fixo(self.env, HOJE)` | `pass` | os testes de data caem com o dia virando |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| `stty` falha | "Nada foi gravado", exit 1, sem pedir o segredo | Não |
| Ctrl-C, SIGTERM, SIGHUP | a exibição volta, nada é gravado, sai pelo sinal | Não |
| No teste, a exibição não desliga em 30 s | o teste reprova com esse motivo e encerra o processo | Não |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `SDD_TESTE_HOJE` | data | vazia | só nos testes: o dia que o Python filho enxerga; o produto não a lê |

---

## Segurança

1. **Onde mora cada segredo:** a chave, no perfil do terminal da pessoa; o token, em `~/.config/sdd/quadro/` (600). Sem mudança
2. **Quem vê e quem muda cada tabela (RLS):** N.A., sem banco
3. **Credencial de cada agente ou integração:** N.A., nenhuma nova
4. **Cabeçalhos e CORS do host:** N.A., sem host
5. **Itens aplicados no Define:** nenhum do catálogo; a exibição do segredo é o objeto dos AT-001 a AT-005

---

## Desempenho

- N.A.: sem banco

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | nenhum: o segredo não vai a log, e o teste nunca grava o valor em evidência |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| D1-R1 | O diff traz só o DEFINE e o DESIGN, sem os 13 arquivos do manifest | HIGH | REBATIDA_ESCOPO | a revisão foi pedida com `--paths` só dos dois documentos, antes do build; o auditor também rebateu (EXTERNAL_REVIEW_20261217-085406) |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-17 | design-agent | ajudantes de teste em `tests/fixtures/`; revisão D1 registrada |
| 1.0 | 2026-12-17 | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md`
