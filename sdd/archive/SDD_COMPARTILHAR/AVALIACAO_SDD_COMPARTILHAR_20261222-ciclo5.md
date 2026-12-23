# Avaliação de contexto fresco — SDD_COMPARTILHAR, ciclo 5

> Bloco devolvido pelo avaliador, com os marcadores de caminho que ele mesmo usou. Conferência da lista fechada do AT-003, autorizada pelo Roberto em 2026-12-22.

<<<AVALIACAO
FEATURE: SDD_COMPARTILHAR · ciclo 5 · modo veredito (escopo fechado) · commit c5cd3ebb
VEREDITO: NEEDS_WORK

Só o AT-003 reprova, e agora pela lista fechada, não por formas de fora dela. G1, G2, G3, G5 e K1 a K4 passaram em todas as variações que testei. G4 e G6 prometem mais do que o código cumpre. Num envio de ponta a ponta, 4 senhas e 4 telefones escritos nessas formas chegaram ao servidor falso, e o relato disse "Tirado da cópia: nada".

Os consertos de junção, prazo de subida, prazo único e dois Ctrl-C funcionam, e a suíte acusa quando os desfaço.

**Como provei**
- Rodei comandos reais do `compartilhar.sh`, em projeto temporário, contra o servidor falso em 127.0.0.1. Não fiz nenhum pedido a servidor real.
- As listas de formas do AT-003 rodaram direto em `limpeza.py`, em LF e CRLF. Os casos principais foram até o servidor falso.
- A junção foi simulada pela marca, dentro do processo.
- As 9 classes deram verde: 84 testes, 1 pulado (o que só roda no Windows). Não rodei a suíte inteira nem o Verify Gate.

## Tabela por AT
Logs em <projeto>/sdd/reports/evidence/SDD_COMPARTILHAR/AVAL-c5-*.log

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | classe `Recorte` | verde | verde | PASS (pela classe) |
| 002 | classe `Configuracao` | verde | verde | PASS (pela classe) |
| 003 | G1 a G7 e K1 a K4 em lista, tabela, citação, cerca, CRLF e vários por linha; aviso; cartão; ponta a ponta | G sai, K fica, fim incerto é avisado, cartão diz os limites | G4 e G6 falham em formas do próprio texto; o cartão omite 2 limites | **FAIL** (E1, E2, E3) |
| 004 | classe `Limpeza` | verde | verde | PASS (pela classe) |
| 005 | link simbólico em 9 pontos de leitura e 8 de escrita; junção simulada em 5 níveis e na cópia já confirmada; pasta comum, OneDrive (3 marcas) e dedup | link e junção recusados, destino intacto; os outros aceitos | assim, com 0 pedidos | PASS (junção real não provada aqui) |
| 006 | classe `Selo` | verde | verde | PASS (pela classe) |
| 007 | arquivo de cerca de 900 KB a uns 40 KB/s e a uns 20 KB/s | publica | publicou em 31 s e em 57 s, sem repetir | PASS |
| 008 | servidor pede 6 s e 45 s com `--espera 1`; cabeçalho aos pingos | sai "aguardando", nunca antes do intervalo | saiu em pouco mais de 1 s, 0 consultas antes da hora; aos pingos, em 5,2 s | PASS |
| 009 | 1 sinal com o pedido preso (16 casos); classe `Envio` | permissão nunca fora da memória | assim | PASS |
| 010 | classe `Recusas` | verde | verde | PASS (pela classe) |
| 011 | `publicar` aos pingos; sinal no `publicar`; classe `SemResposta` | NAO SEI, sem repetir | 30,2 s e NAO SEI; sinal sai em até 0,04 s | PASS |
| 012 | classe `Pacote` | verde | verde | PASS (pela classe) |
| 013 | 2 sinais na espera, 12 casos; classe `Registro` | registro com o resultado | `iniciado, interrompido` em 12 de 12 | PASS |
| 014 | classe `Registro` | verde | verde | PASS (pela classe) |

**AT-003, item por item**

| Item | Casos | Fora do esperado |
|---|---|---|
| G1 | 792 | 0 |
| G2 (15 prefixos e PEM) | 700 | 0 |
| G3 (8 rótulos, 15 formas, 8 valores) | 5.520 | 0 |
| G4 | 10.560 | 672, em 4 formas (E1) |
| G5 | 308 | 0 |
| G6 | 1.584 | 25 (E2) |
| G7 (15 começos) | 5.190 | 173, todos com servidor escrito como número de IP (E4) |
| K1 a K4, sozinhos (K1 a K4) e depois de caminho (K2 a K4) | 6.708 | 0 |
| Aviso | 752 | 32, que considero fim claro (sugestão 1) |

Na ponta a ponta com as formas que funcionam, nenhum dado chegou ao servidor, todos os K chegaram, o CRLF saiu igual ao LF e os originais ficaram iguais.

## ACHADOS QUE VIOLAM O TEXTO DO AT

**E1 · ALTA · AT-003, G4 · senha passa em título numerado e em tabela com descrição longa, sem nada no relato**

O texto promete o rótulo "em qualquer ponto do cabeçalho da coluna, da primeira célula da linha ou de um título curto". Chegaram ao servidor:
- `## 2. Senha do banco`, com `Falso1234xy` embaixo. Também `### 1.2. Token da API`. Controles que saem: `## Senha do banco`, `### 1.2 Token da API` e `## 1) Senha`.
- `| DB_PASSWORD | Falso1234xy | banco de producao, usado pela folha e pelo portal do cliente |`. O mesmo com `access_token`. Controles que saem: a mesma linha com descrição curta, e `| Senha do banco | … |` com descrição longa.
- `> | access_token | Falso1234xy |`, tabela dentro de citação. Sem o `>`, sai.
- `Senha do portal` sublinhado com `------`, e o valor embaixo.

Causas em `limpeza.py`:
- `_titulo_de_senha` toma o "2. " por fim de frase.
- O rótulo no meio da primeira célula só vale em linha de até 12 palavras (`len(ln.split()) <= 12`).
- O `>` vira a primeira célula.
- `PULA` não reconhece o sublinhado do título.

Conserto sugerido: tirar a numeração antes de julgar o título; contar as palavras da primeira célula, não as da linha; tirar o `>` antes de separar as células; pular a linha de `---` ou `===`.

Dei ALTA porque título numerado e tabela de variáveis com descrição são comuns em documento técnico, e a pessoa não recebe aviso.

Logs: `AT003-G4-formas`, `AT003-G4-tabela-titulo`, `AT003-ponta-que-passa`.

**E2 · MÉDIA · AT-003, G6 · telefone com DDD fica inteiro, sem nada no relato**

O texto promete "com DDD, com ou sem +55, parêntese, espaço ou hífen". Ficam na cópia (N é dígito; os quatro primeiros exemplos chegaram ao servidor):
- Fixo sem o hífen: `NN NNNNNNNN` e `NNNNNNNNNN`. Também `NN-NNNNNNNN` e `NNNNNN-NNNN`.
- Dois números com barra, fixo ou celular: `(NN) NNNN-NNNN/NNNN` e `(NN) NNNNN-NNNN/NNNNN-NNNN`. É forma muito comum em cadastro.
- Encostado em ponto ou vírgula: `Tel.(NN) NNNN-NNNN` e `Padaria,(NN) NNNN-NNNN`.

Causa: `FONE` recusa `/`, `.`, `,` e `-` encostados, e `_fone_br` exige os dois separadores no fixo sem parêntese.

Conserto sugerido: aceitar os sinais encostados quando há parêntese ou o 9 do celular. Para o fixo de 10 dígitos sem separador, é melhor mudar o texto da G6, porque ele se confunde com código.

Logs: `AT003-G6-formas`, `AT003-G6-telefone`, `AT003-ponta-que-passa`.

**E3 · BAIXA · AT-003 · o cartão não diz todos os limites da lista**

O AT manda o cartão dizer "o que ela não garante", e o DEFINE repete "o cartão diz".
- Ele diz que não pega tudo e cita nome de pessoa, senha em frase ou formato incomum e frase que pode sumir.
- Não diz que `/users/nome` e `/media/nome/` ficam, nem que valor comum em coluna de senha ou token pode sair.

Conserto: duas linhas no cartão, ou tirar "o cartão diz" desses dois itens.

Log: `AT003-cartao`.

## ITENS AMBÍGUOS DA LISTA

- **E4 · BAIXA · G7, `\\servidor\` com número de IP.** `\\192.168.0.10\Clientes\Padaria Falsa\c.pdf` fica inteiro, com nome de cliente e sem aviso, e chegou ao servidor. O texto diz só `\\servidor\`; não contei para o veredito, mas é comum em rede de escritório. O conserto é aceitar dígito no começo do nome em `CAMINHO`.
- **G4, "com o valor da G3 embaixo".** Não diz se vale com mais texto junto. Ficam: `Falso1234xy (produção)` sob o título; célula de 4 ou mais palavras em coluna "API token"; valor depois de uma linha `Usuario: admin`; valor após 3 linhas em branco; `## Qual a senha?`.
- **G3 e G6 têm exceções não escritas.** Valor entre `< >`, `[ ]` ou `{ }` com cara de exemplo fica. Telefone terminado no número que todo exemplo usa também fica.
- **G6 contra K1.** Número de 11 dígitos que não é CPF, mas começa com DDD e 9, sai como telefone.

## AT-005: o teste do Windows
`test_at005_juncao_de_verdade` está correto na forma: cria a junção com `mklink /J` onde a skill gravaria, exige recusa e confere que o `.gitignore` de fora não mudou. Dois reparos, ambos BAIXA:
- Aceita qualquer saída diferente de 0, então uma falha por outro motivo também o deixaria verde. Convém conferir a mensagem.
- Só cobre a escrita. Falta uma junção em `sdd/kb/<pasta>`.

Só li esse teste; o resultado dele no Windows precisa vir do CI.

## Sabotagens numa cópia
A cópia sem mudança ficou verde em `Recorte` e `Limpeza`. A suíte acusou as 7:
- junção ignorada;
- OneDrive tratado como atalho;
- prazo de volta a 30 s;
- `sem_sinais()` retirado da espera (era o D5 do ciclo 4);
- rótulo só no começo da coluna;
- fim incerto sem aviso;
- cartão sem "não pega tudo" (quem pega é a classe `Selo`).

`test_at003_a_lista_fechada_do_define` não tem nenhuma das formas de E1 e E2. Por isso está verde.

## Achados do ciclo 4
D1, D2, D4 e D5 não se reproduzem nas formas originais. Em D3, data e norma ficaram em todas as frases. D6 ficou só em `/media/`, já declarado no DEFINE.

## SUGESTÕES (não reprovam)
1. `<caminho>/x.pdf, Falsa` deixa o nome sem aviso. O caminho acaba na extensão, então o fim é claro, mas avisar custaria pouco.
2. Formas fora da lista, comuns e perigosas: `JWT: Falso1234xy` (rótulo que não está na G3), `~/projetos/<cliente>/` em minúscula e `NN.NNNN.NNNN`. Vale pôr as três em "não garante".
3. Com link em `sdd` ou `sdd/compartilhar`, a recusa fala do registro de envio, não do atalho. É segura, mas confunde.
4. Com o prazo maior, um servidor parado no meio de um arquivo de 1 MB pode segurar o comando por minutos (até 3 tentativas). Deduzi do código, não medi.

## Decisão que cabe ao dono do projeto
A publicação estava autorizada só se desse verde, e não deu.
1. **Consertar E1 e a parte da barra e do sinal encostado em E2, ajustar o texto da G6 e o cartão, e pôr essas formas no teste da lista (recomendo).** São mudanças pequenas. A conferência seguinte pode ser só G4, G6, os K e a classe `Limpeza`.
2. **Estreitar G4 e G6 no DEFINE e no cartão até o que o código faz.** É mais rápido, mas uma senha sob título numerado continuaria indo a público sem aviso.

## Observações
- Gravei no projeto só os 30 `AVAL-c5-*.log`; não editei código nem documento.
- Os logs não são 100% verbatim: caminhos, números, e-mails, resumos e portas viraram marcadores. A `docs-varredura` deu VERDE e o gitleaks não achou nada neles.
- Sondas em <temp>/aval5/ (`g1.py`, `g2.py`, `sab.py` são novas).
- Não provei: junção real no Windows, Codex real e servidor real.
AVALIACAO>>>
