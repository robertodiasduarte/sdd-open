"""Segura o terminal de mentira enquanto o script de teste roda nele (tests/apoio.py, roda_pty).

Uso: lider.py <resultado.json> <comando> [argumentos…]

Quem abre o pty é o dono da sessão; se o próprio script fosse o dono, o terminal acabaria junto com ele e ninguém poderia
conferir se a exibição voltou. Este processo fica vivo até o script terminar, anota o código de saída (negativo = sinal)
e se a exibição está ligada. O PID do script vai para <resultado.json>.pid, para o teste mandar um sinal só a ele.
"""
import json
import os
import signal
import subprocess
import sys
import termios

# um Ctrl-C vai para o grupo inteiro: com um tratador (e não SIG_IGN), este processo sobrevive e o filho volta ao padrão
signal.signal(signal.SIGINT, lambda *_: None)
signal.signal(signal.SIGHUP, lambda *_: None)

resultado = sys.argv[1]
p = subprocess.Popen(sys.argv[2:])
with open(resultado + ".pid.novo", "w", encoding="ascii") as f:
    f.write(str(p.pid))
os.rename(resultado + ".pid.novo", resultado + ".pid")   # aparece já inteiro para quem espera por ele
p.wait()
with open(resultado, "w", encoding="ascii") as f:
    json.dump({"rc": p.returncode, "exibicao": bool(termios.tcgetattr(0)[3] & termios.ECHO)}, f)
