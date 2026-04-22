from sqlalchemy import Column, Float, Integer, String

from database import Base


class Produto(Base):
    __tablename__ = "produtos"

    id = Column("id", Integer, autoincrement=True, primary_key=True)
    nome = Column("nome", String)
    preco = Column("preco", Float)
    quantidade = Column("quantidade", Integer)

    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
