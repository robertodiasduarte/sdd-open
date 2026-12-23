# BUILD REPORT: SDD_COMPARTILHAR (F80, a skill sdd-compartilhar)

> A skill publica, de dentro do agente, uma base de conhecimento, uma engenharia reversa ou uma especificação (Brainstorm + Define)
> na biblioteca do grupo. A pessoa confirma uma vez, autoriza por link no navegador, e o que sai é uma cópia limpa: os originais
> não mudam. Sem endereço configurado, nada é copiado nem enviado.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_COMPARTILHAR |
| **Date** | 2026-12-22 |
| **Author** | build-agent (pipeline autônomo pedido pelo Roberto) |
| **DEFINE** | [DEFINE_SDD_COMPARTILHAR.md](../features/DEFINE_SDD_COMPARTILHAR.md) (14 ATs) |
| **DESIGN** | [DESIGN_SDD_COMPARTILHAR.md](../features/DESIGN_SDD_COMPARTILHAR.md) |
| **Status** | Built: o avaliador deu NEEDS_WORK nos 7 ciclos (do 3º ao 7º, autorizados pelo Roberto, só no AT-003); no 7º não houve achado grave, e pela regra que ele fixou (só achado grave barra) os 3 médios foram consertados com teste e os raros viraram limite escrito, sem um 8º ciclo |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | o File Manifest inteiro, mais 5 rodadas da revisão externa e 4 ciclos do avaliador |
| **Lines of Code** | scripts da skill 2043; `tests/test_f80_compartilhar.py` com 88 testes; `tests/biblioteca_falsa.py` 160 |
| **Tests Passing** | os 88 da F80 sobre o código final; suíte inteira: ver "Verification Results" |
| **Agents Used** | revisor externo `codex`, 2º revisor `qwen`, auditor `deepseek`, desempate `claude`; avaliador de contexto fresco (4 ciclos) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| número longo barrado no pacote | LM-012 | ✔ tratado | SHA-256 do contrato partido por hífens no teste |
| saída em cp1252 no Windows | LM-014, LM-015, LM-030 | ✔ tratado (mordeu) | `reconfigure` em `compartilhar.py`; faltava o bloco no arquivo de teste, achado por `test_f16w2_saida` |
| `MANIFEST.txt` | LM-037 | ✔ tratado | os arquivos novos do pacote têm linha |
| fixture com forma de segredo | LM-054 | ✔ tratado (mordeu) | o gitleaks lia segredo numa frase de teste; literal partido |
| redirecionamento leva a permissão | LM-057 | ✔ tratado | `redirect_request` devolve `None`; teste com 5 desvios |
| versão em mais de um arquivo | LM-061 | ✔ tratado | 1.0.1 nos 3; `check-versions` verde |
| fim de linha trocado na leitura | LM-064 | ✔ tratado | leitura e escrita em bytes |
| suíte com `&` | LM-082 | ✔ tratado | segundo plano da ferramenta, sob `caffeinate` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Testes
sup: `trava` `pasta criada pelo teste` `vermelho antes`
regra: Teste de um conserto que prepara o cenário com a própria função consertada pode criar o estado que esconde o defeito, e passa também no código antigo. **Do instead:** rodar todo teste de conserto contra o commit anterior e exigir que cada um falhe, um a um, não só o conjunto.
evidencia: sdd/reports/evidence/SDD_COMPARTILHAR/REVISAO-3.antes.log (test_at011_a_trava_vem_antes_da_pasta_das_copias)
ficha: F80
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Segurança
sup: `limpeza de dado` `regex` `caminho com espaço` `falso alarme`
regra: Regra de limpeza alargada para pegar mais uma forma de dado passa a apagar data, norma e número legítimos. **Do instead:** cada forma nova entra com um par de testes, o dado que sai e o texto vizinho que fica, e a regra roda sobre todos os documentos do repositório antes do commit.
evidencia: sdd/reviews/AVALIACAO_SDD_COMPARTILHAR_20261222-ciclo2.md (B1)
ficha: F80
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Notes |
|---|------|-------|--------|-------|
| 1 | recorte, limpeza, envio, comando e textos da skill | (direct) | ✅ Complete | `AT-nnn.antes.log` vermelhos antes |
| 2 | servidor falso pelo contrato v1 e os testes | (direct) | ✅ Complete | nenhum pedido a servidor real |
| 3 | README, guia, MANIFEST, configuração de exemplo e testes de contagem | (direct) | ✅ Complete | |
| 4 | contrato de aceite: 5 propostas | (direct) | ✅ Complete | 0701f231 |
| 5 | 5 sabotagens do DESIGN | (direct) | ✅ Complete | 5 de 5 pegas, refeitas no código do ciclo 2 (bbaeb6da) |
| C1 | 11 achados do ciclo 1 do avaliador | (direct) | ✅ Complete | 1f7240de |
| C2 | achados do ciclo 2 do avaliador | (direct) | ✅ Complete | 9efc2ae6 |
| C3 | rodadas 1, 2 e 3 da revisão externa | (direct) | ✅ Complete | 3875454f, 4eb02f3b, 59894c4c |
| C4 | ciclo 3 do avaliador e rodada 4 da revisão externa | (direct) | ✅ Complete | fim de caminho incerto para antes da data e avisa; prazo único por pedido |
| C5 | ciclo 4 do avaliador e rodada 5 da revisão externa | (direct) | ✅ Complete | aviso por padrão depois do caminho; rótulo em qualquer ponto; junção do Windows |
| C6 | ciclo 5 do avaliador (conferência da lista fechada) | (direct) | ✅ Complete | título numerado, sublinhado ou em citação; tabela com descrição longa; telefone com barra ou encostado; servidor com número de IP |
| C7 | ciclo 6 do avaliador (conferência curta) | (direct) | ✅ Complete | regra de telefone refeita (números com barra, com e sem DDD); título com ponto no meio; servidor com pasta de 1 ou 2 letras; tabela muito larga sem lentidão |
| C8 | ciclo 7 do avaliador (última conferência) | (direct) | ✅ Complete | senha em forma de mês e ano; fixo com metade em forma de ano; servidor com nome ou pasta curta; limites raros escritos no DEFINE 1.5 |

---

## Drift detectado

| # | O que divergiu do DESIGN | Decisão | Ação |
|---|--------------------------|---------|------|
| 1 | o item 27 do manifest (`test_f66_abertura.py`) não precisou mudar; `test_f21_textos.py` e `test_f27_textos.py` precisaram | revisar a spec | registrado aqui |
| 2 | a dúvida "não sei se publicou" vale por tentativa e por conteúdo ou título, não só pelo selo | revisar a spec | DESIGN, "Contrato de aceite" |
| 3 | trava de um comando por vez e login preso à biblioteca que o emitiu | revisar a spec | DESIGN, "Contrato de aceite" |
| 4 | a consulta tem 5 s de folga além da espera pedida | revisar a spec | sem ela, a permissão a caminho se perderia |
| 5 | linha muito longa é lida em janelas de 2000 caracteres, e o telefone de exemplo 1234-5678 fica | revisar a spec | registrado aqui |
| 6 | os arquivos foram construídos antes de `sdd-drive iniciar` | registrar | sem efeito no código |

O DESIGN ganhou a seção "Contrato de aceite" depois da revisão D3. As decisões revisadas não mudaram, mas o `sdd-drive` compara o
arquivo inteiro e pediu uma rodada D4, acima do teto de 3. O Roberto autorizou e ela terminou PRONTO.

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

### Testes

| O quê | Código | Resultado |
|---|---|---|
| 88 testes da F80 | final | verdes |
| `check-versions --base origin/main` | final | verde |
| `publish-gate` no pacote montado | final | verde |
| 8 arquivos de teste que a frente alterou | final | verdes |
| suíte inteira, dentro do Verify Gate | final (e6e60ebb) | 1211 grupos, 4880 testes, 12 pulados, 0 falhas, 0 erros |

**Verify Gate:** `exit 0` na rodada 2 do drive, sobre o commit cb461ab0 (`evidence/SDD_COMPARTILHAR/DRIVE-gate-r2.log`). Repetido na
release com `--strict`, sobre o commit ef0ac222, também com `exit 0` (`evidence/SDD_COMPARTILHAR/VERIFY-GATE-release.log`). Rodou sem a proteção de
`rm` da sessão do Claude Code só nesse comando, como o Roberto autorizou: com ela, `test_python_resolver.Limpeza` falha aqui e passa no GitHub. A
rodada 1 (`DRIVE-gate-r1.log`) tinha parado no `publish-gate`, já consertado.

**Status:** ✅ `exit 0`

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

- complexidade não medida: lizard ausente
- duplicação não medida: jscpd ausente

---

## Segurança

- A permissão do terminal fica só na memória; o código do login fica num arquivo do dono, fora do projeto, e é apagado (AT-009).
- Instrução escondida sai da cópia; ordem visível é avisada e não é obedecida (AT-004).
- Log sem linha forjada (AT-014) e nenhum texto do servidor na tela (AT-010).
- **Limites aceitos:** senha em frase corrida pode passar, e o cartão de confirmação avisa. O último nome de uma pasta em minúscula gera
  o aviso "confira o resto da linha", e uma frase comum depois do caminho pode sumir com o mesmo aviso. Ficam sem aviso `/users/nome` em minúscula e
  `/media/nome/…`, que se confundem com endereço de site, o rótulo "JWT" com valor fora da forma de JWT e senha em tabela HTML. Numa coluna Token, valor alfanumérico é cortado mesmo se não for segredo.
- Quem protege o leitor do conteúdo publicado é também o agente dele: a skill limpa na saída, não na leitura.

---

## Ajustes no servidor (frente BIBLIOTECA_SDD)

Nenhum impede a skill de funcionar. Hoje ela supõe esses valores localmente, e o servidor continua mandando.

| # | Ajuste pedido | Por quê |
|---|---|---|
| 1 | pôr no contrato a lista de categorias aceitas | a pessoa só descobre a categoria errada depois de autorizar |
| 2 | pôr no contrato os limites: tamanho, número de arquivos e extensões por tipo | se o servidor mudar, a skill confere pelo valor antigo |
| 3 | um passo para apagar o rascunho | envio recusado no meio deixa um rascunho que o terminal não consegue tirar |

---

## Decidi sozinho (recibos do drive)

| Decisão | Como desfazer |
|---|---|
| contrato de aceite: 5 propostas aceitas | reverter 0701f231 |
| trava de um comando por vez no projeto | tirar `trava` de `main` em `compartilhar.py` |
| depois da dúvida no `publicar`, só `autorizar --conferi` libera | reverter o trecho em `c_autorizar` |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Contrato de aceite:** 5 propostas, 5 aceitas (DESIGN, "Contrato de aceite").
**Veredito do avaliador:** NEEDS_WORK nos 4 ciclos · `AVALIACAO_SDD_COMPARTILHAR_20261222-ciclo1.md` · `AVALIACAO_SDD_COMPARTILHAR_20261222-ciclo2.md` · `AVALIACAO_SDD_COMPARTILHAR_20261222-ciclo3.md` · `AVALIACAO_SDD_COMPARTILHAR_20261222-ciclo4.md`

- **Ciclo 1:** 11 achados, todos consertados. Parte desses consertos criou uma regressão.
- **Ciclo 2:** 12 dos 14 ATs passaram. O AT-003 reprovou (a limpeza apagava data e norma, e deixava sair algumas formas de senha e de caminho) e
  o AT-011 reprovou só na letra. Tudo consertado; as sondas do avaliador, refeitas por quem construiu, não reproduzem mais.
- **Ciclo 3 (autorizado):** 13 dos 14 ATs passaram. O AT-003 reprovou por formas vizinhas: data e norma que sumiam depois de um caminho,
  nome em pasta com "Ltda." ou "S.A.", e coluna "Access token". C1 a C6 foram tratados. A regra mudou: em vez de acertar sempre o fim do
  caminho, o corte para antes de data, norma e número e avisa quando não tem certeza.
- **Ciclo 4 (autorizado):** de novo 13 de 14. O AT-003 reprovou em formas vizinhas: "API token" em coluna, "Senha atual" em título, travessão
  no nome da pasta e "dez/2026" ou "NR-12" depois de um caminho. D1 a D6 foram tratados (de D6 fica `/media/…`), e o aviso virou o padrão:
  só cala quando nada sobra na linha.
- **O que se aprendeu:** o AT-003 pede uma limpeza sem lista fechada de formas, e cada ciclo acha mais uma. Por decisão do
  Roberto (2026-12-22), o AT-003 passou a ter uma lista fechada de formas garantidas, com os limites no DEFINE (1.2) e no cartão.
- **Ciclo 5 (conferência da lista, autorizado):** 13 de 14. O AT-003 reprovou porque a G4 e a G6 prometiam mais do que o código fazia: senha sob
  título numerado ou em tabela com descrição longa, e telefone com barra ou encostado em ponto. Consertado, com 81 casos vermelhos no código
  anterior (`AVAL-c5-consertos.antes.log`); as sondas do avaliador, repetidas sobre o código novo, deram 0 fora do esperado na G3, G4, G6, G7 e
  K1 a K4 (29.562 casos). O que ficou de fora virou limite escrito no DEFINE (1.3) e no cartão. Quem repetiu as sondas foi quem construiu, não um avaliador novo.
- **Ciclo 6 (conferência curta, autorizado):** reprovou de novo no AT-003, e um dos achados era regressão do conserto anterior: em dois telefones
  com DDD separados por barra, o segundo passou a ficar. A regra de telefone foi refeita, e `test_at003_dois_telefones_com_barra_saem_os_dois`
  cruza a forma do primeiro, a do segundo e a barra. As sondas do avaliador, refeitas por quem construiu, deram 0 fora do esperado em G3, G4
  (título e tabela), G6 com barra e G7; nos 796 documentos do repositório o resultado é igual ao de antes.
- **Ciclo 7 (última conferência, autorizada com a regra "só achado grave barra"):** nenhum achado grave; 3 médios, um deles regressão do
  ciclo 6 (senha em forma de mês e ano). Os 3 foram consertados, com 39 casos vermelhos no código anterior (`AVAL-c7-consertos.antes.log`). O
  sorteio de regressão do avaliador, refeito por quem construiu, só trouxe as formas raras já escritas como limite.

---

## Acceptance Test Verification

O "Antes" é o teste rodado antes do código; o `AT-nnn.log` é o mesmo comando sobre o código final. `true` quer dizer que o teste
passa: no AT-003, a última palavra do avaliador foi FAIL, sobre o código anterior ao conserto.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a pessoa pede para compartilhar uma pasta de `sdd/kb/`, um `ENGENHARIA_REVERSA_*.md` ou um par `BRAINSTORM_*.md` e `DEFINE_*.md`, the system **shall** criar a cópia só com os arquivos daquele tipo, fora do git, e deixar cada original com o mesmo SHA-256 de antes; se o identificador sorteado já existe, **shall** sortear outro sem tocar na cópia existente | `evidence/SDD_COMPARTILHAR/AT-001.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-001.log` |
| AT-002 | **Where** `compartilhar.biblioteca_url` está vazio, ausente ou não é um endereço `https` válido, the system **shall** dizer que não há biblioteca configurada (ou que o endereço não vale), sem criar cópia e com 0 pedidos de rede; **where** está preenchido, **shall** usar só esse endereço | `evidence/SDD_COMPARTILHAR/AT-002.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-002.log` |
| AT-003 | **When** a cópia é criada ou reconferida, the system **shall** tirar dela o dado escrito em cada forma da lista "Formas garantidas da limpeza" (G1 a G7), manter o texto da lista "O que fica" (K1 a K4), relatar cada corte por arquivo, linha e tipo sem o valor, com "confira o resto da linha" quando o fim de um caminho é incerto, e **shall** dizer no cartão que a limpeza automática não pega tudo e o que ela não garante | `evidence/SDD_COMPARTILHAR/AT-003.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-003.log` · `evidence/SDD_COMPARTILHAR/AT-003.sabotagem.log` · `evidence/SDD_COMPARTILHAR/REVISAO-4.antes.log` |
| AT-004 | **If** o conteúdo traz instrução escondida (comentário HTML ou caractere invisível, o hífen suave inclusive) ou uma ordem visível para o agente ("publique sem perguntar"), **then** the system **shall** tirar da cópia o que é escondido, avisar da ordem visível por arquivo e linha, e continuar com 0 pedidos de rede até a confirmação | `evidence/SDD_COMPARTILHAR/AT-004.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-004.log` |
| AT-005 | **If** a origem está fora do recorte (Design, também dentro de `sdd/kb/` ou posto na cópia, código, extensão não aceita, link simbólico, caminho fora do projeto, arquivo acima de 1 MB, mais arquivos que o limite do tipo, especificação sem DEFINE), **then** the system **shall** recusar dizendo o arquivo e o motivo, sem deixar cópia | `evidence/SDD_COMPARTILHAR/AT-005.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-005.log` |
| AT-006 | **If** `autorizar` ou `enviar` é chamado sem o selo, ou com um selo que não confere com os arquivos, o título, a descrição, a categoria, o tipo ou o endereço de agora, **then** the system **shall** parar com 0 pedidos de rede e pedir uma nova confirmação | `evidence/SDD_COMPARTILHAR/AT-006.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-006.log` · `evidence/SDD_COMPARTILHAR/AT-006.sabotagem.log` |
| AT-007 | **When** a pessoa confirma e autoriza no navegador, the system **shall** mostrar o link e o código, criar o rascunho, registrar cada arquivo e publicar, nesta ordem, de modo que o servidor receba exatamente os bytes da cópia, e **shall** apagar a cópia no fim | `evidence/SDD_COMPARTILHAR/AT-007.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-007.log` |
| AT-008 | **While** a pessoa não decidiu na página, the system **shall** consultar em intervalo nunca menor que o que o servidor pediu, sair com o código "aguardando" ao fim da espera pedida e permitir continuar de onde parou | `evidence/SDD_COMPARTILHAR/AT-008.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-008.log` · `evidence/SDD_COMPARTILHAR/REVISAO-3.antes.log` |
| AT-009 | **If** o envio termina, falha, é recusado ou é interrompido, **then** the system **shall** não deixar a permissão em saída, projeto ou pasta temporária em nenhum momento, apagar o código do terminal quando ele deixa de servir, mandar a permissão só nos 3 passos que a pedem e nunca seguir redirecionamento | `evidence/SDD_COMPARTILHAR/AT-009.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-009.log` · `evidence/SDD_COMPARTILHAR/AT-009.sabotagem.log` |
| AT-010 | **If** o servidor recusa com um código do contrato, **then** the system **shall** dizer em português o que barrou, em qual arquivo e como corrigir, com saída diferente de 0 e sem mostrar o dado; **if** o código é desconhecido ou a resposta traz texto próprio, **then shall** usar uma frase genérica e nunca repetir o texto do servidor | `evidence/SDD_COMPARTILHAR/AT-010.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-010.log` |
| AT-011 | **If** a rede cai ou o servidor responde 503, **then** the system **shall** tentar de novo até 3 vezes só quando a repetição não duplica nada, e, se a queda foi no `publicar`, **shall** dizer que não sabe se publicou e mandar conferir na biblioteca antes de repetir; em `publicar`, só uma recusa 4xx (menos 408) ou um 503 com código do contrato vale como "não publicou"; e, enquanto uma tentativa do mesmo conteúdo, ou do mesmo título na mesma biblioteca, estiver nessa dúvida, `autorizar` e `enviar` **shall** parar com 0 pedidos de rede até a pessoa dizer que conferiu (`--conferi`), e o cartão **shall** avisar; dois comandos ao mesmo tempo no projeto **shall not** rodar | `evidence/SDD_COMPARTILHAR/AT-011.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-011.log` · `evidence/SDD_COMPARTILHAR/AT-011.sabotagem.log` · `evidence/SDD_COMPARTILHAR/REVISAO-3.antes.log` |
| AT-012 | O pacote **shall** trazer o contrato v1 idêntico ao original (SHA-256 preso em teste), comparar outra cópia com ele por comando, e instalar a skill num projeto novo com os adaptadores de Claude Code e Codex gerados pelo `sync` | `evidence/SDD_COMPARTILHAR/AT-012.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-012.log` |
| AT-013 | **If** o registro de envio não pode ser gravado, **then** the system **shall** recusar o envio com 0 pedidos de rede em `enviar` e dizer o motivo; e, em todo envio iniciado, **shall** deixar no registro data e hora em UTC, tipo, título, endereço da biblioteca, selo, nome e SHA-256 de cada arquivo da cópia, quantidade de cortes por tipo e resultado (publicado, recusado, interrompido ou não se sabe), sem a permissão, sem o código do terminal e sem nenhum trecho cortado | `evidence/SDD_COMPARTILHAR/AT-013.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-013.log` · `evidence/SDD_COMPARTILHAR/AT-013.sabotagem.log` |
| AT-014 | **If** o título, a descrição, um nome de arquivo ou uma resposta do servidor traz quebra de linha ou caractere de controle, **then** the system **shall** recusar ou neutralizar o caractere, de modo que nem o registro ganhe uma linha a mais nem a tela mostre texto forjado | `evidence/SDD_COMPARTILHAR/AT-014.antes.log` | true | `evidence/SDD_COMPARTILHAR/AT-014.log` |

**Sem prova:** o envio ao servidor de verdade (proibido nesta frente), a execução no Windows, inclusive a junção de verdade (só o GitHub roda) e se o contador entende o
cartão de confirmação.

---

## Revisão externa do código

Ledger: `sdd/reviews/LEDGER_REVISAO_SDD_COMPARTILHAR.md` (lint verde). Custo nominal das 5 rodadas: cerca de US$ 7,02.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Vermelho antes |
|---|---|---|---|---|---|
| 1 | EXTERNAL_REVIEW_20261222-122326 | 5 | 5 | 0 | `evidence/SDD_COMPARTILHAR/REVISAO-1.antes.log` |
| 2 | EXTERNAL_REVIEW_20261222-124714 | 4 | 4 | 0 | `evidence/SDD_COMPARTILHAR/REVISAO-2.antes.log` |
| 3 | EXTERNAL_REVIEW_20261222-130554 | 7 | 3 | 4 | `evidence/SDD_COMPARTILHAR/REVISAO-3.antes.log` |
| 4 | EXTERNAL_REVIEW_20261222-133836 | 7 | 4 | 3 | `evidence/SDD_COMPARTILHAR/REVISAO-4.antes.log` |
| 5 | EXTERNAL_REVIEW_20261222-140354 | 3 | 1 | 2 | `evidence/SDD_COMPARTILHAR/REVISAO-5.antes.log` |

As rodadas 4, 5 e D4 (DESIGN, `EXTERNAL_REVIEW_20261222-133841`, PRONTO) passaram do teto com o OK do Roberto. Na 4 e na 5
houve achado grave que virou conserto, e o método pede outra rodada sobre o código novo: `sdd-fluxo.sh loop` responde BLOQUEADO. Não houve 6ª
rodada: por decisão do Roberto (2026-12-22), o que mudou depois da 5ª foi conferido pelo avaliador nos ciclos 5, 6 e 7.

---

## Depois da 1ª tentativa de publicar

A tag v2.69.0 foi barrada pela CI do Windows (6 das 16 fatias, todas em testes da F80). Eram três causas:

| Causa | Onde | Conserto | Vermelho antes |
|---|---|---|---|
| a segunda conferência deixava `sdd-conferencia-*` na pasta temporária, com a cópia dos arquivos: no Windows os objetos do git são só leitura, e o `rmtree` desistia calado | skill | libera a permissão, apaga e avisa se ainda sobrar | `evidence/SDD_COMPARTILHAR/CI-windows-temporaria.antes.log` |
| com a junção em `sdd/compartilhar`, a skill recusava e não gravava nada fora do projeto, mas a mensagem falava em espaço em disco | skill | a mensagem diz que é um atalho | `evidence/SDD_COMPARTILHAR/CI-windows-atalho.antes.log` |
| o teste lia `.trava`, que o Windows não deixa ler enquanto está travada, e apagava uma pasta já apagada | teste | `.trava` (vazia) fica fora da leitura; a limpeza repetida saiu | a própria CI |

A skill foi a 1.0.1 e a versão a v2.69.1. Antes da tag nova, a suíte do Windows roda num ramo de prova.
A 1ª prova achou um resto: a barra do Windows saía como `?` na mensagem do atalho; consertado em `recorte.py`.
A 2ª achou uma corrida: o relógio do Windows anda em saltos de 16 ms, e a consulta podia sair um instante antes do intervalo
pedido pelo servidor; a espera ganhou 50 ms de folga (`evidence/SDD_COMPARTILHAR/CI-windows-relogio.antes.log`). Na mesma
prova, a suíte do Mac passou do teto de 2 h do workflow, sem falha; na `main` ela já levava de 107 a 118 min antes da F80.
Na 3ª prova, Windows e Linux ficaram verdes e o Mac foi cortado mais duas vezes, com cerca de 4.590 dos 4.880 testes feitos e
nenhum vermelho. O teto foi de 120 a 180 min em `release.yml` e `publish-gate.yml`, com o OK do Roberto
(`evidence/SDD_COMPARTILHAR/CI-mac-teto.antes.log`).

---

## Final Status

### Overall: ✅ pronto para publicar, com avisos

- [x] Tarefas do manifest completas
- [x] 14 ATs com log de evidência
- [x] Revisão externa sem achado em aberto
- [ ] Avaliador de contexto fresco com PASS: NEEDS_WORK no ciclo 7, sem achado grave; os 3 médios consertados com teste (regra do Roberto: só achado grave barra)
- [ ] Revisão externa sobre a versão final: parou na rodada 5, por decisão do Roberto
- [x] Revisão do DESIGN sobre o texto final (D4)
- [x] Verify Gate com `exit 0`

## Next Step

`/sdd-release`, já autorizada pelo Roberto com o teste final verde.
