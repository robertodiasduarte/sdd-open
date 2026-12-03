# DESIGN: F39 — Consertos do auditor de skills e da conferência do app

> Como fechar os defeitos 1, 2, 3, 4 e 6 no código e o 5 no texto, sem mudar o que a F36S4 e a F36S5 já garantem.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F39_CONSERTOS_SEGURANCA |
| **Date** | 2026-12-03 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F39_CONSERTOS_SEGURANCA.md](./DEFINE_F39_CONSERTOS_SEGURANCA.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
seguranca-skill.py
  ler_skill(raiz)
    os.walk(onerror=…) ───────────► pasta não listada ⇒ K0-pasta (AT-002)
    para cada arquivo
      lstat falha ────────────────► K0-ilegivel (AT-002, pasta sem permissão de busca)
      UTF-8 válido ───────────────► examinar_texto (como hoje)
      não UTF-8
        assinatura de mídia ──────► conta como visto + regras visíveis (AT-001, arquivo duplo)
        extensão de mídia, sem ───► K0-midia + regras visíveis (AT-001)
        outro ────────────────────► K0-binario + regras visíveis (AT-001)
  pendentes()
    1º nível de cada pasta dos agentes ─► achar_skills(realpath) (AT-003)
    registro: último veredito por impressão
      ausente ⇒ "pendente: … (nova|alterada)"
      2       ⇒ "reprovada: … (conferida e reprovada)" (AT-004)
checar.sh  ── item 9: linha ⚠️ de pendentes (como hoje) + linha ⚠️ de reprovadas (AT-004)
seguranca-app.sh
  ler_anterior ── chave_url(): esquema e host em minúsculas, o resto exato (AT-005)
  comparar     ── sem mudança (AT-006); textos PT/EN/skill/starter alinhados
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `ler_skill` | leitura da skill com cada parte não lida dita | Python 3.9 stdlib |
| `pendentes` / `ler_registro` | aviso das instaladas sem conferência ou reprovadas | Python 3.9 stdlib |
| item 9 do `checar.sh` | a linha ⚠️ da `sdd-checar-ambiente` | bash 3.2 |
| `ler_anterior` | escolha do relatório anterior | Python embutido no `seguranca-app.sh` |

---

## Key Decisions

### Decision 1: Mídia é mídia pela assinatura de qualquer formato de mídia

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-03 |

**Context:** hoje, arquivo com extensão de mídia que não decodifica em UTF-8 conta como visto sem análise (defeito 1).

**Choice:** uma tabela `ASSINATURAS_MIDIA` (PNG, JPEG, GIF, WEBP, ICO, BMP, PDF, WOFF, WOFF2, TTF, OTF, MP3, MP4, WAV) e
`eh_midia(dado)`: vale a assinatura de **qualquer** formato da tabela, não só o da extensão. Só arquivo com extensão de
mídia **e** assinatura conta como visto sem K0. Extensão de mídia sem assinatura ⇒ achado novo `K0-midia` (olhe antes).

**Rationale:** imagem salva com a extensão de outro formato (JPEG com `.png`) é comum em skill honesta; exigir a do
formato exato daria K0 a ela sem ganho de segurança (as duas são mídia de verdade).

**Alternatives Rejected:**
1. Assinatura do formato da extensão — rejeitada: falso positivo em imagem mal nomeada.
2. Só a assinatura de executável (hoje) — é o defeito.

**Consequences:** um formato de mídia fora da tabela (por exemplo `.avif`) não está em `EXT_MIDIA` e já vira K0-binario,
como hoje.

---

### Decision 2: Todo arquivo que não é UTF-8 passa pelas regras visíveis

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-03 |

**Context:** um script com um byte inválido vira K0 (olhe antes) e não é lido: o "não instale" de K1+K2 nunca aparece;
e um arquivo pode ser imagem válida e script ao mesmo tempo (assinatura no começo, texto depois).

**Choice:** `dado.decode("utf-8", "replace")` e só as regras visíveis (`aplicar_regras`, K1 a K4 visíveis), pela função
nova `examinar_regras(rel, texto, achados, kinds)`, que `examinar_texto` passa a usar. Os canais escondidos (comentário
HTML, caractere invisível, base64) ficam só para texto UTF-8 válido. Vale para mídia com assinatura, mídia sem
assinatura e binário.

**Rationale:** em dado comprimido de 1 MiB, a chance de aparecer por acaso a sequência UTF-8 de um caractere invisível
passa de 20%; o "não instale" falso numa imagem honesta seria pior que o defeito. Já uma regra visível (`curl … -d`,
`cat .env`) é texto ASCII longo, que não aparece por acaso.

**Alternatives Rejected:**
1. `examinar_texto` inteiro no texto tolerante — rejeitada pelo falso positivo acima.
2. Só achado "não conferido" sem leitura — o K1+K2 escondido num arquivo inválido sairia só "olhe antes".

**Consequences:** um K4 escondido dentro de um arquivo não UTF-8 não é achado; o K0 do arquivo já impede o "pode
instalar" (salvo mídia de verdade, cujo interior está fora do escopo).

---

### Decision 3: Pasta não listada e entrada não consultável viram K0

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-03 |

**Context:** `os.walk` sem `onerror` pula a pasta que não lista (defeito 2); medido no Define: numa pasta que lista mas
não deixa consultar (sem permissão de busca), `os.path.isfile` dá falso e o arquivo também some calado.

**Choice:** `os.walk(raiz, followlinks=False, onerror=falhas.append)`; cada falha vira `K0-pasta` com o caminho relativo
(`.` para a raiz), conta em `nao_lidos` e entra na impressão digital como `P\0<rel>\n`. Entrada que não é atalho nem
arquivo: `os.lstat`; se falhar, `K0-ilegivel` (o mesmo de hoje para arquivo que não abre), `nao_lidos` e
`E\0<rel>\n` na impressão.

**Rationale:** o que não foi lido precisa aparecer no relatório e mudar a impressão digital (uma pasta que passa a ser
listável muda o que a skill é).

**Alternatives Rejected:**
1. Listar com `os.listdir` à mão — o `onerror` já dá o caminho (A-001 medido).

**Consequences:** arquivo especial (fila, dispositivo) continua ignorado: não carrega código.

---

### Decision 4: `--pendentes` usa a busca da auditoria e lê o último veredito

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-03 |

**Context:** defeitos 3 e 4.

**Choice:** cada entrada do 1º nível (sem ponto) é resolvida por `realpath` (o atalho do `npx` continua valendo) e passa
por `achar_skills`; o filtro do SDD vale para o nome da skill achada. `ler_registro` devolve `{impressão: último
veredito}`; impressão ausente ⇒ `pendente: <nome> (nova|alterada) <caminho>`; último veredito `2` ⇒
`reprovada: <nome> (conferida e reprovada) <caminho>`. Saída 1 com qualquer uma das duas. O `checar.sh` conta as duas
à parte: a linha de hoje para pendentes e uma linha ⚠️ nova para reprovadas, com o que fazer (tirar a skill, trocar as
chaves).

**Rationale:** a mesma função que a auditoria usa (LM-005: dois leitores do mesmo arquivo, uma função); prefixo
próprio para não misturar "não conferida" com "reprovada" na linha de hoje.

**Alternatives Rejected:**
1. `(reprovada)` dentro da linha `pendente:` — a linha de hoje diria "sem conferência" de uma skill conferida.

**Consequences:** uma skill reprovada e depois conferida de novo com outro veredito sai da lista (vale o mais recente).

---

### Decision 5: Endereço igual com esquema e host sem maiúsculas

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-03 |

**Context:** `ler_anterior` compara a URL inteira em minúsculas (defeito 6); a decisão 5 da F36S5 queria tolerar o host.

**Choice:** `chave_url(u)` separa esquema, usuário e senha (até `@`), host com porta e o resto; esquema e host em
minúsculas, usuário, senha e o resto exatos; sem casar, a URL exata (revisão D1, R2@claude).

**Alternatives Rejected:** 1. `urllib.parse` — refaz a URL e pode mudar o texto escrito; a regex só separa.

**Consequences:** relatório antigo de `/App` deixa de ser o anterior de `/app` (é outra página).

---

### Decision 6: Defeito 5 só no texto; versões

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-03 |

**Choice:** o texto passa a dizer: "sem comparação" quando a rodada que não tem a sonda é a que não a conferiu; achada
antes e conferida inteira agora sem achado é resolvido. Em `docs/pt-BR/security.md`, `docs/security.md`, SKILL e
`como-falar.md` da `sdd-seguranca` e `scripts/starter/trocas/sdd-seguranca.md`. Versões: `seguranca-skill.py` 1.0.1,
`seguranca-app.sh` 1.4.1, `sdd-seguranca` 1.5.1, `sdd-checar-ambiente` 1.10.2 (linha de identificação e exemplos).

**Rationale:** decisão do Roberto no Define; patch, porque nada novo é prometido ao aluno além do conserto.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/bin/seguranca-skill.py` | Modify | Decisions 1 a 4; `VERSAO = "1.0.1"` | (general) | None |
| 2 | `sdd/bin/seguranca-app.sh` | Modify | Decision 5; `VERSAO = "1.4.1"` (1.3.1 antes da v2.39.1) | (general) | None |
| 3 | `.agents/skills/sdd-checar-ambiente/scripts/checar.sh` e `SKILL.md` | Modify | linha de reprovadas; 1.10.2 | (general) | 1 |
| 4 | `.agents/skills/sdd-seguranca/SKILL.md`, `references/como-falar.md`, `references/SKILLS_TERCEIROS.md` | Modify | texto do defeito 5; ids `K0-midia` e `K0-pasta`; 1.4.1 | (general) | 1 |
| 5 | `scripts/starter/trocas/sdd-seguranca.md`, `docs/pt-BR/security.md`, `docs/security.md` | Modify | texto do defeito 5 | (general) | 4 |
| 6 | `tests/test_f39_consertos.py` | Create | AT-001 a AT-007 | (general) | 1, 2, 3, 4, 5 |
| 7 | testes com versão fixada (`test_f36s5_didatico.py` e os que a suíte apontar) | Modify | versões novas | (general) | 1, 2, 3, 4 |

**Total Files:** 7 linhas (13 arquivos)

---

## Landmines aplicáveis

Varredura rodada em 2026-12-03 (`os.walk`, `onerror`, `mídia`, `seguranca-skill`, `seguranca-app`, `checar.sh`,
`starter`, `pendentes`, `chmod`, `maiúscula`) mais as de `## Sempre`:

| LM | Veredito |
|----|----------|
| LM-001 / LM-002 | ✔ tratado — cada teste roda o script com fixture dos dois lados e é registrado vermelho no código de origem |
| LM-005 | ✔ tratado — o conserto do defeito 1 cobre o vizinho (arquivo duplo, binário com regra); o 2 cobre a pasta sem busca; `pendentes` usa `achar_skills` |
| LM-006 | ✔ tratado — os testes novos rodam numa cópia `git archive` antes do gate |
| LM-009 | ✔ tratado — sabotagem só depois do commit, numa cópia |
| LM-014 / LM-015 | ✔ tratado — testes pelo `Sandbox` de `tests/apoio.py`; saída do script já reconfigurada |
| LM-020 | ✔ tratado — segredo de teste em pedaços, endereço `.invalid` |
| LM-035 | ✔ tratado — `sdd-checar-ambiente` e `sdd-seguranca` estão no starter: `test_gerar_starter.py` antes do gate |
| LM-050 | N.A. — nenhum arquivo novo fora do pacote além do teste e dos documentos SDD; o CI roda no checkout |
| LM-053 | N.A. — nenhuma das duas skills está em `scripts/starter/modos.tsv` |

---

## Code Patterns

### Pattern 1: leitura do que não é UTF-8

```python
except UnicodeDecodeError:
    ext = os.path.splitext(p)[1].lower()
    midia = ext in EXT_MIDIA and eh_midia(dado)
    if not midia:
        rid = "K0-midia" if ext in EXT_MIDIA else "K0-binario"
        achados.append(_achado_fixo(rid, rel, 0, "%d bytes" % tam))
        nao_lidos += 1
    else:
        lidos += 1
    examinar_regras(rel, dado.decode("utf-8", "replace"), achados, kinds)
    continue
```

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| unit/integração | AT-001 a AT-006, um `test_at00N_*` por caso, script rodado de verdade em pasta temporária | `unittest` + `tests/apoio.py` | vermelho no código de origem (exceto os de regressão), verde depois |
| regressão | AT-007: suíte inteira, F36S4 e F36S5 incluídas | `unittest discover` | 0 falhas |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|----|---------|--------|-----|---------------------------|
| AT-001 | `sdd/bin/seguranca-skill.py` | `midia = ext in EXT_MIDIA and eh_midia(dado)` | `midia = ext in EXT_MIDIA` | script disfarçado de imagem volta a sair 0 |
| AT-002 | `sdd/bin/seguranca-skill.py` | `onerror=falhas.append` | `onerror=None` | pasta não listada volta a sair 0 |
| AT-003 | `sdd/bin/seguranca-skill.py` | `for s in achar_skills(real):` | `for s in [real]:` | skill aninhada some do `--pendentes` |
| AT-004 | `sdd/bin/seguranca-skill.py` | `elif ver == "2":` | `elif False:` | reprovada some do `--pendentes` |
| AT-005 | `sdd/bin/seguranca-app.sh` | `return m.group(1).lower() + m.group(2)` | `return u.lower()` | `/App` volta a valer como anterior de `/app` |

---

## Error Handling

| Error Type | Handling | Retry? |
|------------|----------|--------|
| pasta não listada | K0-pasta, veredito ≥ 1 | Não |
| entrada não consultável | K0-ilegivel, veredito ≥ 1 | Não |
| registro ilegível | como hoje: tudo pendente | Não |

---

## Segurança

1. Segredos: N.A. — nenhum segredo novo; o registro continua sem trecho.
2. Tabelas: N.A. — sem banco.
3. Credencial de agente: N.A.
4. Cabeçalhos e CORS: N.A. — a sonda do banco fica como está (defeito 7 não comprovado).
5. Itens aplicados no Define: nenhum (S18 já coberto pela F36S4).

## Desempenho

N.A. — sem banco. As regras visíveis num arquivo não UTF-8 de até 1 MiB custam uma passada de regex por regra.

---

## Advisor Ledger

| # | Nota | Veredito | Onde |
|---|------|----------|------|
| D1 R1@claude (MED) | o DESIGN descreve o mecanismo antes do conserto publicado | REBATIDA_EVIDENCIA | os documentos vão a público no mesmo push do conserto |
| D1 R2@claude (LOW) | `chave_url` punha usuário e senha em minúsculas | APLICADA | Decision 5 |
| D1 R3@claude (LOW) | AT-002 como root | REBATIDA_EVIDENCIA | `skipIf(*SOU_ROOT)` na classe do teste |
| D1 R4@claude (LOW) | `$P` sem aspas no gate | REBATIDA_ESCOPO | forma de todos os gates; aspas escapadas ficam literais no `cmd` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-03 | design-agent | Decisions 1 a 6 |
| 1.1 | 2026-12-03 | design-agent | revisão D1 (EXTERNAL_REVIEW_20261203-080116): R2 aplicada na Decision 5 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F39_CONSERTOS_SEGURANCA.md`
