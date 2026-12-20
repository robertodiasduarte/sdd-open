# IVA dual: CBS e IBS na LC 214/2025

> **O que é:** dois tributos sobre o consumo com as mesmas regras — a CBS, da União, administrada pela Receita Federal, e o IBS, de Estados, DF e Municípios, administrado pelo Comitê Gestor — instituídos pela LC 214/2025.
> **Fonte:** LC 214/2025 compilada (arts. 1º a 57), Regulamento da CBS (Decreto 12.955/2026) e Regulamento do IBS (Resolução CGIBS 6/2026) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** desde 2026-01-01 (efeito geral da LC 214, art. 544, VI); valores de alíquota em [cronograma-de-transicao.md](cronograma-de-transicao.md).

## Por que isto existe

A Constituição exige que CBS e IBS tenham as mesmas regras (art. 149-B), mas cada um tem dono, regulamento e caixa próprios. Entender essa divisão evita dois erros frequentes: achar que existe um "IVA" único e misturar créditos dos dois tributos.

## Como funciona

**Incidência.** IBS e CBS incidem sobre operações onerosas com bens ou com serviços (LC 214, art. 4º); operações não onerosas só nas hipóteses do art. 5º. "Bem" inclui imóvel, intangível e direito; "serviço" é tudo o que não for operação com bem (art. 3º).

**Momento.** O fato gerador ocorre no fornecimento, mesmo de execução continuada ou fracionada (art. 10).

**Local = destino.** O art. 11 define o local da operação por tipo (bem móvel: local da entrega; serviço: regras próprias; residual: domicílio principal do adquirente, na redação da LC 227). A alíquota aplicada é a do ente de destino (art. 15).

**Base.** O valor da operação (art. 12), sem o próprio IBS e a própria CBS. De 2026 a 2032 também ficam fora da base ICMS, ISS, PIS e Cofins da operação (art. 12, § 2º, V).

**Alíquotas.** A União fixa a da CBS, cada Estado e cada Município a sua parcela do IBS (art. 14). Sem lei própria, vale a alíquota de referência do Senado (art. 14, § 3º, e art. 18). A alíquota que o ente fixa é a **alíquota-padrão**; as reduções dos regimes diferenciados incidem sobre ela ([RED-ALIQ-PADRAO](../rules/RED-ALIQ-PADRAO.md)).

**Contribuinte.** Quem fornece de modo habitual, profissional ou no desenvolvimento de atividade econômica, além do importador e do adquirente em leilão (art. 21). O optante do Simples e o MEI seguem as regras desses regimes (art. 41, § 2º).

**Apuração e pagamento.** Mensal e centralizada no estabelecimento principal (arts. 42 e 43). O vencimento é o último dia útil do mês seguinte (Regulamento da CBS e do IBS, art. 45). O débito se extingue por cinco modalidades (art. 27): compensação com créditos, pagamento, split payment, recolhimento pelo adquirente (RAD) e pagamento pelo responsável.

**Dois administradores, regras iguais.** A Receita Federal administra a CBS; o Comitê Gestor administra o IBS (ressarcimento: art. 39, § 2º; split: art. 31). São dois regulamentos — Decreto 12.955/2026 para a CBS e Resolução CGIBS 6/2026 para o IBS — com a mesma numeração na parte comum (Livro I). Créditos de um não pagam débitos do outro (art. 47, § 1º, I).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| Duas alíquotas de referência do IBS (estadual e municipal) e uma da CBS | Uma "alíquota do IVA" única |
| Alíquota-padrão é a que o ente fixa por lei | A alíquota de referência do Senado, que só vale na falta de lei do ente |
| Crédito de CBS só abate CBS; de IBS só abate IBS | Créditos que se compensam entre os dois |
| Regulamento da CBS = decreto; do IBS = resolução do CGIBS | Um regulamento único para os dois |
| ICMS, ISS, PIS e Cofins fora da base de 2026 a 2032 | ICMS "por dentro" da base do IBS na transição |

## Quando isto importa na prática

Na parametrização de sistema: cada documento leva CBS, IBS estadual e IBS municipal separados, cada um com a alíquota do seu ente de destino. Na apuração: são duas contas correntes, com prazos e pedidos de ressarcimento separados. Na leitura de norma: quando o assunto é IBS, confira o regulamento do IBS, que pode divergir em detalhe do da CBS.

## Relacionados

- [nao-cumulatividade-plena.md](nao-cumulatividade-plena.md) — o crédito
- [comite-gestor-do-ibs.md](comite-gestor-do-ibs.md) — quem administra o IBS
- [mapa-das-normas.md](mapa-das-normas.md) — onde está cada regra
