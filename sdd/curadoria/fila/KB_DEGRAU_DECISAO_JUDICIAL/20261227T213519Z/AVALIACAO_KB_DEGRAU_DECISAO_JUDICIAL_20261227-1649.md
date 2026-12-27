<<<AVALIACAO
FEATURE: KB_DEGRAU_DECISAO_JUDICIAL · ciclo 2 · HEAD 27136476
VEREDITO: PASS (13 de 13 ATs; nenhum achado aberto; o A1 do ciclo 1 está fechado)

**Como provei**
- Escrevi um script de sondas novo a partir do DEFINE, sem usar os testes do build. Cada sonda copia o exemplo normativo, muda algo e confere o código de saída e a mensagem. Foram 419 conferências nomeadas, todas como esperado, mais 400 fichas com valores aleatórios, com 0 rastros de erro do Python.
- **Controle:** rodei as mesmas sondas no código do ciclo 1 (f73e304c). Deram 27 falhas, todas de marcação por preencher. As sondas pegam o A1, e a correção o fecha.
- Não há superfície visual e o `manual_fallback` é "—", então não há roteiro clicável.
- Código e documentos do projeto ficaram intactos (`git diff HEAD` vazio em `.agents`, `tests`, `scripts` e `sdd/features`). Só gravei os `AVAL-c2-*.log`.

**Verify Gate**
Rodei o `cmd` do DEFINE sem alteração: exit 0. Deu 10 aceitas e 26 rejeitadas no `gate.sh`, `publish-gate` verde, 66 unidades, 313 testes, 0 falhas e 0 pulados.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | decisão judicial e administrativa sem ficha e sem regra; solução de consulta sem ficha; pasta de fichas ausente; ficha em subpasta | 2 com id e arquivo; solução só WARN e 0 | igual | PASS |
| AT-002 | 3 tipos de ato × 3 vínculos × 3 situações × 3 status; orientação oficial em `confirmado` e `premissa` | `confirmado` só com administração + vigente; o resto 2 com regra, fonte e "premissa" | igual, 83 de 83 | PASS |
| AT-003 | ato superado × 3 vínculos × 3 status × regra aberta ou encerrada | aberta 2; encerrada 0, e `confirmado` só se obrigava a administração | igual, 18 de 18 | PASS |
| AT-004 | cada campo obrigatório ausente, vazio, com lista, com bloco e com 6 formas de marcação; cada marcação do molde deixada sozinha; datas, UTF-8, id, 80 e 81 linhas; 400 fichas aleatórias | 2 com arquivo e campo, sem `Traceback` | igual. `{…}`, `{artigo}`, `{}` e `Ato {n} de 2026` agora reprovam | PASS |
| AT-005 | CPF, CNPJ e CNPJ alfanumérico (maiúsculo e minúsculo) em 9 posições; 7 números de processo ou norma | 2 sem repetir o número; processo passa | igual | PASS |
| AT-006 | suspende e afasta: sem conflito, conflito com o ato, com a regra do ato, com outra fonte, regra inexistente, sem lista; interpreta e confirma | 2; 0; 0; 2; WARN; WARN; 0 | igual | PASS |
| AT-007 | apoio com 2 ids; 6 formas erradas; apoio fraco e apoio forte | ids na célula Fonte, 9 colunas; 2; o status depende só da `fonte` | igual | PASS |
| AT-008 | vinculada como fonte; Cosit como fonte e vinculada como apoio; `vinculada_a` errada (6 formas); em decisão judicial | 2 mandando trocar; 0; 2; 2 | igual | PASS |
| AT-009 | antes, no dia, no dia seguinte e com o relógio do sistema | WARN com id e data só depois do dia; sempre 0 | igual | PASS |
| AT-010 | 11 bases contra a 2.3.4 (342b6d9a), normal e `--strict`; RULE_MAP pelos dois geradores; 9ª coluna; exemplo novo e antigo; molde preenchido com e sem a nota final | idêntico; reprova; passa | 11 de 11 idênticas em saída, código e RULE_MAP; 0 arquivos mudados em `sdd/kb` e no motor; molde passa | PASS |
| AT-011 | ficha com e sem a frase dirigida à IA, com saída 0 e com saída 2; texto de `manutencao.md`; caso `ingerir-instrucao-no-ato` | saída e código idênticos; texto e caso presentes | igual | PASS |
| AT-012 | textos da skill; 222 mensagens provocadas contra a tabela de `como-falar.md`; validador 2.3.4 sobre o exemplo novo | 2 grupos, teto, molde, modos, traduções, 2.4.0 nos 3 arquivos, aviso de compatibilidade | Tudo presente. As 30 linhas da tabela foram provocadas. Só ficam fora dela mensagens de cabeçalho que já existiam. A 2.3.4 reprova mesmo o tipo novo | PASS |
| AT-013 | `classificada_por` e `classificada_em` ausentes, vazias, com marcação, irreais, de hoje e de amanhã; textos de Ingerir e Revisar | 2 com arquivo e campo; hoje passa; os textos mandam registrar | igual | PASS |

**Achado A1 do ciclo 1: fechado**
- A reprodução literal, que dava `PASS` com exit 0, agora dá exit 2 e nomeia `orgao` e `base_do_vinculo`.
- O título do molde (`# {o ato}: …`) deixado por preencher também reprova.
- A correção não mudou a saída das 11 bases.

**Sabotagens**
Rodei em cópia separada as 10 do DESIGN e mais 2: desfazer a correção do A1 e tirar o apoio do RULE_MAP. As 12 foram acusadas pelo teste do AT correspondente. Sem sabotagem, os 41 testes `test_f93_` passam.

**ACHADOS**
Nenhum.

**NAO_VERIFICADO** (nada disso é exigido pelo gate)
- Windows (cp1252 e `\` no caminho): só rodei no macOS. BOM com CRLF foi testado e passa.
- Suíte inteira: o DEFINE a deixa para antes da publicação e para o CI da tag.
- Comportamento da IA no caso `ingerir-instrucao-no-ato`: conferi que o caso existe e o que ele espera, mas não rodei a skill com um modelo.
- Base legal citada nos textos: não reconferi nas fontes oficiais. A skill avisa que a IN RFB 2.058/2021 e o Regimento do CARF não foram relidos em 2026-12-27.

**EVIDÊNCIA** em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL/`:
- `AVAL-c2-gate.log`
- `AVAL-c2-sondas.log`
- `AVAL-c2-controle-ciclo1.log` (as linhas `[XXX]` são o código antigo, não o atual)
- `AVAL-c2-achado-A1.log`
- `AVAL-c2-nao-regressao.log`
- `AVAL-c2-sabotagens-traducao.log`

Os logs não são todos verbatim: em `AVAL-c2-sondas.log`, CPF e CNPJ de teste saem como `<DOC>`, os caminhos temporários foram encurtados e cada saída foi cortada em 700 caracteres, sem a linha de base pendente de revisão; `AVAL-c2-controle-ciclo1.log` traz só as falhas e o resumo. `AVAL-c2-gate.log` é verbatim e, como os `DRIVE-gate-*.log`, traz na linha do pacote um caminho temporário do macOS (`/private/var/folders/…`), sem nome de usuário. Os scripts das sondas ficaram só em pasta temporária.
>>>
