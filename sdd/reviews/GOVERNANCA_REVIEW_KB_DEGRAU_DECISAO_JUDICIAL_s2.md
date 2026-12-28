# GOVERNANÇA: KB_DEGRAU_DECISAO_JUDICIAL_s2

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo parte do pedido de início da s2 (escopo, regras de publicação e quando parar), a memória automática do projeto e o estado do git; a revisão abaixo foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| KB_DEGRAU_DECISAO_JUDICIAL_s2 | 2026-12-27 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo — a pesquisa procura atos por tributo e período, e o que entra sustenta regra tributária da base (linhas 67, 76; AT-002, AT-004, AT-006) · dado pessoal / CPF / CNPJ / valor de cliente — o pedido da pessoa pode trazer dado de cliente, e a consulta sai para sites de terceiros (linha 73; AT-008)

**Cobertura:** 20 itens: 0 já cobertos · 1 lacunas · 19 N.A. · 0 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** a linha "Última pesquisa" só é gravada depois da escolha da pessoa, traz toda lacuna que a resposta mostrou e, quando substitui uma linha anterior, mostra à pessoa o antes e o depois e mantém as lacunas que continuam abertas.

**Por quê:** o DEFINE diz que essa linha "é o registro da pesquisa" (linhas 76–78) e que o `log.md` não recebe nada dela (linha 123). Só que nenhum AT cobra a gravação: o AT-010 confere que o índice é aceito com ou sem a linha, o AT-012 não a cita, os 0 arquivos mudados (linha 55; AT-004) param antes da escolha da pessoa, e o validador não a confere (linha 199). A regra existe no texto, sem teste que prove a falha. Há três consequências. A primeira: com até 10 candidatos por rodada (AT-004), a segunda rodada troca a linha da primeira; se ela não teve falha de acesso, some do índice o site que não abriu horas antes, e quem consulta a base conclui que tudo foi procurado. A segunda: quando nada é aceito (linha 121), não há entrada `ingerir`, e a linha é o único vestígio da pesquisa. A terceira: a regra 5 de `references/manutencao.md` manda toda operação que grava acrescentar uma entrada no `log.md`, e o DEFINE abre uma exceção sem dizer que essa regra muda; quem seguir o texto atual tentará gravar uma operação `pesquisar`, que o validador recusa (AT-010). Daqui a cinco anos, a pergunta será "quando se procurou por atos novos, e o que ficou sem procurar?", e só esse registro responde. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** a linha "Última pesquisa" seria gravada antes da resposta da pessoa à lista de candidatos, sem uma das lacunas da resposta (cada site de "Não consegui acessar" e cada tipo de ato que ficou fora do recorte), ou no lugar de uma linha anterior cujas lacunas continuam abertas e não foram repetidas, **then** the system **shall** recusar a gravação dessa linha, mostrar à pessoa a linha de antes e a de depois com o que falta, e só gravar a versão completa. A regra 5 de `references/manutencao.md` passa a dizer a exceção: a pesquisa registra na linha do índice, e o `log.md` recebe só a entrada `ingerir` do que foi aceito.

**Como provar:** `prova_manual` adaptada — 1) numa cópia de teste de uma base normativa sem a linha, peça a pesquisa, aceite o recorte e receba uma lista em que um site recusou o acesso: antes da sua escolha, o `index.md` está idêntico; 2) responda que nenhum candidato entra: o `index.md` ganha uma linha só, com a data do dia, os tipos cobertos e o site que não abriu, e o `log.md` continua idêntico; 3) peça uma segunda rodada de outro tipo de ato, em que todos os sites abrem: antes de gravar, a skill mostra a linha de antes e a de depois, e o site do passo 1 continua entre as lacunas; 4) rode o `validate_kb.py`: passa, sem aviso novo; 5) confira que o histórico do git da base guarda as duas versões da linha. O `prova_script` do catálogo (SQL para Postgres) não se aplica: a feature não tem banco de dados (linhas 143 e 230, só arquivos de texto). Os passos 1 a 3 cabem como continuação de um caso já previsto (`pesquisar-site-recusado`), lida pelo `conferir.py` que o `cmd` do Verify Gate já roda. Atenção: o AT-011 reprova quando "a base mudou", então a continuação pede uma foto da base no momento da escolha e outra no fim. Limite desta prova: a linha não diz quem pesquisou; isso fica no autor do commit da base e, quando algo é aceito, no `classificada_por` da ficha.

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-27

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: mostra uma lista e, com o sim da pessoa, passa o ato ao Ingerir. A linha do índice que é substituída está na lacuna G04 |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados (linhas 143 e 230) |
| G03 — Fechamento de período | Não há competência contábil a fechar; o período do recorte só delimita a busca (AT-002) |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas não há sistema no ar, login, exportação nem leitura de dado sensível; o dado de cliente fica fora da consulta (AT-008) |
| G06 — Prova de que o log não foi editado | Porte atingido, mas a feature não cria trilha nem muda o `log.md` (linha 78); o registro da pesquisa está na lacuna G04 |
| G07 — Segregação de funções | Porte atingido, mas não há lançamento a aprovar nem alçada; a aprovação do plano pela pessoa continua no Ingerir (AT-006) |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento de origem, e guardar inteiro teor está fora do escopo (linha 198); o link da página lida vai na lista (AT-004), e o catálogo com captura e SHA-256 é do Ingerir, que não muda |
| G09 — Aritmética exata | Não há valor monetário, cálculo nem rateio |
| G10 — Importação idempotente | Não há importação de extrato ou nota; o ato aceito entra pelo Ingerir, com plano de impacto e aprovação (AT-006) |
| G11 — Regra com vigência e memória de cálculo | A pesquisa não cria nem altera regra e não calcula nada; a vigência da regra é gravada no Ingerir, que não muda nesta fatia |
| G12 — Conciliação com totais de controle | Não há lote nem conciliação financeira |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G14 — Retenção × proteção de dados | A feature não guarda dado pessoal nem registro contábil: o dado de cliente sai da consulta antes da busca, com aviso à pessoa (AT-008), e as evidências do repositório são fictícias (linha 214) |
| G15 — Backup com restauração testada | Porte atingido, mas não há banco de dados; as bases são arquivos no repositório do projeto |
| G16 — Certificado digital e segredos | A feature não usa certificado, senha nem chave; site que exige login faz a skill parar (AT-007) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e a IA sugere ato para a base, não lançamento; o análogo está no AT-004 (0 arquivos mudados) e no AT-006 (aceitar o candidato não aprova o plano) |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; nenhuma IA grava, classifica ou sugere lançamento, e a força do ato é decidida pela pessoa, no Ingerir (linha 201) |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; não há lançamento sugerido por IA a medir |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | — |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: a única lacuna foi aplicada |

## Aplicado no DEFINE

- G04 → AT-013 (novo) e o parágrafo "A linha do índice", reescrito para conservar a lacuna anterior ainda aberta.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
