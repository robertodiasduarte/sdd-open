# Normas Brasileiras de Contabilidade — quadro geral

> **Do que trata:** qual norma contábil cada entidade aplica, desde quando, e a correspondência entre NBC, CPC e IFRS.
> **Para quem:** profissional da contabilidade que precisa saber "qual norma vale para este cliente neste exercício?"
> **Data-base:** 2026-12-17
> **Última revisão:** 2026-12-17
> **Revisado por:** PENDENTE DE REVISÃO
> **Última pesquisa:** 2026-12-28 (normas: CFC e Diário Oficial desde 17/12/2026, mais NBC TG 12, 36 e 40; soluções de consulta: lacuna, não procuradas; decisões judiciais: lacuna, não procuradas; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta, CFC no Diário Oficial)

Em 17/12/2026 foram lidas as listas do CFC e do CPC, a NBC TG 51 e as Revisões NBC 23, 31 e 33. A ITG 1000 e as NBC TG 1001 e 1002 da pasta são idênticas às cópias do CFC. As demais NBC TG completas só foram conferidas pela lista. Em 28/12/2026 foi lida a NBC TG 52, publicada em 21/12/2026.

## Comece por aqui

Para decidir a norma de um cliente, leia [quick-reference.md](quick-reference.md). Para saber se um arquivo de CPC está atual, use a [correspondência](reference/correspondencia.md). Para o que vale em cada data, veja o [RULE_MAP.md](RULE_MAP.md).

## Conceitos — para entender

| Arquivo | Do que trata |
|---|---|
| [concepts/quatro-niveis-de-norma.md](concepts/quatro-niveis-de-norma.md) | os quatro conjuntos de normas, por porte |
| [concepts/cpc-e-nbc.md](concepts/cpc-e-nbc.md) | o que é do CPC, o que é do CFC e como as revisões funcionam |

## Receitas — para fazer

| Arquivo | Resolve |
|---|---|
| [patterns/escolher-norma-por-porte.md](patterns/escolher-norma-por-porte.md) | qual norma a entidade aplica |
| [patterns/conferir-versao-vigente.md](patterns/conferir-versao-vigente.md) | se o texto em mãos ainda vale |

## Regras, fontes e referência

- [RULE_MAP.md](RULE_MAP.md) — cada regra com vigência, fonte e status (gerado; não editar à mão)
- [fontes/CATALOGO.md](fontes/CATALOGO.md) — cada documento lido, com SHA-256
- [reference/correspondencia.md](reference/correspondencia.md) — NBC × CPC × IFRS × arquivo da pasta
- [reference/em-consulta.md](reference/em-consulta.md) — minutas que ainda não são norma
- `log.md` — o histórico da base

## Conflitos entre fontes

- **Um ano ou dois para mudar de faixa.** ITG1000-5C e ITG1000-5D classificam pela receita do exercício anterior, um só. TG1001-P3 e TG1002-P3 só obrigam a trocar de norma após 2 anos consecutivos acima do limite. Esta base usa a ITG 1000 para o primeiro enquadramento e os 2 anos para a troca. Leitura escolhida por Roberto Dias Duarte em 2026-12-17; é interpretação, sem texto do CFC que resolva o conflito.
- **Adoção antecipada da NBC TG 51.** Afeta TG51-VIGENCIA. O texto da norma não trata do assunto; a CRCRS-TG51 diz que é permitida. Esta base não antecipa. A dúvida sobre a data do DOU foi resolvida: publicação em 22/12/2025 e retificação em 25/02/2026.
- **NBC TG 18 (R4).** A CFC-LISTA informa DOU de 22/12/2017 e correlação com o CPC 18 (R2), mas o link da própria linha é de 2024, e a CPC-LISTA traz o CPC 18 (R3), divulgado em 23/09/2024. Esta base supõe que a R4 corresponde ao CPC 18 (R3). Não confirmado.

## Alterado desde a última revisão

- rules/TG03-RETIFICACAO.md — 2026-12-17 (ingerir)
- rules/TG51-VIGENCIA.md — 2026-12-17 (ingerir)
- rules/REV29-VIGENCIA-2026.md — 2026-12-17 (ingerir)
- rules/REVNBC23-TG1000.md — 2026-12-17 (ingerir)
- concepts/cpc-e-nbc.md — 2026-12-17 (ingerir)
- patterns/conferir-versao-vigente.md — 2026-12-17 (ingerir)
- index.md — 2026-12-30 (ingerir)
- rules/TG52-7-QUEM-PODE-OPTAR.md — 2026-12-29 (ingerir)
- rules/TG52-20-AO-OPTAR.md — 2026-12-30 (ingerir)
- fontes/CATALOGO.md — 2026-12-30 (ingerir)
- reference/em-consulta.md — 2026-12-29 (ingerir)
- reference/correspondencia.md — 2026-12-29 (ingerir)
- quick-reference.md — 2026-12-29 (ingerir)

## O que este domínio NÃO cobre

- O conteúdo técnico de cada norma (reconhecimento, mensuração, divulgação): fica para as bases por tema. Já existem as de [demonstrações contábeis](../nbc-demonstracoes-contabeis/index.md), [pequenas e microempresas](../nbc-pequenas-e-micro/index.md), [ativos](../nbc-ativos/index.md), [receitas e passivos](../nbc-receitas-e-passivos/index.md), [instrumentos financeiros](../nbc-instrumentos-financeiros/index.md), [grupos e investimentos](../nbc-grupos-e-investimentos/index.md), [entidades sem fins lucrativos](../nbc-entidades-sem-fins-lucrativos/index.md) e [agronegócio](../nbc-agronegocio/index.md).
- Cooperativas, desportivas e previdência complementar: só aparecem na correspondência.
- Auditoria, perícia, setor público, sustentabilidade e normas profissionais (NBC TA, TP, TSP, TDS, PG e outras).
- Apuração de tributos.

---

> **Responsabilidade:** esta base não é aconselhamento tributário, contábil ou jurídico. A IA organiza e redige; quem responde pelo conteúdo é o profissional que revisou. Antes de um software consumir esta base, ela é revisada e validada com `validate_kb.py --strict`.
>
> **A data do arquivo e o nome não provam vigência.** Vale o que o catálogo registra: versão, data de captura e SHA-256.
