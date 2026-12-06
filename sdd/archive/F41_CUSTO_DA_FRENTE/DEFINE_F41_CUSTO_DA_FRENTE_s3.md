# DEFINE: F41 — Custo da frente (s3: custo no quadro)

> A s1 (v2.43.0) somou o custo por frente e pôs o modelo em cada linha; a s2 (v2.43.1) fez o total fechar. Falta o
> custo chegar ao quadro publicado, e os relatórios antigos ainda saem `n/d` (preço que faltava) e sem modelo. Decisão
> do Roberto em 05/12/2026 (B + C, ficha `sdd/frentes/F41.md`), mais a resposta de hoje sobre os alunos (Clarifications).
> Os DEFINEs da s1 (AT-001 a AT-010) e da s2 (AT-011, AT-012) estão em `sdd/archive/F41_CUSTO_DA_FRENTE/`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s3) |
| **Date** | 2026-12-05 |
| **Author** | define-agent (decisões B + C do Roberto em 05/12/2026; pergunta dos alunos respondida antes do Define) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

1. **Os relatórios antigos não dizem quanto custaram.** Dos 18 `sdd/reports/CUSTO_<FEATURE>.md` anteriores à s1, só a
   revisão tem valor: as sessões saem `n/d` (a tabela de preços não tinha os modelos Claude 5.5) e nenhuma linha diz o
   modelo. Regenerar com o `custo-feature.sh` de hoje esbarra em duas perdas: (a) as marcas de fase (`sdd/traces/`,
   fora do git) sumiram com as pastas das frentes removidas; sobrou cópia só para F23B2, F25, F32 e F33 (arquivos em
   `~/rdd-worktrees/arquivo-sdd-open/`); (b) os `META.txt` da revisão (`sdd/reports/reviews/`, também fora do git)
   sumiram da mesma forma. Sem marca, o script de hoje joga a sessão inteira em `sem fase` como `n/d` (R6 do DESIGN da
   F23); sem META, a linha `revisão` sairia zerada, apagando um custo que o relatório antigo tem.
2. **As marcas continuam se perdendo.** Toda frente nova repete (1): a marca só vive na pasta da frente.
3. **O total por frente existe só para a F41** e não tem divisão por fase; o quadro publicado não leva custo nenhum.
4. **Custo é dado sensível para quem publica o quadro.** O mesmo pacote roda nos projetos dos alunos, que também podem
   publicar o quadro deles; custo que sai sem a pessoa decidir expõe quanto ela gastou.

## Target Users

- **Roberto (quem decide a fila):** compara o custo de cada frente com o que ela entregou, no quadro, sem abrir
  relatório por relatório.
- **Aluno que publica o quadro:** decide se o custo vai junto; precisa saber que a opção existe e o que ela expõe.
- **Plataforma que recebe o quadro (outra frente, no repositório dela):** precisa de um campo estável, com `n/d`
  explícito e marca de medição parcial, para nunca mostrar zero onde não houve medida.
- **A `sdd-release`:** commita a marca da fase com o papel e grava o custo da frente.

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `custo-feature.sh <F> --regenerar --dir-sessoes <agente>=<pasta>` reescreve um relatório existente com os preços de `sdd/precos/` e a pasta das sessões da frente: com marca, por fase; sem marca, uma linha `sem divisão por fase` com todas as mensagens da pasta; nunca divide pelo horário |
| **MUST** | No `--regenerar`, o que não se pode medir de novo fica como estava: sem mensagem nenhuma, o relatório antigo fica intacto; sem META da revisão, a linha `revisão` (e as sub-linhas dela) vem do relatório antigo, dito numa linha |
| **MUST** | As marcas de fase passam a viver no git: o repositório do SDD Open deixa de ignorar `sdd/traces/`, e a `sdd-release` põe `sdd/traces/{F}.jsonl` no commit de papel; o pacote continua sem `sdd/traces/` |
| **MUST** | `--frente <ID>` ganha a seção `## Por fase`, com o modelo dentro de cada fase, e o mesmo total do `## Por modelo` |
| **MUST** | Custo no JSON do quadro só quando o projeto liga (`roadmap.publicar_custo: sim`); desligado por padrão, com uma linha de aviso enquanto a pessoa não decidiu |
| **MUST NOT** | Mudar o `roadmap.sh quadro --json` (contrato `formato: 1`) nem o relatório do `custo-feature.sh <F>` sem `--regenerar` |
| **SHOULD** | Regenerar os relatórios antigos e gravar o `CUSTO_FRENTE_<ID>.md` de cada frente com relatório, nesta s3 |

## Success Criteria

- Cada relatório antigo com pasta de sessões dedicada à frente sai regenerado com o nominal das sessões em US$ (não
  mais `n/d` para os modelos Claude), com sub-linhas de modelo; os 4 com marca recuperada (F23B2, F25, F32, F33)
  saem por fase.
- F36S6 e F36S7 (sem sessão) e F42 (sessão numa pasta que não é da frente) ficam como estão, byte a byte.
- Nenhuma linha `revisão` com valor no relatório antigo vira zero no novo.
- Com `publicar_custo` ausente, o JSON enviado é byte a byte o de `roadmap.sh quadro --json`.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-013 | Event | **When** `custo-feature.sh <F> --regenerar --dir-sessoes <agente>=<pasta>` roda, **the system shall** reescrever `sdd/reports/CUSTO_<F>.md` com os preços de `sdd/precos/` e as sessões de `<pasta>`: com marca de fase no trace, por fase, como hoje; sem nenhuma marca de fase, uma linha `sem divisão por fase` com todas as mensagens da pasta (e as `↳ modelo` dela) no lugar das fases e do `sem fase`, sem nunca dividir pelo horário | test |
| AT-014 | Unwanted | **If** no `--regenerar` nenhuma mensagem de sessão é lida (pasta vazia, ou nenhuma mensagem na janela das marcas), **then** the system **shall** deixar o `CUSTO_<F>.md` existente byte a byte igual e sair `2` (`SEM DADOS`), com a linha "o relatório anterior foi mantido" | test |
| AT-015 | Unwanted | **If** no `--regenerar` não há `META.txt` da feature (a linha `revisão` sairia sem execução) **then** the system **shall** copiar do relatório anterior a linha `revisão` e as sub-linhas dela, somá-las ao total, e escrever `Mantido do relatório anterior: revisão.`; o mesmo para a linha `Voltas do Verify Gate:` quando o trace não tem volta | test |
| AT-016 | Unwanted | **If** `--regenerar` vem sem `--dir-sessoes`, sem `CUSTO_<F>.md` existente, ou com `--saida` **then** the system **shall** sair `64` sem gravar nada (a pasta padrão é a da sessão atual, que nunca é a de uma frente antiga) | test |
| AT-017 | Ubiquitous | **The system shall** guardar as marcas no git: `git check-ignore sdd/traces/<F>.jsonl` sai `1` no repositório do SDD Open, o encerramento da `sdd-release` põe `sdd/traces/{F}.jsonl` no mesmo commit do `CUSTO_{F}.md`, por nome, e o pacote (`montar-pacote.sh`) continua sem `sdd/traces/` | test |
| AT-018 | Event | **When** `custo-feature.sh --frente <ID>` roda, **the system shall** escrever em `CUSTO_FRENTE_<ID>.md` a seção `## Por fase` (uma linha por fase, na ordem define, design, build, release e as outras em ordem alfabética, depois `sem fase`, `sem divisão por fase` e `revisão`; fase sem `↳ modelo` no relatório da feature ganha `↳ modelo — · sem modelo`), em que (G09) as `↳ modelo` de cada fase mais a `↳ arredondamento` dela somam exatamente a linha da fase, as linhas de fase mais uma linha `arredondamento` (o que as fases não somam até o `**total**` de cada feature, inclusive a `↳ arredondamento` do total da s2) somam exatamente o `**total**`, e o `**total**` tem as mesmas células do `**total**` do `## Por modelo` | test |
| AT-019 | Optional | **Where** `roadmap.publicar_custo` é `sim` (no `sdd/config.yaml`, ou `git config --local sdd.quadro-publicar-custo sim`), **the system shall** enviar cada frente com a chave `custo`: `null` sem `CUSTO_FRENTE_<ID>.md` no commit da fila; senão total, fases (com modelos), modelos, tokens, nominal e pago como texto do relatório, `nd` (true/false) explícito em cada valor, `parcial` (feature sem relatório, `sem divisão por fase`, `sem modelo` ou `n/d`) e a data do relatório | test |
| AT-020 | Optional | **Where** `publicar_custo` está ausente ou vazio, **the system shall** enviar o JSON byte a byte igual ao de `roadmap.sh quadro --json` e imprimir uma linha de aviso (o custo não foi; como ligar; quem vê o quadro verá quanto o projeto gastou); **where** é `nao`, o mesmo envio sem a linha | test |
| AT-021 | Unwanted | **If** o `CUSTO_FRENTE_<ID>.md` tem célula fora do molde ou tabela ilegível, ou `publicar_custo` tem outro valor, **then** the system **shall** pôr `custo: null` naquela frente (ou tratar o valor como desligado, com a linha do conserto), sem nunca escrever zero no lugar de `n/d`, e seguir publicando com o mesmo exit de hoje | test |
| AT-023 | Event | **When** `--regenerar` roda duas vezes seguidas sobre a mesma feature, com as mesmas sessões e preços, **the system shall** gravar na 2ª vez o mesmo relatório da 1ª, salvo a linha da data (G10): a `revisão` mantida e as `Voltas do Verify Gate` copiadas entram uma vez só | test |
| AT-022 | Ubiquitous (continuidade) | **The system shall continue to** produzir o mesmo `roadmap.sh quadro --json` e o mesmo `CUSTO_<F>.md` sem `--regenerar` que a v2.43.1 (suítes da F23, F33 e F41 verdes) | test |

N.A. considerados: **While** — nenhum estado contínuo (o `--regenerar` e o publicador rodam e terminam). **Where**
coberto em AT-019/020. **If–Then** em AT-014, 015, 016, 021.

## Clarifications

### Session 2026-12-05

- Q (Roberto, antes do Define): os alunos veem o quadro? O custo aparece para eles? → A: "custo só se o projeto
  ligar, mas avisar ao aluno para ele decidir se liga". Daí o `publicar_custo` desligado por padrão (AT-019) e a
  linha de aviso enquanto o slot está vazio (AT-020); `nao` cala o aviso (a pessoa já decidiu).
- Q: sem marca, reconstituir as fases pela hora em que cada skill foi chamada? → A: não (opção A recusada pelo Roberto
  em 05/12/2026); sem marca é `sem divisão por fase`.
- Q: qual pasta de sessões conta? → A: só a pasta dedicada à frente (nome da worktree da frente); F42, cuja sessão foi
  aberta em outra pasta que também tem outros trabalhos, fica como está (atribuir a pasta inteira contaria trabalho de
  outras frentes).
- Q: a revisão sem META → A: mantém a do relatório anterior (o custo dela já foi medido quando os META existiam; zerar
  seria apagar). Decisão desta sessão, pela regra "n/d nunca é zero".
- Q: o `custo` entra no `roadmap.sh quadro --json`? → A: não; o contrato `formato: 1` fica igual (chave só entra, e
  entrar só às vezes quebraria o "mesmo documento nos dois comandos"); o custo é acrescentado pelo publicador, que é
  onde o dado sai do computador e onde mora o slot.
- Q: as fichas das outras frentes ganham a linha `- Custo da frente …`? → A: não nesta s3 (cada uma ganha na próxima
  release dela); aqui só os `CUSTO_FRENTE_<ID>.md`.

### Session 2026-12-05 (governança)

- Revisor fresco (agente novo, só os 5 campos): REVISADO, 2 lacunas (G09, G10), 14 N.A., 4 na 2ª camada (G11, G12, G14, G15).
- G09 aplicada (Roberto): AT-018 reescrito. G10 aplicada (Roberto): AT-023 novo.
- Fronteira: o `--comparar` acusou `sdd/traces/F41_CUSTO_DA_FRENTE.jsonl`; a linha nova é a marca `inicio papel-revisor-governanca` que esta sessão gravou logo depois da foto (erro de ordem desta sessão, não do revisor); nada mais mudou fora do relatório. Sem redespacho.

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- Aplicado S17 (dado de fora validado antes de usar): o publicador só aceita célula no molde exato que o
  `custo-feature.sh` escreve (`DINHEIRO_RE`, `TOKEN_RE`, `AGENTE_RE`, modelo pelo `MODELO_RE`) e o nome da fase pelo
  padrão do `marca-fase.sh`; o resto vira `custo: null` (AT-021). Nenhum caminho, nome de pasta ou texto de sessão
  entra no `custo`.
- N.A. o resto: sem login, rota, upload ou banco; a rede continua sendo só a do comando do projeto.

### Desempenho

N.A. — sem banco. Ler um `CUSTO_FRENTE_<ID>.md` por frente (dezenas de linhas) a cada publicação.

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f41_s3_custo_no_quadro.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test ! -e $P/sdd/precos && test ! -e $P/sdd/traces && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f41_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

AT-013 a AT-021 e AT-023 em `tests/test_f41_s3_custo_no_quadro.py`; AT-022 nas suítes existentes (`test_f23_*`, `test_f33_*`,
`test_f41_custo_da_frente.py`), todas no `discover` final.

## Out of Scope

- A tela na plataforma (outra frente, no repositório dela).
- Reconstituir marcas pela hora da skill (opção A, recusada).
- Linha `- Custo da frente …` nas fichas das outras frentes.
- Preço do `codex · gpt-6.1-sol` (sem preço oficial publicado).
- Regenerar F36S6, F36S7 (sem sessão) e F42 (sessão fora da pasta da frente).

## Constraints

- Bash 3.2 e Python 3.9 stdlib; nenhum contador novo (reusa o `custo-feature.sh`).
- Aritmética exata em decimal; valores escritos somados sem novo arredondamento (G09 da s1).
- Idempotente: rodar `--regenerar` duas vezes dá o mesmo relatório, salvo a linha da data.

## Technical Context

| Attribute | Value | Notes |
|-----------|-------|-------|
| **Deployment Location** | `sdd/bin/custo-feature.sh`; `sdd/bin/roadmap-publicar.sh`; `sdd/config.example.yaml`; `.gitignore`; `.agents/skills/sdd-release/SKILL.md`; `sdd/templates/fragments/MARCA_FASE.md`; `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md`, `docs/adversarial-review.md`, `docs/pt-BR/adversarial-review.md`; `tests/test_f41_s3_custo_no_quadro.py`; `MANIFEST.txt`; dados: `sdd/traces/*.jsonl`, `sdd/reports/CUSTO_*.md` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | conta tokens de registros locais; nomes de modelo são dado, não dependência |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`; o domínio foi lido inteiro na s1 e na s2) | — |
| **Investigação** | pulada — o comportamento que muda está citado com arquivo e linha: `modo_feature()` e `ler_trace()` em `sdd/bin/custo-feature.sh` (l.607 e l.722), `documento()` em `sdd/bin/roadmap.sh` (l.1073), o slot em `sdd/bin/roadmap-publicar.sh` | — |
| **Governança** | GOVERNANCA_REVIEW_F41_CUSTO_DA_FRENTE.md · 2 aplicadas · 0 recusadas · 0 adiadas | 2026-12-05 |
| **Segurança** | 1 aplicado (S17) · 0 recusados · 0 adiados | 2026-12-05 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem banco | 2026-12-05 |

## Assumptions

- A pasta de sessões de uma worktree dedicada à frente só tem trabalho daquela frente (o nome da worktree é o da
  frente); o que mais houver nela entra na conta, e o relatório diz que é a pasta inteira.
- Os `CUSTO_<F>.md` antigos foram escritos pelo próprio `custo-feature.sh` (as células seguem o molde que o
  `--frente` já lê).

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | perdas medidas: 18 relatórios, 4 marcas recuperáveis |
| Users | 3 | Roberto, aluno, plataforma, release |
| Goals | 3 | 5 MUST, 1 MUST NOT |
| Success | 2 | números dos relatórios só saem no Build |
| Scope | 3 | fora de escopo explícito |
| **Total** | **14/15** | |

## Open Questions

None - ready for Design.

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-05 | define-agent | s3: AT-013 a AT-022 |
| 1.1 | 2026-12-05 | define-agent | governança: G09 (AT-018 reescrito) e G10 (AT-023) aplicadas |

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md` (s3).
