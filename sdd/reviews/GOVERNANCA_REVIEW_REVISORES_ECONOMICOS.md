# GOVERNANÇA: REVISORES_ECONOMICOS

CONTAMINAÇÃO: sim — o ambiente que abriu este agente copiou, junto dos 5 campos, respostas curtas do mantenedor na conversa do Define ("sim", "só o conserto, e o resto guardado", o pedido de seguir até o release), a memória do projeto e o estado do git; a revisão foi feita pelo arquivo do DEFINE, com leitura do script e dos testes que ele cita.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| REVISORES_ECONOMICOS | 2026-12-31 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f108-revisores-economicos/sdd/features/DEFINE_REVISORES_ECONOMICOS.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** preço / valor / dinheiro — a skill mostra ao aluno quanto custa uma revisão paga por uso, calculado de uma tabela de preços (linhas 22, 43, 51-52, 87-92; AT-001, AT-007) · pagamento / cobrança, pelo sentido — o limite de gasto de US$ 5 por mês na chave e o agente "com cobrança desconhecida" (linhas 44, 83, 93-94; AT-008). Nenhum gatilho de saldo contábil, lançamento, nota fiscal, tributo, folha ou dado pessoal.

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 17 N.A. · 1 na 2ª camada

## Lacunas

### G09 — Aritmética exata · severidade alta

**O que muda no app:** o custo mostrado ao aluno passa a ter regra escrita: conta em decimal exato, um só arredondamento no fim, para o centavo mais próximo; se faltar o preço de um dos modelos pagos do par, a skill diz qual e não mostra custo nenhum.

**Por quê:** o aluno decide gastar olhando esse número, e o DEFINE não diz como ele é arredondado nem o que acontece quando falta um preço. Os dois pontos têm efeito aqui. (1) Arredondamento: com os números do próprio DEFINE (55 mil tokens de entrada e 12 mil de saída no auditor, linha 91) e o preço da tabela do pacote (US$ 0,32 e US$ 1,28 por milhão), a auditoria custa US$ 0,03296. O `diagnosticar.sh` de hoje arredonda sempre para cima e mostraria US$ 0,04, 33% acima da mediana de US$ 0,03; o critério de sucesso admite 25% (linha 51). Para o centavo mais próximo, dá US$ 0,03. (2) Preço que falta: a sugestão passa a vir de uma tabela de sugestões (AT-005), separada da tabela de preços, e as duas podem divergir. O AT-005 trata a tabela de sugestões que falta, e o AT-007 só vale "quando há preço para o par"; nenhum AT recusa somar só o modelo que tem preço e mostrar a parte como se fosse o total. O script de hoje já conta em decimal e já omite a estimativa quando falta um preço, mas o teste que prova isso usa o par configurado, não o sugerido. É um valor para decisão, não de escrituração: a severidade é a do catálogo, e o efeito aqui se limita à estimativa. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** falta na tabela de preços, ou está ilegível, o preço de um modelo do OpenRouter que faz parte do par, **then** the system **shall** recusar a estimativa inteira e dizer qual modelo está sem preço, sem mostrar soma parcial nem zero; e, com todos os preços, **shall** calcular em decimal exato e arredondar uma vez só, no total, para o centavo mais próximo (meio centavo para cima), mostrando "menos de US$ 0,01" quando o total for menor que um centavo.

**Como provar:** `prova_manual` adaptado, num projeto temporário, com agentes falsos e sem rede: 1) com 1 agente disponível e a tabela de preços do pacote, rode o `diagnosticar.sh`: a estimativa só do auditor sai US$ 0,03, não US$ 0,04; 2) sem agente disponível, tire da tabela de preços a linha do revisor sugerido e rode de novo: sai o nome do modelo sem preço, e nenhuma estimativa; 3) devolva a linha do revisor e tire a do auditor: mesmo resultado; 4) devolva as duas: a estimativa volta (controle: sem ele, um script que nunca mostra estimativa passaria nos passos 2 e 3); 5) troque os preços do auditor por valores que deem menos de um centavo: sai "menos de US$ 0,01", nunca US$ 0,00. O `prova_script` do catálogo para este item é SQL que lê a estrutura de um banco Postgres e não se adapta: a feature não tem banco (linhas 110 e 163). Os 5 passos cabem como casos em `tests/test_f108_revisores_economicos.py`, que o `cmd` do Verify Gate já roda; se a lacuna virar um AT novo, o laço do `cmd`, que hoje procura os testes de 01 a 10, precisa incluir o número dele.

**Decisão:** aplicada — AT-011, decidido pelo agente na execução autônoma pedida pelo mantenedor (2026-12-31)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G16 — Certificado digital e segredos | No que esta feature toca, a chave do OpenRouter: AT-010 (nunca imprimir a chave; o diagnóstico só lê), com teste, e linha 104 (S11). O `cmd` do Verify Gate roda também o `test_f28_revisores`, que procura uma chave de mentira na saída do diagnóstico e no `git config` e exige não achar. Não há certificado digital. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: ela sugere modelos e mostra um custo estimado. |
| G02 — Partidas dobradas no banco | Não há débito nem crédito, nem banco de dados (linha 110). |
| G03 — Fechamento de período | Não há competência contábil. A renovação mensal do limite é da chave, na página do OpenRouter. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil. O diagnóstico só lê, e a escolha já gravada não muda (AT-010). |
| G05 — Log forense de segurança | Não há login, dado sensível lido ou exportado, nem certificado digital (linha 106). |
| G06 — Prova de que o log não foi editado | Não há trilha de auditoria contábil para proteger. |
| G07 — Segregação de funções | Não há lançamento a aprovar. O análogo, quem constrói não revisar sozinho, está no AT-003 e no aviso do AT-004; revisor e auditor iguais continuam recusados (AT-010). |
| G08 — Documento-fonte imutável | Não há lançamento ligado a documento de origem. |
| G10 — Importação idempotente | Não há importação de extrato, nota ou outro arquivo. |
| G12 — Conciliação com totais de controle | Não há lote a conciliar: o valor mostrado é estimativa, não registro do que foi gasto. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A feature não trata dado pessoal nem guarda registro contábil. |
| G15 — Backup com restauração testada | Não há banco de dados nem registro a restaurar; as tabelas ficam no repositório do pacote. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e nenhuma IA grava, classifica ou sugere lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não, e nenhuma IA grava, classifica ou sugere lançamento. |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não, e nenhuma IA grava, classifica ou sugere lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não, e não há período a fechar. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature. O cálculo usa quantidades fixas de tokens (linhas 91-92) e preços com data, mas nenhum AT pede que a tela mostre de onde o valor saiu. Recomendado: junto da estimativa, mostrar os tokens considerados em cada papel, o preço usado e a data da conferência. Como provar: 1) rode o diagnóstico e anote o valor, os tokens, os preços e a data; 2) refaça a conta à mão: dá o mesmo valor; 3) mude o preço e a data na tabela e rode de novo: valor, preço e data mudam juntos. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum |

## Aplicado no DEFINE

- G09 → AT-011, e o laço do Verify Gate passa a exigir o teste dele

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
