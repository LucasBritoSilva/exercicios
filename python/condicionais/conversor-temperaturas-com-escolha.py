# Conversor de temperaturas nos dois sentidos
# ---------------------------------------------------------------------------
# Objetivo : converter uma lista de temperaturas de Celsius para Fahrenheit ou
#            de Fahrenheit para Celsius, conforme a escolha do usuário.
# Entrada  : a opção (1: C para F, 2: F para C) e, na linha seguinte, as
#            temperaturas separadas por espaço.
# Saída    : cada temperatura convertida ou o aviso de opção inválida.
# Exemplo  : Entrada:
#            2
#            32 212
#            Saída:
#            32.0 °F = 0.00 °C
#            212.0 °F = 100.00 °C

opcao = input("1 - Celsius para Fahrenheit | 2 - Fahrenheit para Celsius: ").strip()
temperaturas = input("Temperaturas separadas por espaço: ").split()

if opcao != "1" and opcao != "2":
    print("Opção inválida")
else:
    for texto in temperaturas:
        temperatura = float(texto)

        if opcao == "1":
            convertida = 9 * temperatura / 5 + 32
            print(f"{temperatura} °C = {convertida:.2f} °F")
        else:
            convertida = 5 * (temperatura - 32) / 9
            print(f"{temperatura} °F = {convertida:.2f} °C")
