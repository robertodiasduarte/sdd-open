# Avaliação de contexto fresco — SDD_COMPARTILHAR, ciclo 2

> Bloco devolvido pelo avaliador; os caminhos da máquina foram trocados por marcadores.

<<<AVALIACAO
FEATURE: SDD_COMPARTILHAR · ciclo 2 · modo veredito · commit 65680aad
VEREDITO: NEEDS_WORK

Dos 11 achados do ciclo 1, 9 não se reproduzem mais; A1 e A2 voltam em formas novas. Reprovam:
- **AT-003**, nos dois sentidos. Os consertos passaram a apagar data, norma e número inválido, que o AT manda manter. E ainda sai nome de cliente em caminho com parênteses e senha em tabela.
- **AT-011**, só na letra e com gravidade baixa: `preparar` e `cortes` rodam junto com um `enviar`.

Os outros 12 ATs passam.

Como provei:
- Usei comandos reais do `compartilhar.sh`, em projeto temporário, contra o servidor falso em 127.0.0.1. Nenhum pedido foi a servidor real.
- As listas de formas do AT-003 e do AT-004 foram medidas direto em `limpeza.py`. As principais também foram levadas até o servidor falso.
- As 9 classes de `test_f80_compartilhar.py` deram verde. Não rodei a suíte inteira nem o Verify Gate.
- De 7 sabotagens numa cópia, a suíte pegou 6 (ver B7).

## Tabela por AT
Logs em <projeto>/sdd/reports/evidence/SDD_COMPARTILHAR/AVAL-c2-*.log

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | 3 tipos; SIGTERM em 5 momentos do `preparar`; SHA-256 antes e depois | cópia só do tipo, fora do git, originais iguais | assim; nenhuma cópia parcial. Sorteio repetido: só pela suíte | PASS |
| 002 | 14 endereços e 4 formas de config | exit 5, sem cópia, 0 pedidos | assim nos inválidos e vazios; `HTTPS://` maiúsculo é aceito, o que é correto | PASS |
| 003 | formas do ciclo 1, 25 formas de sobra, 25 de corte a mais; ponta a ponta; comparação com a versão anterior | dado sai; data, norma e número inválido ficam | as formas citadas em A1 e A2 saem; outras sobram; data, norma e número inválido somem | **FAIL** (B1, B2, B3) |
| 004 | comentários, invisíveis, ordens visíveis | o escondido sai; ordem avisada; 0 pedidos antes do sim | assim, inclusive U+00AD, U+061C, U+2800, U+FFF9 e U+E000 | PASS |
| 005 | 17 origens | recusa com arquivo e motivo, sem cópia | assim; Design em `sdd/kb/` e dois DEFINE iguais agora são recusados | PASS |
| 006 | 10 mudanças depois do sim × `autorizar` e `enviar`; 5 selos ruins | 0 pedidos, nova confirmação | 0 pedidos em todas | PASS |
| 007 | 3 tipos; BOM, CRLF e emoji; cópia trocada durante a espera | ordem certa, bytes confirmados, cópia apagada | assim | PASS |
| 008 | intervalo real; servidor pede 6 s e 45 s com `--espera 1`; retomada com intervalo de 3 s | nunca antes do intervalo; sai com 10 ao fim da espera | 5,0 s entre consultas; saiu em cerca de 1 s nos dois casos; a retomada consulta e publica; 0 consultas cedo | PASS (ver B8) |
| 009 | SIGINT e SIGTERM, 1× e 2×, em 4 passos; SIGKILL; 5 desvios × 5 passos | nenhum segredo fora da memória, nenhum desvio | permissão nunca apareceu; outro servidor recebeu 0 pedidos | PASS |
| 010 | código forjado, lista, HTML, JSON fundo, arquivos forjados, em 4 passos | frase própria, nada do servidor | assim | PASS |
| 011 | 13 respostas × 3 passos; dúvida com outra cópia, outro título e outro conteúdo; dois `enviar`; 8 comandos durante um `enviar` | dúvida segura a repetição; um comando por vez | a dúvida segura em todos os casos; o 2º `enviar` recebe EM ANDAMENTO; `preparar` e `cortes` rodam junto | **FAIL só na letra** (B4) |
| 012 | SHA-256; contrato igual, alterado e ilegível; `init` e `sync` | idêntico, compara, instala | assim; publicou no projeto novo | PASS |
| 013 | registro como pasta, atalho e só leitura; recusa; CPF na cópia | 0 pedidos sem registro; campos completos | assim. Disco cheio: só pela suíte | PASS (ver B6) |
| 014 | 17 caracteres × 3 campos; 8 nomes de arquivo; 9 respostas forjadas do `abrir` | recusar ou neutralizar | todos recusados | PASS |

## Achados do ciclo 1

| Achado | Agora |
|---|---|
| A1 senha | as formas citadas saem; sobram outras (B3) |
| A2 caminho com espaço | as formas citadas saem; sobra com parênteses e outros sinais (B2) |
| A3 dois `enviar` | não se reproduz; `publicar` pedido 1 vez |
| A4 invisíveis | não se reproduz |
| A5 espera | não se reproduz |
| A6 outras formas | as prioritárias (`wa.me`, `011`, CPF com negrito) saem |
| A7 "nada publicado" na dúvida | não se reproduz nos comandos citados; resta um caso raro (B5) |
| A8 mudar só o título | não se reproduz; o cartão avisa |
| A9 200 com erro em `registrar` | não se reproduz |
| A10 link e código | link de outra página recusado; `DIGITE-SUA-SENHA-AQUI` ainda é aceito como código (sugestão) |
| A11 outros | 200 KB de `<!--` em 1,0 s; o resto que citei também foi consertado |

## ACHADOS QUE VIOLAM O TEXTO DO AT

**B1 · ALTA · AT-003 · o conserto apaga data, norma e número inválido (regressão)**

O AT diz "shall manter número com dígito inválido, data, número de norma". A versão anterior (3875454f) mantinha todos os casos abaixo.
- **Depois de um caminho, a frase some.**
- `O modelo está em <casa>/fulano/modelo.docx e segue a Lei 14.133/2021, revista em 22/12/2026.` chega ao servidor como `O modelo está em [caminho retirado]`.
- O mesmo com `Veja <casa>/fulano/a.pdf sobre a IN RFB 2.121/2022`.
- O cartão só diz "caminho do computador: 1", então a pessoa não sabe que perdeu o texto.
- Causa: `_PASTA` aceita até 80 caracteres com espaço antes de qualquer barra, e a barra da data ou da norma conta. `_ULTIMO` também atravessa espaços até achar um ponto seguido de 1 a 5 letras ou números.
- **Número de 11 dígitos com dígito inválido, sem pontuação e começado por 0, vira telefone.**
- Em 2.000 CPFs falsos inválidos começados por 0: antes 0 cortados, agora 751.
- `Resolução 011 2024-2025` e `Contrato 015-2024-0001` também viram telefone.
- Causa: o ramo `0(?:xx)?[1-9][0-9]` de `FONE_OUTRO` não exige separador nem DDD real, e não olha se são anos.
- Conserto sugerido:
- parar o caminho na primeira extensão e só aceitar espaço dentro de pasta quando não houver data, norma ou vírgula no meio;
- no telefone com 0, exigir separador e DDD da lista, e excluir pares de anos.
- Logs: `AT003-corte-a-mais`, `AT003-antes-e-agora`.

**B2 · ALTA · AT-003 · caminho com parênteses ainda leva nome de cliente**
- `<casa>/fulano/Clientes (2024)/Padaria Falsa/c.pdf` chega ao servidor como `[caminho retirado] (2024)/Padaria Falsa/c.pdf`.
- `<casa>/fulano/Contrato (Padaria Falsa).pdf` chega como `[caminho retirado] (Padaria Falsa).pdf`.
- O cartão conta os dois como caminho retirado, o que dá falsa segurança.
- Também sobra com apóstrofo, colchete ou cifrão na pasta, e no último nome em minúscula ou com "da" (`padaria falsa`, `Padaria da Falsa`).
- B1 e B2 puxam para lados opostos. Uma saída é o cartão avisar "confira a linha N" sempre que a linha de um caminho tiver mais texto depois do corte.
- Log: `AT003-restos`.

**B3 · MÉDIA · AT-003 · senha "na coluna ou na linha de baixo" ainda passa**
- Coluna: `| Sistema | Nova senha |` com o valor na linha de baixo chega inteiro ao servidor. O mesmo, medido na limpeza, com `Login/Senha`, `A senha`, `🔑 Senha` e a célula `| Nova senha | valor |`. Causa: `COLUNA_SENHA` e a segunda metade de `ROTULO_SENHA` exigem que a célula comece pelo rótulo.
- Linha de baixo: `### Senha` ou `**Senha**` sem dois-pontos e o valor na linha seguinte.
- Leitura minha, menos literal: `Senha:` com linha em branco ou cerca de código antes do valor; `senha: <Falso1234xy>` e `senha: [Falso1234xy]`, tratados como lugar a preencher; `Usuario e senha: admin valor`.
- Log: `AT003-restos`.

**B4 · BAIXA · AT-011 · a trava não cobre todos os comandos**
- Com um `enviar` esperando, `preparar` e `cortes` saem 0. O AT diz que dois comandos ao mesmo tempo no projeto "shall not" rodar.
- Não achei dano: 0 pedidos a mais, e o `enviar` terminou certo. `trocar`, `resumo`, `autorizar`, `enviar` e `descartar` são barrados, e SIGKILL solta a trava.
- Conserto: incluir os dois na trava, ou o DEFINE dizer quais comandos ela cobre.
- Log: `AT011-trava`.

## SUGESTÕES (não reprovam)

**B5 · BAIXA · AT-011 · dois Ctrl-C quase juntos durante o `publicar`**
- Com 0,5 ms entre os dois, numa de 10 tentativas a tela disse "🛑 Nada foi publicado agora". A dúvida continuou no registro, e `autorizar` parou com 3.
- Conserto: ignorar novos sinais ao entrar em `nao_sei`.
- Num caso de 2× SIGTERM apareceu um traceback, sem segredo.

**B6 · BAIXA · AT-013 · o mesmo envio anota "iniciado" várias vezes**
- Se a espera acaba sem nenhuma consulta, `selo_anotado` não é gravado. Três chamadas deram `iniciado, iniciado, iniciado, publicando, publicado`, em vez de `retomado`.
- Log: `AT008-espera`.

**B7 · BAIXA · AT-011 · falta teste para a dúvida por tentativa**
- Troquei `abertas.discard(qual)` por `abertas.clear()` (qualquer desfecho solta todas as dúvidas) e a classe `SemResposta` continuou verde. O código de hoje está certo; falta o teste que o segure.
- Log: `sabotagens`.

**B8 · BAIXA · AT-008 · servidor lento passa da espera pedida**
- Com a resposta demorando 8 s, `--espera 1` saiu em 8,1 s. O teto de um pedido é `TEMPO_LIMITE`, 30 s.

**B9 · MÉDIA · corte exagerado de texto comum que o AT não protege por nome**
- `Use o decorador @app.route` e `marque com @pytest.fixture` viram `[e-mail retirado]`, comendo a palavra anterior. Causa: `EMAIL_ESCRITO` aceita espaço só antes do @. É regressão deste ciclo.
- A linha inteira some em `guarda o token; teste: test_r2_grava` e em `Nunca mostre o token.` + ` Veja: arquivo2024.md`, porque o rótulo atravessa `;` e `.`. Nos documentos deste repositório, a versão nova tira cerca de 11 linhas legítimas desse tipo.
- Tabela com coluna `Token` ou `Tokens` (design tokens, limites de modelo) perde as linhas com valor de letra e número. Isso cumpre a letra do AT; vale o cartão avisar.
- A rota web `/home/painel` também sai como caminho; já saía antes.

## Para passar no próximo ciclo
- Obrigatório: B1, B2 e B3, cada um com teste nos dois sentidos (o que sai e o que fica).
- B4: código ou texto do DEFINE.
- Recomendado junto, porque mexe nas mesmas expressões: B9. B5 a B8 podem virar pendência.

## Observações
- Gravei no projeto só os 26 `AVAL-c2-*.log`. Não editei código nem documento. `sdd/traces/SDD_COMPARTILHAR.jsonl` já estava modificado antes de eu começar.
- Os logs não são 100% verbatim: caminhos, números, e-mails, SHA-256, ids de envio e portas falsos foram trocados por marcadores, e um tempo em `AT008-espera` saiu mascarado ("1.<envio>"). A `docs-varredura` sobre eles deu VERDE.
- Sondas novas em <temp> (`s7.py`, `cmp2.py`, `sab.py`, `corre.py`). A pasta é temporária.
- Não provei: Windows, Codex real e servidor real.
AVALIACAO>>>
