# BRAINSTORM: Compartilhar pelo agente (F80, sdd-compartilhar)

> Exploratory session to clarify intent and approach before requirements capture

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_COMPARTILHAR |
| **Date** | 2026-12-22 |
| **Author** | brainstorm-agent (sessão autônoma, pipeline autorizado por Roberto Dias Duarte) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** uma skill que publica, de dentro do agente de código, o que o aluno já produziu com o método (base de
conhecimento, engenharia reversa e especificação = Brainstorm + Define) na biblioteca do grupo, com login por link de
aprovação, limpeza de dado privado numa cópia e uma confirmação única antes do envio.

**Decisões anteriores ao Brainstorm (ficha `sdd/frentes/F80.md`; não reabertas):** a skill mora no SDD Open, sem nome de
plataforma; o endereço vem da configuração do projeto; publica só os 3 tipos; login por link de aprovação, sem chave
pessoal nem sessão colada; sem caminho para quem não usa terminal; a biblioteca só abre depois desta skill publicada e
da revisão externa do servidor.

**Context Gathered:**
- O servidor da biblioteca de origem já está no ar, com a abertura desligada, e o contrato v1 está fechado: 8 passos,
  3 tipos, código e frase para cada recusa. O terminal usa 5 deles: `abrir`, `consultar`, `criar-rascunho`,
  `registrar` e `publicar`. `ver` e `decidir` são da página; `registro` é da equipe.
- A permissão vale 30 minutos e é entregue uma vez, em `consultar`. O pedido vale 10 minutos.
- O detector local já existe em 3 peças do pacote: `sdd-higiene-dado/scripts/pre-commit.sh` (chave, CPF, CNPJ, `.env`,
  certificado), `sdd-release/scripts/segredos.py` (chave S11 e senha em atribuição) e `sdd/bin/docs-varredura.py`
  (CPF, CNPJ e e-mail com as exceções de exemplo).
- O servidor é mais largo que o detector local: aceita separador solto dentro do CPF e do CNPJ, lê CNPJ alfanumérico e
  recusa caractere invisível. A limpeza local precisa alcançar esses casos, ou a pessoa descobre só na recusa.
- O pacote já exige bash, git e Python 3.9 ou mais novo (`sdd/bin/lib/python.sh` acha o Python no Windows).

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-compartilhar/` | skill nova, com o script dentro da pasta dela |
| Relevant KB Domains | nenhum | as bases do Open são normativas (NBC e RTC) |
| IaC Patterns | N/A | sem infraestrutura; o servidor é de outro repositório |

---

## Discovery Questions & Answers

As 6 perguntas são as "Perguntas abertas" da ficha. As respostas são **decisões propostas pelo agente** (`ASSUMIDO`):
a sessão é autônoma e o Roberto as revisa no fim.

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | O contrato v1 vira especificação pública? Onde, e quem confere que a cópia não diverge? | **Sim, dentro da skill:** `references/contrato.v1.json`, cópia byte a byte, com `references/CONTRATO.md` explicando em português. O script **lê** as rotas e as frases dela, então a cópia não é enfeite. Um teste prende o SHA-256 da cópia, e `compartilhar.sh contrato --comparar <arquivo>` compara com o original de quem mantém uma biblioteca | outra biblioteca pode implementar o v1; mudança de contrato vira `contrato.v2.json` |
| 2 | Em que linguagem vai o script de envio? | **Python 3.9, só biblioteca padrão,** chamado por um `compartilhar.sh` fino que usa o `sdd/bin/lib/python.sh` | nada novo a instalar em macOS e Windows; JSON, base64 e HTTPS prontos |
| 3 | Onde o terminal guarda a permissão e como ela é apagada? | **Em lugar nenhum: só na memória do processo que envia.** O mesmo processo troca o código pela permissão, envia e termina. Entre os dois comandos só existe o código do terminal, que vale 10 minutos e uma troca: fica num arquivo só do dono, na pasta temporária do sistema, fora do projeto, e é apagado na troca, na recusa ou no descarte | não há permissão para vazar nem para esquecer; se o processo cai, a pessoa autoriza de novo |
| 4 | O teste de instrução escondida é da skill, do servidor ou dos dois? | **Dos dois, com papéis diferentes.** A skill tira da cópia o que a pessoa não vê (comentário HTML, caractere invisível) e nada no conteúdo decide o envio: só o selo da confirmação. O servidor recusa o caractere invisível de quem não usa a skill | teste determinístico aqui; o do servidor já existe lá |
| 5 | Atualiza item já publicado? | **Não na 1ª fatia: só item novo.** O contrato v1 não tem passo para listar os itens da pessoa nem para apagar arquivo do rascunho; não sai de graça | sai pelo YAGNI, registrado |
| 6 | Como o gate prova a limpeza sem dado pessoal real? | **Dado sintético gerado na hora do teste:** o CPF e o CNPJ saem de uma conta (dígito verificador calculado), com a palavra FALSO ao lado; e-mail, telefone, chave e caminho são montados por pedaços. Dois lados: o que tem de sair e o parecido que tem de ficar | nenhum valor escrito nos arquivos; o `publish-gate` confirma |

**Evidência e alternativa descartada de cada resposta**

1. Evidência: o próprio contrato diz que serve ao terminal, e não traz nome de plataforma, domínio nem chave (lido
   inteiro em 2026-12-22). Descartada: descrever o contrato só em prosa, porque o teste não teria o que conferir e o
   script repetiria frases que divergem.
2. Evidência: `MANIFEST.txt` e `lib/python.sh` já fazem do Python 3.9 um requisito, com calço para o Windows.
   Descartada: bash com `curl`, porque a permissão iria para a linha de comando (visível em `ps`), e Deno ou Node,
   porque o pacote não os exige.
3. Evidência: o servidor entrega a permissão uma única vez e ela só serve a 3 ações que cabem em segundos. Descartadas:
   arquivo com permissão 600 (sobra depois de uma queda e não protege no Windows) e o cofre de senhas do sistema (um
   programa por sistema operacional).
4. Evidência: o servidor tem `caractere_invisivel` em `secret_detectado`, e não olha comentário HTML. Descartada:
   deixar só no servidor, porque o comentário passaria.
5. Evidência: `criar-rascunho` sempre cria; `publicar` recebe o id que o terminal acabou de criar. Descartada: guardar
   o id no projeto para atualizar depois, porque arquivo retirado da pasta continuaria no item publicado.
6. Evidência: `tests/apoio.py` já proíbe literal com forma de CPF e o `publish-gate` barra 11 dígitos seguidos.
   Descartada: usar um CPF "famoso" de exemplo, porque o detector não distingue e o gate barraria.

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | A cópia e os originais: só quem usa o computador. O item publicado: todo colega com acesso à biblioteca (o v1 não tem item privado). A permissão: só o processo que envia. |
| Quem pode mudar? | Os originais: ninguém, por esta skill. A cópia: a pessoa e o agente, até a confirmação; mudou depois, o selo não confere e nada sai. O item publicado: só pela página da biblioteca. |
| Quanto alguém pode pedir? | O servidor limita: 10 pedidos de autorização por hora por endereço, uma consulta a cada 5 segundos, 10 itens novos por dia. A skill limita o que manda: até 40 arquivos na KB e 20 nos outros tipos, 1 MB cada. Nenhuma chamada paga. |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/kb/`, `sdd/features/BRAINSTORM_*.md`, `sdd/features/DEFINE_*.md` deste repositório | dezenas | documentos reais do método, já públicos |
| Output examples | roteiro de envio da equipe da biblioteca de origem (lido, não copiado) | 1 | rascunho, um arquivo por chamada, publicar |
| Ground truth | contrato v1 | 1 | rotas, campos, código e frase de cada recusa |
| Related code | `sdd-higiene-dado`, `sdd-release/scripts/segredos.py`, `sdd/bin/docs-varredura.py`, `sdd/bin/quadro-token.sh` | 4 | detecção, máscara e cuidado com arquivo de segredo |

**How samples will be used:**

- o contrato é a fixture do servidor falso dos testes: cada recusa listada vira um caso
- os documentos do método servem para medir falso positivo da limpeza (norma e versão não podem virar telefone)

---

## Approaches Explored

### Approach A: Script em etapas, com selo entre a confirmação e o envio ⭐ Recommended

**Description:** um programa com 6 comandos: `preparar` (copia e limpa), `trocar` (nome de cliente e valores aprovados
pela pessoa), `resumo` (mostra tudo e gera o selo, um resumo SHA-256 do que foi mostrado), `autorizar` (abre o pedido e
mostra o link), `enviar` (espera a aprovação e publica) e `descartar`. O agente conduz a conversa; o script decide.

**Pros:**
- o que sai é exatamente o que a pessoa viu: um byte diferente muda o selo e o envio para
- cada comando termina rápido; o link aparece antes da espera, em qualquer agente
- a permissão nunca toca o disco nem a conversa

**Cons:**
- mais comandos para a skill explicar

**Why Recommended:** as regras que não podem falhar (nada sem confirmação, original intacto, permissão escondida) ficam
em código testável, e não na boa vontade do agente.

---

### Approach B: Um comando só, que faz tudo e espera

**Description:** `publicar <pasta>` limpa, pergunta no terminal, mostra o link, espera e envia.

**Pros:**
- um comando

**Cons:**
- o agente só mostra a saída quando o comando termina: o link ficaria preso até o pedido vencer
- a pergunta no terminal não chega à pessoa que conversa com o agente

---

### Approach C: O agente segue o roteiro e chama o servidor por conta própria

**Description:** a skill é só texto; o agente usa `curl` com o contrato ao lado.

**Pros:**
- nenhum programa a manter

**Cons:**
- a permissão entra na conversa e na linha de comando; a limpeza vira opinião; nada disso se testa

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | ASSUMIDO em 2026-12-22 (pipeline autônomo autorizado; o Roberto revê no fim) |
| **Reasoning** | única em que as garantias pedidas viram teste com exit code |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Contrato v1 dentro da skill, lido pelo script e preso por SHA-256 | uma fonte só para rota e frase | cópia em prosa |
| 2 | Python 3.9 da biblioteca padrão, com entrada em bash | já exigido; sem segredo na linha de comando | `curl`; Deno; Node |
| 3 | Permissão só na memória; código do terminal em arquivo temporário do dono, fora do projeto | nada sobra depois | arquivo 600 no projeto; cofre do sistema |
| 4 | A cópia mora em `sdd/compartilhar/<id>/`, com um `.gitignore` que ignora tudo, e some depois de publicada | a pessoa abre no próprio editor; não entra no git | pasta temporária do sistema, difícil de achar |
| 5 | O selo cobre arquivos, título, descrição, categoria, tipo e endereço | confirmação vale para o que foi mostrado, e para aquele destino | confirmar por uma opção `--sim` |
| 6 | Reusar os detectores do pacote e, no fim, passar o alarme de commit sobre a cópia | uma regra por assunto; duas conferências | escrever um 4º detector |
| 7 | Chave achada tira a linha inteira | a máscara do pacote deixa os 4 últimos caracteres, que aqui iriam a público | mascarar |
| 8 | Endereço só `https`, sem seguir redirecionamento | redirecionar levaria a permissão a outro servidor | comportamento padrão da biblioteca |
| 9 | Frase da recusa vem da cópia do contrato, nunca do texto que o servidor mandou | texto de fora não chega ao agente como instrução | repassar a `mensagem` |
| 10 | Tentativa nova começa por rascunho novo | o v1 não apaga arquivo do rascunho; retomar publicaria o que a pessoa tirou | retomar o rascunho |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Atualizar item já publicado | o v1 não cobre de graça (decisão 5) | Yes |
| Baixar itens da biblioteca | outra direção, outro risco | Yes |
| Abrir o navegador sozinho | o link basta; em máquina remota abriria no lugar errado | Yes |
| Publicar Design, código ou pacote completo | fora do recorte decidido na ficha | No |
| Detectar nome de cliente por programa | não há regra confiável; o agente propõe e a pessoa aprova | Yes |
| Levar a skill ao sdd-starter | o iniciante ainda não tem biblioteca configurada; entra quando a abertura for ligada | Yes |
| Mais de uma biblioteca por projeto | ninguém pediu | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Fluxo em etapas e selo | ✅ | ASSUMIDO: segue as Decisões da ficha (confirmação única, cópia, link) | No |
| Permissão só na memória | ✅ | ASSUMIDO: mais restrito que o pedido ("nunca em arquivo do projeto") | No |
| Limpeza e recusa do servidor | ✅ | ASSUMIDO: conferido contra o contrato v1 e a conferência do servidor | Yes: CNPJ alfanumérico e separador solto entraram |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O aluno que produziu uma KB, um estudo de engenharia reversa ou uma especificação não consegue publicá-los na biblioteca
do grupo: só a equipe publica, com a sessão do navegador copiada à mão e a limpeza feita arquivo por arquivo.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno que usa o método no agente de código | não tem caminho para publicar e teme mandar dado de cliente |
| Colega que lê a biblioteca | poucos exemplos reais; risco de instrução escondida no que baixa |
| Quem mantém uma biblioteca | recebe envio sujo ou não recebe nenhum |

### Success Criteria (Draft)
- [ ] os 3 tipos publicados de ponta a ponta contra um servidor falso que segue o contrato v1
- [ ] 0 bytes alterados nos originais
- [ ] 0 ocorrências da permissão em saída, arquivo do projeto ou pasta temporária
- [ ] cada recusa do contrato nos passos do terminal explicada em português, sem o dado

### Constraints Identified
- repositório público: nenhum nome de plataforma, domínio, e-mail ou caminho de máquina
- só bash, git e Python 3.9; macOS e Windows; Claude Code e Codex
- servidor de outro repositório: nada muda lá por esta frente

### Out of Scope (Confirmed)
- atualizar item publicado; baixar itens; Design, código e pacote; quem usa sem terminal; sdd-starter

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 6 (as da ficha), respondidas pelo agente |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 7 |
| Validations Completed | 3 (ASSUMIDO) |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_SDD_COMPARTILHAR.md`
