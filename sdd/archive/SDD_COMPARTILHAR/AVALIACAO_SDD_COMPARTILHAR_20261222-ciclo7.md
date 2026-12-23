# Avaliação de contexto fresco — SDD_COMPARTILHAR, ciclo 7

> Bloco devolvido pelo avaliador, com os marcadores de caminho que ele mesmo usou. Última conferência, autorizada pelo Roberto em 2026-12-22 com a regra: só achado grave barra a publicação.

<<<AVALIACAO
FEATURE: SDD_COMPARTILHAR · ciclo 7 · modo veredito (escopo fechado) · commit 1359cf13
VEREDITO: NEEDS_WORK
MAIOR SEVERIDADE: MÉDIA

## Resumo
Os consertos pedidos no ciclo 6 funcionam:
- telefones separados por barra: 93.312 casos com dois números, 0 falhas;
- títulos marcados, com qualquer numeração ou ponto no meio: 0 falhas em cerca de 33 mil casos;
- servidor com pasta de 2 letras ou `c$`, e servidor por IP com pasta de 1 letra;
- a lentidão E6.

Nos 796 .md do projeto, as três versões dão resultado idêntico (103 cortes cada).

Reprova por três achados MÉDIOS:
- **F1 é regressão deste ciclo:** senha no formato mês e ano, ou `Nome(número)`, deixou de sair.
- **F2 é antigo:** fixo `NN NNNN-NNNN` fica quando uma das metades parece ano.
- **F3 é antigo:** `\\servidor\` por nome fica com pasta de 1 letra ou servidor de nome com 2 letras.

Os três têm conserto de uma linha. Testei-os numa cópia: resolvem os casos e não mudam nenhum dos 796 documentos.

## Como provei
- Sondas próprias, rodadas direto em `limpar()` das três versões, em LF e CRLF. Cada caso exige que o dado saia e que o relato traga o tipo.
- Contextos: lista, tabela, citação, cerca, crase, negrito e parêntese. Nem toda forma passou por todos.
- Regressão por sorteio contra c5cd3ebb e 67e84382: 240 mil textos de telefone e 180 mil de senha.
- Dois envios completos contra o servidor falso em 127.0.0.1.
- 12 logs em `<projeto>/sdd/reports/evidence/SDD_COMPARTILHAR/AVAL-c7-*.log`. `docs-varredura` VERDE; gitleaks não achou nada.

## Tabela por item

| Item | Casos | Fora do esperado |
|---|---|---|
| G4, corpo do título × marca (#, negrito, sublinhado, citação) | 44.460 | 0 |
| G4, 30 numerações × marca; numeração com ponto no corpo | 33.644 | 0 |
| G4, rótulos × marca | 15.210 | 60, todos `__palavra-passe__` (F4) |
| G4, linha simples, sem marca | 580 | 220 (S1) |
| G4, valor em cerca | 864 | 16, só com 4 brancos mais sublinhado mais cerca (S2) |
| G4, título em situações de borda | 60 | 18 (F4 e S2) |
| G4, tabela | 4.212 | 108, todos linha de tabela solta dentro de item de lista (artificial, não conto) |
| Mês/ano e `Nome(número)` como senha | 162 | 126 (F1) |
| G6, celular com e sem `+55` | 15.120 | 0 |
| G6, fixo comum com e sem `+55` | 9.280 | 0 |
| G6, fixo com começo 20NN / final 19NN ou 20NN | 900 / 1.200 | 120 / 240 (F2) |
| G6, fixo depois da palavra | 120.960 | 16.416, nas variantes com `0` colado antes do DDD (S3) |
| G6, barra, 2 números | 93.312 | 0 |
| G6, barra, 3 e 4 números | 12.000 | 172 (F4) |
| G6, depois do número de exemplo ou de número que não sai | 60 | 10 (F4) |
| G6, encostado em sinal ou palavra | 720 | 44 (F4) |
| G6, número de exemplo fica | 6 | 1 (F4) |
| G7, `\\servidor\` (14 servidores × 17 pastas × 25 contextos) | 11.900 | 5.516 (F3 e F4) |
| K2 a K4 em volta de telefone, título, régua e tabela | 1.083 | 28, todos fora das formas escritas em K2 (S4) |
| Texto comum | 86 | 22, sendo 6 novos em relação às duas versões (S4) |
| Documentos do projeto, 3 versões | 796 arquivos | 0 diferenças |

**Ponta a ponta**
- Formas novas prometidas: nenhum dado chegou, todos os K chegaram, CRLF igual ao LF, originais iguais.
- Formas de F1 a F3: chegaram ao servidor, e o relato disse "Tirado da cópia: nada".

## ACHADOS QUE VIOLAM O TEXTO DO AT-003

**F1 · MÉDIA · G3/G4 · REGRESSÃO: senha com forma de mês e ano, ou de `Nome(número)`, vai a público**

| Escrito | c5cd3ebb | 67e84382 | 1359cf13 |
|---|---|---|---|
| `**Senha:** Maio-NNNN`, `**Senha**: …`, ``Senha: `…` `` | sai | sai | fica, sem relato |
| `Senha do ERP: Outubro-NNNN` | não medi | não medi | fica |
| `\| Senha \| Outubro-NNNN \|`, coluna Senha, `## Senha` com o valor embaixo | sai | sai | fica, sem relato |
| `senha: Falso(NNNN)`, em todas as escritas | sai | sai | fica, sem relato |

- `senha: Maio-NNNN` simples ainda sai, porque o detector do pacote pega.
- **Causa:** a exceção nova em `_parece_senha` (`MES[/-]\d{2,4}$` e `[A-Za-z]{3,10}\(\d…\)$`).
- **Por que viola:** o valor tem 8 ou mais caracteres, com letra e número (G3, "com ou sem negrito e crase"). A própria K2 diz que a data "não vale logo depois de `senha:` e afins". O código faz o contrário do texto, e o teste `senha:` / `dez/2026` prende esse comportamento.
- **Por que MÉDIA:** a escrita do rótulo é a mais comum, mas só falha com esses dois formatos de valor.
- **Conserto:** tirar a parte do mês e limitar a outra a tipos de coluna (`CHAR`, `VARCHAR`, `NUMERIC`, `DECIMAL`, `INT`). O teste `senha:` / `dez/2026` precisa sair ou mudar junto. Se o dono preferir manter a data, a mudança é no texto da G3, da G4 e da K2, e a decisão é dele.

**F2 · MÉDIA · G6 · fixo `NN NNNN-NNNN` fica quando uma das metades começa por 19 ou 20 (já era assim)**
- `NN 20NN-NNNN`, `NN NNNN-20NN` e `NN-NNNN-19NN` ficam inteiros, sem relato, também em tabela. Com parêntese, `+55`, espaço nas duas separações ou a palavra "telefone" antes, saem.
- **Causa:** a última linha de `_fone_br` recusa se **uma** metade parece ano. A exceção de dois anos seguidos já é tratada linhas acima.
- **Por que MÉDIA:** a forma é promessa literal e comum em cadastro, mas só uma parte pequena dos números cai nela. O final sozinho pega 200 de cada 10.000, uns 2%. Numa lista longa de fixos sem parêntese, é provável que passe algum.
- **Conserto:** `return bool(m.group("s1")) and s2 in (" ", "-")`. `Resolução NNN 2024-2025` e `contrato fixo NN 2024-2025` continuam ficando.
- **Caso vizinho, muito raro:** `Tel: NN 20NN-20NN`, com as duas metades com cara de ano, saía no 67e84382 e agora fica.

**F3 · MÉDIA · G7 · servidor por nome com pasta de 1 letra, ou de nome curto (já era assim)**
- Ficam `\\servidor\D\Padaria Falsa\c.pdf` (também `\1\` e `\É\`) e `\\fs\Clientes\Padaria Falsa\c.pdf` (também `dc` e `s1`), com nome de cliente e sem relato. Por IP, a pasta de 1 letra já sai.
- **Causa:** `[\w.-]{2,60}\\(?=\w{2}|\w\$)`. A G7 promete `\\servidor\` "(nome ou número de IP)" sem mínimo de letras.
- **Conserto:** `[\w.-]{1,60}\\(?=\w)`. Efeito colateral a aceitar: mais comandos LaTeX com `\\` podem sair.

**F4 · BAIXA · casos raros (só o do YAML é regressão)**
- **Barra:** final de 4 dígitos seguido de número com DDD (`(NN) NNNN-NNNN/NNNN/NN NNNN-NNNN`) deixa o último. O relato marca "telefone" na linha. `FONE_MAIS` confunde `/NNNN/NN` com data. Também sobra número quando `NNNNNNNNN/NN` forma por acaso um CPF válido.
- **Barra sem espaço depois de número que não sai:** `(NN) 1234-5678/NNNNNNNNNNN` deixa o celular.
- **Sublinhado de itálico encostado:** `_NN NNNNN-NNNN_`, `_Telefone:_ NNNNNNNNNN` e `_\\servidor\…_` ficam. Também `22/12/2026,NN NNNNN-NNNN`, sem espaço.
- **`+55 NN 91234-5678` sai**, embora a G6 diga que o número de exemplo fica (`FONE_FORA`).
- **`__Palavra-passe__` como título:** não é visto se o arquivo não tem outra palavra de segredo, porque `passe\b` falha antes de `_`.
- **Sublinhado de 1 ou 2 traços** (`Senha` / `--`) e `**Senha do Dr. Falso**:` com os dois-pontos fora do negrito.
- **Regressão contra 67e84382:** arquivo que começa com `---` e cujo próximo `---` sublinha um título de senha. É tomado por cabeçalho YAML. Ambíguo e raro.
- **Pasta que começa por `(`, `[` ou `$`** em `\\servidor\`.

## Regressões que não contam como violação
- `ramal NNNNNNNNNN` e `fixo NNNNNNNNNN` sem dois-pontos saíam no 67e84382 (não no c5cd3ebb) e agora ficam. São 118 das 129 formas do sorteio de telefone. As palavras não estão na G6.
- As outras 11 são pares de anos (F2) ou textos com vários números colados, sem forma comum.
- `## Senha`, linha em branco, `---`, valor: saía no 67e84382 e agora fica. A lista só promete traço encostado, e a mudança foi pedida no ciclo 6.

## SUGESTÕES (não reprovam)
1. **S1:** linha simples, sem marca, com ponto no meio (`II. Senha do banco`, `Senha do Dr. Falso`, `Qual a senha?`) não vale como título. Escrever na G4 que, sem marca, o ponto faz dela uma frase.
2. **S2:** 4 brancos divididos em volta de uma cerca, mais sublinhado, passam do limite. Valor em `1. valor` ou `- [ ] valor` fica.
3. **S3:** `Telefone 0NNNNNNNNNN` com o zero colado fica. NBSP e traço largo no lugar de espaço e hífen também; são comuns em texto colado do Word.
4. **S4, cortes a mais novos, BAIXA:** `SKU-NN-NNNN-NNNN`, `item NN. NNNN NNNN`, `contato por processo: NNNNNNNNNN`, `\\textbf\it`, e o dia em `telefone/22/dez/2026`. Nenhum apareceu nos 796 documentos.

## TEMPO
- Expressões novas sozinhas, 50 repetições de 1 MB com 4 finais: pior 0,26 s.
- `limpar()` inteiro, 1 MB, 9 molduras: quase tudo abaixo de 4 s. A linha larga de tabela (E6) caiu para 1,3 s em 1.000 KB.
- Duas lentidões, iguais nas três versões: `| meu_token |` seguido de 1 MB de hifens passa de 90 s, e de `9.9` repetido leva 33 s. São artificiais e anteriores; não contam.
- Centenas de `\\IP\x\` colados numa linha só fazem a limpeza desistir (`NaoEstabiliza`), em vez de copiar. É artificial e falha para o lado seguro.

## SABOTAGENS
Numa cópia fora do projeto, com os 20 casos `test_at003` de `Limpeza`. Sem mudança: verde. De 13 sabotagens, 10 foram acusadas:
- lista de barras, DDD no segundo número, data depois da barra;
- ponto em título marcado, título em negrito ou sublinhado;
- servidor por nome, régua solta, cabeçalho YAML, mês/ano, palavra que anuncia telefone.

Três ficaram verdes, ou seja, faltam no teste (BAIXA):
- servidor por IP com pasta de 1 letra;
- palavra colada no parêntese (`Telefone(NN) …`);
- dois anos seguidos depois da palavra "telefone".

## Caminho recomendado
Aplicar os três consertos de uma linha (F1, F2, F3), ajustar o teste `senha:` / `dez/2026` e pôr no teste da lista: os valores de F1 em negrito, crase e tabela; fixo com metade 20NN; pasta de 1 letra e servidor de 2 letras; e os três buracos das sabotagens. F4 pode ser consertado junto ou virar limite escrito, por decisão do dono.

## O QUE NÃO PROVEI
- Servidor real, Windows e Codex.
- G1, G2, G5 e o resto da G7, fora do escopo.
- Suíte inteira e Verify Gate. Os três consertos sugeridos não passaram pela suíte, só pelas minhas sondas e pelos 796 documentos.

**Sobre os logs:** trocam dados falsos por marcadores, cortam linhas em 330 caracteres e listam só parte dos exemplos; os totais são completos. `AT003-tempo` e `sabotagens` foram gravados da saída de execuções já terminadas. O código 0 do primeiro foi lido da execução; o do segundo não foi capturado, e eu o escrevi porque a sonda chegou ao fim. Os logs de regressão trazem uma semente de cada sorteio; as outras foram só lidas na tela. Não editei código nem documento e não fiz commit; os 12 logs estão sem commit. As sondas estão em `<temp>/aval7/`.
AVALIACAO>>>
