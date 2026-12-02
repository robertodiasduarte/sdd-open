# HANDOFF: F36S3 Consertos do `seguranca-app.sh`

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S3_SEGURANCA_APP_CONSERTOS |
| **Objetivo** | Consertar os 8 defeitos do `sdd/bin/seguranca-app.sh` achados na revisão de 01/12 e os 2 pontos que a S2 deixou no raio de impacto; fazer a revisão externa que a `v2.36.0` dispensou |
| **Status** | ✅ DoD fechado — `v2.36.2` pronta para publicar (ledger `s1_v2.36.2.yaml`, veredito 🟡 CONCERNS); o envio à `main` e o CI ficam com a sessão principal |
| **Última sessão** | 2026-12-01 |
| **Branch / pasta** | `f36s3-consertos` · `~/rdd-worktrees/sdd-open-f36s3-consertos` (rebase sobre a `v2.36.1`) |
| **Artefatos** | `sdd/archive/F36S3_SEGURANCA_APP_CONSERTOS/` (DEFINE, DESIGN, BUILD_REPORT, governança, ledger da revisão) · ledger `sdd/releases/F36S3_SEGURANCA_APP_CONSERTOS/s1_v2.36.2.yaml` · evidência `sdd/reports/evidence/F36S3_SEGURANCA_APP_CONSERTOS/` |
| **Verify Gate** | 🟢 0 em `86995ce` (3.345 testes, 7 pulados, mais 95 da F36; `evidence/F36S3_SEGURANCA_APP_CONSERTOS/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-01 · s1 · 2.36.2 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main; next-version.sh calcula v2.36.2) · trilha completa · 3b3676c
<!-- publicado:fim -->

## Feito

- `seguranca-app.sh` 1.2.1: núcleo com `python3 -I` (um `json.py` na pasta ou no `PYTHONPATH` não roda); corpo maior
  que 512 KiB deixa "(parcial)"; CSP julga `script-src-elem` e `script-src-attr`; HSTS pela gramática da RFC 6797;
  `Referrer-Policy` pelo último valor conhecido; `/.env`, `/.git/HEAD` e `.map` sem resposta em "Não conferido";
  `--ficha` sem 64 por estado do projeto; ERRO DE USO com `data · commit`; gatilhos com maiúscula, acento ou espaço.
- `lib/python.sh`: a sondagem da versão roda com `-E -s` (um `sitecustomize.py` no `PYTHONPATH` rodava nela).
- `sdd-seguranca` 1.2.1, `sdd-release` 2.24.1 (`references/seguranca.md`: caso parcial e `--ficha` sem 64),
  `sdd-define` 2.11.1 (`web/MODO_WEB.md` com os 6 nomes exatos dos gatilhos); docs EN e PT e `cli-conventions`.
- 13 testes novos (9 ATs e 4 da rodada 4), cada um vermelho no código anterior (o da R2@claude fica de regressão);
  12 sabotagens da S3 pegas e as 13 da S1/S2 de novo pegas.
- Revisão externa: DESIGN (D1) e 4 rodadas do código, a 4ª por exceção (D3), cobrindo o bloco da S2 dispensado na
  `v2.36.0`; 19 linhas no ledger, 16 aplicadas e 3 rebatidas com evidência. Raio de impacto sem quebra
  (`evidence/F36S3_SEGURANCA_APP_CONSERTOS/RAIO.md`).

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **Consertos da rodada 4 sem revisão externa própria:** chave do próprio cliente no `*.supabase.co`, `max-age` com
  milhares de dígitos e corte na sonda do cadastro têm teste vermelho no código anterior e sabotagem pega; o `loop`
  parou de novo no teto. A próxima frente que mexer no `seguranca-app.sh` revisa esse trecho.
- **Auditor:** o `deepseek-v4-flash` discordou de 2 achados reais na rodada 4 (medidos vermelhos); o veredito do
  auditor não basta para rebater achado.
- **Sondagem do Python com `-E -s`:** um Python que só roda com `PYTHONHOME` no ambiente deixa de ser escolhido
  (nenhum caso conhecido; `SDD_PYTHON` continua valendo).
- **Caminho da home em documentos antigos:** 463 arquivos versionados (BRAINSTORM, DEFINE, AVALIACAO e evidências de
  frentes antigas) ainda trazem o caminho absoluto da home; nesta frente só os da S2 e da S3 foram mascarados.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes
  pulados.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
- Curadoria: na fila (`sdd/curadoria/fila/F36S3_SEGURANCA_APP_CONSERTOS/20261202T025501Z`, 11 deltas, 0 candidatos, 1 sugestão).

## Veredito

- 🟡 CONCERNS: consertos da rodada 4 sem revisão externa própria (dispensa registrada no ledger, depois da exceção D3);
  slots vazios; avaliador N.A. (1 camada). Nenhum WAIVED.

## Histórico de slices

### Release s1 (`v2.36.2`) — 2026-12-01

- Rebase sobre a `v2.36.1` (no `tests/test_f16w_passo0.py`, ficou a versão da `main`). D4 no teto de 3 rodadas; o
  Roberto decidiu a 4ª como exceção (D3), que achou 3 defeitos reais. Caminho da home mascarado nos logs da S2
  (`GATE*.log`) e da S3. Lições: o auditor barato erra o veredito de achado com cenário concreto (medir antes de
  rebater); o `*.supabase.co` casa duas formas de endereço na mesma chamada.
