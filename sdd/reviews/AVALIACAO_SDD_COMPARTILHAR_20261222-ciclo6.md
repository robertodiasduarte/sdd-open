# Avaliação de contexto fresco — SDD_COMPARTILHAR, ciclo 6

> Bloco devolvido pelo avaliador, com os marcadores de caminho que ele mesmo usou. Conferência curta (G3, G4, G6, G7 por IP, K1 a K4 e cartão), autorizada pelo Roberto em 2026-12-22.

<<<AVALIACAO
FEATURE: SDD_COMPARTILHAR · ciclo 6 · modo veredito (escopo fechado) · commit 67e84382
VEREDITO: NEEDS_WORK

## Resumo
Os consertos do ciclo 5 funcionam nas formas em que foram pedidos. Passaram sem falha a G3, as tabelas da G4, os títulos com numeração comum (`2.`, `1.2.`, `2)`, `a)`), o sublinhado, a citação e até 4 linhas em branco. O cartão está completo, e os K ficam, com ressalvas BAIXAS. Nos 796 .md de `sdd/kb`, `sdd/features` e `docs`, a limpeza de c5cd3ebb e a de 67e84382 dão resultado idêntico.

O que reprova é a frase nova da G6, "o segundo número depois de uma barra sai junto". Ela só vale quando o segundo número vem sem DDD ou com o DDD entre parênteses. Na forma `NN NNNN-NNNN / NN NNNN-NNNN`, o conserto **piorou**: antes os dois números saíam, agora o segundo fica. Há também furos MÉDIOS em G4, G6 e G7.

## Como provei
- As sondas são próprias e rodaram direto em `limpeza.py`. Cada forma G foi testada em LF e CRLF, com exigência de o dado sair e de o relato trazer o tipo do corte. Nem toda forma passou por todos os contextos (lista, tabela, citação, cerca).
- Fiz dois envios completos com os comandos reais contra o servidor falso em 127.0.0.1.
- Não rodei a suíte inteira nem o Verify Gate. `Limpeza` e `Selo` rodaram verdes numa cópia do commit.
- Logs em `<projeto>/sdd/reports/evidence/SDD_COMPARTILHAR/AVAL-c6-*.log` (9 arquivos). A `docs-varredura` deu VERDE e o gitleaks não achou nada.

## Tabela por item

| Item | Casos | Fora do esperado |
|---|---|---|
| G3, 8 rótulos em 18 escritas e 7 contextos | 48.384 | 0 |
| G3, lugar a preencher fica | 144 | 0 |
| G4, título e valor embaixo (22 títulos, 0 a 4 brancos) | 84.480 | 0 |
| G4, valor dentro de cerca | 192 | 0 |
| G4, tabela | 36.288 | 0 |
| G4, numeração de outros jeitos | 84 | 56 (E3) |
| G4, título com ponto dentro, ou pergunta sem `#` | 18 | 14 (E3) |
| G6, celular / fixo nas formas escritas na lista | 1.840 / 4.160 | 0 / 0 |
| G6, fixo logo depois de "telefone", "fone", "tel.", "celular", "contato" e afins (11 escritas) | 1.056 | 0 |
| G6, dois números com barra | 9.600 | 1.400 (E1) |
| G6, três números com barra | 80 | 80 (E2) |
| G6, encostado em palavra ou sinal | 158 | 40 (E2) |
| G6, vários na linha / número de exemplo fica | 28 / 3 | 0 / 0 |
| G7, servidor por IP | 1.008 | 448, todos com pasta de 1 ou 2 letras ou `c$` (E4) |
| K1 | 944 | 0 |
| K2 a K4 em volta de telefone, senha e régua | 299 | 5, todos `dez/NNNN` sozinho sob rótulo de senha (E5) |
| K2 a K4 depois de caminho | 195 | 0 |
| Texto comum (datas, códigos, valores, versões, tabelas técnicas) | 45 | 13, sendo 9 novos (E5) |
| Documentos do projeto, antes e depois | 796 arquivos | 0 diferenças, 103 cortes nos dois |
| Cartão | 9 itens | 0 |

**Ponta a ponta**
- Com as formas que funcionam: nenhum dado chegou ao servidor, todos os K chegaram, o CRLF saiu igual ao LF e os originais não mudaram.
- Com as formas de E1 a E4: os dados chegaram ao servidor. O relato trouxe só "telefone", nas duas linhas em que o primeiro número saiu, e nada nas outras.

## ACHADOS QUE VIOLAM O TEXTO DO AT-003

**E1 · ALTA · G6 · o segundo número com DDD, depois da barra, vai a público (e é regressão)**

N é dígito:

| Escrito | c5cd3ebb deixava | 67e84382 deixa |
|---|---|---|
| `NN NNNN-NNNN / NN NNNN-NNNN` | nada | `[telefone retirado] NNNN-NNNN` |
| `(NN) NNNN-NNNN / NN NNNN-NNNN` | nada | `[telefone retirado] NNNN-NNNN` |
| `(NN) NNNN-NNNN/NN NNNN-NNNN` | os dois | o segundo |
| `(NN) NNNNN-NNNN/NNNNNNNNNNN` (celulares) | os dois | os dois, sem nada no relato |
| `NN-NNNN-NNNN/NN-NNNN-NNNN` | os dois | os dois, sem nada no relato |

- **Causa:** em `FONE`, o trecho depois da barra não aceita DDD.
- Com `/ 11 3456-…`, a alternativa `[0-9]{1,4}` engole só o "11" e deixa o resto sem DDD, que nenhuma outra regra pega.
- Com o DDD colado ou com hífen, a expressão inteira recusa, e o primeiro número também fica.
- **Conserto sugerido:** aceitar `(?:\+?55[ .-]?)?(?:\(?0?[1-9][0-9]\)?[ .-]{0,2})?` antes do segundo número. Fazer a alternativa curta recusar quando vem espaço e mais dígitos.
- **Por que ALTA:** é escrita comum em cadastro, a lista a promete por extenso e o conserto piorou o que funcionava. Atenuante: nas três primeiras linhas o relato marca "telefone" na linha, mas não diz que sobrou número.
- **Log:** `AT003-G6-barra`.

**E2 · MÉDIA · G6 · telefone com DDD fica inteiro, sem nada no relato (já era assim no c5cd3ebb)**
- Três números com barra sem espaço: `(NN) NNNN-NNNN/NNNN-NNNN/NNNN-NNNN`. O `*` foi escrito para repetir, mas `(?!/[0-9])` impede a repetição. Com espaços em volta da barra, sai.
- Barra e palavra: `(NN) NNNNN-NNNN/WhatsApp`, `/Maria`, `/ramal NN`.
- Palavra colada no parêntese: `Telefone(NN) NNNN-NNNN`, `Fone(NN) …`.
- Mais raros: `…-NNNN-maria` em minúscula, `…-NNNN,NNNN-NNNN` sem espaço, `…-NNNNramal`, `…-NNNN_Maria`.
- **Conserto sugerido:** tirar `/[0-9]` da recusa interna. Aceitar letra antes de `(NN)`. Quando há parêntese ou o 9 do celular, aceitar `/` seguido de letra.

**E3 · MÉDIA · G4 · título curto com ponto que não é fim de frase (já era assim)**

Fica a senha sozinha embaixo de:
- `## II. Senha do banco`, `IV.`, `XII.`, `## Passo 1. Senha`, `## Anexo A. Token`, `## 2.a. Senha`, `## 1a. Senha`;
- `## Senha do Dr. Falso`, `## Senha do sist. ERP`;
- `**Qual a senha?**` e `Qual a senha?` sublinhado; só o título com `#` foi consertado.

A lista diz "título curto (com numeração, …)" sem limitar o tipo de numeração. `NUMERACAO` só conhece número arábico (até 5 níveis) e uma letra.
- **Conserto sugerido:** em linha com `#`, em negrito inteiro ou sublinhada, não aplicar a regra do ponto; as 8 palavras já limitam. Se não quiser isso, escrever na G4 quais numerações valem.

**E4 · MÉDIA · G7 · servidor por IP com pasta de 1 ou 2 letras (já era assim)**
- `\\NNN.NNN.N.NN\RH\Padaria Falsa\c.pdf` fica inteiro, com nome de cliente e sem aviso. O mesmo com `\TI\`, `\D\` e `\c$\`. Com 3 letras ou mais, sai.
- **Causa:** `(?=\w{3})` no fim de `CAMINHO`. O servidor por nome tem o mesmo furo; está fora do escopo deste ciclo, mas é o mesmo conserto.
- **Conserto sugerido:** com IP, aceitar `(?=\w)`. Com nome, `(?=\w{2}|\w\$)`, conferindo antes se não corta texto com `\\`.

**E5 · BAIXA · cortes indevidos novos, raros**

Nenhum apareceu nos 796 documentos.
- **Régua:** linha curta sem ponto final que fala de senha, depois `---`, depois uma linha de uma palavra só. Exemplos: `Guarde bem a senha` / `---` / `arquivo2024.md`; também o fim do cabeçalho `title: senha` / `---`. `PULA` trata a régua como sublinhado mesmo com linha em branco antes dela. Conserto: só pular `---` quando a linha logo acima não está em branco.
- **"fixo" não é só telefone:** `contrato fixo 12 2024-2025` e `Valor fixo: NNNNNNNNNN` saem como telefone. `FONE_DITO` faz a exceção dos dois anos seguidos deixar de valer. Conserto: exigir "telefone fixo" ou "fixo:", e checar os anos antes.
- **Dicionário de dados:** em linha longa, `| access_token | VARCHAR(NNN) | …` agora sai. É próximo do limite declarado ("valor que não é segredo"), então não conto como violação.
- **`dez/NNNN` sozinho sob rótulo de senha** sai. K2 e o limite declarado se contradizem aqui, e 3 dos 5 casos já eram assim.

## TEMPO
- `FONE`, `FONE_DITO`, `NUMERACAO` e `PULA`: 720 medições com até 1 MB, nenhuma acima de 1 s.
- `limpar()` inteiro: 30 textos de 1 MB, nenhum acima de 5 s.
- **E6 · BAIXA · lentidão nova, fora das quatro expressões e do texto do AT-003.** Em `_senha_em_outra_linha`, `len(ln.split())` agora roda uma vez por célula. Uma única linha de tabela com `meu_token` na primeira célula e milhares de células de 4 palavras cresce com o quadrado:

| Tamanho | 67e84382 | c5cd3ebb |
|---|---|---|
| 100 KB | 3,9 s | 0,13 s |
| 400 KB | 87 s | 0,6 s |
| 1.000 KB | mais de 120 s (cortei) | 1,7 s |

É entrada artificial. O conserto é calcular `curta = len(ln.split()) <= 12` uma vez, antes do `any`.

## CARTÃO
Passa. Diz que não pega tudo e cobre os limites da lista. "Tabela HTML", "sem rótulo" e "valor com mais texto" entram em "formato incomum".

## SABOTAGENS
Numa cópia fora do projeto, com `Limpeza` e `Selo`: sem mudança, verde. As 12 sabotagens foram acusadas:
- numeração, sublinhado, linhas em branco, `>` da citação, descrição longa e interrogação no título;
- segundo número da barra, sinal encostado, palavra "telefone" e servidor por IP;
- as duas linhas novas do cartão.

As 10 da limpeza caem em `test_at003_a_lista_fechada_do_define`; as 2 do cartão, em `test_at006_o_cartao_diz_o_que_a_pessoa_precisa`. O teste da lista não tem nenhuma forma de E1 a E4, e por isso está verde. Do segundo número com DDD, ele só cobre o DDD entre parênteses.

## SUGESTÕES (não reprovam)
1. Escrever na G6 o que é "logo depois" e "afins". Hoje ficam os fixos só com números depois de `Telefone comercial:`, `Telefone do cliente:`, `Telefone nº`, `Telefone =`, `"telefone":`, `Fone/fax:` e `Telefax:`.
2. Dizer na G6 que o separador é espaço ou hífen. `NN.NNNN.NNNN` e `NN-NNNN NNNN` ficam, e a lista fala só em "separador".
3. Aceitar `(NN) N-NNNN-NNNN` e `(NN) NNNNN - NNNN`, que ficam na cópia.

## Caminho recomendado
Consertar E1, E2, E4, E6 e a régua de E5, que são mudanças pequenas. Em E3, consertar ou escrever na G4 quais numerações valem; se for estreitar a lista, a decisão é do dono do projeto. Pôr no teste da lista a matriz "forma do 1º número × forma do 2º × barra com e sem espaço": foi a falta dela que deixou a regressão passar. A próxima conferência pode ser só G4 (títulos), G6, G7 com `\\` e a comparação dos 796 documentos.

## O QUE NÃO PROVEI
- Servidor real, Windows e Codex.
- G1, G2, G5 e o resto da G7, fora do escopo.
- Suíte inteira e Verify Gate.
- O tempo exato de E6 em 1 MB.

**Observações sobre os logs:** trocam dados falsos, caminhos e portas por marcadores, e cortam linhas acima de 330 caracteres. As listas de falhas mostram até 40 ou 60 exemplos distintos por item; os totais são completos. `AT003-tempo` e `sabotagens` foram gravados da saída de uma execução já terminada, e o `[exit=0]` deles foi escrito por mim: para `AT003-tempo` e para `sabotagens`, o código 0 informado é o do comando em segundo plano (com `tee`). Não editei código nem documento e não fiz commit. As sondas estão em `<temp>/aval6/`.
AVALIACAO>>>
