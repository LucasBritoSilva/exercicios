# Novo imposto sobre livros
# ---------------------------------------------------------------------------
# Objetivo : reajustar em 10% o preço do livro e calcular o impacto do imposto
#            (10% do preço antigo vezes a quantidade vendida no mês). Funciona
#            mesmo que não haja livro na lista. Cada item de produtos_ecommerce
#            tem a quantidade vendida e o preço.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o registro atualizado do livro e o impacto financeiro, ou o aviso
#            de que não há livros.
# Exemplo  : Saída:
#            Registro atualizado do livro: [50000, 44.0]
#            Impacto do imposto: R$ 200000.00

produtos = [
    'computador', 'livro', 'tablet', 'celular', 'tv', 'ar condicionado',
    'alexa', 'máquina de café', 'kindle',
]
produtos_ecommerce = [
    [10000, 2500], [50000, 40], [7000, 1200], [20000, 1500], [5800, 1300],
    [7200, 2500], [200, 800], [3300, 700], [1900, 400],
]

if "livro" in produtos:
    posicao = produtos.index("livro")
    quantidade, preco = produtos_ecommerce[posicao]
    novo_preco = round(preco * 1.10, 2)
    impacto = quantidade * (novo_preco - preco)
    produtos_ecommerce[posicao][1] = novo_preco

    print(f"Registro atualizado do livro: {produtos_ecommerce[posicao]}")
    print(f"Impacto do imposto: R$ {impacto:.2f}")
else:
    print("Não há livros na lista de produtos")
