
"""
EcoGuard - Sistema Integrado de Monitoramento Ambiental.

Arquivo principal para inicializacao e navegacao do sistema.
"""

from ecoguard.database import testar_conexao

from ecoguard.aeroguard.classificacao import classificar_medicao
from ecoguard.aeroguard.tratamento import simular_tratamento

from ecoguard.aquaguard.redes import (
    calcular_ocupacao,
    classificar_situacao,
    consultar_redes
)


def exibir_menu():
    print("\n" + "=" * 55)
    print("       ECOGUARD - MONITORAMENTO AMBIENTAL")
    print("=" * 55)
    print("1 - AeroGuard: Monitoramento da qualidade do ar")
    print("2 - AquaGuard: Monitoramento de redes de drenagem")
    print("3 - Verificar conexao com o banco de dados")
    print("0 - Encerrar sistema")
    print("=" * 55)


def ler_numero(mensagem):
    """Solicita um valor numerico ao usuario."""

    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Valor invalido. Digite um numero.")


def acessar_aeroguard():
    """Menu de funcionalidades do AeroGuard."""

    while True:
        print("\n" + "=" * 45)
        print("             AEROGUARD")
        print("=" * 45)
        print("1 - Classificar qualidade do ar")
        print("2 - Simular tratamento do ar")
        print("0 - Voltar ao menu principal")
        print("=" * 45)

        opcao = input("Selecione uma opcao: ").strip()

        if opcao == "1":
            try:
                valor = ler_numero("Informe a concentracao medida: ")
                limite_atencao = ler_numero("Informe o limite de atencao: ")
                limite_critico = ler_numero("Informe o limite critico: ")

                resultado = classificar_medicao(
                    valor,
                    limite_atencao,
                    limite_critico
                )

                print("\nResultado da classificacao:")
                print(f"Qualidade do ar: {resultado}")

            except ValueError as erro:
                print(f"\nErro: {erro}")

        elif opcao == "2":
            try:
                valor = ler_numero("Informe a concentracao original: ")
                eficiencia = ler_numero("Informe a eficiencia (%): ")

                resultado = simular_tratamento(valor, eficiencia)

                print("\nResultado da simulacao:")
                print(f"Concentracao original: {resultado['valor_original']}")
                print(f"Eficiencia: {resultado['eficiencia']}%")
                print(f"Reducao estimada: {resultado['reducao']}")
                print(
                    "Concentracao final estimada: "
                    f"{resultado['valor_final']}"
                )

                print("\nATENCAO: resultado de simulacao matematica.")

            except ValueError as erro:
                print(f"\nErro: {erro}")

        elif opcao == "0":
            break

        else:
            print("\nOpcao invalida. Tente novamente.")


def acessar_aquaguard():
    """Menu de funcionalidades do AquaGuard."""

    while True:
        print("\n" + "=" * 45)
        print("             AQUAGUARD")
        print("=" * 45)
        print("1 - Calcular ocupacao de uma rede")
        print("2 - Classificar situacao de uma rede")
        print("3 - Consultar redes cadastradas")
        print("0 - Voltar ao menu principal")
        print("=" * 45)

        opcao = input("Selecione uma opcao: ").strip()

        if opcao == "1":
            try:
                peso = ler_numero("Informe o peso atual (kg): ")
                capacidade = ler_numero(
                    "Informe a capacidade maxima (kg): "
                )

                ocupacao = calcular_ocupacao(peso, capacidade)

                print("\nResultado do monitoramento:")
                print(f"Ocupacao da rede: {ocupacao}%")

            except ValueError as erro:
                print(f"\nErro: {erro}")

        elif opcao == "2":
            try:
                peso = ler_numero("Informe o peso atual (kg): ")
                capacidade = ler_numero(
                    "Informe a capacidade maxima (kg): "
                )
                obstrucao = ler_numero(
                    "Informe o percentual de obstrucao: "
                )

                situacao = classificar_situacao(
                    peso,
                    capacidade,
                    obstrucao
                )

                print("\nResultado da classificacao:")
                print(f"Situacao operacional: {situacao}")

            except ValueError as erro:
                print(f"\nErro: {erro}")

        elif opcao == "3":
            try:
                redes = consultar_redes()

                print("\n--- REDES CADASTRADAS ---")

                if not redes:
                    print("Nenhuma rede cadastrada.")

                for rede in redes:
                    print("-" * 40)
                    print(f"ID: {rede['id_rede']}")
                    print(f"Rede: {rede['rede']}")
                    print(f"Ponto: {rede['ponto_drenagem']}")
                    print(f"Localizacao: {rede['localizacao']}")
                    print(f"Peso atual: {rede['peso_atual']} kg")
                    print(
                        f"Capacidade: {rede['capacidade_maxima']} kg"
                    )
                    print(
                        f"Obstrucao: {rede['percentual_obstrucao']}%"
                    )
                    print(f"Situacao: {rede['status']}")

            except Exception as erro:
                print(f"\nErro ao consultar redes: {erro}")

        elif opcao == "0":
            break

        else:
            print("\nOpcao invalida. Tente novamente.")


def executar():
    """Executa o menu principal do sistema."""

    while True:
        exibir_menu()

        opcao = input("Selecione uma opcao: ").strip()

        if opcao == "1":
            acessar_aeroguard()

        elif opcao == "2":
            acessar_aquaguard()

        elif opcao == "3":
            print("\nVerificando conexao com o banco de dados...")

            try:
                if testar_conexao():
                    print("Conexao com o MySQL estabelecida com sucesso!")
                else:
                    print("Nao foi possivel conectar ao banco de dados.")

            except Exception as erro:
                print(f"Erro na conexao: {erro}")

        elif opcao == "0":
            print("\nEcoGuard encerrado. Ate logo!")
            break

        else:
            print("\nOpcao invalida. Tente novamente.")


if __name__ == "__main__":
    executar()
