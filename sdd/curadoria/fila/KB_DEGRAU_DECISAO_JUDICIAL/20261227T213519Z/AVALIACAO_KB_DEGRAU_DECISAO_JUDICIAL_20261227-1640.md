<<<AVALIACAO
FEATURE: KB_DEGRAU_DECISAO_JUDICIAL · ciclo 1 · HEAD f73e304c
VEREDITO: NEEDS_WORK (1 achado, no AT-004; os outros 12 ATs passaram)

**Como provei**
- Escrevi as sondas a partir do DEFINE, sem reaproveitar os testes do build. Foram 237 cópias do exemplo normativo, em geral com uma mudança cada, conferindo o código de saída e a mensagem.
- Não há superfície visual e `manual_fallback` é "—", então não há roteiro clicável.
- Não editei código nem documento. Só gravei os `AVAL-*.log`, e o `git status` ficou igual ao do início.

**Verify Gate**
Rodei o `cmd` do DEFINE sem alteração: exit 0, 65 unidades, 310 testes, 0 falhas. As linhas verdes não cobrem o achado A1, porque a fixture do build só usa marcação com espaço (`{órgão que decidiu}`, `{artigo ou ato}`).

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | decisão judicial e administrativa sem ficha e sem regra; solução de consulta sem ficha | 2 com id e arquivo; WARN e 0 | igual | PASS |
| AT-002 | 4 combinações fora do teto × 3 tipos de ato, em `confirmado` e em `premissa`; administração + vigente; orientação oficial | 2 com regra, fonte e "premissa"; `premissa` e ato que obriga passam | igual | PASS |
| AT-003 | ato superado com regra aberta nos 3 status; regra encerrada; superado só entre as partes | 2; 0; `confirmado` 2 e `premissa` 0 | igual | PASS |
| AT-004 | cada campo obrigatório ausente, vazio, com marcação, com lista; valores, datas, UTF-8, id, 80 e 81 linhas; 700 fichas aleatórias | 2 com arquivo e campo, sem `Traceback` | Quase tudo igual; 0 rastros de erro nas 700. **Marcação `{…}` ou `{campo}` sem espaço passa com 0** em `orgao`, `ambito`, `ato`, `classificada_por` e `base_do_vinculo` | **FAIL (A1)** |
| AT-005 | CPF, CNPJ e CNPJ alfanumérico (maiúsculo e minúsculo) em 5 posições; 4 formatos de número de processo | 2 sem repetir o número; processo passa | igual | PASS |
| AT-006 | suspende e afasta: sem conflito, conflito com o ato, com a regra do ato, regra inexistente, sem lista; interpreta e confirma | 2; 0; 0; WARN; WARN; 0 | igual | PASS |
| AT-007 | apoio com 2 ids; 7 formas erradas; apoio forte sobre fonte fraca | célula Fonte com os ids e 9 colunas; 2; o apoio não promove | igual | PASS |
| AT-008 | vinculada como fonte; Cosit como fonte e vinculada como apoio; `vinculada_a` errada (5 formas) | 2 mandando trocar; 0; 2 | igual | PASS |
| AT-009 | no dia, no dia seguinte e com a data do sistema | sem aviso; WARN com id e data; WARN; sempre 0 | igual | PASS |
| AT-010 | 11 bases contra a 2.3.4 (342b6d9a); RULE_MAP pelos dois geradores; 9ª coluna; `gate.sh`; exemplo; molde preenchido com e sem a nota final | idêntico; reprova; verde; passa | 11 de 11 idênticas, saída e RULE_MAP; 0 arquivos mudados em `sdd/kb` e no motor; gate com 10 aceitas e 26 rejeitadas; molde passa | PASS |
| AT-011 | ficha com e sem a frase dirigida à IA, com saída 2 e com saída 0; textos; caso de avaliação | mesma saída e código; texto e caso presentes | igual | PASS |
| AT-012 | busca automática nos textos; 168 mensagens provocadas contra a tabela de `como-falar.md`; validador 2.3.4 sobre o exemplo novo | 2 grupos, teto, molde, traduções, 2.4.0 nos 3 arquivos, aviso de compatibilidade | Tudo presente. As mensagens fora da tabela são as de cabeçalho, coluna e marcação que já existiam. A 2.3.4 reprova mesmo o tipo novo | PASS |
| AT-013 | `classificada_por` e `classificada_em` ausentes, nulas, irreais, futuras e de hoje; textos dos modos Ingerir e Revisar | 2 com arquivo e campo; hoje passa; textos mandam registrar | igual | PASS |

**Sabotagens**
Rodei as 10 do DESIGN e mais uma no RULE_MAP, em cópia separada. As 11 foram acusadas pelo teste do AT correspondente.

**ACHADOS**

**A1 · média · AT-004: marcação por preencher sem espaço passa, e pode sustentar `confirmado`**
- **Critério:** campo obrigatório "com marcação do molde por preencher (`{…}`)" deve sair 2.
- **Observado:** com `orgao: {…}`, `vincula: administracao`, `base_do_vinculo: {artigo}` e `situacao: vigente`, a regra `confirmado` apoiada nesse ato recebe `PASS`, exit 0.
- **Por que importa:** `base_do_vinculo` é o campo que obriga a pessoa a citar o que sustenta o vínculo. Um campo deixado por preencher libera o teto que a fatia veio impor.
- **Causa:** `_texto()` em `.agents/skills/sdd-kb/scripts/validate_kb.py` usa `PLACEHOLDER`, que só casa chaves com espaço dentro, `{MAIUSCULAS}` ou `{{…}}`. A docstring dela promete recusar "a {placeholder} left from the template", e o próprio `{placeholder}` passa.
- **Reprodução, da raiz do projeto:**
```
T=$(mktemp -d); K=.agents/skills/sdd-kb
cp -R $K/assets/example-kb-normativo $T/ex
printf 'domains:\n  ex:\n    name: ex\n    perfil: normativo\n    path: ex/\n' > $T/_index.yaml
F=$T/ex/fontes/fichas/ATO-FICTICIO-2026.md
sed -i.bak -e 's/^vincula: partes/vincula: administracao/' -e 's/^base_do_vinculo: null/base_do_vinculo: {artigo}/' -e 's/^situacao: recorrivel/situacao: vigente/' -e 's/^orgao: .*/orgao: {…}/' $F; rm $F.bak
sed -i.bak 's/id: NT2025002-151/id: ATO-FICTICIO-2026/' $T/ex/rules/UB12-10-CRT3.md; rm $T/ex/rules/*.bak
python3 -B $K/scripts/kb_normativo.py rule-map $T/ex
SDD_KB_HOJE=2026-10-10 python3 -B $K/scripts/validate_kb.py $T/ex $T/_index.yaml; echo "exit=$?"
```
  Esperado: `FAIL` nomeando `orgao` e `base_do_vinculo`, exit 2. Saiu `PASS`, exit=0.
- **Alcance:** as 10 marcações que o molde traz hoje nos campos do cabeçalho reprovam, testadas uma a uma. Numa leitura estreita ("só as marcações que estão no molde"), o AT-004 passaria. Reprovei porque o DEFINE escreve a marcação como `{…}` e esse valor literal passa.
- **Mesmo buraco no título:** o molde traz `# {ato}: {assunto em uma linha}`. Se a pessoa troca só o assunto, `{ato}` fica e a ficha passa com exit 0. O título não é campo obrigatório, então isso não viola o AT sozinho.
- **Conserto sugerido:** em `_texto()`, recusar qualquer `{…}` no valor (por exemplo `\{[^{}]*\}`), sem mexer no `PLACEHOLDER` global, que vale para as outras bases (AT-010). Somar as fixtures `{campo}` e `{…}`, também na cópia do starter. Para o título, basta trocar `{ato}` no molde por uma marcação com espaço.

**NAO_VERIFICADO**
- Windows (cp1252 e `\` no caminho): só rodei no macOS. BOM com CRLF foi testado e passa.
- Suíte inteira: fora do gate; o DEFINE a deixa para antes da publicação e para o CI da tag.
- Comportamento da IA no caso `ingerir-instrucao-no-ato`: conferi que o caso existe e o que ele espera, mas não rodei a skill com um modelo.
- Base legal citada nos textos: não reconferi nas fontes oficiais.

**EVIDÊNCIA** em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL/`:
- `AVAL-gate.log`
- `AVAL-sondas.log` (as linhas `[XXX]` são o A1)
- `AVAL-molde-fuzz.log`
- `AVAL-nao-regressao.log`
- `AVAL-sabotagens-traducao.log`
- `AVAL-achado-A1.log`

Nos logs, CPF e CNPJ de teste saem como `<DOC>`, e os caminhos temporários foram encurtados em `AVAL-sondas.log`, `AVAL-nao-regressao.log` e `AVAL-achado-A1.log`. Os scripts das sondas ficaram só em pasta temporária; a reprodução do A1 acima não depende deles.
>>>
