# HANDOFF: compartilhar na biblioteca do grupo (F80, a skill sdd-compartilhar)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_COMPARTILHAR |
| **Código** | F80 |
| **Objetivo** | o aluno publicar, de dentro do agente, a base de conhecimento, a engenharia reversa ou a especificação que produziu, com uma confirmação e sem expor dado privado |
| **Status** | ✅ publicada em `v2.69.1` (SHA `477413c8`), 2026-12-23; Release no ar com atestado; testes do GitHub verdes no Windows, no Linux e no Mac |
| **Última sessão** | 2026-12-23 |
| **Branch / pasta** | nenhuma: a frente está encerrada e tudo está na `main`; branch e pasta locais são descartáveis |
| **Artefatos** | `sdd/archive/SDD_COMPARTILHAR/` · `sdd/reports/evidence/SDD_COMPARTILHAR/` · `sdd/releases/SDD_COMPARTILHAR/s1_v2.69.1.yaml` |
| **Verify Gate** | 🟢 0 em `e6e60ebb` (`--strict`; suíte inteira, 4880 testes, 12 pulados): `sdd/reports/evidence/SDD_COMPARTILHAR/VERIFY-GATE-release.log` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-22 · s1 · 2.69.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.69.1 no mesmo commit) · trilha completa · 477413c8
<!-- publicado:fim -->

## Feito

- A skill 1.0.1: `preparar` (cópia limpa), `cortes`, `autorizar`, `enviar` e `descartar`, contra o contrato v1. Só item novo.
- 88 testes contra um servidor falso (1 só no Windows, com junção de verdade).
- O teto da suíte do Mac foi de 120 a 180 min em `release.yml` e `publish-gate.yml`, com o OK do Roberto.

## Falta

1. ✨ **Dividir a suíte do Mac em partes**, como a do Windows (é a F56, na fila): na prova desta versão ela levou 131 min; o teto de 180 é provisório.
2. ✨ Fatia futura: atualizar item já publicado.
3. ✨ `docs/cli-conventions.md` não lista os códigos de saída do `compartilhar.sh`, e o mapa das transversais do guia do aluno não cita a skill.
4. 🐛 O `verify-gate.sh` interrompido por sinal grava exit 0 no trace (defeito antigo, achado aqui).
5. 🐛 O modelo `claude-opus-5-6` está sem preço na tabela de custo.
6. As tags v2.68.0 (outra frente) e v2.69.0 (esta) existem sem Release: a CI do Windows as barrou. Não se movem nem se apagam; a v2.69.1 contém o código das duas.
7. Limites da limpeza automática: estão no DEFINE ("O que a limpeza não garante") e no cartão que a pessoa lê antes do sim.
8. Lint, landmines, drift, testes do diff e smokes pulados: o repositório do pacote não tem `sdd/config.yaml`; a suíte inteira rodou à parte.
9. ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
10. ✅ **Curadoria: julgada** no lote de 2026-12-23 (`0ffa65f1`), publicado na v2.71.2. Dois candidatos desta feature foram barrados por citarem uma seção que não existe no playbook; para entrar, precisam ser reescritos e colhidos de novo.

Veredito 0d: 🟡 CONCERNS (itens 1 e 3 a 8, e o avaliador com NEEDS_WORK no ciclo 7, sem achado grave: regra do Roberto); nada WAIVED.

## O que a plataforma precisa fazer

1. A revisão externa completa da fatia 2c (a publicação pelo terminal).
2. Avaliar os 3 ajustes da seção "Ajustes no servidor" do BUILD_REPORT arquivado: lista de categorias no contrato, limites de arquivo no contrato e um passo para apagar rascunho. Nenhum impede a skill.
3. Só depois disso, e com o OK do Roberto, ligar a abertura da biblioteca.

## ⛔ Landmines desta feature

- O repositório é público: sem nome de plataforma, domínio, e-mail ou caminho da máquina no pacote, nos testes e nos logs.
- Regra nova de limpeza sempre com o par "o dado sai, o texto vizinho fica", e com teste que falhe no commit anterior.
- Mudou script da skill: rode a suíte do Windows num ramo de prova antes da tag. Foi lá que apareceram os 3 defeitos que o Mac não mostra.

## Prompt de retomada

```text
A F80 está publicada (v2.69.1). Leia sdd/handoffs/HANDOFF_SDD_COMPARTILHAR.md. No sdd-open restam os itens 1 a 5 de "Falta"; o que é
da plataforma (seção própria) é outra sessão, no repositório dela. Não chame servidor de verdade, não use permissão real e não ligue a
abertura da biblioteca sem o OK do Roberto.
```

## Eventos

- 2026-12-22 · v2.69.0 barrada pela CI do Windows; 3 defeitos consertados com teste vermelho antes; 3 provas num ramo à parte.
- 2026-12-23 · a prova foi cortada 3 vezes no teto do Mac; teto novo, prova verde e v2.69.1 publicada.
- 2026-12-23 · lote de curadoria: LM-090 a LM-093 novas, F94 e F95 na fila. A v2.69.2 não saiu (a v2.70.0 foi marcada enquanto os testes dela rodavam) e o lote saiu na v2.71.2.
- 2026-12-23 · frente encerrada no roadmap.
