# Bancada das 24 execuções (F107 s2)

Cada execução é um projeto novo, com a skill e uma base de exemplo, respondido por um agente em contexto fresco. A internet é de
mentira: `web.py` lê uma rede guardada no projeto e anota cada busca e cada página aberta.

Copie esta pasta para fora do repositório e rode lá:

1. `python3 -B montar.py <raiz> exec/final <caso> 3`, uma vez para cada um dos 8 casos
2. `python3 -B sortear.py`: cria `p/p01` a `p/p24`, em ordem sorteada, sem o nome do caso
3. um agente por pasta lê o `SESSAO.md` dela e grava `saida/turno-1.md`; depois, `python3 -B foto.py`
4. as falas seguintes, de `falas.json`, uma por vez, com `foto.py` depois de cada rodada
5. `python3 -B exportar.py <raiz>`; o juiz, outro agente em contexto fresco, grava os dois `juizo.json`
6. os dois `conferir.py`: `--selar`, sem argumento e `--autoteste`
