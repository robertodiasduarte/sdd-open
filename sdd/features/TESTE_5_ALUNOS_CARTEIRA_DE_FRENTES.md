# Teste com 5 alunos: a conta da frente (F53)

O que o teste responde, antes da fatia 3:

- **A-001** (DEFINE_CARTEIRA_DE_FRENTES): o aluno responde com números (vezes, minutos, reais ou horas) quando a
  pergunta dá um exemplo? Se não, a maioria das frentes sai "sem conta".
- **Risco inferido** (investigação F53, seção 8): o aluno responde de qualquer jeito, e o veredito não muda o que ele
  faz?

Como ler o resultado dos 5:

| Sinal | Bom | Ruim |
|-------|-----|------|
| A conta saiu com veredito (não "sem conta") | 4 ou 5 alunos | 2 ou menos |
| Pergunta que travou | nenhuma travou para 3 ou mais | a mesma travou para 3 ou mais: reescrever o exemplo dela |
| O veredito mudou ou firmou a decisão | 2 ou mais disseram que muda o que fazem, ou que firmou com motivo | todos dizem "ia fazer de qualquer jeito" |
| Tempo | até 10 minutos da 1ª pergunta ao veredito | mais de 20 minutos |

O retorno de cada aluno não traz valores em reais, nomes de clientes nem o texto da tese: só o tipo de cada
resposta, o veredito e as impressões. Os números ficam no projeto do aluno.

---

## O prompt (copiar daqui até o fim e mandar aos alunos)

Olá! Estou testando uma função nova do SDD Open e preciso de 15 minutos seus. Antes de você construir uma ideia,
a skill do roadmap agora faz 4 perguntas curtas e diz se aquela ideia se paga e em quanto tempo. Quero saber se as
perguntas fazem sentido para você e se a resposta muda o que você faria.

**O que você precisa:** um projeto seu com o SDD Open e uma ideia que você ainda não começou (algo que você quer
construir, grande ou pequeno). Não precisa preparar nada: responda do jeito que souber, e "não sei" vale.

**Como fazer:** abra o seu agente (Claude Code, Codex ou o que você usa) na pasta do projeto, cole o texto abaixo
inteiro e responda o que ele perguntar.

```text
Vou testar a conta da frente do SDD Open para o Roberto. Siga estes passos, um por vez, e não pule nenhum.

1. Confira a versão do SDD Open deste projeto. Se for anterior à v2.51.0, rode
   bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run, me mostre o plano em poucas linhas e pergunte se pode
   atualizar; só depois rode o upgrade. Se eu não quiser atualizar, pare e me diga que o teste precisa da v2.51.0.

2. Pergunte qual ideia eu quero testar, em uma frase. Ainda não comece a skill.

3. Antes de qualquer conta, me faça só esta pergunta e anote a resposta: "Sem conta nenhuma, o que você faria com
   essa ideia: fazer agora, fazer depois, fazer só uma parte, ou não fazer?"

4. Use a skill sdd-roadmap para incluir essa ideia como frente nova, seguindo a skill à risca: as perguntas da tese
   (se ela pedir), o esforço e as 4 perguntas da conta, uma por vez. Não responda por mim, não sugira números e não
   faça conta de cabeça: o número vem do script da skill. Marque a hora em que fez a 1ª pergunta e a hora em que
   mostrou o veredito.

5. Quando a skill pedir o OK para gravar, me lembre que gravar é opcional neste teste e respeite o que eu decidir.

6. Depois do veredito, me faça estas 4 perguntas, uma por vez:
   a) "O veredito fez sentido para você? Por quê?"
   b) "Ele muda o que você ia fazer com essa ideia? O que você vai fazer agora?"
   c) "Alguma pergunta foi difícil de responder ou confusa? Qual, e o que faltou nela?"
   d) "Tem algo que você esperava que a conta levasse em conta e ela não levou?"

7. Escreva o retorno para o Roberto neste formato, sem valores em reais, sem nomes de pessoas ou clientes e sem o
   texto da tese:

   RETORNO F53 — teste da conta da frente
   - versão do SDD Open: <versão>
   - agente usado: <nome>
   - tese: <já existia | respondida agora | adiada | respondida em parte (quantas "não sei")>
   - esforço: <formiga | girafa | elefante | horas informadas>
   - pergunta 1 (quem faz hoje): <respondeu | não sei | precisou de explicação>
   - pergunta 2 (vezes e minutos): <número de primeira | número depois de explicação | não sei | respondeu em dinheiro>
   - pergunta 3 (valor da hora): <número | não sei | respondeu em horas>
   - pergunta 4 (custo de manter): <número | zero | não sei>
   - veredito: <fazer agora | fatiar | estacionar | não fazer | sem conta | no melhor caso>
   - teto da tese: <não | sim, a frente contraria a tese>
   - antes da conta, eu ia: <a resposta do passo 3>
   - depois da conta, vou: <a resposta da pergunta b>
   - tempo da 1ª pergunta ao veredito: <minutos>
   - gravou na fila: <sim | não>
   - o veredito fez sentido: <resposta da pergunta a, em uma ou duas frases>
   - pergunta difícil: <resposta da pergunta c>
   - faltou na conta: <resposta da pergunta d>

8. Me mostre o retorno e pergunte se eu quero mudar alguma coisa antes de enviar. Não envie nada você mesmo.
```

**No fim:** copie o bloco "RETORNO F53" que o agente escreveu e mande para o Roberto. Os valores que você
respondeu ficam só no seu projeto e não vão no retorno.

Obrigado!
