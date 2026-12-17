"""Roda, com o dia virando, os testes da F62 que usam a data: os módulos são carregados num dia e executados no seguinte.

Uso: virada.py <pasta tests/> (com relogio_fixo no ambiente). Imprime um JSON: {"rodados": n, "falhas": [ids]}.
É o que aconteceu na v2.59.0, sem depender da hora em que a suíte roda.
"""
import datetime
import inspect
import io
import json
import os
import sys
import unittest

sys.path.insert(0, sys.argv[1])
import test_f62_decisao  # noqa: E402
import test_f62_fatia  # noqa: E402

carga = datetime.date.today()
os.environ["SDD_TESTE_HOJE"] = (carga + datetime.timedelta(days=1)).isoformat()


def testes(suite):
    for t in suite:
        if isinstance(t, unittest.TestSuite):
            yield from testes(t)
        else:
            yield t


escolhidos = unittest.TestSuite()
for modulo in (test_f62_decisao, test_f62_fatia):
    for t in testes(unittest.defaultTestLoader.loadTestsFromModule(modulo)):
        fonte = inspect.getsource(getattr(type(t), t._testMethodName))
        if "HOJE" in fonte or "futuro" in fonte:
            escolhidos.addTest(t)
r = unittest.TextTestRunner(stream=io.StringIO()).run(escolhidos)
print(json.dumps({"rodados": r.testsRun, "falhas": sorted({t.id() for t, _ in r.failures + r.errors})}))
