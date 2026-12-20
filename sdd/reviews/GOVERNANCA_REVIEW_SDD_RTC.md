# GOVERNANÇA: SDD_RTC

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_RTC | 2026-12-20 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_SDD_RTC.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo — a feature publica as bases da reforma tributária do consumo, 96 regras de lei que o aluno contador vai citar no sistema dele (linhas 3, 21, 32; conteúdo tributário fora de escopo na linha 119) · nota fiscal — a base `rtc-documentos-fiscais` e o alcance por documento {nfe, nfce, nfse, cte, bpe} (linha 40, AT-003) · dado pessoal / CPF / CNPJ — a cópia vem de um repositório privado e não pode levar CPF ou CNPJ válido (linha 54, AT-005, Constraints linha 130)

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 18 N.A. · 0 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** toda família do `alcance.json` que não é `todos` (em `regimes` ou em `documentos`) traz o motivo da restrição — o trecho do texto da própria família que limita o alcance —, e a conferência do alcance reprova a família restrita sem motivo; quem e quando ficam no histórico do git do `alcance.json`.

**Por quê:** o alcance é a única decisão de interpretação tributária desta fatia: restringir uma família tira as regras dela do funil do aluno de outro regime ou de outro documento. O DEFINE mesmo diz que o erro de exclusão "esconde a regra" (Clarifications, linha 87) e só admite restringir "quando o próprio texto da família limita" — mas nenhum AT exige registrar qual texto limitou, nem prova que uma restrição sem esse registro é recusada; o AT-003 confere só as listas fechadas, e o AT-004 só a família ausente, duplicada ou com valor fora da lista. Daqui a cinco anos, diante de um perito, a pergunta é "por que o funil não mostrou esta regra ao contribuinte do Simples?", e o git responde quem e quando, mas não o porquê. A tabela nasce `PENDENTE DE REVISÃO` (AT-006), e o revisor contador também precisa do motivo de cada restrição para conferir a interpretação em vez de refazê-la. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** uma família do `alcance.json` traz `regimes` ou `documentos` diferente de `todos` sem um `motivo` não vazio que cite o trecho do texto da família que limita o alcance, **then** the system **shall** reprovar na conferência do alcance, citando a base e a família (fixture negativa).

**Como provar:** `prova_manual` adaptado: 1) abra o `alcance.json` de cada base; 2) para cada família com `regimes` ou `documentos` diferente de `todos`, confira o `motivo` com o trecho do texto da família que limita o alcance; 3) numa cópia de teste, apague o `motivo` de uma família restrita e rode a conferência do alcance; 4) a conferência reprova citando a base e a família; 5) `git log -- sdd/kb/rtc-*/alcance.json` mostra quem mudou cada restrição e quando. O `prova_script` do catálogo é SQL contra a tabela de trilha e não se adapta: o DEFINE não tem banco de dados (Technical Context linha 141: só arquivos de texto); a metade negativa (passos 3 e 4) cabe como fixture em `tests/test_f87_rtc_bases.py`, que o `cmd` do Verify Gate já roda, ao lado das fixtures do AT-004.

**Decisão:** aplicar · **Quem:** Claude, sob a autorização do Roberto Dias Duarte (2026-12-20) para seguir as recomendações · **Quando:** 2026-12-20T10:20Z · **Motivo:** —

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G11 — Regra com vigência e memória de cálculo | AT-001 exige `validate_kb.py` exit 0 em cada base com `perfil: normativo`, e o validador reprova regra sem `vigencia.de` ou com `vigencia.ate` antes do início (teste negativo `test_mut_a_rule_without_vigencia_de` em `tests/test_sdd_kb_normativo.py`, que a suíte inteira do Verify Gate roda); a data-base de cada base e do alcance fica fixa (AT-006). A memória de cálculo não se aplica nesta fatia: ela não produz resultado — o funil e o relatório que o guardaria nascem na s2 |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: copia duas bases de texto e grava um `alcance.json` por base |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados nesta feature (Technical Context linha 141) |
| G03 — Fechamento de período | Não há competência nem lançamento; a data-base das bases é tratada no AT-006 |
| G05 — Log forense de segurança | Não há login, acesso a sistema no ar nem leitura ou exportação de dado sensível: são arquivos de texto lidos por teste local sem rede (Constraints linha 128) |
| G06 — Prova de que o log não foi editado | Não há log em banco que um administrador edite; as bases e o alcance vivem no git público do produto, cujo histórico é o registro (padrão do projeto) |
| G07 — Segregação de funções | Não há lançamento a aprovar nem alçada; a revisão do conteúdo tributário pelo contador está fora de escopo e as bases seguem `PENDENTE DE REVISÃO` (linha 119, AT-006) |
| G08 — Documento-fonte imutável | Não há lançamento apontando para documento de origem; a origem da cópia fica no `log.md` pelo commit (Clarifications linha 89) |
| G09 — Aritmética exata | Não há valor monetário, cálculo nem rateio; o alcance só traz listas fechadas e os testes só contam regras |
| G10 — Importação idempotente | Não há importação de extrato ou nota para um banco: a cópia grava arquivos em caminho fixo, e as contagens fechadas (53 + 43, AT-001) e "exatamente 1 família por regra" (AT-003, AT-004) já reprovam regra duplicada |
| G12 — Conciliação com totais de controle | Não há conciliação nem lote financeiro |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; além disso, não há banco com dados de empresas |
| G14 — Retenção × proteção de dados | Nenhum dado pessoal fica guardado: o AT-005 recusa CPF ou CNPJ válido nas bases copiadas, e não há registro contábil sob guarda legal |
| G15 — Backup com restauração testada | Não há banco de dados; as bases vivem no git do produto, com cópia no remoto público e nas Releases |
| G16 — Certificado digital e segredos | Não há certificado nem segredo: só arquivos de texto, sem rede e sem chamada de modelo (Constraints linha 128, Technical Context linha 142) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o DEFINE não tem prompt nem chamada de modelo (Technical Context linha 142) |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; não há IA nesta feature |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; não há IA nesta feature |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período (o `Revisado por: PENDENTE DE REVISÃO` do AT-006 marca que o contador ainda não respondeu pelo conteúdo) |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | nenhum item nesta feature |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: a única lacuna foi aplicada |

## Aplicado no DEFINE

- G04 → AT-008 (If/Then): família restrita sem motivo reprova na conferência do alcance; fixture negativa em `tests/test_f87_rtc_bases.py`.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.
