# BRAINSTORM: Chave secreta barrada no commit e antes de publicar

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SECRETA_NO_COMMIT (F60.1) |
| **Date** | 2026-12-16 |
| **Author** | brainstorm-agent |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** ficha `sdd/frentes/F60.md`, decisão DEC-1 (`sdd/decisoes/F60.md`) e anexos em `sdd/anexos/F60/`.
Do CyberStrike (AGPL) só entram ideias, nunca código ou texto.

**Context Gathered** (medido em 2026-12-16 com chaves falsas, num repositório temporário, sobre a base `50a1ca7a`):

| Chave falsa | Alarme de commit (`pre-commit.sh`) | `segredos.py` |
|---|---|---|
| `sb_secret_` solta no código | passa | passa |
| `sb_secret_` em `SUPABASE_SECRET_KEY` | passa | barra (regra de atribuição) |
| `service_role` (JWT) solta no código | passa | passa |
| `service_role` em `SUPABASE_SERVICE_ROLE_KEY` | passa | barra |
| `anon` solta ou em `VITE_SUPABASE_ANON_KEY` | passa | passa |
| `sb_publishable_` solta | passa | passa |
| `sb_publishable_` em variável `…API_KEY` | passa | barra por engano |

- **Correção da avaliação de 16/12:** a coluna `segredos.py` acima vale para o modo iniciante da `sdd-release`. O modo
  completo (0a, item 10) roda a varredura padrão, sem `--segredos`. Nela passam também a `sb_secret_` em variável e a
  chave que entrou num commit e saiu em outro (ensaio com chave AWS falsa: padrão NADA ACHADO, `--segredos` BLOQUEADO).
- Projeto recém-criado pelo `init`: os hooks ficam ligados, mas o alarme da `sdd-higiene-dado` não
  (`sdd.higieneDado` vazio). Sem gitleaks, um `.ts` com chave AWS e `sb_secret_` falsas entrou no commit sem aviso.
- A F57 (trava de segredo nos logs de evidência) pede no dispatcher a mesma recusa, sem gitleaks: há sobreposição.
- As linhas do Diagnóstico da ficha conferem. A correção: a `sb_secret_` só passa na publicação quando o nome da
  variável não a denuncia.
- Terceira verificação, fora da ficha: o H3 do dispatcher (`sdd/hooks/pre-commit`), com o gitleaks instalado e o projeto
  sem configuração dele, barrou o JWT `anon` e deixou passar a `sb_secret_` em `.json`.
- `sdd/bin/seguranca-app.sh` (app publicado) já lê a expressão S11 do catálogo.

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | O alarme recusa ou só avisa? | Recusa (pedido de abertura do Roberto, 16/12: "barradas no commit") | mesmo comportamento do CPF |
| 2 | Onde roda a conferência do que vai ao ar? | ASSUMIDO pela evidência: onde já existe, lendo o mesmo catálogo | nenhuma conferência nova |
| 3 | Quais chaves além das duas do Supabase? | As que o motor de segurança já conhece (Roberto, 16/12) | lista de `VALOR_SECRETO` em `sdd/bin/seguranca-motor.py`: OpenAI, Anthropic, OpenRouter, Stripe, GitHub, AWS e chave privada |
| 4 | Como liberar uma chave falsa barrada no commit? | Comentário na linha, `sdd-seguranca: aceito S11 — <motivo>` (Roberto, 16/12) | o alarme lê a mesma dispensa do `segredos.py`; a mensagem diz que chave real nunca se libera e que o agente precisa do OK da pessoa |
| 5 | Até onde vai o roteiro de troca? | Roteiro geral (revogar, trocar, publicar, conferir que a antiga parou) com as duas chaves do Supabase detalhadas (Roberto, 16/12) | mora no `INCIDENTE.md` da sdd-seguranca ou ao lado dele (Design decide); os outros serviços ficam com a F68 |

---

## Perfil de risco

Confirmado pelo Roberto em 16/12.

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | ninguém vê o valor da chave (tela, conversa, relatório): só arquivo, linha, tipo e máscara |
| Quem pode mudar? | só a pessoa libera uma linha ou pula o alarme; o agente precisa do OK dela. É regra escrita, não trava: toda liberação sai na lista da verificação antes de publicar |
| Quanto alguém pode pedir? | não se aplica: roda local, sem rede e sem chamada paga; não testa se a chave funciona |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Chaves falsas | geradas em tempo de execução pelo teste; nenhuma literal no repositório | 14 | secretas e públicas, soltas e em variável |

Ensaio de 16/12 (Mac, `grep -E` e `awk`, sem Python): uma expressão única em ERE barrou 8 de 8 das que devem ser
barradas (`sb_secret_`, `service_role`, Anthropic, OpenRouter, `gho_`, `rk_live_`) e deixou passar `anon` e `sb_publishable_`.
Ela trocou a exigência de um dígito no `sk-` (lookahead, que o ERE não tem) por nada: o Design precisa repor essa
exigência para não barrar nome de classe CSS. Falta provar em Git Bash e Linux (mawk).

O gitleaks com `sdd/bin/seguranca-motor/gitleaks.toml` deixou passar a `anon` e barrou `sb_secret_` e `service_role`.

---

## Approaches Explored

### Approach A: cópia conferida dentro do alarme ⭐ Recommended
A expressão mora na ficha S11 do catálogo; o `pre-commit.sh` e o `segredos.py` levam cópia, e um teste reprova se
divergirem. **Prós:** só bash, git, grep e awk. **Contras:** mais de uma cópia do texto.

### Approach B: o alarme chama o `segredos.py`
**Prós:** um verificador só. **Contras:** exige Python; sem ele, a chave passa no commit.

### Approach C: exigir o gitleaks
**Prós:** reconhece mais serviços. **Contras:** instalação a mais; sem ele, nenhuma proteção.

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | Roberto, 2026-12-16 |
| **Reasoning** | protege quem não tem Python nem gitleaks; o `segredos.py` já usa o modelo de cópia com teste |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Chaves do Google (`AIza`) e do Slack | a do Google muitas vezes é pública e barraria commit correto; o motor não as conhece | Yes |
| Passo a passo de troca para OpenAI, Anthropic, OpenRouter, Stripe, GitHub e AWS | já previsto na F68 (contas e chaves essenciais); envelhece com os painéis | Yes, na F68 |
| Ler a pasta de build (`dist`) antes de publicar | fica fora do git; a chave que só aparece ali é pega pela conferência do app publicado, com a mesma lista | Yes |
| Apagar chave do histórico do git | decisão da pessoa; trocar a chave é o que resolve | Yes |
| Testar se uma chave funciona | exigiria usá-la, com rede | No |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1: commit, publicação, chaves públicas, dispensa e limite do alarme | ✅ | "sim" (Roberto, 16/12) | No |
| Bloco 2: roteiro, pacote gerado, fora de escopo e prova | ✅ | "sim" (Roberto, 16/12) | No |

---

## Avaliação antes do Design (2026-12-16)

| # | Achado | Tratamento |
|---|--------|------------|
| 1 | O alarme vem desligado no `init`: quem só instala o SDD Open não ganha a proteção no commit | entra (Roberto, 16/12): a busca por chave roda em todo projeto com os hooks do SDD Open; CPF, CNPJ e planilha seguem opcionais |
| 2 | A publicação completa não lê os commits da frente nem a regra de atribuição | entra: a `sdd-release` passa a rodar também `--segredos` (AT-002) |
| 3 | Alarme já copiado em `.git/hooks` continua na versão antiga | entra: o `alarme.sh verificar` diz que a cópia está velha e como atualizar (AT-007) |
| 4 | JSON não aceita comentário: a dispensa na linha não tem onde ser escrita | limite registrado; a mensagem orienta a usar valor de exemplo ou variável |
| 5 | Os 3 alinhamentos do `service_role` no JWT | conferido: 12 de 12 casos reconhecidos, 0 de 12 `anon` |
| 6 | Chaves de demonstração do Supabase local podem ter forma de chave real | a conferir no Design; até lá, são barradas e liberadas pela dispensa |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
Uma chave secreta colada no código (a `sb_secret_` do Supabase, por exemplo) entra no commit sem aviso e, solta no
código, passa também pela verificação antes de publicar; a chave pública às vezes é barrada por engano.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno que publica app feito com IA | a chave vai para o histórico do git sem ele saber |
| Quem já vazou uma chave | não sabe que apagar o arquivo não basta, nem como conferir que a antiga parou |

### Success Criteria (Draft)
- [ ] `sb_secret_` e `service_role` falsas, soltas ou em variável, barradas no commit e no `segredos.py`
- [ ] as chaves de `VALOR_SECRETO` do motor barradas nos dois
- [ ] `anon` e `sb_publishable_` passam nos dois, inclusive em variável `…API_KEY`, com e sem gitleaks
- [ ] a dispensa na linha vale no alarme, no H3/gitleaks e no `segredos.py`
- [ ] o valor da chave nunca sai na tela
- [ ] expressão do alarme, do `segredos.py` e do catálogo iguais, conferidas por teste
- [ ] CPF, CNPJ, `.env`, certificado e planilha continuam recusados

### Constraints Identified
- bash 3.2, Git Bash e mawk; o alarme não usa Python nem rede
- o alarme copiado para `.git/hooks` roda sozinho, sem achar o catálogo
- nenhuma chave com forma real gravada no repositório; nenhum código ou texto do CyberStrike (AGPL)

### Out of Scope (Confirmed)
- itens da tabela Features Removed

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5, mais o perfil de risco |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 5 |
| Validations Completed | 2 |

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_CHAVE_SECRETA_NO_COMMIT.md`
