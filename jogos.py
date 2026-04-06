import adivinhacao
import forca
while (True):
    print("0 - Sair")
    print("1 - Adivinhação")
    print("2 - Forca")

    opcao = int(input("Digite a opção desejada:"))

    if opcao == 1:
        adivinhacao.jogar()
    elif opcao == 2:
        forca.jogar()
    elif opcao == 0:
        break
    else:
        print("Opção inválida")