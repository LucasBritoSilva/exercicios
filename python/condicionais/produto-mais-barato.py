# Produto mais barato
# ---------------------------------------------------------------------------
# Objetivo : comparar o preço de três produtos e indicar qual comprar, sempre o
#            mais barato. Em caso de empate, indica o primeiro deles.
# Entrada  : o preço dos três produtos (reais), um por linha.
# Saída    : o produto a comprar e o preço com 2 casas decimais.
# Exemplo  : Entrada:
#            12
#            9.5
#            15
#            Saída:
#            Compre o segundo produto, que custa R$ 9.50

preco1 = float(input("Preço do primeiro produto: "))
preco2 = float(input("Preço do segundo produto: "))
preco3 = float(input("Preço do terceiro produto: "))

if preco1 <= preco2 and preco1 <= preco3:
    print(f"Compre o primeiro produto, que custa R$ {preco1:.2f}")
elif preco2 <= preco3:
    print(f"Compre o segundo produto, que custa R$ {preco2:.2f}")
else:
    print(f"Compre o terceiro produto, que custa R$ {preco3:.2f}")
