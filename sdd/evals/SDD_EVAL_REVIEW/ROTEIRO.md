# Roteiro: medir e escolher os modelos da revisão externa

Para o agente que conduz a medição com quem mantém o pacote. Abra quando a pessoa pedir "medir os revisores" ou "testar um modelo novo na
revisão". As regras da nota estão no [README](README.md). Siga os passos na ordem, com uma pergunta por vez, em linguagem simples.

- Troque as marcas `<…>` e rode os comandos na raiz do repositório.
- Três coisas pedem um OK próprio: gastar, mudar a tabela e trocar o modelo deste computador. Um OK não vale para o outro.
- A chave do OpenRouter já tem de estar no ambiente. Não a mostre, não a grave e não a escreva em comando nenhum.
- Não peça à pessoa que julgue um achado de código: a leitura é dos agentes, e a ela vai só a decisão.

## 1. Papel e modelos
Pergunte qual papel medir: **revisor** (acha os defeitos), **auditor** (confere cada achado) ou **desempate** (decide quando os dois
discordam). Depois combine os modelos: o de hoje e um ou mais novos, sempre pelo nome inteiro, como `claude:claude-opus-5-5`. Nome sem o
modelo, como `claude`, pode mudar de modelo no meio da medida, e aí ela não vale.

## 2. Preço e casos
Modelo pago novo precisa de uma linha em `sdd/evals/SDD_EVAL_REVIEW/precos.tsv`: o valor mais alto entre os provedores, com a fonte e a
data, como o README explica. Depois confira os casos. Não chama modelo; só siga com `RESULTADO: VERDE`.
```bash
python3 -B scripts/prova_revisor.py casos --provar
```

## 3. Quanto custa
Estes comandos só calculam, e terminam com `FALTA O OK DO GASTO`. Para o revisor:
```bash
python3 -B scripts/prova_revisor.py rodar --modelo '<modelo de hoje>' --modelo '<modelo novo>' --id '<id>' --teto '<teto>'
```
Para o auditor ou o desempate (`<papel>` é `auditor` ou `desempate`):
```bash
python3 -B scripts/prova_revisor.py rodar --papel '<papel>' --atual '<modelo de hoje>' --modelo '<modelo de hoje>' --modelo '<modelo novo>' --id '<id>' --teto '<teto>'
```
O teto é em dólares e vale para cada modelo. Peça à pessoa o saldo da conta, que aparece em `https://openrouter.ai/settings/credits`, e
anote. O limite da chave não é o saldo. Se o saldo não cobre a soma dos tetos, diga isso antes de perguntar.

**OK do gasto:** mostre a estimativa, o teto somado e o saldo, e pergunte se pode gastar. Sem o sim, pare aqui.

## 4. Medir
O mesmo comando do passo 3, com `--ok-gasto`. Para o revisor:
```bash
python3 -B scripts/prova_revisor.py rodar --modelo '<modelo de hoje>' --modelo '<modelo novo>' --id '<id>' --teto '<teto>' --ok-gasto
```
Para o auditor ou o desempate:
```bash
python3 -B scripts/prova_revisor.py rodar --papel '<papel>' --atual '<modelo de hoje>' --modelo '<modelo de hoje>' --modelo '<modelo novo>' --id '<id>' --teto '<teto>' --ok-gasto
```
- `PAROU ANTES DO FIM`: resolva o motivo e repita o comando; só o que falta é feito. Teto maior pede outro OK do gasto.
- `O MODELO MUDOU NO MEIO`: a medida não vale. Volte ao passo 3 com outro `<id>` e o nome inteiro do modelo.

## 5. Ler as folhas (só na medida do revisor)
```bash
python3 -B scripts/prova_revisor.py corrigir --id '<id>' --partes '<partes>'
```
`<partes>` é em quantas folhas a leitura se divide: 6 servem para 2 ou 3 modelos. Abra um agente novo para cada `folha-N.md`, com o
modelo `claude-opus-5-6` ou `claude-sonnet-5-6`, os dois aprovados nesta leitura. Cada um abre só a folha dele e o código, preenche
`Leitor:`, `Resposta:` e `Motivo:`, e não abre `chave.json`, `respostas/` nem outra folha.
Outro modelo para ler? Meça-o antes, com um `<id do leitor>` diferente do da medida, duas folhas e um agente novo em cada. Até 3 erros
em 60, ele serve.
```bash
python3 -B scripts/prova_revisor.py leitor --gerar --id '<id do leitor>'
```
```bash
python3 -B scripts/prova_revisor.py leitor --conferir --id '<id do leitor>'
```

## 6. Placar
```bash
python3 -B scripts/prova_revisor.py placar --id '<id>'
```
Conte o resultado em até 5 frases: quem foi medido, quem acertou mais, se a diferença é comprovada, quanto custou e o que o programa
recomenda. "Sem diferença comprovada" é um resultado: fica o modelo de hoje, e o roteiro termina no passo 7.

## 7. Cópia das respostas
As respostas custaram dinheiro e ficam fora do git. Guarde-as fora desta pasta e prove que a cópia dá o mesmo placar:
```bash
mkdir -p '<pasta da cópia>'
cp -R 'sdd/evals/SDD_EVAL_REVIEW/runs/<id>' '<pasta da cópia>/<id>'
cp -R '<pasta da cópia>/<id>' 'sdd/evals/SDD_EVAL_REVIEW/runs/<id>-copia'
python3 -B scripts/prova_revisor.py placar --id '<id>-copia'
diff <(sed 1d 'sdd/evals/SDD_EVAL_REVIEW/runs/<id>/placar.md') <(sed 1d 'sdd/evals/SDD_EVAL_REVIEW/runs/<id>-copia/placar.md')
```
O `diff` sem nada na tela quer dizer que os placares são iguais. Se aparecer diferença, pare e diga. Peça de novo o saldo da conta e mostre
quanto saiu de verdade. Sem recomendação, termine aqui.

## 8. A tabela de sugestões dos alunos
Só para revisor ou auditor do OpenRouter. Para o desempate, que não tem linha na tabela, e para modelo por assinatura, só mostre o resultado.
Monte a linha de `sdd/review/sugestoes.tsv`, que **substitui** a linha do mesmo papel (`revisor` ou `auditor`), com a evidência curta:
```bash
printf '%s\t%s\t%s\t%s\t%s\n' '<papel>' openrouter '<modelo>' '<evidência>' '<data>'
```
E a de `sdd/review/precos.tsv`, se o modelo ainda não está lá:
```bash
printf '%s\t%s\t%s\t%s\t%s\t%s\n' openrouter '<modelo>' '<entrada>' '<saída>' https://openrouter.ai/api/v1/models '<data>'
```
O preço é o dessa lista pública, em dólares por milhão de tokens (a lista traz por token), e
nunca o de `sdd/evals/SDD_EVAL_REVIEW/precos.tsv`, que é o mais alto entre os provedores. A data é a do dia, AAAA-MM-DD.

**OK da tabela:** mostre a linha de hoje e a nova, e pergunte se pode mudar. O commit é local. Enviar para a main publica versão nova para os
alunos, e isso pede outro OK, na hora de enviar.

## 9. A troca neste computador
Escreva, para cada papel, a empresa e o modelo de verdade por trás do nome. Se forem o mesmo, ou se não der para saber, não proponha a
troca: o auditor tem de ser diferente do revisor. Exemplo: `codex` e `openrouter:openai/gpt-6.1-sol` são o mesmo modelo por dois caminhos.
Veja o par de hoje:
```bash
git config --get sdd.revisor1; git config --get sdd.auditor
```
Mostre o comando que desfaz. Com os dois preenchidos, é este, com o par de hoje:
```bash
bash .agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh --gravar '<revisor de hoje>' '<auditor de hoje>'
```
Com os dois vazios, é `git config --local --unset sdd.revisor1; git config --local --unset sdd.auditor`. Se só
um saiu vazio, não ofereça a troca aqui: abra a skill `sdd-configurar-revisores`.

**OK da troca:** mostre o par de hoje, o novo e o comando que desfaz, e pergunte se pode trocar. Com o sim, e só por este comando:
```bash
bash .agents/skills/sdd-configurar-revisores/scripts/diagnosticar.sh --gravar '<revisor>' '<auditor>'
```
