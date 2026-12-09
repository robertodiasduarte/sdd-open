# DESIGN: Assinatura das skills publicadas (F51)

> Technical design for implementing Assinatura das skills publicadas

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS |
| **Date** | 2026-12-09 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_ASSINATURA_SKILLS.md](./DEFINE_ASSINATURA_SKILLS.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 PUBLICAR (GitHub Actions, job release, permissões contents/id-token/attestations: write)
 ┌───────────────┐   ┌──────────────────┐   ┌───────────────────────────┐   ┌──────────────────────────┐
 │ montar pacote │ → │ SHA256SUMS.txt   │ → │ attest-build-provenance   │ → │ criar a Release          │
 │ (tar.gz/zips) │   │ (já existe)      │   │ subject-checksums         │   │ + atestado.sigstore.json │
 └───────────────┘   └──────────────────┘   │ → bundle-path             │   │ + notas (notas-assinatura│
                                            └─────────────┬─────────────┘   │   .py) antes das automát.)│
                         falhou ⇒ o job para ─────────────┘                 └──────────────────────────┘

 CONFERIR NO upgrade (bin/sdd-open.sh → bin/lib/assinatura.sh), depois do plano e antes do [y/N]
 ┌──────────────┐  sem gh / gh sem --bundle / versão sem Release / sem rede ⇒ ⚠️ não conferida, segue
 │ versão vX do │──► curl <DL_BASE>/vX/sdd-open-vX.tar.gz + atestado.sigstore.json  (pasta temporária)
 │ pacote       │──► gh attestation verify <tar.gz> --repo robertodiasduarte/sdd-open --bundle <atestado>
 └──────────────┘      --signer-workflow robertodiasduarte/sdd-open/.github/workflows/release.yml
                    ──► tar -xzf (só depois de conferido) → instalaveis|impressoes  ==  ${tmp}/novo ?
                         sim ⇒ ✅ conferida, segue · não ⇒ 🛑 exit 2, nada escrito
                    ──► registro: linha "assinatura: …" gravada junto com a versão

 CONFERIR À MÃO (aluno): README / notas → gh attestation verify <arquivo> --repo … --bundle atestado.sigstore.json
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Passo do atestado (`release.yml` do `sdd-open`, `release.yml` e `auto-release.yml` do Starter) | assina o `SHA256SUMS.txt` antes da Release e entrega o arquivo do atestado | GitHub Actions, `actions/attest-build-provenance` v4.2.2 |
| `scripts/starter/raiz/scripts/notas-assinatura.py` | escreve a versão curta do texto do aluno, 1 comando por arquivo do `SHA256SUMS.txt` | Python 3.9 stdlib |
| `bin/lib/assinatura.sh` | baixa, confere, compara e devolve o resultado ao `upgrade` | bash 3.2, `curl`, `gh`, `tar` |
| `upgrade` e `registro_escrever` | chamam a conferência, param na reprovação, gravam a linha `assinatura:` | bash 3.2 |
| Seção do README (Starter, `sdd-open` pt-BR e inglês) | o texto completo aprovado na UX review | Markdown |

---

## Key Decisions

### Decision 1: Atestado do GitHub sobre o SHA256SUMS.txt, antes da Release

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o hash sozinho não prova origem; a investigação escolheu o atestado sem chave guardada, e a prova da seção 10 mostrou que ele funciona com os 2 jeitos de publicar.
**Choice:** em cada job que publica, um passo `actions/attest-build-provenance@4d101475d8b20a2381f78447822ac1eab6504dd8 # v4.2.2` com `subject-checksums: dist/SHA256SUMS.txt`, **antes** do passo que cria a Release, e um passo que copia `steps.<id>.outputs.bundle-path` para `dist/atestado.sigstore.json`, que sobe com os outros arquivos. O job ganha `id-token: write` e `attestations: write`; só o job que publica (os outros continuam só leitura).
**Rationale:** passos de um job rodam em ordem e um passo que falha para o job; sem `continue-on-error` e sem `if: always()` depois dele, uma falha no atestado nunca deixa uma Release sem assinatura. Assinar o `SHA256SUMS.txt` faz cada arquivo listado virar sujeito do atestado (provado: os 2 zips do teste conferem).
**Alternatives Rejected:** 1. `subject-path: dist/*` — rejeitada porque o `SHA256SUMS.txt` já é a lista canônica do que foi publicado, e um arquivo novo em `dist/` (o próprio atestado) entraria sem querer · 2. assinar depois de publicar — rejeitada porque deixaria a Release no ar sem assinatura se o passo falhasse.
**Consequences:** a Release ganha um ponto de falha (serviço do Sigstore fora ⇒ a Release não sai) · ganhamos origem conferível sem chave para guardar.

### Decision 2: O atestado vai como arquivo da Release e todo comando usa --bundle

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o `gh attestation verify` exige login; com `--bundle`, não (provado).
**Choice:** a Release publica `atestado.sigstore.json`; o README, as notas e o `upgrade` usam `--bundle atestado.sigstore.json`.
**Rationale:** o aluno não precisa de conta no GitHub, e o `upgrade` funciona igual com o `gh` logado ou não.
**Alternatives Rejected:** 1. ensinar `gh auth login` — rejeitada porque cria uma conta só para conferir · 2. os 2 caminhos no texto — rejeitada na UX review (lente L2: um caminho só).
**Consequences:** o aluno baixa 1 arquivo a mais · ganhamos uma conferência que não depende de login.

### Decision 3: Um gerador de notas só, que mora com o Starter

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** os 2 repositórios precisam das notas curtas, e o Starter só recebe o que está em `scripts/starter/raiz/`.
**Choice:** `scripts/starter/raiz/scripts/notas-assinatura.py --repo <dono/repo> --readme <url> [--tar] <SHA256SUMS.txt>` escreve o Markdown no stdout. O workflow do `sdd-open` chama o mesmo arquivo por esse caminho; o `gerar-starter.py` já copia `raiz/scripts/*` para o Starter. A Release recebe o texto por `--notes-file` junto com `--generate-notes` (`gh`) e por `body_path` junto com `generate_release_notes: true` (`softprops`): a API do GitHub põe o texto dado antes das notas automáticas.
**Rationale:** uma cópia só do texto curto; o teste do AT-009 roda o mesmo arquivo que os 2 workflows rodam.
**Alternatives Rejected:** 1. o texto escrito no YAML de cada workflow — rejeitada: 3 cópias, e o comando por arquivo exige laço · 2. um script em `scripts/` do `sdd-open` e outro no Starter — rejeitada: 2 cópias para manter iguais.
**Consequences:** o `sdd-open` depende de um arquivo de dentro de `scripts/starter/raiz/` · ganhamos uma fonte só.

### Decision 4: O upgrade baixa a Release da sua versão, confere e compara com a pasta

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o `upgrade` roda de dentro de uma pasta (clone ou pacote extraído) e o atestado cobre o `.tar.gz` (decisão do Roberto no Define).
**Choice:** `bin/lib/assinatura.sh` com `assinatura_conferir <vk> <tmp>` chamado no `upgrade` depois do teste de EM DIA e antes da linha "Nada que você editou será tocado" (o `--dry-run` também mostra o resultado). Ordem: (1) `vk` com `-N-g` ⇒ não conferida, "versão sem Release"; (2) sem `gh` ⇒ "sem gh"; (3) `gh attestation verify --help` sem `--bundle` **ou** sem `--signer-workflow` ⇒ "gh antigo" (nota N2 da revisão D1); (4) `curl -fsSL --max-time 60` de **cada um dos 2 arquivos**, o `.tar.gz` e o `atestado.sigstore.json`, de `${SDD_OPEN_DL_BASE:-https://github.com/robertodiasduarte/sdd-open/releases/download}/<vk>/`, para nomes fixos na pasta temporária: exit 22 (HTTP ≥ 400) em qualquer um ⇒ "versão sem Release", outro erro ou sem `curl` ⇒ "sem rede"; só com os 2 baixados o `gh` roda (nota N1 da revisão D1: falha no download do atestado nunca é reprovação); (5) `gh attestation verify … --bundle … --signer-workflow robertodiasduarte/sdd-open/.github/workflows/release.yml` ≠ 0 ⇒ reprovou (assinatura); (6) `tar -xzf` na pasta temporária, `instalaveis | impressoes` da pasta extraída comparado com `${tmp}/novo` ⇒ diferença ⇒ reprovou (pasta difere), com até 3 nomes. Reprovou ⇒ `die … 2` antes de qualquer escrita. A variável `ASSINATURA_LINHA` guarda `conferida` ou `não conferida (<motivo>)` para o registro.
**Rationale:** reusa a lista de instaláveis e as impressões que o `upgrade` já calcula; o `.gitattributes` força LF em todo checkout, então um clone limpo na tag tem as mesmas impressões do `.tar.gz` (A-002, provado no Build). Decidir pelo código de saída do `gh`: ele não imprime nada fora da tela.
**Alternatives Rejected:** 1. conferir só o clone pelo git — rejeitada pelo Roberto no Define (não usa a assinatura) · 2. instalar a partir do `.tar.gz` baixado — rejeitada: mudaria o `upgrade` inteiro e o caso do clone entre versões.
**Consequences:** o `upgrade` passa a usar a rede (2 MB, teto de 60 s por arquivo) · ganhamos conferência no caminho principal sem nenhuma ação do aluno.

### Decision 5: Código de saída 2 para a reprovação

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o AT-005 pede um código diferente de 0, 1 e 64, que o `upgrade` já usa.
**Choice:** `2`, documentado no `upgrade.md` (pt-BR e inglês) e na ajuda do `sdd-open.sh`.
**Rationale:** nos scripts do projeto, 2 já quer dizer "reprovou" (`roadmap-gravar.sh`, `verify-gate.sh`).
**Alternatives Rejected:** 1. reusar o 1 — rejeitada: 1 é "rode de novo, ele retoma", o oposto do que se quer aqui.
**Consequences:** quem chama o `upgrade` num script vê um código novo · ganhamos uma reprovação que não se confunde com falha de escrita.

### Decision 6: As suítes ficam sem rede pelo ambiente de teste

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** as suítes atuais rodam o `upgrade` com versões inventadas (v9.8.7); com a mudança, cada uma tentaria a rede.
**Choice:** o `Sandbox` de `tests/apoio.py` põe `SDD_OPEN_DL_BASE` numa pasta local que não existe (`file://<tmp>/sem-release`); o `curl` falha na hora (exit 37) e o `upgrade` segue com "não conferida (sem rede)". Os testes novos apontam a variável para uma Release de mentira montada numa pasta e põem um `gh` de mentira no `PATH`.
**Rationale:** nenhuma asserção antiga muda (AT-010) e nenhum teste depende da rede, salvo o AT-007, que é a prova real.
**Alternatives Rejected:** 1. uma chave para desligar a conferência — rejeitada no Define (D-07) · 2. deixar a rede — rejeitada: lento e instável no CI.
**Consequences:** o `upgrade` aceita uma variável de ambiente para o endereço (só muda de onde baixa; a conferência continua exigindo o atestado do workflow oficial) · ganhamos suítes herméticas.

### Decision 7: O texto do aluno é o aprovado na UX review, literal

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** a UX review gravou o texto final em `UX_REVIEW_ASSINATURA_SKILLS.md` › "Content and Copy Guidance".
**Choice:** o Build copia as seções literalmente: o README do Starter troca a seção do `shasum` pela nova; os 2 READMEs do `sdd-open` ganham a seção com as 3 trocas; `upgrade.md` (pt-BR e inglês) e o guia do aluno ganham 1 linha com o link; as mensagens do `upgrade` saem da tabela da revisão.
**Rationale:** o AT-008 confere as peças; mudar a redação no Build anularia a revisão.
**Alternatives Rejected:** 1. reescrever no Build — rejeitada pelo motivo acima.
**Consequences:** qualquer mudança de texto volta à UX review · ganhamos um texto revisado uma vez só.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f51_assinatura.py` | Create | AT-001 a AT-009, uma classe por AT; nasce vermelho | (general) | None |
| 2 | `tests/apoio.py` | Modify | `SDD_OPEN_DL_BASE` sem rede no `Sandbox` (Decision 6) | (general) | None |
| 3 | `.github/workflows/release.yml` | Modify | permissões, passo do atestado, cópia do atestado, notas, `atestado.sigstore.json` na Release | (general) | 4 |
| 4 | `scripts/starter/raiz/scripts/notas-assinatura.py` | Create | gerador das notas curtas | (general) | 1 |
| 5 | `scripts/starter/raiz/.github/workflows/release.yml` | Modify | o mesmo do item 3, com a `softprops` | (general) | 4 |
| 6 | `scripts/starter/raiz/.github/workflows/auto-release.yml` | Modify | o mesmo do item 3, no job `release` | (general) | 4 |
| 7 | `bin/lib/assinatura.sh` | Create | `assinatura_conferir` (Decision 4) | (general) | 1 |
| 8 | `bin/lib/versao.sh` | Modify | `registro_escrever` aceita a linha `assinatura:` | (general) | 1 |
| 9 | `bin/sdd-open.sh` | Modify | carrega a lib, chama a conferência no `upgrade`, passa a linha ao registro, código 2 na ajuda | (general) | 7, 8 |
| 10 | `scripts/starter/raiz/README.md` | Modify | seção nova no lugar da do `shasum` | (general) | 1 |
| 11 | `README.pt-BR.md` | Modify | seção nova (variante `sdd-open`) | (general) | 1 |
| 12 | `README.md` | Modify | a mesma seção, em inglês | (general) | 1 |
| 13 | `docs/pt-BR/upgrade.md` | Modify | a conferência, a linha do registro, o código 2, o link | (general) | 9 |
| 14 | `docs/upgrade.md` | Modify | o mesmo, em inglês | (general) | 9 |
| 15 | `docs/pt-BR/guia-do-aluno.md` | Modify | 1 linha com o link | (general) | 11 |
| 16 | `MANIFEST.txt` | Modify | os 3 arquivos novos (1, 4, 7) | (general) | 1, 4, 7 |

**Total Files:** 16

---

## Landmines aplicáveis

Varredura rodada em 2026-12-09 com os termos release, workflow, upgrade, registro, tar, curl, README, gh, MANIFEST, git archive, attest, notas, rede, teste: 18 achadas, 7 aplicáveis.

| Landmine | Veredito | Como |
|---|---|---|
| LM-006 (script que só roda com `.git`; asserção de "bloqueou" pelo motivo errado) | ✔ tratado | os testes montam o pacote com `copia_pacote` (sem `.git`) e conferem o exit exato **e** a frase da classe (`não confere com a assinatura`, `diferem do pacote publicado`) |
| LM-012 (11 dígitos seguidos barrados pelo publish-gate) | ✔ tratado | o pino `4d101475d8b20a2381f78447822ac1eab6504dd8` não tem 11 dígitos seguidos; nenhum id de run citado em comentário |
| LM-031 (suítes em paralelo derrubam teste de tempo) | ✔ tratado | o gate roda as 6 suítes em série (`&&`) |
| LM-037 (arquivo novo sem linha no MANIFEST) | ✔ tratado | item 16 do manifest, commitado antes do gate |
| LM-050 (gate na cópia de `git archive` não vê o que fica fora do pacote) | ✔ tratado | o Build roda também a suíte completa no checkout |
| LM-070 (editar com a suíte rodando) | ✔ tratado | o Build edita só com a suíte parada |
| LM-073 (conferir arquivo que o próprio teste criou) | ✔ tratado | o AT-004 confere a linha `assinatura: conferida` que só o código novo escreve, e o exit |
| LM-013, LM-026, LM-027, LM-035, LM-038, LM-045, LM-047, LM-049, LM-053, LM-055, LM-061 | N.A. | nenhuma skill muda de texto ou versão (035, 038, 053, 055, 061); nenhuma pasta nova em `sdd/` (045); o `tar` que monta o pacote roda no Linux do CI (047); nenhum corte de teste por âncora (013); nenhum contrato "não exigir X" (026); sem simulação da web (027); sem migração de documentos (049) |

---

## Contrato de aceite

N.A. (1 camada): a feature é de publicação e linha de comando, sem camadas de app; o aceite foi negociado no Define e na UX review.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 16 | nenhum agente especialista no projeto; o Build faz direto |

---

## Code Patterns

### Pattern 1: Passo do atestado antes da Release

```yaml
    permissions:
      contents: write       # criar a tag e a Release
      id-token: write       # o atestado (Sigstore, sem chave guardada)
      attestations: write
    steps:
      # … montar dist/ e dist/SHA256SUMS.txt (como hoje) …
      - name: Attest (antes da Release)
        id: attest
        uses: actions/attest-build-provenance@4d101475d8b20a2381f78447822ac1eab6504dd8 # v4.2.2
        with:
          subject-checksums: dist/SHA256SUMS.txt
      - name: Atestado e notas
        run: |
          cp "${{ steps.attest.outputs.bundle-path }}" dist/atestado.sigstore.json
          python3 scripts/<…>/notas-assinatura.py --repo robertodiasduarte/<repo> --readme <url> dist/SHA256SUMS.txt > dist/NOTAS.md
      # … criar a Release com dist/atestado.sigstore.json e as notas …
```

### Pattern 2: Conferência no upgrade (esqueleto)

```bash
# assinatura_conferir VK TMP → 0 conferida ou não conferida (ASSINATURA_LINHA preenchida) · 2 reprovou (ASSINATURA_ERRO)
assinatura_conferir() {
  local vk="${1}" d="${2}/assinatura" base="${SDD_OPEN_DL_BASE:-${SDD_DL_PADRAO}}" rc
  case "${vk}" in *-*-g*) assinatura_nao "versão sem Release" "a versão ${vk} do clone não tem Release"; return 0 ;; esac
  command -v gh >/dev/null 2>&1 || { assinatura_nao "sem gh" "o gh não está instalado"; return 0; }
  ajuda="$(gh attestation verify --help 2>&1)"
  case "${ajuda}" in *--bundle*) ;; *) assinatura_nao "gh antigo" "…"; return 0 ;; esac
  case "${ajuda}" in *--signer-workflow*) ;; *) assinatura_nao "gh antigo" "…"; return 0 ;; esac
  mkdir -p "${d}" || { assinatura_nao "sem rede" "…"; return 0; }
  for par in "p.tar.gz sdd-open-${vk}.tar.gz" "a.json atestado.sigstore.json"; do
    set -- ${par}
    curl -fsSL --max-time 60 -o "${d}/${1}" "${base}/${vk}/${2}"; rc=$?
    # 22 = HTTP >= 400 ⇒ sem Release; outro (ou sem curl) ⇒ sem rede; nunca reprovação
    [ "${rc}" = 0 ] || { if [ "${rc}" = 22 ]; then assinatura_nao "versão sem Release" "…"; else assinatura_nao "sem rede" "…"; fi; return 0; }
  done
  gh attestation verify "${d}/p.tar.gz" --repo robertodiasduarte/sdd-open --bundle "${d}/a.json" \
     --signer-workflow robertodiasduarte/sdd-open/.github/workflows/release.yml >/dev/null 2>&1 || { ASSINATURA_ERRO=assinatura; return 2; }
  tar -xzf "${d}/p.tar.gz" -C "${d}" && instalaveis "${d}/sdd-open-${vk}" | impressoes "${d}/sdd-open-${vk}" > "${d}/pub"
  # comparar com ${2}/novo; diferença ⇒ ASSINATURA_ERRO=pasta; return 2
}
```

Candidato a pattern: conferência de pacote publicado (camada CLI).

---

## Data Flow

```text
tag vX ─► job release ─► dist/{pacote, SHA256SUMS.txt} ─► atestado (Sigstore, registro público)
                                                     └► dist/atestado.sigstore.json + NOTAS.md ─► Release
aluno ─► Release ─► {arquivo, atestado.sigstore.json} ─► gh attestation verify --bundle ─► ✓ / qualquer outra
upgrade ─► Release vX ─► pasta temporária ─► gh (exit) ─► impressões == ${tmp}/novo ─► segue | exit 2
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| Sigstore / atestados do GitHub | `actions/attest-build-provenance` no workflow | OIDC do job (`id-token: write`), sem chave guardada |
| Releases do GitHub | `curl` em `releases/download/<tag>/<arquivo>` | nenhuma (repositório público) |
| `gh` do aluno | `gh attestation verify --bundle` | nenhuma (sem login) |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Estrutura | AT-001, AT-002, AT-003: leitor de passos do YAML (stdlib) sobre os 3 workflows, mais 1 mutante por regra | unittest | cada mutante reprova |
| Integração | AT-004, AT-005, AT-006: `upgrade` de verdade, pacote de `copia_pacote` com VERSION carimbado, `gh` de mentira (sai 0/1; ajuda com ou sem `--bundle` e `--signer-workflow`), Release de mentira numa pasta (`file://`) | unittest | os 2 lados de cada AT; matriz dos 4 motivos, com "gh antigo" sem `--signer-workflow` e "versão sem Release" com o `.tar.gz` presente e o atestado ausente |
| Real (rede) | AT-007: o comando do README do Starter, com o repositório e o zip do teste, `gh` real | unittest + `gh` | original 0; 1 byte, recompactado e "Source code" ≠ 0 |
| Texto | AT-008: as peças do texto nos 3 READMEs; nenhuma frase de promessa ("é segura", "é seguro", "is safe", "garante") fora da frase do limite | unittest | todas as peças nos 3 |
| Gerador | AT-009: `notas-assinatura.py` sobre um `SHA256SUMS.txt` de fixture com 3 linhas | unittest | 3 comandos, os falsos alarmes, o link |
| Regressão | AT-010: as 5 suítes, sem asserção alterada; o Build roda também a suíte completa | unittest | verde |

Gate composto: o `cmd` do DEFINE roda `test_f51_assinatura.py` (uma classe por AT, nome `AT001_…`) e as 5 suítes.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-003 | `.github/workflows/release.yml` | `subject-checksums: dist/SHA256SUMS.txt` | `subject-checksums: dist/SHA256SUMS.txt`<br>`        continue-on-error: true` | AT003 vermelho: o atestado pode falhar e a Release sair |
| AT-005 | `bin/lib/assinatura.sh` | `ASSINATURA_ERRO=assinatura; return 2` | `ASSINATURA_ERRO=assinatura; return 0` | AT005 vermelho: o `upgrade` escreveu com a assinatura reprovada |
| AT-001 | `.github/workflows/release.yml` | `attestations: write` | `attestations: read` | AT001 vermelho: sem permissão de atestado |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Atestado falha no workflow | o job para; nenhuma Release | não (rodar o workflow de novo) |
| Sem `gh`, `gh` antigo, sem rede, versão sem Release | ⚠️ 1 linha com o motivo e o conserto; segue; registro com `não conferida (<motivo>)` | não |
| Assinatura reprova | 🛑 exit 2, nada escrito, conserto na linha `→` | o aluno, depois de baixar de novo |
| Pasta difere do publicado | 🛑 exit 2, até 3 nomes, nada escrito | o aluno, depois de desfazer a edição ou baixar de novo |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `SDD_OPEN_DL_BASE` (ambiente) | URL | `https://github.com/robertodiasduarte/sdd-open/releases/download` | de onde o `upgrade` baixa o pacote e o atestado; os testes apontam para uma pasta; a conferência continua exigindo o workflow oficial |

---

## Segurança

1. **Onde mora cada segredo:** nenhum segredo novo; o atestado usa o token OIDC do próprio job, que expira com ele.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** o job que publica recebe `id-token: write` e `attestations: write`, só ele; os jobs de teste continuam só leitura. O `upgrade` não usa credencial (download público, `gh` sem login).
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum item do catálogo; a restrição do Define vira decisão: o `.tar.gz` só é extraído depois de conferido, dentro da pasta temporária do `upgrade` (`${tmp}/assinatura`), e nada dele é copiado ao projeto; a pasta temporária é apagada no fim (o `upgrade` já limpa as sobras com mais de 1 dia, e a conferência apaga a sua ao sair, inclusive na reprovação). O `--signer-workflow` fixa o workflow que pode ter assinado, além do repositório.

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE). Rede: 2 downloads (2 MB e alguns KB) com teto de 60 s cada; o Build mede o tempo total da conferência (meta ≤ 30 s, critério de sucesso do DEFINE).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | 1 linha no terminal do `upgrade` por resultado; a linha `assinatura:` no registro guarda o último |
| Metrics | N.A. |
| Tracing | o registro público do Sigstore guarda cada atestado (repositório, workflow, commit) |

---

## Advisor Ledger

Revisão adversarial D1 (EXTERNAL_REVIEW_20261209-083655): revisor codex (gpt-6.1-sol) e auditor openrouter deepseek-v4-flash; o auditor saiu fora do formato (aspas sem escape no JSON), mas as 2 notas dele foram lidas e julgadas.

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| 1 | N1 (auditor) — o esqueleto não baixa o `atestado.sigstore.json`; a falha seria lida como reprovação | HIGH | APLICADA | Decision 4 e Pattern 2: os 2 arquivos baixados num laço, falha de download ⇒ não conferida; teste do Build `AT006…test_sem_atestado_na_release_nao_conferida` |
| 2 | N2 (auditor) — `--signer-workflow` sem conferir se o `gh` o aceita; `gh` antigo daria reprovação falsa | HIGH | APLICADA | Decision 4 e Pattern 2: a ajuda precisa ter `--bundle` e `--signer-workflow`, senão "gh antigo"; teste do Build `AT006…test_gh_sem_signer_workflow_nao_conferida` |
| 3 | Revisor (codex): 0 achados; aprovado com ressalvas (implementação ainda não existe) | — | REBATIDA_ESCOPO | o diff da rodada D1 é só DEFINE e DESIGN; a implementação é revisada na revisão do código do Build |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | design-agent | Versão inicial |
| 1.1 | 2026-12-09 | design-agent | Revisão D1: notas N1 e N2 do auditor aplicadas na Decision 4 e no Pattern 2 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ASSINATURA_SKILLS.md`
