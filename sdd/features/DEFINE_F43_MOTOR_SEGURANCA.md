# DEFINE: F43_MOTOR_SEGURANCA

> Motor de nota de segurança do app (0 a 10), rodado por quem constrói no próprio projeto: histórico do git,
> dependências e código do navegador (camada 1) e o banco montado das migrations (camada 2), com cobertura por camada e
> um resumo num contrato fechado que qualquer consumidor pode ler.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F43_MOTOR_SEGURANCA |
| **Date** | 2026-12-04 |
| **Author** | build-agent (frente F43, a partir do Design aprovado do consumidor) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Quem constrói um app com o SDD Open não tem um número que diga o quanto o app protege o dado de cliente: a varredura
da publicação olha o diff, não o histórico inteiro do git; ninguém monta o banco a partir das migrations para ver o
estado real das regras por linha; e "não testado" se confunde com "sem problema".

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem constrói com o SDD Open | Profissional construindo o app do escritório, iniciante em código | Não sabe o quanto o app está protegido nem o que corrigir primeiro |
| Consumidor do resumo | Um processo que precisa de uma nota comparável e reprodutível (CI, avaliação externa) | Não tem um formato fechado, sem texto livre, que não carregue o detalhe nem o segredo |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `sdd/bin/seguranca-motor.sh` grava `RELATORIO.md` (detalhe) e `resumo.json` (contrato `rdd.seguranca.resumo/1`) sem chamar serviço nenhum |
| **MUST** | Camada 1: segredo no histórico inteiro do git, segredo em código que vai ao navegador, `.env` no repositório ou fora do `.gitignore`, dependência com falha conhecida |
| **MUST** | Camada 2: catálogo de um banco **montado** das migrations por um papel sem superusuário (nunca o texto delas) |
| **MUST** | Nota determinística pela régua `r1` em código; o que não foi testado baixa o teto e nunca vira "sem problema" |
| **MUST** | Contexto `actions-oidc`: as exceções do repositório auditado não valem e são contadas |
| **SHOULD** | Laboratório gerado por script com as falhas plantadas e a versão corrigida, usado pelos testes |
| **COULD** | "O que corrigir primeiro" com a nota recalculada e "nota antes · agora" |

---

## Success Criteria

- [ ] Laboratório: as 9 falhas plantadas achadas com a severidade do catálogo; a versão corrigida com 0 achado e nota 10,0.
- [ ] Um checkout real com segredo conhecido no histórico: a camada 1 acha ≥ 1 `segredo_no_historico` crítico.
- [ ] O mesmo commit rodado 2 vezes dá `resumo.json` idêntico fora de `gerado_em`.
- [ ] 0 ocorrência do valor de 5 formatos de chave plantados em qualquer arquivo de saída e no terminal.
- [ ] 0 pedido de rede a domínio proibido, medido por proxy local de registro.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** quem constrói roda `sdd/bin/seguranca-motor.sh` na raiz do projeto, the system **shall** gravar `sdd/reports/seguranca/RELATORIO.md` e `sdd/reports/seguranca/resumo.json` no contrato `rdd.seguranca.resumo/1` (versão da régua, versão do motor, repositório, commit, ramo, `app_url` do slot `security.app_url`, `gerado_em`, `contexto` `local` ou `actions-oidc`, nota, teto, cobertura por camada, contagem por severidade, achados só com chave/camada/severidade/contagem, exceções desconsideradas e os SHA-256 das evidências), sair 0 sem crítico nem alto, 1 com crítico ou alto, 3 sem nenhuma camada testada e 64 em erro de uso, e fazer 0 pedido de rede a domínio proibido (medido por proxy local de registro, com a leitura do código só como 2ª barreira). Casos: `grava_relatorio_e_resumo`, `contrato_campos_exatos`, `app_url_do_slot`, `exit_0_sem_grave`, `exit_1_com_critico`, `exit_3_sem_camada`, `exit_64_uso`, `zero_rede_rdd` | test |
| AT-002 | Unwanted | **If** uma ferramenta da camada (gitleaks, osv-scanner, banco montado) estiver ausente, falhar ou estourar o tempo, **then** the system **shall** marcar a camada `nao_testada` ou `parcial` com o motivo e o comando que resolve, aplicar o teto da régua e nunca registrar a camada como `concluida`. Casos: `gitleaks_ausente_nao_testada`, `osv_ausente_parcial`, `banco_falha_nao_testada`, `tempo_estourado_parcial`, `nunca_concluida_sem_rodar` | test |
| AT-003 | Event-driven | **When** a camada 1 roda, the system **shall** achar: segredo num commit antigo já removido da versão atual (crítico), chave secreta em `NEXT_PUBLIC_*`/`VITE_*` ou em arquivo que vai ao navegador (crítico), `.env` versionado ou fora do `.gitignore` (alto) e dependência com falha conhecida crítica ou alta com correção (alta), sem gravar o valor do segredo em nenhum arquivo de saída nem no terminal. Casos: `segredo_no_historico_removido`, `next_public_secret`, `chave_em_arquivo_cliente`, `env_versionado`, `env_fora_gitignore`, `dependencia_vulneravel`, `valor_nunca_gravado`, `incidente_rdd_achado` (o histórico de um checkout real com segredo conhecido, em `SDD_MOTOR_AMOSTRA_RDD`) | test |
| AT-004 | Event-driven | **When** a camada 2 roda, the system **shall** montar o banco a partir das migrations, aplicadas por um papel sem superusuário (nenhum comando do sistema operacional executado por migration, nem por `COPY … TO PROGRAM` nem por meta-comando do psql), e ler o **catálogo**: tabela de `public` sem RLS (crítico), política com `true` para `anon`/`authenticated` (crítico), `grant` de escrita a `anon` (alto), função `security definer` sem `search_path` fixo (alto); e, para uma política aberta criada e desfeita por migrations posteriores, the system **shall** registrar 0 achado. Casos: `tabela_sem_rls`, `politica_true_anon`, `grant_escrita_anon`, `definer_sem_search_path`, `politica_desfeita_zero_achado`, `le_catalogo_nao_texto`, `migration_sem_superusuario` | test |
| AT-005 | Ubiquitous | The system **shall** calcular a nota só pela régua em código: 10,0 menos os descontos por severidade, com crítico ⇒ nota ≤ 2,0, alto ⇒ nota ≤ 5,0, camada essencial `nao_testada` (ou `nao_se_aplica`) ⇒ teto −2,5 e `parcial` ⇒ teto −1,0, nota `null` (`sem_nota`, motivo `nada_testado`) com as 2 camadas essenciais sem teste, com 1 casa decimal; o mesmo commit com as mesmas ferramentas **shall** dar o mesmo resumo fora de `gerado_em`. Casos: `sem_achado_dez`, `critico_ate_dois`, `alto_ate_cinco`, `teto_nao_testada`, `teto_parcial`, `sem_nota_nada_testado`, `arredonda_uma_casa`, `mesmo_commit_mesmo_resumo` | test |
| AT-011 | Unwanted | **If** o repositório auditado trouxer arquivo ou marcação de exceção de qualquer ferramenta da camada (`.gitleaksignore`, `.gitleaks.toml`/`gitleaks.toml` com allowlist, `osv-scanner.toml` com vulnerabilidade ignorada, comentário `gitleaks:allow`) e o motor rodar no contexto `actions-oidc`, **then** the system **shall** ignorar essa exceção, usar só a configuração do próprio motor, registrar o achado com a severidade do catálogo, contar em `resumo.json` quantas exceções foram desconsideradas e dar a mesma nota da rodada sem os arquivos de exceção; no contexto `local`, as exceções valem e o relatório avisa quantas a rodada oficial vai ignorar. Casos: `gitleaksignore_ignorado`, `allowlist_toml_ignorada`, `osv_toml_ignorado`, `comentario_allow_ignorado`, `conta_excecoes`, `mesma_nota_sem_excecoes`, `local_respeita_excecoes` | test |

Os IDs seguem os do Design que originou a frente (AT-006 a AT-010 e AT-012 a AT-013 são do consumidor do resumo, fora
do SDD Open). If–Then: AT-002 (ferramenta que falha) e AT-011 (exceção de quem é avaliado). While: N.A. — o motor não
tem estado entre rodadas além do relatório anterior, que só muda o texto "nota antes · agora". Where: o contexto
(`local` · `actions-oidc`) é flag, coberto pelo AT-011.

---

## Clarifications

### Session 2026-12-04

- [x] (escopo) O motor conhece o consumidor do resumo? → não: o motor só grava arquivos e não cita serviço, domínio nem
  programa de quem consome; o envio é de quem consome (R1). Integrado em Goals e AT-001.
- [x] (integrações) Como montar o banco sem Docker? → Postgres puro (initdb e pg_ctl de quem roda) com um stub do
  Supabase do próprio motor; migrations só pelo papel `migrador`, sem superusuário, uma transação cada, pelo protocolo do
  Postgres (o psql interpretaria meta-comando vindo do arquivo). Integrado no AT-004.
- [x] (dados) Régua da nota → `r1` em décimos inteiros: crítico 3,0, alto 1,5, médio 0,5, baixo 0,1 por achado (contagem
  limitada a 3), teto por cobertura, cap 2,0 com crítico e 5,0 com alto. Integrado no AT-005.
- [x] (edge cases) Projeto sem `supabase/migrations` → camada 2 `nao_se_aplica`, que conta como `nao_testada` no teto e
  no `sem_nota` (apagar a pasta não sobe a nota). Integrado no AT-005.
- [x] (terminologia) "Camada essencial" → as camadas 1 e 2.

### Segurança

- [x] (segurança) gatilhos: banco
- [x] (segurança) O motor executa migrations de terceiro: aplicado → AT-004 (`migration_sem_superusuario`).
- [x] (segurança) O motor lê segredos do histórico: aplicado → AT-003 (`valor_nunca_gravado`, 5 formatos de chave).

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "python3 -B -m unittest -v tests.test_seguranca_motor"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

O caso `incidente_rdd_achado` precisa de `SDD_MOTOR_AMOSTRA_RDD` (um checkout com segredo conhecido no histórico) e do
gitleaks de verdade; sem a variável ele é pulado, e quem exige o caso por nome (o gate do consumidor) conta o pulo como
não passou. Os casos da camada 2 precisam do Postgres (initdb e pg_ctl) de quem roda.

Rodar localmente: `sdd/bin/verify-gate.sh sdd/features/DEFINE_F43_MOTOR_SEGURANCA.md`

---

## Out of Scope

- Envio do resumo a qualquer serviço (é de quem consome; o motor só grava arquivos).
- Camada com login (matriz de acesso entre usuários), rotas e riscos de IA — frentes seguintes.
- `supabase start` com Docker (fica como melhoria se o `parcial` por extensão ausente for frequente).
- Limpar o histórico do git do projeto auditado.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 + Python 3.9 stdlib, como o resto de `sdd/bin` | Núcleo em `seguranca-motor.py`, wrapper em `.sh`; nenhum pacote a instalar |
| Technical | O motor não executa nada do projeto com privilégio | Migrations por papel sem superusuário, sem psql |
| Technical | Nenhum valor de segredo sai do motor | gitleaks com `--redact`; `Secret` e `Match` descartados antes de qualquer escrita |
| Resource | Nada pago; ferramentas abertas | gitleaks, osv-scanner, Postgres |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/seguranca-motor.sh`, `sdd/bin/seguranca-motor.py`, `sdd/bin/seguranca-motor/` (stub, catálogo, configurações), `tests/`, skill `sdd-seguranca` | Mesmo lugar dos outros scripts de segurança do pacote |
| **KB Domains** | nenhum | Sem base de conhecimento de domínio no pacote |
| **IaC Impact** | None | Só arquivos do pacote |
| **LLM Prompts** | false | Nota e achados por regra em código |
| **CONTEXTO de domínio** | nenhum (frente nova, sem código anterior que ela altere) | |
| **Investigação** | N.A. — motor novo; nenhum comportamento existente muda | |
| **Governança** | N.A. — ferramenta local de conferência; não trata dinheiro, tributo, folha nem dado pessoal (o e-mail de autor que o gitleaks devolve é descartado antes de qualquer escrita) | 2026-12-04 |
| **Segurança** | 2 aplicados (execução de migration de terceiro → AT-004; valor de segredo → AT-003) · 0 recusados · 0 adiados | 2026-12-04 |
| **Desempenho** | N.A. — o banco é temporário e apagado ao fim de cada rodada | 2026-12-04 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Um Postgres puro com o stub monta o banco do laboratório em segundos | Camada 2 lenta ou `nao_testada` | [x] 2026-12-04: laboratório com 7 migrations, camada 2 em 0,9 s (motor inteiro 1,5 s; macOS, Postgres 16, 8 núcleos) |
| A-002 | gitleaks 8.x com `--redact` não escreve o valor no relatório JSON | Precisa de limpeza extra | [x] 2026-12-04: gitleaks 8.30.1 grava `Secret` e `Match` como `REDACTED`; o motor descarta os dois de qualquer jeito |
| A-003 | O histórico de um repositório grande cabe nos 300 s do gitleaks | Camada 1 `nao_testada` por tempo | [x] 2026-12-04, com folga curta: 9.585 commits em 2 min 47 s num Mac de 8 núcleos (teto 300 s); num runner do Actions com menos núcleos pode estourar e a camada 1 sai `nao_testada` com o motivo |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Três lacunas nomeadas |
| Users | 3 | Quem constrói e quem consome |
| Goals | 3 | MUST/SHOULD/COULD |
| Success | 3 | 5 critérios com número |
| Scope | 2 | O tempo do gitleaks em repositório grande fica medido no Build |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design (o Design da frente é o do consumidor, Decisions 1 a 5).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-04 | build-agent | Versão inicial (AT-001 a AT-005 e AT-011 do Design de origem, como requisito do SDD Open) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DEFINE_F43_MOTOR_SEGURANCA.md`
