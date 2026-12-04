
"""
EcoGuard - Conexao com o banco de dados MySQL.

Centraliza a configuracao e a abertura de conexoes
utilizadas pelos modulos AeroGuard e AquaGuard.
"""

import os

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error


# Carrega as variaveis definidas no arquivo .env
load_dotenv()


def conectar_banco():
    """
    Estabelece uma conexao com o banco de dados MySQL.

    Retorna:
        Objeto de conexao MySQL, se a conexao for bem-sucedida.

    Raises:
        RuntimeError: Se ocorrer algum erro na conexao.
    """

    configuracoes = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": os.getenv("DB_NAME", "ecoguard_db"),
    }

    try:
        conexao = mysql.connector.connect(**configuracoes)

        if conexao.is_connected():
            return conexao

        raise RuntimeError("Nao foi possivel conectar ao MySQL.")

    except (Error, ValueError) as erro:
        raise RuntimeError(
            f"Erro ao conectar ao banco de dados EcoGuard: {erro}"
        ) from erro


def testar_conexao():
    """
    Verifica se o banco de dados esta acessivel.

    Retorna:
        True se a conexao funcionar; False caso contrario.
    """

    conexao = None

    try:
        conexao = conectar_banco()
        return True

    except RuntimeError as erro:
        print(erro)
        return False

    finally:
        if conexao is not None and conexao.is_connected():
            conexao.close()
