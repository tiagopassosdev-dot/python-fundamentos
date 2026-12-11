"""
Testes unitários para o módulo de qualidade.

Executar:

    pytest -v
"""

from datetime import date

import pytest

from classQualidade import Defeito


# ============================================================
# TESTES DA CLASSE DEFEITO
# ============================================================

def test_deve_criar_defeito():
    """
    Verifica se um defeito é criado corretamente.
    """
    defeito = Defeito(
        nome="Arranhão",
        descricao="Risco superficial",
        foto="arranhao.jpg"
    )

    assert defeito.nome == "Arranhão"
    assert defeito.descricao == "Risco superficial"
    assert defeito.foto == "arranhao.jpg"


def test_str_deve_retornar_nome_do_defeito():
    """
    Verifica se o método __str__ retorna o nome do defeito.
    """
    defeito = Defeito(
        nome="Empeno",
        descricao="Produto empenado",
        foto="empeno.jpg"
    )

    assert str(defeito) == "Empeno"