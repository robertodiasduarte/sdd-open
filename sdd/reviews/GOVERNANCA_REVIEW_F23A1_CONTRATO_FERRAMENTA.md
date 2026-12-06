# GOVERNANÇA: F23A1_CONTRATO_FERRAMENTA

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F23A1_CONTRATO_FERRAMENTA | 2026-12-06 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f23a-ia-confiavel/sdd/features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** fechamento de período / lançamento, pelo sentido — a IA do app que chama uma ferramenta que "fechava o mês" quando só pediram para ver o balancete, e o exemplo ilustrativo de ferramenta irreversível "fechar o mês, com a alternativa de ver" (linhas 29-30, 64; o contrato de reversibilidade das linhas 3-5, 48-49, AT-003) · dado pessoal, pelo sentido — a IA que gravou "telefone não cadastrado" no campo do número, e o exemplo ilustrativo de argumento validado (telefone) (linhas 30, 64; AT-004). A feature em si só muda texto do método e o `design-lint.py`, sem banco (Technical Context, linha 159); mas o que ela define é o contrato que o app do aluno usa para cada ferramenta que a IA chama — inclusive ferramenta que fecha período. Nenhum gatilho de dinheiro, saldo, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 1 lacunas · 19 N.A. · 0 na 2ª camada

## Lacunas

### G17 — IA sugere, humano confirma · severidade alta

**O que muda no app:** o bloco `#### Ferramenta N:` ganha o campo **Confirmação humana** (quem confirma e como, antes da execução), obrigatório quando `Reversível?` = `não`, e o `design-lint.py` recusa a ferramenta irreversível que não o traz — a IA pode propor "fechar o mês", mas só uma pessoa identificada executa.

**Por quê:** o contrato do DEFINE trata a ferramenta irreversível só dizendo que ela é irreversível e apontando a alternativa só de leitura (linhas 48-49, AT-003). Isso ajuda o modelo a escolher certo, mas não impede que ele escolha errado e execute: no próprio caso de origem (linha 29), o modelo chamou a ferramenta que fechava o mês sem ninguém confirmar. O DEFINE registra que a S20 da `sdd-seguranca` pede confirmação humana por agente e que o `NEEDS_APPROVAL` do loop-builder vale só para `Tipo=loop` (linha 31; INVESTIGACAO I-13, I-14): um prompt `one-shot` que chama uma ferramenta irreversível fica sem nenhuma exigência de aceite humano por ferramenta — e o Goal SHOULD (linha 53) só aponta a S20 para a linha, sem trazer a exigência para dentro do contrato que o lint confere. Num app contábil, fechar competência, estornar, gravar no razão ou enviar uma obrigação pela IA sem aceite de uma pessoa é exatamente o que o perito não consegue atribuir a ninguém daqui a cinco anos. A lição 4 que o DEFINE cita (só o código segura a ação errada) vale aqui do mesmo jeito: a confirmação tem de estar no contrato que o Build implementa e testa, não só no prompt. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o bloco de uma linha `Tipo=ferramenta` tem `Reversível?` = `não` e o campo `Confirmação humana` falta, está vazio, entre chaves ou só com traço, **then** the system (`design-lint.py`) **shall** recusar o DESIGN, sair 1 e nomear a ferramenta e o campo; e a `sdd-build` **shall** exigir, para essa ferramenta, um teste do caso recusado em que a chamada feita pela IA sem a confirmação da pessoa **não executa** o efeito.

**Como provar:** `prova_manual` adaptado (do `gate negativo` da Tabela A — "Gravação pela IA direto no razão falha"): 1) num DESIGN de fixture, declare a ferramenta `fechar_mes` com `Reversível?` = `não`, `Alternativa só leitura` = `ver_balancete` e sem `Confirmação humana`; rode o `design-lint.py`: sai 1 nomeando `fechar_mes` e `Confirmação humana`; 2) preencha `Confirmação humana` (ex.: "o usuário identificado aceita na tela antes de executar"): sai 0 (controle — sem ele, um lint que recusa toda ferramenta irreversível passaria no passo 1); 3) com `Reversível?` = `sim` e sem o campo: sai 0 (o campo só é exigido na irreversível; nenhum DESIGN antigo muda, AT-006); 4) confira no texto da `sdd-build` (nos dois modos) a frase que exige o teste "chamada da IA sem confirmação não executa o efeito", com mutante que tira a frase (AT-007). O catálogo não traz `prova_script` para G17 (G11 a G20 se provam pelo roteiro) e a frente não tem banco; com o Verify Gate por comando do DEFINE (`unittest`), a prova equivalente é um caso a mais na classe nova de `tests/test_design_lint.py` com os passos 1 a 3, baseline vermelho e um mutante que tira a checagem do campo e tem de derrubar o caso pelo nome.

**Decisão:** pendente

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento; muda texto do método e um lint sem banco (linha 159). |
| G02 — Partidas dobradas no banco | Sem lançamento, débito nem crédito; a frente não tem banco. |
| G03 — Fechamento de período | A feature não tem competência a travar; "fechar o mês" é só exemplo ilustrativo de ferramenta irreversível (linha 64), e o que dele cabe ao contrato da ferramenta está na lacuna G17. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; quem e quando de cada mudança do método fica no histórico do git. |
| G05 — Log forense de segurança | O Open não tem login nem lê dado sensível de cliente; a feature não cria acesso nem exportação. |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil na feature. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Nenhum valor monetário lido, calculado ou mostrado; o lint só confere campos de texto. |
| G10 — Importação idempotente | Sem importação de extrato ou nota. |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A feature não guarda dado pessoal: o telefone é exemplo ilustrativo de argumento validado, marcado como tal e sob a restrição de nada do privado no repositório público (linhas 64, 148). |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; o pacote é o repositório git. |
| G16 — Certificado digital e segredos | Sem certificado nem chave; a feature não lida com credencial. |
| G18 — Registro da decisão da IA | A feature não tem IA que grave lançamento nem sugestão a aceitar; o registro de cada chamada aceita (modelo, versão do prompt, quem aceitou) é da governança do DEFINE do app do aluno, que roda esta mesma revisão; o contrato da ferramenta não guarda decisão. |
| G19 — Taxa de correção | Medir quanto o humano corrige a IA é medição; a fatia de medir é a S2 (`F23A2_CONFERIR_E_MEDIR`, Out of Scope linha 131), e esta feature não tem IA em uso para medir. |
| G20 — Responsabilidade técnica | A feature não fecha período; o responsável técnico no fechamento é exigência do app do aluno que fecha período, conferida na governança do DEFINE dele. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | — |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | pendente — decide o Define |

## Aplicado no DEFINE

pendente — decide o Define

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
