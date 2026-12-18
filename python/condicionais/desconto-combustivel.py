# Desconto na venda de combustível
# ---------------------------------------------------------------------------
# Objetivo : calcular o valor a pagar. Álcool (R$ 1.90 o litro): 3% de desconto
#            até 20 litros e 5% acima. Gasolina (R$ 2.50 o litro): 4% até 20
#            litros e 6% acima.
# Entrada  : a quantidade de litros (real) e o tipo (A: álcool, G: gasolina),
#            um por linha.
# Saída    : o valor a pagar com 2 casas decimais ou o aviso de tipo inválido.
# Exemplo  : Entrada:
#            20
#            G
#            Saída:
#            Total a pagar: R$ 48.00

litros = float(input("Quantidade de litros: "))
tipo = input("Combustível (A - álcool, G - gasolina): ").strip().upper()

if tipo == "A":
    preco = 1.90
    desconto = 0.03 if litros <= 20 else 0.05
elif tipo == "G":
    preco = 2.50
    desconto = 0.04 if litros <= 20 else 0.06

if tipo == "A" or tipo == "G":
    total = litros * preco * (1 - desconto)
    print(f"Total a pagar: R$ {total:.2f}")
else:
    print("Tipo de combustível inválido")
