---
regra: ALUG-IPTU
titulo: "Aluguel e IPTU: abate-se o que o locador pagou no mesmo ano-calendário, até zerar o aluguel do mês"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: IN1500-2014
  localizador: arts. 30 e 31, I e § 1º
apoio: [SC-COSIT-116-2019, SC-COSIT-213-2019, RFB-PR-IRPF-2026]
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# ALUG-IPTU — Aluguel e IPTU: abate-se o que o locador pagou no mesmo ano-calendário, até zerar o aluguel do mês

## O que a regra diz

O IPTU pago pelo locador não entra na base do aluguel. O que passar do aluguel do mês é usado nos meses seguintes, no mesmo imóvel e no mesmo ano-calendário (Solução de Consulta Cosit 116/2019). O IPTU de anos anteriores, pago em atraso, também sai, se foi quitado depois do início da locação e no ano em que o aluguel foi recebido (Solução de Consulta Cosit 213/2019). Parcela não paga no ano não se exclui, e o saldo não passa para o ano seguinte.

## Como esta base aplica

O IPTU do próprio ano sai mesmo que tenha sido pago antes de o contrato começar, e ainda que o imóvel tenha ficado alugado só parte do ano. Nos exemplos oficiais, o saldo caminha para a frente, até dezembro (Perguntas e Respostas 2026, pergunta 446). O sistema guarda o saldo por imóvel, a data do pagamento e o ano a que o IPTU se refere, e zera o saldo na virada do ano. Casos em `casos/`.
