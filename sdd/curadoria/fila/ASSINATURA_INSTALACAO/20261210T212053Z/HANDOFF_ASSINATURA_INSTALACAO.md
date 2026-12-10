# HANDOFF: Assinatura conferida na instalação e na atualização (F55, 1ª etapa)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_INSTALACAO |
| **Objetivo** | quem instala ou atualiza pelos comandos dos documentos fica numa versão publicada, com a assinatura conferida |
| **Status** | ⏸ pausado na Release, antes de enviar a v2.47.1, a pedido do Roberto (fechar o computador) |
| **Última sessão** | 2026-12-10 |
| **Branch / pasta** | `f55-assinatura-na-instalacao` · `~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao` |
| **Artefatos** | `sdd/features/DEFINE_ASSINATURA_INSTALACAO.md` · `sdd/features/DESIGN_ASSINATURA_INSTALACAO.md` (v1.3) · `sdd/reports/BUILD_REPORT_ASSINATURA_INSTALACAO.md` · `sdd/reviews/LEDGER_REVISAO_ASSINATURA_INSTALACAO.md` |
| **Verify Gate** | ⏳ não terminou sobre `f7fb733`: interrompido na pausa, sem resultado. Em `2b2a95a`, `--strict` saiu 0 |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
<!-- publicado:fim -->

## Feito

- **v2.47.0 enviada e não publicada.** A `main` e a tag `v2.47.0` estão em `3702f6a`, sem Release. Nas 3 execuções, Linux e Mac passaram; caíram só as fatias 13 (3 de 3) e 4 (2 de 3) do Windows.
- **`publicada` criada na v2.46.1 (`9e1d385`).** Os documentos novos, já na `main`, instalam essa versão.
- **Fatia 4, `5f2f3f0` (só local):** o teste da instalação do `publish-gate` estourava 120 s no Windows; agora só roda onde o passo roda.
- **Fatia 13, `f7fb733` (só local):** a causa é o **apóstrofo** no caminho (`Ana d'Ávila`), não o acento. O Git Bash não traduz `/c/…` para `C:/…`, e o `git -C` não acha a pasta. Corrigidos a leitura da versão, o `upgrade --de vX.Y.Z` e os comandos que o `init`, o `upgrade` e o `doctor` mostram.
- **Prova no Windows do GitHub:** `test_f22_versao`, `test_f22_upgrade` e `test_f55_assinatura_instalacao` inteiros, 102 testes, 8 pulados, 0 falhas · `sdd/reports/evidence/ASSINATURA_INSTALACAO/WINDOWS_APOSTROFO.log`. O repositório `teste-f55-publicada` foi arquivado de novo.
- **Revisão externa, rodada 6, sobre `f7fb733`:** `EXTERNAL_REVIEW_20261210-064423`, aprovada; 1 achado do auditor, rebatido. A pasta é ignorada pelo git e fica só nesta worktree.

## Falta

1. Verificações finais sobre `f7fb733`.
2. Atualizar o BUILD_REPORT (conserto do Windows, rodada 6, 22 arquivos) e criar `sdd/releases/ASSINATURA_INSTALACAO/s1_v2.47.1.yaml`. O `s1_v2.47.0.yaml` diz `shipado`, mas não saiu: não editar; explicar no novo, como o `s1_v2.46.1.yaml` da ASSINATURA_SKILLS.
3. Enviar a v2.47.1 e acompanhar até a Release.
4. Conferir a versão no ar e **avisar o Roberto**, que pediu isso.
5. Papel: colheita, ficha, arquivamento, fim da marca de release, custo, roadmap (a F55 continua aberta pela 2ª etapa) e relatório final com "Decidi sozinho".

## Definition of Done

- [ ] Verify Gate `--strict` em 0 sobre o código publicado
- [ ] Release v2.47.1 no ar, e um clone novo pelos comandos do README grava `assinatura: conferida`

## ⛔ Landmines desta feature

- Não editar arquivos com uma suíte rodando (LM-070).
- As tags `v2.46.0` e `v2.47.0` existem sem Release: nunca escolher a versão pela última tag. Não mover nem apagar tag do remoto.
- Nenhum outro envio à `main` durante a publicação, sobretudo de workflow: a Release pode dar 403.

## Casos e testes em aberto

- **Não conte o `exit: 0` de 2026-12-10T09:47:58Z no trace:** o Verify Gate foi encerrado na pausa, e a saída dele não tem resultado final. Provável defeito: o `verify-gate.sh` grava 0 quando é interrompido. Não investigado; conferir depois da release.
- Os comandos dos documentos usam `~/sdd-open`. Com apóstrofo no nome da pasta pessoal do Windows, devem falhar pelo mesmo motivo; não testado. Raro e anterior à frente: recomendado tratar depois.
- Até a próxima versão sair, instalações antigas podem ver "saiu a v2.47.0", que não tem Release.

## Eventos

- 2026-12-09 — Roberto: "f55 release previamente autorizado, incluindo push, quando tudo ok".
- 2026-12-10 — A v2.47.0 falhou no Windows; o agente parou e perguntou. Roberto: "Sim" a reabrir o repositório de teste e a publicar o conserto como v2.47.1.
- 2026-12-10 — Roberto: "documente. tenho que fechar o computador". Verificações finais interrompidas.

## Recomendações

- Deixar a F54 e a F43 paradas até a v2.47.1 sair, como o Roberto decidiu.

## Veredito

- v2.47.0: não publicada. v2.47.1: não enviada.

## Setup

1. Abrir a sessão na pasta da frente (senão o custo sai zerado); `git status` deve estar limpo.
2. Os scripts da sessão ficaram numa pasta temporária, que pode sumir: use os comandos abaixo.

## Tarefas

1. **Verificações finais** — Pronto quando saem 0: `bash sdd/bin/adversarial-review.sh --conferir`; `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_ASSINATURA_INSTALACAO.md`; `python3 -B -m unittest discover -s tests -p <módulo>.py` para `test_f22_versao`, `test_f22_upgrade`, `test_release_workflow`, `test_f26_docs_na_main`, `test_windows`, `test_f16w2_processos`, `test_f16w2_saida`, `test_f16w2_render`, `test_alarme`, `test_gerar_starter`, `test_checar`, `test_f24_release_enxuta` e `test_f33_roadmap`; `P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P"`.
2. **Papel da versão** — Pronto quando: `report-lint.py`, `ledger-revisao-lint.sh` e `adversarial-review.sh --ledger sdd/releases/ASSINATURA_INSTALACAO/s1_v2.47.1.yaml` saem 0, com tudo em commit.
3. **Enviar** — Pronto quando: a Release v2.47.1 está no ar, com 3 arquivos e sem rascunho, e a `publicada` está no commit dela.

## Ship

- **Publicar:** `git fetch`; a `origin/main` tem de ser ancestral do HEAD e a árvore, limpa; tag anotada `v2.47.1` no HEAD; `git push --atomic origin HEAD:refs/heads/main refs/tags/v2.47.1`, sem `--force`. A `publicada` já existe: quem a avança é o `release.yml`. Os testes no GitHub levam de 1h15 a 1h30 (o Mac levou de 68 a 82 min).
- **Limpar:** worktree e branch da frente, depois de publicar. A 2ª etapa da F55 (frase 🔏/⚠️ e `verificar`) tem DEFINE próprio.

---

## Prompt de retomada

```text
Retome a F55 do SDD Open, 1ª etapa (feature ASSINATURA_INSTALACAO), pausada em 2026-12-10 antes de enviar a v2.47.1.

Pasta: ~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao · branch f55-assinatura-na-instalacao.
Leia primeiro sdd/handoffs/HANDOFF_ASSINATURA_INSTALACAO.md.

Estado: a v2.47.0 não foi publicada por uma falha no Windows. O conserto (f7fb733) passou no Windows e na revisão externa, mas está só nesta máquina. As verificações finais foram interrompidas.

Próxima ação: refaça as verificações finais (Tarefa 1). Com tudo ok, siga pela .agents/skills/sdd-release/SKILL.md e publique a v2.47.1: release e push estão autorizados com tudo ok. Se algo falhar ou sair do previsto, pare e me avise. Avise também quando a versão estiver no ar.
```

---

## Histórico de slices

### Define ao Build — 2026-12-09

- UX review, Design, revisão adversarial, revisão fresca e 1ª versão do código na mesma sessão.
- O Build começou antes de a revisão fresca terminar; por isso os achados dela chegaram com o código já escrito.

### Build e Release — 2026-12-09 e 2026-12-10

- Os 8 achados da revisão fresca, as 5 rodadas da revisão do código e os 2 consertos do raio de impacto entraram na v2.47.0, que não saiu por causa do Windows.
- A 1ª hipótese (acento) estava errada; o diagnóstico no Windows mostrou o apóstrofo e que o 1º conserto era parcial.
