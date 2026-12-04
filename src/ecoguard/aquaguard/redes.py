
"""
AquaGuard - Monitoramento de redes de drenagem.

Responsavel pelo calculo de capacidade, ocupacao e
situacao operacional das redes coletoras.
"""

from ecoguard.database import conectar_banco


def calcular_ocupacao(peso_atual, capacidade_maxima):
    """Calcula o percentual de ocupacao de uma rede."""

    if peso_atual is None or capacidade_maxima is None:
        raise ValueError("Os valores sao obrigatorios.")

    try:
        peso_atual = float(peso_atual)
        capacidade_maxima = float(capacidade_maxima)
    except (TypeError, ValueError):
        raise ValueError("Os valores devem ser numericos.")

    if peso_atual < 0 or capacidade_maxima <= 0:
        raise ValueError("Peso invalido ou capacidade inadequada.")

    if peso_atual > capacidade_maxima:
        raise ValueError("O peso atual ultrapassa a capacidade maxima.")

    return round((peso_atual / capacidade_maxima) * 100, 2)


def classificar_situacao(peso_atual, capacidade_maxima, percentual_obstrucao):
    """Classifica a situacao operacional da rede."""

    ocupacao = calcular_ocupacao(peso_atual, capacidade_maxima)

    if percentual_obstrucao is None:
        raise ValueError("O percentual de obstrucao e obrigatorio.")

    try:
        percentual_obstrucao = float(percentual_obstrucao)
    except (TypeError, ValueError):
        raise ValueError("A obstrucao deve ser numerica.")

    if not 0 <= percentual_obstrucao <= 100:
        raise ValueError("A obstrucao deve estar entre 0 e 100.")

    if percentual_obstrucao >= 80:
        return "OBSTRUIDA"

    if ocupacao >= 80:
        return "CHEIA"

    return "ATIVA"


def consultar_redes():
    """Consulta as redes cadastradas e seus respectivos pontos."""

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)

        comando = """
            SELECT
                r.id_rede,
                r.nome AS rede,
                r.capacidade_maxima,
                r.peso_atual,
                r.percentual_obstrucao,
                r.status,
                p.id_ponto,
                p.nome AS ponto_drenagem,
                p.localizacao
            FROM redes_coletoras AS r
            INNER JOIN pontos_drenagem AS p
                ON p.id_ponto = r.id_ponto
            ORDER BY r.id_rede
        """

        cursor.execute(comando)
        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()


def atualizar_situacao_rede(id_rede):
    """Recalcula e atualiza a situacao de uma rede cadastrada."""

    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                peso_atual,
                capacidade_maxima,
                percentual_obstrucao
            FROM redes_coletoras
            WHERE id_rede = %s
            FOR UPDATE
            """,
            (id_rede,)
        )

        rede = cursor.fetchone()

        if rede is None:
            raise ValueError("Rede nao encontrada.")

        situacao = classificar_situacao(
            rede["peso_atual"],
            rede["capacidade_maxima"],
            rede["percentual_obstrucao"]
        )

        cursor.execute(
            """
            UPDATE redes_coletoras
            SET status = %s
            WHERE id_rede = %s
            """,
            (situacao, id_rede)
        )

        conexao.commit()
        return situacao

    except Exception:
        if conexao is not None:
            conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if conexao is not None and conexao.is_connected():
            conexao.close()

