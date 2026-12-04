
"""
AeroGuard - Simulacao de tratamento do ar.

Calcula a reducao simulada da concentracao de poluentes
e registra os resultados no banco de dados.
"""

from ecoguard.database import conectar_banco


def simular_tratamento(valor_original, eficiencia):
    """
    Calcula a concentracao estimada apos o tratamento.

    Parametros:
        valor_original: concentracao inicial do poluente.
        eficiencia: percentual de eficiencia entre 0 e 100.

    Retorna:
        Dicionario com os valores da simulacao.
    """

    if valor_original is None or eficiencia is None:
        raise ValueError("Os valores sao obrigatorios.")

    try:
        valor_original = float(valor_original)
        eficiencia = float(eficiencia)
    except (TypeError, ValueError):
        raise ValueError("Os valores devem ser numericos.")

    if valor_original < 0:
        raise ValueError("A concentracao nao pode ser negativa.")

    if not 0 <= eficiencia <= 100:
        raise ValueError("A eficiencia deve estar entre 0 e 100.")

    valor_reduzido = valor_original * (eficiencia / 100)
    valor_final = valor_original - valor_reduzido

    return {
        "valor_original": round(valor_original, 2),
        "eficiencia": round(eficiencia, 2),
        "reducao": round(valor_reduzido, 2),
        "valor_final": round(valor_final, 2)
    }


def registrar_tratamento(
    id_medicao,
    eficiencia,
    observacao=None
):
    """
    Registra uma simulacao de tratamento no banco de dados.

    O resultado e armazenado na tabela tratamentos_ar.
    """

    if id_medicao is None:
        raise ValueError("O identificador da medicao e obrigatorio.")

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT valor
            FROM medicoes_ar
            WHERE id_medicao = %s
            """,
            (id_medicao,)
        )

        medicao = cursor.fetchone()

        if medicao is None:
            raise ValueError("Medicao nao encontrada.")

        resultado = simular_tratamento(
            medicao["valor"],
            eficiencia
        )

        cursor.execute(
            """
            INSERT INTO tratamentos_ar (
                id_medicao,
                eficiencia,
                valor_original,
                valor_final,
                observacao
            )
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                id_medicao,
                resultado["eficiencia"],
                resultado["valor_original"],
                resultado["valor_final"],
                observacao
            )
        )

        conexao.commit()

        resultado["id_tratamento"] = cursor.lastrowid

        return resultado

    except Exception:
        if conexao is not None:
            conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()
