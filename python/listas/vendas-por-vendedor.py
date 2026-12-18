# Vendas por vendedor
# ---------------------------------------------------------------------------
# Objetivo : mostrar a venda de cada vendedor com o nome e a média de vendas,
#            usando duas listas paralelas.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : uma linha por vendedor e a média com 2 casas decimais.
# Exemplo  : Saída:
#            Fulano vendeu 1000
#            Beltrano vendeu 1500
#            Ciclano vendeu 1200
#            Lira vendeu 1300
#            Média de vendas: 1250.00

vendedores = ["Fulano", "Beltrano", "Ciclano", "Lira"]
vendas = [1000, 1500, 1200, 1300]

for posicao in range(len(vendedores)):
    print(f"{vendedores[posicao]} vendeu {vendas[posicao]}")

media = sum(vendas) / len(vendas)

print(f"Média de vendas: {media:.2f}")
