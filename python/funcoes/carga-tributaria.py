# Carga tributária de um produto
# ---------------------------------------------------------------------------
# Objetivo : calcular o percentual de imposto sobre o preço de venda. A função
#            calcular_carga_tributaria recebe preço, custo e lucro e retorna a
#            fração do preço que corresponde ao imposto (preço - custo -
#            lucro). É uma regra imaginária do curso.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o percentual de imposto com 1 casa decimal.
# Exemplo  : Saída:
#            Carga tributária: 20.0%


def calcular_carga_tributaria(preco, custo, lucro):
    imposto = preco - custo - lucro
    return imposto / preco


preco = 1500
custo = 400
lucro = 800

print(f"Carga tributária: {calcular_carga_tributaria(preco, custo, lucro):.1%}")
