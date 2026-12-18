# Conversão de Celsius para Fahrenheit
# ---------------------------------------------------------------------------
# Objetivo : converter uma temperatura de graus Celsius para Fahrenheit com a
#            fórmula F = 9 / 5 * C + 32. Atende à lista sequencial e à primeira
#            etapa do conversor da segunda lista de revisão.
# Entrada  : a temperatura em graus Celsius (real).
# Saída    : a temperatura em graus Fahrenheit com 2 casas decimais.
# Exemplo  : Entrada:
#            100
#            Saída:
#            Temperatura: 212.00 °F

celsius = float(input("Temperatura em Celsius: "))

fahrenheit = 9 * celsius / 5 + 32

print(f"Temperatura: {fahrenheit:.2f} °F")
