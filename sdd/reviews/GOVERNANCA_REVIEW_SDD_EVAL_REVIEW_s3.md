# GOVERNANÇA: SDD_EVAL_REVIEW_s3

CONTAMINAÇÃO: sim — o ambiente que abriu este agente copiou, junto dos 5 campos, quatro perguntas e respostas da conversa do Define (regra da recomendação e modelos dos três papéis), a memória do projeto e o estado do git; a revisão foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_EVAL_REVIEW_s3 | 2026-12-30 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f106-sdd-eval-review/sdd/features/DEFINE_SDD_EVAL_REVIEW_s3.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = outro prazo, enquanto o repositório existir.

**Gatilhos encontrados:** dinheiro, no sentido de gasto com chamada paga e teto por modelo (Success Criteria, linhas 56 e 58; Clarifications, linha 93; Constraints, linha 148) · cobrança, "cobrada sem valor informado" (AT-009; Goals, linha 45) · valor, porque o menor custo desempata a recomendação (AT-004, AT-005). Sem lançamento contábil, nota fiscal, tributo, folha de pagamento nem dado pessoal: "folha", neste DEFINE, é a folha de leitura dos achados.

**Cobertura:** 20 itens: 2 já cobertos · 0 lacunas · 14 N.A. · 4 na 2ª camada

## Lacunas

Nenhuma. Os itens do mínimo inegociável que se aplicam a esta feature (G09 e G10) já estão exigidos, com teste, pelos ATs da s1 e da s2 que o AT-010 mantém.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G09 — Aritmética exata | AT-010: continuam valendo o AT-011 da s1 (recusa teto ou custo inválido, soma e compara com o teto em decimal exato, e custo maior que zero nunca aparece como zero) e o AT-009 da s2 (custo comparado em decimal exato, sem arredondar). O `cmd` do Verify Gate roda os testes das duas fatias. |
| G10 — Importação idempotente | Pelo sentido (repetir a execução não duplica cobrança nem resposta). AT-010: o AT-005 da s1 continua valendo para o `rodar`, e a chamada já respondida não se repete na retomada. AT-003 e linha 58: uma chamada por achado e por modelo. O teste que existe usa o papel de revisor; convém que o teste do AT-003 repita a retomada com `--papel`. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Não há lançamento contábil: o que se grava é resposta de modelo, leitura e medida de custo. |
| G02 — Partidas dobradas no banco | Não há débito nem crédito, nem banco de dados. |
| G03 — Fechamento de período | Não há competência nem período contábil. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil, e nenhum comando muda configuração (AT-010). Folha sem o nome de quem leu ou sem motivo já impede a recomendação (AT-008). |
| G05 — Log forense de segurança | Sem login, sem dado sensível para ler ou exportar e sem certificado digital: o material é código público deste repositório (linhas 102 e 103). |
| G06 — Prova de que o log não foi editado | Não há trilha de auditoria contábil para proteger. |
| G07 — Segregação de funções | Não há lançamento a aprovar. O programa recomenda e a pessoa decide a troca; a nota sem os achados que o modelo produziu ou julgou (AT-006) e a linha 150 tratam a independência de quem é medido. |
| G08 — Documento-fonte imutável | Não há lançamento ligado a documento de origem. Conjunto ou prompt que muda depois do começo da medida já impede a recomendação (AT-008). |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | Sem dado pessoal tratado e sem registro contábil sob guarda legal. |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e nenhuma IA grava, classifica ou sugere lançamento. |
| G18 — Registro da decisão da IA | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G19 — Taxa de correção | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: nenhuma IA grava, classifica ou sugere lançamento, e não há período a fechar. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature. A regra está escrita com números no AT-005, e a linha 59 pede o placar "com os limites escritos", mas nenhum AT prova isso nem pede o preço usado e a data dele; o AT-009 da s2 pede isso só com os limites da regra do revisor (5%, metade, 3 a menos). Recomendado: o placar de cada papel mostrar os limites que aplicou, o preço e a data. Como provar: 1) feche uma medida de mentira e guarde o placar; 2) mude o preço na tabela; 3) rode `placar` de novo; 4) recomendação, custo, preço e data saem iguais. Para o Design: `precos.tsv` ainda não tem `deepseek/deepseek-v4-flash` nem `qwen/qwen3.7-plus`, e sem preço o `rodar` recusa modelo pago. |
| G12 — Conciliação com totais de controle | Não obrigatório nesta feature. Faltam três pontos. (1) No auditor, se dois modelos superam o de hoje com o mesmo número de acertos, o custo decide; uma chamada cobrada sem valor pode inverter a ordem, e o AT-009 só muda a frase para "custou até". O AT-005 da s2 já não recomenda nesse caso, mas foi escrito para a regra do revisor: convém dizer que vale também aqui. (2) O AT-004 lista derrubados, aceitos, não decididos e falhas, sem dizer se uma falha conta também como não decidido. Recomendado: acertos + derrubados + aceitos + não decididos + falhas = 60 por modelo, cada achado numa só coluna, e o placar recusar a conta que não fecha. (3) A s2 pedia comparar a soma dos custos com o consumo mostrado pelo OpenRouter, ou anotar a diferença; a s3 não repete isso. |
| G15 — Backup com restauração testada | Não obrigatório nesta feature. A linha 59 já pede o placar no repositório e cópia das respostas pagas fora da pasta da frente, mas não pede testar a cópia. Recomendado: rodar `placar` a partir da cópia e obter o mesmo resultado. |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O teste da s1 que procura uma chave de mentira na saída e em todos os arquivos gravados cobre `rodar` no papel de revisor e `corrigir`. Os caminhos novos (`rodar --papel auditor`, `rodar --papel desempate` e `leitor --gerar`) não têm essa procura em nenhum AT. Recomendado: repetir a mesma procura neles, com resultado zero. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: as 4 recomendações foram aceitas |

## Aplicado no DEFINE

Nenhuma lacuna a aplicar. Recomendações da 2ª camada aceitas no texto: G11 (AT-004), G12 (AT-004, AT-008 e Success Criteria), G15 (Success Criteria) e G16 (AT-003).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
