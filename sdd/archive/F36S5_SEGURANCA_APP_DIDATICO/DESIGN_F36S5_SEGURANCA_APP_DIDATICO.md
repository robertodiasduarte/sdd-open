# DESIGN: F36 S5 — Relatório do app publicado que o aluno entende

> Como construir o `DEFINE_F36S5_SEGURANCA_APP_DIDATICO.md` (AT-001 a AT-010). As duas suposições do DEFINE foram
> conferidas: A-001 (só o `seguranca-app.sh` lê as células de `## Sondas`; a varredura e o teste do catálogo leem só
> `## Itens`, por `grep -rn Sondas` em 2026-12-02) e A-002 (a linha `url:` de hoje já sai do `escrever_valor("url")`,
> sem query e cercada: o mesmo endereço dá a mesma linha, então a comparação usa a linha escrita, não a URL crua).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S5_SEGURANCA_APP_DIDATICO |
| **Date** | 2026-12-02 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F36S5_SEGURANCA_APP_DIDATICO.md](./DEFINE_F36S5_SEGURANCA_APP_DIDATICO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 CATALOGO_SEGURANCA.md
   ## Itens (fichas: confira, evitar)            ── lidos como hoje
   ## Sondas  | sonda | ficha | tipo | reprova | verde enganoso | o que é | por que importa |   (7 células)
   ## Limites da conferência   - …   (lista fixa: o que a conferência nunca olha)
   ## Passos à mão  | ficha | passo | o que você deve ver |   (S07, S08 e toda ficha citada em ## Sondas)
        │ ler_catalogo(): falta texto ⇒ uso() 64, antes de qualquer requisição (AT-002)
        ▼
 seguranca-app.sh ── conferir(url) (igual: mesmas sondas, mesmo teto, mesmos métodos) ──▶ ACHADOS, NAO_CONFERIDO, BANCO_NC, ESTADO
        │
        ├─ sem_conferir()  → conjunto de sondas sem conferir nesta rodada ("*" = qualquer uma: faltou orçamento)
        ├─ nota(achados)   → (letra, motivo)  — escada igual; o motivo cita o degrau e as sondas (AT-004)
        ├─ anterior()      → o relatório mais recente da mesma linha url: (dado não confiável, AT-005..AT-007)
        ├─ comparar()      → novo · resolvido · continua · sem comparação
        └─ relatório:
             cabeçalho (resultado, data · commit, url, nota:, por que esta nota:, conferencia: v1 …)
             ## Verde enganoso  (### Não conferido nesta rodada · ### O que esta conferência nunca olha · ### Um verificador por presença aprovaria)
             ## Comparação com a rodada anterior
             ## Banco · ## Achados (4 linhas cada) · ## Avisos de limpeza · ## Informativos
             ## O que sobra à mão   (1. S07 · 2. S08 · 3.. uma por ficha sem conferir)
        ▼
 terminal: achados · nota · "por que" · "desde a rodada anterior" · RESULTADO/→ (iguais) · exit igual
 --ficha: igual (lê resultado: e nota:)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/bin/seguranca-app.sh` 1.3.0 | leitor do catálogo com 7 colunas e 2 seções novas; nota explicada; comparação; relatório novo | bash 3.2 + Python 3.9 stdlib embutido |
| `CATALOGO_SEGURANCA.md` | as frases para leigo, o que nunca é olhado, os passos à mão | Markdown lido por máquina |
| `sdd-seguranca` 1.4.0 / `sdd-release` 2.24.2 | textos que explicam o relatório novo | Markdown |
| `tests/test_f36s5_didatico.py` | AT-001 a AT-010 | unittest, servidor local da F36 |

---

## Key Decisions

### Decision 1: As frases para leigo moram em `## Sondas`, e falta de texto para o script

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Context:** o "o que é" de hoje é a regra técnica da sonda; "por que importa" não existe.
**Choice:** duas colunas novas no fim de `## Sondas` (`o que é`, `por que importa`), em português simples, sem `|`.
`ler_catalogo()` exige 7 células; célula vazia ou `—` numa das duas novas ⇒ `ilegivel()` (64, com a linha), como hoje
para célula a menos. O `--ficha` continua tolerante (o `ilegivel()` dele já vira ressalva).
**Rationale:** uma linha por sonda, num lugar; a S13 tem 10 sondas com riscos diferentes.
**Alternatives Rejected:** 1. tabela separada por sonda — dois lugares para a mesma sonda e mais uma conferência de
cobertura · 2. campo na ficha — quebra os 13 campos e não distingue as sondas da S13.
**Consequences:** a tabela fica larga; outra implementação das regras precisa ler 7 colunas (A-001: nenhuma no repo).

### Decision 2: Duas seções novas no catálogo: limites e passos à mão

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Context:** os 2 passos à mão estão escritos no script; o que a conferência nunca olha não está em lugar nenhum.
**Choice:** `## Limites da conferência` (linhas `- …`, todas copiadas para o relatório) e `## Passos à mão`, tabela
`| ficha | passo | o que você deve ver |`. Obrigatórias: a seção de limites com pelo menos 1 linha, as linhas de S07 e
S08, e uma linha para cada ficha citada em `## Sondas` (hoje S01, S03, S04, S08, S11, S13, S14, S15, S23, S24). Falta
qualquer uma ⇒ 64. Os passos dizem o que fazer no navegador ou no painel, sem comando de terminal.
**Rationale:** "o texto vem do catálogo" passa a valer para todo o relatório; o starter (sem script) também ganha os
passos, já que leva o catálogo inteiro.
**Alternatives Rejected:** usar o `confira` da ficha como passo — vários falam de código ou de terminal e não dizem o
que a pessoa deve ver.
**Consequences:** 12 linhas novas de texto para manter junto das fichas.

### Decision 3: A nota fica igual e ganha o porquê

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Context:** a escada é publicada e testada; o aluno não vê qual degrau casou.
**Choice:** `nota()` passa a devolver `(letra, motivo)`, com a mesma ordem de degraus; o motivo nomeia o degrau
("2 achados de gravidade média") e as sondas que contaram, em ordem. Linha nova logo abaixo de `nota:`:
`por que esta nota: C — 2 achados de gravidade média: A13-csp, A13-hsts`. Rodada parcial: acrescenta
` · vale só para o que foi conferido (rodada parcial: veja o verde enganoso)`. A+ diz `nenhum achado nem limpeza`.
**Rationale:** nenhuma nota muda (AT-004 fixa as de hoje); o `--ficha` continua lendo `nota:`.
**Alternatives Rejected:** rebaixar a nota na parcial — inventa risco não medido.
**Consequences:** a escada continua impressa abaixo, para quem quiser a regra inteira.

### Decision 4: Verde enganoso no topo, nos dois sentidos

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Context:** `## Verde enganoso` hoje só lista o que um verificador por presença aprovaria; o "não conferido" vem no
fim.
**Choice:** `## Verde enganoso` logo depois do cabeçalho, com 3 partes: `### Não conferido nesta rodada` (as linhas de
hoje do `## Não conferido`, ou `- Nada ficou sem conferir: todas as sondas tiveram resposta.`), `### O que esta conferência nunca olha`
(as linhas do catálogo) e, só se houver, `### Um verificador por presença aprovaria` (as linhas de hoje,
`- Axx: …; aqui é achado.`). A seção `## Não conferido` do fim deixa de existir (o título novo contém o texto
`## Não conferido`, então quem procura por ele ainda acha a parte certa).
**Rationale:** o aluno lê o limite antes de comemorar a nota.
**Alternatives Rejected:** só na rodada sem achado — com achado, o "não conferido" importa igual (um achado a mais
pode estar escondido).
**Consequences:** o relatório fica umas 10 linhas maior em toda rodada.

### Decision 5: A rodada anterior é o relatório mais recente da mesma linha `url:`, lido como dado não confiável

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Context:** cada rodada regrava o relatório; não há histórico.
**Choice:** antes de gravar, `anterior()` lê no máximo 200 arquivos: primeiro o destino desta rodada e o
`APP_PUBLICADO.anterior.md` ao lado dele (só se estiverem dentro do projeto: nenhum atalho do arquivo até a raiz; um
`--saida` fora do projeto nunca vale como anterior), depois os `APP_PUBLICADO.md` e `APP_PUBLICADO.anterior.md` de
`sdd/reports/evidence/*/`, do mais novo para o mais velho pelo relógio do arquivo (o teto nunca corta o recente). Rodada
sem nota (INCONCLUSIVO, ERRO DE USO, DESLIGADA) que vai regravar um relatório com nota copia-o antes para
`APP_PUBLICADO.anterior.md` (`guarda_anterior()`). Pula atalho (arquivo ou pasta), arquivo acima de 256 KiB e
ilegível. Aceita só quem tem `resultado:` em `SEM ACHADO`, `ACHADOS` ou `CHAVE EXPOSTA`, `data:` na forma
`AAAA-MM-DDTHH:MM:SSZ` e não mais que 5 minutos no futuro, commit `[0-9A-Za-z]{1,12}` ou `-`, e a mesma linha `url: <valor escrito> · requisições` (comparada
pelo trecho entre `url: ` e ` · requisições`, sem diferença de maiúsculas). Fica o de `data:` maior. Dele saem só: a data, o commit e os ids que casam
`A\d\d-[a-z0-9-]+` **e** existem em `SONDAS`. Formato novo: a linha
`conferencia: v1 · achados=… · limpeza=… · sem-conferir=…` (listas separadas por vírgula, `-` para vazia, `*` em
sem-conferir = qualquer uma). Formato antigo (sem a linha): os ids dos títulos `### Snn · Axx — ` como achados, e
"sem-conferir" desconhecido.
**Rationale:** sem estado novo; a S6 só precisa gravar o relatório numa pasta do mesmo padrão. Só ids e datas
validados chegam ao relatório novo (S17, S12).
**Alternatives Rejected:** `HISTORICO.tsv` — mais um arquivo que cresce e diverge; `--anterior` — ninguém pede.
**Consequences:** a escolha depende do relógio de quem rodou cada relatório (data UTC escrita pelo script).

### Decision 6: Comparação por sonda, honesta sobre o que não foi conferido

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Context:** sumir do relatório não é o mesmo que ser resolvido.
**Choice:** universo = achados e limpezas das duas rodadas (informativo fica de fora: não muda a nota).
`sem_conferir()` da rodada atual: os ids de `NAO_CONFERIDO` (o 1º pedaço da entrada) e de `BANCO_NC`; `reserva`,
`fora` ou `cortados` ⇒ também `A11-js` e `A15-map`; `banco_teto` ⇒ `A01-tabela`, `A03-funcao`, `A04-bucket`,
`A08-cadastro`; `sem_orcamento` ⇒ `*`. Para cada sonda: nas duas ⇒ **continua**; só na atual ⇒ **novo**, salvo se a
anterior não a conferiu (`*` ou id em sem-conferir) ⇒ **sem comparação**; só na anterior ⇒ **resolvido**, salvo se a
atual não a conferiu ⇒ **sem comparação**. Anterior no formato antigo: o universo fica só nos achados (as limpezas dos dois lados saem) e o "novo" vem com a ressalva
`- A rodada anterior é de uma versão que não registrava o que ficou sem conferir; um "novo" pode ser só algo que ela não conferiu.`
Linha de cada sonda: `- **resolvido** · S13 · A13-hsts — Cabeçalhos de segurança ausentes`. Terminal:
`desde a rodada anterior (<data>): N novo(s) · N resolvido(s) · N continua · N sem comparação`, ou
`primeira rodada para este endereço: nada para comparar`.
**Rationale:** "resolvido" só quando houve conferência agora.
**Alternatives Rejected:** comparar pelo valor lido — muda sem mudar o risco e pode carregar texto do app.
**Consequences:** rodadas com teto atingido nunca mostram "resolvido" (honesto, mas menos útil).

### Decision 7: Achado em 4 linhas, passos à mão numerados

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Choice:** cada achado:
`- **O que é:** <o que é da sonda> Neste app: <lido>.` · `- **Por que importa:** <por que importa>` ·
`- **Como confirmar:** <confira da ficha>` · `- **O que fazer:** <evitar da ficha>`. `## O que sobra à mão`:
`1. **S07 — <falha>:** <passo> Você deve ver: <o que ver>`, depois S08, depois uma por ficha com sonda sem conferir
(ordem do id, sem repetir S07/S08); com `*`, todas as fichas de `## Sondas`. O texto do catálogo passa pelo
`limpar_md()` (sem controle nem `|`), como o resto.
**Rationale:** a ordem que o roadmap pede; nenhum texto de passo no código.
**Consequences:** os testes da F36 que fixam os rótulos antigos são atualizados (AT-001 diz que eles não sobram).

### Decision 8: Contratos que ficam, versões e textos

| **Status** | Accepted | · | **Date** | 2026-12-02 |

**Choice:** saídas, a palavra do `RESULTADO:` (a seta `→` das saídas 0 e 1 passa a citar "como confirmar" e "o que fazer", os rótulos novos), linhas `resultado:`/`nota:`, cabeçalho das rodadas INCONCLUSIVO e ERRO DE USO,
`--ficha`, `--fichas`, teto e métodos iguais. Versões: `seguranca-app.sh` 1.3.0, `sdd-seguranca` 1.4.0 (SKILL,
`manifest.json`, `evals/cases.json`), `sdd-release` 2.24.2 (SKILL e `references/MODO_INICIANTE.md`, LM-053). A troca
do starter da `sdd-seguranca` acompanha o texto novo dos passos 2 e 3 (LM-035). Antes do gate: `grep -rnF` de
`1.3.0` (segurança) e `2.24.1` em `tests/` (LM-061).
**Consequences:** cerca de 10 testes de versão mudam de número.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` | Modify | 2 colunas em `## Sondas`, `## Limites da conferência`, `## Passos à mão` | — |
| 2 | `sdd/bin/seguranca-app.sh` | Modify | leitor, nota explicada, comparação, relatório novo; 1.3.0 | 1 |
| 3 | `.agents/skills/sdd-seguranca/SKILL.md` | Modify | modo app publicado, passos 2 e 3; 1.4.0 | 2 |
| 4 | `.agents/skills/sdd-seguranca/references/como-falar.md` | Modify | "verde enganoso", "rodada anterior", "sem comparação" | 3 |
| 5 | `.agents/skills/sdd-seguranca/manifest.json` | Modify | versão | 3 |
| 6 | `.agents/skills/sdd-seguranca/evals/cases.json` | Modify | caso do app publicado com as 4 linhas novas | 3 |
| 7 | `scripts/starter/trocas/sdd-seguranca.md` | Modify | o "antes" acompanha o texto novo | 3 |
| 8 | `.agents/skills/sdd-release/references/seguranca.md` | Modify | o relatório novo no item 10 | 2 |
| 9 | `.agents/skills/sdd-release/SKILL.md` | Modify | 2.24.2 | 8 |
| 10 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | linha de versão (LM-053) | 9 |
| 11 | `docs/security.md` | Modify | o relatório novo (EN) | 2 |
| 12 | `docs/pt-BR/security.md` | Modify | o relatório novo (PT) | 2 |
| 13 | `tests/test_f36_seguranca_app.py` | Modify | rótulos novos no AT-001 da F36 | 2 |
| 14 | `tests/test_f36s5_didatico.py` | Create | AT-001 a AT-010 | 1, 2, 3, 8 |
| 15 | `MANIFEST.txt` | Modify | o teste novo | 14 |

**Total Files:** 15

Testes de versão que fixam `1.3.0`/`2.24.1` mudam junto (achados pelo `grep -rnF` da Decision 8; não listados um a um).

---

## Landmines aplicáveis

Varredura rodada em 2026-12-02 (`seguranca-app`, `catálogo`, `relatório`, `Python`, `Windows`, `HOME`, `versão`,
`MANIFEST`, `evals`, `starter`, `symlink`, `bash 3.2`): 9 aplicáveis.

| LM | Veredito |
|---|---|
| LM-069 | ✔ tratado: nada novo sai do app para o relatório; da rodada anterior só saem ids, data e commit validados por expressão (Decision 5) |
| LM-015 | ✔ tratado: a saída do script já é reconfigurada no início; os textos novos têm acento e passam pelo mesmo caminho |
| LM-058 | ✔ tratado: `test -f tests/test_f36s5_didatico.py` no gate antes do discover |
| LM-061 | ✔ tratado: `grep -rnF` das versões antigas em `tests/` antes do gate (Decision 8) |
| LM-037 | ✔ tratado: manifest item 15, no mesmo commit do teste |
| LM-054 | ✔ tratado: nenhum texto novo com forma de chave; segredo de teste montado em tempo de execução (fixtures da F36) |
| LM-035 / LM-053 | ✔ tratado: troca do starter (item 7) e `MODO_INICIANTE.md` (item 10); `test_gerar_starter.py` antes do gate |
| LM-048 | N.A.: a feature não copia log de evidência entre branches |

---

## Contrato de aceite

Cada AT tem um método `test_at0NN_*` em `tests/test_f36s5_didatico.py`. O Verify Gate é o do DEFINE.

---

## Agent Assignment Rationale

Build nesta sessão, modo direto: um bloco de um script, um catálogo e textos; nada que pague um subagente.

---

## Code Patterns

### Pattern 1: Leitura de `## Sondas` com 7 células

```python
if len(cel) != 7:
    ilegivel(caminho, n, "linha de ## Sondas com %d células (são 7)" % len(cel))
for i, nome in ((5, "o que é"), (6, "por que importa")):
    if cel[i] in ("", "—", "-"):
        ilegivel(caminho, n, "a sonda %s está sem o texto \"%s\"" % (cel[0], nome))
sondas.append({..., "oque": cel[5], "importa": cel[6]})
```

### Pattern 2: Só ids conhecidos saem do relatório anterior

```python
ID = re.compile(r"^A\d\d-[a-z0-9-]+$")
def ids(lista):
    if lista.strip() == "*":
        return "*"
    return {x for x in (p.strip() for p in lista.split(",")) if ID.match(x) and x in SONDAS}
```

### Pattern 3: Par de rodadas no teste

```python
p = self.projeto(...)                          # um projeto temporário, um destino
self.trocar_caso(s, "origem"); r1 = self.confere(p)
self.trocar_caso(s, "correto"); r2 = self.confere(p)   # o relatório da 1ª é a "anterior" da 2ª
self.assertIn("- **resolvido** · S13 · A13-hsts", r2.rel)
```

---

## Data Flow

1. `ler_catalogo()` lê fichas, sondas (7 células), limites e passos; falta ⇒ 64 antes de qualquer pedido.
2. `conferir()` igual a hoje.
3. `nota()`, `sem_conferir()`, `anterior()` e `comparar()` sem rede.
4. O relatório é montado e gravado; o terminal mostra as linhas novas antes do `RESULTADO:`.

---

## Integration Points

| Ponto | Contrato |
|---|---|
| `sdd-release` item 10 e item 14 | mesmas saídas; `--ficha` igual |
| starter | leva o catálogo inteiro (com as seções novas); a troca da SKILL acompanha |
| S6 (futura) | grava `APP_PUBLICADO.md` em `sdd/reports/evidence/<pasta>/` e herda a comparação |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| comportamento | AT-001 a AT-009, por subprocesso contra o servidor local da F36 | unittest | cada AT vermelho no 1.2.1 |
| catálogo adulterado | AT-002, cópia do catálogo numa pasta temporária | unittest | 64 sem nenhum pedido |
| relatório anterior adulterado | AT-007, arquivo escrito pelo teste | unittest | nada além de ids, data e commit validados |
| texto | AT-010 | unittest | SKILL, referência, glossário, versões, pacote |
| regressão | a suíte da F36, S3 e S4 | unittest | verde |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-002 | `sdd/bin/seguranca-app.sh` | `if cel[i] in ("", "—", "-"):` | `if False:` | `test_at002` (sonda sem texto não para) |
| AT-006 | `sdd/bin/seguranca-app.sh` | `if sid in nc_atual or nc_atual == "*":` | `if False:` | `test_at006` (sonda sem resposta vira "resolvido") |
| AT-007 | `sdd/bin/seguranca-app.sh` | `if ID_SONDA.match(x) and x in SONDAS` | `if x` | `test_at007` (id inventado chega ao relatório) |
| AT-005 | `sdd/bin/seguranca-app.sh` | `if not sem_atalho(arq) or not os.path.isfile(arq):` | `if not os.path.isfile(arq):` | `test_at007` (relatório por atalho é lido) |
| AT-004 | `sdd/bin/seguranca-app.sh` | `" · vale só para o que foi conferido` | `" · ` | `test_at004` (parcial sem o aviso) |

---

## Error Handling

| Error Type | Handling | Retry? |
|------------|----------|--------|
| catálogo sem texto novo | 64 com a linha (AT-002) | No |
| relatório anterior ilegível, grande, atalho ou adulterado | ignorado em silêncio (só o que casa entra) | No |
| nenhum anterior válido | "primeira rodada para este endereço" | No |
| erro inesperado na comparação | a seção diz "comparação não feita (erro interno)"; nota e saída iguais | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma opção nova (a S5 não tem slot nem flag) |

---

## Segurança

1. **Onde mora cada segredo:** a feature não guarda segredo; o valor lido do app continua passando por
   `escrever_valor()` (máscara de chave e de query); a comparação usa só ids.
2. **Quem vê e quem muda cada tabela:** N.A., não há banco.
3. **Credencial de cada agente ou integração:** N.A.; nenhuma rede nova.
4. **Cabeçalhos e CORS do host:** N.A., não há servidor.
5. **Itens aplicados no Define:** S17 — o relatório anterior é tratado como log que outra pessoa pode ter forjado: lido
   linha a linha, só ids que casam `A\d\d-[a-z0-9-]+` e existem no catálogo, data e commit por expressão inteira; o
   resto nunca é copiado. S12 — nenhum HTML, link ou texto livre do relatório anterior vai para o relatório novo, que o
   GitHub mostra como página.

---

## Desempenho

N.A. — sem banco. Leitura dos relatórios anteriores limitada a 200 arquivos de até 256 KiB.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | nenhum log novo; o relatório e o terminal |
| Metrics | N.A. |

---

## Advisor Ledger

| Rodada | Nota | Veredito | Onde |
|---|---|---|---|
| D1 | R1@claude (MED) rodada INCONCLUSIVO/ERRO apaga a referência | APLICADA | Decision 5: `guarda_anterior()` copia o relatório com nota para `APP_PUBLICADO.anterior.md`; AT-006 |
| D1 | R2@claude (MED) data no futuro fixa o anterior | APLICADA | Decision 5: data até 5 min no futuro; AT-007 |
| D1 | R3@claude (MED) teto alfabético corta o recente | APLICADA | Decision 5: os desta rodada primeiro, depois por relógio do arquivo; AT-005 |
| D1 | R4@claude (LOW) formato antigo com limpezas vira "novo" | APLICADA | Decision 6: universo só nos achados; AT-006 |
| D1 | R5@claude (LOW) texto do caso vazio diverge | APLICADA | Decision 4 alinhada ao AT-003 |
| D1 | R6@claude (LOW) `$P` sem aspas no gate | APLICADA | DEFINE 1.1, Verify Gate |
| D1 | N1 (MED, auditor) `url:` comparada com maiúsculas | APLICADA | Decision 5: comparação sem diferença de maiúsculas; AT-005 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-02 | design-agent | rodadas 1 e 2 do código: sem atalho até a raiz; `--saida` fora do projeto não vale como anterior; seta das saídas 0 e 1 |
| 1.1 | 2026-12-02 | design-agent | revisão D1 (codex sem achados; claude 6; auditor 1 novo): 7 aplicadas |
| 1.0 | 2026-12-02 | design-agent | 8 decisões, 15 arquivos; A-001 e A-002 conferidas |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F36S5_SEGURANCA_APP_DIDATICO.md`
