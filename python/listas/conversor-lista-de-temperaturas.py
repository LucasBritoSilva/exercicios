# Conversão de uma lista de temperaturas
# ---------------------------------------------------------------------------
# Objetivo : converter várias temperaturas de Celsius para Fahrenheit.
# Entrada  : as temperaturas em Celsius na mesma linha, separadas por espaço.
# Saída    : cada temperatura em Celsius e em Fahrenheit.
# Exemplo  : Entrada:
#            0 25.5 100
#            Saída:
#            0.0 °C = 32.00 °F
#            25.5 °C = 77.90 °F
#            100.0 °C = 212.00 °F

temperaturas = input("Temperaturas em Celsius separadas por espaço: ").split()

for texto in temperaturas:
    celsius = float(texto)
    fahrenheit = 9 * celsius / 5 + 32
    print(f"{celsius} °C = {fahrenheit:.2f} °F")
