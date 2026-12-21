# DEFINE: Extensão do Chrome para emitir NFS-e e enviar o movimento contábil

> O cliente emite a NFS-e e manda o movimento do mês pela extensão; o escritório recebe tudo separado por cliente e
> por mês, vê no painel o que chegou e o que falta, classifica o extrato pelo plano de contas e agenda as cobranças.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | EXTENSAO_NFSE_MOVIMENTO |
| **Date** | 2026-12-07 |
| **Author** | Ana Souza e Bruno Lima, com o Claude Code |
| **Status** | Needs Clarification (falta a revisão de governança, passo 11) |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A equipe do escritório perde horas todo mês cobrando documentos e procurando anexos, porque as notas emitidas e o
movimento contábil chegam por WhatsApp e e-mail, misturados e sem dizer de que cliente e de que mês são. O cliente,
por sua vez, emite a nota num lugar e precisa lembrar de mandá-la por outro.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Cliente do escritório | Dono ou financeiro da empresa; emite notas e junta os documentos do mês | Emitir num lugar, mandar por outro e ainda ser cobrado pelo que já mandou |
| Equipe do escritório | Recebe, confere e lança o movimento | Cobrar, procurar e separar arquivos antes de conseguir conferir |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Cada arquivo enviado pela extensão cai na pasta do cliente, do mês e do tipo certos. |
| **MUST** | Nada em dobro: o mesmo arquivo não é guardado duas vezes. |
| **MUST** | Cada cliente só enxerga o que é dele. |
| **MUST** | O painel mostra, por cliente e por mês, o que chegou e o que falta. |
| **MUST** | A nota emitida fica registrada, com o PDF e o XML na pasta do cliente. |
| **SHOULD** | A extensão preenche o Emissor Nacional com o cadastro do cliente (se a tela não deixar, o cliente emite à mão e envia pelo botão "Enviar documentos"). |
| **COULD** | A equipe marca cada documento como conferido ou recusado, com o motivo. |
| **MUST** | (v2) O extrato OFX vira lançamentos classificados pelo plano de contas do escritório, sem repetir. |
| **SHOULD** | (v2) O painel mostra, por cliente e de todos, receitas, compras, despesas e impostos do mês. |
| **SHOULD** | (v2) A equipe agenda a data de cobrar de novo o que falta, e vê o que vence hoje e o que atrasou. |
| **COULD** | (v2) Os lançamentos saem para baixar num layout modelo; a reforma tributária aparece como simulação nas notas. |

**Como ler a prioridade:** **MUST** = obrigatório (sem isso a solução não serve) · **SHOULD** = importante (faz falta, mas dá para contornar) · **COULD** = desejável (só se der tempo).

---

## Success Criteria

- [ ] 100% dos arquivos de teste (no mínimo 10, de 2 clientes e 5 tipos) caem na pasta certa.
- [ ] 0 cópias quando o mesmo arquivo é enviado 2 vezes.
- [ ] 0 documentos de outro cliente visíveis nos testes de acesso cruzado.
- [ ] O cliente envia um arquivo em até 4 cliques depois do login.
- [ ] O painel mostra o "o que falta" de 2 clientes de teste exatamente igual à lista esperada.
- [ ] (v2) 100% dos movimentos de um OFX de teste viram lançamentos; 0 repetidos ao ler o mesmo extrato 2 vezes.
- [ ] (v2) O arquivo para baixar tem só os lançamentos classificados e diz quantos faltam.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o cliente envia um arquivo pela extensão, com o tipo e o mês escolhidos, the system **shall** guardar o arquivo em `cliente/AAAA-MM/tipo/` e registrar cliente, mês, tipo, nome, tamanho, impressão digital (SHA-256), data e quem enviou. | test |
| AT-002 | Unwanted | **If** o mesmo arquivo (mesma impressão digital) já foi enviado por aquele cliente, **then** the system **shall** não guardar outra cópia e mostrar "Este arquivo já chegou em <data>". | test |
| AT-003 | Unwanted | **If** um cliente tenta ler, baixar ou gravar documento de outro cliente, inclusive trocando o id na chamada, **then** the system **shall** recusar e não devolver nenhum dado. | test negativo |
| AT-004 | Unwanted | **If** o arquivo tem mais de 20 MB ou um formato fora da lista (PDF, XML, OFX, JPG, PNG), **then** the extension **shall** recusar antes de enviar e dizer o motivo. | test |
| AT-005 | Event-driven | **When** o cliente conclui a emissão de uma NFS-e pela extensão, the system **shall** registrar a nota (número, data, tomador, valor) e guardar o PDF e o XML em `cliente/AAAA-MM/nota-servico/`, no mês da data de emissão. | test |
| AT-006 | Optional feature | **Where** o modo de teste está ligado na configuração da extensão, the system **shall** marcar cada nota como "TESTE, sem valor fiscal" e não enviar nada a emissor real. | test |
| AT-007 | Event-driven | **When** a equipe abre o painel num mês, the system **shall** mostrar, por cliente, os documentos que chegaram e os que faltam pela lista de documentos esperados daquele cliente. | test |
| AT-008 | State-driven | **While** o cliente não está logado ou a sessão expirou, the extension **shall** mostrar só a tela de login e não enviar nenhum arquivo. | test |
| AT-009 | Event-driven | **When** a equipe marca um documento como conferido, the system **shall** registrar quem marcou e quando, e recusar qualquer pedido do cliente para apagar esse documento. | test |
| AT-010 | Unwanted | **If** a tela do emissor não tem um dos campos esperados, **then** the extension **shall** não preencher nada e avisar "O emissor mudou de tela: preencha à mão e envie a nota pelo botão Enviar documentos". | test |
| AT-011 | Ubiquitous | The extension **shall** não guardar certificado digital, senha do emissor nem a chave secreta do Supabase. | smoke |
| AT-012 | Event-driven | **When** a equipe lê um extrato OFX do cliente, the system **shall** criar um lançamento por movimento, com data, histórico, valor, sentido e o id do banco. | test |
| AT-013 | Unwanted | **If** nenhuma regra do escritório casa com o histórico (palavra inteira e mesmo sentido), **then** the system **shall** deixar o lançamento "a classificar", sem chutar conta. | test |
| AT-014 | Event-driven | **When** a equipe baixa os lançamentos do mês, the system **shall** gerar o arquivo no layout modelo (data;conta_debito;conta_credito;valor;historico), só com os classificados, e dizer quantos ficaram de fora. | test |
| AT-015 | Event-driven | **When** a equipe abre o mês, the system **shall** mostrar os totais de receitas, compras, despesas e impostos pagos, por cliente e de todos, e as despesas por conta. | test |
| AT-016 | Optional feature | **Where** a simulação da reforma está ligada, the system **shall** calcular CBS 0,9% e IBS 0,1% sobre as notas de serviço emitidas no mês e mostrar a fonte da regra. | test |
| AT-017 | State-driven | **While** uma cobrança agendada não foi feita, the system **shall** mostrá-la como "hoje", "atrasada" ou "agendada", conforme a data. | test |
| AT-018 | Unwanted | **If** um cliente tenta ler ou gravar plano de contas, regras, lançamentos ou cobranças, **then** the system **shall** recusar. | test negativo |
| AT-019 | Unwanted | **If** o mesmo extrato é lido de novo, **then** the system **shall** não repetir nenhum lançamento. | test |
| AT-020 | Event-driven | **When** a equipe agenda uma cobrança, the system **shall** guardar o cliente, o mês, a data, a observação e quem agendou, e deixar marcar como feita. | test |
| AT-021 | Event-driven | **When** a equipe escolhe uma empresa no seletor do painel, the system **shall** mostrar só os dados dessa empresa em todas as partes do painel (cartões, dinheiro, reforma, agenda e quadro). | test |

---

## Clarifications

### Session 2026-12-07

- [x] (escopo v2) O que mais entra no painel? → agenda de cobrança, plano de contas modelo com regras, lançamentos do OFX classificados e para baixar, totais do mês e a reforma como simulação (Ana, 07/12, 23h); integrado em AT-012 a AT-020.
- [x] (fonte) Qual regra da reforma usar? → ano de teste 2026, CBS 0,9% e IBS 0,1%, compensados com PIS/Cofins (Receita Federal, curso CFC/RFB, módulo 1, maio/2026); integrado em AT-016.

- [x] (escopo) A emissão do MVP é real ou de teste? → de teste, com selo; integrado em AT-006.
- [x] (dados) Qual o tamanho máximo de arquivo? → 20 MB; integrado em AT-004.
- [x] (dados) Qual mês vale para o documento? → o que o cliente escolhe, com o mês anterior como padrão; a nota vale pelo mês da emissão; integrado em AT-001 e AT-005.
- [x] (segurança) Como o cliente entra? → com e-mail e senha criados pelo escritório (convite); integrado em Segurança.
- [x] (erro silencioso) E se o emissor mudar a tela? → não preenche nada e avisa; integrado em AT-010.

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "npm run test:aceite"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

O `test:aceite` roda um teste para cada AT acima, com os dados fictícios da aula.

Rodar localmente: `sdd/bin/verify-gate.sh sdd/features/DEFINE_EXTENSAO_NFSE_MOVIMENTO.md`

---

## Out of Scope

- Ler o conteúdo dos arquivos com IA. Na v2, só o extrato em **OFX** vira lançamento; extrato em PDF continua só arquivo.
- Mandar a cobrança sozinho por WhatsApp ou e-mail (a agenda é para a equipe lembrar).
- Ligar a nota ao pagamento no extrato (conciliação, RAD).
- Emitir pela API da NFS-e com o certificado do cliente.
- Emissores próprios das prefeituras: a solução usa só o Emissor Nacional da NFS-e.
- Publicar a extensão na Chrome Web Store (no piloto, a instalação é pelo modo do desenvolvedor).
- Aplicativo de celular.
- Vários escritórios no mesmo sistema.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Supabase no plano grátis: o projeto pausa depois de 7 dias sem uso e tem 1 GB para arquivos | No piloto, abrir o painel ao menos uma vez por semana; acompanhar o espaço usado |
| Technical | Extensão no padrão atual do Chrome (Manifest V3) | O Design segue as regras desse padrão |
| Security | O certificado digital do cliente nunca entra na extensão nem no banco | A emissão acontece no emissor, com o acesso do próprio cliente |
| Resource | Sem custo além dos planos grátis; na aula, só dados fictícios | Nenhum dado de cliente real nos testes |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `extensao/`, `painel/` e `supabase/`, num repositório novo | três partes pequenas, uma pasta cada |
| **KB Domains** | nenhum | o projeto é novo e não tem `sdd/kb/`; a base do projeto é o brainstorm e este define |
| **IaC Impact** | New resources | um projeto no Supabase (banco, login e arquivos num espaço privado "movimento") e um projeto na Vercel (painel) |
| **LLM Prompts** | false | sem IA no MVP |
| **CONTEXTO de domínio** | nenhum (projeto novo) | não há código anterior |
| **Investigação** | N.A. — projeto novo, não altera nada que já existe | |
| **Governança** | pendente | a feature trata nota fiscal e dado pessoal (CPF de tomador pessoa física): rodar o passo 11 (`/sdd-governanca`) antes do Design |
| **Segurança** | 6 aplicados (S01, S04, S06, S07, S08, S11) · 0 recusados · 0 adiados | 2026-12-07 |
| **Desempenho** | volume 3000/ano · 3 aplicadas (P01, P03, P08) · 0 recusadas · 0 adiadas · fichas para o Design: P01, P03, P08 | 2026-12-07 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O cliente usa o Chrome no computador | Seria preciso outra forma de envio (página na web) | [ ] |
| A-002 | O Emissor Nacional da NFS-e deixa a extensão preencher os campos da página | O botão "Emitir" vira só "abrir o emissor", e a nota segue pelo "Enviar documentos" | [ ] |
| A-003 | Um piloto de um escritório cabe no plano grátis do Supabase | Seria preciso o plano pago | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | dor clara e de quem é |
| Users | 3 | cliente e equipe, cada um com a sua parte |
| Goals | 3 | MUST, SHOULD e COULD separados |
| Success | 3 | todos com número |
| Scope | 2 | falta a revisão de governança |
| **Total** | **14/15** | |

---

## Open Questions

- **Tamanho do define:** são 21 testes de aceite, acima dos ~10 que o SDD recomenda por define. Ficou assim de propósito, para a aula mostrar a solução numa frente só. Num projeto de verdade, separe em duas frentes: a extensão (AT-001 a AT-011) e o painel de controle (AT-012 a AT-021).
- Rodar a revisão de governança (passo 11) antes do Design. Até lá, o Verify Gate devolve 5 (clarificar).

---


## Next Step

**Ready for:** `/sdd-governanca DEFINE_EXTENSAO_NFSE_MOVIMENTO.md` e depois `/sdd-design DEFINE_EXTENSAO_NFSE_MOVIMENTO.md`
