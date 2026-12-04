"""
EcoGuard - Testes automatizados do AquaGuard.

Verifica os calculos de ocupacao e a classificacao
da situacao das redes coletoras.
"""

import pytest

from ecoguard.aquaguard.redes import (
    calcular_ocupacao,
    classificar_situacao,
)


def test_calcular_ocupacao():
    resultado = calcular_ocupacao(50, 100)
    assert resultado == 50


def test_calcular_ocupacao_zero():
    resultado = calcular_ocupacao(0, 100)
    assert resultado == 0


def test_classificar_rede_ativa():
    resultado = classificar_situacao(50, 100, 20)
    assert resultado == "ATIVA"


def test_classificar_rede_cheia():
    resultado = classificar_situacao(80, 100, 20)
    assert resultado == "CHEIA"


def test_classificar_rede_obstruida():
    resultado = classificar_situacao(50, 100, 80)
    assert resultado == "OBSTRUIDA"


def test_peso_negativo():
    with pytest.raises(ValueError):
        calcular_ocupacao(-10, 100)


def test_capacidade_zero():
    with pytest.raises(ValueError):
        calcular_ocupacao(10, 0)


def test_peso_acima_da_capacidade():
    with pytest.raises(ValueError):
        calcular_ocupacao(120, 100)


def test_obstrucao_negativa():
    with pytest.raises(ValueError):
        classificar_situacao(50, 100, -1)


def test_obstrucao_acima_de_cem():
    with pytest.raises(ValueError):
        classificar_situacao(50, 100, 101)