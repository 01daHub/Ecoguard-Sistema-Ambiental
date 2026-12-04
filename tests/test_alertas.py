"""
EcoGuard - Testes automatizados do sistema de alertas.

Verifica as validacoes realizadas antes do registro
de alertas no banco de dados.
"""

import pytest

from ecoguard.services.alertas import registrar_alerta


def test_alerta_sem_origem():
    with pytest.raises(ValueError):
        registrar_alerta(
            nivel="CRITICO",
            mensagem="Alerta de teste",
        )


def test_alerta_com_duas_origens():
    with pytest.raises(ValueError):
        registrar_alerta(
            nivel="CRITICO",
            mensagem="Alerta de teste",
            id_dispositivo=1,
            id_rede=1,
        )


def test_alerta_com_nivel_invalido():
    with pytest.raises(ValueError):
        registrar_alerta(
            nivel="URGENTE",
            mensagem="Alerta de teste",
            id_dispositivo=1,
        )


def test_alerta_com_mensagem_vazia():
    with pytest.raises(ValueError):
        registrar_alerta(
            nivel="CRITICO",
            mensagem="",
            id_dispositivo=1,
        )