from database import session
from models.produto import Produto


def cadastrar_produtos(nome, preco, quantidade):
    novo_produto = Produto(nome=nome, preco=preco, quantidade=quantidade)
    session.add(novo_produto)
    session.commit()


def buscar_banco():
    lista_produtos = session.query(Produto).all()
    return lista_produtos


def listar_produtos():
    lista = buscar_banco()
    print(f"{'Id':^6}|{'Nome do Produto':^26}|{'Preço':^12}|{'Quantidade':^12} ")
    print("-" * 60)
    for v in lista:
        print(f"{v.id:^6}| {v.nome:<25}|{v.preco:^12}|{v.quantidade:^12}")


def atualizar_produtos(numero, key, valor):
    produto = session.query(Produto).filter_by(id=numero).first()

    if produto is None:
        print("Produto Inválido".center(60))
        print("")
        return
    elif key == "nome":
        produto.nome = valor
    elif key == "preco" or key == "preço":
        produto.preco = float(valor)
    elif key == "quantidade":
        produto.quantidade = int(valor)

    session.commit()


def remover_produtos(numero):
    produto = session.query(Produto).filter_by(id=numero).first()
    if produto is None:
        print("Produto inválido".center(60))
        print("")
        return
    session.delete(produto)
    session.commit()
