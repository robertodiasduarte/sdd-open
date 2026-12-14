# DESIGN: Segurança da plataforma (Vercel e Cloudflare) no SDD Open (F63)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SEGURANCA_PLATAFORMA |
| **Date** | 2026-12-13 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SEGURANCA_PLATAFORMA.md](./DEFINE_SEGURANCA_PLATAFORMA.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 fonte (repositório privado da RDD, origin/main e7d51dad0)         SDD Open (este repositório, público)
 skills-aluno/seguranca-plataforma/                                 .agents/skills/sdd-seguranca-plataforma/
   SKILL.md ─────────────── reescrita (nome, abertura, público) ──▶   SKILL.md  (+ ## Como falar com o aluno)
   references/*.json ────── cópia + ressalva AC-08 ──────────────▶   references/catalogo-{vercel,cloudflare}.json
   references/*.md ──────── cópia, texto revisto ────────────────▶   references/{como-conduzir,token-cloudflare,como-falar}.md
   scripts/**/*.mjs ─────── cópia fiel (byte a byte, salvo defeito) ▶ scripts/diagnostico.mjs + scripts/lib/**
   agents/openai.yaml ───── NÃO vem (o doctor o toma por skill do starter)
   tests/*.mjs ──────────── reescritos sobre o gabarito fictício ──▶ tests/seguranca_plataforma/*.test.mjs
   tests/fixtures/** ────── NÃO vêm (conta real) ────────────────▶   tests/seguranca_plataforma/fixtures/{time-exemplo,escritorio-modelo}/

 tests/test_f63_seguranca_plataforma.py  ── roda `node --test` (Node ≥ 20) e as provas de higiene, ficha e textos
 sdd/bin/seguranca-plataforma-ficha.py   ── linha "nota da plataforma" para ## Falta (Python 3.9, sem rede)
        ▲
        └── .agents/skills/sdd-release (item da ficha)  ·  sdd-seguranca (ponteiro)  ·  sdd-checar-ambiente (aviso Node)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Skill `sdd-seguranca-plataforma` | diagnóstico só de leitura da Vercel (CLI) e da Cloudflare (API GET), nota 0–10 por plataforma, roteiro e relatório local | Node ≥ 20, ESM `.mjs`, sem dependência npm |
| Provas em Node | comportamento da skill sobre fixtures fictícias | `node --test` |
| Ponte Python | roda as provas em Node pela suíte `unittest`, pula sem Node, confere higiene e textos | Python 3.9 stdlib |
| Linha da ficha | lembra de medir a plataforma na release | Python 3.9 stdlib |

---

## Key Decisions

### Decision 1: Porte fiel do código, provas reescritas

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o código da RDD passou por 9 rodadas de revisão externa e 165 provas; as provas e as fixtures citam a conta real.
**Choice:** os 13 `.mjs` e os 2 catálogos vêm como estão (o caminho `scripts/` e os nomes internos ficam); só mudam o
texto voltado à pessoa (SKILL.md, references `.md`), a ressalva do AC-08 e o que um defeito exigir. As provas são
reescritas sobre o time e a zona fictícios, mantendo a lista de comportamentos (um `at0NN.test.mjs` da RDD vira um ou
mais testes no arquivo correspondente).
**Rationale:** abordagem A do Brainstorm; menos risco de regressão.
**Alternatives Rejected:** 1. reescrever em Python — refaz o código revisado · 2. pacote npm — duas fontes.
**Consequences:** primeiro runtime novo no pacote; ganha-se o código revisado.

### Decision 2: Provas em `tests/seguranca_plataforma/`, chamadas pela suíte Python

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** a suíte do repositório é `python3 -m unittest`; o CI e o gate só rodam isso. `tests/` entra no pacote.
**Choice:** `tests/test_f63_seguranca_plataforma.py` acha um `node` ≥ 20 (`shutil.which` + `node --version`), roda
`node --test --test-reporter=tap tests/seguranca_plataforma/` uma vez por classe (cache no módulo) e cada classe de AT
confere, no TAP, que os testes com o prefixo dela passaram (`ok N - AT-002 …`) e que o número esperado deles rodou.
Sem Node ou com Node < 20, as classes que dependem dele chamam `skipTest` com o motivo e a contagem ("Node ≥ 20
ausente: 87 provas em Node da sdd-seguranca-plataforma puladas", N = soma de `ESPERADO`); as de texto, higiene e ficha rodam sempre.
**Rationale:** um gate só; o Windows e o Mac rodam como sempre; nenhum `package.json`.
**Alternatives Rejected:** 1. passo próprio de `node --test` no CI — o gate local não o veria · 2. provas dentro da
pasta da skill — iriam para o projeto do aluno a cada `init`.
**Consequences:** o resultado em Node chega à suíte em texto TAP; o teste confere contagem, não só o exit.

### Decision 3: Fixtures fictícias com regra pública de higiene e lista privada opcional

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** repositório público; a lista dos nomes reais não pode estar nele.
**Choice:** (a) regra pública na prova de higiene: todo host termina em `.example` (ou é `example.com`), todo IPv4 em
192.0.2.0/24, 198.51.100.0/24 ou 203.0.113.0/24, todo IPv6 em 2001:db8::/32, todo e-mail em `@example.com`, todo id
de time casa `team_EXEMPLO[0-9A-Z]*`, id de zona e de conta só com o prefixo `exemplo`, e toda string com formato de
token (20+ caracteres alfanuméricos com letras e números) só se for a isca, montada na hora a partir de pedaços
(LM-054), nunca escrita inteira; (b) com `PUBLISH_GATE_EXTRA_PATTERNS` legível, a prova roda cada padrão (ERE,
`grep -E -i`) sobre todos os arquivos rastreados (`git ls-files`) e falha citando arquivo e linha, sem imprimir o
trecho casado. A lista privada do Roberto fica em `~/.config/sdd/` (fora do repositório, modo 600).
**Rationale:** a regra pública pega o caso comum em qualquer máquina; a privada pega o nome real que tem cara de fictício.
**Alternatives Rejected:** 1. lista de nomes reais no repositório — é o vazamento · 2. só a lista privada — o CI nunca a teria.
**Consequences:** fixture nova tem de seguir a regra; o CI roda só a parte pública.

### Decision 4: Linha da ficha em Python, só com arquivos locais

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** a release já grava a linha do app publicado (`seguranca-app.sh --ficha`); a linha nova não pode usar rede, token nem Node.
**Choice:** `sdd/bin/seguranca-plataforma-ficha.py [--raiz <pasta>] [--hoje AAAA-MM-DD]` procura, sem seguir link
simbólico, `seguranca-plataforma/relatorio.json` (Vercel) e `seguranca-plataforma/relatorio-cloudflare.json`
(Cloudflare) na raiz e os sinais `.vercel/`, `vercel.json` e qualquer arquivo `wrangler.*` na raiz (glob).
Imprime, por plataforma com sinal ou relatório, uma linha:
`- 🛡️ Nota da plataforma (Vercel): 6,4 em 12/12/2026, refaça até 12/03/2027 — /sdd-seguranca-plataforma`;
`… (Vercel): vencida — medida em 01/06/2026, venceu em 30/08/2026 — /sdd-seguranca-plataforma`;
`… (Cloudflare): nunca medida — /sdd-seguranca-plataforma`;
`… (Vercel): relatório ilegível (seguranca-plataforma/relatorio.json) — rode /sdd-seguranca-plataforma de novo`.
Sem sinal e sem relatório, nada. Exit 0 sempre, salvo argumento errado (64). A data usa `data` e `refazer_ate` do
relatório; a nota, `nota` com vírgula. Relatório "desta skill" = JSON com `itens` (lista), `nota` (número), `data` e `refazer_ate`
(as duas AAAA-MM-DD, datas reais); a Cloudflare tem também `plataforma: "cloudflare"`. Qualquer outra coisa —
campo ausente ou de outro tipo, JSON inválido (`JSONDecodeError`), bytes que não são UTF-8 (`UnicodeDecodeError`),
pasta no lugar do arquivo, erro de leitura (`OSError`) — vira a linha "relatório ilegível", nunca exceção.
**Rationale:** mesmo molde do `seguranca-app.sh --ficha`; não muda gate.
**Alternatives Rejected:** 1. bash — ler JSON em bash 3.2 sem `jq` é frágil · 2. rodar a skill na release — pede token e rede.
**Consequences:** zona só na Cloudflare, sem arquivo no projeto, só aparece depois do 1º relatório.

### Decision 5: Sem `agents/openai.yaml`; SKILL.md com a camada de conversa do Open

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o `doctor` avisa "skills do sdd-starter detectadas" quando acha `agents/openai.yaml` numa `sdd-*`
(bin/sdd-open.sh:1009-1017); o `skill-lint.py --conversa` exige `## Como falar com o aluno`, a linha de versão e
`references/como-falar.md`.
**Choice:** o arquivo não vem. O SKILL.md ganha frontmatter do Open (`name`, `description` ≤ 1024, `compatibility`
com Node ≥ 20 e Vercel CLI, `license: MIT`, `metadata` com `author`, `version: "1.0.0"`, `updated: "2026-12"`,
`source`, `fase: "Seg"`), a linha `sdd-seguranca-plataforma v1.0.0 · dez/2026`, a linha de assinatura e a seção de
conversa com a tabela de etapas (1 Tipo e onde roda · 2 Ler · 3 Nota · 4 Roteiro · 5 Reler). As regras, o
diagnóstico e a nota da SKILL.md de origem ficam, com "aluno contador" trocado por "quem publica o app". O
`references/como-conduzir.md` mantém as frases (C1–C9); `references/como-falar.md` traz o glossário, o Status
preenchido e um exemplo com pergunta (`Sua decisão`, recomendada primeiro, `não sei`).
**Rationale:** passar nos lints do Open sem mudar o que a skill faz.
**Alternatives Rejected:** 1. manter o `openai.yaml` e mudar o doctor — mexe no aviso que protege o aluno do starter.
**Consequences:** o Codex lê a skill pelo frontmatter como as outras 26.

### Decision 6: Contagem 26 → 27 e documentação

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** 4 testes e 2 títulos fixam "26 skills"; o guia do aluno pede `#### <nome>` por skill.
**Choice:** trocar 26 por 27 nesses pontos (os testes que conferem o título também), acrescentar a skill na tabela
dos 2 READMEs e uma seção `#### sdd-seguranca-plataforma` no `docs/pt-BR/guia-do-aluno.md`, dizendo que pede Node ≥ 20
e é para quem já publica. Não entra no `sdd-starter` (scripts/starter/lista.txt fica igual).
**Rationale:** LM-061: número fixo em teste quebra calado.
**Alternatives Rejected:** 1. trocar a contagem por `>= 26` — afrouxa asserção (proibido pelo AT-010).
**Consequences:** —

### Decision 7: Avisos nas outras skills, condensados

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** a `sdd-release` está em 492 de 500 linhas (LM-038).
**Choice:** na `sdd-release`, a frase "e a linha da plataforma (`seguranca-plataforma-ficha.py`)" entra na linha
existente do item da ficha que já cita `seguranca-app.sh --ficha` (nenhuma linha nova no SKILL.md); o detalhe vai
para `references/seguranca.md`, numa subseção "Nota da plataforma". Na `sdd-seguranca`, uma linha na seção de modos:
"configuração da Vercel ou da Cloudflare (firewall, proteção, token, zona) ⇒ skill `sdd-seguranca-plataforma`". Na
`sdd-checar-ambiente`, o `checar.sh` acrescenta, só com `.agents/skills/sdd-seguranca-plataforma/` presente e sem
`node` ≥ 20, um `add_arrumar` "Node ≥ 20 é necessário para a sdd-seguranca-plataforma" (o texto do AT-009) com o conserto
"instale o Node LTS (nodejs.org) e abra o terminal de novo". As 3 skills sobem a versão (patch ou minor).
**Rationale:** avisar sem bloquear e sem estourar o teto.
**Alternatives Rejected:** 1. aviso no Passo 0 da `sdd-new-session` — é a S6.
**Consequences:** testes que fixam a versão dessas 3 skills mudam junto (LM-061).

### Decision 8: Ressalva do AC-08

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** push protection em repositório privado depende do plano do GitHub (Secret Protection pago); em
repositório público é grátis.
**Choice:** no catálogo da Vercel, `ficha.custo` ganha "em repositório privado, secret scanning e push protection
dependem do plano do GitHub (Secret Protection); em repositório público são grátis" e `recomendacao` diz "se o plano
permitir"; no da Cloudflare, a `orientacao` do AC-08 em `fora_da_nota` ganha a mesma frase. `conferido_em` vira
2026-12-13.
**Rationale:** decisão 8 do Brainstorm.
**Alternatives Rejected:** 1. deixar para a S7.
**Consequences:** o item segue essencial; quem não tem o plano responde "sim" pelo MFA e pela varredura que tiver,
ou "não": a ressalva informa, não muda a régua.

---

## Gabarito fictício (calculado à mão — conferir antes do Build)

Régua (`scripts/lib/nota.mjs`): pesos essencial 3, recomendado 2, máximo 1; só itens que valem para o tipo; `nota =
round(pontos × 100 / total) / 10`; com essencial pendente, `min(nota, 5)`. Cobertura = itens válidos fora de ❔ / válidos.

**Time `time-exemplo`, plano `pro`, id `team_EXEMPLO0001`.** Dado do time igual nos 3 projetos: 0 membro sem MFA,
0 token sem validade, Security Review ligado sem achado grave. OWASP pede upgrade (`requiresUpgrade`).

| Item (nível) | app-interno (interno, com respostas) | portal-cliente (cliente) | site-publico (público) |
|---|---|---|---|
| AC-01 (E) | ✅ | ✅ | ✅ |
| PLANO (E) | ✅ pro | ✅ pro | ✅ público |
| VC-09 (E) | ✅ | ✅ | ❌ `NEXT_PUBLIC_API_SECRET`, checagem acusa 1 |
| VC-08 (E) | ✅ | ✅ | ✅ |
| VC-01 (E) | ✅ `all` | ✅ `all_except_custom_domains` | ❌ sem proteção |
| VC-14 (E) | ✅ 2 regras | ✅ 1 regra | ❌ 0 regras |
| VC-15 (E) | ✅ | ✅ | ❌ |
| AC-08 (E, pergunta) | ✅ sim | ❔ | ❔ |
| VC-12 (E, pergunta) | ✅ sim | ❔ | ❔ |
| VC-03 (E) | ✅ | ✅ | ❌ |
| AC-04 (E) | ✅ | ✅ | ✅ |
| VC-22 (E, pergunta) | ✅ sim | ❔ | ❔ |
| VC-10 (R) | ❌ segredo em produção e pré-visualização | ✅ | ✅ |
| VC-18 (R) | ✅ rate limit | ✅ rate limit | ❌ |
| VC-16 (R) | ✅ | ✅ | ➖ não vale |
| VC-05 (R) | ✅ | ✅ | ❌ |
| VC-06 (R) | ✅ | ✅ | ✅ |
| VC-11 (R, pergunta) | ✅ não se aplica | ❔ | ❔ |
| VC-24 (R) | ✅ | ✅ | ✅ |
| VC-17 (R) | 💲 | 💲 | ➖ (público: plano não tem vira não vale) |
| AC-05 (R, pergunta) | ❌ não | ❔ | ❔ |
| AC-06 (R, pergunta) | ❔ não sei | ❔ | ❔ |
| VC-02 (M) | ✅ `all` | ➖ | ➖ |
| VC-07 (M) | ✅ regra nega IP fora de 203.0.113.0/24 | ➖ | ➖ |
| AC-07 (M, pergunta) | ❌ não | ➖ | ➖ |
| **Pontos** | 36 + 12 + 2 = **50 / 59** | 27 + 12 = **39 / 56** | 12 + 6 = **18 / 52** |
| **Nota** | 5000/59 = 84,7 → **8,5** (sem essencial pendente) | 3900/56 = 69,6 → 7,0 → teto → **5,0** | 1800/52 = 34,6 → **3,5** (teto ativo, não aplicado) |
| **Cobertura** | **24/25** | **16/22** | **14/20** |
| **1º passo** | VC-10 (aplicar) | AC-08 (conferir) | VC-09 (aplicar) |

Respostas do `app-interno`: `{"AC-08":"sim","VC-12":"sim","VC-22":"sim","VC-11":"nao_se_aplica","AC-05":"nao","AC-06":"nao_sei","AC-07":"nao"}`.

**Zona `escritorio-modelo.example`, plano `free`, tipo cliente, `--origem propria --wordpress nao --cabecalhos-no-codigo nao`.**
Válidos: 26 itens (CF-14 sai por `sem_wordpress`; CF-16 só vale para interno), total 13×3 + 11×2 + 2×1 = 63.

| Essenciais (3) | | Recomendados (2) | | Máximos (1) | |
|---|---|---|---|---|---|
| PLANO | ❌ free | CF-02b | ✅ | CF-22 | ❌ trava de origem desligada |
| CF-01 | ✅ strict | CF-05 | ✅ HSTS 31536000 | CF-25 | ✅ Page Shield |
| CF-02a | ✅ | CF-07 | ❌ DNSSEC pendente | | |
| CF-03 | ✅ TLS 1.2 + 1.3 | CF-08 | ✅ 1 CAA | | |
| CF-04 (pergunta) | ❔ | CF-09 | ❌ sem DMARC | | |
| CF-06 | ✅ | CF-10 (pergunta) | ❔ | | |
| CF-11 | ✅ conjunto gratuito | CF-12 | 💲 free | | |
| CF-13 | ❌ | CF-17 | ❌ sem rate limit | | |
| CF-18 | ✅ fight mode + BIC | CF-19 | ❌ robôs de IA liberados | | |
| CF-21 | ❌ falta Permissions-Policy | CF-24 | ❌ falta alerta de certificado e de origem | | |
| CF-23 (pergunta) | ❔ | AC-06 (pergunta) | ❔ | | |
| AC-01 | ✅ | | | | |
| AC-04 | ✅ | | | | |

Pontos: 8×3 + 3×2 + 1 = **31 / 63** → 3100/63 = 49,2 → **4,9** (teto ativo, não aplicado) · cobertura **22/26** ·
1º passo **PLANO** (aplicar, libera CF-12). Combinado com o `portal-cliente` (`--plataforma vercel,cloudflare
--tipo cliente`): Cloudflare 4,9 primeiro, Vercel 5,0 depois.

Os números desta tabela são a referência do AT-002 e do AT-003. Se o código der outro número, a divergência é
investigada (fixture, régua ou conta) antes de mudar qualquer lado; nunca se ajusta a tabela ao código sem achar a causa.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs` | Create | CLI do diagnóstico (cópia fiel) | build | 2 |
| 2 | `.agents/skills/sdd-seguranca-plataforma/scripts/lib/` (12 `.mjs`, inclusive `cloudflare/`) | Create | régua, leitura, executor, relatório (cópia fiel) | build | — |
| 3 | `.agents/skills/sdd-seguranca-plataforma/references/catalogo-vercel.json` | Create | catálogo + ressalva AC-08 | build | — |
| 4 | `.agents/skills/sdd-seguranca-plataforma/references/catalogo-cloudflare.json` | Create | catálogo + ressalva AC-08 | build | — |
| 5 | `.agents/skills/sdd-seguranca-plataforma/references/como-conduzir.md` | Create | frases e roteiro (texto revisto para o público do Open) | build | — |
| 6 | `.agents/skills/sdd-seguranca-plataforma/references/token-cloudflare.md` | Create | criar o token só de leitura | build | — |
| 7 | `.agents/skills/sdd-seguranca-plataforma/references/como-falar.md` | Create | glossário, Status, exemplo com pergunta | build | — |
| 8 | `.agents/skills/sdd-seguranca-plataforma/SKILL.md` | Create | a skill no formato do Open | build | 1, 3–7 |
| 9 | `tests/seguranca_plataforma/apoio.mjs` e `apoio-cloudflare.mjs` | Create | apoio das provas sobre o gabarito fictício | build | 1, 10 |
| 10 | `tests/seguranca_plataforma/fixtures/time-exemplo/{app-interno,portal-cliente,site-publico}/` e `fixtures/escritorio-modelo/` | Create | fixtures fictícias | build | — |
| 11 | `tests/seguranca_plataforma/*.test.mjs` | Create | provas portadas, com o prefixo do AT do Open no nome de cada teste | build | 9 |
| 12 | `tests/test_f63_seguranca_plataforma.py` | Create | ponte `unittest`: Node, higiene, ficha, textos (AT-001 a AT-010) | build | 8, 11, 13 |
| 13 | `sdd/bin/seguranca-plataforma-ficha.py` | Create | linha "nota da plataforma" | build | — |
| 14 | `.agents/skills/sdd-release/SKILL.md` e `references/seguranca.md` | Modify | item da ficha cita a linha nova | build | 13 |
| 15 | `.agents/skills/sdd-seguranca/SKILL.md` | Modify | ponteiro para a skill nova | build | 8 |
| 16 | `.agents/skills/sdd-checar-ambiente/SKILL.md` e `scripts/checar.sh` | Modify | aviso de Node ≥ 20 | build | 8 |
| 17 | `MANIFEST.txt` | Modify | arquivos novos do pacote | build | 1–13 |
| 18 | `README.md`, `README.pt-BR.md`, `docs/pt-BR/guia-do-aluno.md` | Modify | 27 skills e a seção da skill | build | 8 |
| 19 | testes com a contagem 26 e as versões das 3 skills tocadas (`test_skill_lint.py`, `test_conversa.py`, `test_docs.py`, `test_f21_textos.py`, `test_f27_textos.py` e os que o `grep` achar) | Modify | 26 → 27; versões novas | build | 8, 14–16 |
| 20 | `.claude/skills/` e `.cursor/skills/` (se rastreadas) | Generate | cópias pelo `sdd-open.sh sync` | build | 8 |

**Total Files:** 20

---

## Landmines aplicáveis

Varredura rodada em 2026-12-13 com `playbook-lint.sh --grep` (skill nova, MANIFEST, fixture, node, sync, 26 skills,
## Falta, seguranca-app, README, guia-do-aluno, check-versions, skill-lint, openai.yaml, Windows, dado real, conversa).

| LM | Veredito | Como |
|---|---|---|
| LM-012 (11 dígitos no pacote) | ✔ tratado | fixtures sem timestamp em milissegundos nem id numérico longo; datas ISO; prova de higiene roda `[0-9]{11,}` nos arquivos novos |
| LM-037 (arquivo novo sem MANIFEST) | ✔ tratado | item 17 no mesmo commit; `PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$(bash scripts/montar-pacote.sh)"` antes do gate |
| LM-054 (forma de chave em fixture) | ✔ tratado | isca do token montada na hora por pedaços; Decision 3 |
| LM-061 (versão fixa em teste) | ✔ tratado | `grep -rnF` das versões antigas das 3 skills tocadas antes do gate |
| LM-014 (`text=True` sem encoding) | ✔ tratado | todo `subprocess` do teste novo passa `encoding="utf-8", errors="replace"` |
| LM-034 (PATH restrito no Windows) | ✔ tratado | o AT-009 usa `path_restrito` de `tests/apoio.py` para tirar o `node` |
| LM-042 (`os.name` em teste) | ✔ tratado | só as constantes de `tests/apoio.py` |
| LM-038 (teto de 500 linhas) | ✔ tratado | `sdd-release` sem linha nova (Decision 7); SKILL.md nova bem abaixo do teto |
| LM-016, LM-017, LM-022, LM-030, LM-043 | N.A. | vigia de grupo de processos, saída graciosa de biblioteca, gerador com tag, `PYTHONIOENCODING` e `env -i`: o teste novo não faz nenhum dos 5 |

---

## Contrato de aceite

O Verify Gate do DEFINE (7 módulos `unittest`). O módulo novo nasce vermelho contra `90da796` (não existe). Cada
classe `AT00N…` cobre um AT; as de Node conferem no TAP o número exato de testes com o prefixo do AT.

---

## Agent Assignment Rationale

Build nesta sessão, em sequência (o porte e as fixtures dependem um do outro). A revisão externa do DESIGN e do código
roda pelo `adversarial-review.sh`.

---

## Code Patterns

### Pattern 1: ponte Python → `node --test`

```python
import re, shutil, subprocess, time, unittest
from apoio import RAIZ  # tests/apoio.py

PROVAS = RAIZ / "tests" / "seguranca_plataforma"

def _node():
    exe = shutil.which("node")
    if not exe:
        return None, "Node ausente"
    v = subprocess.run([exe, "--version"], capture_output=True, encoding="utf-8", errors="replace").stdout.strip()
    m = re.match(r"v(\d+)\.", v)
    return (exe, None) if m and int(m.group(1)) >= 20 else (None, f"Node {v or '?'} abaixo de 20")

_TAP = None
def tap():
    global _TAP
    if _TAP is None:
        exe, motivo = _node()
        if not exe:
            raise unittest.SkipTest(f"{motivo}: {sum(ESPERADO.values())} provas em Node da sdd-seguranca-plataforma puladas")
        inicio = time.monotonic()
        try:
            r = subprocess.run([exe, "--test", "--test-reporter=tap", *sorted(map(str, PROVAS.glob("*.test.mjs")))],
                               capture_output=True, encoding="utf-8", errors="replace", timeout=120)
        except subprocess.TimeoutExpired:
            _TAP = (124, "node --test passou de 120 s: as provas não terminaram")
        else:
            _TAP = (r.returncode, r.stdout + r.stderr)
        DURACAO[0] = time.monotonic() - inicio  # o BUILD_REPORT registra; o teto de 60 s é medido no Mac
    return _TAP
```

Cada classe: `oks = re.findall(r"^\s*ok \d+ - (AT-00N\b.*)$", saida, re.M)`; `not ok … AT-00N` ⇒ falha com a linha;
`len(oks) == ESPERADO[AT]`.

### Pattern 2: linha da ficha

```python
def linha(plataforma, rel, hoje):
    if rel is None: return f"- 🛡️ Nota da plataforma ({plataforma}): nunca medida — /sdd-seguranca-plataforma"
    nota = f"{rel['nota']:.1f}".replace(".", ",")
    if rel["refazer_ate"] < hoje:
        return f"- 🛡️ Nota da plataforma ({plataforma}): vencida — medida em {br(rel['data'])}, venceu em {br(rel['refazer_ate'])} — /sdd-seguranca-plataforma"
    return f"- 🛡️ Nota da plataforma ({plataforma}): {nota} em {br(rel['data'])}, refaça até {br(rel['refazer_ate'])} — /sdd-seguranca-plataforma"
```

Sem pattern em `sdd/patterns/` para estas camadas; candidato a pattern: ponte unittest → runner de outra linguagem.

---

## Data Flow

```text
pessoa ──/sdd-seguranca-plataforma──▶ agente ──node scripts/diagnostico.mjs──▶ Vercel CLI (lista fechada) / API Cloudflare (GET)
                                                     │
                                                     ▼
                                   seguranca-plataforma/relatorio{,-cloudflare}.json + relatorio.md (na máquina)
                                                     │
sdd-release (fecho da ficha) ──seguranca-plataforma-ficha.py──▶ lê só o relatório e os sinais ──▶ 1 linha em ## Falta
```

---

## Integration Points

| System | Direction | Notes |
|---|---|---|
| Vercel CLI | saída (leitura) | 10 comandos fixos; só GET no `vercel api` |
| API da Cloudflare | saída (leitura) | lista fechada de rotas GET; token de `SEGURANCA_CF_TOKEN` |
| `sdd-release` | entrada | linha na ficha |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| Unidade/comportamento | skill sobre fixtures fictícias (AT-002 a AT-005) | `node --test` via ponte | 100% das provas portadas |
| Higiene | fixtures e testes novos (AT-006) | `unittest` + `re` | 0 achados públicos; 0 da lista privada quando há |
| Script | linha da ficha (AT-007, AT-008) | `unittest` + `subprocess` | os 4 tipos de linha + silêncio + 64 |
| Ambiente | Node ausente e v16 falso (AT-009) | `unittest` + `path_restrito` | skip com motivo; aviso do checar só com a skill |
| Texto/pacote | AT-001, AT-010 | `unittest` + suítes existentes | lint, conversa, docs, auditoria de skill verdes |

Mapa das provas da RDD → AT do Open: at001 (gabarito) → AT-002; at020 e at022 (zona, combinado) → AT-003; at003–at004,
at006–at012, at014–at018, at021 → AT-004; at002, at005, at013 (lista negra, token, IP/e-mail) → AT-005. Cada teste
portado leva no nome o AT do Open (`AT-004 …`), para a ponte contar.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-002 | `.agents/skills/sdd-seguranca-plataforma/scripts/lib/estados.mjs` | `export const TETO_SEM_ESSENCIAL = 5;` | `export const TETO_SEM_ESSENCIAL = 6;` | portal-cliente dá 6,0 em vez de 5,0 |
| AT-005 | `.agents/skills/sdd-seguranca-plataforma/scripts/lib/executor.mjs` | `default: throw new Error(\`chave fora da lista fechada: ${chave}\`);` | `default: return [chave];` | comando fora da lista aceito |
| AT-006 | `tests/test_f63_seguranca_plataforma.py` | `FAIXAS_DOC = ` | `FAIXAS_DOC = [ipaddress.ip_network("0.0.0.0/0")] or ` | a fixture sabotada com IP público passa |
| AT-007 | `sdd/bin/seguranca-plataforma-ficha.py` | `if rel["refazer_ate"] < hoje:` | `if False:` | relatório vencido aparece como em dia |

---

## Error Handling

| Error | Handling |
|---|---|
| Node ausente ou < 20 | provas puladas com motivo; `checar.sh` avisa só com a skill instalada |
| relatório ilegível (JSON inválido, não UTF-8, campo ausente, pasta, erro de leitura) | linha "relatório ilegível", exit 0 |
| `node --test` passa de 120 s | classe falha com a mensagem do tempo; o `_TAP` guarda código 124 |
| `--raiz` inexistente ou argumento desconhecido | exit 64 com causa e conserto |

---

## Configuration

Nenhum slot novo. `PUBLISH_GATE_EXTRA_PATTERNS` (opcional, já existente) alimenta a parte privada do AT-006.

---

## Segurança

1. **Onde mora cada segredo:** o token da Cloudflare só na variável `SEGURANCA_CF_TOKEN` do terminal de quem roda
   (nunca argumento, nunca arquivo do projeto); a skill nunca grava valor de variável, token, IP nem e-mail (S11).
   No repositório, nenhum segredo: a isca dos testes é montada na hora.
2. **Quem vê e quem muda cada tabela:** N.A. — sem banco; o relatório fica na máquina de quem roda.
3. **Credencial de cada agente ou integração:** o agente roda só `node scripts/diagnostico.mjs`; a CLI da Vercel com a
   sessão já logada de quem roda, por lista fechada de 10 comandos de leitura; o token da Cloudflare só de leitura,
   recusado com escrita (exit 4) (S20). Texto lido da conta chega entre `‹dado›` (S18).
4. **Cabeçalhos e CORS do host:** N.A. — sem servidor.
5. **Itens aplicados no Define:** S11 → isca montada por pedaços e higiene das fixtures (Decision 3); saída conferida
   pela lista negra antes de gravar. S18 → `‹dado›` mantido no relatório e no resumo. S20 → `executor.mjs` e `api.mjs`
   inalterados na lista fechada.

---

## Desempenho

N.A. — sem banco: nenhuma tabela, migration ou consulta.

---

## Observability

O relatório local (`relatorio.json`, `relatorio.md`) e o resumo (`NOTA`, `COBERTURA`, `PENDENTES`, `PRIMEIRO PASSO`).

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|------|------------|----------|-----------|
| R1@claude | `refazer_ate` fora do formato válido | MED | APLICADA | Decision 4 |
| R2@claude | skip sem a contagem | MED | APLICADA | Decision 2, Pattern 1 |
| R3@claude | texto do aviso diverge do AT-009 | LOW | APLICADA | Decision 7 |
| R4@claude | timeout sem tratamento; 60 s sem medida | LOW | APLICADA | Pattern 1, Error Handling |
| N1 | `wrangler.*` restrito a 3 nomes | MED | APLICADA | Decision 4 |
| N2 | `JSONDecodeError` sem tratamento | MED | APLICADA | Decision 4, Error Handling |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-13 | design-agent | Versão inicial |
| 1.1 | 2026-12-13 | design-agent | Revisão D1: `refazer_ate` obrigatório e exceções de leitura viram "ilegível" (R1, N2), contagem no skip (R2), texto do aviso igual ao AT-009 (R3), `TimeoutExpired` e medição dos 60 s (R4), `wrangler.*` por glob (N1) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SEGURANCA_PLATAFORMA.md` — depois da conferência do gabarito pelo Roberto.
