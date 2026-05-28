import random

tabuleiro = ["_", "_", "_",
             "_", "_", "_",
             "_", "_", "_"]


def exibir_tabuleiro():

    print()

    print(tabuleiro[0], "|", tabuleiro[1], "|", tabuleiro[2])
    print("--|---|--")
    print(tabuleiro[3], "|", tabuleiro[4], "|", tabuleiro[5])
    print("--|---|--")
    print(tabuleiro[6], "|", tabuleiro[7], "|", tabuleiro[8])

    print()


def validar_jogada(posicao):

    if posicao < 1 or posicao > 9:
        return False

    if tabuleiro[posicao - 1] != "_":
        return False

    return True


def verificar_vitoria(jogador):

    if tabuleiro[0] == jogador and tabuleiro[1] == jogador and tabuleiro[2] == jogador:
        return True

    if tabuleiro[3] == jogador and tabuleiro[4] == jogador and tabuleiro[5] == jogador:
        return True

    if tabuleiro[6] == jogador and tabuleiro[7] == jogador and tabuleiro[8] == jogador:
        return True

    if tabuleiro[0] == jogador and tabuleiro[3] == jogador and tabuleiro[6] == jogador:
        return True

    if tabuleiro[1] == jogador and tabuleiro[4] == jogador and tabuleiro[7] == jogador:
        return True

    if tabuleiro[2] == jogador and tabuleiro[5] == jogador and tabuleiro[8] == jogador:
        return True

    if tabuleiro[0] == jogador and tabuleiro[4] == jogador and tabuleiro[8] == jogador:
        return True

    if tabuleiro[2] == jogador and tabuleiro[4] == jogador and tabuleiro[6] == jogador:
        return True

    return False


def verificar_empate():

    if "_" not in tabuleiro:
        return True

    return False


def jogada_humano(jogador):

    while True:

        try:
            posicao = int(input(f"Jogador {jogador}, escolha uma posição (1-9): "))

            if validar_jogada(posicao):

                tabuleiro[posicao - 1] = jogador
                break

            else:
                print("Posição inválida!")

        except:
            print("Digite apenas números!")


def jogada_computador():

    print("Computador jogando...")

    while True:

        posicao = random.randint(1, 9)

        if validar_jogada(posicao):

            tabuleiro[posicao - 1] = "O"
            break


def menu_principal():

    print("1 - Humano vs Humano")
    print("2 - Humano vs Computador")

    opcao = int(input("Escolha: "))

    return opcao


def partiugame():

    opcao = menu_principal()

    jogador = "X"

    while True:

        exibir_tabuleiro()

        
        if opcao == 1: #no caso, pessoa x pessoa

            jogada_humano(jogador)

        elif opcao == 2: # pessoa x computador

            if jogador == "X":
                jogada_humano("X")

            else:
                jogada_computador()

        if verificar_vitoria(jogador):

            exibir_tabuleiro()

            print(f"Jogador {jogador} venceu!")
            break

        if verificar_empate():

            exibir_tabuleiro()

            print("Empate!")
            break

        if jogador == "X":
            jogador = "O"

        else:
            jogador = "X"


partiugame()