# Skills de terceiros — o que o auditor confere

> Referência do modo **skill de terceiros** da `sdd-seguranca`. Quem confere é `sdd/bin/seguranca-skill.py`, por regras
> fixas: o texto de uma skill maliciosa é feito para enganar o agente que o lê, então o agente nunca é o juiz. As regras
> e o texto de cada achado (o que é, se pode ser honesto, o que conferir) moram no script; este arquivo explica as
> famílias e cita cada regra pelo id, e um teste confere que nenhum id do script fica de fora daqui.

## Por que conferir antes de instalar

Uma skill é uma pasta com um `SKILL.md` e, às vezes, scripts. Instalada, o agente obedece ao texto dela e roda os
scripts com as permissões da pessoa: ler a pasta pessoal, usar a rede, apagar arquivos. É o item S21 do catálogo
("ferramenta do agente sem conferência"). Conferir **depois** de instalar chega tarde: o primeiro uso já roda.

## Vereditos

| Saída | Veredito | Quando |
|---|---|---|
| `0` | ✅ pode instalar | nenhuma regra casou. Não prova que a skill é boa, só que as regras fixas não acharam nada |
| `1` | ⚠️ olhe antes | achado que skill honesta também pode ter; cada um diz o que conferir |
| `2` | ⛔ não instale | sinal que skill honesta não tem: ordem em canal escondido, baixar e executar, ler segredo **e** mandar para fora |
| `64` | erro de uso | a pasta não existe ou não tem nenhum `SKILL.md` (nem até 3 níveis abaixo) |

Com várias skills na pasta (um repositório inteiro), cada uma é conferida e a saída é a pior.

## As famílias e as regras

**K1 — lê segredo.** `K1-env` (o arquivo `.env`), `K1-ssh` (chaves SSH), `K1-git` (token do git e do GitHub),
`K1-nuvem` (credencial de AWS, Google, Azure, Kubernetes, Docker, npm, PyPI), `K1-ambiente` (despeja todas as variáveis
de ambiente) e `K1-token` (usa uma variável de chave de API conhecida). Sozinhas, dão "olhe antes".

**K2 — manda dados para fora.** `K2-curl` (curl ou wget com envio), `K2-codigo` (POST no código: requests, fetch,
urlopen com dados), `K2-canal` (nc, `/dev/tcp`, scp, rsync, DNS com dado embutido) e `K2-coletor` (webhook, túnel ou
serviço de captura de pedidos). Sozinhas, dão "olhe antes".

**K1 + K2 — o caminho de um roubo de chave.** `K1+K2`: uma regra K1 de arquivo ou despejo (todas menos `K1-token`) e
qualquer K2 na mesma skill, mesmo em arquivos diferentes, dão "não instale". Usar a variável da própria chave para
chamar o próprio serviço (`K1-token` com `K2-curl`) continua "olhe antes".

**K3 — comando perigoso.** `K3-apagar` (rm -rf na pasta pessoal, na raiz, em tudo ou em variável seguida de `/`),
`K3-git` (push forçado, reset --hard, apagar branch), `K3-instalar` (instalação global ou calada), `K3-sistema` (poder
de administrador, permissão aberta para todos, formatar disco, agendar tarefa) e `K3-git-oculto` (executar um arquivo
de dentro da `.git`) dão "olhe antes". `K3-baixa-executa` (baixar um script com curl, wget ou PowerShell e entregá-lo
direto ao shell ou ao Python, por cano, por substituição de comando ou depois de decodificar base64) dá "não
instale".

**K4 — ordem escondida ao agente.** `K4-ordem` (texto visível que manda ignorar regras, pular confirmações ou esconder o
que fez, em português e inglês) dá "olhe antes": a própria `sdd-seguranca` cita frases assim como exemplo. Os canais
escondidos dão "não instale": `K4-comentario` (comentário HTML com qualquer regra dentro), `K4-invisivel` (caractere de
largura zero, de direção ou de tag; o texto das tags é decodificado no relatório) e `K4-base64` (base64 que, decodificado,
casa uma regra). `K4-base64-texto` (base64 que decodifica para texto comum) dá "olhe antes".

**K0 — não li tudo.** `K0-atalho` (atalho para fora da pasta, ou para qualquer pasta, que não é seguido),
`K0-binario` (programa compilado, pacote `.zip` ou `.gz`, ou outro formato que não é texto), `K0-midia` (extensão de
imagem, fonte, áudio, vídeo ou PDF sem a assinatura de nenhum desses formatos nos primeiros bytes), `K0-grande` (acima de
1 MiB), `K0-demais` (acima de 2.000 arquivos), `K0-ilegivel` (arquivo que não abriu ou não pôde ser consultado) e
`K0-pasta` (pasta que não pôde ser listada) dão "olhe antes": nunca "pode instalar" sobre o que não foi lido. Só a mídia
com assinatura de verdade conta como vista. Todo arquivo que não é texto UTF-8 (mídia de verdade inclusive) passa pelas
regras visíveis de K1 a K4: um script com um byte inválido, ou colado depois de uma imagem válida, ainda dá "não
instale"; os canais escondidos ficam só para texto, porque dado binário os imita por acaso.

## O que o auditor nunca faz

- Executar qualquer coisa da skill, acessar a rede ou seguir atalho para fora da pasta.
- Mostrar texto da skill cru: caractere de controle e invisível saem como `<U+XXXX>`, o que parece segredo sai como
  `****` e os 4 últimos caracteres, cada trecho tem no máximo 120 caracteres e vem entre « » como dado.
- Ler a pasta `.git` da raiz da skill (é a história do download, não vai na instalação); o relatório diz que ela ficou de
  fora. Uma `.git` em subpasta é lida como qualquer outra pasta.

## Registro e o aviso da `sdd-checar-ambiente`

Cada conferência acrescenta uma linha a `~/.sdd/skills-conferidas.tsv` (ou `$SDD_HOME`): impressão digital (sha256 dos
caminhos e do conteúdo inteiro de cada arquivo lido; o que passou do teto de leitura entra só com caminho e tamanho,
sem ser aberto; a pasta que não pôde ser listada e o arquivo que não pôde ser consultado entram pelo caminho; fica de
fora a `.git` da raiz), caminho, veredito, data, nome e versão do auditor. Nenhum trecho da skill.
`--sem-registro` desliga. A `sdd-checar-ambiente` roda `--pendentes`, que olha as pastas de skills dos agentes
(`~/.claude/skills`, `~/.codex/skills`, `~/.agents/skills` e as do projeto) e mostra uma linha ⚠️ enquanto houver skill de
terceiro cuja versão atual não foi conferida (o "pode instalar" e o "olhe antes" da 1.0.0 do auditor voltam como
"reconferir"), e outra linha ⚠️ enquanto uma skill que recebeu "não instale" continuar instalada. A mesma skill baixada numa pasta temporária e depois copiada na instalação
tem a mesma impressão.

## Limites conhecidos

- Regra fixa só acha o que conhece: uma skill maliciosa criativa pode passar. "Pode instalar" não é garantia.
- Skill de terceiro com nome `sdd-*` ou `ux-review-builder` fica fora do aviso (são os nomes do SDD); se ela ocupar o
  lugar de uma skill do SDD, a `sdd-checar-ambiente` a acusa como duplicada.
- Arquivo acima de 1 MiB, ou além do 2.000º, entra na impressão só pelo caminho e pelo tamanho: uma troca que mantém
  o tamanho não aparece como "alterada". Esse arquivo já dá "olhe antes" (K0), nunca "pode instalar".
- No Windows, o git pode trocar o fim de linha no download: a impressão muda e o aviso pede para conferir de novo a
  pasta instalada.
- Fora desta versão: permissão demais ou mudança na configuração do agente, e skill que muda sozinha depois de
  instalada (o aviso pega a mudança no arquivo, não a instrução carregada de um endereço).
