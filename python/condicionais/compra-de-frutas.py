# Compra de frutas
# ---------------------------------------------------------------------------
# Objetivo : calcular a compra de morangos e maçãs. Morango: R$ 2.50/kg até 5
#            kg e R$ 2.20/kg acima. Maçã: R$ 1.80/kg até 5 kg e R$ 1.50/kg
#            acima. Há 10% de desconto se o peso total passar de 8 kg ou o
#            valor passar de R$ 25.00.
# Entrada  : os quilos de morango e os quilos de maçã (reais), um por linha.
# Saída    : o valor a pagar com 2 casas decimais.
# Exemplo  : Entrada:
#            6
#            3
#            Saída:
#            Total a pagar: R$ 16.74

morangos = float(input("Quilos de morango: "))
macas = float(input("Quilos de maçã: "))

preco_morango = 2.50 if morangos <= 5 else 2.20
preco_maca = 1.80 if macas <= 5 else 1.50

total = morangos * preco_morango + macas * preco_maca

if morangos + macas > 8 or total > 25:
    total = total * 0.90

print(f"Total a pagar: R$ {total:.2f}")
