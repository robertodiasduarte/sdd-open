# DEFINE: Compartilhar pelo agente (F80)

> Uma skill (`sdd-compartilhar`) que publica, de dentro do agente de código, a base de conhecimento, o estudo de
> engenharia reversa ou a especificação do aluno na biblioteca do grupo, com limpeza de dado privado numa cópia, uma
> confirmação única e login por link de aprovação.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_COMPARTILHAR |
| **Código** | F80.1 |
| **Date** | 2026-12-22 |
| **Author** | define-agent (pipeline autônomo autorizado por Roberto Dias Duarte) |
| **Status** | Ready for UX Review |
| **Clarity Score** | 15/15 |

---

## Problem Statement

O aluno que produziu uma KB, um estudo de engenharia reversa ou uma especificação com o método não tem como publicá-los
na biblioteca do grupo: hoje só a equipe publica, com a sessão do navegador (que abre a conta inteira) copiada à mão e a
limpeza feita arquivo por arquivo. O servidor da biblioteca já está no ar e fechado, à espera desta skill.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que usa o método num agente de código | autor | não tem caminho para publicar e teme mandar dado de cliente junto |
| Colega que lê a biblioteca | leitor, e o agente dele | poucos exemplos reais; o que baixa pode trazer instrução escondida |
| Quem mantém uma biblioteca | dono do servidor | recebe envio com dado pessoal, ou não recebe nada |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | publicar os 3 tipos (`kb_sdd`, `engenharia_reversa`, `especificacao`) como item novo, pelo contrato v1 |
| **MUST** | limpar o dado privado numa cópia, com os originais byte a byte iguais |
| **MUST** | nada sai sem a confirmação da pessoa sobre exatamente o que vai sair |
| **MUST** | a permissão existe só na memória do processo que envia |
| **MUST** | sem biblioteca configurada, dizer isso e não enviar nada |
| **MUST** | explicar cada recusa do servidor em português, com o arquivo e o conserto, sem mostrar o dado |
| **SHOULD** | trocar nome de cliente e valores na cópia, por proposta do agente aprovada pela pessoa |
| **SHOULD** | contrato v1 público no pacote, com comando que compara a cópia com o original |
| **COULD** | — |

---

## Success Criteria

- [ ] 3 de 3 tipos publicados de ponta a ponta contra um servidor falso que segue o contrato v1
- [ ] 0 bytes alterados nos arquivos de origem em toda a suíte
- [ ] 0 ocorrências da permissão em saída, projeto e pasta temporária, no sucesso, na recusa e na interrupção
- [ ] 100% dos pares passo e código do contrato, nos 5 passos do terminal, com frase própria em português
- [ ] 0 pedidos de rede sem biblioteca configurada, sem selo ou com selo que não confere
- [ ] em `sdd/kb/` e `sdd/features/` deste repositório, 0 cortes de CPF, CNPJ, telefone e chave em número de norma, data
  ou versão

---

## Definições

- **Cópia:** a pasta `sdd/compartilhar/<id>/` do projeto, com um `.gitignore` próprio que ignora tudo; some depois de
  publicada ou descartada.
- **Selo:** o resumo SHA-256 de tudo o que a pessoa viu na confirmação: tipo, título, descrição, categoria, endereço da
  biblioteca, e nome e conteúdo de cada arquivo.
- **Código do terminal:** o segredo que `abrir` devolve e que se troca uma vez pela permissão. Vale 10 minutos.
- **Permissão:** o segredo de 30 minutos que autoriza `criar-rascunho`, `registrar` e `publicar`.
- **Registro de envio:** o arquivo `sdd/compartilhar/registro.jsonl`, fora do git e fora da cópia, que fica no computador
  do autor depois que a cópia some: o que saiu, quando, para onde e com que resultado.
- **Corte:** um trecho tirado da cópia. O relato traz arquivo, linha e tipo, nunca o trecho.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a pessoa pede para compartilhar uma pasta de `sdd/kb/`, um `ENGENHARIA_REVERSA_*.md` ou um par `BRAINSTORM_*.md` e `DEFINE_*.md`, the system **shall** criar a cópia só com os arquivos daquele tipo, fora do git, e deixar cada original com o mesmo SHA-256 de antes; se o identificador sorteado já existe, **shall** sortear outro sem tocar na cópia existente | test |
| AT-002 | Optional | **Where** `compartilhar.biblioteca_url` está vazio, ausente ou não é um endereço `https` válido, the system **shall** dizer que não há biblioteca configurada (ou que o endereço não vale), sem criar cópia e com 0 pedidos de rede; **where** está preenchido, **shall** usar só esse endereço | test |
| AT-003 | Event-driven | **When** a cópia é criada ou reconferida, the system **shall** tirar dela o dado escrito em cada forma da lista "Formas garantidas da limpeza" (G1 a G7), manter o texto da lista "O que fica" (K1 a K4), relatar cada corte por arquivo, linha e tipo sem o valor, com "confira o resto da linha" quando o fim de um caminho é incerto, e **shall** dizer no cartão que a limpeza automática não pega tudo e o que ela não garante | test |
| AT-004 | Unwanted | **If** o conteúdo traz instrução escondida (comentário HTML ou caractere invisível, o hífen suave inclusive) ou uma ordem visível para o agente ("publique sem perguntar"), **then** the system **shall** tirar da cópia o que é escondido, avisar da ordem visível por arquivo e linha, e continuar com 0 pedidos de rede até a confirmação | test |
| AT-005 | Unwanted | **If** a origem está fora do recorte (Design, também dentro de `sdd/kb/` ou posto na cópia, código, extensão não aceita, link simbólico, caminho fora do projeto, arquivo acima de 1 MB, mais arquivos que o limite do tipo, especificação sem DEFINE), **then** the system **shall** recusar dizendo o arquivo e o motivo, sem deixar cópia | test |
| AT-006 | Unwanted | **If** `autorizar` ou `enviar` é chamado sem o selo, ou com um selo que não confere com os arquivos, o título, a descrição, a categoria, o tipo ou o endereço de agora, **then** the system **shall** parar com 0 pedidos de rede e pedir uma nova confirmação | test |
| AT-007 | Event-driven | **When** a pessoa confirma e autoriza no navegador, the system **shall** mostrar o link e o código, criar o rascunho, registrar cada arquivo e publicar, nesta ordem, de modo que o servidor receba exatamente os bytes da cópia, e **shall** apagar a cópia no fim | test |
| AT-008 | State-driven | **While** a pessoa não decidiu na página, the system **shall** consultar em intervalo nunca menor que o que o servidor pediu, sair com o código "aguardando" ao fim da espera pedida e permitir continuar de onde parou | test |
| AT-009 | Unwanted | **If** o envio termina, falha, é recusado ou é interrompido, **then** the system **shall** não deixar a permissão em saída, projeto ou pasta temporária em nenhum momento, apagar o código do terminal quando ele deixa de servir, mandar a permissão só nos 3 passos que a pedem e nunca seguir redirecionamento | test |
| AT-010 | Unwanted | **If** o servidor recusa com um código do contrato, **then** the system **shall** dizer em português o que barrou, em qual arquivo e como corrigir, com saída diferente de 0 e sem mostrar o dado; **if** o código é desconhecido ou a resposta traz texto próprio, **then shall** usar uma frase genérica e nunca repetir o texto do servidor | test |
| AT-011 | Unwanted | **If** a rede cai ou o servidor responde 503, **then** the system **shall** tentar de novo até 3 vezes só quando a repetição não duplica nada, e, se a queda foi no `publicar`, **shall** dizer que não sabe se publicou e mandar conferir na biblioteca antes de repetir; em `publicar`, só uma recusa 4xx (menos 408) ou um 503 com código do contrato vale como "não publicou"; e, enquanto uma tentativa do mesmo conteúdo, ou do mesmo título na mesma biblioteca, estiver nessa dúvida, `autorizar` e `enviar` **shall** parar com 0 pedidos de rede até a pessoa dizer que conferiu (`--conferi`), e o cartão **shall** avisar; dois comandos ao mesmo tempo no projeto **shall not** rodar | test |
| AT-012 | Ubiquitous | O pacote **shall** trazer o contrato v1 idêntico ao original (SHA-256 preso em teste), comparar outra cópia com ele por comando, e instalar a skill num projeto novo com os adaptadores de Claude Code e Codex gerados pelo `sync` | test |
| AT-013 | Unwanted | **If** o registro de envio não pode ser gravado, **then** the system **shall** recusar o envio com 0 pedidos de rede em `enviar` e dizer o motivo; e, em todo envio iniciado, **shall** deixar no registro data e hora em UTC, tipo, título, endereço da biblioteca, selo, nome e SHA-256 de cada arquivo da cópia, quantidade de cortes por tipo e resultado (publicado, recusado, interrompido ou não se sabe), sem a permissão, sem o código do terminal e sem nenhum trecho cortado | test |
| AT-014 | Unwanted | **If** o título, a descrição, um nome de arquivo ou uma resposta do servidor traz quebra de linha ou caractere de controle, **then** the system **shall** recusar ou neutralizar o caractere, de modo que nem o registro ganhe uma linha a mais nem a tela mostre texto forjado | test |

**Padrões considerados:** While — AT-008. If/Then — AT-004 a AT-006, AT-009 a AT-011, AT-013 e AT-014. Where — AT-002. São
14 ATs, 4 acima do alvo: AT-009 (segredo) e AT-012 (contrato e instalação) ficam separados porque cada um tem dono e risco
próprios; AT-013 veio da governança (G05) e AT-014 da segurança (S17).

### Formas garantidas da limpeza (AT-003)

Lista fechada, decidida pelo Roberto em 2026-12-22: o AT-003 é julgado por ela, e não por formas fora dela.

| # | O que sai | Formas garantidas |
|---|---|---|
| G1 | CPF e CNPJ com dígito verificador válido | com e sem pontuação; CNPJ alfanumérico |
| G2 | chave secreta | com prefixo conhecido dos detectores do pacote e de `limpeza.py`; chave privada PEM |
| G3 | senha ou token depois de rótulo, na mesma linha | rótulo `senha`, `password`, `token`, `api key`, `access key`, `secret`, `palavra-passe` ou `credencial`, seguido de `:` ou `=`, com ou sem negrito e crase; valor de 8 ou mais caracteres, com letra e número. Fica o que tem forma de lugar a preencher: `<SENHA_1>`, `[SENHA_1]`, `${SENHA}` |
| G4 | senha ou token em tabela Markdown ou na linha de baixo | o mesmo rótulo em qualquer ponto do cabeçalho da coluna, da primeira célula da linha ou de um título curto (até 8 palavras; com numeração, sublinhado por traços encostados ou dentro de citação, também), com o valor da G3 ao lado, ou sozinho na linha de baixo, com até 4 linhas em branco no meio |
| G5 | e-mail | `nome@dominio`, fora de `example.com` e afins |
| G6 | telefone do Brasil | celular com DDD, com ou sem `+55`, parêntese, espaço ou hífen; fixo com o DDD entre parênteses, com `+55`, com espaço ou hífen entre as três partes (`NN NNNN-NNNN`) ou logo depois de "telefone", "fone", "tel.", "celular", "WhatsApp", "fax" ou "contato"; os números seguintes separados por barra, com ou sem DDD, saem junto. Fica o número terminado em `1234-5678`, o de todo exemplo |
| G7 | caminho do computador | começo `/Users/`, `/home/`, `/Volumes/`, `C:\` e outras letras (também com `/`), `\\servidor\` (nome ou número de IP), `~/` seguido de pasta com maiúscula, `$HOME/` do mesmo jeito e `%USERPROFILE%\`. Sai até a extensão ou o fim do nome próprio; se sobra texto na linha e o fim não é claro, o relato manda conferir o resto da linha |

| # | O que fica |
|---|---|
| K1 | número com dígito verificador inválido, salvo o de 11 dígitos com a forma exata de um celular com DDD, que sai pela G6 |
| K2 | data: `22/12/2026`, `2026-12-22`, `22.12.2026`, `dez/2026`, `22 de dezembro de 2026`, também depois de um caminho; não vale logo depois de `senha:` e afins |
| K3 | número de norma: `Lei 14.133/2021`, `IN RFB 2.121/2022`, `NBC TG 47`, `NR-12`, `Solução de Consulta 72`, também depois de um caminho |
| K4 | endereço de exemplo (`example.com`), também depois de um caminho |

**O que a limpeza não garante** (o cartão diz, e o agente lê a cópia antes do sim): nome de pessoa ou de cliente fora de
caminho; senha no meio de uma frase, em tabela HTML ou sem rótulo da G3; valor com mais texto na mesma linha, embaixo de um
título, ou numa célula com frase; telefone fixo só com números e sem a palavra que o anuncia, que se confunde com código;
telefone com o DDD e o zero colados (`0NN…`), encostado em sublinhado de itálico, com as duas metades em forma de ano, ou
depois de barra que segue um número curto ou de exemplo; título sem marca (sem `#`, negrito ou sublinhado) com ponto no
meio; caminho de rede encostado em sublinhado de itálico, ou com pasta que começa por parêntese; `/users/nome` e
`~/projetos/nome` em minúscula e `/media/nome/`, que se confundem com endereço de site ou pasta comum; frase comum logo
depois de um caminho sem extensão, que pode sair junto, com aviso; na coluna ou no título de senha e token, valor com letra
e número que não é segredo, que sai também.

---

## Clarifications

### Session 2026-12-22

- [x] (escopo) As 6 perguntas abertas da ficha → respondidas no BRAINSTORM como decisões propostas pelo agente (contrato
  dentro da skill; Python; permissão só na memória; instrução escondida nos dois lados; só item novo; dado sintético);
  integrado em Goals, Definições e ATs
- [x] (dados) O que fazer com chave achada: mascarar ou tirar? → tirar a linha inteira: a máscara do pacote deixa os 4
  últimos caracteres, que aqui iriam a público; integrado no AT-003
- [x] (UX) Quem escolhe a categoria, se o contrato não lista as que existem? → a pessoa, com a lista do slot opcional
  `compartilhar.categorias`; sem a lista, o agente pergunta e a recusa do servidor é explicada; o pedido de uma lista
  no servidor vai para os ajustes do BUILD_REPORT; integrado em Constraints
- [x] (edge cases) Falha no meio do envio → a tentativa nova começa por rascunho novo: o v1 não apaga arquivo do
  rascunho, e retomar publicaria o que a pessoa tirou; integrado em Constraints
- [x] (terminologia) "Quem vai poder ver" → todo colega com acesso à biblioteca: o v1 não aceita item privado

### Governança

- [x] (governança) G05, registro do que foi enviado → aplicado como AT-013. Decisão do agente pela recomendação do revisor,
  dentro do pipeline autônomo autorizado por Roberto Dias Duarte; nenhum AT anterior contradiz o requisito
- [x] (governança) G14 e G16 → 2ª camada, não obrigatórios; a frase "a skill não retira item publicado" vai para o texto da
  confirmação e do fim (UX), sem AT próprio

### Segurança

- [x] (segurança) gatilhos: login, dado-de-terceiros, upload, ia
- [x] (segurança) já atendidos por AT: S10 (segredo guardado errado) pelo AT-009; S18 (instrução escondida) pelo AT-004 e
  pelo AT-006; S20 (agente com poder demais) pelo AT-006, AT-009 e AT-011 (confirmação da pessoa, permissão curta, até 3
  tentativas); S11 (chave no conteúdo) pelo AT-003
- [x] (segurança) S17 log que aceita linha forjada → aplicado como AT-014 (decisão do agente, mesma autorização)
- [x] (segurança) S01, S02, S04, S06, S07, S08, S09, S12 e S24 → são do servidor e da página da biblioteca, em outro
  repositório; esta feature não cria tabela, rota nem página

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f80_compartilhar.py && for n in $(seq -w 1 14); do grep -qE 'def test_at0'$n'_' tests/test_f80_compartilhar.py || { echo sem teste: AT-0$n; exit 1; }; done && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && test -f $P/.agents/skills/sdd-compartilhar/SKILL.md && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f80*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B scripts/testes-por-modulo.py --paralelo 4 --teto-unidade 900"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um caso `test_atNNN_` em `tests/test_f80_compartilhar.py`, com o lado que passa e o
lado que falha, contra um servidor HTTP falso local montado a partir do contrato v1.

---

## Out of Scope

- atualizar ou retirar item já publicado; listar ou baixar itens da biblioteca
- publicar Design, código, pacote completo ou qualquer tipo fora dos 3
- qualquer mudança no servidor ou na página da biblioteca (repositório e frente próprios)
- caminho para quem usa o método sem terminal; levar a skill ao sdd-starter
- achar nome de cliente por programa: o agente propõe e a pessoa aprova, sem garantia

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Privacidade | repositório público | nenhum nome de plataforma, domínio, e-mail, caminho de máquina ou número com forma de CPF no pacote, nos testes e nos logs |
| Technical | só bash, git e Python 3.9 da biblioteca padrão | sem dependência nova; Python achado por `sdd/bin/lib/python.sh` |
| Technical | contrato v1 fechado | a categoria não é listável; o rascunho não perde arquivo; sem item privado |
| Technical | macOS e Windows; Claude Code e Codex | saída em UTF-8; nada de permissão de arquivo como única proteção |
| Technical | testes sem rede externa | servidor falso em `127.0.0.1`; `http` só vale para esse endereço |
| Segurança | sem token real nem servidor de produção | a prova contra o servidor de verdade é da plataforma, depois da publicação |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-compartilhar/`, `sdd/config.example.yaml`, `tests/test_f80_compartilhar.py` | skill nova; o slot do endereço no config do projeto |
| **KB Domains** | nenhum | as bases do Open são normativas |
| **IaC Impact** | None | só arquivos do pacote |
| **LLM Prompts** | false | nenhum prompt de produção nem chamada de modelo: a skill é texto para o agente, e o script não usa IA |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | N.A. — skill nova; nada que já funciona muda | os detectores existentes são só lidos |
| **Governança** | GOVERNANCA_REVIEW_SDD_COMPARTILHAR.md · 1 aplicadas · 0 recusadas · 0 adiadas | 2026-12-22 |
| **Segurança** | 1 aplicados (S17) · 0 recusados · 0 adiados | 2026-12-22 |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration ou consulta | 2026-12-22 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-22 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-22 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | os detectores do pacote podem ser lidos como módulo, sem efeito ao carregar | copiar a regra, com teste de divergência | [x] `segredos.py` e `docs-varredura.py` têm guarda de `__main__` (Build confirma) |
| A-002 | o alarme de commit roda numa pasta git temporária sobre a cópia | reconferir só pelo programa | [ ] (Build) |
| A-003 | o Codex deixa o script usar a rede com a aprovação da pessoa | a skill explica a liberação | [ ] (depois da publicação) |
| A-004 | o servidor no ar responde como o contrato v1 | a frase genérica cobre; ajuste na plataforma | [ ] (revisão externa da plataforma) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | quem, o quê e por que hoje não dá |
| Users | 3 | autor, leitor e mantenedor |
| Goals | 3 | MUST verificáveis |
| Success | 3 | contagens fechadas |
| Scope | 3 | recorte vindo das Decisões da ficha |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-22 | define-agent | Initial version |
| 1.1 | 2026-12-22 | define-agent | Governança (G05 → AT-013) e segurança (S17 → AT-014); Clarity 15/15 antes e depois |
| 1.5 | 2026-12-22 | build-agent | Limites raros que o ciclo 7 achou, escritos em "não garante", pela regra do Roberto de que só achado grave barra a publicação |
| 1.4 | 2026-12-22 | build-agent | G4, G6 e K2 escritos com mais precisão depois do ciclo 6: o tamanho do título, os separadores do fixo, as palavras que anunciam telefone e os números seguidos por barra. Nenhuma garantia foi retirada |
| 1.3 | 2026-12-22 | build-agent | Texto da G3, G4, G6, G7 e K1 e os limites ajustados ao que a conferência do ciclo 5 achou: numeração, sublinhado, citação e barra passam a ser garantidos; o fixo só com números sem a palavra "telefone" vira limite escrito, aprovado pelo Roberto em 2026-12-22 |
| 1.2 | 2026-12-22 | build-agent | AT-003 fechado numa lista de formas garantidas, com os limites escritos no cartão. Decisão do Roberto, depois de 4 ciclos do avaliador acharem formas novas de um critério aberto |

---

## Next Step

**Ready for:** `/sdd-ux-review sdd/features/DEFINE_SDD_COMPARTILHAR.md`
