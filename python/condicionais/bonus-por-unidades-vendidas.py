# Bônus por unidades vendidas
# ---------------------------------------------------------------------------
# Objetivo : calcular o bônus de um funcionário: mais de 5000 unidades: R$ 2
#            por unidade mais R$ 1000 | mais de 1000 unidades: R$ 2 por unidade
#            | caso contrário, sem bônus (o enunciado não define exatamente
#            1000).
# Entrada  : a quantidade de unidades vendidas (inteiro).
# Saída    : o valor do bônus.
# Exemplo  : Entrada:
#            6000
#            Saída:
#            Bônus: R$ 13000

vendas = int(input("Unidades vendidas: "))

if vendas > 5000:
    bonus = vendas * 2 + 1000
elif vendas > 1000:
    bonus = vendas * 2
else:
    bonus = 0

print(f"Bônus: R$ {bonus}")
