# Conferir a conformidade de uma operação no IBS e na CBS

> **Resolve:** antes de emitir, aceitar ou pagar uma operação, conferir se o documento, o cadastro, a forma de pagamento e o crédito estão em ordem. Assim evita a multa proporcional ao valor e a perda de crédito do cliente.
> **Fonte:** LC 214 arts. 24, 27, 36, 47, 48, 60, 341-G e 348; Regulamentos da CBS e do IBS, arts. 26, 36, 46, 105 a 123 e 145-A; prática desta base para a ordem dos passos — ver [compliance-obrigacoes-acessorias-e-dfe.md](../concepts/compliance-obrigacoes-acessorias-e-dfe.md).
> **Vale para:** operações com fato gerador de 2026-01-01 em diante, com a redação dos regulamentos de 2026-12-02. A data-base é 2026-12-19.

## Quando usar

- Revisão periódica de um cliente do regime regular, como fornecedor ou como adquirente.
- Antes de orientar o cliente a pagar por meio que não permite split.
- Antes de confirmar ou ajustar a apuração assistida do mês.

## Quando NÃO usar

- Para validar o XML campo a campo (grupo IBS/CBS, CST, cClassTrib, regra de rejeição). Isso fica no domínio `rtc-documentos-fiscais`.
- Para optante do Simples que não está no regime regular: comece por [orientar-simples-nacional-regime-regular.md](orientar-simples-nacional-regime-regular.md).

## Passo a passo

1. **Fixe a data do fato gerador** e confira a vigência de cada regra usada ([conferir-vigencia-da-regra.md](conferir-vigencia-da-regra.md)). Em 2026 a cobrança é teste: o tributo é destacado, mas quem cumpre as obrigações acessórias não recolhe ([TRANS-DISPENSA-2026](../rules/TRANS-DISPENSA-2026.md)).
2. **Cadastro.** O emitente e cada estabelecimento estão inscritos no CNPJ, com situação ativa? Inscrição inapta, suspensa, nula ou baixada impede a emissão e torna o documento inidôneo. Pessoa física, nanoempreendedor e TAC só entram em 2027 ([DFE-PF-NANO-TAC-2027](../rules/DFE-PF-NANO-TAC-2027.md)).
3. **Obrigação de documento.** A operação exige documento fiscal, inclusive se for imune, isenta, com alíquota zero, com suspensão ou transferência entre estabelecimentos ([DFE-OBRIGATORIO-CBS](../rules/DFE-OBRIGATORIO-CBS.md)). Confira se o modelo usado já está obrigado por ato conjunto. A data por modelo está no domínio de documentos fiscais.
4. **Classificação.** O regime da operação (padrão, reduzido, zero, específico, suspensão) está correto ([classificar-regime-aplicavel.md](classificar-regime-aplicavel.md))? O enquadramento errado gera crédito indevido, com multa de 66% do crédito.
5. **Documento emitido e transmitido.** Houve emissão em contingência? Desde 02/12/2026, contingência não transmitida já basta para a operação ser desacobertada ([DFE-DESACOBERTADO-OU](../rules/DFE-DESACOBERTADO-OU.md)), e a multa é de 100% do tributo de referência.
6. **Lado do adquirente.** O cliente exigiu o documento do fornecedor? Sem documento idôneo, ele é solidário pelo tributo ([RESP-SOLIDARIA-SEM-DFE](../rules/RESP-SOLIDARIA-SEM-DFE.md)). Ele confirmou ou desconheceu a operação quando o evento foi pedido? A omissão custa 1 UPF por documento.
7. **Forma de pagamento e crédito.**
   - Pagamento por boleto, Pix, TED, TEF ou cartão: quando o split estiver em operação, a extinção é automática ([split-payment.md](../concepts/split-payment.md)). Split simplificado não dá crédito.
   - Pagamento por outro meio (dinheiro, compensação, exterior): avalie o RAD. O adquirente do regime regular recolhe e garante a extinção e o crédito ([RAD-ADQUIRENTE-OPCAO](../rules/RAD-ADQUIRENTE-OPCAO.md)).
   - Enquanto nenhuma norma declarar o split ou o RAD "implementados", o crédito só exige destaque correto ([CRED-EXTINCAO-DEBITO](../rules/CRED-EXTINCAO-DEBITO.md)). Não trate a API da Receita como esse marco.
8. **Apuração assistida do mês.** Confira o saldo que o Fisco apresentou (até o dia 15, ou 20 com DeRE) contra os documentos e os pagamentos. Ajuste por documento fiscal até o último dia útil do mês seguinte. O silêncio confirma o saldo ([APUR-ASSISTIDA-PRAZOS](../rules/APUR-ASSISTIDA-PRAZOS.md)).
9. **Erro encontrado.** Corrija pela substituição do documento (art. 61-A), lembrando que a redução que afeta o crédito do adquirente depende do aceite dele. Em 2026, se vier autuação por obrigação acessória, há 60 dias para corrigir e extinguir a multa ([PENALIDADE-2026-SUPRIR-60D](../rules/PENALIDADE-2026-SUPRIR-60D.md)).
10. **Registre a conferência** com a data-base desta base e os artigos usados. Programas de conformidade (PNCT) dão prioridade no ressarcimento e redução de multas, mas dependem de ato conjunto ainda não publicado no material.

## Exemplo

Distribuidora do regime regular (fictícia) vende a um varejista que paga parte em boleto e parte em dinheiro, em fevereiro de 2027.
- O boleto entra no split quando o ato conjunto o puser em operação.
- O dinheiro não permite separar o tributo, então o varejista pode recolher pelo RAD a parcela de IBS e CBS correspondente. Cada transação de pagamento é tratada à parte, e o crédito do varejista nasce dessa extinção.
- Se o varejista não recolher e o split ainda não estiver implementado, o crédito segue pelo art. 48, com destaque correto.

## Como saber que deu certo

Para a operação, você consegue apontar o cadastro ativo, o documento obrigatório emitido e transmitido, a classificação com artigo, a forma de extinção do débito e o prazo da apuração do mês. Cada um vem com a regra desta base e a data-base.

## Relacionados

- [compliance-obrigacoes-acessorias-e-dfe.md](../concepts/compliance-obrigacoes-acessorias-e-dfe.md)
- [apuracao-assistida-e-rad.md](../concepts/apuracao-assistida-e-rad.md)
