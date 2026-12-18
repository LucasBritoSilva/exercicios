# Salário do mês por hora trabalhada
# ---------------------------------------------------------------------------
# Objetivo : calcular o salário do mês a partir do valor recebido por hora e
#            das horas trabalhadas.
# Entrada  : o valor da hora (real) e a quantidade de horas no mês (real), um
#            por linha.
# Saída    : o salário do mês com 2 casas decimais.
# Exemplo  : Entrada:
#            25
#            160
#            Saída:
#            Salário do mês: R$ 4000.00

valor_hora = float(input("Quanto você ganha por hora? "))
horas = float(input("Quantas horas trabalhou no mês? "))

salario = valor_hora * horas

print(f"Salário do mês: R$ {salario:.2f}")
