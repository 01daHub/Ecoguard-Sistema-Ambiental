
"""
AeroGuard - Classificacao da qualidade do ar.

Classifica as medicoes de poluentes atmosfericos
de acordo com os limites definidos no banco de dados.
"""


def classificar_medicao(valor, limite_atencao, limite_critico):
    """
    Classifica uma medicao de poluente.

    Parametros:
        valor: valor numerico da medicao.
        limite_atencao: limite para classificacao ATENCAO.
        limite_critico: limite para classificacao CRITICO.

    Retorna:
        NORMAL, ATENCAO ou CRITICO.
    """

    if valor is None or limite_atencao is None or limite_critico is None:
        raise ValueError("Os valores da classificacao sao obrigatorios.")

    try:
        valor = float(valor)
        limite_atencao = float(limite_atencao)
        limite_critico = float(limite_critico)
    except (TypeError, ValueError):
        raise ValueError("Todos os valores devem ser numericos.")

    if valor < 0 or limite_atencao < 0 or limite_critico < 0:
        raise ValueError("Os valores nao podem ser negativos.")

    if limite_critico <= limite_atencao:
        raise ValueError(
            "O limite critico deve ser maior que o limite de atencao."
        )

    if valor >= limite_critico:
        return "CRITICO"

    elif valor >= limite_atencao:
        return "ATENCAO"

    return "NORMAL"
