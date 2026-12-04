"""
EcoGuard - Gerenciamento de alertas ambientais.

Responsavel pelo registro, consulta e resolucao
de alertas dos modulos AeroGuard e AquaGuard.
"""

from ecoguard.database import conectar_banco


NIVEIS_PERMITIDOS = {
    "BAIXO",
    "MEDIO",
    "ALTO",
    "CRITICO"
}


def registrar_alerta(
    nivel,
    mensagem,
    id_dispositivo=None,
    id_rede=None
):
    """
    Registra um alerta ambiental.

    O alerta deve estar associado a um dispositivo
    do AeroGuard OU a uma rede do AquaGuard.
    """

    nivel = nivel.strip().upper() if nivel else ""

    if nivel not in NIVEIS_PERMITIDOS:
        raise ValueError("Nivel de alerta invalido.")

    if not mensagem or not mensagem.strip():
        raise ValueError("A mensagem do alerta e obrigatoria.")

    if (id_dispositivo is None) == (id_rede is None):
        raise ValueError(
            "Informe exatamente uma origem: dispositivo ou rede."
        )

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()

        comando = """
            INSERT INTO alertas (
                nivel,
                mensagem,
                id_dispositivo,
                id_rede,
                status
            )
            VALUES (%s, %s, %s, %s, 'ABERTO')
        """

        cursor.execute(
            comando,
            (
                nivel,
                mensagem.strip(),
                id_dispositivo,
                id_rede
            )
        )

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


def consultar_alertas_abertos():
    """
    Retorna todos os alertas que ainda estao abertos.
    """

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT *
            FROM vw_alertas_abertos
            ORDER BY data_alerta DESC
            """
        )

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()


def resolver_alerta(id_alerta):
    """
    Atualiza o status de um alerta para RESOLVIDO.
    """

    if id_alerta is None:
        raise ValueError("O identificador do alerta e obrigatorio.")

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()

        cursor.execute(
            """
            UPDATE alertas
            SET status = 'RESOLVIDO'
            WHERE id_alerta = %s
              AND status = 'ABERTO'
            """,
            (id_alerta,)
        )

        if cursor.rowcount == 0:
            conexao.rollback()
            raise ValueError(
                "Alerta nao encontrado ou ja resolvido."
            )

        conexao.commit()

        return True

    except Exception:
        if conexao is not None:
            conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()
