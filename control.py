from database import SessionLocal
from models import Pedido, ItemPedido

class PedidoControl:
    def __init__(self):
        self.session = SessionLocal()

    def salvar_pedido(self, pedido: Pedido):
        self.session.add(pedido)
        self.session.commit()

    def atualizar_item(self, item_id: int, produto=None, quantidade=None, preco=None, categoria=None):
        item = self.session.query(ItemPedido).get(item_id)
        if not item:
            return False
        if produto is not None:
            item.produto = produto
        if quantidade is not None:
            item.quantidade = quantidade
        if preco is not None:
            item.preco = preco
        if categoria is not None:
            item.categoria = categoria
        self.session.commit()
        return True

    def listar_pedidos_com_itens(self):
        return self.session.query(Pedido).all()

    def deletar_pedido(self, pedido_id: int):
        pedido = self.session.query(Pedido).get(pedido_id)
        if pedido:
            self.session.delete(pedido)
            self.session.commit()
            return True
        return False

    def fechar(self):
        self.session.close()
