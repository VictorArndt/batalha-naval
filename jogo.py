import random
import time

def criar_tabuleiro():

    tabuleiro = []

    for i in range(8):

        linha = []

        for j in range(8):

            linha.append("🟦")

        tabuleiro.append(linha)

    return tabuleiro

def mostrar_tabuleiro(tabuleiro, esconder_navios=False):

    print()
    print("      1   2   3   4   5   6   7   8")

    for i in range(8):

        print(f"{i + 1:2}", end="   ")

        for j in range(8):

            valor = tabuleiro[i][j]

            if esconder_navios and valor == "🚢":

                print("🟦", end="  ")

            else:

                print(valor, end="  ")

        print()

def colocar_navios(tabuleiro):

    quantidade_navios = 10

    navios_colocados = 0

    while navios_colocados < quantidade_navios:

        linha = random.randint(0, 7)

        coluna = random.randint(0, 7)

        if tabuleiro[linha][coluna] == "🟦":

            tabuleiro[linha][coluna] = "🚢"

            navios_colocados = navios_colocados + 1

def salvar_pontuacao(nome, pontuacao):

    arquivo = open(
        "ranking.txt",
        "a",
        encoding="utf-8"
    )

    arquivo.write(
        f"{nome};{pontuacao}\n"
    )

    arquivo.close()

def mostrar_ranking():

    try:

        arquivo = open(
            "ranking.txt",
            "r",
            encoding="utf-8"
        )

        jogadores = []

        for linha in arquivo:

            linha = linha.strip()

            if linha != "":

                partes = linha.split(";")

                nome_jogador = partes[0]

                pontos = int(partes[1])

                jogadores.append(
                    (
                        nome_jogador,
                        pontos
                    )
                )

        arquivo.close()

        jogadores.sort(
            key=lambda jogador: jogador[1],
            reverse=True
        )

        print()
        print("========== RANKING ==========")

        if len(jogadores) == 0:

            print("Nenhum jogador registrado.")

        else:

            for i, jogador in enumerate(jogadores):

                print(
                    f"{i + 1}º "
                    f"{jogador[0]} - "
                    f"{jogador[1]} pontos"
                )

        print("==============================")

    except FileNotFoundError:

        print()
        print("Ainda não existe nenhum ranking.")

def mostrar_regras():

    print()
    print("========== REGRAS ==========")

    print()

    print("🎯 Objetivo:")
    print(
        "Destruir os 10 navios do computador "
        "antes que ele destrua os seus."
    )

    print()

    print("🚢 Navios:")
    print(
        "Cada jogador possui 10 navios."
    )

    print(
        "Cada navio ocupa apenas 1 casa."
    )

    print()

    print("⭕ Acerto:")
    print(
        "Você ganha 10 pontos."
    )

    print()

    print("❌ Erro:")
    print(
        "Você perde 1 ponto."
    )

    print()

    print("🏆 Vitória:")
    print(
        "Você vence quando destruir "
        "todos os 10 navios do computador."
    )

    print()

    print("💀 Derrota:")
    print(
        "O computador vence quando destruir "
        "todos os seus 10 navios."
    )

    print()

    print("🟦 Água:")
    print(
        "Representa uma posição que ainda "
        "não foi atingida."
    )

    print()

    print("⭕ Navio atingido:")
    print(
        "Representa uma posição onde "
        "um navio foi encontrado."
    )

    print()

    print("❌ Tiro errado:")
    print(
        "Representa uma posição onde "
        "não havia navio."
    )

    print()

    print("============================")

def escolher_tiro_computador():

    while True:

        linha = random.randint(0, 7)

        coluna = random.randint(0, 7)

        if tiros_computador[linha][coluna] == "🟦":

            return linha, coluna

while True:

    print()
    print("================================")
    print("       BATALHA NAVAL")
    print("================================")

    print()

    print("1 - Jogar")
    print("2 - Ver ranking")
    print("3 - Ver regras")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "2":

        mostrar_ranking()

        input("\nPressione ENTER para voltar ao menu...")

    elif opcao == "3":

        mostrar_regras()

        input("\nPressione ENTER para voltar ao menu...")

    elif opcao == "4":

        print("Até a próxima!")

        break

    elif opcao == "1":

        nome = input("Digite seu nome: ")

        time.sleep(2)

        pontuacao = 0

        tabuleiro_jogador = criar_tabuleiro()

        tabuleiro_computador = criar_tabuleiro()

        tiros_jogador = criar_tabuleiro()

        tiros_computador = criar_tabuleiro()

        colocar_navios(tabuleiro_jogador)

        colocar_navios(tabuleiro_computador)

        navios_jogador = 10

        navios_computador = 10

        print()

        print(f"Boa sorte, {nome}!")

        time.sleep(2)

        print()

        print("Seu tabuleiro:")

        mostrar_tabuleiro(tabuleiro_jogador)

        print()

        print("Tabuleiro do computador:")

        mostrar_tabuleiro(
            tabuleiro_computador,
            esconder_navios=True
        )

        while True:

            print()
            print("================================")
            print("          SUA VEZ")
            print("================================")

            print()

            entrada_linha = input(
                "Digite a linha para atacar (1-8): "
            )

            entrada_coluna = input(
                "Digite a coluna para atacar (1-8): "
            )

            if (
                not entrada_linha.isdigit()
                or
                not entrada_coluna.isdigit()
            ):

                print()
                print("Digite apenas números!")

                continue

            linha = int(entrada_linha)

            coluna = int(entrada_coluna)

            if (
                linha < 1
                or
                linha > 8
                or
                coluna < 1
                or
                coluna > 8
            ):

                print()
                print(
                    "A linha e a coluna devem "
                    "estar entre 1 e 8!"
                )

                continue

            linha = linha - 1

            coluna = coluna - 1

            if tiros_jogador[linha][coluna] != "🟦":

                print()
                print(
                    "Você já atacou essa posição!"
                )

                continue

            tiros_jogador[linha][coluna] = "❌"

            print()
            print(
                f"Você atacou a posição "
                f"{linha + 1}, {coluna + 1}..."
            )

            print("Aguardando resultado...")

            time.sleep(2)

            if tabuleiro_computador[linha][coluna] == "🚢":

                tabuleiro_computador[linha][coluna] = "⭕"

                tiros_jogador[linha][coluna] = "⭕"

                navios_computador = (
                    navios_computador - 1
                )

                pontuacao = pontuacao + 10

                print()
                print("⭕ VOCÊ ACERTOU UM NAVIO!")

                print("+10 pontos")

                print(
                    "Navios do computador restantes:",
                    navios_computador
                )

            else:

                tabuleiro_computador[linha][coluna] = "❌"

                pontuacao = pontuacao - 1

                print()
                print("❌ VOCÊ ERROU!")

                print("-1 ponto")

            print()

            print("Tabuleiro do computador:")

            mostrar_tabuleiro(
                tabuleiro_computador,
                esconder_navios=True
            )

            print()

            print("Sua pontuação:", pontuacao)

            if navios_computador == 0:

                print()
                print("================================")
                print("     VOCÊ VENCEU A BATALHA!")
                print("================================")

                print()

                print(
                    "Você destruiu todos os "
                    "10 navios do computador!"
                )

                print(
                    "Pontuação final:",
                    pontuacao
                )

                salvar_pontuacao(
                    nome,
                    pontuacao
                )

                print()

                print(
                    "Sua pontuação foi salva "
                    "no ranking!"
                )

                mostrar_ranking()

                break

            print()
            print("================================")
            print("       VEZ DO COMPUTADOR")
            print("================================")

            linha_computador, coluna_computador = (
                escolher_tiro_computador()
            )

            tiros_computador[
                linha_computador
            ][
                coluna_computador
            ] = "❌"

            print()
            print(
                "O computador está escolhendo "
                "uma posição..."
            )

            time.sleep(2)

            print()
            print(
                f"O computador atacou a posição "
                f"{linha_computador + 1}, "
                f"{coluna_computador + 1}..."
            )

            print("Aguardando resultado...")

            time.sleep(2)

            if (
                tabuleiro_jogador[
                    linha_computador
                ][
                    coluna_computador
                ] == "🚢"
            ):

                tabuleiro_jogador[
                    linha_computador
                ][
                    coluna_computador
                ] = "⭕"

                tiros_computador[
                    linha_computador
                ][
                    coluna_computador
                ] = "⭕"

                navios_jogador = (
                    navios_jogador - 1
                )

                print()

                print(
                    "⭕ O computador acertou seu navio!"
                )

                print(
                    "Seus navios restantes:",
                    navios_jogador
                )

            else:

                tabuleiro_jogador[
                    linha_computador
                ][
                    coluna_computador
                ] = "❌"

                print()

                print(
                    "❌ O computador errou!"
                )

            print()

            print("Seu tabuleiro:")

            mostrar_tabuleiro(tabuleiro_jogador)

            print()

            print("Tabuleiro do computador:")

            mostrar_tabuleiro(
                tabuleiro_computador,
                esconder_navios=True
            )

            if navios_jogador == 0:

                print()
                print("================================")
                print("   O COMPUTADOR VENCEU!")
                print("================================")

                print()

                print(
                    "O computador destruiu todos "
                    "os seus navios!"
                )

                print(
                    "Pontuação final:",
                    pontuacao
                )

                salvar_pontuacao(
                    nome,
                    pontuacao
                )

                print()

                print(
                    "Sua pontuação foi salva "
                    "no ranking!"
                )

                mostrar_ranking()

                break

        input("\nPressione ENTER para voltar ao menu...")

    else:

        print()
        print("Opção inválida!")
