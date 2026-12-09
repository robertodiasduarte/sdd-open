# HANDOFF: Assinatura conferida na instalação e na atualização (F55, 1ª etapa)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_INSTALACAO |
| **Objetivo** | quem instala ou atualiza pelos comandos dos documentos fica numa versão publicada, com a assinatura conferida |
| **Status** | ⏸ pausado no Build, a pedido do Roberto (embarque) |
| **Última sessão** | 2026-12-09 |
| **Branch / pasta** | `f55-assinatura-na-instalacao` · `~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao` |
| **Artefatos** | `sdd/features/DEFINE_ASSINATURA_INSTALACAO.md` · `sdd/features/DESIGN_ASSINATURA_INSTALACAO.md` · `sdd/reviews/UX_REVIEW_ASSINATURA_INSTALACAO.md` |
| **Verify Gate** | 🔴 não rodou inteiro; ficaria vermelho: `test_f51_assinatura` tem 3 falhas (abaixo) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
<!-- publicado:fim -->

## Feito

- DEFINE, UX review e DESIGN: commit `23122d1`.
- 1ª versão do código, dos documentos e do teste: no commit de pausa (o que traz esta ficha). **Tem 2 falhas graves conhecidas (achados 1 e 2): não publicar.**
- `tests/test_f55_assinatura_instalacao.py`: vermelho antes do código (26 testes, 52 falhas contando subtestes), verde depois (26 de 26, 150 s no Mac do Roberto). Os logs `AT-nnn.antes.log` ainda não foram gravados.
- Revisão adversarial do DESIGN, rodada D1: `EXTERNAL_REVIEW_20261209-165002` (codex + deepseek-v4-flash, US$ 0,0022). 1 achado, N1 HIGH, de redação: a Decision 4 compara `instaláveis` dos 2 lados; o DESIGN já foi esclarecido. Falta criar o ledger.
- Revisão fresca do DESIGN, executando: 8 achados, abaixo. **Nenhum aplicado ainda.**
- Nada foi enviado ao GitHub. A branch `publicada` não existe no `sdd-open`.

## Falta

### 1. Aplicar os 8 achados da revisão fresca

Cada um com um teste que falha antes do conserto. Os ajustes são a decisão do agente, ainda sem código.

| # | Sev | Problema | Ajuste decidido |
|---|---|---|---|
| 1 | HIGH | Skill adulterada e uma entrada do pacote apagada (ex.: `sdd/patterns`), ou pasta sem permissão em `bin/`: o `find` sai 1, vira "não conferida" e **instala o arquivo adulterado** | em `conferiveis`, o código do `find` não decide nada. Depois que o `gh` aprova, falha ao ler a pasta do aluno reprova (2); "não conferida" só sem ferramenta de sha256 |
| 2 | HIGH | `pull` + `checkout publicada` para numa versão velha quando a `publicada` local já existe e a pasta está na `main` ou numa tag | trocar por `fetch`, `checkout publicada`, `pull` nos 7 documentos, no conserto do `init` e do `upgrade` e no `doctor`. Testar os 6 estados: `main`, `publicada`, tag, clone anterior à branch, e os 2 que falharam. Registrar na UX review |
| 3 | MED | `avancar-publicada.sh` decide só por ancestralidade: uma v2.46.9 em commit mais novo faria a branch recuar da v2.47.0; uma correção de linha antiga deixa o job vermelho sem motivo | comparar antes o número da tag da ponta atual: menor ou igual sai 0 sem mexer |
| 4 | MED | `__pycache__` na pasta do pacote reprova, e `git status` não o mostra | continuar reprovando (um `.pyc` plantado roda no lugar do `.py`). Se só houver `__pycache__` a mais, mostrar o comando que apaga essas pastas; no texto geral, `git status --ignored` |
| 5 | MED | Quem seguiu os READMEs ou os quickstarts antigos tem a pasta em `/tmp/sdd-open`, e os comandos novos falham | 1 linha junto do bloco de atualizar: "Não tem a pasta `~/sdd-open`? Rode antes o `git clone` de Instalar" |
| 6 | LOW | Atalho chamado `.DS_Store` e nome com quebra de linha passam como conferidos | ignorar só `.DS_Store` que é arquivo comum; linha repetida na lista reprova |
| 7 | LOW | Outra versão avança entre a leitura e o push: job vermelho com a branch certa | com push recusado, reler a ponta e tentar 1 vez mais. Escrever no DESIGN o `^{commit}` (o script já usa) |
| 8 | LOW | Release em rascunho contaria como publicada (só leitura, não provado) | no passo do avanço, exigir `gh release view "$TAG" --json isDraft --jq .isDraft` igual a `false` (precisa de `GH_TOKEN`) e ajustar a regra de `\|\|` em `erros_avanco` |

### 2. Corrigir as 3 falhas de `test_f51_assinatura`

- `test_versao_sem_release`: provável causa, o `init` do `setUp` agora também chama o `gh` e suja o log. Limpar o log depois do `init`, sem afrouxar a asserção.
- `test_pecas_em_ordem_nos_3` (2 READMEs): a seção da assinatura perdeu o trecho literal `sdd-open.sh upgrade`. Repor no texto, não no teste.

### 3. Fechar o Build

- `test_f22_upgrade`, `test_f22_versao`, `test_sdd_open`, `test_release_workflow`, `test_docs` e `test_windows` **não rodaram** com o código novo: a rodada foi interrompida na pausa.
- Atualizar o DESIGN: achados no Advisor Ledger, Patterns 1 e 2, e `tests/apoio.py` no File Manifest (17 arquivos). Pôr na UX review os textos novos, inclusive o do `doctor` para projeto da `main` com arquivos não publicados.
- Criar `sdd/reviews/LEDGER_REVISAO_ASSINATURA_INSTALACAO.md`, com a rodada D1.
- Evidências, sabotagens, Verify Gate, suíte completa, publish-gate, revisão do código, BUILD_REPORT e `report-lint.py`; medir o tempo da conferência (meta: 30 s).
- Reduzir o tempo do teste novo, se der, e medir o que ele soma ao job do Mac.

### 4. Publicar

Ver Ship.

## Definition of Done

- [ ] Os 11 ATs do DEFINE com evidência e o Verify Gate em 0
- [ ] Versão publicada, e um clone novo pelo README grava `assinatura: conferida`

## ⛔ Landmines desta feature

- Não editar arquivos com uma suíte rodando (LM-070).
- Bloco de documento com caminho absoluto escreve fora da área do teste: aconteceu com `/tmp/sdd-open` (já apagada); `cola()` agora recusa.
- A tag `v2.46.0` existe sem Release: nunca escolher a versão pela última tag.

## Casos e testes em aberto

- Os 8 achados acima. Windows ainda não testado.

## Eventos

- 2026-12-09 — Roberto: "execute o pipeline autonomo até o release." O agente respondeu que para antes de criar a `publicada` e de publicar.
- 2026-12-09 — Roberto: "vou embarcar. documente. pause." Build pausado; suítes em segundo plano encerradas.

## Recomendações

- Começar pelos achados 1 e 2: o 1 anula a conferência, e o 2 muda o texto de todos os documentos.

## Veredito

- Sem release.

## Setup

1. Abrir a sessão na pasta da frente (senão o custo sai zerado) e conferir `git status`: deve estar limpo.
2. Para a revisão, a `OPENROUTER_API_KEY` vai só no ambiente do processo; conferir o saldo antes.

## Tarefas

1. **Aplicar os 8 achados** — Pronto quando: `python3 -B -m unittest discover -s tests -p 'test_f55_assinatura_instalacao.py'` sai 0 com os casos novos.
2. **Corrigir a suíte da F51** — Pronto quando: `python3 -B -m unittest discover -s tests -p 'test_f51_assinatura.py'` sai 0.
3. **Fechar o Build** — Pronto quando: `bash sdd/bin/verify-gate.sh sdd/features/DEFINE_ASSINATURA_INSTALACAO.md` e o `report-lint.py` saem 0.

## Ship

- **Publicar:** pela `sdd-release`. O job do Mac usou 73m42s de 75 na v2.46.1: conferir a folga e, se não couber, subir o limite (medida provisória aceita na F56). A `publicada` precisa existir em `v2.46.1` antes de os documentos novos chegarem à `main`. Nenhuma outra mudança de workflow entra na `main` durante a publicação.
- **Limpar:** worktree e branch da frente, depois de publicar. A 2ª etapa da F55 (frase 🔏/⚠️ e `verificar`) tem DEFINE próprio.

---

## Prompt de retomada

```text
Retome a F55 do SDD Open, 1ª etapa (feature ASSINATURA_INSTALACAO), pausada no Build em 2026-12-09.

Pasta: ~/rdd-worktrees/sdd-open-f55-assinatura-na-instalacao · branch f55-assinatura-na-instalacao.
Leia primeiro sdd/handoffs/HANDOFF_ASSINATURA_INSTALACAO.md; depois o DEFINE e o DESIGN em sdd/features/ e a UX review em sdd/reviews/.

Estado: o código está escrito e o teste novo passou (26 de 26), mas uma revisão achou 8 problemas ainda não corrigidos, 2 deles graves, e a suíte da F51 tem 3 falhas. Nada foi enviado ao GitHub.

Próxima ação: aplique os 8 achados da seção Falta, começando pelo 1 e pelo 2, cada um com um teste que falha antes. Depois corrija a suíte da F51 e feche o Build pela .agents/skills/sdd-build/SKILL.md.

Siga sozinho até a publicação, como pedi, e me mostre o que vai subir antes de criar a branch `publicada` no sdd-open e de publicar.
```

---

## Histórico de slices

### Define ao Build — 2026-12-09

- UX review, Design, revisão adversarial, revisão fresca e 1ª versão do código na mesma sessão.
- O Build começou antes de a revisão fresca terminar; por isso os achados dela chegaram com o código já escrito.
