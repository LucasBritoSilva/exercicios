# Conversão de Fahrenheit para Celsius
# ---------------------------------------------------------------------------
# Objetivo : converter uma temperatura de graus Fahrenheit para Celsius com a
#            fórmula C = 5 / 9 * (F - 32).
# Entrada  : a temperatura em graus Fahrenheit (real).
# Saída    : a temperatura em graus Celsius com 2 casas decimais.
# Exemplo  : Entrada:
#            212
#            Saída:
#            Temperatura: 100.00 °C

fahrenheit = float(input("Temperatura em Fahrenheit: "))

celsius = 5 * (fahrenheit - 32) / 9

print(f"Temperatura: {celsius:.2f} °C")
