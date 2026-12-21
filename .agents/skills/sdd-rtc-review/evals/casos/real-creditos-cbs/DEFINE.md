# DEFINE: Créditos de CBS e RAD — painel da equipe com dado da Receita

> Coletar todo dia, por empresa da lista, os créditos e débitos de CBS que a Receita registra (API de Apuração
> Assistida da CBS, por procuração) e mostrar à equipe, em Fiscal › Reforma Tributária › Créditos CBS, quanto crédito
> está travado, por qual fornecedor e nota, e o que diverge entre a Receita e as nossas notas.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | FISCAL_RAD_CREDITOS_CBS |
| **Date** | 2026-11-28 |
| **Author** | sdd-define (Carla + agente) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

Entradas: [BRAINSTORM](BRAINSTORM_FISCAL_RAD_CREDITOS_CBS.md) · [ideia.md](../../Fiscal/Reforma_Tributaria/RAD/ideia.md) ·
[pesquisa.md](../../Fiscal/Reforma_Tributaria/RAD/pesquisa.md) · [amostra_2026-11-28.md](../../Fiscal/Reforma_Tributaria/RAD/amostra_2026-11-28.md).

---

## Problem Statement

A equipe do fiscal não enxerga, por cliente, quanto crédito de CBS a Receita reconhece nem quais fornecedores o estão
travando. Por isso não consegue orientar o cliente a confirmar com o fornecedor, nem conferir a apuração da Receita contra
as notas que o escritório já tem. Na amostra de 28/11/2026, uma única empresa tinha R$ 1.950,84 de crédito todo
travado em 25 notas de 9 fornecedores, e 58 NFC-e de venda registradas na Receita que o nosso data lake não tem.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Equipe do fiscal | Atende os clientes do regime regular | Precisa entrar no portal da Receita empresa por empresa; não sabe quem trava o crédito nem se a Receita bate com as notas |
| Administrador (Carla) | Cadastra as credenciais por procuração e responde pela segurança | Precisa guardar com segurança um segredo por cliente e saber quando a coleta falhou |
| Cliente (indireto) | Recebe o arquivo do fornecedor que trava o crédito | Não sabe com qual fornecedor confirmar nem quanto |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | G1. O administrador cadastra, troca e apaga a credencial (`client_id`/`client_secret`) de cada empresa da lista; ela fica no cofre e nunca volta à tela |
| **MUST** | G2. Coleta diária de créditos e débitos com o incremental da Receita, idempotente, montando o saldo por empresa × período (`pa`); pagamentos e recolhimentos entram sozinhos quando a Receita os ligar (hoje 404) |
| **MUST** | G3. Painel por empresa × mês: cartões de crédito (apurado, a apropriar/travado, apropriado/liberado, utilizado, suspenso, saldo credor) e de débito (apurado, extinto, saldo devedor), com a data/hora do arquivo da Receita e o aviso fixo |
| **MUST** | G4. Fornecedores com crédito a apropriar (travado) e, para cada um, a lista nota a nota com o nome vindo das nossas notas, rotulada "débito do fornecedor ainda não consta como extinto na Receita" |
| **MUST** | G5. Conferência Receita × nossas notas em 4 listas "a conferir": (a) na Receita e fora do lake; (b) no lake, com CBS destacado > 0, sem registro na Receita; (c) CBS destacado ≠ apurado (> R$ 0,01); (d) CANCELADA no lake com valor na Receita |
| **MUST** | G6. Alerta na Carteira e na Central: empresa da lista sem coleta concluída há ≥ 2 dias, ou com a última tentativa em erro, aparece em atenção na Carteira e na lista de rotinas da Central (o vigia da agente semanal fica para a revisão do agente de rotina — decisão do Carla no Design, 28/11/2026) |
| **MUST** | G6b. Tela **Carteira** (decidida no UX review de 28/11/2026): uma linha por empresa monitorada com última coleta, travado do mês, nº "a conferir" e status em palavra; a linha abre o painel; credenciais e lista só para administrador. Usa os mesmos dados de G1, G3, G5 e G6 (coberta por AT-004, AT-005, AT-008 e AT-014) |
| **MUST** | G7. Arquivo por fornecedor "para confirmar com o fornecedor" (planilha + versão para imprimir), com o rodapé de lei, recusado com o modo apresentação ligado |
| **MUST** | G8. Os 2 arquivos da amostra de 28/11/2026 (fora do Git) entram como 1ª coleta da empresa-amostra, pelo mesmo caminho de gravação |
| **MUST** | G9. "Buscar agora" por empresa, liberado 1 vez por hora |
| **MUST** | G10. Gráficos mês a mês (crédito e débito) e por tipo de documento |

---

## Success Criteria

- [ ] Na fixture da amostra, os totais do mês batem ao centavo com a soma do arquivo: crédito apurado R$ 1.950,84
      (todo a apropriar, saldo credor R$ 0,00); débito apurado R$ 1.640,50 (todo saldo devedor).
- [ ] Gravar o mesmo arquivo 2 vezes muda 0 linhas e 0 centavos.
- [ ] O segredo de teste aparece 0 vezes fora do cofre.
- [ ] A coleta faz no máximo 4 pedidos por consulta, por dia, por empresa, e no máximo 2 tokens por hora por credencial.
- [ ] As 4 listas da fixture dão: (a) 2 créditos e 59 débitos; (c) 0; (d) 2 créditos e 9 débitos.
- [ ] O painel de 1 empresa × 1 mês abre em < 3 s com o volume do passo de Desempenho (medido no banco local, chamando a função do painel sobre ~1 milhão de linhas geradas dentro do teste e desfeitas no fim; coberto pelo AT-022).

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a coleta grava um arquivo de créditos ou débitos da Receita, the system **shall** gravar uma versão por (empresa, chave, origem, pa, arquivo de origem), com os valores em decimal exato (nenhuma leitura nem coluna em ponto flutuante) e campo ausente = 0. A versão mais recente de cada (empresa, chave, origem, pa) é o estado atual, e gravar o mesmo arquivo 2 vezes deixa 0 linhas e 0 centavos de diferença. A carga de um arquivo já baixado usa esse mesmo caminho. Na fixture `fake-` da amostra: crédito apurado 1.950,84 e débito apurado 1.640,50; mais um valor-sentinela de R$ 90.071.992.547.409,93, que em ponto flutuante vira ,90 ou ,94 e em decimal exato fica ,93: o teste confere primeiro que o caminho em ponto flutuante erra esse valor e depois que o gravado é exatamente ,93 (G01, G09) | test |
| AT-002 | Unwanted | **If** a Receita responder 404 (pagamentos/recolhimentos), 429, situação ERRO ou EXPIRADA, ou o token falhar, **then** the system **shall** registrar a tentativa com o motivo, não alterar nenhum total, tentar de novo na rodada seguinte (o 404, que é consulta ainda não liberada, uma vez por dia), nunca passar de 4 pedidos por consulta em quaisquer 24 horas, por empresa, e nunca pedir mais de 2 tokens por hora por empresa, mesmo com duas coletas rodando ao mesmo tempo (provado com duas sessões reais do banco disputando a reserva ao mesmo tempo: no fim, exatamente 2 tokens na hora e 4 pedidos nas 24 horas); um arquivo gravado pela metade não muda nenhum total | test |
| AT-003 | Ubiquitous | The system **shall** guardar o `client_secret` só no cofre, de modo que o valor de teste `fake-segredo-…` apareça 0 vezes em toda resposta de função chamada pela tela, no log de coleta e no arquivo exportado; e as funções da tela **shall** devolver só as colunas exibidas, sem id do cofre, sem token e sem o conteúdo bruto do arquivo original (S02) | test |
| AT-004 | Unwanted | **If** um usuário sem papel de administrador tentar cadastrar, trocar ou apagar uma credencial, ou pôr/tirar empresa da lista, **then** the system **shall** recusar sem alterar nada; com papel de administrador, a mesma ação **shall** ser aceita, e tirar a empresa da lista **shall** apagar a credencial e o token guardado dela na mesma operação | test |
| AT-005 | Event-driven | **When** a equipe abre o painel de uma empresa e mês, the system **shall** mostrar os cartões iguais à soma dos itens da Receita daquele `pa`, somada no banco (na fixture da amostra: crédito a apropriar R$ 1.950,84, saldo credor R$ 0,00 e débito R$ 1.640,50), a data/hora `geradoEm` do arquivo mais recente, o aviso fixo (texto em Constraints, conferido caractere a caractere contra este DEFINE), "ainda não disponível na Receita" no detalhe de pagamentos/RAD enquanto essas consultas não tiverem dado, e as séries mês a mês e por tipo de documento | test |
| AT-006 | Event-driven | **When** a equipe abre os fornecedores com crédito travado de uma empresa e mês, the system **shall** agrupar o `aApropriar` pelo CNPJ do emitente (da nota no lake; sem nota, o CNPJ contido na chave) e listar nota a nota com o nome do fornecedor vindo do lake, com a soma dos grupos, feita no banco, igual ao travado do mês (R$ 1.950,84 na fixture da amostra) | test |
| AT-007 | Event-driven | **When** uma coleta conclui, the system **shall** montar as 4 listas "a conferir" de G5, considerando em (b) só nota vigente com CBS destacado > 0 e emitida a partir da 1ª coleta da empresa, e, na fixture da amostra, produzir (a) 2 créditos e 59 débitos, (c) 0, (d) 2 créditos e 9 débitos. Numa fixture de controle `fake-`, (b) **shall** trazer exatamente as notas plantadas para aparecer e nenhuma das 4 notas de controle (sem CBS destacado, cancelada, emitida antes da 1ª coleta, de outra empresa); e (c) **shall** trazer a nota com diferença de R$ 0,02 e não trazer a de R$ 0,01 | test |
| AT-008 | State-driven | **While** uma empresa da lista estiver há ≥ 2 dias sem coleta concluída ou com a última tentativa em erro, the system **shall** mostrar o alerta com a empresa e o motivo na Carteira e na lista de rotinas da Central; com coleta concluída há < 2 dias, **shall** não alertar | test |
| AT-009 | Optional feature | **Where** o modo apresentação estiver ligado, the system **shall** recusar o arquivo por fornecedor, na planilha e na versão para imprimir, e anonimizar nomes e CNPJ na tela; com ele desligado, **shall** entregar a planilha e a versão para imprimir com 1 linha por nota do fornecedor, o total igual ao do painel e o rodapé de lei (texto em Constraints, conferido caractere a caractere contra este DEFINE), registrando cada saída na trilha | test |
| AT-010 | Unwanted | **If** o "buscar agora" de uma empresa for pedido < 1 hora depois do anterior, **then** the system **shall** recusar informando o horário em que libera, sem nenhuma chamada à Receita | test |
| AT-011 | Unwanted | **If** qualquer papel tentar alterar ou excluir uma versão de crédito ou débito da Receita já gravada, **then** the system **shall** recusar a alteração e, dentro do prazo de guarda (5 anos contados de 1º de janeiro do ano seguinte ao do período), a exclusão, no próprio banco; passado o prazo, só a rotina anual de descarte apaga, registrando na trilha quantos e quais arquivos saíram; a mudança vinda de um arquivo novo entra como versão nova ligada a esse arquivo, mantendo a anterior intacta, e o painel "como estava" na data do 1º arquivo devolve os totais originais (G01) | test |
| AT-012 | Event-driven | **When** alguém cadastra, troca ou apaga uma credencial, põe ou tira empresa da lista, pede "buscar agora" ou exporta o arquivo por fornecedor, ou quando a coleta lê o segredo do cofre ou a Receita recusa o token, the system **shall** gravar exatamente 1 linha numa trilha com quem, quando (UTC), empresa, antes, depois e motivo, sem o valor do segredo, com motivo e mensagem de erro gravados como campo, numa linha só, mesmo que tragam quebra de linha; e **shall** recusar qualquer inserção, alteração ou exclusão na trilha fora da função que a escreve (G04, G05 enxuta, S17) | test |
| AT-013 | Unwanted | **If** alguém, inclusive a chave do servidor, tentar substituir, alterar ou apagar o arquivo da Receita já guardado, ou gravá-lo com um SHA-256 que não confere com o conteúdo, **then** the system **shall** recusar: o arquivo inteiro é guardado uma vez numa tabela do banco que não aceita alterar nem apagar, o SHA-256 é calculado pelo próprio banco sobre os bytes exatos que chegaram, e cada versão aponta para ele; o arquivo só sai pela rotina de descarte, depois do prazo de guarda (G08) | test |
| AT-014 | Unwanted | **If** uma consulta, lista ou arquivo for pedido para a empresa A, ou um arquivo coletado com a credencial de A trouxer o `ni` de outra empresa, **then** the system **shall** devolver 0 linhas da empresa B (inclusive quando A e B têm o mesmo fornecedor) e recusar gravar o arquivo de `ni` divergente, sem alterar nenhum total (G13) | test |
| AT-015 | Unwanted | **If** uma linha antiga da trilha for alterada por qualquer papel, inclusive o dono do banco, **then** o verificador da cadeia **shall** apontar a primeira linha quebrada: cada linha guarda o SHA-256 do próprio conteúdo somado ao da linha anterior, calculado pelo banco ao gravar (G06, lacre; a âncora externa é da `PLATAFORMA_TRILHA_ANCORADA`) | test |
| AT-016 | Unwanted | **If** uma sessão anônima ou uma sessão logada da equipe falar direto com o banco (Data API, sem passar pelo servidor do sistema), **then** the system **shall** devolver 0 linhas de toda tabela nova desta feature e recusar inserir, alterar ou apagar (RLS ligada, nada concedido a `anon`/`authenticated`) (S01) | test |
| AT-017 | Unwanted | **If** a função de coleta ou uma função `fiscal.*` nova for chamada sem token, com a chave pública (`anon`) ou com token de usuário da equipe, **then** the system **shall** recusar sem executar nada e sem nenhuma chamada à Receita, e a coleta **shall** não devolver cabeçalho de liberação para outra origem (CORS); só o agendador do banco e o servidor do sistema (`service_role`) chamam (S03, S14) | test |
| AT-018 | Unwanted | **If** o texto `' OR 1=1 --` for digitado na busca de fornecedor ou em qualquer filtro da tela, **then** the system **shall** tratá-lo como texto e devolver 0 fornecedores, sem erro de banco, enquanto a busca por um trecho real do nome, na mesma fixture, devolve o fornecedor certo (S05) | test |
| AT-019 | Unwanted | **If** o nome de um fornecedor vindo do XML for `<b>x</b>` ou começar com `=`, `+`, `-` ou `@` (ex.: `=HYPERLINK(...)`), **then** the system **shall** mostrá-lo como texto literal na tela e gravá-lo na planilha de modo que o Excel não o execute como fórmula (S12) | test |
| AT-020 | Unwanted | **If** alguém sem login, ou um usuário da equipe direto no banco, pedir o arquivo original da Receita, **then** the system **shall** negar o acesso: o original não tem endereço público (não há bucket da feature nem link assinado) e nenhuma função da tela devolve o conteúdo bruto (S04) | test |
| AT-021 | Event-driven | **When** a equipe abre a lista nota a nota ou uma lista "a conferir", the system **shall** devolver no máximo 100 linhas por página, com a próxima página continuando da última linha vista (nunca por deslocamento alto), e os totais do mês calculados no banco sobre todas as linhas, nunca pela soma da página; numa fixture com 2.500 notas, a soma das páginas é igual ao total (P08) | test |
| AT-022 | Event-driven | **When** a equipe busca fornecedor por um trecho do nome, the system **shall** procurar só entre os fornecedores da empresa e do mês abertos, apoiada no índice por (empresa, período), sem percorrer participantes de outra empresa ou de outro mês: na fixture, o fornecedor de mesmo nome em outra empresa e em outro mês não aparece, e o plano da função chamada (não da consulta solta) usa o índice (P15) | test |
| AT-023 | Unwanted | **If** um lote da coleta estourar tempo ou memória, **then** the system **shall** parar, registrar em que empresa e lote parou e, na rodada seguinte, retomar dali sem regravar o que já foi gravado, porque cada lote é gravado e confirmado em separado; a coleta grava uma empresa por vez, em lotes de tamanho fixo com pausa entre eles, na janela da madrugada (P17) | test |

Padrões considerados: **While** → AT-008 · **If/Then** → AT-002, AT-004, AT-010, AT-011, AT-013, AT-014, AT-015 ·
**Where** → AT-009. Não é bugfix (sem "shall continue to"). A aparência dos gráficos e das telas não é AT: vai à
revisão de UX (`/sdd-ux-review`). São 23 ATs, mais do que o dobro dos ~10 da regra: os 10 do produto, 5 da revisão
de governança (AT-011 a AT-015), 5 da segurança (AT-016 a AT-020) e 3 do desempenho (AT-021 a AT-023). Cada um prova
uma proteção distinta, e juntá-los esconderia qual proteção falhou. Sinal para o Design: a feature é grande e pode
ser construída em ondas (coleta e banco primeiro, tela depois).

---

## Clarifications

### Session 2026-11-28 — governança

- [x] (governança) Revisão de governança por revisor fresco ([relatório](../reviews/GOVERNANCA_REVIEW_FISCAL_RAD_CREDITOS_CBS.md)), padrão do projeto `sdd/GOVERNANCA_PADRAO.md` (copiado do de 16/11/2026): 7 lacunas, todas decididas pelo Carla:
  - G01: aplicada (AT-001 reescrito, AT-011);
  - G04: aplicada (AT-012);
  - G08: aplicada (AT-013);
  - G09: aplicada (AT-001 reforçado, regra da lista (c));
  - G13: aplicada (AT-014);
  - G05: aplicada enxuta (eventos na trilha do AT-012; cópia fora do banco adiada);
  - G06: aplicada em parte (lacre, AT-015; testemunha externa adiada para a `PLATAFORMA_TRILHA_ANCORADA`).
- [x] (dados) O cofre da credencial é o Supabase Vault; o arquivo original vai para um bucket privado gravar-uma-vez (como o `xml-bronze`), que precisa entrar na cópia de backup (`scripts/plataforma/backup/copia.py`), porque o backup do Supabase não leva arquivos de bucket. **Revisto em 29/11/2026 (Design, nota R1):** a credencial fica cifrada no banco com a chave na função de coleta, e o original vai para uma tabela imutável, sem bucket (o `service_role` apagaria o objeto do bucket); a cópia de backup já leva toda tabela.

### Session 2026-11-28

- [x] (1-escopo) Quem usa a 1ª versão? → só a equipe; o cliente recebe arquivo; integrado em Problem/Users/Out of Scope
- [x] (1-escopo) Quais empresas? → lista escolhida pelo administrador, começando por 1; integrado em G1
- [x] (1-escopo) Prioridade dos 10 objetivos → os 10 são MUST (decisão do Carla); integrado em Goals
- [x] (5-integrações) A API aceita procuração? → sim, medido em 28/11 (`niConsumidor` ≠ `ni`); integrado em Constraints
- [x] (5-integrações) As 4 consultas estão no ar? → créditos e débitos sim; pagamentos e recolhimentos dão 404 em produção (28/11); integrado em G2, AT-002, AT-005
- [x] (2-dados) Formato dos valores → número JSON com casas: ler como decimal exato; campo ausente = 0; integrado em AT-001
- [x] (6-edge cases) Lista (b) sem filtro vira alarme falso → só nota com CBS destacado > 0, vigente, emitida a partir da 1ª coleta; integrado em AT-007
- [x] (6-edge cases) Nota cancelada no lake com débito na Receita → vira lista (d) "a conferir", não erro; integrado em G5/AT-007
- [x] (3-UX) Onde fica a tela → sub-rota de Fiscal › Reforma Tributária, "Créditos CBS"; integrado em Technical Context
- [x] (7-restrições) Texto do aviso fixo → parecer da consultoria fiscal (rt-coordenador, 28/11/2026), aceito pelo Carla com os dois textos e o arquivo "para confirmar com o fornecedor": em 2026 o "a apropriar" é informativo (LC 214, art. 348, §1º — CERTO); se a API do RAD afasta a dispensa do art. 48 é ESTIMADO; revisão obrigatória antes de 01/01/2027; integrado em Constraints (Lei), G4, G7, AT-005, AT-009
- [x] (6-edge cases) Onde aparece o alerta de empresa sem coleta (decisão no Design) → Carteira e Central, sem mexer no vigia; integrar ao vigia da agente semanal fica anotado para quando o agente de rotina for revisto; integrado em G6 e AT-008
- [x] (8-terminologia) "Fornecedor não pagou" × "débito não extinto" → "ainda não consta como extinto na Receita" (extinguir inclui compensação, art. 27); integrado em Constraints e G4

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "bash sdd/tests/FISCAL_RAD_CREDITOS_CBS/gate.sh"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

O `gate.sh` tem 1 bloco por AT (os 23) e um por prova de governança (G01/G04/G08/G09). Cada AT é provado por
`sdd/tests/FISCAL_RAD_CREDITOS_CBS/provas.sh AT-nnn` (Decision 12 do DESIGN), que despacha para casos SQL no banco
local (`rodar_banco.sh`, container `supabase_db_DataLake_Fiscal_NF`, transação desfeita), `deno test --filter` da
`coleta-cbs` e `node --test` do `web/`; as provas G rodam por `rodar_banco.sh G0n`. Os testes executam o código com
fixtures `fake-` dos dois lados e nasceram vermelhos. Baseline medido em 2026-11-29 (build, tarefa 0): os 23 AT ❌
(`provas.sh` inexistente), exit 2 — `sdd/reports/evidence/FISCAL_RAD_CREDITOS_CBS/GATE.antes.log`.
Rodar: `bash sdd/bin/verify-gate.sh sdd/features/DEFINE_FISCAL_RAD_CREDITOS_CBS.md`.

---

## Out of Scope

- Calculadora da Reforma na tela (fatia 2) · gerar DARF do RAD (fatia 3) · login do cliente/portal (fatia 4) ·
  Simples × regime regular (fatia 5) · IBS (sem API do CGIBS).
- Meses anteriores à 1ª coleta (a API não devolve).
- Gráficos "tempo até a nota chegar à Receita" e "crédito por estado do fornecedor".
- Avisos automáticos ao fornecedor/cliente (WhatsApp, e-mail) · projeção para a alíquota de 2027 · precificador.
- Webhook da Receita (rota pública sem assinatura).
- Corrigir a captura das NFC-e que faltam no lake: a conferência **aponta**; consertar a captura é outra feature.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Integração | API `https://api.receitafederal.gov.br/apuracao-cbs/v2`; token OAuth2 `client_credentials` em `/token` (1 h, máx. 2 por hora por credencial); assíncrona (POST → tíquete → `/situacao` → `/download` → URL assinada sem Bearer); arquivo por 48 h; processamento até 4 h | Coleta em passos curtos e retomáveis, com estado no banco e cache de token |
| Integração | Cota: 4 pedidos por consulta, por dia, por credencial; `/situacao` também devolve 429 se chamada em sequência | Espaçar a conferência de situação; tratar 429 como "tentar depois" |
| Integração | Incremental: cada consulta devolve só o que mudou desde a última concluída, limitado a 8 dias; sem histórico anterior | Toda empresa da lista coletada com sucesso a cada ≤ 8 dias (o vigia alerta com 2); o saldo é nosso, reconstruído dos deltas |
| Integração | `ni` veio com 14 dígitos (a doc diz 8); valores como número JSON; zeros omitidos; contradições conhecidas da doc (`dataMaximaPagamento`×`dataVencimento`, CNPJ 8×14 no `/rad`) | Identificadores TEXT; decimal exato; ausente = 0 |
| Segurança | Um `client_secret` por empresa, gerado à mão por procuração; nunca no Git, no navegador, em log ou em exportação | Cofre (Supabase Vault ou equivalente decidido no Design); leitura só pela coleta |
| Plataforma | Sem webhook; agendador `pg_cron` + Edge Function (molde `sync-folha`) | Nenhuma rota pública nova |
| Plataforma | Invariantes do repo: identificadores TEXT; DDL só em `supabase/migrations/` (série única); tela backend-mediada por funções `fiscal.*` `security definer` só `service_role`, com asserção de ACL; nada exposto a `authenticated`; tabela nova no `Plataforma/dados_pessoais/mapa.toml` e na classificação do backup | O Design segue o padrão do `web/` |
| Lei | **Aviso fixo** no topo do painel (parecer da consultoria fiscal, 28/11/2026): "Em 2026 a CBS está em teste: quem cumpre as obrigações acessórias não recolhe a CBS, e a apuração da Receita é só informativa (LC 214, art. 348, §1º; Decreto 12.955, art. 464, §1º). Por isso o crédito aparece "a apropriar" (travado): neste ano isso não é perda nem gera imposto a pagar, e o fornecedor também está dispensado de recolher. A partir de quando o crédito passará a depender de o fornecedor quitar a CBS (LC 214, arts. 47 e 48) ainda não está definido em norma (conferido em 28/11/2026); fale com o escritório antes de cobrar o fornecedor ou pagar a CBS dele pelo DARF de adquirente (RAD)." | O AT-005 confere que o texto aparece |
| Lei | **Rodapé do arquivo por fornecedor**: "Ano de teste da CBS: em 2026 o fornecedor que cumpre as obrigações acessórias está dispensado de recolher, e o "a apropriar" não é perda (LC 214, art. 348, §1º); antes de cobrar ou pagar a CBS dele, fale com o escritório." | O AT-009 confere que o rodapé sai no arquivo |
| Lei | **Vocabulário**: a tela e o arquivo dizem "débito do fornecedor sobre esta nota ainda não consta como extinto na Receita", nunca "o fornecedor não pagou" (extinguir inclui compensação, imputada por ordem cronológica — LC 214, art. 27) | Rótulos do G4/G7 |
| Lei | **Validade dos textos**: o aviso e o rodapé valem para 2026 e têm de ser revistos pela consultoria fiscal **antes de 01/01/2027** (2ª quinzena de dezembro/2026), ou antes, se sair ato conjunto RFB/CGIBS de implantação no DOU ou se `/recolhimentos` sair do 404. Os textos ficam num lugar só (uma constante), com a data de conferência | O Design põe o texto num ponto único; a release de 2027 depende da revisão |
| Dados | Guarda de 5 anos (prescrição); credencial de empresa que sai da lista é apagada do cofre | Política de retenção no Design |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `supabase/functions/<coleta-cbs>/` (coleta) · `supabase/migrations/NNNN_*.sql` (tabelas, funções `fiscal.*`, `pg_cron`) · `web/src/app/(app)/fiscal/reforma-tributaria/creditos-cbs/` (tela, sub-rota) | Moldes: `sync-folha` (coleta agendada), `reforma-tributaria/` (tela, contexto de empresa/mês, exportação), `_lib/apresentacao/` (modo apresentação) |
| **KB Domains** | nenhum | `sdd/kb/` ainda não existe (as apostilas estão sendo migradas de `.claude/kb/` em outra frente). Consultar, pelo nome atual: `rt-creditos-nao-cumulatividade`, `rt-split-payment`, `front-nextjs-supabase`, `deno-edge-functions`, `postgres-supabase`, `modelagem-*`, `design-system-renome`; e criar a apostila da API (`rfb-apuracao-cbs`) a partir da [pesquisa.md](../../Fiscal/Reforma_Tributaria/RAD/pesquisa.md). **Reconferir este campo no Design**, depois da migração |
| **IaC Impact** | Modify existing | Job novo no `pg_cron`; segredos no Vault; Edge Function nova; nenhuma infra nova |
| **LLM Prompts** | false | Nenhum prompt em runtime: código puro contra a API da Receita e o banco (0 sinais fortes, 0 fracos) |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Governança** | GOVERNANCA_REVIEW_FISCAL_RAD_CREDITOS_CBS.md · 7 aplicadas · 0 recusadas · 0 adiadas | 2026-11-28 · G05 e G06 aplicadas em parte (a metade adiada está em Riscos aceitos do relatório) |
| **Segurança** | 8 aplicados (S01, S02, S03, S04, S05, S12, S14, S17) · 0 recusados · 0 adiados | 2026-11-28 · já cobertos: S06 (AT-014), S07 (AT-010 + cota), S08 e S09 (login da equipe existente), S10 (AT-003); S13 e S15 ficam na conferência antes de publicar do `web/` |
| **Desempenho** | volume ~1 milhão/ano (resposta "não sei": caso seguro de 159 empresas × ~280 notas/mês × 2–3 versões) · 3 aplicadas (P08, P15, P17) · 0 recusadas · 0 adiadas · fichas para o Design: P01, P02, P03, P04, P05, P06, P12, P13 | 2026-11-28 |
| **Investigação** | N.A. — feature nova: não altera um comportamento que já existe (a etapa nasceu no pacote depois deste Define) | 2026-11-30, na release |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O arquivo real tem o formato da documentação | Mapeamento refeito | [x] 28/11/2026, amostra real (com as diferenças registradas em Constraints) |
| A-002 | A procuração serve para gerar a credencial | Exigiria o e-CNPJ de cada cliente | [x] 28/11/2026 (`niConsumidor` ≠ `ni`) |
| A-003 | Pagamentos e recolhimentos passarão a responder no mesmo caminho | A coleta precisaria de novo endereço | [ ] reconferir a cada coleta (o AT-002 trata o 404) |
| A-004 | 2 dias de alerta deixam folga suficiente até os 8 dias do incremental | Perda de mudanças intermediárias | [ ] confirmar no 1º mês de operação |
| A-005 | O CBS destacado no XML é o mesmo valor que a Receita apura | Lista (c) com alarme falso | [x] 217 notas iguais ao centavo na amostra |
| A-006 | O parecer da consultoria fiscal vale até 31/12/2026 (apostilas com `confianca: media`, sem visto de contador com CRC) | Aviso errado em 2027 | [ ] revisão na 2ª quinzena de dezembro/2026; visto de contador recomendado antes de o arquivo ir ao cliente |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Medido na amostra real |
| Users | 3 | Equipe, administrador, cliente indireto |
| Goals | 3 | 10 MUST com números |
| Success | 3 | Totais ao centavo e contagens da fixture |
| Scope | 3 | Fora de escopo explícito; textos de lei fixados com validade |
| **Total** | **15/15** | |

---

## Open Questions

None — ready for UX Review (depois da Governança, Segurança e Desempenho deste Define).

---


## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_FISCAL_RAD_CREDITOS_CBS.md`
