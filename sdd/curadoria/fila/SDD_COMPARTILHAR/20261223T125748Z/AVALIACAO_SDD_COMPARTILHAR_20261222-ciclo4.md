# Avaliação de contexto fresco — SDD_COMPARTILHAR, ciclo 4

> Bloco devolvido pelo avaliador, com os marcadores de caminho que ele mesmo usou. Ciclo extra, autorizado pelo Roberto em 2026-12-22.

<<<AVALIACAO
FEATURE: SDD_COMPARTILHAR · ciclo 4 · modo veredito · commit cf8e19aa
VEREDITO: NEEDS_WORK

Só o AT-003 reprova. C1, C2 e C3, nas formas citadas no ciclo 3, não se reproduzem mais. Mas os três voltam em formas vizinhas e comuns, e duas delas saem **sem nada no relato**:
- senha ou token em coluna "API token" ou "access_token", ou embaixo de um título como "### Senha atual";
- nome de cliente depois de travessão ("Padaria – Falsa").

A terceira forma, data e norma que somem depois de um caminho, agora sai com aviso. Mesmo assim o AT diz "shall manter".

Os outros 13 ATs passam. A troca do prazo por linha de execução está correta em Ctrl-C, SIGTERM, permissão e duplicação. O único efeito ruim que achei é um envio de arquivo grande em internet lenta (D4, BAIXA).

**Como provei**
- Usei comandos reais do `compartilhar.sh`, em projeto temporário, contra o servidor falso em 127.0.0.1. Nenhum pedido foi a servidor real.
- As listas de formas do AT-003 rodaram direto em `limpeza.py`. Os casos principais foram levados até o servidor falso.
- As 9 classes de `test_f80_compartilhar.py` deram verde (77 testes). Não rodei a suíte inteira nem o Verify Gate.
- Fiz 7 sabotagens numa cópia: a suíte pegou 6 (ver D5).

## Tabela por AT
Logs em <projeto>/sdd/reports/evidence/SDD_COMPARTILHAR/AVAL-c4-*.log

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | 3 tipos; sorteio repetido 3 vezes; SIGTERM em 5 momentos; SHA-256 antes e depois | cópia só do tipo, fora do git, originais iguais, outro id | assim; a cópia existente ficou igual | PASS |
| 002 | 14 endereços e 4 formas de config | exit 5, sem cópia, 0 pedidos | assim; `HTTPS://` maiúsculo é aceito, correto | PASS |
| 003 | sondas do ciclo 3, mais 41 caminhos, 43 datas e normas em 4 frases, 27 rótulos em 7 formas; ponta a ponta | dado sai; data e norma ficam; fim incerto é avisado | segredo e nome de cliente chegam ao servidor sem aviso; data e norma somem | **FAIL** (D1, D2, D3) |
| 004 | comentários, invisíveis, ordens visíveis | o escondido sai; ordem avisada; 0 pedidos antes do sim | o escondido saiu na sonda e no servidor; aviso da ordem e 0 pedidos vistos pela suíte | PASS |
| 005 | 17 origens fora ou no limite do recorte | recusa com arquivo e motivo, sem cópia | assim | PASS |
| 006 | 10 mudanças depois do sim × `autorizar` e `enviar`; 5 selos ruins | 0 pedidos, nova confirmação | 0 pedidos em todas | PASS |
| 007 | 3 tipos; BOM, CRLF, emoji; troca durante a espera | ordem certa, bytes confirmados, cópia apagada | assim | PASS (ver D4) |
| 008 | intervalo real; servidor pede 6 s e 45 s; resposta em 8 s; cabeçalho aos pingos; retomada | nunca antes do intervalo; código 10 ao fim da espera | 5,0 s entre consultas, 0 cedo; `--espera 1` saiu em 1,3 s, e em 5,6 s com servidor lento ou aos pingos | PASS |
| 009 | 1 e 2 sinais em 4 passos; sinal com o pedido preso (16 casos); SIGKILL; 5 desvios × 5 passos | permissão nunca fora da memória, nenhum desvio | assim; o outro servidor recebeu 0 pedidos | PASS |
| 010 | código forjado, lista, HTML, JSON fundo, em 4 passos | frase própria, nada do servidor | assim | PASS |
| 011 | 13 respostas × 3 passos; pingos em 4 passos; pedido abandonado; dúvida; trava; 2× Ctrl-C em 10 distâncias | dúvida segura; um comando por vez; nada duplicado | assim | PASS |
| 012 | SHA-256; contrato igual, alterado e ilegível; `init` e `sync` | idêntico, compara, instala | assim; publicou no projeto novo | PASS |
| 013 | registro como pasta, atalho e só leitura; recusa; 2 sinais em 12 casos | 0 pedidos sem registro; campos e resultado | assim. Disco cheio: só pela suíte | PASS |
| 014 | 17 caracteres no título; 8 nomes de arquivo; respostas forjadas; 10 endereços de página | recusar ou neutralizar; avisar outro endereço | assim; aviso no `autorizar` e no AGUARDANDO | PASS |

**`com_prazo` em detalhe**
- **Ctrl-C e SIGTERM:** com o pedido preso no cabeçalho ou no corpo, sai em menos de 0,1 s, sem ruído. No `publicar` diz NAO SEI; nos outros, INTERROMPIDO.
- **Pedido abandonado:** o servidor concluiu o pedido depois do prazo. `criar-rascunho` e `publicar` não repetem. `registrar` repete o mesmo arquivo, e houve 1 publicação só. Essa sonda usou o prazo encurtado para 2 s.
- **Permissão:** não apareceu em saída, projeto nem pasta temporária.

## Achados anteriores

| Achado | Agora |
|---|---|
| C1 data e norma depois de caminho | as 13 frases do ciclo 3 ficam, com aviso. **Volta em outras formas (D3)** |
| C2 nome em pasta com "Ltda.", "S.A.", "Dr.", vírgula | não se reproduz. **Volta com travessão, dois espaços e "+" (D2)** |
| C3 coluna de token | as 5 formas citadas saem. **Volta com "API token", "access_token" e títulos (D1)** |
| C4 outros começos | `D:/`, `~/Clientes`, `$HOME/`, `%USERPROFILE%` saem. Sobram `/users` minúsculo (declarado no BUILD_REPORT) e celular de 12 dígitos sem separador |
| C5 cabeçalho aos pingos | não se reproduz: `consultar` 5,6 s, `publicar` 30,2 s com NAO SEI |
| C6 dois Ctrl-C na espera | não se reproduz em 12 de 12 |
| B1 a B9 (repeti as sondas) | não se reproduzem nas formas originais; `/home/painel` ainda sai, com aviso |

## ACHADOS QUE VIOLAM O TEXTO DO AT

**D1 · ALTA · AT-003 · senha e token passam na coluna e na linha de baixo, e o relato não diz nada**
- Chegam inteiros ao servidor:
- `| Sistema | API token |` com o valor na linha da tabela; o mesmo com `access_token` e `GitHub token`;
- `### Senha do banco de dados`, `**Senha atual**` e `### Senha (produção)`, com o valor embaixo.
- Medido na limpeza:
- na coluna: `api_token`, `auth_token`, `refresh_token`, `Personal access token`, `OpenAI API key`, `X-API-Key`;
- no título: `Usuário / Senha`, `PIN/Senha`, `Token API`, `Chave API`, `Secret`, `Token (prod)`.
- Controles: `### Senha` e `Senha atual:` (com dois-pontos) cortam certo.
- O AT cita `senha`, `token` e `api key` "na coluna ou na linha de baixo". O limite não está no DEFINE, no cartão nem no BUILD_REPORT.
- Causa: `COLUNA_SENHA` aceita só uma lista curta de palavras antes do rótulo, separadas por espaço ou barra. `TITULO_SENHA` aceita quase nada depois dele.
- Dei ALTA, e não MÉDIA como em C3, porque agora inclui `senha` em título comum e a pessoa não recebe aviso.
- Conserto sugerido: na coluna e no título, aceitar o rótulo em qualquer posição, também depois de `_` ou `-`. O valor já precisa ter 8 caracteres, letra e número. "Custo em tokens" pode continuar de fora pelo plural.
- Logs: `AT003-c4-segredos`, `AT003-c4-ponta`, `AT003-c4-minimos`.

**D2 · MÉDIA · AT-003 · nome de cliente sobra no fim do caminho, e o relato diz só "caminho do computador"**
- `<casa>/fulano/Clientes/Padaria – Falsa` (travessão) chega ao servidor como `[caminho retirado] – Falsa`.
- `<casa>/fulano/Contrato.doc Padaria Falsa.docx` chega como `[caminho retirado] Padaria Falsa.docx`.
- Medido na limpeza: travessão longo, dois espaços, tabulação, `+`, `#`, `@`, aspas, reticências, seta, `Cliente: Falsa` e caminho partido em duas linhas.
- Com hífen comum corta certo. Travessão no meio do caminho também sai.
- O AT exige "confira o resto da linha" quando o fim é incerto, e aqui ele falta.
- Causa: `SOBROU` só reconhece letra, número e poucos sinais. E, depois de extensão conhecida, a função devolve "certo" sem olhar o que sobrou.
- Conserto sugerido: avisar sempre que sobrar na linha algo diferente de espaço, fecho ou pontuação final.
- Logs: os mesmos de D1 e `AT003-c4-nomes`.

**D3 · MÉDIA · AT-003 · data e norma ainda somem depois de um caminho sem extensão, agora com aviso**
- Chegam ao servidor sem a data ou a norma:
- `Em <casa>/fulano/app fechei dez/2026 na rota src/index.ts` → `Em [caminho retirado] na rota src/index.ts`;
- `… vi a Solução de Consulta 72 no arquivo main.py` → `Em [caminho retirado]`;
- `… vi a NR-12 em docs/nr.md` → `Em [caminho retirado]`.
- Medido na limpeza: `22/dez/2026`, `22-dez-2026`, `2026/12/22`, `Nota Técnica 5`, `Ato Declaratório 5`, `Parecer Normativo 5`, `Tema 69`, `NBC-TG-47`, `Regulamento 2016/679`.
- Condição: haver barra ou nome de arquivo adiante na mesma frase.
- **Limite declarado:** o BUILD_REPORT diz que "uma frase comum depois do caminho pode sumir com o mesmo aviso". Não fala de data nem de norma, e o AT manda manter as duas. Considero que viola o AT. O aviso reduz o dano: a pessoa é chamada a olhar a linha, e o que some não expõe ninguém.
- Alcance: em 297 linhas com caminho nos `.md` deste repositório, 3 perderam data, e nas 3 ela era parte do nome do arquivo.
- Log: `AT003-c4-frases`.

## ACHADOS QUE NÃO REPROVAM

**D4 · BAIXA · AT-007 · arquivo perto de 1 MB em internet lenta não publica mais**
- Arquivo de cerca de 900 KB subindo a uns 40 KB/s: 3 tentativas, 94 s, INDISPONIVEL. Com o código do ciclo 3, a mesma sonda publicou em 31 s; mais lenta ainda, publicou em 77 s.
- Causa: o prazo único de 30 s agora soma a subida e a resposta. Cada falha gasta a autorização.
- Arquivo de texto desse tamanho é raro.
- Conserto: prazo maior no `registrar`, conforme o tamanho do arquivo.
- Logs: `AT007-AT011-subida-lenta` e `AT007-AT011-subida-lenta-codigo-do-ciclo-3`.

**D5 · BAIXA · teste · o conserto de C6 não tem teste que o segure**
- Tirei o `sem_sinais()` antes de `fechar("interrompido")`, e a classe `Envio` continuou verde.
- Log: `sabotagens`.

**D6 · BAIXA · AT-003 · outras formas de caminho que sobram sem aviso**
- `~/Contabilidade/Padaria Falsa/c.pdf`, `/mnt/d/Clientes/…`, `/media/fulano/…`, `$env:USERPROFILE\…` e `-v<casa>/fulano/app:/app`.
- Log: `AT003-c4-nomes`.

## SUGESTÕES
- Pasta com código de cliente (`D:\Clientes\001 Padaria Falsa\DRE 2025.xlsx`) deixa o nome, com aviso: o corte para no número de 3 dígitos. Cumpre o AT, mas é comum em escritório contábil.
- `Opção A:/B` vira `[caminho retirado]`, por causa do novo começo `D:/`, e o relato diz só "caminho do computador".
- O aviso de outro endereço não aparece quando só a porta muda.
- Senha em HTML (`<td>Senha</td><td>…`) passa. O AT não cita HTML.

## Decisão que cabe ao Roberto
Este era o último ciclo autorizado. Dois caminhos:
1. **Consertar D1 e D2 e reavaliar só o AT-003 (recomendo).** São os dois que deixam sair dado privado sem aviso, e ambos têm conserto pequeno. D3 pode virar limite escrito no DEFINE e no cartão.
2. **Aceitar D1 a D3 como limite.** Exige mudar o AT-003 no DEFINE e o cartão, que hoje só avisa de senha "no meio de uma frase". Uma senha numa tabela continuaria indo a público sem ninguém ser avisado.

## Observações
- Gravei no projeto só os 49 `AVAL-c4-*.log`. Não editei código nem documento.
- Os logs não são 100% verbatim: caminhos, números, e-mails, resumos e portas falsos viraram marcadores. Uma frase de teste também, porque no ciclo 3 o gitleaks a lia como chave. A `docs-varredura` sobre os 49 deu VERDE.
- As sondas de sinal rodaram sem `&`, para o SIGINT valer.
- Sondas novas em <temp>/aval4: `n1.py` a `n5.py` e `sab.py`.
- Não provei: Windows, Codex real e servidor real.
AVALIACAO>>>
