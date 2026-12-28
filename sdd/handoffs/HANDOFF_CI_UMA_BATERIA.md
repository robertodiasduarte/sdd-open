# HANDOFF: uma bateria de testes por publicação (F97)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_UMA_BATERIA |
| **Código** | F97.1 |
| **Objetivo** | cada publicação testa uma vez só: quando a main e a tag chegam juntas, a execução da main para em verde e a da tag testa e publica |
| **Status** | ✅ publicada em `v2.71.3` (commit `825697c2`), 2026-12-23; Release no ar com atestado; Linux, Mac e as 16 fatias do Windows verdes. Falta a prova real com main e tag juntas (item 1 de "Falta") |
| **Última sessão** | 2026-12-23 |
| **Branch / pasta** | nenhuma: tudo está na `main`; a branch `ci-uma-bateria` só existiu no local e é descartável |
| **Artefatos** | `sdd/archive/CI_UMA_BATERIA/` · `sdd/reports/evidence/CI_UMA_BATERIA/` · `sdd/releases/CI_UMA_BATERIA/s1_v2.71.3.yaml` |
| **Verify Gate** | 🟢 0 em `50cefcc7` (`--strict`; 4987 testes, 0 falhas, 12 pulados): `sdd/reports/evidence/CI_UMA_BATERIA/GATE.log` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-23 · s1 · 2.71.3 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.71.3) · trilha completa · 0019ad3b
<!-- publicado:fim -->

## Falta

1. ✅ ~~Colher a prova real~~ — colhida em 2026-12-24 na v2.72.2 (F87, commit d9cd6400, main e tag no mesmo envio): a execução da main do `release.yml` terminou verde só com o passo de entrada (Testes, macOS, Windows e Publicar release pulados), e a da tag testou e publicou a Release v2.72.2.
2. ✅ ~~Consertar o teste `test_f75_chave_e_data.Volta`~~ — consertado em 2026-12-24 (branch `f75-volta-sinal`): o `roda_pty` ganhou `repete`, e a interrupção do AT-003 manda o sinal (ou o Ctrl-C) de novo se o script não terminar em 1 s. Sob carga (10 processos ocupando a CPU, 90 interrupções), as falhas foram de 28 para 0; sem o `trap`, o AT-003 continua reprovando.
3. ✨ Fazer o `deploy-do-sha.sh` reconhecer a main que parou: com `--branch main` ele a lê como "no ar". Até lá, numa versão com tag, use `--branch vX.Y.Z`.
4. ✨ Fazer o `deploy-espera-testes.py` ler `needs.<job>.result`: hoje ele responde NAO para `!cancelled()` no job que publica.
5. ✅ ~~O `publish-gate.yml` roda a suíte em todo push na main~~ — resolvido em 2026-12-28 pela F104 (commit bd92aabd): push só de papel da fila roda a entrada e a varredura dos documentos; com código, a bateria inteira.
6. 🐛 Modelos sem preço na tabela de custo: `claude-haiku-5-5` e `claude-opus-5-6`.
7. Lint, landmines, drift, testes do diff e smokes pulados: o repositório do pacote não tem `sdd/config.yaml`.
8. ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
9. ✅ ~~Curadoria na fila~~ — julgada no lote de 2026-12-28: os 2 candidatos viraram lições em `sdd/playbook.md`; prova em `sdd/reports/evidence/LOTE_20261228/`.

Veredito 0d: 🟡 CONCERNS (itens 1 a 7); nada WAIVED.

## ⛔ Landmines desta feature

- **Release sem segunda chance:** se a execução da tag falhar por instabilidade, a main não publica mais no lugar dela. **Faça isto:** "Re-run failed jobs" na execução da própria tag; nunca mova nem recrie a tag.
- **Main verde não prova Release:** ela pode ter parado de propósito. **Faça isto:** confira a execução da tag e a Release.
- **`needs` em cadeia:** um passo de entrada vermelho pula os testes e também o job que publica. **Faça isto:** mantenha no `release` a condição `cancelled() == false` com `needs.<job>.result == 'success'` para cada teste.

## Prompt de retomada

```text
A F97 está publicada (v2.71.3). Leia sdd/handoffs/HANDOFF_CI_UMA_BATERIA.md no sdd-open.
Próxima ação: na primeira publicação que acione a main e a tag, rode gh run list --workflow release.yml e
gh release list, confira que só a execução da tag testou e que a Release saiu, e registre o resultado na ficha
da F97 (roadmap-gravar.sh ficha F97). Com a prova feita, proponha ao Roberto encerrar a F97.
Não mova nem apague tag publicada.
```

## Eventos

- 2026-12-23 · Verify Gate vermelho duas vezes com 6 processos, só pelo teste do item 2; verde com 3 processos e os mesmos testes.
- 2026-12-23 · o Roberto aprovou publicar depois da v2.71.2. Main e tag subiram no mesmo envio; só a tag acionou o `release.yml`, como previsto, porque nenhum arquivo do envio está em `on.push.paths`.
- 2026-12-23 · o passo de entrada rodou pela primeira vez no GitHub, numa tag, e liberou a bateria completa. A Release saiu cerca de 2h20 depois do envio; o Mac foi a etapa mais longa (2h15).
- 2026-12-24 · prova real na v2.72.2 (F87): main e tag no mesmo envio; a main parou verde no passo de entrada, e a tag rodou a bateria e publicou. Uma bateria só por publicação, como planejado.
