import random
def escolher_tema():
    print("1 - frutas")
    print("2 - filmes")
    print("3 - carros")
    op = int(input("Escolha o tema: "))

    if op == 1: arquivo = "frutas.txt"
    elif op == 2: arquivo = "filmes.txt"
    elif op == 3: arquivo = "carros.txt"

    with open(arquivo) as f:
        palavras = f.read().split()
    return random.choice(palavras)

def jogar():
    palavra = escolher_tema()
    escondida = ["_"] * len(palavra)
    erros = 0
    letras = ""

    while erros < 6 and "_" in escondida:
        print(" ".join(escondida))
        print("Erros:", erros)
        l = input("Letra: ").upper()

        if l in palavra and l not in letras:
            for i in range(len(palavra)):
                if palavra[i] == l:
                    escondida[i] = l
        elif l not in letras:
            erros += 1

        letras += l

    if "_" not in escondida:
        print("VOCE GANHOU!")
    else:
        print("PERDEU! Palavra:", palavra)

if(__name__ == "__main__"):
    jogar()