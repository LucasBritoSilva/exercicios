# Salário líquido com descontos
# ---------------------------------------------------------------------------
# Objetivo : calcular o salário bruto do mês, os descontos de IR (11%), INSS
#            (8%) e sindicato (5%), todos sobre o bruto, e o salário líquido.
# Entrada  : o valor da hora (real) e a quantidade de horas no mês (real), um
#            por linha.
# Saída    : o salário bruto, cada desconto e o salário líquido com 2 casas
#            decimais.
# Exemplo  : Entrada:
#            20
#            100
#            Saída:
#            Salário bruto: R$ 2000.00
#            IR (11%): R$ 220.00
#            INSS (8%): R$ 160.00
#            Sindicato (5%): R$ 100.00
#            Salário líquido: R$ 1520.00

valor_hora = float(input("Quanto você ganha por hora? "))
horas = float(input("Quantas horas trabalhou no mês? "))

salario_bruto = valor_hora * horas
ir = salario_bruto * 0.11
inss = salario_bruto * 0.08
sindicato = salario_bruto * 0.05
salario_liquido = salario_bruto - ir - inss - sindicato

print(f"Salário bruto: R$ {salario_bruto:.2f}")
print(f"IR (11%): R$ {ir:.2f}")
print(f"INSS (8%): R$ {inss:.2f}")
print(f"Sindicato (5%): R$ {sindicato:.2f}")
print(f"Salário líquido: R$ {salario_liquido:.2f}")
