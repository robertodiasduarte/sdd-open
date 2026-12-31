# Ano-teste de 2026

> **O que é:** o ano em que CBS e IBS aparecem na NF-e com alíquotas de referência baixas, convivendo com os tributos que vão substituir, para testar leiaute, emissão e apuração.
> **Fonte:** NT 2025.002-RTC v1.51 (p. 7, 42, 45, 47 e 49), capturada em 2026-09-27, e Ato Conjunto RFB/CGIBS nº 4/2026 (art. 1º), capturado em 2026-12-30 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** 2026-01-01 a 2026-12-31 (as datas de exigência do grupo por CRT seguem as regras citadas)

## Por que isto existe

Trocar cinco tributos por três exige que emissores, SEFAZ e contribuintes provem que o novo leiaute funciona antes de ele pesar no caixa. O ano-teste cria esse período: os campos novos são preenchidos e validados, com alíquotas que não alteram a carga.

## Como funciona

Duas coisas mudam em datas diferentes, e é aí que mora o erro. A **exigência do grupo `IBSCBS`** depende do CRT do emitente e do ambiente: para o regime normal (CRT 3), a NT rejeita a nota sem o grupo em homologação desde 2026-07-01 e deixa a produção como "implementação futura", sem data (regra UB12-10-CRT3). As **alíquotas de referência** valem o ano inteiro de 2026 (regra ALIQ-REF-2026). Já a **obrigação de preencher** o grupo vem da legislação, não da rejeição: para o CRT 3, vale nos fatos geradores desde 2026-08-03 (Ato Conjunto RFB/CGIBS nº 4/2026, art. 1º, I), data que não se aplica ao Simples nem ao MEI (art. 1º, § 1º). Uma nota de CRT 3 de setembro de 2026 em produção, portanto, já tem alíquota de referência definida e deve trazer o grupo. Sem ele, a nota é autorizada, mas não está regular só por isso.

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| CBS 0,90% e IBS da UF 0,10% em 2026, pela NT | "0,1% de cada", como circulou em reportagens — ver Conflitos no index |
| Exigência por CRT e por ambiente | Uma data única para todos os emitentes |
| Nota autorizada em produção sem o grupo | Nota regular: a falta de rejeição não dispensa o preenchimento |

## Quando isto importa na prática

Ao validar nota de 2026, a pergunta certa é dupla: o grupo era exigido para este CRT, neste ambiente e nesta data? E a alíquota informada é a de referência do ano? As duas respostas vêm de regras diferentes, com vigências diferentes.

## Relacionados

- [patterns/conferir-vigencia-antes-de-usar.md](../patterns/conferir-vigencia-antes-de-usar.md)
