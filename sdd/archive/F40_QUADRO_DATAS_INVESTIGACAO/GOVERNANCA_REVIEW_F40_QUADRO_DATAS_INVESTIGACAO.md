# GOVERNANÇA: F40_QUADRO_DATAS_INVESTIGACAO

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F40_QUADRO_DATAS_INVESTIGACAO | 2026-12-03 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f40-quadro-datas/sdd/features/DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal de terceiros — aviso previsto em Goals (linha 47) e AT-009 (linha 73); risco de informação indevida no texto livre reconhecido em Segurança (linhas 96–97). A triagem prossegue por esse risco, mesmo sem escrituração, valores monetários ou tratamento intencional de dado pessoal nesta feature.

**Cobertura:** 20 itens: 1 já cobertos · 0 lacunas · 19 N.A. · 0 na 2ª camada

## Lacunas

Nenhuma lacuna do catálogo identificada nesta feature. O aviso de privacidade do AT-009 não é uma garantia de bloqueio de dado pessoal no arquivo: o AT-003 restringe o JSON, enquanto o original continua no repositório. Essa distinção foi considerada na aplicabilidade dos itens abaixo; não se presume que o arquivo livre seja saneado pelo gravador.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G10 — Importação idempotente | AT-004 (linha 68): incluir investigação já existente na padrão é recusado com código 2, sem commit; AT-005 (linha 69): repetir a gravação retorna 10. A identidade nesta ingestão documental é o caminho único `sdd/investigacoes/<ID>.md`; os testes exigem recusa da inclusão duplicada e reconhecimento da repetição, sem criar outro documento para a mesma frente. Não há importação de transações nem banco nesta feature. |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Não há lançamento contábil gravado; o arquivo de investigação é documentação de uma frente, cuja atualização pelo gravador é prevista em Goals e AT-005. |
| G02 — Partidas dobradas no banco | Não há débito, crédito ou escrituração; as novas informações são datas e um documento de investigação (Goals, linhas 40–45). |
| G03 — Fechamento de período | A conclusão da frente em AT-002 é estado do planejamento do produto, sem competência contábil, lançamento ou reabertura de período. |
| G04 — Trilha de auditoria do negócio | As ações desta feature mudam documentação da fila, sem mudança de dado contábil; o histórico git não é apresentado como trilha contábil (AT-004 a AT-006). |
| G05 — Log forense de segurança | O porte de equipe é atingido, mas a feature não oferece autenticação, consulta ou exportação de cadastro sensível nem uso de certificado; o JSON só expõe datas (AT-003), e o texto é documentação destinada ao repositório público com aviso para excluir dado pessoal (AT-009), não um serviço de leitura de dado sensível. |
| G06 — Prova de que o log não foi editado | Não há log forense ou trilha de negócio contábil introduzidos nesta feature; a derivação de datas de commits não constitui uma exigência de integridade desse tipo de log (AT-001 a AT-003). |
| G07 — Segregação de funções | Não há lançamento, alçada ou aprovação financeira; o protocolo de OK do gravador autoriza alterações de documentação (Goals, linha 45). |
| G08 — Documento-fonte imutável | A investigação é pesquisa inicial da frente, não documento-fonte vinculado a lançamento; sua troca posterior é expressa nas Clarifications (linha 85), sem relação de escrituração. |
| G09 — Aritmética exata | Não há valores monetários, cálculos de tributos, arredondamento ou rateio; as novas chaves trazem datas ou `null` (AT-001 a AT-003). |
| G11 — Regra com vigência e memória de cálculo | Não há regra fiscal nem cálculo financeiro com competência a reproduzir; as regras de data derivam do histórico git (AT-001 a AT-003). |
| G12 — Conciliação com totais de controle | Não há lote de transações, saldo ou fechamento com diferença financeira a conciliar; as contagens de commits são verificações da gravação documental (Success Criteria, linha 56). |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; os IDs de frente não identificam empresas de clientes, e a plataforma está fora do escopo (linha 124). |
| G14 — Retenção × proteção de dados | Não há registro contábil sujeito a guarda legal ou pedido de eliminação que concorra com essa guarda; o padrão estabelece memória pública do produto enquanto o repositório existir, e AT-009 orienta não incluir dado pessoal de terceiros. O risco de inclusão acidental não cria, por si, uma obrigação de conservar esse dado. |
| G15 — Backup com restauração testada | Não há fechamento contábil ou armazenamento operacional novo a restaurar; esta entrega acrescenta um documento ao repositório e deriva datas dele (Goals, linhas 40–45). |
| G16 — Certificado digital e segredos | A feature não recebe, guarda ou usa certificado A1 ou chave secreta; a entrada é texto de investigação, sem integração de credenciais definida (AT-004 e AT-005). |
| G17 — IA sugere, humano confirma | N.A. por porte: ia_grava_sozinha = não; não há IA que grave, classifique ou sugira lançamento, e LLM Prompts = false no contexto técnico (linha 147). |
| G18 — Registro da decisão da IA | N.A. por porte: ia_grava_sozinha = não; a pergunta da skill é sobre anexar uma investigação, sem decisão de IA sobre lançamento (AT-009). |
| G19 — Taxa de correção | N.A. por porte: ia_grava_sozinha = não; não há sugestão de lançamento por IA aceita ou corrigida para medir. |
| G20 — Responsabilidade técnica | N.A. por porte: ia_grava_sozinha = não; não há fechamento contábil nem lançamento por IA; o responsável do produto consta no padrão do projeto. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | Nenhum item aplicável ficou para a 2ª camada nesta feature. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | pendente — decide o Define |

## Aplicado no DEFINE

pendente — decide o Define

| Lacuna | AT novo | AT reescrito (antes → depois) | Clarity Score antes → depois |
|---|---|---|---|
| — | pendente — decide o Define | pendente — decide o Define | 14/15 → 14/15 (sem alteração no DEFINE) |

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
