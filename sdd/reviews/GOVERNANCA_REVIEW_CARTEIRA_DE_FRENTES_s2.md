# GOVERNANÇA: CARTEIRA_DE_FRENTES_s2

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| CARTEIRA_DE_FRENTES_s2 | 2026-12-12 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = enquanto o repositório existir (histórico do git, tags e anexos das Releases) | /Users/robertoduarte/rdd-worktrees/sdd-open-f53-carteira-de-frentes/sdd/features/DEFINE_CARTEIRA_DE_FRENTES_s2.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir.

**Gatilhos encontrados:** dinheiro/valor — a conta da frente que esta fatia estende mede horas e reais (custo de manter, valor da hora) e recebe o teto no veredito (linhas 25, 77, 79; AT-005, AT-007, AT-010) · dado pessoal — a tese responde "o problema e para quem", texto livre do aluno que pode trazer nome de cliente (linhas 4, 64; AT-001, AT-008; gatilho de segurança dado-de-terceiros, linha 136)

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 18 N.A. · 2 na 2ª camada

## Lacunas

Nenhuma lacuna: nenhum item do mínimo inegociável (G01–G10) se aplica a esta fatia, que não grava lançamento, não
tem banco de dados e não muda a aritmética da conta.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A fatia não grava lançamento contábil: grava a tese (`sdd/TESE.md`) e chaves opcionais da conta da frente, num repositório git, sem banco. |
| G02 — Partidas dobradas no banco | Sem lançamento com débito e crédito; o teto age sobre um veredito categórico, não sobre partidas. |
| G03 — Fechamento de período | Sem competência nem período contábil; a fila de frentes não tem fechamento. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; a decisão do aluno e o motivo ficam na conta e no commit (AT-003, AT-007), fora do escopo deste item. |
| G05 — Log forense de segurança | Porte atingido (uso = clientes também), mas a fatia não lê dado sensível, não usa certificado e não cria exportação nova; o quadro publicado não leva o texto da tese (AT-009). |
| G06 — Prova de que o log não foi editado | Sem trilha de auditoria de negócio a proteger nesta fatia (G04 N.A.). |
| G07 — Segregação de funções | Sem aprovação nem alçada: o aluno inclui e decide a própria frente. |
| G08 — Documento-fonte imutável | Sem lançamento apontando para documento de origem. |
| G09 — Aritmética exata | O teto troca só o veredito (fazer agora e fatiar ⇒ estacionar), sem cálculo novo de valor; a aritmética da conta é a da fatia 1 e fica como está (AT-010). |
| G10 — Importação idempotente | Sem importação de extrato ou nota; o `incluir --tese` recusado com a tese já gravada (AT-003) não é importação. |
| G12 — Conciliação com totais de controle | Sem lote nem total de controle a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Sem banco nesta fatia; a tese e a conta vivem no repositório git e no remoto dele. |
| G16 — Certificado digital e segredos | A tese não guarda senha, chave nem certificado (Segurança, S10 não se aplica, linha 138). |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não, e o alerta do agente não grava, classifica nem sugere lançamento; quem decide o caminho é o aluno (AT-007). |
| G18 — Registro da decisão da IA | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G19 — Taxa de correção | N.A. por porte: sem IA que grave, classifique ou sugira lançamento. |
| G20 — Responsabilidade técnica | N.A. por porte: sem IA que grave, classifique ou sugira lançamento, e sem fechamento de período. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta fatia. O teto é uma regra nova sobre o veredito e a fórmula continua `formula: 1` (linha 128): a conta guarda o trecho e o porquê, mas não marca qual versão da regra do teto a decidiu; se o teto mudar, uma conta antiga recalculada pode não reproduzir o veredito. O próprio DEFINE remete a versão à fatia 3. |
| G14 — Retenção × proteção de dados | Não obrigatório nesta fatia. A resposta "para quem" da tese é texto livre gravado no histórico do git, que pelo padrão do projeto se guarda enquanto o repositório existir; o AT-008 orienta a responder com o tipo de cliente, mas não há regra para o pedido de eliminação de um nome que entre assim mesmo. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: 0 lacunas; G11 e G14 ficam na 2ª camada (G11 vai com a fatia 3, que guarda as entradas e a versão; G14: o AT-008 pede o tipo de cliente, não nomes) — Define, 2026-12-12 |

## Aplicado no DEFINE

Nada a aplicar: 0 lacunas (Define, 2026-12-12).

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
