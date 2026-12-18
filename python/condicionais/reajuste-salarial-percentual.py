# Reajuste salarial das Organizações Tabajara
# ---------------------------------------------------------------------------
# Objetivo : aplicar o aumento conforme o salário atual: até 280.00: 20% | até
#            700.00: 15% | abaixo de 1500.00: 10% | de 1500.00 em diante: 5%.
# Entrada  : o salário atual (real).
# Saída    : o salário antes do reajuste, o percentual, o valor do aumento e o
#            novo salário.
# Exemplo  : Entrada:
#            1500
#            Saída:
#            Salário antes do reajuste: R$ 1500.00
#            Percentual aplicado: 5%
#            Valor do aumento: R$ 75.00
#            Novo salário: R$ 1575.00

salario = float(input("Salário atual: "))

if salario <= 280:
    percentual = 20
elif salario <= 700:
    percentual = 15
elif salario < 1500:
    percentual = 10
else:
    percentual = 5

aumento = salario * percentual / 100
novo_salario = salario + aumento

print(f"Salário antes do reajuste: R$ {salario:.2f}")
print(f"Percentual aplicado: {percentual}%")
print(f"Valor do aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")
