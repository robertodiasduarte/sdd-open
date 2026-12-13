# Token de leitura da Cloudflare: criar, guardar e apagar

O diagnóstico lê a sua zona pela API da Cloudflare com um **token só de leitura**, criado por você no painel. O
agente nunca vê o valor do token: você guarda o token no terminal, e o programa lê de lá. Leva uns 5 minutos.

Conferido no painel em português em 13/12/2026.

## Antes de começar: 3 regras

1. **Nunca cole o token no chat**, nem num arquivo do projeto. Se colar por engano, revogue o token na hora (veja
   [Revogar](#revogar-e-apagar)) e crie outro.
2. **Só leitura.** Se alguma linha do resumo disser *Editar*, *Edit* ou *Write*, o programa recusa o token.
3. **Token de usuário**, não da conta. A tela certa se chama só **Tokens de API**, sem "da conta". O token da conta
   não enxerga os tokens de usuário, e o item "Tokens com data de validade" fica sem leitura.

## Jeito rápido: o link que já preenche o formulário

1. Entre no painel da Cloudflare e abra este link no mesmo navegador. Ele só preenche o formulário: nada é criado
   até você clicar em **Criar token**.

   ```text
   https://dash.cloudflare.com/profile/api-tokens?permissionGroupKeys=%5B%7B%22key%22%3A%22zone%22%2C%22type%22%3A%22read%22%7D%2C%7B%22key%22%3A%22zone_settings%22%2C%22type%22%3A%22read%22%7D%2C%7B%22key%22%3A%22dns%22%2C%22type%22%3A%22read%22%7D%2C%7B%22key%22%3A%22ssl_and_certificates%22%2C%22type%22%3A%22read%22%7D%2C%7B%22key%22%3A%22account_settings%22%2C%22type%22%3A%22read%22%7D%2C%7B%22key%22%3A%22account_api_tokens%22%2C%22type%22%3A%22read%22%7D%5D&accountId=*&zoneId=all&name=seguranca-plataforma-leitura
   ```

   O formulário abre com o nome `seguranca-plataforma-leitura` e 6 permissões de leitura: Zona, Configurações de
   zona, DNS, SSL e certificados, Configurações da conta e Tokens de API (conta).
2. O link não consegue marcar 5 permissões. Acrescente cada uma à mão, como no passo 4 do [jeito manual](#jeito-manual-passo-a-passo):
   - na política de **zona**: **WAF da zona**, **Regras de transformação**, **Bot Management** e **Segurança do lado
     do cliente**, todas com **Lido**;
   - em **+ Adicionar mais › política de usuário**: **Tokens de API**, com **Lido**.
3. Siga do passo 5 do jeito manual em diante: zona específica, conta, validade de 7 dias, conferir e criar.

## Jeito manual, passo a passo

1. No menu da esquerda, em **Configurações do usuário**, clique em **Credenciais de API**. O título da tela é
   **Tokens de API**.
2. Clique em **Criar token** e escolha **Começar do zero** (marca *Custom*). Não use os modelos prontos:
   - **Ler todos os recursos** tem 179 permissões e lê a conta inteira, inclusive o que estiver guardado nos Workers;
   - **Editar DNS de zona**, **Editar Cloudflare Workers**, **WordPress** e os outros têm permissão de escrita, e o
     programa recusa o token.
3. Dê o nome `seguranca-plataforma-leitura`. O painel pergunta o tipo da 1ª política: escolha **política de zona**.
4. Na caixa **Pesquisar grupos de permissão…**, digite cada nome abaixo e marque só a opção de leitura (**Lido**).
   **Não use "Selecionar tudo"**: ele marca também as permissões de escrita.

   | Política | Nome no painel | Nome que o programa confere |
   |---|---|---|
   | zona | Zona | Zone Read |
   | zona | Configurações de zona | Zone Settings Read |
   | zona | **DNS** | DNS Read |
   | zona | SSL e certificados | SSL and Certificates Read |
   | zona | WAF da zona | Zone WAF Read |
   | zona | Regras de transformação | Zone Transform Rules Read |
   | zona | Bot Management | Bot Management Read |
   | zona | Segurança do lado do cliente (o antigo Page Shield) | Domain Page Shield Read |
   | conta | Configurações da conta | Account Settings Read |
   | conta | Tokens de API | Account API Tokens Read |
   | usuário | Tokens de API | API Tokens Read |

   ⚠️ **Armadilha:** "**Configurações de DNS**" não é "**DNS**". Ela não lê os registros, e cinco itens da nota ficam
   "não consegui ler". Marque o item que se chama só **DNS**.

   "Tokens de API" aparece duas vezes, uma na política de conta e outra na de usuário. São permissões diferentes, e
   o token precisa das duas.

   Só para app interno (o que só a equipe usa): acrescente na **política de conta** (passo 6) **Access: Apps and
   Policies**, com **Lido**.
5. Em **Recursos** da política de zona, troque "Todas as zonas" por **Zona específica** e escolha o domínio do app.
6. Clique em **+ Adicionar mais**, escolha **política de conta**, marque as 2 permissões de conta da tabela e, em
   **Recursos**, troque "Todas as contas" pela conta do app.
7. Clique em **+ Adicionar mais**, escolha **política de usuário** e marque **Tokens de API** com **Lido**.
8. Em **Expiração**, troque os 90 dias que o painel sugere por **7 dias** a partir de hoje.
9. Avance até a tela **Resumo do token**. Confira:
   - todas as linhas dizem **Lido**, nenhuma diz *Editar*;
   - a zona é o domínio do app, não "Todas as zonas";
   - a data de expiração é daqui a 7 dias.
10. Clique em **Criar token**. O painel mostra o valor **uma vez só**. Deixe a página aberta e siga para guardar.

## Guardar o token no terminal

O token fica numa variável do terminal chamada `SEGURANCA_CF_TOKEN`. Não use `CLOUDFLARE_API_TOKEN`: esse nome
costuma ser o do token de publicação, que tem escrita.

1. Feche o agente. O token não passa pelo chat.
2. No terminal, rode o comando do seu sistema e cole o token quando ele esperar. **Nada aparece na tela: é assim
   mesmo.** Depois de colar, tecle Enter.
   - macOS e Linux: `read -s SEGURANCA_CF_TOKEN && export SEGURANCA_CF_TOKEN`
   - Windows (PowerShell): `$env:SEGURANCA_CF_TOKEN = [System.Net.NetworkCredential]::new('', (Read-Host -AsSecureString)).Password` (funciona no PowerShell 5.1 e no 7)
3. Abra o agente de novo **nesta mesma janela do terminal**. Em outra janela, a variável não existe.
4. Peça: "continue a conferência da Cloudflare".

## O que o programa confere no token

Antes de ler a zona, o programa confere o token e mostra uma linha
`TOKEN conferido · dono usuario · até DD/MM/AAAA`.

| O que acontece | O que fazer |
|---|---|
| "Ainda não achei o token" | Refaça [Guardar o token](#guardar-o-token-no-terminal) nesta janela. |
| Recusado: permissão que não é só de leitura | Em Tokens de API › ⋯ › **Editar**, tire a permissão citada. O valor do token não muda. |
| Recusado: não deu para conferir as permissões | Falta **Tokens de API: Lido**. Acrescente em ⋯ › **Editar**. O valor não muda. |
| Recusado: não está ativo (venceu ou foi desativado) | Crie outro token com a mesma lista. |
| Recusado: este token não vê o domínio | Em ⋯ › **Editar**, confira a zona na política de zona. |
| `AVISO lê mais do que preciso` | Funciona, mas tire as permissões a mais na próxima vez. |
| `AVISO sem validade` | Defina uma data em ⋯ › **Editar**. Um token sem validade conta contra a nota. |
| `AVISO vale para todas as zonas` | Troque por Zona específica em ⋯ › **Editar**. |
| Itens de DNS "não consegui ler" | Provavelmente "Configurações de DNS" no lugar de **DNS**. Acrescente **DNS** em ⋯ › **Editar**. |

**Editar não troca o valor do token.** Depois de editar, rode o diagnóstico de novo, sem guardar outra vez.

## Revogar e apagar

Quando terminar a conferência:

1. No terminal, apague a variável: `unset SEGURANCA_CF_TOKEN` (no Windows: `Remove-Item Env:SEGURANCA_CF_TOKEN`).
2. Se não for reler nesta semana, revogue o token: **Tokens de API › ⋯ › Revogar**. Um token revogado não volta.
   Para reler depois, crie outro com a mesma lista.

## Exemplo real do que o item "Tokens com data de validade" pega

Num caso real, a leitura achou um token de usuário chamado "WordPress", criado havia mais de um ano para um plugin.
Ele não tinha validade, ainda podia alterar as configurações da zona e não era usado havia mais de 7 meses. Um token
esquecido assim continua podendo mudar o site, e quem o encontrar num backup antigo do plugin pode usá-lo. O passo
do roteiro é revogá-lo ou dar uma data de validade a ele.
