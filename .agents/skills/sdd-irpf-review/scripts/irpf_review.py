#!/usr/bin/env python3
"""irpf_review.py — instalar · funil · alarme · cpf · manter-cpf · conferir · fronteira · gabarito · semente · novidades · decidir · registrar · aplicar (skill sdd-irpf-review).

Uso:
  irpf_review.py instalar <raiz>
      copia a base do imposto de renda da semente (irpf-legislacao, com o alcance.json) para <raiz>/sdd/kb/ e a registra
      em sdd/kb/_index.yaml, só se ela não existe; se existe, não grava nada e conta as regras, as famílias e as tabelas
      novas ou mudadas da semente. Nunca cria nem toca sdd/kb/irpf-proprio.
  irpf_review.py funil <raiz>
      lista as regras cuja vigência cruza os anos-calendário e cuja família vale para a residência e os rendimentos de
      sdd/IRPF_ESCOPO.md; a regra sem família no alcance.json e toda regra de sdd/kb/irpf-proprio entram marcadas. Lista
      também as interpretações adotadas, com a situação, e o aviso dos anos que a base não cobre.
  irpf_review.py alarme <define>
      lista os termos do alarme achados no DEFINE e termina em ALARME ou SEM ALARME (exit 0 nos dois); as linhas
      Governança, Segurança, Desempenho, Revisão NBC, Revisão RTC e Revisão IRPF do Technical Context não contam.
  irpf_review.py cpf <define> [--exigir] [--raiz <raiz>]
      lista a linha e o número mascarado de cada CPF válido do DEFINE e termina em CPF NO DEFINE ou SEM CPF (exit 0 nos
      dois). Não grava nada. Com --exigir, a pergunta de antes de qualquer revisor: exit 0 só com SEM CPF ou CPF DECIDIDO;
      CPF SEM DECISÃO e CPF NO REGISTRO saem 1, com o que falta em cada linha de sdd/IRPF_CPF_MANTIDO.md.
  irpf_review.py manter-cpf <define> --quem <nome> --quando <AAAA-MM-DDTHH:MMZ> --motivo <t> [--raiz <raiz>]
      grava em sdd/IRPF_CPF_MANTIDO.md quem decidiu manter o CPF no DEFINE, quando e por quê, só com o número mascarado.
      Antes, guarda em ~/.config/sdd/cpf-mantido/, fora do projeto e só para o dono do computador, o código que reconhece
      o número (PBKDF2, nunca o número). Sem esse arquivo, a decisão não vale e a pergunta volta.
      Funciona sem a base instalada.
  irpf_review.py conferir <relatorio> <define> [--fase revisor|final] [--raiz <raiz>] [--hoje AAAA-MM-DD]
      confere o relatório: citação, cobertura, tipo do achado, motivo da recomendação, conflito entre fontes com uma
      leitura por fonte, data-base, anos que a base não cobre, CPF, alarme do N.A. e (fase final) a decisão do aluno.
      Sem --raiz, sobe da pasta do relatório até achar sdd/; sem --hoje, o dia de hoje em UTC.
  irpf_review.py fronteira --snapshot <raiz> <arquivo-estado> [<relatorio>] --define <define>
      recusa o DEFINE com CPF que ninguém decidiu manter; guarda em sdd/reviews/historico/ a versão do relatório que já
      tem achado decidido, grava o sha256 de cada arquivo do projeto e imprime o selo do estado (guarde-o na conversa).
  irpf_review.py fronteira --comparar <raiz> <arquivo-estado> <relatorio> --selo <selo>
      sai 0 se só o relatório foi criado ou mudou (e escreve nele a versão guardada e quem manteve o CPF); 1 listando
      cada arquivo criado, alterado ou apagado fora dele.
  irpf_review.py gabarito <evals>
      confere os 10 relatórios gravados contra evals/gabarito.json.
  irpf_review.py gabarito --hash "<nome>"
      imprime o hash de um nome para a lista de proibidos do gabarito.json.
  irpf_review.py semente <raiz-open> [--saida <arquivo>] [--conferir]
      gera semente/irpf-kb.json a partir de <raiz-open>/sdd/kb/irpf-legislacao; com --conferir, só compara (diferença
      sai 1).
  irpf_review.py novidades <raiz>
      uma ficha por regra, família do alcance.json, tabela ou ficha de ato nova ou mudada da semente em relação à base
      instalada, com "você mudou" e os avisos da irpf-proprio (só lida); não grava nada.
  irpf_review.py decidir <raiz> <item> trazer|recusar|adiar --quem <nome> --quando <AAAA-MM-DDTHH:MMZ> [--motivo <t>]
      grava a decisão de um item só (lista, curinga e "todas" são recusados) e uma linha em sdd/IRPF_SEMENTE.md; trazer
      grava o item na base (a regra, com as fontes que ela cita e a ficha de cada ato), com log e índice. Nunca grava em
      sdd/kb/irpf-proprio.
  irpf_review.py registrar <relatorio> <achado> aplicar|recusar|adiar --quem <nome> --quando <AAAA-MM-DDTHH:MMZ>
                 [--motivo <t>] [--leitura <id>] [--raiz <raiz>]
      grava a decisão do aluno num achado; no achado de fontes em conflito, aplicar pede a leitura e o motivo e grava a
      interpretação adotada em sdd/kb/irpf-proprio/interpretacoes.md (criando a base própria na 1ª vez). Trocar uma
      decisão já gravada pede o motivo; a anterior continua no relatório, logo abaixo da nova.
  irpf_review.py aplicar <relatorio> <define> [--raiz <raiz>]
      com o conferir final aprovado, grava no DEFINE as premissas tributárias das recomendações aplicadas e as
      pendências dos achados adiados.

Nenhum comando aceita CPF nos argumentos, nem no nome do arquivo ou da pasta (CPF NO COMANDO).
Exit: 0 ok · 1 reprovado · 3 escopo ausente · 64 uso. Só biblioteca padrão, sem rede.
"""
import hashlib
import json
import os
import sys
import types

sys.dont_write_bytecode = True
MOTOR_SHA256 = "89c1b00d-a794b179-51c0ce6e-9036524d-d90d092a-dee4b8f5-1145ee43-a1b970dc"
AQUI = os.path.dirname(os.path.abspath(__file__))
if os.path.islink(os.path.abspath(__file__)):   # link só do arquivo: o motor fica ao lado do arquivo de verdade
    AQUI = os.path.dirname(os.path.realpath(__file__))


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
    # sdd-seguranca: aceito S16 — só roda o texto cujo sha256 acabou de ser conferido com o publicado na entrada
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
