# HANDOFF: F42 Quadro publicado sem falha silenciosa

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F42_QUADRO_TOKEN_ARQUIVO |
| **Objetivo** | O token do quadro vai para um arquivo do usuário gravado pela pessoa (a IA nunca o vê), o envio do quadro funciona em toda sessão e toda falha diz a causa e o conserto |
| **Status** | ✅ publicada na v2.41.0 (2026-12-04) |
| **Última sessão** | 2026-12-04 |
| **Branch / pasta** | `f42-quadro-token-arquivo` (só local, já integrada por squash em `d5a63a7`) · `~/rdd-worktrees/sdd-open-f42-quadro-token-arquivo` |
| **Artefatos** | `sdd/archive/F42_QUADRO_TOKEN_ARQUIVO/` (DEFINE 1.1, DESIGN 1.3, BUILD_REPORT, ledger da revisão) · `sdd/releases/F42_QUADRO_TOKEN_ARQUIVO/s1_v2.41.0.yaml` · evidência `sdd/reports/evidence/F42_QUADRO_TOKEN_ARQUIVO/` |
| **Verify Gate** | verde em `ddc846c`: 42 testes da F42 e 3.612 da suíte (9 pulados) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-04 · s1 · 2.41.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.41.0 no commit) · trilha completa · d5a63a7
<!-- publicado:fim -->

## Feito

- `sdd/bin/quadro-token.sh` (novo): `guardar <nome>` só num terminal (sem tty sai 64), `read -s`, pasta 700 e arquivo
  600 em `${XDG_CONFIG_HOME:-~/.config}/sdd/quadro/<nome>`, recusa atalho e token acima de 4096 bytes; `conferir <nome>`
  sai 0, 1 ou 2 sem mostrar o valor e com a mesma regra do publicador (pastas `sdd` e `quadro` 700, arquivo comum,
  legível, só caracteres de token, quebra de linha só no fim).
- `sdd/bin/roadmap-publicar.sh`: slot `roadmap.publicar_token`; os 2 slots também do `git config --local`
  (`sdd.quadro-publicar-cmd`, `sdd.quadro-token`); entrega o token só ao comando em `SDD_QUADRO_TOKEN`; lê com
  `O_NOFOLLOW`/`O_NONBLOCK` e `fstat` (FIFO não trava), recusa pasta aberta, atalho, valor fora do molde e mais de
  4096 bytes; nenhum aviso ecoa o nome do slot (pode ser o próprio token); mensagens por causa (token ausente,
  permissão, atalho, fila mais nova que o SDD Open, exit 22 do `curl -f`).
- Skills: `sdd-release` 2.26.0, `sdd-handoff` 2.6.0, `sdd-new-session` 1.13.0 repetem o aviso no resumo final; trocas do
  starter, docs EN e PT (seção "Guardar o token" com a tabela de avisos), `cli-conventions.md`, `config.example.yaml`,
  `MANIFEST.txt`; pinos de versão nos testes antigos.
- Prova: `tests/test_f42_quadro_token_arquivo.py`, 42 testes verdes; vermelho antes de cada conserto (ANTES.log e
  REVISAO-R1 a R6.antes.log); 4 sabotagens do Build e 13 das rodadas 4 a 6, todas pegas (SABOTAGENS.log).
- Revisão adversarial: 6 rodadas (ledger da revisão verde; `sdd-fluxo loop --rodada 6` = PRONTO). Rodadas 4, 5 e 6
  além do teto de 3, cada uma autorizada pelo Roberto. Custo nominal ≈ US$ 2,60 (OpenRouter ≈ US$ 0,10).

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **No SDD Open, para o quadro voltar a ser enviado:** `git config sdd.quadro-publicar-cmd '<comando com
  $SDD_QUADRO_TOKEN>'` e `git config sdd.quadro-token sdd-open` no repositório (vale em todas as pastas de frente), e o
  Roberto roda `bash sdd/bin/quadro-token.sh guardar sdd-open` num terminal dele.
- **Plataforma (outro repositório):** o pedido que ela entrega ao aluno passa a mandar rodar `quadro-token.sh guardar`
  em vez de a IA gravar `export` no perfil.
- `sdd/WORKFLOW_CONTRACTS.yaml` descreve o publicador só pelo slot `roadmap.publicar_cmd`: acrescentar
  `roadmap.publicar_token` e o git config (exits e garantias iguais).
- No Windows (Git Bash) a permissão do arquivo e das pastas do token não é conferida.

Curadoria: na fila (`sdd/curadoria/fila/F42_QUADRO_TOKEN_ARQUIVO/20261204T062307Z`: 7 deltas, 1 promoção).

## Veredito

- 🟡 CONCERNS, sem WAIVED: lint, landmines, drift, testes do diff e os 3 smokes pulados por slot vazio (o
  `sdd/config.yaml` da frente é local). Segurança: varredura sem achado. Desempenho: sem banco.
- Revisão adversarial em 6 rodadas, acima do teto de 3 (cada rodada a mais autorizada pelo Roberto), sem achado HIGH ou
  MEDIUM pendente; a revisão da versão final foi dispensada por ele (motivo no ledger da release).

## Histórico de slices

### Release s1 (v2.41.0) — 2026-12-04

- Retomada depois da pausa: o 1º gate final saiu 2 por um teste da rodada 6 que pulava root sem a constante `SOU_ROOT`
  do `tests/apoio.py` (`test_windows.Pulos`); consertado em `ddc846c` e o gate inteiro rodou de novo, verde.

### Release (em pausa) — 2026-12-03

- Revisão adversarial em 6 rodadas, com achados reais nas rodadas 1 a 6 (pasta aberta, atalho, FIFO, NUL no token, token
  ecoado, teto de tamanho, conferir divergente do publicador), todos aplicados com teste vermelho antes e sabotagem.
- Roberto dispensou a revisão da versão final e pré-autorizou a release com push; o gate final começou e foi interrompido
  pela pausa pedida por ele (embarque).

### Build s1 — 2026-12-03

- Pipeline autônomo: Define (10 ATs, governança N.A., segurança S11 aplicado), Design (6 decisões) e Build no mesmo dia.
  Parado no fim do Build porque o Roberto embarcou; tudo commitado só na branch local.

## Prompt de retomada

```text
A F42 está publicada na v2.41.0. Para o quadro voltar a ser enviado no SDD Open: confira o git config
sdd.quadro-publicar-cmd e sdd.quadro-token do repositório e rode, num terminal seu, bash sdd/bin/quadro-token.sh guardar
sdd-open. A próxima frente da fila é a F41 (Custo da frente).
```
