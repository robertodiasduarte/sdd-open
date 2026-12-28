# GOVERNANÇA: KB_DEGRAU_DECISAO_JUDICIAL

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo um trecho do prompt de início da F93 (fatias, regras de publicação e o que está fora do escopo), a memória automática do projeto e o estado do git; a revisão abaixo foi feita pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| KB_DEGRAU_DECISAO_JUDICIAL | 2026-12-27 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo — a base normativa guarda regra tributária, e a ficha decide se ela obriga a administração tributária (linhas 23–26, 45, 83–94; AT-002, AT-003, AT-008) · dado pessoal / CPF / CNPJ — a ficha resume decisão que tem partes e não pode levar CPF nem CNPJ (linhas 48, 210, 224; AT-005)

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 17 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** toda ficha diz quem classificou o ato e quando, e cada classificação ou mudança de `vincula`, `situacao` ou `efeito` deixa uma entrada no `log.md` com o id do ato, o valor de antes, o de depois e o motivo; ficha sem isso é recusada pelo validador.

**Por quê:** a ficha é a decisão de interpretação desta fatia: trocar `situacao: recorrivel` por `vigente`, ou `vincula: partes` por `administracao`, libera `confirmado` para toda regra que se apoia no ato (tabela do teto, linhas 83–91). O DEFINE diz que "quem classifica o ato é a pessoa, na ficha" e que o validador não confere o mérito (linhas 93–94), mas a ficha (linhas 67–81) não tem campo de quem classificou nem de quando, e nenhum AT exige esse registro. O `base_do_vinculo` guarda o motivo só no caso `administracao`; a troca de situação sobrescreve o valor anterior e só o caso `superada` guarda data. O procedimento atual da `sdd-kb` manda registrar no `log.md` o que Ingerir grava, mas o DEFINE não diz que a ficha entra nele, e o validador não reprova a falta. Daqui a cinco anos, a pergunta do perito será "por que esta regra estava como `confirmado` naquela data, e quem decidiu?", e a base responderia só com a classificação de hoje. O momento importa: o AT-004 reprova campo desconhecido e campo obrigatório ausente, então acrescentar esses campos depois da s1 publicada reprovaria as fichas que os alunos já tiverem escrito. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** uma ficha não tem `classificada_por` (texto) ou `classificada_em` (AAAA-MM-DD, data real e não futura), ou a base tem `log.md` sem uma entrada com a data de `classificada_em` que cite o id da ficha, **then** the system **shall** recusar (sair 2) nomeando o arquivo e o que falta. A entrada do log traz o valor de antes, o de depois e o motivo; na primeira classificação, "antes" é "ato novo".

**Como provar:** `prova_manual` adaptada — 1) numa cópia do exemplo normativo, rode o `validate_kb.py`: passa, com a ficha do ato fictício classificada e a entrada dela no `log.md`; 2) apague `classificada_por` da ficha e rode de novo: sai 2, nomeando o arquivo e o campo; repita com `classificada_em` ausente, com data que não existe e com data futura; 3) reponha os campos, troque `situacao: recorrivel` por `vigente` com `classificada_em` de hoje e sem entrada no `log.md`: sai 2, dizendo que falta a entrada; 4) acrescente no fim do `log.md` a entrada de hoje com o id do ato, `recorrivel → vigente` e o motivo: passa; 5) confira que as entradas anteriores do `log.md` ficaram idênticas e que a entrada nova traz antes, depois e motivo. O `prova_script` do catálogo (SQL para Postgres) não se aplica: a feature não tem banco de dados (linha 235, só arquivos de texto e Python). Os passos 1 a 4 cabem como fixtures em `tests/test_sdd_kb_normativo.py`, que o `cmd` do Verify Gate já roda, com `SDD_KB_HOJE` para fixar a data; o passo 5 fica no roteiro. Limite desta prova: o validador não vê a versão anterior do arquivo, então quem trocar a situação sem atualizar `classificada_em` só aparece no histórico do git e na revisão do profissional.

**Decisão:** aplicada em parte — Roberto Dias Duarte, 2026-12-27: `classificada_por` e `classificada_em` obrigatórios na ficha (AT-013); a entrada no `log.md` fica no procedimento, sem trava no validador

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G11 — Regra com vigência e memória de cálculo | AT-003: regra sem `vigencia.ate` apoiada em ato `superada` sai 2, e a regra encerrada é aceita, então o período passado continua respondendo; `superada_em` e `superada_por` são obrigatórios nesse caso (linha 78; AT-004). A regra sem `vigencia.de` já é reprovada pelo validador atual (`test_mut_a_rule_without_vigencia_de`, no módulo que o Verify Gate roda). A memória de cálculo não se aplica: a feature não calcula nada |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: cataloga atos e valida arquivos de texto; o histórico da classificação da ficha está na lacuna G04 |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados (linha 235) |
| G03 — Fechamento de período | Não há competência contábil a fechar; vigência é atributo da regra, não período de escrituração |
| G05 — Log forense de segurança | Não há sistema no ar, login, exportação nem leitura de dado sensível: são scripts locais, só com a biblioteca padrão (linha 219) |
| G06 — Prova de que o log não foi editado | Não há trilha em banco que um administrador edite; o que o Open publica fica no histórico público do git, nas tags e nas Releases (padrão do projeto) |
| G07 — Segregação de funções | Não há lançamento a aprovar nem alçada; a revisão do profissional na base (`Revisado por` e a lista de alterados) já existe na `sdd-kb` e não muda nesta fatia. Quem classificou a ficha está na lacuna G04 |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento de origem, e guardar o inteiro teor está fora do escopo (linha 208); o análogo, o catálogo com origem, data de captura e SHA-256, segue com as 8 colunas exatas (AT-010) |
| G09 — Aritmética exata | Não há valor monetário, cálculo nem rateio |
| G10 — Importação idempotente | Não há importação de extrato ou nota; o análogo está no AT-004: id da ficha igual ao nome do arquivo e presente no catálogo, então não há duas fichas do mesmo ato |
| G12 — Conciliação com totais de controle | Não há lote nem conciliação financeira |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; além disso, não há banco com dados de empresas |
| G15 — Backup com restauração testada | Não há banco de dados; as bases são arquivos no repositório do projeto |
| G16 — Certificado digital e segredos | A feature não usa certificado nem segredo; o `publish-gate` roda no Verify Gate (linhas 189 e 224) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não; quem classifica o ato é a pessoa (linhas 93–94) e os scripts são determinísticos (linha 236) |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; nenhuma IA grava ou sugere lançamento nesta feature |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; não há sugestão de IA a medir |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature, e coberto só em parte: o AT-005 recusa CPF e CNPJ formatados, mas o CPF sem pontuação (11 dígitos seguidos) passa, e o nome de parte fica com o procedimento e a revisão (linha 210). No repositório do Open, a restrição da linha 224 cuida dos 11 dígitos; na base do aluno, nada avisa |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| G04 — a falta da entrada no `log.md` não reprova | Roberto Dias Duarte | 2026-12-27 | uma base certa reprovaria só porque o registro foi feito no dia seguinte; o procedimento manda registrar antes, depois e motivo |

## Aplicado no DEFINE

- G04 → AT-013 (novo) e a tabela da ficha em "Regras do domínio"

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
