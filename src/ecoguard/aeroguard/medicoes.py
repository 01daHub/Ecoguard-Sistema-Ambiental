
"""
AeroGuard - Registro e consulta de medicoes de ar.

Responsavel por armazenar e consultar as medicoes
dos poluentes atmosfericos no banco de dados.
"""

from ecoguard.database import conectar_banco


def registrar_medicao(
    id_dispositivo,
    id_tipo_poluente,
    valor,
    unidade,
    observacao=None
):
    """
    Registra uma nova medicao de poluente.

    A classificacao sera realizada automaticamente pelo
    trigger trg_classificar_medicao_ar do banco de dados.
    """

    if valor is None or float(valor) < 0:
        raise ValueError("O valor da medicao deve ser positivo ou zero.")

    if not unidade or not unidade.strip():
        raise ValueError("A unidade da medicao e obrigatoria.")

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()

        comando = """
            INSERT INTO medicoes_ar (
                id_dispositivo,
                id_tipo_poluente,
                valor,
                unidade,
                observacao
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        valores = (
            id_dispositivo,
            id_tipo_poluente,
            float(valor),
            unidade.strip(),
            observacao
        )

        cursor.execute(comando, valores)
        conexao.commit()

        return cursor.lastrowid

    except Exception:
        if conexao is not None:
            conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()


def consultar_historico_medicoes(id_dispositivo=None):
    """
    Consulta o historico de medicoes do AeroGuard.

    Se id_dispositivo for informado, retorna somente
    as medicoes daquele dispositivo.
    """

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)

        comando = """
            SELECT
                m.id_medicao,
                m.id_dispositivo,
                m.valor,
                m.unidade,
                m.classificacao,
                m.data_medicao,
                m.observacao,
                tp.nome AS poluente
            FROM medicoes_ar AS m
            INNER JOIN tipos_poluentes AS tp
                ON tp.id_tipo_poluente = m.id_tipo_poluente
        """

        parametros = ()

        if id_dispositivo is not None:
            comando += " WHERE m.id_dispositivo = %s"
            parametros = (id_dispositivo,)

        comando += " ORDER BY m.data_medicao DESC"

        cursor.execute(comando, parametros)

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()
