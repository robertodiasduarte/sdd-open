# HANDOFF: Assinatura conferida na instalação e na atualização (F55, 1ª etapa)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_INSTALACAO |
| **Objetivo** | quem instala ou atualiza pelos comandos dos documentos fica numa versão publicada, com a assinatura conferida |
| **Status** | ✅ publicada na v2.47.1 (2026-12-10); a F55 segue aberta pela 2ª etapa |
| **Última sessão** | 2026-12-10 |
| **Branch / pasta** | `f55-assinatura-na-instalacao` · `~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao` |
| **Artefatos** | `sdd/archive/ASSINATURA_INSTALACAO/DEFINE_ASSINATURA_INSTALACAO.md` · `sdd/archive/ASSINATURA_INSTALACAO/DESIGN_ASSINATURA_INSTALACAO.md` (v1.3) · `sdd/archive/ASSINATURA_INSTALACAO/BUILD_REPORT_ASSINATURA_INSTALACAO.md` · `sdd/archive/ASSINATURA_INSTALACAO/LEDGER_REVISAO_ASSINATURA_INSTALACAO.md` |
| **Verify Gate** | `--strict` exit 0 sobre `85c99c7`, o código publicado |
| **Curadoria** | na fila: `sdd/curadoria/fila/ASSINATURA_INSTALACAO/20261210T212053Z` (14 linhas) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-10 · s1 · 2.47.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.47.1 no mesmo commit) · trilha completa · 6ce0bc8
- 2026-12-09 · s1 · 2.47.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.47.0 no mesmo commit) · trilha completa · 3702f6a
<!-- publicado:fim -->

## Feito

- **v2.47.1 no ar** (Release com 3 arquivos, sem rascunho, 2026-12-10T21:19:21Z). A `publicada` avançou para `6ce0bc8`.
- **Prova depois da publicação:** clone novo por `git clone -b publicada …` e `init --vendors codex --yes` numa pasta limpa: `RESULTADO: INSTALADO`, e o `sdd/open-instalado.txt` grava `versao: v2.47.1` e `assinatura: conferida`.
- **v2.47.0 não saiu:** a tag existe sem Release. O `s1_v2.47.1.yaml` explica por quê (apóstrofo no caminho do Windows).

## Falta

- ✨ **2ª etapa da F55:** a frase 🔏/⚠️ e o comando `verificar`, com DEFINE próprio.
- 🐛 **`verify-gate.sh` grava `exit: 0` quando é interrompido** (trace de 2026-12-10T09:47:58Z). Não investigado.
- 🐛 **Comandos dos documentos com `~/sdd-open` numa pasta pessoal do Windows com apóstrofo:** devem falhar pelo mesmo motivo. Não testado; raro e anterior à frente.
- ✨ **F56:** folga do Mac no `release.yml` (o Mac levou de 68 a 82 min, perto do limite de 120).
- Até a próxima versão, instalações antigas podem ver "saiu a v2.47.0", que não tem Release.

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Release v2.47.1 no ar, e um clone novo pelos comandos do README grava `assinatura: conferida`

## ⛔ Landmines desta feature

- As tags `v2.46.0` e `v2.47.0` existem sem Release: nunca escolher a versão pela última tag. Não mover nem apagar tag do remoto.

## Eventos

- 2026-12-09 — Roberto: "f55 release previamente autorizado, incluindo push, quando tudo ok".
- 2026-12-10 — A v2.47.0 falhou no Windows; o agente parou e perguntou. Roberto: "Sim" a reabrir o repositório de teste e a publicar o conserto como v2.47.1.
- 2026-12-10 — Roberto pediu pausa ("tenho que fechar o computador") e depois "RETOME".
- 2026-12-10 — v2.47.1 enviada (`6ce0bc8`) e publicada.

## Recomendações

- A F54 e a F43, paradas até a v2.47.1 sair, podem voltar.

## Veredito

- v2.47.0: não publicada. v2.47.1: publicada, CONCERNS (avisos no `s1_v2.47.1.yaml`).

## Ship

- **Limpar (de fora desta pasta):** `git worktree remove ~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao` e `git branch -D f55-assinatura-na-instalacao`.

---

## Prompt de retomada

```text
A F55 do SDD Open, 1ª etapa (ASSINATURA_INSTALACAO), foi publicada na v2.47.1 em 2026-12-10.
Leia sdd/handoffs/HANDOFF_ASSINATURA_INSTALACAO.md. A próxima ação é abrir a 2ª etapa da F55 (frase 🔏/⚠️ e comando verificar) com um DEFINE próprio, numa worktree nova.
```

---

## Histórico de slices

### Define ao Build — 2026-12-09

- UX review, Design, revisão adversarial, revisão fresca e 1ª versão do código na mesma sessão.
- O Build começou antes de a revisão fresca terminar; por isso os achados dela chegaram com o código já escrito.

### Build e Release — 2026-12-09 e 2026-12-10

- Os 8 achados da revisão fresca, as 5 rodadas da revisão do código e os 2 consertos do raio de impacto entraram na v2.47.0, que não saiu por causa do Windows.
- A 1ª hipótese (acento) estava errada; o diagnóstico no Windows mostrou o apóstrofo e que o 1º conserto era parcial.
- v2.47.1 enviada em 2026-12-10 por volta das 20:08Z e publicada às 21:19Z; papel no mesmo dia.
