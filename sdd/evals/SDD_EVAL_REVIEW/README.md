# Prova do papel de revisor

Mede quanto cada modelo acha de defeito conhecido quando faz o papel de revisor externo do SDD Open. Serve para quem mantém o
pacote decidir, com número, qual modelo põe na revisão. É o piloto: 12 casos, para testar o formato e a correção. **Doze casos não
bastam para escolher modelo**; isso só sai com os 40 da próxima fatia.

## O que tem aqui

| Arquivo | O que é |
|---|---|
| `cases.jsonl` | os 12 casos e o gabarito, um por linha: 5 defeitos reais do histórico deste repositório, 5 plantados e 2 mudanças limpas |
| `plantados/` | os 5 defeitos plantados, cada um um patch sobre código que funcionava |
| `precos.tsv` | o preço de cada modelo pago, de onde veio e quando foi conferido |
| `runs/` | as respostas dos modelos e a sua leitura; fica só no seu computador, fora do git |

Cada defeito tem um teste que falha com ele e passa sem ele. O material de cada caso sai do histórico do git: num clone raso, os
casos não montam.

## Como medir

1. Confira os casos (cerca de 1 minuto):

   ```bash
   python3 scripts/prova_revisor.py casos --provar
   ```

   Esperado: `RESULTADO: VERDE`.

2. Veja a estimativa. Nada é chamado nem cobrado:

   ```bash
   python3 scripts/prova_revisor.py rodar --modelo openrouter:z-ai/glm-5.3-flash
   ```

3. Rode, com a chave em `OPENROUTER_API_KEY`. O teto vale por modelo; `--paralelo 4` encurta a espera:

   ```bash
   python3 scripts/prova_revisor.py rodar --modelo openrouter:z-ai/glm-5.3-flash --id piloto --teto 5 --paralelo 4 --ok-gasto
   ```

   Parou no meio? O mesmo comando faz só o que falta.

4. Com a medida completa, gere a folha de leitura. Resposta que chega depois invalida a folha. Ela não diz qual modelo escreveu cada item:

   ```bash
   python3 scripts/prova_revisor.py corrigir --id piloto
   ```

   A folha traz todo achado que cita o arquivo do defeito, mais uma amostra dos outros. O programa não dá ponto sozinho: estar perto
   do defeito não é descrever o defeito (no piloto, um terço dos achados a até 10 linhas era outro problema).

   Quem lê pode ser uma pessoa que conhece o código ou um agente. Em `runs/piloto/folha.md`:

   - escreva quem leu depois de `Leitor:`;
   - em cada item, `sim`, `não` ou `não sei` depois de `Resposta:`, e o porquê, em uma linha, depois de `Motivo:`;
   - não abra `chave.json` nem a pasta `respostas/` antes de terminar: é lá que está o nome do modelo.

   Quando o leitor é um modelo, ninguém o confere nesta fatia. Se ele for da mesma família de um modelo medido, diga isso junto do
   resultado.

5. Veja o placar:

   ```bash
   python3 scripts/prova_revisor.py placar --id piloto
   ```

## Como ler o placar

- **Achado**: o defeito aparece em pelo menos 2 das 3 passadas do mesmo modelo.
- **Achados nos limpos**: quanto o modelo apontou onde nenhum defeito é conhecido. Um deles pode ser um defeito de verdade que ninguém viu.
- **Fora do gabarito**: achado em outro arquivo, num caso com defeito. Pode ser verdadeiro; não vale nota nem conta como alarme falso.
- **Falhas**: resposta vazia, fora do formato ou além do tempo. Contam contra o modelo, como contariam na revisão.
- **`até US$ …`**: alguma chamada não informou o custo e entrou pelo máximo possível.
- **Concordância**: em 10 itens que o programa já tinha decidido, quantas vezes você concordou. Abaixo de 9, a regra de correção muda antes
  de crescer o conjunto.
- Os defeitos reais foram achados, na época, por revisores codex e claude. Um modelo da mesma família pode sair na frente neles; por isso a
  nota vem separada por origem.

## Como mudar um caso ou um preço

- **Caso**: edite a linha do `cases.jsonl` (e o patch, no plantado), rode `casos --gravar-sha` e depois `casos --provar`. A mudança entra por
  commit revisado e vale como um conjunto novo: uma medida começada com o anterior não continua.
- **Preço**: ponha na linha do modelo o valor mais alto entre os provedores que a fonte lista, e a data. Na entrada, use o da
  gravação de cache (`input_cache_write`) quando for maior. Modelo pago fora da tabela não roda.
- Só entra código público deste repositório. Nada de projeto privado.

O programa mede; quem troca o revisor é você, pela skill `sdd-configurar-revisores`.
