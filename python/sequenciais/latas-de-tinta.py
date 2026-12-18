# Latas de tinta para uma área
# ---------------------------------------------------------------------------
# Objetivo : calcular quantas latas de tinta comprar e o preço total. Cada
#            litro cobre 3 m² e a lata tem 18 litros e custa R$ 80.00. Como
#            pede o enunciado, a quantidade de latas não é arredondada.
# Entrada  : a área a ser pintada em m² (real).
# Saída    : a quantidade de latas e o preço total com 2 casas decimais.
# Exemplo  : Entrada:
#            108
#            Saída:
#            Latas: 2.00
#            Preço total: R$ 160.00

area = float(input("Área a ser pintada em m²: "))

litros = area / 3
latas = litros / 18
preco = latas * 80

print(f"Latas: {latas:.2f}")
print(f"Preço total: R$ {preco:.2f}")
