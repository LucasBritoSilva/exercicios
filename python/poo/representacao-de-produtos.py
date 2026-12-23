# Representação de produtos
# ---------------------------------------------------------------------------
# Objetivo : criar Produto(nome, preco). Implementar __str__ para retornar
#            uma apresentação amigável e __repr__ para retornar a descrição
#            técnica no formato Produto(nome='...', preco=...). Usar duas
#            casas decimais no preço nas duas representações. Esses métodos
#            devem retornar strings; os prints ficam fora da classe.
# Entrada  : nenhuma; criar Produto("Mouse", 80) e Produto("Teclado", 150).
#            Mostrar o primeiro com print e depois uma lista com os dois.
# Saída    : a representação amigável do primeiro e a lista de produtos.
# Exemplo  : Saída:
#            Mouse - R$ 80.00
#            [Produto(nome='Mouse', preco=80.00), Produto(nome='Teclado', preco=150.00)]

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f"{self.nome} - R$ {self.preco:.2f}"

    def __repr__(self):
        return f"Produto(nome={self.nome!r}, preco={self.preco:.2f})"


mouse = Produto("Mouse", 80)
teclado = Produto("Teclado", 150)

print(mouse)
print([mouse, teclado])