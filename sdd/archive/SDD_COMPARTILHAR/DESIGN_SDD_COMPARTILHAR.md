# DESIGN: Compartilhar pelo agente (F80)

> Skill `sdd-compartilhar`: um script em etapas que limpa numa cópia, mostra um cartão único, prende a confirmação a um
> selo e publica pelo contrato v1 da biblioteca.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_COMPARTILHAR |
| **Date** | 2026-12-22 |
| **Author** | design-agent (pipeline autônomo) |
| **DEFINE** | [DEFINE_SDD_COMPARTILHAR.md](./DEFINE_SDD_COMPARTILHAR.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 pessoa ⇄ agente (SKILL.md: propõe trocas, mostra o cartão, espera o "sim")
              │ comandos, um por etapa
              ▼
 scripts/compartilhar.sh ─► scripts/compartilhar.py
   │ preparar ─► recorte.py ─► limpeza.py ─► sdd/compartilhar/<id>/{plano.json, arquivos/}
   │ trocar      (só lê a origem)    │ importa: docs-varredura.py · segredos.py · seguranca-skill.py
   │ resumo  ─► limpeza de novo ─► alarme de commit num git temporário ─► cartão + SELO
   │ autorizar --selo ─► POST abrir ─► link + código     (código do terminal: pasta temporária, 0600)
   │ enviar --selo ─► consultar… ─► [permissão só na memória] ─► criar-rascunho ─► registrar × n ─► publicar
   │                    └─► registro.jsonl (iniciado, antes da rede → publicado | recusado | interrompido | nao_se_sabe)
   │ cortes · descartar · contrato --comparar
   ▼
 biblioteca (endereço só de compartilhar.biblioteca_url) ⇄ navegador da pessoa (login e aprovação)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `SKILL.md` + `references/como-falar.md` | a conversa: o que propor, o que perguntar, quando parar | Markdown |
| `scripts/compartilhar.sh` | acha o Python e chama o programa | bash 3.2, `sdd/bin/lib/python.sh` |
| `scripts/compartilhar.py` | comandos, plano, selo, cartão, registro | Python 3.9 stdlib |
| `scripts/recorte.py` | o que cada tipo aceita; lê a origem sem alterar | Python 3.9 stdlib |
| `scripts/limpeza.py` | cortes e avisos, com os detectores do pacote | Python 3.9 stdlib |
| `scripts/envio.py` | HTTP, retentativa, permissão na memória, recusas | `urllib` |
| `references/contrato.v1.json` | o contrato, byte a byte | JSON |
| `references/consertos.json` | o conserto em português de cada passo e código | JSON |

---

## Key Decisions

### Decision 1: Script em etapas, com um selo no lugar da confiança

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** a confirmação é uma só, e entre ela e o envio há minutos, uma ida ao navegador e um agente que pode errar ou
ler uma ordem num arquivo.

**Choice:** `resumo` imprime o cartão e o selo: SHA-256 de um JSON canônico com tipo, título, descrição, categoria,
endereço e a lista ordenada de nome e SHA-256 dos arquivos. `autorizar` e `enviar` exigem `--selo`, relêem os arquivos uma
vez, recalculam e só então abrem a rede. `enviar` manda os mesmos bytes que conferiu, da memória.

**Rationale:** conteúdo trocado depois do "sim" para o envio, sem depender do agente.

**Alternatives Rejected:**
1. um comando só, com pergunta no terminal - o agente roda sem terminal interativo, e a pergunta sairia da conversa
2. marca "confirmado" no plano - qualquer edição depois passaria

**Consequences:**
- o selo prova **o que** foi confirmado, não **quem** confirmou: um agente que ignore a skill pode copiar o selo. A segunda
  barreira é da pessoa: sem ela entrar na conta e aprovar o código no navegador, não há permissão
- mudar uma vírgula pede cartão novo

### Decision 2: A cópia mora no projeto, fora do git, e some

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** a pessoa precisa poder olhar a cópia, e o git não pode levá-la.

**Choice:** `sdd/compartilhar/.gitignore` com `*`; `sdd/compartilhar/<id>/plano.json` e `arquivos/`. O `id` é
`AAAAMMDD-HHMM-<4 hex>`. Publicado ou descartado, a pasta `<id>` sai; recusa e interrupção a mantêm. Atalho em qualquer
nível, da raiz do projeto até o arquivo, é recusado na leitura e na escrita. O plano guarda nomes, contagens e SHA-256,
nunca o trecho cortado.

**Rationale:** a pasta temporária some no meio da espera e é difícil de achar para quem quer conferir.

**Alternatives Rejected:**
1. pasta temporária do sistema - some, e a pessoa não a encontra
2. limpar o original - contraria a Decisão da ficha

**Consequences:**
- sobra uma pasta quando a pessoa desiste sem `descartar`; `preparar` avisa das cópias com mais de 7 dias

### Decision 3: Os detectores do pacote, importados; na falta de um, a skill para

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** o pacote já tem dígito verificador, padrões de chave e lista de caracteres invisíveis.

**Choice:** `limpeza.py` carrega por caminho (`importlib`, sem gravar `.pyc`) `sdd/bin/docs-varredura.py`,
`sdd/bin/seguranca-skill.py` e `sdd-release/scripts/segredos.py`. Só é próprio o que falta neles: separador solto entre os
blocos de CPF e CNPJ, CNPJ alfanumérico, telefone, caminho de computador, token do Slack, chave do Google, qualquer JWT e
endereço com senha. No `resumo`, o alarme de commit (`sdd-higiene-dado/scripts/pre-commit.sh`) roda sobre a cópia num
repositório git temporário e tem de sair 0. Módulo ausente ou que não carrega ⇒ `RESULTADO: PAROU`, sem cópia.

**Rationale:** uma regra por lugar; e a conferência final é por outro programa.

**Alternatives Rejected:**
1. copiar as regras - divergem na primeira correção
2. seguir sem o detector que falta - a cópia sairia menos limpa sem ninguém saber

**Consequences:**
- a skill depende do pacote inteiro instalado, o que o `init` garante

### Decision 4: Cortar preserva o número da linha

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** o relato aponta arquivo e linha, e a pessoa vai procurar no original.

**Choice:** CPF, CNPJ, e-mail, telefone e caminho viram `[CPF retirado]` e semelhantes. Chave ou senha: a linha inteira vira
`[linha retirada]`; chave PEM, de `BEGIN` até `END`; sem `END`, o cabeçalho e as linhas seguintes com forma de chave.
Comentário HTML e `[//]: #` saem, e as quebras de
linha ficam. `<!--` sem fecho vira `&lt;!--`. Marca HTML com `hidden`, `display:none`, `visibility:hidden` ou
`font-size:0` é escapada, para o texto aparecer. Invisível sai, exceto o seletor e o conector que formam emoji. A limpeza
repete até uma passada sem corte (no máximo 5; na 6ª, para). Aviso, sem corte: ordem visível, pelas regras K4 do auditor.

**Rationale:** a linha do relato vale nos dois arquivos; tirar um invisível pode juntar dois pedaços de um CPF, e por isso
repete.

**Alternatives Rejected:**
1. mascarar deixando os últimos caracteres - iriam a público
2. apagar também a ordem visível - um estudo sobre ataques perderia o conteúdo

**Consequences:**
- a linha com senha some inteira, com o texto bom que havia nela

### Decision 5: A permissão só existe num processo

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** o servidor entrega a permissão uma vez, e ela publica em nome da pessoa por 30 minutos.

**Choice:** `enviar` consulta, recebe a permissão numa variável, cria, registra e publica no mesmo processo. O código do
terminal, que precisa atravessar dois comandos, fica num arquivo 0600 dentro de `mkdtemp` fora do projeto; o plano guarda
só o caminho. Ele é apagado antes do primeiro passo com permissão, e também em recusa final, prazo vencido ou `descartar`.
Pasta temporária dentro do projeto ⇒ para. O `Authorization` só é montado para os 3 passos que o pedem, redirecionamento
vira erro, e exceção nunca é impressa crua: só o nome da classe.

**Rationale:** o que não é gravado não vaza.

**Alternatives Rejected:**
1. chaveiro do sistema - muda por plataforma e guardaria algo que vale 30 minutos
2. variável de ambiente - o agente a veria

**Consequences:**
- falha depois da autorização pede link novo; o cartão continua valendo
- no Windows o 0600 não vale; a proteção é a pasta temporária da conta e a vida de 10 minutos

### Decision 6: Repetir só o que não duplica

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** a rede cai, e publicar duas vezes deixa dois itens que a skill não retira.

**Choice:** até 3 tentativas, com espera de 1 e 3 segundos. Em `consultar`, a espera antes de cada repetição nunca é menor
que o último intervalo pedido pelo servidor (5 segundos enquanto ele não disse outro), e a hora da última consulta fica no
arquivo temporário, para o intervalo valer também entre duas chamadas de `enviar`. O que se repete, por passo:

| Passo | Conexão que não chegou a abrir | 503 com código do contrato | Queda depois de enviar, ou 5xx sem código |
|---|---|---|---|
| `abrir`, `consultar`, `registrar` | repete | repete | repete |
| `criar-rascunho` | repete | repete | para: nada foi publicado |
| `publicar` | repete | repete | para: não se sabe se publicou |

`registrar` repete porque o servidor troca o arquivo de mesmo nome. A resposta 200 de `publicar` que não traz `ok: true`
também é "não se sabe".

**Rationale:** o contrato diz "nada mudou" no 503 com código; fora disso não há como saber.

**Alternatives Rejected:**
1. repetir sempre - duplica o item
2. nunca repetir - uma oscilação de rede custaria uma autorização nova

**Consequences:**
- a queda no `publicar` manda a pessoa conferir na biblioteca

### Decision 7: A recusa fala pelo arquivo local

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** a resposta do servidor é dado de fora: pode trazer texto para enganar a pessoa ou o agente.

**Choice:** o código recebido só é usado como chave se casa `[a-z_]{1,60}` e está no passo do contrato. A frase vem do
contrato local, e o conserto, do `consertos.json`. Do corpo só se aproveitam: nome de arquivo que esteja na lista enviada,
tipo de achado numa lista fechada, números inteiros e data que se lê como data. Um teste percorre todos os pares passo e
código e exige o conserto.

**Rationale:** texto que não se imprime não engana.

**Alternatives Rejected:**
1. imprimir a `mensagem` do servidor - é a porta da instrução escondida
2. pôr o conserto dentro da cópia do contrato - a cópia deixaria de ser idêntica

**Consequences:**
- código novo no servidor sai como frase genérica até a skill ser atualizada

### Decision 8: Registro gravado antes da rede e fechado no fim

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** AT-013 pede o registro de todo envio iniciado, inclusive o que cai.

**Choice:** `sdd/compartilhar/registro.jsonl`, um objeto JSON por linha. Antes de qualquer pedido, toda chamada de
`enviar` **grava de verdade** uma linha (`write`, `flush` e `fsync`): `iniciado`, com todos os campos, na primeira chamada
de cada autorização **e sempre que o selo é outro** (a pessoa mudou a cópia e confirmou de novo durante a espera), e
`retomado`, curta, quando a autorização e o selo são os mesmos. O arquivo temporário guarda o último selo registrado. Toda
linha traz o selo. Se a gravação falha (sem permissão, disco cheio), para com 0
pedidos. No fim vai a linha do resultado, com o mesmo `envio`. `iniciado` sem par é autorização que a pessoa não deu ou
processo morto à força. Se a linha do resultado não grava, a pessoa é avisada junto do estado final. O JSON escapa quebra
de linha e controle.

**Rationale:** acrescentar não reescreve o que já está lá, e a queda do processo deixa rastro.

**Alternatives Rejected:**
1. uma linha só no fim - o processo morto não a escreveria
2. só abrir o arquivo antes da rede - abre com o disco cheio, e a gravação falharia depois
3. guardar a cópia inteira - conservaria o conteúdo que a pessoa mandou apagar

**Consequences:**
- o registro cresce sem limpeza automática; são poucas linhas por envio

### Decision 9: Limites do servidor conferidos antes, fora do contrato

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-22 |

**Context:** tamanho, quantidade de arquivos e extensões não estão no contrato v1.

**Choice:** `recorte.py` tem a tabela de limites (40 arquivos na KB e 20 nos outros; 1.048.576 bytes; `md`, `txt`, `yaml`,
`yml` na KB e `md`, `txt` nos outros; caminho de até 240 caracteres), com a origem num comentário. Se o servidor mudar, a
recusa dele continua sendo explicada. O pedido de pôr limites e categorias no contrato vai para o BUILD_REPORT.

**Rationale:** recusar em 1 segundo é melhor que depois da autorização.

**Alternatives Rejected:**
1. deixar só para o servidor - gasta a autorização da pessoa
2. alterar a cópia do contrato - deixaria de ser idêntica

**Consequences:**
- dois lugares para manter até o contrato trazer os limites

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `.agents/skills/sdd-compartilhar/references/contrato.v1.json` | Create | contrato v1, cópia byte a byte | (general) | None |
| 2 | `.agents/skills/sdd-compartilhar/references/consertos.json` | Create | conserto em português por passo e código | (general) | 1 |
| 3 | `.agents/skills/sdd-compartilhar/scripts/recorte.py` | Create | o que cada tipo aceita, limites, leitura da origem | (general) | None |
| 4 | `.agents/skills/sdd-compartilhar/scripts/limpeza.py` | Create | cortes, avisos, detectores importados | (general) | None |
| 5 | `.agents/skills/sdd-compartilhar/scripts/envio.py` | Create | HTTP, retentativa, permissão, recusas | (general) | 1, 2 |
| 6 | `.agents/skills/sdd-compartilhar/scripts/compartilhar.py` | Create | comandos, plano, selo, cartão, registro | (general) | 3, 4, 5 |
| 7 | `.agents/skills/sdd-compartilhar/scripts/compartilhar.sh` | Create | acha o Python e chama o programa | (general) | 6 |
| 8 | `.agents/skills/sdd-compartilhar/references/CONTRATO.md` | Create | como ler e comparar o contrato; limites fora dele | (general) | 1 |
| 9 | `.agents/skills/sdd-compartilhar/references/como-falar.md` | Create | glossário, Status, perguntas e exemplo | (general) | 6 |
| 10 | `.agents/skills/sdd-compartilhar/SKILL.md` | Create | a skill | (general) | 6, 7, 9 |
| 11 | `.agents/skills/sdd-compartilhar/evals/cases.json` | Create | cenários de comportamento | (general) | 10 |
| 12 | `.agents/skills/sdd-compartilhar/manifest.json` | Create | formas de prova e o que falta provar | (general) | 10 |
| 13 | `sdd/config.example.yaml` | Modify | slots `compartilhar.biblioteca_url` e `compartilhar.categorias` | (general) | None |
| 14 | `tests/biblioteca_falsa.py` | Create | servidor falso em 127.0.0.1, montado do contrato | (general) | 1 |
| 15 | `tests/test_f80_compartilhar.py` | Create | AT-001 a AT-014 | (general) | 7, 13, 14 |
| 16 | `README.md` | Modify | 30 skills | (general) | 10 |
| 17 | `README.pt-BR.md` | Modify | 30 skills | (general) | 10 |
| 18 | `AGENTS.md.tmpl` | Modify | linha da skill | (general) | 10 |
| 19 | `docs/pt-BR/guia-do-aluno.md` | Modify | ficha da skill no catálogo | (general) | 10 |
| 20 | `MANIFEST.txt` | Modify | arquivos novos do pacote | (general) | 15 |
| 21 | `tests/test_codigo_com_frase.py` | Modify | contagem de skills | (general) | 10 |
| 22 | `tests/test_conversa.py` | Modify | contagem de skills | (general) | 10 |
| 23 | `tests/test_decisoes_lint.py` | Modify | contagem de perguntas | (general) | 9 |
| 24 | `tests/test_docs.py` | Modify | contagem de skills | (general) | 10 |
| 25 | `tests/test_skill_lint.py` | Modify | contagem de skills | (general) | 10 |
| 26 | `tests/test_f63_seguranca_plataforma.py` | Modify | contagem nos READMEs | (general) | 16, 17 |
| 27 | `tests/test_f66_abertura.py` | Modify | a skill envia dados de propósito: "olhe antes" no auditor | (general) | 10 |

**Total Files:** 27

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| número de 11 dígitos ou SHA inteiro barrado no pacote | LM-012 | ✔ tratado | SHA-256 do contrato partido por hífens no teste; `id` com hífens |
| `subprocess` em modo texto no Windows | LM-014 | ✔ tratado | bytes, ou `encoding="utf-8", errors="replace"` |
| saída do Python em cp1252 | LM-015, LM-030 | ✔ tratado | `reconfigure` no início de `compartilhar.py`; teste sem `PYTHONIOENCODING` |
| teto por grupo de processos no Windows | LM-016 | N.A. | o teto de rede é o `timeout` do soquete |
| saída graciosa que esconde o caminho errado | LM-017 | ✔ tratado | detector ausente para a skill; o `.sh` aceita `\` no `$0` |
| `bash` do WSL no Windows | LM-029 | ✔ tratado | o `.sh` passa `SDD_COMPARTILHAR_BASH` ao Python |
| PATH restrito e plataforma nos testes | LM-034, LM-042 | ✔ tratado | constantes e `path_restrito` de `tests/apoio.py` |
| arquivo novo sem linha no MANIFEST | LM-037 | ✔ tratado | item 20, no mesmo commit; `publish-gate` antes do gate |
| `SKILL.md` acima de 500 linhas | LM-038 | ✔ tratado | detalhe em `references/`; `test_conversa` |
| `mktemp` sem molde | LM-052 | ✔ tratado | `tempfile.mkdtemp` e guarda contra pasta dentro do projeto, com teste |
| fixture com forma de chave | LM-054 | ✔ tratado | montada na execução |
| redirecionamento leva o `Authorization` | LM-057 | ✔ tratado | `redirect_request` devolve `None`; teste com 302 para outra porta |
| versão em mais de um arquivo | LM-061 | ✔ tratado | `1.0.0` em `SKILL.md`, `manifest.json` e `evals/cases.json` |
| conteúdo relido em modo texto troca o fim de linha | LM-064 | ✔ tratado | leitura e escrita em bytes; teste com CRLF |
| arquivo próprio relido por atalho | LM-072 | ✔ tratado | recusa de atalho da raiz até o arquivo |
| `git add -f` em pasta | LM-077 | ✔ tratado | só caminho exato |
| suíte com `&` | LM-082 | ✔ tratado | segundo plano da ferramenta, sob `caffeinate` |
| trava lida por pipe | LM-084 | ✔ tratado | o exit do alarme de commit é lido direto |

---

## Contrato de aceite

Negociado no Build com um avaliador de contexto fresco, que mediu o código em execução: 5 propostas, 5 aceitas. O DEFINE
recebeu o texto novo do AT-001, do AT-003 e do AT-011. Esta seção foi escrita depois da revisão D3 do DESIGN; as decisões
revisadas não mudaram.

| # | AT | Proposta | Decisão |
|---|---|---|---|
| A1 | AT-011 | Em `publicar`, status fora do contrato (202, 302, 408, 52x) não prova que nada saiu | **ACEITA** — cumpre a Decision 6; todo 5xx e o 408 contam como queda, e só um 4xx ou um 503 do contrato valem como recusa |
| A2 | AT-011 | A dúvida "não sei se publicou" tem de segurar a próxima tentativa, sem depender do agente | **ACEITA** — `autorizar` e `enviar` leem o registro e param; `autorizar --conferi` libera e deixa a linha `conferido`. Entrou também a etapa `publicando`, gravada antes do último pedido, para o processo morto ali |
| A3 | AT-003 | Senha em negrito, crase, tabela ou "Senha do banco:" passava | **ACEITA** — regra nova de rótulo, sem falso alarme nos documentos do repositório; o cartão avisa que senha em frase corrida pode passar |
| A4 | AT-006 | Nenhum teste segurava o tipo dentro do selo | **ACEITA** — caso novo no teste; o código já estava certo |
| A5 | AT-001 | Duas cópias no mesmo minuto podiam sortear o mesmo identificador | **ACEITA** — sorteia outro |

Depois do ciclo 1 do avaliador (`AVALIACAO_SDD_COMPARTILHAR_20261222-ciclo1.md`) e da rodada 1 da revisão externa, três pontos da
construção ficaram mais fortes que o texto das decisões: a dúvida vale por tentativa e por conteúdo ou título (não só pelo selo); uma
trava (`sdd/compartilhar/.trava`) deixa um comando por vez no projeto; e o login guardado lembra a biblioteca que o emitiu.

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | todos | o repositório não tem agentes especialistas |

---

## Code Patterns

Sem `sdd/patterns/` com esqueleto para estas camadas; `candidato a pattern: cliente HTTP com permissão na memória`.

### Pattern 1: Abrir o endereço sem seguir redirecionamento

```python
class SemDesvio(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None          # o 3xx vira HTTPError: a permissão nunca vai a outro endereço
```

### Pattern 2: Selo

```python
def selo(plano, endereco, arquivos):      # arquivos: [(nome, bytes)] lidos uma vez só
    corpo = {"v": 1, "tipo": plano["tipo"], "titulo": plano["titulo"], "descricao": plano["descricao"],
             "categoria": plano["categoria"], "endereco": endereco,
             "arquivos": sorted([n, hashlib.sha256(b).hexdigest()] for n, b in arquivos)}
    return hashlib.sha256(json.dumps(corpo, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
```

### Pattern 3: Configuração

```yaml
compartilhar:
  biblioteca_url: ""
  categorias: ""
```

---

## Data Flow

```text
1. preparar --tipo T --origem P   → confere a biblioteca configurada → recorte → limpeza → cópia e relato
2. trocar <id> --de X --por Y     → nome de cliente e valor, com o sim da pessoa
   cortes <id>                    → a lista inteira do que saiu, a pedido
3. resumo <id> --titulo … --categoria … [--descricao …] → limpa de novo, alarme de commit, cartão, selo
4. (conversa) o "sim" da pessoa
5. autorizar <id> --selo S        → link e código
6. enviar <id> --selo S           → grava no registro; consulta; 10 = aguardando (rodar de novo); depois rascunho, arquivos, publicar
7. publicado → registro, cópia apagada, última linha com o estado
```

Exits: `0` feito · `1` recusado (nada publicado) · `3` indisponível ou não se sabe se publicou · `5` sem biblioteca
configurada · `10` aguardando a autorização · `64` erro de uso. Toda saída fecha com `RESULTADO:` e `→`.

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| Biblioteca do grupo | HTTPS, JSON, contrato v1 (5 passos do terminal) | nenhuma em `abrir` e `consultar`; permissão de 30 minutos nos outros 3 |
| Detectores do pacote | import por caminho e um script bash | nenhuma |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Aceitação | AT-001, AT-002, AT-003, AT-004, AT-005, AT-006, AT-007, AT-008, AT-009, AT-010, AT-011, AT-012, AT-013 e AT-014 pelo `compartilhar.sh`, por subprocess | `tests/test_f80_compartilhar.py` | unittest, `Sandbox` | os dois lados de cada AT |
| Servidor falso | respostas com exatamente os campos do contrato; grava cada pedido, com cabeçalhos e bytes | `tests/biblioteca_falsa.py` | `http.server` | 5 passos, todos os códigos |
| Repositório | 0 cortes de CPF, CNPJ, telefone e chave em `sdd/kb/` e `sdd/features/` | o mesmo | `limpeza.py` importado | critério de sucesso do DEFINE |

O intervalo de 5 segundos é encurtado só nos testes, por `SDD_COMPARTILHAR_TESTE_INTERVALO`, que o programa aceita
apenas com endereço de 127.0.0.1; um caso confere que ele é ignorado noutro endereço.

**Sabotagens** (o trecho exato é fixado no Build, quando o arquivo existe):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-003` | `.agents/skills/sdd-compartilhar/scripts/limpeza.py` | `return len(d) == 11 and docs.cpf_valido(d)` | `return False` | CPF sintético chega à cópia |
| `AT-006` | `.agents/skills/sdd-compartilhar/scripts/compartilhar.py` | `if not hmac.compare_digest(atual, informado):` | `if False:` | arquivo trocado depois do sim vai à rede |
| `AT-009` | `.agents/skills/sdd-compartilhar/scripts/envio.py` | `return None  # sem desvio` | `return super().redirect_request(*a, **k)` | a permissão chega à outra porta |
| `AT-011` | `.agents/skills/sdd-compartilhar/scripts/envio.py` | `if passo in SEM_REPETIR:` | `if False:` | `publicar` é chamado duas vezes |
| `AT-013` | `.agents/skills/sdd-compartilhar/scripts/compartilhar.py` | `gravar_registro(raiz, abertura)` | `None` | há pedido de rede com o registro sem gravar |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| sem biblioteca, endereço inválido | exit 5, diz onde configurar | No |
| origem fora do recorte | exit 1 com arquivo e motivo; a cópia parcial é apagada | No |
| recusa do servidor | frase do contrato, conserto e "nada foi publicado" | No |
| rede e 503 | Decision 6 | até 3 |
| certificado TLS não conferido | exit 3; não segue sem conferir | No |
| Ctrl-C ou SIGTERM | registro `interrompido`; dentro de `publicar`, `nao_se_sabe` | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `compartilhar.biblioteca_url` | string | `""` | endereço `https` da biblioteca, sem usuário, senha, consulta ou âncora; vazio desliga. `http` só para `127.0.0.1` e `localhost`, o servidor de teste |
| `compartilhar.categorias` | string | `""` | nomes de categoria aceitos, por vírgula; opcional |

---

## Segurança

1. **Onde mora cada segredo:** permissão → memória do processo `enviar`; código do terminal → arquivo 0600 na pasta
   temporária, até 10 minutos; nada em config, plano, registro ou saída.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem tabela; a biblioteca tem frente própria.
3. **Credencial de cada agente ou integração:** permissão de 30 minutos, só dos 3 tipos, dada pela pessoa no navegador;
   teto de 3 tentativas; interruptor: deixar `biblioteca_url` vazio, ou recusar na página.
4. **Cabeçalhos e CORS do host:** N.A. — sem página.
5. **Itens aplicados no Define:** S17 (log que aceita linha forjada) → registro em JSON, um objeto por linha, com campos
   fixos; título, descrição, categoria e nome de arquivo com caractere de controle são recusados; texto do servidor não é
   impresso (Decision 7), e o link só é mostrado se for `https`, sem controle nem espaço.

---

## Desempenho

N.A. — sem banco. As expressões têm teto de repetição, para um arquivo de 1 MB não travar a limpeza (teste com 1 MB sem
quebra de linha em até 20 segundos).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | `sdd/compartilhar/registro.jsonl`, local e fora do git |
| Metrics | nenhuma: a skill não envia uso |
| Tracing | nenhum |

---

## Advisor Ledger

A revisão externa do DESIGN é registrada em `sdd/reviews/LEDGER_REVISAO_SDD_COMPARTILHAR.md` (rodadas D1, D2…).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-22 | design-agent | Initial version |
| 1.1 | 2026-12-22 | design-agent | Revisão D1: intervalo do servidor vale na repetição de `consultar` (R1); o registro é gravado, e não só aberto, antes da rede (R2); comando `cortes`; PEM sem `END` |
| 1.2 | 2026-12-22 | design-agent | Revisão D2: confirmação nova na mesma autorização grava a lista completa de novo (R1); `http` só na própria máquina |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_COMPARTILHAR.md`
