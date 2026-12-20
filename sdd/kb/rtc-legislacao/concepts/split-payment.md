# Split payment: o tributo separado na hora do pagamento

> **O que é:** o recolhimento de IBS e CBS feito pelo prestador de serviço de pagamento no momento da liquidação financeira da transação, que separa o tributo do valor pago ao fornecedor e o envia à Receita Federal e ao Comitê Gestor.
> **Fonte:** CF art. 156-A, § 5º, II; LC 214 arts. 27, 31 a 36, 47 e 48; Regulamentos da CBS e do IBS (arts. 26, 28, 33, 35, 312-A, 312-B, com redação de 02/12/2026) — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** regras legais com efeito desde 2026-01-01 (arts. 31 a 34) e 2025-01-01 (art. 35); data de funcionamento não fixada — depende de ato conjunto RFB e CGIBS.

## Por que isto existe

No IVA dual o crédito do comprador depende de o débito do fornecedor estar extinto. Se o tributo sai do pagamento direto para o fisco, o débito se extingue na hora e o crédito nasce sem depender de o fornecedor pagar depois. É o mecanismo que fecha a porta da sonegação por inadimplência do vendedor.

## Como funciona

**Quem faz.** Prestadores de serviço de pagamento e operadoras de sistemas de pagamento, em arranjos abertos ou fechados, regulados ou não pelo Banco Central (LC 214, art. 31). Eles **não** são responsáveis tributários (art. 34).

**Procedimento padrão (art. 32).** Quem origina o pagamento (fornecedor, adquirente ou plataforma) transmite os dados que vinculam a transação ao documento fiscal; o prestador consulta o sistema da Receita e do CGIBS e recolhe a diferença entre o débito destacado e o que já estiver extinto. Sem consulta, recolhe o total e o excesso volta ao fornecedor em até 3 dias úteis.

**Procedimento simplificado (art. 33, redação da LC 227).** Opcional. Usa um percentual pré-fixado pela Receita e pelo CGIBS, sem relação com o débito efetivo; aplica-se aos dois tributos juntos. Pagamento originado sem identificar IBS e CBS implica opção pelo simplificado. **Não gera crédito ao adquirente** (§ 7º, II). O ato conjunto pode impor o simplificado no varejo enquanto o padrão não estiver funcionando em nível adequado (§ 6º).

**Recolhimento pelo adquirente — RAD (art. 36).** Quando o instrumento de pagamento não permite a separação, o adquirente do regime regular pode ele mesmo recolher o IBS e a CBS da operação; o recolhido extingue o débito do fornecedor e o excesso é transferido em até 3 dias úteis (a lei diz "ao contribuinte"; os regulamentos dizem "ao fornecedor", contados do pagamento). A Receita já oferece serviço para gerar o DARF do RAD — ver [apuracao-assistida-e-rad.md](apuracao-assistida-e-rad.md).

**Arranjos alcançados (regulamentos, art. 28, § 5º).** Boleto, Pix em todas as modalidades, TED, TEF, cartão de crédito, de débito e pré-pago, voucher. A troca de dados é feita só por plataforma pública de governança compartilhada entre a Receita e o CGIBS.

**Implantação em etapas, sem data (art. 35 e regulamentos, art. 33).** A lei manda implantar de forma gradual por ato conjunto; no varejo, simultaneamente para os principais instrumentos. Os regulamentos permitem uma primeira etapa facultativa, só entre contribuintes do regime regular, só no procedimento padrão e só com boleto, Pix, TED e TEF, sem cartões. **Nenhum texto conferido fixa a data de início.** O Ato Conjunto 2/2026 só autorizou publicar o manual e a especificação da plataforma. A NT 2026.006 (vinculação da NF-e à transação de pagamento, em produção desde 14/12/2026) diz que o split está "previsto a partir de 2027", com campos preparatórios. A busca de 19/12/2026 nos 18 atos conjuntos não achou data.

**Enquanto não começa (art. 48).** Fica dispensado o requisito de extinção do débito para o crédito, desde que o destaque esteja correto — ver [nao-cumulatividade-plena.md](nao-cumulatividade-plena.md).

**O que mudou em 02/12/2026.** No split e no RAD, o crédito do adquirente é o valor integral recolhido, mesmo em extinção parcial de débito vencido (art. 26, § 4º, II). Arranjos de pagamento ganharam vencimentos próprios para os seus débitos e pagamento antecipado vinculado à operação (arts. 312-A e 312-B). Adiantamento de cliente exige documento fiscal em até 5 dias, limitado ao 3º dia do período seguinte (art. 11, § 5º-B).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| O originador manda os dados; o prestador consulta o sistema | O banco calcula o tributo |
| Simplificado é opcional e não gera crédito ao comprador | Simplificado igual ao padrão |
| RAD é iniciativa do comprador; split é feito pelo prestador | RAD como sinônimo de split |
| Data de início depende de ato conjunto, não confirmado | Split obrigatório em 01/01/2027 |

## Quando isto importa na prática

No fluxo de caixa (o fornecedor recebe o líquido), na escolha do meio de pagamento (o simplificado tira o crédito do comprador) e na integração do ERP com o banco, que precisa mandar a chave do documento fiscal junto com a ordem de pagamento.

## Relacionados

- [apuracao-assistida-e-rad.md](apuracao-assistida-e-rad.md)
- [nao-cumulatividade-plena.md](nao-cumulatividade-plena.md)
