# Folha de pagamento
# ---------------------------------------------------------------------------
# Objetivo : calcular o salário líquido. O IR depende do salário bruto: até
#            900: isento | até 1500: 5% | até 2500: 10% | acima: 20%. O INSS de
#            10% aparece no exemplo do enunciado e também é descontado. O FGTS
#            de 11% é apenas informado, pois é pago pela empresa.
# Entrada  : o valor da hora (real) e a quantidade de horas no mês (inteiro),
#            um por linha.
# Saída    : o salário bruto, IR, INSS, FGTS, total de descontos e salário
#            líquido com 2 casas decimais.
# Exemplo  : Entrada:
#            5
#            220
#            Saída:
#            Salário Bruto: R$ 1100.00
#            (-) IR (5%): R$ 55.00
#            (-) INSS (10%): R$ 110.00
#            FGTS (11%): R$ 121.00
#            Total de descontos: R$ 165.00
#            Salário Líquido: R$ 935.00

valor_hora = float(input("Valor da hora: "))
horas = int(input("Horas trabalhadas no mês: "))

salario_bruto = valor_hora * horas

if salario_bruto <= 900:
    percentual_ir = 0
elif salario_bruto <= 1500:
    percentual_ir = 5
elif salario_bruto <= 2500:
    percentual_ir = 10
else:
    percentual_ir = 20

ir = salario_bruto * percentual_ir / 100
inss = salario_bruto * 0.10
fgts = salario_bruto * 0.11
total_descontos = ir + inss
salario_liquido = salario_bruto - total_descontos

print(f"Salário Bruto: R$ {salario_bruto:.2f}")
print(f"(-) IR ({percentual_ir}%): R$ {ir:.2f}")
print(f"(-) INSS (10%): R$ {inss:.2f}")
print(f"FGTS (11%): R$ {fgts:.2f}")
print(f"Total de descontos: R$ {total_descontos:.2f}")
print(f"Salário Líquido: R$ {salario_liquido:.2f}")
