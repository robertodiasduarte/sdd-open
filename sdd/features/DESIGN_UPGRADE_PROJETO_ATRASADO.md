# DESIGN: UPGRADE_PROJETO_ATRASADO — projeto atrasado chega à versão atual (F73)

> Como construir o que o `DEFINE_UPGRADE_PROJETO_ATRASADO.md` contratou: o motor do `upgrade` fica como está (o salto
> já funciona); entram a parada do pacote atrasado no `upgrade` e no `init`, o leitor `decisoes --na-ficha`, a receita
> na `sdd-roadmap`, a página "Atualize seu SDD Open" e o teste que monta o projeto da tag v2.47.2.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | UPGRADE_PROJETO_ATRASADO (frente F73) |
| **Código** | F73.1 |
| **Date** | 2026-12-14 |
| **Author** | design-agent (pipeline autônomo) |
| **DEFINE** | [DEFINE_UPGRADE_PROJETO_ATRASADO.md](./DEFINE_UPGRADE_PROJETO_ATRASADO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 pessoa ──► bash <pacote>/bin/sdd-open.sh upgrade|init
                 │
                 ├─ versao_do_pacote (bin/lib/versao.sh)          → vk (v2.47.2 / v2.55.1-31-g… / desconhecida)
                 ├─ pacote_em_dia VERBO   (NOVO, bin/sdd-open.sh)
                 │     └─ bash <pacote>/sdd/bin/versao-nova.sh --raiz <projeto> --atual vk --curto
                 │          10 → 🛑 pacote atrasado, exit 64, nada escrito (conserto: clone | Release)
                 │          20 → ℹ️ não conferida, segue        30 → segue calado       0 → segue
                 ├─ (upgrade) classificação pelo estado final do pacote (F22, sem mudança)
                 └─ (init) plano + assinatura + aplicar (sem mudança)

 agente (sdd-roadmap, modo "Decisões que estão nas fichas")
        ├─ bash sdd/bin/roadmap.sh decisoes --na-ficha [<ID>]   (NOVO, só leitura, branch padrão)
        │     → "<ID> · <k> · <texto>" por item de "## Decisões" + "<ID>: <n> decisão(ões) no registro …"
        ├─ compara com roadmap.sh decisoes <ID> (o que já está gravado não volta)
        └─ para cada item, um por vez: roadmap-gravar.sh decisao <ID> --texto … (sem --push) → OK → --push

 CI (publish-gate.yml, unittest discover) ──► tests/test_f73_upgrade_atrasado.py
        git archive v2.47.2 → init → edita 1 arquivo → upgrade da árvore → confere registro, .novo, git
        → remoto local com a fila → decisao --push → decisoes --checar sdd/decisoes/F1.md
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `pacote_em_dia` | para `upgrade` e `init` de pacote atrasado antes de escrever | bash 3.2, reusa `versao-nova.sh` |
| `decisoes --na-ficha` | lista o texto de `## Decisões` das fichas da padrão | Python 3.9 dentro do `roadmap.sh` |
| Receita da `sdd-roadmap` | conduz a passagem para o registro, uma por vez com OK | texto de skill |
| Página "Atualize seu SDD Open" | aviso a quem não roda o doctor, com texto pronto | markdown, 2 idiomas |
| Teste do salto | prova v2.47.2 → atual em todo push | `unittest`, `git archive` |

---

## Key Decisions

### Decision 1: O pacote atrasado reusa o `versao-nova.sh` do próprio pacote
| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** o upgrade e o init não sabem se o pacote de onde rodam é o publicado mais recente.

**Choice:** função `pacote_em_dia <verbo>` em `bin/sdd-open.sh`: roda o `sdd/bin/versao-nova.sh` do pacote com
`--raiz <projeto> --atual <versão do pacote> --curto` (código no Pattern 1). Exit 10 ⇒ `die` com exit 64: `este pacote (<vk>) está atrás da
última versão publicada (<v>): o <verbo> instalaria a versão velha. Nada foi escrito.` e o conserto (clone ⇒ `git -C
<pkg> fetch, depois git -C <pkg> checkout publicada, depois git -C <pkg> pull, depois rode o mesmo comando de novo`;
pasta ⇒ `baixe o pacote em <SDD_RELEASES_URL>/tag/<v> e rode o mesmo comando da pasta nova`; os dois terminam com
`para seguir com este pacote assim mesmo: SDD_OPEN_CHECK_UPDATES=0`). Exit 20 ⇒ `info "versão do pacote: não
conferida — <motivo>; o <verbo> segue"`. 30 e 0 ⇒ nada. Pacote sem `versao-nova.sh` ou versão `desconhecida` ⇒ nada.

**Rationale:** a mesma consulta que o doctor já faz (anônima, 5 s, desligável, a "última publicada" da ponta da
`publicada`); nenhuma regra nova de rede.

**Alternatives Rejected:** 1. comparar com o registro do projeto — rejeitada porque o projeto atrasado é justamente
o que tem versão velha · 2. `git fetch` no clone — rejeitada porque escreveria no clone e pediria credencial.

**Consequences:** sem rede, o caso continua possível (vira ℹ️); com a checagem desligada, a pessoa escolheu.

### Decision 2: Onde a checagem roda
| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** "antes de escrever" e cedo o bastante para não gastar o plano.

**Choice:** no `upgrade`, logo depois de `vk` conhecido e de `tem_sha256` (antes da pasta temporária); no `init`,
antes de `say "${VERBO} — plano"`, só quando `VERBO=init`. Vale também com `--dry-run` (a simulação mostra o mesmo
bloqueio que o comando real teria).

**Rationale:** nenhuma escrita acontece antes; o `--dry-run` é o 1º comando que a página e o doctor mandam rodar.

**Alternatives Rejected:** 1. depois do plano — rejeitada porque mostraria um plano para a versão velha.

**Consequences:** no `init` de um projeto já em dia (EM DIA), a checagem roda mesmo assim (uma consulta a mais).

### Decision 3: O leitor `decisoes --na-ficha`
| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** decisões antigas estão no texto livre da ficha, que a v2.47 escrevia; nada as lista.

**Choice:** `roadmap.sh decisoes --na-ficha [<ID>]`, no mesmo laço de opções do `roadmap.sh`. Lê a fila e as fichas
da branch padrão pelo mesmo caminho do `ficha <ID>`; para cada frente (ou só a `<ID>`), pega o corpo entre
`## Decisões` e o próximo `## `, tira os comentários HTML (`<!-- … -->`, também de várias linhas) e divide em itens:
cada marcador (`- `, `* `, `1. `) começa um item, e as linhas seguintes do mesmo parágrafo se juntam a ele; parágrafo
sem marcador é um item. Espaços repetidos viram um. Imprime `<ID> · <k> · <texto>` e, por frente com item,
`<ID>: <n> decisão(ões) no registro sdd/decisoes/<ID>.md` (n = linhas `- DEC-` do arquivo na padrão; 0 sem arquivo).
Exit 0 com item; 10 sem item (`RESULTADO: NADA A FAZER`); 11 sem fila; 64 `<ID>` fora do molde, ou `--na-ficha` com
`--checar`.

**Rationale:** mecânico e testável; a comparação semântica (já gravada ou não) é do agente, com o OK da pessoa.

**Alternatives Rejected:** 1. só texto na skill, o agente lê as fichas — rejeitada porque o agente com pressa pula
fichas; 2. o leitor esconder o que já está no registro por texto igual — rejeitada porque o texto gravado é
reescrito numa frase e nunca bate letra por letra.

**Consequences:** a pessoa vê a contagem do registro ao lado e decide; nada é gravado pelo leitor.

### Decision 4: A receita na `sdd-roadmap`, sem pergunta nova no formato `[Dn]`
| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** LM-044 e LM-063: uma pergunta nova `**…?**` muda a contagem fixa do `test_decisoes_lint`.

**Choice:** modo novo `### Decisões que estão nas fichas` (depois de "Revisão semanal"), em prosa, apontando "a regra
de toda gravação" (que já pede o OK) — sem bloco `**Sua decisão**` novo. Uma linha na tabela "Como falar"/modos não é
necessária. Versão `1.8.0` → `1.9.0`. A skill tem 330 linhas (teto 500, LM-038): o modo cabe em até 12 linhas.

**Rationale:** o OK já existe na regra de toda gravação; repetir o molde de pergunta só mexe na contagem.

**Alternatives Rejected:** 1. passo do `upgrade` — rejeitada (D2: o upgrade não commita; DEC-3).

**Consequences:** o modo cita `--decidida --por <primeiro nome ou papel>` (G14) e nunca editar a ficha.

### Decision 5: O teste do salto monta a tag v2.47.2 e falha no CI sem ela
| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** AT-001 a AT-003; o molde é `PacoteReal.test_upgrade_de_v2_12_1` (F22), que pula sem a tag.

**Choice:** `tests/test_f73_upgrade_atrasado.py`, classe `SaltoDaV2472(Sandbox)`: `git archive --prefix=sdd-open-v2.47.2/
v2.47.2` do `RAIZ`, `init --yes --vendors claude` com o pacote velho (o `tests/apoio.py` já desliga a checagem e a
rede), commit, edição de `.agents/skills/sdd-roadmap/SKILL.md` (que mudou depois da v2.47.2 e não é o gravador),
commit, `upgrade --yes` com `RAIZ/bin/sdd-open.sh`. Sem a tag: `GITHUB_ACTIONS=true` ⇒ `self.fail(...)`; fora ⇒
`skipTest(motivo)`. Windows ⇒ `skipIf(*SEM_PACOTE_ANTIGO)` não vale (a v2.47.2 roda no Git Bash); pula só se o
`init` velho não rodar, dizendo isso. O AT-002 monta remoto local (bare) com `roadmap-gravar.sh criar` e `incluir`
(fila mínima com F1), `decisao F1 --texto ... --push`, `git fetch`, e confere `roadmap.sh decisoes --checar` no
arquivo lido do remoto (`git show origin/main:sdd/decisoes/F1.md` para um arquivo temporário).

**Rationale:** o mesmo caminho do aluno, a versão da RDD, nada copiado da RDD.

**Alternatives Rejected:** 1. fixture congelada no repositório — rejeitada porque duplicaria 350 arquivos do pacote.

**Consequences:** o teste leva ~10–20 s; roda em todo push (o `publish-gate.yml` faz `fetch-depth: 0`).

### Decision 6: A página e o texto pronto
| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** AT-008; quem não roda o doctor precisa de um endereço para mandar.

**Choice:** `docs/pt-BR/atualize-seu-sdd-open.md` e `docs/update-your-sdd-open.md` (cada uma com o link da outra na
2ª linha, como as outras páginas): 1. Como saber a sua versão (`sdd/open-instalado.txt`, linha `versao:`; o doctor);
2. Os comandos (os 5 do `upgrade.md`, iguais); 3. O que acontece com o que você editou (a tabela curta); 4. Instalado
antes da v2.55.0 (sem linha de abertura até o 1º upgrade); 5. Pacote atrasado (a parada e o conserto); 6. Texto
pronto para avisar os alunos (um bloco `text`, até 600 caracteres, com o link da página). `upgrade.md` nos 2 idiomas
ganha a seção "Pacote atrasado" e uma linha com o link da página nova.

**Rationale:** um endereço curto que serve de mensagem; o texto mede-se no teste.

**Alternatives Rejected:** 1. só o `upgrade.md` — rejeitada porque é página de referência, longa para um aviso.

**Consequences:** os blocos de comandos de atualizar são conferidos pelo `test_f55_assinatura_instalacao`
(`ATUALIZAR`): a página nova **não** repete o bloco de 5 comandos; ela aponta para `upgrade.md#os-comandos` e
traz só o `--dry-run` e o `upgrade` (o build confere a lista `ATUALIZAR` antes).

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---------|------|-----------|--------------|
| 1 | `bin/sdd-open.sh` | Modify | `pacote_em_dia` e as chamadas no `upgrade` e no `init` (Decisions 1, 2) | — |
| 2 | `sdd/bin/roadmap.sh` | Modify | `decisoes --na-ficha [<ID>]` e o uso (Decision 3) | — |
| 3 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | modo "Decisões que estão nas fichas", versão 1.9.0 (Decision 4) | 2 |
| 4 | `docs/pt-BR/fronts-queue.md` | Modify | uma linha do `decisoes --na-ficha` junto de `decisoes --checar` | 2 |
| 5 | `docs/fronts-queue.md` | Modify | a mesma linha em inglês | 2 |
| 6 | `docs/pt-BR/atualize-seu-sdd-open.md` | Create | página e texto pronto (Decision 6) | 1 |
| 7 | `docs/update-your-sdd-open.md` | Create | a página em inglês | 6 |
| 8 | `docs/pt-BR/upgrade.md` | Modify | seção "Pacote atrasado" e o link da página nova | 1, 6 |
| 9 | `docs/upgrade.md` | Modify | a mesma seção e o link em inglês | 7, 8 |
| 10 | `tests/test_f73_upgrade_atrasado.py` | Create | AT-001 a AT-008 (Decision 5) | 1, 2, 3, 6, 7, 8, 9 |
| 11 | `MANIFEST.txt` | Modify | as 2 páginas e o teste novos | 6, 7, 10 |

**Total Files:** 11

---

## Landmines aplicáveis

Varredura rodada em 2026-12-14 (`playbook-lint.sh --grep` com `sdd-open.sh`, `upgrade`, `init`, `versao-nova`,
`roadmap.sh`, `decisoes`, `SKILL.md`, `docs/`, `git archive`, `MANIFEST`, `zsh`, `bash`, `grep`, `exit`, `tag`, `CI`,
`teste`); entradas inteiras lidas.

| LM | Veredito | Como |
|----|----------|------|
| LM-001 / LM-002 | ✔ tratado | os testes executam os comandos com fixtures dos 2 lados; AT-004/006/007/008 vermelhos na árvore de hoje; AT-001/002 com mutante (Testing Strategy) |
| LM-037 | ✔ tratado | arquivo 11: páginas e teste novos no `MANIFEST.txt`, commitados antes do gate |
| LM-038 | ✔ tratado | a `sdd-roadmap` tem 330 linhas; o modo novo cabe em ≤12 |
| LM-044 / LM-063 | ✔ tratado | Decision 4: nenhuma pergunta `**…?**` nova |
| LM-061 | ✔ tratado | `grep -rnF '1.8.0' tests` antes do gate; troca onde a `sdd-roadmap` estiver fixada |
| LM-050 | ✔ tratado | o gate roda a suíte no checkout (o `cmd` usa `tests/` da árvore), e o teste do salto pula fora do CI sem a tag, dizendo o motivo |
| LM-018 | ✔ tratado | evidência gravada por script `bash` com `rc=$?`, nunca `PIPESTATUS` no zsh |
| LM-073 | ✔ tratado | o AT-001 confere o sha do editado contra o de antes e o conteúdo do `.novo` contra o pacote, não só a existência |
| LM-031 / LM-070 | ✔ tratado | suíte em série, sem editar durante a execução |
| LM-029 | ✔ tratado | o teste chama `BASH` do `tests/apoio.py`, nunca `"bash"` solto |
| LM-045 / LM-022 / LM-068 / LM-004 / LM-020 / LM-025 / LM-026 / LM-027 / LM-033 / LM-040 / LM-048 / LM-059 / LM-075 | N.A. | sem export-ignore novo, gerador, defesa em camadas, migration, chave falsa, `ls` de vários caminhos, obrigação em prosa testada por regex de comando, `claude -p`, `git grep`, gabarito, CRLF de evidência do Windows, emoji em `grep -E` ou opção que acrescenta linha |

---

## Contrato de aceite

O `cmd` do Verify Gate do DEFINE (inalterado): `check-versions`, publish-gate no pacote montado, `test_f73*.py` e a
suíte inteira. Cada AT tem um `test_at0NN_*`.

---

## Agent Assignment Rationale

Um executor fresco por linha do manifest (sdd-drive); o teste (linha 10) por último, para nascer verde sobre o código.

---

## Code Patterns

### Pattern 1: a parada do pacote atrasado (`bin/sdd-open.sh`)

```bash
# F73: o pacote está atrás da última publicada? Antes de escrever qualquer coisa (upgrade e init).
pacote_em_dia() { # $1=verbo
  local v rc cmd
  [ "${VERSAO_PKG}" != "desconhecida" ] && [ -f "${PKG}/sdd/bin/versao-nova.sh" ] || return 0
  v="$("${BASH}" "${PKG}/sdd/bin/versao-nova.sh" --raiz "${ROOT}" --atual "${VERSAO_PKG}" --curto 2>/dev/null)"; rc=$?
  case "${rc}" in
    10)
      if raiz_de_clone "${PKG}"; then
        cmd="git -C $(para_colar "${PKG}") fetch, depois git -C $(para_colar "${PKG}") checkout publicada, depois git -C $(para_colar "${PKG}") pull, depois rode o mesmo comando de novo"
      else
        cmd="baixe o pacote em ${SDD_RELEASES_URL}/tag/${v} e rode o mesmo comando da pasta nova"
      fi
      die "este pacote (${VERSAO_PKG}) está atrás da última versão publicada (${v}): o ${1} instalaria a versão velha. Nada foi escrito." \
          "${cmd} · para seguir com este pacote assim mesmo: SDD_OPEN_CHECK_UPDATES=0" 64 ;;
    20) info "versão do pacote: não conferida — ${v:-sem resposta}; o ${1} segue" ;;
  esac
  return 0
}
```

### Pattern 2: o corte da seção (`roadmap.sh`, Python)

```python
def itens_de_decisoes(texto_ficha):
    corpo = re.search(r"^## Decisões[ \t]*\n(.*?)(?=^## |\Z)", texto_ficha, re.M | re.S)
    if not corpo:
        return []
    limpo = re.sub(r"<!--.*?-->", "", corpo.group(1), flags=re.S)
    itens, atual = [], None
    for linha in limpo.splitlines():
        s = linha.strip()
        if not s:
            atual = None; continue
        m = re.match(r"(?:[-*]|\d+\.)\s+(.*)", s)
        if m or atual is None:
            atual = [m.group(1) if m else s]; itens.append(atual)
        else:
            atual.append(s)
    return [re.sub(r"\s+", " ", " ".join(i)).strip() for i in itens if " ".join(i).strip()]
```

candidato a pattern: nenhum (o projeto não tem `sdd/patterns/` para esta camada).

---

## Data Flow

1. `upgrade`/`init` → `versao_do_pacote` → `pacote_em_dia` → (10) para · (0/20/30) segue o fluxo de hoje.
2. `decisoes --na-ficha` → ref da fila (`origin/<padrão>` ou `<padrão>`) → `git show <ref>:sdd/frentes/<ID>.md` e
   `sdd/decisoes/<ID>.md` → stdout.

---

## Integration Points

| Sistema | Como | Falha |
|---|---|---|
| GitHub (repositório público) | `git ls-remote` anônimo pelo `versao-nova.sh` | 20 ⇒ ℹ️ e segue |
| git local | `git show` da branch padrão, `git archive` da tag no teste | sem fila ⇒ 11; sem tag ⇒ skip/fail (AT-003) |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| integração | AT-001, AT-002, AT-003: projeto da tag v2.47.2 → upgrade → fila | `unittest` + `git archive` + remoto bare | verde no CI e na máquina com a tag |
| integração | AT-004, AT-005: pacote `copia_pacote(..., "v9.8.6")` com remoto local de tags (`v9.8.7` ⇒ atrasado; só `v9.8.6` ⇒ em dia; remoto inexistente ⇒ 20; `SDD_OPEN_CHECK_UPDATES=0` ⇒ 30), `upgrade` e `init`, foto do projeto antes e depois | `unittest` | 0 arquivo escrito no 10 |
| unidade | AT-006: fila de teste com 3 fichas (itens com marcador, parágrafo, comentário HTML do modelo, ficha sem seção) | `unittest` sobre `roadmap.sh` | saída e exits 0/10/11/64; `git status` igual |
| texto | AT-007, AT-008: a skill e as páginas (frases-chave, links nos 2 sentidos, texto pronto ≤600) | `unittest` | — |
| regressão | AT-009 | a suíte inteira | 0 vermelho |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-004 | `bin/sdd-open.sh` | `    10)` | `    99)` | o upgrade de pacote atrasado escreve e sai 0 |
| AT-001 | `bin/sdd-open.sh` | `cp "${PKG}/${f}" "${ROOT}/${f}.sddtmp"` | `cp "${PKG}/${f}" "${ROOT}/${f}.sddtmp.x"` | o não editado não vira o do pacote |
| AT-006 | `sdd/bin/roadmap.sh` | `re.sub(r"<!--.*?-->", "", corpo.group(1), flags=re.S)` | `corpo.group(1)` | o comentário do modelo vira item |

---

## Error Handling

| Caso | Saída |
|---|---|
| pacote atrasado | `🛑 …`, `→ conserto`, `RESULTADO: ERRO`, exit 64, nada escrito |
| consulta não conferida | `ℹ️ versão do pacote: não conferida — <motivo>; o <verbo> segue` |
| `--na-ficha` com `<ID>` inválido | exit 64 com o uso |
| sem fila | exit 11, como os outros comandos |

---

## Configuration

Nenhuma nova. Reusa `SDD_OPEN_CHECK_UPDATES`, `open.check_updates` e `SDD_OPEN_REMOTO` (testes).

---

## Segurança

1. Segredos: nenhum; a consulta é anônima, sem credencial (o `versao-nova.sh` já zera a config global do git).
2. Quem vê e quem muda: o `upgrade`/`init` escrevem só no projeto local; o leitor só lê; o registro só muda pelo gravador com OK.
3. Credencial de agente ou integração: N.A.
4. Cabeçalhos e CORS: N.A. (sem host).
5. Itens aplicados no Define: N.A. (Segurança N.A.); G14 da governança no AT-007 (`--por` com primeiro nome ou papel).

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE).

---

## Observability

As mensagens do `sdd-open.sh` (`🛑`/`ℹ️`/`RESULTADO:`) e o exit; o ensaio da RDD grava contagens em
`sdd/reports/evidence/F73/ENSAIO_RDD.md`.

---

## Advisor Ledger

Pendente: a revisão de contexto fresco do DESIGN (ação `REVISAO_DESIGN` do drive) registra cada nota aqui.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-14 | design-agent | Decisions 1 a 6, manifest de 11 arquivos |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_UPGRADE_PROJETO_ATRASADO.md`
