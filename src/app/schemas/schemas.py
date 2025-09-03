from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

# =================================================================
#               ESTRUTURA DE SCHEMAS ANINHADOS
# =================================================================

class Funcionario:
    class Base(BaseModel):
        email: str
        nome: str

    class Create(Base):
        senha: str

    class Model(Base):
        id_funcionario: int
        senha: str

        class Config:
            from_attributes = True
class Funcionario_Login(BaseModel):
    email: str
    senha: str
    class Config:
        from_attributes = True

class Cliente:
    class Base(BaseModel):
        email: str
        nome: str

    class Create(Base):
        senha: str

    class Model(Base):
        id_cliente: int

        class Config:
            from_attributes = True

class Empresa:
    class Base(BaseModel):
        nome: str
        responsavel: str
        cnpj_cpf: str

    class Create(Base):
        pass

    class Model(Base):
        id_empresa: int

        class Config:
            from_attributes = True

class Mesa:
    class Base(BaseModel):
        numero_mesa: int
        status: Optional[str] = None

    class Create(Base):
        id_empresa: int

    class Model(Base):
        id_mesa: int
        empresa: 'Empresa.Model'

        class Config:
            from_attributes = True

class Categoria:
    class Base(BaseModel):
        nome: str
        descricao: Optional[str] = None

    class Create(Base):
        pass

    class Model(Base):
        id_categoria: int

        class Config:
            from_attributes = True

class Produto:
    class Base(BaseModel):
        nome: str
        preco: Decimal
        estoque: int

    class Create(Base):
        id_categoria: int

    class Model(Base):
        id_produtos: int
        categoria: 'Categoria.Model'

        class Config:
            from_attributes = True

class Pedido:
    class Base(BaseModel):
        pass

    class Create(Base):
        id_cliente: int
        id_funcionario: int
        id_mesa: int

    class Model(Base):
        id_pedido: int
        cliente: 'Cliente.Model'
        funcionario: 'Funcionario.Model'
        mesa: 'Mesa.Model'

        class Config:
            from_attributes = True

class ItemPedido:
    class Base(BaseModel):
        subtotal: Decimal

    class Create(Base):
        id_pedido: int
        id_produtos: int

    class Model(Base):
        id_itens_pedidos: int
        pedido: 'Pedido.Model'
        produto: 'Produto.Model'

        class Config:
            from_attributes = True

class Pagamento:
    class Base(BaseModel):
        valor: Decimal
        metodo_de_pagamento: str

    class Create(Base):
        id_pedido: int

    class Model(Base):
        id_pagamento: int
        pedido: 'Pedido.Model'

        class Config:
            from_attributes = True