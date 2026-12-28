# HANDOFF: push só de papel da fila não roda a bateria (F104)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_PAPEL_SEM_BATERIA |
| **Código** | F104.1 |
| **Objetivo** | uma gravação da fila usa 2 tarefas no GitHub, e não 18; push com código continua testado por inteiro |
| **Status** | ✅ na `main` (commit `bd92aabd`), 2026-12-28, sem tag e sem versão nova: nada muda no que o `init` instala |
| **Última sessão** | 2026-12-28 |
| **Branch / pasta** | nenhuma: tudo está na `main`; a branch `ci-papel-sem-bateria` só existiu no local e é descartável |
| **Artefatos** | `sdd/archive/CI_PAPEL_SEM_BATERIA/` · `sdd/reports/evidence/CI_PAPEL_SEM_BATERIA/` · `sdd/releases/CI_PAPEL_SEM_BATERIA/s1_2026-12-28.yaml` |
| **Verify Gate** | 🟢 0 em `8174735f` (5111 testes, 0 falhas, 12 pulados): `sdd/reports/evidence/CI_PAPEL_SEM_BATERIA/DRIVE-gate-r1.log` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-28 · s1 · null · shipado · CONCERNS · deploy no-op (sem tag e sem versão nova; nada muda no que o init instala; a próxima versão leva o programa e os testes no pacote) · trilha completa · bd92aabd
<!-- publicado:fim -->

## Falta

1. ✅ ~~Colher a prova real~~ — colhida em 2026-12-28: o push `bd92aabd`, com código, rodou a bateria inteira (20 tarefas) e terminou verde em Linux, macOS e Windows; a gravação da fila `323f8297` (F103), só de papel, rodou 2 tarefas em 1 min 13 s. Antes, cada gravação rodava 18 tarefas, por cerca de 2 horas.
2. ✨ Cobrir com teste o `--ignore-submodules=none` e o link que volta a ser arquivo comum (achados leves A1 e A2 do avaliador). O programa acerta os dois casos; falta o teste que o proteja.
3. ✨ Vizinho da F99: o `deploy-do-sha.sh` com `--workflow publish-gate.yml` leria um verde só de papel como prova de um commit de código vermelho. Ninguém o chama assim hoje.
4. ✨ A varredura dos documentos lê a árvore final do push: segredo posto num commit e tirado no seguinte, no mesmo push, não é acusado. Já era assim antes desta frente.
5. ✨ Ficha, colheita e relatórios (`sdd/handoffs/`, `sdd/curadoria/`, `sdd/reports/`) não são papel da lista: o commit de encerramento de uma frente ainda roda a bateria inteira.
6. 🐛 Modelo sem preço na tabela de custo: `claude-opus-5-6`.
7. Lint, landmines, drift, testes do diff e smokes pulados: slots vazios.
8. ✅ ~~Curadoria na fila~~ — julgada no lote de 2026-12-28: os 2 candidatos viraram lições em `sdd/playbook.md`; prova em `sdd/reports/evidence/LOTE_20261228/`.

Veredito 0d: 🟡 CONCERNS (itens 1 a 7). WAIVED · classe=Verify Gate · finding=repetição do teste final na árvore juntada · motivo=a main ganhou só documentos depois do teste verde, 226 testes repetidos na árvore juntada e a bateria inteira roda no push · por=Roberto · data=2026-12-28

## ⛔ Landmines desta feature

- **Verde não prova teste:** a execução verde do `publish-gate.yml` pode ser de um push só de papel. **Faça isto:** olhe o job `gate` da execução do commit de código; `skipped` não é verde.
- **Papel verde depois de código vermelho:** a última execução da main pode ser a de uma gravação da fila. **Faça isto:** confira a execução do seu commit, com `gh run list --commit <sha>`.
- **Teste que lê a fila:** um teste novo que leia papel da lista por variável, ou varrendo o repositório, escapa da conferência. **Faça isto:** leia o `MANIFEST.txt`, ou ponha o arquivo em `LIDO_POR_TESTE`, no `scripts/papel-sem-bateria.py`.

## Prompt de retomada

```text
A F104 está na main (bd92aabd) e encerrada. Leia sdd/handoffs/HANDOFF_CI_PAPEL_SEM_BATERIA.md no sdd-open.
Não há próxima ação obrigatória. Se for mexer na lista de papel, comece por scripts/papel-sem-bateria.py e por
tests/test_f104_papel_sem_bateria.py; os itens 2 a 5 de "Falta" são sugestões de frente.
```

## Eventos

- 2026-12-28 · o build achou dois testes que liam a fila inteira (`test_f17_textos.py` e `test_seguranca_catalogo.py`): um termo escrito nela reprovaria o próximo push de código. Passaram a ler só o pacote.
- 2026-12-28 · revisão externa: 2 rodadas do DESIGN e 2 do código, US$ 3,16; 2 achados leves aplicados e 5 rebatidos com prova.
- 2026-12-28 · o Roberto autorizou o teste final sem a proteção do `rm`, só nesse comando, e a publicação sem repetir o teste na árvore juntada.
