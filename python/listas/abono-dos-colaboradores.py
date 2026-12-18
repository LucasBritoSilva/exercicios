# Abono das Organizações Tabajara
# ---------------------------------------------------------------------------
# Objetivo : calcular o abono de cada colaborador (20% do salário, com mínimo
#            de R$ 100.00) e o resumo dos gastos. A lista de salários é a do
#            enunciado.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : salário e abono de cada um, quantidade processada, total gasto,
#            quantos receberam o mínimo e o maior abono.
# Exemplo  : Saída (resumo):
#            Salário    - Abono
#            R$ 1000.00 - R$  200.00
#            R$  300.00 - R$  100.00
#            R$ 1500.00 - R$  300.00
#            R$ 5000.00 - R$ 1000.00
#            R$ 1500.00 - R$  300.00
#            R$20000.00 - R$ 4000.00
#            Foram processados 15 colaboradores
#            Total gasto com abonos: R$ 9560.00
#            Valor mínimo pago a 4 colaboradores
#            Maior valor de abono pago: R$ 4000.00

lista_salarios = [
    1000, 300, 500, 200, 1500, 3000, 3400, 5000, 7000, 2000, 600, 800, 250,
    1500, 20000,
]
abonos = []
minimos = 0

print("Salário    - Abono")

for salario in lista_salarios:
    abono = salario * 0.20

    if abono <= 100:
        abono = 100
        minimos += 1

    abonos.append(abono)
    print(f"R${salario:8.2f} - R${abono:8.2f}")

print(f"Foram processados {len(abonos)} colaboradores")
print(f"Total gasto com abonos: R$ {sum(abonos):.2f}")
print(f"Valor mínimo pago a {minimos} colaboradores")
print(f"Maior valor de abono pago: R$ {max(abonos):.2f}")
