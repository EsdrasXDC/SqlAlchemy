from models import Base, Pedido, ItemPedido
from database import engine
from control import PedidoControl

# Criar tabelas no banco, se não existirem
Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    control = PedidoControl()

    # 1 Inserção
    pedido = Pedido(cliente='Ana Paula')
    pedido.itens = [
        ItemPedido(produto='Smartphone', quantidade=1, preco=1500.00, categoria='Eletrônicos'),
        ItemPedido(produto='Capinha', quantidade=1, preco=50.00, categoria='Acessórios')
    ]
    control.salvar_pedido(pedido)

    # 1 Atualização
    # Vamos atualizar a categoria do primeiro item
    primeiro_item_id = pedido.itens[0].id
    control.atualizar_item(primeiro_item_id, categoria='Celulares')

    # 1 Listagem
    pedidos = control.listar_pedidos_com_itens()
    for p in pedidos:
        print(f"Pedido {p.id} - Cliente: {p.cliente}")
        for i in p.itens:
            print(f"  Produto: {i.produto}, Quantidade: {i.quantidade}, Preço: {i.preco}, Categoria: {i.categoria}")

    # 1 Deleção
    # Deletar o pedido que acabamos de criar
    control.deletar_pedido(pedido.id)

    control.fechar()
