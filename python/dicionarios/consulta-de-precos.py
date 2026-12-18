# Consulta de preços com dicionário
# ---------------------------------------------------------------------------
# Objetivo : consultar o preço de um produto guardado em um dicionário.
# Entrada  : o nome do produto.
# Saída    : o preço do produto ou o pedido para tentar novamente.
# Exemplo  : Entrada:
#            celular
#            Saída:
#            O produto celular custa R$1500

precos = {"celular": 1500, "camera": 1000, "fone de ouvido": 800, "monitor": 2000}

produto = input("Nome do produto: ").strip().lower()

if produto in precos:
    print(f"O produto {produto} custa R${precos[produto]}")
else:
    print("Produto não encontrado, tente novamente")
