# GOVERNANÇA: SDD_EVAL_REVIEW_s2

CONTAMINAÇÃO: sim — o ambiente que abriu este agente copiou, junto dos 5 campos, duas frases do mantenedor na conversa do Define (seguir para a s2 pelo Define; até 3 defeitos a menos e três modelos), a memória do projeto e o estado do git; a revisão foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_EVAL_REVIEW_s2 | 2026-12-30 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f106-sdd-eval-review/sdd/features/DEFINE_SDD_EVAL_REVIEW_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = outro prazo, enquanto o repositório existir.

**Gatilhos encontrados:** dinheiro, no sentido de gasto em dólar com teto por modelo (AT-008; Success Criteria, linha 57; Constraints, linha 139) · cobrança, "chamada cobrada sem custo informado" (AT-005) · preço e valor, porque o menor custo decide a recomendação (AT-003, AT-009). Sem lançamento contábil, nota fiscal, tributo, folha de pagamento nem dado pessoal: "folha", neste DEFINE, é a folha de leitura dos achados.

**Cobertura:** 20 itens: 3 já cobertos · 0 lacunas · 14 N.A. · 3 na 2ª camada

## Lacunas

Nenhuma. Os itens do mínimo inegociável que se aplicam a esta feature (G09 e G10) já estão exigidos, com teste.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G09 — Aritmética exata | AT-009: custo comparado em decimal exato, sem arredondar. AT-010: o AT-011 da s1 continua valendo, e é ele que recusa teto ou custo inválido, conta em decimal exato e proíbe custo maior que zero aparecer como zero. AT-008: teto por modelo. AT-006: assinatura nunca como US$ 0. O Verify Gate roda os testes da s1 e os da s2. |
| G10 — Importação idempotente | Pelo sentido (repetir a execução não duplica cobrança nem ponto). AT-010: o AT-005 da s1 continua valendo, e a chamada já respondida não se repete na retomada. AT-007: cada item em exatamente uma das N folhas, e parte faltando ou trocada é recusada. |
| G16 — Certificado digital e segredos | AT-007: nenhuma folha traz a chave de acesso. O Verify Gate roda também o módulo de testes da s1, que procura uma chave de mentira na saída e em todos os arquivos gravados e não pode achar. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Não há lançamento contábil: o que se grava é resposta de modelo, leitura e medida de custo. |
| G02 — Partidas dobradas no banco | Não há débito nem crédito, nem banco de dados. |
| G03 — Fechamento de período | Não há competência nem período contábil. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil, e o placar não muda configuração (AT-009, AT-010). Quem leu e o motivo de cada resposta já são exigidos (AT-005). |
| G05 — Log forense de segurança | Sem login, sem dado sensível para ler ou exportar e sem certificado digital: os casos vêm só do histórico público (linha 138). |
| G06 — Prova de que o log não foi editado | Não há trilha de auditoria contábil para proteger. |
| G07 — Segregação de funções | Não há lançamento a aprovar. O programa recomenda e a pessoa decide a troca; leitor da família de um modelo medido é avisado junto da recomendação (AT-009). |
| G08 — Documento-fonte imutável | Não há lançamento ligado a documento de origem. O material dos casos do piloto já é conferido por sha256 (AT-001). |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | Sem dado pessoal tratado e sem registro contábil sob guarda legal. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e nenhuma IA grava, classifica ou sugere lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G19 — Taxa de correção | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento, e não há período a fechar. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature. O AT-009 já mostra os limites da regra, o preço usado e a data dele. Faltam duas coisas. (1) Dizer qual custo o AT-003 compara: o total gasto na medida, que inclui chamada refeita por queda de rede, ou só o das respostas que valem. (2) Provar que a conta se refaz: mude o preço na tabela depois da medida e rode `placar` de novo; a recomendação, o preço e a data têm de sair iguais. |
| G12 — Conciliação com totais de controle | Não obrigatório nesta feature. O AT-005 já impede recomendar quando o custo não informado, contado como zero, muda o modelo. Falta o caso misto. Exemplo: A tem US$ 1,00 informado e uma chamada sem custo, de até US$ 2,00; B tem US$ 1,50 e uma de até US$ 2,10. Tudo pelo máximo, A é mais barato (3,00 × 3,60); tudo por zero, também (1,00 × 1,50); mas, se só a de A custou o máximo, B é mais barato (3,00 × 1,50), e o placar recomendaria A sem aviso. Recomendado: comparar o máximo do escolhido com o mínimo dos outros. O mesmo vale para os `não sei`, que podem ser `sim` num modelo e `não` no outro. Falta também comparar a soma dos custos com o consumo mostrado pelo provedor e anotar a diferença. |
| G15 — Backup com restauração testada | Não obrigatório nesta feature. As respostas pagas (teto somado de US$ 32) e a leitura de cerca de 1.000 itens ficam numa pasta que o git ignora, e o DEFINE não pede cópia dela. O padrão do projeto diz que o registro do produto é o histórico do git: do jeito que está, a prova da recomendação fica fora dele. Recomendado: uma cópia da pasta, um `placar` rodado a partir dela com o mesmo resultado e o placar final guardado no repositório. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhuma lacuna para aceitar |

## Aplicado no DEFINE

Nenhuma lacuna. As 3 recomendações de 2ª camada entraram no texto do DEFINE em 2026-12-30: AT-005, AT-009 e Success Criteria.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
