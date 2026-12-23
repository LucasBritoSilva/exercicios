# ============================================================
# Desafio: O estoque que não deixa faltar no negativo
# Programação Orientada a Objetos
# Objetivo: criar objetos que representem produtos e um estoque,
#           protegendo a quantidade para que nunca fique negativa.
# ============================================================

from decimal import Decimal

# ========== MODELOS ==========

class Produto:
    def __init__(self, codigo, nome, preco, quantidade):
        self.codigo = codigo
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    @property
    def quantidade(self):
        return self._quantidade

    @quantidade.setter
    def quantidade(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise ValueError("A quantidade deve ser um número inteiro.")
        if valor < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        self._quantidade = valor

    def entrada(self, qtd):
        if not isinstance(qtd, int) or isinstance(qtd, bool) or qtd <= 0:
            return False

        self.quantidade += qtd
        return True

    def saida(self, qtd):
        if not isinstance(qtd, int) or isinstance(qtd, bool) or qtd <= 0:
            return False
        if qtd > self.quantidade:
            return False

        self.quantidade -= qtd
        return True

    def __repr__(self):
        return (
            f"Produto(codigo={self.codigo!r}, nome={self.nome!r}, "
            f"preco={self.preco!r}, quantidade={self.quantidade})"
        )


class Estoque:
    def __init__(self):
        self._produtos = {}

    def adicionar(self, produto):
        if produto.codigo in self._produtos:
            return False

        self._produtos[produto.codigo] = produto
        return True

    def valor_total(self):
        return sum(
            (
                produto.preco * produto.quantidade
                for produto in self._produtos.values()
            ),
            Decimal("0.00")
        )


# ========== DEMONSTRAÇÃO ==========

def demonstrar():
    parafuso = Produto("P001", "Parafuso", Decimal("0.35"), 200)
    martelo = Produto("P002", "Martelo", Decimal("32.90"), 10)
    trena = Produto("P003", "Trena", Decimal("18.50"), 0)

    estoque = Estoque()
    for produto in (parafuso, martelo, trena):
        estoque.adicionar(produto)

    print("Valor inicial:", estoque.valor_total())
    print("Saída de 50 parafusos:", parafuso.saida(50))
    print("Entrada de 5 martelos:", martelo.entrada(5))
    print("Saída de 1 trena:", trena.saida(1))
    print("Valor final:", estoque.valor_total())
    print(parafuso)


# ========== TESTES ==========

def testar():
    p = Produto("T1", "Teste", Decimal("2.00"), 3)
    assert p.saida(4) is False and p.quantidade == 3
    assert p.saida(3) is True and p.quantidade == 0

    for valor in (0, -2):
        assert p.entrada(valor) is False
        assert p.saida(valor) is False
    assert p.quantidade == 0

    try:
        p.quantidade = -1
    except (ValueError, AttributeError):
        pass
    else:
        raise AssertionError("aceitou quantidade negativa por atribuição")
    assert p.quantidade == 0

    try:
        Produto("T2", "Inválido", Decimal("1.00"), -1)
    except ValueError:
        pass
    else:
        raise AssertionError("criou produto com quantidade negativa")

    estoque = Estoque()
    total_vazio = estoque.valor_total()
    assert isinstance(total_vazio, Decimal) and total_vazio == 0
    assert estoque.adicionar(p) is True
    assert estoque.adicionar(p) is False

    print("Todos os testes passaram.")


if __name__ == "__main__":
    demonstrar()
    testar()