<<<AVALIACAO
FEATURE: KB_DEGRAU_DECISAO_JUDICIAL_s3 · modo: veredito · ciclo: 2 · HEAD: c7244d5c
VEREDITO: NEEDS_WORK

O Verify Gate inteiro passou: exit 0, 523 testes, 0 falhas. 12 dos 14 critérios se sustentam nas minhas sondas, nos 2 revisores. A correção pedida (só o nome ou o link de uma orientação oficial mudou) funciona. O mesmo silêncio continua em 2 casos vizinhos, e isso contraria o texto do AT-007 e do AT-008. Os 2 casos têm a mesma causa no motor (ver A1).

As sondas são minhas, em pasta temporária. Cada projeto fictício tem as skills copiadas em `.agents/skills`, e os scripts são chamados da raiz com `.`, como o aluno faz. Quem diz se a base ficou boa é o `validate_kb.py`. Os logs estão em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/`.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| Gate | `cmd` do DEFINE inteiro, 1 vez, sob `caffeinate -i` | exit 0 | exit 0. Motor e sementes iguais, 26 passos iguais à v2.74.0, publish-gate verde, 523 testes | PASS · `AVAL2-gate.log` |
| AT-001 | `trazer` nos 4 cenários | linhas que faltam entram 1 vez; o resto fica byte a byte igual | assim foi | PASS · `AVAL2-AT-001a004.log` |
| AT-002 | árvore antes e depois; `recusar` e `adiar` | fichas iguais às da semente, citadas no log e no índice; 0 arquivos na base ao recusar ou adiar | assim foi; o log declara exatamente os arquivos que mudaram | PASS · mesmo log |
| AT-003 | os 4 cenários do critério | validador sai 0 | 0 em 4 de 4, nos 2 revisores | PASS · mesmo log |
| AT-004 | seção vazia e seção com linha do aluno | 1 linha com a regra, os ids e onde ler; a linha do aluno intacta | assim foi (ver O4) | PASS · mesmo log |
| AT-005 | ficha e linha mudadas na semente | atualizadas na mesma decisão | assim foi | PASS · `AVAL2-AT-005a008.log` |
| AT-006 | aluno editou a ficha, a linha ou as duas | o editado fica, o resto vem, e o motor diz qual ato ficou | assim foi | PASS · mesmo log |
| AT-007 | orientação e solução sem ficha, só com nome ou link novo; `trazer`, `recusar`, `adiar`; 3 recusas por base reprovada | item próprio; recusa com 0 arquivos | essas passam, e o `instalar` também avisa. **Falha** quando o aluno tem ficha e a semente não: `SEM NOVIDADES` | **FAIL** · A1 · `AVAL2-achado-1.log`, `AVAL2-cantos.log` |
| AT-008 | linhas `Ato:` da regra; decidir só o ato com a regra pendente | lista cada ato; recusa e diz a regra | a recusa funciona. **Falha** na lista, no mesmo caso do A1: o ato não aparece, e a linha dele é trocada | **FAIL** · A1 · mesmos logs |
| AT-009 | queda antes de cada gravação (disco cheio e morte do processo), em regra, ficha e orientação | o mesmo comando completa, com 1 entrada no log e 1 linha no registro | completou em todos os pontos de queda | PASS · `AVAL2-AT-009e014.log` |
| AT-010 | 8 links para fora, ANSI e texto que imita resultado, nomes ruins, ficha em latin-1 e binária, fonte ausente | mensagem sem erro do Python, 0 arquivos fora, texto é dado | assim foi (ver A3) | PASS · `AVAL2-AT-010e011.log` |
| AT-011 | 3 versões publicadas; gerar 2 vezes | todas as versões no histórico; mesmo arquivo | assim foi; quem pulou uma versão não aparece como "editado" | PASS · mesmo log |
| AT-012 | v2.74.0 × agora: 5 roteiros com base fictícia (simples, CRLF, editado, sem catálogo, sem índice), além do `comparar-motor.py` | saídas e árvores iguais | iguais nos 5 roteiros e nos 26 passos | PASS · `AVAL2-AT-012.log`, `AVAL2-gate.log` |
| AT-013 | textos, versão e cópias | explicam a ficha, mandam rodar o `validate_kb.py`, dizem que o texto é dado; versão coerente | assim está; 1.3.0 nas 2 skills e cópias iguais à fonte | PASS · `AVAL2-gate.log` |
| AT-014 | sha256 recalculado por mim; log, registro ou pasta sem escrita; queda | antes e depois certos; recusa com 0 arquivos; o antes é o original | assim foi; o texto do aluno fica guardado inteiro | PASS · `AVAL2-AT-005a008.log`, `AVAL2-AT-009e014.log` |

ACHADOS

**A1 · média · BLOQUEIA (AT-007 e AT-008).** Quando a semente traz o ato sem ficha e o aluno tem um arquivo de ficha dele, a mudança na linha do catálogo não é avisada. Reproduzido nos 2 revisores.
- **Caso a: o aluno escreveu a ficha.** O validador deixa passar uma solução de consulta sem ficha, mas avisa para escrevê-la. O aluno escreve, e a base segue aprovada. A versão nova muda só o nome ou o link da linha. `novidades` responde `SEM NOVIDADES`.
- **Caso b: o mesmo ato, citado por uma regra pendente.** A ficha da regra não traz a linha `Ato: SC-1`, mas o `trazer` troca a linha do catálogo sem avisar antes nem na saída. A base continua aprovada.
- **Caso c: uma solução com ficha publicada vira orientação oficial, sem ficha, e nenhuma regra muda.** `novidades` responde `SEM NOVIDADES`, e o `decidir` diz que o id não está na lista.
- **Causa:** em `scripts/motor_revisao.py`, `estado_do_ato` devolve `None` quando a semente não tem a ficha e `os.path.lexists(<ficha do aluno>)` é verdadeiro. O comentário assume isso ("se o aluno tem ficha dele, não se compara"), mas não achei essa exceção no DEFINE nem no DESIGN.
- **Reprodução com o apoio de `tests/test_f93_trazer_ficha.py`:**
  - Caso a:
    1. `fontes["SC-1"] = linha("SC-1", "solucao-de-consulta")`, `regras["R-1"] = regra("R-1", apoio="[SC-1]")` e `instala()`.
    2. Gravar `ficha("SC-1")` em `fontes/fichas/SC-1.md` da base do aluno; `valida()` sai 0.
    3. `fontes["SC-1"] = linha("SC-1", "solucao-de-consulta", "Nome corrigido")` e `publica()`.
    4. `novidades()` não traz `iid("SC-1")`.
  - Caso b: no passo 3, mudar também a R-1 (`corpo="v2"`). `novidades()` não traz `Ato: SC-1`.
  - Caso c: instalar com a ficha na semente, tirá-la, trocar a linha para `orientacao-oficial` e publicar.
- O programa pronto está no fim de `AVAL2-achado-1.log`: 6 testes, 6 vermelhos. Salve-o como `repro.py` e rode `python3 -B repro.py` da raiz.
- **Efeito:** o aluno não fica sabendo. Nenhuma base publicada tem ficha ou apoio hoje, segundo o DEFINE.

**A2 · média · não bloqueia.** Trazer só um ato pode deixar a base reprovada sem aviso, quando ele passa a repetir (`vinculada_a`) uma solução que no catálogo do aluno ainda tem outro tipo.
- **Reprodução:**
  1. Na versão 1, SC-9 é `orientacao-oficial` e SC-2 é solução com ficha, as duas no apoio da R-1.
  2. Na versão 2, SC-9 vira solução com ficha, e a ficha da SC-2 ganha `vinculada_a: SC-9`.
  3. `decidir … SC-2.md trazer` sai 0, sem ⚠️; no caso equivalente que imprimi, a ficha recomendava trazer.
  4. `validate_kb.py` sai 2: `vinculada_a … use the catalog id of the Cosit ruling`.
- Trazer também a vinculada conserta; recusá-la deixa a base reprovada.
- Não bloqueia porque o AT-007 fala de "uma regra da base", e aqui quem reprova é a ficha. Mas contraria o MUST "depois do `trazer`, a base passa".

**A3 · baixa · não bloqueia.** Com uma ficha de nome fora da forma na semente (`a b.md`), `novidades` avisa, mas o `decidir R-1 trazer` não diz nada. A base fica reprovada (`decisao-judicial without fontes/fichas/a b.md`).

Observações, sem pedido de mudança:
- **O1:** a regra que passa a `confirmado` sobre uma ficha que o aluno editou reprova até ele decidir o ato. O motor manda decidir o ato, mas não diz que a base reprova até lá. O AT-006 exige manter a ficha dele.
- **O2:** fonte `doutrina` que vira lei, com a regra passando a `confirmado`, reprova sem aviso. Já era assim na v2.74.0, e o AT-012 manda manter a linha.
- **O3:** conflito com regra que o aluno não tem reprova até ele trazer a outra, sem aviso. Fora do escopo declarado, e igual na v2.74.0.
- **O4:** se a seção de conflitos já cita a R-1 só por causa da linha gerada para outra regra, a R-1 não ganha linha própria. Atende à letra do AT-004.
- **O5:** depois de certas quedas, o índice fica com as mesmas linhas em outra ordem.

NAO_VERIFICADO
- Windows de verdade (cp1252, `\`): só simulei CRLF, no macOS.
- A suíte inteira do repositório: rodei só os 9 módulos do gate.
- A conversa da skill com o aluno: conferi os textos, não um agente seguindo-os.
- Dois `decidir` ao mesmo tempo.

Notas de execução
- `test_f93_trazer_ficha.py` também passou no Python 3.9.6: 120 testes, OK. Essa rodada não tem log `AVAL2`.
- Nenhum teste de tempo falhou.
- Corrigi expectativas erradas em 3 sondas minhas (p1, p2 e p3) e as rodei de novo. Os logs são da versão corrigida.
- Nos logs, troquei os caminhos da máquina por `<tmp>` e `<projeto>`; o resto é a saída como veio.
- Não li BUILD_REPORT, PROGRESS, DRIVE_REPORT, `sdd/reviews/` nem o conteúdo dos logs anteriores. Vi só os nomes deles.
- Não editei código nem documento e não fiz commit, stash nem push. No projeto, gravei só os 8 arquivos `AVAL2-*.log`.
>>>
