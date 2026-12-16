# Segurança na publicação — varredura (0a, item 10), passada 0c e fecho

Lido pelos itens da `sdd-release` que citam este arquivo. A fonte dos itens é o catálogo da skill `sdd-seguranca`
(`.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md`); quem o lê por máquina são `sdd/bin/seguranca-varredura.sh`
(antes do OK) e `sdd/bin/seguranca-app.sh` (depois do deploy).

## 0a, item 10 — varredura (em toda publicação)

`bash sdd/bin/seguranca-varredura.sh --saida sdd/reports/evidence/{F}/SEGURANCA.log` — só lê, sem rede; compara com
`origin/{default_branch}`.

| Exit | Ação |
|---|---|
| `2` | **abortar** (NON_WAIVABLE), citando cada `🛑 Snn arquivo:linha` e o "confira à mão" que o script imprimiu: segredo literal (S11) ou tabela sem RLS (S01) acrescentados nesta publicação. Segredo real que chegou ao repositório **já vazou**: diga isso e aponte o modo incidente da `sdd-seguranca` (trocar a chave antes de qualquer outra coisa) |
| `1` | CONCERNS: os avisos que o script mostrou (até `security.max_warnings`, os mais graves) vão para a linha **Segurança:** do bloco do OK e para a ficha |
| `0` | siga |
| `64` ou `127` | **abortar** com a causa e a frase de atualizar `sdd/bin/` do item 5 (catálogo ausente: o `init` instala a `sdd-seguranca`) |

Rode também `bash sdd/bin/seguranca-varredura.sh --segredos --saida sdd/reports/evidence/{F}/SEGREDOS.log`. A primeira
lê o que muda no fim; esta lê também cada commit da frente (a chave que entrou e saiu vai junto no push) e a senha
escrita numa variável. Nenhuma das duas mostra o valor.

| Exit do `--segredos` | Ação |
|---|---|
| `2` | **abortar** (NON_WAIVABLE), citando cada `🛑 S11 arquivo:linha`. Num commit já feito, apagar a linha não resolve: reescrever o histórico é decisão da pessoa. Chave que já saiu do computador se troca pelo roteiro `.agents/skills/sdd-seguranca/references/TROCA_DE_CHAVE.md` |
| `1` | CONCERNS "não li tudo": a pessoa confere os arquivos que o script listou; o agente não os abre atrás de chave |
| `0` | siga |
| `64` ou `127` | **abortar** com a causa, como acima |

Falso positivo sai pela dispensa na linha do código (`sdd-seguranca: aceito Snn — <motivo>`), que o script lista como
`✔ aceito`; nunca por dispensa no OK. Chave real nunca se dispensa.

## 0c — passada do modelo (em toda publicação, com a lista fixa)

`bash sdd/bin/seguranca-varredura.sh --checklist` dá a lista do catálogo para a stack do projeto, os de maior risco
primeiro (sem terminal: o modo checklist da `sdd-seguranca`). Confira o diff contra cada item, na ordem, e marque
**cumprido**, **não cumprido** (com `arquivo:linha`) ou **não se aplica a este diff**. Além da lista: credencial no
código, permissão afrouxada, dado pessoal em log ou resposta, proteção de acesso removida (o que o diff tira conta
tanto quanto o que ele põe). Não cumprido que expõe dado ou credencial é **segurança crítica** (NON_WAIVABLE na 0d); o
resto é aviso. Os itens recusados ou adiados no Define (sessão `### Segurança` das Clarifications do DEFINE) não são
achado: vão para a linha **Segurança:** do bloco do OK.

## Depois do deploy (item 10) — o app publicado

Quando o smoke depois do deploy roda (deploy confirmado), roda também, da pasta da frente:
`bash sdd/bin/seguranca-app.sh --feature {F} --commit <SHA publicado>`. Ele lê a página de `security.app_url` como
qualquer visitante (só GET, HEAD e OPTIONS, no máximo 30 requisições, só nos domínios do slot; com Supabase na
página e o servidor do banco na lista, também o banco, com a chave pública que a página entrega) e grava
`sdd/reports/evidence/{F}/APP_PUBLICADO.md`, com a nota A+ a F pelo valor e a nota por presença ao lado, a linha
"por que esta nota", o "verde enganoso" (o que ficou sem conferir e o que a conferência nunca olha), a comparação com a
rodada anterior do mesmo endereço (novo, resolvido, continua, sem comparação), cada achado em 4 linhas do catálogo e o
que sobra à mão em passos numerados. Uma rodada sem nota (inconclusiva, erro de uso, desligada) guarda antes o relatório
com nota que ela substituiria em `APP_PUBLICADO.anterior.md`, na mesma pasta, para a próxima comparação. Só lê o app:
não pede OK.

| Exit | Ação |
|---|---|
| `2` | **pare**: chave secreta servida a qualquer visitante. Ela já vazou: modo incidente da `sdd-seguranca` (trocar a chave antes de qualquer outra coisa). Não reverta: voltar a versão não desvaza a chave |
| `1` | siga; os achados vão para a ficha pela linha do `--ficha` |
| `0` | siga |
| `3` | siga; o app não respondeu: a ficha diz "inconclusiva", nunca ✅ (o smoke ao lado diz se o app caiu) |
| `64` | siga; slot vazio ou chamada errada: a ficha diz como ligar |

**Rodada semanal (depois do item 10).** Com `security.app_url` preenchido, o projeto no GitHub e sem
`.github/workflows/seguranca-semanal.yml`, ofereça numa linha, com OK, fora do bloco do OK da publicação: "Quer que o
GitHub confira o app toda semana e abra uma issue só quando ele piorar?". Com o sim:
`bash sdd/bin/seguranca-semanal.sh instalar` (0 instalado · 10 já existe, nada mudou · 64 sem git) e o arquivo vai num
commit de papel da frente. Com o não, nada; a pergunta não volta na mesma frente.

## Fecho (ficha, item 14)

Os avisos da varredura e os itens recusados ou adiados no Define entram como pendências. A conferência do app publicado
entra **uma vez**, em `## Falta`, nunca 🐛 e nunca em `## Alertas`, pela linha que o script imprime pronta:
`bash sdd/bin/seguranca-app.sh --ficha --define sdd/features/DEFINE_{F}.md --feature {F} --commit <SHA publicado>` (sem
rede; com o SHA, um relatório de outra publicação vira "não rodou nesta publicação"). Copie a linha como está. Ela já vem mascarada e diz se os achados são desta frente:

- com gatilho `rota-publica`, `login`, `banco` ou `upload` (a linha `(segurança) gatilhos:` do DEFINE) ⇒ `🔒 App
  publicado: nota …`, os achados como pendência (os do banco também: tabela, função, bucket e cadastro);
- sem gatilho ⇒ `ℹ️ Site: nota …, não vêm desta frente`;
- sem achado ⇒ `✅ App publicado: nota …` (com gatilho) ou a linha `ℹ️ Site` (sem);
- sem achado numa conferência parcial (banco fora da lista, JS ou sonda sem resposta, página maior que 512 KiB) ⇒
  `ℹ️ App publicado: nota … (parcial), nenhum achado no que foi conferido`, nunca ✅;
- chave secreta servida ⇒ `🛑 App publicado: …` (a parada do item 10 já aconteceu);
- slot vazio, inconclusiva, erro de uso, outro commit ou sem relatório ⇒ uma linha `ℹ️` com o motivo.

O `--ficha` nunca sai 64 por estado do projeto (catálogo ausente, DEFINE ilegível): a linha sai com a ressalva do que
não foi lido; 64 é só chamada errada (sem `--define`, opção desconhecida). Os gatilhos valem com maiúscula, acento ou
espaço (`Rota pública` é `rota-publica`).


### Nota da plataforma

Logo abaixo da linha do app publicado, a da plataforma (Vercel e Cloudflare), também em `## Falta`, também pronta:
`python3 sdd/bin/seguranca-plataforma-ficha.py` (sem rede, sem token, sem Node; lê só o relatório local da skill
`sdd-seguranca-plataforma` e os sinais `.vercel/`, `vercel.json` e `wrangler.*` na raiz). Copie as linhas da saída
padrão como estão: uma por plataforma, com a nota e a data de refazer, "vencida", "nunca medida" ou "relatório
ilegível". Sem sinal e sem relatório, nada sai e nada entra na ficha. Nunca bloqueia a publicação: sai 0, e 64 só
com chamada errada. Nunca rode a skill na release: ela pede token e rede; quem mede é a pessoa, a pedido.

Se algo vazar: modo incidente da `sdd-seguranca`.
