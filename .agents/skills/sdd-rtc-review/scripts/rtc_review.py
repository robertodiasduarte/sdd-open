#!/usr/bin/env python3
"""rtc_review.py — instalar · funil · conferir · fronteira · gabarito · semente · registrar · aplicar (skill sdd-rtc-review).

Uso:
  rtc_review.py instalar <raiz>
      copia as 2 bases RTC da semente (rtc-legislacao e rtc-documentos-fiscais, com o alcance.json de cada uma) para
      <raiz>/sdd/kb/ e registra cada uma em sdd/kb/_index.yaml, só se nenhuma das duas existe; se existe, não grava nada.
      Nunca cria nem toca sdd/kb/rtc-proprio.
  rtc_review.py funil <raiz>
      lista as regras das bases RTC cuja vigência cruza o período e cuja família vale para o regime e os documentos de
      sdd/RTC_ESCOPO.md; a regra sem família no alcance.json e toda regra de sdd/kb/rtc-proprio entram marcadas.
      Lista também as interpretações adotadas, com a situação (válida, vencida, incompleta ou duplicada).
  rtc_review.py conferir <relatorio> <define> [--fase revisor|final] [--raiz <raiz>] [--hoje AAAA-MM-DD]
      confere o relatório: citação, cobertura, tipo do achado, motivo da recomendação, conflito entre fontes com as
      duas leituras, data-base, aviso de base velha, alarme do N.A. e (fase final) a decisão do aluno.
      Sem --raiz, sobe da pasta do relatório até achar sdd/; sem --hoje, o dia de hoje em UTC.
  rtc_review.py fronteira --snapshot <raiz> <arquivo-estado>
      grava o sha256 de cada arquivo do projeto e imprime o selo do estado (guarde-o na conversa).
  rtc_review.py fronteira --comparar <raiz> <arquivo-estado> <relatorio> --selo <selo>
      sai 0 se só o relatório foi criado ou mudou; 1 listando cada arquivo criado, alterado ou apagado fora dele.
  rtc_review.py gabarito <evals>
      confere os 14 relatórios gravados contra evals/gabarito.json e varre as fixtures reais.
  rtc_review.py gabarito --hash "<nome>"
      imprime o hash de um nome para a lista de proibidos do gabarito.json.
  rtc_review.py semente <raiz-open> [--saida <arquivo>] [--conferir]
      gera semente/rtc-kb.json a partir de <raiz-open>/sdd/kb/rtc-legislacao e rtc-documentos-fiscais; com --conferir,
      só compara (diferença sai 1).
  rtc_review.py registrar <relatorio> <achado> aplicar|recusar|adiar --quem <nome> --quando <AAAA-MM-DDTHH:MMZ>
                [--motivo <t>] [--leitura <id>] [--raiz <raiz>]
      grava a decisão do aluno num achado; no achado de fontes em conflito, aplicar pede a leitura e o motivo e grava
      a interpretação adotada em sdd/kb/rtc-proprio/interpretacoes.md (criando a base própria na 1ª vez).
  rtc_review.py aplicar <relatorio> <define> [--raiz <raiz>]
      com o conferir final aprovado, grava no DEFINE as premissas tributárias das recomendações aplicadas e as
      pendências dos achados adiados.

Exit: 0 ok · 1 reprovado · 3 escopo ausente · 64 uso. Só biblioteca padrão, sem rede.
"""
import hashlib
import json
import os
import sys
import types

sys.dont_write_bytecode = True
MOTOR_SHA256 = "995a80ec-42071590-b9d94e27-16d97104-d8d02474-93bad644-4c7aa62c-33d3ccda"
AQUI = os.path.dirname(os.path.abspath(__file__))


def _utf8():
    """No Windows o stdout de um pipe é cp1252, que não tem a seta (→) das recusas: antes de escrever uma, saída em
    UTF-8 e \\n, senão a recusa sai como Traceback."""
    for canal in (sys.stdout, sys.stderr):
        try:
            canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass


def _canonico(dados):
    """O texto do motor sem o envelope das cópias: o sync escreve a cópia de .claude/skills e .cursor/skills com
    linhas `# sdd-open:generated` no topo de todo .py, e o Git do Windows (core.autocrlf) troca \\n por \\r\\n no
    checkout. O sha vale para este texto e é este texto que roda: o que ficou de fora (os comentários do topo e o CR)
    nunca é executado."""
    dados = dados.replace(b"\r\n", b"\n")
    while dados.startswith(b"# sdd-open:generated"):
        dados = dados.partition(b"\n")[2]
    return dados


def _motor():
    """Lê o motor uma vez, confere o sha256 do texto canônico desses bytes e executa esse mesmo texto: nunca um .pyc
    de __pycache__, que o Python leria mesmo com a gravação de bytecode desligada, nem um arquivo trocado entre a
    conferência e a carga."""
    caminho = os.path.join(AQUI, "motor_revisao.py")
    try:
        with open(caminho, "rb") as f:
            dados = f.read()
    except OSError:
        dados = None
    if dados is not None:
        dados = _canonico(dados)
    if dados is None or hashlib.sha256(dados).hexdigest() != MOTOR_SHA256.replace("-", ""):
        _utf8()
        print("  → motor_revisao.py desta skill não é o publicado com ela; reinstale a skill")
        print("RESULTADO: MOTOR ALTERADO")
        sys.exit(1)
    mod = types.ModuleType("motor_revisao")
    mod.__file__ = caminho
    exec(compile(dados, caminho, "exec"), mod.__dict__)
    return mod


def _tema():
    try:
        with open(os.path.join(AQUI, "tema.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        _utf8()
        print(f"  → tema.json ilegível: {e}")
        print("RESULTADO: TEMA FORA DA FORMA")
        sys.exit(64)


_MOTOR = _motor()
_TEMA = _tema()
# quem importa esta entrada como módulo (um teste, por exemplo) vê as funções do motor por aqui; a função que ele
# trocar aqui passa a valer no motor quando chamar main()
_COPIADOS = {k: v for k, v in vars(_MOTOR).items() if not k.startswith("__") and k != "main" and k not in globals()}
globals().update(_COPIADOS)


def main(argv):
    for nome, original in _COPIADOS.items():
        atual = globals().get(nome, original)
        if atual is not original:
            setattr(_MOTOR, nome, atual)
    _MOTOR.main(_TEMA, argv, doc=__doc__, skill=os.path.dirname(AQUI), entrada=os.path.abspath(__file__))


if __name__ == "__main__":
    # no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n: saída em UTF-8 e \n, sempre
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    main(sys.argv[1:])
