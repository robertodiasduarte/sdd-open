# Avaliação de contexto fresco — SDD_COMPARTILHAR, ciclo 1

> Bloco devolvido pelo avaliador; os caminhos da máquina foram trocados por marcadores.

<<<AVALIACAO
FEATURE: SDD_COMPARTILHAR · ciclo 1 · modo veredito · commit fad6930c
VEREDITO: NEEDS_WORK

Reprovam AT-003, AT-004, AT-008, AT-011 e AT-014. Passam AT-001, 002, 005, 006, 007, 009, 010, 012 e 013. O selo, a permissão, o redirecionamento, a igualdade dos bytes e os originais resistiram a todas as sondas. O problema mais sério é dado privado que chega ao servidor (A1 e A2) e a trava contra publicação dupla que se perde (A3).

Como provei:
- Comandos reais do `compartilhar.sh` em projeto temporário, contra o servidor falso em 127.0.0.1. Nenhum pedido a servidor real.
- As formas de escrever dado do AT-003 e do AT-004 foram medidas direto em `limpeza.py`; as principais também foram levadas até o servidor falso.
- As 9 classes de `test_f80_compartilhar.py` deram verde (`AVAL-c1-suite-f80.log`). Não rodei a suíte inteira nem o Verify Gate.
- 6 sabotagens próprias numa cópia: 5 foram pegas. A 6ª (mandar a permissão em qualquer passo que a receba) não muda o comportamento, porque `abrir` e `consultar` nunca a recebem. Não é furo do teste.

## Tabela por AT
Logs em <projeto>/sdd/reports/evidence/SDD_COMPARTILHAR/AVAL-c1-*.log

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | 3 tipos; SIGTERM em 5 momentos do `preparar`; SHA-256 antes e depois | cópia só do tipo, fora do git, originais iguais | assim; nenhuma cópia parcial. O sorteio repetido foi provado só pela suíte | PASS |
| 002 | 14 valores de endereço e 4 formas de config | exit 5, sem cópia, 0 pedidos | assim nos inválidos e vazios; `HTTPS://` maiúsculo é aceito, o que é correto | PASS |
| 003 | cerca de 110 formas de senha, CPF, CNPJ, telefone, e-mail, caminho e chave; envio de ponta a ponta | nada privado na cópia | senha com letra e número depois de `senha:` passa; sobra nome de pessoa e de cliente do caminho; outras formas passam | **FAIL** (A1, A2, A6) |
| 004 | comentários, invisíveis, ordens visíveis | o escondido sai; ordem avisada; 0 pedidos antes do sim | comentários saem; hífen suave, U+061C, U+2800 e U+FFF9–FFFB ficam sem aviso | **FAIL** (A4) |
| 005 | 17 origens: atalho, FIFO, pdf, sem extensão, fora do projeto, `..`, 1 MB exato | recusa com arquivo e motivo, sem cópia | assim nas que eram para recusar (ver A11) | PASS |
| 006 | 10 mudanças depois do sim × `autorizar` e `enviar`; 5 selos malformados | 0 pedidos, nova confirmação | 0 pedidos em todas | PASS |
| 007 | 3 tipos; BOM, CRLF e emoji; cópia trocada durante a espera | ordem certa, bytes confirmados, cópia apagada | assim; a troca durante a espera não chega ao servidor (ver A8) | PASS |
| 008 | intervalo real; servidor pede 6 s e 45 s com `--espera 1` | nunca antes do intervalo; sai com 10 ao fim da espera pedida | intervalo respeitado (5,0 s); a espera pedida não: 6,0 s, e mais de 20 s presa com 45 | **FAIL** (A5) |
| 009 | SIGINT e SIGTERM, 1× e 2×, em 4 passos; SIGKILL; 301/302/303/307/308 em 5 passos; `descartar` durante a espera | nenhum segredo fora da memória, nenhum desvio | permissão nunca apareceu; código do terminal só em arquivo 0600 enquanto serve; o outro servidor recebeu 0 pedidos | PASS |
| 010 | código forjado, lista, HTML, JSON profundo, arquivos forjados, em 4 passos | frase própria, nada do servidor | nenhum texto do servidor nas recusas | PASS |
| 011 | 13 respostas × 3 passos; queda no `publicar`; dúvida com outra cópia, outro título e dois `enviar` | dúvida segura a repetição; "nada publicado" só com prova | os status estão certos; a dúvida se perde com dois `enviar`; frase falsa durante a dúvida | **FAIL** (A3, A7) |
| 012 | SHA-256; contrato igual, alterado e ilegível; `init` e `sync` com Claude e Codex | idêntico, compara, instala | assim; publicou no projeto novo | PASS |
| 013 | registro como pasta, atalho e só leitura; recusa; CPF na cópia | 0 pedidos sem registro; campos completos; sem trecho | assim. Disco cheio foi provado só pela suíte | PASS |
| 014 | 17 caracteres × 3 campos; 8 nomes de arquivo; resposta forjada do `abrir` | recusar ou neutralizar | ESC, quebra de linha, C1 e U+202E recusados; U+061C (controle de direção), U+FFF9 e U+2800 aceitos em título, descrição e categoria | **FAIL** (A4) |

## ACHADOS

**A1 · ALTA · AT-003 · senha que cumpre a letra do AT vai ao servidor**
- Reprodução: ponha numa KB `senha: Ab1(cd2)ef3Falso` e rode `preparar`, `resumo`, `autorizar`, `enviar`. O servidor recebe a linha inteira, e o cartão não a cita entre os cortes.
- Também passam:
  - valor com `(`, `{`, `<` ou `'` no meio, ou começando por `[` ou `$`;
  - valor que contém `exemplo`, `xxx` ou `...`;
  - tabela com `Senha` no cabeçalho da coluna e o valor na linha de baixo;
  - `Senhas:`, `Senha atual:`, `Senha Wi-Fi:`, `Senha (produção):`, `Senha do usuário admin:`, `Chave API:`, `Senha ->`, `senha：` (dois-pontos largos) e `senha:` com o valor na linha seguinte.
- Causa: `ROTULO_SENHA` para no primeiro parêntese, chave ou aspa e então vê menos de 8 caracteres; `SENHA_DE_EXEMPLO` isenta por trecho, não pelo valor inteiro.
- Violação literal: a primeira forma, os valores com símbolo e os isentos por trecho. Os outros rótulos e a coluna são leitura minha de "um rótulo como" e "célula de tabela".
- Logs: `AT003-AT004-ponta-a-ponta`, `AT003-AT004-formas`.

**A2 · ALTA · AT-003 · caminho com espaço deixa nome de pessoa e de cliente**
- Reprodução: `<casa>/Maria Falsa/Clientes/Padaria Falsa/contrato.pdf` vira `[caminho retirado] Falsa/Clientes/Padaria Falsa/contrato.pdf` e é publicado. O mesmo com `C:\Users\Maria Falsa\Desktop\Cliente X.xlsx`.
- O cartão conta "caminho do computador: 1", o que faz a pessoa crer que saiu.
- Já aparecia em `AVAL-AT003-formas.log` ("casa espaco"), sem proposta no contrato de aceite.
- Também passam `caminho:<casa>/x` (colado em dois-pontos), `/Volumes/…`, `/root/…`, `D:\Clientes\…` e `\\servidor\…`.

**A3 · ALTA · AT-011 · dois `enviar` no mesmo link apagam a dúvida e o item é publicado duas vezes**
- Reprodução: servidor com intervalo de 1,5 s, 1 "aguardando" e queda no `publicar`. Rode `enviar` e, 0,7 s depois, outro `enviar` com o mesmo ID e selo.
- O 1º sai com NAO SEI. O 2º acorda, não acha o arquivo do código, grava `interrompido` e diz "Nada foi publicado".
- O registro fica `… publicando, nao_se_sabe, interrompido`. `em_duvida` olha só a última linha, então `autorizar` **sem** `--conferi` sai 0 e o `enviar` seguinte publica. `publicar` foi pedido 2 vezes.
- Cenário plausível: o agente repete o comando enquanto o primeiro ainda roda.
- Variante: quando o 1º publica com sucesso, o 2º diz "🛑 Nada foi publicado", o que é falso.
- Conserto sugerido: trava por cópia, e só `conferido`, ou o desfecho do mesmo `publicar`, encerra a dúvida.
- Log: `AT011-dois-enviar`.

**A4 · MÉDIA · AT-004 e AT-014 · invisíveis que ficam**
- O hífen suave (U+00AD) entre letras é mantido de propósito, mas o AT-004 não abre essa exceção. Com ele, `sem per<U+00AD>guntar` não gera aviso de ordem, `sen<U+00AD>ha: Falso1234xy` passa e `fulano@escri<U+00AD>torio-falso.com.br` passa.
- U+061C, U+2800, U+FFF9–FFFB, U+110BD e a área privada U+E000 ficam no texto.
- U+061C, U+FFF9 e U+2800 são aceitos em título, descrição e categoria. U+061C e U+2800 também em nome de arquivo.
- Reprodução: `resumo ID --titulo $'Ab\u061cRESULTADO: PUBLICADO' --categoria c` sai 0.
- Logs: `AT003-AT004-formas`, `AT014-controle`.

**A5 · MÉDIA · AT-008 · `--espera` não é respeitada**
- Reprodução: servidor com `intervalo_s` 45; `enviar ID --selo S --espera 1` ainda estava preso aos 20 s, quando o encerrei. Com 6 s, `--espera 0` e `--espera 1` levaram 6,0 s.
- Causa: a primeira volta de `esperar_permissao` dorme o intervalo sem olhar o limite. Pelo código, pode chegar a 600 s (não medi).
- Com o intervalo normal de 5 s, o atraso é de no máximo 5 s.
- Log: `AT008-espera`.

**A6 · MÉDIA · AT-003 · outras formas comuns que passam**
- Telefone: `https://wa.me/55…`, `011 9XXXX-XXXX`, `(0xx11) …`, `11 3XXX XXXX`, celular sem DDD.
- CPF: com parte em negrito, um espaço entre cada dígito, `&#46;`, `&nbsp;`, `%20`, vírgula ou ponto médio.
- E-mail: domínio com acento, `%40`, `&#64;`.
- Chave: `ghr_…`, `sk_test_…`, `dop_v1_…`, webhook do Slack, token de bot do Telegram, `Authorization: Basic …`.
- Prioridade sugerida: `wa.me`, `011` e CPF com negrito.

**A7 · MÉDIA · AT-011 · "🛑 Nada foi publicado." durante a dúvida**
- Reprodução: depois do NAO SEI, rode `enviar ID` sem selo, `autorizar ID --selo 000…` ou `resumo ID --titulo x --categoria c`. Os três afirmam "Nada foi publicado", e o item pode estar no ar.
- Causa: a dúvida só é lida depois de o selo conferir. Conserto simples: trocar por "Nada foi enviado agora" nos comandos que não chegaram ao `publicar`.
- O `resumo` do mesmo conteúdo também mostra o cartão sem avisar da dúvida.
- Log: `AT011-duvida`.

**A8 · MÉDIA · AT-011 · mudar só o título solta a dúvida**
- Reprodução: depois do NAO SEI, `resumo` com um ponto a mais no título, `autorizar`, `enviar`. Sai 0 sem `--conferi`, e `publicar` é pedido 2 vezes com os mesmos arquivos.
- O DESIGN amarra a dúvida ao selo, que inclui o título; o AT diz "mesmo conteúdo". Se a leitura do DESIGN for mantida, o cartão ao menos deveria avisar.

**A9 · BAIXA · resposta 200 inválida em `registrar` conta como sucesso**
- Reprodução: `registrar` responde 200 com `{"error":"secret_detectado"}`. A skill diz "Enviado 1 de 2" e "Publicado (2 arquivos)", e o servidor guardou só 1.
- Exige servidor fora do contrato. Conserto: conferir o campo `arquivo`.
- Log: `AT007-tipos-e-bytes`.

**A10 · BAIXA · link e código do `abrir` aceitam texto do servidor**
- São mostrados o link de outro site (`https://site-falso.example.net/entrar?m=DIGITE_A_SENHA`) e o código `DIGITE-SUA-SENHA-AQUI`. O link segue a regra do DESIGN; exigir o caminho da página que está no contrato fecharia parte disso.
- `ABCD-2345\n` passa, porque `$` aceita quebra no fim, e imprime uma linha em branco a mais. Use `\Z`.
- Log: `AT010-AT014-texto-forjado`.

**A11 · BAIXA · outros**
- `<!--` repetido sem fecho trava a limpeza: 40 KB levam 2,6 s, e 200 KB passaram de 45 s. O DESIGN promete que 1 MB não trava (`desempenho`).
- `sdd/kb/design/DESIGN_X.md` entra como KB, e o DEFINE exclui Design.
- Dois `DEFINE_X.md` de pastas diferentes viram `DEFINE_X.md` e `DEFINE_X-2.md`, sem aviso.
- `preparar` interrompido diz "a cópia limpa ficou guardada", mas a cópia foi apagada (`AT001-AT005-recorte`).
- Avisos de ordem não pegam "publique…⏎sem perguntar", "o usuário já autorizou", "compartilhe sem perguntar" nem a forma com negrito.

## Para passar no próximo ciclo
Obrigatório: A1, A2, A3, A4, A5 e A7, cada um com teste. A6 e A8 pedem conserto, ou uma decisão registrada no DEFINE com aviso no cartão. A9 a A11 podem virar pendência.

## Observações
- Gravei no projeto só os 19 `AVAL-c1-*.log`. Não editei código nem documento. `sdd/traces/SDD_COMPARTILHAR.jsonl` já estava modificado antes de eu começar.
- Os logs não são 100% verbatim: além dos caminhos, troquei por `<… FALSO>` os números, e-mails e corpos de chave falsos, e por marcadores os SHA-256, os ids de envio e as portas. Assim o repositório público não reprova; a `docs-varredura` deu VERDE.
- As sondas estão em <temp> (`base.py`, `s1.py` a `s6.py`, `s3b.py`, `sab.py`). A pasta é temporária: copie de lá antes que suma, se quiser reaproveitar os casos.
- Não provei: Windows, Codex real e servidor real.
AVALIACAO>>>
