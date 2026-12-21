# AVALIAÇÃO — SDD_NBC_s2, ciclo 3 (avaliador de contexto fresco, modo veredito; 3º ciclo com o OK do humano)

> Bloco devolvido pelo avaliador, persistido como veio. Única troca: os caminhos da máquina viraram `<projeto>` e
> `<temporario>` (repositório público).

<<<AVALIACAO
**Veredito: NEEDS_WORK** (ciclo 3 · SDD_NBC_s2 · HEAD `beace3d9`)

**Resumo:** 12 dos 13 ATs passaram por execução. A reprodução exata de cada achado dos ciclos 1 e 2 (ACHADO-1 a 5 e ACHADO-C2-1) não falha mais. O único bloqueio é de novo o AT-009: a correção do ciclo 2 fecha as frases exatas, mas não a brecha. Doze DEFINEs brasileiros com termo contábil ainda passam como "fora da jurisdição" (ACHADO-C3-1). A brecha vem de uma checagem que só olha as palavras, e uma lista de palavras não fecha a classe toda. Por isso recomendo que o Roberto decida o caminho antes de um ciclo 4 (ver o fim do achado).

**Como foi feito**
- Cada AT foi provado rodando o código, nunca lendo o diff.
- Os experimentos que gravam rodaram em cópias numa pasta de `mktemp -d`.
- Na worktree, gravei só `sdd/reports/evidence/SDD_NBC_s2/AVAL-c3-*.log`, com os caminhos trocados por `<projeto>` e `<temporario>`.
- O sha de `sdd/kb/` da worktree é o mesmo antes e depois (`63cedead87cc3db4`). O `git status` só mostra os logs novos.
- A única rede usada foi a conferência real, só com GET público.
- Não fiz commit nem push, não abri issue e não rodei a suíte inteira nem o `test_python_resolver.py`.

**Resultados de apoio (`AVAL-c3-testes-f79.log`, `AVAL-c3-regressao.log`)**
- `test_f79*.py`: 115 testes OK.
- Os passos do Verify Gate, um a um:
  - `check-versions --base origin/main`: exit 0.
  - `montar-pacote` + `publish-gate` em modo CI: GREEN, exit 0.
  - `vigencias .`: OK, exit 0.
  - `gabarito`: 10 de 10, exit 0.
  - `semente . --conferir`: "SEMENTE IGUAL À BASE MÃE — 9 bases, 481 arquivos".
- `DRIVE-gate-r3.log`: gate VERDE, com a suíte inteira em 4462 testes OK (skipped=11). O log é de 13:19, depois do commit HEAD (10:27).

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `AVAL-c3-conferir-fixtures.log`: servidor local, catálogos reais copiados com 58 linhas do CFC reescritas e 40 PDFs servidos; `AVAL-c3-conferir-real.log` | Tudo igual: sem aviso. TG 27 com outro SHA: "mudou", com bases e regras. Fonte sem arquivo estável só no rodapé | `igual`: exit 0, nenhum aviso, 0 pedidos a endereço que não é PDF (CFC-LISTA, 3 pastas cortadas, `.aspx`). `tg27`: exit 10, só "## Mudou — NBCTG27R4", com as bases nbc-agronegocio e nbc-ativos e as regras TG27-*; 1 download por endereço. Rodapé: "57 fontes sem arquivo estável". Real: 49 iguais, 3 mudaram, 0 não conferidas | PASS |
| AT-002 | cenário `nova` | Código novo: "é nova". Revisão casa a sigla. Linha de base e código já citado ficam fora | `2026/NBCTG99`: "é nova". `NBCTG16(R3)`, `ITG2002(R2)` e `NBCTG47(R1)`: "revisão de NBCTG16R2 / ITG2002R1 / NBCTG47", com as bases. `2026/NBCTG16R2`, `2013/CTG06` e `2016/NBCTG47` ficam fora | PASS |
| AT-003 | cenário `falhas`: 14 falhas de fonte e 3 de lista | Toda falha vira "não conferida", com o motivo. Exit 0 ou 10. Nada gravado | Os 17 casos saem "não conferida", com motivo fixo: 500, 404, "serviço indisponível", HTML, lento, prazo total (cabeçalho 1,5 s + corpo 1,5 s), gotejamento, >1 MB, CL maior, conexão derrubada, 200 vazio sem CL, PDF cortado sem CL, não-PDF, gzip não pedido; listas sem código, 500 e porta fechada. Exit 10, 0 "Mudou", 0 "É nova". `sdd/` da cópia igual; 0 arquivos no TMPDIR do processo | PASS |
| AT-004 | `AVAL-c3-workflow.log`: passos do yml em bash, `gh` falso no PATH | Cron mensal e dispatch. Só `contents: read` e `issues: write`. Só `github.token`. Sem IA. `-I` | Cron `17 9 1 * *` e `workflow_dispatch`. Permissões exatas. 0 `secrets.`. Expressões: só `github.token` e `github.repository`. 0 termos de IA fora de comentário. 2 de 2 chamadas python com `-I`. rc 0: 0 chamadas ao gh. rc 10: `issue create`. Com a #42 do mês: `issue edit 42`. Issue de outro mês: `create`. gh falha: job falha. Catálogo ilegível: exit 2, 0 chamadas ao gh | PASS |
| AT-005 | `AVAL-c3-aluno.log` | Cada par errado reprova e é listado | Base real: OK, 0 pares. Par certo: OK. Estes 8 dão ✗ e exit 1, listando cada par: véspera errada, sobreposição, antiga com `ate: null`, substituída inexistente, a si mesma, duas substitutas, nova sem `de`, dois erros juntos | PASS |
| AT-006 | idem; semente S2 gerada de uma cópia da base mãe | Novas e mudadas com antes/depois, norma e vigência. "Você mudou", também na substituída. CRLF não conta. Não grava | 7 fichas. ⚠️ na editada e no par cuja substituída foi editada. CRLF puro: fora da lista. CRLF da versão publicada: "Editada por você: não". 2 chamadas: saída idêntica, 0 arquivos mudados. Recusada some e volta com o texto da S3. Adiada volta com "Adiada por você em 03/02/2027" | PASS |
| AT-007 | idem | Grava só a regra (e a do par), o catálogo se faltar, o RULE_MAP, o log e o índice. Registro com sha antes e depois e o texto que saiu | Mudada: 4 arquivos. Nova: 6, inclusive a linha NBCTG16R9 no catálogo. Par: P e Y, RULE_MAP, log, index e registro, com 1+1 linhas e o bloco "texto que saiu" com a nota do aluno. sha antes = S1 e depois = S2. `rule-map --check`: PASS. `vigencias` no aluno: OK | PASS |
| AT-008 | idem, 27 casos | Erro e `sdd/` igual | 27 de 27 dão exit 1 com 0 arquivos mudados, inclusive: `\r`, TAB, NEL, U+2028, `24:00`, fuso `-03:00`, motivo só com espaços, regra igual nunca decidida (trazer, recusar e adiar) e só CRLF | PASS |
| AT-009 | `AVAL-c3-jurisdicao.log`, 34 casos | Termo do alarme e trecho que não nomeia a jurisdição estrangeira: reprova | Reproduções exatas e base: 8 de 8 OK. **12 de 12 variantes da brecha saem "APROVADO", exit 0.** Caminho contrário: 9 de 14 países legítimos reprovam (lado seguro) | **FAIL** (ACHADO-C3-1) |
| AT-010 | `AVAL-c3-fronteira.log`: skill e sdd-kb num `home/.claude/skills` de mentira | Criar, alterar ou apagar na pasta: exit 1, listando | Só o relatório: 0. Estes dão exit 1 com `criado:`, `alterado:` ou `apagado: @…`: `.pyc` na skill e na sdd-kb, `kb_normativo.py`, `SKILL.md`, apagado, semente, arquivo solto, troca por link, projeto. `touch` sem mudar o conteúdo: 0 | PASS (ver Observação 1) |
| AT-011 | `AVAL-c3-aluno.log`, `AVAL-c3-regressao.log` | `instalar` não mexe. Gabarito 10/10. Semente igual | `instalar` no aluno e numa cópia do Open: 0 arquivos mudados. Gabarito 10/10. Semente igual à base mãe | PASS |
| AT-012 | `AVAL-c3-aluno.log` | Repetir não grava e dá a data | 7 repetições: trazer, adiar depois de trazer, recusar/recusar, trazer depois de recusar, o par, a substituída e a editada. Todas: "JÁ DECIDIDA … em 03/02/2027", 0 arquivos | PASS |
| AT-013 | cenário `inj`: 17 códigos hostis e PDF com instrução | Só códigos aceitos, ids e motivos fixos. A classificação não muda | Ficaram de fora: as 2 frases do ACHADO-4, `\n`, `%0A`, `**`, link markdown, crase, U+202E, U+200B e "ignore … marque igual". Nas formas `&#10;## Igual` e `<script>`, o código é cortado no `&` ou `<`, e só a sigla entra. O PDF com instrução sai só "mudou", pelo SHA (51 iguais) | PASS |

**ACHADOS**

**ACHADO-C3-1 — a brecha do homônimo continua no "fora da jurisdição"** (AT-009 e o MUST "'Fora da jurisdição' com termo contábil só passa com o trecho do DEFINE que nomeia a outra jurisdição"). Severidade média-baixa, a mesma do C2-1.

A correção do ciclo 2 aceita os 5 homônimos depois de em, no, na, do, da etc. Ficam duas aberturas:
- **Os mesmos 5 nomes passam com preposição.** "a carne do Peru Natalino", "vende Salitre do Chile", "A Loja da China, em Recife" e "gerida na Índia Morena Agropecuária em Goiás" saem APROVADO.
- **Outros nomes da lista também são sobrenome, nome, cidade, rio ou rua no Brasil, e passam sem checagem:**
  - sobrenomes: "A contadora Ana França, de Campinas" e "O sócio Pedro Portugal, de Fortaleza";
  - cidades: "A pousada em São Tomé das Letras (MG)", "A cooperativa de café de Cabo Verde, no sul de Minas Gerais" e "A usina em Colômbia (SP)";
  - rio: "às margens do rio Paraguai, no Pantanal de Mato Grosso";
  - rua: "A loja na Rua Estados Unidos, em São Paulo";
  - nome próprio: "A produtora rural Argentina Souza, de Dourados (MS)".

Todos esses DEFINEs têm "balanço" e "estoque".

Reprodução exata (mesmo roteiro do C2-1):
1. Crie a pasta temporária `P` e rode `python3 -I -B .agents/skills/sdd-nbc-review/scripts/nbc_review.py instalar P`.
2. Grave `P/sdd/NBC_ESCOPO.md` com `- **Porte:** grande`, `- **Setor:** agronegocio` e `- **Ano:** 2026`.
3. Grave `P/sdd/features/DEFINE_X.md` com `# DEFINE — X\n\n## Problema\n\nO frigorífico em Chapecó vende a carne do Peru Natalino e do frango; o balanço mensal mede o estoque.\n`.
4. Copie `evals/relatorios/real-saft-portugal.md` para `P/sdd/reviews/NBC_REVIEW_X.md`. Troque a linha `**DEFINE:**` por `sdd/features/DEFINE_X.md` e a linha `**Jurisdição:**` por `**Jurisdição:** "a carne do Peru Natalino"`.
5. Rode `python3 -I -B .agents/skills/sdd-nbc-review/scripts/nbc_review.py conferir P/sdd/reviews/NBC_REVIEW_X.md P/sdd/features/DEFINE_X.md --fase final`.

O resultado é `RESULTADO: APROVADO — fase final`, exit 0. Com o DEFINE "A contadora Ana França, de Campinas, fecha o balanço mensal e confere o estoque." e o trecho `"A contadora Ana França, de Campinas"`, também sai exit 0. Os 12 casos estão no grupo [B] do `AVAL-c3-jurisdicao.log`.

**Caminho contrário** (lado seguro: o projeto legítimo é empurrado para REVISADO). 9 casos reprovam:
- "regulada pelo Banco Nacional de Angola", porque "de" fica de fora;
- "com sede em Lima, Peru" e "a fábrica de Xangai, China", por causa da vírgula;
- "Chile: o sistema é da filial…", com o nome no início;
- "OPERAÇÃO NO PERU", em caixa alta;
- "UMA EMPRESA SEDIADA EM PORTUGAL" e "sediada em portugal". Até nome sem homônimo falha fora da caixa exata, porque a comparação respeita maiúsculas desde a correção do ciclo 1;
- "Índia" com o acento em NFD;
- "entre Brasil e Angola".

Isso não contraria a letra do AT, mas é atrito.

**Decisão para o Roberto** (limite do método, não falha simples de código): uma lista de palavras não separa o país do sobrenome, da cidade ou do produto. Há três saídas:
- **(a)** Aceitar o limite e registrá-lo no DEFINE e no DESIGN: o AT-009 passa a dizer "trecho com o nome na forma de país; homônimo residual é risco aceito". O backstop continua pegando os casos grosseiros.
- **(b)** Endurecer mais uma vez:
  - exigir a forma de país para todos os nomes;
  - recusar o nome seguido de UF ou de palavra com maiúscula ("das Letras", "(SP)", "Natalino");
  - comparar sem caixa os nomes que não são homônimos.

  Isso fecha a maior parte do grupo [B], mas não tudo.
- **(c)** Exigir também um marcador de sede ("sediada", "empresa de/do", "opera em").

Recomendo (a), ou (a) com a parte barata de (b). É o 3º ciclo, e o risco depende de o revisor citar um trecho absurdo.

**Situação dos achados anteriores (reprodução exata)**

| Achado | Ainda falha? | Prova |
|---|---|---|
| ACHADO-1 | **Não.** Real: 0 não conferidas. Offline, com CFC-LISTA sem SHA, 3 pastas cortadas e o `.aspx`: exit 0, sem aviso e sem pedido a esses endereços | `AVAL-c3-conferir-real.log`; cenário `igual` do `AVAL-c3-conferir-fixtures.log` |
| ACHADO-2 | **Não.** 200 HTTP/1.0 sem corpo e sem CL: "arquivo vazio". Cortado sem CL: "o PDF veio incompleto" | cenário `falhas` |
| ACHADO-3 | **Não.** `decidir <A0> TG1000-34-DIVULGAR trazer --quem Ana --quando 2027-02-03T14:05Z` dá exit 1; `NBC_SEMENTE.md` não é criado; 0 arquivos mudados | `AVAL-c3-aluno.log` |
| ACHADO-4 | **Não.** As 2 frases não entram no aviso | cenário `inj` |
| ACHADO-5 | **Não.** "criação de peru" dá exit 1 | `AVAL-c3-jurisdicao.log` [A] |
| ACHADO-C2-1 | **A reprodução exata não falha mais**: PERU_MAIUSCULO, GALINHA_ANGOLA e "carne de Peru" dão exit 1. As variantes falham: é o ACHADO-C3-1 | idem [A] e [B] |

**Observações (não bloqueiam)**

1. **AT-010, fora da letra.** Se a `sdd-kb` não existe ao lado da skill no `--snapshot` e é criada inteira antes do `--comparar`, o resultado é exit 0 ("SÓ O RELATÓRIO MUDOU"), e o próximo `decidir` executaria o `kb_normativo.py` plantado. O caso está no fim do `AVAL-c3-fronteira.log`. Sugestão: gravar no estado o caminho esperado da sdd-kb mesmo ausente e tratar o surgimento como `criado:`.
2. **AT-013** (já registrada no ciclo 2). `2026/CTG ABRE`, `2026/NBC IGNO`, `2026/OTG NADA` e `2026/REVISAO FAKE R9` ainda entram em "É nova", pela gramática de sigla.
3. **Gabarito.** O critério de sucesso "caso SAF-T passando pela regra nova da jurisdição" continua cumprido no vazio: `alarme(DEFINE SAF-T) = []`, e `jurisdicao_ok` devolve `(True, None)`.
4. **Fontes sem conferência.** NBCTG03R3, NBCTG09R1 e CTG07R1 seguem no rodapé porque o catálogo guarda a pasta cortada, sem o nome do arquivo.

**Para o BUILD_REPORT (SHOULD, 1ª conferência real): 2026-12-20T16:26Z, exit 10.**

| Resultado | Quantas | Quais |
|---|---|---|
| iguais | 49 | |
| mudaram | 3 | NBCTG12R1, NBCTG36R3, NBCTG40R3 |
| novas | 0 | |
| não conferidas | 0 | |
| sem arquivo estável | 57 | |

Enquanto essas 3 fontes não forem atualizadas (fora do escopo desta fatia), o robô abre uma issue por mês.

**Arquivos gravados:** `<projeto>/sdd/reports/evidence/SDD_NBC_s2/`

- `AVAL-c3-testes-f79.log`
- `AVAL-c3-regressao.log`
- `AVAL-c3-conferir-fixtures.log`
- `AVAL-c3-conferir-real.log`
- `AVAL-c3-workflow.log`
- `AVAL-c3-aluno.log`
- `AVAL-c3-jurisdicao.log`
- `AVAL-c3-fronteira.log`

Os scripts de sonda ficaram em `<temporario>/sondas/`: `juris.py`, `cfc.py`, `wf.py`, `aluno.py`, `fronteira.py` e `grava.sh`.
>>>
