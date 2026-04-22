def cabecalho(texto="Cabeçalho", quantidade=60):
    print("-" * quantidade)
    print(texto.center(quantidade))
    print("-" * quantidade)


def menu(*funcoes):
    for i, f in enumerate(funcoes):
        print(f"{i + 1} - {f}")
    print("")

    while True:
        opcao = leia_int("Digite o número da opçãod desejada: ")
        if 0 < opcao <= len(funcoes):
            return opcao
        else:
            print(f"Opção Inválida, digite um número entre 0 e {len(funcoes)}")


def leia_int(msg):
    while True:
        try:
            leitura = int(input(msg))
            return leitura
        except ValueError:
            print("Digite apenas números inteiros")


def leia_float(msg):
    while True:
        try:
            leitura = float(input(msg))
            return leitura
        except ValueError:
            print("Digite um número válido")
