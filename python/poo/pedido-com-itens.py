# Pedido com itens
# ---------------------------------------------------------------------------
# Objetivo : criar ItemPedido(nome, preco_unitario, quantidade), com
#            subtotal() retornando preço vezes quantidade. Criar Pedido(numero)
#            com uma lista de itens própria de cada instância. Seu método
#            adicionar_item(nome, preco_unitario, quantidade) deve criar um
#            ItemPedido e guardá-lo. Seu total() deve somar os subtotais.
#            Considere preços positivos e quantidades inteiras positivas;
#            cada chamada adiciona um novo item, mesmo com nome repetido.
# Entrada  : nenhuma; criar o pedido 101 e adicionar "Mouse", 80, 2 e
#            "Teclado", 150, 1. Criar também o pedido 102, sem itens.
# Saída    : número e total de cada pedido, com duas casas decimais.
# Exemplo  : Saída:
#            Pedido 101: R$ 310.00
#            Pedido 102: R$ 0.00

class ItemPedido:
    # TODO: implemente o inicializador e subtotal().
    pass


class Pedido:
    def __init__(self, numero):
        self.numero = numero
        self._itens = []

    def adicionar_item(self, nome, preco_unitario, quantidade):
        # TODO: crie um ItemPedido e inclua na lista deste pedido.
        pass

    def total(self):
        # TODO: delegue o cálculo dos subtotais aos itens.
        pass


# TODO: crie os dois pedidos e exiba seus totais.
