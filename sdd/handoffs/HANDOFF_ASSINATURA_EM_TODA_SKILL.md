# HANDOFF: ASSINATURA_EM_TODA_SKILL, linha de abertura em toda skill (F66)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_EM_TODA_SKILL |
| **Código** | F66.1 |
| **Objetivo** | toda skill do SDD Open abre com uma linha: a assinatura conferida, se o SDD Open do projeto está em dia (com o comando de atualização quando não está) e se a cópia carregada da skill é a do projeto |
| **Status** | ✅ publicada na Release v2.55.1 (2026-12-14); a tag v2.55.0 ficou sem Release |
| **Última sessão** | 2026-12-14 |
| **Branch / pasta** | `f66-assinatura-em-toda-skill` · `~/rdd-worktrees/sdd-open-f66-assinatura-em-toda-skill` |
| **Artefatos** | `sdd/archive/ASSINATURA_EM_TODA_SKILL/` (BRAINSTORM, DEFINE, UX_REVIEW, DESIGN, BUILD_REPORT e ledger da revisão) |
| **Verify Gate** | `--strict` exit 0 sobre o código publicado; suíte inteira verde (4.137 testes, antes do conserto do Windows); CI da v2.55.1 verde (run 49240285413) |
| **Curadoria** | na fila: `sdd/curadoria/fila/ASSINATURA_EM_TODA_SKILL/20261214T091654Z` (11 deltas) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-14 · s1 · 2.55.1 · shipado · PASS · deploy release automática pelo workflow release.yml, disparada pela tag v2.55.1 · trilha completa · e0f7fa06
- 2026-12-13 · s1 · 2.55.0 · shipado · PASS · deploy release automática pelo workflow release.yml, disparada pela tag v2.55.0 · trilha completa · 0aa26216
<!-- publicado:fim -->

## Feito

- **Script novo `sdd/bin/abertura.sh`:** junta a frase da assinatura (F55) e a consulta de versão (F22) numa linha curta; no máximo 3 linhas (assinatura não conferida, SDD Open desatualizado, cópia da skill de outra versão). Nunca bloqueia, nunca pergunta, sai 0; consulta anônima e desligável; resultado guardado fora do projeto até o fim do dia (falha: 1 hora).
- **27 skills** com a instrução `**Abertura.**` (a "Assinatura." das 7 de fase foi trocada) e plano B pelo `versao-nova.sh`; versão patch em todas; o starter não leva a linha. A `sdd-new-session` e a `sdd-release` não repetem o aviso de atraso que a abertura já deu.
- **Revisão externa:** D1 e 4 rodadas do código; 4 graves aplicados (cache dentro do projeto por caminho, `..` ou atalho; epoch octal), os demais aplicados ou rebatidos com evidência; nenhum pendente.
- **Decidi sozinho (pipeline autônomo):** a linha em toda chamada, curta; cache do dia fora do projeto; projeto antigo sem caminho (limite registrado, plano B pelo `versao-nova.sh`); uma linha normal e uma por problema; as 27 skills numa release só; a cópia conferida contra a `.agents/` do projeto.

## Falta

- ✨ **Projeto anterior à v2.55.0 não tem o `abertura.sh`:** a skill nova cai no `versao-nova.sh` se ele existir (desde a v2.17); sem os dois, nada. O 1º aviso de atraso desses projetos continua vindo do doctor, da `sdd-new-session` e da `sdd-release`. Limite do método, registrado no BRAINSTORM.
- ✨ **Varredura local do Snyk não rodada:** o modo automático da sessão recusou o `uvx snyk-agent-scan`. O auditor de skills do gate não piora nenhuma nota (AT-010); conferir a nota do skills.sh depois da v2.55.1.
- ✨ **`assinatura-frase.sh` antigo editado pelo aluno:** o upgrade não o troca, e a linha curta 🔏 some sem erro (o doctor já avisa o arquivo editado). Raio de impacto, sem conserto nesta frente.
- ✨ **Duas aberturas ao mesmo tempo** podem consultar o remoto duas vezes (R3@codex da rodada 2, rebatido por escopo).
- 🛡️ Nota da plataforma: nada a medir neste repositório (sem Vercel nem Cloudflare).

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Suíte inteira verde (4.137 testes) e CI das 3 plataformas verde na v2.55.1
- [x] Revisão externa sobre o código final sem achado pendente (rodada 4)
- [x] Raio de impacto sem consumidor quebrado; varreduras de segurança e de segredos sem achado

## ⛔ Landmines desta feature

- Caminho do Windows chega com `\`: toda conferência que corta o caminho por `/` precisa normalizar antes (`${dir//\\//}`). Foi o que segurou a v2.55.0; o Mac e o Linux não pegam.
- A suíte inteira leva cerca de 55 min: não edite a árvore com ela rodando (LM-003); aqui ela foi parada duas vezes por isso.
- `report-lint` exige a 1ª linha do `AT-nnn.antes.log` igual à do `AT-nnn.log`, e o AT `shall continue to` com o antes verde: grave o antes numa árvore da base (`git archive`) com o mesmo comando.
- Versão minor manual: tag anotada e push atômico (`git push --atomic origin HEAD:main refs/tags/vX.Y.Z`); sem a tag no mesmo push, o `release.yml` publica latest + 1 patch.

## Eventos

- 2026-12-13 — Roberto: pipeline autônomo do brainstorm ao push, release e push autorizados com "tudo ok"; paradas só nos 8 casos críticos.
- 2026-12-13 — v2.55.0 enviada (`0aa2621`); sem Release: 2 das 16 fatias do Windows vermelhas (6 testes do cache com caminho `C:\...`).
- 2026-12-14 — Roberto escolheu a opção A: conserto (`b9124a3`) com teste que reproduz no Mac, rodada 4 da revisão, v2.55.1 enviada (`e0f7fa0`) e no ar.

## Veredito

- v2.55.0: PASS na release, tag sem Release (CI do Windows vermelho; aviso no `s1_v2.55.1.yaml`).
- v2.55.1: PASS, no ar.

## Prompt de retomada

```text
F66 (ASSINATURA_EM_TODA_SKILL) publicada na v2.55.1. Leia sdd/handoffs/HANDOFF_ASSINATURA_EM_TODA_SKILL.md (## Falta)
e sdd/archive/ASSINATURA_EM_TODA_SKILL/. Pendências: conferir a nota do skills.sh/Snyk das 27 skills na v2.55.1
e decidir se vale uma frente para o projeto antigo sem abertura.sh.
```
