# HANDOFF: Revisores econômicos (F108)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | REVISORES_ECONOMICOS |
| **Código** | F108 |
| **Objetivo** | quem usa o SDD Open configura os revisores pelo caminho mais econômico para o que já tem, só com modelo aprovado na medição |
| **Status** | 🚢 s1 (o conserto da sugestão de revisores) publicada na v2.79.1 em 2027-01-01. A trava e a reserva paga ficaram guardadas, com as decisões tomadas; frente encerrada pelo Roberto em 2027-01-01 |
| **Última sessão** | 2027-01-01 |
| **Branch / pasta** | `revisores-economicos` · worktree `sdd-open-f108-revisores-economicos` |
| **Artefatos** | `sdd/features/BRAINSTORM_REVISORES_ECONOMICOS.md` · `sdd/features/DEFINE_REVISORES_ECONOMICOS.md` · `sdd/features/DESIGN_REVISORES_ECONOMICOS.md` · `sdd/reports/BUILD_REPORT_REVISORES_ECONOMICOS.md` · `sdd/reports/evidence/REVISORES_ECONOMICOS/` · `sdd/reviews/LEDGER_REVISAO_REVISORES_ECONOMICOS.md` · `tests/test_f108_revisores_economicos.py` |
| **Verify Gate** | verde em 2026-12-31 (`sdd/reports/evidence/REVISORES_ECONOMICOS/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2027-01-01 · s1 · 2.79.1 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main) · trilha completa · 14e44984
<!-- publicado:fim -->

## Falta

1. ✨ Quem já gravou o `deepseek/deepseek-v4-flash`, eliminado na medição, como auditor: o Roberto avisa a turma por mensagem; o diagnóstico não comenta a escolha. As notas da v2.79.1 no GitHub não dizem como trocar, ao contrário do que o DEFINE previa.
2. ✨ Trava do modelo pago em todos os papéis e reserva paga com aceite: guardadas. Retomar se houver novo gasto sem aviso, ou se cuidar dos revisores tomar 3 ou mais vezes por mês. Decisões e notas: seção "Features Removed" do BRAINSTORM.
3. ✨ O programa da revisão ainda aceita o codex e o `openai/gpt-6.1-sol` do OpenRouter como modelos diferentes, para quem escrever essa combinação à mão. A skill não a sugere. Vai junto com a trava.
4. ✨ A estimativa de custo parte das medianas de um repositório só; rever com registros de outros projetos.

Curadoria: na fila (`sdd/curadoria/fila/REVISORES_ECONOMICOS/`).

## Definition of Done

- [x] s1: sugestão só com modelo medido, aviso de mesmo agente, limite mensal e estimativa sem teto
- [ ] Trava e reserva paga: guardadas, sem data

## ⛔ Landmines desta feature

- Nome de modelo e preço não entram nos textos da skill: saem de `sdd/review/sugestoes.tsv` e `sdd/review/precos.tsv`. Mudou a medição, mude a tabela.
- `sdd/review/` aciona o `release.yml`: mudar só uma tabela já publica versão nova.
- Com o codex instalado, o `gpt-6.1-sol` pago não é sugerido, porque é o modelo que o codex já usa.
- Arquivo novo, teste inclusive, entra no `MANIFEST.txt` no mesmo commit. Antes de pedir o OK, rode como a CI: `P="$(bash scripts/montar-pacote.sh)"; PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P"`.
- Preço só da lista pública do OpenRouter, com a data da consulta.
- Testes da skill e do script nunca chamam modelo pago: a chave é fictícia.

## Casos e testes em aberto

- `test_python_resolver` (Limpeza) reprova só na sessão do agente, pela proteção contra apagar arquivos.

## Eventos

- 2026-12-31 — A conta da frente inteira deu "não fazer". O Roberto escolheu só o conserto e guardou a trava e a reserva.
- 2026-12-31 — Atalho no comando para usar o modelo pago na hora: recusado pelo Roberto, porque um texto de retomada o copiaria.
- 2027-01-01 — v2.79.1 autorizada pelo Roberto.
- 2027-01-01 — v2.79.1 no ar, no commit `22d21f7d` (o primeiro envio, `14e44984`, foi barrado). Uma fatia do Windows passou do teto de tempo (`test_f22_upgrade`, lentidão conhecida) e passou na repetição.
- 2027-01-01 — Auditor eliminado: o Roberto escolheu avisar a turma por mensagem, sem versão nova, e encerrar a frente.

## Veredito

- 🟡 CONCERNS: os avisos estão em `sdd/releases/REVISORES_ECONOMICOS/s1_v2.79.1.yaml`.

---

## Prompt de retomada

```text
Retomar a F108 (revisores econômicos) do SDD Open. Responda em português, em linguagem para leigo.

Contexto: a s1 saiu na v2.79.1. A skill sdd-configurar-revisores sugere só modelo aprovado na medição da F106. A trava do
modelo pago e a reserva paga ficaram guardadas, com as decisões já tomadas.
Pasta: a worktree sdd-open-f108-revisores-economicos, branch revisores-economicos. Antes de tudo: git fetch origin e git merge --ff-only origin/main.
Leia primeiro: sdd/handoffs/HANDOFF_REVISORES_ECONOMICOS.md, depois sdd/features/BRAINSTORM_REVISORES_ECONOMICOS.md, da seção
"Features Removed" até "Notas para a retomada".
Estado do gate: sdd/bin/verify-gate.sh sdd/features/DEFINE_REVISORES_ECONOMICOS.md saiu 0 em 2026-12-31.

Próxima ação: confirmar com o Roberto o motivo da retomada (novo gasto sem aviso, ou 3 ou mais vezes por mês cuidando dos
revisores) e refazer a conta com bash sdd/bin/carteira.sh conta --de <arquivo>. Só depois, /sdd-define da trava.
Não faça: afrouxar a regra de auditor diferente do revisor; mudar os revisores configurados no computador; chamada paga sem OK.
Landmines: mudar sdd/review/ publica versão nova; preço só da lista pública, com data.
```

---

## Histórico de slices

### s1 — 2027-01-01

- Revisão externa em 5 rodadas, com o codex revisando e o claude auditando, pelas assinaturas: 2 achados corrigidos com teste, 2 rebatidos com prova; a última, sobre o conserto inteiro, sem achados.
- O primeiro envio foi barrado na CI, antes de publicar: o teste novo não estava no `MANIFEST.txt`. A correção não mexia em arquivo que dispara o `release.yml`, por isso saiu com a tag `v2.79.1` no mesmo envio.
- A sabotagem do AT-005 passou calada na primeira vez; o teste ganhou os casos de linha sem data e linha curta.
- As 2 execuções do cenário de um agente só apontaram que o texto dizia "uma outra IA revisa" justo no caminho em que a mesma revisa; corrigido na skill e no guia do aluno.
