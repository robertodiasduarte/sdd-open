# DESIGN: Chave secreta barrada no commit e antes de publicar

> Uma lista de chaves na ficha S11, lida pelo commit, pela publicação e pela conferência do app publicado, e um roteiro de troca.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SECRETA_NO_COMMIT |
| **Date** | 2026-12-16 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_CHAVE_SECRETA_NO_COMMIT.md](./DEFINE_CHAVE_SECRETA_NO_COMMIT.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
                 CATALOGO_SEGURANCA.md · ficha S11 (a lista)
                  │ lê              │ lê             │ cópia conferida por teste
                  ▼                 ▼                ▼
        seguranca-varredura.sh  seguranca-app.sh   pre-commit.sh da higiene (tradução p/ awk)
          │ padrão   │ --segredos  (app no ar)       ▲ --so-chaves        ▲ inteiro
          │          ▼                               │ alarme desligado   │ alarme ligado
          │      segredos.py (cópia igual)           └── sdd/hooks/pre-commit ──► H3 + gitleaks
          ▼          ▼                                    (todo commit)          (config do motor)
        sdd-release 0a, item 10: roda as duas
                  achado ──► mensagem ──► TROCA_DE_CHAVE.md
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Ficha S11 | a única lista editável | Markdown, expressão de Python |
| `pre-commit.sh` | busca por chave no commit; roda sozinho quando copiado | bash 3.2, git, awk |
| `sdd/hooks/pre-commit` | chama a busca em todo commit; alinha H3 e gitleaks | bash 3.2 |
| `segredos.py` | diff, arquivo novo e commits da frente | Python 3.9 |
| `TROCA_DE_CHAVE.md` | roteiro para a pessoa | Markdown |

---

## Key Decisions

### Decision 1: A busca mora no pre-commit.sh, com o modo --so-chaves

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** a busca precisa rodar em todo projeto com os hooks, mesmo com o alarme desligado, e também no alarme copiado em `.git/hooks`.

**Choice:** o `pre-commit.sh` ganha `--so-chaves`, que pula nome de arquivo, CPF e CNPJ. O dispatcher chama o script inteiro com `sdd.higieneDado=on` e com `--so-chaves` no resto. Argumento desconhecido ⇒ exit 64, e qualquer saída diferente de 0 recusa o commit, como o dispatcher já faz hoje. Script ausente ⇒ aviso, também com o alarme desligado.

**Rationale:** um código só; a mesma chave sai uma vez.

**Alternatives Rejected:**
1. Regra nova dentro do dispatcher - mais uma cópia da expressão, e o alarme copiado ficaria sem ela
2. Ligar `sdd.higieneDado` no `init` - passaria a recusar planilha em todo projeto (recusado pelo Roberto)

**Consequences:**
- Projeto atualizado pode ter um commit recusado onde antes passava; a mensagem diz como resolver
- `desinstalar` desliga CPF, CNPJ e planilha, e a busca por chave continua; a mensagem dele passa a dizer isso

---

### Decision 2: awk com a tradução mecânica da expressão

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** o alarme não usa Python, e o `awk` não tem lookahead, `\b`, `(?:` nem, no mawk antigo, `{n,}`.

**Choice:** a tradução troca `(?:` por `(`, `\s` por `[[:space:]]` e tira `\b` e o lookahead do `sk-`. O programa awk repõe essas regras em código: fronteira antes da chave, um dígito no `sk-` e fronteira depois de `AKIA`/`ASIA`. Ele também expande `[classe]{n,}` por repetição. O teste traduz a ficha S11 e compara com o texto do alarme.

**Rationale:** medido em 16/12 com 26 linhas (17 chaves, 9 que devem passar): 26 certas no awk do Mac, mawk 1.3.4, busybox e gawk; 100 mil linhas em 0,3 s.

**Alternatives Rejected:**
1. `grep -E` com a expressão - não confere dígito nem devolve o trecho para mascarar
2. Reescrever a S11 sem lookahead - mudaria o que a publicação já reconhece (`sk-` com hífen e sem prefixo conhecido)

**Consequences:**
- Duas formas do mesmo texto, presas por teste
- Construção nova na S11 fora da tradução reprova o teste, em vez de passar calada

---

### Decision 3: A expressão S11 nova

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** faltam `sb_secret_`, a `service_role` solta, `rk_live_`, `gho_`/`ghs_`/`ghu_` e `ASIA`.

**Choice:** acrescentar esses formatos e manter os atuais, inclusive `SERVICE_ROLE…=eyJ…`. A `service_role` solta é reconhecida pelo papel codificado no JWT, nas 3 posições possíveis, como no motor.

**Rationale:** 12 de 12 casos de `service_role` reconhecidos e 0 de 12 `anon`.

**Alternatives Rejected:**
1. Decodificar o JWT no alarme - exige base64 no awk
2. Baixar o `sk-` para 20 caracteres, como o motor - recusaria classe CSS

**Consequences:**
- A varredura padrão e o `seguranca-app.sh` mudam junto; os testes deles entram no gate

---

### Decision 4: Chave pública não é segredo, por forma exata

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** a regra de atribuição do `segredos.py` e a H3 barram `sb_publishable_` em `…API_KEY`.

**Choice:** o valor **inteiro** precisa ser `sb_publishable_[A-Za-z0-9_-]+` ou um JWT cujo papel é `anon`. No Python, o JWT é decodificado e o `role` é lido. Na H3, em bash, o JWT não é decodificado: a busca é pela forma **codificada em base64** de `"anon"`, que tem 3 escritas conforme a posição (`ImFub24i`, `Jhbm9uI`, `iYW5vbi`), desde que não haja nenhuma das 3 de `service_role`.

**Rationale:** uma busca por pedaço liberaria uma senha que contivesse o prefixo. As 3 escritas foram medidas em 16/12: 48 de 48 JWT `anon` reconhecidos e 0 de 96 de outros papéis.

**Alternatives Rejected:**
1. Isentar pelo nome da variável (`ANON`, `PUBLIC`) - quem erra a chave erra também o nome

**Consequences:**
- JWT ilegível continua tratado como segredo

---

### Decision 5: gitleaks com a configuração do motor e a dispensa respeitada

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** sem configuração, o gitleaks barra a `anon`, deixa passar a `sb_secret_` e não conhece a dispensa.

**Choice:** o dispatcher passa `-c sdd/bin/seguranca-motor/gitleaks.toml` quando o arquivo existe, o projeto não tem `.gitleaks.toml` e não há `GITLEAKS_CONFIG`. Cada achado é lido por `File:` e `Line:`; sai da lista o que tem dispensa na linha ou na de cima do arquivo no índice, e o que o alarme já mostrou. Achado sem linha legível continua valendo. A H3 de arquivos de configuração também respeita a dispensa.

A regra genérica do gitleaks também acusa uma `sb_publishable_` de valor bem aleatório (achado do build): por isso ele roda sem `--redact`, e o hook compara o campo `Secret:` inteiro com as formas públicas da Decision 4. O valor nunca vai para a mensagem. Se a versão instalada não lê a configuração, roda de novo sem ela.

**Rationale:** o gitleaks 8.30.1 deu a linha certa nos 3 casos medidos, inclusive com espaço no nome do arquivo.

**Alternatives Rejected:**
1. Pôr a dispensa na configuração do motor - a nota oficial passaria a aceitar exceção escrita por quem é avaliado
2. Pular o gitleaks quando o alarme roda - perderia os serviços que só ele conhece

**Consequences:**
- A dispensa exige motivo com 3 ou mais caracteres, como no `segredos.py`

---

### Decision 6: A publicação completa roda as duas verificações

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** a 0a, item 10, só roda a varredura padrão, que não vê os commits da frente nem a chave em variável.

**Choice:** o item 10 passa a rodar também `bash sdd/bin/seguranca-varredura.sh --segredos --saida sdd/reports/evidence/{F}/SEGREDOS.log`. `2` aborta (NON_WAIVABLE); `1` (NÃO LI TUDO) vira CONCERNS com os arquivos a conferir; `64`/`127` aborta.

**Rationale:** o leitor já existe e o modo iniciante já o usa.

**Alternatives Rejected:**
1. Chamar o leitor de dentro da varredura padrão - mistura dois contratos de saída e muda quem só quer os outros itens

**Consequences:**
- Falso positivo da regra de atribuição passa a parar também a publicação completa; a saída é a dispensa na linha

---

### Decision 7: Roteiro em arquivo próprio, pela documentação oficial

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** o `INCIDENTE.md` tem uma linha sobre chave. Fontes lidas em 16/12: `supabase.com/docs`, páginas `guides/api/api-keys`, `guides/security/rotate-leaked-api-keys`, `guides/getting-started/migrating-to-new-api-keys` e `guides/auth/signing-keys`.

**Choice:** `references/TROCA_DE_CHAVE.md`, apontado pelo passo 1 do `INCIDENTE.md` e pelas mensagens. Conteúdo:
- **Antes:** alguém de fora pode ter visto? Sim ou não sei ⇒ desligue a antiga primeiro, mesmo que o app pare. Não ⇒ crie a nova, troque e só então desligue.
- **Geral, nesta ordem:** revogar ou trocar · atualizar a variável · publicar de novo · conferir que a antiga parou.
- **`sb_secret_`:** Settings › API Keys: criar outra, trocar onde é usada, apagar a antiga. Apagar não tem volta.
- **`service_role`:** não se troca sozinha. Migrar para `sb_secret_` e `sb_publishable_` e desativar as chaves antigas, o que desliga **também a `anon`**: antes, trocar a chave pública no app. Depois, revogar o segredo JWT antigo, o que pode encerrar sessões abertas. Reativar as antigas traz de volta a chave vazada.
- **Conferir:** a pessoa olha no painel que a chave sumiu da lista ou está desativada. Nunca colar a chave na conversa.

**Rationale:** a ordem "fechar primeiro" é a do modo incidente; a documentação manda o mesmo quando há uso ativo.

**Alternatives Rejected:**
1. Testar a chave antiga com um pedido - a documentação não descreve esse teste, e ele exige usar o valor
2. Escrever tudo no `INCIDENTE.md` - o roteiro cresce com a F68 e o incidente tem outras causas

**Consequences:**
- Os nomes do painel mudam: o arquivo traz a data da leitura e o endereço oficial

---

### Decision 8: Cópia antiga em .git/hooks é avisada

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** no modo arquivo, o alarme é uma cópia que o upgrade não troca.

**Choice:** o `alarme.sh verificar` compara `# versão:` da cópia com a da skill. Diferente ⇒ diz as duas versões e o comando `instalar`, com exit 0.

**Rationale:** `instalar` já substitui a cópia com segurança.

**Alternatives Rejected:**
1. Atualizar sozinho - grava em `.git/` sem o OK da pessoa

**Consequences:**
- Quem não roda o `verificar` só sabe pela nota da versão

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f60_chave_secreta.py` | Create | AT-001 a AT-010; nasce vermelho | (general) | None |
| 2 | `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` | Modify | expressão S11 e o "confira" | (general) | 1 |
| 3 | `.agents/skills/sdd-seguranca/references/TROCA_DE_CHAVE.md` | Create | o roteiro | (general) | 1 |
| 4 | `.agents/skills/sdd-seguranca/references/INCIDENTE.md` | Modify | aponta o roteiro no passo 1 | (general) | 3 |
| 5 | `.agents/skills/sdd-seguranca/SKILL.md` | Modify | cita o roteiro; versão | (general) | 3 |
| 6 | `.agents/skills/sdd-seguranca/manifest.json` | Modify | núcleo com o roteiro | (general) | 3 |
| 7 | `.agents/skills/sdd-release/scripts/segredos.py` | Modify | cópia da S11, tipos, chave pública, mensagem | (general) | 2, 3 |
| 8 | `.agents/skills/sdd-release/SKILL.md` | Modify | item 10 roda `--segredos`; versão | (general) | 7 |
| 9 | `.agents/skills/sdd-release/references/seguranca.md` | Modify | tabela de saídas do `--segredos` | (general) | 7 |
| 10 | `.agents/skills/sdd-higiene-dado/scripts/pre-commit.sh` | Modify | busca por chave e `--so-chaves` | (general) | 2, 3 |
| 11 | `.agents/skills/sdd-higiene-dado/scripts/alarme.sh` | Modify | aviso de cópia antiga; texto do `desinstalar` | (general) | 10 |
| 12 | `.agents/skills/sdd-higiene-dado/SKILL.md` | Modify | o que o alarme recusa; versão | (general) | 10 |
| 13 | `.agents/skills/sdd-higiene-dado/references/COMO_FUNCIONA.md` | Modify | a busca por chave e a dispensa | (general) | 10 |
| 14 | `.agents/skills/sdd-higiene-dado/CHANGELOG.md` | Modify | registro | (general) | 10 |
| 15 | `sdd/hooks/pre-commit` | Modify | chama a busca sempre; H3 e gitleaks | (general) | 10 |
| 16 | `docs/hooks.md` | Modify | a regra nova, em inglês | (general) | 15 |
| 17 | `docs/pt-BR/hooks.md` | Modify | a regra nova, em português | (general) | 15 |
| 18 | `MANIFEST.txt` | Modify | os dois arquivos novos | (general) | 1, 3 |
| 19 | `sdd/bin/seguranca-varredura.sh` | Modify | o exemplo `<motivo>` não vale como dispensa, como no `segredos.py` | (general) | 2 |
| 20 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | versão | (general) | 8 |
| 21 | `.agents/skills/sdd-higiene-dado/manifest.json` | Modify | versão | (general) | 12 |
| 22 | `.agents/skills/sdd-higiene-dado/evals/cases.json` | Modify | versão | (general) | 12 |
| 23 | `docs/security.md` | Modify | o que a S11 reconhece, em inglês | (general) | 2 |
| 24 | `docs/pt-BR/security.md` | Modify | o que a S11 reconhece, em português | (general) | 2 |
| 25 | `sdd/bin/seguranca-app.sh` | Modify | o relatório continua dizendo "chave de serviço do banco" | (general) | 2 |

**Total Files:** 25

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | o teste faz commit de verdade, com chave secreta e pública |
| Asserção que não avalia nada | LM-002 | ✔ tratado | AT-001 a AT-009 vermelhos antes, com log |
| Arquivo novo fora do MANIFEST | LM-037 | ✔ tratado | item 18, no mesmo commit |
| Máscara formato a formato | LM-069 | ✔ tratado | um ponto de saída no awk, que imprime só tipo e máscara; o teste planta cada formato |
| Chave falsa por extenso em evidência | LM-020 | ✔ tratado | chaves montadas em execução; `--segredos` antes do commit |
| `grep` com emoji no Git Bash | LM-059 | ✔ tratado | nenhuma busca por emoji |
| Saída de teste em cp1252 | LM-014, LM-015 | ✔ tratado | `encoding="utf-8"` em todo `subprocess` |
| Número longo no pacote | LM-012 | ✔ tratado | nenhum hash inteiro nem número de 11 dígitos |
| Obrigação escrita em prosa | LM-026 | N.A. | nenhum contrato do tipo "não exigir X" |

---

## Contrato de aceite

N.A. até o passo 1.5 da `sdd-build`.

---

## Code Patterns

candidato a pattern: verificação portátil em awk

### Pattern 1: expandir o intervalo e achar a chave

```awk
function expande(r,   o,a,q,c,n,m,i,k) {       # [classe]{n,} → a classe n vezes e, aberta, [classe]*
  o = ""
  while (match(r, /\{[0-9]+,?\}/)) {
    q = substr(r, RSTART + 1, RLENGTH - 2); a = substr(r, 1, RSTART - 1); r = substr(r, RSTART + RLENGTH)
    k = length(a); while (k > 0 && substr(a, k, 1) != "[") k--
    c = substr(a, k); n = q + 0; m = ""; for (i = 1; i < n; i++) m = m c
    o = o a m (q ~ /,/ ? c "*" : "")
  }
  return o r
}
# v = trecho achado, p = caractere antes, d = caractere depois
if (v ~ /^[A-Za-z0-9]/ && p ~ /[A-Za-z0-9_]/) ok = 0     # o \b da S11
if (v ~ /^sk-/ && v !~ /[0-9]/) ok = 0                    # o lookahead da S11
if (v ~ /^A[KS]IA/ && d ~ /[A-Za-z0-9_]/) ok = 0
```

A expressão entra pelo ambiente (`ENVIRON`), que não interpreta `\.`. Um filtro barato pelos prefixos vem antes do `match`.

### Pattern 2: a chamada no dispatcher

```bash
on="$(git config --get sdd.higieneDado 2>/dev/null || true)"
modo="--so-chaves"; [ "$on" = "on" ] && modo=""
HIG_OUT="$(bash "$script" ${modo:+"$modo"} 2>&1)"; HIG_RC=$?
```

---

## Data Flow

```text
1. git commit → sdd/hooks/pre-commit → pre-commit.sh (inteiro ou --so-chaves)
2. git diff --cached -U1 → awk: número da linha, linha de cima (para a dispensa), expressão, regras de fronteira
3. cabeçalho PEM só conta com 40+ caracteres de corpo na mesma linha ou na seguinte
4. achado → "arquivo:linha: tipo máscara" → recusa com a dispensa, o roteiro e o aviso ao agente
5. gitleaks, se instalado → tira os dispensados e os já mostrados → o que sobra entra como H3
6. na publicação: varredura padrão e --segredos (diff, arquivos novos, commits da frente)
```

O `-U1` traz a linha de cima quando ela não mudou. Linha de contexto só conta a numeração: nunca vira achado.

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| gitleaks (opcional) | CLI local | nenhuma |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | commit real em repositório temporário, `init` de verdade, alarme ligado, desligado e copiado em `.git/hooks` | `tests/test_f60_chave_secreta.py` | unittest | AT-001, AT-003 a AT-007, AT-010 |
| Integração | varredura padrão e `--segredos`, com a chave que entrou e saiu | `tests/test_f60_chave_secreta.py` | unittest | AT-002, AT-003, AT-005, AT-006 |
| Igualdade | tradução da S11 × alarme × `segredos.py`; mutante que altera uma cópia | `tests/test_f60_chave_secreta.py` | unittest | AT-008 |
| Texto | passos na ordem e as duas seções; comandos do item 10 da `sdd-release` extraídos e rodados | `tests/test_f60_chave_secreta.py` | unittest | AT-002, AT-009 |
| Regressão | suíte inteira | `tests/` | unittest | alarme, hooks, varredura e app publicado |

**Sabotagens** (superfície de risco: publicação e acesso):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-001 | `sdd/hooks/pre-commit` | `local modo="--so-chaves"` | `return 0` | chave entra no commit com o alarme desligado |
| AT-002 | `.agents/skills/sdd-release/SKILL.md` | `seguranca-varredura.sh --segredos` | `seguranca-varredura.sh --stack` | a chave que entrou e saiu não é vista |
| AT-005 | `.agents/skills/sdd-higiene-dado/scripts/pre-commit.sh` | `return length(s) >= 3` | `return length(s) >= 0` | dispensa sem motivo libera |
| AT-006 | `.agents/skills/sdd-higiene-dado/scripts/pre-commit.sh` | `tipo_de(v) " " mascara(v)` | `tipo_de(v) " " v` | o valor aparece na saída |
| AT-008 | `.agents/skills/sdd-higiene-dado/scripts/pre-commit.sh` | `sb_secret_[` | `sb_secreta_[` | as cópias divergem |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| `pre-commit.sh` ausente | aviso, e o commit segue, como hoje com o alarme ligado | No |
| awk ausente ou que falha | o `pre-commit.sh` confere o exit do `git diff` e o do awk (hoje ignora os dois) e sai 1 com a causa: verificação que não rodou não é "limpo" | No |
| gitleaks que não aceita a configuração | roda de novo sem ela; se ainda sair 1, recusa, como hoje | Uma vez |
| achado do gitleaks sem arquivo ou linha legível | continua valendo | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `git config sdd.higieneDado` | string | vazio | `on` liga CPF, CNPJ, `.env`, certificado e planilha; a busca por chave não depende dele |

---

## Segurança

1. **Onde mora cada segredo:** N.A.: a feature não usa segredo. O valor achado nunca sai do awk ou do `segredos.py`.
2. **Quem vê e quem muda cada tabela (RLS):** N.A.: sem banco.
3. **Credencial de cada agente ou integração:** nenhuma. O agente não escreve a dispensa nem usa `--no-verify` sem o OK da pessoa; é regra escrita nas mensagens, e toda dispensa sai na publicação.
4. **Cabeçalhos e CORS do host:** N.A.: sem página.
5. **Itens aplicados no Define:** nenhum (Segurança N.A.).

---

## Desempenho

N.A.: sem banco.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | `SEGURANCA.log` e `SEGREDOS.log` em `sdd/reports/evidence/{F}/`, sem valor de chave |
| Metrics | nenhuma |
| Tracing | nenhum |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| N1 (D1) | a H3 buscaria `"anon"` literal, que não aparece num JWT codificado, e a chave pública seria barrada | HIGH | APLICADA | Decision 4 diz a forma em base64 e as 3 escritas, medidas; EXTERNAL_REVIEW_20261216-144157 |
| N1 (D2) | a cláusula "nenhuma das 3 de `service_role`" poderia barrar uma `anon` legítima | MED | REBATIDA_EVIDENCIA | a forma inclui as aspas do valor: 0 de 48 JWT `anon` medidos a trazem; EXTERNAL_REVIEW_20261216-144532 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-16 | design-agent | Initial version |
| 1.2 | 2026-12-16 | build-agent | Achados do build: gitleaks sem `--redact` por causa da regra genérica (Decision 5); manifest com 7 arquivos a mais |
| 1.1 | 2026-12-16 | design-agent | Revisão externa D1: a forma codificada do papel `anon` (Decision 4); conferência com o código: saída do alarme diferente de 0 sempre recusa, e falha do awk não passa calada |
| 1.3 | 2026-12-16 | build-agent | Revisão do código, rodada 1: toda mensagem do hook passa por `pre-commit.sh --mascarar`, inclusive o nome do arquivo; aviso quando o script da higiene é de versão anterior; sem o roteiro no projeto, a mensagem traz o endereço dele no GitHub; o motivo da dispensa conta letras, não bytes. Suíte completa: o endereço é montado em duas partes, para o gerador do starter não o quebrar |
| 1.4 | 2026-12-16 | build-agent | Revisão do código, rodada 2: script da higiene de versão anterior nunca vale como dispensa, e o aviso sai também com o alarme ligado; sem o script, só a chave é mascarada na mensagem; sem limite de chaves mostradas por arquivo |
| 1.5 | 2026-12-16 | build-agent | Revisão do código, rodada 3: a recusa pelo nome do arquivo passa pela máscara, e arquivo recusado pelo nome também tem a chave apontada (menos o `.pem`, cuja recusa já é a chave) |
| 1.6 | 2026-12-16 | build-agent | Revisão do código, rodada 4: a máscara da `service_role` em variável cobre as três partes da chave; a máscara de reserva não apaga pasta com nome parecido com chave |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CHAVE_SECRETA_NO_COMMIT.md`
