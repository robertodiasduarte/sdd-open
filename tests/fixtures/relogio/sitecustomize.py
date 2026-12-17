"""Relógio fixo para os testes (tests/apoio.py, relogio_fixo): com esta pasta no PYTHONPATH, `datetime.date.today()` do
Python que começar devolve o dia de SDD_TESTE_HOJE. Lida a cada chamada, para um teste poder virar o dia no meio."""
import datetime
import os

if os.environ.get("SDD_TESTE_HOJE"):
    class _Data(datetime.date):
        @classmethod
        def today(cls):
            return cls.fromisoformat(os.environ["SDD_TESTE_HOJE"])

    datetime.date = _Data
