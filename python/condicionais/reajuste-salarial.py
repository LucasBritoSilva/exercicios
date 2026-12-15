# Reajuste salarial por faixa
# ---------------------------------------------------------------------------
# Objetivo : reajustar um salário conforme a faixa em que ele está:
#            até 400.00: 15% | até 800.00: 12% | até 1200.00: 10% |
#            até 2000.00: 7% | acima de 2000.00: 4%.
# Entrada  : o salário (real).
# Saída    : o novo salário e o reajuste com 2 casas decimais e o percentual
#            inteiro.
# Exemplo  : Entrada:
#            400.00
#            Saída:
#            Novo salario: 460.00
#            Reajuste ganho: 60.00
#            Em percentual: 15 %

salario = float(input())

if salario <= 400:
    percentual = 15
elif salario <= 800:
    percentual = 12
elif salario <= 1200:
    percentual = 10
elif salario <= 2000:
    percentual = 7
else:
    percentual = 4

reajuste = salario * percentual / 100

print(f"Novo salario: {salario + reajuste:.2f}")
print(f"Reajuste ganho: {reajuste:.2f}")
print(f"Em percentual: {percentual} %")
