# Reforma tributária do consumo — consulta rápida

> Para quem já entende o domínio e só precisa lembrar. Data-base 19/12/2026, **pendente de revisão**. Explicação nos conceitos; passo a passo nas receitas.

## Decisão rápida

| Se você quer... | Faça |
|---|---|
| Saber se uma regra vale na data do fato | [patterns/conferir-vigencia-da-regra.md](patterns/conferir-vigencia-da-regra.md) e o [RULE_MAP.md](RULE_MAP.md) |
| Enquadrar produto ou serviço | [patterns/classificar-regime-aplicavel.md](patterns/classificar-regime-aplicavel.md) |
| Orientar empresa do Simples | [patterns/orientar-simples-nacional-regime-regular.md](patterns/orientar-simples-nacional-regime-regular.md) |
| Conferir uma operação (documento, pagamento, crédito, apuração) | [patterns/conferir-conformidade-de-uma-operacao.md](patterns/conferir-conformidade-de-uma-operacao.md) |
| Validar o XML do documento fiscal | Domínio `rtc-documentos-fiscais` (não é aqui) |

## Valores e datas que se esquece

| O quê | Valor | Observação |
|---|---|---|
| CBS em 2026 | 0,9% | Ano-teste; quem cumpre acessórias não recolhe; PIS/Cofins seguem integrais |
| IBS em 2026 | 0,1% estadual | Sem parcela municipal; Simples fora do teste |
| CBS em 2027 e 2028 | Alíquota fixada menos 0,1 **ponto percentual** | 2027: referência 10,5% ⇒ 10,4% (Res. Senado 61, **premissa**) |
| Recolhimento jan. a out./2027 | Vencimento transitório (Ato Conjunto 15); saldo estimado até o fim do mês seguinte | IBS de jan. a mar./2027 só no fim de abril |
| IBS em 2027 e 2028 | 0,05% estadual + 0,05% municipal | — |
| PIS e Cofins | Extintos em 01/01/2027 | Créditos remanescentes seguem válidos |
| IPI | Zero em 2027 | Exceto ZFM e bens do IS (até o IS produzir efeito) |
| Imposto Seletivo | Começa quando as alíquotas de lei produzirem efeito (EC 143) | Lei 15.588: **02/02/2027**; alíquotas de 2028 por lei nova |
| ICMS e ISS | 9/10, 8/10, 7/10, 6/10 de 2029 a 2032 | Extintos em 2033 |
| Reduções | 60% e 30% | Sobre a alíquota-padrão de cada ente, não sobre a de referência |
| Cashback | CBS desde 01/2027; IBS desde 01/2029 | — |
| Simples no regime regular | Opção semestral (setembro e março) | Efeito a partir de 01/01/2027 |
| Documento fiscal e cadastro | 01/08/2026 (CBS e IBS) | Data por modelo: Atos Conjuntos 4 e 7 |
| Pessoa física, nano, TAC | 01/01/2027 | Não optantes dispensados de CNPJ até 31/12/2028 (Atos 6 e 8) |
| Apuração assistida | Fisco apresenta até o dia 15 (20 com DeRE); ajuste até o último dia útil do mês seguinte | Silêncio confirma o saldo |
| RAD | Adquirente do regime regular recolhe se o meio não permite split | Excedente devolvido em até 3 dias úteis |
| Split payment | **Sem data** em norma | Depende de ato conjunto RFB e CGIBS |
| Ordem de extinção dos débitos | Momento da **recepção** do documento (desde 02/12/2026) | Antes: autorização |
| UPF | R$ 200,00 | IPCA anual |
| Tributo de referência em 2026 | 6% (CBS) e 12% (IBS) do valor da operação | Base das multas de 33%, 66% e 100% |
| Multa de acessória em 2026 | Intimação para corrigir em 60 dias | A correção extingue a multa |
| Exportação | Comprovar em 180 dias do documento | Senão vira operação onerosa |
| Resíduos sólidos (LC 242) | Crédito presumido de CBS de 9,5% desde 2027 | IBS de 1,7% (2029) a 17% (2033) |
| Reporto / Repetro | Compras até 31/12/2028 / fatos até 31/12/2040 | — |
| ZFM / ALC | Créditos presumidos de CBS 2027; IBS de entrada 70% em 2029 | Benefícios até 2073 (cálculo) |

## Erros comuns

| ❌ Não faça | ✅ Faça |
|---|---|
| Dizer que o IS começa em 01/01/2027 | Desde a EC 143, começa com o efeito das alíquotas: 02/02/2027 (Lei 15.588) |
| Aplicar 0,1% de CBS em 2026 | CBS 0,9% e IBS 0,1% estadual |
| Reduzir 0,1% da alíquota da CBS em 2027 | Reduzir 0,1 ponto percentual |
| Tratar a API do RAD como fim da dispensa do art. 48 | Nenhuma norma declarou o RAD implementado |
| Chamar "RAD" de figura legal | É sigla da Receita; a lei diz "recolhimento pelo adquirente" |
| Dizer que adquirente que paga fora do split fica solidário | Ele perde o crédito; solidário é quem compra sem documento idôneo |
| Esquecer o documento em operação isenta ou transferência | Emitir sempre (LC 214 art. 60, § 2º) |
| Usar data do Dec. 12.955 para suspensão ZFM/ALC | Seguir a LC 214 art. 544 |
| Responder sem dizer a data-base | "Pela norma conferida em 19/12/2026…" |

## Onde procurar o resto

| Assunto | Arquivo |
|---|---|
| Começar do zero | [index.md](index.md) |
| Calendário completo | [concepts/cronograma-de-transicao.md](concepts/cronograma-de-transicao.md) |
| Apuração e RAD | [concepts/apuracao-assistida-e-rad.md](concepts/apuracao-assistida-e-rad.md) |
| Compliance e multas | [concepts/compliance-obrigacoes-acessorias-e-dfe.md](concepts/compliance-obrigacoes-acessorias-e-dfe.md) |
| Regimes especiais e ZFM | [concepts/regimes-especiais-aduaneiros-zfm.md](concepts/regimes-especiais-aduaneiros-zfm.md) |
| Onde está cada norma | [concepts/mapa-das-normas.md](concepts/mapa-das-normas.md) |
| Conflitos entre fontes | [index.md](index.md), seção Conflitos |
