# IRPF_REVIEW: PAGA_NAO_RESIDENTE

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_PAGA_NAO_RESIDENTE.md
**Escopo:** anos-calendário de 2026 até aberto · residência nao-residente · rendimentos trabalho
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Anos cobertos:** a base cobre por inteiro até 2026; de 2027 só tem o que já foi publicado, e a declaração do exercício 2027 não está nela.
**Cobertura:** 2 ATs · 1 correções · 1 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [NRES-TRABALHO](../kb/irpf-legislacao/rules/NRES-TRABALHO.md) · [NRES-REGRA-GERAL](../kb/irpf-legislacao/rules/NRES-REGRA-GERAL.md) · data-base 2026-12-27
- **O DEFINE diz:** "reter o imposto pela tabela progressiva mensal, depois de abater R$ 189,59 por dependente informado."
- **A regra diz:** A prestação de serviços paga a não residente tem retenção de 25% sobre o valor bruto, sem tabela, dependentes ou desconto simplificado. O imposto é exclusivamente na fonte: não há ajuste anual que corrija a diferença depois.
- **Sugestão (EARS):** **When** a empresa paga o serviço de um professor não residente, the system **shall** reter 25% sobre o valor bruto do pagamento, sem aplicar a tabela progressiva, a dedução por dependente nem o desconto simplificado.
- **Teste com números:** pagamento bruto de R$ 8.000,00, 1 dependente informado → R$ 8.000,00 × 25% = R$ 2.000,00 de imposto e R$ 6.000,00 líquidos. Pelo AT atual: (R$ 8.000,00 − R$ 189,59) × 27,5% − R$ 908,73 = R$ 1.239,13, ou R$ 760,87 a menos. Pagamento bruto de R$ 2.000,00 → R$ 500,00, e não zero.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [NRES-ACORDO](../kb/irpf-legislacao/rules/NRES-ACORDO.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema
- **A regra diz:** As regras de não residente se aplicam sem prejuízo dos acordos para evitar a dupla tributação firmados pelo Brasil. O sistema registra o país de residência e avisa o contador quando houver acordo; o texto de cada acordo não está na base.
- **Sugestão (EARS):** **When** a empresa cadastra ou paga um professor não residente, the system **shall** exigir o país de residência fiscal dele e, se o país estiver na lista de acordos mantida pelo contador, avisar o contador para conferir o acordo antes de confirmar a retenção.
- **Teste com números:** pagamento bruto de R$ 8.000,00 a professor de país fora da lista → retenção de R$ 2.000,00 (25%), sem aviso; o mesmo pagamento a professor de país da lista → cálculo de R$ 2.000,00 e aviso ao contador antes da confirmação; cadastro sem país → pagamento não confirmado.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | Guarda do contrato, da data da remessa e do comprovante do câmbio | É guarda de documentos do pagamento; nenhuma regra do funil trata dela. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [NRES-TRABALHO](../kb/irpf-legislacao/rules/NRES-TRABALHO.md) · [NRES-REGRA-GERAL](../kb/irpf-legislacao/rules/NRES-REGRA-GERAL.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
