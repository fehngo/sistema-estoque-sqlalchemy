from database import Base, db
from models.produto import Produto  # noqa
from services.produto_services import (
    atualizar_produtos,
    cadastrar_produtos,
    listar_produtos,
    remover_produtos,
)
from services.sistema_services import cabecalho, leia_float, leia_int, menu

Base.metadata.create_all(bind=db)


while True:
    cabecalho("Sistema de estoque de produtos")
    opc_escolhida = menu(
        "Listar Produtos",
        "Cadastrar Produtos",
        "Atualizar Produtos",
        "Remover Produtos",
        "Sair do Programa",
    )

    if opc_escolhida == 1:
        cabecalho("Listar Produtos")
        listar_produtos()
        print("")

    elif opc_escolhida == 2:
        cabecalho("Cadastrar Produtos")
        nome = input("Qual o nome do produto você deseja cadastrar?: ")
        preco = leia_float("Qual o preço do produto você deseja cadastrar?: ")
        quantidade = leia_int("Quantos produtos desse você deseja cadastrar?: ")
        cadastrar_produtos(nome, preco, quantidade)
        print("")

    elif opc_escolhida == 3:
        print("Atualizar Produtos")
        listar_produtos()
        print("")
        id = leia_int("Qual o id do produto que você deseja atualizar?: ")

        while True:
            opcao = (
                input("Oque você deseja atualizar do protudo? [Nome/Preço/Quantidade]: ")
                .lower()
                .strip()
            )
            if opcao in ["nome", "preco", "preço", "quantidade"]:
                break

        if opcao == "nome":
            info = input("Qual o novo nome do produto?: ")
            print("")
        elif opcao == "preco" or opcao == "preço":
            info = leia_float("Qual o novo preço do produto?: ")
            print("")
        elif opcao == "quantidade":
            info = leia_int("Qual a nova quantidade do produto?: ")
            print("")

        atualizar_produtos(id, opcao, info)
        print("")

    elif opc_escolhida == 4:
        cabecalho("Remover Produtos")
        listar_produtos()
        print("")
        id = leia_int("Qual o ID do produto que você deseja remover?: ")
        print("\n")
        remover_produtos(id)
        print("")

    elif opc_escolhida == 5:
        print("Saindo do Programa...")
        break
