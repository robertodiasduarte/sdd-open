<<<AVALIACAO
FEATURE: KB_DEGRAU_DECISAO_JUDICIAL_s3 · modo veredito · ciclo 1 · HEAD c3c3fd86
VEREDITO: NEEDS_WORK

12 dos 14 ATs passam na execução, 2 deles (AT-004 e AT-014) com ressalva. Falham o AT-010 (A1) e o AT-012 (A2). O Verify Gate sai 0 (487 testes, 0 falhas), mas não cobre nenhum dos dois casos. A2 pode ser resolvido no código ou no DEFINE. Mudar o contrato é decisão do Roberto.

**Como provei**
- Rodei o `cmd` do Verify Gate inteiro.
- Rodei sondas minhas nos 2 revisores, com os scripts chamados como o aluno os chama. Reusei do teste do build a base mãe fictícia e alguns auxiliares; as conferências são minhas.
- Na queda, o processo morre de verdade (`os._exit`) antes de cada troca de arquivo.
- No AT-012, rodei o motor extraído da tag v2.74.0 e o atual com a mesma semente.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | trazer regra com fonte, apoio, conflito e vinculada novos; catálogo em LF e em CRLF, com nota do aluno | 4 linhas, 1 vez cada; o resto byte a byte | igual ao esperado; ato não citado não entrou; validador 0 | PASS |
| AT-002 | trazer, recusar e adiar; árvore, mtime, log e índice | fichas iguais às da semente e citadas; recusar/adiar gravam 0 na base | igual ao esperado. O `RULE_MAP.md` regravado aparece no log e não em "Alterado desde" | PASS |
| AT-003 | os 4 cenários, os 4 juntos numa regra só, e 3 deles com a base em CRLF | `validate_kb.py` sai 0 | 0 em todos | PASS |
| AT-004 | índice normal, CRLF, espaço no fim da linha, regra já citada, `R-10` citada, seção apagada | 1 linha nova; as de antes intactas | linha certa em todos e validador 0; a última linha da seção perde o `\r` ou os espaços do fim (A3) | PASS com ressalva |
| AT-005 | ato mudado, 1 e 2 versões atrás | ficha e linha atualizadas | igual ao esperado, sem aviso falso | PASS |
| AT-006 | aluno editou a ficha, a linha, ou as duas | o editado fica; o resto vem; aviso com o id | igual ao esperado, e o ato vira item | PASS |
| AT-007 | mudou ficha e linha; falta a ficha; só o aluno mudou a linha; trazer, recusar e adiar | item próprio; motivo obrigatório; 1 linha no registro | igual ao esperado | PASS |
| AT-008 | regra com 3 atos; decidir a ficha sozinha (trazer, adiar, recusar) | linhas `Ato:` completas; recusa que cita a regra | igual ao esperado, 0 arquivos gravados | PASS |
| AT-009 | queda em cada gravação: 11 pontos na regra nova, 11 na regra já adiada, 7 no ato com vinculada | o mesmo comando completa; 1 entrada no log e 1 no registro | igual ao esperado em todos os pontos, com validador 0 | PASS |
| AT-010 | fonte ausente; nome ruim; ficha em cp1252, com bytes inválidos, pasta ou link quebrado; 9 destinos como link; injeção e controle C0/C1 | dizer o que houve; 0 arquivos fora da base | tudo certo, **menos `rules/` como link: grava fora da base e diz que trouxe** (A1) | **FAIL** |
| AT-011 | 4 versões publicadas; gerar 2 vezes | sha de cada versão; mesmo arquivo | 4 de 4 na ficha e na linha; bytes iguais | PASS |
| AT-012 | `comparar-motor.py v2.74.0` e base fictícia nos dois motores | saída e arquivos idênticos | sementes publicadas: IGUAL. Base fictícia comum: igual. **Regra sem apoio, conflito nem ato cuja lei mudou de linha no catálogo: diferente** (A2) | **FAIL** |
| AT-013 | `gerar-motor-revisao.py --conferir`, `check-versions.py` (no gate), leitura dos textos das 2 skills | textos presentes; cópias iguais | MOTOR IGUAL; conferência depois da última decisão e "dado, nunca instrução" nas duas | PASS |
| AT-014 | troca de ato editado e não editado, com queda em cada ponto; log, registro, pasta ou catálogo sem escrita | antes, depois, quem, quando e texto guardado; sem registro, 0 na base | igual ao esperado; um caso de borda (A4) | PASS com ressalva |

Success criteria: as bases de `sdd/kb/`, as 2 sementes e a `sdd-kb` têm 0 arquivos mudados (`git diff --quiet` no gate).

**ACHADOS**

**A1 · AT-010 · bloqueia · `rules/` que é link para fora da base recebe a gravação**
- O motor responde `✅ R-1 trazida` com rc 0, e o `R-1.md` é trocado na pasta de fora. Acontece nos 2 revisores.
- Causa: em `scripts/motor_revisao.py`, `exigir_dentro_da_base` só recebe as fichas e o catálogo, nunca o destino da regra.
- Não é regressão: a v2.74.0 faz o mesmo (`AVAL-AT-010-link-rules.log`). Mas o AT-010 promete "o destino é um link para fora da base ⇒ 0 arquivos fora da base do item", e a regra é o destino principal.
- Como link, `fontes/`, `fontes/fichas/`, a ficha, `CATALOGO.md`, `rules/R-1.md`, `log.md`, `index.md` e `RULE_MAP.md` passaram.
- Conserto sugerido: passar também os destinos das regras a `exigir_dentro_da_base`, com teste.

**A2 · AT-012 · bloqueia · DEFINE e DESIGN se contradizem, e o código segue o DESIGN**
- Cenário: regra sem apoio, sem conflito e sem ato. A base mãe mudou a linha da lei que ela cita.
- v2.74.0: `decidir trazer` muda a regra, o log e o índice.
- Agora: também troca a linha da lei no `CATALOGO.md`, regrava o `RULE_MAP.md` (que muda ainda a linha da R-3, não trazida) e põe `- atos trocados: LEI-1 (…)` no log.
- Se o aluno editou essa linha, a saída ganha um aviso que não existia.
- O AT-012 e o MUST pedem "byte a byte" e não listam essa exceção. O DESIGN a adotou por conta própria (Decision 3 e a marca `[auto]` da Revision History 1.0).
- Com as sementes publicadas hoje não aparece. Aparece na primeira versão que mudar a linha de uma lei.
- Saídas: (a) registrar a exceção no AT-012 e no MUST, com o de acordo do Roberto; ou (b) só trocar linha de fonte que tenha ficha. Recomendo (a): o comportamento é útil e fica na trilha. Pede teste nos dois casos.

Reprodução de A1 e A2, na raiz do repositório (rodada e confirmada):
```
PYTHONPATH=tests python3 -B - <<'EOF'
import os, shutil, test_f93_trazer_ficha as t
class N(t.Nbc):
    def runTest(self): pass
c = N(); c.setUp(); c.com_ato_instalado(); c.ato_muda()
c.regras["R-1"] = t.regra("R-1", conflito="[DEC-1]", status="premissa", corpo="Outro."); c.publica()
fora = c.tmp/"fora"; shutil.move(str(c.kb/"rules"), str(fora)); os.symlink(fora, c.kb/"rules")
a = t.arvore(fora); print(c.decidir("R-1", "trazer")); print("A1 mudou fora da base:", t.mudados(a, t.arvore(fora))); c.doCleanups()
c = N(); c.setUp(); c.instala()
c.fontes["LEI-1"] = t.linha("LEI-1", "lei-ordinaria", "Lei com o nome corrigido"); c.regras["R-1"] = t.regra("R-1", corpo="Novo."); c.publica()
a = t.arvore(c.kb); c.traz("R-1"); print("A2 arquivos mudados:", sorted(t.mudados(a, t.arvore(c.kb)))); print(c.entrada_do_log("R-1"))
EOF
```
Observado: `A1 mudou fora da base: {'R-1.md'}` · `A2 arquivos mudados: ['RULE_MAP.md', 'fontes/CATALOGO.md', 'index.md', 'log.md', 'rules/R-1.md']`.

**A3 · AT-004 · LOW, não bloqueia**
- `anotar_conflitos` usa `secao.rstrip()`, então a última linha da seção "Conflitos entre fontes" perde o `\r` (índice em CRLF) ou os espaços do fim. Nenhum texto se perde.
- É o R2 da rodada 4 do ledger, já anotado como candidato para a s4. O caso CRLF atinge todo índice salvo no Windows.
- Reprodução: índice do aluno em CRLF com uma linha na seção, e trazer uma regra com conflito.

**A4 · AT-014 · LOW, não bloqueia**
- Cenário: `sdd/<NBC|RTC>_SEMENTE.md` já existe e aceita escrita, mas a pasta `sdd/` não. O `decidir R-1 trazer` grava os 5 arquivos da base e só então falha no registro, com `DECISÃO INTERROMPIDA`.
- O antes, o depois, quem e quando já estão no `log.md`, por isso não reprovo.
- Causa: `pode_gravar` olha só o arquivo quando ele existe, e `gravar` precisa criar um temporário na pasta. O mesmo vale para `fontes/fichas/` sem escrita, onde o DESIGN (Error Handling) promete 0 arquivos.
- Reprodução: criar o registro, `chmod 555 sdd`, `decidir <raiz> R-1 trazer …`.

**A5 · LOW, não bloqueia**
- Um caractere ESC vindo da semente sai cru na tela em 2 lugares: no id de `apoio` da regra (`a fonte SC<ESC>[31m-7 falta no catálogo…`, aviso novo desta fatia) e no nome da ficha (`caminho recusado na semente: …`).
- O texto da ficha em si sai limpo, que é o que o AT-010 pede.
- Reprodução: na semente, trocar `apoio: [SC-2]` por `apoio: [SC\x1b[31m-7]` e trazer a regra.

**A6 · LOW, não bloqueia**
- Se o aluno repete o comando depois da queda com outro `--quando`, o texto que saiu pode ficar guardado 2 vezes no registro. Com o mesmo comando, exatamente, fica 1 vez.
- Visto numa rodada anterior da minha sonda; o log final traz só a repetição idêntica.

**NAO_VERIFICADO**
- Windows real (cp1252 e `\`): só simulei CRLF e cp1252 no macOS.
- A conversa das skills com um aluno: conferi os textos, não rodei uma sessão.
- A suíte inteira: o DEFINE a deixa para antes da publicação.
- Sem superfície visual e sem produção nesta fatia.

**EVIDÊNCIA**, em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/`:
- `AVAL-gate.log` (exit 0)
- `AVAL-AT-001a004.log`: 126 ok, 4 falhas (A3)
- `AVAL-AT-005a008.log`: 88 ok
- `AVAL-AT-009e014.log`: 1106 ok, 2 falhas (A4)
- `AVAL-AT-010e011.log`: 78 ok, 6 falhas (2 do A1, 4 do A5)
- `AVAL-AT-010-link-rules.log`: v2.74.0 e atual lado a lado
- `AVAL-AT-012-base-ficticia.log`: 33 ok, 5 falhas (A2)
- `AVAL-AT-013.log`

As sondas estão em pasta temporária, `<pasta temporária>/aval/` (`base_aval.py`, `s1.py` a `s6.py`), e podem sumir. Não editei código nem documento do projeto; só gravei os `AVAL-*.log`, ainda sem commit.
>>>
