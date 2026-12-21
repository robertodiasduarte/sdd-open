# AVALIAÇÃO — SDD_RTC_s2, ciclo 2 (avaliador de contexto fresco, modo veredito)

> Bloco devolvido pelo avaliador, persistido como veio. Trocas: os caminhos da máquina viraram `<projeto>`, `<home>`
> e `<temporario>` (repositório público). Depois deste veredito, as 3 observações LOW (O1 a O3) foram consertadas com
> teste vermelho antes (`evidence/SDD_RTC_s2/AVAL-ciclo2-LOW.antes.log`); o recibo do gate fica com o Roberto.

<<<AVALIACAO
**Veredito: PASS_PENDENTE_RECIBO**

Testei por execução o HEAD 6d2c05ed, numa cópia fora do projeto (um clone com origin/main 1f129830). Os 16 ATs passam, e os achados A1 e A2 do ciclo 1 não se reproduzem mais. O Verify Gate completo terminou com exit 1 por uma única falha: `test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica`. Ela acontece igual numa cópia limpa de `origin/main`, e a causa é a guarda de rm que está no PATH desta sessão (`<home>/.claude/rm-guard/…`, o caso conhecido da memória). Por isso falta o recibo: o gate com exit 0 rodado fora da sessão do Claude, no terminal do Roberto (`sdd-drive.sh verificar`) ou no CI. Todos os outros passos do gate ficaram verdes: check-versions, publish-gate, `test_f87*` (119 OK), `test_f79*` (125 OK), gabarito RTC 14 de 14, gabarito NBC 10 de 10, suíte inteira com 4604 testes e 1 falha.

Os logs estão em `sdd/reports/evidence/SDD_RTC_s2/AVAL-ciclo2-*.log`. São 23 arquivos; a 1ª linha de cada um é `$ comando` e o script ou oráculo vai no fim do arquivo. Não editei nenhum código nem documento do projeto.

### Achados do ciclo 1
| Achado | Sonda | Observado | Resultado |
|---|---|---|---|
| A1 · HIGH | `discover -p 'test_skill_lint.py'` e `-p 'test_f16w2_saida.py'` numa cópia em HEAD | 29 testes OK e 5 testes OK, exit 0 (`AVAL-ciclo2-A1-regressoes.log`) | consertado |
| A2 · MED | `registrar <rel> A1 aplicar` com `--motivo`/`--quem` em `""`, `" "`, `-`, `—`, `" — "`, `…`, `...`, `{…}` (caso `sintetico-conflito-proprio`) | os 16 dão exit 1, `DECISÃO NÃO GRAVADA`, a mensagem cita o campo ("é marcador de vazio") e o sha de `sdd/` não muda (`AVAL-ciclo2-A2-marcador-de-vazio.log`) | consertado |

### Tabela por AT
| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | `gerar-motor-revisao.py --conferir` com 1 byte a mais na cópia da NBC, 1 byte trocado na RTC e a fonte mudada sem rodar o gerador; gerador rodado 2 vezes | reprova citando a skill; o gerador só mexe nas cópias; o sha fica estável | `MOTOR DIVERGENTE` cita sdd-nbc-review, sdd-rtc-review ou as duas; o teste de divergência falha; a 1ª rodada do gerador mexe só nos 2 `motor_revisao.py` e nas 2 entradas; a 2ª não mexe em nada; as 3 cópias ficam com o mesmo sha (787dd0b9…); cópia adulterada leva `funil` a `MOTOR ALTERADO` | PASS |
| 002 | `git diff merge-base` dos `test_f79*`; as 2 skills copiadas sozinhas, sem `sdd/bin`, sob `sandbox-exec` que nega leitura da pasta das worktrees e do repo | 0 linhas de diff; `instalar`, `funil`, `conferir` e `fronteira` rodam | 0 linhas; RTC: instalar 96 regras, funil 88/96, conferir APROVADO, fronteira SÓ O RELATÓRIO; NBC: 379 regras, idem; 0 `__pycache__` | PASS |
| 003 | `instalar` em projeto vazio, de novo, com só 1 base, com só a `rtc-proprio`; `semente --conferir` com a `rtc-proprio` plantada na raiz; regra da base mãe mexida | 2 bases, 96 regras, `alcance.json`, sem `rtc-proprio`; sha igual; semente sem o plantado | tudo como esperado; semente igual byte a byte e 0 ocorrências do plantado; base mexida dá `SEMENTE DIFERENTE` (exit 1) | PASS |
| 004 | 11 escopos inválidos e 2 válidos | exit 3, sem listar regra | 11 de 11 com `ESCOPO AUSENTE` (exit 3) e 0 regras; os válidos listam 84 e 54 regras | PASS |
| 005 | oráculo próprio em 5 escopos, com regra sem família e regras da `rtc-proprio` plantadas | as mesmas regras, com as marcas | 5 de 5 iguais ao oráculo; marcas `sem alcance` e `regra sua` | PASS |
| 006 | 17 mutações de relatório (`mutar.py`) | as fixtures reprovam e os controles passam | 17 de 17 OK | PASS |
| 007 | 7 mutações de conflito (bases e `rtc-proprio`), uma delas com o AT "de acordo" | reprova | 7 de 7 OK | PASS |
| 008 | escolha de leitura, depois 2ª revisão com o mesmo sha, depois regra alterada | `rtc-proprio` criada e indexada; conflito dispensado; depois vencida e o conflito volta | tudo como esperado | PASS |
| 009 | `conferir --fase final`, `registrar` inválido e válido, `aplicar` | reprova o que falta; premissa e pendência no DEFINE; recusado não grava | tudo como esperado; DEFINE com o mesmo sha quando só há recusa | PASS |
| 010 | data-base a 60, 61 e 365 dias; aviso fora da 1ª linha; base com 81 dias | aviso exigido acima de 60 dias; data-base e idade conferidas | 11 de 11 OK | PASS |
| 011 | 31 termos, variações de caixa, IS e Receita, SAF-T com e sem `Jurisdição:` | reprova citando o termo; IS e Receita não disparam | 31 de 31; 5 de 5 não disparam; fora da jurisdição sem a linha reprova | PASS |
| 012 | `gabarito` mais 14 mutações do `gabarito.json`, do relatório e do anexo | 14 de 14; reprova citando caso e campo | controle 14 de 14; G1 a G13 reprovam pelo gabarito ou pelo teste do anexo | PASS |
| 013 | escolha sem motivo ou leitura; interpretação corrompida campo a campo; premissa sem caminho | `DECISÃO NÃO GRAVADA` e sha igual; funil marca incompleta; conferir reprova | tudo como esperado; o texto "repita **só** a pergunta do motivo" está na SKILL.md:107 | PASS |
| 014 | 2ª escolha igual; troca com motivo; 2 válidas plantadas | não duplica; marca substituída; funil e conferir reprovam | tudo como esperado | PASS |
| 015 | `fronteira` com 6 escritas fora do relatório, selo errado, estado adulterado; teto no `procedimento.md` | exit 1 listando cada arquivo, sem apagar | 6 de 6 listados; nada apagado; `ESTADO DA FRONTEIRA ALTERADO`; teto em `procedimento.md:118` | PASS |
| 016 | `at016.py`: 41 valores com quebra de linha, barra vertical, caracteres de controle e mais de 200 caracteres | recusa com sha igual; 200 caracteres passam | 41 de 41 OK | PASS |

Sondei também os consertos das rodadas 3 e 4 (`AVAL-ciclo2-cantos-rodadas-3-e-4.log`), que nenhum outro modelo tinha revisto. A fronteira da RTC pega `node_modules/`, `src/` e `.DS_Store`, e a NBC segue como antes. A leitura sem texto reprova o `conferir` e o `aplicar`. A base sem `Data-base:` reprova. O DEFINE em CRLF não duplica premissa e reprova premissa sem caminho. O snapshot de 20 mil arquivos e 379 MB leva 2,5 s.

### ACHADOS
Nenhum bloqueia. São 3 observações LOW, fora da letra dos ATs:

- **O1 · LOW · marcadores de vazio que passam.** O traço curto `–`, `--` e `n/a` em `--motivo` ou `--quem` são gravados, e a interpretação fica válida. O ciclo 1 já tinha visto isso e não apontou.
  Reprodução: `bash <c2>/probes/at013b.sh <repo> <w> <oracle>` → as linhas `--motivo '–'` / `--quem '–'` saem com exit=0 e `sdd/` muda.
- **O2 · LOW · `registrar` aceita a escolha de uma leitura cujo texto está vazio.** Grava uma interpretação válida na `rtc-proprio`; o `conferir` e o `aplicar` reprovam depois. No fluxo normal o passo 7 barra antes de chegar aí.
  Reprodução: N2 de `probes/novos.sh` (apagar o texto da `Leitura B` e rodar `registrar … --leitura NFSE-LEIAUTE-NT009-PRODUCAO`) → `DECISÃO GRAVADA` e funil `· válida`.
- **O3 · LOW · linha de interpretação sem a coluna Relatório some do funil.** Com 8 colunas, o "válida" cai na coluna Relatório e a linha é tratada como `substituída`, em vez de `incompleta`. Ela continua não válida e o `conferir` reprova, então o AT-013 é cumprido; o que não se cumpre é a intenção do R3 da rodada 3, de que a linha "nunca some".
  Reprodução: N4 de `probes/novos.sh` → `funil | grep -c INTERPRETA` = 0.

**Recibo pendente:** rodar o `cmd` do Verify Gate fora da sessão do Claude, sem a guarda de rm no PATH (terminal do Roberto ou CI). Logs: `AVAL-ciclo2-verify-gate.log` e `AVAL-ciclo2-verify-gate-resolver.log`, este com a mesma falha na cópia de origin/main.
>>>
