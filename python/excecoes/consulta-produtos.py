# Consulta de produtos
# ---------------------------------------------------------------------------
# Objetivo: consultar produtos pelo código, tratando entradas inválidas.
# Entrada : código de um produto.
# Saída   : nome e preço do produto ou mensagem de erro.
# Exemplo : código 101 -> Teclado - R$ 120.00.

produtos = {
    101: {"nome": "Teclado", "preco": 120.00},
    102: {"nome": "Mouse", "preco": 60.00},
    103: {"nome": "Monitor", "preco": 850.00}
}

for codigo, produto in produtos.items():
    print(f"{codigo} - {produto['nome']}")

try:
    codigo = int(input("\nCódigo do produto: "))
    produto = produtos[codigo]

except ValueError:
    print("O código deve ser um número inteiro.")

except KeyError:
    print("Produto não encontrado.")

else:
    print(f"Produto: {produto['nome']}")
    print(f"Preço: R$ {produto['preco']:.2f}")
