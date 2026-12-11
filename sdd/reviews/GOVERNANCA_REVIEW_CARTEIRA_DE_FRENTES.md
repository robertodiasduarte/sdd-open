# GOVERNANÇA: CARTEIRA_DE_FRENTES

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| CARTEIRA_DE_FRENTES | 2026-12-11 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = enquanto o repositório existir | sdd/features/DEFINE_CARTEIRA_DE_FRENTES.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** valor em reais / dinheiro (Regras da conta: "reais por vez (R, receita líquida ou multa)", "valor da hora (H)", "custo de manter por mês em reais (CR)") · valor (AT-002, AT-003: "hora R$ 80", "R$ 1,67 hoje e R$ 1,00 com a solução") · receita e multa (Regras da conta; Clarifications "Receita e multa") · reais em texto público (AT-008, Constraints › Privacidade) · valor da hora do aluno gravado em repositório público (AT-010; Clarifications "Valor da hora e reais")

**Cobertura:** 20 itens: 0 já cobertos · 1 lacunas · 18 N.A. · 1 na 2ª camada

## Lacunas

### G09 — Aritmética exata · severidade alta

**O que muda no app:** o DEFINE passa a escrever a regra de arredondamento de cada número que o script devolve (reais em centavos, prazo em semanas/meses/anos, ponto de equilíbrio) e a exigir que nenhum valor de entrada passe por ponto flutuante, com casos de fronteira no arquivo de casos que reprovam quem arredonda diferente.

**Por quê:** o DEFINE já exige frações exatas (Constraints › Precisão: `fractions` do Python) e o AT-003 tem um caso de fronteira real — com 600 × 2 min, manter R$ 300 + 6 h e 40 h, a desigualdade do ponto de equilíbrio fecha em igualdade exata em V = 460 (460 × 1/30 = 12 + 10/3). Conferido nesta revisão: nas ordens de operação mais óbvias, a conta em ponto flutuante ainda dá 460, então o AT-003 sozinho não reprova uma implementação em `float`; a exigência de frações está na Constraint, mas sem caso que a prove. Falta também a outra metade do item: a regra de arredondamento escrita. O DEFINE diz só "arredondado" na leitura do prazo e mostra "R$ 1,67" (5/3) sem dizer o modo (meia para cima, meia para o par, truncar), nem quantas semanas tem um mês na conversão de "1,2 mês" para "cerca de 5 semanas", nem como a resposta do aluno ("R$ 80,50", "2,5 min") vira fração sem passar por `float`. Sem a regra escrita, dois Builds corretos podem devolver números diferentes para o mesmo caso (R$ 1,66 × 1,67; 5 × 6 semanas na fronteira), e o arquivo de casos — a fonte única da fórmula pelo AT-009 — fica com um resultado esperado que ninguém sabe justificar. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o script receber um valor em reais, minutos ou horas com casas decimais, ou um resultado cair exatamente na fronteira de um arredondamento (centavo, semana, mês, ano, limite de 12 ou 36 meses), **then** the system **shall** converter a entrada direto do texto para fração exata, sem ponto flutuante, e aplicar a regra de arredondamento escrita no DEFINE (modo e unidade de cada saída), recusando no teste qualquer caso do arquivo de casos cujo resultado difira dessa regra.

**Como provar:** `prova_manual` adaptado: 1) no arquivo de casos, um caso com custo por unidade que cai em meio centavo (ex.: x,xx5) e um com prazo na fronteira de 2 meses / 24 meses e de 12 / 36 meses: o resultado esperado de cada um segue a regra escrita; 2) um caso com entradas decimais que somadas em ponto flutuante não fecham (ex.: hora R$ 0,10 + R$ 0,20 de manter): o resultado sai exato; 3) rode o script contra o arquivo de casos: todos passam; 4) troque, numa cópia do script, a fração por `float` ou o modo de arredondamento: ao menos um caso falha; 5) confira no texto do script que nenhuma entrada passa por `float()` antes de virar `Fraction`. O DEFINE tem Verify Gate por comando, mas o `prova_script` do G09 no catálogo é SQL de catálogo de banco Postgres (procura coluna de valor em `real`/`double precision`) e esta feature não tem banco nem tabela: não há onde rodá-lo, e a prova que vai ao gate é o caso de fronteira no arquivo de casos, rodado pelo `unittest` que o `cmd` já chama (AT-009).

**Decisão:** pendente

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Não há lançamento contábil: a conta é uma estimativa de planejamento de uma frente, gravada em `sdd/contas/<ID>.md` no git. |
| G02 — Partidas dobradas no banco | Não há débito, crédito nem banco de dados. |
| G03 — Fechamento de período | Não há competência nem escrituração por período. |
| G04 — Trilha de auditoria do negócio | Não há dado contábil que mude; a decisão e o motivo (AT-005, AT-006) ficam no próprio arquivo da conta, versionado em commit. |
| G05 — Log forense de segurança | Script local, sem login, acesso remoto, exportação de dado sensível nem certificado. |
| G06 — Prova de que o log não foi editado | Não há trilha de auditoria de negócio a selar (G04 N.A.); o histórico já é o do git. |
| G07 — Segregação de funções | Não há lançamento nem aprovação: o veredito é recomendação a um único aluno, sem alçada. |
| G08 — Documento-fonte imutável | Não há lançamento que aponte para documento de origem. |
| G10 — Importação idempotente | Não há importação de arquivo externo (extrato, nota); a conta é um arquivo por ID de frente. |
| G12 — Conciliação com totais de controle | Não há lote, conciliação nem totais de controle. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | Não há registro contábil nem documento sob guarda legal; o valor da hora do aluno no repositório público é tratado pelo aviso do AT-010 e pela recusa do AT-008. |
| G15 — Backup com restauração testada | Não há banco de dados; o registro é o repositório git e o remoto. |
| G16 — Certificado digital e segredos | Não há certificado digital nem chave de serviço: o script não chama nada pago nem externo. |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e o DEFINE não tem IA que grave, classifique ou sugira lançamento ("conciliação com IA" é só um caso de entrada da conta). |
| G18 — Registro da decisão da IA | N.A. por porte: ia_grava_sozinha = não; nenhuma IA decide nesta feature. |
| G19 — Taxa de correção | N.A. por porte: ia_grava_sozinha = não. |
| G20 — Responsabilidade técnica | N.A. por porte: ia_grava_sozinha = não; não há fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | não obrigatório nesta feature · o DEFINE não exige que a conta grave as entradas e a versão da fórmula (limites 12/36, horas por esforço 8/24/60) usadas, então recalcular uma conta antiga depois de a fórmula mudar não reproduz o veredito; recomendado |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: a única lacuna foi aplicada |

## Aplicado no DEFINE

- G09 (Roberto, 2026-12-11): regra de aritmética exata e de arredondamento em "Regras da conta"; AT-012 com os casos de fronteira no arquivo de casos.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
