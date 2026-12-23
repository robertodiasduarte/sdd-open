# Avaliação: a sdd-seguranca contra uma varredura Daybreak

Data: 2026-12-23 · sdd-seguranca v1.9.0 · motor 1.0.0 (régua r1)

Um scanner externo (OpenAI Daybreak, Defense Factory, varredura de repositório na nuvem) achou 14 falhas num projeto
real (WordPress + Supabase, cerca de 1.800 migrations e 40 mil arquivos). Uma triagem manual no código e no catálogo do
banco publicado confirmou 12 delas. Este anexo registra só o que a sdd-seguranca teria visto e o que falta a ela.
Não cita arquivo, linha nem dado do projeto avaliado.

## As 14 classes

| # | Classe da falha | Ficha que cobriria hoje |
|---|---|---|
| 1 | Função de servidor pública (verify_jwt=false) que usa chave privada de um serviço externo e ingere dado sem conferir quem chama | nenhuma |
| 2 | Política `FOR SELECT TO authenticated USING (true)` numa tabela com coluna paga: qualquer login lê tudo e contorna o filtro feito na função de servidor | S01 (a frase proíbe `true`) |
| 3 | Proxy do servidor que chama a função com a chave de serviço e repassa o id de usuário vindo do corpo do pedido anônimo | S06 (o `at` fala de id na URL) |
| 4 | Campo do pedido que desliga a proteção (`bypass_cooldown`) aceito de qualquer um, mais worker da fila sem autenticação | S07 (só à mão) |
| 5 | Senha inicial derivada de dado pessoal (primeiro nome mais 4 dígitos de um documento ou telefone), com a troca exigida só na tela | nenhuma (S10 trata de guardar senha) |
| 6 | Função de servidor pública que chama IA paga e regrava conteúdo, com `force` vindo do corpo | nenhuma |
| 7 | Segredo dos jobs agendados escrito literal em dezenas de migrations (cabeçalho de net.http_post), válido em produção | S11 |
| 8 | Workers de fila publicados sem conferir o segredo: qualquer um multiplica o ritmo de envio e de gasto | nenhuma |
| 9 | Função de servidor administrativa (agenda de reuniões) pública | nenhuma |
| 10 | Funções SECURITY DEFINER com parâmetro de usuário, executáveis por authenticated, sem conferir auth.uid() | S03 |
| 11 | Cota conferida antes e reservada depois da chamada paga: cliques simultâneos pagam o provedor várias vezes | S07, S20 |
| 12 | Limite de tentativas de login só por identificador: qualquer um tranca a conta da vítima | S07 (a frase já exige "por usuário e por endereço") |
| 13 | Cron público que avança estado e dispara mensagem | nenhuma |
| 14 | View criada sem security_invoker num arquivo de migration com versão fora de ordem (recriada se o banco for montado do zero) | S01/S03 |

## O que a skill viu

Rodada no mesmo commit, só leitura:

- `seguranca-varredura.sh --base HEAD`: 1.510 avisos (S12 1.103, S03 212, S16 84, S11 58, S01 23, S02 20, S14 8, S04 2).
  Nenhum dos 14 com sinal útil.
- `seguranca-motor.sh` (estudo): nota 0,0.
  - Camada 1: 432 "chave no histórico". A classe 7 apareceu em 2 de dezenas de arquivos (gitleaks generic-api-key),
    sem dizer que estava viva.
  - Camada 2: 1.566 de 1.799 migrations não aplicaram (o projeto não monta do zero). A classe 2 ficou de fora.
- Linter de segurança do Supabase (produção): sem lint de política `true`; a classe 10 aparece entre 136 avisos de
  definer executável.

**Saldo: 0 de 14 com sinal útil; 2 enterrados em ruído.**

## O que a skill não viu, e por quê

1. Falta ficha para "função de servidor pública sem conferir quem chama": sozinha, explica 6 das 14 (1, 4, 6, 8, 9, 13).
2. Regra escrita que a máquina não lê. A frase do S01 proíbe `true`, mas a `regra:rls` só confere se a RLS está
   ligada. A frase do S07 exige limite por endereço, mas ele é só à mão.
3. O motor fica cego quando as migrations não montam do zero, e o relatório não diz quais checagens perdeu.
4. A expressão do S11 só conhece chave com formato de fornecedor; segredo da casa, hexadecimal, em cabeçalho SQL passa.
5. Ruído sem linha de base: milhares de avisos e centenas de "chaves no histórico" sem agrupar nem separar a viva.
6. Falha de lógica (3, 11) não tem padrão de texto: é terreno de revisor semântico.

## Propostas

| # | Mudança | Tipo | Cobre |
|---|---|---|---|
| P1 | Ficha S25 "Função de servidor pública sem conferir quem chama", `regra:edge-publica`: `verify_jwt = false` no `supabase/config.toml` sem chamada de autenticação no `index.ts` e nos imports locais (nomes no slot `security.auth_helpers`); dispensa com motivo | determinística | 1, 4, 6, 8, 9, 13 |
| P2 | `regra:segredo-literal-sql` (S11, bloqueia): cabeçalho Authorization, *secret* ou apikey com valor literal de 24+ caracteres em net.http_post ou cron.schedule, fora de vault.decrypted_secrets e current_setting | determinística | 7 |
| P3 | `regra:rls` também acusa `USING (true)` e `WITH CHECK (true)` para anon, authenticated e public, com dispensa por política | determinística | 2 |
| P4 | Motor: `--esquema <dump só de estrutura>` monta a camada 2 do esquema publicado; abaixo de 50% de migrations aplicadas, o relatório lista as checagens cegas; lints `view_sem_invoker` e `definer_param_usuario_sem_auth_uid` | determinística | 2, 10, 14 |
| P5 | Linha de base (impressão digital por achado) na varredura e no motor; gitleaks agrupado por segredo, separando "na árvore" de "só no histórico" | determinística | torna 7 e 10 visíveis |
| P6 | `regra:definer` reconhece REVOKE de migration posterior e prioriza parâmetro de usuário sem auth.uid() | determinística | 10 |
| P7 | S07 com padrão de campo que desliga proteção (`bypass/skip/ignore/force` + `cooldown/limit/quota/rate/hash`); `evitar` com "reserve antes da chamada paga" e "por identificador e por endereço"; slot `security.llm_ponto_unico` acusa chamada direta a provedor de IA fora dele | heurística | 4, 6, 11 (parte) |
| P8 | Ficha S26 "Senha inicial previsível ou padrão" | heurística + Define | 5 |
| P9 | S06 cobre id de usuário no corpo de pedido repassado com chave de serviço | heurística + Define | 3 |
| P10 | Revisão semântica no checklist: S06, S07 e S20 por revisor de outro fornecedor sobre os arquivos da frente; scanner externo recomendado a cada trimestre | IA | 3, 11, 12 |
| P11 | As 14 classes viram casos de avaliação sintéticos em `evals/cases.json` | teste | todas |

Cobertura esperada: com P1 a P6, 10 de 14; com P7 a P9, 13; a classe 11 (corrida) e a 12 (dimensão de endereço) ficam
com o revisor semântico e o Define.
