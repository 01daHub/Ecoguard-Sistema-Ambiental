
"""
EcoGuard - Testes automatizados do AeroGuard.

Verifica a classificacao de poluentes e a simulacao
matematica de tratamento do ar.
"""

import pytest

from ecoguard.aeroguard.classificacao import classificar_medicao
from ecoguard.aeroguard.tratamento import simular_tratamento


def test_classificacao_normal():
    resultado = classificar_medicao(20, 25, 50)

    assert resultado == "NORMAL"


def test_classificacao_atencao():
    resultado = classificar_medicao(35, 25, 50)

    assert resultado == "ATENCAO"


def test_classificacao_critico():
    resultado = classificar_medicao(60, 25, 50)

    assert resultado == "CRITICO"


def test_valor_no_limite_critico():
    resultado = classificar_medicao(50, 25, 50)

    assert resultado == "CRITICO"


def test_classificacao_nao_aceita_valores_negativos():
    with pytest.raises(ValueError):
        classificar_medicao(-5, 25, 50)


def test_limite_critico_deve_ser_maior():
    with pytest.raises(ValueError):
        classificar_medicao(20, 50, 25)


def test_simulacao_tratamento():
    resultado = simular_tratamento(100, 30)

    assert resultado["valor_original"] == 100
    assert resultado["eficiencia"] == 30
    assert resultado["reducao"] == 30
    assert resultado["valor_final"] == 70


def test_simulacao_com_eficiencia_total():
    resultado = simular_tratamento(100, 100)

    assert resultado["valor_final"] == 0


def test_simulacao_nao_aceita_eficiencia_invalida():
    with pytest.raises(ValueError):
        simular_tratamento(100, 120)


def test_simulacao_nao_aceita_concentracao_negativa():
    with pytest.raises(ValueError):
        simular_tratamento(-10, 30)
