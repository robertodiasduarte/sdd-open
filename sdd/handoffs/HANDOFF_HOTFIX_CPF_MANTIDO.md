# HANDOFF: CPF mantido vale só para o número autorizado (F109)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_CPF_MANTIDO |
| **Código** | F109 |
| **Objetivo** | a autorização para manter um CPF no DEFINE vale só para o número autorizado; e o `verify-gate.sh` e o `gate-baseline.sh` dão o mesmo resultado com saída pequena e grande |
| **Status** | ✅ publicada na v2.79.3 e frente encerrada, em 2027-01-02 |
| **Última sessão** | 2027-01-02 |
| **Branch / pasta** | `hotfix-cpf-mantido` · worktree `sdd-open-f109-hotfix-cpf-mantido` |
| **Artefatos** | `sdd/archive/HOTFIX_CPF_MANTIDO/` · `scripts/motor_revisao.py` · `sdd/bin/verify-gate.sh` · `sdd/bin/gate-baseline.sh` · `tests/test_f109_hotfix_cpf_mantido.py` |
| **Verify Gate** | verde em 2027-01-02, com a main junta |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2027-01-02 · fix-1 · 2.79.3 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main) · trilha completa · 7d8f9ac2
<!-- publicado:fim -->

## Falta

1. 🐛 **Tirar a marca de exceção local** na linha 219 do `verify-gate.sh`, no projeto que achou o defeito, depois de atualizar esse projeto para a v2.79.3.
2. 🐛 **Frente própria:** a mesma busca (`printf` com `grep -q`) continua em outros 10 scripts de `sdd/bin`, por decisão do Roberto. Ainda não está na fila.
3. ✅ **F109 encerrada na fila** em 2027-01-02, com o OK do Roberto. Os itens 1 e 2 seguem abertos, fora desta frente.

Curadoria: na fila (`sdd/curadoria/fila/HOTFIX_CPF_MANTIDO/`).

Alertas de segurança: nenhum. Conferência do app publicado: desligada (o pacote não tem app).

## Definition of Done

- [x] AT-001 a AT-012 com teste, cada um com o antes gravado
- [x] Sabotagens acusadas e revisão externa sem achado grave aberto
- [x] v2.79.3 publicada, com os arquivos do conserto conferidos no pacote baixado

## Veredito

CONCERNS. A lista de avisos está no ledger da release. Linux, macOS e Windows, que faltavam conferir antes do envio, passaram no GitHub antes de a versão sair.

## ⛔ Landmines desta feature

- O `motor_revisao.py` é um só, copiado em 3 skills: mude `scripts/motor_revisao.py` e rode `python3 scripts/gerar-motor-revisao.py`.
- O arquivo local da decisão fica na pasta pessoal, nunca no projeto. Teste nenhum pode gravar no arquivo real de quem roda a suíte.
- A linha do registro não se edita à mão: a decisão deixa de valer e a pergunta volta.
- Se o `manter-cpf` não conseguir gravar o registro, o arquivo local anterior tem de voltar como estava.

## Eventos

- 2027-01-02 — O Roberto escolheu guardar a impressão digital fora do projeto, pedir a decisão de novo nos registros antigos e consertar o gate inteiro com a linha irmã.
- 2027-01-02 — Revisão IRPF dispensada pelo Roberto: a frente não cria nem aplica regra de imposto.
- 2027-01-02 — A conferência da release achou uma quebra: relatório pronto, aberto em outro computador, seguia reprovado depois da decisão nova. Consertada antes do envio.
- 2027-01-02 — A main andou com a F106 entre o OK e o envio. O commit foi refeito em cima dela, com o mesmo conteúdo. A v2.79.3 leva também os programas da s4 da F106.
- 2027-01-02 — v2.79.3 no ar, com Linux, macOS e Windows verdes no GitHub e o pacote baixado conferido. Frente encerrada pelo Roberto.
