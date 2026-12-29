# Apuração assistida e RAD: o Fisco apura, o adquirente pode pagar

> **O que é:** a apuração assistida é o saldo de IBS e CBS que a Receita Federal e o Comitê Gestor montam a partir dos documentos fiscais e dos pagamentos, e que o contribuinte confirma ou ajusta. O RAD (Recolhimento pelo Adquirente) é o pagamento do IBS e da CBS da operação feito pelo comprador, quando o meio de pagamento não permite o split.
> **Fonte:** LC 214 arts. 27, 36, 44 a 48, 58 e 60; Regulamentos da CBS (Dec. 12.955) e do IBS (Res. CGIBS 6), arts. 26, 36, 44 a 46, com a redação de 02/12/2026 (Dec. 13.194 e Res. CGIBS 23); Ato Conjunto RFB/CGIBS 15/2026; Manual da Plataforma CBS (RFB, maio/2026) e páginas da Receita de 13/11, 17/11 e 11/12/2026 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** regras legais desde 2026-01-01 (LC 214 art. 544, VI); prazos dos regulamentos desde 2026-04-30 (CBS e IBS); mudanças de 2026-12-02 em diante; regime transitório de recolhimento para os períodos de 2027-01 a 2027-10 (Ato Conjunto 15). Em 2026 tudo roda sem cobrança efetiva (ano-teste).

## Por que isto existe

No IVA dual, o crédito do comprador depende de o débito do fornecedor estar extinto ([nao-cumulatividade-plena.md](nao-cumulatividade-plena.md)). Para saber o que está extinto, o Fisco precisa de um sistema que case cada documento fiscal com cada pagamento. Esse sistema é a **apuração assistida**: o Fisco faz a conta, e o contribuinte confere.

O split payment ([split-payment.md](split-payment.md)) resolve a extinção quando o pagamento passa por boleto, Pix ou cartão. Quando não passa, por exemplo em dinheiro, compensação ou pagamento no exterior, o **RAD** deixa o próprio comprador quitar o tributo da operação e garantir o crédito.

## Apuração assistida

| Ponto | Lei (LC 214) | Regulamentos (CBS e IBS, art. 46) |
|---|---|---|
| Quem apresenta | Fisco **pode** apresentar (art. 46, caput) | Fisco **apresentará** |
| Uso pelo contribuinte | Se apresentada, só apura por ajuste sobre ela (§ 2º) | **Uso obrigatório** (§ 2º) |
| Prazo de apresentação | Regulamento (art. 44) | Até o **dia 15** do mês seguinte; **dia 20** para quem entrega a DeRE (I e II) |
| Prazo para confirmar ou ajustar | Regulamento | **Último dia útil do mês seguinte** (§ 3º) |
| Vencimento do saldo | Regulamento | Último dia útil do mês seguinte (art. 45) |
| Efeito de confirmar ou ajustar | Confissão de dívida, constitui o crédito tributário (§ 3º) | Igual |
| Efeito do silêncio | Saldo presumido correto, crédito constituído (§ 4º) | Igual (§ 7º) |
| Título para cobrança | Instrumento hábil (§ 5º) | Só **após o vencimento** (§ 8º) |
| Lançamento de ofício depois | Continua possível (§ 7º) | Igual |

- **Base de cálculo da assistida (§ 1º):** documentos fiscais eletrônicos, extinções de débito (art. 27) e outras informações do contribuinte. O documento fiscal é declaração e confissão do valor nele destacado (art. 60, § 1º), e por isso basta para montar o saldo.
- **Ajuste se faz por documento fiscal** (regulamentos, art. 44, § 1º), não por planilha. Quem discorda do saldo emite o documento que corrige.
- **IBS e CBS sincronizados** (art. 46, § 8º, da LC): mesma lógica nos dois sistemas.
- **Ordem de extinção (mudou em 02/12/2026):** os débitos se extinguem na ordem cronológica do **momento da recepção** do documento pelo sistema de apuração (antes: momento de autorização), e os de vencimento anterior primeiro (regulamentos, art. 26, §§ 1º e 2º) — regra [EXT-DEBITOS-RECEPCAO-DFE](../rules/EXT-DEBITOS-RECEPCAO-DFE.md).
- **Dia útil (desde 02/12/2026):** exclui também os dias sem expediente bancário (art. 45, parágrafo único). No IBS, a Res. 23 não menciona feriado "distrital"; ver Conflitos no [index](../index.md).
- **Imposto Seletivo:** tem apuração assistida própria (Lei 15.588, art. 28) — ver [imposto-seletivo.md](imposto-seletivo.md).

## 2027: recolhimento transitório e saldo estimado (Ato Conjunto 15)

Para os períodos de apuração de **janeiro a outubro de 2027**, o vencimento do art. 45 dá lugar a prazos transitórios — regra [RECOLHIMENTO-TRANSITORIO-2027](../rules/RECOLHIMENTO-TRANSITORIO-2027.md):

| Período | Tributo | Saldo da apuração vence em |
|---|---|---|
| Janeiro a março de 2027 | IBS | Último dia útil de abril de 2027 |
| Janeiro a maio de 2027 | CBS | Último dia útil do 2º mês seguinte |
| Abril e maio de 2027 | IBS | Último dia útil do 2º mês seguinte |
| Junho a outubro de 2027 | CBS e IBS | Dia 15 do 2º mês seguinte |

- **Saldo estimado:** nos períodos do quadro, exceto o IBS de janeiro a março, o contribuinte apura e recolhe até o **último dia útil do mês seguinte** um saldo estimado. O saldo é débitos menos créditos (inclusive presumidos), sem contar os débitos já extintos por split, por responsável e pelas demais modalidades II a V do art. 26.
- O recolhimento do estimado é **extinção de débito** pela modalidade do art. 26, II, na ordem cronológica. Quem paga o saldo integral até o último dia útil do mês seguinte fica dispensado do estimado.
- O Fisco pode apresentar **apuração assistida do saldo estimado**, de uso obrigatório.
- O crédito do período pode compensar débito do mesmo tributo **ainda não vencido** de período anterior (art. 5º).
- Não se aplica à importação de bens materiais. Data que não for dia útil antecipa para o dia útil anterior.

## RAD — recolhimento pelo adquirente (LC 214 art. 36)

- **Quem pode:** o adquirente **contribuinte do regime regular**, quando o pagamento ao fornecedor é feito por instrumento que **não permite** a separação do tributo (caput).
- **Como opta:** só recolhendo. Não há pedido prévio (§ 1º).
- **Para que serve o valor:** só para extinguir os débitos ainda não extintos daquela operação. O excedente é transferido em até **3 dias úteis** (§ 3º). A lei diz "ao contribuinte"; os regulamentos dizem "ao fornecedor" e contam o prazo do pagamento (ou do dia em que o Fisco recebe a informação do banco, § 4º).
- **Pagamento misto:** cada transação de pagamento é tratada à parte (regulamentos, art. 36, § 1º).
- **Natureza:** é a modalidade IV de extinção do art. 27, **vinculada à operação** (parágrafo único, II). O crédito do adquirente nasce dessa extinção (art. 47).
- **Débito vencido extinto em parte (desde 02/12/2026):** o crédito do adquirente é o **valor integral** que ele recolheu por split ou RAD, sem rateio entre principal e acréscimos (regulamentos, art. 26, § 4º, II) — regra [RAD-CREDITO-INTEGRAL](../rules/RAD-CREDITO-INTEGRAL.md).
- **Acompanhamento pelo fornecedor:** a lei manda criar mecanismo para o fornecedor ver o que o adquirente recolheu (§ 4º). Os regulamentos não reproduzem esse parágrafo. A consulta "pagamentos de CBS (PCONT + RAD)" da Receita parece cumprir o papel; isso é inferência desta base, não declaração da Receita.
- **Pagar fora do split não torna o adquirente solidário.** Nenhum texto conferido traz essa solidariedade. O efeito é outro: sem extinção, não há crédito (art. 47), e o split simplificado não dá crédito (art. 33, § 7º, II). A solidariedade existe para quem adquire **sem documento fiscal idôneo** (art. 24, I) — ver [compliance-obrigacoes-acessorias-e-dfe.md](compliance-obrigacoes-acessorias-e-dfe.md).
- **Até quando o crédito dispensa a extinção (art. 48):** enquanto nem o split nem o RAD estiverem "implementados", basta o destaque correto. **Nenhuma norma declarou o RAD implementado.** A liberação da API da Receita em 11/12/2026 não foi tratada por nenhuma fonte como esse marco; não inferir — regra [CRED-EXTINCAO-DEBITO](../rules/CRED-EXTINCAO-DEBITO.md).

## O que é da Receita, não da lei

Os itens abaixo vêm de manual e documentação de API (ato técnico) ou de notícia (orientação oficial, que pesa menos). Servem para operar, não para fundamentar.

| Tema | O que a Receita publicou | Data |
|---|---|---|
| Siglas | "RAD" (recolhimento pelo adquirente) e "PCONT" (pagamento pelo contribuinte) não existem em lei nem em regulamento | — |
| Plataforma CBS | Ambiente Beta de 13/01/2026 a dez/2026, só simulação, sem efeito financeiro; sistema definitivo a partir de 2027; acesso em consumo.tributos.gov.br, só por CNPJ | manual de maio/2026 |
| Abas da apuração | Resultado (débitos, redutores, créditos apropriados, pagamentos usados), Saldo Atualizado, Outras Informações ("créditos acumulados passíveis de apropriação", "créditos inapropriáveis") | manual de maio/2026 |
| APIs v2.0 | Débitos e créditos com "parcela apropriada" e "a apropriar"; credenciais antigas devem ser regeradas | 28/10/2026 |
| Documentação do DARF RAD | v1.0 em 13/11; nota da Receita de 17/11 diz "apenas a documentação" | 13/11 e 17/11/2026 |
| Liberação do DARF RAD e PCONT | Em produção restrita e produção beta | 11/12/2026 |
| Regras do DARF RAD | 1 a 99 chaves de documento fiscal, pagamento total ou parcial, soma mínima de R$ 10,00, retorno com código de barras, Pix e data máxima de pagamento | doc v1.2 |
| Calculadora de Tributos | Motor oficial de código aberto, roda offline; não há API pública de cálculo online | manual de maio/2026 |

A Fazenda noticiou em 17/11/2026 que a API do RAD foi "disponibilizada", e a Receita, no mesmo dia, que só a documentação saiu. Esta base adota: documentação em 17/11, liberação em 11/12/2026.

## Regras desta base

[APUR-ASSISTIDA-PRAZOS](../rules/APUR-ASSISTIDA-PRAZOS.md) · [RECOLHIMENTO-TRANSITORIO-2027](../rules/RECOLHIMENTO-TRANSITORIO-2027.md) · [RAD-ADQUIRENTE-OPCAO](../rules/RAD-ADQUIRENTE-OPCAO.md) · [RAD-CREDITO-INTEGRAL](../rules/RAD-CREDITO-INTEGRAL.md) · [EXT-DEBITOS-RECEPCAO-DFE](../rules/EXT-DEBITOS-RECEPCAO-DFE.md) · [CRED-EXTINCAO-DEBITO](../rules/CRED-EXTINCAO-DEBITO.md)

## Não confirmado

- Se os limites técnicos do manual de maio/2026 (token de 1 hora, 2 tíquetes por dia) valem para a API v2.
- O manual da Receita fala em ajuste até o dia 25 e em ordenação dos documentos "a cada 10 minutos" pela data de emissão. Os dois pontos divergem do regulamento vigente, que prevalece.

## Relacionados

- [split-payment.md](split-payment.md)
- [nao-cumulatividade-plena.md](nao-cumulatividade-plena.md)
- [compliance-obrigacoes-acessorias-e-dfe.md](compliance-obrigacoes-acessorias-e-dfe.md)
