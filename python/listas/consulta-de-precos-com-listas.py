# Consulta de preços com listas
# ---------------------------------------------------------------------------
# Objetivo : consultar o preço de um produto usando uma lista de produtos e
#            outra de preços, na mesma ordem.
# Entrada  : o nome do produto.
# Saída    : o preço do produto ou o pedido para tentar novamente.
# Exemplo  : Entrada:
#            Celular
#            Saída:
#            O produto celular custa R$1500

produtos = ["celular", "camera", "fone de ouvido", "monitor"]
precos = [1500, 1000, 800, 2000]

produto = input("Nome do produto: ").strip().lower()

if produto in produtos:
    posicao = produtos.index(produto)
    print(f"O produto {produto} custa R${precos[posicao]}")
else:
    print("Produto não encontrado, tente novamente")
