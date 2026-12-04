"""
EcoGuard - Consulta de historicos ambientais.

Centraliza as consultas historicas dos modulos
AeroGuard e AquaGuard.
"""

from ecoguard.database import conectar_banco


VISOES_HISTORICO = {
    "ar": "vw_historico_ar",
    "redes": "vw_situacao_redes",
    "residuos": "vw_historico_residuos",
    "manutencoes": "vw_historico_manutencoes"
}


def consultar_historico(tipo, limite=100):
    """
    Consulta uma das visoes historicas do banco de dados.

    Tipos permitidos:
        ar: historico de medicoes do AeroGuard.
        redes: situacao das redes do AquaGuard.
        residuos: historico de residuos.
        manutencoes: historico de manutencoes.

    O limite determina a quantidade maxima de registros.
    """

    if tipo not in VISOES_HISTORICO:
        raise ValueError(
            "Tipo invalido. Utilize ar, redes, residuos ou manutencoes."
        )

    try:
        limite = int(limite)
    except (TypeError, ValueError):
        raise ValueError("O limite deve ser um numero inteiro.")

    if limite < 1 or limite > 1000:
        raise ValueError("O limite deve estar entre 1 e 1000.")

    nome_visao = VISOES_HISTORICO[tipo]

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)

        comando = f"""
            SELECT *
            FROM {nome_visao}
            LIMIT %s
        """

        cursor.execute(comando, (limite,))

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()


def consultar_historico_ar(limite=100):
    """Consulta o historico de medicoes do AeroGuard."""

    return consultar_historico("ar", limite)


def consultar_situacao_redes(limite=100):
    """Consulta a situacao atual das redes do AquaGuard."""

    return consultar_historico("redes", limite)


def consultar_historico_residuos(limite=100):
    """Consulta os registros historicos de residuos."""

    return consultar_historico("residuos", limite)


def consultar_historico_manutencoes(limite=100):
    """Consulta os registros historicos de manutencoes."""

    return consultar_historico("manutencoes", limite)
