# BUILD REPORT: F42, quadro publicado sem falha silenciosa

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F42_QUADRO_TOKEN_ARQUIVO |
| **Date** | 2026-12-03 |
| **DEFINE** | [DEFINE_F42_QUADRO_TOKEN_ARQUIVO.md](../features/DEFINE_F42_QUADRO_TOKEN_ARQUIVO.md) (1.1) |
| **DESIGN** | [DESIGN_F42_QUADRO_TOKEN_ARQUIVO.md](../features/DESIGN_F42_QUADRO_TOKEN_ARQUIVO.md) (1.3) |
| **Status** | Complete |

---

## Summary

O quadro publicado do SDD Open ficou velho por várias releases sem aviso: o slot `roadmap.publicar_cmd` não existia nas
pastas de frente, e o token, num `export` do perfil do terminal, não chega a toda sessão do agente e passa pela IA.
Agora:

- `sdd/bin/quadro-token.sh` (novo, bash 3.2): `guardar <nome>` só num terminal (sem tty sai 64), lê com `read -s`, grava
  em `${XDG_CONFIG_HOME:-~/.config}/sdd/quadro/<nome>` com pasta 700 e arquivo 600 e recusa atalho; `conferir <nome>` sai
  0 guardado · 1 não guardado · 2 aberto, sem nunca mostrar o valor.
- `sdd/bin/roadmap-publicar.sh`: slot `roadmap.publicar_token`; os 2 slots também do `git config --local`
  (`sdd.quadro-publicar-cmd`, `sdd.quadro-token`), o que vale em todas as worktrees; o token vai só para o ambiente do
  comando, em `SDD_QUADRO_TOKEN`; cada falha tem motivo e conserto próprios (token ausente, aberto, atalho, fila mais
  nova que o SDD Open da pasta, exit 22 do `curl -f`). Exits 0 · 11 · 20 · 64 iguais.
- `sdd-release` 2.26.0, `sdd-handoff` 2.6.0, `sdd-new-session` 1.13.0: a linha de aviso do publicador é repetida no
  resumo final. Trocas do starter, docs EN e PT ("Guardar o token"), `cli-conventions.md`, `config.example.yaml`,
  `MANIFEST.txt`.

Fora do escopo: o pedido que a plataforma entrega ao aluno (outro repositório) e o modo sem terminal.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| saída UTF-8 | LM-014, LM-015 | ✔ tratado | o publicador já troca stdout; testes com `encoding="utf-8"` |
| teto do comando | LM-016 | ✔ tratado | inalterado; o `test_f33s3` (teto) segue verde |
| caminho do script | LM-017 | ✔ tratado | o publicador mantém o `_sdd_0` normalizado |
| token de teste | LM-020, LM-054 | ✔ tratado | montado em pedaços, sem forma de chave conhecida; a evidência não tem o valor |
| plataforma nos testes | LM-042 | ✔ tratado | `SEM_PTY`, `SEM_CHMOD`, `SEM_SYMLINK` e `WINDOWS` de `tests/apoio.py` |

---

## Candidatos ao playbook

- **Pasta principal atrasada lê fila nova:** o `roadmap.sh` de uma pasta parada há 68 commits reprovou a fila da padrão
  (chaves `prioridade` e `esforco`, da F38) e o envio manual mandou um corpo vazio (HTTP 422). O publicador agora diz
  "o SDD Open desta pasta é mais velho que a fila"; a lição geral é que leitor local + dado da padrão precisa de aviso de
  versão.
- **`umask` e `chmod` redundantes:** a sabotagem do `umask 077` não foi pega porque o `chmod 600` explícito faz o mesmo;
  a sabotagem útil é a da última camada.

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 15 itens no manifest; 1 script novo, 1 alterado, textos de 3 skills, starter, docs |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo do Define à Release (Roberto, 03/12/2026) |
| Refatorar | ligado |

---

## Drift detectado

Nenhum: o código segue as 6 decisões do DESIGN. Uma correção na sabotagem do AT-001 (Decision da tabela de sabotagens),
registrada no DESIGN.

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/quadro-token.sh` | ✅ |
| `tests/test_f42_quadro_token_arquivo.py` | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`; o `sdd/config.yaml` desta frente é local e só liga o fluxo autônomo)
tipos: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** exit 0 em `ddc846c` (sobre a v2.40.1, depois das 6 rodadas da revisão) — 3.612 testes verdes (9 pulados), mais os 42 da F42 em passada própria · `evidence/F42_QUADRO_TOKEN_ARQUIVO/GATE.log`. O gate anterior, em `420c294`, saiu 2 por 1 teste da F42 que pulava root sem a constante `SOU_ROOT` (`test_windows.Pulos`); consertado em `ddc846c`. O primeiro gate, em `9f6c59b`, foi verde antes da revisão

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | guardar com tty grava 600/700 sem eco; conferir sem valor | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-001.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-001.log` |
| AT-002 | sem tty, nome inválido, valor inválido, atalho ⇒ 64 ou 1, nada gravado | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-002.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-002.log` |
| AT-003 | o comando recebe `SDD_QUADRO_TOKEN` igual ao arquivo; a saída não o mostra | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-003.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-003.log` |
| AT-004 | arquivo ausente ou vazio ⇒ 20, comando não roda, manda `quadro-token.sh guardar` | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-004.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-004.log` |
| AT-005 | permissão aberta ou atalho ⇒ 20 com `chmod 600` | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-005.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-005.log` |
| AT-006 | slot do `git config --local`, também numa worktree; o arquivo vence | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-006.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-006.log` |
| AT-007 | `roadmap.sh` sai 2 ⇒ aviso de SDD Open mais velho que a fila | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-007.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-007.log` |
| AT-008 | exit 22 ⇒ "a plataforma recusou"; outro exit continua genérico | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-008.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-008.log` |
| AT-009 | o jeito antigo (variável de ambiente) e o PULADO silencioso continuam | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-009.antes.log` (verde, shall continue to) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-009.log` |
| AT-010 | skills, trocas, docs, config e MANIFEST com o jeito novo | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-010.antes.log` (vermelho) | ✅ | `evidence/F42_QUADRO_TOKEN_ARQUIVO/AT-010.log` |

`Antes` = falhas e erros de cada AT rodando o teste final contra a árvore de `origin/main` (`ANTES.log`); o AT-009 é
`shall continue to` e passa antes por definição. Sabotagens (`SABOTAGENS.log`): AT-001 (`chmod 600`), AT-002 (tty),
AT-003 (entrega da variável) e AT-005 (bits de permissão), todas pegas.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as 4 sabotagens e a revisão externa do código na Release.

---

## Advisor Ledger

A revisão adversarial do código roda na Release (ledger `sdd/reviews/LEDGER_REVISAO_F42_QUADRO_TOKEN_ARQUIVO.md`).

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S11 chave no código | aplicado | o objeto da frente: o token só num arquivo 600 do usuário, gravado com tty, nunca na saída (AT-001 a AT-005, AT-009) |
| S20 agente com poder demais | recusado | nenhum agente novo; o comando do slot já existia e é do projeto |

---

## Final Status

Build completo: 42 testes da F42 verdes (vermelhos antes, inclusive os 16 das rodadas 1 a 6 da revisão), 17 sabotagens
pegas (4 do Build e 13 da revisão), `test_f33s3_roadmap_quadro` (36), testes de versão e `test_gerar_starter` verdes.
Verify Gate `--strict` verde em `ddc846c`: 3.612 testes (9 pulados).

---

## Next Step

**Ready for:** `/sdd-release F42_QUADRO_TOKEN_ARQUIVO`
