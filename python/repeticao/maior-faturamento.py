# Maior faturamento de cinco meses
# ---------------------------------------------------------------------------
# Objetivo : ler o faturamento dos últimos 5 meses, um de cada vez, e informar
#            o maior.
# Entrada  : cinco valores reais, um por linha.
# Saída    : o maior faturamento com 2 casas decimais.
# Exemplo  : Entrada:
#            1200
#            3400
#            2100
#            900
#            3000
#            Saída:
#            Maior faturamento: R$ 3400.00

for mes in range(1, 6):
    faturamento = float(input(f"Faturamento do mês {mes}: "))

    if mes == 1 or faturamento > maior:
        maior = faturamento

print(f"Maior faturamento: R$ {maior:.2f}")
