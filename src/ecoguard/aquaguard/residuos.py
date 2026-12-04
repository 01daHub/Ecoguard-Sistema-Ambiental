
"""
AquaGuard - Registro e controle de residuos.

Responsavel pelo registro dos residuos encontrados
nas redes de drenagem e pela atualizacao do peso acumulado.
"""

from ecoguard.database import conectar_banco


def registrar_residuo(
    id_rede,
    id_residuo,
    peso,
    observacao=None
):
    """
    Registra um residuo coletado e atualiza o peso da rede.

    A operacao utiliza transacao para manter a integridade
    dos dados entre o registro e a atualizacao da rede.
    """

    if id_rede is None or id_residuo is None:
        raise ValueError("A rede e o tipo de residuo sao obrigatorios.")

    if peso is None:
        raise ValueError("O peso do residuo e obrigatorio.")

    try:
        peso = float(peso)
    except (TypeError, ValueError):
        raise ValueError("O peso deve ser numerico.")

    if peso <= 0:
        raise ValueError("O peso deve ser maior que zero.")

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        conexao.start_transaction()
        cursor = conexao.cursor(dictionary=True)

        # Bloqueia a rede durante a atualizacao.
        cursor.execute(
            """
            SELECT
                capacidade_maxima,
                peso_atual,
                percentual_obstrucao
            FROM redes_coletoras
            WHERE id_rede = %s
            FOR UPDATE
            """,
            (id_rede,)
        )

        rede = cursor.fetchone()

        if rede is None:
            raise ValueError("Rede de drenagem nao encontrada.")

        peso_atual = float(rede["peso_atual"])
        capacidade = float(rede["capacidade_maxima"])
        nova_soma = peso_atual + peso

        if nova_soma > capacidade:
            raise ValueError(
                "O registro ultrapassaria a capacidade maxima da rede. "
                "Verifique a necessidade de manutencao."
            )

        # Registra o residuo coletado.
        cursor.execute(
            """
            INSERT INTO registros_residuos (
                id_rede,
                id_residuo,
                peso,
                observacao
            )
            VALUES (%s, %s, %s, %s)
            """,
            (
                id_rede,
                id_residuo,
                peso,
                observacao
            )
        )

        id_registro = cursor.lastrowid

        # Atualiza o peso acumulado e a situacao da rede.
        percentual_obstrucao = float(
            rede["percentual_obstrucao"]
        )

        ocupacao = (nova_soma / capacidade) * 100

        if percentual_obstrucao >= 80:
            situacao = "OBSTRUIDA"
        elif ocupacao >= 80:
            situacao = "CHEIA"
        else:
            situacao = "ATIVA"

        cursor.execute(
            """
            UPDATE redes_coletoras
            SET
                peso_atual = %s,
                status = %s
            WHERE id_rede = %s
            """,
            (
                nova_soma,
                situacao,
                id_rede
            )
        )

        conexao.commit()

        return {
            "id_registro": id_registro,
            "peso_registrado": peso,
            "peso_acumulado": round(nova_soma, 2),
            "ocupacao_percentual": round(ocupacao, 2),
            "situacao_rede": situacao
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
