# GOVERNANÇA: SDD_IRPF_s2

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo mensagens do usuário à sessão que conduz o Define, a memória automática do projeto e o estado do git; a revisão abaixo foi feita pelo arquivo do DEFINE, com conferência no anexo do gabarito e no motor que ele cita.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_IRPF_s2 | 2026-12-28 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo (enquanto o repositório existir) | sdd/features/DEFINE_SDD_IRPF_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir.

**Gatilhos encontrados:** tributo / imposto (linhas 3-5 e 23-26; AT-004, AT-007, AT-008) · dado pessoal / CPF (linhas 35, 46, 60, 130 e 143; AT-005) · folha (AT-008) · pagamento, dividendos e distribuição de lucros (AT-008)

**Cobertura:** 20 itens: 2 já cobertos · 2 lacunas · 15 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** toda decisão do contador sobre um achado (aplicar, recusar ou adiar) fica gravada com quem, quando e motivo; trocar a decisão não apaga a anterior; e a revisão não fecha com achado sem decisão.

**Por quê:** a decisão sobre o achado muda, ou deixa de mudar, a regra de imposto que o sistema vai aplicar. Anos depois, a pergunta será "quem decidiu não seguir esta regra, quando e por quê". O DEFINE promete a "decisão achado a achado" como MUST (linha 44) e proíbe o "aplicar todos" (linha 144), mas nenhum AT prova isso. O AT-009 cobre só a leitura escolhida num conflito, e não diz que a escolha anterior fica guardada quando é trocada. O AT-010 cobre as novidades da base, sem exigir quem e quando. O achado comum, que é a maioria, fica sem teste. O procedimento da `sdd-rtc-review`, que usa o mesmo motor, já trabalha assim; falta exigir e provar na skill nova. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** uma decisão sobre achado, conflito ou novidade chega sem quem ou sem quando (UTC), uma recusa, um adiamento de achado ou a troca de uma decisão já gravada chega sem motivo, ou um só pedido traz mais de um achado, **then** the system **shall** recusar, dizer o campo que falta e mudar 0 arquivos; na troca com motivo, a decisão anterior **shall** continuar legível no projeto, com quem, quando e motivo; e **if** resta achado sem decisão, **then** `conferir`, na fase final, **shall** reprovar citando o achado.

**Como provar:** `prova_manual` adaptado: 1) num projeto de teste, com um relatório de 2 achados, recuse o primeiro com nome, data e motivo: o relatório ganha a decisão com os três; 2) tente recusar o segundo sem motivo, depois sem nome, depois sem data, e por fim decidir os dois num pedido só: as quatro tentativas são recusadas e nenhum arquivo muda (compare o sha256 antes e depois); 3) rode a conferência final com o segundo achado pendente: reprova, citando o achado; 4) troque a decisão do primeiro sem motivo: é recusado; troque com motivo: a nova vale e a anterior continua legível; 5) repita a troca numa leitura de conflito já gravada na `irpf-proprio` e confira que a anterior ficou marcada como substituída, sem sumir.

`prova_script`: o do catálogo é SQL sobre uma tabela de trilha, e o DEFINE não tem banco nem tabela a que adaptar os nomes (linhas 140 e 154); ligado ao gate, ele reprovaria sempre na guarda de schema. A prova negativa por comando equivalente é um teste em `tests/test_f103_irpf_review.py` com as tentativas dos passos 2 a 5. O laço do `cmd` do Verify Gate (linha 113) vai só até 12: o AT novo precisa entrar nele.

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-28

### G05 — Log forense de segurança · severidade média

**O que muda no app:** quando a pessoa mantém um CPF válido no DEFINE, a conferência reprova a revisão que não registrar quem decidiu, quando e por quê, e reprova o relatório que trouxer o CPF inteiro.

**Por quê:** mandar ao revisor de IA um texto com CPF é uma leitura de dado pessoal por terceiro, e a pessoa citada (linha 35) não participa da escolha. O AT-005 pede o aviso e o registro, mas não diz o que acontece se o registro faltar: ao contrário do AT-006, do AT-007 e do AT-008, nada nele manda `conferir` reprovar. Há dois buracos. O relatório é escrito pelo revisor de IA, que pode copiar o trecho do DEFINE com o CPF, e o AT-005 não diz quem barra isso. E a decisão é tomada antes do revisor: se a revisão é descartada (AT-012) ou refeita, o registro que só vive no relatório se perde, embora o texto já tenha sido lido. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o DEFINE revisado traz CPF válido e o relatório não registra quem manteve, quando (UTC) e o motivo, ou **if** o relatório traz um CPF válido inteiro, com ou sem pontuação, **then** `conferir` **shall** reprovar, citando a linha e só o número mascarado; e a revisão descartada ou refeita **shall** não apagar o registro de quem manteve o CPF.

**Como provar:** `prova_manual` adaptado: 1) num projeto de teste, monte na hora um DEFINE com um CPF fictício de dígito válido, mantenha o número com nome e motivo e rode a revisão: o relatório traz quem, quando (UTC) e o motivo, e a conferência aprova; 2) numa cópia do relatório, apague o motivo, depois o nome, depois a data: a conferência reprova nas três; 3) noutra cópia, escreva o CPF inteiro num achado, com e sem pontuação: reprova nas duas, e a mensagem mostra só o número mascarado; 4) simule uma revisão descartada e refaça: o registro da primeira escolha continua legível no projeto; 5) controle: DEFINE sem CPF passa sem pedir registro.

`prova_script`: o catálogo não traz um para este item. Com o Verify Gate por comando, os passos 2 a 5 cabem num teste em `tests/test_f103_irpf_review.py`, com o número montado na hora (linha 143) e o AT novo incluído no laço do `cmd` (linha 113).

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-28

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G10 — Importação idempotente | AT-002 (instalar com a base já existente muda 0 arquivos de `sdd/kb/`) e linha 58 (2ª instalação: 0 arquivos mudados) |
| G11 — Regra com vigência e memória de cálculo | AT-004 (só entra regra cuja vigência cruza os anos-calendário), AT-003 (sem anos válidos, não lista regra), AT-006 (achado sem a data-base reprova) e AT-009 (a escolha guarda o sha256 da regra e vence se ela mudar); o caso `sintetico-virada-do-ano` do gabarito exercita a troca de ano |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A skill não grava lançamento: grava relatório, escopo e base em arquivos do projeto; a troca de decisão sem apagar a anterior está em G04 |
| G02 — Partidas dobradas no banco | Não há débito, crédito nem banco de dados (linhas 140 e 154) |
| G03 — Fechamento de período | Os anos-calendário do escopo filtram regras; não há competência que se feche ou reabra |
| G06 — Prova de que o log não foi editado | Não há log em banco que um administrador edite; relatório, DEFINE e `irpf-proprio` são arquivos do projeto do aluno, e o histórico do git é que mostra a edição posterior |
| G07 — Segregação de funções | Não há lançamento nem alçada; quem decide é o contador que responde pelo DEFINE (linha 144), e quem revisa é um revisor separado que só grava o relatório (AT-012) |
| G08 — Documento-fonte imutável | Não há documento ligado a lançamento; a origem de cada achado é a regra com data-base (AT-006), e a da escolha no conflito leva o sha256 da regra (AT-009) |
| G09 — Aritmética exata | Calcular imposto está fora do escopo (linha 128); o programa copia tabelas e confere texto, sem somar, ratear ou gravar valor |
| G12 — Conciliação com totais de controle | Não há lote nem totais a conciliar; a regra sem família já entra marcada, nunca some (AT-004) |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; além disso, a semente não pode levar nada da `irpf-proprio` (AT-002) |
| G15 — Backup com restauração testada | Não há banco de dados; os arquivos vivem no repositório do projeto |
| G16 — Certificado digital e segredos | O programa não usa rede, chave nem certificado, e não chama IA (linha 140) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o revisor de IA aponta achados sobre requisitos, não lançamentos; a decisão do contador sobre cada achado está em G04 |
| G18 — Registro da decisão da IA | N.A. por porte: a IA da feature não grava, classifica nem sugere lançamento |
| G19 — Taxa de correção | N.A. por porte: a IA da feature não grava, classifica nem sugere lançamento |
| G20 — Responsabilidade técnica | N.A. por porte, e não há período a fechar; a linha 144 já diz que a skill recomenda e o contador decide e responde |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Recomendado, não obrigatório nesta feature: o DEFINE com CPF mantido por decisão da pessoa fica no projeto e no histórico do git, e o DEFINE da skill não diz por quanto tempo nem o que fazer se o dono do dado pedir a eliminação |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: as 2 lacunas foram aplicadas |

## Aplicado no DEFINE

- G04 → AT-013, novo
- G05 → AT-014, novo
- `prova_script`: nenhum gravado, porque a feature não tem banco; as provas entram em `tests/test_f103_irpf_review.py` no Build

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
