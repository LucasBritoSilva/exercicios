# Faturamento total e médio
# ---------------------------------------------------------------------------
# Objetivo : ler o faturamento dos últimos 5 meses, um de cada vez, e informar
#            o total e a média mensal.
# Entrada  : cinco valores reais, um por linha.
# Saída    : o total e a média com 2 casas decimais.
# Exemplo  : Entrada:
#            1200
#            3400
#            2100
#            900
#            3000
#            Saída:
#            Total: R$ 10600.00
#            Média mensal: R$ 2120.00

total = 0

for mes in range(1, 6):
    total += float(input(f"Faturamento do mês {mes}: "))

print(f"Total: R$ {total:.2f}")
print(f"Média mensal: R$ {total / 5:.2f}")
