# GOVERNANÇA: SEGURANCA_PLATAFORMA

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SEGURANCA_PLATAFORMA | 2026-12-13 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f63-seguranca-plataforma/sdd/features/DEFINE_SEGURANCA_PLATAFORMA.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal, pelo sentido — e-mails e IPs lidos da conta da Vercel ou da Cloudflare, que a skill tem de mascarar na saída ou sair 1 sem gravar nada (AT-005, linha 71) · dado pessoal — e-mails, IPs, ids e nomes da conta real da RDD que não podem entrar no repositório público, com a higiene das fixtures e a lista privada fora do repositório (Goal MUST da linha 43; Success Criteria, linhas 56-57; AT-006, linha 72; Constraint, linha 148; Decidi sozinho, linha 95) · credencial de terceiro ligada ao tema — o token da Cloudflare do dono, que nunca aparece na saída (linha 44, AT-005; Segurança, linhas 105-106). Nenhum gatilho de dinheiro, saldo, lançamento, nota fiscal, tributo ou folha: "valor" no DEFINE é sempre o valor de uma variável ou de um segredo (linhas 44, 71), e o "plano do GitHub" (linha 48, AT-010) é uma ressalva de texto no catálogo, não dinheiro que a feature trate.

**Cobertura:** 20 itens: 0 já cobertos · 0 lacunas · 19 N.A. · 1 na 2ª camada

## Lacunas

Nenhuma. O tema achado é dado pessoal e credencial lidos de uma conta de plataforma, sem banco, sem lançamento e sem valor monetário; o item do catálogo que toca na credencial (G16) é da segunda camada e, não coberto por inteiro, fica na 2ª camada (recomendado), não como lacuna. Sem lacuna, não há `prova_manual` nem `prova_script` a adaptar; o Verify Gate do DEFINE é por comando (`unittest`), mas a frente não tem banco (Technical Context, linha 169) e os `prova_script` do catálogo são SQL de Postgres.

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento; o que ela grava é o relatório da skill sobre a configuração da conta, só de leitura (AT-004, AT-005). |
| G02 — Partidas dobradas no banco | Sem lançamento nem débito e crédito; a frente não tem banco (Technical Context, linha 169). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil nem dado da conta: a skill só lê, por lista fechada de comandos e rotas GET (AT-004), e recusa token com escrita (AT-005). |
| G05 — Log forense de segurança | O Open não tem login nem servidor: a skill roda na máquina do dono, que lê a própria conta (Segurança, linha 109); o valor de variável, o token, o IP e o e-mail não chegam à saída (AT-005), e não há exportação de dado sensível a registrar. |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear; o relatório anterior usado pelo `--anterior` é comparação de configuração, não trilha. |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil. O análogo do processo — o gabarito fictício conferido pelo Roberto antes do Build — já é uma parada do DEFINE (linhas 88 e 198). |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem. |
| G09 — Aritmética exata | Sem valor monetário: os números da skill são nota, cobertura e pontos de segurança (AT-002, AT-003), não dinheiro. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; a ficha só lê o último relatório da skill, sem gravar (AT-007, AT-008). |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal ou de cálculo de valor; a validade do relatório (`refazer_ate`) já faz a ficha dizer "vencida" (AT-007). |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G14 — Retenção × proteção de dados | A feature não guarda dado pessoal: o e-mail e o IP lidos da conta são mascarados na saída ou a skill sai 1 sem gravar nada (AT-005), as fixtures só têm dado fictício por regra (AT-006), e a lista dos nomes reais fica fora do repositório (linha 95). Não há registro com dado pessoal sob guarda a eliminar. |
| G15 — Backup com restauração testada | Sem base de dados do sistema a restaurar; perdido o relatório, a skill mede de novo a pedido. |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; o DEFINE não tem IA que grave, classifique ou sugira lançamento (LLM Prompts = false, linha 164). |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O AT-005 cobre a metade "fora da saída" com recusa provada (token, valor de variável, IP e e-mail mascarados ou saída 1 sem gravar; token com escrita, inativo ou cego à zona ⇒ saída 4). Fica sem requisito: o DEFINE não diz por onde o token chega à skill nem onde ele mora (variável de ambiente, arquivo, argumento — por argumento, fica no histórico do shell); a "isca de token inventada e marcada" (Segurança, linha 106) não está na regra do AT-006, que reprova host, IP, e-mail e id de time fora do fictício, mas não um texto com forma de token real numa fixture ou num teste; e o uso do token não fica registrado em lugar nenhum além do próprio relatório. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| G16 (2ª camada): registro do uso do token | Roberto (pipeline delegado ao define-agent) | 2026-12-13 | a skill não guarda nada do token, por princípio; o relatório já diz dono e validade do token conferido |

## Aplicado no DEFINE

- G16 (2ª camada): o token chega só por `SEGURANCA_CF_TOKEN`, nunca por argumento → AT-005.
- G16 (2ª camada): string com formato de token reprova a higiene, salvo a isca marcada como inventada → AT-006.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
