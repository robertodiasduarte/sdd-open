# O contrato da biblioteca (v1)

`contrato.v1.json` é o que um servidor cumpre para receber publicações desta skill. É uma cópia exata do original de quem o escreveu
primeiro; qualquer grupo pode montar a sua biblioteca com ele. O programa lê dali as rotas e as frases, e um teste prende o arquivo
byte a byte: mudança de contrato é um `contrato.v2.json`, nunca uma edição deste.

## Os 5 passos que a skill usa

| Passo | Login | O que faz |
|---|---|---|
| `abrir` | não | pede um link; volta o link, o código curto e o código do terminal |
| `consultar` | não | pergunta se a pessoa já autorizou, no intervalo que o servidor pede; a permissão vem uma vez só |
| `criar-rascunho` | permissão | cria o item, ainda invisível |
| `registrar` | permissão | manda um arquivo; o de mesmo nome é trocado |
| `publicar` | permissão | põe o item no ar |

Os outros 3 (`ver`, `decidir` e `registro`) são da página e de quem cuida da biblioteca.

## O que a skill espera do servidor

- a permissão vale 30 minutos e vai só no cabeçalho `Authorization`, nos 3 passos que a pedem;
- redirecionamento é tratado como erro: a permissão nunca vai a outro endereço;
- resposta 503 com um código do contrato quer dizer "nada mudou", e o passo é repetido, até 3 vezes ao todo;
- sem resposta no `publicar`, a skill não repete: diz que não sabe se publicou.

A frase de cada recusa vem do contrato local, e o conserto, de `consertos.json`. O texto que o servidor mandar não é mostrado. Código que
o contrato não tem sai como uma frase genérica.

## Limites que não estão no contrato

O v1 não traz os limites de arquivo nem a lista de categorias. A skill confere antes de gastar a autorização da pessoa, com os valores
da biblioteca de origem em dezembro de 2026 (`scripts/recorte.py`):

| Tipo | Arquivos | Extensões | Tamanho de cada um |
|---|---|---|---|
| base de conhecimento | até 40 | `.md`, `.txt`, `.yaml`, `.yml` | até 1 MB |
| engenharia reversa | até 20 | `.md`, `.txt` | até 1 MB |
| especificação | até 20 (na prática, 2) | `.md` | até 1 MB |

As categorias podem ir em `compartilhar: categorias`, no `sdd/config.yaml`.

## Comparar com o contrato de um servidor

```bash
bash .agents/skills/sdd-compartilhar/scripts/compartilhar.sh contrato --comparar caminho/do/contrato.v1.json
```

Sai 0 se são idênticos; 1 com a lista do que mudou, por passo e código.
