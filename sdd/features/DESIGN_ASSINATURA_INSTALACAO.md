# DESIGN: Assinatura conferida na instalação e na atualização (F55, 1ª etapa)

> Technical design for implementing ASSINATURA_INSTALACAO

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_INSTALACAO |
| **Date** | 2026-12-09 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_ASSINATURA_INSTALACAO.md](./DEFINE_ASSINATURA_INSTALACAO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 PUBLICAR (release.yml, job release)
 pacote ─► atestado ─► Release vX ─► scripts/avancar-publicada.sh vX ─► branch publicada (só avança)
                          │ falhou ⇒ o job para; a branch não se move

 ALUNO
 git clone -b publicada ─► ~/sdd-open em vX exata ─► init ────┐
 git pull + checkout publicada ─► ~/sdd-open em vY ─► upgrade ┤
                                                              ▼
              assinatura_conferir <versão> <tmp> <init|upgrade>   (antes do [y/N] e de qualquer escrita)
              baixa .tar.gz + atestado ─► gh attestation verify ─► conferiveis(pasta) == conferiveis(.tar.gz)?
              sim ⇒ ✅ · não deu ⇒ ⚠️ e segue · reprovou ⇒ 🛑 exit 2
                                                              ▼
              sdd/open-instalado.txt: versao: vX · assinatura: … · impressões dos instaláveis (como hoje)

 PROJETO DA main (registro vX-N-gsha) + pacote vX
 impressões do registro == as do pacote? ─ sim ⇒ só o registro muda · não ⇒ 64, espere a próxima versão
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `scripts/avancar-publicada.sh` | move a `publicada` para o commit da versão, só para a frente | bash, git |
| Passo novo no `release.yml` | chama o script depois da Release | GitHub Actions |
| `conferiveis` e `assinatura_conferir` (`bin/lib/assinatura.sh`) | lista o que a conferência compara; confere para os 2 verbos | bash 3.2 |
| `init`, `upgrade` e `doctor` (`bin/sdd-open.sh`) | chamam a conferência, tratam o projeto vindo da `main`, mostram os comandos novos | bash 3.2 |
| 7 documentos | os comandos e o texto aprovados na UX review | Markdown |

---

## Key Decisions

### Decision 1: A branch avança por um script, num passo depois da Release

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o AT-003 e o AT-004 pedem avanço só depois da Release, sem reescrever a história, e recuperação ao rodar o job de novo.
**Choice:** `scripts/avancar-publicada.sh <tag>`, chamado no último passo do job `release`. Ele lê a ponta da branch no remoto (`git ls-remote --exit-code`: 2 = não existe; outro erro = falha) e decide: branch ausente ⇒ cria; mesma versão ou anterior ⇒ não mexe, sai 0; a ponta é ancestral da versão ⇒ `git push origin <sha>:refs/heads/publicada`, sem `--force`; histórias divergentes ou push recusado ⇒ sai 1 com `::error::` e o comando para rodar à mão.
**Rationale:** um script se testa contra um repositório local; YAML, não. O passo de publicar já sai 0 quando a Release existe, então rodar o job de novo completa o avanço.
**Alternatives Rejected:** 1. `git push` direto no YAML — rejeitada: uma versão anterior deixaria o job vermelho sem motivo, e o caso não teria teste · 2. mover a branch pela API — rejeitada: não foi provada, e o `git push` foi.
**Consequences:** se o GitHub recusar o avanço depois da Release, alguém roda 1 comando (ou a versão seguinte recupera) · ganhamos uma branch que nunca aponta para um commit sem Release.

### Decision 2: A conferência lista os arquivos pelo disco, não pelo MANIFEST

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o `init` copia as skills e os exemplos com `cp -R` e completa `sdd/` com `find`: um arquivo plantado na pasta, fora do `MANIFEST.txt`, chega ao projeto. A comparação da F51 lê o `MANIFEST.txt` e não o veria.
**Choice:** `conferiveis <pacote>` lista, com `find`, todo arquivo e atalho sob `.agents/skills/sdd-*`, `.agents/skills/ux-review-builder`, as entradas de `SDD_ENTRADAS_PACOTE`, `sdd/fixtures`, `sdd/config.example.yaml`, `AGENTS.md.tmpl`, `MANIFEST.txt` e `bin/`, menos `.DS_Store`. A comparação é por nome e por impressão, nos 2 sentidos: a mais, a menos ou diferente reprova; atalho (symlink) sempre reprova, porque o pacote não tem nenhum. O registro continua com os `instaláveis`.
**Rationale:** compara o que será copiado, não o que deveria ser. `bin/` inteiro entra porque parte do que vai ao projeto (o `GEMINI.md`, os ganchos) sai dali. Comparar pelos nomes evita que um arquivo que não pode ser lido escape como "não conferida".
**Alternatives Rejected:** 1. acrescentar os grupos à lista do `MANIFEST.txt` — rejeitada: o arquivo plantado continuaria invisível · 2. comparar a pasta inteira — rejeitada: um clone tem documentos das frentes que não vão no `.tar.gz`, e a reprovação seria falsa.
**Consequences:** quem edita `bin/` na pasta do pacote é barrado numa versão publicada · ganhamos um "sem alteração" verdadeiro para tudo que chega ao projeto.

### Decision 3: Uma função só, com o verbo como argumento

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o `init` precisa das mesmas regras do `upgrade`, com palavras próprias ("a instalação segue", "não instale").
**Choice:** `assinatura_conferir <vk> <tmp> <verbo>`; as palavras saem do verbo. `assinatura_aplicar` (no `sdd-open.sh`) chama a função, para com código 2 na reprovação e imprime o resultado; o `init` e o `upgrade` usam a mesma. No `init`, roda depois do resumo do plano e antes do `--dry-run` e do `confirmar`, só quando o plano tem mudança; `registro_do_init` grava `ASSINATURA_LINHA`.
**Rationale:** uma regra só para manter; a regra divergente foi o que deixou o `init` sem conferência.
**Alternatives Rejected:** 1. copiar a função para o `init` — rejeitada pelo motivo acima · 2. conferir depois de instalar — rejeitada: o AT-006 exige parar antes de escrever.
**Consequences:** `init --dry-run` seguido de `init` baixa 2 MB 2 vezes · ganhamos a mesma resposta nos 2 comandos.

### Decision 4: Projeto vindo da main é aceito pela igualdade das impressões

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** AT-008 e AT-009: registro `vX-N-g<sha>` e pacote `vX`.
**Choice:** `da_main <vk> <vp>` é verdadeiro só quando `vk` é exata e `vp` começa por `<vk>-`. Nesse caso, sem `--de`, o `upgrade` compara as impressões do registro com as dos `instaláveis` do pacote (a mesma lista dos 2 lados, ordenada; nunca a de `conferiveis`, que só serve à assinatura): iguais ⇒ segue, com nada a mesclar, e regrava o registro; diferentes ⇒ 64 com a mensagem nova. Qualquer outro pacote mais velho continua recusado pelo texto de hoje. O `doctor` usa a mesma comparação.
**Rationale:** o registro guarda o que o pacote instalou, não o que o aluno editou; por isso a edição dele não atrapalha a igualdade nem é tocada.
**Alternatives Rejected:** 1. tratar `vX-N` como igual a `vX` na ordem das versões — rejeitada: aceitaria arquivos diferentes em silêncio · 2. comparar os arquivos do projeto — rejeitada: uma edição do aluno viraria recusa.
**Consequences:** uma exceção a mais na regra de não rebaixar · ganhamos um caminho imediato para quem veio da `main`.

### Decision 5: Os testes executam os comandos dos documentos

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** AT-001 e AT-002 valem para o comando que o aluno copia, não para uma cópia dele no teste.
**Choice:** o teste extrai os blocos ` ```bash ` que têm `git clone` ou `checkout publicada`, e os roda no bash com a pasta pessoal do teste, `url.<local>.insteadOf` no lugar do GitHub e uma função `bash` que acrescenta `--yes` (o "y" do aluno, que um teste sem terminal não digita). Blocos iguais depois de tirar comentários e o nome do projeto rodam uma vez só.
**Rationale:** se alguém mudar o documento para um comando que leva à `main`, o gate fica vermelho. Rodar só os blocos distintos poupa o job do Mac, que está a 1m18s do limite.
**Alternatives Rejected:** 1. conferir por texto que o documento contém `-b publicada` — rejeitada: prova o texto, não o resultado (LM-001).
**Consequences:** mudar a forma do bloco pode pedir ajuste no extrator · ganhamos documentos executáveis.

### Decision 6: Caminho com espaço sai entre aspas

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o AT-007 exige que o conserto, executado como está, funcione; pasta pessoal com espaço ou acento é comum no Windows.
**Choice:** `para_colar <caminho>` devolve o caminho puro quando só tem letras sem acento, números e `_ . / ~ : + -`; senão, entre aspas simples. Usada nos comandos que esta frente escreve ou muda.
**Rationale:** `printf %q` do bash 3.2 transforma acento em sequência ilegível.
**Alternatives Rejected:** 1. aspas sempre — rejeitada: polui o caso comum.
**Consequences:** mensagens antigas que esta frente não toca continuam sem aspas.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f55_assinatura_instalacao.py` | Create | AT-001 a AT-011, uma classe por AT; nasce vermelho | (general) | None |
| 2 | `scripts/avancar-publicada.sh` | Create | Decision 1 | (general) | 1 |
| 3 | `.github/workflows/release.yml` | Modify | passo depois da Release | (general) | 2 |
| 4 | `bin/lib/assinatura.sh` | Modify | `conferiveis`, `para_colar`, verbo, comparação nova | (general) | 1 |
| 5 | `bin/lib/versao.sh` | Modify | `da_main`; comentário do `registro_escrever` | (general) | 1 |
| 6 | `bin/sdd-open.sh` | Modify | conferência no `init`, projeto da `main`, `doctor`, ajuda | (general) | 4, 5 |
| 7 | `tests/test_f22_versao.py` | Modify | a linha do `doctor` passa a ter o `checkout publicada` | (general) | 6 |
| 8 | `README.pt-BR.md` | Modify | instalar, atualizar, quando é automático | (general) | 1 |
| 9 | `README.md` | Modify | o mesmo, em inglês | (general) | 8 |
| 10 | `docs/pt-BR/guia-do-aluno.md` | Modify | os 2 blocos de instalar e o de atualizar | (general) | 1 |
| 11 | `docs/pt-BR/quickstart.md` | Modify | instalar, atualizar, `~/sdd-open` | (general) | 1 |
| 12 | `docs/quickstart.md` | Modify | o mesmo, em inglês | (general) | 11 |
| 13 | `docs/pt-BR/upgrade.md` | Modify | comandos, assinatura, projeto da `main`, códigos | (general) | 6 |
| 14 | `docs/upgrade.md` | Modify | o mesmo, em inglês | (general) | 13 |
| 15 | `docs/cli-conventions.md` | Modify | código 2 do `init` e do `upgrade` | (general) | 6 |
| 16 | `MANIFEST.txt` | Modify | os 2 arquivos novos | (general) | 1, 2 |

**Total Files:** 16

---

## Landmines aplicáveis

Varredura rodada em 2026-12-09 com release, workflow, upgrade, registro, git, clone, README, MANIFEST, branch, push, tag, init, doctor, docs, guia, teste, bash, Windows e tempo. As entradas abaixo foram lidas inteiras.

| Landmine | Veredito | Como |
|---|---|---|
| LM-001, LM-002 (gate que confere só o texto; asserção sem vermelho antes) | ✔ tratado | os documentos são executados; o teste nasce vermelho e há sabotagens |
| LM-006 (só roda com `.git`; "bloqueou" pelo motivo errado) | ✔ tratado | pacotes com e sem `.git`; código exato e frase da classe |
| LM-009 (sabotagem apaga conserto não commitado) | ✔ tratado | commit antes; `sabotagem.sh` usa cópia |
| LM-012 (11 dígitos seguidos no pacote) | ✔ tratado | nenhum id de run nem hash inteiro nos arquivos do pacote |
| LM-013 (corte de teste por âncora) | ✔ tratado | em `test_f22_versao.py` muda 1 asserção; contagem de testes conferida |
| LM-031 (suítes em paralelo) | ✔ tratado | o gate roda em série |
| LM-037 (arquivo novo fora do MANIFEST) | ✔ tratado | item 16, no mesmo commit |
| LM-042 (plataforma perguntada com `os.name`) | ✔ tratado | usa as constantes de `tests/apoio.py`; roda `test_windows.py` |
| LM-050 (cópia de `git archive` não vê tudo) | ✔ tratado | suíte completa no checkout |
| LM-065 (revisão do DESIGN só pela leitura) | ✔ tratado | revisão fresca com execução, além do par revisor e auditor |
| LM-068 (camada nova silencia a sabotagem antiga) | ✔ tratado | a sabotagem da F51 sobre o `gh` roda de novo |
| LM-070 (editar com a suíte rodando) | ✔ tratado | edição só com a suíte parada |
| LM-073 (conferir arquivo que o teste criou) | ✔ tratado | confere a linha `assinatura:` e a versão gravadas pelo código |
| LM-007, LM-015, LM-038, LM-048, LM-059, LM-064 | N.A. | sem comparação de renomeados, programa Python novo, skill alterada, evidência do Windows, `grep` de emoji nem regravação de blob |

---

## Contrato de aceite

N.A. (1 camada): linha de comando, publicação e texto; sem camadas de app.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 16 | nenhum agente especialista no projeto |

---

## Code Patterns

### Pattern 1: O que a conferência compara

```bash
conferiveis() { # PACOTE → caminhos relativos, um por linha, de tudo o que pode chegar ao projeto
  ( cd "${1}" 2>/dev/null || exit 1
    set -- AGENTS.md.tmpl MANIFEST.txt bin sdd/fixtures sdd/config.example.yaml .agents/skills/ux-review-builder
    for e in ${SDD_ENTRADAS_PACOTE}; do set -- "$@" "sdd/${e}"; done
    for e in .agents/skills/sdd-*; do set -- "$@" "${e}"; done
    find "$@" \( -type f -o -type l \) ! -name .DS_Store 2>/dev/null | LC_ALL=C sort )
}
```

### Pattern 2: Avanço da branch

```bash
atual="$(git ls-remote --exit-code origin refs/heads/publicada)"; rc=$?
case "${rc}" in 0) atual="${atual%%[[:space:]]*}" ;; 2) atual="" ;; *) falha "não consegui ler a branch" ;; esac
if [ -n "${atual}" ]; then
  git fetch -q origin refs/heads/publicada || falha "…"
  if git merge-base --is-ancestor "${sha}" "${atual}"; then exit 0; fi          # mesma versão ou anterior
  git merge-base --is-ancestor "${atual}" "${sha}" || falha "histórias divergentes"
fi
git push origin "${sha}:refs/heads/publicada" || falha "o GitHub recusou o avanço"
```

Candidato a pattern: branch de versões publicadas (camada publicação).

---

## Data Flow

```text
1. push na main ou tag ─► testes ─► job release ─► Release vX
2. avancar-publicada.sh vX ─► publicada = commit de vX
3. aluno: clone/pull + checkout ─► git describe = vX ─► init/upgrade
4. conferência ─► registro (versao, assinatura, impressões)
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| GitHub (branch `publicada`) | `git push` no workflow | token do job, `contents: write`, que ele já tem |
| Releases do GitHub | `curl`, como na F51 | nenhuma |
| `gh` do aluno | `gh attestation verify --bundle`, como na F51 | nenhuma |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Documento executado | AT-001, AT-002: blocos extraídos, contra um repositório local com a `main` à frente | unittest | versão exata no pacote e no registro |
| Publicação | AT-003, AT-004: o script contra um repositório local (cria, avança, repete, versão anterior, divergente, push recusado por um hook) e a ordem dos passos no YAML, com mutantes | unittest | cada mutante reprova |
| Integração | AT-005 a AT-009: `sdd-open.sh` de verdade, com o `gh` e a Release de mentira da F51 | unittest | os 2 lados de cada AT; 1 arquivo alterado por grupo, 1 plantado e 1 atalho |
| Texto | AT-010: as peças nos 2 READMEs, sem a promessa antiga | unittest | todas |
| Regressão | AT-011 e as 6 suítes do gate; a suíte completa no checkout | unittest | verde |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `docs/pt-BR/quickstart.md` | `git clone -b publicada` | `git clone` | o pacote fica na `main` |
| `AT-004` | `scripts/avancar-publicada.sh` | `git push origin "${sha}:` | `git push --force origin "${sha}:` | o script força o avanço |
| `AT-006` | `bin/lib/assinatura.sh` | `set -- AGENTS.md.tmpl MANIFEST.txt bin` | `set -- MANIFEST.txt bin` | o modelo do `AGENTS.md` adulterado instala |
| `AT-009` | `bin/sdd-open.sh` | `if ! mesmas_impressoes "${tmp}/antigo" "${tmp}/novo"; then` | `if false; then` | o projeto com arquivos não publicados é aceito |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Release não saiu | o job para antes do avanço | rodar o job de novo |
| Avanço recusado ou histórias divergentes | job vermelho, com o comando | à mão, ou a versão seguinte |
| Não deu para conferir | ⚠️ com motivo e conserto; segue; registro com o motivo | o aluno, no próximo `upgrade` |
| Reprovou | 🛑 código 2, nada escrito | o aluno, depois de baixar de novo |
| Projeto da `main` com arquivos não publicados | 🛑 código 64, nada escrito | na próxima versão |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `SDD_OPEN_DL_BASE` (ambiente) | URL | o da F51 | vale também para o `init`; os testes já o apontam para uma pasta vazia |

---

## Segurança

1. **Onde mora cada segredo:** nenhum segredo novo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** o avanço usa o token do job `release`, o único com escrita; nenhuma permissão a mais.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum do catálogo. Continuam as regras da F51: extrair só depois de conferir, numa pasta temporária, sem copiar nada dela. Limite: a conferência é feita pelo próprio pacote; um `sdd-open.sh` adulterado pode mentir. Quem quer a prova de fora usa os passos à mão do README.

---

## Desempenho

N.A. — sem banco. O `init` ganha até 2 downloads (2 MB) com teto de 60 s cada; o Build mede (meta: 30 s).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | 1 linha por resultado no terminal; `::notice::` ou `::error::` no job |
| Metrics | N.A. |
| Tracing | a linha `assinatura:` do registro |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | design-agent | Versão inicial |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ASSINATURA_INSTALACAO.md`
