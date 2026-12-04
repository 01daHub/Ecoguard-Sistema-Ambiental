
"""
AquaGuard - Controle de manutencoes.

Responsavel pelo registro de servicos realizados
nas redes de drenagem e atualizacao de suas condicoes.
"""

from ecoguard.database import conectar_banco


def registrar_manutencao(
    id_rede,
    tipo_manutencao,
    descricao,
    responsavel=None
):
    """
    Registra uma manutencao realizada em uma rede.

    Para LIMPEZA ou COLETA, o peso acumulado e a obstrucao
    sao zerados e a situacao volta para ATIVA.
    """

    if id_rede is None:
        raise ValueError("O identificador da rede e obrigatorio.")

    if not tipo_manutencao or not tipo_manutencao.strip():
        raise ValueError("O tipo de manutencao e obrigatorio.")

    if not descricao or not descricao.strip():
        raise ValueError("A descricao da manutencao e obrigatoria.")

    tipo_manutencao = tipo_manutencao.strip().upper()

    tipos_permitidos = {
        "LIMPEZA",
        "COLETA",
        "INSPECAO",
        "REPARO"
    }

    if tipo_manutencao not in tipos_permitidos:
        raise ValueError(
            "Tipo invalido. Utilize LIMPEZA, COLETA, INSPECAO ou REPARO."
        )

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        conexao.start_transaction()
        cursor = conexao.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT status
            FROM redes_coletoras
            WHERE id_rede = %s
            FOR UPDATE
            """,
            (id_rede,)
        )

        rede = cursor.fetchone()

        if rede is None:
            raise ValueError("Rede de drenagem nao encontrada.")

        if rede["status"] == "REMOVIDA":
            raise ValueError(
                "Nao e possivel registrar manutencao em uma rede removida."
            )

        cursor.execute(
            """
            INSERT INTO manutencoes (
                id_rede,
                tipo_manutencao,
                descricao,
                responsavel
            )
            VALUES (%s, %s, %s, %s)
            """,
            (
                id_rede,
                tipo_manutencao,
                descricao.strip(),
                responsavel
            )
        )

        id_manutencao = cursor.lastrowid

        if tipo_manutencao in {"LIMPEZA", "COLETA"}:
            cursor.execute(
                """
                UPDATE redes_coletoras
                SET
                    peso_atual = 0,
                    percentual_obstrucao = 0,
                    status = 'ATIVA'
                WHERE id_rede = %s
                """,
                (id_rede,)
            )

        conexao.commit()

        return {
            "id_manutencao": id_manutencao,
            "id_rede": id_rede,
            "tipo_manutencao": tipo_manutencao,
            "status": "REGISTRADA"
        }

    except Exception:
        if conexao is not None:
            conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()
