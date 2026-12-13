# BUILD REPORT: SEGURANCA_PLATAFORMA, a skill sdd-seguranca-plataforma no SDD Open (F63)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SEGURANCA_PLATAFORMA (F63) |
| **Date** | 2026-12-13 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_SEGURANCA_PLATAFORMA.md](../features/DEFINE_SEGURANCA_PLATAFORMA.md) |
| **DESIGN** | [DESIGN_SEGURANCA_PLATAFORMA.md](../features/DESIGN_SEGURANCA_PLATAFORMA.md) |
| **Status** | Complete |

---

## Summary

A skill `seguranca-plataforma` da RDD entra no Open como `sdd-seguranca-plataforma`, num porte fiel em Node. Ela dá a
nota de segurança da Vercel e da Cloudflare só lendo a conta: lista fechada de comandos e só GET. As 165 provas da
fonte foram reescritas sobre dado fictício (`time-exemplo` e `escritorio-modelo.example`), mais 34 novas (13 do Build e
21 dos consertos da revisão externa), num total de 199, e a ponte Python as liga ao Verify Gate. A release ganha a linha "Nota da plataforma" em `## Falta`
(`sdd/bin/seguranca-plataforma-ficha.py`, sem rede). O `checar.sh` avisa quando falta Node ≥ 20. O pacote passa a ter
27 skills.

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 20/20 (File Manifest do DESIGN) |
| **Files Created** | 92 (19 da skill, 73 das provas e fixtures) + ficha + ponte |
| **Tests Passing** | 35/35 na ponte (1 pulado sem `PUBLISH_GATE_EXTRA_PATTERNS`; verde com ela) · 199/199 em Node |
| **Agents Used** | 1 subagente (porte das provas em Node) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| fixtures e testes novos | LM-012 | ✔ tratado | nenhuma sequência de 11 dígitos; a regra de higiene do AT-006 e o publish-gate conferem; os casos da regra montados por partes |
| MANIFEST | LM-037 | ✔ tratado | 90 entradas no mesmo commit; `publish-gate` verde sobre `montar-pacote.sh` do HEAD, nos modos `ci` e `port` |
| isca de token | LM-054 | ✔ tratado | `TOKEN_ISCA` montado por partes nos `.mjs`; o teste confere |
| versões das 3 skills | LM-061 | ✔ tratado | `grep` das versões antigas: 13 testes e o `references/MODO_INICIANTE.md` da release (este só apareceu na suíte inteira) |
| subprocess no teste | LM-014 | ✔ tratado | todo `subprocess` com `encoding="utf-8", errors="replace"` |
| PATH sem node | LM-034, LM-042 | ✔ tratado | `path_restrito` e `WINDOWS` de `tests/apoio.py` |
| `sdd-release` | LM-038 | ✔ tratado | 492 linhas antes e depois; o detalhe foi para `references/seguranca.md` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Testes e evidência
sup: `MODO_INICIANTE.md` `versão da skill` `gerar-starter`
regra: A versão de uma skill também mora na linha de identificação dos modos em `references/` (o gerador do starter exige a mesma linha). **Do instead:** ao subir a versão, `grep -rn 'v<antiga> ·' .agents/skills/<skill>/` e troque em todos os arquivos, não só no SKILL.md.
evidencia: sdd/reports/BUILD_REPORT_SEGURANCA_PLATAFORMA.md (a suíte inteira deu 41 falhas do gerador por essa linha)
ficha: —
mordeu_antes: LM-061
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 20 itens no manifest; o porte das provas é independente do resto |
| Recomendação | default, com 1 subagente para o porte das provas em Node |
| Decisão do usuário | pipeline autônomo até a Release (Roberto, 2026-12-13) |
| Refatorar | ligado; nada a refatorar |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `tests/test_f63_seguranca_plataforma.py` (higiene) | IPs que não são públicos (`::1`, `10.0.0.1`) são aceitos, além das faixas de documentação | desvio aprovado | as provas de token portadas usam loopback e rede privada de propósito; esses IPs não identificam ninguém |
| 2 | idem | no `.mjs`, host só conta dentro de texto entre aspas | desvio aprovado | `relatorio.app` é acesso a propriedade |
| 3 | idem (lista privada) | sem `.git` (pacote extraído), a prova usa `grep -r` em vez de `git grep` | desvio aprovado | a cópia da evidência não tem `.git` |
| 4 | `catalogo-vercel.json` | "vira porta aberta" → "vira uma entrada sem tranca" | desvio aprovado | o termo é vetado pelo `test_seguranca_catalogo` (decisão da F18) |
| 5 | SKILL, `checar.sh`, ponte, DEFINE (AT-009), DESIGN, guia, READMEs, AGENTS | Node ≥ 18 → Node ≥ 20 | decidi sozinho | o 18 saiu de suporte, o `parseArgs` pede 18.3 e o `--test-reporter` 18.15; com 20 o requisito declarado e o que o código usa coincidem (revisão, rodada 2) |
| 6 | `diagnostico.mjs` | a pasta do relatório ganha um `.gitignore` próprio, criado só se não existir | decidi sozinho | o relatório da conta não pode ir para o git por engano (revisão, rodada 1) |
| 7 | catálogos e `token-cloudflare.md` | sem o relato do incidente, o caso real do token, o caminho do repositório privado e as referências internas nos campos `fonte` | decidi sozinho | dado da conta da RDD não entra no Open (regra da frente; revisão, rodada 1) |
| 8 | `regras.mjs`, `leitura.mjs`, `relatorio.mjs`, `executor.mjs` | o código deixa de ser cópia byte a byte: CF-06 (site sem proxy, A ou CNAME), CF-14 (só regra pelo caminho, sem condição a mais nem negação, wp-config e .env os dois), CF-16 (só aplicativo self-hosted), CF-22 (ordem que não derruba o site), CF-21 (frame-ancestors sem curinga), IPv6 conferido por `net.isIPv6`, token fora do processo da Vercel CLI, valor de segredo nos nomes mascarado | decidi sozinho | defeitos achados pela revisão externa; a cópia da RDD tem os mesmos e será apagada |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `.agents/skills/sdd-seguranca-plataforma/` (19 arquivos) | — | (direct) | ✅ | código e catálogos da RDD como base, com a ressalva do AC-08 e os itens 4 a 8 do drift |
| `tests/seguranca_plataforma/` (27 `.mjs` + 46 fixtures) | — | @subagente | ✅ | 199 provas (`at023` a `at026`: consertos da revisão) |
| `tests/test_f63_seguranca_plataforma.py` | — | (direct) | ✅ | ponte e ATs 001 a 010 |
| `sdd/bin/seguranca-plataforma-ficha.py` | 146 | (direct) | ✅ | Decision 4 |

---

## Verification Results

lint: slot vazio (o repositório do Open não tem `sdd/config.yaml`; os lints próprios rodam pela suíte)
tipos: slot vazio

- `skill-lint.py --conversa` ✅ · `check-versions.py` ✅ (27 skills) · `seguranca-varredura.sh` NADA ACHADO ·
  `docs-varredura.sh` VERDE · `seguranca-skill.py` na skill nova: OLHE ANTES (1 achado K3: o texto manda instalar a
  Vercel CLI com `npm install -g`; aceito, é instrução para a pessoa, e a regra pede 0 ou 1)
- publish-gate sobre o pacote do HEAD: ✅ `ci` e ✅ `port`, com a lista privada de 110 padrões fora do repositório
- Suíte inteira (4064 testes): 64 falhas na 1ª rodada, todas de 4 causas desta frente (versão no `MODO_INICIANTE.md`,
  contagem do `decisoes-lint`, bloco UTF-8 do `__main__` da ficha, termo vetado no catálogo) e mais 2 literais dos
  casos da regra de higiene. Depois de corrigir, as 18 suítes que tinham falhado passaram todas.

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH); para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH); para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** N.A.: o repositório do Open não tem `layers:`
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada: o repositório do Open não tem `layers:` no config; a avaliação independente é a revisão adversarial)

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | skill, lints, MANIFEST, 27 skills, READMEs, guia, `sync --check` | `evidence/SEGURANCA_PLATAFORMA/AT-001.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-001.log` |
| AT-002 | gabarito da Vercel nos 3 projetos | `evidence/SEGURANCA_PLATAFORMA/AT-002.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-002.log` · `AT-002.sabotagem.log` |
| AT-003 | gabarito da Cloudflare, sozinha e combinada | `evidence/SEGURANCA_PLATAFORMA/AT-003.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-003.log` |
| AT-004 | comportamentos provados na RDD, sobre dado fictício | `evidence/SEGURANCA_PLATAFORMA/AT-004.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-004.log` |
| AT-005 | token com escrita ⇒ 4; token só pela variável; segredo mascarado ou saída 1 | `evidence/SEGURANCA_PLATAFORMA/AT-005.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-005.log` · `AT-005.sabotagem.log` |
| AT-006 | higiene das fixtures e lista privada | `evidence/SEGURANCA_PLATAFORMA/AT-006.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-006.log` |
| AT-007 | linha da ficha: nota, vencida, nunca medida, sem sinal | `evidence/SEGURANCA_PLATAFORMA/AT-007.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-007.log` · `AT-007.sabotagem.log` |
| AT-008 | relatório ilegível ⇒ linha e 0; chamada errada ⇒ 64 | `evidence/SEGURANCA_PLATAFORMA/AT-008.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-008.log` |
| AT-009 | sem Node: pula com a conta; checar avisa só com a skill | `evidence/SEGURANCA_PLATAFORMA/AT-009.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-009.log` |
| AT-010 | ponteiro, ressalva do AC-08, auditor 0/1, suítes passando | `evidence/SEGURANCA_PLATAFORMA/AT-010.antes.log` (vermelho) | true | `evidence/SEGURANCA_PLATAFORMA/AT-010.log` |

Os logs saem do `evidence/SEGURANCA_PLATAFORMA/evidencia.sh`: "antes" numa cópia de `0bf7fe5` (o DESIGN, sem código)
só com a ponte final (provas em Node e fixtures também são produto do Build), "depois" numa cópia do commit da frente; a lista privada é passada por `PUBLISH_GATE_EXTRA_PATTERNS`.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SEGURANCA_PLATAFORMA/verify_gate.log`

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-13 · `sdd/bin/adversarial-review.sh --feature SEGURANCA_PLATAFORMA`
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SEGURANCA_PLATAFORMA.md`

| Rodada | Achados (graves) | Decisão | Custo |
|---|---|---|---|
| D1 (DESIGN) | 6 (0) | 6 aplicados | US$ 0,58 |
| 1 | 17 (5) | 16 aplicados, 1 rebatido para a S6 | US$ 6,76 |
| 2 | 9 (4) | 9 aplicados | US$ 2,46 |
| 3 | 7 (3) | 6 aplicados, 1 rebatido para a S6 (o mesmo caso) | US$ 5,50 |
| 4 (acima do teto, autorizada pelo Roberto) | 5 (3) | 5 aplicados | US$ 2,43 |

**Não revisado de fora:** os 5 consertos da rodada 4 (commit eec6ff1). Cada um tem prova que falha no código anterior,
mas nenhuma revisão externa viu essa versão. O Roberto decidiu publicar com este registro (D4, 13/12). A 1ª tarefa da S6
é uma revisão das regras da Cloudflare.

---

## Segurança

Nenhum item recusado ou adiado no passo de segurança do Define: S11, S18 e S20 foram aplicados. Na governança, o
registro do uso do token foi recusado, com o motivo no DEFINE.

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| provas em Node | ≤ 60 s no Mac (DESIGN, Decision 2) | ~2 s | ✅ |

---

## Final Status

### Overall: ✅ COMPLETE

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified, todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `/sdd-release SEGURANCA_PLATAFORMA`: publica a skill nova e a linha da plataforma na ficha
