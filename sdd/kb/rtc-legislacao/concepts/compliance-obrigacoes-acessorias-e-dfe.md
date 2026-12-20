# Compliance: documento fiscal, cadastro, DeRE e penalidades

> **O que é:** o lado legal da conformidade no IBS e na CBS. Cobre quem deve emitir documento fiscal eletrônico (DF-e) e desde quando, o cadastro, a DeRE, as multas e os programas de conformidade. O lado técnico (leiaute, regra de validação e rejeição, cClassTrib) fica no domínio `rtc-documentos-fiscais`.
> **Fonte:** LC 214 arts. 24, 39, 59, 60, 341-A a 341-H, 348 e 471-A a 471-F (os incluídos pela LC 227 desde 14/01/2026); Regulamentos da CBS (Dec. 12.955) e do IBS (Res. CGIBS 6 e 13), arts. 105 a 145-A, 573 a 593 e 617 a 619, com a redação de 02/12/2026 — ver [fontes/CATALOGO.md](../fontes/CATALOGO.md).
> **Vale para:** de 2026-01-01 em diante, com marcos em 2026-01-14 (penalidades da LC 227), 2026-08-01 (DF-e e cadastro na CBS), 2026-12-02 (Dec. 13.194 e Res. 23) e 2027-01-01 (pessoas físicas, nanoempreendedor e TAC).

## Por que isto importa mais do que antes

No IBS e na CBS o documento fiscal **é** a apuração. Ele tem caráter declaratório e constitui confissão do tributo destacado (LC 214 art. 60, § 1º). A apuração assistida é montada a partir dele ([apuracao-assistida-e-rad.md](apuracao-assistida-e-rad.md)). Documento errado vira débito errado, crédito errado do cliente e multa proporcional ao valor da operação.

## Documento fiscal eletrônico: a obrigação legal

- **Quem emite:** todo sujeito passivo, em toda operação, inclusive exportação e importação (art. 60, caput), e também em operações **imunes, isentas, com alíquota zero ou suspensão** e nas **transferências entre estabelecimentos** (§ 2º).
- **Quem exige:** o adquirente sujeito passivo é obrigado a **exigir** o documento de quem deve emiti-lo (regulamentos, art. 112, § 1º).
- **Documentos aceitos (regulamentos, arts. 113 e 114):** NF-e, NFC-e, NFS-e, CT-e, CT-e OS, BP-e, MDF-e, GTV-e, NF3e, NFCom, NFGas, DC-e, NFS-e Via, Duimp e DIR. Também os criados pelo regulamento: NFAg, **DeRE** e NF-e ABI. A data de início de cada modelo é fixada pelo **Ato Conjunto 4**, alterado pelo **Ato Conjunto 7** (art. 112, caput). NF-e, NFC-e, CT-e, MDF-e e BP-e em geral desde 03/08/2026; NFS-e de serviços do ISS e NFCom desde 01/10/2026; bens imateriais, locações, NFGas e NFAg em 01/01/2027; plataformas digitais, BP-e aéreo e semiurbano e NF-e ABI em 01/03/2027. No Simples: 01/01/2027 para parte da NFS-e e 01/03/2027 para os demais. O **Ato Conjunto 12** (DOU 14/12/2026) consolida as regras de emissão dos 18 documentos. O detalhe por modelo fica no domínio de documentos fiscais.
- **Consolidado:** o ato conjunto deve permitir documento fiscal consolidado (art. 60, § 7º, LC 227).
- **Inscrição irregular** (inapta, suspensa, nula ou baixada) impede a emissão, e o documento emitido assim é inidôneo (regulamentos, arts. 121 e 122).
- **Operação desacobertada (desde 02/12/2026):** é a operação sem o documento exigido **ou** com documento em contingência não transmitido. Antes a regra exigia as duas condições juntas (art. 123).
- **Substituição por erro (desde 02/12/2026, art. 61-A):** a correção desfaz os efeitos do documento original na apuração do fornecedor e do adquirente. A redução de débito que mexe no crédito do adquirente depende do **aceite** dele.
- **Dispensa (desde 02/12/2026, art. 115, § 2º):** o ato conjunto pode dispensar o documento para não contribuintes e para pagamento antecipado.

| Quem | Cadastro e DF-e na CBS | No IBS |
|---|---|---|
| Pessoa jurídica em geral | **01/08/2026** (Dec. 12.955 art. 619, I, mais DOU de 30/04/2026) | **01/08/2026** (Res. 13, art. 617, I; Res. 6 publicada no sítio do CGIBS em 30/04/2026) |
| Pessoa física contribuinte ou responsável, produtor rural PF | 01/01/2027 (art. 105, § 4º-A; art. 115, § 3º, pelo Dec. 13.075) | 01/01/2027 (Res. 13, art. 617, IV) |
| Nanoempreendedor e TAC | 01/01/2027 (art. 619, II, f e g) | 01/01/2027 |
| **Dispensa** (Atos Conjuntos 6 e 8) | Nanoempreendedor sem CNPJ e sem documento fiscal até 31/12/2028; produtor rural PF e TAC sem CNPJ de 2027 a 2028 — só se **não** optarem pelo regime regular | Igual |
| Produtor rural PJ não contribuinte | 01/08/2026 pelo texto (só a PF foi adiada) | 01/01/2027 (Res. 13 adia a alínea "a" sem restringir à PF) — **descompasso**, ver Conflitos no [index](../index.md) |

## Cadastro

- Cadastro único: **CPF, CNPJ e CIB** (cadastro imobiliário), administrados pela RFB (art. 59, § 1º).
- Inscrição no CNPJ **antes do início das atividades**, por estabelecimento (regulamentos, art. 105). Inclui imunes, isentas, fundos de investimento ("contribuintes ou não", desde 02/12/2026), condomínios, consórcios e sociedades em conta de participação optantes.
- Mudança de domicílio, venda ou encerramento: comunicar até o último dia útil do mês seguinte (art. 108).
- **Domicílio Tributário Eletrônico (DTE)** unificado no IBS e obrigatório para toda pessoa jurídica inscrita no CNPJ (art. 59, § 5º, LC 227).

## DeRE — Declaração de Regimes Específicos

- É **documento fiscal eletrônico criado pelo regulamento** (art. 114, II). A sigla não aparece na LC 214.
- É usada pelos regimes específicos: serviços financeiros, consórcio, fundos, programas de fidelidade, mercados organizados, seguros e previdência, planos de saúde ([regimes-especificos.md](regimes-especificos.md)).
- Quem entrega a DeRE recebe a apuração assistida até o **dia 20** (os demais, até o dia 15).
- **Desde 02/12/2026** é emitida por eventos (de tabela, periódicos mensais e periódicos transacionais). A confissão se dá na transmissão do evento transacional ou no fechamento mensal (art. 145-A).

## Penalidades (LC 214 arts. 341-A a 341-H, desde 14/01/2026)

- Infração é qualquer inobservância da lei, "ainda que involuntária" (art. 341-A).
- **UPF** (Unidade Padrão Fiscal) = **R$ 200,00**, atualizada anualmente pelo IPCA (art. 341-C).
- **Multa de ofício:** 75%; 100% em sonegação, fraude ou conluio; 150% na reincidência; 50% quando a declaração descreve corretamente o bem, a quantidade e o valor (art. 341-F).

| Infração (art. 341-G) | Multa |
|---|---|
| Não se inscrever; não atualizar o domicílio; não comunicar venda ou encerramento | 10 UPF por infração |
| Declaração ou escrituração em atraso ou em desacordo | 20 UPF por período; 30 UPF por período e por intimação (não vale para mera falha ou erro material) |
| Adquirente que não confirma ou desconhece a operação | 1 UPF por documento |
| Embaraço à fiscalização | 50 UPF por evento |
| Software que suprime tributo: usar / desenvolver ou fornecer | 100 / 150 UPF por equipamento |
| **Operação desacobertada**; não emitir documento de entrada; falsificar ou extraviar | **100% do tributo de referência** |
| Documento inidôneo; crédito indevido ou não estornado | 66% |
| Cancelamento após o fato gerador / após o prazo | 66% / 33% |

- **Tributo de referência** (base dos percentuais): em 2026, **6% (CBS) e 12% (IBS) do valor da operação**. Na CBS, a partir de 2027, é a alíquota de referência vezes o valor, mesmo em operação imune, isenta ou com alíquota zero. No IBS, de 2027 a 2032, é 2 vezes a alíquota de referência da CBS (§ 5º) — regra [PENALIDADE-TRIB-REF-2026](../rules/PENALIDADE-TRIB-REF-2026.md) e [PENALIDADE-TRIB-REF-2027](../rules/PENALIDADE-TRIB-REF-2027.md).
- **Reincidência específica** (mesmo inciso em 3 anos): mais 50%.
- **Reduções por pagamento ou parcelamento:** 50, 40, 30 ou 20%. Para quem está no PNCT ou tem **bons antecedentes**, 60, 50, 40 ou 30% (art. 341-H). Os regulamentos só repetem o PNCT, mas a lei continua aplicável.
- **Regime de 2026 (art. 348, §§ 3º e 4º):** autuação por falta de obrigação acessória leva primeiro a intimação para corrigir em **60 dias**. Se a correção for feita, a penalidade se extingue — regra [PENALIDADE-2026-SUPRIR-60D](../rules/PENALIDADE-2026-SUPRIR-60D.md).

## Responsabilidade do adquirente

- Quem adquire, recebe, guarda ou toma serviço **sem documento fiscal idôneo** é **solidário** pelo tributo (art. 24, I).
- Quem concorre ocultando operação ou valor é solidário até o valor ocultado (art. 24, V, e § 2º).
- Pagar fora do split **não** gera solidariedade: o efeito é a perda do crédito enquanto o débito não for extinto ([apuracao-assistida-e-rad.md](apuracao-assistida-e-rad.md)).

## Programas de conformidade

- **Ressarcimento em até 30 dias** para quem está em programa de conformidade da RFB e do CGIBS (art. 39, § 3º, I). A regra geral é de 60 dias.
- **PNCT** (Programa Nacional de Conformidade Tributária, LC 227, arts. 471-A a 471-C): adesão voluntária, por critérios objetivos do regulamento e ato conjunto. Pode dar prazo maior para obrigações acessórias, prioridade no ressarcimento, redução de multas, consulta prioritária e autorregularização antes do lançamento. Depende de ato conjunto que não está no material.
- Na CBS, integra os programas da LC 225/2026 (Dec. 12.955 art. 551); a LC 225 não está no acervo.

## Regras desta base

[DFE-OBRIGATORIO-CBS](../rules/DFE-OBRIGATORIO-CBS.md) · [DFE-OBRIGATORIO-IBS](../rules/DFE-OBRIGATORIO-IBS.md) · [DFE-PF-NANO-TAC-2027](../rules/DFE-PF-NANO-TAC-2027.md) · [DISPENSA-CNPJ-NANO-PRODUTOR-TAC-2028](../rules/DISPENSA-CNPJ-NANO-PRODUTOR-TAC-2028.md) · [DFE-DESACOBERTADO-OU](../rules/DFE-DESACOBERTADO-OU.md) · [DERE-EVENTOS](../rules/DERE-EVENTOS.md) · [PENALIDADE-UPF](../rules/PENALIDADE-UPF.md) · [PENALIDADE-2026-SUPRIR-60D](../rules/PENALIDADE-2026-SUPRIR-60D.md) · [RESP-SOLIDARIA-SEM-DFE](../rules/RESP-SOLIDARIA-SEM-DFE.md)

## O que fica para o domínio de documentos fiscais

Leiaute e grupos IBS/CBS/IS, CST e cClassTrib, regras de validação e códigos de rejeição, eventos (aceite, manifestação, desconhecimento), cronograma técnico de cada modelo e as notas técnicas. A receita [conferir-conformidade-de-uma-operacao.md](../patterns/conferir-conformidade-de-uma-operacao.md) diz quando sair desta base para aquela.

## Não confirmado

- O texto do ato conjunto que regulamenta o PNCT (Atos 5 e 9, não lidos nesta passada).
- O Dec. 13.075/2026 e a LC 225/2026, citados mas lidos só pelo texto compilado.

## Relacionados

- [apuracao-assistida-e-rad.md](apuracao-assistida-e-rad.md)
- [regimes-especificos.md](regimes-especificos.md)
- [cronograma-de-transicao.md](cronograma-de-transicao.md)
